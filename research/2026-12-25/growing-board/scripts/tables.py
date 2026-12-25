"""Real payout tables of growing-board games from our atlas: base game and bonuses, in multiples of the price."""
import sys,json;sys.path.insert(0,'F:/stake/studio/library/maths/atlas')
import atlas,tags
T=atlas.tables();o=lambda p:'never' if p<=0 else f'1 in {1/p:,.0f}'
K=[k for k in T if k in tags.R]
print(len(T),'games with tables;',K)
print('game | mode | price | back | nothing | under 5% | under 25% | beats price | 10x+ | 100x+ | 1000x+ | middle win | max x price | max 1 in | family')
import numpy as np
def med(x,p):
    i=np.argsort(x);c=np.cumsum(p[i]);return x[i][np.searchsorted(c,.5)]
rows=[]
for k in K:
    for m in T[k]:
        x,p,_=atlas.dist(m);f=atlas.feats(x,p);q=p[x<.25].sum();P=lambda t:float(p[x>=t*.99999].sum());c=m['cost_x']
        rows.append((k,c));print(f"{k.split('/')[1]:16}|{m['mode'][:22]:22}|{c:6g}|{f['rtp']*100:.1f}|{f['zero']*100:5.1f}%|{f['dust']*100:5.1f}%|{q*100:5.1f}%|{f['profit']*100:5.1f}%|{o(P(10)):>12}|{o(P(100)):>12}|{o(P(1000)):>14}|{med(x,p):.2f}|{f['max']:,.0f}|{f['one_in']:,.0f}|{atlas.family(f,c,m.get('distinct_payouts') or 0)}")
