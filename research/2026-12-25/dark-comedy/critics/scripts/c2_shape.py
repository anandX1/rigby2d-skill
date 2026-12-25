"""Critic 1. Shape of the whole catalogue, and what the 'master' file leaves out."""
import pickle,csv,collections,statistics as st,sys
S='C:/Users/hp/AppData/Local/Temp/claude/s/153534786327/scratchpad/data/'
g,rel=pickle.load(open(S+'all.pkl','rb'))
MON=[f'2025-{m:02d}' for m in range(5,13)]+[f'2026-{m:02d}' for m in range(1,13)]
n=len(g);A=[v[3] for v in g.values()]
print('live games',n,'studios',len({v[1] for v in g.values()}),'median all-time players',st.median(A))
for t in(1000,5000,10000,50000):print('  >=',t,sum(a>=t for a in A),f'{100*sum(a>=t for a in A)/n:.1f}%')
print('first month with any player data:',[ (MON[i],sum(v[6][i]>0 for v in g.values())) for i in range(20)])
by=collections.defaultdict(list)
for k,v in g.items():by[rel[k][:7]].append(v[3])
print('release month | games | median all-time | >=1k | >=5k | >=10k')
for m in sorted(by):
    b=by[m];print(m,len(b),st.median(b),*[f'{100*sum(a>=t for a in b)/len(b):.1f}%' for t in(1000,5000,10000)])
mk=set()
with open(S+'games-master.csv',encoding='utf-8-sig') as f:
    r=csv.DictReader(f)
    for x in r:mk.add(x['key'])
print('master rows',len(mk),'in live list',sum(k in g for k in mk))
inn=[g[k][3] for k in g if k in mk];out=[g[k][3] for k in g if k not in mk]
print('in master: median',st.median(inn),'>=1k',sum(a>=1000 for a in inn),'>=10k',sum(a>=10000 for a in inn),'| missing: n',len(out),'median',st.median(out),'>=1k',sum(a>=1000 for a in out),'>=10k',sum(a>=10000 for a in out))
print('smallest all-time players in master',min(inn),'largest missing',max(out))
q=collections.Counter(rel[k][:7] for k in g if k not in mk);t=collections.Counter(rel[k][:7] for k in g)
print('share of each release month missing from master',{m:f'{q[m]}/{t[m]}' for m in sorted(t)})
si=collections.Counter(v[1] for v in g.values());ms={g[k][1] for k in mk if k in g}
print('studios with no game in master',len(set(si)-ms),'of',len(si))
