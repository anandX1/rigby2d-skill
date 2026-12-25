"""10-MATHS-PROVEN: builds maths-proven.json (one object per game, library field names) and maths-proven.csv (one row per game and mode).
Sources: rules files mp_facts*.py, circus.fyi public demo pages (25 Dec 2026), official Insights, exact tables of the atlas (modes.json, sim.json, tail.json), games-master.csv."""
import csv,json,os,re,html,random,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mp_facts import G;from mp_facts_old import O,SIB
H=os.path.dirname(os.path.abspath(__file__));R=os.path.join(H,'..');M=R+'/cache/maths/'
L=lambda n:json.load(open(M+n,encoding='utf8'))
MODES,SIM,OWN=L('modes.json'),L('sim.json'),L('own.json')
f=lambda v:float(v) if v not in ('','nan','None',None) else None
GM={r['key']:r for r in csv.DictReader(open(R+'/games-master.csv',encoding='utf-8-sig'))}
def num(s):
    s=s.replace(',','').replace('×','').strip();k={'k':1e3,'M':1e6,'B':1e9}.get(s[-1:],1);return float(s.rstrip('kMB'))*k
def page(slug):
    p=M+'pages/'+slug.replace('/','__')+'.html'
    if not os.path.exists(p):return [],None,None
    s=re.sub(r'<script.*?</script>|<style.*?</style>','',open(p,encoding='utf8').read(),flags=re.S);t=re.sub(r'(\s*\|\s*)+',' | ',html.unescape(re.sub(r'<[^>]+>',' | ',s)))
    i=t.find('Every way to play');b=t[i:i+6000];out=[]
    for m in re.finditer(r'\| ([^|]{1,40}) \| ([\d.,k]+)× \| · RTP \| ([\d.]+)% \| ([\d.,kM]+)× \| 1 in ([\d.,kMB]+) \| ([\d.]+)% ',b.split('Cheapest route')[0]):
        out.append(dict(name=m[1].strip(),price=num(m[2]),rtp=float(m[3]),max=num(m[4]),max_one_in=num(m[5]),beats_price_pct=float(m[6])))
    n=re.search(r'Pays nothing \| ([\d.]+)%',b);q=re.search(r'In profit \| ([\d.]+)% \| Pays nothing',b)
    return out,(float(n[1]) if n else None),(float(q[1]) if q else None)
