"""The fly act on reels, rough check (25 Dec 2026). python -X utf8 fly_reels.py [base spins] [bonuses] [seed]
5x5, 10 lines, 3+ from the left. On some spins a fly lands. He swings: every cell under the thing in his hand is smashed WILD, he misses, grabs something bigger, swings again.
The spin multiplier is the size of the last thing swung. Hitting the fly ends it. Bonus: 7 spins at the same board, smashed cells stay smashed and the thing in his hand never shrinks.
All weights are OUR choice. Pays are scaled so that base wins give 66% and the bonus gives the rest of 96.3%."""
import sys,time,json,os,numpy as np
from numba import njit
CAP=10000.;A=np.array
L=A([[r]*5 for r in range(5)]+[[0,1,2,1,0],[4,3,2,3,4],[1,2,3,2,1],[3,2,1,2,3],[2,1,0,1,2],[2,3,4,3,2],[0,0,1,2,2],[4,4,3,2,2],[1,0,1,0,1],[3,4,3,4,3],[2,1,2,3,2],[2,3,2,1,2],[1,1,2,3,3],[3,3,2,1,1]])
PAY=A([[2,4,8],[2,4,8],[2.4,5,10],[2.4,5,10],[3,7,15],[4,9,20],[5,12,30],[7,20,60.],[7,20,60.]]);CW=np.cumsum(A([14,14,14,14,12,12,11,9.]))
SH=A([1,1,2,2,3,3,3,4,4,5]);SW=A([1,2,2,3,3,3,4,4,5,5]);MU=A([1,2,2,3,3,4,4,5,6,8.])
@njit(cache=True)
def pays(b):
    t=0.
    for l in range(10):
        s=8;n=0
        for c in range(5):
            x=b[L[l,c],c]
            if x==8 or x==s or s==8:
                n+=1
                if x!=8:s=x
            else:break
        if n>=3:t+=PAY[s,n-3]
    return t
@njit(cache=True)
def spin(b,w,pf,miss,g):
    """b board, w smashed cells that stay, g = size reached so far; returns win, size, swings"""
    for r in range(5):
        for c in range(5):b[r,c]=8 if w[r,c] else np.searchsorted(CW,np.random.random()*CW[-1])
    m=1.;k=0
    if np.random.random()<pf:
        while True:
            i=min(g,9);h=SH[i];v=SW[i];r0=np.random.randint(0,6-h);c0=np.random.randint(0,6-v);b[r0:r0+h,c0:c0+v]=8;w[r0:r0+h,c0:c0+v]=1;m=MU[i];g+=1;k+=1
            if np.random.random()>miss:break
    return pays(b)*m,g,k
@njit(cache=True)
def run(n,bonus,pf,miss,spins,start,sd):
    np.random.seed(sd);o=np.empty(n);a=np.empty(n);b=np.zeros((5,5),np.int64);w=np.zeros((5,5),np.int64)
    for i in range(n):
        w[:]=0;t=0.;q=0;g=start if bonus else 0
        for s in range(spins if bonus else 1):
            x,g,k=spin(b,w,pf,miss,g);t+=x;q+=k
        o[i]=t;a[i]=q
    return o,a
def one(x):return '-' if x<=0 else f"1 in {1/x:,.0f}"
if __name__=='__main__':
    N=[int(x) for x in sys.argv[1:]]+[2000000,150000,7][len(sys.argv)-1:];t=time.time()
    o,a=run(N[0],False,.22,.5,1,0,N[2]);k=.66/o.mean();o=np.round(o*k,1)
    q,b=run(N[1],True,.55,.33,7,0,N[2]+1);q=np.minimum(np.round(q*k,1),CAP);B=q.mean();price=B/.963;f=(.963-o.mean())/B
    print(f"base n={N[0]:,}: base part {o.mean()*100:.1f}% | nothing {(o==0).mean()*100:.1f}% | returns under bet {((o>0)&(o<=1)).mean()*100:.1f}% | beats bet {(o>1).mean()*100:.1f}% | 10x {one((o>=10).mean()+f*(q>=10).mean())} | 100x {one((o>=100).mean()+f*(q>=100).mean())} | 1000x {one((o>=1000).mean()+f*(q>=1000).mean())} (bonus counted) | fly on {one((a>0).mean())} spins, swings when it lands {a[a>0].mean():.1f}")
    x=q/price;print(f"bonus n={N[1]:,}: lands {one(f)} | fair price {price:.0f}x | average {B:.0f}x median {np.median(q):.0f}x | beats price {(x>1).mean()*100:.1f}% | 2x price {(x>=2).mean()*100:.1f}% | 10x price {one((x>=10).mean())} | under a quarter {(x<.25).mean()*100:.1f}% | nothing {(q==0).mean()*100:.1f}% | max {one((q>=CAP).mean())} | swings {b.mean():.1f}")
    print(f"run time {time.time()-t:.0f} s")
