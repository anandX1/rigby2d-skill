"""Step 17. The act result we stand on. Every small, untied hit with a public description (206, complete) against the RANDOMLY drawn small, untied rest (131).
Games other agents had fetched because they were comedies are left out of the rest: they are 78% comic and would make comedy look bad.
Odds are matched by release month (Mantel-Haenszel); the interval redraws whole studios; 'chance' puts the sampling back to the real mix of hits and rest."""
import json,collections as C,sys
import numpy as np
from robust import Q
from flags import *
from case200 import fisher,TH,TN,AC
A=json.load(open('../cache/actgames.json',encoding='utf8'))
P=[x for x in A if x['hit'] or x['fair']]
mo=lambda r:'early' if r<'2026-10' else r[:7]
F=set(json.load(open('../cache/fair.json')))
S=[x for x in Q.values() if x['srank']>50 and x['s'] not in ALL and x['reach']<90]
NR=C.Counter(mo(x['r']) for x in S);NF=C.Counter(mo(x['r']) for x in S if x['k'] in F)
for x in P:x['m']=mo(x['r']);x['w']=1 if x['hit'] else NR[x['m']]/NF[x['m']]
wild=lambda x:bool({'RW','WM'}&set(x['act']))
theme=lambda *t:lambda x:bool(set(t)&set(x['th']))
G={'horror or gothic, any tone':lambda x:'H' in x['th'] or x['tone']=='x','horror, serious':lambda x:('H' in x['th'] and x['tone'] not in 'dsf') or x['tone']=='x','horror, funny':lambda x:'H' in x['th'] and x['tone'] in 'dsf','flirty':theme('A'),'myth':theme('F'),'fantasy':theme('W'),'western':theme('E'),'crime':theme('C'),'stoner':theme('K'),'animals':theme('Z'),'food or candy':theme('D'),'job':theme('J'),'meme or modern life':theme('M'),'sci-fi':theme('S'),'sport':theme('P'),'sea':theme('T'),'asian':theme('I'),'holiday':theme('X'),'number or table game':theme('N'),
'tone: dark comedy':lambda x:x['tone']=='d','tone: silly':lambda x:x['tone']=='s','tone: any comedy':lambda x:x['tone'] in 'dsf','tone: neutral':lambda x:x['tone']=='n','tone: cosy':lambda x:x['tone']=='w',
'act: wild with a number (single or full reel)':wild,'act: full-reel wild':lambda x:'RW' in x['act'],'act: numbered wild':lambda x:'WM' in x['act'],'act: numbers grow on squares':lambda x:'SQ' in x['act'],'act: collects':lambda x:'CO' in x['act'],'act: hold and respin':lambda x:'HW' in x['act'],'act: pays anywhere':lambda x:'PA' in x['act'],'act: clusters':lambda x:'CL' in x['act'],'act: number rises each win':lambda x:'LD' in x['act'],'act: duel reels':lambda x:'VS' in x['act'],'act: not reels':lambda x:'BU' in x['act'],'act: growing block':lambda x:'GR' in x['act'],'act: merge or swipe':lambda x:'SW' in x['act'],'act: transform or reveal':lambda x:'TR' in x['act'],'act: plain lines':lambda x:'LI' in x['act'],'act: a character changes the board':lambda x:x['who']==1}
CELL={'horror serious x wild':lambda x:G['horror, serious'](x) and wild(x),'horror funny x wild':lambda x:G['horror, funny'](x) and wild(x),'horror (all) x character acts':lambda x:G['horror or gothic, any tone'](x) and x['who']==1,'horror (all), no wild':lambda x:G['horror or gothic, any tone'](x) and not wild(x),'flirty x wild':lambda x:'A' in x['th'] and wild(x),'flirty, no wild':lambda x:'A' in x['th'] and not wild(x),'myth or fantasy x wild':lambda x:theme('F','W')(x) and wild(x),'myth or fantasy, no wild':lambda x:theme('F','W')(x) and not wild(x),'western or crime x wild':lambda x:theme('E','C')(x) and wild(x),'western or crime, no wild':lambda x:theme('E','C')(x) and not wild(x),'food x growing squares or rising number':lambda x:'D' in x['th'] and bool({'SQ','LD'}&set(x['act'])),'animals funny x wild':lambda x:'Z' in x['th'] and x['tone'] in 'sd' and wild(x),'animals funny, no wild':lambda x:'Z' in x['th'] and x['tone'] in 'sd' and not wild(x),'job or modern comedy x wild':lambda x:theme('J','M')(x) and x['tone'] in 'sd' and wild(x),'job or modern comedy, no wild':lambda x:theme('J','M')(x) and x['tone'] in 'sd' and not wild(x),'dark comedy x wild':lambda x:x['tone']=='d' and wild(x),'dark comedy, no wild':lambda x:x['tone']=='d' and not wild(x),'dark comedy outside horror':lambda x:x['tone']=='d' and 'H' not in x['th'],'any comedy x wild':lambda x:x['tone'] in 'dsf' and wild(x),'any comedy, no wild':lambda x:x['tone'] in 'dsf' and not wild(x),'comedy x numbers grow on squares':lambda x:x['tone'] in 'dsf' and 'SQ' in x['act'],'comedy x a character acts':lambda x:x['tone'] in 'dsf' and x['who']==1,'comedy x character x wild':lambda x:x['tone'] in 'dsf' and x['who']==1 and wild(x),'comedy x not reels':lambda x:x['tone'] in 'dsf' and 'BU' in x['act'],'growing squares or board':lambda x:bool({'SQ','GG','GR'}&set(x['act'])),'sci-fi x anything':theme('S')}
rng=np.random.default_rng(4);ST=sorted({x['s'] for x in P});SI={s:i for i,s in enumerate(ST)};MS=sorted({x['m'] for x in P});MI={m:i for i,m in enumerate(MS)}
si=np.array([SI[x['s']] for x in P]);mi=np.array([MI[x['m']] for x in P]);hit=np.array([x['hit'] for x in P]);w=np.array([x['w'] for x in P],float)
B=400;CNT=np.stack([np.bincount(rng.integers(0,len(ST),len(ST)),minlength=len(ST)) for _ in range(B)])[:,si].astype(float)
def mh(t,c):
    n=d=0.
    for m in range(len(MS)):
        k=mi==m;a=(c*(t&hit&k)).sum()+.25;b=(c*(t&~hit&k)).sum()+.25;e=(c*(~t&hit&k)).sum()+.25;f=(c*(~t&~hit&k)).sum()+.25;N=a+b+e+f;n+=a*f/N;d+=b*e/N
    return n/d
