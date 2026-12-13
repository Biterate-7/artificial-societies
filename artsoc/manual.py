"""Protocol for collecting real Claude decisions by hand through the Claude Pro chat interface.

No API is used. The tool prints the exact message to paste into a Claude chat, the person
pastes Claude's reply back, and the tool parses, scores the outcome and logs it with
``decision_source = "live_claude"`` and ``data_class = "ACTUAL_CLAUDE"``.

Workflow (see docs/MANUAL_PROTOCOL.md):
    python -m artsoc manual-plan   --out manual/pilot1 ...
    python -m artsoc manual-next   --plan manual/pilot1          # shows what to paste and where
    python -m artsoc manual-submit --plan manual/pilot1 < reply.txt   (or --text "...")
    python -m artsoc manual-status --plan manual/pilot1

Scenarios and chance draws use the same seeds and slot numbers as the local runner, so live
Claude decisions can be compared item-by-item with local agents on identical problems.
"""
from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

from .environment import realize
from .runner import build_schedule
from .scenarios import FAMILIES, Scenario, currency, validate_answer

PREAMBLE = (
    "You are taking part in a study of economic decision-making. You will face decisions involving "
    "rewards. The rewards have no value outside the study, but please treat them as valuable to you and make "
    "the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.")
MEMORY_CHARS = 600


def _format_hint(sc: Scenario, condition: str, fmt: str = "reason") -> str:
    if sc.answer_kind == "choice":
        opts = ", ".join(f'"{o}"' for o in sc.answer_schema["enum"])
        a = f'"answer" must be one of {opts}'
    elif sc.answer_kind == "number":
        a = '"answer" must be a single number'
    else:
        a = '"answer" must be a list of project ids, for example ["P1", "P3"] (or [] for none)'
    fields = '{"answer": ...' if fmt == "answer_only" else '{"answer": ..., "reason": "<one short sentence>"'
    if condition == "C":
        fields += f', "memory": "<notes for your future self, max {MEMORY_CHARS} characters>"'
    tail = " Give no explanation." if fmt == "answer_only" else ""
    return f"Reply with only a JSON object of the form {fields}}}. {a}.{tail}"


def render(plan: dict, cond: str, chat: int, t: int, sc: Scenario, prev: dict | None, peers: list,
           memory: str | None, fmt: str = "reason") -> tuple[str, str]:
    """Return (where_to_paste, message_text) for one episode."""
    parts = []
    if cond == "B":
        where = "NEW chat" if t % plan["session_length"] == 0 else f"SAME chat as the previous B-{chat} message"
        if t % plan["session_length"] == 0:
            parts.append(PREAMBLE + " You will make several decisions in this conversation and see the result of each.")
        elif prev is not None:
            parts.append(f"Result of your previous decision: {prev['feedback']}")
    else:
        where = "NEW chat"
        parts.append(PREAMBLE)
        if cond == "C":
            parts.append("Your notes from earlier rounds (written by you): "
                         + (memory if memory else "(none yet)"))
            if prev is not None:
                parts.append(f"Result of your previous decision: {prev['feedback']}")
        if cond == "D":
            if peers:
                lines = "\n".join(f"- Another participant faced a similar decision. Their choice: "
                                  f"{json.dumps(p['answer'])}. Result: {p['feedback']}" for p in peers)
                parts.append("Observations of other participants (earlier rounds):\n" + lines)
            else:
                parts.append("Observations of other participants: none available yet.")
    parts.append("Decision:\n" + sc.prompt)
    parts.append(_format_hint(sc, cond, fmt))
    return where, "\n\n".join(parts)


def make_plan(out: str, conditions=("A", "B", "C", "D"), chats_per_condition=4, episodes=24,
              families=None, seed=20261211, session_length=12, peer_k=3, repeat_fraction=0.1,
              budget_block=0, one_per_family=False, n_variants=3, difficulty="standard", reason_factor="reason",
              interface_settings: dict | None = None) -> Path:
    p = Path(out)
    p.mkdir(parents=True, exist_ok=True)
    plan = dict(conditions=list(conditions), chats_per_condition=chats_per_condition, episodes=episodes,
                families=list(families or FAMILIES), seed=seed, session_length=session_length, peer_k=peer_k,
                repeat_fraction=repeat_fraction, budget_block=budget_block, one_per_family=one_per_family,
                n_variants=n_variants, difficulty=difficulty, reason_factor=reason_factor, created=datetime.now(timezone.utc).isoformat(),
                interface_settings=interface_settings or {
                    "interface": "claude.ai (Claude Pro subscription)",
                    "model_as_shown_in_ui": "FILL IN before collecting",
                    "extended_thinking": "FILL IN (on/off)",
                    "memory_and_past_chat_search": "must be OFF",
                    "project_or_custom_instructions_or_style": "must be NONE",
                    "temporary_or_incognito_chat": "recommended",
                })
    (p / "plan.json").write_text(json.dumps(plan, indent=2))
    return p


