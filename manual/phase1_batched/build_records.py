"""Turn raw claude.ai replies (raw_chats_ACTUAL_CLAUDE.jsonl) into scored episode records.
Primary data: every item's answer from its batch chat (96 records, live_episodes.jsonl).
Controls: the 15 solo replies (solo_control_episodes.jsonl)."""
import json, re, sys
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from artsoc.manual import _load, _schedule, parse_reply
from artsoc.environment import realize
from artsoc.scenarios import validate_answer, currency

HERE = Path(__file__).resolve().parent
plan_dir = HERE.parent / 'phase1'
_, plan, _ = _load(plan_dir)
bp = json.loads((HERE / 'batch_plan.json').read_text())
items = {i['item_id']: i for i in bp['items']}
raw = [json.loads(l) for l in (HERE / 'raw_chats_ACTUAL_CLAUDE.jsonl').read_text().splitlines() if l.strip()]
chats = {c['chat_id']: c for c in bp['chats']}
ids = [r['chat_id'] for r in raw]
assert len(ids) == len(set(ids)), 'duplicate chat'

def split_batch(text, n):
    marks = list(re.finditer(r'(?m)^\W*Item\s+(\d+)\s*[:.\-]', text))
    seg = {}
    for j, m in enumerate(marks):
        k = int(m.group(1)); end = marks[j+1].start() if j+1 < len(marks) else len(text)
        if k in seg: raise ValueError(f'item {k} labelled twice')
        seg[k] = text[m.end():end].strip()
    return seg

def record(item_id, reply_text, rawc, pos, n, kind):
    it = items[item_id]; k, t = it['slot'], it['t']
    sc = _schedule(plan, k)[t]
    obj, perr = parse_reply(reply_text) if reply_text is not None else (None, 'no labelled answer for this item')
    rawans = obj.get('answer') if obj else None
    ok, ans, verr = validate_answer(sc, rawans) if obj else (False, None, perr)
    env_rng = np.random.default_rng([plan['seed'], k, t, 99])
    payoff, fb = realize(sc, ans if ok else None, env_rng)
    s = dict(plan['interface_settings'])
    s.update(model_as_shown_in_ui=rawc['model_shown'], extended_thinking=rawc['thinking'],
             collection_note='collected by Claude driving claude.ai in the built-in browser of the Claude desktop app',
             chat_url=rawc['url'], chat_id=rawc['chat_id'], chat_kind=kind, position_in_chat=pos, items_in_chat=n,
             batch_seed=bp['seed'])
    return {"run_id": "phase1_batched" if kind == 'batch' else 'phase1_solo_control',
            "episode_id": f"live-{item_id}" + ("" if kind == 'batch' else "-solo"),
            "agent_id": f"live_claude-A-{k}", "agent_kind": "live_claude", "decision_source": "live_claude",
            "data_class": "ACTUAL_CLAUDE", "condition": "A", "slot": k, "t": t, "family": sc.family,
            "variant": sc.variant, "prompt_variant": sc.prompt_variant, "difficulty": sc.difficulty,
            "response_format": it['fmt'], "scenario": sc.to_dict(),
            "info_state": {"type": "stateless" if kind == 'solo' else "batched_stateless",
                           "message_shown": it['message'], "chat_message_full": chats[rawc['chat_id']]['text'],
                           "other_items_in_chat": [x for x in chats[rawc['chat_id']]['items'] if x != item_id]},
            "raw_reply": reply_text, "raw_chat_reply": rawc['reply'], "raw_answer": rawans,
            "reason": obj.get('reason') if obj else None, "valid": ok, "answer": ans, "error": verr,
            "abstained": not ok, "refused": False, "procedure": None, "p_deliberate": None, "payoff": payoff,
            "r": None, "feedback": currency(fb, sc.prompt_variant), "memory_after": None,
            "interface_settings": s, "recorded_at": rawc['recorded_at'], "note": rawc.get('note', '')}

batch, solo = [], []
for rc in raw:
    c = chats[rc['chat_id']]
    assert rc['sent_text_sha'] == __import__('hashlib').sha256(c['text'].encode()).hexdigest(), rc['chat_id']
    if c['kind'] == 'solo':
        solo.append(record(c['items'][0], rc['reply'], rc, 1, 1, 'solo'))
    else:
        seg = split_batch(rc['reply'], len(c['items']))
        extra = set(seg) - set(range(1, len(c['items'])+1))
        if extra: print('WARNING extra labels', rc['chat_id'], extra)
        for p, iid in enumerate(c['items'], 1):
            batch.append(record(iid, seg.get(p), rc, p, len(c['items']), 'batch'))
got = [r['episode_id'] for r in batch]
assert len(got) == len(set(got))
missing = sorted(set(items) - {r['episode_id'][5:] for r in batch})
print(f'batch records {len(batch)}/96, solo {len(solo)}/15, missing {len(missing)}', missing[:10])
(HERE / 'live_episodes_ACTUAL_CLAUDE.jsonl').write_text(''.join(json.dumps(r, default=float) + '\n' for r in batch))
(HERE / 'solo_control_episodes_ACTUAL_CLAUDE.jsonl').write_text(''.join(json.dumps(r, default=float) + '\n' for r in solo))
print('invalid:', [(r['episode_id'], r['error']) for r in batch + solo if not r['valid']])
