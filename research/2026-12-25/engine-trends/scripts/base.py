"""Step 1. One light table of every listed game: base.jsonl (key, name, studio, release, totals, monthly players, monthly turnover, last-30-day daily players).
Input: official Insights ranking pages already cached by the dark-comedy study. No network."""
import json,glob,os
H=os.path.dirname(os.path.abspath(__file__));OUT=os.path.join(H,'..','cache');DC='F:/stake/docs/research/dark-comedy/cache/'
P={}
for x in json.load(open(DC+'census/directory.json',encoding='utf8'))['games']:
    k=x['team']['slug']+'/'+x['game']['slug'];P[k]=dict(k=k,n=' '.join(x['game']['name'].split()),s=x['team']['slug'],sn=' '.join(x['team']['name'].split()),r=(x['released'] or '')[:10])
def add(pat,f):
    for p in sorted(glob.glob(DC+pat)):
        for e in json.load(open(p,encoding='utf8'))['games']:
            k=e['team']['slug']+'/'+e['game']['slug']
            if k not in P:P[k]=dict(k=k,n=e['game']['name'],s=e['team']['slug'],sn=e['team']['name'],r='')
            f(P[k],e)
def a(x,e):x.update(p=e['players'],b=e['bets'],t=e['turnoverUsd'],mp=e['trend'][-16:])
def b(x,e):x.update(p30=e['players'],b30=e['bets'],t30=e['turnoverUsd'],dp=e['trend'])
def c(x,e):x.update(mt=e['trend'][-20:])
def d(x,e):x.update(mb=e['trend'][-20:])
add('census/rank_all_p*.json',a);add('census/rank_30d_p*.json',b);add('stats/rank_turnover_p*.json',c);add('stats/rank_bets_p*.json',d)
with open(os.path.join(OUT,'base.jsonl'),'w',encoding='utf8') as f:
    for x in P.values():f.write(json.dumps(x,ensure_ascii=False,separators=(',',':'))+'\n')
print(len(P),'games; no release',sum(not x['r'] for x in P.values()),'; no players',sum('p' not in x for x in P.values()),'; no turnover trend',sum('mt' not in x for x in P.values()),'; no 30d',sum('p30' not in x for x in P.values()))
