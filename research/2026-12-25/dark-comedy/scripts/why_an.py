import json,os,statistics as st,datetime as dt,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from why_fetch import *
def G(k,r='all'):
    p=fn(f'games/{k}?range={r}');return json.load(open(p,encoding='utf8')) if os.path.exists(p) else None
def daily(k):
    D={}
    h=os.path.join(H,'../../market-dec17/history',k.replace('/','__')+'.json')
    if os.path.exists(h):
        for x in json.load(open(h,encoding='utf8'))['series']:D[x['date']]=x
    g=G(k,'90d')
    if g:
        for x in g['series']:D[x['date']]=x
    return D
if __name__=='__main__':
    s=json.load(open(fn('summary?range=all'),encoding='utf8'));print({k:(str(v)[:200] if k!='series' else [(x['date'][:7],x['players'],round(x['turnoverUsd']/1e6)) for x in v if x['players']>1]) for k,v in s.items()})
    for k in W+S+X[:21]:
        a=G(k);f=a.get('facts') or {}
        P=json.load(open(fn(f"publishers/{k.split('/')[0]}?range=all"),encoding='utf8'));pm={x['date']:x for x in P['series']}
        print('\n##',k,f.get('released'),f"rtp {f.get('rtp',0):.4f} max {f.get('maxWin')} sd {f.get('standardDeviation',0):.1f} all players {a['totals']['players']} turn ${a['totals']['turnoverUsd']/1e6:.1f}M bets/pl {a['totals']['bets']/max(1,a['totals']['players']):.0f} avg ${a['totals']['turnoverUsd']/max(1,a['totals']['bets']):.2f}")
        for x in a['series']:
            if x['players']>1:
                q=pm.get(x['date'],{});print('  ',x['date'][:7],f"pl {x['players']:7} bets/pl {x['bets']/x['players']:6.0f} avg ${x['turnoverUsd']/x['bets']:.2f} studio {q.get('players')} share {x['players']/max(1,q.get('players',1)):.0%} turnShare {x['turnoverUsd']/max(1,q.get('turnoverUsd',1)):.0%}")
