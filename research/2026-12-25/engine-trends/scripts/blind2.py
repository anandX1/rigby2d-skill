"""Step 14. More games for the act study: every described game of a small, untied studio not yet tagged. Shuffled, no numbers, feature sentences only."""
import json,random,re,sys,os
from flags import *
from acts import D,Q
P='../cache/blind2.json'
if not os.path.exists(P):
    T={r['k'] for r in json.load(open('../cache/case200.json',encoding='utf8'))}
    l=sorted(k for k in D if k not in T and Q[k]['srank']>50 and Q[k]['s'] not in ALL);random.Random(5).shuffle(l);json.dump(l,open(P,'w'))
l=json.load(open(P))
W=re.compile(r"wild|multipl|collect|tumble|cascad|respin|reel|throw|smash|eat|swallow|fir(e|es) |shoot|punch|drop|double|grow|expand|sticky|cluster|anywhere|ways|swipe|merge|reveal|transform|×|\dx|duel|VS",re.I)
def short(t,n=360):
    t=re.sub(r'\s+',' ',t);s=re.split(r'(?<=[.!?:•])\s+',t);o=s[0][:150];
    for x in sorted(s[1:],key=lambda x:-len(W.findall(x))/(20+len(x))**.5):
        if len(o)+len(x[:170])>n:continue
        o+=' | '+x[:170]
        if len(o)>n-60:break
    return o
if __name__=='__main__':
    a,b=int(sys.argv[1]),int(sys.argv[2])
    for i,k in enumerate(l[a:b],a+1):
        t=D[k];t=re.sub(r'^\. ','',t);print(i,Q[k]['n']+':',short(t))
