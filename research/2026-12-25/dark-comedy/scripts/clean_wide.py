"""Wide test, untied slots only (no quick games): does any game number go with keeping players? Rank correlation with the share of the best month left after 1 month, and 30+ a day after 90 days. python -X utf8 clean_wide.py"""
from clean_slots import *
def ranks(v):
    o=sorted(range(len(v)),key=lambda i:v[i]);r=[0]*len(v);i=0
    while i<len(o):
        j=i
        while j+1<len(o) and v[o[j+1]]==v[o[i]]:j+=1
        for m in range(i,j+1):r[o[m]]=(i+j)/2
        i=j+1
    return r
def sp(a,b):
    a,b=ranks(a),ranks(b);n=len(a);ma=sum(a)/n;mb=sum(b)/n
    return sum((x-ma)*(y-mb) for x,y in zip(a,b))/math.sqrt(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))
if __name__=='__main__':
    slot=lambda k:not QK.search(P[k]['name'] or '') and k not in ACT and not k.startswith(('the-originals/','lk7/'))
    C=[k for k,x in P.items() if x.get('released') and '2025-10'<=x['released'][:7]<='2026-10' and grp(k,x)=='clean' and slot(k) and x['mp'] and max(x['mp'])>=2000 and share(x,1) is not None]
    print('untied slots with 2,000+ in best month',len(C))
    for f in('rtp','max_win','sd','base_beats_pct','base_nothing_pct','buy_beats_pct','avg_bet_usd','studio_rank_release','studio_games_before'):
        L=[k for k in C if P[k][f] is not None and (f!='buy_beats_pct' or (P[k]['buy_price'] and 80<=float(P[k]['buy_price'])<=150))]
        print(f"  {f:20} n {len(L):5} rank correlation with share left after 1 month {sp([float(P[k][f]) for k in L],[share(P[k],1) for k in L]):+.2f}")
    print('  best month itself',round(sp([max(P[k]['mp']) for k in C],[share(P[k],1) for k in C]),2))
    B=[k for k in C if P[k]['buy_beats_pct'] is not None and P[k]['buy_price'] and 80<=float(P[k]['buy_price'])<=150]
    for a,b in((0,15),(15,25),(25,35),(35,101)):
        L=[k for k in B if a<=P[k]['buy_beats_pct']<b];M=[k for k in L if k in G]
        print(f"  ~100x bonus pays back {a}-{b}%: slots {len(L)} | left after 1 month, middle {100*st.median([share(P[k],1) for k in L]):.0f}% | 90+ days old {len(M)}, 30+ a day {sum(steady(k,30) for k in M)}",[P[k]['name'] for k in M if steady(k,30)])
    for a,b in((0,4),(4,8),(8,12),(12,20),(20,101)):
        L=[k for k in C if P[k]['base_beats_pct'] is not None and a<=P[k]['base_beats_pct']<b];M=[k for k in L if k in G]
        if L:print(f"  base spin beats price {a}-{b}%: slots {len(L)} | left after 1 month, middle {100*st.median([share(P[k],1) for k in L]):.0f}% | 90+ days old {len(M)}, 30+ a day {sum(steady(k,30) for k in M)}")
