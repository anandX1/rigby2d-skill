import json,urllib.request,time,datetime as D,csv
r=list(csv.DictReader(open('F:/stake/docs/research/engine-trends/scored-games.csv',encoding='utf-8-sig')))
want=[]
for x in r:
    nm=x['name'].lower()
    if any(w in nm for w in ('outlaw coast','hard hat havoc','mummy mayhem','golem mine')): want.append((x['key'],x['name'],x['released'][:16]))
def series(o):
    if isinstance(o,dict):
        if isinstance(o.get('series'),list) and o['series'] and 'players' in o['series'][0]: return o['series']
        for v in o.values():
            q=series(v)
            if q: return q
for k,n,rel in want[:6]:
    try:
        s=series(json.load(urllib.request.urlopen(urllib.request.Request('https://stake-engine.com/api/insights/games/'+k+'?range=30d',headers={'User-Agent':'research-client'}),timeout=12)))
        p=[(x['date'][:10],int(x['players']),int(x['bets']),float(x['turnoverUsd'])) for x in s]
        i=max(range(1,len(p)),key=lambda i:p[i][1]/(p[i-1][1]+5)); a=p[i]
        print(n,'| released',rel,'| jump',a[0],D.date.fromisoformat(a[0]).strftime('%A'),p[i-1][1],'->',a[1],'| bets per player',round(a[2]/a[1]),'| average bet $%.2f'%(a[3]/a[2]),'| before $%.2f'%(sum(t[3] for t in p[:i])/max(1,sum(t[2] for t in p[:i]))),'| next days',[t[1] for t in p[i:i+10]])
    except Exception as e: print(n,'ERR',str(e)[:80])
    time.sleep(0.4)
