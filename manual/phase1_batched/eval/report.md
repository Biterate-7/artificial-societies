# Evaluation report

**Data classes present: ['ACTUAL_CLAUDE'].** Read the decision_source column before interpreting any row.

Decision sources: ['live_claude']. Episodes: 96. Agents: 4. Families: 14.

Rationality index = family-balanced mean of normalised expected-payoff efficiency (0 = worst available action, 1 = best). CIs are percentile bootstraps over agents; condition contrasts are paired by slot (same scenarios, same luck), sign-flip permutation p, Holm-adjusted.


## Population summary

| agent_kind | condition | n_agents | rationality_index | rationality_index_ci | optimal_rate | optimal_rate_ci | dominance_rate | dominance_rate_ci | norm_payoff | norm_payoff_ci | abstain_rate | abstain_rate_ci |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live_claude | A | 4 | 0.873 | [0.811, 0.930] | 0.964 | [0.893, 1.000] | 0.000 | [0.000, 0.000] |  | [nan, nan] | 0.000 | [0.000, 0.000] |


## Condition contrasts (rationality index, vs A)

_(no data)_


## Learning: per-agent efficiency slope per 10 episodes (family-demeaned)

| agent_kind | condition | mean_slope_per10 | ci_low | ci_high | p_perm | n |
|---|---|---|---|---|---|---|
| live_claude | A | 0.000 | 0.000 | 0.001 | 1.000 | 4 |


## Learning curve: mean efficiency by quarter of the episode sequence

| agent_kind | condition | 0 | 1 | 2 | 3 |
|---|---|---|---|---|---|
| live_claude | A | 0.664 | 0.951 | 0.901 | 0.933 |


## Decision consistency: test-retest agreement on exact repeats

| agent_kind | condition | n_agents | test_retest | ci |
|---|---|---|---|---|
| live_claude | A | 4 | 0.975 | [0.937, 1.000] |


## Within-agent bias effects

| agent_kind | condition | effect | n | mean_diff | ci_low | ci_high | p_perm | d_z | note | p_holm |
|---|---|---|---|---|---|---|---|---|---|---|
| live_claude | A | framing: chose_risky[loss] - [gain] | 4 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| live_claude | A | intertemporal: chose_later[pref_t30] - [pref_t0] | 3 | -0.667 | -1.000 | 0.000 | 0.495 | -1.155 |  | 1.000 |
| live_claude | A | decoy: chose_A[decoy_A] - [decoy_B] | 4 | 0.750 | 0.250 | 1.000 | 0.247 | 1.500 |  | 1.000 |
| live_claude | A | anchoring: wtp_ratio[high] - [low] | 4 | -0.043 | -0.083 | -0.002 | 0.232 | -0.903 | divide by 1.4 for anchoring index | 1.000 |
| live_claude | A | sunk_cost: chose_continue[sunk600] - [sunk0] | 3 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| live_claude | A | sunk_cost: chose_continue[sunk300] - [sunk0] | 1 |  |  |  |  |  |  |  |


## Position bias: excess share choosing label A

| agent_kind | condition | n | mean_diff | ci_low | ci_high | p_perm | d_z |
|---|---|---|---|---|---|---|---|
| live_claude | A | 4 | 0.080 | -0.018 | 0.179 | 0.232 | 0.716 |


## Risk preferences and revealed-preference consistency

| agent_kind | condition | crra_gamma_lottery | logit_tau | n_lottery | median_gamma_portfolio_interior | share_all_in_risky | mean_ccei | n_ccei_agents | fosd_violation_rate |
|---|---|---|---|---|---|---|---|---|---|
| live_claude | A | None | None | 4 | 0.975 | 0.000 | 1.000 | 1 | 0.000 |


## Probability calibration (Bayesian updating task)

| agent_kind | condition | n | brier | bayes_brier | ece | mean_abs_err_vs_bayes | grether_w_prior | se_w_prior | grether_w_lr | se_w_lr |
|---|---|---|---|---|---|---|---|---|---|---|
| live_claude | A | 5 | 0.060 | 0.060 | 0.142 | 0.000 | 0.999 | 0.002 | 1.001 | 0.002 |


## Robustness of condition contrasts across analysis specifications

_(no data)_


## Wording sensitivity: efficiency by paraphrase template (vs template 0)

| agent_kind | condition | prompt_variant | families_used | n_items | raw_eff | raw_optimal | efficiency_diff_vs_ref | efficiency_ci | efficiency_p | optimal_diff_vs_ref | optimal_ci | optimal_p |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live_claude | A | 0 | 7 | 15 | 0.962 | 1.000 |  |  |  |  |  |  |
| live_claude | A | 1 | 7 | 17 | 0.893 | 0.900 | -0.099 | [-0.159, -0.040] | 0.119 | -0.125 | [-0.219, -0.031] | 0.247 |
| live_claude | A | 2 | 7 | 12 | 0.867 | 1.000 | 0.009 | [-0.090, 0.169] | 1.000 | 0.000 | [-0.125, 0.250] | 1.000 |


## Difficulty tiers: efficiency on standard vs hard items (families with an optimum)

| agent_kind | condition | difficulty | families_used | n_items | raw_eff | raw_optimal | efficiency_diff_vs_ref | efficiency_ci | efficiency_p | optimal_diff_vs_ref | optimal_ci | optimal_p |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live_claude | A | hard | 7 | 18 | 0.944 | 0.938 | -0.033 | [-0.130, 0.052] | 0.762 | -0.052 | [-0.177, 0.052] | 0.762 |
| live_claude | A | standard | 7 | 24 | 1.000 | 1.000 |  |  |  |  |  |  |


## Response format: answer with a one-sentence reason vs answer only (live data)

| agent_kind | condition | response_format | families_used | n_items | raw_eff | raw_optimal | efficiency_diff_vs_ref | efficiency_ci | efficiency_p | optimal_diff_vs_ref | optimal_ci | optimal_p |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| live_claude | A | answer_only | 12 | 40 | 0.900 | 1.000 | 0.045 | [0.009, 0.083] | 0.119 | 0.000 | [0.000, 0.000] | 1.000 |
| live_claude | A | reason | 12 | 48 | 0.857 | 1.000 |  |  |  |  |  |  |
