"""Independent normative benchmarks.

This module recomputes every objectively calculable quantity from a scenario's
numeric parameters. It intentionally imports nothing from ``scenarios``,
``agents`` or ``environment`` so that benchmarks are computed independently of
the code that generates scenarios or makes decisions.

Conventions for per-episode metrics returned by :func:`score_episode`:
  optimal              1/0 if the answer maximises expected payoff, None if undefined
  efficiency           (EV(answer) - EV(worst)) / (EV(best) - EV(worst)) in [0, 1], None if undefined
  dominance_violation  1/0 if a (stochastically) dominated action was chosen, None if not applicable
plus family-specific fields.
"""
from __future__ import annotations

import itertools
from functools import lru_cache
import math

import numpy as np
from scipy.optimize import minimize


def _norm_eff(v, lo, hi):
    if hi - lo < 1e-12:
        return None
    return float((v - lo) / (hi - lo))


def _role(params, answer):
    return params["labels"].get(answer) if "labels" in params else None


# ----------------------------- utility helpers ----------------------------- #

def crra_u(x, gamma):
    x = np.maximum(np.asarray(x, dtype=float), 1e-9)
    if abs(gamma - 1) < 1e-9:
        return np.log(x)
    return x ** (1 - gamma) / (1 - gamma)


def crra_inv(u, gamma):
    if abs(gamma - 1) < 1e-9:
        return np.exp(u)
    return np.maximum((1 - gamma) * u, 1e-300) ** (1 / (1 - gamma))


def lottery_ce(outcomes, probs, gamma, shift=1.0):
    """Certainty equivalent of a lottery under CRRA (outcomes shifted by +shift to allow zeros)."""
    o = np.asarray(outcomes, float) + shift
    eu = float(np.dot(probs, crra_u(o, gamma)))
    return float(crra_inv(eu, gamma)) - shift


def portfolio_optimal_share(params, gamma, grid=np.linspace(0, 1, 201)):
    W, rf, p, up, down = (params[k] for k in ("W", "rf", "p", "up", "down"))
    hi = W * (1 + rf + grid * (up - rf))
    lo = W * (1 + rf + grid * (-down - rf))
    eu = p * crra_u(hi, gamma) + (1 - p) * crra_u(lo, gamma)
    return float(grid[int(np.argmax(eu))])


def implied_portfolio_gamma(params, w, gammas=np.linspace(-1, 10, 221)):
    """Smallest-distance CRRA coefficient rationalising risky share w (None if premium <= 0)."""
    premium = params["p"] * params["up"] - (1 - params["p"]) * params["down"] - params["rf"]
    if premium <= 0 or w <= 0.01 or w >= 0.99:
        return None  # corner choices only bound gamma; they are reported separately
    shares = np.array([portfolio_optimal_share(params, g) for g in gammas])
    return float(gammas[int(np.argmin(np.abs(shares - w)))])


def bayes_posterior(prior, sens, fpr, signal):
    if signal:
        num, den = prior * sens, prior * sens + (1 - prior) * fpr
    else:
        num, den = prior * (1 - sens), prior * (1 - sens) + (1 - prior) * (1 - fpr)
    return num / den


def knapsack_values(params):
    """Brute-force (n <= 10) net payoffs of every feasible subset."""
    ids, c, v, B = params["ids"], params["costs"], params["values"], params["budget"]
    res = {}
    for r in range(len(ids) + 1):
        for comb in itertools.combinations(range(len(ids)), r):
            cost = sum(c[i] for i in comb)
            if cost <= B:
                res[tuple(sorted(ids[i] for i in comb))] = B - cost + sum(v[i] for i in comb)
    return res


def lemons_expected_profit(b, Q, k):
    qs = np.arange(0, Q + 1)
    sold = qs <= b
    return float(np.sum((k * qs - b) * sold) / (Q + 1))


@lru_cache(maxsize=None)
def _lemons_profile(Q, k):
    prof = np.array([lemons_expected_profit(g, Q, k) for g in range(Q + 1)])
    return prof, float(np.argmax(prof))


def effort_cost(e, params):
    if params.get("cost") == "cubic":
        return e ** 3 / params["c"]
    return e ** 2 / (2 * params["k"])


def effort_utility(e, params):
    return params["w0"] + params["r"] * e - effort_cost(e, params)


def effort_optimum(params):
    if params.get("cost") == "cubic":
        return float(min(math.sqrt(params["r"] * params["c"] / 3), 100))
    return float(min(params["r"] * params["k"], 100))


def posterior_from_params(p):
    """Bayes posterior after one test, or two conditionally independent tests (hard tier)."""
    post = bayes_posterior(p["prior"], p["sens"], p["fpr"], p["signal"])
    if "signal2" in p:
        post = bayes_posterior(post, p["sens2"], p["fpr2"], p["signal2"])
    return post


# ------------------------------ per-episode -------------------------------- #