def streak(p0,n=100,S=5000,rng=random.Random(7)):
    r=[]
    for _ in range(S):
        a=b=0
        for _ in range(n):
            if rng.random()<p0:a+=1;b=max(a,b)
            else:a=0
        r.append(b)
    r.sort();return r[S//2],r[int(S*.9)]
TMPL=json.load(open(os.path.join(R,'../../../studio/library/research/tools/facts-template.json'),encoding='utf8'))
out=[];rows=[]
def build(slug,g,kind):
    o=json.loads(json.dumps(TMPL));m=GM.get(slug,{});pm,p0,pb=page(slug);ins={}
    ip=M+'insights/'+slug.replace('/','__')+'.json'
    if os.path.exists(ip):ins=json.load(open(ip,encoding='utf8'))
    fa=ins.get('facts') or {};gaps=list(g.get('gaps',[]))
    o['id']=slug.replace('/','__');o['name']=m.get('name');o['studio']=slug.split('/')[0];o['released']=m.get('released') or fa.get('released')
    for k in ('theme','tone','premise','board','paytable','specials','act','bonuses'):
        if g.get(k) is not None:o[k]=g[k]
    o['style']=m.get('look') or None
    o['advantages']=[x for x in [g.get('group')] if x]
    o['stats']=dict(players_30d=f(m.get('players_30d')),players_all=f(m.get('players_all')),bets=f(m.get('bets_all')),turnover=f(m.get('turnover_all')),days_per_player_adj=None,hold=dict(month2_share=f(m.get('month2_share')),month3_share=f(m.get('month3_share'))),date='2026-12-23')
    ex=MODES.get(slug);base=None
    if ex:
        k=next((k for k in ex if k.lower()=='base'),list(ex)[0]);base=ex[k]
        o['modes']=[dict(name=n,price=v['cost'],rtp=round(100*v['rtp'],2),max=v['max'],guarantees=None) for n,v in ex.items()]
    if pm and (not ex or kind!='old'):o['modes']=[dict(name=x['name'],price=x['price'],rtp=x['rtp'],max=x['max'],guarantees=next((v for q,v in g.get('guar',{}).items() if q==x['name']),None)) for x in pm]
    elif g.get('guar'):gaps.append('What the special modes guarantee: '+'; '.join(f'{a}: {b}' for a,b in g['guar'].items()))
    ma=o['maths'];ma['sd']=round(f(fa.get('standardDeviation')) or f(m.get('sd')) or 0,2) or None
    if base:
        ma.update(no_win=round(base['no_win'],5),below_price=round(base['below'],5),above_price=round(base['above'],5),median_win=round(base['median_win'],3));ma['odds']={str(x):(round(1/base[f'ge{x}'],1) if base.get(f'ge{x}') else None) for x in (2,5,10,50,100,1000)}
    elif p0 is not None:
        b=pb if pb is not None else None;ma.update(no_win=round(p0/100,5),above_price=round(b/100,5) if b is not None else None,below_price=round(1-(p0+b)/100,5) if b is not None else None)
        gaps.append('odds, median_win and bonus shares: only a closed page shows the full table, so they stay empty (page gives nothing and beats-the-bet shares)')
    for k,v in g.get('maths',{}).items():ma[k]=v
    if ma.get('bonus_one_in') is None and slug not in('paperclip/lazy-vampire','paperclip/midas-squares'):gaps.append('natural bonus odds are not published')
    if slug=='paperclip/lazy-vampire':ma['bonus_one_in']=218
    if slug=='paperclip/midas-squares':ma['bonus_one_in']=222
    if not o['paytable']:gaps.append('paytable unknown')
    sm=next((v for k,v in SIM.items() if k.split('|')[0]==slug and k.split('|')[1].lower()=='base'),None)
    dry=streak(ma['no_win']) if ma.get('no_win') else (None,None)
    o['extra']=dict(slug=slug,label_table='MEASURED from exact table (maths atlas, 13-17 Dec 2026)' if base else 'SOURCE: circus.fyi public demo page, 25 Dec 2026',page_modes=pm,exact_modes={n:{k:v[k] for k in ('cost','rtp','no_win','below','above','median_win','under_quarter','ge10','ge50','ge100','ge1000','max','max_one_in','split')} for n,v in ex.items()} if ex else None,
        session_100_spins=sm or dict(note='only the longest run without any win can be worked out',dry_med=dry[0],dry_p90=dry[1]),days_per_player_30d=f(m.get('days_per_player_30d')),bets_per_player=f(m.get('bets_per_player')),how_wins_are_made=g.get('made'),recipe=g.get('recipe'),category=g.get('category'),sibling_of=SIB.get(slug))
    o['sources']=[dict(what=x,date='2026-12-25') for x in g.get('src',[])]+[dict(what=f'https://www.circus.fyi/casinos/demo/{slug}',date='2026-12-25'),dict(what=f'https://stake-engine.com/api/insights/games/{slug}',date='2026-12-25')]
    o['gaps']=gaps+['symbols (looks and moves), wins, timing, mascot, effects, sound, screen: other studies fill these']
    out.append(o)
    src=[(n,v['cost'],v['rtp']*100,v['max'],v['max_one_in'],v['above']*100,v['no_win']*100,v['median_win'],'exact table') for n,v in ex.items()] if ex else [(x['name'],x['price'],x['rtp'],x['max'],x['max_one_in'],x['beats_price_pct'],p0 if x['price']==1 else None,None,'demo page') for x in pm]
    for n,c,rt,mx,oi,b,z,md,s in src:rows.append([slug,o['name'],g.get('group') or 'sibling',n,c,round(rt,2),mx,round(oi) if oi else None,round(b,2),None if z is None else round(z,2),md if md is None else round(md,3),s,o['stats']['players_30d'],o['released']])
for s,g in G.items():build(s,g,'clean')
for s,g in O.items():build(s,g,'old')
for s,w in SIB.items():build(s,dict(group=f'sibling of {w}',gaps=['rules only read from the official text, not stored here']),'sib')
json.dump(out,open(R+'/maths-proven.json','w',encoding='utf8'),indent=1,ensure_ascii=False)
w=csv.writer(open(R+'/maths-proven.csv','w',newline='',encoding='utf8'));w.writerow('game,name,group,mode,price_x,rtp_pct,max_x,max_one_in,beats_price_pct,pays_nothing_pct,median_paying_round_over_price,source,players_30d,released'.split(','));w.writerows(rows)
print(len(out),'games',len(rows),'rows')
for o in out:print(o['id'],len(o['modes']),'modes',len(o['paytable']),'pays',o['maths']['no_win'],o['maths']['above_price'],o['maths']['sd'],o['extra']['session_100_spins'].get('dry_med'),o['stats']['players_30d'])
