"""Response by size of the parameter, joint maths model, sequels against their originals, season check, and the earlier notes re-tested on more games."""
import pickle
from common import *
import numpy as np,pandas as pd
from mathstats import *
import models as MO
from scipy.stats import spearmanr
d=MO.prep(pickle.load(open(os.path.join(C,'master.pkl'),'rb')))
OUT=[('Y_reach','launch'),('Y_keep','kept'),('Y_bets','bets/player'),('Y_days','days/player')]
def resid(x,out):
    fe=[x.week.values] if len(x)>=300 else [x.m.values];Z=demean(np.c_[x[out].values,x[MO.CTRL[out]].values.astype(float)],fe);W=Z[:,1:];W=W[:,W.std(0)>1e-9];return Z[:,0]-W@(np.linalg.pinv(W)@Z[:,0])
def bins(col,edges,labs,sub,lab):
    print(f'\n[{lab}] {col}: percent above or below normal (95%), n')
    for out,on in OUT:
        p='p_crumbs' if col in('base_crumbs_pct','n_modes','n_buys','top_price','base_nothing_pct') else 'p_max_win';x=MO.frame(sub[sub[col].notna()].assign(**{'p_tmp':sub[col]}),out,p) if col!='studio_games_in_week' else sub[sub[out].notna()]
        x=x[x[col].notna()]
        if len(x)<100:continue
        r=resid(x,out);b=pd.cut(x[col].values,edges,labels=labs,right=False);s=[]
        for l in labs:
            i=np.asarray(b==l)
            if i.sum()<10:s.append(f'{l}: n{i.sum()}');continue
            v=r[i];c=pd.factorize(x.studio.values[i])[0];m=v.mean();se=np.sqrt((np.bincount(c,v-m)**2).sum())/len(v);s.append(f'{l}: {100*(10**m-1):+.0f}% ({100*(10**(m-1.96*se)-1):+.0f} to {100*(10**(m+1.96*se)-1):+.0f}) n{i.sum()}')
        print(f'  {on:12}','; '.join(s))
B=[('max_win',[0,5000,10000,15000,25000,50000,100000,1e9],['<5k','5-9k','10-14k','15-24k','25-49k','50-99k','100k+']),('sd',[0,8,12,17,23,30,45,1e9],['<8','8-12','12-17','17-23','23-30','30-45','45+']),('n_modes',[0,3,5,6,7,8,10,99],['1-2','3-4','5','6','7','8-9','10+']),('n_buys',[0,1,2,3,4,5,6,99],['0','1','2','3','4','5','6+']),
('top_price',[0,31,150,301,501,1001,1e9],['no buy','up to 150','151-300','301-500','501-1000','over 1000']),('base_crumbs_pct',[0,5,10,15,20,30,101],['<5','5-10','10-15','15-20','20-30','30+']),('base_nothing_pct',[0,55,65,72,80,88,101],['<55','55-65','65-72','72-80','80-88','88+']),('studio_games_in_week',[1,2,3,4,6,99],['1','2','3','4-5','6+']),('rtp',[95.9,96.05,96.2,96.4,96.6,96.81],['96.0','96.1-96.2','96.2-96.4','96.4-96.6','96.6-96.8'])]
for lab,sub in(('untied, no push group',d[d.untied_nopush==1]),('untied, small',d[(d.untied==1)&(d.small==1)]),('all games',d)):
    for a,e,l in B:
        s=sub if a not in('sd',) else sub[sub.n_base.isna()|(sub.n_base<=1)];bins(a,e,l,s,lab)
# --- joint maths model
print('\nJOINT MODEL: several maths numbers together, one standard deviation up each')
def joint(x,out,cols,lab,within=False):
    x=x[x[out].notna()].dropna(subset=cols)
    if within:x=x[x.groupby('studio').key.transform('size')>=2]
    X=x[cols].astype(float);X=(X-X.mean())/X.std();b,se,k,_=ols(x[out].values,np.c_[X.values,x[MO.CTRL[out]].values.astype(float)],x.studio.values,[x.week.values]+([x.studio.values] if within else []));print(f'{lab:44} n={len(x)}',' '.join(f"{c[2:]} {100*(10**b[i]-1):+.0f}% (p {pval(b[i]/se[i],k):.3f})" for i,c in enumerate(cols)))
A=['p_max_win','p_sd','p_rtp'];Bc=['p_max_win','p_sd','p_rtp','p_modes','p_top_price','p_crumbs','p_beats_bet']
fs=d[d.in_fair_sample==1];g=d[d.players_all>=1000]
for w in(False,True):
    t=' within studio' if w else ''
    for lab,q in(('all',lambda z:z),('clean',lambda z:z[z.clean==1]),('untied',lambda z:z[z.untied_nopush==1])):
        joint(q(fs),'Y_reach',A,'launch, '+lab+t,w);joint(q(fs[(fs.released>='2026-09-01')&(fs.players_all>=100)]),'Y_reach',Bc,'launch with prices, '+lab+t,w)
        joint(q(g),'Y_keep',Bc,'kept, '+lab+t,w);joint(q(d),'Y_bets',Bc,'bets per player, '+lab+t,w)
# --- sequels
print('\nSEQUELS against the game they follow (reach_vs_normal: 1 = normal for studio size and week)')
import names as NM
last={};R=[]
for k,s,n,l,rv,mk,cl in zip(d.key,d.studio,d.name,d.launch_players,d.reach_vs_normal,d.sequel_link,d.clean):
    c=NM.core(n);w=c.split();two=' '.join(w[:2]) if len(w)>1 else None;o=last.get((s,c)) or (last.get((s,two)) if two else None)
    if mk==1 and o and rv==rv and o[1]==o[1]:R.append((k,o[0],rv,o[1],l,o[2],cl))
    for z in {c,two}-{None,''}:last[s,z]=(k,rv,l)
