from analyse import *
q=[(e,adj(e)) for e in P[:1200] if e['players']>=3000 and age(e)>=21 and e['k'] in D]
q=[(e,a) for e,a in q if a]
q.sort(key=lambda x:-x[1][0]);print(len(q))
MD=json.load(open('F:/stake/studio/library/maths/atlas/data/modes.json',encoding='utf8'))
for e,a in q[:16]:
    s=stay(e['k']);k=e['k'];md=MD.get(k) or {}
    print(k,'|',e['players'],'| age',age(e),'| d/pl',round(s[0],2),'adj',round(a[0],2),'| b/pl',round(s[1]),'adj',round(a[1],1),'|',M.get(k,('?',))[0],'|',look.get(k,{}).get('look'),'|',[(m['mode'][-18:],m['cost']) for m in md.get('modes',[])],'|',(D[k].get('desc') or '')[:150].replace('\n',' '))
