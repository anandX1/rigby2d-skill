"""Critic 1. Rechecks figures quoted in my own report before hand-in."""
import pickle,csv,statistics as st
S='C:/Users/hp/AppData/Local/Temp/claude/s/153534786327/scratchpad/data/'
g,rel=pickle.load(open(S+'all.pkl','rb'));R,T,PUSH=pickle.load(open(S+'odds.pkl','rb'))
v=sorted((g[k][3],g[k][0].strip(),rel[k]) for k in g if g[k][1]=='terminal-games');print('Terminal Games',len(v),'games, 8,000+:',sum(x[0]>=8000 for x in v),'10,000+:',sum(x[0]>=10000 for x in v),'lowest',v[:4])
for L in(5000,10000):
    q=[r for r in R if '2026-10-01'<=r['d']<='2026-11-23' and r['s'] not in T and r['s'] not in PUSH and r['best']<L];print('no earlier game over',L,': games',len(q),{t:f"{sum(r['a']>=t for r in q)} = {100*sum(r['a']>=t for r in q)/len(q):.2f}%" for t in(1000,5000,10000)})
for r in csv.DictReader(open(S+'failure.csv',encoding='utf-8-sig')):
    if any('no type word' in str(x).lower() for x in r.values()):print({k:x for k,x in r.items() if x})
W={'angry-balls','drop-the-boss','plinko-100000','plinko-xtreme','blackjack-100','grease-monkey','the-deep','the-kraken','sugar-factory-2','scratch-mania','motherclucker','five-horsemen','immortal','dead-canyon','liliths-curse','lilith-s-curse','skull-gates'}
N={'angry balls','drop the boss','plinko 100000','plinko xtreme','blackjack 100','grease monkey','the deep','sugar factory 2','scratch mania','motherclucker','five horsemen','immortal','dead canyon',"lilith's curse","lilith’s curse",'skull gates'}
for k in g:
    if g[k][0].strip().lower() in N and g[k][3]>1000:print('  ',g[k][0].strip(),k,rel[k],g[k][3])
