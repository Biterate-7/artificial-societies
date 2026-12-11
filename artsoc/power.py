"""Power analysis and sample-size planning.

Three tools:
  1. analytic n / minimum detectable effect (MDE) for paired contrasts (agents paired by slot);
  2. variance components (between-agent vs within-agent) estimated from a pilot, to choose
     episodes per agent vs number of agents;
  3. simulation power using the local simulator itself.
"""
from __future__ import annotations

import math

import numpy as np
import pandas as pd
from scipy import stats as sps


def n_paired(d_z: float, alpha=0.05, power=0.8, m_tests=1) -> int:
    """Pairs needed for a two-sided paired t-test at Bonferroni/Holm-worst-case alpha/m."""
    a = alpha / m_tests
    n = max(3, math.ceil(((sps.norm.ppf(1 - a / 2) + sps.norm.ppf(power)) / d_z) ** 2))
    for _ in range(50):  # refine with the noncentral t
        df = n - 1
        nc = d_z * math.sqrt(n)
        tcrit = sps.t.ppf(1 - a / 2, df)
        pw = 1 - sps.nct.cdf(tcrit, df, nc) + sps.nct.cdf(-tcrit, df, nc)
        if pw >= power:
            return n
        n += 1
    return n


def mde_paired(n: int, alpha=0.05, power=0.8, m_tests=1) -> float:
    lo, hi = 1e-3, 10.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if n_paired(mid, alpha, power, m_tests) <= n:
            hi = mid
        else:
            lo = mid
    return hi


def mde_proportion_diff_paired(n_pairs: int, p_discordant=0.3, alpha=0.05, power=0.8) -> float:
    """Approximate MDE (difference in proportions) for a within-item binary manipulation
    (McNemar-type), given the expected share of discordant pairs."""
    z = sps.norm.ppf(1 - alpha / 2) + sps.norm.ppf(power)
    return float(z * math.sqrt(p_discordant / n_pairs))


def ci_halfwidth_proportion(n: int, p=0.5) -> float:
    return float(1.96 * math.sqrt(p * (1 - p) / n))


def variance_components(S: pd.DataFrame, metric="efficiency") -> pd.DataFrame:
    """One-way random-effects decomposition of a family-demeaned episode metric, per population."""
    rows = []
    for (kind, cond), g in S.dropna(subset=[metric]).groupby(["agent_kind", "condition"]):
        y = g[metric] - g.groupby("family")[metric].transform("mean")
        grp = y.groupby(g["agent_id"])
        k = grp.ngroups
        n_bar = grp.size().mean()
        msw = float(((y - grp.transform("mean")) ** 2).sum() / max(len(y) - k, 1))
        msb = float((grp.size() * (grp.mean() - y.mean()) ** 2).sum() / max(k - 1, 1))
        sb2 = max((msb - msw) / n_bar, 0.0)
        rows.append({"agent_kind": kind, "condition": cond, "agents": k, "episodes_per_agent": n_bar,
                     "sigma2_between": sb2, "sigma2_within": msw, "icc": sb2 / (sb2 + msw) if sb2 + msw > 0 else np.nan})
    return pd.DataFrame(rows)


def sd_agent_mean(sb2, sw2, episodes):
    return math.sqrt(sb2 + sw2 / episodes)


def simulate_power(base_cfg, n_slots_list=(5, 10, 20, 40), reps=20, contrast="B - A", kind="parametric",
                   alpha=0.05) -> pd.DataFrame:
    """Share of simulated experiments in which the local simulator detects the contrast (p_holm < alpha)."""
    import tempfile
    from dataclasses import replace

    from .evaluate import agent_summary, condition_contrasts, load, score
    from .runner import run
    rows = []
    for n in n_slots_list:
        hits, diffs = 0, []
        for r in range(reps):
            with tempfile.TemporaryDirectory() as tmp:
                cfg = replace(base_cfg, run_id=f"pow{n}_{r}", n_slots=n, seed=base_cfg.seed + 1000 * r,
                              agent_kinds=[kind], out_dir=tmp)
                path = run(cfg)
                c = condition_contrasts(agent_summary(score(load(path / "episodes.jsonl"))))
            row = c[(c["agent_kind"] == kind) & (c["contrast"] == contrast)].iloc[0]
            hits += row["p_holm"] < alpha
            diffs.append(row["mean_diff"])
        rows.append({"n_agents_per_condition": n, "reps": reps, "power": hits / reps,
                     "mean_effect": float(np.mean(diffs)), "sd_effect": float(np.std(diffs, ddof=1))})
    return pd.DataFrame(rows)


def planning_table(alpha=0.05, power=0.8, m_tests=3) -> pd.DataFrame:
    rows = []
    for d in (0.2, 0.3, 0.5, 0.8):
        rows.append({"d_z": d, "pairs_needed_alpha_.05": n_paired(d, alpha, power, 1),
                     f"pairs_needed_holm_m{m_tests}": n_paired(d, alpha, power, m_tests)})
    return pd.DataFrame(rows)
