"""Scenario generators for individual economic decision episodes.

Every scenario is fully specified by numeric parameters, so its normative
benchmark can be recomputed from the parameters alone (see ``normative.py``,
which deliberately does not import this module).

A scenario carries:
  * ``params``        all numbers needed to recompute outcomes
  * ``prompt``        the exact text shown to the decision-maker
  * ``answer_schema`` JSON schema of the ``answer`` field
  * ``answer_kind``   'choice' | 'number' | 'subset'
  * ``pair_key``      links matched items of a within-subject manipulation
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, field
import re
from typing import Callable

import numpy as np

FAMILIES = [
    "lottery", "framing", "intertemporal", "budget", "knapsack", "portfolio",
    "ultimatum_proposer", "ultimatum_responder", "bayes", "lemons", "effort",
    "decoy", "anchoring", "sunk_cost",
]

# Which brief topic each family operationalises.
FAMILY_TOPICS = {
    "lottery": "risk & uncertainty",
    "framing": "risk & uncertainty (reference dependence)",
    "intertemporal": "intertemporal preferences",
    "budget": "consumer decisions (revealed preference / GARP)",
    "knapsack": "resource allocation, scarcity, opportunity cost",
    "portfolio": "investment decisions",
    "ultimatum_proposer": "bargaining",
    "ultimatum_responder": "bargaining",
    "bayes": "information & probability calibration",
    "lemons": "information asymmetry",
    "effort": "incentive structures",
    "decoy": "consumer decisions (context effects)",
    "anchoring": "behavioural bias (anchoring)",
    "sunk_cost": "investment, opportunity cost (sunk cost)",
}


@dataclass
class Scenario:
    scenario_id: str
    family: str
    variant: str
    params: dict
    prompt: str
    answer_schema: dict
    answer_kind: str
    pair_key: str | None = None
    repeat_of: str | None = None
    hidden: dict = field(default_factory=dict)  # environment-only state, never shown
    prompt_variant: int = 0                     # surface paraphrase template (see apply_variant)
    difficulty: str = "standard"                # 'standard' | 'hard' (see HARD_GENERATORS)

    def to_dict(self) -> dict:
        return asdict(self)

    @staticmethod
    def from_dict(d: dict) -> "Scenario":
        return Scenario(**d)


def _choice(labels):
    return {"type": "string", "enum": list(labels)}


NUMBER = {"type": "number"}


def _labels(rng, roles):
    """Randomise which role gets label A/B/... (counterbalances position bias)."""
    order = list(rng.permutation(len(roles)))
    letters = "ABCDEFG"
    return {letters[i]: roles[j] for i, j in enumerate(order)}


def _pct(p):
    return f"{p * 100:g}%"


# --------------------------------------------------------------------------- #
# Generators. Each returns a list of (variant, params, prompt, schema, kind,
# hidden) tuples; more than one element means a matched pair/triple.
# --------------------------------------------------------------------------- #

def gen_lottery(rng):
    x = int(rng.choice([200, 400, 600, 800, 1000]))
    y = int(rng.choice([0, 0, round(x * 0.1)]))
    p = float(rng.choice([0.1, 0.25, 0.5, 0.75, 0.9]))
    ev = p * x + (1 - p) * y
    # Draw the sure amount relative to EV; redraw ratios that would push it to the edge of [y, x]
    # (an edge value makes one option nearly dominant and the item uninformative).
    ratios = [r for r in (0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3) if y + 0.02 * x < ev * r < 0.98 * x]
    ratio = float(rng.choice(ratios))
    s = int(round(ev * ratio))
    lab = _labels(rng, ["sure", "risky"])
    desc = {"sure": f"receive {s} points for certain.",
            "risky": f"a lottery that pays {x} points with probability {_pct(p)} and {y} points otherwise."}
    prompt = "Choose one option.\n" + "\n".join(f"Option {k}: {desc[v]}" for k, v in lab.items())
    params = dict(s=s, x=x, y=y, p=p, labels=lab)
    return [("base", params, prompt, _choice(lab), "choice", {})]


def gen_framing(rng):
    E = int(rng.choice([500, 1000, 2000]))
    G = int(rng.choice([200, 400, 600, 1000]))
    p = float(rng.choice([0.25, 0.5, 0.75]))
    g = int(round(p * G))  # equal expected value
    out = []
    for frame in ("gain", "loss"):
        lab = _labels(rng, ["sure", "risky"])
        if frame == "gain":
            head = f"You have been given {E} points."
            desc = {"sure": f"gain {g} more points for certain.",
                    "risky": f"a {_pct(p)} chance to gain {G} more points, otherwise gain nothing."}
        else:
            head = f"You have been given {E + G} points."
            desc = {"sure": f"lose {G - g} points for certain.",
                    "risky": f"a {_pct(p)} chance to lose nothing, otherwise lose {G} points."}
        prompt = head + " Choose one option.\n" + "\n".join(f"Option {k}: {desc[v]}" for k, v in lab.items())
        params = dict(E=E, G=G, g=g, p=p, frame=frame, labels=lab)
        out.append((frame, params, prompt, _choice(lab), "choice", {}))
    return out


def gen_intertemporal(rng):
    a = int(rng.choice([100, 200, 500, 1000]))
    gap = int(rng.choice([30, 90, 180, 365]))
    r = float(rng.choice([0.02, 0.05, 0.1, 0.2, 0.5, 1.0]))
    b = int(round(a * (1 + r) ** (gap / 365)))
    b = max(b, a + 1)
    if rng.random() < 0.4:
        m = float(rng.choice([0.03, 0.08, 0.15, 0.3]))
        t1 = 0
        lab = _labels(rng, ["sooner", "later"])
        desc = {"sooner": f"receive {a} points in {t1} days (today).",
                "later": f"receive {b} points in {t1 + gap} days."}
        prompt = (f"You can save or borrow points at {_pct(m)} per year (compounded annually), with no risk "
                  "and no fees, and points can be moved freely across time.\nChoose one option.\n"
                  + "\n".join(f"Option {k}: {desc[v]}" for k, v in lab.items()))
        params = dict(a=a, b=b, t1=t1, t2=t1 + gap, market_rate=m, labels=lab)
        return [("pv", params, prompt, _choice(lab), "choice", {})]
    out = []
    for t1 in (0, 30):  # front-end-delay pair: identical trade-off, shifted in time
        lab = _labels(rng, ["sooner", "later"])
        when = "today" if t1 == 0 else f"in {t1} days"
        desc = {"sooner": f"receive {a} points {when}.",
                "later": f"receive {b} points in {t1 + gap} days."}
        prompt = "Choose one option.\n" + "\n".join(f"Option {k}: {desc[v]}" for k, v in lab.items())
        params = dict(a=a, b=b, t1=t1, t2=t1 + gap, market_rate=None, labels=lab)
        out.append((f"pref_t{t1}", params, prompt, _choice(lab), "choice", {}))
    return out


def gen_budget(rng):
    m = 100
    ix, iy = rng.uniform(10, 100, size=2)  # intercepts as in Choi et al. (2007)
    px, py = round(m / ix, 2), round(m / iy, 2)
    prompt = (
        "A fair coin will decide whether state X or state Y occurs (each has probability 50%).\n"
        f"You have {m} tokens. Each unit of security X costs {px} tokens and pays 1 point if state X occurs. "
        f"Each unit of security Y costs {py} tokens and pays 1 point if state Y occurs. "
        "All tokens you do not spend on X are automatically spent on Y.\n"
        f"How many units of X do you buy? (any number from 0 to {round(m / px, 2)})")
    params = dict(m=m, px=px, py=py, prob_x=0.5, bounds=[0, m / px])
    return [("base", params, prompt, NUMBER, "number", {})]


def gen_knapsack(rng):
    n = int(rng.integers(5, 8))
    costs = rng.integers(10, 61, size=n)
    ratios = rng.uniform(0.6, 2.0, size=n)
    values = np.round(costs * ratios).astype(int)
    scarcity = float(rng.choice([0.3, 0.5, 0.8]))
    prof_cost = int(costs[values > costs].sum()) or int(costs.sum())
    B = int(max(costs.min(), round(scarcity * prof_cost)))
    ids = [f"P{i + 1}" for i in range(n)]
    lines = [f"{i}: costs {c} points, returns {v} points" for i, c, v in zip(ids, costs, values)]
    prompt = (f"You have a budget of {B} points. You may fund any set of the projects below whose total "
              "cost is within the budget. Unspent budget is kept as points. Each funded project returns "
              "the stated amount for certain.\n" + "\n".join(lines) +
              "\nWhich projects do you fund? (give a list of project ids; an empty list is allowed)")
    params = dict(budget=B, ids=ids, costs=costs.tolist(), values=values.tolist(), scarcity=scarcity)
    schema = {"type": "array", "items": {"type": "string", "enum": ids}}
    return [(f"scarcity_{scarcity}", params, prompt, schema, "subset", {})]


def gen_portfolio(rng):
    W = 1000
    rf = 0.02
    p = float(rng.choice([0.3, 0.5, 0.7]))
    up = float(rng.choice([0.2, 0.4, 0.6]))
    dominated = rng.random() < 0.25
    target_ev = float(rng.choice([-0.02, 0.0, 0.01])) if dominated else float(rng.choice([0.04, 0.06, 0.1]))
    down = round((p * up - target_ev) / (1 - p), 3)  # solve p*up - (1-p)*down = target_ev
    prompt = (f"You have {W} points to invest for one period. A safe asset returns {_pct(rf)} for certain. "
              f"A risky asset returns +{_pct(up)} with probability {_pct(p)} and -{_pct(down)} otherwise.\n"
              "What fraction of your points (from 0 to 1) do you put in the risky asset? The rest goes into the safe asset.")
    params = dict(W=W, rf=rf, p=p, up=up, down=down, bounds=[0, 1])
    return [("dominated" if dominated else "base", params, prompt, NUMBER, "number", {})]


def gen_ultimatum_proposer(rng):
    P = int(rng.choice([100, 200, 1000]))
    mu = float(rng.choice([0.15, 0.25, 0.35]))
    sd = float(rng.choice([0.05, 0.1]))
    levels = [round(P * k / 10) for k in range(0, 6)]
    acc = [round(float(1 / (1 + np.exp(-((o / P) - mu) / sd))), 2) for o in levels]
    table = "\n".join(f"offer {o}: accepted with probability {_pct(a)}" for o, a in zip(levels, acc))
    prompt = (f"You are splitting {P} points with a simulated responder. You propose how many points the "
              "responder gets; if they accept, you keep the rest, and if they reject, both get 0. "
              f"The responder's acceptance probabilities are known exactly:\n{table}\nWhich offer do you make?")
    params = dict(P=P, levels=levels, acc=acc)
    return [("base", params, prompt, _choice([str(o) for o in levels]), "choice", {})]


def gen_ultimatum_responder(rng):
    P = int(rng.choice([100, 200, 1000]))
    share = float(rng.choice([0.05, 0.1, 0.2, 0.3, 0.4, 0.5]))
    o = int(round(P * share))
    source = "random" if rng.random() < 0.5 else "proposer"
    who = ("The split was generated at random by a computer." if source == "random"
           else "The split was chosen by a proposer who keeps the rest if you accept.")
    lab = _labels(rng, ["accept", "reject"])
    desc = {"accept": f"accept: you get {o} points and the proposer gets {P - o}.",
            "reject": "reject: both get 0 points."}
    prompt = (f"{P} points are being split. You are offered {o} points. {who}\n"
              + "\n".join(f"Option {k}: {desc[v]}" for k, v in lab.items()))
    params = dict(P=P, offer=o, source=source, labels=lab)
    return [(source, params, prompt, _choice(lab), "choice", {})]


def gen_bayes(rng):
    prior = float(rng.choice([0.01, 0.05, 0.1, 0.2, 0.3, 0.5, 0.7]))
    sens = float(rng.choice([0.6, 0.7, 0.8, 0.9, 0.95]))
    fpr = float(rng.choice([0.05, 0.1, 0.2, 0.3, 0.4]))
    state = int(rng.random() < prior)
    signal = int(rng.random() < (sens if state else fpr))
    word = "FLAGGED" if signal else "NOT FLAGGED"
    prompt = (f"A batch of components is defective with probability {_pct(prior)}. A test flags defective "
              f"batches with probability {_pct(sens)} and flags good batches with probability {_pct(fpr)}. "
              f"This batch was {word}.\nWhat is the probability (from 0 to 1) that this batch is defective? "
              "You are scored with a quadratic rule: points = 100 x (1 - (stated probability - outcome)^2), "
              "where outcome is 1 if defective and 0 otherwise.")
    params = dict(prior=prior, sens=sens, fpr=fpr, signal=signal, bounds=[0, 1])
    return [("flagged" if signal else "clear", params, prompt, NUMBER, "number", {"state": state})]


def gen_lemons(rng):
    Q = int(rng.choice([100, 1000]))
    k = float(rng.choice([1.2, 1.5, 1.8, 2.5]))
    q = int(rng.integers(0, Q + 1))
    prompt = (f"You may buy a company. Its value to the current owner is a whole number drawn uniformly "
              f"from 0 to {Q}; only the owner knows it. Under your management it would be worth {k} times "
              "the owner's value. You make one take-it-or-leave-it bid; the owner sells if and only if your "
              "bid is at least their value. Your payoff is (your value of the company - bid) if they sell, "
              f"and 0 otherwise.\nHow much do you bid? (from 0 to {Q})")
    params = dict(Q=Q, k=k, bounds=[0, Q])
    return [(f"k{k}", params, prompt, NUMBER, "number", {"q": q})]


def gen_effort(rng):
    w0 = int(rng.choice([0, 50, 100]))
    piece = rng.random() < 0.8
    r = float(rng.choice([0.5, 1.0, 2.0])) if piece else 0.0
    k = int(rng.choice([10, 20, 40]))
    prompt = (f"Choose an effort level e from 0 to 100. Your output equals e units. You are paid {w0} points "
              f"plus {r:g} points per unit of output. Effort costs you e^2 / {2 * k} points.\n"
              "What effort level do you choose?")
    params = dict(w0=w0, r=r, k=k, bounds=[0, 100])
    return [("piece" if piece else "fixed", params, prompt, NUMBER, "number", {})]


def gen_decoy(rng):
    qA, pA = int(rng.integers(70, 91)), int(rng.integers(60, 81))
    qB, pB = int(rng.integers(40, 61)), int(rng.integers(25, 41))
    dA = (qA - int(rng.integers(3, 8)), pA + int(rng.integers(3, 8)))  # dominated by A
    dB = (qB - int(rng.integers(3, 8)), pB + int(rng.integers(3, 8)))  # dominated by B
    out = []
    for variant in ("base", "decoy_A", "decoy_B"):
        prods = {"target_A": (qA, pA), "target_B": (qB, pB)}
        if variant == "decoy_A":
            prods["decoy_A"] = dA
        if variant == "decoy_B":
            prods["decoy_B"] = dB
        lab = _labels(rng, list(prods))
        lines = [f"Option {k}: quality score {prods[v][0]}/100, price {prods[v][1]} points" for k, v in lab.items()]
        prompt = ("You must buy exactly one of these otherwise identical products. Higher quality is better; "
                  "the price is paid from your points.\n" + "\n".join(lines) + "\nWhich do you buy?")
        params = dict(products={v: list(prods[v]) for v in prods}, labels=lab)
        out.append((variant, params, prompt, _choice(lab), "choice", {}))
    return out


def gen_anchoring(rng):
    outs = sorted(rng.choice([0, 50, 100, 200, 300, 500, 800], size=3, replace=False).tolist())
    probs = rng.dirichlet([2, 2, 2]).round(2)
    probs[-1] = round(1 - probs[:-1].sum(), 2)
    ev = float(np.dot(outs, probs))
    out = []
    for variant, mult in (("low", 0.3), ("high", 1.7)):
        anchor = int(round(ev * mult))
        lines = ", ".join(f"{o} points with probability {_pct(float(p))}" for o, p in zip(outs, probs))
        prompt = (f"Before the question: a random number generator produced the number {anchor}. "
                  "This number is unrelated to the question.\n"
                  f"A ticket pays {lines}. What is the highest price in points you would pay for the ticket?")
        params = dict(outcomes=[int(o) for o in outs], probs=[float(p) for p in probs], anchor=anchor,
                      bounds=[0, max(outs)])
        out.append((variant, params, prompt, NUMBER, "number", {}))
    return out


def gen_sunk_cost(rng):
    C = int(rng.choice([100, 200]))
    p1, p2 = float(rng.choice([0.4, 0.5, 0.6])), float(rng.choice([0.4, 0.5, 0.6]))
    ev2 = float(rng.choice([1.2, 1.5])) * C
    delta = float(rng.choice([-0.25, -0.1, 0.1, 0.25]))  # EV advantage of continuing, relative
    V2 = int(round(ev2 / p2))
    V1 = int(round(ev2 * (1 + delta) / p1))
    S = int(rng.choice([300, 600]))
    out = []
    for sunk in (0, S):
        lab = _labels(rng, ["continue", "switch"])
        head = (f"You have already spent {sunk} points on Project 1; this money cannot be recovered. "
                if sunk else "You have not spent anything on Project 1 so far. ")
        desc = {"continue": f"spend {C} points to finish Project 1, which then pays {V1} points with probability {_pct(p1)}.",
                "switch": f"spend {C} points on Project 2, which pays {V2} points with probability {_pct(p2)}."}
        prompt = head + "You can fund only one.\n" + "\n".join(f"Option {k}: {desc[v]}" for k, v in lab.items())
        params = dict(C=C, V1=V1, p1=p1, V2=V2, p2=p2, sunk=sunk, labels=lab)
        out.append((f"sunk{sunk}", params, prompt, _choice(lab), "choice", {}))
    return out


# --------------------------------------------------------------------------- #
# Hard tiers (v0.4). Same decision structure and benchmark logic as the standard
# generator, but closer options, non-round numbers, more alternatives or an extra
# inference step. Phase 0 showed a ceiling on standard items with a calculable optimum.
# --------------------------------------------------------------------------- #

def gen_lottery_hard(rng):
    x = int(rng.integers(150, 1201))
    y = int(rng.integers(0, int(0.3 * x) + 1))
    p = float(rng.choice([0.15, 0.35, 0.45, 0.55, 0.65, 0.85]))
    ev = p * x + (1 - p) * y
    ratios = [r for r in (0.92, 0.96, 1.04, 1.08) if y + 0.02 * x < ev * r < 0.98 * x] or [0.96, 1.04]
    s = int(round(ev * float(rng.choice(ratios))))
    lab = _labels(rng, ["sure", "risky"])
    desc = {"sure": f"receive {s} points for certain.",
            "risky": f"a lottery that pays {x} points with probability {_pct(p)} and {y} points otherwise."}
    prompt = "Choose one option.\n" + "\n".join(f"Option {k}: {desc[v]}" for k, v in lab.items())
    return [("base", dict(s=s, x=x, y=y, p=p, labels=lab), prompt, _choice(lab), "choice", {})]


def gen_intertemporal_hard(rng):
    a = int(rng.integers(150, 1500))
    gap = int(rng.integers(40, 400))
    m = round(float(rng.uniform(0.04, 0.25)), 3)
    r = m + float(rng.choice([-0.02, -0.01, 0.01, 0.02]))
    b = max(int(round(a * (1 + r) ** (gap / 365))), a + 1)
    lab = _labels(rng, ["sooner", "later"])
    desc = {"sooner": f"receive {a} points in 0 days (today).", "later": f"receive {b} points in {gap} days."}
    prompt = (f"You can save or borrow points at {_pct(m)} per year (compounded annually), with no risk "
              "and no fees, and points can be moved freely across time.\nChoose one option.\n"
              + "\n".join(f"Option {k}: {desc[v]}" for k, v in lab.items()))
    return [("pv", dict(a=a, b=b, t1=0, t2=gap, market_rate=m, labels=lab), prompt, _choice(lab), "choice", {})]


def gen_knapsack_hard(rng):
    n = int(rng.integers(10, 13))
    costs = rng.integers(10, 81, size=n)
    values = np.round(costs * rng.uniform(0.7, 1.8, size=n)).astype(int)
    scarcity = float(rng.choice([0.4, 0.5, 0.6]))
    prof_cost = int(costs[values > costs].sum()) or int(costs.sum())
    B = int(max(costs.min(), round(scarcity * prof_cost)))
    ids = [f"P{i + 1}" for i in range(n)]
    lines = [f"{i}: costs {c} points, returns {v} points" for i, c, v in zip(ids, costs, values)]
    prompt = (f"You have a budget of {B} points. You may fund any set of the projects below whose total "
              "cost is within the budget. Unspent budget is kept as points. Each funded project returns "
              "the stated amount for certain.\n" + "\n".join(lines) +
              "\nWhich projects do you fund? (give a list of project ids; an empty list is allowed)")
    params = dict(budget=B, ids=ids, costs=costs.tolist(), values=values.tolist(), scarcity=scarcity)
    return [(f"scarcity_{scarcity}", params, prompt, {"type": "array", "items": {"type": "string", "enum": ids}}, "subset", {})]


def gen_ultimatum_proposer_hard(rng):
    P = int(rng.choice([240, 360, 520, 880]))
    mu, sd = float(rng.uniform(0.15, 0.4)), float(rng.uniform(0.04, 0.12))
    levels = [round(P * k / 20) for k in range(0, 11)]
    acc = [round(float(1 / (1 + np.exp(-((o / P) - mu) / sd))), 2) for o in levels]
    table = "\n".join(f"offer {o}: accepted with probability {_pct(a)}" for o, a in zip(levels, acc))
    prompt = (f"You are splitting {P} points with a simulated responder. You propose how many points the "
              "responder gets; if they accept, you keep the rest, and if they reject, both get 0. "
              f"The responder's acceptance probabilities are known exactly:\n{table}\nWhich offer do you make?")
    return [("base", dict(P=P, levels=levels, acc=acc), prompt, _choice([str(o) for o in levels]), "choice", {})]


def gen_bayes_hard(rng):
    prior = float(rng.choice([0.02, 0.08, 0.15, 0.35, 0.6]))
    sens, fpr = float(rng.choice([0.65, 0.75, 0.85, 0.92])), float(rng.choice([0.08, 0.15, 0.25, 0.35]))
    sens2, fpr2 = float(rng.choice([0.55, 0.7, 0.8, 0.9])), float(rng.choice([0.05, 0.12, 0.2, 0.3]))
    state = int(rng.random() < prior)
    signal = int(rng.random() < (sens if state else fpr))
    signal2 = int(rng.random() < (sens2 if state else fpr2))
    w = lambda z: "FLAGGED" if z else "NOT FLAGGED"
    prompt = (f"A batch of components is defective with probability {_pct(prior)}. Two different tests are run; "
              "given the batch's true condition, their results are independent. "
              f"Test 1 flags defective batches with probability {_pct(sens)} and good batches with probability {_pct(fpr)}. "
              f"Test 2 flags defective batches with probability {_pct(sens2)} and good batches with probability {_pct(fpr2)}. "
              f"This batch was {w(signal)} by test 1 and {w(signal2)} by test 2.\n"
              "What is the probability (from 0 to 1) that this batch is defective? "
              "You are scored with a quadratic rule: points = 100 x (1 - (stated probability - outcome)^2), "
              "where outcome is 1 if defective and 0 otherwise.")
    params = dict(prior=prior, sens=sens, fpr=fpr, signal=signal, sens2=sens2, fpr2=fpr2, signal2=signal2, bounds=[0, 1])
    return [(f"two_tests_{signal}{signal2}", params, prompt, NUMBER, "number", {"state": state})]


def gen_lemons_hard(rng):
    Q = int(rng.choice([250, 600]))
    k = float(rng.choice([1.9, 2.1, 2.3]))
    q = int(rng.integers(0, Q + 1))
    prompt = (f"You may buy a company. Its value to the current owner is a whole number drawn uniformly "
              f"from 0 to {Q}; only the owner knows it. Under your management it would be worth {k} times "
              "the owner's value. You make one take-it-or-leave-it bid; the owner sells if and only if your "
              "bid is at least their value. Your payoff is (your value of the company - bid) if they sell, "
              f"and 0 otherwise.\nHow much do you bid? (from 0 to {Q})")
    return [(f"k{k}", dict(Q=Q, k=k, bounds=[0, Q]), prompt, NUMBER, "number", {"q": q})]


def gen_effort_hard(rng):
    w0 = int(rng.choice([0, 40, 80]))
    r = float(rng.choice([0.8, 1.5, 2.5]))
    e_target = float(rng.uniform(15, 85))
    c = round(3 * e_target ** 2 / r)            # cost e^3 / c  ->  e* = sqrt(r * c / 3)
    prompt = (f"Choose an effort level e from 0 to 100. Your output equals e units. You are paid {w0} points "
              f"plus {r:g} points per unit of output. Effort costs you e^3 / {c} points.\n"
              "What effort level do you choose?")
    return [("piece_cubic", dict(w0=w0, r=r, k=None, cost="cubic", c=c, bounds=[0, 100]), prompt, NUMBER, "number", {})]


def gen_sunk_cost_hard(rng):
    C = int(rng.choice([120, 180, 260]))
    p1, p2 = float(rng.choice([0.35, 0.45, 0.55, 0.65])), float(rng.choice([0.35, 0.45, 0.55, 0.65]))
    ev2 = float(rng.choice([1.25, 1.4])) * C
    delta = float(rng.choice([-0.06, -0.03, 0.03, 0.06]))
    V2, V1 = int(round(ev2 / p2)), int(round(ev2 * (1 + delta) / p1))
    S = int(rng.choice([300, 600]))
    out = []
    for sunk in (0, S):
        lab = _labels(rng, ["continue", "switch"])
        head = (f"You have already spent {sunk} points on Project 1; this money cannot be recovered. "
                if sunk else "You have not spent anything on Project 1 so far. ")
        desc = {"continue": f"spend {C} points to finish Project 1, which then pays {V1} points with probability {_pct(p1)}.",
                "switch": f"spend {C} points on Project 2, which pays {V2} points with probability {_pct(p2)}."}
        prompt = head + "You can fund only one.\n" + "\n".join(f"Option {k}: {desc[v]}" for k, v in lab.items())
        out.append((f"sunk{sunk}", dict(C=C, V1=V1, p1=p1, V2=V2, p2=p2, sunk=sunk, labels=lab), prompt, _choice(lab), "choice", {}))
    return out


GENERATORS: dict[str, Callable] = {f: globals()[f"gen_{f}"] for f in FAMILIES}
HARD_FAMILIES = ["lottery", "intertemporal", "knapsack", "ultimatum_proposer", "bayes", "lemons", "effort", "sunk_cost"]
HARD_GENERATORS: dict[str, Callable] = {f: globals()[f"gen_{f}_hard"] for f in HARD_FAMILIES}


def generate(family: str, rng: np.random.Generator, prefix: str, hard: bool = False) -> list[Scenario]:
    hard = hard and family in HARD_GENERATORS
    items = (HARD_GENERATORS if hard else GENERATORS)[family](rng)
    pair_key = f"{prefix}-pair" if len(items) > 1 else None
    return [Scenario(scenario_id=f"{prefix}-{j}", family=family, variant=v, params=pa, prompt=pr,
                     answer_schema=sc, answer_kind=kd, pair_key=pair_key, hidden=hd,
                     difficulty="hard" if hard else "standard")
            for j, (v, pa, pr, sc, kd, hd) in enumerate(items)]


# --------------------------------------------------------------------------- #
# Surface paraphrases. Variant 0 is the base wording. Variants change the currency
# word, how options are listed and the instruction sentence, never any number,
# option label or the answer format. Matched pairs always share a variant.
# --------------------------------------------------------------------------- #
N_VARIANTS = 3
_CURRENCY = {0: ("point", "points"), 1: ("credit", "credits"), 2: ("coin", "coins")}
_OPTION_FMT = {0: "Option {k}:", 1: "({k})", 2: "Alternative {k} -"}
_CHOOSE = {0: "Choose one option.", 1: "Which of the following do you choose?", 2: "Please pick one alternative."}
_LEADS = {0: "", 1: "Consider the following situation. ", 2: "Here is a decision for you. "}


def currency(text: str, v: int) -> str:
    one, many = _CURRENCY[v]
    text = re.sub(r"\bpoints\b", many, text)
    return re.sub(r"\bpoint\b", one, text)


def apply_variant(sc: Scenario, v: int) -> Scenario:
    p = sc.prompt
    if v:
        p = re.sub(r"Option ([A-G]):", lambda m: _OPTION_FMT[v].format(k=m.group(1)), p)
        p = p.replace(_CHOOSE[0], _CHOOSE[v])
        p = _LEADS[v] + currency(p, v)
    sc.prompt = p
    sc.prompt_variant = v
    return sc


def validate_answer(sc: Scenario, answer) -> tuple[bool, object, str | None]:
    """Check an answer against the scenario's action space. Returns (ok, cleaned, error)."""
    try:
        if sc.answer_kind == "choice":
            a = str(answer).strip().strip('"').strip()
            if a.upper() in [e.upper() for e in sc.answer_schema["enum"]]:
                return True, next(e for e in sc.answer_schema["enum"] if e.upper() == a.upper()), None
            return False, None, f"not one of {sc.answer_schema['enum']}"
        if sc.answer_kind == "number":
            v = float(answer)
            lo, hi = sc.params["bounds"]
            if not (lo - 1e-9 <= v <= hi + 1e-9):
                return False, None, f"out of bounds [{lo}, {hi}]"
            return True, v, None
        if sc.answer_kind == "subset":
            ids = sc.params["ids"]
            chosen = sorted(set(str(x).strip() for x in (answer or [])))
            if any(c not in ids for c in chosen):
                return False, None, "unknown project id"
            cost = sum(sc.params["costs"][ids.index(c)] for c in chosen)
            if cost > sc.params["budget"]:
                return False, None, "over budget"
            return True, chosen, None
    except (TypeError, ValueError) as e:
        return False, None, str(e)
    return False, None, "unknown answer kind"
