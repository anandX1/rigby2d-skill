"""Second hand-tag list: games of studios that were top 50 at release, or creator-linked. All top-tenth games plus 260 random others."""
import json,random
from sample import FL,Q
P=[x for x in Q if x['srank']<=50 or x['s'] in FL];rnd=random.Random(78)
a=sorted((x for x in P if x['reach']>=90),key=lambda x:x['k']);b=sorted((x for x in P if x['reach']<90),key=lambda x:x['k']);s=rnd.sample(b,260)
o=[dict(k=x['k'],n=x['n'],w=1) for x in a]+[dict(k=x['k'],n=x['n'],w=len(b)/260) for x in s];rnd.shuffle(o)
o=[dict(id=5001+i,**z) for i,z in enumerate(o)];json.dump(o,open('../cache/sample_top.json','w',encoding='utf8'),ensure_ascii=False)
print(len(P),len(a),len(o));print(';'.join(f"{z['id']} {z['n'][:36]}" for z in o))
