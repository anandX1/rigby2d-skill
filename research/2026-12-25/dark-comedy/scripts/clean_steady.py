"""Main question: what do games people still open every day after months have that failures matched on launch size and date do not?
Steady = 90+ days old on 23 Dec 2026, 100+ players a day (middle of last 7 days), last week at least 60% of the first week of the 30 days, best two days under 15% of the 30-day sum.
Matched failure = untied, released within 45 days, best month between half and double, now under 20 a day. Up to 5 each, nearest launch size. python -X utf8 clean_steady.py"""
from clean_types import *
from clean_studio import share
import math
D=json.load(open(os.path.join(os.path.dirname(PANEL),'d30.json')));P=panel()
QK=re.compile(r'plinko|black ?jack|\bbj\b|\bdice\b|\bkeno\b|\blimbo\b|\bmines?\b|\bcrash\b|roulette|baccarat|hi-?lo\b|scratch|poker|\bbingo\b|\bwheel\b|\bflip\b|\bdarts\b|\bcases?\b|\bslide\b|chicken road|cross',re.I)
A='2026-09-24'
def stat(k):
    if k not in D:return None
    t=D[k][2];s=sum(t)
    return st.median(t[-7:]),st.median(t[:7]),sum(sorted(t)[-2:])/s if s else 1
G={k:x for k,x in P.items() if x.get('released') and x['released']<=A and (x['mp'] and max(x['mp'])>1)}
S=[]
for k,x in G.items():
    v=stat(k)
    if v and v[0]>=100 and v[0]>=.6*v[1] and v[2]<=.15:S.append((k,x,v))
S.sort(key=lambda z:-z[2][0])
grp=lambda k,x:'tied' if tied(k,x) else 'push?' if k.split('/')[0] in PUSH else 'clean'
def T(x):
    p=[float(v) for v in re.findall(r'[\d.]+',x['prices'] or '')]if isinstance(x['prices'],str) else [float(v) for v in (x['prices'] or [])]
    return dict(quick=bool(QK.search(x['name'] or '')),rtp=x['rtp'],maxw=x['max_win'],sd=x['sd'],beats=x['base_beats_pct'],nothing=x['base_nothing_pct'],buyb=x['buy_beats_pct'],nprice=len(p) or None,low=(min([v for v in p if v>1]) if [v for v in p if v>1] else None),bpp=x['bets_per_player'],avg=x['avg_bet_usd'],rank=x['studio_rank_release'],before=x['studio_games_before'])
if __name__=='__main__':
    print('keys',sorted(next(iter(P.values()))))
    print('games 90+ days old',len(G),'| steady',len(S),{g:sum(grp(k,x)==g for k,x,_ in S) for g in('clean','push?','tied')})
    for k,x,v in S:
        t=T(x);b=max(x['mp']);print(f"{grp(k,x):6}{'Q' if t['quick'] else ' '} {k[:46]:46} {x['name'][:24]:24} {x['released']} day {v[0]:6.0f} vs {v[1]:6.0f} best {b:6} now% {100*v[0]*30/b:4.0f} rtp {t['rtp'] and round(t['rtp'],1)} max {t['maxw']} sd {t['sd'] and round(t['sd'],1)} beats {t['beats']} buy {t['buyb']} bpp {t['bpp'] and round(t['bpp'])} avg {t['avg'] and round(t['avg'],2)} rank {t['rank']} before {t['before']}")
    C=[z for z in S if grp(z[0],z[1])=='clean'];out=[]
    used=set()
    for k,x,v in C:
        d0=dt.date.fromisoformat(x['released']);b=max(x['mp']);c=[]
        for g,y in G.items():
            if g==k or tied(g,y) or g.split('/')[0] in PUSH or abs((dt.date.fromisoformat(y['released'])-d0).days)>45:continue
            by=max(y['mp']);sv=stat(g);now=sv[0] if sv else 0
            if .5*b<=by<=2*b and now<20:c.append((abs(math.log(by/b)),g,y,now))
        c.sort(key=lambda z:z[0]);out.append((k,x,v,c[:5]));used|={z[1] for z in c[:5]}
        print('\n#',k,x['released'],'best',b,'| matched',len(c));[print('    ',g[:50],y['released'],'best',max(y['mp']),'now',n,'rtp',y['rtp'] and round(y['rtp'],1),'max',y['max_win'],'sd',y['sd'] and round(y['sd'],1),'rank',y['studio_rank_release']) for _,g,y,n in c[:5]]
    W=[T(x) for k,x,v,c in out if c];L=[T(P[g]) for g in used]
    print('\nTRAITS: steady',len(W),'with matches | failures',len(L))
    for f in W[0]:
        a=[t[f] for t in W if t[f] is not None];b=[t[f] for t in L if t[f] is not None]
        if f=='quick':print('quick game by name',sum(a),'of',len(a),'|',sum(b),'of',len(b))
        elif a and b:
            q=lambda v:(round(st.quantiles(v,n=4)[0],2),round(st.median(v),2),round(st.quantiles(v,n=4)[2],2)) if len(v)>3 else sorted(v)
            u=sum((p>r)+.5*(p==r) for p in a for r in b)/len(a)/len(b);print(f"{f:8} steady n{len(a)} quarter/middle/quarter {q(a)} | failures n{len(b)} {q(b)} | chance steady is higher {u:.2f}")
