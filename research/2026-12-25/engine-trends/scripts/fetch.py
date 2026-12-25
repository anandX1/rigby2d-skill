"""Step 4. Fetch missing official game answers, ONE request at a time with a pause. python fetch.py list.txt"""
import json,os,sys,time,urllib.request,urllib.error
H=os.path.dirname(os.path.abspath(__file__));G=os.path.join(H,'..','cache','games');I='https://stake-engine.com/api/insights/games/'
n=0
for k in open(sys.argv[1],encoding='utf8').read().split('\n'):
    if not k:continue
    p=os.path.join(G,k.replace('/','__')+'.json')
    if os.path.exists(p):continue
    for t in range(4):
        try:
            o=json.loads(urllib.request.urlopen(urllib.request.Request(I+k+'?range=30d',headers={'User-Agent':'slot-category-study/1.0'}),timeout=30).read());break
        except urllib.error.HTTPError as e:
            if e.code==404:o={'_404':True};break
            print(e.code,k,flush=True);time.sleep(15*(t+1))
        except Exception as e:time.sleep(5*(t+1))
    else:continue
    json.dump(o,open(p,'w',encoding='utf8'),ensure_ascii=False);n+=1
    if n%100==0:print(n,flush=True)
    time.sleep(.6)
print('done',n)
