"""Critic 2: runs the study's own code (read only, nothing written into sims/) for Walls, Between and Ban at a small size, and counts what its table leaves out.
NUMBA_CACHE_DIR must point outside sims/.  python -B -X utf8 mech_rest.py"""
import os,sys,time
H=os.path.dirname(os.path.abspath(__file__));assert os.environ.get('NUMBA_CACHE_DIR');sys.dont_write_bytecode=True;sys.path.insert(0,H+'/../../sims')
import numpy as np,mechsim as M
out=[];t0=time.time()
def say(s):print(s,flush=True);out.append(s)
for game in(sys.argv[1:] or ['walls','between','ban']):
    B=M.run(game,False,200000,5);X=M.run(game,True,20000,6);w=B[:,0];a=B[:,1];b=X[:,0];act=a>0;pr=b.mean()/.96
    say(f'== {game}: return {w.mean()+b.mean()/220:.3f}, nothing {(w<.05).mean()-1/220:.1%}, act {act.mean():.1%} of spins')
    say(f'   spins with the act: pay nothing {(w[act]<.05).mean():.1%} | something, but at or below the price {((w[act]>=.05)&(w[act]<=1)).mean():.1%} | above the price {(w[act]>1).mean():.1%} | median {np.median(w[act]):.2f}x')
    say(f'   winning spins without the act: {((w>=.05)&~act).sum()/(w>=.05).sum():.0%} | most acts in one spin {a.max():.0f}; acts per acting spin: 1 = {(a[act]==1).mean():.0%}, 2 = {(a[act]==2).mean():.0%}, 3+ = {(a[act]>=3).mean():.0%}')
    c=b[b<20000];say(f'   bonus: average {b.mean():.0f}x, median {np.median(b):.0f}x, under half the price {(b<pr/2).mean():.0%}; biggest that is not the top win {c.max():,.0f}x; 3,000x to 19,999x: {(c>=3000).sum()} of 20,000; top win seen {(b>=20000).sum()}; bonuses with no act at all {(X[:,1]==0).mean():.1%}')
    if game=='walls':
        e=X[:,2];say(f'   bonus ends with the room at full size (7x6): {(e>=7).mean():.0%}; median by end size: '+', '.join(f'{int(z)}: {np.median(b[e==z]):.0f}x ({(e==z).mean():.0%})' for z in range(3,8) if (e==z).any()))
try:
    import psutil;say(f'memory {psutil.Process().memory_info().peak_wset/1e6:.0f} MB')
except Exception:pass
say(f'time {time.time()-t0:.0f}s');open(H+'/mech_rest_out.txt','a',encoding='utf8').write('\n'.join(out)+'\n')
