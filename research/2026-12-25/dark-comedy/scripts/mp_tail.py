"""10-MATHS-PROVEN step 6. (a) base bands, (b) how high the base really goes (win reached once in N spins), (c) the most often a bought bonus could appear in the base game:
odds of a natural bonus cannot be above chance(base win >= X) / chance(bought bonus >= X) for any X, IF the natural bonus paid like the bought one. python -X utf8 mp_tail.py"""
import json,os,sys
import numpy as np
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H)
import mp_tables as M
from mp_tables import atlas,WIN,modes,lut
O={}
E=[1e-9,.25,.5,1,2,5,10,25,50,100,250,500,1000,2500,1e12];N=['0-¼','¼-½','½-1','1-2','2-5','5-10','10-25','25-50','50-100','100-250','250-500','500-1K','1K-2.5K','2.5K+']
def show(k,x,p):
    r=(x*p).sum();b=[(float(p[(x>=a*.99999)&(x<c*.99999)].sum()),float((x*p)[(x>=a*.99999)&(x<c*.99999)].sum()/r)) for a,c in zip(E,E[1:])]
    o=np.argsort(-x);cs=np.cumsum(p[o]);q={n:float(x[o][min(np.searchsorted(cs,1/n),len(x)-1)]) for n in(100,1000,10000,100000,1000000)}
    O[k]=dict(bands={n:[a,c] for n,(a,c) in zip(N,b)},reach=q)
    print(f'\n{k}\n  chance  '+' '.join(f'{n}:{"-" if a==0 else f"1/{1/a:,.0f}"}' for n,(a,_) in zip(N,b))+'\n  money % '+' '.join(f'{n}:{100*c:.1f}' for n,(_,c) in zip(N,b))+'\n  reached once in '+' '.join(f'{n:,}: {v:,.0f}x' for n,v in q.items()))
for g in WIN:
    if g not in atlas.tables():continue
    L={n:(c,x,p) for n,c,x,p,m in modes(g)};bn=next(n for n in L if n.lower()=='base');_,xb,pb=L[bn];show(g+'|'+bn,xb,pb);R={}
    for n,(c,x,p) in L.items():
        if c<30 or n.endswith(('LOW','HIGH','EXTREME')):continue
        t=np.geomspace(max(1,.02*c),xb.max()*.999/1,300);top=x.max()*c;fb=np.array([pb[xb>=v*.99999].sum() for v in t]);ff=np.array([p[x*c>=v*.99999].sum() for v in t]);ok=(ff>1e-3)&(t<top*.99)
        if ok.sum()<5:continue
        q=(fb[ok]/ff[ok]);i=int(q.argmin());R[n]=dict(price=c,at_most_one_in=float(1/q[i]) if q[i]>0 else None,at=float(t[ok][i]),share_at_most=float(q[i]*(x*p).sum()*c/(xb*pb).sum()))
    O[g+'|'+bn]['bonus_bound']=R;print('  if the natural one paid like the bought one, it could come at most: '+'; '.join(f"{n} {r['price']}x: 1 in {r['at_most_one_in'] or 0:,.0f} (limit found at {r['at']:,.0f}x, at most {100*r['share_at_most']:.0f}% of the money)" for n,r in R.items()))
json.dump(O,open(M.C+'/tail.json','w'),indent=0)
