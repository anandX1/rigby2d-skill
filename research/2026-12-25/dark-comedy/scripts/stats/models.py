"""Parts 3-5: one parameter at a time, same tests for every parameter. python -X utf8 models.py -> cache/stats/effects.csv
Model: log10(outcome) = release week (each its own level) + studio size and history at release + parameter. Errors clustered on studio.
Return outcomes also hold launch size constant (a launch spike of one-day visitors pushes days per player down by itself)."""
import pickle,warnings,ties
from common import *
import numpy as np,pandas as pd
from mathstats import *
warnings.filterwarnings('ignore')
TOP3=['valkyrie','paperclip','titan']
def prep(d):
    d=d.copy();d['clean']=((d.clean==1)&~d.studio.isin(ties.CREATOR_CONFIRMED)).astype(int);d['clean_keep_bpp']=((d.clean_keep_bpp==1)&~d.studio.isin(ties.CREATOR_CONFIRMED)).astype(int);d['untied']=(~d.studio.isin(ties.TIED)).astype(int);d['untied_nopush']=((d.untied==1)&~d.studio.isin(ties.PUSH)).astype(int);d['clean_strict']=((d.clean==1)&(d.untied==1)).astype(int);lt=np.log10(d.studio_prev_turnover.clip(lower=0)+1);d['c1']=lt;d['c2']=lt**2;d['c3']=(d.studio_band=='top25')*1.;d['c4']=(d.studio_band=='26-100')*1.;d['c5']=(d.studio_band=='none')*1.;d['c6']=np.log10(d.studio_games_before+1)
    L=np.log10(d.launch_players.clip(lower=0)+1);d['c7']=L;d['c8']=L**2;d['c9']=np.log10(d.avg_bet_usd.clip(lower=.01))
    d['Y_reach']=np.where((d.m>='2025-10')&(d.age_days>=14)&(d.launch_players>0),L,np.nan)
    d['Y_days']=np.where((d.m>='2025-10')&(d.players_30d>=200)&(d.age_days>=14),np.log10(d.days_per_player_30d),np.nan)
    d['Y_keep']=np.where((d.m>='2025-10')&(d.m<='2026-10')&(d.launch_players>=500),np.log10(d.month2_share+.002),np.nan)
    d['Y_bets']=np.where((d.m>='2025-10')&(d.players_all>=500)&(d.age_days>=14),np.log10(d.bets_per_player.clip(lower=1)),np.nan)
    # --- parameters
    lg=lambda s:np.log10(s.where(s>0))
    d['p_weekend']=d.weekday.isin(['Saturday','Sunday'])*1.;d['p_later_in_week']=np.where(d.week_slot=='tie',np.nan,(d.week_slot=='later in week')*1.)
    d['p_games_same_week']=d.studio_games_in_week.clip(upper=6)*1.;d['p_sequel']=((d.sequel_link==1)|(d.sequel_mark==1))*1.;d['p_1000_in_name']=d.big_number_name*1.;d['p_name_words']=d.name_words*1.;d['p_name_chars']=d.name_chars*1.;d['p_all_caps']=d.name_all_caps*1.;d['p_page_text']=np.where(d.rtp.notna(),d.has_text,np.nan)
    for t in('flirty','meme','crime','job','horror','myth','animal','food','holiday','versus','sport','scifi','western','classic','asian','money'):
        d['p_theme_'+t]=np.where(d.theme.isin(['unknown']),np.nan,(d.theme==t)*1.)
    th=d.theme_conf.isin(['high','medium'])
    for t in('flirty','meme','crime','myth','animal','horror','food','job'):d['p_sure_'+t]=np.where(th,(d.theme==t)*1.,np.nan)
    single=(d.n_base.isna())|(d.n_base<=1)
    d['p_max_win']=lg(d.max_win);d['p_max_50k_plus']=np.where(d.max_win.notna(),(d.max_win>=50000)*1.,np.nan);d['p_max_under_10k']=np.where(d.max_win.notna(),(d.max_win<10000)*1.,np.nan);d['p_max_100k_plus']=np.where(d.max_win.notna(),(d.max_win>=100000)*1.,np.nan)
    d['p_sd']=np.where(single,lg(d.sd),np.nan);d['p_rtp']=np.where((d.rtp>=95.9)&(d.rtp<=96.8),d.rtp,np.nan);d['p_rtp_over_96_8']=np.where(d.rtp.notna(),(d.rtp>96.8)*1.,np.nan)
    d['p_modes']=d.n_modes.clip(upper=15);d['p_base_choices']=np.where(d.n_modes.notna(),(d.n_base>=2)*1.,np.nan);d['p_cheap_bets']=d.n_cheap.clip(upper=5);d['p_buys']=d.n_buys.clip(upper=8);d['p_has_cheap_bet']=np.where(d.n_modes.notna(),(d.n_cheap>=1)*1.,np.nan);d['p_no_buy']=np.where(d.n_modes.notna(),(d.n_buys==0)*1.,np.nan)
    d['p_top_price']=lg(d.top_price);d['p_top_price_1000_plus']=np.where(d.top_price.notna(),(d.top_price>=1000)*1.,np.nan);d['p_cheapest_buy']=lg(d.min_buy)
    s1=d.n_base==1
    d['p_crumbs']=np.where(s1,d.base_crumbs_pct,np.nan);d['p_nothing']=np.where(s1,d.base_nothing_pct,np.nan);d['p_beats_bet']=np.where(s1,d.base_beats_pct,np.nan);d['p_nothing_90_plus']=np.where(s1&d.base_nothing_pct.notna(),(d.base_nothing_pct>=90)*1.,np.nan);d['p_max_odds']=np.where(s1,lg(d.base_max_one_in),np.nan)
    d['p_buy_beats_price']=np.where(d.buy_price.between(75,150),d.buy_beats_pct,np.nan)
    for c in [c for c in d if c.startswith('mech_')]:d['p_'+c]=d[c]
    k=d.main_mechanic.fillna('')!=''
    for t in('squares','collect','reels','wildx','chain','bigwild','instant','duel'):d['p_hand_'+t]=np.where(k,(d.main_mechanic==t)*1.,np.nan)
    lk=d['look'].fillna('')!=''
    d['p_big_face']=np.where(d.big_face.isin(['yes','no']),(d.big_face=='yes')*1.,np.nan)
    for t,l in(('flat','flat cartoon'),('glossy','glossy cartoon'),('painted','semi-real painted')):d['p_look_'+t]=np.where(lk,(d['look']==l)*1.,np.nan)
    d['p_one_character']=np.where(d.cast.fillna('')!='',(d.cast=='one character')*1.,np.nan)
    for a in('crumbs','nothing','beats','ret_u1','ret_1_10','ret_10_100','ret_100_1000','ret_1000'):d['p_x_'+a]=d['x_'+a]
    for a in('ge10','ge50','ge100','ge1000','med_win'):d['p_x_'+a]=lg(d['x_'+a].clip(lower=1e-9) if a!='med_win' else d['x_'+a].clip(lower=.05))
    for a in('nothing','beats','median'):d['p_xbuy_'+a]=d['xbuy_'+a]
    d['p_xbuy_ge10']=lg(d.xbuy_ge10.clip(lower=1e-7));return d
