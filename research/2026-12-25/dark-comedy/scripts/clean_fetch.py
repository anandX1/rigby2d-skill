"""Fetch for 14-WHY-CLEAN-GAMES-WORKED. Official public Insights API, at most 2 at once, only what no cache holds yet; new answers go to cache/clean. python -X utf8 clean_fetch.py"""
import sys,time,urllib.request,urllib.error
from concurrent.futures import ThreadPoolExecutor
from clean_lib import *
C=os.path.join(R,'cache','clean');os.makedirs(C,exist_ok=True);I='https://stake-engine.com/api/insights/'
def paths(u):
    """Places where an answer may already be saved, best first."""
    if u.startswith('games/'):
        k,r=u[6:].split('?range=');f=k.replace('/','__')
        p=[f'cache/clean/g_{f}_{r}.json',f'cache/why/games__{f}_range-{r}.json',f'cache/stats/g_{f}_{r}.json',f'../category-dec25/cache/g_{f}_{r}.json']
    else:
        k,r=u[11:].split('?range=');p=[f'cache/clean/p_{k}_{r}.json',f'cache/why/publishers__{k}_range-{r}.json']+([f'cache/audit/pub_{k}.json'] if r=='30d' else [])
    return [os.path.join(R,x) for x in p]
def cached(u):
    for p in paths(u):
        if os.path.exists(p):
            try:return json.load(open(p,encoding='utf8'))
            except Exception:continue
def get(u):
    o=cached(u)
    if o is not None:return o
    p=paths(u)[0]
    for k in range(3):
        try:o=json.loads(urllib.request.urlopen(urllib.request.Request(I+u,headers={'User-Agent':'slot-category-study/1.0'}),timeout=30).read());break
        except urllib.error.HTTPError as e:
            if e.code==404:o={'_404':True};break
            time.sleep(5*(k+1))
        except Exception:time.sleep(3*(k+1))
    else:return None
    json.dump(o,open(p+'.tmp','w',encoding='utf8'),ensure_ascii=False);os.replace(p+'.tmp',p);time.sleep(.4);return o
def run(U,budget=70):
    t=time.time();todo=[u for u in U if cached(u) is None]
    def one(u):
        if time.time()-t<budget:get(u)
    with ThreadPoolExecutor(2) as ex:list(ex.map(one,todo))
    print('asked',len(todo),'left',sum(cached(u) is None for u in todo),'of',len(U),round(time.time()-t),'s')
STU=sorted({k.split('/')[0] for k in WIN})
if __name__=='__main__':run([f'games/{k}?range=90d' for k in WIN]+[f'publishers/{p}?range=30d' for p in STU])