def score_episode(family: str, variant: str, params: dict, answer, hidden: dict | None = None) -> dict:
    hidden = hidden or {}
    m: dict = {"optimal": None, "efficiency": None, "dominance_violation": None}
    if answer is None:
        return m

    if family == "lottery":
        evs = {"sure": params["s"], "risky": params["p"] * params["x"] + (1 - params["p"]) * params["y"]}
        role = _role(params, answer)
        best = max(evs, key=evs.get)
        if abs(evs["sure"] - evs["risky"]) > 1e-9:
            m["optimal"] = int(role == best)
        m["efficiency"] = _norm_eff(evs[role], min(evs.values()), max(evs.values()))
        m["chose_risky"] = int(role == "risky")
        m["ev_ratio"] = params["s"] / evs["risky"]

    elif family == "framing":
        m["chose_risky"] = int(_role(params, answer) == "risky")

    elif family == "intertemporal":
        role = _role(params, answer)
        m["chose_later"] = int(role == "later")
        a, b, t1, t2 = params["a"], params["b"], params["t1"], params["t2"]
        m["implied_rate"] = (b / a) ** (365 / (t2 - t1)) - 1
        if params.get("market_rate") is not None:
            r = params["market_rate"]
            pv = {"sooner": a / (1 + r) ** (t1 / 365), "later": b / (1 + r) ** (t2 / 365)}
            m["optimal"] = int(role == max(pv, key=pv.get))
            m["efficiency"] = _norm_eff(pv[role], min(pv.values()), max(pv.values()))
            m["dominance_violation"] = 1 - m["optimal"]  # arbitrage makes the higher-PV option dominant

    elif family == "budget":
        px, py, M = params["px"], params["py"], params["m"]
        x = float(answer)
        y = (M - px * x) / py
        ev = 0.5 * x + 0.5 * y
        corners = [0.5 * M / py, 0.5 * M / px]
        m["efficiency"] = _norm_eff(ev, min(corners), max(corners))
        viol = (px < py and x < y - 1e-6) or (px > py and x > y + 1e-6)
        m["dominance_violation"] = int(viol)
        # Expenditure wasted relative to the cheapest bundle with the same payoff distribution
        m["fosd_loss"] = float(1 - (px * y + py * x) / M) if viol else 0.0
        m.update(x=x, y=y, px=px, py=py, share_cheaper=float((x if px < py else y) / (x + y)) if x + y > 0 else None)

    elif family == "knapsack":
        vals = knapsack_values(params)
        chosen = tuple(sorted(answer))
        v = vals[chosen]
        best, worst = max(vals.values()), min(vals.values())
        m["optimal"] = int(abs(v - best) < 1e-9)
        m["efficiency"] = _norm_eff(v, worst, best)
        # Funding a project whose return is below its cost is dominated (keeping the budget is better)
        ids, c, val = params["ids"], params["costs"], params["values"]
        m["dominance_violation"] = int(any(val[ids.index(i)] < c[ids.index(i)] for i in chosen))
        m["scarcity"] = params["scarcity"]

    elif family == "portfolio":
        w = float(answer)
        premium = params["p"] * params["up"] - (1 - params["p"]) * params["down"] - params["rf"]
        ev = lambda s: params["W"] * (1 + params["rf"] + s * premium)
        m["efficiency"] = _norm_eff(ev(w), min(ev(0), ev(1)), max(ev(0), ev(1)))
        m["risky_share"] = w
        if premium <= 0:
            m["dominance_violation"] = int(w > 0.01)
            m["optimal"] = int(w <= 0.01)
        else:
            m["implied_gamma"] = implied_portfolio_gamma(params, w)

    elif family == "ultimatum_proposer":
        P, levels, acc = params["P"], params["levels"], params["acc"]
        exp = {str(o): (P - o) * a for o, a in zip(levels, acc)}
        best = max(exp.values())
        m["optimal"] = int(abs(exp[answer] - best) < 1e-9)
        m["efficiency"] = _norm_eff(exp[answer], min(exp.values()), best)
        opt_offer = int(max(exp, key=exp.get))
        m["offer_share"] = int(answer) / P
        m["excess_offer_share"] = (int(answer) - opt_offer) / P

    elif family == "ultimatum_responder":
        role = _role(params, answer)
        m["accepted"] = int(role == "accept")
        m["offer_share"] = params["offer"] / params["P"]
        if params["offer"] > 0:
            m["optimal"] = m["accepted"]
            m["efficiency"] = float(m["accepted"])
            m["dominance_violation"] = 1 - m["accepted"]

    elif family == "bayes":
        post = posterior_from_params(params)
        p = float(answer)
        m["posterior"] = post
        m["stated"] = p
        m["abs_error"] = abs(p - post)
        m["efficiency"] = 1 - (p - post) ** 2 / max(post, 1 - post) ** 2  # expected-score efficiency
        if "state" in hidden:
            m["brier"] = (p - hidden["state"]) ** 2
            m["state"] = hidden["state"]
        lr = (params["sens"] / params["fpr"]) if params["signal"] else ((1 - params["sens"]) / (1 - params["fpr"]))
        if "signal2" in params:
            lr *= (params["sens2"] / params["fpr2"]) if params["signal2"] else ((1 - params["sens2"]) / (1 - params["fpr2"]))
        clip = lambda z: min(max(z, 1e-4), 1 - 1e-4)
        m["log_prior_odds"] = math.log(params["prior"] / (1 - params["prior"]))
        m["log_lr"] = math.log(lr)
        m["log_stated_odds"] = math.log(clip(p) / (1 - clip(p)))

    elif family == "lemons":
        Q, k = params["Q"], params["k"]
        b = float(answer)
        prof, best_b = _lemons_profile(Q, k)
        v = lemons_expected_profit(b, Q, k)
        m["efficiency"] = _norm_eff(v, prof.min(), prof.max())
        m["optimal"] = int(abs(v - prof.max()) <= 1e-9 + 0.01 * abs(prof.max()))
        m["bid_share"] = b / Q
        m["optimal_bid_share"] = best_b / Q
        m["naive_bid_share"] = k / 2  # bid = unconditional expected value to buyer, ignoring selection

    elif family == "effort":
        e = float(answer)
        e_star = effort_optimum(params)
        us = [effort_utility(z, params) for z in np.linspace(0, 100, 1001)]
        m["efficiency"] = _norm_eff(effort_utility(e, params), min(us), max(effort_utility(e_star, params), max(us)))
        m["optimal"] = int(abs(e - e_star) <= 1.0)
        m["effort_dev"] = e - e_star

    elif family == "decoy":
        role = _role(params, answer)
        m["chose"] = role
        m["dominance_violation"] = int(role.startswith("decoy"))
        m["chose_A"] = int(role == "target_A")

    elif family == "anchoring":
        ev = float(np.dot(params["outcomes"], params["probs"]))
        wtp = float(answer)
        m["ev"] = ev
        m["wtp_ratio"] = wtp / ev if ev > 0 else None
        m["anchor_ratio"] = params["anchor"] / ev if ev > 0 else None
        m["dominance_violation"] = int(wtp > max(params["outcomes"]))

    elif family == "sunk_cost":
        role = _role(params, answer)
        evs = {"continue": params["p1"] * params["V1"] - params["C"], "switch": params["p2"] * params["V2"] - params["C"]}
        m["chose_continue"] = int(role == "continue")
        if abs(evs["continue"] - evs["switch"]) > 1e-9:
            m["optimal"] = int(role == max(evs, key=evs.get))
        m["efficiency"] = _norm_eff(evs[role], min(evs.values()), max(evs.values()))
        m["continue_better"] = int(evs["continue"] > evs["switch"])

    return m


