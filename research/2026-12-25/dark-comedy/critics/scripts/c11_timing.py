"""Critic 1. Like-for-like odds by month, four games in a row, at-the-time studio record, and first-of-week releases."""
import pickle,json,collections,statistics as st,datetime as dt,math
S='C:/Users/hp/AppData/Local/Temp/claude/s/153534786327/scratchpad/data/'
g,rel=pickle.load(open(S+'all.pkl','rb'));R,T,PUSH=pickle.load(open(S+'odds.pkl','rb'))
MON=[f'2025-{m:02d}' for m in range(5,13)]+[f'2026-{m:02d}' for m in range(1,13)];by=collections.defaultdict(list)
for r in R:by[r['s']].append(r)
un=lambda s:s not in T and s not in PUSH
print('LIKE FOR LIKE: released on days 1-23, better of the release month and the next (December has 24 days); untied, no earlier 10k game')
for m in('2026-06','2026-07','2026-08','2026-09','2026-10','2026-11'):
    i=MON.index(m);q=[r for r in R if r['d'][:7]==m and int(r['d'][8:])<=23 and un(r['s']) and r['best']<10000];v=[max(g[r['k']][6][i:i+2]) for r in q]
    print(' ',m,'games',len(v),'median',st.median(v),{t:f'{sum(x>=t for x in v)} = {100*sum(x>=t for x in v)/len(v):.1f}%' for t in(1000,5000,10000)})
for lab,a,b in(('1 Oct-23 Nov','2026-10-01','2026-11-23'),('1-23 Nov','2026-11-01','2026-11-23'),('1 Aug-23 Nov','2026-08-01','2026-11-23')):
    q=[]
    for s,l in by.items():
        if not un(s):continue
        for r in l:
            if a<=r['d']<=b and r['bm']<1000 and any(x['d'][:7]<r['d'][:7] for x in l):q.append(r)
    print('AT THE TIME, had a game out in an earlier month, none over 1,000 in any month,',lab,': games',len(q),'studios',len({r['s'] for r in q}),{t:f"{sum(r['a']>=t for r in q)} = {100*sum(r['a']>=t for r in q)/len(q):.1f}%" for t in(1000,5000,10000)},'5k+:',[(r['k'],r['a'],r['d']) for r in q if r['a']>=5000][:14])
for lab,a,b in(('first of the four out Aug-Sep 2026','2026-08-01','2026-09-30'),('first of the four out 1 Oct-5 Nov 2026','2026-10-01','2026-11-05')):
    n=0;hit=collections.Counter();n2=0;hit2=collections.Counter()
    for s,l in by.items():
        if not un(s):continue
        l.sort(key=lambda r:(r['d'],r['k']))
        for i,r in enumerate(l):
            if a<=r['d']<=b and r['best']<10000 and i+3<len(l) and l[i+3]['d']<='2026-11-23':
                m=max(x['a'] for x in l[i:i+4]);n+=1
                for t in(1000,5000,10000):hit[t]+=m>=t
                if r['n0']<=5 and r['best']<1000:
                    n2+=1
                    for t in(1000,5000,10000):hit2[t]+=m>=t
                break
    print('FOUR IN A ROW, untied, no earlier 10k game,',lab,': studios',n,{t:f'{hit[t]} = {100*hit[t]/max(1,n):.1f}%' for t in(1000,5000,10000)},'| at most 5 earlier games, none over 1,000:',n2,dict(hit2))
d=json.load(open('F:/stake/docs/research/category-dec25/cache/directory_live.json',encoding='utf8'))['games'];print('released field example',d[0]['released']);tm={}
for x in d:
    try:tm[x['team']['slug']+'/'+x['game']['slug']]=dt.datetime.fromisoformat(x['released'].replace('Z','+00:00')).replace(tzinfo=None)
    except Exception:pass
def wk(t):
    a=dt.datetime(2026,10,1,23) if t>=dt.datetime(2026,10,4) else dt.datetime(2026,10,2,0);return math.floor((t-a).total_seconds()/604800)
rec={r['k']:r for r in R}
for lab,a,b in(('Aug-Sep 2026',dt.datetime(2026,8,1),dt.datetime(2026,10,1)),('Oct-Nov 2026',dt.datetime(2026,10,1),dt.datetime(2026,12,1))):
    c=collections.defaultdict(list)
    for k,t in tm.items():
        if a<=t<b:c[(k.split('/')[0],wk(t))].append((t,k))
    for t2,fn in(('untied, no earlier 10k game',lambda s,k:un(s) and rec[k]['best']<10000),('untied, earlier 10k game',lambda s,k:un(s) and rec[k]['best']>=10000),('tied or shared push',lambda s,k:not un(s))):
        P=[];solo=[];F=[];L=[]
        for (s,w),l in c.items():
            l.sort()
            if not fn(s,l[0][1]):continue
            if len(l)==1:solo.append(l[0][1]);continue
            if l[0][0]==l[1][0]:continue
            f=l[0][1];o=[k for t,k in l[1:]];F.append(f);L+=o;P.append((g[f][3],st.median(g[k][3] for k in o)))
        if len(P)<8:continue
        w1=sum(x>y for x,y in P);n=len(P);r=[math.log((x+1)/(y+1)) for x,y in P]
        print('WEEK',lab,'|',t2,'| studio-weeks with 2+ games',n,'| first beat later',w1,f'({100*w1/n:.0f}%, z {(w1-n/2)/math.sqrt(n/4):.1f})','typical first/later x',round(math.exp(st.median(r)),2),'| medians: only game that week',round(st.median(g[k][3] for k in solo)),f'(n {len(solo)})','first of several',round(st.median(g[k][3] for k in F)),'later',round(st.median(g[k][3] for k in L)),f'(n {len(L)})')
