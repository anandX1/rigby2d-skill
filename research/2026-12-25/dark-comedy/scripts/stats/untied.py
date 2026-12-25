"""What fails least for a small studio with no ties? Universe: studio with no known creator or Stake tie, no earlier game of 10,000+ players in a month, released Oct 2025 - Nov 2026.
Observed counts are set against what games of the same release week and studio band gave (expected), because launches changed sharply in late September 2026.
python -X utf8 untied.py -> 9-failure-rates.csv"""
import pickle,csv,json
from common import *
import numpy as np,pandas as pd,ties,gametype as GT
from scipy.stats import chi2,poisson
from mathstats import demean,bh,ols
RNG=np.random.default_rng(7)
def load():
    d=pd.read_pickle(os.path.join(C,'master.pkl'));T=json.load(open(os.path.join(DC,'cache','mech','all_desc.json'),encoding='utf8'))
    d['T']=[t if len(t)>=150 else T.get(k,{}).get('text','') for k,t in zip(d.key,d.text)];d['type_name']=[GT.by_name(n) for n in d.name];d['type_text']=[GT.by_text(t) for t in d['T']];d['game_type']=np.where(d.type_name!='',d.type_name,d.type_text)
    d['game_type_source']=np.where(d.type_name!='','name',np.where(d.type_text!='','description',''));d['untied']=(~d.studio.isin(ties.TIED)).astype(int);d['push_group']=d.studio.isin(ties.PUSH).astype(int)
    months=pd.period_range('2024-01','2026-12',freq='M').astype(str).tolist();first=21                      # monthly player counts start October 2025
    mp=[[int(v) for v in s.split(';')] for s in d.monthly_players];d['best_month']=[max(v) if v else 0 for v in mp]
    hit={};before=[]                                                                                        # month index in which the studio first had a 10,000-player game
    order=d.sort_values('rdate');H={}
    for s,m,v in zip(order.studio,order.m,[mp[i] for i in d.index.get_indexer(order.index)]):
        j0=max(months.index(m),first);k=[j0+q for q,x in enumerate(v) if x>=10000]
        H.setdefault(s,[]).append((months.index(m),k[0] if k else 999))
    pos={};res={}
    for i,s,m in zip(order.index,order.studio,order.m):
        n=pos.get(s,0);pos[s]=n+1;j=months.index(m);res[i]=int(any(h<=j for _,h in H[s][:n]))
    d['earlier_hit']=pd.Series(res);return d
def prep(d,push=True):
    u=d[(d.untied==1)&(d.earlier_hit==0)&(d.m>='2025-10')&(d.m<='2026-11')&(d.launch_players>0)].copy()
    if not push:u=u[u.push_group==0]
    for q in(1000,5000,10000):u[f'g{q}']=(u.best_month>=q)*1.
    lt=np.log10(u.studio_prev_turnover.clip(lower=0)+1);Z=np.c_[np.log10(u.launch_players+1),lt,lt**2,u.studio_band.isin(['top25','26-100']),u.studio_band=='none',np.log10(u.studio_games_before+1)].astype(float)
    R=demean(Z,[u.week.values]);b=np.linalg.lstsq(R[:,1:],R[:,0],rcond=None)[0];u['xn']=10**(R[:,0]-R[:,1:]@b);u['g4x']=(u.xn>=4)*1.
    a=u[(u.players_30d>=200)&(u.age_days>=30)].sort_values('age_days');lx=np.log10(a.days_per_player_30d.values);med=np.array([np.median(lx[max(0,i-100):i+101]) for i in range(len(a))]);u['days_vs_age']=pd.Series(10**(lx-med),index=a.index)
    k=u[(u.launch_players>=500)&u.month2_share.notna()];u['kept_vs_month']=(k.month2_share+.002)/(k.groupby('m').month2_share.transform('median')+.002)
    u['alive']=np.where(u.age_days>=60,(u.players_30d>=1000)*1.,np.nan);u['alive300']=np.where(u.age_days>=60,(u.players_30d>=300)*1.,np.nan);u['cell']=u.m+u.studio_band.map({'top25':'a','26-100':'a','over100':'b','none':'c'})+np.where(u.m>='2026-09',u.week.astype(str),'');return u
