"""Step 17b. Could the wild-with-a-number result come from longer texts or from the two text lengths shown while tagging?"""
import json,numpy as np
from acttable import P,wild,G
from actstudy import L
from acts import D
B=set(L)
for x in P:x['len']=len(D.get(x['k'],''));x['short']=x['k'] in B
def od(l,t):
    a=sum(1 for x in l if x['hit'] and t(x));b=sum(1 for x in l if not x['hit'] and t(x));c=sum(1 for x in l if x['hit'])-a;d=sum(1 for x in l if not x['hit'])-b
    return f"hits {a}/{a+c} rest {b}/{b+d} odds x{(a+.5)*(d+.5)/((b+.5)*(c+.5)):.1f}"
print('median text length hits',np.median([x['len'] for x in P if x['hit']]),'rest',np.median([x['len'] for x in P if not x['hit']]))
q=np.quantile([x['len'] for x in P],[.33,.67])
for nm,f in(('long text shown',lambda x:not x['short']),('short text shown',lambda x:x['short']),('shortest third of texts',lambda x:x['len']<=q[0]),('middle third',lambda x:q[0]<x['len']<=q[1]),('longest third',lambda x:x['len']>q[1]),('released Oct-Nov',lambda x:'2026-10'<=x['r'][:7]<='2026-11'),('released December',lambda x:x['r'][:7]=='2026-12'),('studio with 0-2 earlier games',lambda x:x['np']<=2),('studio with 3+',lambda x:x['np']>2)):
    try:l=[x for x in P if f(x)]
    except KeyError:
        from robust import Q
        for x in P:x['np']=Q[x['k']]['nprior']
        l=[x for x in P if f(x)]
    print(nm.ljust(30),'| wild',od(l,wild),'| horror',od(l,G['horror or gothic, any tone']),'| flirty',od(l,G['flirty']),'| comedy',od(l,G['tone: any comedy']),'| not reels',od(l,G['act: not reels']))
