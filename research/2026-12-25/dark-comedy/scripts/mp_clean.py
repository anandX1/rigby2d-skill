"""10-MATHS-PROVEN: where the clean games sit in the market on page-level maths, against all games with page data and against their own studio's games. Plain csv, no pandas.
Source: games-master.csv (official Insights 30 days to 23 Dec 2026 + circus.fyi public demo pages). Writes cache/maths/clean.json"""
import csv,json,os,random,math,sys
H=os.path.dirname(os.path.abspath(__file__));R=os.path.join(H,'..')
f=lambda v:float(v) if v not in ('','nan','None',None) else None
rows=list(csv.DictReader(open(R+'/games-master.csv',encoding='utf8')))
N=['rtp','max_win','sd','base_nothing_pct','base_crumbs_pct','base_beats_pct','buy_beats_pct','n_modes','players_all','players_30d','days_per_player_30d','bets_per_player','players_first30','reach_vs_normal','released_days']
for r in rows:
    for k in N:r[k]=f(r.get(k))
ID=[k for k in rows[0] if k in('id','slug','game_id','key')] or [list(rows[0])[0]];ID=ID[0]
print('id column',ID,'rows',len(rows),'with page odds',sum(r['base_beats_pct'] is not None for r in rows))
print('clean flags',{v:sum(r['clean']==v for r in rows) for v in {r['clean'] for r in rows}})
W=['vandal/hard-hat-havoc','coreffect-interactive/angry-balls','aqua-gaming/drop-the-boss','black-coffee-studios/grease-monkey','black-coffee-studios/the-kraken','terminal-games/motherclucker','daedalus/dead-canyon','terminal-games/immortal']
by={r[ID]:r for r in rows}
W=[w if w in by else next((k for k in by if k.endswith('/'+w.split('/')[1])),w) for w in W]
base=[r for r in rows if r['base_beats_pct'] is not None and (r['players_all'] or 0)>=300]
big=[r for r in base if (r['players_all'] or 0)>=3000]
pc=lambda v,L:round(100*(sum(x<v for x in L)+.5*sum(x==v for x in L))/len(L)) if v is not None and L else None
out={}
for w in W:
    r=by.get(w)
    if not r:print('missing',w);continue
    o={k:r[k] for k in N};o['released']=r['released'];o['studio_band']=r['studio_band'];o['clean']=r['clean']
    for k in ('rtp','max_win','sd','base_nothing_pct','base_crumbs_pct','base_beats_pct','buy_beats_pct','n_modes'):
        o['pct_'+k]=pc(r[k],[x[k] for x in base if x[k] is not None]);o['pctbig_'+k]=pc(r[k],[x[k] for x in big if x[k] is not None])
    sib=[x for x in rows if x[ID].split('/')[0]==w.split('/')[0] and x[ID]!=w and x['players_all']]
    o['studio_games']=[(x[ID].split('/')[1],x['released'],x['players_all'],x['players_30d'],x['days_per_player_30d'],x['bets_per_player'],x['rtp'],x['max_win'],round(x['sd'],1) if x['sd'] else None,x['base_nothing_pct'],x['base_beats_pct'],x['buy_beats_pct']) for x in sorted(sib,key=lambda x:x['released'])]
    out[w]=o
    print('\n',w,o['released'],'players',o['players_all'],'| nothing',o['base_nothing_pct'],f"(above {o['pct_base_nothing_pct']}%)",'beats',o['base_beats_pct'],f"(above {o['pct_base_beats_pct']}% / big games {o['pctbig_base_beats_pct']}%)",'sd',round(o['sd'],1),f"({o['pct_sd']}%)",'max',o['max_win'],f"({o['pct_max_win']}%)",'buy',o['buy_beats_pct'],f"({o['pct_buy_beats_pct']}%)",'modes',o['n_modes'],f"({o['pct_n_modes']}%)")
    for s in o['studio_games'][-14:]:print('    ',*s)
json.dump({'n_base':len(base),'n_big':len(big),'games':out},open(R+'/cache/maths/clean.json','w'))
