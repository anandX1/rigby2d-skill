"""python -I strip.py <id> <d|p> <label> [n=20] [t0 t1] [cols] -> one sheet of evenly spaced frames with times (seconds since the press) for eye checks"""
import sys,os,glob,json
from PIL import Image,ImageDraw
R=r'C:\Users\hp\AppData\Local\Temp\claude\s\153534786327\scratchpad\work'; T=os.environ.get('TMP','.')
def press(id_,s,label):
    d=os.path.join(R,id_,'screens',s); t0=float(open(os.path.join(d,'frames',label,'t0.txt')).read()); p=None; ev=[]
    L=[json.loads(x) for x in open(os.path.join(d,'log.jsonl'),encoding='utf8')]
    for e in L:
        if e['t']>=t0-.01:
            if e['k']=='stop' and e['t']>t0: break
            if e['k'] in('press','click','key') and p is None: p=e['t']-t0
            ev.append((round(e['t']-t0-(p or 0),2),e['k'],e.get('u',''),e.get('pm','')))
    return (p or 0),ev
if __name__=='__main__':
    id_,s,label=sys.argv[1:4]; n=int(sys.argv[4]) if len(sys.argv)>4 else 20
    p,ev=press(id_,s,label); print([e for e in ev if e[1]!='rec'])
    fs=sorted(glob.glob(os.path.join(R,id_,'screens',s,'frames',label,'*.jpg'))); ts=[int(os.path.basename(f)[:-4])/1000-p for f in fs]
    a=float(sys.argv[5]) if len(sys.argv)>6 else 0; b=float(sys.argv[6]) if len(sys.argv)>6 else ts[-1]
    cols=int(sys.argv[7]) if len(sys.argv)>7 else (5 if s=='d' else 10)
    w=300 if s=='d' else 150; ims=[]
    for i in range(n):
        t=a+(b-a)*i/(n-1); k=max([j for j in range(len(ts)) if ts[j]<=t+1e-6] or [0]); ims.append((t,ts[k],fs[k]))
    im=Image.open(ims[0][2]); h=int(w*im.height/im.width); rows=(n+cols-1)//cols; S=Image.new('RGB',(cols*w,rows*h)); D=ImageDraw.Draw(S)
    for i,(t,tt,f) in enumerate(ims):
        x,y=i%cols*w,i//cols*h; S.paste(Image.open(f).convert('RGB').resize((w,h)),(x,y)); D.rectangle([x,y,x+46,y+11],fill=(0,0,0)); D.text((x+2,y),f'{t:.2f}',fill=(255,255,0))
    o=os.path.join(T,'strip.jpg'); S.save(o,quality=85); print(o,len(fs),'frames')
