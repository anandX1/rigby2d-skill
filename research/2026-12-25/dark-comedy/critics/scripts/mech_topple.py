"""Critic 2: own version of TOPPLE, written in plain numpy (no numba, no line shared with sims/mechsim.py).
I had read mechsim.py before writing this, so it is a second build, not a blind one. Step A uses ONLY sentences in 5-MECHANICS.md.
Step B adds the numbers that are only in sims/params.py. Step C is my suggested change.  python -X utf8 mech_topple.py"""
import numpy as np,time,os
t0=time.time();g=np.random.default_rng(2512);N=200000;NB=20000
def spread(down,can,frame):
    """4 neighbours. down, can: (n,7,7) bool. Falls run on until nobody who can fall stands next to a fallen one."""
    new=down
    while True:
        s=np.zeros_like(down);s[:,1:]|=new[:,:-1];s[:,:-1]|=new[:,1:];s[:,:,1:]|=new[:,:,:-1];s[:,:,:-1]|=new[:,:,1:]
        new=s&can&~down
        if not new.any():return down
        down=down|new
def push_one(n):
    d=np.zeros((n,49),bool);d[np.arange(n),g.integers(0,49,n)]=True;return d.reshape(n,7,7)
out=[]
def say(*a):
    s=' '.join(str(x) for x in a);print(s,flush=True);out.append(s)
say('A. TEXT ONLY: the pushed person falls, every wobbly neighbour (4 sides) falls, and so on. Share of wobbly people is not in the text, so I try several.')
say('   wobbly | average who fall | only he falls | 1-2 fall | 3+ | 10+ | all 49')
n=20000
for q in(.1,.2,.3,.4,.5,.6):
    c=spread(push_one(n),g.random((n,7,7))<q,None).sum((1,2))
    say(f'   {q:.0%} | {c.mean():.1f} | {(c==1).mean():.1%} | {(c<=2).mean():.1%} | {(c>=3).mean():.1%} | {(c>=10).mean():.1%} | {(c==49).mean():.3%}')
# ---------- B: numbers from params.py, own code
k,aim,q0,q1,tray,cur,qb,kb,tb,hit,pre,steady=.036,.2,.35,.6,.024,1.62,.22,.40,.025,.55,6,.47
TV=np.array([1,2,3,4,5]);TP=np.array([60,25,10,4,1])/100
def trays(c,p):
    m=np.ones(len(c));h=g.binomial(c.astype(int),p);t=np.repeat(np.arange(len(c)),h);np.add.at(m,t,g.choice(TV,len(t),p=TP));return m
W=[];Cn=[];miss=[];wsh=[]
for _ in range(10):
    n=N//10;q=q0+(q1-q0)*g.random(n);w=g.random((n,7,7))<q[:,None,None];p=push_one(n);falls=g.random(n)<aim
    c=spread(p,w,None).sum((1,2))                              # how many go down if the pushed one goes down
    near=c-1                                                    # wobbly people who would have followed him
    real=np.where(falls,c,0);m=trays(real,tray)
    W.append(np.where(real==49,20000.,np.where(real>=3,k*np.maximum(real-2.,0)**cur*m,0)));Cn.append(real);miss.append(near[~falls]);wsh.append(w.mean((1,2)))
W=np.concatenate(W);Cn=np.concatenate(Cn);miss=np.concatenate(miss);wsh=np.concatenate(wsh)
odds=lambda p:f'1 in {1/p:,.0f}' if p else 'never seen'
def bonus(n,aim2=None):
    d=np.zeros((n,49),bool);r=g.random((n,49)).argsort(1)[:,:pre];d[np.arange(n)[:,None],r]=True;d=d.reshape(n,7,7)
    live=np.full(n,3);m=np.ones(n);pushes=np.zeros(n,int);good=np.zeros(n,int);on=np.ones(n,bool)
    while on.any():
        i=np.flatnonzero(on);dd=d[i];tot=dd.sum((1,2));x=g.random((len(i),49));x[dd.reshape(-1,49)]=9;t=x.argmin(1)
        w=(g.random((len(i),7,7))<qb)&~dd;ok=g.random(len(i))<hit*(1-steady*tot/49);pushes[i]+=1
        s=np.zeros((len(i),49),bool);s[np.arange(len(i)),t]=True;s=s.reshape(-1,7,7)
        c=spread(s,w,None);c[~ok]=False;k2=c.sum((1,2));d[i]=dd|c
        if ok.any():m[i[ok]]+=trays(k2[ok],tb)-1
        live[i]=np.where(ok,3,live[i]-1);good[i]+=ok;on[i]=(live[i]>0)&(d[i].sum((1,2))<49)
    tot=d.sum((1,2));return np.where(tot==49,20000.,np.minimum(kb*tot.astype(float)**cur*m,20000)),tot,m,pushes,good
