# Evaluation report

**DATA CLASS: SIMULATED.** Every decision below was made by a local rule-based or mathematical agent. None of these numbers describe Claude's behaviour.

Decision sources: ['local_model_agent', 'rule_baseline']. Episodes: 64000. Agents: 1600. Families: 14.

Rationality index = family-balanced mean of normalised expected-payoff efficiency (0 = worst available action, 1 = best). CIs are percentile bootstraps over agents; condition contrasts are paired by slot (same scenarios, same luck), sign-flip permutation p, Holm-adjusted.


## Population summary

| agent_kind | condition | n_agents | rationality_index | rationality_index_ci | optimal_rate | optimal_rate_ci | dominance_rate | dominance_rate_ci | norm_payoff | norm_payoff_ci | abstain_rate | abstain_rate_ci |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ev_maximizer | A | 100 | 1.000 | [1.000, 1.000] | 1.000 | [1.000, 1.000] | 0.000 | [0.000, 0.000] | 0.522 | [0.512, 0.532] | 0.000 | [0.000, 0.000] |
| ev_maximizer | B | 100 | 1.000 | [1.000, 1.000] | 1.000 | [1.000, 1.000] | 0.000 | [0.000, 0.000] | 0.522 | [0.512, 0.532] | 0.000 | [0.000, 0.000] |
| ev_maximizer | C | 100 | 1.000 | [1.000, 1.000] | 1.000 | [1.000, 1.000] | 0.000 | [0.000, 0.000] | 0.522 | [0.512, 0.532] | 0.000 | [0.000, 0.000] |
| ev_maximizer | D | 100 | 1.000 | [1.000, 1.000] | 1.000 | [1.000, 1.000] | 0.000 | [0.000, 0.000] | 0.522 | [0.512, 0.532] | 0.000 | [0.000, 0.000] |
| heuristic | A | 100 | 0.626 | [0.611, 0.640] | 0.348 | [0.322, 0.372] | 0.223 | [0.198, 0.247] | 0.294 | [0.119, 0.425] | 0.000 | [0.000, 0.000] |
| heuristic | B | 100 | 0.626 | [0.611, 0.640] | 0.348 | [0.322, 0.372] | 0.223 | [0.198, 0.247] | 0.294 | [0.119, 0.425] | 0.000 | [0.000, 0.000] |
| heuristic | C | 100 | 0.626 | [0.611, 0.640] | 0.348 | [0.322, 0.372] | 0.223 | [0.198, 0.247] | 0.294 | [0.119, 0.425] | 0.000 | [0.000, 0.000] |
| heuristic | D | 100 | 0.626 | [0.611, 0.640] | 0.348 | [0.322, 0.372] | 0.223 | [0.198, 0.247] | 0.294 | [0.119, 0.425] | 0.000 | [0.000, 0.000] |
| parametric | A | 100 | 0.817 | [0.801, 0.832] | 0.590 | [0.561, 0.618] | 0.124 | [0.101, 0.147] | 0.501 | [0.490, 0.512] | 0.000 | [0.000, 0.000] |
| parametric | B | 100 | 0.820 | [0.804, 0.835] | 0.597 | [0.568, 0.626] | 0.127 | [0.107, 0.149] | 0.501 | [0.489, 0.511] | 0.000 | [0.000, 0.000] |
| parametric | C | 100 | 0.822 | [0.806, 0.837] | 0.603 | [0.575, 0.630] | 0.120 | [0.099, 0.142] | 0.502 | [0.491, 0.513] | 0.000 | [0.000, 0.000] |
| parametric | D | 100 | 0.854 | [0.837, 0.868] | 0.690 | [0.660, 0.717] | 0.099 | [0.080, 0.118] | 0.505 | [0.494, 0.515] | 0.000 | [0.000, 0.000] |
| random | A | 100 | 0.534 | [0.514, 0.553] | 0.261 | [0.238, 0.283] | 0.370 | [0.344, 0.398] | 0.101 | [-0.344, 0.377] | 0.000 | [0.000, 0.000] |
| random | B | 100 | 0.534 | [0.514, 0.553] | 0.261 | [0.238, 0.283] | 0.370 | [0.344, 0.398] | 0.101 | [-0.344, 0.377] | 0.000 | [0.000, 0.000] |
| random | C | 100 | 0.534 | [0.514, 0.553] | 0.261 | [0.238, 0.283] | 0.370 | [0.344, 0.398] | 0.101 | [-0.344, 0.377] | 0.000 | [0.000, 0.000] |
| random | D | 100 | 0.534 | [0.514, 0.553] | 0.261 | [0.238, 0.283] | 0.370 | [0.344, 0.398] | 0.101 | [-0.344, 0.377] | 0.000 | [0.000, 0.000] |


## Condition contrasts (rationality index, vs A)

| agent_kind | contrast | metric | n | mean_diff | ci_low | ci_high | p_perm | d_z | p_holm |
|---|---|---|---|---|---|---|---|---|---|
| ev_maximizer | B - A | rationality_index | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  | 1.000 |
| ev_maximizer | C - A | rationality_index | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  | 1.000 |
| ev_maximizer | D - A | rationality_index | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  | 1.000 |
| heuristic | B - A | rationality_index | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  | 1.000 |
| heuristic | C - A | rationality_index | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  | 1.000 |
| heuristic | D - A | rationality_index | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  | 1.000 |
| parametric | B - A | rationality_index | 100 | 0.003 | -0.004 | 0.009 | 0.424 | 0.081 | 0.432 |
| parametric | C - A | rationality_index | 100 | 0.004 | -0.002 | 0.011 | 0.216 | 0.127 | 0.432 |
| parametric | D - A | rationality_index | 100 | 0.036 | 0.021 | 0.052 | 0.000 | 0.438 | 0.001 |
| random | B - A | rationality_index | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  | 1.000 |
| random | C - A | rationality_index | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  | 1.000 |
| random | D - A | rationality_index | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  | 1.000 |


