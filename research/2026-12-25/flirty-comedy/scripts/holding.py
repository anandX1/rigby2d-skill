"""Return play and holding. days/player = sum of daily players over 30 days / different players in 30 days, divided by the median of the 60 most similar games (age and 30-day players). fade = December-so-far players / best month."""
import json,os,sys,glob,math,statistics as st,datetime as dt,collections,random
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H)
from classes import K,M
from ties import TIED,PUSH
d=json.load(open(os.path.join(H,'../../category-dec25/cache-look/details.json'),encoding='utf8'));G={}
for k,g in d.items():
    if g and g.get('tot') and (g.get('facts') or {}).get('released'):G[k]=(g['facts']['released'][:10],g['tot'],g['days'])
base=set(G)
for f in glob.glob(os.path.join(H,'../cache/m_*.json')):
    x=json.load(open(f,encoding='utf8'));k=os.path.basename(f)[2:-5].replace('__','/')
    if x.get('totals') and k in M and k not in G:G[k]=(M[k]['released'][:10],x['totals'],x['series'])
R={}
for k,(rel,t,days) in G.items():
    days=[x for x in days if x['players']];p=t['players']
    if p<300 or not days:continue
    last=max(x['date'] for x in days);age=(dt.date.fromisoformat(last[:10])-dt.date.fromisoformat(rel)).days
    if age<10:continue
    R[k]=dict(p=p,age=age,dpp=sum(x['players'] for x in days)/p,bpp=t['bets']/p,ab=t['turnoverUsd']/max(1,t['bets']),n=len(days))
pool=[k for k in R if k in base and k.split('/')[0] not in TIED|PUSH]  # untied games only
def adj(k):
    r=R[k];near=sorted((q for q in pool if q!=k),key=lambda q:abs(math.log(min(R[q]['age'],60)/min(r['age'],60)))*1.5+abs(math.log(R[q]['p']/r['p'])))[:60]
    return r['dpp']/st.median(R[q]['dpp'] for q in near),r['bpp']/st.median(R[q]['bpp'] for q in near)
if __name__=='__main__':
    print('pool',len(pool),'players 30d quartiles',[round(x) for x in st.quantiles([R[k]['p'] for k in pool],n=4)])
    out={}
    for k in K:
        if K[k]!='X' and k in R:a,b=adj(k);out[k]=dict(R[k],adj=round(a,2),badj=round(b,2),c=K[k])
    json.dump(out,open(os.path.join(H,'../cache/holding.json'),'w'))
    for c in 'AVDBC':
        for nm,f in(('',lambda k:1),(' untied',lambda k:k.split('/')[0] not in TIED|PUSH)):
            v=[out[k]['adj'] for k in out if out[k]['c']==c and f(k)]
            b=[out[k]['badj'] for k in out if out[k]['c']==c and f(k)]
            if v:print(c+nm,'n',len(v),'median days/player x normal',round(st.median(v),2),'above normal',sum(x>1 for x in v),'median bets/player x',round(st.median(b),2))
    r=random.Random(3)
    for nm,cs in (('A+V untied','AV'),('B+C untied','BC')):
        v=[out[k]['adj'] for k in out if out[k]['c'] in cs and k.split('/')[0] not in TIED|PUSH];b=sorted(st.median(r.choices(v,k=len(v))) for _ in range(1000));print(nm,'n',len(v),'median',round(st.median(v),2),'95%',round(b[25],2),round(b[975],2),'1.2+',sum(x>=1.2 for x in v))
    for k in sorted((k for k in out if out[k]['c'] in 'AVD'),key=lambda k:-out[k]['adj']):o=out[k];print(o['c'],k,o['p'],'age',o['age'],'d/p',round(o['dpp'],2),'x',o['adj'],'bets x',o['badj'],'avg bet',round(o['ab'],2))