OUTS=['g1000','g5000','g10000','g4x','alive','alive300']
def table(u,mask,label,base=None,rows=None,kind='',minn=8,boots=600):
    """One line per group. exp = mean of the same release cell inside `base` (the games the group could be compared with)."""
    b=u if base is None else u[base];g=u[mask] if base is None else u[mask&base];n=len(g);o=dict(kind=kind,group=label,games=n,studios=g.studio.nunique())
    if n<minn:rows.append(o);return
    c=pd.factorize(g.studio)[0];S=c.max()+1;cnt=np.bincount(c);w=1/cnt[c]
    for q in OUTS:
        ok=g[q].notna().values;m=b[b[q].notna()].groupby('cell')[q].mean();mm=b[b[q].notna()].groupby('m')[q].mean();e=g.cell.map(m).fillna(g.m.map(mm)).values.astype(float);y=np.nan_to_num(g[q].values.astype(float));e=np.where(ok,np.nan_to_num(e),0.);y=np.where(ok,y,0.)
        so=np.bincount(c,w*y,S);se=np.bincount(c,w*e,S);sk=np.bincount(c,w*ok,S);o[q]=int(y.sum());o[q+'_n']=int(ok.sum());o[q+'_share']=100*y.sum()/max(ok.sum(),1);o[q+'_vote']=100*so.sum()/max(sk.sum(),1e-9);o[q+'_exp']=e.sum();o[q+'_ratio']=so.sum()/se.sum() if se.sum()>0 else np.nan
        i=RNG.integers(0,S,(boots,S));r=so[i].sum(1)/np.maximum(se[i].sum(1),1e-9);o[q+'_lo'],o[q+'_hi']=np.percentile(r,[2.5,97.5]);o[q+'_p']=max(1/boots,min(1,2*min((r<=1).mean(),(r>=1).mean())))
        k,x=int(y.sum()),e.sum()                                              # few games: exact Poisson range and p on the plain count, the bootstrap is useless there
        if min(k,x)<8 and x>0:o[q+'_ratio']=k/x;o[q+'_lo']=chi2.ppf(.025,2*k)/2/x if k else 0.;o[q+'_hi']=chi2.ppf(.975,2*k+2)/2/x;o[q+'_p']=min(1,2*min(poisson.cdf(k,x),poisson.sf(k-1,x)))
    for q in OUTS:
        if o[q+'_exp']==0:o[q+'_p']=np.nan                                   # nothing expected: no test possible
    for q in('days_vs_age','kept_vs_month'):
        x=g[g[q].notna()];v=x.groupby('studio')[q].median().values;o[q+'_n']=len(x);o[q]=np.median(v) if len(v)>=4 else np.nan
        if len(v)>=4:o[q+'_lo'],o[q+'_hi']=np.percentile(np.median(v[RNG.integers(0,len(v),(boots,len(v)))],1),[2.5,97.5])
    o['median_launch']=g.launch_players.median();rows.append(o)