CTRL={'Y_reach':['c1','c2','c3','c4','c5','c6'],'Y_days':['c1','c2','c3','c4','c5','c6','c7','c8'],'Y_keep':['c1','c2','c3','c4','c5','c6','c7','c8'],'Y_bets':['c1','c2','c3','c4','c5','c6','c7','c8','c9']}
CENSUS={'p_weekend','p_later_in_week','p_games_same_week','p_sequel','p_1000_in_name','p_name_words','p_name_chars','p_all_caps'}
def frame(d,out,p):
    x=d[d[out].notna()&d[p].notna()]
    if out=='Y_reach':
        if p.startswith('p_theme_'):pass                       # keyword themes: census
        elif p.startswith(('p_sure_','p_x','p_hand_','p_look','p_big_face','p_one_char','p_mech')):x=x[(x.in_fair_sample==1)]
        elif p not in CENSUS:x=x[x.in_fair_sample==1]          # never judge reach on games that were picked for having players
        if p in PAGE:x=x[(x.released>='2026-09-01')&(x.released<='2026-12-10')&(x.players_all>=100)]
    return x
PAGE={'p_modes','p_base_choices','p_cheap_bets','p_buys','p_has_cheap_bet','p_no_buy','p_top_price','p_top_price_1000_plus','p_cheapest_buy','p_crumbs','p_nothing','p_beats_bet','p_nothing_90_plus','p_max_odds','p_buy_beats_price'}
def one(x,out,p,within=False,minn=30):
    """Effect in percent of moving the parameter from its 25th to its 75th percentile (yes against no for yes/no), 95% range, p, n."""
    if len(x)<minn or x.studio.nunique()<8:return None
    v=x[p].values.astype(float);binary=set(np.unique(v))<={0.,1.}
    if binary and min((v==1).sum(),(v==0).sum())<8:return None
    if v.std()==0:return None
    fe=[x.week.values] if len(x)>=300 else [x.m.values];cols=list(CTRL[out])
    if within:
        n=x.groupby('studio').key.transform('size');x=x[n>=2];fe=[x.week.values if len(x)>=300 else x.m.values,x.studio.values];v=x[p].values.astype(float)
        if len(x)<minn or v.std()==0:return None
    Z=demean(np.c_[x[out].values,v,x[cols].values.astype(float)],fe);W=Z[:,2:];W=W[:,W.std(0)>1e-9];q=np.linalg.pinv(W) if W.size else None
    y=Z[:,0]-(W@(q@Z[:,0]) if W.size else 0);u=Z[:,1]-(W@(q@Z[:,1]) if W.size else 0)
    if (u**2).sum()<1e-9*len(u)*max(v.var(),1e-12):return None
    b=(u@y)/(u@u);e=y-b*u;c=pd.factorize(x.studio.values)[0];k=c.max()+1;s=np.bincount(c,u*e,k);se=np.sqrt((s**2).sum()*k/(k-1))/(u@u)
    if binary:step=1.;lab='yes vs no'
    else:a,z=np.percentile(v,[25,75]);step=(z-a) or v.std();lab=f'{a:.4g} -> {a+step:.4g}'
    f=lambda t:(10**(t*step)-1)*100
    return dict(eff=f(b),lo=f(b-1.96*se),hi=f(b+1.96*se),p=pval(b/se,k),n=len(x),studios=k,yes=int((v==1).sum()) if binary else '',step=lab,b=b)
