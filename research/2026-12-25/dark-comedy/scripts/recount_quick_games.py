import csv,re
r=list(csv.DictReader(open('F:/stake/docs/research/dark-comedy/games-master.csv',encoding='utf-8-sig')))
f=lambda x,k:float(x[k]) if x.get(k) not in ('',None) else 0.0
Q=re.compile(r'\b(plinko|blackjack|keno|dice|limbo|craps|roulette|baccarat|poker|mines|hi-?lo|coin ?flip|bingo|war|wheel|crash)\b',re.I)
T={}
for grp,test in (('untied',lambda x:x['untied']=='1' and x['push_group']!='1'),('tied or pushed',lambda x:not(x['untied']=='1' and x['push_group']!='1'))):
    L=[x for x in r if test(x) and x['released'][:10]<='2026-09-24']
    for nm,sel in (('known quick game by name',lambda x:bool(Q.search(x['name']))),('everything else',lambda x:not Q.search(x['name']))):
        M=[x for x in L if sel(x)]; d=[f(x,'players_30d')*max(1,f(x,'days_per_player_30d'))/30 for x in M]
        print(grp.ljust(15),nm.ljust(26),len(M),'| 30+ a day %d (%.1f%%)'%(sum(v>=30 for v in d),100*sum(v>=30 for v in d)/max(1,len(M))),'| 100+ a day %d (%.1f%%)'%(sum(v>=100 for v in d),100*sum(v>=100 for v in d)/max(1,len(M))))
        if grp=='untied' and nm.startswith('known'):
            print('   top:',[(x['name'],round(v)) for v,x in sorted(zip(d,M),key=lambda t:-t[0])[:12]])
S={}
for x in r:
    if x['untied']=='1' and x['push_group']!='1' and x['released'][:10]<='2026-09-24' and not Q.search(x['name']):
        v=f(x,'players_30d')*max(1,f(x,'days_per_player_30d'))/30
        S.setdefault(x['studio_name'],[]).append((round(v),x['name']))
print('slot studios that keep players:',[(k,sum(a>=30 for a,_ in v),len(v),sorted(v,reverse=True)[:4]) for k,v in sorted(S.items(),key=lambda t:-sum(a>=30 for a,_ in t[1]))[:6]])
