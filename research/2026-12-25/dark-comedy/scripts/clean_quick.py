"""Do known quick casino games (plinko, blackjack, scratch, dice...) really do better, or did we only see the winners? Untied studios, all games released Oct 2025 - Nov 2026. python -X utf8 clean_quick.py"""
from clean_types import *
from clean_studio import share
P=panel()
Q=re.compile(r'plinko|black ?jack|\bbj\b|\bdice\b|\bkeno\b|\blimbo\b|\bmines?\b|\bcrash\b|roulette|baccarat|hi-?lo\b|scratch|video poker|\bbingo\b|\bwheel\b|coin ?flip|\bflip\b|\bdarts\b|\bcases?\b|\bslide\b',re.I)
G={k:x for k,x in P.items() if x.get('released') and '2025-10'<=x['released'][:7]<='2026-11' and not tied(k,x) and k.split('/')[0] not in PUSH}
def row(n,L):
    b=[best(x) for k,x in L]
    if not b:print(f'{n:52} none');return
    big=[x for k,x in L if best(x)>=2000];h=[[s for s in(share(x,m) for x in big) if s is not None] for m in(1,2,3)]
    dp=[x['days_per_player_30d'] for k,x in L if x['days_per_player_30d'] and (x['players_30d'] or 0)>=100]
    print(f"{n:52} n={len(b):5} studios {len({k.split('/')[0] for k,x in L}):4} middle {st.median(b):5.0f} | 1,000+ {100*sum(v>=1000 for v in b)/len(b):4.1f}% | 5,000+ {100*sum(v>=5000 for v in b)/len(b):4.1f}% | 10,000+ {100*sum(v>=10000 for v in b)/len(b):4.1f}% ({sum(v>=10000 for v in b)}) | of the {len(big)} with 2,000+: left +1 {100*st.median(h[0]) if h[0] else 0:.0f}% +2 {100*st.median(h[1]) if h[1] else 0:.0f}% +3 {100*st.median(h[2]) if h[2] else 0:.0f}% (n {len(h[1])}) | days/player {st.median(dp) if dp else 0:.2f}")
q=[(k,x) for k,x in G.items() if Q.search(x['name'] or '')];o=[(k,x) for k,x in G.items() if not Q.search(x['name'] or '')]
row('known quick games by name',q);row('all other games',o)
row('known quick games without LK7 and Degen Lab',[(k,x) for k,x in q if k.split('/')[0] not in('lk7','degen-lab')])
for t,p in(('plinko','plinko'),('blackjack',r'black ?jack|\bbj\b'),('scratch','scratch'),('dice',r'\bdice\b'),('keno',r'\bkeno\b'),('mines',r'\bmines?\b'),('crash',r'\bcrash\b'),('limbo',r'\blimbo\b')):row('  '+t,[(k,x) for k,x in q if re.search(p,x['name'],re.I)])
sm=lambda L:[(k,x) for k,x in L if (x['studio_rank_release'] or 9999)>100]
row('known quick games, studio outside the top 100',sm(q));row('all other games, studio outside the top 100',sm(o))
f=lambda L:[(k,x) for k,x in L if not x['studio_games_before']]
row("known quick games, studio's first game",f(q));row("all other games, studio's first game",f(o))
for t,p in(('scratch','scratch'),('blackjack',r'black ?jack|\bbj\b'),('plinko best 14','plinko')):
    L=sorted([(x['released'],k,x) for k,x in P.items() if re.search(p,x['name'] or '',re.I) and x.get('released')])
    if t.startswith('plinko'):L=sorted(sorted(L,key=lambda z:-best(z[2]))[:14])
    print('\n',t,len(L));[print(f"   {r} {k[:46]:46} {x['name'][:28]:28} best {best(x):6} now30 {x['players_30d']} max {x['max_win']} rtp {x['rtp'] and round(x['rtp'],1)} left {[round(100*s) if s is not None else None for s in(share(x,1),share(x,2),share(x,3))]}") for r,k,x in L]
D=json.load(open(os.path.join(os.path.dirname(PANEL),'d30.json')));m=[[0,0],[0,0],[0,0]]
for k,(n,p,t) in D.items():
    x=P.get(k)
    if not x or not x.get('released') or x['released']>'2026-11-15':continue
    i=0 if k.startswith('lk7/') and Q.search(n) else 1 if Q.search(n) else 2;m[i][0]+=sum(t[:2])/2;m[i][1]+=sum(t[2:6])/4
print('\n26-29 Nov against 24-25 Nov, games out by 15 Nov: LK7 quick x%.2f, other quick x%.2f, all other games x%.2f'%tuple(b/a for a,b in m))
r=[]
for k,(n,p,t) in D.items():
    x=P.get(k)
    if not x or not x.get('released'):continue
    d=(dt.date(2026,11,24)-dt.date.fromisoformat(x['released'])).days
    for i in range(5,26):
        if d+i<5:continue
        b=st.median(t[max(0,i-7):i])
        if t[i]>=700 and t[i]>=20*max(b,1):r.append((t[i],st.mean(t[-4:]),st.mean(t[-4:])/t[i],n,b,i));break
print('one-day pushes of 20x or more, 700+ players, by 19 Dec:',len(r),'| middle push day',st.median([a[0] for a in r]),'| middle left per day at the end',st.median([a[1] for a in r]),'=',round(100*st.median([a[2] for a in r]),1),'% | before the push',st.median([a[4] for a in r]),'| ended above twice the level before:',sum(a[1]>2*max(1,a[4]) for a in r))
