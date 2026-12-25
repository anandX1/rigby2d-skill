"""Critic 1. Honest odds. All 13,785 live games, not a sample.
untied A = no CONFIRMED/LIKELY tie in the audit. untied B = A, minus the seven studios in the unexplained shared push.
earlier hit = the studio already had, released on an earlier day, a game that today has 10,000+ all-time players (also tested: 5,000+, and best month before release)."""
import pickle,csv,collections,math,random,statistics as st
S='C:/Users/hp/AppData/Local/Temp/claude/s/153534786327/scratchpad/data/'
g,rel=pickle.load(open(S+'all.pkl','rb'))
adv=list(csv.DictReader(open(S+'advantages.csv',encoding='utf-8-sig')))
tied=set()
for x in adv:
    if x['creator_grade'] in('CONFIRMED','LIKELY') or x['stake_grade'] in('CONFIRMED','LIKELY'):tied.add(x['game_id'].split('/')[0])
doc=set('valkyrie donut-gaming paperclip uppercut twist titan massive knucklehead monstrums the-originals evoslot giga xposed-studios colorful-play creative-city butter partyhat-play spinify blackout slotgpt coban meta-gaming infinity-labs elevation lucky-labs maverick-studios all-or-nothing mercy-labs parowdee bad-decision'.split())
print('tied studios from advantages.csv',len(tied),sorted(tied));print('in their script but not graded in the csv',sorted(doc-tied));print('in csv not in script',sorted(tied-doc))
T=tied|doc
PUSH=set('hyper-play daedalus monolith glass-cannon phantom-interactive pocket-play terminal-games knucklehead'.split())
MON=[f'2025-{m:02d}' for m in range(5,13)]+[f'2026-{m:02d}' for m in range(1,13)]
by=collections.defaultdict(list)
for k in g:by[g[k][1]].append((rel[k],k))
for s in by:by[s].sort()
R=[]
for s,l in by.items():
    for d,k in l:
        pr=[j for e,j in l if e<d]
        i=MON.index(d[:7])
        bm=max([max(g[j][6][:i]or[0]) for j in pr] or [0])
        R.append(dict(k=k,s=s,d=d,a=g[k][3],n0=len(pr),best=max([g[j][3] for j in pr] or [0]),bm=bm,pk=max(g[k][6][i:i+2])))
pickle.dump((R,T,PUSH),open(S+'odds.pkl','wb'))
def wil(x,n,z=1.96):
    if not n:return(0,0)
    p=x/n;c=p+z*z/2/n;h=z*math.sqrt(p*(1-p)/n+z*z/4/n/n);q=1+z*z/n;return(100*(c-h)/q,100*(c+h)/q)
def boot(rows,t,B=600):
    c=collections.defaultdict(lambda:[0,0])
    for r in rows:c[r['s']][0]+=r['a']>=t;c[r['s']][1]+=1
    v=list(c.values());rnd=random.Random(5);o=[]
    for _ in range(B):
        z=rnd.choices(v,k=len(v));o.append(100*sum(a for a,b in z)/sum(b for a,b in z))
    o.sort();return o[int(.025*B)],o[int(.975*B)]
def show(tag,rows):
    n=len(rows);
    if not n:print(tag,'none');return
    o=[]
    for t in(1000,5000,10000):
        x=sum(r['a']>=t for r in rows);lo,hi=boot(rows,t);o.append(f'>={t//1000}k {x}/{n} = {100*x/n:.1f} ({lo:.1f}-{hi:.1f})')
    print(f"{tag}: studios {len({r['s'] for r in rows})}, median {st.median(r['a'] for r in rows):.0f} | "+' | '.join(o))
W={'Aug 2026':('2026-08-01','2026-08-31'),'Sep 2026':('2026-09-01','2026-09-30'),'Oct 2026':('2026-10-01','2026-10-31'),'1-23 Nov 2026':('2026-11-01','2026-11-23'),'Oct 1-Nov 23':('2026-10-01','2026-11-23'),'Aug 1-Nov 23':('2026-08-01','2026-11-23')}
un=lambda r,push:r['s'] not in T and(not push or r['s'] not in PUSH)
for w,(a,b) in W.items():
    q=[r for r in R if a<=r['d']<=b]
    print('==',w)
    show(' everyone',q);show(' tied',[r for r in q if r['s'] in T]);show(' shared push',[r for r in q if r['s'] in PUSH and r['s'] not in T])
    show(' untied A, no earlier 10k game',[r for r in q if un(r,0) and r['best']<10000]);show(' untied B, no earlier 10k game',[r for r in q if un(r,1) and r['best']<10000])
    show(' untied B, no earlier 5k game',[r for r in q if un(r,1) and r['best']<5000])
    show(' untied B, WITH an earlier 10k game',[r for r in q if un(r,1) and r['best']>=10000])
    show(' no tie filter at all, no earlier 10k game',[r for r in q if r['best']<10000])
    show(' untied B, 1-5 earlier games, best of them under 1,000',[r for r in q if un(r,1) and 1<=r['n0']<=5 and r['best']<1000])
    show(' untied B, 1-5 earlier games, best 1,000-9,999',[r for r in q if un(r,1) and 1<=r['n0']<=5 and 1000<=r['best']<10000])
    show(' untied B, first ever game',[r for r in q if un(r,1) and r['n0']==0])
