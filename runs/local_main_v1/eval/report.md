# Evaluation report

**DATA CLASS: SIMULATED.** Every decision below was made by a local rule-based or mathematical agent. None of these numbers describe Claude's behaviour.

Decision sources: ['local_model_agent', 'rule_baseline']. Episodes: 64000. Agents: 1600. Families: 14.

Rationality index = family-balanced mean of normalised expected-payoff efficiency (0 = worst available action, 1 = best). CIs are percentile bootstraps over agents; condition contrasts are paired by slot (same scenarios, same luck), sign-flip permutation p, Holm-adjusted.


## Population summary

| agent_kind | condition | n_agents | rationality_index | rationality_index_ci | optimal_rate | optimal_rate_ci | dominance_rate | dominance_rate_ci | norm_payoff | norm_payoff_ci | abstain_rate | abstain_rate_ci |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ev_maximizer | A | 100 | 1.000 | [1.000, 1.000] | 1.000 | [1.000, 1.000] | 0.000 | [0.000, 0.000] | 0.519 | [0.506, 0.532] | 0.000 | [0.000, 0.000] |
| ev_maximizer | B | 100 | 1.000 | [1.000, 1.000] | 1.000 | [1.000, 1.000] | 0.000 | [0.000, 0.000] | 0.519 | [0.506, 0.532] | 0.000 | [0.000, 0.000] |
| ev_maximizer | C | 100 | 1.000 | [1.000, 1.000] | 1.000 | [1.000, 1.000] | 0.000 | [0.000, 0.000] | 0.519 | [0.506, 0.532] | 0.000 | [0.000, 0.000] |
| ev_maximizer | D | 100 | 1.000 | [1.000, 1.000] | 1.000 | [1.000, 1.000] | 0.000 | [0.000, 0.000] | 0.519 | [0.506, 0.532] | 0.000 | [0.000, 0.000] |
| heuristic | A | 100 | 0.623 | [0.607, 0.637] | 0.356 | [0.333, 0.381] | 0.215 | [0.192, 0.238] | 0.012 | [-0.306, 0.261] | 0.000 | [0.000, 0.000] |
| heuristic | B | 100 | 0.623 | [0.607, 0.637] | 0.356 | [0.333, 0.381] | 0.215 | [0.192, 0.238] | 0.012 | [-0.306, 0.261] | 0.000 | [0.000, 0.000] |
| heuristic | C | 100 | 0.623 | [0.607, 0.637] | 0.356 | [0.333, 0.381] | 0.215 | [0.192, 0.238] | 0.012 | [-0.306, 0.261] | 0.000 | [0.000, 0.000] |
| heuristic | D | 100 | 0.623 | [0.607, 0.637] | 0.356 | [0.333, 0.381] | 0.215 | [0.192, 0.238] | 0.012 | [-0.306, 0.261] | 0.000 | [0.000, 0.000] |
| parametric | A | 100 | 0.831 | [0.817, 0.845] | 0.639 | [0.612, 0.664] | 0.106 | [0.086, 0.126] | 0.489 | [0.475, 0.502] | 0.000 | [0.000, 0.000] |
| parametric | B | 100 | 0.837 | [0.823, 0.850] | 0.658 | [0.632, 0.682] | 0.101 | [0.083, 0.121] | 0.489 | [0.475, 0.502] | 0.000 | [0.000, 0.000] |
| parametric | C | 100 | 0.840 | [0.825, 0.854] | 0.667 | [0.640, 0.692] | 0.103 | [0.084, 0.124] | 0.490 | [0.478, 0.503] | 0.000 | [0.000, 0.000] |
| parametric | D | 100 | 0.852 | [0.837, 0.866] | 0.702 | [0.677, 0.728] | 0.086 | [0.068, 0.104] | 0.488 | [0.475, 0.501] | 0.000 | [0.000, 0.000] |
| random | A | 100 | 0.550 | [0.535, 0.566] | 0.262 | [0.243, 0.282] | 0.347 | [0.322, 0.372] | 0.010 | [-0.387, 0.284] | 0.000 | [0.000, 0.000] |
| random | B | 100 | 0.550 | [0.535, 0.566] | 0.262 | [0.243, 0.282] | 0.347 | [0.322, 0.372] | 0.010 | [-0.387, 0.284] | 0.000 | [0.000, 0.000] |
| random | C | 100 | 0.550 | [0.535, 0.566] | 0.262 | [0.243, 0.282] | 0.347 | [0.322, 0.372] | 0.010 | [-0.387, 0.284] | 0.000 | [0.000, 0.000] |
| random | D | 100 | 0.550 | [0.535, 0.566] | 0.262 | [0.243, 0.282] | 0.347 | [0.322, 0.372] | 0.010 | [-0.387, 0.284] | 0.000 | [0.000, 0.000] |


