"""Does the growing-board type keep players better? python keep.py
Staying = sum of daily players in 30 days / unique players. Adjusted two ways: age only (middle of the ~160 games nearest in age) and age + size (middle of the 60 nearest in age and in log players)."""
import json,math,random,statistics as st,datetime as dt,collections,sys
import numpy as np,pop,tags
P=pop.load();T=dt.date(2026,12,24);CR={'donut-gaming','valkyrie'};MIN=int(sys.argv[1]) if len(sys.argv)>1 else 300
G=[]
for k,v in P.items():
    if v['p']<MIN or not v['rel']:continue
    age=(T-dt.date.fromisoformat(v['rel'])).days
    if age<8:continue
    t=v['trend'];n=min(30,age);G.append(dict(k=k,s=v['studio'],p=v['p'],age=age,dpp=sum(t)/v['p'],bpp=v['bets']/v['p'],late=(sum(t[-8:-1])/7)/(sum(t[:7])/7) if age>45 and sum(t[:7]) else None,sub=tags.R.get(k,{}).get('sub'),scope=tags.R.get(k,{}).get('scope'),src=tags.R.get(k,{}).get('src'),desc=len(v['desc'])>40 or k in tags.R))
la=np.array([math.log(g['age']) for g in G]);lp=np.array([math.log(g['p']) for g in G]);d=np.array([g['dpp'] for g in G]);b=np.array([g['bpp'] for g in G])
for i,g in enumerate(G):
    q=np.abs(la-la[i]);j=np.argsort(q)[:161];j=j[j!=i];g['adj']=g['dpp']/np.median(d[j]);g['badj']=g['bpp']/np.median(b[j])
    q=(la-la[i])**2/.12+(lp-lp[i])**2/.35;j=np.argsort(q)[:61];j=j[j!=i];g['adj2']=g['dpp']/np.median(d[j])
main=[g for g in G if g['sub'] in tags.MAIN]
M={g['k'] for g in main}
def med(L,f='adj'):return st.median(g[f] for g in L) if L else float('nan')
def perstudio(L,f):
    D=collections.defaultdict(list)
    for g in L:D[g['s']].append(g[f])
    return st.median(st.median(v) for v in D.values()) if D else float('nan'),len(D)
def perm(L,pool,f,n=20000,seed=1):
    """share of random same-size groups with a middle at least this high"""
    r=np.random.default_rng(seed);x=np.array([g[f] for g in pool]);m=med(L,f);k=len(L)
    return float(np.mean([np.median(r.choice(x,k,replace=False))>=m for _ in range(n//10)]))
def show(name,L,pool):
    if len(L)<3:print(f'{name:44} n={len(L)}');return
    a,ns=perstudio(L,'adj');c,_=perstudio(L,'adj2')
    print(f"{name:44} n={len(L):4} studios={ns:3} | age-adj {med(L):.2f} (p {perm(L,pool,'adj'):.3f}) per studio {a:.2f} | age+size {med(L,'adj2'):.2f} (p {perm(L,pool,'adj2'):.3f}) per studio {c:.2f} | bets adj {med(L,'badj'):.2f} | players {st.median(g['p'] for g in L):,.0f}")
if __name__=='__main__':
    print(len(G),'games with',MIN,'+ players and 8+ days old;',sum(g['desc'] for g in G),'with rules or description')
    other=[g for g in G if g['desc'] and g['k'] not in M];allo=[g for g in G if g['k'] not in M]
    show('ALL other games',allo,G);show('described, not growing board',other,G)
    show('growing board, all',main,G);nc=[g for g in main if g['s'] not in CR];pn=[g for g in G if g['s'] not in CR]
    show('growing board, no Donut/Valkyrie',nc,pn)
    show(' + age 31+ days',[g for g in nc if g['age']>30],[g for g in pn if g['age']>30])
    show(' + age 8-30 days',[g for g in nc if g['age']<=30],[g for g in pn if g['age']<=30])
    show('without the big five* too',[g for g in nc if g['s'] not in('paperclip','titan','twist')],[g for g in pn if g['s'] not in('paperclip','titan','twist')])
    for s in tags.MAIN+('creature',):show('  '+s,[g for g in G if g['sub']==s],G)
    for s in('double','area'):show('  '+s+' no Donut/Valkyrie',[g for g in nc if g['sub']==s],pn)
    print('\nAgainst siblings (same studio, same data): ratio of the game to the middle sibling')
    W=[]
    for g in sorted(main,key=lambda g:-g['p']):
        sib=[x for x in G if x['s']==g['s'] and x['k'] not in M]
        if len(sib)<2:continue
        r=g['adj']/med(sib);r2=g['adj2']/med(sib,'adj2');W.append((g['s'],r,r2,g));print(f"  {g['k']:42} {g['p']:7} age {g['age']:3} dpp {g['dpp']:.2f} adj {g['adj']:.2f} adj2 {g['adj2']:.2f} | siblings {len(sib):3} middle {med(sib):.2f} | ratio {r:.2f} / {r2:.2f}  [{g['sub']}]")
    def sg(L,i):
        D=collections.defaultdict(list)
        for w in L:D[w[0]].append(w[i])
        v=[st.median(x) for x in D.values()];up=sum(x>1 for x in v);n=len(v);p=sum(math.comb(n,k) for k in range(up,n+1))/2**n
        return f'{up} of {n} studios above their siblings, middle ratio {st.median(v):.2f}, sign test one-sided p {p:.2f}'
    print('age-adj:',sg(W,1));print('age+size:',sg(W,2));N=[w for w in W if w[0] not in CR];print('no Donut/Valkyrie age-adj:',sg(N,1));print('no Donut/Valkyrie age+size:',sg(N,2))
