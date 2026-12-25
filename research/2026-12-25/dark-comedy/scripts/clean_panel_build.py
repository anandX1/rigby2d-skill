import pickle,json,os,time
t=time.time()
C=r'F:\stake\docs\research\dark-comedy\cache\stats'
import pandas as pd
d=pd.read_pickle(os.path.join(C,'master.pkl'))
print(d.shape,time.time()-t);print(list(d.columns)[:200])
pk=pickle.load(open(os.path.join(C,'panel.pkl'),'rb'))
print(type(pk),len(pk),[getattr(x,'shape',None) for x in pk])
dd,pl,tu,be=pk
print(list(dd.columns))
keys=list(dd.key)
out={}
dm=d.set_index('key')
cols=[c for c in ['name','studio','studio_name','released','players_all','bets_all','turnover_all','players_30d','bets_30d','turnover_30d','studio_prev_turnover','studio_rank_release','studio_prev_players','studio_games_before','studio_games_in_week','weekday','age_days','theme','rtp','max_win','sd','players_release_month','players_next_month','launch_players','month2_share','month3_share','month6_share','days_per_player_30d','bets_per_player','avg_bet_usd','day0_2_best','week1_avg_players','settled_avg_players','settled_share','days_per_player_life','n_modes','prices','top_price','min_buy','base_beats_pct','base_nothing_pct','base_max_one_in','buy_price','buy_beats_pct','main_mechanic','adv_rtp','adv_top25','adv_creator','adv_creator_strict','adv_audit','adv_stake_tie','adv_bpp','bpp_z','clean','clean_strict','reach_vs_normal','text','look','cast'] if c in dm.columns]
import math
def f(v):
    if isinstance(v,float) and math.isnan(v):return None
    try:
        import numpy as np
        if isinstance(v,(np.integer,)):return int(v)
        if isinstance(v,(np.floating,)):return None if np.isnan(v) else float(v)
    except Exception:pass
    if isinstance(v,(str,int,float)) or v is None:return v
    return str(v)
for i,k in enumerate(keys):
    r=dm.loc[k] if k in dm.index else None
    o={c:f(r[c]) for c in cols} if r is not None else {}
    j=[int(x) for x in pl[i]];o['mp']=j;o['mt']=[round(float(x)) for x in tu[i]];o['mb']=[int(x) for x in be[i]]
    out[k]=o
json.dump(out,open(r'C:\Users\hp\AppData\Local\Temp\claude\s\153534786327\scratchpad\panel.json','w',encoding='utf8'),ensure_ascii=False)
print(len(out),time.time()-t)
for k in out:
    if k.startswith('black-coffee'):print(k,out[k]['name'],out[k]['released'],out[k]['players_all'],out[k]['mp'][-14:])
