import re,sys
from fetch import *
S=load('sample.json');D=load('details.json');O=load('blind_order.json')
K=re.compile(r'wild|multipl|cluster|collect|duel|versus|\bvs\b|hold|coin|crash|swipe|match|book|expand|sticky|cascad|tumbl|drop|walk|reel|respin|grid|plinko|keno|mines|wheel|dice|scratch|card|pick|split|merge|nudge|symbol',re.I)
a,b=map(int,sys.argv[1:3])
for i in range(a,b+1):
    d=D.get(O[i-1]) or {};t=(d.get('desc') or d.get('tag') or '').replace('\n',' ')
    s=[x for x in re.split(r'(?<=[.!?])\s+',t) if K.search(x)]
    print(i,O[i-1].split('/')[1][:24],'|',' '.join(s)[:330])
