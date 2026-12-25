"""python -I measure.py <id> [d|p] : numbers from the frames in the working folder (or, once filed, from the kept copies).
games.json holds, per game and shape, the board and mascot boxes read off the rest picture by eye.
Prints one json line per clip. Times are seconds after the press; load-dependent, so the game's own frame rate is kept beside them."""
import sys,os,glob,json
import numpy as np, cv2
H=os.path.dirname(os.path.abspath(__file__)); R=os.environ.get('WORK',r'C:\Users\hp\AppData\Local\Temp\claude\s\153534786327\scratchpad\work')
sys.path.insert(0,H)
from strip import press
def load(d,w=640):
    fs=sorted(glob.glob(os.path.join(d,'*.jpg'))); ts=[int(os.path.basename(f)[:-4])/1000 for f in fs]; im=[]
    for f in fs:
        a=cv2.imdecode(np.fromfile(f,np.uint8),1); im.append(cv2.resize(a,(w,int(a.shape[0]*w/a.shape[1])),interpolation=cv2.INTER_AREA))
    return np.array(ts),im
def diffs(im): 
    g=[cv2.GaussianBlur(cv2.cvtColor(i,cv2.COLOR_BGR2GRAY),(3,3),0) for i in im]; return [cv2.absdiff(a,b) for a,b in zip(g,g[1:])]
def rest(id_,s,cfg):
    ts,im=load(os.path.join(R,id_,'screens',s,'frames','rest')); D=diffs(im); h,w=D[0].shape
    any_=np.zeros((h,w),np.uint8)
    for d in D: any_|=(d>14).astype(np.uint8)
    m=cv2.morphologyEx(any_,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); n,_,st,_=cv2.connectedComponentsWithStats(m); big=[st[i] for i in range(1,n) if st[i,4]>w*h*.0004]
    b=[int(v*w/cfg['wh'][0]) for v in cfg['board']]; bm=any_[b[1]:b[3],b[0]:b[2]]
    ev=[t for t,d in zip(ts[1:],D) if (d>14).mean()>.0003]; bev=[t for t,d in zip(ts[1:],D) if (d[b[1]:b[3],b[0]:b[2]]>14).mean()>.001]
    gap=lambda e:round(float(max(np.diff([ts[0]]+e+[ts[-1]])) if e else ts[-1]-ts[0]),2)
    return dict(clip='rest',secs=round(float(ts[-1]-ts[0]),1),moving_blobs=len(big),screen_moving=round(float(any_.mean()),3),board_moving=round(float(bm.mean()),3),longest_still_screen=gap(ev),longest_still_board=gap(bev),blobs=[[int(x*cfg['wh'][0]/w) for x in q[:4]] for q in sorted(big,key=lambda q:-q[4])[:12]])
def spin(id_,s,label,cfg):
    p,ev=press(id_,s,label); ts,im=load(os.path.join(R,id_,'screens',s,'frames',label)); ts=ts-p; D=diffs(im); w=D[0].shape[1]; k=w/cfg['wh'][0]
    x0,y0,x1,y1=[int(v*k) for v in cfg['board']]; c=cfg['cols']; out=[]; st=[]
    for i in range(c):
        a,b=x0+(x1-x0)*i//c,x0+(x1-x0)*(i+1)//c; e=np.array([d[y0:y1,a:b].mean() for d in D]); m=(ts[1:]>0)&(ts[1:]<cfg.get('win',5)); 
        pk=e[m].max() if m.any() else 0; q=ts[1:][m&(e>max(1.2,.30*pk))]; out.append(round(float(q[-1]),2) if len(q) else None); st.append(round(float(q[0]),2) if len(q) else None)
    rd=None
    if cfg.get('btn'):      # free again: the spin button looks as it did before the press, and stays so
        a0,b0,a1,b1=[int(v*k) for v in cfg['btn']]; g=[i[b0:b1,a0:a1].astype(np.float32) for i in im]; d0=np.array([np.abs(q-g[0]).mean() for q in g]); hi=d0[ts>.3].max() if (ts>.3).any() else 0
        off=[t for t,v in zip(ts,d0) if v>.35*hi and t>.05]; rd=round(float(off[-1]),2) if off and hi>6 and off[-1]<ts[-1]-.3 else None
    resp=[e[0] for e in ev if e[1]=='play']; er=[e[0] for e in ev if e[1]=='req' and e[2].startswith('end')]
    return dict(clip=label,n=len(im),start=st,stops=out,free_again=rd,response=resp[:1],end_round=er[:1])
