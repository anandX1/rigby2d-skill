"""Fast rough check of four physical-comedy acts (25 Dec 2026). Not production maths: a real table gets fitted from the atlas later.
python -X utf8 acts.py <fly|cloth|parking|bikes> [base rounds] [bonus rounds] [seed]     every run is well under a minute
All values are x the bet. Every probability here is OUR design choice, tuned by hand towards the burst templates (atlas/BURST-TEMPLATES.md)."""
import sys,time,json,os,numpy as np
from numba import njit
RTP=.963;PRICE=100.;CAP=10000.

@njit(cache=True)
def draw(v,cw):
    x=np.random.random()*cw[-1]
    for i in range(len(v)):
        if x<cw[i]:return v[i]
    return v[-1]
@njit(cache=True)
def seed(s):np.random.seed(s)

# 1 FLY. He swings at a fly; each miss breaks something, and that thing pays its value x the size of the thing he swings. Hitting the fly ends the round.
# Everything in the room broken = the house falls down = max. Bonus: three flies; what is broken stays broken and the weapon never shrinks.
@njit(cache=True)
def fly(bonus,k,P,v,cw,W):
    p1,p,n,lives,start=P[0],P[1],int(P[2]),int(P[3]),int(P[4])
    T=0.;s=0;L=lives if bonus else 1
    while True:
        first=(s==0 and not bonus)
        if np.random.random()<(p1 if first else p):
            L-=1
            if not L:return T*k,s
        else:
            T+=draw(v,cw)*W[min(s+(start if bonus else 0),len(W)-1)];s+=1
            if s>=n:return CAP,s

# 2 CLOTH. A laid table. He whips the cloth away: what falls off pays its value, and every candle stand, tower or cake that falls multiplies the lot.
# A perfect trick (nothing falls) is the losing round. Bonus: three pulls at the same table, nothing is put back and the multiplier stays. Everything gone, then the big cake in the middle too = max.
@njit(cache=True)
def cloth(bonus,k,P,v,cw,M):
    p0,a,b,n,pulls,drag,pm=P[0],P[1],P[2],int(P[3]),int(P[4]),P[5],P[6]
    T=0.;m=1.;left=n;s=0
    for q in range(pulls if bonus else 1):
        if np.random.random()<(P[7] if bonus else p0):continue
        r=np.random.beta(a,b)                       # how badly the pull goes
        d=0.
        for i in range(left):
            if np.random.random()<min(.97,r+d):     # a falling thing drags the next one
                s+=1;d=drag
                if np.random.random()<pm:m*=M[np.random.randint(0,len(M))]
                else:T+=draw(v,cw)
            else:d=0.
        if n-s==left:s+=1;T+=draw(v,cw)               # a bad pull always knocks something down
        left=n-s
        if left<=0:
            if np.random.random()<(P[9] if bonus else P[8]):return CAP,s+1
            break
    return T*m*k,s

