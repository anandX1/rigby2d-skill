"""Critic 1. Is the yardstick of 9-failure-rates.csv fair? Feed it made-up groups and see how often it cries 'effect'."""
import numpy as np,csv,pickle
S='C:/Users/hp/AppData/Local/Temp/claude/s/153534786327/scratchpad/data/'
Z=np.load(S+'retest.npz');st=Z['st'];wk=Z['wk'];rng=np.random.default_rng(11);n=len(st)
R=np.load(S+'retest.npz');Y={'1,000+':Z['y1'],'5,000+':Z['y5']}
bmf=pickle.load(open(S+'odds.pkl','rb'))
def exp(y):
    c=np.bincount(wk);return (np.bincount(wk,y)/np.maximum(c,1))[wk]
def theirs(idx,y,e,boots=300):
    c=np.unique(st[idx],return_inverse=True)[1];S_=c.max()+1;w=1/np.bincount(c)[c]
    so=np.bincount(c,w*y[idx],S_);se=np.bincount(c,w*e[idx],S_);i=rng.integers(0,S_,(boots,S_));r=so[i].sum(1)/np.maximum(se[i].sum(1),1e-9)
    return so.sum()/se.sum(),max(1/boots,min(1,2*min((r<=1).mean(),(r>=1).mean()))),y[idx].sum()/e[idx].sum()
for lab,y in Y.items():
    e=exp(y);a=theirs(np.arange(n),y,e);print(lab,'the WHOLE group against itself: their ratio',round(a[0],2),'p',round(a[1],4),'| plain count ratio',round(a[2],2))
    for tag,size in(('300 random games',300),('800 random games',800)):
        r=[theirs(rng.choice(n,size,replace=False),y,e) for _ in range(150)];print('  ',tag,': median their ratio',round(float(np.median([x[0] for x in r])),2),'plain',round(float(np.median([x[2] for x in r])),2),'called p<0.05 in',round(100*np.mean([x[1]<.05 for x in r])),'% of 150 made-up groups')
    us=np.unique(st);r=[]
    for _ in range(150):
        s=rng.choice(us,90,replace=False);r.append(theirs(np.where(np.isin(st,s))[0],y,e))
    print('   90 random whole studios: median their ratio',round(float(np.median([x[0] for x in r])),2),'called p<0.05 in',round(100*np.mean([x[1]<.05 for x in r])),'%')
q=[x for x in csv.DictReader(open(S+'failure.csv',encoding='utf-8-sig')) if x['kind']!='release month'];f=lambda v:float(v) if v not in('','nan',None) else None
O=['g1000','g5000','g10000','g4x','alive','alive300'];tot=sig=zero=few=0
for x in q:
    for k in O:
        p=f(x[k+'_p'])
        if p is None:continue
        tot+=1
        if p<.05:
            sig+=1;e=f(x[k+'_exp']);zero+=(e or 0)==0;few+=0<(e or 0)<1
print('all p values',tot,'below 0.05',sig,'by luck',round(.05*tot),'| of the',sig,': expected count is exactly 0 in',zero,', under 1 in',few)
# overlap: the two versions are nearly the same rows
a={(x['kind'],x['group']):x for x in q if x['version'].startswith('with shared')};b={(x['kind'],x['group']):x for x in q if x['version'].startswith('without')}
print('rows',len(a),'same game count in both versions',sum(a[k]['games']==b[k]['games'] for k in a if k in b),'games differ by under 3%',sum(abs(float(a[k]['games'])-float(b[k]['games']))<=.03*float(a[k]['games']) for k in a if k in b))
F=pickle.load(open(S+'feat.pkl','rb'));g,rel=pickle.load(open(S+'all.pkl','rb'));m={k:v for k,v in zip(F['key'],F['n_modes'])};fs={k:v for k,v in zip(F['key'],F['in_fair_sample'])}
for lab,lo,hi in(('100-999 players',100,1000),('1,000-4,999',1000,5000),('5,000+',5000,1e9)):
    q=[k for k in g if '2026-09-01'<=rel[k]<='2026-11-30' and lo<=g[k][3]<hi];kn=[k for k in q if m[k]==m[k] and m[k] is not None];print('Sep-Nov games with',lab,len(q),'modes known',len(kn),f'{100*len(kn)/len(q):.0f}%')
