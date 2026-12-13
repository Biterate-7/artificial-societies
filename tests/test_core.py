import ast
import hashlib
import json
from dataclasses import replace
from pathlib import Path

import numpy as np
import pytest

from artsoc import manual
from artsoc import normative as nv
from artsoc.agents import EVMaximizer, ParametricAgent, Theta, make_agent
from artsoc.evaluate import agent_summary, condition_contrasts, learning_curves, load, score
from artsoc.runner import RunConfig, build_schedule, run
from artsoc.scenarios import FAMILIES, generate, validate_answer

PKG = Path(__file__).resolve().parents[1] / "artsoc"


# ------------------------------ normative ---------------------------------- #

def test_bayes_posterior():
    assert nv.bayes_posterior(0.01, 0.9, 0.1, 1) == pytest.approx(0.009 / (0.009 + 0.099))


def test_lemons_optimum_is_zero_below_k2_and_Q_above():
    prof, b = nv._lemons_profile(100, 1.5)
    assert b == 0 and prof.max() == pytest.approx(0)
    assert nv._lemons_profile(100, 2.5)[1] == 100


def test_knapsack_bruteforce():
    p = dict(ids=["P1", "P2", "P3"], costs=[10, 20, 30], values=[15, 50, 20], budget=30)
    vals = nv.knapsack_values(p)
    assert max(vals, key=vals.get) == ("P1", "P2")


def test_ccei():
    P = np.array([[1, 2], [2, 1]])
    assert nv.ccei(P, np.array([[10, 1], [1, 10]])) == 1.0          # consistent
    assert nv.ccei(P, np.array([[1, 10], [10, 1]])) < 1.0           # each bundle cheaper at other's prices


def test_crra_recovery():
    """A pure-intuitive agent with known gamma: the logit MLE should recover it."""
    rng = np.random.default_rng(0)
    th = Theta(gamma=0.8, tau=0.05, position=0.0)
    ag = ParametricAgent(seed=1, theta=th, p_deliberate0=1e-6)
    rows = []
    for i in range(600):
        sc = generate("lottery", rng, f"x{i}")[0]
        a, _ = ag.decide(sc, {})
        rows.append({**sc.params, "chose_risky": int(sc.params["labels"][a] == "risky")})
    fit = nv.fit_crra_logit(rows)
    assert abs(fit["gamma"] - 0.8) < 0.2


# ------------------------------ scenarios ---------------------------------- #

@pytest.mark.parametrize("fam", FAMILIES)
def test_generators_and_benchmark_action_valid(fam):
    rng = np.random.default_rng(1)
    for k in range(30):
        for sc in generate(fam, rng, f"t{k}"):
            for key in sc.hidden:
                assert key not in sc.params
            a = EVMaximizer(0).decide(sc, {})[0]
            ok, _, err = validate_answer(sc, a)
            assert ok, (fam, err)


def test_framing_pair_has_identical_final_outcomes():
    sc_g, sc_l = generate("framing", np.random.default_rng(3), "f")
    pg, pl = sc_g.params, sc_l.params
    assert pg["E"] + pg["g"] == (pl["E"] + pl["G"]) - (pl["G"] - pl["g"])


def test_validate_rejects_bad_answers():
    sc = generate("knapsack", np.random.default_rng(2), "k")[0]
    assert not validate_answer(sc, sc.params["ids"])[0] or sum(sc.params["costs"]) <= sc.params["budget"]
    assert not validate_answer(sc, ["P99"])[0]


def test_normative_is_independent():
    tree = ast.parse((PKG / "normative.py").read_text())
    mods = {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)} | \
           {a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names}
    assert not any(m and any(x in m for x in ("scenarios", "agents", "environment", "runner")) for m in mods)


def test_no_network_clients_imported():
    for f in PKG.glob("*.py"):
        src = f.read_text()
        for bad in ("import anthropic", "import requests", "import httpx", "urllib.request"):
            assert bad not in src, (f.name, bad)


# -------------------------------- runner ----------------------------------- #

def _small(tmp_path, **kw):
    cfg = RunConfig(run_id="t", n_slots=4, episodes_per_agent=20, out_dir=str(tmp_path), **kw)
    return run(cfg)


def test_deterministic(tmp_path):
    a = (_small(tmp_path / "a") / "episodes.jsonl").read_bytes()
    b = (_small(tmp_path / "b") / "episodes.jsonl").read_bytes()
    assert hashlib.sha256(a).digest() == hashlib.sha256(b).digest()


def test_paired_design_and_peer_timing(tmp_path):
    recs = [json.loads(l) for l in (_small(tmp_path) / "episodes.jsonl").read_text().splitlines()]
    by = {}
    for r in recs:
        by.setdefault((r["agent_kind"], r["slot"], r["t"]), set()).add(r["scenario"]["scenario_id"])
    assert all(len(v) == 1 for v in by.values())                   # same item in every condition
    t_of = {r["episode_id"]: r["t"] for r in recs}
    for r in recs:
        if r["condition"] == "D":
            assert all(p["t"] < r["t"] for p in r["info_state"]["peers"])
        if r["condition"] == "A":
            assert r["info_state"]["type"] == "stateless"
        assert r["data_class"] == "SIMULATED"


