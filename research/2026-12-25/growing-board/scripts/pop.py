"""All Engine games: 30-day players, daily trend, bets (saved ranking pages) + release date + every official description cached so far. No network."""
import json,glob,os
M='F:/stake/docs/research/dark-comedy/cache/';O='F:/stake/docs/research/growing-board/cache/pop.json'
def build():
    C=json.load(open(M+'mech/corpus.json',encoding='utf8'));D=json.load(open(M+'mech/desc_more.json',encoding='utf8'));P={}
    for f in sorted(glob.glob(M+'census/rank_30d_p*.json')):
        for e in json.load(open(f,encoding='utf8'))['games']:
            if not e.get('team'):continue
            k=e['team']['slug']+'/'+e['game']['slug'];c=C.get(k,{});x=D.get(k,{})
            P[k]=dict(name=e['game']['name'],studio=e['team']['slug'],p=e['players'],bets=e['bets'],usd=e['turnoverUsd'],trend=e['trend'],rel=(c.get('released') or x.get('rel') or '')[:10],pall=c.get('pall'),desc=(c.get('desc') or x.get('d') or ''))
    for f in glob.glob(M+'census/d_*.json'):
        k=os.path.basename(f)[2:-5].replace('__','/',1)
        if k in P and len(P[k]['desc'])<40:
            try:d=json.load(open(f,encoding='utf8'))
            except Exception:continue
            q=d.get('profile') or {};P[k]['desc']=((q.get('tagline') or '')+' || '+(q.get('description') or '')).strip(' |');P[k]['rel']=P[k]['rel'] or ((d.get('facts') or {}).get('released') or '')[:10]
    json.dump(P,open(O,'w',encoding='utf8'),ensure_ascii=False);return P
def load():return json.load(open(O,encoding='utf8')) if os.path.exists(O) else build()
if __name__=='__main__':
    P=build();print(len(P),'with text',sum(len(v['desc'])>40 for v in P.values()),'long',sum(len(v['desc'])>250 for v in P.values()),'with date',sum(bool(v['rel']) for v in P.values()))
