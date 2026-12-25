"""Step 19. Untied studios only: what won before, what wins now, what is rising. Exact name traits on every game (no sampling) and hand name tags on the drawn sample."""
import json,re,collections as C,sys
import numpy as np
from names import norm
from traits_def import T
from robust import Q,R as HT,NM
from flags import *
U=[x for x in Q.values() if x['s'] not in ALL];S=[x for x in U if x['srank']>50]
PER=[('Q4 25','2025-10','2025-12'),('Q1 26','2026-01','2026-03'),('Q2 26','2026-04','2026-06'),('Q3 26','2026-07','2026-09'),('Oct 26','2026-10','2026-10'),('Nov 26','2026-11','2026-11'),('Dec 26','2026-12','2026-12')]
inp=lambda x,a,b:a<=x['r'][:7]<=b
rng=np.random.default_rng(8)
def ci(l,f=lambda x:x['reach']>=90,n=500):
    st=C.defaultdict(lambda:[0,0])
    for x in l:st[x['s']][0]+=f(x);st[x['s']][1]+=1
    a=np.array(list(st.values()),float);i=rng.integers(0,len(a),(n,len(a)));z=a[i].sum(1);return np.percentile(z[:,0]/z[:,1],[2.5,97.5])
def chance():
    print('UNTIED STUDIOS, ALL SIZES AND SMALL (outside top 50): chance and size by release period')
    for nm,l in(('untied, any size',U),('untied, small',S)):
        print(' '+nm)
        for p,a,b in PER:
            q=[x for x in l if inp(x,a,b)];v=np.array([x['p'] for x in q]);print(f"   {p}: games {len(q):5} studios {len({x['s'] for x in q}):4} median players {np.median(v):6.0f}  1K+ {100*(v>=1000).mean():4.1f}%  10K+ {100*(v>=10000).mean():5.2f}% ({(v>=10000).sum()})  40K+ {(v>=40000).sum()}")
def winners():
    print('\nBIGGEST UNTIED GAMES BY PERIOD (players all time, times normal for its peers, stay rank)')
    for p,a,b in PER:
        q=sorted([x for x in U if inp(x,a,b) and x['reach']>=90],key=lambda x:-x['p'])[:14]
        print(p,'; '.join(f"{x['n']} ({x['sn']}, {x['p']/1000:.1f}K, x{x['x']:.1f}, stay {'-' if x['stay_pct'] is None else round(x['stay_pct'])}{'' if x['srank']>50 else ', big studio'})" for x in q))
def traits():
    nm={x['k']:norm(x['n']) for x in S};rows=[]
    P2=[('to Jun','2025-10','2026-06'),('Q3','2026-07','2026-09'),('Oct','2026-10','2026-10'),('Nov-Dec','2026-11','2026-12')]
    base={p:np.mean([x['reach']>=90 for x in S if inp(x,a,b)]) for p,a,b in P2};tot={p:sum(inp(x,a,b) for x in S) for p,a,b in P2}
    print('\nbase hit share',{k:round(100*v,1) for k,v in base.items()},'games',tot)
    for t,rx in T.items():
        if not rx:continue
        c=re.compile(rx);l=[x for x in S if c.search(nm[x['k']])]
        if len(l)<12:continue
        o=dict(t=t,n=len(l),hit=np.mean([x['reach']>=90 for x in l]),pct=np.mean([x['reach'] for x in l]),st=len({x['s'] for x in l if x['reach']>=90}));o['ci']=ci(l);o['per']={}
        for p,a,b in P2:
            q=[x for x in l if inp(x,a,b)];o['per'][p]=(len(q),sum(x['reach']>=90 for x in q),len({x['s'] for x in q if x['reach']>=90}),float(np.mean([x['reach'] for x in q])) if q else None)
        old=[x for x in l if x['r']<'2026-11'];new=[x for x in l if x['r']>='2026-11']
        o['dn']=len(new);o['new']=np.mean([x['reach']>=90 for x in new]) if new else np.nan;o['old']=np.mean([x['reach']>=90 for x in old]) if old else np.nan
        # permutation inside studios is not possible for one-game studios, so shuffle old/new labels between studios' games
        y=np.array([x['reach'] for x in old+new]);k=len(old)
        if min(len(old),len(new))>=8:
            d=y[k:].mean()-y[:k].mean();z=np.array([(lambda q:q[k:].mean()-q[:k].mean())(rng.permutation(y)) for _ in range(1500)]);o['chg']=d;o['pchg']=float((np.abs(z)>=abs(d)).mean())
        else:o['chg']=o['pchg']=None
        rows.append(o)
    m=[r for r in rows if r['pchg'] is not None];m.sort(key=lambda r:r['pchg']);K=max([i+1 for i,r in enumerate(m) if r['pchg']<=.05*(i+1)/len(m)] or [0])
    print('change tests',len(m),'pass after correction',[ (r['t'],round(r['chg'],1)) for r in m[:K]])
    print('trait            n   hit% [95%] studios pct | games/hits/studios/pct: to Jun | Q3 | Oct | Nov-Dec | change since Nov (points of score, p)')
    for r in sorted(rows,key=lambda r:-r['hit']):
        print(f"{r['t']:14} {r['n']:4} {100*r['hit']:5.1f} [{100*r['ci'][0]:4.1f}-{100*r['ci'][1]:4.1f}] {r['st']:3} {r['pct']:5.1f} | "+' | '.join(f"{v[0]}/{v[1]}/{v[2]}/{'-' if v[3] is None else round(v[3])}" for v in r['per'].values())+f" | {'-' if r['chg'] is None else format(r['chg'],'+.0f')} p {'-' if r['pchg'] is None else round(r['pchg'],3)}")
    json.dump([{k:(list(v) if isinstance(v,np.ndarray) else v) for k,v in r.items()} for r in rows],open('../cache/untied_traits.json','w'),default=float)
def hand():
    print('\nHAND NAME TAGS, small untied, by period (weighted): n hit% pct studios-with-a-hit')
    l0=[x for x in HT if x['s'] not in ALL and x['srank']>50 and not(x['spec'] or x['odd'])];PP=[('to Jun','2025-10','2026-06'),('Q3','2026-07','2026-09'),('Q4 26','2026-10','2026-12')]
    for k in ['']+list(NM):
        o=[]
        for p,a,b in PP:
            q=[x for x in l0 if k in x['tg'] and inp(x,a,b)];W=sum(x['w'] for x in q) or 1
            o.append(f"{len(q):4} {100*sum(x['w']*(x['reach']>=90) for x in q)/W:5.1f}% {sum(x['w']*x['reach'] for x in q)/W:4.0f} {len({x['s'] for x in q if x['reach']>=90}):3}")
        print((NM.get(k) or 'ALL').ljust(17),' | '.join(o))
if __name__=='__main__':
    {'a':lambda:(chance(),winners()),'b':traits,'c':hand}[sys.argv[1]]()
