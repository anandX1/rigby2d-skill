from analyse import *
nt=[e for e in top if e['released']>='2026-10-01'];nr=[e for e in rnd if e['released']>='2026-10-01']
for f,v in (('face','yes'),('look','semi-real painted'),('look','glossy cartoon'),('look','flat cartoon')):
    k=lambda e:look[e['k']][f]; print(f,v,'1/studio since Oct',round(one_per_studio(nt,k,v),2),round(one_per_studio(nr,k,v),2))
from tags import REPO
with open('../D-look-and-mechanics-tags.csv','w',newline='',encoding='utf-8-sig') as fh:
    w=csv.writer(fh);w.writerow(['game_key','name','studio','group','player_rank_30d','released','age_days','players_30d','bets_30d','days_per_player','bets_per_player','days_per_player_vs_age_median','look','big_face','cast','dominant_colour','look_confidence','main_mechanic','mechanic_source'])
    seen=set()
    for e in S+[x for x in P[:1200] if x['k'] in M and x['k'] not in {s['k'] for s in S}]:
        k=e['k'];s=stay(k);a=adj(e) if s else None;l=look.get(k,{});m=M.get(k,('unknown',''))
        w.writerow([k,e['name'],e['studio'],e.get('group','other-tagged'),e['rank'],e['released'],age(e),e['players'],e['bets'],round(s[0],2) if s else '',round(s[1]) if s else '',round(a[0],2) if a else '',l.get('look',''),l.get('face',''),l.get('cast',''),l.get('colour',''),l.get('conf',''),m[0],m[1]])
print('rows written; described sample', sum(e['k'] in M for e in top), sum(e['k'] in M for e in rnd))
