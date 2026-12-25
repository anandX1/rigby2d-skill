"""python -X utf8 fetch.py rank | sample | details N   (public Insights API, resumable, 4 parallel)"""
import os,sys,json,time,random,urllib.request,urllib.error
from concurrent.futures import ThreadPoolExecutor
C=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','cache-look');I='https://stake-engine.com/api/insights/'
def get(u):
    for k in range(4):
        try:return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'slot-study/1.0'}),timeout=25))
        except urllib.error.HTTPError as e:
            if e.code==404:return None
            time.sleep(6*(k+1))
        except Exception:time.sleep(3*(k+1))
def p(n):return os.path.join(C,n)
def load(n,d=None):return json.load(open(p(n),encoding='utf8')) if os.path.exists(p(n)) else d
def save(n,o):json.dump(o,open(p(n),'w',encoding='utf8'),ensure_ascii=False)
T=time.time()
def rank():
    R=load('rank30.json',{})
    n=1
    while time.time()-T<75:
        todo=[i for i in range(1,137) if str(i) not in R][:8]
        if not todo:break
        with ThreadPoolExecutor(4) as ex:
            for i,r in zip(todo,ex.map(lambda i:get(f'{I}rankings?type=games&category=players&range=30d&page={i}'),todo)):
                if r:R[str(i)]=[{'k':e['team']['slug']+'/'+e['game']['slug'],'name':e['game']['name'],'studio':e['team']['name'],'rank':e['rank'],'players':e['players'],'bets':e['bets'],'usd':e['turnoverUsd']} for e in r['games']]
        time.sleep(.4)
    save('rank30.json',R);print(len(R),'pages',sum(map(len,R.values())))
def pop():
    R=load('rank30.json');D={x['team']['slug']+'/'+x['game']['slug']:x.get('released') for x in load('directory.json')['games']}
    L=[dict(e,released=D.get(e['k'])) for i in sorted(R,key=int) for e in R[i]]
    seen=set();return [e for e in L if not (e['k'] in seen or seen.add(e['k']))]
def sample():
    L=pop();top=L[:120];rest=[e for e in L[120:] if e['released'] and e['released']<='2026-12-09']
    rnd=random.Random(20261225)
    mid=rnd.sample([e for e in rest if e['rank']<=1500],60);low=rnd.sample([e for e in rest if e['rank']>1500],60)
    save('sample.json',[dict(e,group=g) for g,l in(('top',top),('mid',mid),('low',low)) for e in l])
    print(len(L),len(top),len(rest),sum(e['rank']<=1500 for e in rest))
def details(N):
    L=pop();S=load('sample.json');O=load('details.json',{})
    K=[e['k'] for e in S]+[e['k'] for e in L[:int(N)]]
    K=list(dict.fromkeys(K));todo=[k for k in K if k not in O]
    def one(k):
        if time.time()-T>70:return k,0
        a=get(f'{I}games/{k}?range=30d');time.sleep(.25)
        if not a:return k,None
        return k,{'facts':a.get('facts'),'tot':a['totals'],'days':a['series'],'desc':(a.get('profile') or {}).get('description'),'tag':(a.get('profile') or {}).get('tagline'),'media':a.get('media'),'image':a['game'].get('image')}
    with ThreadPoolExecutor(4) as ex:
        for k,v in ex.map(one,todo):
            if v!=0:O[k]=v
    save('details.json',O);print(len(O),'of',len(K))
if __name__=='__main__':
    f=sys.argv[1];globals()[f](*sys.argv[2:])
