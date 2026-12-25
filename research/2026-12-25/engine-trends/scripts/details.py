"""Step 3. Collect every cached official game answer into one light file: details.jsonl (facts + public description). No network."""
import json,os,urllib.parse
H=os.path.dirname(os.path.abspath(__file__));CA=os.path.join(H,'..','cache');CAT='F:/stake/docs/research/category-dec25/';DC='F:/stake/docs/research/dark-comedy/cache/'
O={}
def put(k,o):
    if not o or o.get('_404') or k in O:return
    pr=o.get('profile') or {};O[k]=dict(k=k,facts=o.get('facts'),prof={a:b for a,b in pr.items() if b and a not in('hero','heroBlurhash','backdrop','blurhash')})
def J(p):
    try:return json.load(open(p,encoding='utf8'))
    except Exception:return None
for f in os.listdir(CAT+'cache'):
    if f.startswith('g_') and f.endswith('_all.json'):put(f[2:-9].replace('__','/',1),J(CAT+'cache/'+f))
print(len(O),flush=True)
for f in os.listdir(CAT+'cache-studios'):
    if f.startswith('games%2F'):put(urllib.parse.unquote(f)[6:].split('?')[0],J(CAT+'cache-studios/'+f))
print(len(O),flush=True)
for f in os.listdir(DC+'census'):
    if f.startswith('d_'):put(f[2:-5].replace('__','/',1),J(DC+'census/'+f))
print(len(O),flush=True)
for f in os.listdir(DC+'stats'):
    if f.startswith('g_'):put(f[2:].rsplit('_',1)[0].replace('__','/',1),J(DC+'stats/'+f))
if os.path.isdir(os.path.join(CA,'games')):
    for f in os.listdir(os.path.join(CA,'games')):put(f[:-5].replace('__','/',1),J(os.path.join(CA,'games',f)))
with open(os.path.join(CA,'details.jsonl'),'w',encoding='utf8') as g:
    for x in O.values():g.write(json.dumps(x,ensure_ascii=False,separators=(',',':'))+'\n')
print('total',len(O))
