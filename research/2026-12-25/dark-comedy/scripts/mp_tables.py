"""10-MATHS-PROVEN step 3. Exact numbers per way to play, from the saved Engine outcome tables (atlas/data/tables.json, saved 13-17 December 2026).
python -X utf8 mp_tables.py -> cache/maths/modes.json, maths-proven.csv. Wins are in multiples of the PRICE unless the name says _bet."""
import json,os,sys,csv,math,re
import numpy as np
H=os.path.dirname(os.path.abspath(__file__));A=os.path.join(H,'../../../../studio/library/maths/atlas');sys.path.insert(0,A)
import atlas
C=os.path.join(H,'../cache/maths')
WIN=['twist/40-tongue-game','paperclip/lazy-vampire','twist/48-bank-basher-2','paperclip/midas-squares','evoslot/haunted_duels','coreffect-interactive/candy-swipe','mirror-image-gaming/drop-the-boss-2-maralago','donut-gaming/ganja-snail','donut-gaming/rack-city-baddies','valkyrie/odins-vault']
B=[0,1,2,5,10,25,50,100,250,1000,1e12];BN=['0-1','1-2','2-5','5-10','10-25','25-50','50-100','100-250','250-1000','1000+']
def lut(path,price=1):
    a=np.loadtxt(path,delimiter=',');x,i=np.unique(a[:,2],return_inverse=True);w=np.bincount(i,a[:,1]);x=x/100/price
    if x[0]>0:x=np.r_[0,x];w=np.r_[0,w]
    return x,w/w.sum()
def measure(x,p,cost,rtp=None):
    P=lambda t:float(p[x>=t*.99999].sum());r=float((x*p).sum());pos=x>0;o=np.argsort(x);xs,ps=x[o],p[o];q=ps*(xs>0);c=np.cumsum(q)/q.sum() if q.sum() else np.zeros_like(q)
    med=float(xs[np.searchsorted(c,.5)]) if q.sum() else None;ca=np.cumsum(ps)
    d=dict(rtp=rtp or r,no_win=float(p[~pos].sum()),below=float(p[pos&(x<.99999)].sum()),above=float(p[x>1.00001].sum()),median_win=med,median_all=float(xs[min(np.searchsorted(ca,.5),len(xs)-1)]),
        **{f'ge{t}':P(t) for t in(1,2,5,10,50,100,1000)},under_quarter=float(p[x<.25].sum()),sd_bet=float(math.sqrt(max(0,(p*(x-r)**2).sum()))*cost),max=float(x.max()),max_one_in=float(1/p[x>=x.max()*.9999].sum()))
    d['split']={n:round(float((x*p)[(x>=a*.99999)&(x<b*.99999)].sum())/r,4) for a,b,n in zip(B,B[1:],BN)};return d
def modes(g):
    """(name, cost, x, p, official row) for each way to play; Candy Swipe's boards are averaged with equal weight, which is our assumption."""
    T=atlas.tables().get(g)
    if g.startswith('coreffect-interactive/candy'):
        O={}
        for m in T:
            k='base' if m['mode'].startswith('base') else 'ante' if m['mode'].startswith('ante') else 'feature_move' if m['mode'].startswith('feature') else 'multi_bonus' if m['mode'].startswith('multi') else 'ice_bonus';O.setdefault(k,[]).append(m)
        for k,M in O.items():
            X=[];Q=[]
            for m in M:x,p,_=atlas.dist(m);X.append(x);Q.append(p/len(M))
            x,i=np.unique(np.concatenate(X),return_inverse=True);yield k,M[0]['cost_x'],x,np.bincount(i,np.concatenate(Q)),dict(rtp=float(np.mean([m['rtp'] for m in M])),n=len(M))
        return
    for m in T or []:
        x,p,_=atlas.dist(m);yield m['mode'],m['cost_x'],x,p,m
if __name__=='__main__':
    S=json.load(open(os.path.join(H,'../../category-dec25/cache-look/details.json'),encoding='utf8'));D={};rows=[]
    for g in WIN:
        D[g]={}
        if g not in atlas.tables():continue
        for n,c,x,p,m in modes(g):
            d=measure(x,p,c,m['rtp'])
            if 'max_win_one_in' in m:d.update(max=m['max_win_x']/c,max_one_in=m['max_win_one_in'],no_win=m['bust_pct']/100,ge1=m['stake_back_pct']/100,above=m['net_win_pct']/100);d['below']=1-d['no_win']-d['ge1']
            d['cost']=c;d['family']=atlas.family(atlas.feats(x,p),c,m.get('distinct_payouts') or 0);D[g][n]=d
    D['mirror-image-gaming/drop-the-boss']={}
    for n,c,f in(('base',1,'base'),('ante',5,'lullaby'),('chaos',100,'blast')):
        x,p=lut(os.path.join(H,f'../../../../games/dung-roller/math/research_v20/out/dtb_reference/lookUpTable_{f}_0.csv'),1);x=x/c;D['mirror-image-gaming/drop-the-boss'][n]=dict(measure(x,p,c),cost=c)
    json.dump(D,open(C+'/modes.json','w'),indent=0)
    for g in D:
        off=(S.get(g) or {}).get('facts',{}).get('standardDeviation')
        for n,d in D[g].items():
            if n.endswith(('_LOW','_HIGH')) :continue
            print(f"{g.split('/')[1][:16]:16} {n[:16]:16} {d['cost']:>5} rtp {d['rtp']*100:.2f} 0:{d['no_win']*100:5.1f} <1:{d['below']*100:5.1f} >1:{d['above']*100:5.2f} med {d['median_win']:.2f} "+' '.join(f"{t}x:{(1/d[f'ge{t}'] if d[f'ge{t}'] else 0):,.0f}" for t in(2,5,10,50,100,1000))+f" sd {d['sd_bet']:.1f}{f'({off:.1f})' if off and d['cost']==1 else ''} <¼ {d['under_quarter']*100:.0f}% max {d['max']:,.0f} 1in {d['max_one_in']:,.0f}")
