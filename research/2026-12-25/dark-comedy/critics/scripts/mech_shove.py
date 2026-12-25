"""Critic 2: own version of SHOVE in plain numpy. Logic is mine; reel strips, lines and pays are DATA taken from sims/mechsim.py because the text does not give them.
I had read mechsim.py first, so this is a second build, not a blind one.  python -X utf8 mech_shove.py"""
import numpy as np,time,os,re
t0=time.time();g=np.random.default_rng(77001);H=os.path.dirname(os.path.abspath(__file__));out=[]
def say(*a):
    s=' '.join(str(x) for x in a);print(s,flush=True);out.append(s)
src=open(H+'/../../sims/mechsim.py',encoding='utf8').read();ns={'np':np}
exec(src[src.index('LI=np.array'):src.index('ST=strips()')],ns)                # data only: 15 lines, pays, symbol counts, how the strips were shuffled
LI,SP=ns['LI'],ns['SP'];PAY=np.zeros((11,6));PAY[:,3:]=SP
def pay(S,o):
    L=S.shape[1];b=np.stack([S[r][(o[:,r,None]+np.arange(3))%L] for r in range(5)],1);t=np.zeros(len(o))
    for q in LI:
        v=b[:,np.arange(5),q];same=v[:,1:]==v[:,:1];run=1+np.cumprod(same,1).sum(1);t+=np.where(run>=3,PAY[v[:,0],run],0)
    return t
def table(S,lim=14):
    """a line needs the same symbol on reels 1-3, so whether a board pays depends only on the first three stops: L*L*L cases, all of them worked out here"""
    L=S.shape[1];T=np.zeros((L,L,L),bool);c=[[S[r][(np.arange(L)+y)%L] for y in range(3)] for r in range(3)]
    for q in LI:x,y,z=c[0][q[0]],c[1][q[1]],c[2][q[2]];T|=(x[:,None,None]==y[None,:,None])&(y[None,:,None]==z[None,None,:])
    D=np.zeros((3,L,L,L),np.int8)                                                # fewest shoves of reel r that make it pay, 0 = not within reach
    for r in range(3):
        for s in range(lim,0,-1):D[r][np.roll(T,s,axis=r)]=s
    return T,D
TB={}
def try_shove(S,o,lim=14):
    """push reel 1, 2 or 3 (random first choice, then the others) down one step at a time; stop at the first win. returns pay, steps (0 = cannot be made to pay)"""
    n=len(o);D=TB[id(S)][1];d=np.zeros(n,int);rr=np.zeros(n,int);r0=g.integers(0,3,n)
    for t in range(3):
        r=(r0+t)%3;s=D[r,o[:,0],o[:,1],o[:,2]];w=(d==0)&(s>0);d[w]=s[w];rr[w]=r[w]
    p=o.copy();a=np.arange(n);p[a,rr]=(p[a,rr]-d)%S.shape[1];x=np.zeros(n);w=d>0
    if w.any():x[w]=pay(S,p[w])
    return x,d
k,a,ab,quiet,kb,goal=.42,.215,.75,7,.36,125
odds=lambda p:f'1 in {1/p:,.0f}' if p else 'never seen'
def base(S,N):
    o=g.integers(0,S.shape[1],(N,5));x=pay(S,o);lose=x==0;i=np.flatnonzero(lose&(g.random(N)<a));y,d=try_shove(S,o[i])
    m=np.ones(N);act=np.zeros(N,bool);x[i]=y;m[i]+=d;act[i]=d>0
    return x*k*m,act,m-1,lose,(d>0).mean(),o
def bonus(S,n):
    left=np.full(n,quiet);m=np.ones(n);T=np.zeros(n);sp=np.zeros(n,int);ac=np.zeros(n,int);top=np.zeros(n,bool);steps=[];on=np.ones(n,bool)
    while on.any():
        i=np.flatnonzero(on);o=g.integers(0,S.shape[1],(len(i),5));x=pay(S,o);sp[i]+=1;j=np.flatnonzero((x==0)&(g.random(len(i))<ab));y,d=try_shove(S,o[j]);x[j]=y
        m[i[j]]+=d;ac[i[j]]+=d>0;steps.append(d[d>0]);left[i]-=1;left[i[j]]+=d>0;T[i]+=x*kb*m[i];top[i]=(T[i]>=20000)|(m[i]>goal);on[i]=(left[i]>0)&~top[i]
    return np.where(top,20000.,T),m,sp,ac,np.concatenate(steps)
