from analyse import *
E=[(e,M[e['k']][0],adj(e)) for e in P[:1200] if e['k'] in M]
print('tagged among top1200:',len(E), collections.Counter(M[e['k']][1] for e,_,_ in E))
c=collections.Counter(m for _,m,_ in E)
allst=[a[0] for _,_,a in E if a]
print('mech | n | in top120 | med players | med age days | stay days adj | p vs other known | 1/studio stay (studios) | stay bets adj')
for m,n in c.most_common():
    q=[(e,a) for e,mm,a in E if mm==m];a=[x[0] for _,x in q if x];o=[x[0] for _,mm,x in E if x and mm!=m]
    by={}
    for e,x in q:
        if x:by.setdefault(e['studio'],[]).append(x[0])
    rn=random.Random(2);os_=st.median(st.median([rn.choice(v) for v in by.values()]) for _ in range(300))
    print(m,'|',n,'|',sum(e['rank']<=120 for e,_ in q),'|',st.median(e['players'] for e,_ in q),'|',st.median(age(e) for e,_ in q),'|',round(st.median(a),2),'|',perm(a,o),'|',round(os_,2),len(by),'|',round(st.median(x[1] for _,x in q if x),2))
print('\nNAME-identified over all',len(P))
for m,rx in NAMES.items():
    q=[e for e in P if re.search(rx,e['name'],re.I)]
    for lbl,f in (('all',lambda e:True),('since1Oct',lambda e:(e['released'] or '')>='2026-10-01')):
        g=[e for e in q if f(e)];base_=[e for e in P if f(e)]
        t=sum(e['rank']<=120 for e in g);t500=sum(e['rank']<=500 for e in g)
        if g:print(m,lbl,len(g),'top120',t,f'({t/len(g):.1%} vs base {sum(e["rank"]<=120 for e in base_)/len(base_):.1%})','top500',f'{t500/len(g):.1%} vs {sum(e["rank"]<=500 for e in base_)/len(base_):.1%}','med players',st.median(e['players'] for e in g),'vs',st.median(e['players'] for e in base_))
    f=sorted([e for e in q if e['released']],key=lambda e:e['released'])[:5];print('  first:',[(e['released'],e['name'],e['players']) for e in f])
def p2(a,n1,b,n2):return fisher(a,n1,b,n2)
nt=[e for e in top if e['released']>='2026-10-01'];nr=[e for e in rnd if e['released']>='2026-10-01']
for f,v in (('face','yes'),('look','semi-real painted'),('look','glossy cartoon'),('look','flat cartoon'),('cast','one character'),('cast','no character')):
    a=sum(look[e['k']][f]==v for e in nt);b=sum(look[e['k']][f]==v for e in nr);print('since1Oct',f,v,a,len(nt),b,len(nr),round(p2(a,len(nt),b,len(nr)),3))
print('\nNOVELTY search')
NOV={'swipe':r'swipe|swap two|swap adjacent','merge':r'\bmerge','shoot/aim':r'\baim\b|you hold the gun|shoot','climb/run crash':r'every metre|cash out|dig until|crash','fall/boss drop':r'the boss|descent','gacha/capsule':r'capsule|gacha','aim/throw skill':r'\bbowl|\bthrow\b','duel/VS':r'\bduel|\bVS\b|versus','float/physics':r'float|bubble rest|in flight','collector tongue/reach':r'tongue','split':r'split symbol','zombie':r'bounty'}
RD={e['k']:e for e in P}
for n,rx in NOV.items():
    q=[RD[k] for k,v in D.items() if v and k in RD and RD[k]['released'] and re.search(rx,(v.get('desc') or ''),0 if n=='duel/VS' else re.I)]
    q.sort(key=lambda e:e['released'])
    print(n,len(q),'since Sep',sum(e['released']>='2026-09-01' for e in q),[(e['released'],e['name'][:22],e['players']) for e in q[:6]])