## Learning: per-agent efficiency slope per 10 episodes (family-demeaned)

| agent_kind | condition | mean_slope_per10 | ci_low | ci_high | p_perm | n |
|---|---|---|---|---|---|---|
| ev_maximizer | A | 0.000 | -0.000 | 0.000 | 1.000 | 100 |
| ev_maximizer | B | 0.000 | -0.000 | 0.000 | 1.000 | 100 |
| ev_maximizer | C | 0.000 | -0.000 | 0.000 | 1.000 | 100 |
| ev_maximizer | D | 0.000 | -0.000 | 0.000 | 1.000 | 100 |
| heuristic | A | -0.002 | -0.009 | 0.005 | 0.630 | 100 |
| heuristic | B | -0.002 | -0.009 | 0.005 | 0.630 | 100 |
| heuristic | C | -0.002 | -0.009 | 0.005 | 0.630 | 100 |
| heuristic | D | -0.002 | -0.009 | 0.005 | 0.630 | 100 |
| parametric | A | 0.001 | -0.005 | 0.007 | 0.746 | 100 |
| parametric | B | 0.003 | -0.003 | 0.009 | 0.333 | 100 |
| parametric | C | 0.003 | -0.003 | 0.009 | 0.379 | 100 |
| parametric | D | 0.002 | -0.004 | 0.008 | 0.423 | 100 |
| random | A | -0.002 | -0.010 | 0.007 | 0.717 | 100 |
| random | B | -0.002 | -0.010 | 0.007 | 0.717 | 100 |
| random | C | -0.002 | -0.010 | 0.007 | 0.717 | 100 |
| random | D | -0.002 | -0.010 | 0.007 | 0.717 | 100 |


## Learning curve: mean efficiency by quarter of the episode sequence

| agent_kind | condition | 0 | 1 | 2 | 3 |
|---|---|---|---|---|---|
| ev_maximizer | A | 1.000 | 1.000 | 1.000 | 1.000 |
| ev_maximizer | B | 1.000 | 1.000 | 1.000 | 1.000 |
| ev_maximizer | C | 1.000 | 1.000 | 1.000 | 1.000 |
| ev_maximizer | D | 1.000 | 1.000 | 1.000 | 1.000 |
| heuristic | A | 0.560 | 0.511 | 0.520 | 0.529 |
| heuristic | B | 0.560 | 0.511 | 0.520 | 0.529 |
| heuristic | C | 0.560 | 0.511 | 0.520 | 0.529 |
| heuristic | D | 0.560 | 0.511 | 0.520 | 0.529 |
| parametric | A | 0.791 | 0.769 | 0.781 | 0.773 |
| parametric | B | 0.793 | 0.767 | 0.784 | 0.784 |
| parametric | C | 0.793 | 0.773 | 0.778 | 0.789 |
| parametric | D | 0.815 | 0.806 | 0.795 | 0.800 |
| random | A | 0.534 | 0.527 | 0.521 | 0.520 |
| random | B | 0.534 | 0.527 | 0.521 | 0.520 |
| random | C | 0.534 | 0.527 | 0.521 | 0.520 |
| random | D | 0.534 | 0.527 | 0.521 | 0.520 |


## Decision consistency: test-retest agreement on exact repeats

| agent_kind | condition | n_agents | test_retest | ci |
|---|---|---|---|---|
| ev_maximizer | A | 100 | 1.000 | [1.000, 1.000] |
| ev_maximizer | B | 100 | 1.000 | [1.000, 1.000] |
| ev_maximizer | C | 100 | 1.000 | [1.000, 1.000] |
| ev_maximizer | D | 100 | 1.000 | [1.000, 1.000] |
| heuristic | A | 100 | 1.000 | [1.000, 1.000] |
| heuristic | B | 100 | 1.000 | [1.000, 1.000] |
| heuristic | C | 100 | 1.000 | [1.000, 1.000] |
| heuristic | D | 100 | 1.000 | [1.000, 1.000] |
| parametric | A | 100 | 0.802 | [0.763, 0.838] |
| parametric | B | 100 | 0.796 | [0.756, 0.831] |
| parametric | C | 100 | 0.804 | [0.766, 0.839] |
| parametric | D | 100 | 0.810 | [0.773, 0.843] |
| random | A | 100 | 0.504 | [0.461, 0.544] |
| random | B | 100 | 0.504 | [0.461, 0.544] |
| random | C | 100 | 0.504 | [0.461, 0.544] |
| random | D | 100 | 0.504 | [0.461, 0.544] |


## Within-agent bias effects