def show(R,kind):
    print(f'\n=== {kind}\n{"group":34} games studios | 1,000+: seen/expected share one-vote ratio(95%) p | 5,000+ seen/exp | 10,000+ seen/exp | 4x normal seen/exp ratio(95%) | 1,000+ now, 60+ days old | 300+ now | days vs age (95%) n | kept vs month (95%) n | median launch')
    for r in R:
        if r['kind']!=kind:continue
        if 'g1000' not in r:print(f"{r['group']:34} {r['games']:5} {r['studios']:5} | too thin");continue
        f=lambda v:'-' if v!=v else f'{v:.2f}'
        print(f"{r['group']:34} {r['games']:5} {r['studios']:5} | {r['g1000']}/{r['g1000_exp']:.0f} {r['g1000_share']:.0f}% {r['g1000_vote']:.0f}% {f(r['g1000_ratio'])}({f(r['g1000_lo'])}-{f(r['g1000_hi'])}) p{r['g1000_p']:.3f} | {r['g5000']}/{r['g5000_exp']:.1f} {f(r['g5000_ratio'])}({f(r['g5000_lo'])}-{f(r['g5000_hi'])}) | {r['g10000']}/{r['g10000_exp']:.1f} | {r['g4x']}/{r['g4x_exp']:.1f} {r['g4x_share']:.1f}% {f(r['g4x_ratio'])}({f(r['g4x_lo'])}-{f(r['g4x_hi'])}) p{r['g4x_p']:.3f} | {r['alive']}/{r['alive_exp']:.1f} of {r['alive_n']} | {r['alive300']}/{r['alive300_exp']:.1f} {f(r['alive300_ratio'])}({f(r['alive300_lo'])}-{f(r['alive300_hi'])}) p{r['alive300_p']:.3f} | {f(r['days_vs_age'])}({f(r.get('days_vs_age_lo',np.nan))}-{f(r.get('days_vs_age_hi',np.nan))}) n{r['days_vs_age_n']} | {f(r['kept_vs_month'])}({f(r.get('kept_vs_month_lo',np.nan))}-{f(r.get('kept_vs_month_hi',np.nan))}) n{r['kept_vs_month_n']} | {r['median_launch']:.0f}")
def cut(u,col,edges,labs,base,kind,rows):
    b=pd.cut(u[col],edges,labels=labs,right=False)
    for l in labs:table(u,b==l,l,base&u[col].notna(),rows,kind)
def joint(x,cols,lab):
    """All maths settings together: change in the chance of 1,000+ players (points) and in launch players (percent) for one standard deviation more of each, release week and studio size held."""
    x=x.dropna(subset=cols);X=x[cols].astype(float).copy()
    for c in('max_win','sd','top_price','next_price'):
        if c in X:X[c]=np.log10(X[c].clip(lower=1))
    if 'rtp' in X:k=X.rtp.between(95.9,96.81);x=x[k];X=X[k]
    sd=X.std();X=(X-X.mean())/sd;lt=np.log10(x.studio_prev_turnover.clip(lower=0)+1);Z=np.c_[X.values,lt,lt**2,x.studio_band.isin(['top25','26-100']),x.studio_band=='none',np.log10(x.studio_games_before+1)].astype(float)
    for y,l,f in((x.g1000.values,'chance of 1,000+ (points)',lambda b:100*b),(np.log10(x.launch_players+1).values,'launch players (%)',lambda b:100*(10**b-1))):
        b,se,k,_=ols(y,Z,x.studio.values,[x.week.values]);print(f'JOINT {lab}, {l}: n={len(x)}, studios {k}: '+'; '.join(f'{c} {f(b[i]):+.1f} ({f(b[i]-1.96*se[i]):+.1f} to {f(b[i]+1.96*se[i]):+.1f})' for i,c in enumerate(cols)))
