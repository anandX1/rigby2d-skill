"""Resumable, one request at a time, with a pause. python -X utf8 fetch.py all|30d [seconds] [keysfile]"""
import json,os,sys,time,urllib.request,urllib.error
H=os.path.dirname(os.path.abspath(__file__));C=os.path.join(H,'../cache');R=os.path.join(H,'../../');I='https://stake-engine.com/api/insights/'
rng=sys.argv[1];budget=float(sys.argv[2]) if len(sys.argv)>2 else 80
keys=json.load(open(sys.argv[3] if len(sys.argv)>3 else os.path.join(C,'cands.json')))
def cached(k,r):
    a=k.replace('/','__')
    for p in([f'{C}/a_{a}.json',f'{R}dark-comedy/cache/census/d_{a}.json',f'{R}category-dec25/cache/g_{a}_all.json',f"{R}category-dec25/cache-studios/games%2F{k.replace('/','%2F')}%3Frange%3Dall.json"] if r=='all' else [f'{C}/m_{a}.json',f'{R}category-dec25/cache/g_{a}_30d.json']):
        if os.path.exists(p):return p
if __name__=='__main__':
    t=time.time();todo=[k for k in keys if not cached(k,rng)];n=0
    for k in todo:
        if time.time()-t>budget:break
        p=f"{C}/{'a' if rng=='all' else 'm'}_{k.replace('/','__')}.json"
        try:o=json.loads(urllib.request.urlopen(urllib.request.Request(f'{I}games/{k}?range={rng}',headers={'User-Agent':'slot-category-study/1.0'}),timeout=20).read())
        except urllib.error.HTTPError as e:
            if e.code==404:o={'_404':True}
            else:print(e.code,k);time.sleep(8);continue
        except Exception as e:print('err',k,str(e)[:60]);time.sleep(4);continue
        json.dump(o,open(p+'.tmp','w',encoding='utf8'),ensure_ascii=False);os.replace(p+'.tmp',p);n+=1;time.sleep(.5)
    print('did',n,'left',len(todo)-n)
