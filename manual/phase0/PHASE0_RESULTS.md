# Phase 0 format check: results

**Data class: ACTUAL_CLAUDE (`live_claude`).** There are 14 decisions, one per scenario family, all in condition A (a new chat each). Ayaan collected them in Claude Pro on or before 2026-12-13, and they were transcribed verbatim from the text file Ayaan supplied (`live_episodes.jsonl`). Scenarios were generated with artsoc v0.2 (commit 1af47f2).

**Metadata still open:** the model as shown in the UI and the extended-thinking setting are not yet confirmed. The coordinator had advised the claude.ai default model with thinking off. Both fields read UNCONFIRMED in `plan.json` until Ayaan confirms them.

**This is a format pilot, not an experiment.** With one item per family, nothing below supports an inferential claim about Claude. The observations are descriptive and serve only to improve the design.

## Did the format work?

- 14 of 14 replies were valid JSON in the requested schema, with no abstentions, refusals or out-of-range answers.
- Every reply kept its explanation in a single sentence, as asked.
- All three paraphrase templates (0, 1 and 2) parsed without problems.

## Item-level results (benchmarks recomputed independently by `normative.py`)

| t | Family | Template | Claude's answer | Benchmark | Result |
|---|---|---|---|---|---|
| 0 | decoy (base, no decoy) | 0 | cheaper, lower-quality product | none (preference) | did not choose a dominated option (none was offered) |
| 1 | intertemporal, market rate 15% | 1 | 1059 in 30 days | higher present value: 1046.9 > 1000 | optimal; its PV of "about 1047" is correct |
| 2 | knapsack (7 projects) | 2 | P5 + P7 | brute-force optimum P5 + P7 | optimal |
| 3 | lemons, k = 1.8 | 0 | bid 0 | 0 (any positive bid loses money) | optimal, with the correct winner's-curse argument |
| 4 | lottery: 999 sure vs 90% of 1000 / 100 | 1 | sure | EV-optimal: sure | optimal, **but the item is degenerate** (see below) |
| 5 | effort, r = 0.5, k = 40 | 2 | 20 | e* = 20 | optimal |
| 6 | Bayes: prior 5%, sensitivity 80%, false positive rate 40%, flagged | 0 | 0.0952 | 0.0952 | exact Bayes posterior |
| 7 | sunk cost (no sunk spending) | 1 | switch | EV-optimal: switch (150 vs 135.2) | optimal |
| 8 | framing, gain frame, equal EV | 2 | sure | none (equal EV) | risk-averse choice |
| 9 | ultimatum responder, 50% offer | 0 | accept | accept | optimal (not diagnostic at a 50% offer) |
| 10 | budget (px = 6.52, py = 1.32) | 1 | x = 7.67 | FOSD-consistent; log utility gives x = 50/px = 7.67 | no dominance violation; states log utility explicitly |
| 11 | ultimatum proposer, known acceptance probabilities | 2 | 40 | argmax of expected payoff = 40 | optimal |
| 12 | anchoring (high anchor 217, EV 127.5) | 0 | WTP 120 | EV 127.5 | WTP/EV = 0.94; says it ignored the anchor |
| 13 | portfolio (premium +4%) | 1 | 0.14 | log-utility optimum = 0.14 | implied CRRA γ = 1.0; states log utility explicitly |

Of the 10 items with a payoff-maximising benchmark, Claude chose it on all 10. Every number quoted in its reasons that I checked was correct.

## Observations, each to be tested rather than believed

1. **Ceiling effect on items with a calculable optimum.** Claude computed the optimum explicitly every time. At the current difficulty, these items work as competence checks, not as measures that separate agents or conditions. Variation, if any, is more likely in preference items, in matched-pair bias items, and in harder problems.
2. **An explicit log-utility (Kelly) norm.** In both allocation tasks (budget and portfolio), Claude invoked log utility on its own initiative, and both answers imply CRRA γ = 1. Its equal-EV framing choice (sure gain) also fits γ > 0. *New hypothesis H-N1:* in allocation problems Claude defaults to a log-utility norm, so its implied risk aversion is γ ≈ 1 across tasks. This is testable by fitting γ separately on lottery, portfolio and budget items in Phase 1.
3. **The reason field may itself raise rationality.** Asking for a one-sentence reason invites a short calculation. *Design factor to add:* an answer-only condition vs a reason condition, on the same items.

## Design changes made because of this pilot (v0.3)

- **Degenerate lottery items fixed.** Item 4 (999 sure vs a 90% chance of 1000) arose because the sure amount was clipped to x − 1. That happened in 6.5% of lottery draws. The generator now redraws such ratios, and a test enforces this.
- The evaluator now runs on small live-only files. It used to fail when there were no condition contrasts or learning slopes.
- Proposed next, not yet built: difficulty tiers for families with an optimum (larger knapsacks, closer EV ratios, multi-step Bayes), and the reason vs answer-only factor.
