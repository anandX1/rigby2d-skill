"""Step 10. Best 100 over-performers and 100 random controls, both with a public description, shown shuffled and without numbers."""
import json,random,collections as C
from sample import FL
from robust import Q
D={}
for l in open('../cache/details.jsonl',encoding='utf8'):
    x=json.loads(l);D[x['k']]=x
def ok(x):
    d=D.get(x['k']);r=((d or {}).get('facts') or {}).get('rtp') or .96;bp=x['b']/max(x['p'],1)
    return bool(d and d['prof'].get('description')) and x['s'] not in FL and .955<=r<=.968 and not(x['p']>=200 and (bp>1340 or (bp>700 and x['t']/max(x['b'],1)<.10)))
E=[x for x in Q.values() if ok(x)]
hi=sorted([x for x in E if x['reach']>=90],key=lambda x:(-x['reach'],-x['x']))
sm=[x for x in hi if x['srank']>50];bg=[x for x in hi if x['srank']<=50]
def cap(l,n,m=3):
    c=C.Counter();o=[]
    for x in l:
        if c[x['s']]<m and len(o)<n:c[x['s']]+=1;o.append(x)
    return o
A=cap(sm,70);A+=cap([x for x in hi if x not in A and x['srank']<=50],100-len(A))
rnd=random.Random(9)
# control: random described games from the same months and same small/large split, any result except the top tenth
used={x['k'] for x in A};pool=C.defaultdict(list)
# only games that entered the cache by random draw (not by name or success) may be controls
import urllib.parse,os
CAT='F:/stake/docs/research/category-dec25/'
key=lambda x:x['team']['slug']+'/'+x['game']['slug']
d=json.load(open(CAT+'cache/directory_live.json',encoding='utf8'))['games'];fair={key(x) for x in random.Random(20261225).sample(sorted(d,key=key),600)}
d=json.load(open(CAT+'cache-studios/directory.json',encoding='utf8'))['games'];M={}
for g in d:
    m=(g.get('released') or '')[:7]
    if '2025-09'<=m<='2026-12':M.setdefault(m,[]).append(key(g))
r1=random.Random(1)
for m in sorted(M):
    l=sorted(f"games/{k}?range=all" for k in M[m]);r1.shuffle(l);fair|={k[6:].split('?')[0] for k in l[:90]}
for x in E:
    if x['k'] in fair and x['reach']<90 and x['k'] not in used:pool[x['srank']<=50,x['r'][:7]].append(x)
B=[];short=0
order=[(x['srank']<=50,x['r'][:7]) for x in A]
MS=sorted({x['r'][:7] for x in Q.values()})
for b,m in order:
    c=pool.get((b,m))
    if not c:
        i=MS.index(m);c=next((pool[(b,MS[j])] for d in range(1,15) for j in(i-d,i+d) if 0<=j<len(MS) and pool.get((b,MS[j]))),None) or next(v for k,v in pool.items() if v);short+=1
    x=c.pop(rnd.randrange(len(c)));B.append(x)
print('described & eligible',len(E),'hits',len(hi),'small',len(sm),'big',len(bg),'| chosen',len(A),len(B),'controls not from same month',short,'| studios',len({x['s'] for x in A}),len({x['s'] for x in B}))
L=[(x['k'],1) for x in A]+[(x['k'],0) for x in B];rnd.shuffle(L)
json.dump([dict(id=i+1,k=k,case=c) for i,(k,c) in enumerate(L)],open('../cache/pick200.json','w',encoding='utf8'))
json.dump(sorted(fair),open('../cache/fair.json','w'))
