"""Rough feasibility check of three growing-board twists beside the plain doubling type. Natural random play, no weighting, not production maths.
python -X utf8 sim_grow.py double|towel|fence|wall [base rounds] [bonus rounds]     (each run under a minute once compiled)
Shared: groups of 5+ equal symbols touching by a side win and leave, symbols fall, new ones drop. Numbers in bets. Bonus price 100, 10 spins.
`c` = clumping: chance that a new symbol copies a neighbour (real games do this with reel strips); higher in the bonus."""
import sys,time,numpy as np
from numba import njit
W8=np.array([16.,15.,14.,13.,12.,11.,10.,9.]);V8=np.array([.5,.5,.6,.6,.8,1.,1.5,2.5])      # 8 symbols for the 7x7 boards: share, pay of a group of 5
W6=np.array([20.,18.5,17.5,16.,15.,13.]);V6=np.array([.5,.6,.7,.9,1.3,2.])                 # 6 symbols for the board that starts 5x5
S=np.array([0,0,0,0,0,1,1.3,1.8,2.5,3.5,5,7,10,15,22,32,45,60,80,100,150.])                # size factor, 20+ pays the last one
C8=np.cumsum(W8/W8.sum());C6=np.cumsum(W6/W6.sum())
CAP=25000.
LAD=np.array([2.,3.,4.,5.,6.,8.,50.])                                                     # fence: number for land of 1..7 reels
BN=np.array([1.,2.,3.,5.,10.,25.,100.]);BW=np.array([.46,.25,.14,.09,.045,.013,.002])      # wall: number found behind the wall and its chance
J=dict(cache=True)
@njit(**J)
def new(b,r,y,H,CW,c):
    if c>0 and np.random.random()<c:
        if r>0 and (y>=H-1 or np.random.random()<.5):return b[r-1,y]
        if y<H-1:return b[r,y+1]
    x=np.random.random()
    for i in range(len(CW)):
        if x<CW[i]:return i
    return len(CW)-1
@njit(**J)
def fill(b,R,H,CW,c):
    for r in range(R):
        for y in range(H-1,-1,-1):b[r,y]=new(b,r,y,H,CW,c)