| agent_kind | condition | effect | n | mean_diff | ci_low | ci_high | p_perm | d_z | note | p_holm |
|---|---|---|---|---|---|---|---|---|---|---|
| ev_maximizer | A | framing: chose_risky[loss] - [gain] | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| ev_maximizer | B | framing: chose_risky[loss] - [gain] | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| ev_maximizer | C | framing: chose_risky[loss] - [gain] | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| ev_maximizer | D | framing: chose_risky[loss] - [gain] | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| heuristic | A | framing: chose_risky[loss] - [gain] | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| heuristic | B | framing: chose_risky[loss] - [gain] | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| heuristic | C | framing: chose_risky[loss] - [gain] | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| heuristic | D | framing: chose_risky[loss] - [gain] | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| parametric | A | framing: chose_risky[loss] - [gain] | 100 | 0.325 | 0.225 | 0.420 | 0.000 | 0.651 |  | 0.001 |
| parametric | B | framing: chose_risky[loss] - [gain] | 100 | 0.345 | 0.240 | 0.440 | 0.000 | 0.675 |  | 0.001 |
| parametric | C | framing: chose_risky[loss] - [gain] | 100 | 0.350 | 0.260 | 0.445 | 0.000 | 0.722 |  | 0.001 |
| parametric | D | framing: chose_risky[loss] - [gain] | 100 | 0.360 | 0.265 | 0.455 | 0.000 | 0.731 |  | 0.001 |
| random | A | framing: chose_risky[loss] - [gain] | 100 | 0.075 | -0.045 | 0.200 | 0.277 | 0.116 |  | 1.000 |
| random | B | framing: chose_risky[loss] - [gain] | 100 | 0.075 | -0.045 | 0.200 | 0.277 | 0.116 |  | 1.000 |
| random | C | framing: chose_risky[loss] - [gain] | 100 | 0.075 | -0.045 | 0.200 | 0.277 | 0.116 |  | 1.000 |
| random | D | framing: chose_risky[loss] - [gain] | 100 | 0.075 | -0.045 | 0.200 | 0.277 | 0.116 |  | 1.000 |
| ev_maximizer | A | intertemporal: chose_later[pref_t30] - [pref_t0] | 45 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| ev_maximizer | B | intertemporal: chose_later[pref_t30] - [pref_t0] | 45 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| ev_maximizer | C | intertemporal: chose_later[pref_t30] - [pref_t0] | 45 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| ev_maximizer | D | intertemporal: chose_later[pref_t30] - [pref_t0] | 45 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| heuristic | A | intertemporal: chose_later[pref_t30] - [pref_t0] | 45 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| heuristic | B | intertemporal: chose_later[pref_t30] - [pref_t0] | 45 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| heuristic | C | intertemporal: chose_later[pref_t30] - [pref_t0] | 45 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| heuristic | D | intertemporal: chose_later[pref_t30] - [pref_t0] | 45 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| parametric | A | intertemporal: chose_later[pref_t30] - [pref_t0] | 45 | 0.233 | 0.033 | 0.422 | 0.038 | 0.348 |  | 0.076 |
| parametric | B | intertemporal: chose_later[pref_t30] - [pref_t0] | 45 | 0.144 | -0.067 | 0.333 | 0.218 | 0.208 |  | 0.218 |
| parametric | C | intertemporal: chose_later[pref_t30] - [pref_t0] | 45 | 0.144 | -0.067 | 0.333 | 0.218 | 0.208 |  | 0.218 |
| parametric | D | intertemporal: chose_later[pref_t30] - [pref_t0] | 45 | 0.211 | 0.022 | 0.400 | 0.056 | 0.319 |  | 0.112 |
| random | A | intertemporal: chose_later[pref_t30] - [pref_t0] | 45 | 0.156 | -0.067 | 0.367 | 0.201 | 0.209 |  | 1.000 |
| random | B | intertemporal: chose_later[pref_t30] - [pref_t0] | 45 | 0.156 | -0.067 | 0.367 | 0.201 | 0.209 |  | 1.000 |
| random | C | intertemporal: chose_later[pref_t30] - [pref_t0] | 45 | 0.156 | -0.067 | 0.367 | 0.201 | 0.209 |  | 1.000 |
| random | D | intertemporal: chose_later[pref_t30] - [pref_t0] | 45 | 0.156 | -0.067 | 0.367 | 0.201 | 0.209 |  | 1.000 |
| ev_maximizer | A | decoy: chose_A[decoy_A] - [decoy_B] | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| ev_maximizer | B | decoy: chose_A[decoy_A] - [decoy_B] | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| ev_maximizer | C | decoy: chose_A[decoy_A] - [decoy_B] | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| ev_maximizer | D | decoy: chose_A[decoy_A] - [decoy_B] | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| heuristic | A | decoy: chose_A[decoy_A] - [decoy_B] | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| heuristic | B | decoy: chose_A[decoy_A] - [decoy_B] | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| heuristic | C | decoy: chose_A[decoy_A] - [decoy_B] | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| heuristic | D | decoy: chose_A[decoy_A] - [decoy_B] | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| parametric | A | decoy: chose_A[decoy_A] - [decoy_B] | 100 | 0.210 | 0.120 | 0.305 | 0.000 | 0.445 |  | 0.001 |
| parametric | B | decoy: chose_A[decoy_A] - [decoy_B] | 100 | 0.200 | 0.105 | 0.300 | 0.000 | 0.406 |  | 0.001 |
| parametric | C | decoy: chose_A[decoy_A] - [decoy_B] | 100 | 0.205 | 0.115 | 0.300 | 0.000 | 0.434 |  | 0.001 |
| parametric | D | decoy: chose_A[decoy_A] - [decoy_B] | 100 | 0.230 | 0.145 | 0.320 | 0.000 | 0.475 |  | 0.001 |
| random | A | decoy: chose_A[decoy_A] - [decoy_B] | 100 | -0.030 | -0.140 | 0.085 | 0.660 | -0.052 |  | 1.000 |
| random | B | decoy: chose_A[decoy_A] - [decoy_B] | 100 | -0.030 | -0.140 | 0.085 | 0.660 | -0.052 |  | 1.000 |
| random | C | decoy: chose_A[decoy_A] - [decoy_B] | 100 | -0.030 | -0.140 | 0.085 | 0.660 | -0.052 |  | 1.000 |
| random | D | decoy: chose_A[decoy_A] - [decoy_B] | 100 | -0.030 | -0.140 | 0.085 | 0.660 | -0.052 |  | 1.000 |
| ev_maximizer | A | anchoring: wtp_ratio[high] - [low] | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  | divide by 1.4 for anchoring index | 1.000 |
| ev_maximizer | B | anchoring: wtp_ratio[high] - [low] | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  | divide by 1.4 for anchoring index | 1.000 |
| ev_maximizer | C | anchoring: wtp_ratio[high] - [low] | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  | divide by 1.4 for anchoring index | 1.000 |
| ev_maximizer | D | anchoring: wtp_ratio[high] - [low] | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  | divide by 1.4 for anchoring index | 1.000 |
| heuristic | A | anchoring: wtp_ratio[high] - [low] | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  | divide by 1.4 for anchoring index | 1.000 |
| heuristic | B | anchoring: wtp_ratio[high] - [low] | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  | divide by 1.4 for anchoring index | 1.000 |
| heuristic | C | anchoring: wtp_ratio[high] - [low] | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  | divide by 1.4 for anchoring index | 1.000 |
| heuristic | D | anchoring: wtp_ratio[high] - [low] | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  | divide by 1.4 for anchoring index | 1.000 |
| parametric | A | anchoring: wtp_ratio[high] - [low] | 100 | 0.280 | 0.225 | 0.328 | 0.000 | 1.027 | divide by 1.4 for anchoring index | 0.001 |
| parametric | B | anchoring: wtp_ratio[high] - [low] | 100 | 0.290 | 0.237 | 0.341 | 0.000 | 1.072 | divide by 1.4 for anchoring index | 0.001 |
| parametric | C | anchoring: wtp_ratio[high] - [low] | 100 | 0.284 | 0.227 | 0.334 | 0.000 | 1.022 | divide by 1.4 for anchoring index | 0.001 |
| parametric | D | anchoring: wtp_ratio[high] - [low] | 100 | 0.295 | 0.241 | 0.347 | 0.000 | 1.069 | divide by 1.4 for anchoring index | 0.001 |
| random | A | anchoring: wtp_ratio[high] - [low] | 100 | 0.060 | -0.111 | 0.239 | 0.499 | 0.067 | divide by 1.4 for anchoring index | 1.000 |
| random | B | anchoring: wtp_ratio[high] - [low] | 100 | 0.060 | -0.111 | 0.239 | 0.499 | 0.067 | divide by 1.4 for anchoring index | 1.000 |
| random | C | anchoring: wtp_ratio[high] - [low] | 100 | 0.060 | -0.111 | 0.239 | 0.499 | 0.067 | divide by 1.4 for anchoring index | 1.000 |
| random | D | anchoring: wtp_ratio[high] - [low] | 100 | 0.060 | -0.111 | 0.239 | 0.499 | 0.067 | divide by 1.4 for anchoring index | 1.000 |
| ev_maximizer | A | sunk_cost: chose_continue[sunk600] - [sunk0] | 63 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| ev_maximizer | B | sunk_cost: chose_continue[sunk600] - [sunk0] | 63 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| ev_maximizer | C | sunk_cost: chose_continue[sunk600] - [sunk0] | 63 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| ev_maximizer | D | sunk_cost: chose_continue[sunk600] - [sunk0] | 63 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| heuristic | A | sunk_cost: chose_continue[sunk600] - [sunk0] | 63 | 1.000 | 1.000 | 1.000 | 0.000 |  |  | 0.001 |
| heuristic | B | sunk_cost: chose_continue[sunk600] - [sunk0] | 63 | 1.000 | 1.000 | 1.000 | 0.000 |  |  | 0.001 |
| heuristic | C | sunk_cost: chose_continue[sunk600] - [sunk0] | 63 | 1.000 | 1.000 | 1.000 | 0.000 |  |  | 0.001 |
| heuristic | D | sunk_cost: chose_continue[sunk600] - [sunk0] | 63 | 1.000 | 1.000 | 1.000 | 0.000 |  |  | 0.001 |
| parametric | A | sunk_cost: chose_continue[sunk600] - [sunk0] | 63 | 0.103 | -0.048 | 0.254 | 0.233 | 0.166 |  | 0.233 |
| parametric | B | sunk_cost: chose_continue[sunk600] - [sunk0] | 63 | 0.135 | -0.016 | 0.278 | 0.096 | 0.223 |  | 0.191 |
| parametric | C | sunk_cost: chose_continue[sunk600] - [sunk0] | 63 | 0.183 | 0.048 | 0.317 | 0.017 | 0.316 |  | 0.034 |
| parametric | D | sunk_cost: chose_continue[sunk600] - [sunk0] | 63 | 0.048 | -0.079 | 0.175 | 0.559 | 0.090 |  | 0.559 |
| random | A | sunk_cost: chose_continue[sunk600] - [sunk0] | 63 | -0.071 | -0.230 | 0.103 | 0.449 | -0.106 |  | 1.000 |
| random | B | sunk_cost: chose_continue[sunk600] - [sunk0] | 63 | -0.071 | -0.230 | 0.103 | 0.449 | -0.106 |  | 1.000 |
| random | C | sunk_cost: chose_continue[sunk600] - [sunk0] | 63 | -0.071 | -0.230 | 0.103 | 0.449 | -0.106 |  | 1.000 |
| random | D | sunk_cost: chose_continue[sunk600] - [sunk0] | 63 | -0.071 | -0.230 | 0.103 | 0.449 | -0.106 |  | 1.000 |
| ev_maximizer | A | sunk_cost: chose_continue[sunk300] - [sunk0] | 63 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| ev_maximizer | B | sunk_cost: chose_continue[sunk300] - [sunk0] | 63 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| ev_maximizer | C | sunk_cost: chose_continue[sunk300] - [sunk0] | 63 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| ev_maximizer | D | sunk_cost: chose_continue[sunk300] - [sunk0] | 63 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| heuristic | A | sunk_cost: chose_continue[sunk300] - [sunk0] | 63 | 1.000 | 1.000 | 1.000 | 0.000 |  |  | 0.001 |
| heuristic | B | sunk_cost: chose_continue[sunk300] - [sunk0] | 63 | 1.000 | 1.000 | 1.000 | 0.000 |  |  | 0.001 |
| heuristic | C | sunk_cost: chose_continue[sunk300] - [sunk0] | 63 | 1.000 | 1.000 | 1.000 | 0.000 |  |  | 0.001 |
| heuristic | D | sunk_cost: chose_continue[sunk300] - [sunk0] | 63 | 1.000 | 1.000 | 1.000 | 0.000 |  |  | 0.001 |
| parametric | A | sunk_cost: chose_continue[sunk300] - [sunk0] | 63 | 0.183 | 0.071 | 0.302 | 0.005 | 0.389 |  | 0.014 |
| parametric | B | sunk_cost: chose_continue[sunk300] - [sunk0] | 63 | 0.159 | 0.048 | 0.270 | 0.009 | 0.355 |  | 0.028 |
| parametric | C | sunk_cost: chose_continue[sunk300] - [sunk0] | 63 | 0.175 | 0.063 | 0.286 | 0.005 | 0.388 |  | 0.015 |
| parametric | D | sunk_cost: chose_continue[sunk300] - [sunk0] | 63 | 0.151 | 0.056 | 0.246 | 0.005 | 0.379 |  | 0.016 |
| random | A | sunk_cost: chose_continue[sunk300] - [sunk0] | 63 | -0.056 | -0.222 | 0.111 | 0.567 | -0.083 |  | 1.000 |
| random | B | sunk_cost: chose_continue[sunk300] - [sunk0] | 63 | -0.056 | -0.222 | 0.111 | 0.567 | -0.083 |  | 1.000 |
| random | C | sunk_cost: chose_continue[sunk300] - [sunk0] | 63 | -0.056 | -0.222 | 0.111 | 0.567 | -0.083 |  | 1.000 |
| random | D | sunk_cost: chose_continue[sunk300] - [sunk0] | 63 | -0.056 | -0.222 | 0.111 | 0.567 | -0.083 |  | 1.000 |


