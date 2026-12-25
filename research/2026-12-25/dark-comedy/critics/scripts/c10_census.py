"""Critic 1. Census claims with my own age rank over all 13,785 games."""
import pickle,csv,collections,statistics as st,bisect,datetime as dt,random,math,re
S='C:/Users/hp/AppData/Local/Temp/claude/s/153534786327/scratchpad/data/'
g,rel=pickle.load(open(S+'all.pkl','rb'));R,T,PUSH=pickle.load(open(S+'odds.pkl','rb'))
o=dt.date(2025,1,1);day={k:(dt.date.fromisoformat(rel[k])-o).days for k in g}
bd=collections.defaultdict(list)
for k in g:bd[day[k]].append(g[k][3])
rank={};cache={}
for k in g:
    d=day[k]
    if d not in cache:
        w=3;pool=[]
        while True:
            pool=[p for x in range(d-w,d+w+1) for p in bd.get(x,[])]
            if len(pool)>=60 or w>60:break
            w+=2
        cache[d]=sorted(pool)
    q=cache[d];p=g[k][3];rank[k]=100*(bisect.bisect_left(q,p)+bisect.bisect_right(q,p))/2/len(q)
pickle.dump(rank,open(S+'rank.pkl','wb'))
sr=collections.defaultdict(list)
for k in g:sr[g[k][1]].append(k)
diff={}
for s,l in sr.items():
    if len(l)<2:continue
    t=sum(rank[k] for k in l)
    for k in l:diff[k]=rank[k]-(t-rank[k])/(len(l)-1)
C=[x for x in csv.DictReader(open(S+'census.csv',encoding='utf-8-sig')) if x['key'] in g]
print('census rows',len(C),'my rank vs theirs, mean gap',round(st.mean(abs(rank[x['key']]-float(x['age_rank_pct'])) for x in C if x['age_rank_pct']),1))
yes=lambda x:x['studio_has_other_top200'].lower() in('yes','1','true')
a=[x for x in C if yes(x)];b=[x for x in C if not yes(x)];h=lambda q,t=10000:sum(g[x['key']][3]>=t for x in q)
print('studio has another top-200 game:',h(a),'/',len(a),'| no:',h(b),'/',len(b))
# same split but judged only on EARLIER games (no peeking at later hits)
e={r['k']:r for r in R};E=[x for x in C if e[x['key']]['best']>=10000];N=[x for x in C if e[x['key']]['best']<10000];print('studio had an EARLIER 10k game:',h(E),'/',len(E),'| none earlier:',h(N),'/',len(N))
allE=[r for r in R if r['best']>=10000];allN=[r for r in R if r['best']<10000];print('all games: earlier 10k game',sum(r['a']>=1e4 for r in allE),'/',len(allE),'| none',sum(r['a']>=1e4 for r in allN),'/',len(allN))
rnd=random.Random(3)
def ci(rows,B=1000):
    c=collections.defaultdict(list)
    for k in rows:c[g[k][1]].append(diff[k])
    v=list(c.values());z=[]
    for _ in range(B):
        q=[x for l in rnd.choices(v,k=len(v)) for x in l];z.append(sum(q)/len(q))
    z.sort();return round(z[int(.025*B)],1),round(z[int(.975*B)],1),round(z[int(.0005*B)],1),len(v),round(2*min(sum(x<=0 for x in z),sum(x>=0 for x in z))/B,3)
def tab(col,title):
    print('==',title);c=collections.defaultdict(list)
    for x in C:
        if x['basis']=='description' and x[col]:c[x[col]].append(x['key'])
    base=[k for l in c.values() for k in l if k in diff]
    print('  all tagged: n',len(base),'own-studio diff',round(st.mean(diff[k] for k in base),1),ci(base)[:2])
    for t,l in sorted(c.items(),key=lambda z:-len(z[1])):
        q=[k for k in l if k in diff]
        if len(q)>=8:
            lo,hi,xx,ns,p=ci(q);sm=[k for k in l if e[k]['best']<10000 and g[k][1] not in T|PUSH]
            print(f"  {t[:28]:28s} n {len(l)} med {st.median(g[k][3] for k in l):.0f} 10k+ {sum(g[k][3]>=1e4 for k in l)} rank {st.mean(rank[k] for k in l):.0f} | own-studio {st.mean(diff[k] for k in q):+.1f} ({lo} to {hi}) studios {ns} p {p} | untied, no earlier hit: n {len(sm)} 1k+ {sum(g[k][3]>=1e3 for k in sm)} 5k+ {sum(g[k][3]>=5e3 for k in sm)} 10k+ {sum(g[k][3]>=1e4 for k in sm)}")
tab('joke_type','joke type, final pass');tab('joke_type_first_pass','joke type, first pass');tab('character_on_board','character on board')
both=[x['key'] for x in C if x['basis']=='description' and x['joke_type']==x['joke_type_first_pass'] and 'death' in x['joke_type'].lower() and x['key'] in diff];gb=[x['key'] for x in C if x['basis']=='description' and x['joke_type']==x['joke_type_first_pass'] and 'gross' in x['joke_type'].lower() and x['key'] in diff]
for n,q in(('death, both passes agree',both),('gross-out, both passes agree',gb)):
    if len(q)>2:print(n,len(q),round(st.mean(diff[k] for k in q),1),ci(q))
print('== max win, studios without another top-200 game');m=collections.defaultdict(list)
for x in b:
    try:w=float(x['max_win'])
    except:continue
    m['a <=5k' if w<=5000 else 'b 10k' if w<=10000 else 'c 25k' if w<=25000 else 'd 50k' if w<=50000 else 'e >50k'].append(x['key'])
for t in sorted(m):
    q=[k for k in m[t] if k in diff];lo,hi,_,ns,p=ci(q,400);print('  ',t,'n',len(m[t]),'rank',round(st.mean(rank[k] for k in m[t])),'| against own studio',round(st.mean(diff[k] for k in q),1),(lo,hi),'| 5k+',sum(g[k][3]>=5000 for k in m[t]),'10k+',sum(g[k][3]>=1e4 for k in m[t]))
