"""Did players stay? Share of the best month left 1, 2 and 3 months later, against every game of the same age with 5,000+ players in its best month. Also: LK7 on 26 Nov, one-day pushes, Drop the Boss money before Oct 2025. python -X utf8 clean_hold.py"""
from clean_lib import *
from clean_studio import best,share
P=panel()
def rel(x):return dt.date.fromisoformat(x['released'])
OK=[(k,x) for k,x in P.items() if x.get('released') and '2025-10'<=x['released'][:7]<='2026-11' and best(x)>=5000]
print('games with 5,000+ in the best month',len(OK))
def pctl(v,L):return round(100*sum(a<v for a in L)/len(L)) if L else None
for k in WIN:
    x=P[k];d=rel(x);o=[]
    peers=[(g,y) for g,y in OK if g!=k and abs((rel(y)-d).days)<=30]
    line=f"{k:42} best {best(x):6} peers {len(peers):3}"
    for n in(1,2,3):
        v=share(x,n);L=[s for s in(share(y,n) for g,y in peers) if s is not None]
        line+=f" | +{n}: {v if v is None else round(100*v)}% vs middle {round(100*st.median(L)) if L else '-'}% (beats {pctl(v,L) if v is not None else '-'}% of {len(L)})"
    r=(x['players_30d'] or 0)/best(x);L=[(y['players_30d'] or 0)/best(y) for g,y in peers];line+=f" | now/best {100*r:.0f}% vs {100*st.median(L) if L else 0:.0f}% (beats {pctl(r,L)}%)"
    dp=x['days_per_player_30d'];L=[y['days_per_player_30d'] for g,y in peers if y['days_per_player_30d']];line+=f" | days/player {dp:.2f} vs {st.median(L) if L else 0:.2f} (beats {pctl(dp,L)}%)"
    bp=x['bets_per_player'];L=[y['bets_per_player'] for g,y in peers];line+=f" | bets/player {bp:.0f} vs {st.median(L) if L else 0:.0f} (beats {pctl(bp,L)}%)"
    print(line)
x=P['mirror-image-gaming/drop-the-boss'];i=MONTHS.index('2025-06');print('\nDrop the Boss money by month from Jun 2025',x['mt'][i:],'bets',x['mb'][i:])
print('games out by 26 Jun 2025:',sum(1 for y in P.values() if y.get('released') and y['released']<='2025-06-26'),'by 1 Jan 2026:',sum(1 for y in P.values() if y.get('released') and y['released']<='2026-01-01'))
D=json.load(open(os.path.join(os.path.dirname(PANEL),'d30.json')))
print('\nLK7 24-25 Nov vs 26-29 Nov vs last 7 days');s=[0]*30
for k,(n,p,t) in sorted(D.items(),key=lambda z:-z[1][1]):
    if k.startswith('lk7/'):
        s=[a+b for a,b in zip(s,t)]
        if p>=250:print(f"  {n[:30]:30} {st.mean(t[:2]):6.0f} {st.mean(t[2:6]):6.0f} x{st.mean(t[2:6])/max(1,st.mean(t[:2])):.2f}  last7 {st.mean(t[-7:]):6.0f} x{st.mean(t[-7:])/max(1,st.mean(t[:2])):.2f}")
print('  all LK7',[int(v) for v in s])
tot=[sum(v[2][i] for v in D.values()) for i in range(30)];print('  all games ratio 26-29 / 24-25 Nov:',round(st.mean(tot[2:6])/st.mean(tot[:2]),2),'last7:',round(st.mean(tot[-7:])/st.mean(tot[:2]),2))