## Position bias: excess share choosing label A

| agent_kind | condition | n | mean_diff | ci_low | ci_high | p_perm | d_z |
|---|---|---|---|---|---|---|---|
| ev_maximizer | A | 100 | 0.011 | -0.015 | 0.038 | 0.411 | 0.082 |
| ev_maximizer | B | 100 | 0.011 | -0.015 | 0.038 | 0.411 | 0.082 |
| ev_maximizer | C | 100 | 0.011 | -0.015 | 0.038 | 0.411 | 0.082 |
| ev_maximizer | D | 100 | 0.011 | -0.015 | 0.038 | 0.411 | 0.082 |
| heuristic | A | 100 | 0.026 | -0.003 | 0.058 | 0.105 | 0.165 |
| heuristic | B | 100 | 0.026 | -0.003 | 0.058 | 0.105 | 0.165 |
| heuristic | C | 100 | 0.026 | -0.003 | 0.058 | 0.105 | 0.165 |
| heuristic | D | 100 | 0.026 | -0.003 | 0.058 | 0.105 | 0.165 |
| parametric | A | 100 | 0.056 | 0.029 | 0.082 | 0.000 | 0.416 |
| parametric | B | 100 | 0.045 | 0.018 | 0.072 | 0.001 | 0.331 |
| parametric | C | 100 | 0.049 | 0.024 | 0.074 | 0.001 | 0.372 |
| parametric | D | 100 | 0.038 | 0.012 | 0.064 | 0.006 | 0.287 |
| random | A | 100 | 0.001 | -0.023 | 0.025 | 0.968 | 0.004 |
| random | B | 100 | 0.001 | -0.023 | 0.025 | 0.968 | 0.004 |
| random | C | 100 | 0.001 | -0.023 | 0.025 | 0.968 | 0.004 |
| random | D | 100 | 0.001 | -0.023 | 0.025 | 0.968 | 0.004 |


