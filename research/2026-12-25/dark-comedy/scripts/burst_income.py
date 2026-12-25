import json,urllib.request,time,csv
m={x['key']:x for x in csv.DictReader(open('F:/stake/docs/research/dark-comedy/games-master.csv',encoding='utf-8-sig'))}
r=list(csv.DictReader(open('F:/stake/docs/research/engine-trends/scored-games.csv',encoding='utf-8-sig')))
K=[(x['key'],x['name']) for x in r if x['name'].lower() in ('outlaw coast','hard hat havoc','mummy mayhem','golem mine')]
def series(o):
    if isinstance(o,dict):
        if isinstance(o.get('series'),list) and o['series'] and 'players' in o['series'][0]: return o['series']
        for v in o.values():
            q=series(v)
            if q: return q
for k,n in K:
    s=series(json.load(urllib.request.urlopen(urllib.request.Request('https://stake-engine.com/api/insights/games/'+k+'?range=30d',headers={'User-Agent':'research-client'}),timeout=12)))
    p=[int(x['players']) for x in s]; T=[float(x['turnoverUsd']) for x in s]
    i=max(range(1,len(p)),key=lambda i:p[i]/(p[i-1]+5)); t=sum(T[i:i+8]); rtp=float(m.get(k,{}).get('rtp') or 0) or 96.5
    if rtp<=1.5: rtp*=100
    print(n,'| rtp',rtp,'| money bet in the 8 days $%d'%t,'| expected house win $%d'%(t*(100-rtp)/100),'| 10%% studio share $%d'%(t*(100-rtp)/1000),'| money bet on all other days $%d'%(sum(T)-t),'| players a day last week',round(sum(p[-7:])/7))
    time.sleep(0.4)