S=ns['strips']();TB[id(S)]=table(S);N=200000;NB=12000;W,act,d,lose,can,o=base(S,N);B,m,sp,ac,st=bonus(S,NB);avg=B.mean();pr=avg/.96;mix=lambda v:(W>=v).mean()+(B>=v).mean()/220
say('A. OWN CODE, THEIR STRIPS AND SETTINGS (200,000 spins, 12,000 bonuses). Published = results.txt seed 11')
for q in [('return',f'{W.mean()+avg/220:.4f} +- {np.hypot(W.std()/N**.5,B.std()/NB**.5/220):.4f}','0.9860'),('spins alone',f'{W.mean():.3f}','0.626'),('pays nothing',f'{(W<.05).mean()-1/220:.1%}','81.0%'),('above the price',f'{(W>1).mean()+1/220:.1%}','12.1%'),('act shows',odds(act.mean()),'1 in 9'),
('10x+',odds(mix(10)),'1 in 62'),('100x+',odds(mix(100)),'1 in 856'),('bonus average',f'{avg:.1f}x +- {B.std()/NB**.5:.1f}','79.1x'),('bonus median',f'{np.median(B):.1f}x','41.2x'),('under 1/4 price',f'{(B<pr/4).mean():.1%}','31.0%'),('above price',f'{(B>pr).mean():.1%}','28.2%'),('machine tips over',odds((B>=20000).mean())+f' ({(B>=20000).sum()} seen)','1 in 2,632'),
('shoving spins a bonus',f'{ac.mean():.1f}','4.5'),('number at the end',f'{m.mean():.1f}','29.9'),('losing boards he could make pay',f'{can:.1%}','about 56%')]:say(f'   {q[0]:<32}| mine {q[1]:<26}| published {q[2]}')
w=W[act];dd=d[act].astype(int)
T3,D3=TB[id(S)];L0=~T3;fix=(D3>0).any(0)&L0;one=(D3==1).any(0)&L0;say(f'   exact, all 216,000 positions of reels 1-3: loses {L0.mean():.1%}; of those he could make pay {fix.sum()/L0.sum():.1%}; ONE shove would do it {one.sum()/L0.sum():.1%}')
say('\nB. WHAT THE TABLE DOES NOT SAY')
say(f'   acts that end at or below the price: {(w<=1).mean():.1%} (pay under half the bet: {(w<.5).mean():.1%}); median act pays {np.median(w):.2f}x; 10x+ {(w>=10).mean():.1%}')
say(f'   shoves per act in the main game: average {dd.mean():.1f}, median {np.median(dd):.0f}, 10 or more {(dd>=10).mean():.0%}; in the bonus average {st.mean():.1f}, 10+ {(st>=10).mean():.0%}')
say('   by number of shoves -> average pay: '+', '.join(f'{s}: {w[dd==s].mean():.1f}x' for s in(1,2,4,6,8,10,12,14)))
# a losing spin on which he stands still although ONE shove would have paid
q=np.flatnonzero(lose&~act)[:60000];one=np.zeros(len(q),bool)
for r in range(3):
    p=o[q].copy();p[:,r]=(p[:,r]-1)%60;one|=pay(S,p)>0
say(f'   losing spins on which he does nothing although ONE shove on reel 1-3 would have paid: {one.mean():.1%} of silent losses, {one.mean()*(lose&~act).mean():.1%} of all spins')
say(f'   bonus: {sp.mean():.0f} spins and {(m-1).mean():.0f} shoves on average; 1 in 100 has {np.quantile(sp,.99):.0f}+ spins, {np.quantile(m-1,.99):.0f}+ shoves. At 1.5 s a spin and 0.25 s a shove: average {(sp*1.5+(m-1)*.25).mean():.0f} s')
b2=B[B<20000];say(f'   biggest bonus that is not the top win: {b2.max():,.0f}x; between 3,000x and 19,999x: {((B>=3000)&(B<20000)).sum()} of {NB:,}; share of the bonus money in the top win {(B>=20000).mean()*20000/avg:.0%}')
r100=[int(act[i*100:i*100+100].sum()) for i in range(2000)];lo=[max(len(z) for z in ''.join('1' if y else '0' for y in W[i*100:i*100+100]>=.05).split('1')) for i in range(2000)]
say(f'   100 spins in a row: he acts {np.mean(r100):.0f} times (1 set in 20 has {np.quantile(r100,.05):.0f} or fewer); typical longest run with no pay at all: {np.median(lo):.0f} spins')
say('\nC. HOW MUCH HANGS ON THE STRIPS, WHICH THE TEXT DOES NOT GIVE: same symbols, same counts, same pays, other shuffles (60,000 spins, 3,000 bonuses each)')
for s in(1,2,4,5):
    Z=ns['strips'](s);TB[id(Z)]=table(Z);w2,a2,_,l2,c2,_=base(Z,60000);b=bonus(Z,3000)[0];say(f'   shuffle {s}: return of the spins {w2.mean():.3f}, nothing {(w2<.05).mean():.1%}, act {odds(a2.mean())}, losing boards he can fix {c2:.0%}, bonus average {b.mean():.0f}x')
say(f'\ntime {time.time()-t0:.0f}s');open(H+'/mech_shove_out.txt','w',encoding='utf8').write('\n'.join(out))
