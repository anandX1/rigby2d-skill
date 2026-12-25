"""Step 4b. Append the newly fetched answers (cache/games) to details.jsonl."""
import json,os
have={json.loads(l)['k'] for l in open('../cache/details.jsonl',encoding='utf8')};n=0
with open('../cache/details.jsonl','a',encoding='utf8') as g:
    for f in os.listdir('../cache/games'):
        k=f[:-5].replace('__','/',1)
        if k in have:continue
        o=json.load(open('../cache/games/'+f,encoding='utf8'))
        if o.get('_404'):continue
        pr=o.get('profile') or {};g.write(json.dumps(dict(k=k,facts=o.get('facts'),prof={a:b for a,b in pr.items() if b and a in('tagline','description')}),ensure_ascii=False,separators=(',',':'))+'\n');n+=1
print('added',n)
