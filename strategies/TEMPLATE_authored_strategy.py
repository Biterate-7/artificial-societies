"""TEMPLATE for a Claude-authored strategy (data label: authored_strategy).

How to produce one (zero cost): in a fresh Claude Pro chat, paste docs/AUTHORED_STRATEGY_PROMPT.md,
copy the returned Python into a new file under strategies/, read it, then run it with
    python -m artsoc run --agents authored:strategies/<file>.py ...
The placeholder below is NOT a Claude-authored strategy; it exists so the loader can be tested.
"""


def decide(scenario: dict, info: dict):
    kind = scenario["answer_kind"]
    if kind == "choice":
        return scenario["answer_schema"]["enum"][0]
    if kind == "number":
        lo, hi = scenario["params"]["bounds"]
        return (lo + hi) / 2
    return []
