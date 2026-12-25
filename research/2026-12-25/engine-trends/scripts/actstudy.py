"""Step 15. What kind of act wins: about 580 small, untied games with tags read blind from their public descriptions. Hits against the rest, one vote per studio in the check column."""
import json,collections as C
import numpy as np
from case200 import R as R200,fisher,TH,TN,AC
from robust import Q
from flags import *
L=json.load(open('../cache/blind2.json'));T=[]
for f in('tagb1','tagb2'):
    for l in open(f'../cache/{f}.txt',encoding='utf8'):
        if l.strip():
            i,th,to,ac,wh=l.split();T.append(dict(Q[L[int(i)-1]],th=th,tone=to,act=ac.split(','),who=int(wh)))
A=T+[r for r in R200 if r['srank']>50 and r['s'] not in ALL]
fair=set(json.load(open('../cache/fair.json')))
for x in A:x['hit']=x['reach']>=90;x['fair']=x['k'] in fair
HU={k for k in 'dscf'}
FE={**{('th',k):'theme '+v for k,v in TH.items()},**{('tone',k):'tone '+v for k,v in TN.items()},**{('act',k):'act '+v for k,v in AC.items()},('who',1):'a character or tool visibly changes the board'}
def has(x,f):
    a,b=f;return x['who']==b if a=='who' else b in x[a] if a!='tone' else x['tone']==b
def line(name,t0,pool=A):
    t=lambda x:bool(t0(x))
    h=[x for x in pool if x['hit']];n=[x for x in pool if not x['hit']]
    a=sum(map(t,h));b=sum(map(t,n));p=fisher(a,len(h)-a,b,len(n)-b);od=(a+.5)*(len(n)-b+.5)/((len(h)-a+.5)*(b+.5))
    # one game per studio: average hit share inside studios is replaced by random single picks
    rng=np.random.default_rng(1);S=C.defaultdict(list);[S[x['s']].append(x) for x in pool];q=[]
    for _ in range(200):
        s=[v[rng.integers(len(v))] for v in S.values()];hh=[t(x) for x in s if x['hit']];nn=[t(x) for x in s if not x['hit']];q.append((sum(hh)+.5)*(len(nn)-sum(nn)+.5)/((len(hh)-sum(hh)+.5)*(sum(nn)+.5)))
    st=[x['stay_pct'] for x in pool if t(x) and x.get('stay_pct') is not None]
    return dict(name=name,hit=a,rest=b,od=od,p=p,od1=float(np.median(q)),studios=len({x['s'] for x in h if t(x)}),stay=float(np.mean(st)) if st else None,ns=len(st))
def bh(rows,q=.05):
    s=sorted(rows,key=lambda r:r['p']);m=len(s);k=max([i+1 for i,r in enumerate(s) if r['p']<=q*(i+1)/m] or [0])
    for i,r in enumerate(s):r['ok']=i<k
def show(rows):
    bh(rows)
    for r in sorted(rows,key=lambda r:-r['od']):print(f"  {'*' if r['ok'] else ' '} {r['name'][:52]:52} hits {r['hit']:3} rest {r['rest']:3} odds x{r['od']:4.1f} (one per studio x{r['od1']:4.1f}) p {r['p']:.4f} hit studios {r['studios']:3} stay {r['stay'] and round(r['stay'])} n{r['ns']}")
if __name__=='__main__':
    print('games',len(A),'hits',sum(x['hit'] for x in A),'rest',sum(not x['hit'] for x in A),'of the rest drawn at random',sum(x['fair'] and not x['hit'] for x in A),'studios',len({x['s'] for x in A}))
    print('mean score of rest: random',np.mean([x['reach'] for x in A if x['fair'] and not x['hit']]),'others',np.mean([x['reach'] for x in A if not x['fair'] and not x['hit']]))
    rows=[line(n,lambda x,f=f:has(x,f)) for f,n in FE.items()];show([r for r in rows if r['hit']+r['rest']>=5])
    print('\nfunny vs serious');show([line('dark or serious horror mood (x)',lambda x:x['tone']=='x'),line('comic of any kind (d s f)',lambda x:x['tone'] in 'dsf'),line('neutral or cosy',lambda x:x['tone'] in 'nw')])
    json.dump([{k:x[k] for k in('k','n','s','r','p','p30','norm','x','reach','stay_pct','th','tone','act','who','hit','fair','srank')} for x in A],open('../cache/actgames.json','w',encoding='utf8'),ensure_ascii=False)
