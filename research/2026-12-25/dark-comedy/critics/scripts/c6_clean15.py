"""Critic 1. The clean 15 and Hard Hat Havoc: studio history, launch shape, sibling jumps."""
import pickle,json,collections,statistics as st
S='C:/Users/hp/AppData/Local/Temp/claude/s/153534786327/scratchpad/data/'
g,rel=pickle.load(open(S+'all.pkl','rb'));D=json.load(open(S+'details.json',encoding='utf8'))
fit={x[0]:x for x in pickle.load(open(S+'fit.pkl','rb'))}
MON=[f'25-{m:02d}' for m in range(5,13)]+[f'26-{m:02d}' for m in range(1,13)]
names=['Hard Hat Havoc','Plinko 100000','Angry Balls','Drop The Boss','Plinko Xtreme','Blackjack 100','Grease Monkey','The Deep','Sugar Factory 2','Scratch Mania','Motherclucker','Five Horsemen','Dead Canyon','Immortal','Skull Gates']
want={}
for k,v in g.items():
    for nm in names:
        if v[0].lower()==nm.lower():want.setdefault(nm,[]).append(k)
    if 'lilith' in v[0].lower() and v[1]=='monolith':want.setdefault('Liliths Curse',[]).append(k)
ST=collections.defaultdict(list)
for k in g:ST[g[k][1]].append((rel[k],k))
pick={}
for nm,l in want.items():
    k=max(l,key=lambda j:g[j][3]);pick[nm]=k
seen=set()
for nm,k in pick.items():
    v=g[k];s=v[1];tr=v[6]
    print(f"### {nm} [{k}] released {rel[k]} all-time {v[3]} avg bet ${v[5]/max(1,v[4]):.2f} bets/player {v[4]/max(1,v[3]):.0f} x normal {fit[k][6]:.1f}" if k in fit else f"### {nm} [{k}] released {rel[k]} all-time {v[3]} avg bet ${v[5]/max(1,v[4]):.2f}")
    print('  months',{MON[i]:tr[i] for i in range(20) if tr[i]})
    d=D.get(k)
    if d:
        dd=[(x['date'][5:],x['players'],round(x['turnoverUsd']/max(1,x['bets']),2)) for x in d['days'] if x['players']]
        print('  daily',' '.join(f'{a}:{b}' for a,b,c in dd))
    if s not in seen:
        seen.add(s);l=sorted(ST[s]);o=[x for x in l if x[1]!=k];a=[g[j][3] for _,j in o]
        print(f"  studio {s}: {len(l)} live games; others: median all-time {st.median(a) if a else None}, max {max(a) if a else None}")
        print('   ',' | '.join(f"{r_[2:]} {g[j][0][:22]} {g[j][3]}" for r_,j in l)[:1900])
