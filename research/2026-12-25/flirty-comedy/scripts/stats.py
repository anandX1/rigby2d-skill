"""Percentile of every Engine game among all games released in the same month (all-time players), plus studio size. Full directory, no sample."""
import json,os,collections,statistics as st
H=os.path.dirname(os.path.abspath(__file__));W=os.path.join(H,'../cache/')
M=json.load(open(W+'master.json',encoding='utf8'))
G=collections.defaultdict(list)
def grp(d):
    if not d:return None
    if d<'2026-01':return '2025'
    if d>='2026-12':return '2026-12a' if d<'2026-12-11' else ('2026-12b' if d<'2026-12-18' else '2026-12c')
    return d[:7]
for k,m in M.items():
    m['g']=grp(m['released']);m['p']=m.get('p_all') or 0
    if m['g']:G[m['g']].append(m['p'])
for g in G:G[g].sort()
import bisect
for m in M.values():
    if m['g']:
        L=G[m['g']];m['pct']=round(100*(bisect.bisect_left(L,m['p'])+bisect.bisect_right(L,m['p']))/2/len(L),1);m['med']=st.median(L);m['n_g']=len(L)
# studio strength: median percentile of the studio's OTHER games, and best other game
S=collections.defaultdict(list)
for k,m in M.items():S[k.split('/')[0]].append(k)
for k,m in M.items():
    o=[M[x] for x in S[k.split('/')[0]] if x!=k and M[x].get('pct') is not None]
    m['s_n']=len(o);m['s_med']=round(st.median(x['pct'] for x in o),1) if o else None;m['s_best']=max((x['p'] for x in o),default=0)
json.dump(M,open(W+'master2.json','w',encoding='utf8'),ensure_ascii=False)
for g in sorted(G):print(g,len(G[g]),'median',st.median(G[g]),'10K+',sum(x>=10000 for x in G[g]))