# 3 BIKES. A gull lands on the first of a long row of parked motorbikes. Each bike that falls adds its price and may push the next one over; chrome bikes double the total.
# Bonus: three gulls, fallen bikes stay down and the total keeps its multiplier. The whole street down = max.
@njit(cache=True)
def bikes(bonus,k,P,v,cw,M):
    p1,q,n,gulls,pm,qb=P[0],P[1],int(P[2]),int(P[3]),P[4],P[5]
    T=0.;m=1.;s=0
    for g in range(gulls if bonus else 1):
        if np.random.random()>(1. if bonus else p1):continue
        while True:
            s+=1
            if np.random.random()<pm:m*=M[np.random.randint(0,len(M))]
            T+=draw(v,cw)*(1+s//4)
            if s>=n:return CAP,s
            if np.random.random()>(qb if bonus else q):break
    return T*m*k,s

# 4 PARKING. A huge car squeezes into a small gap: bump forward, bump back. Each bump knocks something loose and pays, harder every time, and every car alarm it sets off adds 1 to the multiplier.
# It fits (or drives on at once) = the round ends. Bonus: three gaps in the same street, alarms keep ringing and the bumps stay as hard as they got. Whole street down = max.
@njit(cache=True)
def parking(bonus,k,P,v,cw,F):
    p1,q,n,gaps,pa,q2=P[0],P[1],int(P[2]),int(P[3]),P[4],P[5]
    T=0.;m=1.;s=0
    for g in range(gaps if bonus else 1):
        if np.random.random()>(1. if bonus else p1):continue
        while True:
            T+=draw(v,cw)*F[min(s,len(F)-1)];s+=1
            if np.random.random()<pa:m+=1
            if s>=n:return CAP,s
            if np.random.random()>(q2 if bonus else q):break
    return T*m*k,s

@njit(cache=True)
def runF(f,n,bonus,k,P,v,cw,W,sd):
    np.random.seed(sd);o=np.empty(n);a=np.empty(n)
    for i in range(n):o[i],a[i]=f(bonus,k,P,v,cw,W)
    return o,a
A=np.array
CFG=dict(
 fly=dict(f=fly,P=A([.71,.47,20,3,2.]),PB=A([.71,.43,20,3,2.]),v=A([.3,.6,1,2,4,10,40.]),w=A([26,24,20,15,9,5,1.]),W=A([1,1,2,2,3,3,4,4,5,5,6,6,8,8,10,10,12,12,15,15.]),sec=lambda s:.9+.62*s),
 cloth=dict(f=cloth,P=A([.72,1.5,5.,14,3,.12,.07,.12,.002,.02]),PB=A([.72,1.5,5.,14,3,.12,.07,.12,.002,.02]),v=A([.5,.7,1,1.5,3,8,30.]),w=A([26,24,20,15,9,5,1.]),W=A([2,2,2,3,3,5.]),sec=lambda s:1.6+.28*s),
 parking=dict(f=parking,P=A([.28,.58,22,3,.30,.58]),PB=A([.28,.58,22,3,.30,.58]),v=A([.5,.7,1,1.5,3,7,25.]),w=A([26,24,20,15,9,5,1.]),W=A([1,1,1.5,1.5,2,2,3,3,4,4,5,5,6,6,8,8,10,10,12,12,15,15.]),sec=lambda s:1.4+.55*s),
 bikes=dict(f=bikes,P=A([.28,.56,24,3,.07,.56]),PB=A([.28,.56,24,3,.07,.56]),v=A([.5,.7,1,1.5,3,6,15.]),w=A([26,24,20,15,9,5,1.]),W=A([2,2,2,3.]),sec=lambda s:1.3+.26*s))
def one(x):return '-' if x<=0 else f"1 in {1/x:,.0f}"
def solve(c,P,bonus,target,sd):
    """scale of the prize values so that the average hits the target; the max stays fixed"""
    o,_=runF(c['f'],600000 if not bonus else 200000,bonus,1.,P,c['v'],np.cumsum(c['w']),c['W'],sd)
    cap=o>=CAP;k=1.
    for _ in range(60):
        m=np.minimum(np.round(np.where(cap,CAP,o*k),1),CAP).mean();k*=(target/m)**.8
    return k
def show(name,nb,nf,sd):
    c=CFG[name];cw=np.cumsum(c['w']);t=time.time();R={}
    for bonus,n,price in((False,nb,1.),(True,nf,PRICE)):
        P=c['PB'] if bonus else c['P'];k=solve(c,P,bonus,RTP*price,sd+1)
        o,a=runF(c['f'],n,bonus,k,P,c['v'],cw,c['W'],sd);o=np.minimum(np.round(o,1),CAP);x=o/price;s=c['sec'](a)
        r=dict(k=k,rtp=x.mean(),zero=(x==0).mean(),under=((x>0)&(x<=1)).mean(),win=(x>1).mean(),ge2=(x>=2).mean(),avg=o.mean(),med=float(np.median(o)),quarter=(x<.25).mean(),cap=(o>=CAP).mean(),sec=s.mean(),sec95=float(np.percentile(s[x>0],95)),secLoss=float(s[x==0].mean()) if (x==0).any() else 0)
        for z in(10,50,100,1000):r[f'x{z}']=(o>=z).mean()
        for z in(5,10):r[f'p{z}']=(x>=z).mean()
        r['share100']=float(o[o>=100].sum()/o.sum());r['steps']=float(a[a>0].mean());R['bonus' if bonus else 'base']=r
        print(f"{name} {'BONUS 100x' if bonus else 'BASE 1x'} n={n:,} RTP {r['rtp']*100:.1f}% | nothing {r['zero']*100:.1f}% | returns under price {r['under']*100:.1f}% | beats price {r['win']*100:.1f}% | 2x price {r['ge2']*100:.1f}% | 10x {one(r['x10'])} | 100x {one(r['x100'])} | 1000x {one(r['x1000'])} | max {one(r['cap'])} | 100x+ share of return {r['share100']*100:.0f}%")
        if bonus:print(f"   average {r['avg']:.1f}x, median {r['med']:.1f}x, under a quarter of the price {r['quarter']*100:.1f}%, 5x price {one(r['p5'])}, 10x price {one(r['p10'])}")
        print(f"   steps when something happens {r['steps']:.1f}; seconds: losing {r['secLoss']:.1f}, average {r['sec']:.1f}, 95% of paying rounds under {r['sec95']:.1f}")
    print(f"   run time {time.time()-t:.0f} s");return R
if __name__=='__main__':
    n=sys.argv[1];nb=int(sys.argv[2]) if len(sys.argv)>2 else 3000000;nf=int(sys.argv[3]) if len(sys.argv)>3 else 300000;sd=int(sys.argv[4]) if len(sys.argv)>4 else 7
    r=show(n,nb,nf,sd);p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'results.json');J=json.load(open(p)) if os.path.exists(p) else {}
    J[f'{n}:{sd}']=r;json.dump(J,open(p,'w'),indent=0,default=float)
