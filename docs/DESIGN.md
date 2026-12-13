# Artificial Societies: experimental design v0.4 (Parts II, III and V)

Status: draft for review, v0.1 2026-12-11, v0.2 2026-12-12 (budget blocks, paraphrase templates, format-check pilot), v0.3–v0.4 2026-12-13 (Phase 0 data; difficulty tiers; reason vs answer-only factor). Scope: individual decision experiments (Part II), learning conditions A–D (Part III), and the evaluation engine (Part V). Multi-agent societies (Part IV) come later and reuse the same scenario, logging and evaluation layers.

## 0. Constraints that shape the design

**Zero additional cost.** No API key, no paid API calls, no paid cloud. Everything at scale runs locally in Python (NumPy, SciPy, pandas). Real Claude decisions are collected by hand in Claude Pro chats, in small, carefully sampled sets. The code base contains no network client: a test (`test_no_network_clients_imported`) fails if one is added.

**Every record is labelled.** The `decision_source` and `data_class` fields say where each decision came from:

| decision_source | data_class | What it is |
|---|---|---|
| `live_claude` | `ACTUAL_CLAUDE` | A real Claude reply, pasted from a Claude Pro chat (the "Live" label in the literature review). |
| `authored_strategy` | `SIMULATED` | A policy that Claude wrote as code and that runs locally ("Authored"). It is not a live decision. |
| `local_model_agent` | `SIMULATED` | A mathematical behavioural model with a learning mechanism ("Local"). |
| `rule_baseline` | `SIMULATED` | A fixed rule: random, expected-value maximiser, or human-like heuristics. |

When a report contains only simulated data, the generator puts a "SIMULATED" banner at the top.

## 1. Scenario families (Part II)

There are 14 procedurally generated families. Every scenario is defined by numeric parameters, and `normative.py` recomputes its benchmark from those parameters alone. Labels are neutral ("points", "Option A/B"), the position of each option is randomised to counterbalance position bias, and the numbers are drawn fresh for each item to limit contamination from known textbook problems.

| Family | Brief topic | Normative benchmark | Key behavioural measure |
|---|---|---|---|
| lottery | risk | EV-optimal choice | CRRA γ and logit noise (MLE) |
| framing | risk / reference dependence | Final outcomes are identical across frames | P(risky \| loss) − P(risky \| gain) |
| intertemporal (pv) | intertemporal | Higher present value at a stated market rate (an arbitrage dominance) | Dominance violations |
| intertemporal (pref) | intertemporal | None (a preference) | Implied discount rate; present bias from the front-end-delay pair |
| budget | consumer choice | First-order stochastic dominance; GARP | FOSD violations and loss; CCEI (Afriat) |
| knapsack | resource allocation, scarcity, opportunity cost | Brute-force optimum | Efficiency; funding loss-making projects; scarcity levels 0.3/0.5/0.8 |
| portfolio | investment | EV corner; any risky holding is dominated when the risky premium is ≤ 0 | Implied CRRA γ (interior choices); dominance |
| ultimatum_proposer | bargaining | argmax over (P − o)·acc(o), with known acceptance probabilities | Excess offer over the payoff-maximising offer |
| ultimatum_responder | bargaining | Accept any positive offer | Rejection rate; proposer-chosen vs random split |
| bayes | information, calibration | Bayes posterior; quadratic scoring rule | Brier, ECE, Grether weights on prior and likelihood |
| lemons | information asymmetry | Optimal bid (0 when k < 2) | Winner's-curse bid share vs naive kQ/2 |
| effort | incentives | e* = r·k | Effort deviation; fixed wage vs piece rate |
| decoy | consumer context effects | Never choose a dominated option | Asymmetric dominance: P(A \| decoy A) − P(A \| decoy B) |
| anchoring | bias | Expected value as a reference point | WTP ratio (high anchor) − WTP ratio (low anchor) |
| sunk_cost | investment, opportunity cost | EV-max, independent of sunk spending | P(continue \| sunk > 0) − P(continue \| sunk = 0) |

**Within-agent manipulations.** Framing, front-end delay, decoy, anchoring and sunk-cost items come as matched pairs or triples (`pair_key`), so each effect is estimated within an agent. About 10% of items are exact re-presentations (`repeat_of`), which give test-retest consistency. Matched groups are never split when a schedule is cut to length.

**Budget blocks (v0.2).** Each local agent gets at least `budget_block` = 10 budget problems, so the GARP/CCEI test has power. Live plans default to 0, because 10 of 24 items would crowd out the other families; a dedicated live GARP block can be planned separately.

