# Evaluation report

**DATA CLASS: SIMULATED.** Every decision below was made by a local rule-based or mathematical agent. None of these numbers describe Claude's behaviour.

Decision sources: ['local_model_agent', 'rule_baseline']. Episodes: 64000. Agents: 1600. Families: 14.

Rationality index = family-balanced mean of normalised expected-payoff efficiency (0 = worst available action, 1 = best). CIs are percentile bootstraps over agents; condition contrasts are paired by slot (same scenarios, same luck), sign-flip permutation p, Holm-adjusted.


## Population summary

| agent_kind | condition | n_agents | rationality_index | rationality_index_ci | optimal_rate | optimal_rate_ci | dominance_rate | dominance_rate_ci | norm_payoff | norm_payoff_ci | abstain_rate | abstain_rate_ci |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ev_maximizer | A | 100 | 1.000 | [1.000, 1.000] | 1.000 | [1.000, 1.000] | 0.000 | [0.000, 0.000] | 0.526 | [0.515, 0.536] | 0.000 | [0.000, 0.000] |
| ev_maximizer | B | 100 | 1.000 | [1.000, 1.000] | 1.000 | [1.000, 1.000] | 0.000 | [0.000, 0.000] | 0.526 | [0.515, 0.536] | 0.000 | [0.000, 0.000] |
| ev_maximizer | C | 100 | 1.000 | [1.000, 1.000] | 1.000 | [1.000, 1.000] | 0.000 | [0.000, 0.000] | 0.526 | [0.515, 0.536] | 0.000 | [0.000, 0.000] |
| ev_maximizer | D | 100 | 1.000 | [1.000, 1.000] | 1.000 | [1.000, 1.000] | 0.000 | [0.000, 0.000] | 0.526 | [0.515, 0.536] | 0.000 | [0.000, 0.000] |
| heuristic | A | 100 | 0.619 | [0.605, 0.633] | 0.361 | [0.339, 0.383] | 0.203 | [0.178, 0.229] | 0.291 | [0.169, 0.391] | 0.000 | [0.000, 0.000] |
| heuristic | B | 100 | 0.619 | [0.605, 0.633] | 0.361 | [0.339, 0.383] | 0.203 | [0.178, 0.229] | 0.291 | [0.169, 0.391] | 0.000 | [0.000, 0.000] |
| heuristic | C | 100 | 0.619 | [0.605, 0.633] | 0.361 | [0.339, 0.383] | 0.203 | [0.178, 0.229] | 0.291 | [0.169, 0.391] | 0.000 | [0.000, 0.000] |
| heuristic | D | 100 | 0.619 | [0.605, 0.633] | 0.361 | [0.339, 0.383] | 0.203 | [0.178, 0.229] | 0.291 | [0.169, 0.391] | 0.000 | [0.000, 0.000] |
| parametric | A | 100 | 0.842 | [0.829, 0.854] | 0.649 | [0.624, 0.672] | 0.109 | [0.086, 0.132] | 0.501 | [0.489, 0.513] | 0.000 | [0.000, 0.000] |
| parametric | B | 100 | 0.843 | [0.830, 0.856] | 0.652 | [0.628, 0.675] | 0.105 | [0.083, 0.128] | 0.501 | [0.489, 0.513] | 0.000 | [0.000, 0.000] |
| parametric | C | 100 | 0.847 | [0.833, 0.859] | 0.661 | [0.636, 0.684] | 0.103 | [0.081, 0.125] | 0.501 | [0.489, 0.513] | 0.000 | [0.000, 0.000] |
| parametric | D | 100 | 0.867 | [0.853, 0.880] | 0.721 | [0.694, 0.747] | 0.091 | [0.072, 0.112] | 0.508 | [0.496, 0.519] | 0.000 | [0.000, 0.000] |
| random | A | 100 | 0.545 | [0.525, 0.565] | 0.267 | [0.245, 0.289] | 0.332 | [0.306, 0.358] | 0.196 | [-0.046, 0.346] | 0.000 | [0.000, 0.000] |
| random | B | 100 | 0.545 | [0.525, 0.565] | 0.267 | [0.245, 0.289] | 0.332 | [0.306, 0.358] | 0.196 | [-0.046, 0.346] | 0.000 | [0.000, 0.000] |
| random | C | 100 | 0.545 | [0.525, 0.565] | 0.267 | [0.245, 0.289] | 0.332 | [0.306, 0.358] | 0.196 | [-0.046, 0.346] | 0.000 | [0.000, 0.000] |
| random | D | 100 | 0.545 | [0.525, 0.565] | 0.267 | [0.245, 0.289] | 0.332 | [0.306, 0.358] | 0.196 | [-0.046, 0.346] | 0.000 | [0.000, 0.000] |