B,tot,m,pu,good=bonus(NB);avg=B.mean();pr=avg/.96;mix=lambda v:(W>=v).mean()+(B>=v).mean()/220
se=np.hypot(W.std()/N**.5,B.std()/NB**.5/220)
say('\nB. OWN CODE WITH THE NUMBERS FROM params.py (200,000 spins, 20,000 bonuses). Published = 5-MECHANICS.md / results.txt seed 11.')
R=[('return',f'{W.mean()+avg/220:.4f} +- {se:.4f}','0.9883 / 0.9979'),('spins alone',f'{W.mean():.3f}','0.617 / 0.624'),('pays nothing',f'{(W<.05).mean()-1/220:.1%}','85.2%'),('above the price',f'{(W>1).mean()+1/220:.1%}','9.2%'),
('10x+',odds(mix(10)),'1 in 51'),('100x+',odds(mix(100)),'1 in 1,114'),('bonus average',f'{avg:.1f}x +- {B.std()/NB**.5:.1f}','81.8x'),('bonus median',f'{np.median(B):.1f}x','35.7x'),('under 1/4 price',f'{(B<pr/4).mean():.1%}','33.1%'),('above price',f'{(B>pr).mean():.1%}','23.7%'),
('whole room down',odds((B>=20000).mean())+f' ({(B>=20000).sum()} seen)','1 in 2,326'),('good pushes a bonus',f'{good.mean():.1f}','5.7'),('people down at the end',f'{tot.mean():.1f}','16.6')]
for a in R:say(f'   {a[0]:<24}| mine {a[1]:<28}| published {a[2]}')
say('\nWHAT THE TABLE IN THE TEXT DOES NOT SAY')
say(f'   wobbly people on an average board: {wsh.mean():.1%}. The one he pushes is wobbly: {aim:.0%} (a setting called "aim").')
say(f'   spins on which NOBODY falls: {(Cn==0).mean():.1%} | one or two fall, no pay: {((Cn>0)&(Cn<3)).mean():.1%} | 3+ fall: {(Cn>=3).mean():.1%}')
say(f'   3+ fall but the pay is at or below the price: {((Cn>=3)&(W<=1)).sum()/(Cn>=3).sum():.1%} of such falls. People needed to get the bet back without a tray: {next(c for c in range(3,50) if k*(c-2)**cur>1)}')
say(f'   pay by number (no tray): '+', '.join(f'{c} = {k*(c-2)**cur:.2f}x' for c in(3,4,5,6,8,10,15,20,30,40)))
say(f'   on the {(Cn==0).mean():.0%} of spins when he pushes a steady person: at least 2 wobbly people were joined to him in {(miss>=2).mean():.1%}, at least 9 (a fall worth the bet) in {(miss>=9).mean():.1%}; average {miss.mean():.1f}')
b2=B[B<20000];say(f'   biggest bonus that is not the top win: {b2.max():,.0f}x; bonuses between 2,000x and 19,999x: {((B>=2000)&(B<20000)).sum()} of {NB:,}; money in the top win: {(B>=20000).mean()*20000/avg:.0%} of the bonus')
say(f'   pushes in a bonus: average {pu.mean():.1f}, 1 in 100 bonuses has {np.quantile(pu,.99):.0f}+; pushes that drop nobody: {1-good.sum()/pu.sum():.0%}')
z=(Cn>=3);r=100;say(f'   100 spins in a row: average {100*(Cn>0).mean():.0f} with any fall, {100*(W>1).mean():.0f} that pay above the price; longest run without a fall in 100 spins, typical: {int(np.median([max(len(s) for s in "".join("1" if x else "0" for x in Cn[i*100:i*100+100]>0).split("1")) for i in range(2000)]))}')
# ---------- C: my change. The pushed person ALWAYS falls, fewer wobbly people, pays from 4.
say('\nC. ONE CHANGE: the pushed person always falls, wobbly share drawn between lo and hi, pays from a fixed number')
for lo,hi,mn in((.05,.45,4),(.05,.5,5),(.1,.45,5),(.05,.55,5)):
    n=40000;q=lo+(hi-lo)*g.random(n);c=spread(push_one(n),g.random((n,7,7))<q[:,None,None],None).sum((1,2))
    say(f'   wobbly {lo:.0%}-{hi:.0%}, pays from {mn}: nothing {(c<mn).mean():.1%} | somebody falls 100% | only he falls {(c==1).mean():.0%} | 10+ fall {odds((c>=10).mean())} | 20+ {odds((c>=20).mean())} | 30+ {odds((c>=30).mean())} | all 49 {odds((c==49).mean())}')
say(f'\ntime {time.time()-t0:.0f}s')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'mech_topple_out.txt'),'w',encoding='utf8').write('\n'.join(out))
