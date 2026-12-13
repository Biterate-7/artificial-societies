"""Command-line interface. Everything runs locally; nothing here contacts a network service."""
from __future__ import annotations

import argparse
import json
import sys
from dataclasses import fields

from . import manual
from .runner import RunConfig, run


def main(argv=None):
    ap = argparse.ArgumentParser(prog="python -m artsoc")
    sub = ap.add_subparsers(dest="cmd", required=True)

    r = sub.add_parser("run", help="run a local simulation (SIMULATED data)")
    r.add_argument("--config", help="JSON file with RunConfig fields")
    r.add_argument("--run-id")
    r.add_argument("--slots", type=int)
    r.add_argument("--episodes", type=int)
    r.add_argument("--agents", nargs="+", help="e.g. parametric heuristic ev_maximizer random authored:path.py")
    r.add_argument("--out-dir")

    e = sub.add_parser("evaluate", help="score trajectories and write a report")
    e.add_argument("episodes", nargs="+", help="episodes.jsonl / live_episodes.jsonl files")
    e.add_argument("--out", required=True)

    p = sub.add_parser("manual-plan", help="create a plan for collecting live Claude decisions by hand")
    p.add_argument("--out", required=True)
    p.add_argument("--conditions", nargs="+", default=["A", "B", "C", "D"])
    p.add_argument("--chats", type=int, default=4)
    p.add_argument("--episodes", type=int, default=24)
    p.add_argument("--session-length", type=int, default=12)
    p.add_argument("--seed", type=int, default=20261211)
    p.add_argument("--one-per-family", action="store_true", help="exactly one item per family (format pilots)")
    p.add_argument("--repeat-fraction", type=float, default=0.1)
    p.add_argument("--budget-block", type=int, default=0)
    p.add_argument("--difficulty", choices=["standard", "hard", "mixed"], default="standard")
    p.add_argument("--reason-factor", choices=["reason", "answer_only", "both"], default="reason")
    for name in ("manual-next", "manual-status", "manual-packet"):
        q = sub.add_parser(name)
        q.add_argument("--plan", required=True)
    s = sub.add_parser("manual-submit", help="record Claude's pasted reply (stdin or --text)")
    s.add_argument("--plan", required=True)
    s.add_argument("--text")
    s.add_argument("--refused", action="store_true", help="Claude declined to answer")
    s.add_argument("--note", default="")

    pw = sub.add_parser("power", help="print the analytic planning table")
    pw.add_argument("--live-items", type=int, default=96)

    a = ap.parse_args(argv)
    if a.cmd == "run":
        cfg = RunConfig()
        if a.config:
            data = json.load(open(a.config))
            cfg = RunConfig(**{k: v for k, v in data.items() if k in {f.name for f in fields(RunConfig)}})
        for k, attr in (("run_id", "run_id"), ("slots", "n_slots"), ("episodes", "episodes_per_agent"),
                        ("agents", "agent_kinds"), ("out_dir", "out_dir")):
            if getattr(a, k) is not None:
                setattr(cfg, attr, getattr(a, k))
        print(run(cfg, progress=True))
    elif a.cmd == "evaluate":
        from .evaluate import evaluate
        evaluate(a.episodes, a.out)
        print(f"{a.out}/report.md")
    elif a.cmd == "manual-plan":
        print(manual.make_plan(a.out, a.conditions, a.chats, a.episodes, seed=a.seed, session_length=a.session_length,
                               repeat_fraction=a.repeat_fraction, budget_block=a.budget_block,
                               one_per_family=a.one_per_family, difficulty=a.difficulty,
                               reason_factor=a.reason_factor))
        print("Edit interface_settings in plan.json (model shown in the UI, extended thinking on/off) before collecting.")
    elif a.cmd == "manual-next":
        it = manual.next_item(a.plan)
        if it is None:
            print("Plan complete.")
            return
        print(f"### {it['label']}  episode {it['t'] + 1}  ->  paste into: {it['where']}\n")
        print(it["message"])
    elif a.cmd == "manual-submit":
        text = a.text if a.text is not None else sys.stdin.read()
        rec = manual.submit(a.plan, text, refused=a.refused, note=a.note)
        print(f"recorded {rec['episode_id']}: valid={rec['valid']} {rec['error'] or ''}\nfeedback: {rec['feedback']}")
    elif a.cmd == "manual-packet":
        print(manual.packet(a.plan))
    elif a.cmd == "manual-status":
        print(json.dumps(manual.status(a.plan), indent=2))
    elif a.cmd == "power":
        from .power import ci_halfwidth_proportion, mde_proportion_diff_paired, planning_table
        print(planning_table().to_string(index=False))
        n = a.live_items
        print(f"\nLive sample of {n} items: 95% CI half-width for a proportion near 0.5 = {ci_halfwidth_proportion(n):.3f}")
        print(f"MDE for a within-pair bias with {n // 2} pairs (30% discordant) = {mde_proportion_diff_paired(n // 2):.3f}")


if __name__ == "__main__":
    main()
