# Evaluation report

**Data classes present: ['ACTUAL_CLAUDE'].** Read the decision_source column before interpreting any row.

Decision sources: ['live_claude']. Episodes: 14. Agents: 1. Families: 14.

Rationality index = family-balanced mean of normalised expected-payoff efficiency (0 = worst available action, 1 = best). CIs are percentile bootstraps over agents; condition contrasts are paired by slot (same scenarios, same luck), sign-flip permutation p, Holm-adjusted.


## Population summary

| agent_kind | condition | n_agents | rationality_index | rationality_index_ci | optimal_rate | optimal_rate_ci | dominance_rate | dominance_rate_ci | norm_payoff | norm_payoff_ci | abstain_rate | abstain_rate_ci |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live_claude | A | 1 | 0.876 | [nan, nan] | 1.000 | [nan, nan] | 0.000 | [nan, nan] |  | [nan, nan] | 0.000 | [nan, nan] |


## Condition contrasts (rationality index, vs A)

_(no data)_


## Learning: per-agent efficiency slope per 10 episodes (family-demeaned)

| agent_kind | condition | mean_slope_per10 | ci_low | ci_high | p_perm | n |
|---|---|---|---|---|---|---|
| live_claude | A |  |  |  |  | 1 |


## Learning curve: mean efficiency by quarter of the episode sequence

| agent_kind | condition | 0 | 1 | 2 | 3 |
|---|---|---|---|---|---|
| live_claude | A | 1.000 | 1.000 | 0.833 | 0.570 |


## Decision consistency: test-retest agreement on exact repeats

_(no data)_


## Within-agent bias effects

_(no data)_


## Position bias: excess share choosing label A

| agent_kind | condition | n | mean_diff | ci_low | ci_high | p_perm | d_z |
|---|---|---|---|---|---|---|---|
| live_claude | A | 1 |  |  |  |  |  |


## Risk preferences and revealed-preference consistency

| agent_kind | condition | crra_gamma_lottery | logit_tau | n_lottery | median_gamma_portfolio_interior | share_all_in_risky | mean_ccei | n_ccei_agents | fosd_violation_rate |
|---|---|---|---|---|---|---|---|---|---|
| live_claude | A | None | None | 1 | 1.000 | 0.000 |  | 0 | 0.000 |


## Probability calibration (Bayesian updating task)

_(no data)_


## Robustness of condition contrasts across analysis specifications

_(no data)_


## Wording sensitivity: efficiency by paraphrase template (vs template 0)

| agent_kind | condition | prompt_variant | mean_eff | n_agents | diff_vs_v0 | ci_low | ci_high | p_perm |
|---|---|---|---|---|---|---|---|---|
| live_claude | A | 0 | 1.000 | 1 |  |  |  |  |
| live_claude | A | 1 | 0.728 | 1 |  |  |  |  |
| live_claude | A | 2 | 1.000 | 1 |  |  |  |  |
