"""Step 26. Later games of the same release week score 39 on average, not 50. Do the main results hold when only first games of the week are used?"""
import re,json
import numpy as np
from names import norm
from traits_def import T
from robust import Q
from flags import *
from case200 import fisher
S=[x for x in Q.values() if x['s'] not in ALL and x['srank']>50];n2={x['k']:norm(x['n']) for x in S}
GR=dict(horror_words='death_words undead hell_demon witch_curse puppet_clown halloween',spicy='spicy',weed='weed',versus='versus',big_number='big_number',myth='greek norse egypt',candy='candy',animals='cat dog chicken_duck rat_raccoon monkey pig_cow frog_snail',job_kitchen='modern_job food_dark',violence='violence_verb',not_reels='plinko keno mines_dice crash cards',sci_sport='space cyber lab_mutant football other_sport',xmas='xmas')
for f,nm in((lambda x:True,'all'),(lambda x:bool(x['firstwk']),'first game of the week only')):
    P=[x for x in S if f(x)];H=sum(x['reach']>=90 for x in P);print(f"\n{nm}: {len(P)} games, hit {100*H/len(P):.1f}%, mean {np.mean([x['reach'] for x in P]):.1f}")
    for g,ts in GR.items():
        rx=re.compile('|'.join(T[t] for t in ts.split()));q=[x for x in P if rx.search(n2[x['k']])];h=sum(x['reach']>=90 for x in q);a=[x for x in q if x['r']<'2026-10'];b=[x for x in q if x['r']>='2026-10'];hh=lambda l:100*np.mean([x['reach']>=90 for x in l])
        print(f"  {g:13} n{len(q):4} first-of-week share {100*np.mean([bool(x['firstwk']) for x in q]):3.0f}% hit {100*h/len(q):4.1f}% mean {np.mean([x['reach'] for x in q]):.0f} p {fisher(h,len(q)-h,H-h,len(P)-len(q)-H+h):.4f} | before Oct {hh(a):.1f}% n{len(a)} since {hh(b):.1f}% n{len(b)}")
A=json.load(open('../cache/actgames.json',encoding='utf8'));fair=set(json.load(open('../cache/fair.json')));F=lambda x:bool(Q[x['k']]['firstwk'])
W={'NW','WM','RW'};B=[x for x in A if x['hit'] or x['k'] in fair];print('\ndescribed: hits',sum(x['hit'] for x in B),'random',sum(not x['hit'] for x in B),'| first of week: hits',sum(x['hit'] and F(x) for x in B),'random',sum((not x['hit']) and F(x) for x in B))
for nm,t in(('horror',lambda x:'H' in x['th']),('flirty',lambda x:'A' in x['th']),('wild with number',lambda x:bool({'WM','RW'}&set(x['act']))),('numbered wild only',lambda x:'WM' in x['act']),('any comedy + numbered wild',lambda x:x['tone'] in 'dsf' and bool({'WM','RW'}&set(x['act']))),('any comedy, none',lambda x:x['tone'] in 'dsf' and not({'WM','RW'}&set(x['act']))),('not reels',lambda x:'BU' in x['act'])):
    r=[]
    for flt in(lambda x:True,F):
        L=[x for x in B if flt(x)];a=sum(x['hit'] and t(x) for x in L);b=sum((not x['hit']) and t(x) for x in L);c=sum(bool(x['hit']) for x in L)-a;d=len(L)-a-b-c;r.append(f"{a} v {b} crude odds x{(a+.5)*(d+.5)/((b+.5)*(c+.5)):.1f} p {fisher(a,c,b,d):.4f}")
    print(f"  {nm:27} all {r[0]} | first of week {r[1]}")
