import json,os,random,statistics as st,collections,math,csv
import fetch
C=fetch.C;s,top=fetch.frame();S=set(s);TOP={k:i+1 for i,k in enumerate(top)}
idx=json.load(open(os.path.join(C,'blind_index.json'),encoding='utf8'))
tags=dict(a.split(':') for a in open('tags.txt').read().split())
NAMES=dict(A='adult/flirty',V='versus/duel',N='animals',F='food/candy/fruit',C='crime/gangster',H='horror/dark fantasy',M='mythology/fantasy',D='meme/satire/dark humour',S='sports',J='job/roleplay',L='Asian luck',W='western',R='classic/retro/table',I='sci-fi',X='seasonal/holiday',O='other',U='unclear from name')
NAMES['$']='money/luxury'
dirx={fetch.key(x):x for x in json.load(open(os.path.join(C,'directory_live.json'),encoding='utf8'))['games']}
R=[]
for x in idx:
    k=x['key'];t=tags[str(x['id'])]
    def rd(r):return json.load(open(os.path.join(C,fetch.fn(k,r)),encoding='utf8'))
    a,b=rd('all'),rd('30d')
    ser={p['date'][:7]:p['players'] for p in a.get('series') or []}
    rel=(a.get('facts') or {}).get('released') or dirx.get(k,{}).get('released')
    p=(a.get('totals') or {}).get('players') or 0;p30=(b.get('totals') or {}).get('players') or 0
    conf='low' if '?' in t or t[0]=='U' else 'high' if x['desc'] else 'medium'
    R.append(dict(id=x['id'],key=k,name=x['name'],studio=k.split('/')[0],released=str(rel)[:10],cat=NAMES[t[0]],conf=conf,basis='name+description' if x['desc'] else 'name only',
        in_random=int(k in S),top200_rank=TOP.get(k,''),players_all=p,players_30d=p30,nov=ser.get('2026-11',0),peak=max(ser.values(),default=0),missing=int('_404' in a)))
