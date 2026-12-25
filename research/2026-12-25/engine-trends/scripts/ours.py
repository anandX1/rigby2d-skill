"""Step 23. Studios like ours (outside the top 500 by turnover, 0-3 earlier games, untied): what a hit is worth now, and whether the main results hold in that small pool."""
import re,collections as C
import numpy as np
from names import norm
from traits_def import T
from robust import Q
from flags import *
from case200 import fisher
S=[x for x in Q.values() if x['s'] not in ALL and x['srank']>50]
O=[x for x in S if x['srank']>500 and x['nprior']<=3]
for nm,l in(('small untied, since 1 Nov',[x for x in S if '2026-11-01'<=x['r']<='2026-12-09']),('like ours, since 1 Nov',[x for x in O if '2026-11-01'<=x['r']<='2026-12-09'])):
    v=np.array([x['p'] for x in l]);hv=np.array([x['p'] for x in l if x['reach']>=90]);print(f"{nm} (at least 2 weeks old): games {len(l)} median {np.median(v):.0f} top tenth {np.quantile(v,.9):.0f} top hundredth {np.quantile(v,.99):.0f}; 1K+ {100*(v>=1000).mean():.1f}% 10K+ {100*(v>=10000).mean():.2f}% ({(v>=10000).sum()}) | hits {len(hv)} median {np.median(hv):.0f}, middle half {np.quantile(hv,.25):.0f}-{np.quantile(hv,.75):.0f}")
GR=dict(horror_words='death_words undead hell_demon witch_curse puppet_clown halloween',spicy='spicy',weed='weed',versus='versus',big_number='big_number',myth='greek norse egypt',candy='candy',animals='cat dog chicken_duck rat_raccoon monkey pig_cow frog_snail',job_kitchen='modern_job food_dark',violence='violence_verb',not_reels='plinko keno mines_dice crash cards',sci_sport='space cyber lab_mutant football other_sport',xmas='xmas')
print('\npool like ours since Jul 2026',len([x for x in O if x['r']>='2026-07']),'base hit %.1f%%'%(100*np.mean([x['reach']>=90 for x in O if x['r']>='2026-07'])))
L=[x for x in O if x['r']>='2026-07'];H=sum(x['reach']>=90 for x in L);n2={x['k']:norm(x['n']) for x in S}
for g,ts in GR.items():
    rx=re.compile('|'.join(T[t] for t in ts.split()));q=[x for x in L if rx.search(n2[x['k']])];h=sum(x['reach']>=90 for x in q)
    print(f"  {g:14} n{len(q):4} hit {100*h/max(len(q),1):5.1f}% studios {len({x['s'] for x in q if x['reach']>=90}):3} mean score {np.mean([x['reach'] for x in q]):.0f} 1K+ {100*np.mean([x['p']>=1000 for x in q]):.0f}% p {fisher(h,len(q)-h,H-h,len(L)-len(q)-H+h):.4f}")
print('\nBEFORE/AFTER 1 OCT, small untied, hits of games (Fisher)')
GG=dict(GR,plinko_keno='plinko keno',cards_dice='mines_dice cards',football='football',brainrot=None)
for g,ts in GG.items():
    rx=re.compile(r'brainrot|six ?seven|\b67\b|skibidi|rizz|sigma|gyat|ohio' if ts is None else '|'.join(T[t] for t in ts.split()));q=[x for x in S if rx.search(n2[x['k']])]
    a=[x for x in q if x['r']<'2026-07'];b=[x for x in q if '2026-07'<=x['r']<'2026-10'];c=[x for x in q if x['r']>='2026-10'];h=lambda l:sum(x['reach']>=90 for x in l);e=a+b
    print(f"  {g:14} to Jun {h(a)}/{len(a)} | Jul-Sep {h(b)}/{len(b)} | since Oct {h(c)}/{len(c)} | before v after p {fisher(h(e),len(e)-h(e),h(c),len(c)-h(c)):.3f} | 10K+ games: {sum(x['p']>=10000 for x in a)}, {sum(x['p']>=10000 for x in b)}, {sum(x['p']>=10000 for x in c)}")