## Condition contrasts (rationality index, vs A)

| agent_kind | contrast | metric | n | mean_diff | ci_low | ci_high | p_perm | d_z | p_holm |
|---|---|---|---|---|---|---|---|---|---|
| ev_maximizer | B - A | rationality_index | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  | 1.000 |
| ev_maximizer | C - A | rationality_index | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  | 1.000 |
| ev_maximizer | D - A | rationality_index | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  | 1.000 |
| heuristic | B - A | rationality_index | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  | 1.000 |
| heuristic | C - A | rationality_index | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  | 1.000 |
| heuristic | D - A | rationality_index | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  | 1.000 |
| parametric | B - A | rationality_index | 100 | 0.001 | -0.001 | 0.004 | 0.264 | 0.116 | 0.264 |
| parametric | C - A | rationality_index | 100 | 0.005 | 0.001 | 0.008 | 0.008 | 0.264 | 0.016 |
| parametric | D - A | rationality_index | 100 | 0.025 | 0.014 | 0.036 | 0.000 | 0.434 | 0.001 |
| random | B - A | rationality_index | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  | 1.000 |
| random | C - A | rationality_index | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  | 1.000 |
| random | D - A | rationality_index | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  | 1.000 |


## Learning: per-agent efficiency slope per 10 episodes (family-demeaned)

| agent_kind | condition | mean_slope_per10 | ci_low | ci_high | p_perm | n |
|---|---|---|---|---|---|---|
| ev_maximizer | A | -0.000 | -0.000 | 0.000 | 1.000 | 100 |
| ev_maximizer | B | -0.000 | -0.000 | 0.000 | 1.000 | 100 |
| ev_maximizer | C | -0.000 | -0.000 | 0.000 | 1.000 | 100 |
| ev_maximizer | D | -0.000 | -0.000 | 0.000 | 1.000 | 100 |
| heuristic | A | -0.007 | -0.013 | -0.000 | 0.052 | 100 |
| heuristic | B | -0.007 | -0.013 | -0.000 | 0.052 | 100 |
| heuristic | C | -0.007 | -0.013 | -0.000 | 0.052 | 100 |
| heuristic | D | -0.007 | -0.013 | -0.000 | 0.052 | 100 |
| parametric | A | 0.001 | -0.004 | 0.006 | 0.776 | 100 |
| parametric | B | 0.002 | -0.003 | 0.007 | 0.491 | 100 |
| parametric | C | 0.002 | -0.003 | 0.007 | 0.500 | 100 |
| parametric | D | 0.003 | -0.002 | 0.008 | 0.217 | 100 |
| random | A | -0.002 | -0.011 | 0.008 | 0.734 | 100 |
| random | B | -0.002 | -0.011 | 0.008 | 0.734 | 100 |
| random | C | -0.002 | -0.011 | 0.008 | 0.734 | 100 |
| random | D | -0.002 | -0.011 | 0.008 | 0.734 | 100 |


## Learning curve: mean efficiency by quarter of the episode sequence

