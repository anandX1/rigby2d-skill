"""How much of the outcome can be explained on games the model never saw? Train on earlier releases, test on later ones."""
import pickle
from common import *
import numpy as np,pandas as pd
from mathstats import *
import models as MO
d=MO.prep(pickle.load(open(os.path.join(C,'master.pkl'),'rb')))
def wk(x,cols):return demean(x[cols].values.astype(float),[x.week.values])
def ridge(A,y,l):return np.linalg.solve(A.T@A+l*np.eye(A.shape[1]),A.T@y)
def r2(y,p):return 1-((y-p)**2).sum()/(y**2).sum()
def studio_past(x,z):
    """Shrunken average (within-week residual) of the studio's games from earlier weeks."""
    q=pd.DataFrame(dict(s=x.studio.values,w=x.week.values,z=z));g=q.groupby(['s','w']).z.agg(['sum','size']).groupby(level=0).cumsum().groupby(level=0).shift(1);q=q.join(g,on=['s','w']);return np.nan_to_num((q['sum']/(q['size']+1.5)).values),(q['size'].fillna(0)>0).astype(float).values
DES=['p_weekend','p_later_in_week','p_games_same_week','p_sequel','p_1000_in_name','p_name_words','p_name_chars','p_all_caps','p_page_text','p_max_win','p_max_50k_plus','p_max_under_10k','p_sd','p_rtp']+[f'p_theme_{t}' for t in('flirty','meme','crime','job','horror','myth','animal','food','holiday','versus','sport','scifi','western','classic','asian','money')]
PR=['p_modes','p_base_choices','p_cheap_bets','p_buys','p_top_price','p_cheapest_buy','p_crumbs','p_nothing','p_beats_bet','p_max_odds']
def go(lab,x,out,cut,design):
    x=x[x[out].notna()].sort_values(['rdate','key']).reset_index(drop=True);X=x[design].astype(float);X=X.fillna(X.median()).fillna(0);X=(X-X.mean())/(X.std()+1e-9)
    y=demean(x[out].values,[x.week.values])[:,0];C1=demean(x[MO.CTRL[out]].values.astype(float),[x.week.values]);C1=C1/(C1.std(0)+1e-9);sp,has=studio_past(x,y);Dz=demean(X.values,[x.week.values]);S=np.c_[sp,has]
    tr=(x.released<cut).values;te=~tr
    if te.sum()<60 or tr.sum()<100:print(lab,'too thin',tr.sum(),te.sum());return
    def fit(A):
        best=max((3,30,300,3000),key=lambda l:np.mean([r2(y[tr][v],A[tr][v]@ridge(A[tr][~v],y[tr][~v],l)) for v in [pd.factorize(x.studio[tr])[0]%5==i for i in range(5)]]));return r2(y[te],A[te]@ridge(A[tr],y[tr],best))
    a=fit(C1);b=fit(np.c_[C1,S]);c=fit(Dz);e=fit(np.c_[C1,S,Dz]);r=np.random.default_rng(0);print(f"{lab:46} train {tr.sum()} test {te.sum()} | size+history {a:.0%} | + studio's own earlier games {b:.0%} | design choices alone {c:.0%} | everything {e:.0%} | unexplained {1-e:.0%}")
fs=d[(d.in_fair_sample==1)&d.rtp.notna()]
print('Share of within-week differences explained on UNSEEN later games')
for lab,f in(('all',fs),('clean',fs[fs.clean==1]),('small',fs[fs.small==1]),('small clean',fs[(fs.small==1)&(fs.clean==1)])):
    go('launch players, '+lab,f,'Y_reach','2026-10-25',DES)
fp=fs[fs.n_modes.notna()&(fs.released>='2026-09-01')]
for lab,f in(('all',fp),('small',fp[fp.small==1])):go('launch players incl. prices and odds, '+lab,f,'Y_reach','2026-11-05',DES+PR)
g=d[(d.players_all>=1000)&d.rtp.notna()]
for lab,f in(('all',g),('clean',g[g.clean==1]),('small clean',g[(g.clean==1)&(g.small==1)])):
    for o in('Y_days','Y_keep','Y_bets'):go(o+' '+lab,f,o,'2026-10-25' if o!='Y_keep' else '2026-08-15',DES)
    go('Y_days incl. prices and odds '+lab,f[f.n_modes.notna()],'Y_days','2026-11-05',DES+PR);go('Y_bets incl. prices and odds '+lab,f[f.n_modes.notna()],'Y_bets','2026-11-05',DES+PR)
