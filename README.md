# artsoc: Artificial Societies simulator and evaluation engine (v0.1)

A fully local, zero-cost platform for experiments on economic decision-making by AI agents.

- 14 families of procedurally generated economic scenarios with calculable benchmarks (`artsoc/scenarios.py`)
- An independent normative engine (`artsoc/normative.py`; it imports no agent or scenario code)
- Local agents: rule baselines (random, EV maximiser, heuristics), a parametric behavioural agent with learning, and a loader for Claude-authored strategies (`artsoc/agents.py`)
- Learning conditions A–D: stateless, raw in-context history, curated persistent memory, social learning (`artsoc/conditions.py`)
- A protocol for collecting **real** Claude decisions by hand in Claude Pro chats (`artsoc/manual.py`, `docs/MANUAL_PROTOCOL.md`)
- An evaluation engine with agent-clustered bootstrap, paired permutation tests, effect sizes, Holm correction and robustness specifications (`artsoc/evaluate.py`, `artsoc/stats.py`)
- Power and sample-size tools (`artsoc/power.py`)

No code here calls an external API. Every record states its `decision_source` (`live_claude`, `authored_strategy`, `local_model_agent`, `rule_baseline`) and its `data_class` (`ACTUAL_CLAUDE` or `SIMULATED`).

```
pip install -r requirements.txt
python -m pytest -q
python -m artsoc run --config configs/local_main.json          # 64,000 SIMULATED episodes, ~6 s
python -m artsoc evaluate runs/local_main_v1/episodes.jsonl --out runs/local_main_v1/eval
python -m artsoc power
```

Design: `docs/DESIGN.md`. Live data collection: `docs/MANUAL_PROTOCOL.md`.