def main():
    d=load();ALL=[]
    acts=list(csv.DictReader(open(os.path.join(DC,'5-acts-by-game.csv'),encoding='utf-8-sig')))
    print('games',len(d),'type known by name',(d.type_name!='').sum(),'by description',(d.game_type_source=='description').sum())
    for push in(True,False):
        u=prep(d,push);rows=[];tag='with shared-push group' if push else 'without shared-push group';print(f'\n######## {tag}: {len(u)} games, {u.studio.nunique()} studios; 1,000+ {u.g1000.mean():.1%}, 5,000+ {u.g5000.mean():.2%}, 10,000+ {u.g10000.mean():.2%} ({int(u.g10000.sum())}), 4x normal {u.g4x.mean():.2%}')
        T=pd.Series(True,index=u.index)
        for m in sorted(u.m.unique()):table(u,u.m==m,m,None,rows,'release month')
        for t in GT.TYPES[3:]:table(u,u.type_name==t,t,None,rows,'type, from the name (all games)')
        table(u,u.type_name=='','no type word in the name',None,rows,'type, from the name (all games)')
        table(u,u.type_name.isin(['plinko','burst or drop','pick or number','scratch','table']),'all non-reel types together',None,rows,'type, from the name (all games)')
        ds=(u['T'].str.len()>=150)
        for t in GT.TYPES:table(u,u.game_type==t,t,ds,rows,'type, described games only')
        table(u,u.game_type.str.startswith('reel slot'),'all plain reel slots',ds,rows,'type, described games only');table(u,u.game_type.isin(['plinko','burst or drop','pick or number','scratch','table']),'all non-reel types together',ds,rows,'type, described games only')
        A={}
        for a in acts:
            if a['main or side feature']=='main':A.setdefault(a['act'],set()).add(a['game'])
        for a,k in sorted(A.items(),key=lambda z:-len(z[1])):table(u,u.key.isin(k),a,ds|u.key.isin(set().union(*A.values())),rows,'main act, hand list from 5-MECHANICS',minn=3)
        table(u,u.key.isin(set().union(*A.values())),'any act on the list',ds|u.key.isin(set().union(*A.values())),rows,'main act, hand list from 5-MECHANICS')
        for c in sorted(x for x in u if x.startswith('mech_')):table(u,u[c]==1,c[5:],u[c].notna(),rows,'feature words in the description')
        fs=u.in_fair_sample==1;cut(u,'max_win',[0,5000,10000,15000,25000,50000,100000,1e9],['under 5,000x','5,000-9,999x','10,000-14,999x','15,000-24,999x','25,000-49,999x','50,000-99,999x','100,000x+'],fs,'max win (random sample)',rows)
        cut(u,'rtp',[0,95.9,96.05,96.25,96.45,96.65,96.81,101],['under 95.9','96.0','96.1-96.2','96.3-96.4','96.5-96.6','96.7-96.8','over 96.8'],fs,'RTP (random sample)',rows);cut(u,'sd',[0,8,12,17,23,30,45,1e9],['SD under 8','8-12','12-17','17-23','23-30','30-45','45+'],fs&(u.n_base.isna()|(u.n_base<=1)),'volatility (random sample)',rows)
        pg=(u.released>='2026-09-01')&(u.players_all>=100)&u.n_modes.notna();cut(u,'n_modes',[0,2,3,4,5,6,7,8,10,99],['1','2','3','4','5','6','7','8-9','10+'],pg,'number of modes (Sep-Nov 2026)',rows)
        pr=[[float(v) for v in str(p).split()] if isinstance(p,str) else [] for p in u.prices];u['next_price']=[min([v for v in p if v>1.0001],default=0) if p else np.nan for p in pr];cut(u,'next_price',[0,1,2.01,5.01,30.01,75,100,101,1e9],['nothing but the 1x bet','1.1-2x','2-5x','5-30x','31-74x','75-99x','100x','over 100x'],pg,'cheapest price above the normal bet (Sep-Nov 2026)',rows)
        table(u,u.n_base>=2,'2+ choices at the 1x price',pg,rows,'number of modes (Sep-Nov 2026)');table(u,u.n_buys==0,'no buy above 30x',pg,rows,'number of modes (Sep-Nov 2026)')
        cut(u,'top_price',[0,31,150,301,501,1001,1e9],['no buy','up to 150x','151-300x','301-500x','501-1,000x','over 1,000x'],pg,'dearest price (Sep-Nov 2026)',rows)
        cut(u,'base_nothing_pct',[0,55,65,72,80,88,101],['under 55%','55-65%','65-72%','72-80%','80-88%','88%+'],pg&(u.n_base==1),'base spins that pay nothing (Sep-Nov 2026)',rows);cut(u,'base_crumbs_pct',[0,2,8,14,20,30,101],['under 2%','2-8%','8-14%','14-20%','20-30%','30%+'],pg&(u.n_base==1),'spins that pay back less than the bet (Sep-Nov 2026)',rows)
        nonreel=u.type_name.isin(['plinko','burst or drop','pick or number','scratch','table']);rg=pg&(u.n_base==1)&(u.n_buys>0)&~nonreel      # reel-like games only, so plinko and dice games do not drive the price rows
        cut(u,'n_modes',[0,5,6,7,8,99],['up to 4','5','6','7','8+'],rg,'number of modes, reel-like games only',rows);cut(u,'top_price',[0,151,301,501,1001,1e9],['up to 150x','151-300x','301-500x','501-1,000x','over 1,000x'],rg,'dearest price, reel-like games only',rows);cut(u,'next_price',[1,2.01,5.01,75,1e9],['1.1-2x','2-5x','5-74x','75x+'],rg,'cheapest price above the normal bet, reel-like games only',rows)
        cut(u,'max_win',[0,5000,10000,15000,25000,50000,1e9],['under 5,000x','5,000-9,999x','10,000-14,999x','15,000-24,999x','25,000-49,999x','50,000x+'],fs&~nonreel&(u.n_base.isna()|(u.n_base==1)),'max win, reel-like games only (random sample)',rows)
        joint(u[fs&~nonreel&(u.n_base.isna()|(u.n_base==1))],['max_win','sd','rtp'],'random sample, reel-like');joint(u[rg],['max_win','sd','rtp','n_modes','top_price','next_price','base_nothing_pct','base_crumbs_pct'],'Sep-Nov with price pages, reel-like')
        for t in sorted(u.theme.unique()):table(u,u.theme==t,t,u.theme!='unknown',rows,'theme (name or blind tag)')
        ok=[r for r in rows if 'g1000_p' in r and r['kind']!='release month'];
        for q in('g1000','g4x','alive300'):
            for r,z in zip(ok,bh([r[q+'_p'] for r in ok])):r[q+'_q']=z
        for k in dict.fromkeys(r['kind'] for r in rows):show(rows,k)
        for q,l in(('g1000','1,000+ players'),('g4x','4x normal'),('alive300','300+ monthly players now, 60+ days old')):print(f'\nafter correcting for {len(ok)} comparisons, still different from expected on {l}:',[(r['kind'].split(' (')[0],r['group'],round(r[q+'_ratio'],2),round(r[q+'_q'],3)) for r in ok if r[q+'_q']<.05])
        for r in rows:r['version']=tag
        ALL+=rows
        if push:
            z=u[(u.best_month>=5000)].sort_values('best_month',ascending=False);print(f'\nUNTIED, NO EARLIER HIT, 5,000+ players in a month: {len(z)} games, {z.studio.nunique()} studios')
            for r in z.itertuples():print(f"{r.key:52} {r.released} best {r.best_month:6} launch {r.launch_players:6.0f} x{r.xn:5.1f} now {r.players_30d:5} days/age {r.days_vs_age:.2f} | {r.game_type or '?':22} max {r.max_win or 0:.0f} rtp {r.rtp or 0:.2f} modes {r.n_modes} | {r.theme} | rank {r.studio_rank_release} {'PUSH' if r.push_group else ''}")
    e=pd.DataFrame(ALL);lead=['version','kind','group','games','studios'];p=os.path.join(DC,'9-failure-rates.csv');e[lead+[c for c in e if c not in lead]].round(3).to_csv(p+'.tmp',index=False,encoding='utf-8-sig');os.replace(p+'.tmp',p)
    d[['key','type_name','type_text','game_type','game_type_source','untied','push_group','earlier_hit','best_month']].to_pickle(os.path.join(C,'types.pkl'))
if __name__=='__main__':main()
