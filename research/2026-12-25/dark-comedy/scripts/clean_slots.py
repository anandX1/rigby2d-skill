"""Slots only: untied slots that 30+ people a day still open after 90+ days against slots matched on launch size and date that died. python -X utf8 clean_slots.py"""
from clean_steady2 import *
import math
ACT={'coreffect-interactive/angry-balls','mirror-image-gaming/drop-the-boss','mirror-image-gaming/drop-the-boss-2-maralago','mirror-image-gaming/drop-the-neta','coreffect-interactive/golden-goal','coreffect-interactive/brick-breaker','coreffect-interactive/pool-bonanza','loody-games/ice-bite','the-originals/3099-24','crimsonclover/luck-engine'}
if __name__=='__main__':
    C=[k for k,x in G.items() if grp(k,x)=='clean'];slot=lambda k:not QK.search(P[k]['name'] or '') and k not in ACT and not k.startswith('the-originals/')
    W=sorted([k for k in C if slot(k) and steady(k,30)],key=lambda k:-stat(k)[0]);print(len(W),'slots with 30+ a day')
    for k in W:
        x=P[k];v=stat(k);b=max(x['mp']);print(f"  {k[:46]:46} {x['name'][:24]:24} {x['released']} day {v[0]:4.0f} best {b:6} rtp {x['rtp'] and round(x['rtp'],1)} max {x['max_win']} sd {x['sd'] and round(x['sd'],1)} beats {x['base_beats_pct']} nothing {x['base_nothing_pct']} buy {x['buy_price']}:{x['buy_beats_pct']} bpp {round(x['bets_per_player'] or 0)} avg {round(x['avg_bet_usd'] or 0,2)} rank {x['studio_rank_release']} before {x['studio_games_before']} | {(x.get('text') or '')[:90]!r}")
    used=set();n=0
    for k in W:
        d0=dt.date.fromisoformat(P[k]['released']);b=max(P[k]['mp']);c=[]
        for g in C:
            if g==k or not slot(g) or abs((dt.date.fromisoformat(P[g]['released'])-d0).days)>45:continue
            by=max(P[g]['mp']);now=(stat(g) or (0,))[0]
            if .5*b<=by<=2*b and now<10:c.append((abs(math.log(by/b)),g))
        c.sort();used|={g for _,g in c[:6]};n+=bool(c)
    a=[T(P[k]) for k in W];b=[T(P[g]) for g in used];print('\nslots: steady',len(a),'with matches',n,'| failures',len(b))
    for f in a[0]:
        if f=='quick':continue
        u=[t[f] for t in a if t[f] is not None];w=[t[f] for t in b if t[f] is not None];z=lambda v:[round(i,2) for i in st.quantiles(v,n=4)]
        print(f"{f:8} steady n{len(u)} {z(u)} | failures n{len(w)} {z(w)} | chance higher {sum((p>r)+.5*(p==r) for p in u for r in w)/len(u)/len(w):.2f}")
    s=collections.Counter(k.split('/')[0] for k in W);print(s.most_common())
    print('left after 1 month',[round(100*share(P[k],1)) if share(P[k],1) is not None else None for k in W])
    for z in s:
        L=[k for k in C if k.startswith(z+'/') and slot(k)];print(z,sum(steady(k,30) for k in L),'of',len(L))
