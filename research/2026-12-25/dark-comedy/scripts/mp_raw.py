"""10-MATHS-PROVEN: put the raw rules text and tables I used into studio/library/research/raw/games/<id>/{rules,maths} and add my lines (by: maths-teardown) to manifest.json.
Reads each manifest just before writing and keeps every line of others. raw/ is never in git."""
import json,os,re,html,glob,shutil,datetime as dt
H=os.path.dirname(os.path.abspath(__file__));R=os.path.join(H,'..');M=R+'/cache/maths/';REPO=os.path.abspath(os.path.join(R,'../../..'));RAW=REPO+'/studio/library/research/raw/games/'
J=json.load(open(R+'/maths-proven.json',encoding='utf8'));MODES=json.load(open(M+'modes.json',encoding='utf8'))
# where the readable rules text sits inside the script a demo loads: (script glob, start words, characters)
A={'black-coffee-studios__grease-monkey':('*index*','infoGameRulesBody:`GREASE MONKEY is a',5200),'terminal-games__motherclucker':('*index*','infoBodyGameRules:"Motherclucker is a 5-reel game featuring',3600),
 'terminal-games__immortal':('*index*','infoBodyGameRules:"Immortal has 6 reels',5200),'daedalus__dead-canyon':('*index*','THE WILD\n[./assets/wild_static.webp]',2900),
 'black-coffee-studios__the-kraken':('*index*','infoBodyGameDescription:"The Kraken is a',3600),'coreffect-interactive__angry-balls':('s_index.html','BB_SETTINGS_COLLECTIBLE_BRONZE:"Bronze Coin"',5200),
 'vandal__hard-hat-havoc':('s_index.html','ante:()=>`Each spin is',1800)}
P={'terminal-games__motherclucker':('fx={l5:{3:10',500),'terminal-games__immortal':('R1={l5:{8:20',900),'daedalus__dead-canyon':('gameRules:{version:"v1.0.0",payType:"ways"',900),'black-coffee-studios__grease-monkey':('Um={minCount:8',900),'black-coffee-studios__the-kraken':('l={l5:{3:20',1000)}
n=0;miss=[]
for o in J:
    g=o['id'];slug=o['extra']['slug'];D=RAW+g+'/';os.makedirs(D+'rules',exist_ok=True);os.makedirs(D+'maths',exist_ok=True);new=[]
    demo=f'https://www.circus.fyi/casinos/demo/{slug}';api=f'https://stake-engine.com/api/insights/games/{slug}'
    def put(rel,txt,what,url):
        open(D+rel,'w',encoding='utf8').write(txt);new.append(dict(path=f'studio/library/research/raw/games/{g}/{rel}',what=what,source_url=url,date=dt.date.today().isoformat(),size=os.path.getsize(D+rel),by='maths-teardown'))
    if g in A:
        pat,st,k=A[g];t=''
        for f in sorted(glob.glob(M+f'demo/{g}/js/{pat}'),key=os.path.getsize,reverse=True)[:1]:
            s=open(f,encoding='utf8').read();i=s.find(st)
            if i>=0:t=s[i:i+k]
            if g in P:
                j=s.find(P[g][0]);t+='\n\n--- pay table as stored in the script (hundredths of the bet unless small numbers) ---\n'+(s[j:j+P[g][1]] if j>=0 else 'not found')
        put('rules/rules-text-from-demo.txt',t,'rules text and pay table as loaded by the free demo',demo) if t else miss.append(g)
    if g=='vandal__hard-hat-havoc':
        for a,b in (('hhh_rules.json','rules, pay table and modes file inside the demo page'),('hhh_odds.json','the studio\'s own odds file inside the demo page')):put('maths/'+a,open(M+a).read(),b,demo)
    if g=='mirror-image-gaming__drop-the-boss':
        s=open(R+'/cache/anim/js/drop-the-boss/index.js',encoding='utf8').read();i=s.find('GAME RULES\\n\\nGame Overview');put('rules/rules-text-from-demo.txt',s[i:i+3300].replace('\\n','\n'),'rules text as loaded by the free demo',demo)
    put('rules/rules-structured.json',json.dumps({k:o[k] for k in ('board','modes','paytable','specials','act','bonuses')},indent=1,ensure_ascii=False),'our own words: board, modes, pay table, specials, bonuses',demo)
    p=M+f'insights/{g}.json'
    if os.path.exists(p):put('maths/insights.json',open(p,encoding='utf8').read(),'official Insights answer: facts, totals, description',api)
    p=M+f'pages/{g}.html'
    if os.path.exists(p):
        s=re.sub(r'<script.*?</script>|<style.*?</style>','',open(p,encoding='utf8').read(),flags=re.S);t=re.sub(r'(\s*\|\s*)+',' | ',html.unescape(re.sub(r'<[^>]+>',' | ',s)));i=t.find('Every way to play');put('maths/demo-page-text.txt',t[max(0,i-1500):i+6000],'public demo page: every mode, price, maximum odds, share in profit',demo)
    if slug in MODES:put('maths/exact-odds-per-mode.json',json.dumps(MODES[slug],indent=1),'odds worked out from the exact outcome tables in our maths atlas','studio/library/maths/atlas')
    mp=D+'manifest.json';d=json.load(open(mp,encoding='utf8')) if os.path.exists(mp) else []
    lines=d if isinstance(d,list) else d.setdefault('files',[]);have={x['path'] for x in new};lines[:]=[x for x in lines if not(isinstance(x,dict) and x.get('path') in have and x.get('by')=='maths-teardown')]+new
    json.dump(d,open(mp+'.tmp','w',encoding='utf8'),indent=1,ensure_ascii=False);os.replace(mp+'.tmp',mp);n+=len(new)
print('files',n,'games',len(J),'no rules text',miss)