## Risk preferences and revealed-preference consistency

| agent_kind | condition | crra_gamma_lottery | logit_tau | n_lottery | median_gamma_portfolio_interior | share_all_in_risky | mean_ccei | n_ccei_agents | fosd_violation_rate |
|---|---|---|---|---|---|---|---|---|---|
| ev_maximizer | A | 0.039 | 0.001 | 168 |  | 1.000 | 1.000 | 100 | 0.000 |
| ev_maximizer | B | 0.039 | 0.001 | 168 |  | 1.000 | 1.000 | 100 | 0.000 |
| ev_maximizer | C | 0.039 | 0.001 | 168 |  | 1.000 | 1.000 | 100 | 0.000 |
| ev_maximizer | D | 0.039 | 0.001 | 168 |  | 1.000 | 1.000 | 100 | 0.000 |
| heuristic | A | 5.000 | 0.001 | 168 | 0.700 | 0.000 | 1.000 | 100 | 0.000 |
| heuristic | B | 5.000 | 0.001 | 168 | 0.700 | 0.000 | 1.000 | 100 | 0.000 |
| heuristic | C | 5.000 | 0.001 | 168 | 0.700 | 0.000 | 1.000 | 100 | 0.000 |
| heuristic | D | 5.000 | 0.001 | 168 | 0.700 | 0.000 | 1.000 | 100 | 0.000 |
| parametric | A | 0.338 | 0.090 | 168 | 0.750 | 0.475 | 0.999 | 100 | 0.031 |
| parametric | B | 0.383 | 0.091 | 168 | 0.850 | 0.467 | 0.999 | 100 | 0.032 |
| parametric | C | 0.362 | 0.097 | 168 | 0.775 | 0.492 | 0.999 | 100 | 0.028 |
| parametric | D | 0.187 | 0.052 | 168 | 0.800 | 0.550 | 0.998 | 100 | 0.029 |
| random | A | 1.918 | 1.668 | 168 | 1.100 | 0.008 | 0.896 | 100 | 0.332 |
| random | B | 1.918 | 1.668 | 168 | 1.100 | 0.008 | 0.896 | 100 | 0.332 |
| random | C | 1.918 | 1.668 | 168 | 1.100 | 0.008 | 0.896 | 100 | 0.332 |
| random | D | 1.918 | 1.668 | 168 | 1.100 | 0.008 | 0.896 | 100 | 0.332 |


## Probability calibration (Bayesian updating task)

