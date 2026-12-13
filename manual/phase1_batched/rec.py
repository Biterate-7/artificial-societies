"""Append one chat's raw result (JSON from the browser) to raw_chats_ACTUAL_CLAUDE.jsonl after integrity checks."""
import json, sys, hashlib
from datetime import datetime, timezone
from pathlib import Path
HERE = Path(__file__).resolve().parent
chat_id = sys.argv[1]
d = json.loads(sys.stdin.read())
bp = json.loads((HERE / 'batch_plan.json').read_text())
c = [c for c in bp['chats'] if c['chat_id'] == chat_id][0]
f = HERE / 'raw_chats_ACTUAL_CLAUDE.jsonl'
done = [json.loads(l)['chat_id'] for l in f.read_text().splitlines()] if f.exists() else []
assert chat_id not in done, 'already recorded'
assert d['human_sha'] == c['sha'], 'sent text differs from plan'
assert d['reply'] is not None and hashlib.sha256(d['reply'].encode()).hexdigest() == d['reply_sha'], 'reply transcription mismatch'
assert d['n_human'] == 1 and d['n_assistant'] == 1 and d['human_attachments'] == 0
assert d['model'] == 'claude-opus-5-5' and d['effort'] == 'high' and not d['is_temporary']
d.update(chat_id=chat_id, kind=c['kind'], items=c['items'], sent_text_sha=c['sha'], model_shown='Opus 5.5 (effort: High)',
         thinking=f"no thinking toggle in UI; thinking_mode={d['thinking_mode']}, effective_thinking_mode={d['effective_thinking_mode']}",
         recorded_at=datetime.now(timezone.utc).isoformat())
with open(f, 'a') as fh: fh.write(json.dumps(d) + '\n')
print('recorded', chat_id, len(done) + 1, '/ 35;', d['stop_reason'], d['content_types'])
print(d['reply'])
