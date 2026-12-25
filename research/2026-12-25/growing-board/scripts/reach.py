"""Reach: do growing-board games draw more players than other described games? Small studios only (no game in the top 200). Plus studio ranks and first-day to last-week hold."""
import keep,tags,statistics as st,collections,math,random
from keep import P,T
import datetime as dt
top={P[k]['studio'] for k in sorted(P,key=lambda k:-P[k]['p'])[:200]}
def grp(lo,hi):
    A=[];B=[]
    for k,v in P.items():
        if len(v['desc'])<41 or not(lo<=v['rel']<=hi) or v['studio'] in top:continue
        s=tags.R.get(k,{}).get('sub');(A if s in tags.MAIN else B).append(v['p'])
    return A,B
for lo,hi in(('2026-10-01','2026-12-09'),('2026-11-15','2026-12-09'),('2025-05-01','2026-12-09')):
    A,B=grp(lo,hi);r=random.Random(1);m=st.median(A);n=0
    for _ in range(4000):n+=st.median(r.sample(A+B,len(A)))>=m
    print(lo,hi,'small studios: growing',len(A),'middle',st.median(A),'over 1K',sum(x>=1000 for x in A),'| other described',len(B),'middle',st.median(B),'over 1K',sum(x>=1000 for x in B),'| p',n/4000)
    D=collections.defaultdict(list)
    for k,v in P.items():
        s=tags.R.get(k,{}).get('sub')
        if s and lo<=v['rel']<=hi and v['studio'] not in top:D[s].append(v['p'])
    print('   ',{s:(len(x),st.median(x),max(x)) for s,x in D.items()})
print('\nInside one studio: place of each growing game among all the studio games (300+ players), by age-adjusted days per player')
S=collections.defaultdict(list)
for g in keep.G:S[g['s']].append(g)
for s in('donut-gaming','paperclip','titan','valkyrie','colorful-play','massive','creative-city','butter','degen-lab','sunnie-gaming'):
    L=sorted(S[s],key=lambda g:-g['adj2']);print(s,len(L),[(g['k'].split('/')[1],i+1) for i,g in enumerate(L) if g['sub']],'best others',[(g['k'].split('/')[1],round(g['adj2'],2)) for g in L if not g['sub']][:4])
# chance for the Paperclip result
L=S['paperclip'];x=[g['adj2'] for g in L];w=[g['adj2'] for g in L if g['sub'] in tags.MAIN];r=random.Random(2);print('paperclip middle',st.median(w),'n',len(w),'of',len(x),'p',sum(st.median(r.sample(x,len(w)))>=st.median(w) for _ in range(20000))/20000)
print('\nCrowding: described games by release month, share that are growing board')
C=collections.Counter();N=collections.Counter()
for k,v in P.items():
    if len(v['desc'])<41 and k not in tags.R:continue
    m=v['rel'][:7];N[m]+=1;C[m]+=tags.R.get(k,{}).get('sub') in tags.MAIN
for m in sorted(N)[-14:]:print(m,C[m],'of',N[m])
