"""Rough feasibility check of five act mechanics (25 Dec 2026). Not production maths: real books get weighted to an atlas table later.
python -X utf8 mechsim.py <ban|shove|topple|walls|between|all> [base rounds] [bonus rounds] [seed]
Every number below is OUR DESIGN CHOICE [D], tuned by hand until the shape sits near the atlas base and buy tables. x = times the bet."""
import sys,time,numpy as np
from numba import njit
MAX=20000.

@njit(cache=True)
def pick(w):
    x=np.random.random()*w.sum()
    for i in range(len(w)):
        x-=w[i]
        if x<0:return i
    return len(w)-1

# 1 BAN. 6x5, 8+ of a kind anywhere, winners leave and are refilled. Once per spin he may throw out every guest of one cheap kind: +x1 per guest.
# Bonus: a banned kind stays banned, the number stays. Only one kind left in the room = MAX.
BW=np.array([6.5,7.5,8.5,9.5,11,12,12.5,13,13.5]);BP=np.array([[8,20,80],[4,12,40],[2.5,8,25],[1.8,5,15],[.8,2,8],[.6,1.5,6],[.5,1.2,5],[.4,1,4],[.3,.8,3.]])
@njit(cache=True)
def ban(bonus,P):
    k,c,step,cb,decay,spins,kb=P[0],P[1],P[2],P[3],P[4],int(P[5]),P[6]
    base=BW.copy();m=1.;T=0.;A=0;nb=0
    for s in range(spins if bonus else 1):
        w=base.copy();n=np.zeros(9,np.int64);done=False
        if not bonus:m=1.
        for _ in range(30):n[pick(w)]+=1
        for _ in range(60):
            x=0.;out=0
            for i in range(9):
                if n[i]>=8:x+=BP[i,0 if n[i]<10 else 1 if n[i]<12 else 2];out+=n[i];n[i]=0
            if x:T+=x*(kb if bonus else k)*m
            elif not done:
                done=True
                if np.random.random()<(cb*decay**nb if bonus else c):
                    j=-1;q=0
                    for i in range(4,9):
                        if n[i]>q and w[i]>0:q=n[i];j=i                         # the biggest cheap kind in the room
                    if j<0 and bonus:
                        for i in range(8,0,-1):
                            if w[i]>0 and n[i]:j=i;q=n[i];break                 # no cheap ones left: he starts on the good ones
                    if j>=0:
                        A+=1;m+=q/step if bonus else q;n[j]=0;w[j]=0;out=q
                        if bonus:
                            base[j]=0;nb+=1
                            if (base>0).sum()==1:return MAX,A,m
            if not out:break
            if T>=MAX:return MAX,A,m
            for _ in range(out):n[pick(w)]+=1
    return min(T,MAX),A,m

# 2 SHOVE. 5x3, 15 lines from the left, real strips. On some losing spins he shoves ONE reel down a step at a time until it pays; every shove adds x1.
# Bonus: the number never goes back. He shoves on most losing spins.
LI=np.array([[y]*5 for y in range(3)]+[[0,1,2,1,0],[2,1,0,1,2],[0,0,1,2,2],[2,2,1,0,0],[1,0,0,0,1],[1,2,2,2,1],[0,1,1,1,0],[2,1,1,1,2],[1,0,1,2,1],[1,2,1,0,1],[0,1,0,1,0],[2,1,2,1,2]])
SP=np.array([[5,25,120],[3,12,60],[2,8,35],[1.5,5,20],[1,3,12],[.8,2.5,9],[.6,2,7],[.6,2,7],[.5,1.5,5],[.5,1.5,5],[.5,1.5,5.]])
SC=np.array([3,3,4,4,5,6,6,7,7,7,8])
def strips(seed=3,L=60):
    r=np.random.default_rng(seed);S=np.empty((5,L),np.int64)
    for i in range(5):
        c=SC*L//SC.sum();c[-1]+=L-c.sum();b=[]
        for s in range(11):
            n=c[s]
            while n:z=min(n,int(r.choice([1,2,3],p=[.45,.3,.25])));b.append([s]*z);n-=z
        r.shuffle(b);S[i]=[x for q in b for x in q][:L]
    return S