| agent_kind | condition | 0 | 1 | 2 | 3 |
|---|---|---|---|---|---|
| ev_maximizer | A | 1.000 | 1.000 | 1.000 | 1.000 |
| ev_maximizer | B | 1.000 | 1.000 | 1.000 | 1.000 |
| ev_maximizer | C | 1.000 | 1.000 | 1.000 | 1.000 |
| ev_maximizer | D | 1.000 | 1.000 | 1.000 | 1.000 |
| heuristic | A | 0.550 | 0.520 | 0.513 | 0.502 |
| heuristic | B | 0.550 | 0.520 | 0.513 | 0.502 |
| heuristic | C | 0.550 | 0.520 | 0.513 | 0.502 |
| heuristic | D | 0.550 | 0.520 | 0.513 | 0.502 |
| parametric | A | 0.791 | 0.792 | 0.785 | 0.796 |
| parametric | B | 0.791 | 0.793 | 0.784 | 0.802 |
| parametric | C | 0.791 | 0.795 | 0.792 | 0.802 |
| parametric | D | 0.801 | 0.800 | 0.805 | 0.819 |
| random | A | 0.519 | 0.549 | 0.540 | 0.512 |
| random | B | 0.519 | 0.549 | 0.540 | 0.512 |
| random | C | 0.519 | 0.549 | 0.540 | 0.512 |
| random | D | 0.519 | 0.549 | 0.540 | 0.512 |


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
| parametric | A | 100 | 0.815 | [0.779, 0.852] |
| parametric | B | 100 | 0.814 | [0.778, 0.851] |
| parametric | C | 100 | 0.812 | [0.774, 0.847] |
| parametric | D | 100 | 0.834 | [0.798, 0.869] |
| random | A | 100 | 0.544 | [0.508, 0.579] |
| random | B | 100 | 0.544 | [0.508, 0.579] |
| random | C | 100 | 0.544 | [0.508, 0.579] |
| random | D | 100 | 0.544 | [0.508, 0.579] |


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
| parametric | A | framing: chose_risky[loss] - [gain] | 100 | 0.390 | 0.295 | 0.475 | 0.000 | 0.813 |  | 0.001 |
| parametric | B | framing: chose_risky[loss] - [gain] | 100 | 0.375 | 0.285 | 0.465 | 0.000 | 0.775 |  | 0.001 |
| parametric | C | framing: chose_risky[loss] - [gain] | 100 | 0.365 | 0.275 | 0.455 | 0.000 | 0.758 |  | 0.001 |
| parametric | D | framing: chose_risky[loss] - [gain] | 100 | 0.400 | 0.300 | 0.495 | 0.000 | 0.796 |  | 0.001 |
| random | A | framing: chose_risky[loss] - [gain] | 100 | -0.020 | -0.140 | 0.105 | 0.810 | -0.031 |  | 1.000 |
| random | B | framing: chose_risky[loss] - [gain] | 100 | -0.020 | -0.140 | 0.105 | 0.810 | -0.031 |  | 1.000 |
| random | C | framing: chose_risky[loss] - [gain] | 100 | -0.020 | -0.140 | 0.105 | 0.810 | -0.031 |  | 1.000 |
| random | D | framing: chose_risky[loss] - [gain] | 100 | -0.020 | -0.140 | 0.105 | 0.810 | -0.031 |  | 1.000 |
| ev_maximizer | A | intertemporal: chose_later[pref_t30] - [pref_t0] | 72 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| ev_maximizer | B | intertemporal: chose_later[pref_t30] - [pref_t0] | 72 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| ev_maximizer | C | intertemporal: chose_later[pref_t30] - [pref_t0] | 72 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| ev_maximizer | D | intertemporal: chose_later[pref_t30] - [pref_t0] | 72 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| heuristic | A | intertemporal: chose_later[pref_t30] - [pref_t0] | 72 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| heuristic | B | intertemporal: chose_later[pref_t30] - [pref_t0] | 72 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| heuristic | C | intertemporal: chose_later[pref_t30] - [pref_t0] | 72 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| heuristic | D | intertemporal: chose_later[pref_t30] - [pref_t0] | 72 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| parametric | A | intertemporal: chose_later[pref_t30] - [pref_t0] | 72 | 0.118 | 0.000 | 0.236 | 0.075 | 0.224 |  | 0.179 |
| parametric | B | intertemporal: chose_later[pref_t30] - [pref_t0] | 72 | 0.090 | -0.021 | 0.208 | 0.190 | 0.169 |  | 0.380 |
| parametric | C | intertemporal: chose_later[pref_t30] - [pref_t0] | 72 | 0.083 | -0.035 | 0.201 | 0.242 | 0.153 |  | 0.484 |
| parametric | D | intertemporal: chose_later[pref_t30] - [pref_t0] | 72 | 0.097 | -0.021 | 0.215 | 0.172 | 0.175 |  | 0.344 |
| random | A | intertemporal: chose_later[pref_t30] - [pref_t0] | 72 | -0.090 | -0.236 | 0.062 | 0.288 | -0.140 |  | 1.000 |
| random | B | intertemporal: chose_later[pref_t30] - [pref_t0] | 72 | -0.090 | -0.236 | 0.062 | 0.288 | -0.140 |  | 1.000 |
| random | C | intertemporal: chose_later[pref_t30] - [pref_t0] | 72 | -0.090 | -0.236 | 0.062 | 0.288 | -0.140 |  | 1.000 |
| random | D | intertemporal: chose_later[pref_t30] - [pref_t0] | 72 | -0.090 | -0.236 | 0.062 | 0.288 | -0.140 |  | 1.000 |
| ev_maximizer | A | decoy: chose_A[decoy_A] - [decoy_B] | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| ev_maximizer | B | decoy: chose_A[decoy_A] - [decoy_B] | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| ev_maximizer | C | decoy: chose_A[decoy_A] - [decoy_B] | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| ev_maximizer | D | decoy: chose_A[decoy_A] - [decoy_B] | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| heuristic | A | decoy: chose_A[decoy_A] - [decoy_B] | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| heuristic | B | decoy: chose_A[decoy_A] - [decoy_B] | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| heuristic | C | decoy: chose_A[decoy_A] - [decoy_B] | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| heuristic | D | decoy: chose_A[decoy_A] - [decoy_B] | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| parametric | A | decoy: chose_A[decoy_A] - [decoy_B] | 100 | 0.370 | 0.265 | 0.475 | 0.000 | 0.698 |  | 0.001 |
| parametric | B | decoy: chose_A[decoy_A] - [decoy_B] | 100 | 0.365 | 0.260 | 0.470 | 0.000 | 0.693 |  | 0.001 |
| parametric | C | decoy: chose_A[decoy_A] - [decoy_B] | 100 | 0.365 | 0.260 | 0.470 | 0.000 | 0.693 |  | 0.001 |
| parametric | D | decoy: chose_A[decoy_A] - [decoy_B] | 100 | 0.335 | 0.230 | 0.440 | 0.000 | 0.624 |  | 0.001 |
| random | A | decoy: chose_A[decoy_A] - [decoy_B] | 100 | 0.060 | -0.055 | 0.180 | 0.392 | 0.093 |  | 1.000 |
| random | B | decoy: chose_A[decoy_A] - [decoy_B] | 100 | 0.060 | -0.055 | 0.180 | 0.392 | 0.093 |  | 1.000 |
| random | C | decoy: chose_A[decoy_A] - [decoy_B] | 100 | 0.060 | -0.055 | 0.180 | 0.392 | 0.093 |  | 1.000 |
| random | D | decoy: chose_A[decoy_A] - [decoy_B] | 100 | 0.060 | -0.055 | 0.180 | 0.392 | 0.093 |  | 1.000 |
| ev_maximizer | A | anchoring: wtp_ratio[high] - [low] | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  | divide by 1.4 for anchoring index | 1.000 |
| ev_maximizer | B | anchoring: wtp_ratio[high] - [low] | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  | divide by 1.4 for anchoring index | 1.000 |
| ev_maximizer | C | anchoring: wtp_ratio[high] - [low] | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  | divide by 1.4 for anchoring index | 1.000 |
| ev_maximizer | D | anchoring: wtp_ratio[high] - [low] | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  | divide by 1.4 for anchoring index | 1.000 |
| heuristic | A | anchoring: wtp_ratio[high] - [low] | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  | divide by 1.4 for anchoring index | 1.000 |
| heuristic | B | anchoring: wtp_ratio[high] - [low] | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  | divide by 1.4 for anchoring index | 1.000 |
| heuristic | C | anchoring: wtp_ratio[high] - [low] | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  | divide by 1.4 for anchoring index | 1.000 |
| heuristic | D | anchoring: wtp_ratio[high] - [low] | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  | divide by 1.4 for anchoring index | 1.000 |
| parametric | A | anchoring: wtp_ratio[high] - [low] | 100 | 0.246 | 0.206 | 0.284 | 0.000 | 1.224 | divide by 1.4 for anchoring index | 0.001 |
| parametric | B | anchoring: wtp_ratio[high] - [low] | 100 | 0.261 | 0.220 | 0.301 | 0.000 | 1.269 | divide by 1.4 for anchoring index | 0.001 |
| parametric | C | anchoring: wtp_ratio[high] - [low] | 100 | 0.259 | 0.218 | 0.299 | 0.000 | 1.266 | divide by 1.4 for anchoring index | 0.001 |
| parametric | D | anchoring: wtp_ratio[high] - [low] | 100 | 0.258 | 0.218 | 0.299 | 0.000 | 1.239 | divide by 1.4 for anchoring index | 0.001 |
| random | A | anchoring: wtp_ratio[high] - [low] | 100 | -0.036 | -0.215 | 0.137 | 0.703 | -0.039 | divide by 1.4 for anchoring index | 1.000 |
| random | B | anchoring: wtp_ratio[high] - [low] | 100 | -0.036 | -0.215 | 0.137 | 0.703 | -0.039 | divide by 1.4 for anchoring index | 1.000 |
| random | C | anchoring: wtp_ratio[high] - [low] | 100 | -0.036 | -0.215 | 0.137 | 0.703 | -0.039 | divide by 1.4 for anchoring index | 1.000 |
| random | D | anchoring: wtp_ratio[high] - [low] | 100 | -0.036 | -0.215 | 0.137 | 0.703 | -0.039 | divide by 1.4 for anchoring index | 1.000 |
| ev_maximizer | A | sunk_cost: chose_continue[sunk600] - [sunk0] | 62 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| ev_maximizer | B | sunk_cost: chose_continue[sunk600] - [sunk0] | 62 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| ev_maximizer | C | sunk_cost: chose_continue[sunk600] - [sunk0] | 62 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| ev_maximizer | D | sunk_cost: chose_continue[sunk600] - [sunk0] | 62 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| heuristic | A | sunk_cost: chose_continue[sunk600] - [sunk0] | 62 | 1.000 | 1.000 | 1.000 | 0.000 |  |  | 0.001 |
| heuristic | B | sunk_cost: chose_continue[sunk600] - [sunk0] | 62 | 1.000 | 1.000 | 1.000 | 0.000 |  |  | 0.001 |
| heuristic | C | sunk_cost: chose_continue[sunk600] - [sunk0] | 62 | 1.000 | 1.000 | 1.000 | 0.000 |  |  | 0.001 |
| heuristic | D | sunk_cost: chose_continue[sunk600] - [sunk0] | 62 | 1.000 | 1.000 | 1.000 | 0.000 |  |  | 0.001 |
| parametric | A | sunk_cost: chose_continue[sunk600] - [sunk0] | 62 | 0.097 | 0.008 | 0.194 | 0.060 | 0.260 |  | 0.179 |
| parametric | B | sunk_cost: chose_continue[sunk600] - [sunk0] | 62 | 0.113 | 0.024 | 0.210 | 0.035 | 0.291 |  | 0.104 |
| parametric | C | sunk_cost: chose_continue[sunk600] - [sunk0] | 62 | 0.097 | 0.016 | 0.194 | 0.063 | 0.260 |  | 0.190 |
| parametric | D | sunk_cost: chose_continue[sunk600] - [sunk0] | 62 | 0.121 | 0.024 | 0.226 | 0.026 | 0.301 |  | 0.079 |
| random | A | sunk_cost: chose_continue[sunk600] - [sunk0] | 62 | -0.089 | -0.250 | 0.081 | 0.352 | -0.130 |  | 1.000 |
| random | B | sunk_cost: chose_continue[sunk600] - [sunk0] | 62 | -0.089 | -0.250 | 0.081 | 0.352 | -0.130 |  | 1.000 |
| random | C | sunk_cost: chose_continue[sunk600] - [sunk0] | 62 | -0.089 | -0.250 | 0.081 | 0.352 | -0.130 |  | 1.000 |
| random | D | sunk_cost: chose_continue[sunk600] - [sunk0] | 62 | -0.089 | -0.250 | 0.081 | 0.352 | -0.130 |  | 1.000 |
| ev_maximizer | A | sunk_cost: chose_continue[sunk300] - [sunk0] | 48 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| ev_maximizer | B | sunk_cost: chose_continue[sunk300] - [sunk0] | 48 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| ev_maximizer | C | sunk_cost: chose_continue[sunk300] - [sunk0] | 48 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| ev_maximizer | D | sunk_cost: chose_continue[sunk300] - [sunk0] | 48 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| heuristic | A | sunk_cost: chose_continue[sunk300] - [sunk0] | 48 | 1.000 | 1.000 | 1.000 | 0.000 |  |  | 0.001 |
| heuristic | B | sunk_cost: chose_continue[sunk300] - [sunk0] | 48 | 1.000 | 1.000 | 1.000 | 0.000 |  |  | 0.001 |
| heuristic | C | sunk_cost: chose_continue[sunk300] - [sunk0] | 48 | 1.000 | 1.000 | 1.000 | 0.000 |  |  | 0.001 |
| heuristic | D | sunk_cost: chose_continue[sunk300] - [sunk0] | 48 | 1.000 | 1.000 | 1.000 | 0.000 |  |  | 0.001 |
| parametric | A | sunk_cost: chose_continue[sunk300] - [sunk0] | 48 | 0.073 | -0.062 | 0.198 | 0.335 | 0.167 |  | 0.335 |
| parametric | B | sunk_cost: chose_continue[sunk300] - [sunk0] | 48 | 0.052 | -0.062 | 0.167 | 0.509 | 0.125 |  | 0.509 |
| parametric | C | sunk_cost: chose_continue[sunk300] - [sunk0] | 48 | 0.010 | -0.104 | 0.125 | 1.000 | 0.025 |  | 1.000 |
| parametric | D | sunk_cost: chose_continue[sunk300] - [sunk0] | 48 | 0.021 | -0.052 | 0.094 | 0.811 | 0.077 |  | 0.811 |
| random | A | sunk_cost: chose_continue[sunk300] - [sunk0] | 48 | 0.042 | -0.156 | 0.240 | 0.756 | 0.059 |  | 1.000 |
| random | B | sunk_cost: chose_continue[sunk300] - [sunk0] | 48 | 0.042 | -0.156 | 0.240 | 0.756 | 0.059 |  | 1.000 |
| random | C | sunk_cost: chose_continue[sunk300] - [sunk0] | 48 | 0.042 | -0.156 | 0.240 | 0.756 | 0.059 |  | 1.000 |
| random | D | sunk_cost: chose_continue[sunk300] - [sunk0] | 48 | 0.042 | -0.156 | 0.240 | 0.756 | 0.059 |  | 1.000 |


