import json,re,sys
D={}
for l in open('../cache/details.jsonl',encoding='utf8'):
    x=json.loads(l);D[x['k']]=x
B={}
for l in open('../cache/base.jsonl',encoding='utf8'):
    x=json.loads(l);B[x['k']]=x['n']
a,b=map(int,sys.argv[1:3])
for p in json.load(open('../cache/pick200.json',encoding='utf8'))[a:b]:
    d=D[p['k']]['prof']['description'];s=[z for z in re.split(r'(?<=[.!])\s+',d.replace('\n',' ')) if not re.search(r'RTP|maximum win|max win|high-volatility cluster slot from$',z) or len(z)>220]
    t=' '.join(s);t=re.sub(r'^.{0,40}? is an? ','',t);print(f"{p['id']} {B[p['k']][:30]}: {t[:560]}")
