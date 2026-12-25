"""Critic 1. The one row that grows with steady players: return 96.7%. Controls, same studio, and without the biggest studios. Untied, released 1 Oct-23 Nov, 30 full days."""
import pickle,math,collections as C,numpy as np
S='C:/Users/hp/AppData/Local/Temp/claude/s/153534786327/scratchpad/data/'
R,T,PUSH=pickle.load(open(S+'odds.pkl','rb'));A,fr=pickle.load(open(S+'steady.pkl','rb'));F=pickle.load(open(S+'feat.pkl','rb'));g,rel=pickle.load(open(S+'all.pkl','rb'));ix={k:i for i,k in enumerate(F['key'])}
def num(x):
    try:x=float(x);return x if x==x else None
    except Exception:return None
Q=[]
for r in R:
    k=r['k']
    if k in A and k in ix and '2026-10-01'<=r['d']<='2026-11-23' and r['s'] not in T and r['s'] not in PUSH:
        i=ix[k];p,m,s=num(F['rtp'][i]),num(F['max_win'][i]),num(F['sd'][i])
        if p and m and s:Q.append(dict(k=k,s=r['s'],m=r['d'][:7],w=1. if r['a']>=1000 else fr[r['d'][:7]],y=A[k][0],p=p*100 if p<2 else p,mw=math.log(m),sd=math.log(max(1,s)),n0=math.log1p(r['n0']),b=math.log1p(r['best']),best=r['best'],a=r['a'],bet=g[k][5]/max(1,g[k][4]),pl=g[k][4]/max(1,g[k][3])))
hi=lambda q:96.65<=q['p']<=96.85
print('games',len(Q),'at 96.7',sum(map(hi,Q)),'studios with it',len({q['s'] for q in Q if hi(q)}))
def ols(q,y,X,within):
    X=np.array(X,float);y=np.array(y,float);w=np.array([z['w'] for z in q]);st=[z['s'] for z in q]
    if within:
        d=C.defaultdict(list);[d[s].append(i) for i,s in enumerate(st)]
        for v in d.values():u=w[v];X[v]=X[v]-(X[v]*u[:,None]).sum(0)/u.sum();y[v]=y[v]-(y[v]*u).sum()/u.sum()
    else:X=np.c_[np.ones(len(q)),X]
    H=np.linalg.pinv((X.T*w)@X);b=H@((X.T*w)@y);e=(y-X@b)*w;G=C.defaultdict(lambda:np.zeros(X.shape[1]))
    for s,z in zip(st,X*e[:,None]):G[s]+=z
    V=H@sum(np.outer(v,v) for v in G.values())@H;i=0 if within else 1;return b[i],1.96*V[i,i]**.5
def go(lab,q):
    base=[[hi(z),z['m']=='2026-11'] for z in q];full=[a+[z['n0'],z['b'],z['mw'],z['sd']] for a,z in zip(base,q)];d=C.defaultdict(set);[d[z['s']].add(hi(z)) for z in q];both=sum(len(v)==2 for v in d.values())
    print(lab,'games',len(q),'at 96.7',sum(map(hi,q)),'studios with both kinds',both)
    for t in(10,50):
        y=[100.*(z['y']>=t) for z in q];o=[]
        for n,X,wi in(('same month',base,0),('+ record, top prize, swing',full,0),('same studio',full,1)):b,c=ols(q,y,X,wi);o.append(f'{n} {b:+.1f} ({b-c:+.1f} to {b+c:+.1f})')
        print(f'   steady {t}+:',' | '.join(o))
    y=[math.log1p(z['y']) for z in q];b,c=ols(q,y,full,1);print('   steady players, same studio: x',round(math.exp(b),2),f'({math.exp(b-c):.2f}-{math.exp(b+c):.2f})')
    y=[100.*(z['a']>=1000) for z in q];b,c=ols(q,y,full,1);print('   1,000+ all-time, same studio',f'{b:+.1f} ({b-c:+.1f} to {b+c:+.1f})')
go('ALL UNTIED',Q);go('NO EARLIER HIT',[z for z in Q if z['best']<10000]);go('1,000+ PLAYER GAMES ONLY (all known, no weighting)',[dict(z,w=1.) for z in Q if z['a']>=1000])
med=lambda v:sorted(v)[len(v)//2] if v else None
for lab,f in(('96.7',hi),('other',lambda z:not hi(z))):q=[z for z in Q if f(z) and z['a']>=1000];print(lab,'| among 1,000+ games: middle average bet $',round(med([z['bet'] for z in q]),2),'bets per player',round(med([z['pl'] for z in q])),'steady',med([z['y'] for z in q]))
s=C.Counter(z['s'] for z in Q if hi(z) and z['y']>=10);print('96.7 games with 10+ steady:',sum(s.values()),'from',len(s),'studios, biggest',s.most_common(5))