def test_schedule_has_repeats():
    s = build_schedule(0, 40, FAMILIES, 1, 0.1)
    assert sum(x.repeat_of is not None for x in s) >= 2


# ------------------------------- evaluator --------------------------------- #

def test_ev_maximizer_scores_one(tmp_path):
    p = _small(tmp_path, agent_kinds=["ev_maximizer", "random"])
    S = score(load(p / "episodes.jsonl"))
    ev = S[S["agent_kind"] == "ev_maximizer"]
    assert ev["optimal"].dropna().min() == 1
    assert ev["efficiency"].dropna().min() > 0.999
    rnd = S[S["agent_kind"] == "random"]
    assert rnd["efficiency"].mean() < ev["efficiency"].mean()


def test_evaluator_detects_known_learning(tmp_path):
    """Ground truth: with expert feedback, social learners (D) raise their internal deliberation
    probability. The evaluator, which never sees that internal state, should detect D > A."""
    cfg = RunConfig(run_id="l", n_slots=30, episodes_per_agent=40, agent_kinds=["parametric"],
                    feedback="ex_ante", out_dir=str(tmp_path))
    S = score(load(run(cfg) / "episodes.jsonl"))
    assert S[S.condition == "D"]["p_deliberate"].mean() > S[S.condition == "A"]["p_deliberate"].mean()
    c = condition_contrasts(agent_summary(S)).set_index("contrast")
    assert c.loc["D - A", "mean_diff"] > 0 and c.loc["D - A", "p_perm"] < 0.05


# -------------------------------- manual ----------------------------------- #

def test_manual_roundtrip(tmp_path):
    plan = manual.make_plan(str(tmp_path / "plan"), chats_per_condition=2, episodes=3, session_length=2)
    first = manual.next_item(plan)
    assert first["where"] == "NEW chat"
    manual.submit(plan, "Sure! ```json\n{\"answer\": \"zzz\", \"reason\": \"x\"}\n```")   # invalid -> abstention
    for _ in range(3 * 4 * 2 - 1):
        it = manual.next_item(plan)
        sc = it["scenario"]
        ans = (sc.answer_schema["enum"][0] if sc.answer_kind == "choice" else
               [] if sc.answer_kind == "subset" else sc.params["bounds"][0])
        manual.submit(plan, json.dumps({"answer": ans, "reason": "r", "memory": "m"}))
    assert manual.next_item(plan) is None
    recs = [json.loads(l) for l in (Path(plan) / "live_episodes.jsonl").read_text().splitlines()]
    assert recs[0]["abstained"] and all(r["data_class"] == "ACTUAL_CLAUDE" for r in recs)
    # live records use the same items and luck as local slot 0
    local = build_schedule(0, 3, FAMILIES, 20261211, 0.1)
    assert [r["scenario"]["scenario_id"] for r in recs if r["condition"] == "A" and r["slot"] == 0] == \
           [s.scenario_id for s in local]
    S = score(load(Path(plan) / "live_episodes.jsonl"))
    assert set(S["decision_source"]) == {"live_claude"}


def test_authored_template_loads():
    ag = make_agent("authored:" + str(PKG.parent / "strategies" / "TEMPLATE_authored_strategy.py"), 0)
    sc = generate("lottery", np.random.default_rng(0), "a")[0]
    assert ag.decide(sc, {})[0] in sc.answer_schema["enum"]
    assert ag.source == "authored_strategy"


# ------------------------------ v0.2 additions ------------------------------ #

import re as _re
from collections import Counter

from artsoc.scenarios import apply_variant


def test_budget_block_and_whole_pairs():
    s = build_schedule(3, 40, FAMILIES, 5, 0.1, budget_block=10)
    assert sum(x.family == "budget" for x in s) >= 10
    groups = {}
    for x in s:
        if x.pair_key and not x.repeat_of:
            groups.setdefault(x.pair_key, []).append(x)
    for g in groups.values():
        assert len({x.prompt_variant for x in g}) == 1          # pair members share wording
        assert len(g) in (2, 3)                                 # never truncated


def test_variants_balanced_and_preserve_numbers():
    s = build_schedule(0, 60, FAMILIES, 9, 0.0)
    c = Counter(x.prompt_variant for x in s)
    assert max(c.values()) - min(c.values()) <= 12
    rng = np.random.default_rng(4)
    for fam in FAMILIES:
        base = generate(fam, rng, "v")[0]
        nums = lambda t: sorted(_re.findall(r"\d+(?:\.\d+)?", t))
        for v in (1, 2):
            alt = apply_variant(generate(fam, np.random.default_rng(4 + hash(fam) % 100), "v")[0], v)
            ref = generate(fam, np.random.default_rng(4 + hash(fam) % 100), "v")[0]
            assert nums(alt.prompt) == nums(ref.prompt), fam
            assert alt.answer_schema == ref.answer_schema


