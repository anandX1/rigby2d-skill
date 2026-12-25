"""Resumable fetch. python -X utf8 fetch.py [seconds]  -- public Engine Insights API, cached in cache/."""
import json,os,random,sys,time,urllib.request,urllib.error
from concurrent.futures import ThreadPoolExecutor
H=os.path.dirname(os.path.abspath(__file__));C=os.path.join(H,'cache');I='https://stake-engine.com/api/insights/'
SEED=20261225;N=600
def get(u,name):
    p=os.path.join(C,name)
    if os.path.exists(p):return json.load(open(p,encoding='utf8'))
    for k in range(4):
        try:
            o=json.loads(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'slot-category-study/1.0'}),timeout=30).read());break
        except urllib.error.HTTPError as e:
            if e.code==404:o={'_404':True};break
            time.sleep(5*(k+1))
        except Exception:time.sleep(3*(k+1))
    else:return None
    json.dump(o,open(p+'.tmp','w',encoding='utf8'),ensure_ascii=False);os.replace(p+'.tmp',p);time.sleep(.3);return o
def key(x):return x['team']['slug']+'/'+x['game']['slug']
def frame():
    d=get(I+'directory','directory_live.json')['games']
    d=sorted(d,key=key)
    sample=[key(x) for x in random.Random(SEED).sample(d,N)]
    top=[]
    for p in(1,2):
        top+=[key(x) for x in get(f'{I}rankings?type=games&category=players&range=30d&page={p}',f'top30_p{p}.json')['games']]
    return sample,top
def fn(k,r):return f"g_{k.replace('/','__')}_{r}.json"
if __name__=='__main__':
    budget=float(sys.argv[1]) if len(sys.argv)>1 else 80;t=time.time();s,top=frame()
    todo=[(k,r) for k in dict.fromkeys(s+top) for r in('all','30d') if not os.path.exists(os.path.join(C,fn(k,r)))]
    def one(a):
        if time.time()-t<budget:get(f'{I}games/{a[0]}?range={a[1]}',fn(*a))
    with ThreadPoolExecutor(4) as ex:list(ex.map(one,todo))
    left=sum(not os.path.exists(os.path.join(C,fn(*a))) for a in todo);print('did',len(todo)-left,'left',left,'of',len(todo))