ST=strips()
@njit(cache=True)
def lines(o,S):
    L=S.shape[1];t=0.
    for q in LI:
        f=S[0,(o[0]+q[0])%L];n=1
        for r in range(1,5):
            if S[r,(o[r]+q[r])%L]!=f:break
            n+=1
        if n>=3:t+=SP[f,n-3]
    return t
@njit(cache=True)
def shove(bonus,P,S):
    k,a,ab,lim,quiet,kb,goal=P[0],P[1],P[2],int(P[3]),int(P[4]),P[5],P[6]
    L=S.shape[1];m=1.;T=0.;A=0;o=np.empty(5,np.int64);left=quiet if bonus else 1
    while left:
        left-=1;x=0.;act=False
        for r in range(5):o[r]=np.random.randint(0,L)
        x=lines(o,S)
        if not x and np.random.random()<(ab if bonus else a):
            # the round is stored, so it is known which reel pays if he keeps shoving; if none does within reach he leaves it alone
            r0=np.random.randint(0,3)
            for t in range(3):
                r=(r0+t)%3;z=o[r]
                for d in range(1,lim+1):
                    o[r]=(z-d)%L;y=lines(o,S)
                    if y:break
                if y:x=y;act=True;A+=1;m+=d;break
                o[r]=z
        if bonus and act:left+=1
        T+=x*(kb if bonus else k)*m
        if T>=MAX or m>goal:return MAX,A,m
        if not bonus:m=1.
    return T,A,m

# 3 TOPPLE. 7x7 crowd. Some people are wobbly (on the phone, on one leg). He pushes ONE; a wobbly one falls and knocks every wobbly neighbour, and so on.
# The number who fell sets the pay. A few carry a tray: it multiplies the whole fall. Bonus: nobody gets up, 3 pushes, a push that drops someone gives 3 again. All 49 down = MAX.
@njit(cache=True)
def fall(d,w,i,j):
    st=np.empty((49,2),np.int64);n=1;st[0]=(i,j);d[i,j]=1;c=0
    while n:
        n-=1;a,b=st[n];c+=1
        for u,v in((1,0),(-1,0),(0,1),(0,-1)):
            p,q=a+u,b+v
            if 0<=p<7 and 0<=q<7 and not d[p,q] and w[p,q]:d[p,q]=1;st[n]=(p,q);n+=1
    return c
@njit(cache=True)
def topple(bonus,P):
    k,aim,q0,q1,tray,g,qb,kb,tb,hit=P[0],P[1],P[2],P[3],P[4],P[5],P[6],P[7],P[8],P[9]
    d=np.zeros((7,7),np.int64);w=np.zeros((7,7),np.int64);m=1.;A=0
    if not bonus:
        q=q0+(q1-q0)*np.random.random()
        for i in range(7):
            for j in range(7):w[i,j]=np.random.random()<q
        i,j=np.random.randint(0,7),np.random.randint(0,7);w[i,j]=np.random.random()<aim
        if not w[i,j]:return 0.,1,0.
        c=fall(d,w,i,j)
        for _ in range(c):
            if np.random.random()<tray:m+=1+pick(np.array([60.,25,10,4,1]))
        if c==49:return MAX,1,49.
        return (k*(c-2)**g*m if c>=3 else 0.),1,float(c)
    lives=3;tot=int(P[10])                                                     # the people who fell to start the bonus stay down
    for _ in range(tot):
        while True:
            i,j=np.random.randint(0,7),np.random.randint(0,7)
            if not d[i,j]:d[i,j]=1;break
    while lives:
        free=49-tot
        # he pushes a random standing person; how many are wobbly is drawn again every push
        t=np.random.randint(0,free);pi=pj=0
        for i in range(7):
            for j in range(7):
                w[i,j]=np.random.random()<qb
                if not d[i,j]:
                    if t==0:pi,pj=i,j
                    t-=1
        if np.random.random()<hit*(1-P[11]*tot/49):                              # the ones still standing are the steady ones
            c=fall(d,w,pi,pj);tot+=c;A+=1;lives=3
            for _ in range(c):
                if np.random.random()<tb:m+=1+pick(np.array([60.,25,10,4,1]))
            if tot==49:return MAX,A,49.
        else:lives-=1
    return min(kb*tot**g*m,MAX),A,float(tot)