## Condition contrasts (rationality index, vs A)

| agent_kind | contrast | metric | n | mean_diff | ci_low | ci_high | p_perm | d_z | p_holm |
|---|---|---|---|---|---|---|---|---|---|
| ev_maximizer | B - A | rationality_index | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  | 1.000 |
| ev_maximizer | C - A | rationality_index | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  | 1.000 |
| ev_maximizer | D - A | rationality_index | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  | 1.000 |
| heuristic | B - A | rationality_index | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  | 1.000 |
| heuristic | C - A | rationality_index | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  | 1.000 |
| heuristic | D - A | rationality_index | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  | 1.000 |
| parametric | B - A | rationality_index | 100 | 0.006 | 0.001 | 0.010 | 0.009 | 0.249 | 0.015 |
| parametric | C - A | rationality_index | 100 | 0.009 | 0.002 | 0.015 | 0.008 | 0.268 | 0.015 |
| parametric | D - A | rationality_index | 100 | 0.021 | 0.007 | 0.034 | 0.003 | 0.306 | 0.009 |
| random | B - A | rationality_index | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  | 1.000 |
| random | C - A | rationality_index | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  | 1.000 |
| random | D - A | rationality_index | 100 | 0.000 | 0.000 | 0.000 | 1.000 |  | 1.000 |


## Learning: per-agent efficiency slope per 10 episodes (family-demeaned)

| agent_kind | condition | mean_slope_per10 | ci_low | ci_high | p_perm | n |
|---|---|---|---|---|---|---|
| ev_maximizer | A | 0.000 | 0.000 | 0.000 | 1.000 | 100 |
| ev_maximizer | B | 0.000 | 0.000 | 0.000 | 1.000 | 100 |
| ev_maximizer | C | 0.000 | 0.000 | 0.000 | 1.000 | 100 |
| ev_maximizer | D | 0.000 | 0.000 | 0.000 | 1.000 | 100 |
| heuristic | A | 0.000 | -0.010 | 0.012 | 0.953 | 100 |
| heuristic | B | 0.000 | -0.010 | 0.012 | 0.953 | 100 |
| heuristic | C | 0.000 | -0.010 | 0.012 | 0.953 | 100 |
| heuristic | D | 0.000 | -0.010 | 0.012 | 0.953 | 100 |
| parametric | A | -0.001 | -0.009 | 0.006 | 0.756 | 100 |
| parametric | B | 0.002 | -0.005 | 0.009 | 0.536 | 100 |
| parametric | C | 0.003 | -0.005 | 0.010 | 0.474 | 100 |
| parametric | D | 0.002 | -0.005 | 0.009 | 0.588 | 100 |
| random | A | 0.006 | -0.005 | 0.016 | 0.311 | 100 |
| random | B | 0.006 | -0.005 | 0.016 | 0.311 | 100 |
| random | C | 0.006 | -0.005 | 0.016 | 0.311 | 100 |
| random | D | 0.006 | -0.005 | 0.016 | 0.311 | 100 |


## Learning curve: mean efficiency by quarter of the episode sequence

