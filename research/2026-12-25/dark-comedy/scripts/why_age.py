"""Age-fair studio baseline: same studio, released within 60 days either side, none released after 24 Nov, only games >=30 days old."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from why_base import *
CUT=dt.date(2026,11,24)
print()
out=[]
for k in W+S:
    q,s=k.split('/');L=B[q];me=next(x for x in L if x['slug']==s)
    o=sorted([x['p30'] for x in L if x is not me and abs((x['date']-me['date']).days)<=60 and x['p30'] and x['date']<CUT])
    om=st.median(o) if o else None
    a=G(k);m=[(x['date'][:7],x['players']) for x in a['series'] if x['players']>1]
    pk=max(p for _,p in m);i=[p for _,p in m].index(pk)
    nxt=m[i+1][1]/pk if i+1<len(m) else None;nn=m[i+2][1]/pk if i+2<len(m) else None
    g=json.load(open(fn(f'games/{k}?range=30d'),encoding='utf8'));sr=[x['players'] for x in g['series'] if x['players']]
    print(f"{k:44} rel {me['date']} peak {pk:6} month+1 {nxt if nxt is None else round(nxt,2)} month+2 {nn if nn is None else round(nn,2)} | 30d {me['p30']} studio n={len(o)} med {om} x{(me['p30']/om) if om else 0:.1f} | days/pl {sum(sr)/g['totals']['players']:.2f}")
# competition in release week
D=json.load(open(os.path.join(H,'../../category-dec25/cache/directory_live.json'),encoding='utf8'))['games']
import collections
wk=lambda d:(dt.date.fromisoformat(d)-dt.timedelta(days=(dt.date.fromisoformat(d).weekday()-4)%7)).isoformat()
C=collections.Counter(wk(x['released']) for x in D if x.get('released'));T=collections.defaultdict(list)
for x in D:
    if x.get('released') and x.get('rank') and x['rank']<=150:T[wk(x['released'])].append(f"{x['rank']}:{x['game']['name']}")
print()
for k in W+S:
    q,s=k.split('/');me=next(x for x in B[q] if x['slug']==s);w=wk(me['date'].isoformat());print(k,me['date'],'week from Fri',w,'releases',C[w],'| now top150:',', '.join(sorted(T[w],key=lambda z:int(z.split(':')[0]))))
