"""10-MATHS-PROVEN: do games with the very same maths do more alike than any two games? For every group of twins: the usual gap between two twins, against the usual gap between two random games,
two random games of one studio, and two random games released within 45 days of each other. Same totals (census, all time) for all. python -X utf8 mp_twintest.py"""
import json,os,glob,itertools,random,datetime,collections
import numpy as np
H=os.path.dirname(os.path.abspath(__file__));O={}
Z=os.path.join(H,'../cache/maths/census_small.json')
if os.path.exists(Z):O={k:tuple(v) for k,v in json.load(open(Z)).items()}
for f in [] if O else glob.glob(os.path.join(H,'../cache/census/d_*.json')):
    try:g=json.load(open(f,encoding='utf8'))
    except Exception:continue
    if not isinstance(g,dict):continue
    k=os.path.basename(f)[2:-5].replace('__','/');t=g.get('tot') or g.get('totals');fa=g.get('facts')
    if fa and t and fa.get('released') and fa.get('standardDeviation') and t['players']>=100:O[k]=(fa,t['players'],t['bets']/t['players'],t.get('turnoverUsd') or t.get('turnover') or 0,datetime.date.fromisoformat(fa['released'][:10]).toordinal())
if not os.path.exists(Z):json.dump(O,open(Z,'w'))
G=collections.defaultdict(list)
for k,(f,*_) in O.items():G[(round(f['rtp'],7),round(f['standardDeviation'],6),f.get('maxWin'))].append(k)
T=[v for v in G.values() if len(v)>1];S=collections.defaultdict(list)
for k in O:S[k.split('/')[0]].append(k)
rng=random.Random(7);K=list(O);tw={k for v in T for k in v}
pool=[k for k in K]
def gap(a,b,i):return abs(np.log(max(O[a][i],1e-9)/max(O[b][i],1e-9)))
def group(vs,i):return np.median([np.median([gap(a,b,i) for a,b in itertools.combinations(v,2)]) for v in vs])
out={'games':len(O),'groups':len(T),'in_groups':len(tw),'same_studio_groups':sum(len({k.split('/')[0] for k in v})==1 for v in T)}
print(out)
for i,n in ((1,'players'),(2,'bets per player')):
    a=np.exp(group(T,i))
    r=np.exp(np.median([gap(*rng.sample(pool,2),i) for _ in range(5000)]))
    ss=[v for v in S.values() if len(v)>1];s=np.exp(np.median([gap(*rng.sample(rng.choice(ss),2),i) for _ in range(5000)]))
    # like for like: for each twin pair take two games of the same studios as the pair, at a similar gap in release days
    L=[]
    for v in T:
        for x,y in itertools.combinations(v,2):
            d=abs(O[x][4]-O[y][4]);A=[k for k in S[x.split('/')[0]] if k not in v];B=[k for k in S[y.split('/')[0]] if k not in v]
            P=[(p,q) for p,q in ((rng.choice(A),rng.choice(B)) for _ in range(400 if A and B else 0)) if p!=q and abs(abs(O[p][4]-O[q][4])-d)<=30]
            if P:L.append((np.median([gap(x,y,i)]),np.median([gap(p,q,i) for p,q in rng.sample(P,min(60,len(P)))])))
    L=np.array(L);out[n]=dict(twins=float(a),random=float(r),same_studio=float(s),matched_pairs=len(L),matched_twins=float(np.exp(np.median(L[:,0]))),matched_others=float(np.exp(np.median(L[:,1]))),twins_closer=float((L[:,0]<L[:,1]).mean()))
    print(n,{k:round(v,2) if isinstance(v,float) else v for k,v in out[n].items()})
json.dump(out,open(os.path.join(H,'../cache/maths/twintest.json'),'w'),indent=1)