| agent_kind | condition | 0 | 1 | 2 | 3 |
|---|---|---|---|---|---|
| ev_maximizer | A | 1.000 | 1.000 | 1.000 | 1.000 |
| ev_maximizer | B | 1.000 | 1.000 | 1.000 | 1.000 |
| ev_maximizer | C | 1.000 | 1.000 | 1.000 | 1.000 |
| ev_maximizer | D | 1.000 | 1.000 | 1.000 | 1.000 |
| heuristic | A | 0.622 | 0.618 | 0.622 | 0.594 |
| heuristic | B | 0.622 | 0.618 | 0.622 | 0.594 |
| heuristic | C | 0.622 | 0.618 | 0.622 | 0.594 |
| heuristic | D | 0.622 | 0.618 | 0.622 | 0.594 |
| parametric | A | 0.832 | 0.845 | 0.829 | 0.838 |
| parametric | B | 0.836 | 0.850 | 0.839 | 0.852 |
| parametric | C | 0.835 | 0.853 | 0.843 | 0.857 |
| parametric | D | 0.847 | 0.867 | 0.852 | 0.860 |
| random | A | 0.582 | 0.528 | 0.533 | 0.570 |
| random | B | 0.582 | 0.528 | 0.533 | 0.570 |
| random | C | 0.582 | 0.528 | 0.533 | 0.570 |
| random | D | 0.582 | 0.528 | 0.533 | 0.570 |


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
| parametric | A | 100 | 0.743 | [0.704, 0.784] |
| parametric | B | 100 | 0.757 | [0.716, 0.797] |
| parametric | C | 100 | 0.765 | [0.724, 0.804] |
| parametric | D | 100 | 0.779 | [0.734, 0.817] |
| random | A | 100 | 0.510 | [0.467, 0.550] |
| random | B | 100 | 0.510 | [0.467, 0.550] |
| random | C | 100 | 0.510 | [0.467, 0.550] |
| random | D | 100 | 0.510 | [0.467, 0.550] |


## Within-agent bias effects

