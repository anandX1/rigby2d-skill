"""Critic 1. My own loader: raw Insights pages on disk -> one small table of every live game.
Reads only: 138 raw ranking pages, the live directory, the 30-day ranking. Writes to scratch."""
import json,os,sys,pickle,time
T0=time.time()
AUD='F:/stake/docs/research/dark-comedy/cache/audit/'
CAT='F:/stake/docs/research/category-dec25/'
OUT=sys.argv[1]
g={}
for i in range(1,139):
    p=AUD+f'r_games_players_all_{i}.json'
    try:
        with open(p,encoding='utf8') as f:d=json.load(f)
    except FileNotFoundError:
        print('missing page',i);continue
    for x in d['games']:
        k=x['team']['slug']+'/'+x['game']['slug']
        g[k]=[x['game']['name'],x['team']['slug'],x['team']['name'],x['players'],x['bets'],x['turnoverUsd'],x['trend'][16:]]
    if i==1:print('page fields total',d['total'],'trend length',len(d['games'][0]['trend']))
print('games in ranking',len(g),round(time.time()-T0,1),'s')
with open(CAT+'cache/directory_live.json',encoding='utf8') as f:d=json.load(f)
L=d['games'] if isinstance(d,dict) else d
print('directory',len(L),'fields',list(L[0].keys()))
rel={}
for x in L:
    k=x['team']['slug']+'/'+x['game']['slug'];rel[k]=(x.get('released') or '')[:10]
print('in directory not in ranking',sum(k not in g for k in rel),'in ranking not in directory',sum(k not in rel for k in g))
pickle.dump((g,rel),open(OUT,'wb'))
print('saved',OUT,os.path.getsize(OUT),round(time.time()-T0,1),'s')