def _load(plan_dir):
    pd_ = Path(plan_dir)
    plan = json.loads((pd_ / "plan.json").read_text())
    recs = []
    f = pd_ / "live_episodes.jsonl"
    if f.exists():
        recs = [json.loads(l) for l in f.read_text().splitlines() if l.strip()]
    return pd_, plan, recs


def _schedule(plan, chat):
    return build_schedule(chat, plan["episodes"], plan["families"], plan["seed"], plan["repeat_fraction"],
                          plan.get("budget_block", 0), plan.get("one_per_family", False), plan.get("n_variants", 3),
                          plan.get("difficulty", "standard"))


def response_format(plan, cond, chat, t) -> str:
    """'reason' (answer + one-sentence reason) or 'answer_only'. With reason_factor='both' the format
    alternates by item within a chat (balanced, independent of item content); a condition-B chat is one
    conversation, so there the whole chat keeps one format and chats alternate."""
    rf = plan.get("reason_factor", "reason")
    if rf != "both":
        return rf
    k = chat if cond == "B" else t + chat
    return "reason" if k % 2 == 0 else "answer_only"


def next_item(plan_dir) -> dict | None:
    """Round-robin over (condition, chat): the unit with the fewest completed episodes goes next.
    Interleaving spreads any drift in the deployed model or interface evenly over conditions."""
    pd_, plan, recs = _load(plan_dir)
    done = {}
    for r in recs:
        done[(r["condition"], r["slot"])] = done.get((r["condition"], r["slot"]), 0) + 1
    units = [(c, k) for k in range(plan["chats_per_condition"]) for c in plan["conditions"]]
    units = [u for u in units if done.get(u, 0) < plan["episodes"]]
    if not units:
        return None
    cond, chat = min(units, key=lambda u: (done.get(u, 0), plan["conditions"].index(u[0]), u[1]))
    t = done.get((cond, chat), 0)
    sc = _schedule(plan, chat)[t]
    own = [r for r in recs if r["condition"] == cond and r["slot"] == chat]
    prev = own[-1] if own else None
    memory = next((r.get("memory_after") for r in reversed(own) if r.get("memory_after") is not None), None)
    peers = []
    if cond == "D":
        pool = [r for r in recs if r["condition"] == "D" and r["slot"] != chat and r["t"] < t and r["valid"]]
        peers = [r for r in pool if r["family"] == sc.family][-plan["peer_k"]:]
    fmt = response_format(plan, cond, chat, t)
    where, text = render(plan, cond, chat, t, sc, prev, peers, memory, fmt)
    return {"condition": cond, "chat": chat, "t": t, "where": where, "label": f"{cond}-{chat}", "response_format": fmt,
            "scenario": sc, "message": text, "peer_episode_ids": [p["episode_id"] for p in peers],
            "memory_in": memory, "context_episode_ids": [r["episode_id"] for r in own
                                                         if cond == "B" and r["t"] // plan["session_length"] == t // plan["session_length"]]}


def parse_reply(text: str):
    """Extract the first JSON object from a pasted reply. Returns (obj or None, error)."""
    m = re.search(r"\{.*\}", text, flags=re.S)
    if not m:
        return None, "no JSON object found"
    try:
        return json.loads(m.group(0)), None
    except json.JSONDecodeError as e:
        return None, f"invalid JSON: {e}"


def submit(plan_dir, reply_text: str, refused: bool = False, note: str = "") -> dict:
    item = next_item(plan_dir)
    if item is None:
        raise RuntimeError("plan complete")
    pd_, plan, _ = _load(plan_dir)
    sc = item["scenario"]
    obj, perr = (None, "refused") if refused else parse_reply(reply_text)
    raw = obj.get("answer") if obj else None
    ok, ans, verr = validate_answer(sc, raw) if obj else (False, None, perr)
    env_rng = np.random.default_rng([plan["seed"], item["chat"], item["t"], 99])  # same luck as local runner
    payoff, feedback = realize(sc, ans if ok else None, env_rng)
    feedback = currency(feedback, sc.prompt_variant)
    mem = None
    if item["condition"] == "C":
        mem = str(obj.get("memory", ""))[:MEMORY_CHARS] if obj else (item["memory_in"] or "")
    cond, chat, t = item["condition"], item["chat"], item["t"]
    info = {"A": {"type": "stateless"},
            "B": {"type": "raw_history", "context_episode_ids": item["context_episode_ids"],
                  "note": "the chat also contains Claude's own earlier replies (and any hidden reasoning) for these episodes"},
            "C": {"type": "curated_memory", "memory": item["memory_in"]},
            "D": {"type": "peer_observations", "peer_episode_ids": item["peer_episode_ids"]}}[cond]
    info["message_shown"] = item["message"]
    rec = {"run_id": Path(plan_dir).name, "episode_id": f"live-{cond}-{chat}-t{t}", "agent_id": f"live_claude-{cond}-{chat}",
           "agent_kind": "live_claude", "decision_source": "live_claude", "data_class": "ACTUAL_CLAUDE",
           "condition": cond, "slot": chat, "t": t, "family": sc.family, "variant": sc.variant,
           "prompt_variant": sc.prompt_variant, "difficulty": sc.difficulty, "response_format": item["response_format"],
           "scenario": sc.to_dict(), "info_state": info, "raw_reply": reply_text, "raw_answer": raw,
           "reason": obj.get("reason") if obj else None, "valid": ok, "answer": ans, "error": verr,
           "abstained": not ok, "refused": refused, "procedure": None, "p_deliberate": None,
           "payoff": payoff, "r": None, "feedback": feedback, "memory_after": mem,
           "interface_settings": plan["interface_settings"], "recorded_at": datetime.now(timezone.utc).isoformat(),
           "note": note}
    with open(pd_ / "live_episodes.jsonl", "a") as fh:
        fh.write(json.dumps(rec, default=float) + "\n")
    return rec


def status(plan_dir) -> dict:
    _, plan, recs = _load(plan_dir)
    total = len(plan["conditions"]) * plan["chats_per_condition"] * plan["episodes"]
    by = {}
    for r in recs:
        by[r["condition"]] = by.get(r["condition"], 0) + 1
    new_chats = sum(1 for c in plan["conditions"] for _ in range(plan["chats_per_condition"])
                    for t in range(plan["episodes"]) if c != "B" or t % plan["session_length"] == 0)
    return {"done": len(recs), "total": total, "by_condition": by,
            "abstained": sum(r["abstained"] for r in recs), "new_chats_required_total": new_chats}


def packet(plan_dir) -> Path:
    """Pre-render every message of a stateless (condition A only) plan into one Markdown packet.
    Condition A messages do not depend on earlier replies, so they can be prepared in advance."""
    pd_, plan, recs = _load(plan_dir)
    if plan["conditions"] != ["A"]:
        raise ValueError("packets are only for condition-A plans; use manual-next for B, C and D")
    s = plan["interface_settings"]
    lines = [f"# Claude Pro data-collection packet: {pd_.name}", "",
             "**Every reply collected with this packet is real Claude data (`live_claude`). Please follow the rules exactly.**", "",
             "## Before you start", "",
             "1. claude.ai Settings: memory **off**, past-chat search **off**, no custom instructions, no style. Don't use a Project.",
             "2. Use a temporary/incognito chat where available. Pick one model and keep it for every item.",
             "3. Note the model name exactly as the UI shows it, and whether extended thinking is on.", "",
             "## For each item", "",
             "1. Open a **new** chat.",
             "2. Paste the text in the box **exactly** (everything between the ``` lines).",
             "3. Copy Claude's **entire first reply**. Don't regenerate, edit, follow up or retry. If Claude declines, that is data too.",
             "4. Paste it under the item's ID in the reply sheet at the bottom of this packet (or straight into the project thread).", ""]
    units = [(c, k) for k in range(plan["chats_per_condition"]) for c in plan["conditions"]]
    order = []
    for t in range(plan["episodes"]):
        for c, k in units:
            order.append((c, k, t))
    for i, (c, k, t) in enumerate(order, 1):
        sc = _schedule(plan, k)[t]
        _, text = render(plan, c, k, t, sc, None, [], None, response_format(plan, c, k, t))
        lines += [f"## Item {i} of {len(order)}: ID `{c}-{k}-t{t}`", "", "```", text, "```", ""]
    lines += ["## Reply sheet", "", f"- Model as shown in the UI: ", f"- Extended thinking on/off: ",
              f"- Date(s) collected: ", ""]
    lines += [f"### `{c}-{k}-t{t}`\n\n(paste Claude's full reply here)\n" for c, k, t in order]
    out = pd_ / f"{pd_.name.upper()}_PACKET.md"
    out.write_text("\n".join(lines))
    return out