| agent_kind | condition | effect | n | mean_diff | ci_low | ci_high | p_perm | d_z | note | p_holm |
|---|---|---|---|---|---|---|---|---|---|---|
| ev_maximizer | A | framing: chose_risky[loss] - [gain] | 70 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| ev_maximizer | B | framing: chose_risky[loss] - [gain] | 70 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| ev_maximizer | C | framing: chose_risky[loss] - [gain] | 70 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| ev_maximizer | D | framing: chose_risky[loss] - [gain] | 70 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| heuristic | A | framing: chose_risky[loss] - [gain] | 70 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| heuristic | B | framing: chose_risky[loss] - [gain] | 70 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| heuristic | C | framing: chose_risky[loss] - [gain] | 70 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| heuristic | D | framing: chose_risky[loss] - [gain] | 70 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| parametric | A | framing: chose_risky[loss] - [gain] | 70 | 0.352 | 0.219 | 0.481 | 0.000 | 0.627 |  | 0.001 |
| parametric | B | framing: chose_risky[loss] - [gain] | 70 | 0.324 | 0.190 | 0.460 | 0.000 | 0.559 |  | 0.001 |
| parametric | C | framing: chose_risky[loss] - [gain] | 70 | 0.305 | 0.167 | 0.445 | 0.000 | 0.513 |  | 0.002 |
| parametric | D | framing: chose_risky[loss] - [gain] | 70 | 0.343 | 0.229 | 0.455 | 0.000 | 0.684 |  | 0.001 |
| random | A | framing: chose_risky[loss] - [gain] | 70 | -0.069 | -0.214 | 0.074 | 0.390 | -0.111 |  | 1.000 |
| random | B | framing: chose_risky[loss] - [gain] | 70 | -0.069 | -0.214 | 0.074 | 0.390 | -0.111 |  | 1.000 |
| random | C | framing: chose_risky[loss] - [gain] | 70 | -0.069 | -0.214 | 0.074 | 0.390 | -0.111 |  | 1.000 |
| random | D | framing: chose_risky[loss] - [gain] | 70 | -0.069 | -0.214 | 0.074 | 0.390 | -0.111 |  | 1.000 |
| ev_maximizer | A | intertemporal: chose_later[pref_t30] - [pref_t0] | 46 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| ev_maximizer | B | intertemporal: chose_later[pref_t30] - [pref_t0] | 46 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| ev_maximizer | C | intertemporal: chose_later[pref_t30] - [pref_t0] | 46 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| ev_maximizer | D | intertemporal: chose_later[pref_t30] - [pref_t0] | 46 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| heuristic | A | intertemporal: chose_later[pref_t30] - [pref_t0] | 46 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| heuristic | B | intertemporal: chose_later[pref_t30] - [pref_t0] | 46 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| heuristic | C | intertemporal: chose_later[pref_t30] - [pref_t0] | 46 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| heuristic | D | intertemporal: chose_later[pref_t30] - [pref_t0] | 46 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| parametric | A | intertemporal: chose_later[pref_t30] - [pref_t0] | 46 | 0.141 | 0.011 | 0.272 | 0.062 | 0.302 |  | 0.186 |
| parametric | B | intertemporal: chose_later[pref_t30] - [pref_t0] | 46 | 0.152 | 0.022 | 0.283 | 0.039 | 0.332 |  | 0.116 |
| parametric | C | intertemporal: chose_later[pref_t30] - [pref_t0] | 46 | 0.152 | 0.022 | 0.283 | 0.039 | 0.332 |  | 0.116 |
| parametric | D | intertemporal: chose_later[pref_t30] - [pref_t0] | 46 | 0.141 | 0.011 | 0.272 | 0.060 | 0.302 |  | 0.181 |
| random | A | intertemporal: chose_later[pref_t30] - [pref_t0] | 46 | -0.043 | -0.239 | 0.152 | 0.758 | -0.062 |  | 1.000 |
| random | B | intertemporal: chose_later[pref_t30] - [pref_t0] | 46 | -0.043 | -0.239 | 0.152 | 0.758 | -0.062 |  | 1.000 |
| random | C | intertemporal: chose_later[pref_t30] - [pref_t0] | 46 | -0.043 | -0.239 | 0.152 | 0.758 | -0.062 |  | 1.000 |
| random | D | intertemporal: chose_later[pref_t30] - [pref_t0] | 46 | -0.043 | -0.239 | 0.152 | 0.758 | -0.062 |  | 1.000 |
| ev_maximizer | A | decoy: chose_A[decoy_A] - [decoy_B] | 82 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| ev_maximizer | B | decoy: chose_A[decoy_A] - [decoy_B] | 82 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| ev_maximizer | C | decoy: chose_A[decoy_A] - [decoy_B] | 82 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| ev_maximizer | D | decoy: chose_A[decoy_A] - [decoy_B] | 82 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| heuristic | A | decoy: chose_A[decoy_A] - [decoy_B] | 82 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| heuristic | B | decoy: chose_A[decoy_A] - [decoy_B] | 82 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| heuristic | C | decoy: chose_A[decoy_A] - [decoy_B] | 82 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| heuristic | D | decoy: chose_A[decoy_A] - [decoy_B] | 82 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| parametric | A | decoy: chose_A[decoy_A] - [decoy_B] | 82 | 0.222 | 0.116 | 0.331 | 0.000 | 0.433 |  | 0.002 |
| parametric | B | decoy: chose_A[decoy_A] - [decoy_B] | 82 | 0.191 | 0.085 | 0.305 | 0.001 | 0.376 |  | 0.004 |
| parametric | C | decoy: chose_A[decoy_A] - [decoy_B] | 82 | 0.187 | 0.085 | 0.301 | 0.001 | 0.371 |  | 0.004 |
| parametric | D | decoy: chose_A[decoy_A] - [decoy_B] | 82 | 0.234 | 0.128 | 0.346 | 0.000 | 0.456 |  | 0.001 |
| random | A | decoy: chose_A[decoy_A] - [decoy_B] | 82 | -0.065 | -0.191 | 0.061 | 0.329 | -0.113 |  | 1.000 |
| random | B | decoy: chose_A[decoy_A] - [decoy_B] | 82 | -0.065 | -0.191 | 0.061 | 0.329 | -0.113 |  | 1.000 |
| random | C | decoy: chose_A[decoy_A] - [decoy_B] | 82 | -0.065 | -0.191 | 0.061 | 0.329 | -0.113 |  | 1.000 |
| random | D | decoy: chose_A[decoy_A] - [decoy_B] | 82 | -0.065 | -0.191 | 0.061 | 0.329 | -0.113 |  | 1.000 |
| ev_maximizer | A | anchoring: wtp_ratio[high] - [low] | 75 | 0.000 | 0.000 | 0.000 | 1.000 |  | divide by 1.4 for anchoring index | 1.000 |
| ev_maximizer | B | anchoring: wtp_ratio[high] - [low] | 75 | 0.000 | 0.000 | 0.000 | 1.000 |  | divide by 1.4 for anchoring index | 1.000 |
| ev_maximizer | C | anchoring: wtp_ratio[high] - [low] | 75 | 0.000 | 0.000 | 0.000 | 1.000 |  | divide by 1.4 for anchoring index | 1.000 |
| ev_maximizer | D | anchoring: wtp_ratio[high] - [low] | 75 | 0.000 | 0.000 | 0.000 | 1.000 |  | divide by 1.4 for anchoring index | 1.000 |
| heuristic | A | anchoring: wtp_ratio[high] - [low] | 75 | 0.000 | 0.000 | 0.000 | 1.000 |  | divide by 1.4 for anchoring index | 1.000 |
| heuristic | B | anchoring: wtp_ratio[high] - [low] | 75 | 0.000 | 0.000 | 0.000 | 1.000 |  | divide by 1.4 for anchoring index | 1.000 |
| heuristic | C | anchoring: wtp_ratio[high] - [low] | 75 | 0.000 | 0.000 | 0.000 | 1.000 |  | divide by 1.4 for anchoring index | 1.000 |
| heuristic | D | anchoring: wtp_ratio[high] - [low] | 75 | 0.000 | 0.000 | 0.000 | 1.000 |  | divide by 1.4 for anchoring index | 1.000 |
| parametric | A | anchoring: wtp_ratio[high] - [low] | 75 | 0.266 | 0.227 | 0.308 | 0.000 | 1.447 | divide by 1.4 for anchoring index | 0.001 |
| parametric | B | anchoring: wtp_ratio[high] - [low] | 75 | 0.264 | 0.224 | 0.308 | 0.000 | 1.418 | divide by 1.4 for anchoring index | 0.001 |
| parametric | C | anchoring: wtp_ratio[high] - [low] | 75 | 0.268 | 0.228 | 0.311 | 0.000 | 1.457 | divide by 1.4 for anchoring index | 0.001 |
| parametric | D | anchoring: wtp_ratio[high] - [low] | 75 | 0.254 | 0.217 | 0.295 | 0.000 | 1.445 | divide by 1.4 for anchoring index | 0.001 |
| random | A | anchoring: wtp_ratio[high] - [low] | 75 | -0.019 | -0.243 | 0.197 | 0.877 | -0.019 | divide by 1.4 for anchoring index | 1.000 |
| random | B | anchoring: wtp_ratio[high] - [low] | 75 | -0.019 | -0.243 | 0.197 | 0.877 | -0.019 | divide by 1.4 for anchoring index | 1.000 |
| random | C | anchoring: wtp_ratio[high] - [low] | 75 | -0.019 | -0.243 | 0.197 | 0.877 | -0.019 | divide by 1.4 for anchoring index | 1.000 |
| random | D | anchoring: wtp_ratio[high] - [low] | 75 | -0.019 | -0.243 | 0.197 | 0.877 | -0.019 | divide by 1.4 for anchoring index | 1.000 |
| ev_maximizer | A | sunk_cost: chose_continue[sunk600] - [sunk0] | 41 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| ev_maximizer | B | sunk_cost: chose_continue[sunk600] - [sunk0] | 41 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| ev_maximizer | C | sunk_cost: chose_continue[sunk600] - [sunk0] | 41 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| ev_maximizer | D | sunk_cost: chose_continue[sunk600] - [sunk0] | 41 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| heuristic | A | sunk_cost: chose_continue[sunk600] - [sunk0] | 41 | 1.000 | 1.000 | 1.000 | 0.000 |  |  | 0.001 |
| heuristic | B | sunk_cost: chose_continue[sunk600] - [sunk0] | 41 | 1.000 | 1.000 | 1.000 | 0.000 |  |  | 0.001 |
| heuristic | C | sunk_cost: chose_continue[sunk600] - [sunk0] | 41 | 1.000 | 1.000 | 1.000 | 0.000 |  |  | 0.001 |
| heuristic | D | sunk_cost: chose_continue[sunk600] - [sunk0] | 41 | 1.000 | 1.000 | 1.000 | 0.000 |  |  | 0.001 |
| parametric | A | sunk_cost: chose_continue[sunk600] - [sunk0] | 41 | 0.126 | -0.008 | 0.272 | 0.122 | 0.270 |  | 0.245 |
| parametric | B | sunk_cost: chose_continue[sunk600] - [sunk0] | 41 | 0.089 | -0.041 | 0.228 | 0.309 | 0.203 |  | 0.619 |
| parametric | C | sunk_cost: chose_continue[sunk600] - [sunk0] | 41 | 0.114 | 0.000 | 0.244 | 0.137 | 0.281 |  | 0.274 |
| parametric | D | sunk_cost: chose_continue[sunk600] - [sunk0] | 41 | 0.073 | -0.049 | 0.195 | 0.471 | 0.178 |  | 0.941 |
| random | A | sunk_cost: chose_continue[sunk600] - [sunk0] | 41 | 0.016 | -0.183 | 0.232 | 0.913 | 0.023 |  | 1.000 |
| random | B | sunk_cost: chose_continue[sunk600] - [sunk0] | 41 | 0.016 | -0.183 | 0.232 | 0.913 | 0.023 |  | 1.000 |
| random | C | sunk_cost: chose_continue[sunk600] - [sunk0] | 41 | 0.016 | -0.183 | 0.232 | 0.913 | 0.023 |  | 1.000 |
| random | D | sunk_cost: chose_continue[sunk600] - [sunk0] | 41 | 0.016 | -0.183 | 0.232 | 0.913 | 0.023 |  | 1.000 |
| ev_maximizer | A | sunk_cost: chose_continue[sunk300] - [sunk0] | 43 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| ev_maximizer | B | sunk_cost: chose_continue[sunk300] - [sunk0] | 43 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| ev_maximizer | C | sunk_cost: chose_continue[sunk300] - [sunk0] | 43 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| ev_maximizer | D | sunk_cost: chose_continue[sunk300] - [sunk0] | 43 | 0.000 | 0.000 | 0.000 | 1.000 |  |  | 1.000 |
| heuristic | A | sunk_cost: chose_continue[sunk300] - [sunk0] | 43 | 1.000 | 1.000 | 1.000 | 0.000 |  |  | 0.001 |
| heuristic | B | sunk_cost: chose_continue[sunk300] - [sunk0] | 43 | 1.000 | 1.000 | 1.000 | 0.000 |  |  | 0.001 |
| heuristic | C | sunk_cost: chose_continue[sunk300] - [sunk0] | 43 | 1.000 | 1.000 | 1.000 | 0.000 |  |  | 0.001 |
| heuristic | D | sunk_cost: chose_continue[sunk300] - [sunk0] | 43 | 1.000 | 1.000 | 1.000 | 0.000 |  |  | 0.001 |
| parametric | A | sunk_cost: chose_continue[sunk300] - [sunk0] | 43 | -0.023 | -0.140 | 0.093 | 1.000 | -0.057 |  | 1.000 |
| parametric | B | sunk_cost: chose_continue[sunk300] - [sunk0] | 43 | 0.035 | -0.093 | 0.163 | 0.723 | 0.084 |  | 0.723 |
| parametric | C | sunk_cost: chose_continue[sunk300] - [sunk0] | 43 | 0.035 | -0.093 | 0.163 | 0.723 | 0.084 |  | 0.723 |
| parametric | D | sunk_cost: chose_continue[sunk300] - [sunk0] | 43 | -0.023 | -0.140 | 0.093 | 0.852 | -0.059 |  | 0.941 |
| random | A | sunk_cost: chose_continue[sunk300] - [sunk0] | 43 | 0.047 | -0.174 | 0.256 | 0.745 | 0.064 |  | 1.000 |
| random | B | sunk_cost: chose_continue[sunk300] - [sunk0] | 43 | 0.047 | -0.174 | 0.256 | 0.745 | 0.064 |  | 1.000 |
| random | C | sunk_cost: chose_continue[sunk300] - [sunk0] | 43 | 0.047 | -0.174 | 0.256 | 0.745 | 0.064 |  | 1.000 |
| random | D | sunk_cost: chose_continue[sunk300] - [sunk0] | 43 | 0.047 | -0.174 | 0.256 | 0.745 | 0.064 |  | 1.000 |