def runs(d,out,p):
    x=frame(d,out,p);R={'all':one(x,out,p),'within':one(x,out,p,True),'clean':one(x[x.clean==1],out,p),'clean_within':one(x[x.clean==1],out,p,True),'strict':one(x[x.clean_strict==1],out,p),'clean_keep_bpp':one(x[x.clean_keep_bpp==1],out,p),'no_top3':one(x[~x.studio.isin(TOP3)],out,p),'untied':one(x[x.untied==1],out,p),'untied_within':one(x[x.untied==1],out,p,True),'untied_nopush':one(x[x.untied_nopush==1],out,p),'untied_nopush_clean':one(x[(x.untied_nopush==1)&(x.clean_keep_bpp==1)],out,p),'small':one(x[x.small==1],out,p),'small_clean':one(x[(x.small==1)&(x.clean==1)],out,p),'small_within':one(x[x.small==1],out,p,True)}
    if len(x):
        cut=x.rdate.sort_values().iloc[int(len(x)*.6)];R['early']=one(x[x.rdate<=cut],out,p);R['late']=one(x[x.rdate>cut],out,p)
    return R
def grade(r,q):
    a=r.get('all');c=r.get('clean')
    if not a or not c:return 'too thin'
    g=np.sign(a['b']);same=lambda k:bool(r.get(k)) and np.sign(r[k]['b'])==g;sig=lambda k,t=.05:same(k) and r[k]['p']<t
    if q<.05 and sig('clean') and sig('strict') and sig('no_top3') and sig('untied') and sig('untied_nopush') and same('within') and same('early') and sig('late',.1):
        return 'strong' if sig('within') and sig('clean_within',.1) and c['n']>=150 else 'medium'
    if (q<.10 or a['p']<.02) and sig('clean',.10) and sig('strict',.10) and same('early') and same('late'):return 'medium'
    if a['p']<.05 and not sig('clean',.10):return 'gone in clean run'
    if a['p']<.05 or c['p']<.05:return 'weak'
    return 'none'
