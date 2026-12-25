"""Prices and base-game odds from circus.fyi PUBLIC demo pages (never /api/): 2 at a time, 1 s pause each. python -X utf8 fetch_modes.py [seconds]"""
import sys,re,html,random
from common import *
OUT=os.path.join(C,'modes_new.json');O=J(OUT) if os.path.exists(OUT) else {}
A={k:v for k,v in J(os.path.join(ATL,'modes.json')).items() if v and v.get('modes')}
def num(s):
    m=re.match(r'([\d,.]+)\s*([kKM]?)',s);return float(m[1].replace(',',''))*{'':1,'k':1e3,'K':1e3,'M':1e6}[m[2]]
def parse(s):
    t=re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S);t=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',t)))
    i=t.find('In profit');j=t.find('Cheapest route');j=j if j>0 else t.find('Odds explorer');b=t[i+9:j]
    M=[{'mode':m[0].strip(),'cost':num(m[1]),'rtp':float(m[2]),'max':num(m[3]),'max_one_in':num(m[4]),'profit':float(m[5])} for m in re.findall(r'([^%]*?) ([\d.,]+[kM]?)× · RTP ([\d.]+)% ([\d.,]+[kM]?)× 1 in ([\d.,]+[kM]?) ([\d.]+)%',b)]
    z=re.search(r'Pays nothing ([\d.]+)%',t);return {'modes':M,'zero':float(z[1]) if z else None}
def one(k):
    s=raw('https://www.circus.fyi/casinos/demo/'+k);time.sleep(1)
    if s is None:return
    O[k]={'modes':[],'zero':None,'_404':True} if s=='404' else parse(s)
if __name__=='__main__':
    P=census();want=J(os.path.join(C,'model_sample.json'));r=random.Random(7)
    # only pages in the site's own sitemap (demo_list.json); fair sample released 1 Sep - 10 Dec 2026 first, then every 1,000+ player game
    D=set(J(os.path.join(C,'demo_list.json')))
    w=[k for k in want if '2026-09-01'<=P[k]['released']<='2026-12-10' and P[k]['all']['p']>=100];r.shuffle(w)
    big=sorted((k for k,x in P.items() if x['all']['p']>=1000 and x['released']<='2026-12-14'),key=lambda k:-P[k]['all']['p'])
    todo=[k for k in dict.fromkeys(w+big) if k in D and k not in A and k not in O];print('todo',len(todo),'sample',len(w),'1000+',sum(k in D for k in big),flush=True)
    b=float(sys.argv[1]) if len(sys.argv)>1 else 80;t=time.time()
    for i in range(0,len(todo),40):
        if time.time()-t>b:break
        run(todo[i:i+40],one,60,2);save(OUT,O)
    print('have',len(O),'empty',sum(not v['modes'] for v in O.values()))