@njit(**J)
def clusters(b,R,H,lab,n):
    lab[:]=0;c=0;st=np.empty(81,np.int64);cells=np.empty(81,np.int64);seen=np.zeros((9,9),np.int64)
    for r in range(R):
        for y in range(H):
            if seen[r,y]:continue
            s=b[r,y];t=1;st[0]=r*9+y;seen[r,y]=1;m=0
            while t:
                t-=1;q=st[t];cells[m]=q;m+=1;a=q//9;d=q%9
                for e in range(4):
                    i=a+(e==0)-(e==1);j=d+(e==2)-(e==3)
                    if 0<=i<R and 0<=j<H and not seen[i,j] and b[i,j]==s:seen[i,j]=1;st[t]=i*9+j;t+=1
            if m>=5:
                c+=1;n[c]=m
                for z in range(m):lab[cells[z]//9,cells[z]%9]=c
    return c
@njit(**J)
def drop(b,R,H,lab,CW,c):
    for r in range(R):
        w=H-1
        for y in range(H-1,-1,-1):
            if not lab[r,y]:b[r,w]=b[r,y];w-=1
        while w>=0:b[r,w]=new(b,r,w,H,CW,c);w-=1
# 0 PLAIN DOUBLING SQUARES, 7x7, for comparison. A win marks its squares, the next win there makes x2, then it doubles to x1024; a win pays x the sum of its numbers.
@njit(**J)
def double(bonus,k,a,CW,V,S,c):
    g=np.zeros((9,9));T=0.;acts=0;tum=0;big=0.;lab=np.zeros((9,9),np.int64);n=np.zeros(20,np.int64);b=np.zeros((9,9),np.int64)
    if bonus:g[:]=a
    for s in range(10 if bonus else 1):
        fill(b,7,7,CW,c)
        while True:
            m=clusters(b,7,7,lab,n)
            if not m:break
            tum+=1;M=np.zeros(20);sy=np.zeros(20,np.int64);did=0
            for r in range(7):
                for y in range(7):
                    q=lab[r,y]
                    if q:
                        sy[q]=b[r,y]
                        if g[r,y]>=2:M[q]+=g[r,y]
            for q in range(1,m+1):T+=k*V[sy[q]]*S[min(20,n[q])]*max(1.,M[q])
            for r in range(7):
                for y in range(7):
                    if lab[r,y]:
                        if g[r,y]>=1:did=1
                        g[r,y]=1. if g[r,y]==0 else min(1024.,2*g[r,y]);big=max(big,g[r,y])
            acts+=did
            if T>=CAP:return CAP,acts,big,tum
            drop(b,7,7,lab,CW,c)
    return T,acts,big,tum
# 1 SUNBED WAR, 7x7. He throws 1, 2, 3 or 5 towels as every spin starts (one a spin in the bonus, `a` on the first). A win touching a towel pays x the number of towels down, doubled for every full row of loungers, then its squares all get towels. Bonus: towels stay. All 49 = top win.
@njit(**J)
def towel(bonus,k,a,CW,V,S,c):
    g=np.zeros((9,9),np.int64);T=0.;acts=0;N=0;tum=0;lab=np.zeros((9,9),np.int64);n=np.zeros(20,np.int64);b=np.zeros((9,9),np.int64)
    for s in range(10 if bonus else 1):
        t=1 if bonus else 0
        if not bonus:
            x=np.random.random();t=1 if x<.6 else 2 if x<.85 else 3 if x<.97 else 5
        if bonus and s==0:t=int(a)
        while t and N<49:
            r=np.random.randint(0,7);y=np.random.randint(0,7)
            if not g[r,y]:g[r,y]=1;N+=1;t-=1
        fill(b,7,7,CW,c)
        while True:
            m=clusters(b,7,7,lab,n)
            if not m:break
            tum+=1;hit=np.zeros(20,np.int64);sy=np.zeros(20,np.int64);did=0;N0=N
            for y in range(7):
                f=1
                for r in range(7):f*=g[r,y]
                if f:N0*=2
            for r in range(7):
                for y in range(7):
                    if lab[r,y]:
                        sy[lab[r,y]]=b[r,y]
                        if g[r,y]:hit[lab[r,y]]=1
            for q in range(1,m+1):
                T+=k*V[sy[q]]*S[min(20,n[q])]*(max(1,N0) if hit[q] else 1)
                if hit[q]:did=1
            for r in range(7):
                for y in range(7):
                    if lab[r,y] and not g[r,y] and hit[lab[r,y]]:g[r,y]=1;N+=1
            acts+=did
            if N>=49 or T>=CAP:return CAP,acts,float(N),tum
            drop(b,7,7,lab,CW,c)
    return T,acts,float(N),tum
# 2 FENCE WAR, 7x7. The neighbour owns the left reel (now and then 2 or 3 when the spin starts). A win on his land pays x his number. A win that touches the reel at his fence makes him shove it one reel on and the number climbs the ladder. Bonus: the fence never goes back.
@njit(**J)
def fence(bonus,k,a,CW,V,S,LAD,c):
    L=int(a) if bonus else 1;T=0.;acts=0;tum=0;lab=np.zeros((9,9),np.int64);n=np.zeros(20,np.int64);b=np.zeros((9,9),np.int64)
    if not bonus:
        x=np.random.random();L=3 if x<a*.12 else 2 if x<a else 1
    for s in range(10 if bonus else 1):
        fill(b,7,7,CW,c)
        while True:
            m=clusters(b,7,7,lab,n)
            if not m:break
            tum+=1;hit=np.zeros(20,np.int64);sy=np.zeros(20,np.int64);edge=0
            for r in range(7):
                for y in range(7):
                    if lab[r,y]:
                        sy[lab[r,y]]=b[r,y]
                        if r<L:hit[lab[r,y]]=1
                        if r==L-1:edge=1
            for q in range(1,m+1):T+=k*V[sy[q]]*S[min(20,n[q])]*(LAD[L-1] if hit[q] else 1)
            if edge and L<7:L+=1;acts+=1
            if T>=CAP:return CAP,acts,float(L),tum
            drop(b,7,7,lab,CW,c)
    return T,acts,float(L),tum
# 3 KNOCK-THROUGH, starts 5x5, grows to 8x8. A win touching the right wall or the ceiling makes him swing: that side moves out one reel or row and the number found behind it is added to one total. The total multiplies every later win. Bonus: rooms stay open.
@njit(**J)
def wall(bonus,k,a,CW,V,S,BN,BW,c):
    R=H=5;M=float(a) if bonus else 0.;T=0.;acts=0;tum=0;lab=np.zeros((9,9),np.int64);n=np.zeros(20,np.int64);b=np.zeros((9,9),np.int64)
    for s in range(10 if bonus else 1):
        fill(b,R,H,CW,c)
        while True:
            m=clusters(b,R,H,lab,n)
            if not m:break
            tum+=1;sy=np.zeros(20,np.int64);side=0;top=0
            for r in range(R):
                for y in range(H):
                    if lab[r,y]:
                        sy[lab[r,y]]=b[r,y]
                        if r==R-1:side=1
                        if y==0:top=1
            for q in range(1,m+1):T+=k*V[sy[q]]*S[min(20,n[q])]*max(1.,M)
            if T>=CAP:return CAP,acts,float(R*H),tum
            drop(b,R,H,lab,CW,c)
            for e in range(2):
                if (e==0 and side and R<8) or (e==1 and top and H<8):
                    acts+=1;x=np.random.random();i=0
                    while i<len(BW)-1 and x>BW[i]:x-=BW[i];i+=1
                    M+=BN[i]
                    if e==0:
                        for y in range(H-1,-1,-1):b[R,y]=new(b,R,y,H,CW,c)
                        R+=1
                    else:
                        H+=1
                        for r in range(R):
                            for y in range(H-1,0,-1):b[r,y]=b[r,y-1]
                            b[r,0]=new(b,r,0,H,CW,c)
    return T,acts,float(R*H),tum
@njit(**J)
def many(w,bonus,k,a,c,n,seed,CW,V,S,LAD,BN,BW):
    np.random.seed(seed);O=np.empty((n,4))
    for i in range(n):
        if w==0:r=double(bonus,k,a,CW,V,S,c)
        elif w==1:r=towel(bonus,k,a,CW,V,S,c)
        elif w==2:r=fence(bonus,k,a,CW,V,S,LAD,c)
        else:r=wall(bonus,k,a,CW,V,S,BN,BW,c)
        O[i,0]=r[0];O[i,1]=r[1];O[i,2]=r[2];O[i,3]=r[3]
    return O
WHICH=dict(double=0,towel=1,fence=2,wall=3)
# hand-set: base (a, clump), bonus (a, clump). The pay scale k is then found so that the 100x bonus is worth 100.
SET=dict(double=((0,.05),(0,.16)),towel=((0,0),(2,.055)),fence=((.3,0),(2,.115)),wall=((0,.03),(5,.065)))
def play(name,bonus,k,p,n,seed):
    w=WHICH[name];CW,V=(C6,V6) if w==3 else (C8,V8);return many(w,bonus,float(k),float(p[0]),float(p[1]),n,seed,CW,V,S,LAD,BN,BW)
def run(name,NB=600000,NF=40000,k=None,ba=None,bo=None):
    b0,f0=SET[name];ba=ba or b0;bo=bo or f0;t=time.time()
    if not k:
        k=1.
        for _ in range(3):k*=100/play(name,True,k,bo,30000,11)[:,0].mean()
        k=round(k,3)
    B=play(name,False,k,ba,NB,7);F=play(name,True,k,bo,NF,8)
    x=np.round(B[:,0],1);f=np.round(F[:,0],1);r=x.mean();a=f.mean();q=max(0,(.96-r)/a);o=lambda p:f'1 in {1/p:,.0f}' if p>0 else 'never'
    G=lambda v:(x>=v).mean()+q*(f>=v).mean();g=B[:,1]>0;m=lambda z,p:np.percentile(z,p) if len(z) else 0
    print(f"\n{name}  k={k} base={ba} bonus={bo}  ({NB:,} base spins, {NF:,} bonuses, {time.time()-t:.0f} s)")
    print(f" base: pays {r*100:.1f}% alone (error +-{x.std()/NB**.5*100:.1f}) | nothing {(x<.05).mean():.1%} | above the bet {(x>1).mean():.1%} | growth used or seen {g.mean():.1%}, twice or more {(B[:,1]>1).mean():.1%} | 10x+ {o((x>=10).mean())} | 100x+ {o((x>=100).mean())} | 1000x+ {o((x>=1000).mean())} | best {x.max():,.0f} | winning drops when it wins {B[B[:,3]>0,3].mean():.2f}, longest {B[:,3].max():.0f} | end size when seen: middle {m(B[g,2],50):.0f}, 1 in 100 {m(B[g,2],99):.0f}")
    print(f" bonus: average {a:.1f} (error +-{f.std()/NF**.5:.1f}) | middle {np.median(f):.1f} | under 25 {(f<25).mean():.1%} | under 5 {(f<5).mean():.1%} | beats 100 {(f>100).mean():.1%} | 500+ {o((f>=500).mean())} | 1000+ {o((f>=1000).mean())} | 10,000+ {o((f>=10000).mean())} | top win {o((f>=CAP).mean())} | growth steps {F[:,1].mean():.1f}, end size middle {np.median(F[:,2]):.0f}, 1 in 100 {m(F[:,2],99):.0f} | winning drops {F[:,3].mean():.1f}, most {F[:,3].max():.0f} | spread {f.std()/a:.1f}x its average")
    print(f" whole game at 96% back: bonus 1 in {1/q if q else 0:,.0f} | nothing {(x<.05).mean()*(1-q):.1%} | 10x+ {o(G(10))} | 100x+ {o(G(100))} | 1000x+ {o(G(1000))}",flush=True)
def runaway():
    print('\nHow fast the plain doubling type runs away: same paytable (scale 1), bonus of 10 spins, only the start and the clumping change. Top win cuts at 25,000.')
    for f in((0,.1),(0,.16),(0,.2),(0,.25),(2,.1),(2,.16),(2,.2),(2,.25),(8,.2)):
        z=play('double',True,1.,f,30000,8);print(f" all squares start at {f[0]:g}, clump {f[1]:.2f}: bonus worth {z[:,0].mean():,.0f} | top win {(z[:,0]>=CAP).mean():.1%} | winning drops {z[:,3].mean():.1f}, most {z[:,3].max():.0f} | highest square: middle x{np.median(z[:,2]):.0f}, 1 in 10 x{np.percentile(z[:,2],90):.0f}, 1 in 100 x{np.percentile(z[:,2],99):.0f}",flush=True)
if __name__=='__main__' and sys.argv[1:2]==['runaway']:runaway()
elif __name__=='__main__':
    a=sys.argv[1:];run(a[0],int(a[1]) if len(a)>1 else 600000,int(a[2]) if len(a)>2 else 40000)