def test_one_per_family_schedule():
    s = build_schedule(0, 14, FAMILIES, 1, 0.0, one_per_family=True)
    assert sorted(x.family for x in s) == sorted(FAMILIES)


def test_ccei_separates_random_from_consistent(tmp_path):
    cfg = RunConfig(run_id="g", n_slots=20, episodes_per_agent=40, agent_kinds=["random", "ev_maximizer"],
                    conditions=["A"], out_dir=str(tmp_path))
    S = score(load(run(cfg) / "episodes.jsonl"))
    from artsoc.evaluate import risk_and_consistency
    r = risk_and_consistency(S).set_index("agent_kind")
    assert r.loc["ev_maximizer", "mean_ccei"] == 1.0
    assert r.loc["random", "mean_ccei"] < 0.9


def test_phase0_packet(tmp_path):
    plan = manual.make_plan(str(tmp_path / "p0"), conditions=("A",), chats_per_condition=1, episodes=14,
                            repeat_fraction=0.0, one_per_family=True)
    text = manual.packet(plan).read_text()
    assert text.count("## Item ") == 14
    first = manual.next_item(plan)
    assert first["message"] in text            # packet order matches the submit order


def test_lottery_items_not_degenerate():
    rng = np.random.default_rng(0)
    for i in range(3000):
        p = generate("lottery", rng, "x")[0].params
        assert p["y"] + 0.02 * p["x"] < p["s"] < 0.98 * p["x"] + 1


def test_evaluate_runs_on_live_only(tmp_path):
    plan = manual.make_plan(str(tmp_path / "p"), conditions=("A",), chats_per_condition=1, episodes=4,
                            repeat_fraction=0.0, one_per_family=True)
    for _ in range(4):
        it = manual.next_item(plan)
        sc = it["scenario"]
        ans = (sc.answer_schema["enum"][0] if sc.answer_kind == "choice" else
               [] if sc.answer_kind == "subset" else sc.params["bounds"][0])
        manual.submit(plan, json.dumps({"answer": ans}))
    from artsoc.evaluate import evaluate
    evaluate(Path(plan) / "live_episodes.jsonl", tmp_path / "ev")
    assert "ACTUAL_CLAUDE" in (tmp_path / "ev" / "report.md").read_text()


# ------------------------------ v0.4 additions ------------------------------ #

from artsoc.scenarios import HARD_FAMILIES


@pytest.mark.parametrize("fam", HARD_FAMILIES)
def test_hard_items_valid_and_benchmark_optimal(fam):
    rng = np.random.default_rng(11)
    for k in range(40):
        for sc in generate(fam, rng, f"h{k}", hard=True):
            assert sc.difficulty == "hard"
            a = EVMaximizer(0).decide(sc, {})[0]
            ok, ans, err = validate_answer(sc, a)
            assert ok, err
            m = nv.score_episode(sc.family, sc.variant, sc.params, ans, sc.hidden)
            assert m["optimal"] in (None, 1)
            if m["efficiency"] is not None:
                assert m["efficiency"] > 0.999


def test_two_test_bayes_matches_joint_enumeration():
    p = dict(prior=0.15, sens=0.85, fpr=0.25, signal=1, sens2=0.7, fpr2=0.12, signal2=0)
    num = p["prior"] * p["sens"] * (1 - p["sens2"])
    den = num + (1 - p["prior"]) * p["fpr"] * (1 - p["fpr2"])
    assert nv.posterior_from_params(p) == pytest.approx(num / den)


def test_cubic_effort_optimum():
    p = dict(w0=0, r=1.5, c=4000, cost="cubic")
    grid = np.linspace(0, 100, 100001)
    assert nv.effort_optimum(p) == pytest.approx(grid[np.argmax([nv.effort_utility(e, p) for e in grid[::10]]) * 10], abs=0.05)


def test_mixed_difficulty_balanced():
    s = build_schedule(2, 60, FAMILIES, 3, 0.0, difficulty="mixed")
    cap = Counter(x.difficulty for x in s if x.family in HARD_FAMILIES)
    assert cap["hard"] > 0 and cap["standard"] > 0 and abs(cap["hard"] - cap["standard"]) <= 6
    assert all(x.difficulty == "standard" for x in s if x.family not in HARD_FAMILIES)


def test_response_format_factor(tmp_path):
    plan = manual.make_plan(str(tmp_path / "rf"), conditions=("A", "B"), chats_per_condition=2, episodes=4,
                            session_length=4, reason_factor="both")
    seen = {}
    for _ in range(16):
        it = manual.next_item(plan)
        seen.setdefault((it["condition"], it["chat"]), set()).add(it["response_format"])
        if it["response_format"] == "answer_only":
            assert '"reason"' not in it["message"] and "Give no explanation." in it["message"]
        manual.submit(plan, json.dumps({"answer": None}))
    assert seen[("A", 0)] == {"reason", "answer_only"}               # alternates within A chats
    assert all(len(v) == 1 for (c, _), v in seen.items() if c == "B")  # constant within a B conversation
    assert seen[("B", 0)] != seen[("B", 1)]
