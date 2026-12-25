from analyse import *
import io,urllib.request
from PIL import Image,ImageDraw
MD=json.load(open('F:/stake/studio/library/maths/atlas/data/modes.json',encoding='utf8'))
q=[(e,adj(e)) for e in P[:1200] if e['players']>=3000 and age(e)>=21 and e['k'] in D];q=sorted([x for x in q if x[1]],key=lambda x:-x[1][0])
def f(g):
    v=[MD[e['k']]['modes'] for e,a in g if MD.get(e['k']) and MD[e['k']]['modes']]
    n=len(v);c=lambda t:round(sum(t(m) for m in v)/n,2)
    return dict(n=n,med_modes=st.median(len(m) for m in v),ante_2to30=c(lambda m:any(1<x['cost']<=30 for x in m)),buy_75to150=c(lambda m:any(75<=x['cost']<=150 for x in m)),over_150=c(lambda m:any(150<x['cost'] for x in m)),over_500=c(lambda m:any(x['cost']>500 for x in m)))
print('best 10',f(q[:10]));print('best 30',f(q[:30]));print('rest',f(q[30:]))
S30=Image.new('RGB',(6*304,2*424),'black');d=ImageDraw.Draw(S30)
for i,(e,a) in enumerate(q[:11]):
    k=e['k'];fn=p('covers/'+k.replace('/','__')+'.jpg')
    if not os.path.exists(fn):
        x=D[k];asset=next((m['asset'] for m in x.get('media') or [] if 'tile-3:4' in m['tags'] and 'video' not in m['mime']),x.get('image'))
        b=urllib.request.urlopen(urllib.request.Request('https://studio.engine.io/api/asset/image/'+asset,headers={'User-Agent':'slot-study/1.0'}),timeout=25).read()
        Image.open(io.BytesIO(b)).convert('RGB').resize((300,400)).save(fn);time.sleep(.3)
    S30.paste(Image.open(fn),(i%6*304,i//6*424));d.text((i%6*304+4,i//6*424+406),e['name'],fill='white')
S30.save(p('best10.jpg'))
