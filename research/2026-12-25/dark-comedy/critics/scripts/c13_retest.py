"""Critic 1. Retest of 9-failure-rates.csv: my own group, plain counts, then studio record held equal, then inside the same studio."""
import pickle,collections,numpy as np,datetime as dt,math,csv,sys
S='C:/Users/hp/AppData/Local/Temp/claude/s/153534786327/scratchpad/data/'
g,rel=pickle.load(open(S+'all.pkl','rb'));R,T,PUSH=pickle.load(open(S+'odds.pkl','rb'));F=pickle.load(open(S+'feat.pkl','rb'));ix={k:i for i,k in enumerate(F['key'])}
MON=[f'2025-{m:02d}' for m in range(5,13)]+[f'2026-{m:02d}' for m in range(1,13)]
by=collections.defaultdict(list)
for r in R:by[r['s']].append(r)
U=[]
for s,l in by.items():
    if s in T:continue
    l.sort(key=lambda r:(r['d'],r['k']))
    for n,r in enumerate(l):
        if not '2025-10'<=r['d'][:7]<='2026-11':continue
        j=MON.index(r['d'][:7]);e=l[:n]
        if any(max(g[x['k']][6][:j+1])>=10000 for x in e):continue
        b=max(g[r['k']][6]);
        if b<=0:continue
        be=max([max(g[x['k']][6][:j+1]) for x in e] or [-1])
        U.append((r['k'],s,r['d'],b,n,be))
