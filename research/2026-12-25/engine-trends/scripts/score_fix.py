# Step 27. Check of score.py with a release-week flag that never looks at players: 1 = alone on the first release day of its week, .5 = shares that day, 0 = the studio released earlier that week.
"""Step 2. Fair score. For every game released since 1 Oct 2025: compare its all-time players with its K closest matches =
games released at about the same time by studios of about the same size on the release day.
Studio size = money bet on the studio's EARLIER games in the 30 days before release (built from monthly totals; same measure Engine uses to order New Releases).
Writes cache/scored_fix.jsonl. numpy only."""
import json,os,math,datetime as D,calendar,collections as C
import numpy as np
H=os.path.dirname(os.path.abspath(__file__));CA=os.path.join(H,'..','cache');K=100
P=[json.loads(l) for l in open(os.path.join(CA,'base.jsonl'),encoding='utf8')]
def mi(y,m):return (y-2025)*12+m-5          # index in the 20-month arrays (0 = May 2025)
for x in P:
    d=D.date.fromisoformat(x['r']);x['d']=d.toordinal();x['mi']=mi(d.year,d.month);x['frac']=(d.day-1)/calendar.monthrange(d.year,d.month)[1]
    x['wk']=(d.toordinal()-D.date(2025,5,2).toordinal())//7   # release week starts on Friday
S=C.defaultdict(list)
for x in P:S[x['s']].append(x)
DEC=24/31
for s,G in S.items():
    G.sort(key=lambda x:(x['d'],x['k']))
    for i,x in enumerate(G):
        pr=[g for g in G if g['d']<x['d']];x['nprior']=len(pr);m=x['mi']
        a=sum(g['mt'][m-1] for g in pr) if m else 0;c=sum(g['mt'][m] for g in pr)/(DEC if m==19 else 1)
        x['size']=a*(1-x['frac'])+c*x['frac']
        # players version, for a check
        pa=sum(g['mp'][m-5] for g in pr if m-5>=0) if m>=5 else 0;x['sizep']=pa
        x['firstwk']=0. if any(g['wk']==x['wk'] and g['d']<x['d'] for g in G) else .5 if any(g is not x and g['d']==x['d'] for g in G) else 1.
# studio rank by monthly turnover in the month before release
R={}
for m in range(20):
    T=sorted(((sum(g['mt'][m] for g in G),s) for s,G in S.items()),reverse=True);R[m]={s:i+1 for i,(t,s) in enumerate(T) if t>0}
for x in P:x['srank']=R[x['mi']-1].get(x['s'],9999) if x['mi'] else 9999
T30=sorted(((sum(g.get('t30',0) for g in G),s) for s,G in S.items()),reverse=True);NOW={s:i+1 for i,(t,s) in enumerate(T30)}
Q=[x for x in P if x['r']>='2025-10-01']
d=np.array([x['d'] for x in Q],float);sz=np.array([math.log10(1+x['size']) for x in Q]);fw=np.array([x['firstwk'] for x in Q],float);np_=np.array([math.log10(1+x['nprior']) for x in Q])
y=np.array([math.log10(1+x['p']) for x in Q])
# scale of the time axis: how many games a week were coming out then (denser months can match more tightly)
den=np.array([np.sum(np.abs(d-v)<=15)/31 for v in d]);tsc=np.clip(60/np.maximum(den,1),1.5,21)
size2=np.where(sz==0,-1.5,sz)   # debuts sit apart from known studios
stay=np.array([sum(x.get('dp') or [0])/x['p30'] if x.get('p30',0)>=100 else np.nan for x in Q])
# late share: players in the 3rd calendar month / players in the first two (only when the 3rd month exists; Dec scaled up)
def late(x):
    i=x['mi']-4   # 16-month player arrays start Sep 2025
    if i+2>15 or i<1:return np.nan
    a=x['mp'][i]+x['mp'][i+1];return x['mp'][i+2]/(DEC if i+2==15 else 1)/a if a>=50 else np.nan
lt=np.array([late(x) for x in Q])
own=np.array([hash(x['s']) for x in Q])
def pct(v,i,ix):
    w=v[ix];w=w[~np.isnan(w)]
    if np.isnan(v[i]) or len(w)<15:return np.nan
    return float((np.sum(w<v[i])+.5*np.sum(w==v[i]))/len(w)*100)
for i,x in enumerate(Q):
    dist=((d-d[i])/tsc[i])**2+((size2-size2[i])/.35)**2+((np_-np_[i])/.5)**2+((fw-fw[i])*2.0)**2
    dist[own==own[i]]=np.inf            # never compare a studio with itself
    ix=np.argpartition(dist,K)[:K]
    yy=y[ix].copy()
    if x['size']>0:                      # small correction when the nearest studios are not quite the same size (matters only for the giants)
        w=ix[size2[ix]>0]
        if len(w)>30 and size2[w].std()>.05:
            q=np.argpartition(dist,min(300,len(dist)-1))[:300];q=q[(size2[q]>0)&np.isfinite(dist[q])];sl=np.clip(np.polyfit(size2[q],y[q],1)[0],0,1);yy=yy+sl*np.clip(size2[i]-size2[ix],-1.5,1.5)
    x['reach']=round(float((np.sum(yy<y[i])+.5*np.sum(yy==y[i]))/len(yy)*100),1);x['norm']=int(10**np.median(yy)-1);x['x']=round((x['p']+1)/(x['norm']+1),2)
    # staying: same release dates, any studio size, similar player count
    dd=((d-d[i])/tsc[i])**2+((y-y[i])/.4)**2;dd[own==own[i]]=np.inf
    for nm,v in(('stay',stay),('late',lt)):
        if np.isnan(v[i]):x[nm]=None;x[nm+'_pct']=None;continue
        e=dd.copy();e[np.isnan(v)]=np.inf;jx=np.argpartition(e,60)[:60];x[nm]=round(float(v[i]),3);z=pct(v,i,jx);x[nm+'_pct']=None if np.isnan(z) else round(z,1)
    x['now']=NOW[x['s']];x['ng']=len(S[x['s']])
with open(os.path.join(CA,'scored_fix.jsonl'),'w',encoding='utf8') as f:
    for x in Q:
        z={k:x[k] for k in 'k n s sn r p b t p30 b30 t30 nprior size sizep firstwk srank now ng reach norm x stay stay_pct late late_pct'.split() if k in x};z['size']=round(z['size']);f.write(json.dumps(z,ensure_ascii=False)+'\n')
r=np.array([x['reach'] for x in Q]);print(len(Q),'scored; share >=90:',np.mean(r>=90).round(3),'mean',r.mean().round(1))
for a,b,n in((-9,.1,'no earlier turnover'),(.1,3,'<1k'),(3,4,'1-10k'),(4,5,'10-100k'),(5,6,'100k-1M'),(6,7,'1-10M'),(7,12,'10M+')):
    m=(sz>=a)&(sz<b);print(f'{n:22}{m.sum():6} mean pct {r[m].mean():.1f} hit {np.mean(r[m]>=90):.3f} median players {np.median(10**y[m]):.0f}')
for q in sorted({x['r'][:7] for x in Q}):
    m=np.array([x['r'][:7]==q for x in Q]);print(q,m.sum(),r[m].mean().round(1),np.mean(r[m]>=90).round(3))
