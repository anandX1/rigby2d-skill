"""Critic 1. Holding, days per player, best-of-studio multiples, and non-slot base rates."""
import pickle,json,collections,statistics as st,re,datetime as dt,math
S='C:/Users/hp/AppData/Local/Temp/claude/s/153534786327/scratchpad/data/'
g,rel=pickle.load(open(S+'all.pkl','rb'));D=json.load(open(S+'details.json',encoding='utf8'));R,T,PUSH=pickle.load(open(S+'odds.pkl','rb'))
r30={x['k']:x for v in json.load(open(S+'rank30.json',encoding='utf8')).values() for x in v}
Q=lambda v,p:sorted(v)[min(len(v)-1,int(p*len(v)))]
# 1 holding: players two months after the best month, best month Jan-Sep 2026 (so the later month is complete)
H=[]
for k,v in g.items():
    t=v[6];b=max(t);i=t.index(b)
    if b>=40000 and 8<=i<=16:H.append((t[i+2]/b,k,b))
H.sort(reverse=True);h=[x[0] for x in H]
print('games with a 40k+ best month (Jan-Sep 2026):',len(H),'median kept after two months',round(st.median(h),2),'90th pct',round(Q(h,.9),2));print('  kept >=56%:',sum(x>=.555 for x in h),'>=91%:',sum(x>=.9 for x in h))
print('  best 14:',[(k,b,round(a,2)) for a,k,b in H[:14]])
for k in('donut-gaming/ganja-snail','valkyrie/odins-vault','evoslot/haunted_duels','coreffect-interactive/angry-balls'):
    t=g[k][6];b=max(t);i=t.index(b);print('  ',k,'best',b,'then',t[i+1:i+4],'two months later',round(t[i+2]/b,2) if i+2<20 else None)
# 2 days per player
d0=dt.date(2026,12,23);A=[]
for k,d in D.items():
    if k not in g or not d:continue
    p=d['tot']['players'] if d.get('tot') else 0;s=sum((x['players'] or 0) for x in d['days'] if x['date']<='2026-12-23' and x['date']>rel[k])
    age=(d0-dt.date.fromisoformat(rel[k])).days
    if p>=300 and age>=21:A.append([age,k,p,s/p,p/max(1,max(g[k][6]))])
A.sort();idx={x[1]:i for i,x in enumerate(A)}
NS=re.compile(r'plinko|keno|\bmines\b|\bdice\b|crash|blackjack|baccarat|roulette|limbo|scratch|hi-?lo|video ?poker|pachinko|\bwheel\b|coin ?flip|\bdrop the\b|angry balls|penalty|\bdarts\b',re.I)
def adj(k,minp,pool=None,w=40):
    B=[x for x in A if x[2]>=minp and(pool is None or pool(x[1]))];a=[x for x in B if x[1]==k]
    if not a:return None
    i=B.index(a[0]);n=B[max(0,i-w):i+w+1];return round(a[0][3],2),round(a[0][3]/st.median(x[3] for x in n),2),len(n),(n[0][0],n[-1][0])
for k in('coreffect-interactive/angry-balls','donut-gaming/ganja-snail','black-coffee-studios/the-kraken','degen-lab/plinko-xtreme','mirror-image-gaming/drop-the-boss','mirror-image-gaming/drop-the-boss-2-maralago','lk7/plinko-100000'):
    print(k,'days/player, against age:',adj(k,1000),'| against age, 300+ players:',adj(k,300))
O=[x for x in A if x[0]>=200];rk=lambda v:[sorted(v).index(y) for y in v]
def sp(a,b):
    a,b=rk(a),rk(b);ma,mb=st.mean(a),st.mean(b);return sum((x-ma)*(y-mb) for x,y in zip(a,b))/math.sqrt(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))
print('games 200+ days old with 300+ players',len(O),'median days/player',round(st.median(x[3] for x in O),2),'Angry Balls rank',sum(x[3]>=O[[y[1] for y in O].index('coreffect-interactive/angry-balls')][3] for x in O),'corr days/player vs 30d players',round(sp([x[3] for x in O],[x[2] for x in O]),2),'vs average bet',round(sp([x[3] for x in O],[g[x[1]][5]/max(1,g[x[1]][4]) for x in O]),2))
print('  top 12 by days/player among them:',[(x[1],x[2],round(x[3],2)) for x in sorted(O,key=lambda x:-x[3])[:12]])
ns=[x for x in O if NS.search(g[x[1]][0])];sl=[x for x in O if not NS.search(g[x[1]][0])];print('  non-slot by name',len(ns),round(st.median(x[3] for x in ns),2),'others',len(sl),round(st.median(x[3] for x in sl),2))
# 3 best game against its own studio's middle game, +-90 days
by=collections.defaultdict(list)
for k in g:by[g[k][1]].append((dt.date.fromisoformat(rel[k]),k,max(g[k][6][:])))
M=[]
for s,l in by.items():
    if len(l)<8:continue
    best=None
    for d,k,p in l:
        o=[q for e,j,q in l if j!=k and abs((e-d).days)<=90]
        if len(o)>=7 and st.median(o)>0:
            m=p/st.median(o)
            if best is None or m>best[0]:best=(m,k,p,len(o),st.median(o))
    if best:M.append((best,s))
v=[b[0] for b,s in M];print('studios with 8+ games in a window',len(M),'best game / middle sibling: median',round(st.median(v),1),'share >=6.4x',round(sum(x>=6.4 for x in v)/len(v),2),'share >=7x',round(sum(x>=7 for x in v)/len(v),2))
big=[(b,s) for b,s in M if b[4]>=5000];v=[b[0] for b,s in big];print('  studios whose middle sibling has 5,000+ in its best month',len(big),'median of best multiple',round(st.median(v),1),'>=6.4x',sum(x>=6.4 for x in v),'list',sorted([(round(b[0],1),b[1],b[3]) for b,s in big],reverse=True)[:14])
# 4 non-slots
for lab,a,b in(('Nov25-May26','2025-11-01','2026-05-31'),('Jun-Aug26','2026-06-01','2026-08-31'),('Sep-23Nov26','2026-09-01','2026-11-23')):
    for t2,fn in(('non-slot name',lambda k:NS.search(g[k][0])),('other',lambda k:not NS.search(g[k][0]))):
        q=[r for r in R if a<=r['d']<=b and r['s'] not in T and r['s'] not in PUSH and r['best']<10000 and fn(r['k'])]
        if q:print(lab,t2,'untied, no earlier 10k game: n',len(q),'median',st.median(r['a'] for r in q),*[f">={t//1000}k {sum(r['a']>=t for r in q)} ({100*sum(r['a']>=t for r in q)/len(q):.1f}%)" for t in(1000,5000,10000)])