def ch(t,c):
    a=(c*w*(t&hit)).sum();b=(c*w*(t&~hit)).sum();return a/(a+b) if a+b else np.nan
def row(nm,f):
    t=np.array([bool(f(x)) for x in P]);one=np.ones(len(P));a=int((t&hit).sum());b=int((t&~hit).sum())
    bo=[mh(t,c) for c in CNT];cb=[ch(t,c) for c in CNT];st=[x['stay_pct'] for x,y in zip(P,t) if y and x['stay_pct'] is not None]
    return dict(name=nm,hit=a,rest=b,studios=len({x['s'] for x,y in zip(P,t) if y and x['hit']}),odds=mh(t,one),lo=np.percentile(bo,2.5),hi=np.percentile(bo,97.5),chance=ch(t,one),clo=np.nanpercentile(cb,2.5),chi=np.nanpercentile(cb,97.5),p=fisher(a,int(hit.sum())-a,b,int((~hit).sum())-b),stay=float(np.mean(st)) if st else None,ns=len(st))
def bh(rows,q=.05):
    s=sorted(rows,key=lambda r:r['p']);m=len(s);k=max([i+1 for i,r in enumerate(s) if r['p']<=q*(i+1)/m] or [0])
    for i,r in enumerate(s):r['ok']=i<k
if __name__=='__main__':
    print('hits',int(hit.sum()),'random rest',int((~hit).sum()),'studios',len(ST),'chance of a described small untied game overall %.1f%%'%(100*ch(np.ones(len(P),bool),np.ones(len(P)))))
    print('months hits',dict(C.Counter(x['m'] for x in P if x['hit'])),'rest',dict(C.Counter(x['m'] for x in P if not x['hit'])))
    R=[row(n,f) for n,f in {**G,**CELL}.items()];bh(R)
    for nm,keys in(('SINGLE TRAITS',G),('THEME x ACT',CELL)):
        print('\n'+nm+'  (* passes the correction for',len(R),'tests)')
        for r in sorted([r for r in R if r['name'] in keys],key=lambda r:-r['odds']):print(f"{'*' if r['ok'] else ' '} {r['name'][:46]:46} hits {r['hit']:3} rest {r['rest']:3} odds x{r['odds']:4.1f} [{r['lo']:4.1f}-{r['hi']:5.1f}] chance {100*r['chance']:3.0f}% [{100*r['clo']:2.0f}-{100*r['chi']:3.0f}] p {r['p']:.4f} studios {r['studios']:3} stay {r['stay'] and round(r['stay'])} n{r['ns']}")
    json.dump(R,open('../cache/acttable.json','w'),default=lambda o:bool(o) if isinstance(o,np.bool_) else float(o))
