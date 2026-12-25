"""Step 29. Old score against the rescored version whose release-week flag never looks at players."""
import json,re
import numpy as np
from robust import Q
from names import norm
from traits_def import T
from flags import *
from case200 import fisher
N={}
for l in open('../cache/scored_fix.jsonl',encoding='utf8'):
    x=json.loads(l);N[x['k']]=x
K=[k for k in Q if k in N];o=np.array([Q[k]['reach'] for k in K]);n=np.array([N[k]['reach'] for k in K]);print('games',len(K),'correlation %.3f'%np.corrcoef(o,n)[0,1],'median change %.1f'%np.median(np.abs(o-n)),'mean',round(n.mean(),1),'hits %.1f%%'%(100*(n>=90).mean()))
for f in(1.,.5,0.):q=[N[k]['reach'] for k in K if N[k]['firstwk']==f];print('  flag',f,len(q),'mean %.1f hits %.1f%%'%(np.mean(q),100*np.mean(np.array(q)>=90)))
S=[k for k in K if Q[k]['s'] not in ALL and Q[k]['srank']>50];a={k for k in S if Q[k]['reach']>=90};b={k for k in S if N[k]['reach']>=90};print('untied small hits old',len(a),'new',len(b),'in both',len(a&b))
GR=dict(horror='death_words undead hell_demon witch_curse puppet_clown halloween',spicy='spicy',weed='weed',versus='versus',big_number='big_number',myth='greek norse egypt',candy='candy',animals='cat dog chicken_duck rat_raccoon monkey pig_cow frog_snail',job_kitchen='modern_job food_dark',violence='violence_verb',not_reels='plinko keno mines_dice crash cards',sci_sport='space cyber lab_mutant football other_sport',xmas='xmas')
print('base %.1f%%'%(100*len(b)/len(S)));f=lambda l:100*np.mean([N[k]['reach']>=90 for k in l])
for g,ts in GR.items():
    rx=re.compile('|'.join(T[t] for t in ts.split()));q=[k for k in S if rx.search(norm(Q[k]['n']))];h=sum(k in b for k in q);u=[k for k in q if Q[k]['r']<'2026-10'];v=[k for k in q if Q[k]['r']>='2026-10'];print(f"  {g:12} n{len(q):4} old {100*sum(k in a for k in q)/len(q):4.1f}% new {100*h/len(q):4.1f}% p {fisher(h,len(q)-h,len(b)-h,len(S)-len(q)-len(b)+h):.4f} before {f(u):.1f} since {f(v):.1f}")
A=json.load(open('../cache/actgames.json',encoding='utf8'));fair=set(json.load(open('../cache/fair.json')));B=[x for x in A if x['hit'] or x['k'] in fair];W={'WM','RW'};co=lambda x:x['tone'] in 'dsf';H=[N[x['k']]['reach']>=90 for x in B];print('described',len(B),'hits by new score',sum(H))
for g,t in(('horror',lambda x:'H' in x['th']),('flirty',lambda x:'A' in x['th']),('wild with number',lambda x:bool(W&set(x['act']))),('comedy with',lambda x:co(x) and bool(W&set(x['act']))),('comedy without',lambda x:co(x) and not W&set(x['act'])),('not reels',lambda x:'BU' in x['act'])):
    p=sum(h and t(x) for x,h in zip(B,H));q=sum((not h) and t(x) for x,h in zip(B,H));c=sum(H)-p;d=len(B)-sum(H)-q;print(f"  {g:17} {p} v {q} crude odds x{(p+.5)*(d+.5)/((q+.5)*(c+.5)):.1f} p {fisher(p,c,q,d):.4f}")