def colours(id_,s,cfg):
    a=cv2.imdecode(np.fromfile(os.path.join(R,id_,'screens',s,'rest.png'),np.uint8),1); W,HH=cfg['wh']; a=cv2.resize(a,(W,HH)); lab=cv2.cvtColor((a/255).astype(np.float32),cv2.COLOR_BGR2LAB)
    x0,y0,x1,y1=cfg['board']; M=np.zeros((HH,W),bool); M[y0:y1,x0:x1]=1; O=~M
    for q in cfg.get('ui',[]): O[q[1]:q[3],q[0]:q[2]]=0
    bi,bo=lab[M].mean(0),lab[O].mean(0); small=cv2.resize(a,(160,int(160*HH/W))).reshape(-1,3).astype(np.float32)
    _,l,c=cv2.kmeans(small,5,None,(3,30,1),3,cv2.KMEANS_PP_CENTERS); o=np.argsort(-np.bincount(l.ravel(),minlength=5)); n=len(small)
    hsv=cv2.cvtColor(a,cv2.COLOR_BGR2HSV); ar=lambda b:round((b[2]-b[0])*(b[3]-b[1])/(W*HH),3) if b else 0
    return dict(clip='look',board_share=ar(cfg['board']),mascot_share=ar(cfg.get('mascot')),L_board=round(float(bi[0])),L_back=round(float(bo[0])),dE=round(float(np.linalg.norm(bi-bo))),sat=round(float(hsv[...,1].mean()/255),2),colours=['#%02x%02x%02x %d%%'%(int(c[i][2]),int(c[i][1]),int(c[i][0]),round(100*(l==i).sum()/n)) for i in o])
if __name__=='__main__':
    C=json.load(open(os.path.join(H,'games.json'),encoding='utf8')); id_=sys.argv[1]
    for s in (sys.argv[2:] or ['d','p']):
        cfg=C[id_].get(s)
        if not cfg: continue
        cfg={'wh':[1280,720] if s=='d' else [390,844],'cols':C[id_]['cols'],**cfg}
        F=os.path.join(R,id_,'screens',s,'frames'); lg=[json.loads(x) for x in open(os.path.join(R,id_,'screens',s,'log.jsonl'),encoding='utf8')]; fps={}; last=None
        for e in lg:
            if e['k']=='stop': last=e.get('fps')
            if e['k']=='named': fps[e['label']]=last
        def out(q): q['game_fps']=fps.get(q['clip']); print(json.dumps({'id':id_,'s':s,**q}),flush=True)
        try: out(colours(id_,s,cfg))
        except Exception as e: print('colours',repr(e)[:120],flush=True)
        if os.path.isdir(os.path.join(F,'rest')): out(rest(id_,s,cfg))
        cl=sorted(l for l in os.listdir(F) if l.startswith('spin_')); lose=[l for l in cl if 'lose' in l and len(os.listdir(os.path.join(F,l)))>25]
        lose=sorted(lose,key=lambda l:-(fps.get(l) or 0))[:4 if s=='d' else 2]
        for l in lose+([l for l in cl if 'lose' not in l] if s=='d' else []):
            try: out(spin(id_,s,l,cfg))
            except Exception as e: print(l,repr(e)[:120],flush=True)