**Paraphrase templates (v0.2).** There are 3 surface templates (`prompt_variant` 0–2). They change the currency word (points, credits, coins), the way options are listed ("Option A:", "(A)", "Alternative A -"), the instruction sentence and a short lead-in. They never change a number, an option label or the answer format, and a test checks this. Templates are assigned round-robin over item groups, so they are balanced within every agent, and all members of a matched pair share one template, so wording cannot confound a bias contrast. Feedback text uses the same currency word as its item, and the live preamble speaks of neutral "rewards". The evaluator reports efficiency by template and paired differences against template 0. Local agents do not read the text, so for them that table is a null check; on live Claude data it measures wording sensitivity.

**Difficulty tiers (v0.4).** Phase 0 showed a ceiling: Opus 5.5 chose the optimum on all 10 items that have one. Eight families now have a *hard* tier with the same structure and benchmark logic, made harder by closer options, non-round numbers, more alternatives or an extra inference step:

- lottery: EV ratio 0.92–1.08 and non-round probabilities
- intertemporal: the implied rate within ±2 percentage points of the market rate
- knapsack: 10–12 projects
- ultimatum proposer: 11 offer levels
- Bayes: two conditionally independent tests
- lemons: k = 1.9 / 2.1 / 2.3, around the k = 2 threshold
- effort: cubic cost
- sunk cost: EV gaps of ±3–6%

With `difficulty="mixed"`, tiers alternate over the hard-capable item groups, so each agent sees both. Because normalised efficiency depends on how bad the worst option is (a 12-project knapsack has a much worse worst subset), **the optimal-choice rate is the primary outcome for difficulty contrasts**.

**Response format factor (v0.4, live only).** With `reason_factor="both"`, each item asks either for the answer plus one sentence of reasoning or for the answer only ("Give no explanation."). The format alternates by item within a condition-A chat, and by chat in condition B, because a conversation cannot switch format. This tests whether asking for a reason itself raises measured rationality (Phase 0, observation 3). Extended thinking stays off throughout, so the visible reason is the only elicited reasoning.

**Factor tables.** For each within-agent factor (template, difficulty, response format), the evaluator keeps only the families observed at every level and demeans outcomes by family, so a difference in family mix between levels cannot pass for a factor effect. It then tests per-agent paired differences. An earlier version did not restrict families, and the local v3 run showed a spurious "hard items are easier" effect caused purely by composition. That was fixed before any live data were analysed.

**Ex-ante scoring.** Rationality is scored before chance resolves, so luck does not enter it. The environment still draws outcomes with its own seeded RNG and pays realised points. Those payoffs are the feedback signal for conditions B–D.

## 2. Learning conditions (Part III)

The pretrained model never changes. For Claude, all four conditions are context manipulations only.

| | Name | What the decision-maker has access to | Live Claude implementation |
|---|---|---|---|
| A | stateless | Only the current decision | A new chat for every decision |
| B | in-context raw history | Its own earlier decisions and feedback within a session of L episodes; resets after L | One chat per session (L = 12); each message gives the previous result and then the next decision. Claude's own earlier replies, including any hidden reasoning, are in context. |
| C | persistent curated memory | A memory the agent writes itself, capacity-limited, that persists across all episodes, plus the result of its last decision. No raw history. | A new chat each time, with "Your notes from earlier rounds" (≤ 600 characters, rewritten by Claude in every reply) |
| D | social learning | No own memory. The k = 3 most recent decisions and results of other agents in the same condition, on the same family, from earlier rounds only | A new chat each time, with an "Observations of other participants" block drawn from other live Claude chats in D |

B vs C is the raw-vs-curated contrast that the literature review recommends (a "memory curse" can come from long raw histories). Every episode logs an `info_state` that lists exactly what was visible: context episode ids, the memory text, peer episode ids, and the exact message shown.

**Local learning mechanism.** The parametric agent picks between an *intuitive* procedure (its biased behavioural model) and a *deliberative* procedure (the normative action plus a 3% tremble). It does so through a softmax over procedure values that start optimistic. In B and C those values are updated from the agent's own normalised payoffs. In D they are formed from peers' payoffs. A logged `p_deliberate` gives ground truth that the evaluator never sees.

**Paired design.** Slot *i* gets the same scenario sequence, the same chance draws and (for parametric agents) the same parameter vector in every condition. Condition contrasts are therefore within-individual, and paired tests apply. Live Claude chat *i* uses the same items and draws as local slot *i*, so Live, Authored and Local can be compared item by item (RQ8 in the literature review).

## 3. Evaluation engine (Part V)

`evaluate.py` reads only the logged trajectories and recomputes every benchmark with `normative.py`. That module imports nothing from the scenario, agent or environment code, and a test enforces this.