n=len(U);print('my group: games',n,'studios',len({u[1] for u in U}),'| 1k+',sum(u[3]>=1e3 for u in U),f"{100*sum(u[3]>=1e3 for u in U)/n:.1f}%",'5k+',sum(u[3]>=5e3 for u in U),'10k+',sum(u[3]>=1e4 for u in U),'(theirs: 8,393 games)')
st=np.unique([u[1] for u in U],return_inverse=True)[1];o=dt.date(2025,1,1)
wk=np.array([((dt.date.fromisoformat(u[2])-o).days//7 if u[2]>='2026-09-01' else -MON.index(u[2][:7])-1) for u in U]);wk=np.unique(wk,return_inverse=True)[1]
bm=np.array([u[3] for u in U],float);nb=np.array([u[4] for u in U]);be=np.array([u[5] for u in U],float)
Y={'1k':(bm>=1e3)*1.,'5k':(bm>=5e3)*1.,'log':np.log10(bm+1)}
ctl=np.stack([(nb>=a)&(nb<b) for a,b in((1,3),(3,6),(6,11),(11,21),(21,999))]+[(be>=a)&(be<b) for a,b in((300,1000),(1000,2000),(2000,4000),(4000,10000))],1).astype(float)
col=lambda c:np.array([F[c][ix[u[0]]] for u in U],dtype=object);num=lambda c:np.array([float('nan') if v is None else float(v) for v in col(c)])
def dm(X,gs,it=60):
    X=X.copy()
    for _ in range(it if len(gs)>1 else 1):
        old=X.copy()
        for q in gs:
            c=np.bincount(q)
            for j in range(X.shape[1]):X[:,j]-=(np.bincount(q,X[:,j],len(c))/np.maximum(c,1))[q]
        if len(gs)==1 or abs(X-old).max()<1e-6:break
    return X
def fit(y,x,gs,cl,extra=None):
    X=np.c_[y,x] if extra is None else np.c_[y,x,extra];Z=dm(X.astype(float),gs);y,X=Z[:,0],Z[:,1:]
    if (X[:,0]**2).sum()<1e-6:return None
    A=np.linalg.pinv(X.T@X);b=A@X.T@y;e=y-X@b;k=cl.max()+1;M=np.zeros((k,X.shape[1]))
    for j in range(X.shape[1]):M[:,j]=np.bincount(cl,X[:,j]*e,k)
    V=A@(M.T@M)@A*(k/max(1,k-1));return b[0],math.sqrt(max(V[0,0],1e-12))
def enc(a):return np.unique(a,return_inverse=True)[1]
fs=num('in_fair_sample')==1;mx,rtp,sd,nm,tp,zero,cr,nba,nbu=[num(c) for c in('max_win','rtp','sd','n_modes','top_price','base_nothing_pct','base_crumbs_pct','n_base','n_buys')]
th=np.array([str(v) for v in col('theme')]);ty=np.array([str(v or '') for v in col('type_name')]);d=np.array([u[2] for u in U]);pa=np.array([g[u[0]][3] for u in U])
NR=np.isin(ty,['plinko','burst or drop','pick or number','scratch','table']);pg=(d>='2026-09-01')&(pa>=100)&~np.isnan(nm);rg=pg&(nba==1)&(nbu>0)&~NR;al=np.ones(n,bool);kt=th!='unknown';b1=pg&(nba==1)
rows=[('up to 4 modes (reel-like)',nm<=4,rg),('5 modes',nm==5,rg),('8+ modes',nm>=8,rg),('no buy above 30x',nbu==0,pg),('dearest price up to 150x',tp<=150,rg),('cheapest extra price 1.1-2x: skipped',None,None),
('max win under 5,000x',mx<5000,fs&~np.isnan(mx)),('max win 10,000-14,999x',(mx>=10000)&(mx<15000),fs&~np.isnan(mx)),('max win 25,000-49,999x',(mx>=25000)&(mx<50000),fs&~np.isnan(mx)),('max win 50,000x+',mx>=50000,fs&~np.isnan(mx)),
('swing (SD) under 8',sd<8,fs&~np.isnan(sd)),('SD 8-12',(sd>=8)&(sd<12),fs&~np.isnan(sd)),('SD 17-23',(sd>=17)&(sd<23),fs&~np.isnan(sd)),('SD 30-45',(sd>=30)&(sd<45),fs&~np.isnan(sd)),('SD 45+',sd>=45,fs&~np.isnan(sd)),
('RTP under 95.9',rtp<95.9,fs&~np.isnan(rtp)),('RTP 96.0',(rtp>=95.9)&(rtp<96.05),fs&~np.isnan(rtp)),('RTP 96.7-96.8',(rtp>=96.65)&(rtp<96.81),fs&~np.isnan(rtp)),
('empty spins 88%+',zero>=88,b1&~np.isnan(zero)),('empty spins 65-72%',(zero>=65)&(zero<72),b1&~np.isnan(zero)),('tiny wins 20-30%',(cr>=20)&(cr<30),b1&~np.isnan(cr)),('tiny wins under 8%',cr<8,b1&~np.isnan(cr)),
('type: cluster in name',ty=='cluster',al),('type: plinko',ty=='plinko',al),('type: table',ty=='table',al),('type: all non-reel',NR,al)]+[('theme '+t,th==t,kt) for t in('horror','flirty','sport','classic','myth','meme','crime','money','animal','job','asian','scifi','holiday','food')]
out=[];print('row | games studios | seen/expected 1k, ratio | 5k seen/expected | same week: points on 1k chance (p) | + studio record equal | inside same studio (n that count) | players x: week, record, inside studio')
P=lambda b,s:math.erfc(abs(b/s)/math.sqrt(2))
for lab,m,b in rows:
    if m is None:continue
    m=np.nan_to_num(m).astype(bool)&b;i=np.where(b)[0];x=m[i]*1.;W=enc(wk[i]);C=enc(st[i]);k=int(x.sum())
    if k<15:print(lab,'only',k);continue
    r=[lab,k,len(set(st[i][x==1]))]
    for q in('1k','5k'):
        y=Y[q][i];c=np.bincount(W);e=(np.bincount(W,y,len(c))/c)[W];r+=[int(y[x==1].sum()),round(float(e[x==1].sum()),1)]
    res=[];mul=[]
    for gs,ex in(((W,),None),((W,),ctl[i]),((W,C),None)):
        a=fit(Y['1k'][i],x,gs,C,ex);l=fit(Y['log'][i],x,gs,C,ex);res.append((100*a[0],P(*a)));mul.append((10**l[0],10**(l[0]-1.96*l[1]),10**(l[0]+1.96*l[1]),P(*l)))
    vs=sum(1 for s in set(C) if 0<x[C==s].sum()<(C==s).sum()) if len(i)<9000 else 0
    print(f"{lab:26s}| {k} {r[2]} | {r[3]}/{r[4]} x{r[3]/max(.1,r[4]):.2f} | {r[5]}/{r[6]} | "+' | '.join(f"{a:+.0f} (p {p:.3f})" for a,p in res)+f" [{vs} studios have both] | "+' | '.join(f"x{a:.2f} ({b_:.2f}-{c_:.2f}) p {p:.3f}" for a,b_,c_,p in mul),flush=True)
    out.append(r+[round(v,4) for a in res for v in a]+[round(v,3) for a in mul for v in a]+[vs])
with open(S+'retest.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow('row,games,studios,seen_1k,expected_1k,seen_5k,expected_5k,pts_week,p_week,pts_record,p_record,pts_inside,p_inside,x_week,lo,hi,p,x_record,lo2,hi2,p2,x_inside,lo3,hi3,p3,studios_with_both'.split(','));w.writerows(out)
np.savez(S+'retest.npz',st=st,wk=wk,y1=Y['1k'],y5=Y['5k'],fs=fs,mxk=~np.isnan(mx),pg=pg,rg=rg)