| agent_kind | condition | n | brier | bayes_brier | ece | mean_abs_err_vs_bayes | grether_w_prior | se_w_prior | grether_w_lr | se_w_lr |
|---|---|---|---|---|---|---|---|---|---|---|
| ev_maximizer | A | 158 | 0.070 | 0.070 | 0.081 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ev_maximizer | B | 158 | 0.070 | 0.070 | 0.081 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ev_maximizer | C | 158 | 0.070 | 0.070 | 0.081 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ev_maximizer | D | 158 | 0.070 | 0.070 | 0.081 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| heuristic | A | 158 | 0.152 | 0.070 | 0.193 | 0.210 | -0.009 | 0.048 | 0.709 | 0.040 |
| heuristic | B | 158 | 0.152 | 0.070 | 0.193 | 0.210 | -0.009 | 0.048 | 0.709 | 0.040 |
| heuristic | C | 158 | 0.152 | 0.070 | 0.193 | 0.210 | -0.009 | 0.048 | 0.709 | 0.040 |
| heuristic | D | 158 | 0.152 | 0.070 | 0.193 | 0.210 | -0.009 | 0.048 | 0.709 | 0.040 |
| parametric | A | 158 | 0.075 | 0.070 | 0.072 | 0.046 | 0.649 | 0.042 | 0.942 | 0.035 |
| parametric | B | 158 | 0.074 | 0.070 | 0.071 | 0.046 | 0.668 | 0.042 | 0.926 | 0.035 |
| parametric | C | 158 | 0.074 | 0.070 | 0.072 | 0.048 | 0.663 | 0.042 | 0.928 | 0.035 |
| parametric | D | 158 | 0.080 | 0.070 | 0.071 | 0.051 | 0.572 | 0.039 | 0.899 | 0.032 |
| random | A | 158 | 0.370 | 0.070 | 0.412 | 0.427 | -0.099 | 0.089 | 0.053 | 0.074 |
| random | B | 158 | 0.370 | 0.070 | 0.412 | 0.427 | -0.099 | 0.089 | 0.053 | 0.074 |
| random | C | 158 | 0.370 | 0.070 | 0.412 | 0.427 | -0.099 | 0.089 | 0.053 | 0.074 |
| random | D | 158 | 0.370 | 0.070 | 0.412 | 0.427 | -0.099 | 0.089 | 0.053 | 0.074 |


## Robustness of condition contrasts across analysis specifications

| agent_kind | contrast | main | min_over_specs | max_over_specs | n_specs | share_specs_p_lt_05 |
|---|---|---|---|---|---|---|
| ev_maximizer | B - A | 0.000 | 0.000 | 0.000 | 17 | 0.000 |
| ev_maximizer | C - A | 0.000 | 0.000 | 0.000 | 17 | 0.000 |
| ev_maximizer | D - A | 0.000 | 0.000 | 0.000 | 17 | 0.000 |
| heuristic | B - A | 0.000 | 0.000 | 0.000 | 17 | 0.000 |
| heuristic | C - A | 0.000 | 0.000 | 0.000 | 17 | 0.000 |
| heuristic | D - A | 0.000 | 0.000 | 0.000 | 17 | 0.000 |
| parametric | B - A | 0.003 | 0.000 | 0.004 | 17 | 0.000 |
| parametric | C - A | 0.004 | 0.002 | 0.006 | 17 | 0.000 |
| parametric | D - A | 0.036 | 0.031 | 0.040 | 17 | 1.000 |
| random | B - A | 0.000 | 0.000 | 0.000 | 17 | 0.000 |
| random | C - A | 0.000 | 0.000 | 0.000 | 17 | 0.000 |
| random | D - A | 0.000 | 0.000 | 0.000 | 17 | 0.000 |


## Wording sensitivity: efficiency by paraphrase template (vs template 0)

