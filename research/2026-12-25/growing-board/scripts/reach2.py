"""Reach for studios without a tie: growing board against other games that have an official description. python reach2.py"""
import statistics as st,random,collections,tags,pop,math
from tied import TIED,PUSH
P=pop.load();F={}
for k,v in P.items():
    if v['rel'] and (v['studio'] not in F or v['rel']<F[v['studio']][0]):F[v['studio']]=(v['rel'],k)
first={x[1] for x in F.values()}
def test(name,lo,hi,X,only=None):
    A=[];B=[];w=[]
    for k,v in P.items():
        if len(v['desc'] or '')<41 or not v['rel'] or not lo<=v['rel']<=hi or v['studio'] in X or (only and k not in only):continue
        s=tags.R.get(k,{}).get('sub')
        if s in tags.MAIN:A.append(v['p']);w.append((v['p'],k,s))
        elif s is None:B.append(v['p'])
    if len(A)<5:print(name,'too few',len(A));return
    r=random.Random(1);C=A+B;m=st.median(A);p=sum(st.median(r.sample(C,len(A)))>=m for _ in range(4000))/4000
    o=lambda L,t:f'{sum(x>=t for x in L)} of {len(L)} ({sum(x>=t for x in L)/len(L):.1%})'
    print(f'{name} {lo}..{hi}: growing n={len(A)} middle {m:.0f}, 1K+ {o(A,1000)}, 5K+ {o(A,5000)} | others n={len(B)} middle {st.median(B):.0f}, 1K+ {o(B,1000)}, 5K+ {o(B,5000)} | luck {p:.2f} | best {sorted(w,reverse=True)[:4]}')
for n,X in(('no tied',TIED),('no tied, no push',TIED|PUSH)):
    for lo,hi in(('2025-05-01','2026-12-16'),('2026-10-01','2026-12-09'),('2026-10-01','2026-11-14')):test(n,lo,hi,X)
    test(n+', first game of the studio','2025-05-01','2026-12-16',X,first)
print('sub-types, no tied, Oct-Dec:')
D=collections.defaultdict(list)
for k,t in tags.R.items():
    v=P.get(k)
    if v and v['studio'] not in TIED and '2026-10-01'<=v['rel']<='2026-12-16':D[t['sub']].append((v['p'],k.split('/')[1]))
for s,L in sorted(D.items(),key=lambda z:-len(z[1])):print(f"  {s:9} n={len(L):2} middle {st.median(x[0] for x in L):6.0f} 1K+ {sum(x[0]>=1000 for x in L)} best {sorted(L,reverse=True)[:3]}")
