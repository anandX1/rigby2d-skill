"""Fair odds: for each flirty game, draw games of the same month from studios of the same strength band. Prints observed vs expected share reaching 1K, 3K, 10K and top-tenth of the month."""
import sys,os,random,collections,statistics as st
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H)
from classes import K,M
def band(k):
    m=M[k];s=m['s_med']
    return 'none' if not m['s_n'] or s is None else ('lo' if s<40 else 'mid' if s<70 else 'hi')+('+' if m['s_best']>=10000 else '')
B=collections.defaultdict(list)
for k in M:
    if M[k].get('pct') is not None and k not in K or K.get(k)=='X':B[(M[k]['g'],band(k))].append(k)
T=lambda k:k.split('/')[0];DON={'donut-gaming','valkyrie'}
F={'1K+':lambda k:M[k]['p']>=1000,'3K+':lambda k:M[k]['p']>=3000,'10K+':lambda k:M[k]['p']>=10000,'top10%':lambda k:M[k]['pct']>=90,'100+ in 30d':lambda k:(M[k].get('p_30d') or 0)>=100}
def run(nm,ks):
    ks=[k for k in ks if M[k].get('pct') is not None and len(B[(M[k]['g'],band(k))])>=15]
    if len(ks)<5:return
    r=random.Random(7);N=1000;sim=[[r.choice(B[(M[k]['g'],band(k))]) for k in ks] for _ in range(N)]
    s=f"{nm:26} n={len(ks):3} pct {st.mean(M[k]['pct'] for k in ks):.0f} vs {st.mean(st.mean(M[q]['pct'] for q in x) for x in sim[:300]):.0f};"
    for f,g in F.items():
        o=sum(map(g,ks));e=[sum(map(g,x)) for x in sim];s+=f" {f} {o} vs {st.mean(e):.1f} (p={sum(x>=o for x in e)/N:.2f});"
    print(s)
small=lambda k:T(k) not in DON and M[k]['s_best']<10000
for c in 'AVDBC':
    ks=[k for k in K if K[k]==c and T(k) not in DON];run(c+' no creator studios',ks);run(c+' small studios',[k for k in ks if small(k)])
ks=[k for k in K if K[k] in 'AV' and T(k) not in DON];run('A+V no creator',ks);run('A+V small',[k for k in ks if small(k)])
ks=[k for k in K if K[k]!='X' and T(k) not in DON];run('all flirty small',[k for k in ks if small(k)])
ks=[k for k in ks if K[k] in 'BC' and small(k) and T(k) not in('playboy','fullgoongames','after-hours-studios')];run('B+C small, 3 series out',ks)
