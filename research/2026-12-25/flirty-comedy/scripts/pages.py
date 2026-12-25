"""Reads the public demo info page (text only, no pictures, one at a time, 2 s pause): modes, price, share of rounds that pay nothing / end in profit, and where the game is listed (Stake, Stake US)."""
import json,os,re,sys,time,urllib.request
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H)
from classes import K,M
P=os.path.join(H,'../cache/pages.json');D=json.load(open(P,encoding='utf8')) if os.path.exists(P) else {}
order=[k for c in('A','V','D') for k in K if K[k]==c]+sorted([k for k in K if K[k] in 'BC'],key=lambda k:-M[k]['p'])[:70]
extra=os.path.join(H,'pages_extra.txt')
if os.path.exists(extra):order+=[l.strip() for l in open(extra) if l.strip()]
t0=time.time();B=float(sys.argv[1]) if len(sys.argv)>1 else 75
todo=[k for k in order if k not in D]
for k in todo:
    if time.time()-t0>B:break
    try:x=urllib.request.urlopen(urllib.request.Request('https://www.circus.fyi/casinos/demo/'+k,headers={'User-Agent':'slot-category-study/1.0'}),timeout=25).read().decode('utf8','replace')
    except Exception as e:D[k]={'err':str(e)[:60]};time.sleep(2);continue
    t=re.sub(r'<script.*?</script>|<style.*?</style>','',x,flags=re.S);t=re.sub(r'<[^>]+>','|',t).replace('&amp;','&').replace('&#x27;',"'");t=re.sub(r'(\|\s*)+','|',t)
    av=re.search(r'is available at ([^.|]+)',t);ways=re.search(r'Every way to play\|(.*?)\|Cheapest route',t,re.S) or re.search(r'Every way to play\|(.*?)\|At a glance',t,re.S)
    z=re.search(r'Pays nothing\|([\d.]+)%',t);i=re.search(r'In profit\|([\d.]+)%',t);r=re.search(r'\|RTP\|([\d.]+)%',t)
    D[k]=dict(av=av.group(1) if av else None,rtp=r and r.group(1),nothing=z and z.group(1),profit=i and i.group(1),ways=ways.group(1)[:900] if ways else None,about=(re.search(r'\|('+re.escape(M[k]['name'][:12])+r'[^|]{60,900})\|Every way',t,re.I) or [None,None])[1])
    time.sleep(2)
json.dump(D,open(P,'w',encoding='utf8'),ensure_ascii=False);print('have',len(D),'left',sum(k not in D for k in order))