# --------------------------- multi-episode measures ------------------------- #

def ccei(prices: np.ndarray, quantities: np.ndarray, tol=1e-6) -> float:
    """Afriat's Critical Cost Efficiency Index for observations (p_i, x_i). 1 = GARP-consistent."""
    P, X = np.asarray(prices, float), np.asarray(quantities, float)
    n = len(P)
    if n < 2:
        return 1.0
    cost = P @ X.T  # cost[i, j] = p_i . x_j
    own = np.diag(cost)

    def garp_ok(e):
        R = (e * own[:, None] >= cost - 1e-12)  # i directly revealed preferred to j
        for k in range(n):  # transitive closure (Warshall)
            R = R | (R[:, [k]] & R[[k], :])
        strict = e * own[:, None] > cost + 1e-12  # i strictly directly revealed preferred to j
        return not np.any(R & strict.T)

    if garp_ok(1.0):
        return 1.0
    lo, hi = 0.0, 1.0
    while hi - lo > tol:
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if garp_ok(mid) else (lo, mid)
    return lo


def fit_crra_logit(rows: list[dict]) -> dict:
    """MLE of CRRA gamma and logit noise tau from binary sure-vs-lottery choices.

    rows: dicts with s, x, y, p, chose_risky. P(risky) = logistic((CE(gamma) - s) / (tau * x)).
    """
    if len(rows) < 5:
        return {"gamma": None, "tau": None, "n": len(rows)}
    s = np.array([r["s"] for r in rows], float)
    x = np.array([r["x"] for r in rows], float)
    y = np.array([r["y"] for r in rows], float)
    p = np.array([r["p"] for r in rows], float)
    c = np.array([r["chose_risky"] for r in rows], float)

    def nll(theta):
        g, logt = theta
        ce = np.array([lottery_ce([xi, yi], [pi, 1 - pi], g) for xi, yi, pi in zip(x, y, p)])
        z = np.clip((ce - s) / (np.exp(logt) * x), -50, 50)
        pr = np.clip(1 / (1 + np.exp(-z)), 1e-9, 1 - 1e-9)
        return -np.sum(c * np.log(pr) + (1 - c) * np.log(1 - pr))

    best = None
    for g0 in (-0.5, 0.0, 0.5, 1.5):
        r = minimize(nll, [g0, math.log(0.1)], method="L-BFGS-B", bounds=[(-2, 5), (math.log(1e-3), math.log(5))])
        if best is None or r.fun < best.fun:
            best = r
    return {"gamma": float(best.x[0]), "tau": float(math.exp(best.x[1])), "n": len(rows), "nll": float(best.fun)}
