"""Which untied studios outside the top 100 had a game that both found players and kept them? python -X utf8 clean_better.py"""
from clean_types import *
from clean_studio import share
P=panel();Q=re.compile(r'plinko|black ?jack|\bbj\b|\bdice\b|\bkeno\b|\blimbo\b|\bmines?\b|\bcrash\b|roulette|baccarat|hi-?lo\b|scratch|poker|\bbingo\b|\bwheel\b|\bflip\b|\bdarts\b|\bcases?\b|\bslide\b',re.I)
G=[(k,x) for k,x in P.items() if x.get('released') and '2025-10'<=x['released'][:7]<='2026-10' and not tied(k,x) and k.split('/')[0] not in PUSH and (x['studio_rank_release'] or 9999)>100]
big=[(k,x) for k,x in G if best(x)>=5000 and (x['rtp'] or 96)<=96.8]
print('untied studios outside the top 100, 5,000+ best month:',len(big),'of',len(G))
r=[]
for k,x in big:
    a,b,c=share(x,1),share(x,2),share(x,3)
    r.append(((a or 0)+(b or 0)*1.5+(c or 0),k,x,a,b,c))
r.sort(key=lambda z:-z[0]);pc=lambda v:'-' if v is None else f'{100*v:.0f}'
kept=[z for z in r if (z[3] or 0)>=.25 and (z[4] or 0)>=.12]
print('kept 25%+ after one month and 12%+ after two:',len(kept),'| of them known quick games by name',sum(bool(Q.search(z[2]['name'])) for z in kept))
for s,k,x,a,b,c in r[:34]:print(f"{'Q' if Q.search(x['name']) else ' '} {k[:50]:50} {x['name'][:26]:26} {x['released']} best {best(x):6} left {pc(a):>3} {pc(b):>3} {pc(c):>3} now30 {x['players_30d']:6} days/pl {x['days_per_player_30d'] or 0:.2f} bets/pl {x['bets_per_player']:.0f} rtp {x['rtp'] and round(x['rtp'],1)} max {x['max_win']} sd {x['sd'] and round(x['sd'],1)} | {(x.get('text') or '')[:110]!r}")
print('\nfirst games by word');
for w in(r'scratch',r'slingshot|catapult|angry',r'drop the|falling|parachut',r'black ?jack'):
    L=sorted((x['released'],k,best(x)) for k,x in P.items() if x.get('released') and (re.search(w,x['name'] or '',re.I) or re.search(w,(x.get('text') or '')[:400],re.I)));print(w,L[:5])
k='black-coffee-studios/the-kraken';print('\nThe Deep money',P[k]['mt'][MONTHS.index('2026-03'):],'bets',P[k]['mb'][MONTHS.index('2026-03'):])
print('\nmonkey / garage / car games around Grease Monkey, untied');d0=dt.date(2026,10,31)
for v,d,g,x in sorted([(best(x),(dt.date.fromisoformat(x['released'])-d0).days,g,x) for g,x in P.items() if x.get('released') and abs((dt.date.fromisoformat(x['released'])-d0).days)<=30 and not tied(g,x) and re.search(r'monkey|\bape\b|chimp|gorilla|garage|mechanic|grease|car wash|race car|racer|engine|motor|workshop',(x['name'] or '')+' '+(x.get('text') or '')[:260],re.I)],key=lambda z:-z[0])[:22]:print(f"  {v:6} {d:+3}d {g[:46]:46} {x['name'][:26]:26} left {pc(share(x,1))} rtp {x['rtp'] and round(x['rtp'],1)} max {x['max_win']} sd {x['sd'] and round(x['sd'],1)} prices {x['prices']} beats {x['base_beats_pct']} rank {x['studio_rank_release']} | {(x.get('text') or '')[:100]!r}")
