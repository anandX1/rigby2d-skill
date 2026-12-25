"""Critic 1. A measure that ignores one-off jumps: the MIDDLE day's players over days 15-30 after release. Retests the odds and the main verdicts."""
import pickle,collections,statistics as st,datetime as dt,math,random,numpy as np,gc
S='C:/Users/hp/AppData/Local/Temp/claude/s/153534786327/scratchpad/data/'
D=pickle.load(open('F:/stake/docs/research/dark-comedy/cache/stats/details.pkl','rb'));g,rel=pickle.load(open(S+'all.pkl','rb'));X={}
end=dt.date(2026,12,23)
for k in list(D):
    a=(D[k] or {}).get('90d')
    if a and k in rel and rel[k]>='2026-09-25':
        r0=dt.date.fromisoformat(rel[k]);s={(dt.date.fromisoformat(z['date'])-r0).days:z['players'] or 0 for z in a['series']};X[k]=[s.get(i,0) for i in range(0,(end-r0).days+1)]
del D;gc.collect();pickle.dump(X,open(S+'daily.pkl','wb'))
R,T,PUSH=pickle.load(open(S+'odds.pkl','rb'));rec={r['k']:r for r in R}
def steady(x):return st.median(x[14:30]) if len(x)>=30 else None
def two(x):t=sum(x);return sum(sorted(x,reverse=True)[:2])/t if t else 0
def jump(x):
    """biggest rise on day 4 or later: day / middle of the five days before, counted when the day has 500+ players"""
    b=0
    for i in range(4,len(x)):
        if x[i]>=500:b=max(b,x[i]/max(1,st.median(x[max(0,i-5):i])))
    return b
A={k:(steady(x),two(x),jump(x)) for k,x in X.items() if len(x)>=30};print('games with 30 full days',len(A));h=X['vandal/hard-hat-havoc'];print('HHH: middle day of days 15-30:',steady(h) if len(h)>=30 else st.median(h[14:]),'two best days',round(two(h),2),'jump x',round(jump(h)))
un=lambda s:s not in T and s not in PUSH;W=lambda r:'2026-10-01'<=r['d']<='2026-11-23'
fr={}
for m in('2026-10','2026-11'):
    q=[r for r in R if r['d'][:7]==m and W(r) and r['a']<1000];fr[m]=len(q)/max(1,sum(r['k'] in A for r in q));b=[r for r in R if r['d'][:7]==m and W(r) and r['a']>=1000];print(m,'under 1,000: weight',round(fr[m],1),'known',sum(r['k'] in A for r in q),'| 1,000+ known',sum(r['k'] in A for r in b),'of',len(b))
w=lambda r:1. if r['a']>=1000 else fr[r['d'][:7]]
G={'untied, no earlier hit':lambda r:un(r['s']) and r['best']<10000,'  of these: had games, none over 1,000 in a month':lambda r:un(r['s']) and r['best']<10000 and r['bm']<1000 and r['n0']>0,'untied, with an earlier hit':lambda r:un(r['s']) and r['best']>=10000,'tied':lambda r:r['s'] in T,'shared push':lambda r:r['s'] in PUSH and r['s'] not in T}
rnd=random.Random(4)
for n,f in G.items():
    q=[r for r in R if W(r) and f(r) and r['k'] in A];tot=sum(map(w,q));o=[]
    c=collections.defaultdict(list)
    for r in q:c[r['s']].append(r)
    v=list(c.values())
    for t in(10,50,100,300):
        p=100*sum(w(r) for r in q if A[r['k']][0]>=t)/tot;z=[]
        for _ in range(300):
            y=[r for l in rnd.choices(v,k=len(v)) for r in l];z.append(100*sum(w(r) for r in y if A[r['k']][0]>=t)/sum(map(w,y)))
        z.sort();o.append(f'{t}+ a day: {p:.1f} ({z[7]:.1f}-{z[292]:.1f}) n {sum(A[r["k"]][0]>=t for r in q)}')
    print(n,'| games stood for',round(tot),'|',' | '.join(o))
for t in(1000,5000,10000):
    q=[r for r in R if W(r) and un(r['s']) and r['best']<10000 and r['a']>=t and r['k'] in A];j=[r for r in q if A[r['k']][2]>=5 and A[r['k']][1]>=.4];print(f'untied, no earlier hit, {t}+ players:',len(q),'| half or more of visits on two days',sum(A[r['k']][1]>=.5 for r in q),'| 5x jump and 40%+ on two days',len(j),'| steady 10+',sum(A[r['k']][0]>=10 for r in q),'50+',sum(A[r['k']][0]>=50 for r in q),'100+',sum(A[r['k']][0]>=100 for r in q),'300+',sum(A[r['k']][0]>=300 for r in q))
q=[r for r in R if W(r) and un(r['s']) and r['best']<10000 and r['k'] in A];q.sort(key=lambda r:-A[r['k']][0]);print('best 16 by steady players:')
for r in q[:16]:print('  ',r['k'],r['d'],'steady',A[r['k']][0],'players',r['a'],'two best days',f"{100*A[r['k']][1]:.0f}%",'jump x',round(A[r['k']][2]),'earlier games',r['n0'],'last 7 days',round(sum(X[r['k']][-7:])/7),f"avg bet ${g[r['k']][5]/g[r['k']][4]:.2f}")
print('the 10,000+ ones:');[print('  ',r['k'],r['a'],'steady',A[r['k']][0],'two best days',f"{100*A[r['k']][1]:.0f}%",'jump x',round(A[r['k']][2],1)) for r in sorted(q,key=lambda r:-r['a']) if r['a']>=10000]
pickle.dump((A,fr),open(S+'steady.pkl','wb'))