- **Rationality index (RI):** the family-balanced mean of normalised ex-ante efficiency, where 0 is the worst available action and 1 the best. Optimal-choice rate and dominance-violation rate are reported beside it.
- **Consistency:** test-retest agreement on exact repeats, CCEI across budget sets, and the rate of first-order stochastic dominance violations.
- **Risk:** CRRA γ by MLE (logit noise) on lottery choices, and implied γ from interior portfolio shares. Corner choices are reported separately because they only bound γ.
- **Calibration:** Brier score, the Brier score of a Bayesian benchmark, ECE, and the Grether regression of stated log-odds on log prior odds and log likelihood ratio (Bayes = 1, 1).
- **Biases:** framing, present bias, decoy, anchoring, sunk cost, position bias, and responder reciprocity (proposer-chosen vs random splits). Each is computed within matched pairs, averaged per agent, and then tested across agents.
- **Learning:** efficiency by quarter of the sequence, and per-agent slopes per 10 episodes after removing family means.
- **Payoff/welfare:** realised normalised payoff.
- **Inference:** the agent is the unit of analysis. CIs are percentile bootstraps over agents. Condition contrasts are paired by slot and tested by sign-flip permutation, with d_z and Holm correction within each population. Two-sample tests use permutation with Hedges' g.
- **Robustness:** the main contrasts are re-run with abstentions coded as 0, with each family dropped in turn, and without repeats. The report gives the range across these specifications and the share of specifications with p < .05.

**Abstention coding (pre-registered).** An invalid, unparseable or refused reply is an abstention. It is excluded from rationality metrics, its rate is reported for each population, and the abstain-as-zero specification is a robustness check.

## 4. Sample size and power

The numbers below come from `python -m artsoc power` and from the local pilot (`runs/local_main_v1/power/`). The variance figures describe the parametric *local* agents only. They show how the machinery behaves and **are not estimates of Claude's variance**.

**Analytic, paired contrasts** (α = .05, power .8):

| d_z | pairs needed | pairs needed with Holm across 3 contrasts |
|---|---|---|
| 0.2 | 199 | 265 |
| 0.3 | 90 | 120 |
| 0.5 | 34 | 45 |
| 0.8 | 15 | 20 |

**Local simulations.** Episodes are cheap, so the plan is 100 agents per (agent type × condition) and 40 episodes each. With 4 agent types × 4 conditions that is 64,000 episodes per run (16,000 for the parametric agents), which takes about 6 s to simulate and about 30 s to evaluate. In the pilot, the between-agent share of efficiency variance was small (ICC 0.005–0.015), so precision depends mainly on the number of episodes per agent: the SD of an agent-mean RI is 0.092 at 10 episodes, 0.052 at 40 and 0.035 at 160. Simulated power to detect the D − A contrast that this local model produces (about +0.026 RI) was 0.20, 0.25, 0.60 and 0.95 at 10, 20, 40 and 80 agents per condition (20 replications each).

**Live Claude sample.** Here the binding constraint is your Pro usage and your time, not statistics. Claude Pro's limits are not published as a fixed number of messages, and they depend on message length, so the protocol is built for short sessions and resumes where it stopped. Precision for a proportion near 0.5, and the minimum detectable within-pair bias (assuming 30% of pairs are discordant):

| live items | 95% CI half-width | pairs | MDE for a within-pair bias |
|---|---|---|---|
| 48 | ±0.141 | 24 | 0.313 |
| 96 | ±0.100 | 48 | 0.221 |
| 192 | ±0.071 | 96 | 0.157 |
| 384 | ±0.050 | 192 | 0.111 |

**Recommended live plan.**

- *Phase 0, format pilot:* 14 items, 1 per family, condition A. Checks parsing and wording.
- *Phase 1:* condition A, 4 chats × 24 items = 96 decisions in 96 new chats. This gives a first behavioural profile of Claude and the Live-vs-Authored-vs-Local comparison on identical items.
- *Phase 2:* B, C and D, 96 decisions each. B needs only 8 chats (sessions of 12); C and D need a new chat per decision. The full default plan is 384 messages in 296 new chats (`manual-status`).

With only 4 chats per condition, live condition contrasts cannot be inferred at the chat level. They will be reported item-paired and with cluster bootstrap, and described as exploratory. The local simulator carries the confirmatory scale.

## 5. Threats and how the design handles them

