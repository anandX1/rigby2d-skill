"""Part 2: launch curves and how much the studio explains. Full census, releases Oct 2025 - Nov 2026. python -X utf8 launch.py"""
import pickle,sys
from common import *
from mathstats import *
d,pl,tu,be=pickle.load(open(os.path.join(C,'panel.pkl'),'rb'));R={}
n=len(d);ix=np.arange(n);mi=d.mi.values
d['m0']=[pl[i,j] if j>=0 else np.nan for i,j in zip(ix,mi)];d['m1']=[pl[i,j+1] if 0<=j<35 else np.nan for i,j in zip(ix,mi)]
d['launch']=d[['m0','m1']].max(axis=1)
rk=d.studio_rank_release;d['band']=np.select([rk<=25,rk<=100,rk>100],['1 top 25','2 rank 26-100','3 rank over 100'],'4 no earlier turnover')
d['small']=(rk>100)|rk.isna()
g=d[(d.m>='2025-10')&(d.m<='2026-11')].copy()
print('releases',len(g),'studios',g.studio.nunique());print('\nLAUNCH PLAYERS (better of release month and next month), percentiles')
def pc(v):return ' '.join(f'{x:,.0f}' for x in np.percentile(v,[10,25,50,75,90,95,99]))
for per,a,b in(('Oct25-Mar26','2025-10','2026-03'),('Apr-Jul26','2026-04','2026-07'),('Aug-Sep26','2026-08','2026-09'),('Oct26','2026-10','2026-10'),('Nov26','2026-11','2026-11')):
    for bd,x in g[(g.m>=a)&(g.m<=b)].groupby('band'):print(per,bd,len(x),'|',pc(x.launch),'| >=1K',f'{(x.launch>=1000).mean():.0%}','>=10K',f'{(x.launch>=10000).mean():.1%}')
print('\nDECAY by calendar month: players in month k after release / launch players. Median (25-75, 90th). Launch>=100')
for bd in sorted(d.band.unique()):
    for k in(2,3,4,6,9):
        x=g[(g.band==bd)&(g.mi+k<=34)&(g.launch>=100)]   # up to Nov 2026, the last full month
        if len(x)<20:continue
        v=np.array([pl[i,j+k] for i,j in zip(x.index,x.mi)])/x.launch.values;q=np.percentile(v,[25,50,75,90]);print(bd,'month+',k,'n',len(x),f'{q[1]:.3f} ({q[0]:.3f}-{q[2]:.3f}, {q[3]:.3f})')
# --- studio share of the variance, within release week
print('\nSTUDIO SHARE of differences in log players, after removing the release week')
def icc0(c,w,y):
    """Random-effects ANOVA share between studios (studios with 2+ games)."""
    z=demean(y,[w])[:,0];N=np.bincount(c).astype(float);k=len(N);tot=N.sum();m=np.bincount(c,z)/N
    mb=(N*(m-z.mean())**2).sum()/(k-1);mw=((z-m[c])**2).sum()/(tot-k);n0=(tot-(N**2).sum()/tot)/(k-1);vb=max(0,(mb-mw)/n0);return vb/(vb+mw)
def show(lab,x):
    x=x.copy();y=np.log10(x.launch.values+1);
    m=x.groupby('studio').key.transform('size')>=2;x2=x[m];y2=y[m.values];c=pd.factorize(x2.studio)[0];w=x2.week.values;i=icc0(c,w,y2);r=np.random.default_rng(1);o=np.argsort(c,kind='stable');grp=np.split(o,np.cumsum(np.bincount(c))[:-1]);B=[]
    for _ in range(300):
        pick=r.integers(0,len(grp),len(grp));idx=np.concatenate([grp[s] for s in pick]);B.append(icc0(np.repeat(np.arange(len(pick)),[len(grp[s]) for s in pick]),w[idx],y2[idx]))
    # looking forward only: can the studio's EARLIER games predict this one?
    z=demean(y,[x.week.values])[:,0];q=pd.DataFrame(dict(s=x.studio.values,w=x.week.values,z=z)).reset_index(drop=True);q['o']=range(len(q));wk=q.groupby(['s','w']).z.agg(['sum','size']).groupby(level=0).cumsum().groupby(level=0).shift(1)
    q=q.join(wk,on=['s','w']);k=q['size']>0;p=q[k]['sum']/(q[k]['size']+1.5);c=np.corrcoef(p,q[k].z)[0,1]
    print(f'{lab}: games {len(x)}, in studios with 2+ games {len(x2)} ({x2.studio.nunique()} studios); studio share {i:.0%} (95% {np.percentile(B,2.5):.0%}-{np.percentile(B,97.5):.0%}); earlier games alone predict {c*c:.0%} (n={k.sum()})');return i
show('all',g);top3=g.groupby('studio').turnover_all.sum().nlargest(3).index.tolist();print('three biggest',top3)
show('without three biggest',g[~g.studio.isin(top3)]);show('without top-25-at-release',g[g.band!='1 top 25']);show('small only (rank over 100 or none)',g[g.small]);show('small, Aug-Nov 2026',g[g.small&(g.m>='2026-08')])
# --- does the size band / previous turnover do the same job?
x=g;y=np.log10(x.launch+1);lt=np.log10(x.studio_prev_turnover.clip(0)+1)
def r2(cols,s=x,yy=None):
    yy=np.log10(s.launch+1);Z=demean(np.c_[yy]+0,[s.week.values]);X=demean(cols,[s.week.values]);b=np.linalg.lstsq(X,Z,rcond=None)[0];return 1-((Z-X@b)**2).sum()/(Z**2).sum()
for lab,s in(('all',g),('small',g[g.small])):
    l=np.log10(s.studio_prev_turnover.clip(0)+1).values;none=(s.studio_prev_turnover<=0).astype(float).values;ex=np.log10(s.studio_games_before+1).values;pp=np.log10(s.studio_prev_players.clip(0)+1).values
    print(lab,'variance explained within a week: last month turnover',f'{r2(np.c_[l,none],s):.0%}','+ games before',f'{r2(np.c_[l,none,ex],s):.0%}','+ last month players',f'{r2(np.c_[l,l**2,none,ex,pp,pp**2],s):.0%}')
