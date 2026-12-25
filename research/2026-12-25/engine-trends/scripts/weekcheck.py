"""Step 28. The old first-of-week flag put the most played game of a same-day group first, so it looked at the result. How much did that matter?
Clean subset: games that were their studio's only release that week (never depends on players)."""
import json,re,collections as C,datetime as D
import numpy as np
from robust import Q
from names import norm
from traits_def import T
from flags import *
from case200 import fisher
wk=lambda r:(D.date.fromisoformat(r).toordinal()-D.date(2025,5,2).toordinal())//7
G=C.defaultdict(list)
for x in Q.values():G[(x['s'],wk(x['r']))].append(x)
def cls(x):
    g=G[(x['s'],wk(x['r']))]
    if len(g)==1:return 'a only game that week'
    if any(y['r']<x['r'] for y in g):return 'd later day'
    return 'c shares the first day' if any(y is not x and y['r']==x['r'] for y in g) else 'b first day alone, more follow'
S=[x for x in Q.values() if x['s'] not in ALL and x['srank']>50];g=C.defaultdict(list)
for x in S:
    if x['r']>='2026-10-01':g[cls(x)].append(x)
for k,v in sorted(g.items()):
    p=np.array([x['p'] for x in v]);print(f"{k:32} games {len(v):5} median {np.median(p):.0f} 1K+ {100*(p>=1000).mean():.1f}% 10K+ {(p>=10000).sum()} ({100*(p>=10000).mean():.2f}%) old flag first {np.mean([bool(x['firstwk']) for x in v]):.2f} score {np.mean([x['reach'] for x in v]):.0f}")
GR=dict(horror='death_words undead hell_demon witch_curse puppet_clown halloween',spicy='spicy',weed='weed',versus='versus',big_number='big_number',myth='greek norse egypt',not_reels='plinko keno mines_dice crash cards',xmas='xmas')
P=[x for x in S if cls(x)[0]=='a'];H=sum(x['reach']>=90 for x in P);print('\nonly release that week, untied small:',len(P),'games, hit %.1f%%'%(100*H/len(P)))
for n,ts in GR.items():
    rx=re.compile('|'.join(T[t] for t in ts.split()));q=[x for x in P if rx.search(norm(x['n']))];h=sum(x['reach']>=90 for x in q);print(f"  {n:11} {h}/{len(q)} {100*h/len(q):.1f}% p {fisher(h,len(q)-h,H-h,len(P)-len(q)-H+h):.4f}")
A=json.load(open('../cache/actgames.json',encoding='utf8'));fair=set(json.load(open('../cache/fair.json')));B=[x for x in A if (x['hit'] or x['k'] in fair) and cls(Q[x['k']])[0]=='a'];W={'WM','RW'};co=lambda x:x['tone'] in 'dsf'
print('described, only release that week: hits',sum(bool(x['hit']) for x in B),'random',sum(not x['hit'] for x in B))
for n,t in(('horror',lambda x:'H' in x['th']),('flirty',lambda x:'A' in x['th']),('wild with number',lambda x:bool(W&set(x['act']))),('comedy with',lambda x:co(x) and bool(W&set(x['act']))),('comedy without',lambda x:co(x) and not W&set(x['act'])),('not reels',lambda x:'BU' in x['act'])):
    a=sum(bool(x['hit']) and t(x) for x in B);b=sum((not x['hit']) and t(x) for x in B);c=sum(bool(x['hit']) for x in B)-a;d=len(B)-a-b-c;print(f"  {n:17} {a} v {b} crude odds x{(a+.5)*(d+.5)/((b+.5)*(c+.5)):.1f} p {fisher(a,c,b,d):.4f}")
for w in('due','candy rain'):print([(x['sn'],x['n'],x['stay_pct']) for x in Q.values() if x['r']>='2026-11' and w in (x['sn']+' '+x['n']).lower()][:6])
r=json.load(open('../cache/rank12.json',encoding='utf8'));print([(x['type'][:22],x.get('nst')) for x in r])
