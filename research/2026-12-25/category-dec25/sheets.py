"""Blind tagging sheets: cover + name + description only, no player numbers. python -X utf8 sheets.py <thumbdir> [seconds]"""
import json,os,random,sys,time,io,urllib.request
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont
import fetch
T=sys.argv[1];os.makedirs(T,exist_ok=True);budget=float(sys.argv[2]) if len(sys.argv)>2 else 80;t0=time.time()
s,top=fetch.frame();ks=sorted(set(s+top));random.Random(7).shuffle(ks)
def rd(k):return json.load(open(os.path.join(fetch.C,fetch.fn(k,'all')),encoding='utf8'))
idx=[]
for i,k in enumerate(ks):
    d=rd(k);m=d.get('media') or []
    a=next((x['asset'] for x in m if 'tile-3:4' in x['tags'] and 'video' not in x['mime']),None) or next((x['asset'] for x in m if 'ratio:3:4' in x['tags'] and 'video' not in x['mime']),None) or (d.get('game') or {}).get('image')
    p=d.get('profile') or {}
    idx.append({'id':i,'key':k,'name':(d.get('game') or {}).get('name',k),'desc':' '.join(((p.get('tagline') or '')+' | '+(p.get('description') or '')).split())[:220].strip(' |'),'asset':a})
json.dump(idx,open(os.path.join(fetch.C,'blind_index.json'),'w',encoding='utf8'),ensure_ascii=False)
def one(x):
    return  # covers: studio.engine.io robots.txt disallows AI crawlers. Do not re-enable.
    p=os.path.join(T,f"{x['id']}.png")
    if os.path.exists(p) or not x['asset'] or time.time()-t0>budget:return
    for k in range(3):
        try:
            b=urllib.request.urlopen(urllib.request.Request('https://studio.engine.io/api/asset/image/'+x['asset'],headers={'User-Agent':'Mozilla/5.0'}),timeout=25).read()
            Image.open(io.BytesIO(b)).convert('RGB').resize((192,256)).save(p);break
        except Exception:time.sleep(2*(k+1))
with ThreadPoolExecutor(4) as ex:list(ex.map(one,idx))
have=sum(os.path.exists(os.path.join(T,f"{x['id']}.png")) for x in idx)
print(len(idx),'games,',have,'covers')
if have>=len(idx)-5 or os.environ.get('FORCE'):
    f=ImageFont.truetype('arial.ttf',17)
    for n in range(0,len(idx),48):
        S=Image.new('RGB',(8*196,6*282),'black');d=ImageDraw.Draw(S)
        for j,x in enumerate(idx[n:n+48]):
            X,Y=j%8*196,j//8*282
            p=os.path.join(T,f"{x['id']}.png")
            if os.path.exists(p):S.paste(Image.open(p),(X,Y))
            d.text((X+2,Y+258),f"{x['id']} {x['name']}"[:22],font=f,fill='white')
        S.save(os.path.join(T,f'sheet_{n//48:02d}.png'))
    print('sheets',(len(idx)+47)//48)
