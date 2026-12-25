import json,os,sys,statistics as st,random,collections
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H)
from classes import K,M
T=lambda k:k.split('/')[0]
DON={'donut-gaming','valkyrie'}
def boot(v,f=st.mean,n=600):
    n=n if len(v)<3000 else 60;r=random.Random(1);b=sorted(f([r.choice(v) for _ in v]) for _ in range(n));return b[int(.025*n)],b[int(.975*n)]
def row(name,ks):
    ks=[k for k in ks if M[k].get('pct') is not None]
    if not ks:return
    v=[M[k]['pct'] for k in ks];by=collections.defaultdict(list)
    for k in ks:by[T(k)].append(M[k]['pct'])
    so=[st.mean(x) for x in by.values()]
    ad=[M[k]['pct']-M[k]['s_med'] for k in ks if M[k]['s_med'] is not None and M[k]['s_n']>=3]
    p=[M[k]['p'] for k in ks];lo,hi=boot(v);slo,shi=boot(so)
    print(f"{name:34} n={len(ks):3} studios={len(by):3} pct={st.mean(v):.0f} ({lo:.0f}-{hi:.0f}) once={st.mean(so):.0f} ({slo:.0f}-{shi:.0f}) vsOwnStudio={st.mean(ad) if ad else 0:+.0f} (n={len(ad)}) medPlayers={st.median(p):.0f} 1K+={sum(x>=1000 for x in p)} 10K+={sum(x>=10000 for x in p)} 100+last30={sum((M[k].get('p_30d') or 0)>=100 for k in ks)}")
small=lambda k:T(k) not in DON and M[k]['s_best']<10000
al=[k for k in M if M[k].get('pct') is not None]
row('ALL games',al);row('ALL small-studio',[k for k in al if small(k)])
for c,n in(('A','A love/dating comedy'),('V','V vanity'),('D','D romance'),('B','B sexy character'),('C','C crude title')):
    ks=[k for k in K if K[k]==c];row(n,ks);row('  small studio only',[k for k in ks if small(k)])
row('A+V',[k for k in K if K[k] in 'AV']);row('A+V small',[k for k in K if K[k] in 'AV' and small(k)])
row('A+V+D+B+C',[k for k in K if K[k]!='X']);row('A+V+D+B+C small',[k for k in K if K[k]!='X' and small(k)])
row('B+C small w/o playboy,fullgoon',[k for k in K if K[k] in 'BC' and small(k) and T(k) not in('playboy','fullgoongames')])
print()
for k in sorted([k for k in K if K[k] in 'AVD'],key=lambda k:-(M[k]['pct'] or 0)):
    m=M[k];print(f"{K[k]} {m['pct']:5} {m['p']:6} {m.get('p_30d') or 0:6} {m['released']} {m['name'][:28]:28} {k:48} own {m['s_n']}/{m['s_med']} best {m['s_best']}")
