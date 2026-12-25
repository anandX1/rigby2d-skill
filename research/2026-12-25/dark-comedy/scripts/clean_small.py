"""Small untied studios (outside the top 100 or unranked at release) with a game that 30+ people a day still open after 90+ days; and the 30+ a day trait test against matched failures (now under 5 a day). python -X utf8 clean_small.py"""
from clean_steady2 import *
from clean_fetch import cached,run
import math
if __name__=='__main__':
    C=[k for k,x in G.items() if grp(k,x)=='clean'];q=lambda k:bool(QK.search(P[k]['name'] or ''));rk=lambda k:P[k]['studio_rank_release'] or 9999
    Z=sorted([k for k in C if steady(k,30) and rk(k)>100],key=lambda k:-stat(k)[0])
    run([f'games/{k}?range=all' for k in Z],40)
    print(len(Z),'small-studio games')
    for k in Z:
        x=P[k];v=stat(k);d=cached(f'games/{k}?range=all') or {};p=d.get('profile') or {};t=((p.get('tagline') or '')+' | '+(p.get('description') or ''));t=t if len(t)>8 else (x.get('text') or '')
        b=max(x['mp']);print(f"{'Q' if q(k) else ' '} {k[:44]:44} {x['name'][:26]:26} {x['released']} day {v[0]:4.0f} vs {v[1]:4.0f} best {b:6} rtp {x['rtp'] and round(x['rtp'],1)} max {x['max_win']} sd {x['sd'] and round(x['sd'],1)} bpp {round(x['bets_per_player'] or 0)} avg {round(x['avg_bet_usd'] or 0,2)} before {x['studio_games_before']} prices {x['prices']} | {t[:260]!r}")
    W=[k for k in C if steady(k,30)];used=set();pair=[]
    for k in W:
        d0=dt.date.fromisoformat(P[k]['released']);b=max(P[k]['mp']);c=[]
        for g in C:
            if g==k or abs((dt.date.fromisoformat(P[g]['released'])-d0).days)>45:continue
            by=max(P[g]['mp']);now=(stat(g) or (0,))[0]
            if .5*b<=by<=2*b and now<5:c.append((abs(math.log(by/b)),g))
        c.sort();used|={g for _,g in c[:5]};pair.append((k,[g for _,g in c[:5]]))
    a=[T(P[k]) for k,c in pair if c];b=[T(P[g]) for g in used];print('\n30+ A DAY: steady',len(a),'of',len(W),'with matches | failures',len(b))
    for f in a[0]:
        u=[t[f] for t in a if t[f] is not None];w=[t[f] for t in b if t[f] is not None]
        if f=='quick':print('quick by name',sum(u),'of',len(u),'|',sum(w),'of',len(w));continue
        z=lambda v:[round(i,2) for i in st.quantiles(v,n=4)];print(f"{f:8} steady n{len(u)} {z(u)} | failures n{len(w)} {z(w)} | chance higher {sum((p>r)+.5*(p==r) for p in u for r in w)/len(u)/len(w):.2f}")
    print('\nreturn test, 30+ a day, games with 2,000+ in best month, not Black Coffee or Sunnie')
    B=[k for k in C if max(P[k]['mp'])>=2000 and P[k]['rtp'] and k.split('/')[0] not in('black-coffee-studios','sunnie-gaming')]
    for n,F in(('quick',q),('others',lambda k:not q(k))):
        for lo,hi in((0,95.9),(95.9,96.15),(96.15,96.8),(96.8,101)):
            L=[k for k in B if F(k) and lo<=P[k]['rtp']<hi];s=sum(steady(k,30) for k in L)
            if L:print(f'  {n:7} return {lo}-{hi}: {s} of {len(L)} = {100*s/len(L):.1f}%')
