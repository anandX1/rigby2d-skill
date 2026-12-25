"""What the same studio, with the same advantages, gives its OTHER games. python -X utf8 why_base.py"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from why_an import *
import csv
R=[r for r in csv.DictReader(open(os.path.join(H,'../../category-dec25/C-studio-releases.csv'),encoding='utf-8-sig'))]
B={}
for q in P:
    g30=json.load(open(fn(f'publishers/{q}?range=30d'),encoding='utf8'))['games']
    N={g['game']['name'].lower().replace("'",''):g for g in g30}
    L=[]
    for r in R:
        if r['studio']!=q:continue
        g=N.get(r['name'].lower().replace("'",''))
        L.append(dict(name=r['name'],date=dt.date.fromisoformat(r['date']),pk=float(r['peak_players_first_2_months'] or 0),all=int(r['players_all_time'] or 0),p30=(g or {}).get('players'),slug=(g or {}).get('game',{}).get('slug')))
    B[q]=L;print(q,len(L),'games; matched 30d',sum(x['p30'] is not None for x in L),'of',len(g30))
def rowfor(k):
    q,s=k.split('/');L=B[q];me=next(x for x in L if x['slug']==s)
    o=[x for x in L if x is not me and abs((x['date']-me['date']).days)<=90 and x['pk']]
    o30=[x for x in L if x is not me and abs((x['date']-me['date']).days)<=45 and x['p30']]
    m=st.median([x['pk'] for x in o]);mm=max(o,key=lambda x:x['pk']);m30=st.median([x['p30'] for x in o30]) if o30 else 0;b30=max(o30,key=lambda x:x['p30']) if o30 else None
    rk=1+sum(x['pk']>me['pk'] for x in o)
    a=G(k);
    return f"{k:45} peak-month {me['pk']:>8.0f} | studio ±90d n={len(o):2} median {m:>7.0f} best {mm['name']} {mm['pk']:.0f} | x{me['pk']/m:.1f} rank {rk}/{len(o)+1} || 30d {me['p30']} vs ±45d n={len(o30)} median {m30:.0f} best {b30['name'] if b30 else ''} {b30['p30'] if b30 else ''} x{(me['p30'] or 0)/m30 if m30 else 0:.1f}"
if __name__=='__main__':
    for k in W+S:
        try:print(rowfor(k))
        except Exception as e:print(k,'ERR',repr(e))
    print()
    for k in W+S:
        d=json.load(open(fn(f'games/{k}?range=30d'),encoding='utf8'));t=d['totals'];sr=[x['players'] for x in d['series'] if x['players']]
        pv=(d.get('previous') or {}).get('players')
        print(f"{k:45} 30d {t['players']:7} days/pl {sum(sr)/t['players']:.2f} bets/pl {t['bets']/t['players']:.0f} avg ${t['turnoverUsd']/t['bets']:.2f} prev30 {pv} hold {st.mean(sr[-7:])/st.mean(sr[:7]):.2f}")
