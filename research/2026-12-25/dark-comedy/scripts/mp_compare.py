"""10-MATHS-PROVEN step 5. Do any base-game maths numbers go with players coming back?
Outcome: days played per player over 30 days to 23 December 2026, divided by the middle of the 81 games closest in age (same rule as rank_proven.py).
Maths: base tables of the atlas games. Checked with everybody, without studios with reported or rumoured creator owners, and by where the proven games sit.
python -X utf8 mp_compare.py -> cache/maths/compare.json"""
import json,os,sys,datetime as dt,statistics as st
import numpy as np
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H)
import mp_tables as M
from mp_tables import atlas,modes,measure
from mp_sim import longest
d=json.load(open(os.path.join(H,'../../category-dec25/cache-look/details.json'),encoding='utf8'));T=dt.date(2026,12,23);R=[]
for k,g in d.items():
    if not g or not g.get('facts') or not g.get('tot') or not g['facts'].get('released'):continue
    f,t=g['facts'],g['tot'];p=t['players'];days=[x for x in g['days'] if x['players']];age=(T-dt.date.fromisoformat(f['released'][:10])).days
    if p<1000 or age<21 or len(days)<20:continue
    R.append(dict(k=k,p=p,age=age,dpp=sum(x['players'] for x in days)/p,bpp=t['bets']/p,hold=st.mean([x['players'] for x in days][-8:-1])/st.mean([x['players'] for x in days][:7])))
R.sort(key=lambda r:r['age'])
for i,r in enumerate(R):w=R[max(0,i-40):i+41];r['adj']=r['dpp']/st.median(x['dpp'] for x in w);r['badj']=r['bpp']/st.median(x['bpp'] for x in w)
Y={r['k']:r for r in R}
CLEAN=['twist/40-tongue-game','twist/48-bank-basher-2','paperclip/lazy-vampire','paperclip/midas-squares','evoslot/haunted_duels','coreffect-interactive/candy-swipe'];TIED=['donut-gaming/ganja-snail','donut-gaming/rack-city-baddies','valkyrie/odins-vault']
OWN={'donut-gaming','valkyrie','meta-gaming','infinity-labs','elevation','lucky-labs','maverick-studios','all-or-nothing'}
def rank(v):
    v=np.asarray(v,float);o=np.argsort(v);r=np.empty(len(v));r[o]=np.arange(len(v));
    for u in np.unique(v):r[v==u]=r[v==u].mean()
    return r
def rho(a,b):return float(np.corrcoef(rank(a),rank(b))[0,1])
F=['rtp','no_win','below','above','median_win','ge2','ge5','ge10','ge50','ge100','ge1000','mid','tail','sd_bet','max','end_up','ever_up','life','gap','ways','top_price']
NAME=dict(rtp='money back',no_win='spins that pay nothing',below='spins that pay under the bet',above='spins that beat the bet',median_win='middle paying spin',ge2='2x or more',ge5='5x or more',ge10='10x or more',ge50='50x or more',ge100='100x or more',ge1000='1,000x or more',mid='money from 10-100x wins',tail='money from 100x+ wins',sd_bet='spread (SD)',max='biggest win',end_up='100 spins end ahead',ever_up='ahead at some point in 100 spins',life='how long 100 bets last',gap='missing 5-10x step',ways='ways to play',top_price='dearest way to play')
if __name__=='__main__':
    X={};rng=np.random.default_rng(5)
    for g,Ms in atlas.tables().items():
        b=None
        for n,c,x,p,m in modes(g):
            if c==1 and (b is None or n.lower()=='base'):b=(x,p,m)
            if b and n.lower()=='base':break
        if b is None:continue
        x,p,m=b;q=measure(x,p,1,m['rtp']);s=q['split'];cu=np.cumsum(p/p.sum());w=x[np.minimum(np.searchsorted(cu,rng.random((4000,400)),side='right'),len(x)-1)];bal=np.cumsum(w-1,1);dead=bal<-99+1e-9
        q.update(mid=s['10-25']+s['25-50']+s['50-100'],tail=s['100-250']+s['250-1000']+s['1000+'],end_up=float((bal[:,99]>1e-9).mean()),ever_up=float((bal[:,:100]>1e-9).any(1).mean()),life=float((~dead.any(1)).mean()),gap=float((q['ge10'])/max(q['ge5'],1e-12)),ways=len({(k['mode'].split('_')[0],k['cost_x']) for k in Ms}),top_price=max(k['cost_x'] for k in Ms));X[g]=q
    out={'n':len(X),'winners':{},'links':{}}
    print(len(X),'atlas base tables;',sum(g in Y for g in X),'have 30-day player numbers')
    print('\nWhere the proven games sit among all atlas games (percent of games below them)');print(f"{'':34}"+' '.join(g.split('/')[1][:11].rjust(11) for g in CLEAN+TIED)+'   middle game')
    for f in F:
        v=np.array([X[g][f] for g in X]);r=[float((v<X[g][f]*(1-1e-7)).mean()+.5*(np.abs(v-X[g][f])<=abs(X[g][f])*1e-7).mean()) for g in CLEAN+TIED];out['winners'][f]=dict(zip(CLEAN+TIED,r));out['winners'][f]['middle']=float(np.median(v));out['winners'][f]['values']={g:X[g][f] for g in CLEAN+TIED}
        print(f'{NAME[f]:34}'+' '.join(f'{100*a:10.0f}%' for a in r)+f'   {np.median(v):.4g}')
    for label,S in(('all games',[g for g in X if g in Y]),('without creator-tied studios',[g for g in X if g in Y and g.split('/')[0] not in OWN]),('also without our ten winners',[g for g in X if g in Y and g.split('/')[0] not in OWN and g not in CLEAN])):
        y=np.array([Y[g]['adj'] for g in S]);pr=np.random.default_rng(1);print(f'\n{label}: {len(S)} games. Link (rank correlation) with coming back; "luck" = how often shuffled data looks as strong');o=[]
        null=np.array([[0]*len(F)],float);V=np.array([rank([X[g][f] for g in S]) for f in F]);V=(V-V.mean(1,keepdims=True));V/=np.sqrt((V**2).sum(1,keepdims=True))+1e-12;ry=rank(y);ry=ry-ry.mean();ry/=np.sqrt((ry**2).sum());real=V@ry;null=np.abs(np.array([V@pr.permutation(ry) for _ in range(4000)]))
        stu={}
        for f,r,j in zip(F,real,range(len(F))):
            one=float((null[:,j]>=abs(r)).mean());fam=float((null.max(1)>=abs(r)).mean());o.append((abs(r),f,float(r),one,fam))
        out['links'][label]={f:dict(rho=r,luck=a,luck_after_21_tries=b) for _,f,r,a,b in o}
        for _,f,r,a,b in sorted(o,reverse=True)[:9]:print(f'  {NAME[f]:34} {r:+.2f}  luck {a*100:.1f}%, after trying {len(F)} numbers {b*100:.0f}%')
    out['outcome']={g:dict(adj=Y[g]['adj'],badj=Y[g]['badj'],hold=Y[g]['hold'],players=Y[g]['p'],age=Y[g]['age']) for g in X if g in Y}
    json.dump(out,open(M.C+'/compare.json','w'),indent=0)