r=pd.DataFrame(R,columns=['k','orig','rv','rvo','l','lo','clean']);sm=d.groupby('studio').log_reach_resid.median()
for lab,x in(('all',r),('clean',r[r.clean==1])):
    print(lab,len(x),'pairs; median index of the original',round(x.rvo.median(),2),'of the sequel',round(x.rv.median(),2),'| sequel index beat the original',f'{(x.rv>x.rvo).mean():.0%}','| when the original was 1.5x+ normal: sequel median',round(x[x.rvo>=1.5].rv.median(),2),f'n={int((x.rvo>=1.5).sum())}','| original under 1.5x: sequel median',round(x[x.rvo<1.5].rv.median(),2),f'n={int((x.rvo<1.5).sum())}')
# --- horror names: only a Halloween effect?
print('\nHORROR NAMES by season');z=d[d.p_theme_horror.notna()]
for lab,x in(('releases outside Sep 15 - Nov 5',z[(z.released.str[5:]<'09-15')|(z.released.str[5:]>'11-05')]),('releases Sep 15 - Nov 5',z[(z.released.str[5:]>='09-15')&(z.released.str[5:]<='11-05')])):
    for q,y in(('all',x),('clean',x[x.clean==1]),('small clean',x[(x.clean==1)&(x.small==1)])):
        a=MO.one(y[y.Y_reach.notna()],'Y_reach','p_theme_horror');b=MO.one(y[y.Y_reach.notna()],'Y_reach','p_theme_horror',True);print(lab,q,{k:round(v,3) for k,v in a.items() if k in('eff','lo','hi','p','n')} if a else None,'within',round(b['eff'],1) if b else None,round(b['p'],3) if b else None)
print('against ALL other games, unnamed themes included');y=d[d.Y_reach.notna()].assign(p_h=(d.theme=='horror')*1.,p_f=(d.theme=='flirty')*1.,p_s=(d.theme=='sport')*1.,p_m=(d.theme=='meme')*1.)
for p in('p_h','p_f','p_s','p_m'):
    for q,x in(('all',y),('clean',y[y.clean==1]),('small clean',y[(y.clean==1)&(y.small==1)])):a=MO.one(x,'Y_reach',p);b=MO.one(x,'Y_reach',p,True);print(p,q,round(a['eff'],1),round(a['p'],4),'yes',a['yes'],'within',round(b['eff'],1),round(b['p'],4))
# --- earlier notes, same recipe, more games
print('\nEARLIER NOTES re-tested: rank link with loyalty (average rank of days per player, Nov players / best month, bets per player), games over 90 days old')
mp=[[int(v) for v in s.split(';')] for s in d.monthly_players];d['nov_best']=[v[-2]/max(v) if len(v)>1 and max(v)>0 else np.nan for v in mp]
def loyal(x):return (x.days_per_player_30d.rank()+x.nov_best.rank()+x.bets_per_player.rank())/3
base=d[(d.age_days>90)&(d.players_30d>=50)&(d.m>='2025-10')]
def rho(x,c,y=None):
    x=x[x[c].notna()&x.days_per_player_30d.notna()];n=len(x)
    if n<12:return f'n={n} too thin'
    L=loyal(x);r=spearmanr(x[c],L)[0];g=np.random.default_rng(0);v=[];Lv=L.values;cv=x[c].values;st=x.studio.values;u=pd.unique(st);ix={s:np.where(st==s)[0] for s in u}
    for _ in range(400):
        i=np.concatenate([ix[s] for s in g.choice(u,len(u))]);v.append(spearmanr(cv[i],Lv[i])[0])
    s1=x.assign(L=L).groupby('studio')[[c,'L']].mean();return f'{r:+.2f} ({np.nanpercentile(v,5):+.2f} to {np.nanpercentile(v,95):+.2f}) n={n}, studios {len(u)}, one point per studio {spearmanr(s1[c],s1.L)[0]:+.2f}'
for c in('x_crumbs','x_med_win','x_ge50','x_ge1000','x_ret_1_10','x_nothing','base_crumbs_pct','base_nothing_pct','n_modes','top_price','max_win','sd'):
    print(f'{c:18}','| 20k+ players:',rho(base[base.players_all>=20000],c),'| 1k+ players:',rho(base[base.players_all>=1000],c),'| 1k+ clean:',rho(base[(base.players_all>=1000)&(base.clean==1)],c))
print('exact tables: games',d.x_crumbs.notna().sum(),'clean',(d.x_crumbs.notna()&(d.clean==1)).sum(),'strict',(d.x_crumbs.notna()&(d.clean_strict==1)).sum())
q=d[d.main_mechanic=='squares'];print('board-square games (hand tags)',len(q),'clean',int(q.clean.sum()),q[q.clean==1].key.tolist());h=d[d.main_mechanic.fillna('')!='']
for lab,x in(('all',h),('without Donut, Valkyrie, tied and advantaged',h[h.clean==1])):
    x=x[x.Y_days.notna()];r=resid(x,'Y_days') if len(x)>=30 else None
    if r is not None:s=(x.main_mechanic=='squares').values;print('squares days per player',lab,f'{100*(10**np.median(r[s])-1):+.0f}% vs others {100*(10**np.median(r[~s])-1):+.0f}%',int(s.sum()),int((~s).sum()))
