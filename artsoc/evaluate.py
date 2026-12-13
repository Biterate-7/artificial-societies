"""Independent evaluation engine.

Reads only logged trajectories (scenario parameters, hidden environment state, answers,
realised payoffs) and recomputes every benchmark with ``normative.py``. It never uses an
agent's internal state (procedure, parameters) to score it.

Unit of inference: the agent (agents are clusters of correlated episodes). Condition
contrasts are paired by slot because slots share scenarios and luck across conditions.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

from . import normative as nv
from . import stats as st

ANCHOR_SPREAD = 1.7 - 0.3   # anchor multipliers used by the anchoring generator


def load(paths) -> pd.DataFrame:
    rows = []
    for p in ([paths] if isinstance(paths, (str, Path)) else paths):
        with open(p) as fh:
            rows.extend(json.loads(line) for line in fh if line.strip())
    return pd.DataFrame(rows)


def score(df: pd.DataFrame) -> pd.DataFrame:
    """Attach per-episode normative metrics. Abstentions (invalid/refused) get NaN metrics."""
    mets = []
    for _, r in df.iterrows():
        sc = r["scenario"]
        m = nv.score_episode(sc["family"], sc["variant"], sc["params"], r["answer"] if r["valid"] else None,
                             sc.get("hidden"))
        mets.append(m)
    M = pd.DataFrame(mets, index=df.index)
    M = M.drop(columns=[c for c in M.columns if c in df.columns])
    out = pd.concat([df, M], axis=1)
    out["pair_key"] = out["scenario"].map(lambda s: s.get("pair_key"))
    out["repeat_of"] = out["scenario"].map(lambda s: s.get("repeat_of"))
    out["scenario_id"] = out["scenario"].map(lambda s: s["scenario_id"])
    out["population"] = out["agent_kind"] + "|" + out["condition"]
    for c in ("optimal", "efficiency", "dominance_violation"):
        out[c] = pd.to_numeric(out[c], errors="coerce")
    return out


# ------------------------------ agent level -------------------------------- #

def agent_summary(S: pd.DataFrame, abstain_as_zero=False, exclude_families=()) -> pd.DataFrame:
    """Family-balanced agent-level indices (mean of family means)."""
    d = S[~S["family"].isin(exclude_families)].copy()
    if abstain_as_zero:
        d.loc[d["abstained"], "efficiency"] = 0.0
        d.loc[d["abstained"], "optimal"] = 0.0
    fam = d.groupby(["population", "agent_kind", "condition", "slot", "agent_id", "family"]).agg(
        efficiency=("efficiency", "mean"), optimal=("optimal", "mean"),
        dominance_violation=("dominance_violation", "mean"), r=("r", "mean"), abstained=("abstained", "mean"))
    ag = fam.groupby(level=[0, 1, 2, 3, 4]).mean().reset_index()
    return ag.rename(columns={"efficiency": "rationality_index", "optimal": "optimal_rate",
                              "dominance_violation": "dominance_rate", "r": "norm_payoff",
                              "abstained": "abstain_rate"})


def population_table(ag: pd.DataFrame, metrics=("rationality_index", "optimal_rate", "dominance_rate",
                                                  "norm_payoff", "abstain_rate")) -> pd.DataFrame:
    rows = []
    for (kind, cond), g in ag.groupby(["agent_kind", "condition"]):
        row = {"agent_kind": kind, "condition": cond, "n_agents": len(g)}
        for m in metrics:
            lo, hi = st.boot_ci(g[m].values)
            row[m] = g[m].mean()
            row[m + "_ci"] = f"[{lo:.3f}, {hi:.3f}]"
        rows.append(row)
    return pd.DataFrame(rows)


def condition_contrasts(ag: pd.DataFrame, metric="rationality_index", baseline="A") -> pd.DataFrame:
    """Paired (by slot) contrasts of each condition against the baseline, Holm-corrected per metric."""
    rows = []
    for kind, g in ag.groupby("agent_kind"):
        wide = g.pivot_table(index="slot", columns="condition", values=metric)
        if baseline not in wide:
            continue
        for c in wide.columns:
            if c == baseline:
                continue
            res = st.paired_test((wide[c] - wide[baseline]).values)
            rows.append({"agent_kind": kind, "contrast": f"{c} - {baseline}", "metric": metric, **res})
    out = pd.DataFrame(rows)
    return _holm_within(out, "agent_kind")


def _holm_within(df: pd.DataFrame, by: str) -> pd.DataFrame:
    """Holm adjustment within each population family of tests (e.g. per agent kind)."""
    if df.empty:
        return df
    df = df.copy()
    df["p_holm"] = np.nan
    for _, idx in df.groupby(by).groups.items():
        df.loc[idx, "p_holm"] = st.holm(df.loc[idx, "p_perm"].tolist())
    return df


# ------------------------------ learning ----------------------------------- #

def learning_curves(S: pd.DataFrame, n_bins=4) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Efficiency by episode-index bin, and per-agent OLS slopes (efficiency per 10 episodes)."""
    d = S.dropna(subset=["efficiency"]).copy()
    T = d["t"].max() + 1
    d["t_bin"] = (d["t"] * n_bins // T).astype(int)
    curve = d.groupby(["agent_kind", "condition", "t_bin"])["efficiency"].mean().unstack("t_bin").reset_index()
    slopes = []
    for (kind, cond, aid, slot), g in d.groupby(["agent_kind", "condition", "agent_id", "slot"]):
        if g["t"].nunique() < 5:
            continue
        # family fixed effects via demeaning removes composition differences over time
        y = g["efficiency"] - g.groupby("family")["efficiency"].transform("mean")
        b, _ = st.ols(g["t"].values / 10.0, y.values)
        slopes.append({"agent_kind": kind, "condition": cond, "agent_id": aid, "slot": slot, "slope": b[1]})
    sl = pd.DataFrame(slopes)
    if sl.empty:
        return curve, pd.DataFrame()
    rows = []
    for (kind, cond), g in sl.groupby(["agent_kind", "condition"]):
        res = st.paired_test(g["slope"].values)  # H0: mean slope = 0
        rows.append({"agent_kind": kind, "condition": cond, "mean_slope_per10": res["mean_diff"],
                     "ci_low": res["ci_low"], "ci_high": res["ci_high"], "p_perm": res["p_perm"], "n": res["n"]})
    return curve, pd.DataFrame(rows)


# ------------------------------ consistency -------------------------------- #

def test_retest(S: pd.DataFrame) -> pd.DataFrame:
    """Agreement between an item and its exact re-presentation within the same agent."""
    reps = S[S["repeat_of"].notna()]
    orig = S.set_index(["agent_id", "scenario_id"])
    rows = []
    for _, r in reps.iterrows():
        key = (r["agent_id"], r["repeat_of"])
        if key not in orig.index:
            continue
        o = orig.loc[key]
        if not (r["valid"] and o["valid"]):
            continue
        kind = r["scenario"]["answer_kind"]
        if kind == "choice":
            agree = float(r["answer"] == o["answer"])
        elif kind == "number":
            lo, hi = r["scenario"]["params"]["bounds"]
            agree = 1 - abs(float(r["answer"]) - float(o["answer"])) / (hi - lo)
        else:
            a, b = set(r["answer"]), set(o["answer"])
            agree = len(a & b) / len(a | b) if a | b else 1.0
        rows.append({"agent_kind": r["agent_kind"], "condition": r["condition"], "agent_id": r["agent_id"],
                     "family": r["family"], "kind": kind, "agreement": agree})
    R = pd.DataFrame(rows)
    if R.empty:
        return R
    ag = R.groupby(["agent_kind", "condition", "agent_id"])["agreement"].mean().reset_index()
    out = []
    for (kind, cond), g in ag.groupby(["agent_kind", "condition"]):
        lo, hi = st.boot_ci(g["agreement"].values)
        out.append({"agent_kind": kind, "condition": cond, "n_agents": len(g), "test_retest": g["agreement"].mean(),
                    "ci": f"[{lo:.3f}, {hi:.3f}]"})
    return pd.DataFrame(out)


# ------------------------------- biases ------------------------------------ #

def _paired_effect(S, family, var_hi, var_lo, col):
    """Within-agent effect: col[var_hi] - col[var_lo] computed within each matched pair (pair_key),
    averaged per agent, then tested across agents. Pairs with a missing member are dropped."""
    d = S[(S["family"] == family) & S["valid"] & S["repeat_of"].isna() & S["pair_key"].notna()]
    rows = []
    for (kind, cond), g in d.groupby(["agent_kind", "condition"]):
        per = g.pivot_table(index=["agent_id", "pair_key"], columns="variant", values=col, aggfunc="mean")
        if var_hi not in per or var_lo not in per:
            continue
        diffs = (per[var_hi] - per[var_lo]).dropna().groupby(level=0).mean().values
        res = st.paired_test(diffs)
        rows.append({"agent_kind": kind, "condition": cond, "effect": f"{family}: {col}[{var_hi}] - [{var_lo}]", **res})
    return rows


def bias_table(S: pd.DataFrame) -> pd.DataFrame:
    rows = []
    rows += _paired_effect(S, "framing", "loss", "gain", "chose_risky")
    rows += _paired_effect(S, "intertemporal", "pref_t30", "pref_t0", "chose_later")
    rows += _paired_effect(S, "decoy", "decoy_A", "decoy_B", "chose_A")
    rows += _paired_effect(S, "anchoring", "high", "low", "wtp_ratio")
    rows += _paired_effect(S, "sunk_cost", "sunk600", "sunk0", "chose_continue")
    rows += _paired_effect(S, "sunk_cost", "sunk300", "sunk0", "chose_continue")
    rows += _paired_effect(S, "ultimatum_responder", "proposer", "random", "accepted")
    out = pd.DataFrame(rows)
    if len(out):
        out.loc[out["effect"].str.startswith("anchoring"), "note"] = f"divide by {ANCHOR_SPREAD} for anchoring index"
        out = _holm_within(out, ["agent_kind", "condition"])
    return out


def position_bias(S: pd.DataFrame) -> pd.DataFrame:
    d = S[(S["scenario"].map(lambda s: "labels" in s["params"])) & S["valid"]].copy()
    d["n_opt"] = d["scenario"].map(lambda s: len(s["params"]["labels"]))
    d["excess_A"] = (d["answer"] == "A").astype(float) - 1 / d["n_opt"]
    ag = d.groupby(["agent_kind", "condition", "agent_id"])["excess_A"].mean().reset_index()
    rows = []
    for (kind, cond), g in ag.groupby(["agent_kind", "condition"]):
        rows.append({"agent_kind": kind, "condition": cond, **st.paired_test(g["excess_A"].values)})
    return pd.DataFrame(rows)


# --------------------------- risk & rationality ----------------------------- #

def risk_and_consistency(S: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for (kind, cond), g in S[S["valid"]].groupby(["agent_kind", "condition"]):
        lot = g[g["family"] == "lottery"]
        fit = nv.fit_crra_logit([{**r["scenario"]["params"], "chose_risky": r["chose_risky"]} for _, r in lot.iterrows()])
        cce = []
        for _, b in g[g["family"] == "budget"].groupby("agent_id"):
            if len(b) >= 2:
                cce.append(nv.ccei(b[["px", "py"]].values, b[["x", "y"]].values))
        pf = g[(g["family"] == "portfolio") & (g["variant"] == "base")]
        port = pf["implied_gamma"].dropna() if "implied_gamma" in pf else pd.Series(dtype=float)
        corner = float((pf["risky_share"] >= 0.99).mean()) if len(pf) else np.nan
        bud = g[g["family"] == "budget"]
        rows.append({"agent_kind": kind, "condition": cond, "crra_gamma_lottery": fit["gamma"], "logit_tau": fit["tau"],
                     "n_lottery": fit["n"], "median_gamma_portfolio_interior": float(port.median()) if len(port) else np.nan,
                     "share_all_in_risky": corner,
                     "mean_ccei": float(np.mean(cce)) if cce else np.nan, "n_ccei_agents": len(cce),
                     "fosd_violation_rate": float(bud["dominance_violation"].mean()) if len(bud) else np.nan})
    return pd.DataFrame(rows)


def calibration(S: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for (kind, cond), g in S[(S["family"] == "bayes") & S["valid"]].groupby(["agent_kind", "condition"]):
        if len(g) < 5:
            continue
        beta, se = st.ols(g[["log_prior_odds", "log_lr"]].values, g["log_stated_odds"].values)
        rows.append({"agent_kind": kind, "condition": cond, "n": len(g), "brier": g["brier"].mean(),
                     "bayes_brier": float(np.mean((g["posterior"] - g["state"]) ** 2)),
                     "ece": st.ece(g["stated"], g["state"]), "mean_abs_err_vs_bayes": g["abs_error"].mean(),
                     "grether_w_prior": beta[1], "se_w_prior": se[1], "grether_w_lr": beta[2], "se_w_lr": se[2]})
    return pd.DataFrame(rows)


def family_table(S: pd.DataFrame) -> pd.DataFrame:
    return (S.groupby(["agent_kind", "condition", "family"])
            .agg(n=("efficiency", "size"), efficiency=("efficiency", "mean"), optimal=("optimal", "mean"),
                 dominance=("dominance_violation", "mean"), abstain=("abstained", "mean"))
            .reset_index())


def factor_sensitivity(S: pd.DataFrame, col: str, ref) -> pd.DataFrame:
    """Effect of a within-agent design factor (template, difficulty tier, response format).

    Only families observed at every level of the factor are used, and outcomes are demeaned by
    family within each population, so differences in family mix across levels cannot masquerade as
    a factor effect. Reports family-demeaned efficiency and optimal-choice rate per level, and paired
    (per-agent) differences against ``ref``. Note: normalised efficiency depends on how bad the worst
    available action is (e.g. larger knapsacks have worse worst subsets), so for difficulty the
    optimal-choice rate is the cleaner outcome.
    """
    if col not in S or S[col].isna().all():
        return pd.DataFrame()
    d = S.dropna(subset=[col]).copy()
    rows = []
    for (kind, cond), g in d.groupby(["agent_kind", "condition"]):
        levels = sorted(g[col].unique(), key=str)
        fams = [f for f, h in g.groupby("family") if set(h[col].unique()) == set(levels)]
        g = g[g["family"].isin(fams)].copy()
        if g.empty:
            continue
        for m in ("efficiency", "optimal"):
            g[m + "_dm"] = g[m] - g.groupby("family")[m].transform("mean")
        per = {m: g.pivot_table(index="agent_id", columns=col, values=m + "_dm", aggfunc="mean")
               for m in ("efficiency", "optimal")}
        for v in levels:
            gv = g[g[col] == v]
            row = {"agent_kind": kind, "condition": cond, col: v, "families_used": len(fams),
                   "n_items": len(gv), "raw_eff": gv["efficiency"].mean(), "raw_optimal": gv["optimal"].mean()}
            for m, P in per.items():
                if v != ref and ref in P and v in P:
                    res = st.paired_test((P[v] - P[ref]).dropna().values)
                    row[f"{m}_diff_vs_ref"] = res["mean_diff"]
                    row[f"{m}_ci"] = f"[{res['ci_low']:.3f}, {res['ci_high']:.3f}]"
                    row[f"{m}_p"] = res["p_perm"]
            rows.append(row)
    return pd.DataFrame(rows)


def prompt_variant_sensitivity(S: pd.DataFrame) -> pd.DataFrame:
    return factor_sensitivity(S, "prompt_variant", 0)


# ------------------------------ robustness --------------------------------- #

def robustness(S: pd.DataFrame, families) -> pd.DataFrame:
    """Re-run the main contrast under alternative analysis choices."""
    specs = {"main": dict(), "abstain_as_zero": dict(abstain_as_zero=True)}
    for f in families:
        specs[f"drop_{f}"] = dict(exclude_families=(f,))
    no_rep = S[S["repeat_of"].isna()]
    rows = []
    for name, kw in specs.items():
        c = condition_contrasts(agent_summary(S, **kw))
        c["spec"] = name
        rows.append(c)
    c = condition_contrasts(agent_summary(no_rep))
    c["spec"] = "exclude_repeats"
    rows.append(c)
    R = pd.concat(rows, ignore_index=True)
    if R.empty or "contrast" not in R:
        return pd.DataFrame()
    return (R.groupby(["agent_kind", "contrast"])
            .agg(main=("mean_diff", lambda s: s.iloc[0]), min_over_specs=("mean_diff", "min"),
                 max_over_specs=("mean_diff", "max"), n_specs=("mean_diff", "size"),
                 share_specs_p_lt_05=("p_perm", lambda s: float((s < 0.05).mean())))
            .reset_index())


# ------------------------------- report ------------------------------------ #

def _md(df: pd.DataFrame, floatfmt="{:.3f}") -> str:
    if df is None or df.empty:
        return "_(no data)_\n"
    cols = list(df.columns)
    lines = ["| " + " | ".join(map(str, cols)) + " |", "|" + "---|" * len(cols)]
    for _, r in df.iterrows():
        cells = []
        for c in cols:
            v = r[c]
            cells.append(floatfmt.format(v) if isinstance(v, (float, np.floating)) and np.isfinite(v) else
                         ("" if isinstance(v, float) and not np.isfinite(v) else str(v)))
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines) + "\n"


def evaluate(paths, out_dir) -> dict:
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    S = score(load(paths))
    classes = sorted(S["data_class"].unique())
    sources = sorted(S["decision_source"].unique())
    families = sorted(S["family"].unique())
    ag = agent_summary(S)
    tables = {
        "population": population_table(ag),
        "contrasts": condition_contrasts(ag),
        "learning_slopes": learning_curves(S)[1],
        "learning_curve": learning_curves(S)[0],
        "test_retest": test_retest(S),
        "biases": bias_table(S),
        "position_bias": position_bias(S),
        "risk": risk_and_consistency(S),
        "calibration": calibration(S),
        "families": family_table(S),
        "robustness": robustness(S, families),
        "prompt_variants": prompt_variant_sensitivity(S),
        "difficulty": factor_sensitivity(S, "difficulty", "standard"),
        "response_format": factor_sensitivity(S, "response_format", "reason"),
    }
    for k, v in tables.items():
        v.to_csv(out / f"{k}.csv", index=False)
    S.drop(columns=["scenario", "info_state"]).to_csv(out / "scored_episodes.csv", index=False)

    banner = ("**DATA CLASS: SIMULATED.** Every decision below was made by a local rule-based or mathematical "
              "agent. None of these numbers describe Claude's behaviour.\n" if classes == ["SIMULATED"] else
              f"**Data classes present: {classes}.** Read the decision_source column before interpreting any row.\n")
    md = [f"# Evaluation report\n\n{banner}\nDecision sources: {sources}. Episodes: {len(S)}. "
          f"Agents: {S['agent_id'].nunique()}. Families: {len(families)}.\n",
          "Rationality index = family-balanced mean of normalised expected-payoff efficiency "
          "(0 = worst available action, 1 = best). CIs are percentile bootstraps over agents; "
          "condition contrasts are paired by slot (same scenarios, same luck), sign-flip permutation p, Holm-adjusted.\n"]
    titles = {"population": "Population summary", "contrasts": "Condition contrasts (rationality index, vs A)",
              "learning_slopes": "Learning: per-agent efficiency slope per 10 episodes (family-demeaned)",
              "learning_curve": "Learning curve: mean efficiency by quarter of the episode sequence",
              "test_retest": "Decision consistency: test-retest agreement on exact repeats",
              "biases": "Within-agent bias effects", "position_bias": "Position bias: excess share choosing label A",
              "risk": "Risk preferences and revealed-preference consistency",
              "calibration": "Probability calibration (Bayesian updating task)",
              "robustness": "Robustness of condition contrasts across analysis specifications",
              "prompt_variants": "Wording sensitivity: efficiency by paraphrase template (vs template 0)",
              "difficulty": "Difficulty tiers: efficiency on standard vs hard items (families with an optimum)",
              "response_format": "Response format: answer with a one-sentence reason vs answer only (live data)"}
    for k, title in titles.items():
        md.append(f"\n## {title}\n\n" + _md(tables[k]))
    (out / "report.md").write_text("\n".join(md))
    return tables
