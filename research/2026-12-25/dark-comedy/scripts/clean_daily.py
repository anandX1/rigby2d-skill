"""Daily life of each winner (90 days to 24 Dec 2026) and days that stand out from the platform. python -X utf8 clean_daily.py"""
from clean_fetch import *
W=['Mon','Tue','Wed','Thu','Fri','Sat','Sun'];wd=lambda d:W[dt.date.fromisoformat(d).weekday()]
def series(k):
    d=cached(f'games/{k}?range=90d');return {x['date']:x for x in d['series'] if x['players']} if d and 'series' in d else {}
def platform():
    s=json.load(open(os.path.join(R,'cache/why/summary_range-90d.json'),encoding='utf8'));return {x['date']:x['players'] for x in s['series']}
def spikes(D,pl,lim=1.35,mn=150):
    ds=[d for d in sorted(D) if d in pl];o=[]
    for i,d in enumerate(ds):
        if i<3:continue
        b=st.median([D[x]['players']/pl[x] for x in ds[max(0,i-7):i]]);r=D[d]['players']/pl[d]/b
        if r>=lim and D[d]['players']>=mn:o.append((d,wd(d),D[d]['players'],round(r,2)))
    return o
def money(D,lim=2.5,mn=5e4):
    ds=sorted(D);o=[]
    for i,d in enumerate(ds):
        if i<4:continue
        b=st.median([D[x]['turnoverUsd'] for x in ds[max(0,i-7):i]])
        if D[d]['turnoverUsd']>lim*b and D[d]['turnoverUsd']>mn:o.append((d,round(D[d]['turnoverUsd']/1e6,2),round(D[d]['turnoverUsd']/b,1),round(D[d]['turnoverUsd']/max(1,D[d]['bets']),2)))
    return o
if __name__=='__main__':
    pl=platform();print('last platform days',list(sorted(pl.items()))[-3:])
    for k in WIN:
        D=series(k);rel=cached(f'games/{k}?range=90d')['facts']['released'];ds=sorted(D);new=rel>='2026-09-25'
        print('\n##',k,rel,wd(rel),'days',len(ds))
        if new:print('  ',' '.join(f"{d[5:]}{wd(d)[0:2] if wd(d) in('Fri','Mon') else ''}:{D[d]['players']}" for d in ds[:92]))
        else:
            wk=[ds[i:i+7] for i in range(0,len(ds)-6,7)];print('   weekly mean/day:',' '.join(f"{w[0][5:]}:{st.mean([D[d]['players'] for d in w]):.0f}" for w in wk))
        print('   SPIKES',spikes(D,pl));print('   MONEY',money(D))
        a=ds[1:8] if new else None
        if new and len(ds)>=8:
            f=st.mean([D[d]['players'] for d in ds[1:8]]);l=st.mean([D[d]['players'] for d in ds[-8:-1]]);t=sum(D[d]['players'] for d in ds);b=sum(D[d]['bets'] for d in ds);u=sum(D[d]['turnoverUsd'] for d in ds)
            print(f'   first week {f:.0f}/day, last full week {l:.0f}/day; bets per player-day first week {sum(D[d]["bets"] for d in ds[1:8])/max(1,sum(D[d]["players"] for d in ds[1:8])):.0f}, last {sum(D[d]["bets"] for d in ds[-8:-1])/max(1,sum(D[d]["players"] for d in ds[-8:-1])):.0f}; avg bet ${u/b:.2f}')
