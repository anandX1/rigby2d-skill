"""Critic 1. Copy the feature columns I need out of the statistics agent's master (a scratch copy)."""
import pandas as pd,pickle,sys
S='C:/Users/hp/AppData/Local/Temp/claude/s/153534786327/scratchpad/data/'
d=pd.read_pickle(S+'master.pkl');print('rows',len(d),'columns',len(d.columns))
want='key theme theme_conf theme_source max_win rtp sd n_modes top_price min_buy base_nothing_pct base_crumbs_pct n_base n_buys in_fair_sample studio_games_before week_slot studio_band week rdate released players_all sequel_mark sequel_link text prices'.split()
c=[x for x in want if x in d];print('missing',[x for x in want if x not in d])
e=d[c].copy()
if 'text' in e:e['text']=e['text'].fillna('').str.len()
try:
    t=pd.read_pickle('F:/stake/docs/research/dark-comedy/cache/stats/types.pkl');e=e.merge(t[['key','type_name','type_text']],on='key',how='left')
except Exception as x:print('types',x)
for k in('max_win','rtp','sd','n_modes','top_price','base_nothing_pct','base_crumbs_pct','in_fair_sample'):
    print(k,int(e[k].notna().sum()),'known;',int((e[k]==1).sum()) if k=='in_fair_sample' else '')
print(e.theme.value_counts().to_dict());print(e.theme_source.value_counts().head(12).to_dict() if 'theme_source' in e else '')
e.to_dict('list');pickle.dump({k:list(e[k]) for k in e},open(S+'feat.pkl','wb'));print('ok')
