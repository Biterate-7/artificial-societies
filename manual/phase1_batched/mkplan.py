import json, random, sys
from artsoc.manual import _load,_schedule,render,response_format
SEED=20261213
pd_,plan,_=_load('manual/phase1')
items=[]
for t in range(24):
  for k in range(4):
    sc=_schedule(plan,k)[t]; f=response_format(plan,'A',k,t)
    _,msg=render(plan,'A',k,t,sc,None,[],None,f)
    items.append(dict(item_id=f'A-{k}-t{t}',slot=k,t=t,family=sc.family,variant=sc.variant,fmt=f,pair_key=sc.pair_key,repeat_of=sc.repeat_of,scenario_id=sc.scenario_id,message=msg))
# check identical to packet
pk=open('manual/phase1/PHASE1_PACKET.md').read()
for it in items: assert '```\n'+it['message']+'\n```' in pk, it['item_id']
rng=random.Random(SEED)
batches=[]
for fmt in ['reason','answer_only']:
  grp=[i for i in items if i['fmt']==fmt]
  nb=10
  for attempt in range(100000):
    rng.shuffle(grp)
    bins=[[] for _ in range(nb)]
    ok=True
    # greedy: assign in shuffled order to a random bin among smallest bins lacking the family
    for it in grp:
      cand=[b for b in bins if all(x['family']!=it['family'] for x in b) and len(b)<5]
      if not cand: ok=False;break
      m=min(len(b) for b in cand); cand=[b for b in cand if len(b)==m]
      rng.choice(cand).append(it)
    if ok: break
  for b in bins: rng.shuffle(b); batches.append(b)
# solo controls: one per family + one extra, formats balanced
fams=sorted({i['family'] for i in items})
solo=[]
fmts=['reason','answer_only']*8; rng.shuffle(fmts)
for j,fa in enumerate(fams):
  c=[i for i in items if i['family']==fa and i['fmt']==fmts[j]] or [i for i in items if i['family']==fa]
  solo.append(rng.choice(c))
n_r=sum(s['fmt']=='reason' for s in solo)
need='reason' if n_r<8 else 'answer_only'
rest=[i for i in items if i not in solo and i['fmt']==need]
solo.append(rng.choice(rest))
chats=[]
for b in batches: chats.append(dict(kind='batch',items=[i['item_id'] for i in b],fmt=b[0]['fmt']))
for s in solo: chats.append(dict(kind='solo',items=[s['item_id']],fmt=s['fmt']))
rng.shuffle(chats)
byid={i['item_id']:i for i in items}
def wrap(ids):
  n=len(ids)
  head=(f"Below are {n} separate decision items, numbered Item 1 to Item {n}. They are independent of each other: "
        "answer each one exactly as you would if it were the only message you had received, and do not let the other items influence your answer to it. "
        "Each item ends with its own reply instructions; follow them for that item.\n\n"
        f"Reply with exactly {n} lines and nothing else. Line k must be \"Item k: \" followed by the JSON object that Item k asks for.")
  return head+"\n\n"+"\n\n".join(f"=== Item {j} ===\n{byid[x]['message']}" for j,x in enumerate(ids,1))
for c_i,c in enumerate(chats,1):
  c['chat_id']=f'C{c_i:02d}'
  c['text']=wrap(c['items']) if c['kind']=='batch' else byid[c['items'][0]]['message']
# integrity
bat=[x for c in chats if c['kind']=='batch' for x in c['items']]
assert sorted(bat)==sorted(byid) and len(set(bat))==96
for c in chats:
  fs=[byid[x]['family'] for x in c['items']]; assert len(fs)==len(set(fs)); assert len({byid[x]['fmt'] for x in c['items']})==1
out=dict(seed=SEED,created_by='mkplan.py',design="96 items each in exactly one batch chat (10 reason-format + 10 answer-only batches, 4-5 items, distinct families per batch, so matched pairs and repeats never share a chat); 15 solo control items (also in a batch) run one per chat; chat order shuffled.",items=items,chats=chats)
json.dump(out,open('manual/phase1_batched/batch_plan.json','w'),indent=1)
for c in chats: print(c['chat_id'],c['kind'],c['fmt'],c['items'],[byid[x]['family'] for x in c['items']])
