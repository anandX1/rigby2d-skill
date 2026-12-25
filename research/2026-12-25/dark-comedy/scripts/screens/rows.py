"""python -I rows.py out.jpg n tilew  id|shape|label|t0|t1  id|shape|label|t0|t1 ...  -> one row (or more) of evenly spaced frames per clip, times in seconds after the press.
label may be 'lose' / 'small' / 'big' (picked from the clip names: a losing spin, the lowest win above 1x, the highest win). t1 may be 'end'. n may be 12x2 = two rows of 12."""
import sys,os,glob
from PIL import Image,ImageDraw
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from strip import press,R
def clips(id_,s): return sorted(x for x in os.listdir(os.path.join(R,id_,'screens',s,'frames')))
def val(x):
    try: return float(x.split('_x')[1].rstrip('b').replace('p','.'))
    except Exception: return None
def pick(id_,s,l):
    c=[x for x in clips(id_,s) if x.startswith('spin_')]
    if l=='lose': r=[x for x in c if 'lose' in x]; return r[len(r)//2] if r else None
    w=sorted([x for x in c if val(x) is not None],key=val)
    if l=='small': g=[x for x in w if val(x)>1]; return (g or w or [None])[0]
    if l=='big': return (w or [None])[-1]
    return l
def frames(id_,s,l):
    p,ev=press(id_,s,l); fs=sorted(glob.glob(os.path.join(R,id_,'screens',s,'frames',l,'*.jpg'))); return p,ev,fs,[int(os.path.basename(f)[:-4])/1000-p for f in fs]
if __name__=='__main__':
    out,n,w=sys.argv[1],sys.argv[2],int(sys.argv[3]); n,rep=(map(int,n.split('x')) if 'x' in n else (int(n),1)); rows=[]
    for a in sys.argv[4:]:
        id_,s,l,t0,t1=a.split('|'); l=pick(id_,s,l)
        if not l: print('none',a); continue
        p,ev,fs,ts=frames(id_,s,l)
        if not fs: print('empty',a); continue
        a0,b0=float(t0),(ts[-1] if t1=='end' else min(float(t1),ts[-1])); im=Image.open(fs[0]); h=int(w*im.height/im.width)
        print(id_,s,l,len(fs),'frames',[e for e in ev if e[1] in('play','req')][:6])
        N=n*rep; R_=[]
        for i in range(N):
            t=a0+(b0-a0)*i/(N-1); k=max([j for j in range(len(ts)) if ts[j]<=t+1e-6] or [0]); R_.append((t,fs[k]))
        for r in range(rep): rows.append((id_.split('__')[1]+' '+l,h,R_[r*n:(r+1)*n]))
    S=Image.new('RGB',(n*w,sum(r[1] for r in rows))); D=ImageDraw.Draw(S); y=0
    for name,h,q in rows:
        for i,(t,f) in enumerate(q):
            S.paste(Image.open(f).convert('RGB').resize((w,h)),(i*w,y)); tx=(name+' ' if i==0 else '')+f'{t:.2f}'; D.rectangle([i*w,y,i*w+6*len(tx)+4,y+11],fill=(0,0,0)); D.text((i*w+2,y),tx,fill=(255,255,0))
        y+=h
    S.save(out,quality=84); print(out,S.size)
