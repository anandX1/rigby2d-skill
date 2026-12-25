"""Step 21. Crowding (item 4): per type, share of new releases against share of players, per month hit share, waves among untied followers, and how much the studio matters against the theme."""
import json,re,collections as C
import numpy as np
from names import norm
from traits_def import T
from robust import Q,R as HT,NM
from flags import *
rng=np.random.default_rng(6)
S=[x for x in Q.values() if x['srank']>50 and x['s'] not in ALL]
# 1. demand against supply, hand tags, releases since 1 Oct 2026, 30-day players capped at the 99th percentile
l=[x for x in HT if x['s'] not in ALL and x['srank']>50 and not(x['spec'] or x['odd']) and x['r']>='2026-10-01']
cap=np.quantile([x.get('p30') or 0 for x in l],.99)
for x in l:x['d']=min(x.get('p30') or 0,cap)
W=sum(x['w'] for x in l);DD=sum(x['w']*x['d'] for x in l);st=sorted({x['s'] for x in l});si={s:i for i,s in enumerate(st)}
CN=np.stack([np.bincount(rng.integers(0,len(st),len(st)),minlength=len(st)) for _ in range(500)])[:,[si[x['s']] for x in l]].astype(float)
w=np.array([x['w'] for x in l]);d=np.array([x['d'] for x in l])
print('DEMAND PER RELEASE, small untied, released since 1 Oct 2026 (hand name tags). 1.0 = same share of players as of releases')
o=[]
for k in NM:
    t=np.array([k in x['tg'] for x in l],float);f=lambda c:((c*w*d*t).sum()/(c*w*d).sum())/((c*w*t).sum()/(c*w).sum())
    b=[f(c) for c in CN];o.append((f(np.ones(len(l))),NM[k],int(t.sum()),100*(w*t).sum()/W,100*(w*d*t).sum()/DD,np.percentile(b,2.5),np.percentile(b,97.5)))
for r in sorted(o,reverse=True):print(f"  {r[1]:17} n{r[2]:4} releases {r[3]:4.1f}% players {r[4]:4.1f}% ratio {r[0]:.2f} [{r[5]:.2f}-{r[6]:.2f}]")
# 2. months
MM=['2026-07','2026-08','2026-09','2026-10','2026-11','2026-12'];tot=C.Counter(x['r'][:7] for x in S);nm={x['k']:norm(x['n']) for x in Q.values()}
print('\nPER MONTH, exact name words, small untied: releases (hits) Jul Aug Sep Oct Nov Dec | share of releases Q3 -> Q4 | hit share Q3 -> Q4')
GR=dict(horror_death_hell='death_words undead hell_demon witch_curse puppet_clown halloween',xmas='xmas',spicy='spicy',weed='weed',animals='cat dog chicken_duck rat_raccoon monkey pig_cow frog_snail',job_kitchen='modern_job food_dark',crime='crime',myth='greek norse egypt',western='western',candy='candy',not_reels='plinko keno mines_dice crash cards',versus='versus',sea='fish pirate',space_cyber='space cyber lab_mutant',big_number='big_number',sport='football other_sport',merge='merge',fat='fat')
for g,ts in GR.items():
    rx=re.compile('|'.join(T[t] for t in ts.split()));q=[x for x in S if rx.search(nm[x['k']])];c=C.Counter(x['r'][:7] for x in q);h=C.Counter(x['r'][:7] for x in q if x['reach']>=90)
    a,b=MM[:3],MM[3:];sm=lambda z,m:sum(z[i] for i in m)
    print(f"  {g:18}",' '.join(f"{c[m]:4}({h[m]})" for m in MM),f"| {100*sm(c,a)/sm(tot,a):4.1f}% -> {100*sm(c,b)/sm(tot,b):4.1f}% | {100*sm(h,a)/max(sm(c,a),1):4.0f}% -> {100*sm(h,b)/max(sm(c,b),1):4.0f}%")
print('  all releases      ',' '.join(f"{tot[m]:4}" for m in MM))
# 3. studio against theme
def icc(v,g):
    s=C.defaultdict(list);[s[a].append(b) for a,b in zip(g,v)];s={a:b for a,b in s.items() if len(b)>1};n=sum(map(len,s.values()));k=len(s);m=np.concatenate([np.array(b,float) for b in s.values()]).mean()
    sb=sum(len(b)*(np.mean(b)-m)**2 for b in s.values())/(k-1);sw=sum(((np.array(b)-np.mean(b))**2).sum() for b in s.values())/(n-k);n0=(n-sum(len(b)**2 for b in s.values())/n)/(k-1);return (sb-sw)/(sb+(n0-1)*sw),k,n
print('\nHOW MUCH THE STUDIO MATTERS (share of the differences explained). reach: %.0f%% (%d studios, %d games)'%((lambda r:(100*r[0],r[1],r[2]))(icc([x['reach'] for x in S],[x['s'] for x in S]))),'| staying: %.0f%% (%d studios, %d games)'%((lambda r:(100*r[0],r[1],r[2]))(icc([x['stay_pct'] for x in S if x['stay_pct'] is not None],[x['s'] for x in S if x['stay_pct'] is not None]))))
ks=[t for t in T if T[t]];X=np.array([[bool(re.search(T[t],nm[x['k']])) for t in ks] for x in S],float);y=np.array([x['reach'] for x in S]);A=np.c_[np.ones(len(y)),X];beta=np.linalg.lstsq(A,y,rcond=None)[0];r2=1-((y-A@beta)**2).sum()/((y-y.mean())**2).sum();print('name traits together explain %.1f%% of reach (%d traits, adjusted)'%(100*(1-(1-r2)*(len(y)-1)/(len(y)-len(ks)-1)),len(ks)))