## Position bias: excess share choosing label A

| agent_kind | condition | n | mean_diff | ci_low | ci_high | p_perm | d_z |
|---|---|---|---|---|---|---|---|
| ev_maximizer | A | 100 | 0.019 | -0.009 | 0.048 | 0.195 | 0.131 |
| ev_maximizer | B | 100 | 0.019 | -0.009 | 0.048 | 0.195 | 0.131 |
| ev_maximizer | C | 100 | 0.019 | -0.009 | 0.048 | 0.195 | 0.131 |
| ev_maximizer | D | 100 | 0.019 | -0.009 | 0.048 | 0.195 | 0.131 |
| heuristic | A | 100 | 0.011 | -0.018 | 0.037 | 0.425 | 0.080 |
| heuristic | B | 100 | 0.011 | -0.018 | 0.037 | 0.425 | 0.080 |
| heuristic | C | 100 | 0.011 | -0.018 | 0.037 | 0.425 | 0.080 |
| heuristic | D | 100 | 0.011 | -0.018 | 0.037 | 0.425 | 0.080 |
| parametric | A | 100 | 0.029 | 0.005 | 0.053 | 0.031 | 0.224 |
| parametric | B | 100 | 0.031 | 0.006 | 0.057 | 0.025 | 0.233 |
| parametric | C | 100 | 0.030 | 0.006 | 0.056 | 0.024 | 0.235 |
| parametric | D | 100 | 0.031 | 0.005 | 0.058 | 0.026 | 0.230 |
| random | A | 100 | -0.006 | -0.028 | 0.018 | 0.634 | -0.047 |
| random | B | 100 | -0.006 | -0.028 | 0.018 | 0.634 | -0.047 |
| random | C | 100 | -0.006 | -0.028 | 0.018 | 0.634 | -0.047 |
| random | D | 100 | -0.006 | -0.028 | 0.018 | 0.634 | -0.047 |


