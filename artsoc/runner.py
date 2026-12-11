"""Local experiment runner. Runs entirely offline; no network, no API.

Design features:
  * Paired design: agent slot i gets the identical scenario sequence AND identical chance
    draws in every condition, and (for parametric agents) the identical parameter vector.
    Condition contrasts are therefore within-individual.
  * Round-major execution so that social-learning agents (D) only see peers' earlier rounds.
  * Every record carries provenance (decision_source, data_class) and the full info_state.
"""
from __future__ import annotations

import hashlib
import json
import platform
import time
from dataclasses import asdict, dataclass, field
from pathlib import Path

import numpy as np

from . import __version__
from .agents import ParametricAgent, make_agent, payoff_scale
from .conditions import CONDITIONS, LearningState
from .environment import realize
from .normative import score_episode
from .scenarios import FAMILIES, Scenario, generate, validate_answer


@dataclass
class RunConfig:
    run_id: str = "pilot"
    seed: int = 20261211
    n_slots: int = 20                       # agents per (agent kind x condition)
    episodes_per_agent: int = 40
    families: list = field(default_factory=lambda: list(FAMILIES))
    conditions: list = field(default_factory=lambda: list(CONDITIONS))
    agent_kinds: list = field(default_factory=lambda: ["parametric", "heuristic", "ev_maximizer", "random"])
    session_length: int = 10
    memory_capacity: int = 5
    peer_k: int = 3
    alpha: float = 0.3
    repeat_fraction: float = 0.1            # exact re-presentations for test-retest consistency
    feedback: str = "realized"              # 'realized' payoff, or 'ex_ante' graded efficiency (expert feedback)
    out_dir: str = "runs"


def build_schedule(slot: int, n: int, families: list, seed: int, repeat_fraction: float) -> list[Scenario]:
    """Deterministic scenario sequence for one agent slot (shared by all conditions)."""
    rng = np.random.default_rng([seed, slot, 1])
    items: list[Scenario] = []
    k = 0
    while len(items) < n * 1.2:
        for fam in rng.permutation(families):
            items.extend(generate(str(fam), rng, prefix=f"s{slot}-{k}"))
            k += 1
    items = [items[i] for i in rng.permutation(len(items))]
    n_rep = int(round(n * repeat_fraction))
    base = items[: n - n_rep]
    for j in range(n_rep):
        src_pos = int(rng.integers(0, max(1, len(base) - 1)))
        src = base[src_pos]
        dup = Scenario.from_dict({**src.to_dict(), "scenario_id": f"{src.scenario_id}-rep{j}", "repeat_of": src.scenario_id})
        ins = int(rng.integers(src_pos + 1, len(base) + 1))
        base.insert(ins, dup)
    return base[:n]


def _hash(obj) -> str:
    return hashlib.sha256(json.dumps(obj, sort_keys=True, default=str).encode()).hexdigest()[:16]


def run(cfg: RunConfig, progress: bool = False) -> Path:
    out = Path(cfg.out_dir) / cfg.run_id
    out.mkdir(parents=True, exist_ok=True)
    schedules = {s: build_schedule(s, cfg.episodes_per_agent, cfg.families, cfg.seed, cfg.repeat_fraction)
                 for s in range(cfg.n_slots)}

    agents, states = {}, {}
    for kind in cfg.agent_kinds:
        for cond in cfg.conditions:
            for s in range(cfg.n_slots):
                key = (kind, cond, s)
                agents[key] = make_agent(kind, seed=int(np.random.SeedSequence([cfg.seed, s, 7]).generate_state(1)[0]))
                states[key] = LearningState(cond, cfg.session_length, cfg.memory_capacity, cfg.peer_k, cfg.alpha)
    peer_pool: dict = {(k, c): [] for k in cfg.agent_kinds for c in cfg.conditions}

    t0 = time.time()
    path = out / "episodes.jsonl"
    with path.open("w") as fh:
        for t in range(cfg.episodes_per_agent):
            round_records = []
            for (kind, cond, s), agent in agents.items():
                sc = schedules[s][t]
                st = states[(kind, cond, s)]
                prior_q = agent.prior_q() if isinstance(agent, ParametricAgent) else {"intuitive": 0.0, "deliberative": 0.0}
                info = st.info_state(sc.family, t, prior_q, peer_pool[(kind, cond)])
                raw, meta = agent.decide(sc, info)
                ok, ans, err = validate_answer(sc, raw)
                env_rng = np.random.default_rng([cfg.seed, s, t, 99])   # identical luck across conditions
                payoff, feedback = realize(sc, ans if ok else None, env_rng)
                if cfg.feedback == "ex_ante":
                    # Expert feedback: the environment grades the decision's ex-ante efficiency.
                    eff = score_episode(sc.family, sc.variant, sc.params, ans if ok else None, sc.hidden)["efficiency"]
                    r = None if eff is None else float(eff)
                else:
                    r = None if payoff is None else payoff / payoff_scale(sc)
                agent_id = f"{kind.split("/")[-1]}-{cond}-{s}"
                rec = {
                    "run_id": cfg.run_id, "episode_id": f"{agent_id}-t{t}", "agent_id": agent_id, "agent_kind": kind,
                    "decision_source": agent.source, "data_class": "SIMULATED",
                    "condition": cond, "slot": s, "t": t, "family": sc.family, "variant": sc.variant,
                    "scenario": sc.to_dict(), "info_state": info, "raw_answer": raw, "valid": ok, "answer": ans,
                    "error": err, "abstained": not ok, "procedure": meta.get("procedure"),
                    "p_deliberate": meta.get("p_deliberate"), "payoff": payoff, "r": r, "feedback": feedback,
                }
                st.after(rec, prior_q)
                fh.write(json.dumps(rec, default=float) + "\n")
                round_records.append(rec)
            for rec in round_records:  # peers become visible only from the next round
                peer_pool[(rec["agent_kind"], rec["condition"])].append(
                    {k: rec[k] for k in ("agent_id", "t", "episode_id", "family", "procedure", "r")})
            if progress and t % 10 == 0:
                print(f"round {t}/{cfg.episodes_per_agent}  {time.time() - t0:.1f}s", flush=True)

    manifest = {"config": asdict(cfg), "artsoc_version": __version__, "python": platform.python_version(),
                "numpy": np.__version__, "episodes_file_sha256_16": _hash(path.read_text()),
                "n_episodes": len(agents) * cfg.episodes_per_agent, "data_class": "SIMULATED",
                "note": "All decisions in this run were made by local rule-based or mathematical agents. "
                        "They are NOT Claude model decisions."}
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2))
    return out
