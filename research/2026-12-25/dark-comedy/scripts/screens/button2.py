"""python -I button2.py <id> <d|p> <x> <y> <half> [from] [to] : like button.py, but compares the whole button picture with its resting look."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image
from strip import press,R
g,s,x,y,h=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:6]); a=float(sys.argv[6]) if len(sys.argv)>6 else .3; b=float(sys.argv[7]) if len(sys.argv)>7 else 4.6
F=os.path.join(R,g,'screens',s,'frames'); out=[]
for c in sorted(os.listdir(F)):
    if not(c.startswith('spin_') and c.endswith('lose')): continue
    p,ev=press(g,s,c); fs=sorted((int(f[:-4])/1000-p,f) for f in os.listdir(os.path.join(F,c)) if f.endswith('.jpg')); fs=[q for q in fs if a<=q[0]<=b]
    if len(fs)<10: continue
    v=np.array([np.asarray(Image.open(os.path.join(F,c,f)).convert('L').crop((x-h,y-h,x+h,y+h)),float) for _,f in fs]); end=np.median(v[-5:],0); d=np.abs(v-end).mean((1,2)); m=np.median(d[:8])
    if m<6: out.append((c[5:7],None,round(float(m),1))); continue
    k=np.nonzero(d>m*.5)[0][-1]; out.append((c[5:7],round(fs[min(k+1,len(fs)-1)][0],2)))
t=[q[1] for q in out if q[1]]; print(g.split('__')[1],s,'n',len(t),'min %.2f median %.2f max %.2f'%(min(t),np.median(t),max(t)) if t else 'no change seen',out,flush=True)