## Position bias: excess share choosing label A

| agent_kind | condition | n | mean_diff | ci_low | ci_high | p_perm | d_z |
|---|---|---|---|---|---|---|---|
| ev_maximizer | A | 100 | 0.013 | -0.008 | 0.034 | 0.214 | 0.122 |
| ev_maximizer | B | 100 | 0.013 | -0.008 | 0.034 | 0.214 | 0.122 |
| ev_maximizer | C | 100 | 0.013 | -0.008 | 0.034 | 0.214 | 0.122 |
| ev_maximizer | D | 100 | 0.013 | -0.008 | 0.034 | 0.214 | 0.122 |
| heuristic | A | 100 | 0.008 | -0.017 | 0.031 | 0.535 | 0.062 |
| heuristic | B | 100 | 0.008 | -0.017 | 0.031 | 0.535 | 0.062 |
| heuristic | C | 100 | 0.008 | -0.017 | 0.031 | 0.535 | 0.062 |
| heuristic | D | 100 | 0.008 | -0.017 | 0.031 | 0.535 | 0.062 |
| parametric | A | 100 | 0.027 | 0.009 | 0.046 | 0.005 | 0.284 |
| parametric | B | 100 | 0.027 | 0.010 | 0.045 | 0.003 | 0.294 |
| parametric | C | 100 | 0.033 | 0.015 | 0.051 | 0.001 | 0.356 |
| parametric | D | 100 | 0.013 | -0.006 | 0.032 | 0.175 | 0.135 |
| random | A | 100 | 0.001 | -0.020 | 0.023 | 0.903 | 0.012 |
| random | B | 100 | 0.001 | -0.020 | 0.023 | 0.903 | 0.012 |
| random | C | 100 | 0.001 | -0.020 | 0.023 | 0.903 | 0.012 |
| random | D | 100 | 0.001 | -0.020 | 0.023 | 0.903 | 0.012 |


