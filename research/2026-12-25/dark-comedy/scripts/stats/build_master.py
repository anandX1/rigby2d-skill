"""Joins everything into one table (pandas) and writes games-master.csv. python -X utf8 build_master.py"""
import pickle,csv,math
from common import *
import numpy as np,pandas as pd
import names as NM
from mathstats import demean
END=pd.Timestamp('2026-12-24')       # last day in the public series
TOP3=['valkyrie','paperclip','titan']
import ties
CREATOR=sorted(ties.CREATOR_CONFIRMED);STRICT=sorted(ties.TIED)
def pct(v,p):return np.percentile(v,p)
def table_stats(m):
    """Exact numbers of one mode, in multiples of its own price."""
    c=m['cost_x'];B=m['bands'];cv=sorted((v/c,p) for v,p in (m.get('curve') or []) if p>0)
    def ge(x):
        up=[(v,p) for v,p in cv if v>=x*.9999];lo=[(v,p) for v,p in cv if v<=x*1.0001]
        if up and abs(up[0][0]-x)<=x*.001:return up[0][1]
        if up and lo:
            a,b=lo[-1],up[0]
            if a[0]<=0:return b[1]
            w=math.log(x/a[0])/math.log(b[0]/a[0]);return math.exp(math.log(a[1])*(1-w)+math.log(b[1])*w)
        return sum(b['p'] for b in B if b['lo']/c>=x*.9999)
    def q(target):                       # value v where the chance to get v or more is still at least target
        h=[v for v,p in cv if p>=target];return max(h) if h else 0.
    zero=m['bust_pct']/100;hit=1-zero;r=lambda a,b:sum(z['r'] for z in B if z['lo']/c>=a*.999 and z['lo']/c<b*.999)
    return dict(nothing=zero*100,crumbs=max(0,(hit-ge(1))*100),beats=ge(1)*100,med_win=q(hit/2),ge10=ge(10),ge50=ge(50),ge100=ge(100),ge1000=ge(1000),median=q(.5),mean=m['rtp'],
        ret_u1=r(0,1)*100/m['rtp'],ret_1_10=r(1,10)*100/m['rtp'],ret_10_100=r(10,100)*100/m['rtp'],ret_100_1000=r(100,1000)*100/m['rtp'],ret_1000=r(1000,1e12)*100/m['rtp'])
