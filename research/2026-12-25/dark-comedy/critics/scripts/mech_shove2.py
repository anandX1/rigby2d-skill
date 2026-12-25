"""Critic 2: tests my one change to SHOVE (when ONE shove would pay he always gives it), counts who makes the wins, and rounds pays to Stake's 0.10x steps for Shove and Topple. python -X utf8 mech_shove2.py"""
import os
H=os.path.dirname(os.path.abspath(__file__));s=open(H+'/mech_shove.py',encoding='utf8').read();exec(s[:s.index("S=ns['strips']();TB")].replace('__file__','"'+H.replace(os.sep,'/')+'/x"'))
S=ns['strips']();TB[id(S)]=table(S);T3,D3=TB[id(S)];N=200000
def main(always,other,k):
    o=g.integers(0,60,(N,5));x=pay(S,o);lose=x==0;D=D3[:,o[:,0],o[:,1],o[:,2]];one=lose&(D==1).any(0)&always;y=np.zeros(N);d=np.zeros(N,int)
    i=np.flatnonzero(one);p=o[i].copy();r=(D[:,i]==1).argmax(0);p[np.arange(len(i)),r]=(p[np.arange(len(i)),r]-1)%60;y[i]=pay(S,p);d[i]=1
    j=np.flatnonzero(lose&~one&(g.random(N)<other));y[j],d[j]=try_shove(S,o[j]);w=np.where(d>0,y,x)*k*(1+d);return w,d
for name,a,b,k in(('as published',False,.215,.42),('changed: always the last shove',True,.215,.42),('changed, pays cut to the old return',True,.215,.38)):
    w,d=main(a,b,k);act=d>0;v=np.round(w,1);say(f'{name}: spins return {w.mean():.3f} +- {w.std()/N**.5:.3f}, in 0.10x steps {v.mean():.3f}; nothing {(v==0).mean():.1%}; act {odds(act.mean())}; above the price {(v>1).mean():.1%}; acts at or below the price {(v[act]<=1).mean():.0%}; wins made by the act {act[w>0].mean():.0%}; shoves per act {d[act].mean():.1f}; 10x+ {odds((w>=10).mean())}')
c=np.arange(50);f=.036*np.maximum(c-2.,0)**1.62;say('Topple pays in 0.10x steps, no tray: '+', '.join(f'{i}: {round(f[i],1):.1f}x' for i in(3,4,5,6,7,8,9,10,12,15,20)))
say(f'time {time.time()-t0:.0f}s');open(H+'/mech_shove2_out.txt','w',encoding='utf8').write('\n'.join(out))
