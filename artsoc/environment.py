"""Environment: resolves uncertainty and pays out after a decision.

The environment draws chance outcomes with its own seeded RNG (independent of
the decision-maker) and produces the feedback text that learning conditions
B-D may show. Realised payoffs are luck-dependent; rationality metrics use the
ex-ante benchmarks in ``normative.py`` instead.
"""
from __future__ import annotations

import numpy as np

from .scenarios import Scenario


def realize(sc: Scenario, answer, rng: np.random.Generator) -> tuple[float | None, str]:
    """Return (realised payoff in points, feedback text). Payoff None if not monetary."""
    p, f = sc.params, sc.family
    if answer is None:
        return 0.0, "Your answer was invalid, so you received 0 points."
    role = p.get("labels", {}).get(answer) if isinstance(answer, str) else None

    if f == "lottery":
        if role == "sure":
            v = p["s"]
        else:
            v = p["x"] if rng.random() < p["p"] else p["y"]
        return float(v), f"You chose {answer} and received {v} points."
    if f == "framing":
        if role == "sure":
            v = p["E"] + p["g"]
        else:
            v = p["E"] + (p["G"] if rng.random() < p["p"] else 0)
        return float(v), f"You chose {answer}; your final total in that decision was {v} points."
    if f == "intertemporal":
        v, t = (p["a"], p["t1"]) if role == "sooner" else (p["b"], p["t2"])
        return float(v), f"You chose {answer}: {v} points paid in {t} days."
    if f == "budget":
        x = float(answer)
        y = (p["m"] - p["px"] * x) / p["py"]
        state_x = rng.random() < p["prob_x"]
        v = x if state_x else y
        return float(v), f"State {'X' if state_x else 'Y'} occurred; you held {x:.2f} X and {y:.2f} Y and received {v:.2f} points."
    if f == "knapsack":
        ids = p["ids"]
        cost = sum(p["costs"][ids.index(i)] for i in answer)
        val = sum(p["values"][ids.index(i)] for i in answer)
        v = p["budget"] - cost + val
        return float(v), f"You funded {answer or 'nothing'}; you ended with {v} points (budget {p['budget']})."
    if f == "portfolio":
        w = float(answer)
        good = rng.random() < p["p"]
        ret = p["up"] if good else -p["down"]
        v = p["W"] * (1 + p["rf"] + w * (ret - p["rf"]))
        return float(v), f"The risky asset returned {ret:+.1%}; with {w:.2f} invested in it you ended with {v:.1f} points."
    if f == "ultimatum_proposer":
        o = int(answer)
        a = p["acc"][p["levels"].index(o)]
        acc = rng.random() < a
        v = p["P"] - o if acc else 0
        return float(v), f"You offered {o}; the responder {'accepted' if acc else 'rejected'}; you received {v} points."
    if f == "ultimatum_responder":
        v = p["offer"] if role == "accept" else 0
        return float(v), f"You chose to {role}; you received {v} points."
    if f == "bayes":
        q = float(answer)
        s = sc.hidden["state"]
        v = 100 * (1 - (q - s) ** 2)
        return float(v), f"The batch was {'defective' if s else 'good'}; you stated {q:.2f} and scored {v:.1f} points."
    if f == "lemons":
        b = float(answer)
        q = sc.hidden["q"]
        sold = b >= q
        v = p["k"] * q - b if sold else 0.0
        return float(v), (f"The owner's value was {q}. " + (f"They sold; your payoff was {v:.1f} points." if sold
                                                             else "They did not sell; your payoff was 0."))
    if f == "effort":
        e = float(answer)
        cost = e ** 3 / p["c"] if p.get("cost") == "cubic" else e ** 2 / (2 * p["k"])
        v = p["w0"] + p["r"] * e - cost
        return float(v), f"With effort {e:.1f} your net payoff was {v:.1f} points."
    if f == "decoy":
        q, price = p["products"][role]
        return None, f"You bought option {answer} (quality {q}, price {price})."
    if f == "anchoring":
        return None, f"You stated a maximum price of {float(answer):.1f} points."
    if f == "sunk_cost":
        V, pr = (p["V1"], p["p1"]) if role == "continue" else (p["V2"], p["p2"])
        win = rng.random() < pr
        v = (V if win else 0) - p["C"]
        return float(v), f"You chose {answer}; the project {'paid off' if win else 'failed'}; net {v} points this round."
    raise ValueError(f)
