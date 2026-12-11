# Collecting live Claude decisions through Claude Pro (no API, no cost)

Every record collected this way is labelled `decision_source = live_claude`, `data_class = ACTUAL_CLAUDE`.

## One-time setup in claude.ai
1. Settings: turn **off** memory and past-chat search. Use no Project, no custom instructions, and no style.
2. Use a temporary or incognito chat where available.
3. Choose one model and keep it for the whole plan. Write its exact name as shown in the UI, and whether extended thinking is on, into `interface_settings` in `plan.json`.

## Create a plan
```
python -m artsoc manual-plan --out manual/phase0 --conditions A --chats 1 --episodes 14
python -m artsoc manual-plan --out manual/phase1 --conditions A --chats 4 --episodes 24
python -m artsoc manual-plan --out manual/phase2 --conditions B C D --chats 4 --episodes 24
```

## Loop
```
python -m artsoc manual-next   --plan manual/phase1      # prints the label, where to paste, and the message
# paste the message into the chat it names (NEW chat, or SAME chat for condition B)
python -m artsoc manual-submit --plan manual/phase1      # paste Claude's full reply, then Ctrl-D
python -m artsoc manual-status --plan manual/phase1
```
- Paste the message exactly as printed, and paste Claude's **entire** reply back, even if it ignored the format. The parser extracts the JSON, and anything it cannot use is coded as an abstention.
- If Claude declines, run `manual-submit --refused`.
- Never edit, regenerate or retry a reply. The first reply is the data. If something went wrong (a wrong chat, a typo), record it and add `--note "..."`.
- The tool interleaves conditions round-robin. Follow its order, because condition D needs other chats' earlier rounds.
- You can stop at any time; the next `manual-next` resumes where you left off.

## Analyse
```
python -m artsoc evaluate manual/phase1/live_episodes.jsonl runs/local_main_v1/episodes.jsonl --out reports/phase1
```
Live chat *i* uses the same items and chance draws as local slot *i*, so Live and Local rows are comparable item by item. Always read the `decision_source` column.
