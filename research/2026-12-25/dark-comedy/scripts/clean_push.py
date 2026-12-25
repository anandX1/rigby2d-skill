"""Which games jumped out of nowhere on one day between 24 Nov and 23 Dec 2026, long after release? Needs d30.json (all games, 30 daily player counts, from cache/census/rank_30d_p*.json)."""
from clean_lib import *
D=json.load(open(os.path.join(os.path.dirname(PANEL),'d30.json')));P=panel();d0=dt.date(2026,11,24);W=['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
tot=[sum(v[2][i] for v in D.values()) for i in range(30)]
rows=[]
for k,(n,p,t) in D.items():
    x=P.get(k);r=dt.date.fromisoformat(x['released']) if x and x.get('released') else None
    if not r:continue
    for i in range(5,30):
        day=d0+dt.timedelta(i)
        if (day-r).days<5:continue
        b=st.median(t[max(0,i-7):i]);q=t[i]/max(b,1)
        if t[i]>=700 and q>=5:rows.append((day.isoformat(),W[day.weekday()],k,n,x['released'],b,t[i],round(q,1),t[i+1:i+5],t[-4:],x['studio_rank_release'],x['players_all']));break
rows.sort()
print('platform sum of games by day',[(str(d0+dt.timedelta(i))[5:],v) for i,v in enumerate(tot)])
print(len(rows),'games: 700+ players in a day and 5x+ the median of the week before, 5+ days after release')
for r in rows:print(*r,sep=' | ')
print('\n1 Dec for all VANDAL games')
for k,(n,p,t) in D.items():
    if k.startswith('vandal/'):print(k,P[k]['released'],t)