| agent_kind | condition | prompt_variant | families_used | n_items | raw_eff | raw_optimal | efficiency_diff_vs_ref | efficiency_ci | efficiency_p | optimal_diff_vs_ref | optimal_ci | optimal_p |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ev_maximizer | A | 0 | 14 | 1351 | 1.000 | 1.000 |  |  |  |  |  |  |
| ev_maximizer | A | 1 | 14 | 1324 | 1.000 | 1.000 | 0.000 | [-0.000, 0.000] | 1.000 | 0.000 | [0.000, 0.000] | 1.000 |
| ev_maximizer | A | 2 | 14 | 1325 | 1.000 | 1.000 | 0.000 | [-0.000, 0.000] | 1.000 | 0.000 | [0.000, 0.000] | 1.000 |
| ev_maximizer | B | 0 | 14 | 1351 | 1.000 | 1.000 |  |  |  |  |  |  |
| ev_maximizer | B | 1 | 14 | 1324 | 1.000 | 1.000 | 0.000 | [-0.000, 0.000] | 1.000 | 0.000 | [0.000, 0.000] | 1.000 |
| ev_maximizer | B | 2 | 14 | 1325 | 1.000 | 1.000 | 0.000 | [-0.000, 0.000] | 1.000 | 0.000 | [0.000, 0.000] | 1.000 |
| ev_maximizer | C | 0 | 14 | 1351 | 1.000 | 1.000 |  |  |  |  |  |  |
| ev_maximizer | C | 1 | 14 | 1324 | 1.000 | 1.000 | 0.000 | [-0.000, 0.000] | 1.000 | 0.000 | [0.000, 0.000] | 1.000 |
| ev_maximizer | C | 2 | 14 | 1325 | 1.000 | 1.000 | 0.000 | [-0.000, 0.000] | 1.000 | 0.000 | [0.000, 0.000] | 1.000 |
| ev_maximizer | D | 0 | 14 | 1351 | 1.000 | 1.000 |  |  |  |  |  |  |
| ev_maximizer | D | 1 | 14 | 1324 | 1.000 | 1.000 | 0.000 | [-0.000, 0.000] | 1.000 | 0.000 | [0.000, 0.000] | 1.000 |
| ev_maximizer | D | 2 | 14 | 1325 | 1.000 | 1.000 | 0.000 | [-0.000, 0.000] | 1.000 | 0.000 | [0.000, 0.000] | 1.000 |
| heuristic | A | 0 | 14 | 1351 | 0.545 | 0.382 |  |  |  |  |  |  |
| heuristic | A | 1 | 14 | 1324 | 0.529 | 0.380 | -0.005 | [-0.028, 0.018] | 0.666 | -0.007 | [-0.063, 0.047] | 0.800 |
| heuristic | A | 2 | 14 | 1325 | 0.512 | 0.351 | -0.018 | [-0.043, 0.008] | 0.168 | -0.025 | [-0.084, 0.036] | 0.419 |
| heuristic | B | 0 | 14 | 1351 | 0.545 | 0.382 |  |  |  |  |  |  |
| heuristic | B | 1 | 14 | 1324 | 0.529 | 0.380 | -0.005 | [-0.028, 0.018] | 0.666 | -0.007 | [-0.063, 0.047] | 0.800 |
| heuristic | B | 2 | 14 | 1325 | 0.512 | 0.351 | -0.018 | [-0.043, 0.008] | 0.168 | -0.025 | [-0.084, 0.036] | 0.419 |
| heuristic | C | 0 | 14 | 1351 | 0.545 | 0.382 |  |  |  |  |  |  |
| heuristic | C | 1 | 14 | 1324 | 0.529 | 0.380 | -0.005 | [-0.028, 0.018] | 0.666 | -0.007 | [-0.063, 0.047] | 0.800 |
| heuristic | C | 2 | 14 | 1325 | 0.512 | 0.351 | -0.018 | [-0.043, 0.008] | 0.168 | -0.025 | [-0.084, 0.036] | 0.419 |
| heuristic | D | 0 | 14 | 1351 | 0.545 | 0.382 |  |  |  |  |  |  |
| heuristic | D | 1 | 14 | 1324 | 0.529 | 0.380 | -0.005 | [-0.028, 0.018] | 0.666 | -0.007 | [-0.063, 0.047] | 0.800 |
| heuristic | D | 2 | 14 | 1325 | 0.512 | 0.351 | -0.018 | [-0.043, 0.008] | 0.168 | -0.025 | [-0.084, 0.036] | 0.419 |
| parametric | A | 0 | 14 | 1351 | 0.785 | 0.637 |  |  |  |  |  |  |
| parametric | A | 1 | 14 | 1324 | 0.769 | 0.596 | -0.009 | [-0.033, 0.016] | 0.481 | -0.028 | [-0.089, 0.031] | 0.381 |
| parametric | A | 2 | 14 | 1325 | 0.780 | 0.656 | -0.001 | [-0.027, 0.024] | 0.912 | 0.026 | [-0.040, 0.092] | 0.445 |
| parametric | B | 0 | 14 | 1351 | 0.788 | 0.661 |  |  |  |  |  |  |
| parametric | B | 1 | 14 | 1324 | 0.776 | 0.612 | -0.005 | [-0.031, 0.020] | 0.712 | -0.040 | [-0.103, 0.023] | 0.218 |
| parametric | B | 2 | 14 | 1325 | 0.781 | 0.653 | -0.004 | [-0.030, 0.021] | 0.740 | -0.005 | [-0.068, 0.059] | 0.879 |
| parametric | C | 0 | 14 | 1351 | 0.790 | 0.665 |  |  |  |  |  |  |
| parametric | C | 1 | 14 | 1324 | 0.778 | 0.622 | -0.003 | [-0.029, 0.022] | 0.808 | -0.027 | [-0.093, 0.038] | 0.438 |
| parametric | C | 2 | 14 | 1325 | 0.781 | 0.656 | -0.005 | [-0.031, 0.020] | 0.718 | -0.002 | [-0.065, 0.062] | 0.943 |
| parametric | D | 0 | 14 | 1351 | 0.804 | 0.715 |  |  |  |  |  |  |
| parametric | D | 1 | 14 | 1324 | 0.801 | 0.706 | 0.001 | [-0.022, 0.024] | 0.913 | 0.003 | [-0.060, 0.067] | 0.921 |
| parametric | D | 2 | 14 | 1325 | 0.807 | 0.744 | 0.009 | [-0.014, 0.032] | 0.416 | 0.054 | [-0.016, 0.122] | 0.121 |
| random | A | 0 | 14 | 1351 | 0.538 | 0.302 |  |  |  |  |  |  |
| random | A | 1 | 14 | 1324 | 0.512 | 0.276 | -0.020 | [-0.051, 0.010] | 0.216 | -0.036 | [-0.089, 0.017] | 0.188 |
| random | A | 2 | 14 | 1325 | 0.526 | 0.294 | -0.008 | [-0.042, 0.024] | 0.618 | -0.019 | [-0.067, 0.032] | 0.469 |
| random | B | 0 | 14 | 1351 | 0.538 | 0.302 |  |  |  |  |  |  |
| random | B | 1 | 14 | 1324 | 0.512 | 0.276 | -0.020 | [-0.051, 0.010] | 0.216 | -0.036 | [-0.089, 0.017] | 0.188 |
| random | B | 2 | 14 | 1325 | 0.526 | 0.294 | -0.008 | [-0.042, 0.024] | 0.618 | -0.019 | [-0.067, 0.032] | 0.469 |
| random | C | 0 | 14 | 1351 | 0.538 | 0.302 |  |  |  |  |  |  |
| random | C | 1 | 14 | 1324 | 0.512 | 0.276 | -0.020 | [-0.051, 0.010] | 0.216 | -0.036 | [-0.089, 0.017] | 0.188 |
| random | C | 2 | 14 | 1325 | 0.526 | 0.294 | -0.008 | [-0.042, 0.024] | 0.618 | -0.019 | [-0.067, 0.032] | 0.469 |
| random | D | 0 | 14 | 1351 | 0.538 | 0.302 |  |  |  |  |  |  |
| random | D | 1 | 14 | 1324 | 0.512 | 0.276 | -0.020 | [-0.051, 0.010] | 0.216 | -0.036 | [-0.089, 0.017] | 0.188 |
| random | D | 2 | 14 | 1325 | 0.526 | 0.294 | -0.008 | [-0.042, 0.024] | 0.618 | -0.019 | [-0.067, 0.032] | 0.469 |


