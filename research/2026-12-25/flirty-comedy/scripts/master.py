"""All games on Engine: release date, studio, all-time and 30-day players/bets/turnover. From the cached official directory and rankings."""
import json,os
H=os.path.dirname(os.path.abspath(__file__));R=os.path.join(H,'../../')
D=json.load(open(R+'category-dec25/cache/directory_live.json',encoding='utf8'))['games']
M={x['team']['slug']+'/'+x['game']['slug']:dict(name=(x['game']['name'] or '').strip(),studio=x['team']['name'],released=x['released']) for x in D}
for r in('all','30d'):
    for p in range(1,139):
        for g in json.load(open(R+f'dark-comedy/cache/census/rank_{r}_p{p:03d}.json',encoding='utf8'))['games']:
            k=g['team']['slug']+'/'+g['game']['slug'];m=M.setdefault(k,dict(name=g['game']['name'],studio=g['team']['name'],released=None))
            m['p_'+r]=g['players'];m['b_'+r]=g['bets'];m['t_'+r]=g['turnoverUsd']
json.dump(M,open(os.path.join(H,'../cache/master.json'),'w',encoding='utf8'),ensure_ascii=False)
print(len(M),sum('p_all' in m for m in M.values()),sum('p_30d' in m for m in M.values()))
