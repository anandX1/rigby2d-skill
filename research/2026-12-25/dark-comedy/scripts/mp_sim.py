"""10-MATHS-PROVEN step 4. What a player lives through, simulated from the saved outcome tables. Base game, fixed bet.
A) 5,000 sessions of 100 spins. B) 5,000 players with 100 bets, until broke or 1,000 spins. Fixed seed. python -X utf8 mp_sim.py -> cache/maths/sim.json (under a minute)"""
import json,os,sys,time
import numpy as np
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H)
import mp_tables as M
from mp_tables import atlas,WIN,modes,lut
SIB0={'twist/46-clock':(.857,.030),'paperclip/toon-biker':(.804,.080),'twist/58-samurai-dogs-2':(.828,.051),'valkyrie/tiki-wiki-wild':(.916,.042),'evoslot/pumpoween':(.740,.117),'paperclip/zephyrs-blessing':(.805,.063),'donut-gaming/cattle-clash':(.895,.028)}   # public page 25 December 2026: pays nothing, in profit
def longest(b):                                     # longest run of True per row
    best=np.zeros(b.shape[0],int);cur=np.zeros(b.shape[0],int)
    for j in range(b.shape[1]):cur=np.where(b[:,j],cur+1,0);best=np.maximum(best,cur)
    return best
def sim(x,p,seed=11,N=5000):
    r=np.random.default_rng(seed);c=np.cumsum(p/p.sum());draw=lambda n,k:x[np.minimum(np.searchsorted(c,r.random((n,k)),side='right'),len(x)-1)]
    w=draw(N,100);bal=np.cumsum(w-1,1);up=bal>1e-9;z=longest(w==0);l=longest(w<1);o={}
    o.update(dry_med=float(np.median(z)),dry_p90=float(np.percentile(z,90)),nobet_med=float(np.median(l)),nobet_p90=float(np.percentile(l,90)),ever_up=float(up.any(1).mean()),spins_up=float(up.sum(1).mean()),end_up=float(up[:,-1].mean()),end_med=float(np.median(bal[:,-1]+100)),
        see10=float((w>=10).any(1).mean()),see50=float((w>=50).any(1).mean()),see100=float((w>=100).any(1).mean()),best_med=float(np.median(w.max(1))),up_first10=float((np.cumsum(w[:,:10]-1,1)>1e-9).any(1).mean()))
    w=draw(N,1000);bal=100+np.cumsum(w-1,1);dead=bal<1-1e-9;first=np.where(dead.any(1),dead.argmax(1)+1,1001);peak=np.where(np.arange(1000)[None,:]<first[:,None],bal,-1e9).max(1)
    o.update(life_med=float(np.median(first)),life_p10=float(np.percentile(first,10)),life_p90=float(np.percentile(first,90)),broke200=float((first<=200).mean()),broke500=float((first<=500).mean()),alive1000=float((first>1000).mean()),doubled=float((peak>=200).mean()))
    return o
if __name__=='__main__':
    t=time.time();O={}
    for g in WIN:
        if g not in atlas.tables():continue
        for n,c,x,p,m in modes(g):
            if c==1 and (n.lower()=='base' or g.startswith('paperclip')):O[g+'|'+n]=sim(x,p)
    x,p=lut(os.path.join(H,'../../../../games/dung-roller/math/research_v20/out/dtb_reference/lookUpTable_base_0.csv'));O['mirror-image-gaming/drop-the-boss|base']=sim(x,p)
    for g,(z,pr) in SIB0.items():                   # only what the public page allows
        r=np.random.default_rng(3);w=r.random((5000,100));O[g+'|base']=dict(dry_med=float(np.median(longest(w<z))),dry_p90=float(np.percentile(longest(w<z),90)),only_zero_known=True)
    json.dump(O,open(M.C+'/sim.json','w'),indent=0)
    for k,o in O.items():print(f"{k.split('/')[1][:32]:32} "+(' '.join(f'{a}={b:.0f}' if b>1 or b==0 else f'{a}={b*100:.1f}%' for a,b in o.items())))
    print(round(time.time()-t),'s')
