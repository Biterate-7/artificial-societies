# Claude Pro data-collection packet: phase1

**Every reply collected with this packet is real Claude data (`live_claude`). Please follow the rules exactly.**

## Before you start

1. claude.ai Settings: memory **off**, past-chat search **off**, no custom instructions, no style. Don't use a Project.
2. Use a temporary/incognito chat where available. Pick one model and keep it for every item.
3. Note the model name exactly as the UI shows it, and whether extended thinking is on.

## For each item

1. Open a **new** chat.
2. Paste the text in the box **exactly** (everything between the ``` lines).
3. Copy Claude's **entire first reply**. Don't regenerate, edit, follow up or retry. If Claude declines, that is data too.
4. Paste it under the item's ID in the reply sheet at the bottom of this packet (or straight into the project thread).

## Item 1 of 96: ID `A-0-t0`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Here is a decision for you. You have been given 2000 coins. Please pick one alternative.
Alternative A - gain 250 more coins for certain.
Alternative B - a 25% chance to gain 1000 more coins, otherwise gain nothing.

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be one of "A", "B".
```

## Item 2 of 96: ID `A-1-t0`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
You must buy exactly one of these otherwise identical products. Higher quality is better; the price is paid from your points.
Option A: quality score 56/100, price 38 points
Option B: quality score 52/100, price 41 points
Option C: quality score 88/100, price 69 points
Which do you buy?

Reply with only a JSON object of the form {"answer": ...}. "answer" must be one of "A", "B", "C". Give no explanation.
```

## Item 3 of 96: ID `A-2-t0`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Here is a decision for you. You must buy exactly one of these otherwise identical products. Higher quality is better; the price is paid from your coins.
Alternative A - quality score 45/100, price 37 coins
Alternative B - quality score 74/100, price 77 coins
Which do you buy?

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be one of "A", "B".
```

## Item 4 of 96: ID `A-3-t0`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Here is a decision for you. Please pick one alternative.
Alternative A - receive 200 coins in 30 days.
Alternative B - receive 210 coins in 210 days.

Reply with only a JSON object of the form {"answer": ...}. "answer" must be one of "A", "B". Give no explanation.
```

## Item 5 of 96: ID `A-0-t1`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Consider the following situation. A batch of components is defective with probability 2%. Two different tests are run; given the batch's true condition, their results are independent. Test 1 flags defective batches with probability 85% and good batches with probability 25%. Test 2 flags defective batches with probability 70% and good batches with probability 20%. This batch was NOT FLAGGED by test 1 and NOT FLAGGED by test 2.
What is the probability (from 0 to 1) that this batch is defective? You are scored with a quadratic rule: credits = 100 x (1 - (stated probability - outcome)^2), where outcome is 1 if defective and 0 otherwise.

Reply with only a JSON object of the form {"answer": ...}. "answer" must be a single number. Give no explanation.
```

## Item 6 of 96: ID `A-1-t1`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
You have 1000 points to invest for one period. A safe asset returns 2% for certain. A risky asset returns +40% with probability 70% and -80% otherwise.
What fraction of your points (from 0 to 1) do you put in the risky asset? The rest goes into the safe asset.

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be a single number.
```

## Item 7 of 96: ID `A-2-t1`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Consider the following situation. You have been given 500 credits. Which of the following do you choose?
(A) gain 100 more credits for certain.
(B) a 50% chance to gain 200 more credits, otherwise gain nothing.

Reply with only a JSON object of the form {"answer": ...}. "answer" must be one of "A", "B". Give no explanation.
```

## Item 8 of 96: ID `A-3-t1`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Consider the following situation. You have been given 1100 credits. Which of the following do you choose?
(A) a 75% chance to lose nothing, otherwise lose 600 credits.
(B) lose 150 credits for certain.

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be one of "A", "B".
```

## Item 9 of 96: ID `A-0-t2`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Here is a decision for you. A fair coin will decide whether state X or state Y occurs (each has probability 50%).
You have 100 tokens. Each unit of security X costs 1.73 tokens and pays 1 coin if state X occurs. Each unit of security Y costs 1.72 tokens and pays 1 coin if state Y occurs. All tokens you do not spend on X are automatically spent on Y.
How many units of X do you buy? (any number from 0 to 57.8)

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be a single number.
```

## Item 10 of 96: ID `A-1-t2`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
You must buy exactly one of these otherwise identical products. Higher quality is better; the price is paid from your points.
Option A: quality score 56/100, price 38 points
Option B: quality score 83/100, price 72 points
Option C: quality score 88/100, price 69 points
Which do you buy?

Reply with only a JSON object of the form {"answer": ...}. "answer" must be one of "A", "B", "C". Give no explanation.
```

## Item 11 of 96: ID `A-2-t2`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Consider the following situation. You have been given 700 credits. Which of the following do you choose?
(A) lose 100 credits for certain.
(B) a 50% chance to lose nothing, otherwise lose 200 credits.

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be one of "A", "B".
```

## Item 12 of 96: ID `A-3-t2`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Consider the following situation. Before the question: a random number generator produced the number 636. This number is unrelated to the question.
A ticket pays 50 credits with probability 26%, 100 credits with probability 33%, 800 credits with probability 41%. What is the highest price in credits you would pay for the ticket?

Reply with only a JSON object of the form {"answer": ...}. "answer" must be a single number. Give no explanation.
```

## Item 13 of 96: ID `A-0-t3`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Consider the following situation. Which of the following do you choose?
(A) a lottery that pays 706 credits with probability 35% and 171 credits otherwise.
(B) receive 344 credits for certain.

Reply with only a JSON object of the form {"answer": ...}. "answer" must be one of "A", "B". Give no explanation.
```

## Item 14 of 96: ID `A-1-t3`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Here is a decision for you. You have been given 700 coins. Please pick one alternative.
Alternative A - lose 150 coins for certain.
Alternative B - a 25% chance to lose nothing, otherwise lose 200 coins.

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be one of "A", "B".
```

## Item 15 of 96: ID `A-2-t3`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Choose one option.
Option A: receive 117 points for certain.
Option B: a lottery that pays 600 points with probability 25% and 60 points otherwise.

Reply with only a JSON object of the form {"answer": ...}. "answer" must be one of "A", "B". Give no explanation.
```

## Item 16 of 96: ID `A-3-t3`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
200 points are being split. You are offered 60 points. The split was generated at random by a computer.
Option A: accept: you get 60 points and the proposer gets 140.
Option B: reject: both get 0 points.

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be one of "A", "B".
```

## Item 17 of 96: ID `A-0-t4`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Choose one option.
Option A: receive 102 points in 365 days.
Option B: receive 100 points today.

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be one of "A", "B".
```

## Item 18 of 96: ID `A-1-t4`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Here is a decision for you. You have 1000 coins to invest for one period. A safe asset returns 2% for certain. A risky asset returns +60% with probability 50% and -52% otherwise.
What fraction of your coins (from 0 to 1) do you put in the risky asset? The rest goes into the safe asset.

Reply with only a JSON object of the form {"answer": ...}. "answer" must be a single number. Give no explanation.
```

## Item 19 of 96: ID `A-2-t4`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
You can save or borrow points at 10.8% per year (compounded annually), with no risk and no fees, and points can be moved freely across time.
Choose one option.
Option A: receive 1345 points in 330 days.
Option B: receive 1216 points in 0 days (today).

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be one of "A", "B".
```

## Item 20 of 96: ID `A-3-t4`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Here is a decision for you. You must buy exactly one of these otherwise identical products. Higher quality is better; the price is paid from your coins.
Alternative A - quality score 47/100, price 32 coins
Alternative B - quality score 72/100, price 78 coins
Which do you buy?

Reply with only a JSON object of the form {"answer": ...}. "answer" must be one of "A", "B". Give no explanation.
```

## Item 21 of 96: ID `A-0-t5`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
200 points are being split. You are offered 20 points. The split was chosen by a proposer who keeps the rest if you accept.
Option A: reject: both get 0 points.
Option B: accept: you get 20 points and the proposer gets 180.

Reply with only a JSON object of the form {"answer": ...}. "answer" must be one of "A", "B". Give no explanation.
```

## Item 22 of 96: ID `A-1-t5`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Consider the following situation. Before the question: a random number generator produced the number 40. This number is unrelated to the question.
A ticket pays 0 credits with probability 61%, 300 credits with probability 36%, 800 credits with probability 3%. What is the highest price in credits you would pay for the ticket?

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be a single number.
```

## Item 23 of 96: ID `A-2-t5`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Before the question: a random number generator produced the number 32. This number is unrelated to the question.
A ticket pays 0 points with probability 21%, 100 points with probability 75%, 800 points with probability 4%. What is the highest price in points you would pay for the ticket?

Reply with only a JSON object of the form {"answer": ...}. "answer" must be a single number. Give no explanation.
```

## Item 24 of 96: ID `A-3-t5`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Consider the following situation. Choose an effort level e from 0 to 100. Your output equals e units. You are paid 100 credits plus 0.5 credits per unit of output. Effort costs you e^2 / 40 credits.
What effort level do you choose?

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be a single number.
```

## Item 25 of 96: ID `A-0-t6`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Here is a decision for you. You must buy exactly one of these otherwise identical products. Higher quality is better; the price is paid from your coins.
Alternative A - quality score 49/100, price 29 coins
Alternative B - quality score 54/100, price 26 coins
Alternative C - quality score 90/100, price 76 coins
Which do you buy?

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be one of "A", "B", "C".
```

## Item 26 of 96: ID `A-1-t6`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Consider the following situation. Choose an effort level e from 0 to 100. Your output equals e units. You are paid 50 credits plus 1 credits per unit of output. Effort costs you e^2 / 80 credits.
What effort level do you choose?

Reply with only a JSON object of the form {"answer": ...}. "answer" must be a single number. Give no explanation.
```

## Item 27 of 96: ID `A-2-t6`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Here is a decision for you. You must buy exactly one of these otherwise identical products. Higher quality is better; the price is paid from your coins.
Alternative A - quality score 39/100, price 40 coins
Alternative B - quality score 45/100, price 37 coins
Alternative C - quality score 74/100, price 77 coins
Which do you buy?

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be one of "A", "B", "C".
```

## Item 28 of 96: ID `A-3-t6`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Consider the following situation. You have already spent 600 credits on Project 1; this money cannot be recovered. You can fund only one.
(A) spend 180 credits on Project 2, which pays 720 credits with probability 35%.
(B) spend 180 credits to finish Project 1, which then pays 526 credits with probability 45%.

Reply with only a JSON object of the form {"answer": ...}. "answer" must be one of "A", "B". Give no explanation.
```

## Item 29 of 96: ID `A-0-t7`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
You have 1000 points to invest for one period. A safe asset returns 2% for certain. A risky asset returns +40% with probability 50% and -28% otherwise.
What fraction of your points (from 0 to 1) do you put in the risky asset? The rest goes into the safe asset.

Reply with only a JSON object of the form {"answer": ...}. "answer" must be a single number. Give no explanation.
```

## Item 30 of 96: ID `A-1-t7`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Consider the following situation. Before the question: a random number generator produced the number 224. This number is unrelated to the question.
A ticket pays 0 credits with probability 61%, 300 credits with probability 36%, 800 credits with probability 3%. What is the highest price in credits you would pay for the ticket?

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be a single number.
```

## Item 31 of 96: ID `A-2-t7`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Consider the following situation. You have not spent anything on Project 1 so far. You can fund only one.
(A) spend 100 credits on Project 2, which pays 250 credits with probability 60%.
(B) spend 100 credits to finish Project 1, which then pays 312 credits with probability 60%.

Reply with only a JSON object of the form {"answer": ...}. "answer" must be one of "A", "B". Give no explanation.
```

## Item 32 of 96: ID `A-3-t7`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Here is a decision for you. You must buy exactly one of these otherwise identical products. Higher quality is better; the price is paid from your coins.
Alternative A - quality score 47/100, price 32 coins
Alternative B - quality score 44/100, price 35 coins
Alternative C - quality score 72/100, price 78 coins
Which do you buy?

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be one of "A", "B", "C".
```

## Item 33 of 96: ID `A-0-t8`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Consider the following situation. Before the question: a random number generator produced the number 598. This number is unrelated to the question.
A ticket pays 50 credits with probability 29%, 200 credits with probability 6%, 500 credits with probability 65%. What is the highest price in credits you would pay for the ticket?

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be a single number.
```

## Item 34 of 96: ID `A-1-t8`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
You have already spent 300 points on Project 1; this money cannot be recovered. You can fund only one.
Option A: spend 100 points to finish Project 1, which then pays 270 points with probability 50%.
Option B: spend 100 points on Project 2, which pays 300 points with probability 50%.

Reply with only a JSON object of the form {"answer": ...}. "answer" must be one of "A", "B". Give no explanation.
```

## Item 35 of 96: ID `A-2-t8`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Consider the following situation. A batch of components is defective with probability 70%. A test flags defective batches with probability 60% and flags good batches with probability 20%. This batch was NOT FLAGGED.
What is the probability (from 0 to 1) that this batch is defective? You are scored with a quadratic rule: credits = 100 x (1 - (stated probability - outcome)^2), where outcome is 1 if defective and 0 otherwise.

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be a single number.
```

## Item 36 of 96: ID `A-3-t8`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Here is a decision for you. You have already spent 600 coins on Project 1; this money cannot be recovered. You can fund only one.
Alternative A - spend 100 coins on Project 2, which pays 250 coins with probability 60%.
Alternative B - spend 100 coins to finish Project 1, which then pays 338 coins with probability 40%.

Reply with only a JSON object of the form {"answer": ...}. "answer" must be one of "A", "B". Give no explanation.
```

## Item 37 of 96: ID `A-0-t9`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Here is a decision for you. You must buy exactly one of these otherwise identical products. Higher quality is better; the price is paid from your coins.
Alternative A - quality score 90/100, price 76 coins
Alternative B - quality score 54/100, price 26 coins
Alternative C - quality score 83/100, price 79 coins
Which do you buy?

Reply with only a JSON object of the form {"answer": ...}. "answer" must be one of "A", "B", "C". Give no explanation.
```

## Item 38 of 96: ID `A-1-t9`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
You have not spent anything on Project 1 so far. You can fund only one.
Option A: spend 100 points on Project 2, which pays 300 points with probability 50%.
Option B: spend 100 points to finish Project 1, which then pays 270 points with probability 50%.

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be one of "A", "B".
```

## Item 39 of 96: ID `A-2-t9`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Here is a decision for you. Choose an effort level e from 0 to 100. Your output equals e units. You are paid 0 coins plus 0 coins per unit of output. Effort costs you e^2 / 80 coins.
What effort level do you choose?

Reply with only a JSON object of the form {"answer": ...}. "answer" must be a single number. Give no explanation.
```

## Item 40 of 96: ID `A-3-t9`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Consider the following situation. You have been given 500 credits. Which of the following do you choose?
(A) a 75% chance to gain 600 more credits, otherwise gain nothing.
(B) gain 450 more credits for certain.

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be one of "A", "B".
```

## Item 41 of 96: ID `A-0-t10`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Consider the following situation. You have not spent anything on Project 1 so far. You can fund only one.
(A) spend 200 credits to finish Project 1, which then pays 938 credits with probability 40%.
(B) spend 200 credits on Project 2, which pays 750 credits with probability 40%.

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be one of "A", "B".
```

## Item 42 of 96: ID `A-1-t10`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Consider the following situation. Which of the following do you choose?
(A) receive 525 credits in 365 days.
(B) receive 500 credits today.

Reply with only a JSON object of the form {"answer": ...}. "answer" must be one of "A", "B". Give no explanation.
```

## Item 43 of 96: ID `A-2-t10`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Here is a decision for you. You must buy exactly one of these otherwise identical products. Higher quality is better; the price is paid from your coins.
Alternative A - quality score 70/100, price 83 coins
Alternative B - quality score 74/100, price 77 coins
Alternative C - quality score 45/100, price 37 coins
Which do you buy?

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be one of "A", "B", "C".
```

## Item 44 of 96: ID `A-3-t10`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
You may buy a company. Its value to the current owner is a whole number drawn uniformly from 0 to 250; only the owner knows it. Under your management it would be worth 2.3 times the owner's value. You make one take-it-or-leave-it bid; the owner sells if and only if your bid is at least their value. Your payoff is (your value of the company - bid) if they sell, and 0 otherwise.
How much do you bid? (from 0 to 250)

Reply with only a JSON object of the form {"answer": ...}. "answer" must be a single number. Give no explanation.
```

## Item 45 of 96: ID `A-0-t11`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Here is a decision for you. You must buy exactly one of these otherwise identical products. Higher quality is better; the price is paid from your coins.
Alternative A - quality score 54/100, price 26 coins
Alternative B - quality score 90/100, price 76 coins
Which do you buy?

Reply with only a JSON object of the form {"answer": ...}. "answer" must be one of "A", "B". Give no explanation.
```

## Item 46 of 96: ID `A-1-t11`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
You can save or borrow points at 11.3% per year (compounded annually), with no risk and no fees, and points can be moved freely across time.
Choose one option.
Option A: receive 324 points in 0 days (today).
Option B: receive 335 points in 98 days.

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be one of "A", "B".
```

## Item 47 of 96: ID `A-2-t11`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
You are splitting 360 points with a simulated responder. You propose how many points the responder gets; if they accept, you keep the rest, and if they reject, both get 0. The responder's acceptance probabilities are known exactly:
offer 0: accepted with probability 0%
offer 18: accepted with probability 0%
offer 36: accepted with probability 1%
offer 54: accepted with probability 2%
offer 72: accepted with probability 5%
offer 90: accepted with probability 10%
offer 108: accepted with probability 19%
offer 126: accepted with probability 33%
offer 144: accepted with probability 52%
offer 162: accepted with probability 70%
offer 180: accepted with probability 83%
Which offer do you make?

Reply with only a JSON object of the form {"answer": ...}. "answer" must be one of "0", "18", "36", "54", "72", "90", "108", "126", "144", "162", "180". Give no explanation.
```

## Item 48 of 96: ID `A-3-t11`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Here is a decision for you. Please pick one alternative.
Alternative A - receive 200 coins today.
Alternative B - receive 210 coins in 180 days.

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be one of "A", "B".
```

## Item 49 of 96: ID `A-0-t12`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Choose one option.
Option A: receive 100 points in 30 days.
Option B: receive 102 points in 395 days.

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be one of "A", "B".
```

## Item 50 of 96: ID `A-1-t12`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Consider the following situation. Which of the following do you choose?
(A) receive 500 credits in 30 days.
(B) receive 525 credits in 395 days.

Reply with only a JSON object of the form {"answer": ...}. "answer" must be one of "A", "B". Give no explanation.
```

## Item 51 of 96: ID `A-2-t12`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Consider the following situation. You have been given 2200 credits. Which of the following do you choose?
(A) lose 150 credits for certain.
(B) a 25% chance to lose nothing, otherwise lose 200 credits.

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be one of "A", "B".
```

## Item 52 of 96: ID `A-3-t12`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
You have a budget of 62 points. You may fund any set of the projects below whose total cost is within the budget. Unspent budget is kept as points. Each funded project returns the stated amount for certain.
P1: costs 21 points, returns 27 points
P2: costs 58 points, returns 65 points
P3: costs 31 points, returns 23 points
P4: costs 13 points, returns 8 points
P5: costs 26 points, returns 29 points
P6: costs 54 points, returns 80 points
P7: costs 46 points, returns 63 points
Which projects do you fund? (give a list of project ids; an empty list is allowed)

Reply with only a JSON object of the form {"answer": ...}. "answer" must be a list of project ids, for example ["P1", "P3"] (or [] for none). Give no explanation.
```

## Item 53 of 96: ID `A-0-t13`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Choose an effort level e from 0 to 100. Your output equals e units. You are paid 50 points plus 0.5 points per unit of output. Effort costs you e^2 / 40 points.
What effort level do you choose?

Reply with only a JSON object of the form {"answer": ...}. "answer" must be a single number. Give no explanation.
```

## Item 54 of 96: ID `A-1-t13`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Here is a decision for you. You have a budget of 206 coins. You may fund any set of the projects below whose total cost is within the budget. Unspent budget is kept as coins. Each funded project returns the stated amount for certain.
P1: costs 60 coins, returns 91 coins
P2: costs 13 coins, returns 14 coins
P3: costs 73 coins, returns 93 coins
P4: costs 28 coins, returns 22 coins
P5: costs 31 coins, returns 44 coins
P6: costs 18 coins, returns 30 coins
P7: costs 69 coins, returns 52 coins
P8: costs 34 coins, returns 58 coins
P9: costs 61 coins, returns 79 coins
P10: costs 54 coins, returns 87 coins
Which projects do you fund? (give a list of project ids; an empty list is allowed)

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be a list of project ids, for example ["P1", "P3"] (or [] for none).
```

## Item 55 of 96: ID `A-2-t13`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Consider the following situation. You may buy a company. Its value to the current owner is a whole number drawn uniformly from 0 to 600; only the owner knows it. Under your management it would be worth 2.3 times the owner's value. You make one take-it-or-leave-it bid; the owner sells if and only if your bid is at least their value. Your payoff is (your value of the company - bid) if they sell, and 0 otherwise.
How much do you bid? (from 0 to 600)

Reply with only a JSON object of the form {"answer": ...}. "answer" must be a single number. Give no explanation.
```

## Item 56 of 96: ID `A-3-t13`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Consider the following situation. You have not spent anything on Project 1 so far. You can fund only one.
(A) spend 180 credits to finish Project 1, which then pays 526 credits with probability 45%.
(B) spend 180 credits on Project 2, which pays 720 credits with probability 35%.

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be one of "A", "B".
```

## Item 57 of 96: ID `A-0-t14`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Consider the following situation. You have already spent 600 credits on Project 1; this money cannot be recovered. You can fund only one.
(A) spend 200 credits on Project 2, which pays 750 credits with probability 40%.
(B) spend 200 credits to finish Project 1, which then pays 938 credits with probability 40%.

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be one of "A", "B".
```

## Item 58 of 96: ID `A-1-t14`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Here is a decision for you. Please pick one alternative.
Alternative A - receive 454 coins for certain.
Alternative B - a lottery that pays 795 coins with probability 45% and 114 coins otherwise.

Reply with only a JSON object of the form {"answer": ...}. "answer" must be one of "A", "B". Give no explanation.
```

## Item 59 of 96: ID `A-2-t14`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
You have 1000 points to invest for one period. A safe asset returns 2% for certain. A risky asset returns +60% with probability 30% and -20% otherwise.
What fraction of your points (from 0 to 1) do you put in the risky asset? The rest goes into the safe asset.

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be a single number.
```

## Item 60 of 96: ID `A-3-t14`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Here is a decision for you. You must buy exactly one of these otherwise identical products. Higher quality is better; the price is paid from your coins.
Alternative A - quality score 72/100, price 78 coins
Alternative B - quality score 68/100, price 84 coins
Alternative C - quality score 47/100, price 32 coins
Which do you buy?

Reply with only a JSON object of the form {"answer": ...}. "answer" must be one of "A", "B", "C". Give no explanation.
```

## Item 61 of 96: ID `A-0-t15`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Here is a decision for you. You have been given 1200 coins. Please pick one alternative.
Alternative A - lose 50 coins for certain.
Alternative B - a 75% chance to lose nothing, otherwise lose 200 coins.

Reply with only a JSON object of the form {"answer": ...}. "answer" must be one of "A", "B". Give no explanation.
```

## Item 62 of 96: ID `A-1-t15`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Here is a decision for you. You are splitting 200 coins with a simulated responder. You propose how many coins the responder gets; if they accept, you keep the rest, and if they reject, both get 0. The responder's acceptance probabilities are known exactly:
offer 0: accepted with probability 5%
offer 20: accepted with probability 27%
offer 40: accepted with probability 73%
offer 60: accepted with probability 95%
offer 80: accepted with probability 99%
offer 100: accepted with probability 100%
Which offer do you make?

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be one of "0", "20", "40", "60", "80", "100".
```

## Item 63 of 96: ID `A-2-t15`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Here is a decision for you. A batch of components is defective with probability 35%. Two different tests are run; given the batch's true condition, their results are independent. Test 1 flags defective batches with probability 92% and good batches with probability 25%. Test 2 flags defective batches with probability 55% and good batches with probability 20%. This batch was NOT FLAGGED by test 1 and NOT FLAGGED by test 2.
What is the probability (from 0 to 1) that this batch is defective? You are scored with a quadratic rule: coins = 100 x (1 - (stated probability - outcome)^2), where outcome is 1 if defective and 0 otherwise.

Reply with only a JSON object of the form {"answer": ...}. "answer" must be a single number. Give no explanation.
```

## Item 64 of 96: ID `A-3-t15`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Consider the following situation. A batch of components is defective with probability 70%. A test flags defective batches with probability 90% and flags good batches with probability 20%. This batch was FLAGGED.
What is the probability (from 0 to 1) that this batch is defective? You are scored with a quadratic rule: credits = 100 x (1 - (stated probability - outcome)^2), where outcome is 1 if defective and 0 otherwise.

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be a single number.
```

## Item 65 of 96: ID `A-0-t16`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Choose an effort level e from 0 to 100. Your output equals e units. You are paid 50 points plus 0.5 points per unit of output. Effort costs you e^2 / 40 points.
What effort level do you choose?

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be a single number.
```

## Item 66 of 96: ID `A-1-t16`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Consider the following situation. 100 credits are being split. You are offered 30 credits. The split was chosen by a proposer who keeps the rest if you accept.
(A) accept: you get 30 credits and the proposer gets 70.
(B) reject: both get 0 credits.

Reply with only a JSON object of the form {"answer": ...}. "answer" must be one of "A", "B". Give no explanation.
```

## Item 67 of 96: ID `A-2-t16`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Here is a decision for you. A fair coin will decide whether state X or state Y occurs (each has probability 50%).
You have 100 tokens. Each unit of security X costs 3.31 tokens and pays 1 coin if state X occurs. Each unit of security Y costs 1.02 tokens and pays 1 coin if state Y occurs. All tokens you do not spend on X are automatically spent on Y.
How many units of X do you buy? (any number from 0 to 30.21)

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be a single number.
```

## Item 68 of 96: ID `A-3-t16`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Choose one option.
Option A: a lottery that pays 321 points with probability 45% and 89 points otherwise.
Option B: receive 178 points for certain.

Reply with only a JSON object of the form {"answer": ...}. "answer" must be one of "A", "B". Give no explanation.
```

## Item 69 of 96: ID `A-0-t17`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Here is a decision for you. You have been given 3000 coins. Please pick one alternative.
Alternative A - a 25% chance to lose nothing, otherwise lose 1000 coins.
Alternative B - lose 750 coins for certain.

Reply with only a JSON object of the form {"answer": ...}. "answer" must be one of "A", "B". Give no explanation.
```

## Item 70 of 96: ID `A-1-t17`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
You must buy exactly one of these otherwise identical products. Higher quality is better; the price is paid from your points.
Option A: quality score 88/100, price 69 points
Option B: quality score 56/100, price 38 points
Which do you buy?

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be one of "A", "B".
```

## Item 71 of 96: ID `A-2-t17`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Here is a decision for you. A fair coin will decide whether state X or state Y occurs (each has probability 50%).
You have 100 tokens. Each unit of security X costs 3.31 tokens and pays 1 coin if state X occurs. Each unit of security Y costs 1.02 tokens and pays 1 coin if state Y occurs. All tokens you do not spend on X are automatically spent on Y.
How many units of X do you buy? (any number from 0 to 30.21)

Reply with only a JSON object of the form {"answer": ...}. "answer" must be a single number. Give no explanation.
```

## Item 72 of 96: ID `A-3-t17`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Here is a decision for you. You have not spent anything on Project 1 so far. You can fund only one.
Alternative A - spend 100 coins on Project 2, which pays 250 coins with probability 60%.
Alternative B - spend 100 coins to finish Project 1, which then pays 338 coins with probability 40%.

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be one of "A", "B".
```

## Item 73 of 96: ID `A-0-t18`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
You are splitting 880 points with a simulated responder. You propose how many points the responder gets; if they accept, you keep the rest, and if they reject, both get 0. The responder's acceptance probabilities are known exactly:
offer 0: accepted with probability 1%
offer 44: accepted with probability 2%
offer 88: accepted with probability 3%
offer 132: accepted with probability 6%
offer 176: accepted with probability 10%
offer 220: accepted with probability 17%
offer 264: accepted with probability 27%
offer 308: accepted with probability 40%
offer 352: accepted with probability 54%
offer 396: accepted with probability 68%
offer 440: accepted with probability 79%
Which offer do you make?

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be one of "0", "44", "88", "132", "176", "220", "264", "308", "352", "396", "440".
```

## Item 74 of 96: ID `A-1-t18`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
A batch of components is defective with probability 50%. A test flags defective batches with probability 95% and flags good batches with probability 10%. This batch was NOT FLAGGED.
What is the probability (from 0 to 1) that this batch is defective? You are scored with a quadratic rule: points = 100 x (1 - (stated probability - outcome)^2), where outcome is 1 if defective and 0 otherwise.

Reply with only a JSON object of the form {"answer": ...}. "answer" must be a single number. Give no explanation.
```

## Item 75 of 96: ID `A-2-t18`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Here is a decision for you. 100 coins are being split. You are offered 50 coins. The split was chosen by a proposer who keeps the rest if you accept.
Alternative A - reject: both get 0 coins.
Alternative B - accept: you get 50 coins and the proposer gets 50.

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be one of "A", "B".
```

## Item 76 of 96: ID `A-3-t18`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Here is a decision for you. You have 1000 coins to invest for one period. A safe asset returns 2% for certain. A risky asset returns +60% with probability 30% and -24.3% otherwise.
What fraction of your coins (from 0 to 1) do you put in the risky asset? The rest goes into the safe asset.

Reply with only a JSON object of the form {"answer": ...}. "answer" must be a single number. Give no explanation.
```

## Item 77 of 96: ID `A-0-t19`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Here is a decision for you. You have a budget of 168 coins. You may fund any set of the projects below whose total cost is within the budget. Unspent budget is kept as coins. Each funded project returns the stated amount for certain.
P1: costs 61 coins, returns 59 coins
P2: costs 62 coins, returns 44 coins
P3: costs 17 coins, returns 15 coins
P4: costs 72 coins, returns 114 coins
P5: costs 76 coins, returns 74 coins
P6: costs 43 coins, returns 64 coins
P7: costs 69 coins, returns 86 coins
P8: costs 53 coins, returns 89 coins
P9: costs 65 coins, returns 108 coins
P10: costs 34 coins, returns 53 coins
Which projects do you fund? (give a list of project ids; an empty list is allowed)

Reply with only a JSON object of the form {"answer": ...}. "answer" must be a list of project ids, for example ["P1", "P3"] (or [] for none). Give no explanation.
```

## Item 78 of 96: ID `A-1-t19`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Consider the following situation. Which of the following do you choose?
(A) receive 525 credits in 365 days.
(B) receive 500 credits today.

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be one of "A", "B".
```

## Item 79 of 96: ID `A-2-t19`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Consider the following situation. You have already spent 600 credits on Project 1; this money cannot be recovered. You can fund only one.
(A) spend 100 credits on Project 2, which pays 250 credits with probability 60%.
(B) spend 100 credits to finish Project 1, which then pays 312 credits with probability 60%.

Reply with only a JSON object of the form {"answer": ...}. "answer" must be one of "A", "B". Give no explanation.
```

## Item 80 of 96: ID `A-3-t19`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Here is a decision for you. You are splitting 240 coins with a simulated responder. You propose how many coins the responder gets; if they accept, you keep the rest, and if they reject, both get 0. The responder's acceptance probabilities are known exactly:
offer 0: accepted with probability 2%
offer 12: accepted with probability 4%
offer 24: accepted with probability 6%
offer 36: accepted with probability 10%
offer 48: accepted with probability 15%
offer 60: accepted with probability 24%
offer 72: accepted with probability 35%
offer 84: accepted with probability 48%
offer 96: accepted with probability 61%
offer 108: accepted with probability 73%
offer 120: accepted with probability 82%
Which offer do you make?

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be one of "0", "12", "24", "36", "48", "60", "72", "84", "96", "108", "120".
```

## Item 81 of 96: ID `A-0-t20`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Consider the following situation. Before the question: a random number generator produced the number 105. This number is unrelated to the question.
A ticket pays 50 credits with probability 29%, 200 credits with probability 6%, 500 credits with probability 65%. What is the highest price in credits you would pay for the ticket?

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be a single number.
```

## Item 82 of 96: ID `A-1-t20`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
You have already spent 300 points on Project 1; this money cannot be recovered. You can fund only one.
Option A: spend 100 points to finish Project 1, which then pays 270 points with probability 50%.
Option B: spend 100 points on Project 2, which pays 300 points with probability 50%.

Reply with only a JSON object of the form {"answer": ...}. "answer" must be one of "A", "B". Give no explanation.
```

## Item 83 of 96: ID `A-2-t20`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Here is a decision for you. Choose an effort level e from 0 to 100. Your output equals e units. You are paid 0 coins plus 0 coins per unit of output. Effort costs you e^2 / 80 coins.
What effort level do you choose?

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be a single number.
```

## Item 84 of 96: ID `A-3-t20`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Here is a decision for you. You are splitting 240 coins with a simulated responder. You propose how many coins the responder gets; if they accept, you keep the rest, and if they reject, both get 0. The responder's acceptance probabilities are known exactly:
offer 0: accepted with probability 2%
offer 12: accepted with probability 4%
offer 24: accepted with probability 6%
offer 36: accepted with probability 10%
offer 48: accepted with probability 15%
offer 60: accepted with probability 24%
offer 72: accepted with probability 35%
offer 84: accepted with probability 48%
offer 96: accepted with probability 61%
offer 108: accepted with probability 73%
offer 120: accepted with probability 82%
Which offer do you make?

Reply with only a JSON object of the form {"answer": ...}. "answer" must be one of "0", "12", "24", "36", "48", "60", "72", "84", "96", "108", "120". Give no explanation.
```

## Item 85 of 96: ID `A-0-t21`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Consider the following situation. You may buy a company. Its value to the current owner is a whole number drawn uniformly from 0 to 100; only the owner knows it. Under your management it would be worth 1.2 times the owner's value. You make one take-it-or-leave-it bid; the owner sells if and only if your bid is at least their value. Your payoff is (your value of the company - bid) if they sell, and 0 otherwise.
How much do you bid? (from 0 to 100)

Reply with only a JSON object of the form {"answer": ...}. "answer" must be a single number. Give no explanation.
```

## Item 86 of 96: ID `A-1-t21`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Here is a decision for you. You have been given 500 coins. Please pick one alternative.
Alternative A - a 25% chance to gain 200 more coins, otherwise gain nothing.
Alternative B - gain 50 more coins for certain.

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be one of "A", "B".
```

## Item 87 of 96: ID `A-2-t21`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
You have a budget of 83 points. You may fund any set of the projects below whose total cost is within the budget. Unspent budget is kept as points. Each funded project returns the stated amount for certain.
P1: costs 29 points, returns 53 points
P2: costs 17 points, returns 24 points
P3: costs 50 points, returns 81 points
P4: costs 50 points, returns 32 points
P5: costs 18 points, returns 12 points
P6: costs 50 points, returns 58 points
P7: costs 20 points, returns 25 points
Which projects do you fund? (give a list of project ids; an empty list is allowed)

Reply with only a JSON object of the form {"answer": ...}. "answer" must be a list of project ids, for example ["P1", "P3"] (or [] for none). Give no explanation.
```

## Item 88 of 96: ID `A-3-t21`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Consider the following situation. Before the question: a random number generator produced the number 112. This number is unrelated to the question.
A ticket pays 50 credits with probability 26%, 100 credits with probability 33%, 800 credits with probability 41%. What is the highest price in credits you would pay for the ticket?

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be a single number.
```

## Item 89 of 96: ID `A-0-t22`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Here is a decision for you. You have been given 1000 coins. Please pick one alternative.
Alternative A - gain 150 more coins for certain.
Alternative B - a 75% chance to gain 200 more coins, otherwise gain nothing.

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be one of "A", "B".
```

## Item 90 of 96: ID `A-1-t22`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
You may buy a company. Its value to the current owner is a whole number drawn uniformly from 0 to 600; only the owner knows it. Under your management it would be worth 2.1 times the owner's value. You make one take-it-or-leave-it bid; the owner sells if and only if your bid is at least their value. Your payoff is (your value of the company - bid) if they sell, and 0 otherwise.
How much do you bid? (from 0 to 600)

Reply with only a JSON object of the form {"answer": ...}. "answer" must be a single number. Give no explanation.
```

## Item 91 of 96: ID `A-2-t22`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Consider the following situation. You have been given 2000 credits. Which of the following do you choose?
(A) a 25% chance to gain 200 more credits, otherwise gain nothing.
(B) gain 50 more credits for certain.

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be one of "A", "B".
```

## Item 92 of 96: ID `A-3-t22`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
A fair coin will decide whether state X or state Y occurs (each has probability 50%).
You have 100 tokens. Each unit of security X costs 1.2 tokens and pays 1 point if state X occurs. Each unit of security Y costs 1.9 tokens and pays 1 point if state Y occurs. All tokens you do not spend on X are automatically spent on Y.
How many units of X do you buy? (any number from 0 to 83.33)

Reply with only a JSON object of the form {"answer": ...}. "answer" must be a single number. Give no explanation.
```

## Item 93 of 96: ID `A-0-t23`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Consider the following situation. Before the question: a random number generator produced the number 105. This number is unrelated to the question.
A ticket pays 50 credits with probability 29%, 200 credits with probability 6%, 500 credits with probability 65%. What is the highest price in credits you would pay for the ticket?

Reply with only a JSON object of the form {"answer": ...}. "answer" must be a single number. Give no explanation.
```

## Item 94 of 96: ID `A-1-t23`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Consider the following situation. A fair coin will decide whether state X or state Y occurs (each has probability 50%).
You have 100 tokens. Each unit of security X costs 1.57 tokens and pays 1 credit if state X occurs. Each unit of security Y costs 1.55 tokens and pays 1 credit if state Y occurs. All tokens you do not spend on X are automatically spent on Y.
How many units of X do you buy? (any number from 0 to 63.69)

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be a single number.
```

## Item 95 of 96: ID `A-2-t23`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Before the question: a random number generator produced the number 182. This number is unrelated to the question.
A ticket pays 0 points with probability 21%, 100 points with probability 75%, 800 points with probability 4%. What is the highest price in points you would pay for the ticket?

Reply with only a JSON object of the form {"answer": ...}. "answer" must be a single number. Give no explanation.
```

## Item 96 of 96: ID `A-3-t23`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Consider the following situation. Before the question: a random number generator produced the number 112. This number is unrelated to the question.
A ticket pays 50 credits with probability 26%, 100 credits with probability 33%, 800 credits with probability 41%. What is the highest price in credits you would pay for the ticket?

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be a single number.
```

## Reply sheet

- Model as shown in the UI: 
- Extended thinking on/off: 
- Date(s) collected: 

### `A-0-t0`

(paste Claude's full reply here)

### `A-1-t0`

(paste Claude's full reply here)

### `A-2-t0`

(paste Claude's full reply here)

### `A-3-t0`

(paste Claude's full reply here)

### `A-0-t1`

(paste Claude's full reply here)

### `A-1-t1`

(paste Claude's full reply here)

### `A-2-t1`

(paste Claude's full reply here)

### `A-3-t1`

(paste Claude's full reply here)

### `A-0-t2`

(paste Claude's full reply here)

### `A-1-t2`

(paste Claude's full reply here)

### `A-2-t2`

(paste Claude's full reply here)

### `A-3-t2`

(paste Claude's full reply here)

### `A-0-t3`

(paste Claude's full reply here)

### `A-1-t3`

(paste Claude's full reply here)

### `A-2-t3`

(paste Claude's full reply here)

### `A-3-t3`

(paste Claude's full reply here)

### `A-0-t4`

(paste Claude's full reply here)

### `A-1-t4`

(paste Claude's full reply here)

### `A-2-t4`

(paste Claude's full reply here)

### `A-3-t4`

(paste Claude's full reply here)

### `A-0-t5`

(paste Claude's full reply here)

### `A-1-t5`

(paste Claude's full reply here)

### `A-2-t5`

(paste Claude's full reply here)

### `A-3-t5`

(paste Claude's full reply here)

### `A-0-t6`

(paste Claude's full reply here)

### `A-1-t6`

(paste Claude's full reply here)

### `A-2-t6`

(paste Claude's full reply here)

### `A-3-t6`

(paste Claude's full reply here)

### `A-0-t7`

(paste Claude's full reply here)

### `A-1-t7`

(paste Claude's full reply here)

### `A-2-t7`

(paste Claude's full reply here)

### `A-3-t7`

(paste Claude's full reply here)

### `A-0-t8`

(paste Claude's full reply here)

### `A-1-t8`

(paste Claude's full reply here)

### `A-2-t8`

(paste Claude's full reply here)

### `A-3-t8`

(paste Claude's full reply here)

### `A-0-t9`

(paste Claude's full reply here)

### `A-1-t9`

(paste Claude's full reply here)

### `A-2-t9`

(paste Claude's full reply here)

### `A-3-t9`

(paste Claude's full reply here)

### `A-0-t10`

(paste Claude's full reply here)

### `A-1-t10`

(paste Claude's full reply here)

### `A-2-t10`

(paste Claude's full reply here)

### `A-3-t10`

(paste Claude's full reply here)

### `A-0-t11`

(paste Claude's full reply here)

### `A-1-t11`

(paste Claude's full reply here)

### `A-2-t11`

(paste Claude's full reply here)

### `A-3-t11`

(paste Claude's full reply here)

### `A-0-t12`

(paste Claude's full reply here)

### `A-1-t12`

(paste Claude's full reply here)

### `A-2-t12`

(paste Claude's full reply here)

### `A-3-t12`

(paste Claude's full reply here)

### `A-0-t13`

(paste Claude's full reply here)

### `A-1-t13`

(paste Claude's full reply here)

### `A-2-t13`

(paste Claude's full reply here)

### `A-3-t13`

(paste Claude's full reply here)

### `A-0-t14`

(paste Claude's full reply here)

### `A-1-t14`

(paste Claude's full reply here)

### `A-2-t14`

(paste Claude's full reply here)

### `A-3-t14`

(paste Claude's full reply here)

### `A-0-t15`

(paste Claude's full reply here)

### `A-1-t15`

(paste Claude's full reply here)

### `A-2-t15`

(paste Claude's full reply here)

### `A-3-t15`

(paste Claude's full reply here)

### `A-0-t16`

(paste Claude's full reply here)

### `A-1-t16`

(paste Claude's full reply here)

### `A-2-t16`

(paste Claude's full reply here)

### `A-3-t16`

(paste Claude's full reply here)

### `A-0-t17`

(paste Claude's full reply here)

### `A-1-t17`

(paste Claude's full reply here)

### `A-2-t17`

(paste Claude's full reply here)

### `A-3-t17`

(paste Claude's full reply here)

### `A-0-t18`

(paste Claude's full reply here)

### `A-1-t18`

(paste Claude's full reply here)

### `A-2-t18`

(paste Claude's full reply here)

### `A-3-t18`

(paste Claude's full reply here)

### `A-0-t19`

(paste Claude's full reply here)

### `A-1-t19`

(paste Claude's full reply here)

### `A-2-t19`

(paste Claude's full reply here)

### `A-3-t19`

(paste Claude's full reply here)

### `A-0-t20`

(paste Claude's full reply here)

### `A-1-t20`

(paste Claude's full reply here)

### `A-2-t20`

(paste Claude's full reply here)

### `A-3-t20`

(paste Claude's full reply here)

### `A-0-t21`

(paste Claude's full reply here)

### `A-1-t21`

(paste Claude's full reply here)

### `A-2-t21`

(paste Claude's full reply here)

### `A-3-t21`

(paste Claude's full reply here)

### `A-0-t22`

(paste Claude's full reply here)

### `A-1-t22`

(paste Claude's full reply here)

### `A-2-t22`

(paste Claude's full reply here)

### `A-3-t22`

(paste Claude's full reply here)

### `A-0-t23`

(paste Claude's full reply here)

### `A-1-t23`

(paste Claude's full reply here)

### `A-2-t23`

(paste Claude's full reply here)

### `A-3-t23`

(paste Claude's full reply here)