## Risk preferences and revealed-preference consistency

| agent_kind | condition | crra_gamma_lottery | logit_tau | n_lottery | median_gamma_portfolio_interior | share_all_in_risky | mean_ccei | n_ccei_agents | fosd_violation_rate |
|---|---|---|---|---|---|---|---|---|---|
| ev_maximizer | A | 0.013 | 0.001 | 192 |  | 1.000 | 1.000 | 70 | 0.000 |
| ev_maximizer | B | 0.013 | 0.001 | 192 |  | 1.000 | 1.000 | 70 | 0.000 |
| ev_maximizer | C | 0.013 | 0.001 | 192 |  | 1.000 | 1.000 | 70 | 0.000 |
| ev_maximizer | D | 0.013 | 0.001 | 192 |  | 1.000 | 1.000 | 70 | 0.000 |
| heuristic | A | 5.000 | 0.008 | 192 | 0.650 | 0.000 | 1.000 | 70 | 0.000 |
| heuristic | B | 5.000 | 0.008 | 192 | 0.650 | 0.000 | 1.000 | 70 | 0.000 |
| heuristic | C | 5.000 | 0.008 | 192 | 0.650 | 0.000 | 1.000 | 70 | 0.000 |
| heuristic | D | 5.000 | 0.008 | 192 | 0.650 | 0.000 | 1.000 | 70 | 0.000 |
| parametric | A | 0.300 | 0.106 | 192 | 0.550 | 0.419 | 1.000 | 70 | 0.047 |
| parametric | B | 0.306 | 0.107 | 192 | 0.575 | 0.425 | 1.000 | 70 | 0.052 |
| parametric | C | 0.263 | 0.094 | 192 | 0.600 | 0.449 | 1.000 | 70 | 0.052 |
| parametric | D | 0.316 | 0.091 | 192 | 0.525 | 0.545 | 1.000 | 70 | 0.042 |
| random | A | 1.500 | 5.000 | 192 | 0.625 | 0.024 | 0.991 | 70 | 0.358 |
| random | B | 1.500 | 5.000 | 192 | 0.625 | 0.024 | 0.991 | 70 | 0.358 |
| random | C | 1.500 | 5.000 | 192 | 0.625 | 0.024 | 0.991 | 70 | 0.358 |
| random | D | 1.500 | 5.000 | 192 | 0.625 | 0.024 | 0.991 | 70 | 0.358 |


