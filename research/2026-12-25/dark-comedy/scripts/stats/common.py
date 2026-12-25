"""Shared paths, loaders and the polite fetcher for the statistics study (9-STATISTICS.md)."""
import json,os,glob,random,time,urllib.parse,urllib.request,urllib.error
from concurrent.futures import ThreadPoolExecutor
H=os.path.dirname(os.path.abspath(__file__));DC=os.path.normpath(os.path.join(H,'../..'));C=os.path.join(DC,'cache','stats')
CEN=os.path.join(DC,'cache','census');CAT=os.path.normpath(os.path.join(DC,'../category-dec25'));ATL='F:/stake/studio/library/maths/atlas/data'
I='https://stake-engine.com/api/insights/';UA={'User-Agent':'slot-category-study/1.0'}
def J(p):return json.load(open(p,encoding='utf8'))
def save(p,o):
    json.dump(o,open(p+'.tmp','w',encoding='utf8'),ensure_ascii=False);os.replace(p+'.tmp',p)
def raw(u):
    for k in range(3):
        try:return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40).read().decode('utf8','replace')
        except urllib.error.HTTPError as e:
            if e.code==404:return '404'
            print(e.code,u,flush=True);time.sleep(6*(k+1))
        except Exception:time.sleep(3*(k+1))
def run(jobs,one,budget=85,threads=3):
    """one(job) must be cached on disk by the caller; stops starting new jobs after budget seconds."""
    t=time.time()
    def f(j):
        if time.time()-t<budget:one(j)
    with ThreadPoolExecutor(threads) as ex:list(ex.map(f,jobs))
def census():
    """All 13,785 listed games with all-time and 30-day totals and monthly / daily player series."""
    P={}
    for x in J(os.path.join(CEN,'directory.json'))['games']:
        P[x['team']['slug']+'/'+x['game']['slug']]=dict(name=' '.join(x['game']['name'].split()),studio=x['team']['slug'],studio_name=' '.join(x['team']['name'].split()),released=(x['released'] or '')[:10])
    for r in('all','30d'):
        for f in sorted(glob.glob(os.path.join(CEN,f'rank_{r}_p*.json'))):
            for e in J(f)['games']:
                k=e['team']['slug']+'/'+e['game']['slug']
                if k in P:P[k][r]=dict(p=e['players'],b=e['bets'],t=e['turnoverUsd'],trend=e['trend'],rank=e['rank'])
    return P
def sample_order(P,seed=20261225):
    """Random order of games inside each release month: any prefix is a fair sample of that month."""
    M={}
    for k,x in P.items():
        if x['released']:M.setdefault(x['released'][:7],[]).append(k)
    r=random.Random(seed)
    for m in sorted(M):M[m].sort();r.shuffle(M[m])
    return M
def existing():
    """Game detail answers already cached by anyone: key -> path."""
    S={}
    for f in os.listdir(os.path.join(CAT,'cache')):
        if f.startswith('g_') and f.endswith('_all.json'):S[f[2:-9].replace('__','/',1)]=os.path.join(CAT,'cache',f)
    for f in os.listdir(os.path.join(CAT,'cache-studios')):
        if f.startswith('games%2F'):S.setdefault(urllib.parse.unquote(f)[6:].split('?')[0],os.path.join(CAT,'cache-studios',f))
    for f in os.listdir(CEN):
        if f.startswith('d_'):S.setdefault(f[2:-5].replace('__','/',1),os.path.join(CEN,f))
    return S
def fair_sample():
    """Games drawn at random by earlier studies (uniform inside a release month)."""
    import sys;S=set()
    d=J(os.path.join(CAT,'cache','directory_live.json'))['games'];key=lambda x:x['team']['slug']+'/'+x['game']['slug']
    S|={key(x) for x in random.Random(20261225).sample(sorted(d,key=key),600)};B600=set(S)
    d=J(os.path.join(CAT,'cache-studios','directory.json'))
    R={}
    for g in d['games']:
        m=(g.get('released') or '')[:7]
        if '2025-09'<=m<='2026-12':R.setdefault(m,[]).append(f"games/{key(g)}?range=all")
    rnd=random.Random(1)
    for m in sorted(R):
        l=sorted(R[m]);rnd.shuffle(l);S|={u[6:].split('?')[0] for u in l[:90]}
    return S,B600