# 4 WALLS. Ways from the left on a 3x3 room. Every win: winners leave, the room refills and he kicks out a wall, so one more reel or row opens (up to 7 reels x 6 rows). No win ends it.
# After the last wall every win adds x1. Bonus: the room keeps its size and the number.
WW=np.array([5,6,7,8,10,11,12,13,14,15.]);WP=np.array([[3,8,25,80,250],[2,5,15,45,130],[1.4,4,10,28,80],[1,2.5,7,18,50],[.6,1.2,3,7,18],[.5,1,2.5,6,15],[.4,.9,2,5,12],[.35,.8,1.8,4.5,11],[.3,.7,1.6,4,10],[.25,.6,1.4,3.5,9]])
GR=np.array([[3,3],[4,3],[4,4],[5,4],[5,5],[6,5],[6,6],[7,6]])
@njit(cache=True)
def walls(bonus,P):
    k,junk,jg,spins,kb,jb,fade=P[0],P[1],P[2],int(P[3]),P[4],P[5],P[6]
    T=0.;A=0;g=int(P[7]) if bonus else 0;m=1.;n=np.empty((7,10),np.int64)
    for s in range(spins if bonus else 1):
        if not bonus:g=0;m=1.
        for h in range(40):
            R,H=GR[g];n[:]=0;J=(jb if bonus else junk)+jg*g+fade*h                 # rubble: dead tiles, more of them as the room grows
            for r in range(R):
                for y in range(H):
                    if np.random.random()>=J:n[r,pick(WW)]+=1
            x=0.
            for i in range(10):
                w=1;l=0
                for r in range(R):
                    if not n[r,i]:break
                    w*=n[r,i];l+=1
                if l>=3:x+=w*WP[i,l-3]
            if not x:break
            T+=x*m*(kb if bonus else k);A+=1
            if T>=MAX:return MAX,A,float(g)
            if g<7:g+=1
            else:m+=1
    return T,A,float(g)

# 5 BETWEEN. 5x3, 15 lines from the left. She lands on reel 1 (sometimes 2), he on reel 3, 4 or 5. Both there: the shortest path between them turns wild, every win is multiplied by its length.
# Bonus: she is always there, the lengths ADD UP and stay for the whole bonus. Total distance over the goal = MAX.
CW=np.array([4,5,6,7,8,9,10,10,11,11,12.])
@njit(cache=True)
def between(bonus,P):
    k,a,b,spins,kb,ab,far,goal=P[0],P[1],P[2],int(P[3]),P[4],P[5],P[6],P[7]
    T=0.;A=0;M=0.;B=np.empty((5,3),np.int64);s=0;N=spins if bonus else 1
    while s<N:
        s+=1
        for r in range(5):
            for y in range(3):B[r,y]=pick(CW)
        her=np.random.random()<(1. if bonus else a);him=np.random.random()<(ab if bonus else b);m=M if bonus and M>0 else 1.
        if her and him:
            A+=1;y0=np.random.randint(0,3);y1=np.random.randint(0,3);u=np.random.random();r1=2 if u<1-far else 3 if u<1-far*.1 else 4
            t=np.random.randint(0,r1+1)
            for r in range(r1+1):
                if r<t:B[r,y0]=-1
                elif r>t:B[r,y1]=-1
                else:
                    for y in range(min(y0,y1),max(y0,y1)+1):B[r,y]=-1
            d=r1+abs(y0-y1)+1.;M+=d;m=M if bonus else d
            if bonus and (r1==4 or np.random.random()<P[8]):N+=1                                               # the longest reach gives a spin back
        x=0.
        for q in LI:
            f=-1;n=0
            for r in range(5):
                c=B[r,q[r]]
                if c>=0:
                    if f<0:f=c
                    if c!=f:break
                n+=1
            if n>=3:x+=SP[f if f>=0 else 0,n-3]
        T+=x*m*(kb if bonus else k)
        if T>=MAX or (bonus and M>goal):return MAX,A,M
    return T,A,M

@njit(cache=True)
def many_ban(bonus,P,n,seed):
    np.random.seed(seed);O=np.empty((n,3))
    for i in range(n):
        a,b,c=ban(bonus,P);O[i,0]=a;O[i,1]=b;O[i,2]=c
    return O