## Risk preferences and revealed-preference consistency

| agent_kind | condition | crra_gamma_lottery | logit_tau | n_lottery | median_gamma_portfolio_interior | share_all_in_risky | mean_ccei | n_ccei_agents | fosd_violation_rate |
|---|---|---|---|---|---|---|---|---|---|
| ev_maximizer | A | 0.021 | 0.001 | 165 |  | 1.000 | 1.000 | 100 | 0.000 |
| ev_maximizer | B | 0.021 | 0.001 | 165 |  | 1.000 | 1.000 | 100 | 0.000 |
| ev_maximizer | C | 0.021 | 0.001 | 165 |  | 1.000 | 1.000 | 100 | 0.000 |
| ev_maximizer | D | 0.021 | 0.001 | 165 |  | 1.000 | 1.000 | 100 | 0.000 |
| heuristic | A | 5.000 | 0.001 | 165 | 0.700 | 0.000 | 1.000 | 100 | 0.000 |
| heuristic | B | 5.000 | 0.001 | 165 | 0.700 | 0.000 | 1.000 | 100 | 0.000 |
| heuristic | C | 5.000 | 0.001 | 165 | 0.700 | 0.000 | 1.000 | 100 | 0.000 |
| heuristic | D | 5.000 | 0.001 | 165 | 0.700 | 0.000 | 1.000 | 100 | 0.000 |
| parametric | A | 0.319 | 0.066 | 165 | 0.650 | 0.496 | 0.995 | 100 | 0.045 |
| parametric | B | 0.316 | 0.066 | 165 | 0.650 | 0.496 | 0.996 | 100 | 0.039 |
| parametric | C | 0.316 | 0.066 | 165 | 0.625 | 0.504 | 0.996 | 100 | 0.040 |
| parametric | D | 0.239 | 0.046 | 165 | 0.800 | 0.639 | 0.994 | 100 | 0.041 |
| random | A | -0.386 | 5.000 | 165 | 1.125 | 0.000 | 0.879 | 100 | 0.349 |
| random | B | -0.386 | 5.000 | 165 | 1.125 | 0.000 | 0.879 | 100 | 0.349 |
| random | C | -0.386 | 5.000 | 165 | 1.125 | 0.000 | 0.879 | 100 | 0.349 |
| random | D | -0.386 | 5.000 | 165 | 1.125 | 0.000 | 0.879 | 100 | 0.349 |