def part(outs):
    """The slow half: every test for the named outcomes, saved so that several processes can share the work."""
    d=prep(pickle.load(open(os.path.join(C,'master.pkl'),'rb')));P=[c for c in d if c.startswith('p_')]
    for out in outs:
        S={}
        for p in P:
            if not(out=='Y_reach' and p.startswith(('p_x_','p_xbuy_','p_look','p_big_face','p_one_char','p_hand_'))):S[out,p]=runs(d,out,p)
        pickle.dump(S,open(os.path.join(C,f'part_{out}.pkl'),'wb'));print(out,'done',flush=True)
def main(save_as='effects.csv'):
    S={}
    for out in('Y_reach','Y_days','Y_keep','Y_bets'):S.update(pickle.load(open(os.path.join(C,f'part_{out}.pkl'),'rb')))
    def fdr(k):                                            # one correction over every test of all four outcomes
        ok=[a for a in S if S[a][k]];return dict(zip(ok,bh([S[a][k]['p'] for a in ok]))),len(ok)
    (q,nq),(q2,_)=fdr('all'),fdr('clean');print('tests corrected together',nq);rows=[]
    for (out,p),r in S.items():
        a=r['all'] or {};o=dict(outcome=out[2:],param=p[2:],grade=grade(r,q.get((out,p),1)),q_all=q.get((out,p)),q_clean=q2.get((out,p)),step=a.get('step'),yes=a.get('yes'))
        for k,v in r.items():
            for z in('eff','lo','hi','p','n','studios'):o[f'{k}_{z}']=(v or {}).get(z)
        rows.append(o)
    e=pd.DataFrame(rows);e.to_csv(os.path.join(C,save_as),index=False,encoding='utf-8');g=lambda r,k:'-' if pd.isna(r[k+'_eff']) else f"{r[k+'_eff']:+.0f}%({r[k+'_p']:.3f},{int(r[k+'_n'])})"
    for out,x in e.groupby('outcome',sort=False):
        print('\n==',out,'tested',x.all_p.notna().sum(),'| all, within studio, clean, clean within, strict, clean keep bpp, no top3, small, small clean, small within, early, late, untied, untied within, untied no push, untied no push normal RTP  (effect, p, n)')
        for _,r in x.sort_values('all_p').iterrows():
            if pd.isna(r.all_eff):continue
            print(f"{r.param:22} {r.grade:18} q={r.q_all:.3f}/{(r.q_clean if pd.notna(r.q_clean) else 1):.3f} [{r.step}{', yes='+str(r.yes) if r.yes!='' else ''}] "+' '.join(g(r,k) for k in('all','within','clean','clean_within','strict','clean_keep_bpp','no_top3','small','small_clean','small_within','early','late','untied','untied_within','untied_nopush','untied_nopush_clean')))
if __name__=='__main__':
    import sys
    part(sys.argv[1:] or ['Y_reach','Y_days','Y_keep','Y_bets']);main()