def main():
    d,pl,tu,be=pickle.load(open(os.path.join(C,'panel.pkl'),'rb'));D=pickle.load(open(os.path.join(C,'details.pkl'),'rb'));n=len(d);ix=range(n);mi=d.mi.values
    d['weekday']=d.rdate.dt.day_name();d['age_days']=(END-d.rdate).dt.days
    # --- names
    d['sequel_mark'],d['sequel_link'],d['big_number_name']=NM.sequel(d);d['name_words']=[len(x.split()) for x in d.name];d['name_chars']=[len(x) for x in d.name];d['name_all_caps']=[int(x.isupper()) for x in d.name]
    t=NM.themes(d);d['theme'],d['theme_conf'],d['theme_source']=zip(*t)
    first=d.groupby(['studio','week']).rdate.transform('min');same=d.groupby(['studio','rdate']).key.transform('size')
    d['week_slot']=np.where(d.studio_games_in_week==1,'only one',np.where((d.rdate==first)&(same==1),'first of several',np.where(d.rdate==first,'tie',"later in week")))
    r=d.studio_rank_release;d['studio_band']=np.select([r<=25,r<=100,r>100],['top25','26-100','over100'],'none');d['small']=((r>100)|r.isna()).astype(int)
    # --- outcomes from the census
    m0=np.array([pl[i,j] if j>=0 else np.nan for i,j in zip(ix,mi)]);m1=np.array([pl[i,j+1] if 0<=j<35 else np.nan for i,j in zip(ix,mi)]);ok=(d.m>='2025-10').values
    d['players_release_month']=np.where(ok,m0,np.nan);d['players_next_month']=np.where(ok,m1,np.nan);d['launch_players']=np.where(ok,np.fmax(m0,m1),np.nan)
    for k in(2,3,6):d[f'month{k}_share']=[pl[i,j+k]/L if o and j+k<=(35 if k==2 else 34) and L>=100 else np.nan for i,j,L,o in zip(ix,mi,d.launch_players,ok)]
    d['monthly_players']=[';'.join(str(int(x)) for x in pl[i,max(j,21):]) for i,j in zip(ix,mi)]
    hl=[]
    for i,j,o in zip(ix,mi,ok):
        if not o:hl.append(np.nan);continue
        s=pl[i,j:36];p=int(np.argmax(s));k=[q for q in range(p+1,len(s)-1) if s[q]<=s[p]/2];hl.append(k[0]-p if k else np.nan)
    d['half_life_months']=hl
    d['days_per_player_30d']=np.where(d.players_30d>=50,d.daysum_30d/d.players_30d.clip(1),np.nan)
    d['bets_per_player']=d.bets_all/d.players_all.clip(1);d['avg_bet_usd']=d.turnover_all/d.bets_all.clip(1);d['turnover_per_player']=d.turnover_all/d.players_all.clip(1)
    # --- facts, daily curves, texts
    F={x:[] for x in('rtp','max_win','sd','text','day0_2_best','week1_avg_players','settled_avg_players','settled_share','days_per_player_life','half_life_days','players_first30')};
    for k,rd in zip(d.key,d.rdate):
        o=D.get(k) or {};src=[o.get(x) for x in('all','90d','atlas') if o.get(x)];f=next((s['facts'] for s in src if s.get('facts')),{})
        F['rtp'].append(f.get('rtp'));F['max_win'].append(f.get('maxWin'));F['sd'].append(f.get('standardDeviation'));F['text'].append(next((s['text'] for s in src if s.get('text')),''))
        a=o.get('90d');v=dict.fromkeys(['day0_2_best','week1_avg_players','settled_avg_players','settled_share','days_per_player_life','half_life_days','players_first30'],np.nan)
        if a and rd>=pd.Timestamp('2026-09-25'):
            s={(pd.Timestamp(z['date'])-rd).days:z['players'] for z in a['series']};full=(END-rd).days-1     # last full day
            x=np.array([s.get(i,0) for i in range(0,full+1)],float)
            if len(x)>=3:v['day0_2_best']=x[:3].max()
            if len(x)>=8:v['week1_avg_players']=x[1:8].mean()
            u=a['totals'].get('players') or 0
            if len(x)>=14 and u:v['days_per_player_life']=x.sum()/u
            if len(x)>=28 and x[1:8].mean()>0:v['settled_avg_players']=x[14:28].mean();v['settled_share']=x[14:28].mean()/x[1:8].mean()
            if len(x)>=14:
                w=np.convolve(x,np.ones(3)/3,'valid');p=int(np.argmax(w));h=[q for q in range(p+1,len(w)) if w[q]<=w[p]/2];v['half_life_days']=h[0]-p if h else np.nan
            if 28<=len(x)<=31:v['players_first30']=u
        for q,z in v.items():F[q].append(z)
    for q,z in F.items():d[q]=z
    for q in('rtp','max_win','sd'):d[q]=pd.to_numeric(d[q],errors='coerce')
    d['rtp']=d.rtp*100;d.loc[d.max_win<100,'max_win']=np.nan;d.loc[(d.rtp<50)|(d.rtp>100),'rtp']=np.nan;d.loc[d.sd<=0,'sd']=np.nan
    # --- prices and base-game odds (public circus.fyi pages)
    M={k:v for k,v in J(os.path.join(ATL,'modes.json')).items() if v and v.get('modes')}
    if os.path.exists(os.path.join(C,'modes_new.json')):M.update({k:v for k,v in J(os.path.join(C,'modes_new.json')).items() if v.get('modes')})
    G=[]
    for k in d.key:
        v=M.get(k)
        if not v:G.append({});continue
        m=v['modes'];c=[x['cost'] for x in m];b=next((x for x in m if x['cost']==1),m[0]);buy=[x for x in m if x['cost']>30];mb=min(buy,key=lambda x:abs(math.log(x['cost']/100))) if buy else None
        z=v.get('zero');g=dict(n_modes=len(m),prices=' '.join(f'{x:g}' for x in c),n_base=sum(x==1 for x in c),n_cheap=sum(1<x<=30 for x in c),n_buys=len(buy),top_price=max(c),min_buy=min((x['cost'] for x in buy),default=np.nan),page_max_win=max(x['max'] for x in m),page_rtp=b.get('rtp'),
            base_beats_pct=b.get('profit'),base_nothing_pct=z,base_crumbs_pct=(100-z-b['profit']) if z is not None and b.get('profit') is not None else np.nan,base_max_one_in=b.get('max_one_in'),best_max_one_in=min(x['max_one_in'] for x in m if 'max_one_in' in x) if any('max_one_in' in x for x in m) else np.nan,
            buy_price=mb['cost'] if mb else np.nan,buy_beats_pct=mb.get('profit') if mb else np.nan);G.append(g)
    g=pd.DataFrame(G,index=d.index)
    if 'base_crumbs_pct' in g:g.loc[g.base_crumbs_pct<-.2,'base_crumbs_pct']=np.nan;g['base_crumbs_pct']=g.base_crumbs_pct.clip(lower=0)
    d=pd.concat([d,g],axis=1);d['max_win']=np.fmax(d.max_win,d.page_max_win)
    # --- exact tables (98 games)
    T=J(os.path.join(ATL,'tables.json'));X=[]
    for k in d.key:
        t=T.get(k)
        if not t:X.append({});continue
        b=next((x for x in t if x['cost_x']==1),None);buys=[x for x in t if x['cost_x']>30];y=min(buys,key=lambda x:abs(math.log(x['cost_x']/100))) if buys else None;o={}
        if b:o.update({'x_'+a:z for a,z in table_stats(b).items()})
        if y:o.update({'xbuy_price':y['cost_x'],**{'xbuy_'+a:z for a,z in table_stats(y).items() if a in('nothing','beats','median','mean','ge10')}})
        X.append(o)
    d=pd.concat([d,pd.DataFrame(X,index=d.index)],axis=1)
    # --- look and mechanic tags
    L={r['game_key']:r for r in csv.DictReader(open(os.path.join(CAT,'D-look-and-mechanics-tags.csv'),encoding='utf-8-sig'))}
    for a in('look','big_face','cast','dominant_colour','look_confidence'):d[a]=[(L.get(k) or {}).get(a,'').replace('unknown','') for k in d.key]
    d['main_mechanic']=[(L.get(k) or {}).get('main_mechanic','').replace('unknown','') for k in d.key];d['mechanic_source']=[(L.get(k) or {}).get('mechanic_source','') for k in d.key]
    ex={};cp=os.path.join(DC,'cache','mech','corpus.json');dm=os.path.join(DC,'cache','mech','desc_more.json')
    if os.path.exists(cp):ex.update({k:v['desc'] for k,v in J(cp).items() if v.get('desc')})
    if os.path.exists(dm):ex.update({k:v['d'] for k,v in J(dm).items() if v.get('d') and k not in ex})
    d['text']=[t or ex.get(k,'') for k,t in zip(d.key,d.text)];d['has_text']=(d.text.str.len()>0).astype(int);d['text_long']=(d.text.str.len()>=150)
    mm=[NM.mech(t) if len(t)>=150 else {} for t in d.text];mm=pd.DataFrame(mm,index=d.index).add_prefix('mech_');d=pd.concat([d,mm],axis=1)
    # --- unfair-advantage flags
    d['adv_rtp']=np.where(d.rtp.isna(),np.nan,((d.rtp<95.9)|(d.rtp>96.8)).astype(float));d['adv_top25']=(d.studio_band=='top25').astype(int);d['adv_creator']=d.studio.isin(CREATOR).astype(int);d['adv_creator_strict']=d.studio.isin(STRICT).astype(int)
    e=d[(d.players_all>=200)&(d.m>='2025-10')&(d.age_days>=7)&(d.avg_bet_usd>0)];la=np.log10(e.age_days+1);lb=np.log10(e.avg_bet_usd);A=np.c_[np.ones(len(e)),la,la**2,lb,lb**2];y=np.log10(e.bets_per_player.clip(1));w=np.ones(len(e),bool)
    for _ in range(10):co=np.linalg.lstsq(A[w],y[w],rcond=None)[0];z=y-A@co;s=1.4826*np.median(np.abs(z[w]-np.median(z[w])));w=(np.abs(z)<3*s).values
    d['bpp_z']=np.nan;d.loc[e.index,'bpp_z']=(z/s).values;d['adv_bpp']=(d.bpp_z>3).astype(int);print(f'extreme bets per player: more than 3 robust SD = {10**(3*s):.1f} times the normal for age and average bet; {int(d.adv_bpp.sum())} of {len(e)} games')
    # audit of the 187 most-seen games (13-ADVANTAGE-AUDIT): a CONFIRMED creator tie takes out the studio when 2+ of its games carry it, otherwise that game only
    ap=os.path.join(DC,'advantages.csv');d['adv_audit']=0;d['adv_stake_tie']=0
    if os.path.exists(ap):
        import collections;R=list(csv.DictReader(open(ap,encoding='utf-8-sig')));c=collections.Counter(r['game_id'].split('/')[0] for r in R if r['creator_grade'].startswith('CONFIRMED'));many={x for x,v in c.items() if v>=2};bad={r['game_id'] for r in R if r['creator_grade'].startswith('CONFIRMED')}
        d['adv_audit']=(d.key.isin(bad)|d.studio.isin(many)).astype(int);tie={r['game_id'].split('/')[0] for r in R if r['stake_grade'].startswith('CONFIRMED')};d['adv_stake_tie']=d.studio.isin(tie).astype(int);print('audit rows',len(R),'creator-tied studios',many,'Stake-tied studios',tie)
    d['clean']=((d.adv_rtp!=1)&(d.adv_bpp==0)&(d.adv_top25==0)&(d.adv_creator==0)&(d.adv_audit==0)).astype(int);d['clean_strict']=((d.clean==1)&(d.adv_creator_strict==0)&(d.adv_stake_tie==0)).astype(int);d['clean_keep_bpp']=((d.adv_rtp!=1)&(d.adv_top25==0)&(d.adv_creator==0)&(d.adv_audit==0)).astype(int)
    # --- normal for a studio of its size in that release week
    u=(d.m>='2025-10')&(d.launch_players>0)&(d.age_days>=7);x=d[u];lt=np.log10(x.studio_prev_turnover.clip(lower=0)+1);Z=np.c_[lt,lt**2,x.studio_band=='top25',x.studio_band=='26-100',x.studio_band=='none',np.log10(x.studio_games_before+1)].astype(float);y=np.log10(x.launch_players+1).values
    R=demean(np.c_[y,Z],[x.week.values]);b=np.linalg.lstsq(R[:,1:],R[:,0],rcond=None)[0];res=R[:,0]-R[:,1:]@b;d['reach_vs_normal']=np.nan;d.loc[x.index,'reach_vs_normal']=10**res;d['log_reach_resid']=np.log10(d.reach_vs_normal)
    S,B6=fair_sample();d['in_random600']=d.key.isin(B6).astype(int);d['in_fair_sample']=d.key.isin(set(J(os.path.join(C,'model_sample.json')))).astype(int)
    d.drop(columns=['mi','nth_in_week']).to_pickle(os.path.join(C,'master.pkl'))
    import untied;t=untied.load()                          # game type, ties and earlier hits (gametype.py, ties.py, untied.py)
    for c in('game_type','game_type_source','untied','push_group','earlier_hit','best_month'):d[c]=t[c].values
    keep=d[(d.players_all>=1000)|(d.in_random600==1)|(d.in_fair_sample==1)];cols=[c for c in keep.columns if c not in('rdate','text','text_long','log_reach_resid','mi','nth_in_week','daysum_30d','m','page_max_win','week')]
    out=keep[cols].copy()
    for c in out.select_dtypes('float'):out[c]=out[c].map(lambda v:'' if pd.isna(v) else f'{v:.6g}')
    out.sort_values('players_all',ascending=False,key=lambda s:pd.to_numeric(s)).to_csv(os.path.join(DC,'games-master.csv.tmp'),index=False,encoding='utf-8-sig')
    for _ in range(20):                                    # readers may hold the file open for a moment on Windows
        try:os.replace(os.path.join(DC,'games-master.csv.tmp'),os.path.join(DC,'games-master.csv'));break
        except PermissionError:
            import time;time.sleep(3)
    print('master rows',len(out),'columns',len(cols));print('filled share:',{c:round(float((out[c].astype(str)!='').mean()),2) for c in cols})
    print('clean',int(keep.clean.sum()),'strict',int(keep.clean_strict.sum()));return d
if __name__=='__main__':main()
