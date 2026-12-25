"""Bets per player (against same age), with and without tied studios. python bets.py"""
import sys,statistics as st,collections
sys.argv=['x','300'];import keep as K,numpy as np
from tied import CREATOR,TIED,PUSH
G,M=K.G,K.M
def one(L):
    D=collections.defaultdict(list)
    for g in L:D[g['s']].append(g['badj'])
    v=np.array([st.median(x) for x in D.values()]);r=np.random.default_rng(1);b=np.sort([np.median(r.choice(v,len(v))) for _ in range(3000)]);return f"{np.median(v):.2f} [{b[75]:.2f}-{b[2925]:.2f}] ({len(v)} studios)"
for n,X in(('all',set()),('no Donut/Valkyrie',CREATOR),('no tied',TIED),('no tied, no push',TIED|PUSH)):
    a=[g for g in G if g['s'] not in X and g['k'] in M];o=[g for g in G if g['s'] not in X and g['k'] not in M and g['desc']]
    print(f"{n}: growing n={len(a)} middle {K.med(a,'badj'):.2f}, per studio {one(a)} | others n={len(o)} {K.med(o,'badj'):.2f}, per studio {one(o)} | luck {K.perm(a,a+o,'badj'):.2f}",flush=True)