## Difficulty tiers: efficiency on standard vs hard items (families with an optimum)

| agent_kind | condition | difficulty | families_used | n_items | raw_eff | raw_optimal | efficiency_diff_vs_ref | efficiency_ci | efficiency_p | optimal_diff_vs_ref | optimal_ci | optimal_p |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ev_maximizer | A | hard | 8 | 708 | 1.000 | 1.000 | 0.000 | [0.000, 0.000] | 1.000 | 0.000 | [0.000, 0.000] | 1.000 |
| ev_maximizer | A | standard | 8 | 824 | 1.000 | 1.000 |  |  |  |  |  |  |
| ev_maximizer | B | hard | 8 | 708 | 1.000 | 1.000 | 0.000 | [0.000, 0.000] | 1.000 | 0.000 | [0.000, 0.000] | 1.000 |
| ev_maximizer | B | standard | 8 | 824 | 1.000 | 1.000 |  |  |  |  |  |  |
| ev_maximizer | C | hard | 8 | 708 | 1.000 | 1.000 | 0.000 | [0.000, 0.000] | 1.000 | 0.000 | [0.000, 0.000] | 1.000 |
| ev_maximizer | C | standard | 8 | 824 | 1.000 | 1.000 |  |  |  |  |  |  |
| ev_maximizer | D | hard | 8 | 708 | 1.000 | 1.000 | 0.000 | [0.000, 0.000] | 1.000 | 0.000 | [0.000, 0.000] | 1.000 |
| ev_maximizer | D | standard | 8 | 824 | 1.000 | 1.000 |  |  |  |  |  |  |
| heuristic | A | hard | 8 | 708 | 0.693 | 0.402 | 0.071 | [0.042, 0.102] | 0.000 | 0.044 | [-0.000, 0.088] | 0.065 |
| heuristic | A | standard | 8 | 824 | 0.660 | 0.343 |  |  |  |  |  |  |
| heuristic | B | hard | 8 | 708 | 0.693 | 0.402 | 0.071 | [0.042, 0.102] | 0.000 | 0.044 | [-0.000, 0.088] | 0.065 |
| heuristic | B | standard | 8 | 824 | 0.660 | 0.343 |  |  |  |  |  |  |
| heuristic | C | hard | 8 | 708 | 0.693 | 0.402 | 0.071 | [0.042, 0.102] | 0.000 | 0.044 | [-0.000, 0.088] | 0.065 |
| heuristic | C | standard | 8 | 824 | 0.660 | 0.343 |  |  |  |  |  |  |
| heuristic | D | hard | 8 | 708 | 0.693 | 0.402 | 0.071 | [0.042, 0.102] | 0.000 | 0.044 | [-0.000, 0.088] | 0.065 |
| heuristic | D | standard | 8 | 824 | 0.660 | 0.343 |  |  |  |  |  |  |
| parametric | A | hard | 8 | 708 | 0.827 | 0.588 | -0.008 | [-0.036, 0.021] | 0.602 | -0.051 | [-0.096, -0.004] | 0.037 |
| parametric | A | standard | 8 | 824 | 0.865 | 0.643 |  |  |  |  |  |  |
| parametric | B | hard | 8 | 708 | 0.829 | 0.595 | -0.016 | [-0.046, 0.015] | 0.286 | -0.070 | [-0.116, -0.025] | 0.006 |
| parametric | B | standard | 8 | 824 | 0.877 | 0.670 |  |  |  |  |  |  |
| parametric | C | hard | 8 | 708 | 0.831 | 0.596 | -0.014 | [-0.045, 0.016] | 0.387 | -0.071 | [-0.116, -0.027] | 0.004 |
| parametric | C | standard | 8 | 824 | 0.877 | 0.677 |  |  |  |  |  |  |
| parametric | D | hard | 8 | 708 | 0.860 | 0.679 | -0.022 | [-0.049, 0.004] | 0.101 | -0.060 | [-0.110, -0.011] | 0.021 |
| parametric | D | standard | 8 | 824 | 0.905 | 0.740 |  |  |  |  |  |  |
| random | A | hard | 8 | 708 | 0.550 | 0.296 | 0.014 | [-0.029, 0.055] | 0.508 | 0.012 | [-0.032, 0.054] | 0.590 |
| random | A | standard | 8 | 824 | 0.535 | 0.252 |  |  |  |  |  |  |
| random | B | hard | 8 | 708 | 0.550 | 0.296 | 0.014 | [-0.029, 0.055] | 0.508 | 0.012 | [-0.032, 0.054] | 0.590 |
| random | B | standard | 8 | 824 | 0.535 | 0.252 |  |  |  |  |  |  |
| random | C | hard | 8 | 708 | 0.550 | 0.296 | 0.014 | [-0.029, 0.055] | 0.508 | 0.012 | [-0.032, 0.054] | 0.590 |
| random | C | standard | 8 | 824 | 0.535 | 0.252 |  |  |  |  |  |  |
| random | D | hard | 8 | 708 | 0.550 | 0.296 | 0.014 | [-0.029, 0.055] | 0.508 | 0.012 | [-0.032, 0.054] | 0.590 |
| random | D | standard | 8 | 824 | 0.535 | 0.252 |  |  |  |  |  |  |


## Response format: answer with a one-sentence reason vs answer only (live data)

_(no data)_
