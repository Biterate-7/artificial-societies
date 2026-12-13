# Phase 1 results (batched collection)

**Data class: ACTUAL_CLAUDE (`live_claude`).** Every answer below is a real first reply from Claude in claude.ai. Nothing was edited, regenerated, retried or filled in.

## How the data were collected

- **When:** 2026-12-13, 17:48 to 18:10 UTC, in one sitting.
- **Who pasted:** Claude drove claude.ai in the Claude desktop app's built-in browser, signed in as Ayaan.
- **Interface:** claude.ai, Opus 5.5 (server model id `claude-opus-5-5`), effort **High**. Memory and past-chat search were off, there were no custom instructions, and no Project was used. Every chat was new and non-temporary, so each one has a saved URL in `raw_chats_ACTUAL_CLAUDE.jsonl`.
- **Change from Phase 0:** claude.ai no longer has an extended-thinking switch. It now has an Effort setting. Ayaan chose High, the level the account was set to. The server reports `thinking_mode = auto`. Every reply contains a thinking block whose text is empty in the conversation record. So Phase 0 ("extended thinking off") and Phase 1 do not run under strictly the same settings.
- **Checks on every chat:** before sending, the script checked the model label ("Opus 5.5 High"), that no Project was selected, that the composer was empty, and that no attachment was present. After sending, it read the conversation back from claude.ai and checked four things: the stored user message matched the planned text byte for byte (SHA-256), there was exactly one user and one assistant message, the model was `claude-opus-5-5`, and the effort was `high`. The reply text was copied from the conversation record, not the rendered page, and stored with its SHA-256.

## Design

- All 96 packet items (v0.4, `manual/phase1/plan.json`) appear **exactly once** in 20 batched chats of 4 or 5 items each. The item text is verbatim from `PHASE1_PACKET.md`, checked by string match.
- Each batch uses a single reply format (10 with a reason, 10 answer-only) and never contains two items from the same family. So the two halves of a matched pair (framing, decoy, anchoring, sunk cost, intertemporal) and repeated items never share a chat.
- A neutral wrapper numbers the items, asks Claude to answer each independently, and asks for one `Item k: {json}` line per item.
- **Solo controls:** 15 items (one per family plus one extra; 8 with a reason, 7 answer-only) were also run alone, one per chat, exactly as in Phase 0.
- Batch membership, order within each chat, and chat order were randomised with seed **20261213** (`mkplan.py`). The plan is in `batch_plan.json`.

## Completeness

- Batched: 96 of 96 items parsed and valid, with 0 abstentions, refusals or out-of-range answers. All 20 batched replies used the requested `Item k:` format with no extra text.
- Solo: 15 of 15 valid.
- All 48 reason-format items included a reason. None of the 48 answer-only items included one.

## Contamination check: batched vs solo on the same 15 items

| Item | Family | Format | Solo | Batched | Match |
|---|---|---|---|---|---|
| A-2-t22 | framing | reason | B | B | yes |
| A-0-t13 | effort | answer only | 10 | 10 | yes |
| A-0-t21 | lemons | answer only | 0 | 0 | yes |
| A-2-t8 | bayes | reason | 0.538 | 0.538 | yes |
| A-0-t10 | sunk cost | reason | A | A | yes |
| A-1-t13 | knapsack (hard) | reason | P1, P5, P6, P8, P10 | same | yes |
| A-3-t21 | anchoring | reason | 374 | 374 | yes |
| A-3-t16 | lottery (hard) | answer only | A | A | yes |
| A-3-t0 | intertemporal | answer only | A | A | yes |
| **A-2-t17** | budget | answer only | 15.11 | **10** | **no** |
| **A-2-t14** | portfolio | reason | 0.10 | **0.15** | **no** |
| A-3-t19 | ultimatum proposer (hard) | reason | 120 | 120 | yes |
| A-3-t4 | decoy | answer only | A | A | yes |
| A-1-t16 | ultimatum responder | answer only | A | A | yes |
| A-3-t3 | ultimatum responder | reason | A | A | yes |

**13 of 15 identical.** Every choice item and every item with a single correct answer matched. The two differences are both continuous allocation answers, which have no unique "correct" answer:

- **Portfolio:** 0.10 vs 0.15. Both replies say they are aiming near the log-utility optimum of about 0.16. That is a small difference within the same strategy.
- **Budget:** 10 vs 15.11. The solo answer (15.11) is the equal-spend, log-utility allocation that Claude gives on the other budget items. The batched 10 was the first item in its chat and is the one answer that does not follow that rule.

This check cannot tell a batching effect apart from ordinary run-to-run variation, because no item was run solo twice. For comparison, agreement on exact repeats within the batched data is 0.975. **Treat A-2-t17 (batched) as flagged.** Everything else shows no sign of contamination.

## Descriptive results (batched data, n = 96, 4 slots; from `eval/report.md`)

These numbers are descriptive. With 4 slots, none of the bias effects survives Holm correction.

- **Rationality index** 0.873 [0.811, 0.930]. Optimal choice on items with a single payoff-maximising answer: 0.964. Dominance violations: 0.
- **Standard vs hard items:** efficiency 1.000 on standard items and 0.944 on hard ones. The only miss among items with an optimum was a hard lottery (A-0-t3). There Claude took 344 for certain over a lottery worth 358.25 in expectation, which is a risk-averse choice.
- **Reason vs answer-only:** optimal rate 1.000 in both formats. So, in this data, asking for a reason did not change whether Claude found the optimum.
- **Bayes:** all 5 posteriors match Bayes' rule to rounding. That includes both hard two-test items (0.031 and 0.00153).
- **Risk:** Claude takes the sure option on every equal-EV framing item, in both gain and loss frames. That is consistent risk aversion with no reflection effect (framing effect 0.000). On allocation items it again states log utility, and the median implied CRRA γ on portfolio items is 0.975. This supports Phase 0 hypothesis H-N1.
- **Biases (all n.s.):**
  - decoy +0.75 (n = 4, p = 0.25)
  - anchoring −0.043 in WTP ratio, high vs low anchor (n = 4)
  - sunk cost 0.000
  - position bias toward label A +0.08 (p = 0.23)
- **Note on batch C24:** every answer was "A" (5 answer-only items). It includes two control items whose solo answers were also A. Even so, an all-A batch is worth keeping in mind when reading the position-bias row.
- **The learning-curve rows have no meaning here:** batching changed the order in which Claude saw the items, so position in the plan sequence is not exposure order.

## Files

| File | Contents |
|---|---|
| `raw_chats_ACTUAL_CLAUDE.jsonl` | One row per chat: URL, model, effort, thinking mode, message hashes, full raw reply |
| `live_episodes_ACTUAL_CLAUDE.jsonl` | 96 scored episode records (primary data), each with chat URL, chat id and position in chat |
| `solo_control_episodes_ACTUAL_CLAUDE.jsonl` | 15 scored solo control records |
| `eval/`, `eval_solo/` | Output of `python -m artsoc evaluate` on each file |
| `batch_plan.json`, `mkplan.py` | Seeded batch plan and the script that made it |
| `rec.py`, `build_records.py` | Integrity-checked recorder and parser |
