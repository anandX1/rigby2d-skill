"""10-MATHS-PROVEN: read the public files a free demo loads by itself (its page and scripts), without opening a browser. The addresses come from the demo's own load list (urls.txt).
No session id is sent. Study only. python -X utf8 mp_static.py <game__dir> [base url]"""
import sys,os,re,urllib.request,time
H=os.path.dirname(os.path.abspath(__file__));g=sys.argv[1];O=os.path.join(H,'../cache/maths/demo',g);os.makedirs(O+'/js',exist_ok=True)
def get(u):
    try:return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'slot-maths-study/1.0'}),timeout=60).read()
    except Exception as e:print('  no',u[:120],e);return None
B=sys.argv[2] if len(sys.argv)>2 else next((m[0] for l in open(O+'/urls.txt',encoding='utf8') for m in [re.search(r'https://[\w.-]+\.live\.engine\.io/[\w.-]+/v\d+/',l)] if m),None)
print(g,B);todo=[B];seen=set();n=0
while todo and n<60:
    u=todo.pop(0)
    if u in seen:continue
    seen.add(u);x=get(u);time.sleep(.4)
    if not x:continue
    s=x.decode('utf8','replace');n+=1;nm='index.html' if u==B else u[len(B):].split('?')[0].replace('/','_')
    open(f'{O}/js/s_{nm}','w',encoding='utf8').write(s);print(f'  {len(s):>9} {nm}')
    base=u.split('?')[0].rsplit('/',1)[0]+'/'
    for m in re.findall(r'(?:src|href)="([^"]+\.m?js[^"]*)"|import\(?\s*"([^"]+\.m?js)"|from\s*"([^"]+\.m?js)"|"(\.{1,2}/[\w./-]+\.m?js)"',s):
        v=next(y for y in m if y)
        if v.startswith('http') and not v.startswith(B):continue
        w=urllib.request.urljoin(base if not v.startswith('/') else B,v) if hasattr(urllib.request,'urljoin') else __import__('urllib.parse',fromlist=['x']).urljoin(base,v)
        if w.startswith(B) and w not in seen:todo.append(w)
