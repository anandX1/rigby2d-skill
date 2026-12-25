"""python -X utf8 fetch_api.py ranks|details|daily  -- resumable, 3 at a time with pauses."""
import sys,math
from common import *
P=census();what=sys.argv[1]
def fn(k,r):return os.path.join(C,f"g_{k.replace('/','__')}_{r}.json")
def api(j):
    u,p=j
    if os.path.exists(p):return
    s=raw(I+u)
    if s is None:return
    save(p,{'_404':True} if s=='404' else json.loads(s));time.sleep(.35)
S,B6=fair_sample();O=sample_order(P);E=existing()
if what=='ranks':
    jobs=[(f'rankings?type=games&category={c}&range=all&page={p}',os.path.join(C,f'rank_{c}_p{p:03d}.json')) for c in('turnover','bets') for p in range(1,139)]
else:
    # fair sample topped up to 260 random games per month for Jan-Dec 2026 (all, if fewer), plus every game with 1,000+ players
    want=[]
    for m,l in O.items():
        have=[k for k in l if k in S];rest=[k for k in l if k not in S];want+=have+rest[:max(0,260-len(have))]
    save(os.path.join(C,'model_sample.json'),want)
    big=[k for k,x in P.items() if x['all']['p']>=1000]
    if what=='count':
        print('model sample',len(want),'1000+',len(big),'union',len(set(want+big)));a=set(want+big)
        print('no details',sum(k not in E for k in a),'released since 25 Sep',sum(P[k]['released']>='2026-09-25' for k in a));sys.exit()
    a=list(dict.fromkeys(want+big))
    late=lambda k:P[k]['released']>='2026-09-25'
    jobs=[(f'games/{k}?range=90d',fn(k,'90d')) for k in a if late(k)] if what=='daily' else [(f'games/{k}?range=all',fn(k,'all')) for k in a if k not in E and not late(k)]
todo=[j for j in jobs if not os.path.exists(j[1])];run(todo,api,int(sys.argv[2]) if len(sys.argv)>2 else 85)
print(what,'left',sum(not os.path.exists(j[1]) for j in jobs),'of',len(jobs))
