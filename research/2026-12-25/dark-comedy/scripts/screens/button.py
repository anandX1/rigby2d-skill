"""python -I button.py <id> <d|p> <x> <y> [from] [to] : on every losing clip, when does the middle of the spin button go back to its resting look (seconds after the press)."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image
from strip import press,R
g,s,x,y=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); a=float(sys.argv[5]) if len(sys.argv)>5 else .3; b=float(sys.argv[6]) if len(sys.argv)>6 else 4.6
F=os.path.join(R,g,'screens',s,'frames'); out=[]
for c in sorted(os.listdir(F)):
    if not(c.startswith('spin_') and c.endswith('lose')): continue
    p,ev=press(g,s,c); fs=sorted((int(f[:-4])/1000-p,f) for f in os.listdir(os.path.join(F,c)) if f.endswith('.jpg')); fs=[q for q in fs if a<=q[0]<=b]
    if len(fs)<8: continue
    v=np.array([np.asarray(Image.open(os.path.join(F,c,f)).convert('L').crop((x-7,y-7,x+7,y+7)),float).mean() for _,f in fs]); end=np.median(v[-4:]); d=abs(v-end); m=d.max()
    if m<25: out.append((c[5:7],None)); continue
    k=np.nonzero(d>m*.5)[0][-1]; out.append((c[5:7],round(fs[min(k+1,len(fs)-1)][0],2)))
t=[q for _,q in out if q]; print(g.split('__')[1],s,'n',len(t),'min %.2f median %.2f max %.2f'%(min(t),np.median(t),max(t)) if t else 'no change seen',out,flush=True)