@njit(cache=True)
def many_topple(bonus,P,n,seed):
    np.random.seed(seed);O=np.empty((n,3))
    for i in range(n):
        a,b,c=topple(bonus,P);O[i,0]=a;O[i,1]=b;O[i,2]=c
    return O
@njit(cache=True)
def many_walls(bonus,P,n,seed):
    np.random.seed(seed);O=np.empty((n,3))
    for i in range(n):
        a,b,c=walls(bonus,P);O[i,0]=a;O[i,1]=b;O[i,2]=c
    return O
@njit(cache=True)
def many_between(bonus,P,n,seed):
    np.random.seed(seed);O=np.empty((n,3))
    for i in range(n):
        a,b,c=between(bonus,P);O[i,0]=a;O[i,1]=b;O[i,2]=c
    return O
@njit(cache=True)
def many_shove(bonus,P,S,n,seed):
    np.random.seed(seed);O=np.empty((n,3))
    for i in range(n):
        a,b,c=shove(bonus,P,S);O[i,0]=a;O[i,1]=b;O[i,2]=c
    return O
from params import PAR
def run(g,b,n,seed=11):
    P=np.array(PAR[g]['P'],float);f=globals()['many_'+g];return f(b,P,ST,n,seed) if g=='shove' else f(b,P,n,seed)
def odds(p):return f'1 in {1/p:,.0f}' if p else 'never'
BAND=[0,.05,.25,.5,1,2,5,10,25,50,100,250,1000,1e9]
def report(g,NB,NF,seed=11):
    t=time.time();B=run(g,False,NB,seed);X=run(g,True,NF,seed+1);w=B[:,0];b=X[:,0];q=PAR[g]['one_in'];avg=b.mean();ret=w.mean()+avg/q;pr=avg/.96
    # whole paid spin = base result plus a bonus once in q
    mix=lambda v:(w>=v).mean()+(b>=v).mean()/q
    print(f"== {g} | {NB:,} base spins, {NF:,} bonuses, seed {seed}, {time.time()-t:.0f}s | bonus 1 in {q} (design)")
    print(f"   return {ret:.4f} = spins {w.mean():.3f} + bonus {avg/q:.3f} (standard error {np.hypot(w.std()/NB**.5,b.std()/NF**.5/q):.4f})")
    print(f"   base: nothing {(w<.05).mean()-1/q:.1%} | above price {(w>1).mean()+1/q:.1%} | under price but not zero {((w>=.05)&(w<=1)).mean():.1%} | act shows {odds((B[:,1]>0).mean())} | act and paid {((B[:,1]>0)&(w>=.05)).mean():.1%}")
    print(f"   10x+ {odds(mix(10))} | 100x+ {odds(mix(100))} | 1,000x+ {odds(mix(1000))} | max {MAX:,.0f}x: base {odds((w>=MAX).mean())}, with bonus {odds(mix(MAX))}")
    print(f"   bonus: average {avg:.1f}x, price at 96% {pr:.0f}x | median {np.median(b):.1f}x = {np.median(b)/pr:.0%} of price | nothing {(b<.05).mean():.1%} | under 1/4 price {(b<pr/4).mean():.1%} | above price {(b>pr).mean():.1%} | 5x price+ {odds((b>=5*pr).mean())} | 10x price+ {odds((b>=10*pr).mean())} | max {odds((b>=MAX).mean())} | acts {X[:,1].mean():.1f} | end number {X[:,2].mean():.1f}")
    print(f"   spread: base spin {np.sqrt((w**2).mean()+(b**2).mean()/q-ret**2):.1f} per bet, bonus {b.std()/pr:.1f} per price")
    print('   base bands  '+' '.join(f"{lo:g}-{hi:g}:{((w>=lo)&(w<hi)).mean():.3%}" for lo,hi in zip(BAND,BAND[1:])))
if __name__=='__main__':
    a=sys.argv;G=list(PAR) if a[1]=='all' else a[1].split(',')
    for g in G:report(g,int(float(a[2])) if len(a)>2 else 2000000,int(float(a[3])) if len(a)>3 else 200000,int(a[4]) if len(a)>4 else 11)
