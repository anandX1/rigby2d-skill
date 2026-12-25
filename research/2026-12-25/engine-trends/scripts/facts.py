"""Step 25. RTP, top prize and spread: every small untied hit (1,188) against the randomly drawn rest (1,307), matched by month."""
import json,collections as C
import numpy as np
from robust import Q
from flags import *
F={}
for l in open('../cache/details.jsonl',encoding='utf8'):
    d=json.loads(l);F[d['k']]=d.get('facts') or {}
fair=set(json.load(open('../cache/fair.json')));mo=lambda r:'early' if r<'2026-07' else r[:7]
P=[dict(x,f=F[x['k']],m=mo(x['r']),hit=x['reach']>=90) for x in Q.values() if x['s'] not in ALL and x['srank']>50 and x['k'] in F and (x['reach']>=90 or x['k'] in fair)]
print('hits',sum(x['hit'] for x in P),'rest',sum(not x['hit'] for x in P));rng=np.random.default_rng(3)
ST=sorted({x['s'] for x in P});si=np.array([ST.index(x['s']) for x in P]) if len(ST)<1 else None
I={s:i for i,s in enumerate(ST)};si=np.array([I[x['s']] for x in P]);MS=sorted({x['m'] for x in P});mi=np.array([MS.index(x['m']) for x in P]);hit=np.array([x['hit'] for x in P])
CN=np.stack([np.bincount(rng.integers(0,len(ST),len(ST)),minlength=len(ST)) for _ in range(300)])[:,si].astype(float)
def mh(t,c):
    n=d=0.
    for m in range(len(MS)):
        k=mi==m;a=(c*(t&hit&k)).sum();b=(c*(t&~hit&k)).sum();e=(c*(~t&hit&k)).sum();f=(c*(~t&~hit&k)).sum();N=a+b+e+f
        if N:n+=a*f/N;d+=b*e/N
    return n/d if d else np.nan
def fv(x,k):
    v=x['f'].get(k);return float(v) if v not in(None,'') else np.nan
R=np.array([fv(x,'rtp') for x in P]);M=np.array([fv(x,'maxWin') for x in P]);SD=np.array([fv(x,'standardDeviation') for x in P]);R=np.where(R>2,R/100,R)
print('known rtp',np.isfinite(R).sum(),'max',np.isfinite(M).sum(),'sd',np.isfinite(SD).sum(),'median max win hits',np.nanmedian(M[hit]),'rest',np.nanmedian(M[~hit]),'median sd',np.nanmedian(SD[hit]),np.nanmedian(SD[~hit]))
for n,t in(('RTP 96.65%+',R>=.9665),('RTP 96.4-96.65%',(R>=.964)&(R<.9665)),('RTP under 96.15%',R<.9615),('top prize under 5,000x',M<5000),('top prize 5,000-9,999x',(M>=5000)&(M<10000)),('top prize 10,000-19,999x',(M>=10000)&(M<20000)),('top prize 20,000-49,999x',(M>=20000)&(M<50000)),('top prize 50,000x+',M>=50000),('top prize 100,000x+',M>=100000),('spread under 10',SD<10),('spread 10-20',(SD>=10)&(SD<20)),('spread 20-35',(SD>=20)&(SD<35)),('spread 35+',SD>=35)):
    b=[mh(t,c) for c in CN];st=[x['stay_pct'] for x,y in zip(P,t) if y and x['stay_pct'] is not None];print(f"{n:26} hits {100*t[hit].mean():4.1f}% rest {100*t[~hit].mean():4.1f}% odds x{mh(t,np.ones(len(P))):.2f} [{np.nanpercentile(b,2.5):.2f}-{np.nanpercentile(b,97.5):.2f}] stay {np.mean(st):.0f} n{len(st)}")