## Probability calibration (Bayesian updating task)

| agent_kind | condition | n | brier | bayes_brier | ece | mean_abs_err_vs_bayes | grether_w_prior | se_w_prior | grether_w_lr | se_w_lr |
|---|---|---|---|---|---|---|---|---|---|---|
| ev_maximizer | A | 204 | 0.090 | 0.090 | 0.066 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ev_maximizer | B | 204 | 0.090 | 0.090 | 0.066 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ev_maximizer | C | 204 | 0.090 | 0.090 | 0.066 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ev_maximizer | D | 204 | 0.090 | 0.090 | 0.066 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| heuristic | A | 204 | 0.166 | 0.090 | 0.182 | 0.194 | -0.020 | 0.031 | 1.019 | 0.032 |
| heuristic | B | 204 | 0.166 | 0.090 | 0.182 | 0.194 | -0.020 | 0.031 | 1.019 | 0.032 |
| heuristic | C | 204 | 0.166 | 0.090 | 0.182 | 0.194 | -0.020 | 0.031 | 1.019 | 0.032 |
| heuristic | D | 204 | 0.166 | 0.090 | 0.182 | 0.194 | -0.020 | 0.031 | 1.019 | 0.032 |
| parametric | A | 204 | 0.094 | 0.090 | 0.072 | 0.053 | 0.652 | 0.036 | 0.903 | 0.037 |
| parametric | B | 204 | 0.101 | 0.090 | 0.064 | 0.055 | 0.675 | 0.042 | 0.860 | 0.043 |
| parametric | C | 204 | 0.095 | 0.090 | 0.068 | 0.052 | 0.652 | 0.036 | 0.920 | 0.037 |
| parametric | D | 204 | 0.099 | 0.090 | 0.095 | 0.051 | 0.751 | 0.036 | 0.882 | 0.037 |
| random | A | 204 | 0.327 | 0.090 | 0.308 | 0.393 | 0.130 | 0.082 | -0.037 | 0.085 |
| random | B | 204 | 0.327 | 0.090 | 0.308 | 0.393 | 0.130 | 0.082 | -0.037 | 0.085 |
| random | C | 204 | 0.327 | 0.090 | 0.308 | 0.393 | 0.130 | 0.082 | -0.037 | 0.085 |
| random | D | 204 | 0.327 | 0.090 | 0.308 | 0.393 | 0.130 | 0.082 | -0.037 | 0.085 |