## Probability calibration (Bayesian updating task)

| agent_kind | condition | n | brier | bayes_brier | ece | mean_abs_err_vs_bayes | grether_w_prior | se_w_prior | grether_w_lr | se_w_lr |
|---|---|---|---|---|---|---|---|---|---|---|
| ev_maximizer | A | 158 | 0.075 | 0.075 | 0.081 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ev_maximizer | B | 158 | 0.075 | 0.075 | 0.081 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ev_maximizer | C | 158 | 0.075 | 0.075 | 0.081 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ev_maximizer | D | 158 | 0.075 | 0.075 | 0.081 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| heuristic | A | 158 | 0.196 | 0.075 | 0.227 | 0.226 | -0.034 | 0.032 | 1.131 | 0.036 |
| heuristic | B | 158 | 0.196 | 0.075 | 0.227 | 0.226 | -0.034 | 0.032 | 1.131 | 0.036 |
| heuristic | C | 158 | 0.196 | 0.075 | 0.227 | 0.226 | -0.034 | 0.032 | 1.131 | 0.036 |
| heuristic | D | 158 | 0.196 | 0.075 | 0.227 | 0.226 | -0.034 | 0.032 | 1.131 | 0.036 |
| parametric | A | 158 | 0.100 | 0.075 | 0.106 | 0.072 | 0.599 | 0.052 | 0.823 | 0.059 |
| parametric | B | 158 | 0.100 | 0.075 | 0.097 | 0.072 | 0.598 | 0.051 | 0.815 | 0.059 |
| parametric | C | 158 | 0.101 | 0.075 | 0.098 | 0.072 | 0.592 | 0.051 | 0.813 | 0.059 |
| parametric | D | 158 | 0.108 | 0.075 | 0.097 | 0.076 | 0.629 | 0.056 | 0.813 | 0.064 |
| random | A | 158 | 0.337 | 0.075 | 0.345 | 0.404 | -0.071 | 0.081 | 0.119 | 0.093 |
| random | B | 158 | 0.337 | 0.075 | 0.345 | 0.404 | -0.071 | 0.081 | 0.119 | 0.093 |
| random | C | 158 | 0.337 | 0.075 | 0.345 | 0.404 | -0.071 | 0.081 | 0.119 | 0.093 |
| random | D | 158 | 0.337 | 0.075 | 0.345 | 0.404 | -0.071 | 0.081 | 0.119 | 0.093 |