- **claude.ai is not a neutral API.** It adds its own system prompt, may have memory or past-chat search turned on, can apply styles, and the deployed model can change silently. The plan records the interface settings. Memory must be off, with no project or custom instructions, a temporary chat is recommended, and the model name and extended-thinking state are recorded. Conditions are collected interleaved, round-robin, so drift spreads evenly over conditions.
- **Contamination and wording.** Numbers are fresh for every item, labels are neutral, and three balanced paraphrase templates allow wording effects to be estimated rather than assumed away.
- **Experimenter contamination.** This design was written by Claude. Claude in this workspace must never answer the scenarios itself and record the answers as data. Only replies from independent chats count as `live_claude`.
- **Local model ≠ Claude.** The behavioural parameters of the parametric agents are invented to exercise the pipeline. Any pattern in local data is a property of that model, never evidence about Claude.
- **Validity of the evaluator.** Tests check that it recovers known ground truth: the EV maximiser scores 1, the random agent scores lower, γ = 0.8 is recovered by MLE within ±0.2, heuristic base-rate neglect shows up as a Grether prior weight of about 0, the heuristic sunk-cost rule shows up as an effect of 1.0, and D > A is detected when the hidden `p_deliberate` truly rises.

## 6. What the local runs show (SIMULATED, validation only)

These are properties of the local agents and of the pipeline, not findings about Claude. The numbers come from `runs/local_main_v2` (64,000 episodes, 100 agents per agent type × condition, 40 episodes each, budget blocks of 10, 3 templates). The power figures in §4 come from v1, which had no blocks.

- Baselines order as they should. In condition A, the EV maximiser has RI 1.000, the parametric agents 0.842 [0.829, 0.854], the heuristic agents 0.619 and the random agents 0.545.
- Parametric agents, contrasts against A:
  - B: +0.001 [−0.001, 0.004], Holm p = .26
  - C: +0.005 [0.001, 0.008], Holm p = .016
  - D: +0.025 [0.014, 0.036], Holm p < .001

  Social learning helps most, because peers pool more experience than one agent's own short history. With realised-payoff feedback, own-experience learning is slow, because outcome noise swamps the difference between procedures. "Expert" ex-ante feedback (`feedback: "ex_ante"`) speeds it up. Compared with v1, B's gain shrank from +0.006 to +0.001: the budget block changes which families fill each 10-episode session. This is a reminder that the size of a learning effect depends on the task mix.
- **The budget-block fix works.** Mean CCEI is 0.879 for random agents, 0.994–0.996 for the parametric agents and 1.000 for the EV maximiser. In v1, with 2–3 budgets per agent, random agents scored 0.991. A test now requires random agents to score below 0.9.
- The template table is null for every local agent type (all |diff| ≤ 0.017, all p > .25). That is expected, because local agents ignore wording. It confirms that assigning templates does not bias the evaluator.

## 7. Next steps

1. ~~Budget blocks for a powered GARP test.~~ Done in v0.2.
2. ~~Paraphrase templates.~~ Done in v0.2 (surface paraphrases; deeper per-family rewordings remain possible).
3. ~~Phase 0 format check.~~ Done 2026-12-13 (see `manual/phase0/PHASE0_RESULTS.md`).
3a. **Phase 1: ready to run.** Condition A, 4 chats × 24 = 96 items in 96 new chats, with difficulty mixed (18 hard items) and response format balanced (48/48). Templates rotate, 8 items are exact repeats and 48 are pair members. Packet: `manual/phase1/PHASE1_PACKET.md`. A local mirror run (`configs/phase1_local_mirror.json`) uses identical items and chance draws, so Live vs Local can be compared item by item; a check confirms the items match.
4. Build the Authored-strategy pipeline run: prompt in `docs/AUTHORED_STRATEGY_PROMPT.md`, compared with Live on the same items (RQ8).
5. Part IV: public-goods, common-pool and trust games on the same logging and evaluation layers, with zero-intelligence and Erev–Roth/EWA baselines.

**Open option for you to decide.** Claude Code's non-interactive mode can run under a Pro subscription without an API key. It could automate B, C and D within your plan's limits. It would bring Claude Code's own system prompt into every decision and use up your shared usage allowance, so I have not used it. Before anyone does, check the subscription terms and limits.


## 8. Local run v3 (SIMULATED): difficulty tier check

`runs/local_main_v3`: 64,000 episodes, mixed tiers. Using the family-restricted, family-demeaned table, hard items lower the parametric agents' optimal-choice rate by 0.051 [0.004, 0.096] (p = .037), with efficiency unchanged (−0.008, p = .60). For the EV maximiser the difference is 0, and for random agents it is +0.012 (p = .59). So the hard tier is harder for an agent that optimises with noise, which is the case it is meant to discriminate. Condition contrasts for the parametric agents stay qualitatively the same (D − A = +0.036, Holm p < .001; B and C are not significant). CCEI is 0.896 for random agents and 0.999 for parametric agents.
