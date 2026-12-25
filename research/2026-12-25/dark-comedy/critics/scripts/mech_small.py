"""Critic 2: small tests of the templates that were never simulated, and of my suggested changes. Plain numpy, own code. Settings marked D are my own guesses.
python -X utf8 mech_small.py"""
import numpy as np,time,os
t0=time.time();g=np.random.default_rng(909);out=[]
def say(s=''):print(s,flush=True);out.append(s)
odds=lambda p:f'1 in {1/p:,.0f}' if p else 'never seen'
# 9 STAGGER: 5x5, he comes in from the left edge, each step goes to a random side cell, he falls off when a step leaves the board
def walk(n,steps=400):
    seen=np.zeros((n,25),bool);r=g.integers(0,5,n);c=np.zeros(n,int);on=np.ones(n,bool);k=np.zeros(n,int);a=np.arange(n)
    for _ in range(steps):
        i=a[on]
        if not len(i):break
        seen[i,r[i]*5+c[i]]=True;k[i]+=1;m=g.integers(0,4,len(i));r[i]+=(m==0)*1-(m==1)*1;c[i]+=(m==2)*1-(m==3)*1
        on[i]=(r[i]>=0)&(r[i]<5)&(c[i]>=0)&(c[i]<5)
    return seen
s=walk(200000);n=s.sum(1);reel=s.reshape(-1,5,5).any(1)                        # seen[row*5+col]
say(f'STAGGER one walk, random steps: cells touched average {n.mean():.1f}, only 1 cell {(n==1).mean():.0%}, 8 or more {(n>=8).mean():.1%}, 15+ {odds((n>=15).mean())}, all 25 {odds((n==25).mean())}; reaches reel 3 {reel[:,2].mean():.0%}')
for sp in(8,10,15):
    b=np.zeros((40000,25),bool)
    for _ in range(sp):b|=walk(40000)
    z=b.sum(1);say(f'   bonus of {sp} walks, trail stays: cells wild at the end average {z.mean():.1f}, all 25 {odds((z==25).mean())}')
# 6 SIT: 6x5, 8+ anywhere, he covers 3x3 (D), all under him becomes the best kind below him. Weights and pays as in the study's Ban model
BW=np.array([6.5,7.5,8.5,9.5,11,12,12.5,13,13.5]);BW/=BW.sum()
b=g.choice(9,(100000,30),p=BW).astype(np.int8);x,y=g.integers(0,4,100000),g.integers(0,3,100000);cells=(x[:,None]+np.tile(np.arange(3),3))*5+y[:,None]+np.repeat(np.arange(3),3)
a=np.arange(100000)[:,None];best=b[a,cells].min(1);b2=b.copy();b2[a,cells]=best[:,None];cnt=(b2==best[:,None]).sum(1)
say(f'\nSIT 3x3 on 6x5: always 9+ of the best kind, so it always pays. Count 9: {(cnt==9).mean():.0%}, 10-11: {((cnt>9)&(cnt<12)).mean():.0%}, 12+: {(cnt>=12).mean():.0%}. Best kind is the top one {(best==0).mean():.0%}, one of the top three {(best<=2).mean():.0%} of the time')
b3=b.copy();x4,y4=g.integers(0,5,100000),g.integers(0,4,100000);c4=(x4[:,None]+np.array([0,0,1,1]))*5+y4[:,None]+np.array([0,1,0,1]);be=b3[a,c4].min(1);b3[a,c4]=be[:,None]
say(f'   a 2x2 seat pays only {((b3==be[:,None]).sum(1)>=8).mean():.0%} of the time (needs 8)')
# 10 PULL: 7x7, how many of the most common kind lie on a board
for k in(7,8,9):
    z=g.integers(0,k,(50000,49));m=np.stack([(z==i).sum(1) for i in range(k)],1).max(1);say(f'{"PULL 7x7, " if k==7 else "   "}{k} equal kinds: biggest group he could pull is never under {m.min()}, average {m.mean():.1f}, 16+ {odds((m>=16).mean())}, all 49 never. A pull always pays')
# 8 GRAB: exact. Prizes left lying in sight when his reach covers R of the 20 cells
from math import comb
say('\nGRAB 5x4: chance that at least one visible prize is out of reach: '+', '.join(f'reach {R//4} reels, {p} prizes {1-comb(R,p)/comb(20,p):.0%}' for R,p in((8,2),(8,3),(12,3),(12,4))))
# 1 TOPPLE changed: the pushed person ALWAYS falls, no hidden aim, no hidden steadiness
def spread(down,can):
    new=down
    while True:
        s=np.zeros_like(down);s[:,1:]|=new[:,:-1];s[:,:-1]|=new[:,1:];s[:,:,1:]|=new[:,:,:-1];s[:,:,:-1]|=new[:,:,1:];new=s&can&~down
        if not new.any():return down
        down=down|new
say('\nTOPPLE CHANGED, main game: the pushed person always falls; wobbly share drawn lo-hi each spin; 8 or more down pays')
for lo,hi in((.05,.45),(.05,.5),(.05,.55)):
    n=60000;d=np.zeros((n,49),bool);d[np.arange(n),g.integers(0,49,n)]=True;q=lo+(hi-lo)*g.random(n);c=spread(d.reshape(n,7,7),g.random((n,7,7))<q[:,None,None]).sum((1,2))
    say(f'   {lo:.0%}-{hi:.0%}: under 8 = nothing {(c<8).mean():.1%} | losing spins: only he falls {(c==1).sum()/(c<8).sum():.0%}, 2-4 {((c>1)&(c<5)).sum()/(c<8).sum():.0%}, 5-7 {((c>4)&(c<8)).sum()/(c<8).sum():.0%} | 8-11 {odds(((c>=8)&(c<12)).mean())} | 12-17 {odds(((c>=12)&(c<18)).mean())} | 18-25 {odds(((c>=18)&(c<26)).mean())} | 26+ {odds((c>=26).mean())} | most {c.max()}')
say('TOPPLE CHANGED, bonus: 6 already down, 3 pushes, pushed person always falls, N or more down in one push gives 3 pushes back; wobbly share the same for everybody, no steadier rule')
for qb,N in((.35,4),(.4,5),(.45,6),(.5,7),(.5,8)):
    n=20000;d=np.zeros((n,49),bool);d[np.arange(n)[:,None],g.random((n,49)).argsort(1)[:,:6]]=True;d=d.reshape(n,7,7);live=np.full(n,3);on=np.ones(n,bool);pu=np.zeros(n,int)
    while on.any():
        i=np.flatnonzero(on);dd=d[i];x=g.random((len(i),49));x[dd.reshape(-1,49)]=9;s=np.zeros((len(i),49),bool);s[np.arange(len(i)),x.argmin(1)]=True
        c=spread(s.reshape(-1,7,7),(g.random((len(i),7,7))<qb)&~dd);k=c.sum((1,2));d[i]=dd|c;live[i]=np.where(k>=N,3,live[i]-1);pu[i]+=1;on[i]=(live[i]>0)&(d[i].sum((1,2))<49)
    t=d.sum((1,2));say(f'   wobbly {qb:.0%}, {N}+ gives pushes back: down at the end average {t.mean():.0f}, half of the bonuses {np.quantile(t,.25):.0f}-{np.quantile(t,.75):.0f}, 40+ {odds((t>=40).mean())}, 45+ {odds((t>=45).mean())}, whole room {odds((t==49).mean())}; pushes {pu.mean():.1f}')
say(f'\ntime {time.time()-t0:.0f}s');open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'mech_small_out.txt'),'w',encoding='utf8').write('\n'.join(out))
