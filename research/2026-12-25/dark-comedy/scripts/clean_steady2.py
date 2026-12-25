"""How rare is a steady game, and which kinds and studios have them? Same rule as clean_steady.py. python -X utf8 clean_steady2.py"""
from clean_steady import *
import collections
def steady(k,m=100):
    v=stat(k);return bool(v and v[0]>=m and v[0]>=.6*v[1] and v[2]<=.15)
if __name__=='__main__':
    N={g:[k for k,x in G.items() if grp(k,x)==g] for g in('clean','push?','tied')}
    for m in(100,30):print(f'steady at {m}+ a day:',{g:f"{sum(steady(k,m) for k in L)} of {len(L)} = {100*sum(steady(k,m) for k in L)/len(L):.1f}%" for g,L in N.items()})
    C=N['clean'];X=P
    def rate(name,L):
        if L:print(f"  {name:44} games {len(L):5} | 100+ a day {sum(steady(k) for k in L):3} = {100*sum(steady(k) for k in L)/len(L):5.2f}% | 30+ a day {sum(steady(k,30) for k in L):3} = {100*sum(steady(k,30) for k in L)/len(L):5.2f}%")
    q=lambda k:bool(QK.search(X[k]['name'] or ''));rk=lambda k:X[k]['studio_rank_release'] or 9999
    print('CLEAN, by kind');rate('known quick games by name',[k for k in C if q(k)]);rate('all others',[k for k in C if not q(k)])
    rate('quick, without LK7 and Degen Lab',[k for k in C if q(k) and k.split('/')[0] not in('lk7','degen-lab')])
    for a,b in((1,25),(26,100),(101,9998),(9999,9999)):
        rate(f'studio rank {a}-{b} quick',[k for k in C if q(k) and a<=rk(k)<=b]);rate(f'studio rank {a}-{b} others',[k for k in C if not q(k) and a<=rk(k)<=b])
    print('CLEAN, reached 5,000+ in best month');B=[k for k in C if max(X[k]['mp'])>=5000];rate('quick',[k for k in B if q(k)]);rate('others',[k for k in B if not q(k)])
    B1=[k for k in C if max(X[k]['mp'])>=20000];rate('quick, 20,000+',[k for k in B1 if q(k)]);rate('others, 20,000+',[k for k in B1 if not q(k)])
    print('by swing (standard deviation), 5,000+ in best month')
    for a,b in((0,5),(5,10),(10,20),(20,30),(30,45),(45,999)):rate(f'sd {a}-{b}',[k for k in B if X[k]['sd'] is not None and a<=X[k]['sd']<b])
    print('by top prize, 5,000+');[rate(f'top {a}-{b}',[k for k in B if X[k]['max_win'] and a<=X[k]['max_win']<b]) for a,b in((0,2000),(2000,9000),(9000,16000),(16000,30000),(30000,9e9))]
    print('by return, 5,000+');[rate(f'rtp {a}-{b}',[k for k in B if X[k]['rtp'] and a<=X[k]['rtp']<b]) for a,b in((0,95.9),(95.9,96.15),(96.15,96.6),(96.6,96.8),(96.8,101))]
    print('by studio games before, 5,000+');[rate(f'before {a}-{b}',[k for k in B if a<=(X[k]['studio_games_before'] or 0)<b]) for a,b in((0,1),(1,4),(4,10),(10,99))]
    print('\nSTUDIOS with a steady game: 90+ day games, steady, middle now per day')
    s=collections.defaultdict(list)
    for k in G:s[k.split('/')[0]].append(k)
    R=[(sum(steady(k) for k in L)/len(L),sum(steady(k) for k in L),len(L),z,st.median([(stat(k) or (0,))[0] for k in L]),grp(L[0],P[L[0]])) for z,L in s.items() if any(steady(k) for k in L)]
    for r in sorted(R,key=lambda r:(r[5],-r[0])):print(f"  {r[5]:6} {r[3]:26} {r[1]:3} of {r[2]:3} = {100*r[0]:4.0f}% middle now {r[4]:6.0f}")
    for z in('terminal-games','daedalus','glass-cannon','monolith','coreffect-interactive','lk7','mirror-image-gaming','degen-lab','black-coffee-studios','sunnie-gaming'):
        print('\n',z,[(P[k]['name'][:22],P[k]['released'][2:],max(P[k]['mp']),round((stat(k) or (0,))[0])) for k in sorted(s[z],key=lambda k:-(stat(k) or (0,))[0])[:14]])
