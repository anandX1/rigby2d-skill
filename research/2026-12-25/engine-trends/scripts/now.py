"""Step 20. Untied studios: the biggest games alive now, the past winners, and what new games that hold players have in common (releases since 1 Nov 2026)."""
import json,re,collections as C,sys
import numpy as np
from names import norm
from traits_def import T
from robust import Q,D as RTP
from flags import *
DT={}
for l in open('../cache/details.jsonl',encoding='utf8'):
    d=json.loads(l);p=d.get('prof') or {};t=((p.get('tagline')or'')+' '+(p.get('description')or'')).strip()
    if t:DT[d['k']]=re.sub(r'\s+',' ',t)
def bad(x):
    r=RTP.get(x['k']);bp=x['b']/max(x['p'],1);ab=x['t']/max(x['b'],1);return bool(r and r<2 and (r>.968 or r<.955)) or (x['p']>=200 and (bp>1340 or (bp>700 and ab<.10)))
U=[x for x in Q.values() if x['s'] not in ALL]
def li(l,n,w=110):
    for x in l[:n]:print(f"  {x['n'][:28]:28} {x['sn'][:20]:20} {x['r']} all {x['p']:6} 30d {x.get('p30') or 0:5} x{x['x']:5.1f} stay {'-' if x['stay_pct'] is None else round(x['stay_pct']):>3} {'S' if x['srank']>50 else 'B'}{'!' if bad(x) else ' '} | {DT.get(x['k'],'')[:w]}")
if sys.argv[1]=='a':
    print('MOST PLAYERS IN THE LAST 30 DAYS, untied, released before 24 Nov (so a full 30 days)');li(sorted([x for x in U if x['r']<'2026-11-24'],key=lambda x:-(x.get('p30') or 0)),28,60)
    for nm,a,b in(('PAST Oct 2025 - Jun 2026','2025-10','2026-06'),('Jul - Oct 2026','2026-07','2026-10'),('SINCE NOV 2026','2026-11','2026-12')):
        print('\n'+nm+', small untied, biggest');li(sorted([x for x in U if a<=x['r'][:7]<=b and x['srank']>50],key=lambda x:-x['p']),24,60)
if sys.argv[1]=='b':
    N=[x for x in U if x['r']>='2026-11-01' and x['stay_pct'] is not None and not bad(x)]
    print('untied games since 1 Nov with 100+ players in 30 days',len(N),'mean stay rank',np.mean([x['stay_pct'] for x in N]))
    nm={x['k']:norm(x['n']) for x in N};rng=np.random.default_rng(2);rows=[];al=np.array([x['stay_pct'] for x in N])
    for t,rx in T.items():
        if not rx:continue
        m=np.array([bool(re.search(rx,nm[x['k']])) for x in N])
        if m.sum()<10:continue
        a=al[m];z=(a.mean()-al[~m].mean())/(al.std()*(1/len(a)+1/(~m).sum())**.5);from math import erfc
        rows.append((t,len(a),a.mean(),100*(a>=80).mean(),len({x['s'] for x,y in zip(N,m) if y and x['stay_pct']>=80}),erfc(abs(z)/2**.5)))
    rows.sort(key=lambda r:r[5]);K=max([i+1 for i,r in enumerate(rows) if r[5]<=.05*(i+1)/len(rows)] or [0]);print('traits tested',len(rows),'pass after correction',[r[0] for r in rows[:K]])
    for r in sorted(rows,key=lambda r:-r[2]):print(f"  {r[0]:14} n{r[1]:4} stay rank {r[2]:4.0f}  in the top fifth {r[3]:3.0f}% ({r[4]} studios) p {r[5]:.3f}")
    print('\nHOLD BEST: stay rank 90+, 300+ players in 30 days, one line per game');li(sorted([x for x in N if x['stay_pct']>=90 and x['p30']>=300],key=lambda x:-x['p30']),70,95)
if sys.argv[1]=='c':
    A=json.load(open('../cache/actgames.json',encoding='utf8'));from acttable import G,CELL;from math import erfc
    A=[x for x in A if x['stay_pct'] is not None and not bad(Q[x['k']])];al=np.array([x['stay_pct'] for x in A]);rows=[]
    for n,f in {**G,**CELL}.items():
        m=np.array([bool(f(x)) for x in A])
        if m.sum()<8 or (~m).sum()<8:continue
        a=al[m];z=(a.mean()-al[~m].mean())/(al.std()*(1/len(a)+1/(~m).sum())**.5);rows.append((n,len(a),a.mean(),1.96*al.std()/len(a)**.5,erfc(abs(z)/2**.5)))
    rows.sort(key=lambda r:r[4]);K=max([i+1 for i,r in enumerate(rows) if r[4]<=.05*(i+1)/len(rows)] or [0]);print('STAYING BY TYPE, described small untied games',len(A),'tests',len(rows),'pass',[r[0] for r in rows[:K]])
    for r in sorted(rows,key=lambda r:-r[2]):print(f"  {r[0][:46]:46} n{r[1]:4} stay rank {r[2]:3.0f} +-{r[3]:2.0f} p {r[4]:.3f}")