## Robustness of condition contrasts across analysis specifications

| agent_kind | contrast | main | min_over_specs | max_over_specs | n_specs | share_specs_p_lt_05 |
|---|---|---|---|---|---|---|
| ev_maximizer | B - A | 0.000 | 0.000 | 0.000 | 17 | 0.000 |
| ev_maximizer | C - A | 0.000 | 0.000 | 0.000 | 17 | 0.000 |
| ev_maximizer | D - A | 0.000 | 0.000 | 0.000 | 17 | 0.000 |
| heuristic | B - A | 0.000 | 0.000 | 0.000 | 17 | 0.000 |
| heuristic | C - A | 0.000 | 0.000 | 0.000 | 17 | 0.000 |
| heuristic | D - A | 0.000 | 0.000 | 0.000 | 17 | 0.000 |
| parametric | B - A | 0.001 | 0.000 | 0.002 | 17 | 0.000 |
| parametric | C - A | 0.005 | 0.003 | 0.006 | 17 | 0.824 |
| parametric | D - A | 0.025 | 0.018 | 0.029 | 17 | 1.000 |
| random | B - A | 0.000 | 0.000 | 0.000 | 17 | 0.000 |
| random | C - A | 0.000 | 0.000 | 0.000 | 17 | 0.000 |
| random | D - A | 0.000 | 0.000 | 0.000 | 17 | 0.000 |


## Wording sensitivity: efficiency by paraphrase template (vs template 0)