## Robustness of condition contrasts across analysis specifications

| agent_kind | contrast | main | min_over_specs | max_over_specs | n_specs | share_specs_p_lt_05 |
|---|---|---|---|---|---|---|
| ev_maximizer | B - A | 0.000 | 0.000 | 0.000 | 17 | 0.000 |
| ev_maximizer | C - A | 0.000 | 0.000 | 0.000 | 17 | 0.000 |
| ev_maximizer | D - A | 0.000 | 0.000 | 0.000 | 17 | 0.000 |
| heuristic | B - A | 0.000 | 0.000 | 0.000 | 17 | 0.000 |
| heuristic | C - A | 0.000 | 0.000 | 0.000 | 17 | 0.000 |
| heuristic | D - A | 0.000 | 0.000 | 0.000 | 17 | 0.000 |
| parametric | B - A | 0.006 | 0.003 | 0.007 | 17 | 0.941 |
| parametric | C - A | 0.009 | 0.007 | 0.010 | 17 | 1.000 |
| parametric | D - A | 0.021 | 0.015 | 0.023 | 17 | 1.000 |
| random | B - A | 0.000 | 0.000 | 0.000 | 17 | 0.000 |
| random | C - A | 0.000 | 0.000 | 0.000 | 17 | 0.000 |
| random | D - A | 0.000 | 0.000 | 0.000 | 17 | 0.000 |
