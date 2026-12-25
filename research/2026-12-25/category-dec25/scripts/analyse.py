import re,csv,random,statistics as st,collections,datetime as dt,math
from fetch import *
from tags import *
S=load('sample.json');D=load('details.json');O=load('blind_order.json');P=pop();R=load('rank30.json')
END=dt.date(2026,12,23)
# look
LN={'F':'flat cartoon','G':'glossy cartoon','P':'semi-real painted','R':'3D/photoreal','A':'anime','X':'pixel/retro','I':'dark inked','B':'plain/abstract','?':'unknown'}
look={}
for line in open('looktags.txt'):
    start,rest=line.strip().split(' ',1)
    for i,t in enumerate(rest.split(';')):
        a,c,col,conf=t.split()
        cast={'1':'one character','0':'no character','S':'sexualised','V':'versus','M':'group, not opposed','?':'unknown'}[c]
        look[O[int(start)-1+i]]={'look':LN[a[0]],'face':{'1':'yes','0':'no','?':'unknown'}[a[1]],'cast':cast,'colour':col.replace('?','unknown'),'conf':conf}
assert len(look)==240,len(look)
# mechanic
M={}
def put(k,m,src):
    if k not in M:M[k]=(m,src)
for x in SAMPLE.split(','):
    i,m=x.split();put(O[int(i)-1],m,'description')
repo=list(csv.reader(open('F:/stake/studio/library/ideas/MECHANICS-NUMBERS.csv',encoding='utf-8-sig')))[1:]
more=load('more.json')
for k in ('evoslot/haunted_duels','degen-lab/five-fangs'):put(k,'duel','description')
for r in repo:put(r[1],REPO[r[0]],'repo tag (rules/description)')
for x in MORE.split(','):
    i,m=x.split();put(more[int(i)],m,'description')
def named(n):
    for m,rx in NAMES.items():
        if re.search(rx,n,re.I):return m
for e in P:
    m=named(e['name'])
    if m:put(e['k'],m,'name only')
def age(e):return (END-dt.date.fromisoformat(e['released'])).days if e.get('released') else 999
def band(e):a=age(e);return '<=30d' if a<=30 else '31-90d' if a<=90 else '>90d'
def stay(k):
    d=D.get(k)
    if not d or not d['tot']['players']:return None
    pl=d['tot']['players'];return (sum(x['players'] for x in d['days'])/pl,d['tot']['bets']/pl,pl)
PD={e['k']:e for e in P}
base={}
for e in P[:1200]:
    s=stay(e['k'])
    if s and s[2]>=200:base.setdefault(band(e),[]).append(s[:2])
BM={b:(st.median(x[0] for x in v),st.median(x[1] for x in v)) for b,v in base.items()}
def adj(e,min_players=50):
    s=stay(e['k'])
    if not s or s[2]<min_players:return None
    b=BM[band(e)];return (s[0]/b[0],s[1]/b[1])
def fisher(a,n1,b,n2):
    K=a+b;N=n1+n2
    pr=lambda x:math.comb(n1,x)*math.comb(n2,K-x)/math.comb(N,K)
    p0=pr(a);return min(1,sum(pr(x) for x in range(max(0,K-n2),min(K,n1)+1) if pr(x)<=p0*1.0000001))
def perm(a,b,n=5000):
    if len(a)<3 or len(b)<3:return None
    obs=abs(st.median(a)-st.median(b));z=a+b;rn=random.Random(1);c=0
    for _ in range(n):
        rn.shuffle(z);c+=abs(st.median(z[:len(a)])-st.median(z[len(a):]))>=obs-1e-12
    return c/n
top=[e for e in S if e['group']=='top'];rnd=[e for e in S if e['group']!='top']
def one_per_studio(L,key,val,reps=300):
    rn=random.Random(5);tot=0
    by={}
    for e in L:by.setdefault(e['studio'],[]).append(e)
    for _ in range(reps):
        pick=[rn.choice(v) for v in by.values()];tot+=sum(key(e)==val for e in pick)/len(pick)
    return tot/reps
def table(title,key,cats_min=1):
    print('\n##',title)
    cats=collections.Counter(key(e) for e in S)
    print('cat | top/120 | rnd/120 | top share of category | p | 1/studio top% vs rnd% | med players top | med players rnd | since1Oct top vs rnd | stay days (age-adj, n) | stay bets (n) | p stay | 1/studio stay')
    E=[(e,adj(e)) for e in S];E=[(e,a) for e,a in E if a]
    nt=[e for e in top if e['released']>='2026-10-01'];nr=[e for e in rnd if e['released']>='2026-10-01']
    for c,n in cats.most_common():
        if n<cats_min:continue
        t=[e for e in top if key(e)==c];r=[e for e in rnd if key(e)==c]
        a=[x[0] for e,x in E if key(e)==c];b=[x[0] for e,x in E if key(e)!=c];bt=[x[1] for e,x in E if key(e)==c]
        # one per studio for stay
        rn=random.Random(9);by={}
        for e,x in E:
            if key(e)==c:by.setdefault(e['studio'],[]).append(x[0])
        os_=st.median(st.median([rn.choice(v) for v in by.values()]) for _ in range(300)) if by else 0
        p=perm(a,b)
        print(f"{c} | {len(t)} | {len(r)} | {len(t)/n:.0%} | {fisher(len(t),120,len(r),120):.3f} | {one_per_studio(top,key,c):.0%} vs {one_per_studio(rnd,key,c):.0%} | {st.median([e['players'] for e in t]) if t else '-'} | {st.median([e['players'] for e in r]) if r else '-'} | {sum(key(e)==c for e in nt)}/{len(nt)} vs {sum(key(e)==c for e in nr)}/{len(nr)} | {st.median(a) if a else 0:.2f} ({len(a)}) | {st.median(bt) if bt else 0:.2f} | {p} | {os_:.2f} ({len(by)})")
lk=lambda f:(lambda e:look[e['k']][f])