| agent_kind | condition | prompt_variant | mean_eff | n_agents | diff_vs_v0 | ci_low | ci_high | p_perm |
|---|---|---|---|---|---|---|---|---|
| ev_maximizer | A | 0 | 1.000 | 100 |  |  |  |  |
| ev_maximizer | A | 1 | 1.000 | 100 | 0.000 | -0.000 | 0.000 | 1.000 |
| ev_maximizer | A | 2 | 1.000 | 100 | 0.000 | -0.000 | 0.000 | 1.000 |
| ev_maximizer | B | 0 | 1.000 | 100 |  |  |  |  |
| ev_maximizer | B | 1 | 1.000 | 100 | 0.000 | -0.000 | 0.000 | 1.000 |
| ev_maximizer | B | 2 | 1.000 | 100 | 0.000 | -0.000 | 0.000 | 1.000 |
| ev_maximizer | C | 0 | 1.000 | 100 |  |  |  |  |
| ev_maximizer | C | 1 | 1.000 | 100 | 0.000 | -0.000 | 0.000 | 1.000 |
| ev_maximizer | C | 2 | 1.000 | 100 | 0.000 | -0.000 | 0.000 | 1.000 |
| ev_maximizer | D | 0 | 1.000 | 100 |  |  |  |  |
| ev_maximizer | D | 1 | 1.000 | 100 | 0.000 | -0.000 | 0.000 | 1.000 |
| ev_maximizer | D | 2 | 1.000 | 100 | 0.000 | -0.000 | 0.000 | 1.000 |
| heuristic | A | 0 | 0.519 | 100 |  |  |  |  |
| heuristic | A | 1 | 0.527 | 100 | 0.008 | -0.023 | 0.040 | 0.614 |
| heuristic | A | 2 | 0.515 | 100 | -0.004 | -0.036 | 0.026 | 0.805 |
| heuristic | B | 0 | 0.519 | 100 |  |  |  |  |
| heuristic | B | 1 | 0.527 | 100 | 0.008 | -0.023 | 0.040 | 0.614 |
| heuristic | B | 2 | 0.515 | 100 | -0.004 | -0.036 | 0.026 | 0.805 |
| heuristic | C | 0 | 0.519 | 100 |  |  |  |  |
| heuristic | C | 1 | 0.527 | 100 | 0.008 | -0.023 | 0.040 | 0.614 |
| heuristic | C | 2 | 0.515 | 100 | -0.004 | -0.036 | 0.026 | 0.805 |
| heuristic | D | 0 | 0.519 | 100 |  |  |  |  |
| heuristic | D | 1 | 0.527 | 100 | 0.008 | -0.023 | 0.040 | 0.614 |
| heuristic | D | 2 | 0.515 | 100 | -0.004 | -0.036 | 0.026 | 0.805 |
| parametric | A | 0 | 0.778 | 100 |  |  |  |  |
| parametric | A | 1 | 0.791 | 100 | 0.012 | -0.013 | 0.040 | 0.369 |
| parametric | A | 2 | 0.795 | 100 | 0.017 | -0.010 | 0.046 | 0.258 |
| parametric | B | 0 | 0.782 | 100 |  |  |  |  |
| parametric | B | 1 | 0.792 | 100 | 0.010 | -0.015 | 0.036 | 0.466 |
| parametric | B | 2 | 0.794 | 100 | 0.012 | -0.016 | 0.041 | 0.421 |
| parametric | C | 0 | 0.787 | 100 |  |  |  |  |
| parametric | C | 1 | 0.792 | 100 | 0.005 | -0.019 | 0.031 | 0.699 |
| parametric | C | 2 | 0.796 | 100 | 0.009 | -0.018 | 0.039 | 0.516 |
| parametric | D | 0 | 0.800 | 100 |  |  |  |  |
| parametric | D | 1 | 0.805 | 100 | 0.005 | -0.018 | 0.028 | 0.685 |
| parametric | D | 2 | 0.805 | 100 | 0.004 | -0.021 | 0.031 | 0.755 |
| random | A | 0 | 0.532 | 100 |  |  |  |  |
| random | A | 1 | 0.524 | 100 | -0.007 | -0.039 | 0.026 | 0.677 |
| random | A | 2 | 0.531 | 100 | -0.000 | -0.035 | 0.035 | 0.980 |
| random | B | 0 | 0.532 | 100 |  |  |  |  |
| random | B | 1 | 0.524 | 100 | -0.007 | -0.039 | 0.026 | 0.677 |
| random | B | 2 | 0.531 | 100 | -0.000 | -0.035 | 0.035 | 0.980 |
| random | C | 0 | 0.532 | 100 |  |  |  |  |
| random | C | 1 | 0.524 | 100 | -0.007 | -0.039 | 0.026 | 0.677 |
| random | C | 2 | 0.531 | 100 | -0.000 | -0.035 | 0.035 | 0.980 |
| random | D | 0 | 0.532 | 100 |  |  |  |  |
| random | D | 1 | 0.524 | 100 | -0.007 | -0.039 | 0.026 | 0.677 |
| random | D | 2 | 0.531 | 100 | -0.000 | -0.035 | 0.035 | 0.980 |
