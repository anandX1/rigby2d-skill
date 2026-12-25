"""Do older flirty games keep players? 30-day players / all-time players against games of the same month and similar all-time size."""
import sys,os,statistics as st,collections,math
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H)
from classes import K,M
from ties import TIED,PUSH
B=collections.defaultdict(list)
for k,m in M.items():
    if m.get('pct') is not None and m['released']<'2026-11-01' and m['p']>=200 and k.split('/')[0] not in TIED|PUSH:B[m['g']].append(k)
for c in 'AVDBC':
    o=[]
    for k in K:
        m=M[k]
        if K[k]!=c or m['released']>='2026-11-01' or m['p']<200:continue
        near=sorted((q for q in B[m['g']] if q!=k),key=lambda q:abs(math.log(M[q]['p']/m['p'])))[:40]
        s=(m.get('p_30d') or 0)/m['p'];n=st.median((M[q].get('p_30d') or 0)/M[q]['p'] for q in near);above=sum((M[q].get('p_30d') or 0)/M[q]['p']<s for q in near)/40
        o.append((above,s,n,k,m['p'],m.get('p_30d')))
    print(c,'n',len(o),'mean rank for keeping players (0.5=normal)',round(st.mean(x[0] for x in o),2),'median kept %',round(100*st.median(x[1] for x in o),1),'similar games',round(100*st.median(x[2] for x in o),1),'100+ now',sum((x[5] or 0)>=100 for x in o))
    for nm,f in (('untied',lambda k:k.split('/')[0] not in TIED|PUSH),('untied small',lambda k:k.split('/')[0] not in TIED|PUSH and M[k]['s_best']<10000)):
        v=[x[0] for x in o if f(x[3])];print('   ',nm,'n',len(v),'rank',round(st.mean(v),2),'+-',round(1.96*.289/len(v)**.5,2))
    if 0:
        for x in sorted(o,reverse=True)[:12]:print('   ',x[3],x[4],x[5],f'{x[1]*100:.1f}% vs {x[2]*100:.1f}% rank {x[0]:.2f}')
