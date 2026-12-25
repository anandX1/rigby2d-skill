import re
from fetch import *
S={e['k'] for e in load('sample.json')};D=load('details.json')
K=re.compile(r'wild|multipli|cluster|collect|duel|versus|\bvs\b|hold|respin|coin|crash|swipe|swap|expand|sticky|walk|book|plinko|keno|mines|dice|wheel|scratch|nudge|split|merge|reveal',re.I)
L=[e['k'] for e in pop() if (D.get(e['k']) or {}).get('desc') and e['k'] not in S]
json.dump(L,open(p('more.json'),'w'))
for i,k in enumerate(L):
    s=[x for x in re.split(r'(?<=[.!?])\s+',D[k]['desc'].replace('\n',' ')) if K.search(x)]
    print(i,k.split('/')[1][:18],'|',' '.join(s)[:210])
