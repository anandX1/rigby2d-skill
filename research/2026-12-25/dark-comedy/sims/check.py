"""Known-answer tests: exact sums worked out separately, against the simulator with the act switched off. python -X utf8 check.py"""
import numpy as np,mechsim as M
from math import comb
bad=0
def t(name,got,exact,se):
    global bad;ok=abs(got-exact)<4*se+1e-12;bad+=not ok;print(f"{'pass' if ok else 'FAIL'}  {name}: simulated {got:.5f}, exact {exact:.5f}, error allowed {4*se:.5f}")
def lineret(p):                                            # one line, 5 reels, symbol i with chance p[r][i]
    s=0.
    for i in range(11):
        a=p[0][i]*p[1][i]*p[2][i]
        s+=a*(1-p[3][i])*M.SP[i,0]+a*p[3][i]*(1-p[4][i])*M.SP[i,1]+a*p[3][i]*p[4][i]*M.SP[i,2]
    return 15*s
n=300000
p=[np.bincount(r,minlength=11)/len(r) for r in M.ST]
w=M.many_shove(False,np.array([1.,0,0,14,7,1,100]),M.ST,n,5)[:,0];t('shove, no shoves: return',w.mean(),lineret(p),w.std()/n**.5)
q=[M.CW/M.CW.sum()]*5
w=M.many_between(False,np.array([1.,0,0,5,1,0,0,100,0]),n,5)[:,0];t('between, nobody there: return',w.mean(),lineret(q),w.std()/n**.5)
# ban: chance that nothing pays in 30 random guests = no kind has 8 or more
b=M.BW/M.BW.sum();f=np.zeros(31);f[0]=1;left=1.
for x in b:                                                # one kind at a time, conditional binomial
    r=min(1,x/left);g=np.zeros(31)
    for u in range(31):
        if f[u]:
            for k in range(0,min(7,30-u)+1):g[u+k]+=f[u]*comb(30-u,k)*r**k*(1-r)**(30-u-k)
    f=g;left-=x
w=M.many_ban(False,np.array([1.,0,3,0,0,10,1]),n,5)[:,0];t('ban, nobody banned: share of spins paying nothing',(w==0).mean(),f[30],(f[30]*(1-f[30])/n)**.5)
P=lambda a,q:np.array([1.,a,q,q,0,1,0,0,0,0,0,0])
c=M.many_topple(False,P(1,1.),2000,5)[:,2];t('topple, everyone wobbly: number who fall',c.mean(),49,0)
qq=.4;ex=(25*(1-qq)**4+20*(1-qq)**3+4*(1-qq)**2)/49
c=M.many_topple(False,P(1,qq),n,5)[:,2];t('topple, 40% wobbly: share where only one falls',(c==1).mean(),ex,(ex*(1-ex)/n)**.5)
# walls: chance of a win on the first 3x3 room, all 10^9 boards summed reel set by reel set
v=M.WW/M.WW.sum();from itertools import product,combinations_with_replacement as cw
S={}
for a in product(range(10),repeat=3):k=frozenset(a);S[k]=S.get(k,0)+v[a[0]]*v[a[1]]*v[a[2]]
I={}
for a,x in S.items():
    for d,y in S.items():
        k=a&d
        if k:I[k]=I.get(k,0)+x*y
ex=sum(x*y for a,x in I.items() for d,y in S.items() if a&d)
c=M.many_walls(False,np.array([1.,0,1.,5,1,0,0,0]),n,5)[:,1];t('walls, first room only: chance of a win',(c>0).mean(),ex,(ex*(1-ex)/n)**.5)
print('ALL PASS' if not bad else f'{bad} FAILED')
