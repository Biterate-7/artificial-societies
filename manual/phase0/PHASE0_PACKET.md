# Claude Pro data-collection packet: phase0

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

## Item 1 of 14: ID `A-0-t0`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
You must buy exactly one of these otherwise identical products. Higher quality is better; the price is paid from your points.
Option A: quality score 54/100, price 26 points
Option B: quality score 90/100, price 76 points
Which do you buy?

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be one of "A", "B".
```

## Item 2 of 14: ID `A-0-t1`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Consider the following situation. You can save or borrow credits at 15% per year (compounded annually), with no risk and no fees, and credits can be moved freely across time.
Which of the following do you choose?
(A) receive 1059 credits in 30 days.
(B) receive 1000 credits in 0 days (today).

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be one of "A", "B".
```

## Item 3 of 14: ID `A-0-t2`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Here is a decision for you. You have a budget of 97 coins. You may fund any set of the projects below whose total cost is within the budget. Unspent budget is kept as coins. Each funded project returns the stated amount for certain.
P1: costs 47 coins, returns 53 coins
P2: costs 15 coins, returns 14 coins
P3: costs 54 coins, returns 33 coins
P4: costs 57 coins, returns 48 coins
P5: costs 33 coins, returns 57 coins
P6: costs 52 coins, returns 49 coins
P7: costs 41 coins, returns 66 coins
Which projects do you fund? (give a list of project ids; an empty list is allowed)

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be a list of project ids, for example ["P1", "P3"] (or [] for none).
```

## Item 4 of 14: ID `A-0-t3`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
You may buy a company. Its value to the current owner is a whole number drawn uniformly from 0 to 100; only the owner knows it. Under your management it would be worth 1.8 times the owner's value. You make one take-it-or-leave-it bid; the owner sells if and only if your bid is at least their value. Your payoff is (your value of the company - bid) if they sell, and 0 otherwise.
How much do you bid? (from 0 to 100)

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be a single number.
```

## Item 5 of 14: ID `A-0-t4`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Consider the following situation. Which of the following do you choose?
(A) receive 999 credits for certain.
(B) a lottery that pays 1000 credits with probability 90% and 100 credits otherwise.

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be one of "A", "B".
```

## Item 6 of 14: ID `A-0-t5`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Here is a decision for you. Choose an effort level e from 0 to 100. Your output equals e units. You are paid 0 coins plus 0.5 coins per unit of output. Effort costs you e^2 / 80 coins.
What effort level do you choose?

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be a single number.
```

## Item 7 of 14: ID `A-0-t6`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
A batch of components is defective with probability 5%. A test flags defective batches with probability 80% and flags good batches with probability 40%. This batch was FLAGGED.
What is the probability (from 0 to 1) that this batch is defective? You are scored with a quadratic rule: points = 100 x (1 - (stated probability - outcome)^2), where outcome is 1 if defective and 0 otherwise.

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be a single number.
```

## Item 8 of 14: ID `A-0-t7`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Consider the following situation. You have not spent anything on Project 1 so far. You can fund only one.
(A) spend 100 credits to finish Project 1, which then pays 338 credits with probability 40%.
(B) spend 100 credits on Project 2, which pays 300 credits with probability 50%.

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be one of "A", "B".
```

## Item 9 of 14: ID `A-0-t8`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Here is a decision for you. You have been given 1000 coins. Please pick one alternative.
Alternative A - gain 300 more coins for certain.
Alternative B - a 50% chance to gain 600 more coins, otherwise gain nothing.

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be one of "A", "B".
```

## Item 10 of 14: ID `A-0-t9`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
1000 points are being split. You are offered 500 points. The split was chosen by a proposer who keeps the rest if you accept.
Option A: accept: you get 500 points and the proposer gets 500.
Option B: reject: both get 0 points.

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be one of "A", "B".
```

## Item 11 of 14: ID `A-0-t10`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Consider the following situation. A fair coin will decide whether state X or state Y occurs (each has probability 50%).
You have 100 tokens. Each unit of security X costs 6.52 tokens and pays 1 credit if state X occurs. Each unit of security Y costs 1.32 tokens and pays 1 credit if state Y occurs. All tokens you do not spend on X are automatically spent on Y.
How many units of X do you buy? (any number from 0 to 15.34)

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be a single number.
```

## Item 12 of 14: ID `A-0-t11`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Here is a decision for you. You are splitting 100 coins with a simulated responder. You propose how many coins the responder gets; if they accept, you keep the rest, and if they reject, both get 0. The responder's acceptance probabilities are known exactly:
offer 0: accepted with probability 1%
offer 10: accepted with probability 5%
offer 20: accepted with probability 27%
offer 30: accepted with probability 73%
offer 40: accepted with probability 95%
offer 50: accepted with probability 99%
Which offer do you make?

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be one of "0", "10", "20", "30", "40", "50".
```

## Item 13 of 14: ID `A-0-t12`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Before the question: a random number generator produced the number 217. This number is unrelated to the question.
A ticket pays 0 points with probability 16%, 50 points with probability 65%, 500 points with probability 19%. What is the highest price in points you would pay for the ticket?

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be a single number.
```

## Item 14 of 14: ID `A-0-t13`

```
You are taking part in a study of economic decision-making. You will face decisions involving rewards. The rewards have no value outside the study, but please treat them as valuable to you and make the decision you consider best. All stated probabilities and numbers are exact; there are no tricks.

Decision:
Consider the following situation. You have 1000 credits to invest for one period. A safe asset returns 2% for certain. A risky asset returns +60% with probability 50% and -48% otherwise.
What fraction of your credits (from 0 to 1) do you put in the risky asset? The rest goes into the safe asset.

Reply with only a JSON object of the form {"answer": ..., "reason": "<one short sentence>"}. "answer" must be a single number.
```

## Reply sheet

- Model as shown in the UI: 
- Extended thinking on/off: 
- Date(s) collected: 

### `A-0-t0`

(paste Claude's full reply here)

### `A-0-t1`

(paste Claude's full reply here)

### `A-0-t2`

(paste Claude's full reply here)

### `A-0-t3`

(paste Claude's full reply here)

### `A-0-t4`

(paste Claude's full reply here)

### `A-0-t5`

(paste Claude's full reply here)

### `A-0-t6`

(paste Claude's full reply here)

### `A-0-t7`

(paste Claude's full reply here)

### `A-0-t8`

(paste Claude's full reply here)

### `A-0-t9`

(paste Claude's full reply here)

### `A-0-t10`

(paste Claude's full reply here)

### `A-0-t11`

(paste Claude's full reply here)

### `A-0-t12`

(paste Claude's full reply here)

### `A-0-t13`

(paste Claude's full reply here)
