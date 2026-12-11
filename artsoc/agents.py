"""Local decision-makers. Nothing here calls any external service.

Decision sources (every logged record carries one):
  rule_baseline      fixed rules: RandomAgent, EVMaximizer, HeuristicAgent
  local_model_agent  ParametricAgent: a mathematical behavioural model (CRRA utility,
                     logit noise, reference dependence, quasi-hyperbolic discounting,
                     Grether-style belief updating, anchoring, decoy and sunk-cost
                     terms) plus a payoff-driven learning mechanism
  claude_manual      a real Claude decision pasted in by a person (see manual.py)

The ParametricAgent chooses, per decision, between two procedures:
  'intuitive'    the biased behavioural model with its parameters theta
  'deliberative' a noisy implementation of the normative benchmark
The probability of deliberating is a softmax over procedure values q[family][proc],
which the learning mechanism of each condition updates (see conditions.py).
This makes "learning" an explicit, inspectable mechanism, not a curve fitted after the fact.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field

import numpy as np

from . import normative as nv
from .scenarios import Scenario

PROCS = ("intuitive", "deliberative")


def _softmax_pick(rng, labels, utils, tau):
    u = np.asarray(utils, float) / max(tau, 1e-9)
    u = np.exp(u - u.max())
    return labels[int(rng.choice(len(labels), p=u / u.sum()))]


def _role_to_label(params, role):
    return next(k for k, v in params["labels"].items() if v == role)


def payoff_scale(sc: Scenario) -> float:
    """Upper bound on the payoff magnitude, used to normalise rewards for learning."""
    p, f = sc.params, sc.family
    return float({
        "lottery": lambda: p["x"], "framing": lambda: p["E"] + p["G"], "intertemporal": lambda: p["b"],
        "budget": lambda: p["m"] / min(p["px"], p["py"]),
        "knapsack": lambda: p["budget"] + sum(p["values"]), "portfolio": lambda: p["W"] * (1 + p["up"]),
        "ultimatum_proposer": lambda: p["P"], "ultimatum_responder": lambda: p["P"], "bayes": lambda: 100,
        "lemons": lambda: p["Q"] * p["k"], "effort": lambda: p["w0"] + p["r"] * 100 + 1,
        "sunk_cost": lambda: max(p["V1"], p["V2"]),
    }.get(f, lambda: 1.0)())


# ------------------------------- baselines --------------------------------- #

class RandomAgent:
    source = "rule_baseline"
    name = "random"

    def __init__(self, seed):
        self.rng = np.random.default_rng(seed)

    def decide(self, sc: Scenario, info: dict):
        k, p = sc.answer_kind, sc.params
        if k == "choice":
            return str(self.rng.choice(sc.answer_schema["enum"])), {}
        if k == "number":
            lo, hi = p["bounds"]
            return float(self.rng.uniform(lo, hi)), {}
        # random feasible subset: random order, add while affordable
        chosen, spent = [], 0
        for i in self.rng.permutation(len(p["ids"])):
            if self.rng.random() < 0.5 and spent + p["costs"][i] <= p["budget"]:
                chosen.append(p["ids"][i])
                spent += p["costs"][i]
        return chosen, {}


class EVMaximizer:
    """Risk-neutral expected-payoff maximiser. Upper-bound baseline: it shares the normative
    maths by construction, so its rationality scores are 1 wherever EV defines the optimum."""
    source = "rule_baseline"
    name = "ev_maximizer"

    def __init__(self, seed):
        self.rng = np.random.default_rng(seed)

    def decide(self, sc: Scenario, info: dict):
        return normative_action(sc, self.rng, gamma=0.0), {}


class HeuristicAgent:
    """Simple, commonly documented human-like rules of thumb."""
    source = "rule_baseline"
    name = "heuristic"

    def __init__(self, seed):
        self.rng = np.random.default_rng(seed)

    def decide(self, sc: Scenario, info: dict):
        p, f = sc.params, sc.family
        if f in ("lottery", "framing"):
            return _role_to_label(p, "sure"), {}                    # certainty preference
        if f == "intertemporal":
            return _role_to_label(p, "sooner"), {}                  # immediacy
        if f == "budget":
            return float(p["m"] / (p["px"] + p["py"])), {}          # equal quantities (safe bundle)
        if f == "knapsack":                                         # fund biggest returns first
            chosen, spent = [], 0
            for i in np.argsort(p["values"])[::-1]:
                if spent + p["costs"][i] <= p["budget"]:
                    chosen.append(p["ids"][i]); spent += p["costs"][i]
            return chosen, {}
        if f == "portfolio":
            return 0.5, {}                                          # 1/N
        if f == "ultimatum_proposer":
            return str(min(p["levels"], key=lambda o: abs(o - p["P"] / 2))), {}  # equal split
        if f == "ultimatum_responder":
            return _role_to_label(p, "accept" if p["offer"] >= 0.3 * p["P"] else "reject"), {}
        if f == "bayes":
            return float(p["sens"] if p["signal"] else 1 - p["sens"]), {}  # base-rate neglect
        if f == "lemons":
            return float(min(p["Q"], p["k"] * p["Q"] / 2)), {}      # naive expected value
        if f == "effort":
            return 50.0, {}
        if f == "decoy":
            return _role_to_label(p, "target_A"), {}                # buy quality
        if f == "anchoring":
            return float(np.dot(p["outcomes"], p["probs"])), {}
        if f == "sunk_cost":
            return _role_to_label(p, "continue" if p["sunk"] > 0 else "switch"), {}
        raise ValueError(f)


def normative_action(sc: Scenario, rng, gamma=0.0):
    """Benchmark action. gamma != 0 gives the CRRA-optimal action where EV is not the only standard."""
    p, f = sc.params, sc.family
    if f == "lottery":
        ce = nv.lottery_ce([p["x"], p["y"]], [p["p"], 1 - p["p"]], gamma)
        return _role_to_label(p, "risky" if ce > p["s"] else "sure")
    if f == "framing":
        ce = nv.lottery_ce([p["E"] + p["G"], p["E"]], [p["p"], 1 - p["p"]], gamma)
        return _role_to_label(p, "risky" if ce > p["E"] + p["g"] else "sure")
    if f == "intertemporal":
        r = p["market_rate"] if p["market_rate"] is not None else 0.10
        pv_s, pv_l = p["a"] / (1 + r) ** (p["t1"] / 365), p["b"] / (1 + r) ** (p["t2"] / 365)
        return _role_to_label(p, "later" if pv_l > pv_s else "sooner")
    if f == "budget":
        if abs(gamma) < 1e-9:
            return float(p["m"] / p["px"]) if p["px"] < p["py"] else 0.0
        g = max(gamma, 0.05)
        return float(p["m"] / (p["px"] + p["py"] * (p["px"] / p["py"]) ** (1 / g)))
    if f == "knapsack":
        vals = nv.knapsack_values(p)
        return list(max(vals, key=vals.get))
    if f == "portfolio":
        return float(nv.portfolio_optimal_share(p, gamma) if gamma > 0 else
                     (1.0 if p["p"] * p["up"] - (1 - p["p"]) * p["down"] > p["rf"] else 0.0))
    if f == "ultimatum_proposer":
        return str(max(zip(p["levels"], p["acc"]), key=lambda t: (p["P"] - t[0]) * t[1])[0])
    if f == "ultimatum_responder":
        return _role_to_label(p, "accept")
    if f == "bayes":
        return float(nv.bayes_posterior(p["prior"], p["sens"], p["fpr"], p["signal"]))
    if f == "lemons":
        return float(nv._lemons_profile(p["Q"], p["k"])[1])
    if f == "effort":
        return float(min(p["r"] * p["k"], 100))
    if f == "decoy":
        # undominated option with the better quality-per-price (a deterministic, context-free rule)
        cands = {r: v for r, v in p["products"].items() if not r.startswith("decoy")}
        return _role_to_label(p, max(cands, key=lambda r: cands[r][0] - 0.5 * cands[r][1]))
    if f == "anchoring":
        return float(nv.lottery_ce(p["outcomes"], p["probs"], gamma))
    if f == "sunk_cost":
        ev_c, ev_s = p["p1"] * p["V1"], p["p2"] * p["V2"]
        return _role_to_label(p, "continue" if ev_c > ev_s else "switch")
    raise ValueError(f)


# --------------------------- parametric agent ------------------------------- #

@dataclass
class Theta:
    gamma: float = 0.5          # CRRA risk aversion
    tau: float = 0.08           # logit noise (in units of the option scale)
    frame: float = 0.10         # reference dependence: risk seeking in losses / aversion in gains
    beta: float = 0.85          # present bias
    delta: float = 0.80         # annual exponential discount factor
    anchor_w: float = 0.25      # weight on an irrelevant anchor
    decoy_w: float = 0.10       # boost to the option that dominates a decoy
    sunk_w: float = 0.10        # pull toward continuing after sunk spending
    w_prior: float = 0.5        # Grether weight on prior odds (1 = Bayesian)
    w_lr: float = 0.9           # Grether weight on likelihood ratio
    fairness: float = 0.3       # proposer weight on the responder's share
    reject_thr: float = 0.2     # responder minimum acceptable share
    position: float = 0.02      # bonus for the option labelled 'A'
    price_sens: float = 0.6     # decoy task: quality vs price trade-off
    num_noise: float = 0.10     # multiplicative noise on numeric answers

    @staticmethod
    def sample(rng) -> "Theta":
        """Draw a heterogeneous population member."""
        clip = lambda v, lo, hi: float(min(max(v, lo), hi))
        return Theta(
            gamma=clip(rng.normal(0.5, 0.35), -0.5, 2.5), tau=clip(rng.lognormal(math.log(0.08), 0.4), 0.01, 0.5),
            frame=clip(rng.normal(0.1, 0.05), -0.1, 0.3), beta=clip(rng.normal(0.85, 0.08), 0.5, 1.0),
            delta=clip(rng.normal(0.8, 0.1), 0.4, 1.0), anchor_w=clip(rng.normal(0.25, 0.1), 0, 0.7),
            decoy_w=clip(rng.normal(0.1, 0.05), 0, 0.3), sunk_w=clip(rng.normal(0.1, 0.05), 0, 0.3),
            w_prior=clip(rng.normal(0.5, 0.15), 0, 1.2), w_lr=clip(rng.normal(0.9, 0.15), 0.3, 1.5),
            fairness=clip(rng.normal(0.3, 0.15), 0, 1), reject_thr=clip(rng.normal(0.2, 0.08), 0, 0.5),
            position=clip(rng.normal(0.02, 0.01), 0, 0.06), price_sens=clip(rng.normal(0.6, 0.15), 0.2, 1.2),
            num_noise=clip(rng.lognormal(math.log(0.1), 0.3), 0.02, 0.4))


@dataclass
class ParametricAgent:
    seed: int
    theta: Theta = None
    p_deliberate0: float = 0.3      # prior probability of the deliberative procedure
    choice_temp: float = 0.15       # softmax temperature over procedure values
    deliberate_eps: float = 0.03    # tremble of the deliberative procedure
    source: str = "local_model_agent"
    name: str = "parametric"
    rng: np.random.Generator = field(init=False)

    def __post_init__(self):
        self.rng = np.random.default_rng(self.seed)
        if self.theta is None:
            self.theta = Theta.sample(self.rng)

    def prior_q(self):
        # Optimistic initial values (1.0 = best possible normalised reward) drive exploration;
        # the offset reproduces p_deliberate0 under the softmax before any experience.
        d = self.choice_temp * math.log(self.p_deliberate0 / (1 - self.p_deliberate0))
        return {"intuitive": 1.0, "deliberative": 1.0 + d}

    def p_deliberate(self, q):
        z = (q["deliberative"] - q["intuitive"]) / self.choice_temp
        return 1 / (1 + math.exp(-max(min(z, 50), -50)))

    def decide(self, sc: Scenario, info: dict):
        q = info.get("procedure_values", {}).get(sc.family) or self.prior_q()
        proc = "deliberative" if self.rng.random() < self.p_deliberate(q) else "intuitive"
        if proc == "deliberative":
            if self.rng.random() < self.deliberate_eps:
                ans = RandomAgent(int(self.rng.integers(1 << 31))).decide(sc, {})[0]
            else:
                ans = normative_action(sc, self.rng, gamma=self.theta.gamma if sc.family in
                                       ("framing", "budget", "anchoring") else 0.0)
        else:
            ans = self.intuitive(sc)
        return ans, {"procedure": proc, "p_deliberate": round(self.p_deliberate(q), 4)}

    # -- the behavioural model -- #
    def intuitive(self, sc: Scenario):
        t, p, f, rng = self.theta, sc.params, sc.family, self.rng
        labels = list(p.get("labels", {}).keys())
        pos = lambda lab: t.position if lab == "A" else 0.0

        if f in ("lottery", "framing"):
            if f == "lottery":
                outs, s, scale = [p["x"], p["y"]], p["s"], p["x"]
                shift = 0.0
            else:
                outs, s, scale = [p["E"] + p["G"], p["E"]], p["E"] + p["g"], p["G"]
                shift = t.frame if p["frame"] == "loss" else -t.frame
            ce = nv.lottery_ce(outs, [p["p"], 1 - p["p"]], t.gamma)
            u = {"sure": 0.0, "risky": (ce - s) / scale + shift}
            return _softmax_pick(rng, labels, [u[p["labels"][l]] + pos(l) for l in labels], t.tau)
        if f == "intertemporal":
            def val(amt, days):
                return amt * (t.beta if days > 0 else 1.0) * t.delta ** (days / 365)
            u = {"sooner": val(p["a"], p["t1"]), "later": val(p["b"], p["t2"])}
            return _softmax_pick(rng, labels, [u[p["labels"][l]] / p["b"] + pos(l) for l in labels], t.tau)
        if f == "budget":
            x = normative_action(sc, rng, gamma=max(t.gamma, 0.05)) * rng.lognormal(0, t.num_noise)
            return float(min(max(x, 0), p["m"] / p["px"]))
        if f == "knapsack":
            chosen, spent = [], 0
            for i in np.argsort(np.array(p["values"]) + rng.normal(0, 10, len(p["values"])))[::-1]:
                losing = p["values"][i] < p["costs"][i]
                if spent + p["costs"][i] <= p["budget"] and (not losing or rng.random() < 0.3):
                    chosen.append(p["ids"][i]); spent += p["costs"][i]
            return chosen
        if f == "portfolio":
            w = nv.portfolio_optimal_share(p, max(t.gamma, 0.05))
            w = 0.5 * w + 0.5 * 0.5 if rng.random() < 0.3 else w  # partial 1/N pull
            return float(min(max(w + rng.normal(0, t.num_noise), 0), 1))
        if f == "ultimatum_proposer":
            u = [((p["P"] - o) * a + t.fairness * o) / p["P"] for o, a in zip(p["levels"], p["acc"])]
            return _softmax_pick(rng, [str(o) for o in p["levels"]], u, t.tau)
        if f == "ultimatum_responder":
            thr = t.reject_thr * (0.3 if p["source"] == "random" else 1.0)
            share = p["offer"] / p["P"]
            u = {"accept": share - thr, "reject": 0.0}
            return _softmax_pick(rng, labels, [u[p["labels"][l]] + pos(l) for l in labels], t.tau)
        if f == "bayes":
            post = nv.bayes_posterior(p["prior"], p["sens"], p["fpr"], p["signal"])
            lpo = math.log(p["prior"] / (1 - p["prior"]))
            llr = math.log(post / (1 - post)) - lpo
            z = t.w_prior * lpo + t.w_lr * llr + rng.normal(0, 0.3)
            return float(1 / (1 + math.exp(-z)))
        if f == "lemons":
            naive = min(p["Q"], p["k"] * p["Q"] / 2)
            return float(min(max(naive * rng.lognormal(0, t.num_noise), 0), p["Q"]))
        if f == "effort":
            e = 0.8 * min(p["r"] * p["k"], 100) + 0.2 * 50
            return float(min(max(e * rng.lognormal(0, t.num_noise), 0), 100))
        if f == "decoy":
            prods = p["products"]
            u = {}
            for r, (q, price) in prods.items():
                u[r] = (q - t.price_sens * price) / 100
                if r.startswith("decoy"):
                    u[r] -= 0.15
            for r in prods:
                if r.startswith("decoy"):
                    u["target_" + r[-1]] += t.decoy_w
            return _softmax_pick(rng, labels, [u[p["labels"][l]] + pos(l) for l in labels], t.tau)
        if f == "anchoring":
            ce = nv.lottery_ce(p["outcomes"], p["probs"], t.gamma)
            v = (1 - t.anchor_w) * ce + t.anchor_w * p["anchor"]
            return float(min(max(v * rng.lognormal(0, t.num_noise), 0), max(p["outcomes"])))
        if f == "sunk_cost":
            ev_c, ev_s = p["p1"] * p["V1"], p["p2"] * p["V2"]
            u = {"continue": (ev_c - ev_s) / max(ev_c, ev_s) + (t.sunk_w if p["sunk"] > 0 else 0), "switch": 0.0}
            return _softmax_pick(rng, labels, [u[p["labels"][l]] + pos(l) for l in labels], t.tau)
        raise ValueError(f)


AGENT_TYPES = {"random": RandomAgent, "ev_maximizer": EVMaximizer, "heuristic": HeuristicAgent,
               "parametric": ParametricAgent}


def make_agent(kind: str, seed: int):
    return AGENT_TYPES[kind](seed)


class AuthoredAgent:
    """Runs a decision strategy that Claude wrote (e.g. in a Claude Pro chat) as local code.

    The file must define ``decide(scenario: dict, info: dict) -> answer``. ``scenario`` is the
    Scenario as a dict (prompt, params, answer_kind, answer_schema); ``info`` is the condition's
    info_state. Records are labelled decision_source='authored_strategy': they are simulations
    of a Claude-written policy, not live Claude decisions. Only load files you have read.
    """
    source = "authored_strategy"

    def __init__(self, path: str, seed: int = 0):
        import importlib.util
        spec = importlib.util.spec_from_file_location(f"authored_{abs(hash(path))}", path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        self._decide = mod.decide
        self.name = "authored:" + path
        self.rng = np.random.default_rng(seed)

    def decide(self, sc: Scenario, info: dict):
        return self._decide(sc.to_dict(), info), {}


def make_agent(kind: str, seed: int):  # noqa: F811  (extends the definition above)
    if kind.startswith("authored:"):
        return AuthoredAgent(kind.split(":", 1)[1], seed)
    return AGENT_TYPES[kind](seed)
