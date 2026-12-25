"""Download 3:4 covers of the sample (study only, stays in cache-look) and build shuffled, number-only contact sheets."""
import io,random,time,urllib.request
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw
from fetch import *
S=load('sample.json');D=load('details.json')
os.makedirs(p('covers'),exist_ok=True)
def one(e):
    k=e['k'];f=p('covers/'+k.replace('/','__')+'.jpg')
    if os.path.exists(f):return 1
    if time.time()-T>70:return 0
    d=D.get(k) or {}
    a=next((m['asset'] for m in d.get('media') or [] if 'tile-3:4' in m['tags'] and 'video' not in m['mime']),d.get('image'))
    for t in range(3):
        try:
            b=urllib.request.urlopen(urllib.request.Request('https://studio.engine.io/api/asset/image/'+a,headers={'User-Agent':'slot-study/1.0'}),timeout=25).read()
            Image.open(io.BytesIO(b)).convert('RGB').resize((300,400)).save(f,quality=88);time.sleep(.25);return 1
        except Exception as ex_:
            err=str(ex_);time.sleep(3*(t+1))
    print(k,err);return 0
with ThreadPoolExecutor(4) as ex:R=list(ex.map(one,S))
print(sum(R),'of',len(S))
O=list(S);random.Random(7).shuffle(O)
save('blind_order.json',[e['k'] for e in O])
for n in range(10):
    Sh=Image.new('RGB',(6*304,4*424),(40,40,40));d=ImageDraw.Draw(Sh)
    for i,e in enumerate(O[n*24:n*24+24]):
        x,y=i%6*304,i//6*424;f=p('covers/'+e['k'].replace('/','__')+'.jpg')
        if os.path.exists(f):Sh.paste(Image.open(f),(x+2,y+2))
        d.text((x+6,y+408),f'#{n*24+i+1}',fill='white')
    Sh.save(p(f'sheet{n+1:02}.jpg'),quality=88)
