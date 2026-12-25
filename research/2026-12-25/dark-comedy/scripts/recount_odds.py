import csv,sys,datetime as D
r=list(csv.DictReader(open('F:/stake/docs/research/engine-trends/scored-games.csv',encoding='utf-8-sig')))
def n(v):
    try: return float(v)
    except: return 0.0
for x in r: x['p']=n(x['players_all_time']); x['d']=x['released'][:10]
print('games',len(r),'tie values',{k:sorted({x[k] for x in r})[:4] for k in ('tie_creator','tie_stake_house','unexplained_shared_push')})
yes=lambda v:str(v).strip().lower() in ('1','true','yes','y')
S={}
for x in r: S.setdefault(x['studio'],[]).append(x)
for v in S.values(): v.sort(key=lambda x:x['released'])
tied={s for s,v in S.items() if any(yes(x[k]) for x in v for k in ('tie_creator','tie_stake_house','unexplained_shared_push'))}
def share(L,t): return '%.1f%%'%(100*sum(x['p']>=t for x in L)/max(1,len(L)))
A=[];B=[];C=[]
for s,v in S.items():
    if s in tied: continue
    for i,x in enumerate(v):
        if not '2026-10-01'<=x['d']<='2026-11-23': continue
        e=[y for y in v if y['released']<x['released']]
        if any(y['p']>=10000 for y in e): C.append(x); continue
        A.append(x)
        if e and all(y['p']<1000 for y in e): B.append(x)
for t,L in (('untied, no earlier 10,000 game',A),('of these: has earlier games, none over 1,000 ever',B),('untied with an earlier 10,000 game',C)):
    print(t,len(L),'games |',' '.join('%d+: %s'%(k,share(L,k)) for k in (1000,5000,10000)),'| middle',sorted(x['p'] for x in L)[len(L)//2])
four=[]
for s,v in S.items():
    if s in tied: continue
    for i,x in enumerate(v):
        if '2026-10-01'<=x['d']<='2026-11-05' and i+3<len(v) and v[i+3]['d']<='2026-11-23' and not any(y['p']>=10000 for y in v[:i]):
            four.append(v[i:i+4]); break
print('four in a row',len(four),'studios |',' '.join('%d+: %.1f%%'%(k,100*sum(any(x['p']>=k for x in q) for q in four)/max(1,len(four))) for k in (1000,5000,10000)))
u=[x for x in r if x['studio'].lower().startswith('beanie') or 'dung' in x['name'].lower()]
print('ours',[(x['name'],x['studio'],x['d'],int(x['p'])) for x in u][:4])
