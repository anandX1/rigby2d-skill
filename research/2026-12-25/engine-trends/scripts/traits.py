"""Step 8. Exact name traits over every small-studio game (about 12,000). Studio-level bootstrap; Benjamini-Hochberg over all traits tested."""
import json,re,sys,math
import numpy as np
from names import norm
from sample import FL
Q=[json.loads(l) for l in open('../cache/scored.jsonl',encoding='utf8')];S=[x for x in Q if x['srank']>50 and x['s'] not in FL]
from traits_def import T
s=np.array([x['s'] for x in S]);u,ui=np.unique(s,return_inverse=True);r=np.array([x['reach'] for x in S]);h=(r>=90).astype(float);late=np.array([x['r']>='2026-10-01' for x in S]);nm=[norm(x['n']) for x in S]
rng=np.random.default_rng(3)
def test(m):
    """studio-weighted cluster test: mean percentile and hit share, studio is the unit of resampling"""
    ix=np.where(m)[0];g=ui[ix];ug,gi=np.unique(g,return_inverse=True);k=len(ug)
    c=np.bincount(gi);sh=np.bincount(gi,h[ix]);sp=np.bincount(gi,r[ix])
    b=rng.integers(0,k,(800,k));n=c[b].sum(1);H=sh[b].sum(1)/n;M=sp[b].sum(1)/n
    top=np.sort(sh)[::-1];return len(ix),k,H,M,sh.sum(),int((sh>0).sum())
base=r.mean();bh=h.mean();print(f'{len(S)} games, {len(u)} studios, mean pct {base:.1f}, hit share {bh*100:.1f}%')
rows=[]
for t,p in T.items():
    if p is None:m=np.array([x['n'].isupper() and len(x['n'])>3 for x in S])
    else:
        q=re.compile(p);m=np.array([bool(q.search(n)) for n in nm])
    if m.sum()<15:print('too few',t,m.sum());continue
    n,k,H,M,hs,hk=test(m);a,b2=[(int(q.sum()),0,0,0,h[q].sum()) for q in (m&~late,m&late)]
    z=(r[m].mean()-base)/M.std();zh=(h[m].mean()-bh)/max(H.std(),1e-6);pv=math.erfc(abs(z)/2**.5)
    rows.append(dict(t=t,n=n,k=k,hit=h[m].mean()*100,lo=np.percentile(H,2.5)*100,hi=np.percentile(H,97.5)*100,pct=r[m].mean(),z=z,p=pv,hk=hk,n1=a[0],h1=a[4]/max(a[0],1)*100,p1=r[m&~late].mean() if a[0] else float('nan'),n2=b2[0],h2=b2[4]/max(b2[0],1)*100,p2=r[m&late].mean() if b2[0] else float('nan')))
rows.sort(key=lambda x:x['p']);K=len(rows);ok=0
for i,x in enumerate(rows):
    if x['p']<=.05*(i+1)/K:ok=i+1
for i,x in enumerate(rows):x['bh']=i<ok
json.dump(rows,open('../cache/traits.json','w'),default=float)
for x in sorted(rows,key=lambda x:-x['pct']):print(f"{x['t']:14}{'*' if x['bh'] else ' '} n{x['n']:5} st{x['k']:4} hit {x['hit']:5.1f}% [{x['lo']:4.1f}-{x['hi']:4.1f}] by {x['hk']:3} st | pct {x['pct']:5.1f} z{x['z']:5.1f} | to Sep26 n{x['n1']:4} hit {x['h1']:4.0f}% pct {x['p1']:3.0f} | Oct-Dec n{x['n2']:4} hit {x['h2']:4.0f}% pct {x['p2']:3.0f}")
