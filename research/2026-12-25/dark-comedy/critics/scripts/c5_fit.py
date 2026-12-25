"""Critic 1. Rebuild the 'normal players' fit from raw pages with my own code, then ask how rare 4x really is."""
import pickle,csv,json,collections,math,statistics as st,numpy as np
S='C:/Users/hp/AppData/Local/Temp/claude/s/153534786327/scratchpad/data/'
g,rel=pickle.load(open(S+'all.pkl','rb'));R,T,PUSH=pickle.load(open(S+'odds.pkl','rb'))
MON=[f'2025-{m:02d}' for m in range(5,13)]+[f'2026-{m:02d}' for m in range(1,13)];ix={m:i for i,m in enumerate(MON)}
# studio players in the month before: they used the studio's own unique-player series; I use the sum over its games (raw data on hand), so numbers may differ slightly
sp=collections.defaultdict(lambda:np.zeros(20))
for k,v in g.items():sp[v[1]]+=np.array(v[6],float)
rows=[]
for r in R:
    if not '2025-11'<=r['d'][:7]<='2026-11':continue
    i=ix[r['d'][:7]];rows.append((r['k'],r['s'],r['d'],max(g[r['k']][6][i:i+2]),sp[r['s']][i-1],r['n0']))
n=len(rows);ms=sorted({x[2][:7] for x in rows});L=lambda x:math.log10(1+x)
X=np.array([[1.*(x[2][:7]==m) for m in ms]+[L(x[4]),L(x[4])**2,1.*(x[4]==0),int(x[2][8:])/30] for x in rows]);Y=np.array([L(x[3]) for x in rows])
b=np.linalg.lstsq(X,Y,rcond=None)[0];e=Y-X@b
print('rows',n,'R2',round(1-e.var()/Y.var(),3),'sd log10',round(e.std(),3),'= typical miss x',round(10**e.std(),2),'median abs miss x',round(10**np.median(abs(e)),2))
m=np.array([ms.index(x[2][:7]) for x in rows]);
only=X[:,:len(ms)];b1=np.linalg.lstsq(np.c_[only,X[:,-1]],Y,rcond=None)[0];e1=Y-np.c_[only,X[:,-1]]@b1;print('month and day alone explain',round(1-e1.var()/Y.var(),3))
ra=10**e
for t in(4,7.4,10,20,40,60):print(f'x>={t}: {int((ra>=t).sum())} games = {100*(ra>=t).mean():.2f}% ; a bell curve of this width would give {n*0.5*math.erfc(math.log10(t)/e.std()/math.sqrt(2)):.1f}')
f=np.array([x[5]==0 for x in rows]);un=np.array([x[1] not in T and x[1] not in PUSH for x in rows]);z=np.array([x[4]==0 for x in rows])
for tag,q in(('first games',f),('studio had 0 players month before',z),('untied not pushed',un),('untied first games',un&f),('tied',np.array([x[1] in T for x in rows])),('shared push',np.array([x[1] in PUSH and x[1] not in T for x in rows]))):
    print(tag,int(q.sum()),'median x',round(float(np.median(ra[q])),2),'x>=4',int((ra[q]>=4).sum()),f'{100*(ra[q]>=4).mean():.1f}%','x>=10',int((ra[q]>=10).sum()),'x>=20',int((ra[q]>=20).sum()),'sd',round(float(e[q].std()),2))
pp=np.array([x[4] for x in rows]);bins=[0,1,100,1000,10000,50000,1e9]
for a,c in zip(bins,bins[1:]):
    q=(pp>=a)&(pp<c);print(f'studio players month before {a:.0f}-{c:.0f}: n {int(q.sum())} median x {np.median(ra[q]):.2f} sd {e[q].std():.2f} x>=4 {100*(ra[q]>=4).mean():.1f}% x<=0.25 {100*(ra[q]<=.25).mean():.1f}%')
W='lk7/plinko-100000 coreffect-interactive/angry-balls degen-lab/plinko-xtreme lk7/blackjack-100 black-coffee-studios/grease-monkey black-coffee-studios/the-deep knockout-labs/sugar-factory-2 iron-panda/scratch-mania terminal-games/motherclucker terminal-games/five-horsemen daedalus/dead-canyon terminal-games/immortal monolith/liliths-curse glass-cannon/skull-gates vandal/hard-hat-havoc freaky-lab/titan-storm'.split()
D={x[0]:(x,round(float(a),1)) for x,a in zip(rows,ra)}
for k in W:
    if k in D:print(k,D[k][0][2],'peak 2mo',D[k][0][3],'studio month before',int(D[k][0][4]),'earlier games',D[k][0][5],'x',D[k][1])
    else:print(k,'NOT FOUND',[j for j in g if j.split('/')[1]==k.split('/')[1]][:3],[j for j in g if k.split('/')[1].split('-')[0] in j and k.split('/')[0].split('-')[0] in j][:4])
pickle.dump([(x[0],x[1],x[2],x[3],x[4],x[5],float(a)) for x,a in zip(rows,ra)],open(S+'fit.pkl','wb'))
t=list(csv.DictReader(open(S+'games-tagged.csv',encoding='utf-8-sig')));ran=[x for x in t if x['in_random'] in('1','True')]
for lab,fn in(('best month',lambda x:float(x['peak'] or 0)),('all-time',lambda x:g[x['key']][3] if x['key'] in g else 0)):
    a=[x for x in ran if x['key'].split('/')[0] in T];c=[x for x in ran if x['key'].split('/')[0] not in T];h=lambda q:sum(fn(x)>=10000 for x in q)
    print('sample 600,',lab,'>=10k: tied',h(a),'/',len(a),'untied',h(c),'/',len(c))
pk={r['k']:max(g[r['k']][6]) for r in R}
a=[k for k in g if g[k][1] in T];c=[k for k in g if g[k][1] not in T];print('ALL games best month >=10k: tied',sum(pk[k]>=1e4 for k in a),len(a),'untied',sum(pk[k]>=1e4 for k in c),len(c),'| all-time: tied',sum(g[k][3]>=1e4 for k in a),'untied',sum(g[k][3]>=1e4 for k in c))
c2=[k for k in c if g[k][1] not in PUSH];print('untied and not shared push: best month',sum(pk[k]>=1e4 for k in c2),len(c2),'all-time',sum(g[k][3]>=1e4 for k in c2))
