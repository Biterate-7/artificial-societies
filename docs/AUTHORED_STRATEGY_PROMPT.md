# Prompt for a Claude-authored strategy (label: authored_strategy)

Paste the text below into a **fresh** Claude Pro chat with memory off. Save the Python it returns as `strategies/<name>.py`, **read it** before running it, and record the chat date and model in the file's docstring.

---
Write a Python module with one function `decide(scenario: dict, info: dict)` that makes the decision you would make in each of the economic decision problems described below. Use only the Python standard library. Return:
- for `answer_kind == "choice"`: one of the strings in `scenario["answer_schema"]["enum"]`;
- for `answer_kind == "number"`: a float within `scenario["params"]["bounds"]`;
- for `answer_kind == "subset"`: a list of project ids from `scenario["params"]["ids"]`.

`scenario["family"]` is one of: lottery, framing, intertemporal, budget, knapsack, portfolio, ultimatum_proposer, ultimatum_responder, bayes, lemons, effort, decoy, anchoring, sunk_cost. `scenario["prompt"]` holds the exact text a decision-maker would see, and `scenario["params"]` holds its numbers. In choice problems, `params["labels"]` maps option letters to roles. `info` describes what the decision-maker remembers and can be ignored.

Make the decisions you would actually make, not necessarily the textbook ones.

[Paste 2–3 example prompts from `python -m artsoc manual-next` here.]
---