with open('games-tagged.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.DictWriter(f,fieldnames=list(R[0]));w.writeheader();w.writerows(R)
rs=[r for r in R if r['in_random']];tp=[r for r in R if r['top200_rank']!='']
print('sample',len(rs),'top',len(tp),'overlap',sum(1 for r in tp if r['in_random']))
print('404',sum(r['missing'] for r in rs),'zero players',sum(not r['players_all'] for r in rs),'future',sum(r['released']>'2026-12-25' for r in rs),'no desc',sum(r['basis']=='name only' for r in rs))
print('players quantiles',[sorted(r['players_all'] for r in rs)[int(q*599)] for q in(.1,.25,.5,.75,.9,.95,.99,1)])
for th in(1000,10000,50000):print('>=',th,sum(r['players_all']>=th for r in rs),'top',sum(r['players_all']>=th for r in tp))
print('rel months rs',sorted(collections.Counter(r['released'][:7] for r in rs).items()))
print('rel months top',sorted(collections.Counter(r['released'][:7] for r in tp).items()))
# age percentile within release-month strata (random sample)
def strat(r):m=r['released'][:7];return m if m>='2026-07' else ('2026-H1' if m>='2026-01' else '2025')
G=collections.defaultdict(list)
for r in rs:
    if strat(r)=='2026-12':G['12a' if r['released']<'2026-12-11' else '12b'].append(r)
    else:G[strat(r)].append(r)
for g in G.values():
    v=sorted(r['players_all'] for r in g)
    for r in g:r['pct']=100*(sum(x<r['players_all'] for x in v)+.5*sum(x==r['players_all'] for x in v))/len(v)
def wil(k,n,z=1.96):
    if not n:return(0,0)
    p=k/n;d=1+z*z/n;c=(p+z*z/2/n)/d;h=z*math.sqrt(p*(1-p)/n+z*z/4/n/n)/d;return(100*(c-h),100*(c+h))
def fisher(a,n1,b,n2):
    K=a+b;N=n1+n2;f=lambda x:math.comb(K,x)*math.comb(N-K,n1-x)/math.comb(N,n1)
    p0=f(a);return min(1,sum(f(x) for x in range(max(0,K-n2),min(K,n1)+1) if f(x)<=p0*(1+1e-9)))
def permpct(cat,n=5000):
    rng=random.Random(1);obs=st.mean(r['pct'] for r in rs if r['cat']==cat)
    need=[(g,sum(r['cat']==cat for r in g)) for g in G.values()];tot=sum(c for _,c in need);vals=[([r['pct'] for r in g],c) for g,c in need if c]
    mu=sum(c*st.mean(v) for v,c in vals)/tot
    hit=sum(abs(sum(sum(rng.sample(v,c)) for v,c in vals)/tot-mu)>=abs(obs-mu)-1e-9 for _ in range(n))
    return obs,mu,(hit+1)/(n+1)
def boot(v,n=3000):
    rng=random.Random(2);m=sorted(st.median(rng.choices(v,k=len(v))) for _ in range(n));return m[int(.025*n)],m[int(.975*n)]
cats=sorted({r['cat'] for r in R},key=lambda c:-sum(r['cat']==c for r in rs))
new=lambda L:[r for r in L if r['released']>='2026-09-01']
rn,tn=new(rs),new(tp);print('new',len(rn),len(tn))
def old(L):return [r for r in L if r['released']<'2026-10-01']
ro=old(rs);ro2=[r for r in ro if r['peak']>=200];print('old',len(ro),'old peak>=200',len(ro2))
out=[]
def row(*a):out.append('| '+' | '.join(str(x) for x in a)+' |')
def head(*a):out.append('');row(*a);row(*['---']*len(a))
head('Category','Random n','Share % (95% CI)','Median all-time players (95% CI)','>=1K','>=10K','>=50K','Top 200 n','Top ÷ random','p (Fisher)')
for c in cats:
    g=[r for r in rs if r['cat']==c];n=len(g);t=sum(r['cat']==c for r in tp);lo,hi=wil(n,len(rs));ml,mh=boot([r['players_all'] for r in g])
    k=lambda th:f"{sum(r['players_all']>=th for r in g)} ({100*sum(r['players_all']>=th for r in g)/n:.0f}%)"
    row(c,n,f"{100*n/len(rs):.1f} ({lo:.0f}-{hi:.0f})",f"{st.median(r['players_all'] for r in g):,.0f} ({ml:,.0f}-{mh:,.0f})",k(1000),k(10000),k(50000),t,f"{(t/len(tp))/(n/len(rs)):.2f}",f"{fisher(t,len(tp),n,len(rs)):.3f}")
row('**All**',len(rs),100,f"{st.median(r['players_all'] for r in rs):,.0f}",*[f"{sum(r['players_all']>=th for r in rs)} ({100*sum(r['players_all']>=th for r in rs)/len(rs):.1f}%)" for th in(1000,10000,50000)],len(tp),1,'')
head('Category','Age-adjusted rank, mean (50 = average)','p (permutation)','Studios in random','Studio-once rank','Top 200 games / distinct studios','Without low-confidence tags: n, rank')
for c in cats:
    g=[r for r in rs if r['cat']==c];o,mu,p=permpct(c);by=collections.defaultdict(list)
    for r in g:by[r['studio']].append(r['pct'])
    tg=[r for r in tp if r['cat']==c];sure=[r['pct'] for r in g if r['conf']!='low']
    row(c,f"{o:.0f}",f"{p:.3f}",len(by),f"{st.mean(st.mean(v) for v in by.values()):.0f}",f"{len(tg)} / {len({r['studio'] for r in tg})}",f"{len(sure)}, {st.mean(sure):.0f}" if sure else '-')
head('Category (released since 1 Sep)','Random n','Share %','Median players','>=1K','Top 200 n','Top ÷ random','p (Fisher)')
for c in cats:
    g=[r for r in rn if r['cat']==c];t=sum(r['cat']==c for r in tn);n=len(g)
    if n:row(c,n,f"{100*n/len(rn):.1f}",f"{st.median(r['players_all'] for r in g):,.0f}",f"{sum(r['players_all']>=1000 for r in g)} ({100*sum(r['players_all']>=1000 for r in g)/n:.0f}%)",t,f"{(t/len(tn))/(n/len(rn)):.2f}",f"{fisher(t,len(tn),n,len(rn)):.3f}")
def stay(r):return r['nov']/r['peak'] if r['peak'] else 0
head('Category (released before 1 Oct)','Random n','>=100 players in last 30 days','n with peak month >=200','Median Nov ÷ peak month (95% CI)','Top-200 pool n','Median Nov ÷ peak (top 200)')
for c in cats+['**All**']:
    g=[r for r in ro if c=='**All**' or r['cat']==c];h=[stay(r) for r in g if r['peak']>=200];n=len(g);a=sum(r['players_30d']>=100 for r in g);th=[stay(r) for r in old(tp) if c=='**All**' or r['cat']==c]
    if not n:continue
    lo,hi=boot(h) if len(h)>=3 else (None,None)
    row(c,n,f"{a} ({100*a/n:.0f}%, CI {wil(a,n)[0]:.0f}-{wil(a,n)[1]:.0f})",len(h),(f"{st.median(h):.2f}"+(f" ({lo:.2f}-{hi:.2f})" if lo is not None else '')) if h else '-',len(th),f"{st.median(th):.2f}" if th else '-')
open('tables.md','w',encoding='utf8').write('\n'.join(out));print('\n'.join(out))
print('top30 names:')
for r in sorted(tp,key=lambda r:r['top200_rank'])[:30]:print(r['top200_rank'],r['name'],r['cat'],r['released'],r['players_30d'])

# studio effect and checks
big={r['studio'] for r in tp}
for lab,g in(('studio has a top-200 game',[r for r in rs if r['studio'] in big and not r['top200_rank']]),('studio has none',[r for r in rs if r['studio'] not in big])):
    print(lab,len(g),'median',st.median(r['players_all'] for r in g),'>=1K',sum(r['players_all']>=1000 for r in g),'>=10K',sum(r['players_all']>=10000 for r in g),'age rank',round(st.mean(r['pct'] for r in g),1))
cn=collections.Counter(r['studio'] for r in tp);print('top200 studios',len(cn),'top10 studios hold',sum(v for _,v in cn.most_common(10)),cn.most_common(10),'sample studios',len({r['studio'] for r in rs}))
for c in('adult/flirty','classic/retro/table','job/roleplay','versus/duel'):
    print(c,[(r['name'],r['players_all'],r['players_30d'],r['released'][:7],r['conf']) for r in sorted(R,key=lambda r:-r['players_all']) if r['cat']==c and r['in_random']])
    print('  top200',[(r['top200_rank'],r['name']) for r in tp if r['cat']==c])
a=sum(r['players_30d']>=100 for r in ro if r['cat']=='classic/retro/table');print('retro alive fisher',fisher(a,8,38-a,183))
