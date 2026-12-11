"""Statistical helpers: agent-clustered bootstrap, paired permutation tests, effect sizes, Holm."""
from __future__ import annotations

import numpy as np


def boot_ci(x, n_boot=2000, alpha=0.05, seed=0, stat=np.mean):
    """Percentile bootstrap CI of ``stat`` over independent units (agents)."""
    x = np.asarray([v for v in x if v is not None and np.isfinite(v)], float)
    if len(x) < 2:
        return (float("nan"), float("nan"))
    rng = np.random.default_rng(seed)
    bs = np.array([stat(x[rng.integers(0, len(x), len(x))]) for _ in range(n_boot)])
    return float(np.quantile(bs, alpha / 2)), float(np.quantile(bs, 1 - alpha / 2))


def paired_test(diffs, n_perm=5000, seed=0) -> dict:
    """Sign-flip permutation test on paired differences, Cohen's d_z and a bootstrap CI."""
    d = np.asarray([v for v in diffs if v is not None and np.isfinite(v)], float)
    n = len(d)
    if n < 3:
        return {"n": n, "mean_diff": float("nan"), "ci_low": float("nan"), "ci_high": float("nan"),
                "p_perm": float("nan"), "d_z": float("nan")}
    rng = np.random.default_rng(seed)
    obs = abs(d.mean())
    signs = rng.choice([-1, 1], size=(n_perm, n))
    null = np.abs((signs * d).mean(axis=1))
    p = (np.sum(null >= obs - 1e-12) + 1) / (n_perm + 1)
    sd = d.std(ddof=1)
    lo, hi = boot_ci(d, seed=seed)
    return {"n": n, "mean_diff": float(d.mean()), "ci_low": lo, "ci_high": hi, "p_perm": float(p),
            "d_z": float(d.mean() / sd) if sd > 0 else float("nan")}


def two_sample_test(a, b, n_perm=5000, seed=0) -> dict:
    """Permutation test for a difference in means between independent groups + Hedges' g."""
    a = np.asarray([v for v in a if v is not None and np.isfinite(v)], float)
    b = np.asarray([v for v in b if v is not None and np.isfinite(v)], float)
    if len(a) < 2 or len(b) < 2:
        return {"n_a": len(a), "n_b": len(b), "diff": float("nan"), "p_perm": float("nan"), "g": float("nan")}
    rng = np.random.default_rng(seed)
    obs = a.mean() - b.mean()
    pool = np.concatenate([a, b])
    cnt = 0
    for _ in range(n_perm):
        rng.shuffle(pool)
        cnt += abs(pool[: len(a)].mean() - pool[len(a):].mean()) >= abs(obs) - 1e-12
    sp = np.sqrt(((len(a) - 1) * a.var(ddof=1) + (len(b) - 1) * b.var(ddof=1)) / (len(a) + len(b) - 2))
    J = 1 - 3 / (4 * (len(a) + len(b)) - 9)
    return {"n_a": len(a), "n_b": len(b), "diff": float(obs), "p_perm": float((cnt + 1) / (n_perm + 1)),
            "g": float(J * obs / sp) if sp > 0 else float("nan")}


def holm(pvals: list[float]) -> list[float]:
    p = np.asarray(pvals, float)
    out = np.full(len(p), np.nan)
    ok = np.where(np.isfinite(p))[0]
    order = ok[np.argsort(p[ok])]
    m = len(order)
    running = 0.0
    for rank, i in enumerate(order):
        running = max(running, min(1.0, (m - rank) * p[i]))
        out[i] = running
    return out.tolist()


def ols(X, y):
    """OLS with classical SEs. X without intercept column; returns coef/se incl. intercept."""
    X = np.column_stack([np.ones(len(y)), np.asarray(X, float)])
    y = np.asarray(y, float)
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    resid = y - X @ beta
    dof = max(len(y) - X.shape[1], 1)
    s2 = resid @ resid / dof
    cov = s2 * np.linalg.pinv(X.T @ X)
    return beta, np.sqrt(np.diag(cov))


def ece(p, y, bins=10):
    """Expected calibration error with equal-width bins."""
    p, y = np.asarray(p, float), np.asarray(y, float)
    idx = np.minimum((p * bins).astype(int), bins - 1)
    tot = 0.0
    for b in range(bins):
        m = idx == b
        if m.any():
            tot += m.mean() * abs(p[m].mean() - y[m].mean())
    return float(tot)
