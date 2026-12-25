"""The staying test again, step by step without tied studios. python untied.py
Every studio has one vote in the range (studios are drawn again, not games)."""
import sys,collections,statistics as st
sys.argv=['x','300'];import keep as K,numpy as np,tags
from tied import CREATOR,TIED,PUSH
G=K.G;M=K.M
def ci(L,f,seed=3):
    D=collections.defaultdict(list)
    for g in L:D[g['s']].append(g[f])
    v=np.array([st.median(x) for x in D.values()]);r=np.random.default_rng(seed)
    b=np.sort([np.median(r.choice(v,len(v))) for _ in range(4000)]);return st.median(v),b[100],b[3900],len(v)
def row(name,L,O):
    if len(L)<3:print(f'{name:58} n={len(L)} {[g["k"] for g in L]}');return
    a,lo,hi,ns=ci(L,'adj');b,l2,h2,_=ci(L,'adj2');oa,*_=ci(O,'adj');ob,*_=ci(O,'adj2')
    p=K.perm(L,O+L,'adj');q=K.perm(L,O+L,'adj2')
    print(f"{name:58} n={len(L):3} studios={ns:3} | age: middle game {K.med(L):.2f} (others {K.med(O):.2f}, luck {p:.2f}), per studio {a:.2f} [{lo:.2f}-{hi:.2f}] others {oa:.2f} | age+size: {K.med(L,'adj2'):.2f} (others {K.med(O,'adj2'):.2f}, luck {q:.2f}), per studio {b:.2f} [{l2:.2f}-{h2:.2f}] others {ob:.2f} | middle players {st.median(g['p'] for g in L):,.0f} vs {st.median(g['p'] for g in O):,.0f}")
sets=(('all studios',set()),('no creator studios (Donut, Valkyrie)',CREATOR),('no tied studios (audit list)',TIED),('no tied, no studio with a Stake or shared push',TIED|PUSH))
for n,X in sets:
    g=[x for x in G if x['s'] not in X and x['k'] in M];o=[x for x in G if x['s'] not in X and x['k'] not in M and x['desc']]
    print('\n##',n);row('growing board vs other described games',g,o)
    row('  31+ days old',[x for x in g if x['age']>30],[x for x in o if x['age']>30]);row('  8-30 days old',[x for x in g if x['age']<=30],[x for x in o if x['age']<=30])
    row('  1,000+ players',[x for x in g if x['p']>=1000],[x for x in o if x['p']>=1000])
    for s in tags.MAIN:row('  type '+s,[x for x in g if x['sub']==s],o)
print('\nTied studios only');g=[x for x in G if x['s'] in TIED and x['k'] in M];row('growing board, tied studios',g,[x for x in G if x['s'] in TIED and x['k'] not in M])
print('\nWho is in the untied group:')
for x in sorted((x for x in G if x['s'] not in TIED and x['k'] in M),key=lambda x:-x['p']):print(f"  {x['k']:42} {x['p']:6} age {x['age']:3} adj {x['adj']:.2f} adj2 {x['adj2']:.2f} {x['sub']} {'(push)' if x['s'] in PUSH else ''}")
import math
for nm,X in(('no tied',TIED),('no tied, no push',TIED|PUSH)):
    for f in('adj','adj2'):
        D=collections.defaultdict(list)
        for x in G:
            if x['s'] in X or x['k'] not in M:continue
            sib=[y[f] for y in G if y['s']==x['s'] and y['k'] not in M]
            if len(sib)>=2:D[x['s']].append(x[f]/st.median(sib))
        v=[st.median(z) for z in D.values()];up=sum(z>1 for z in v);n=len(v);print(f"siblings, {nm}, {f}: {up} of {n} studios above, middle ratio {st.median(v):.2f}, luck {sum(math.comb(n,k) for k in range(up,n+1))/2**n:.2f}")
