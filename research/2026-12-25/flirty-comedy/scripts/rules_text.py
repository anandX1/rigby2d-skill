"""Text-only copy of ideas/rules.py: opens the free play-money demo page, blocks every picture, sound, video and font, keeps readable rule sentences from the game's script files.
python -X utf8 rules_text.py [seconds] -> cache/rules/<studio>__<game>.txt . No screenshots, one game at a time."""
import sys,os,re,time
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__));O=os.path.join(H,'../cache/rules');os.makedirs(O,exist_ok=True)
W=re.compile(r'\b(win|wins|symbols?|multiplier|wild|bonus|free spins?|scatter|reels?|spins?|pays?|cluster|collect|she|he|her|his|date|kiss|love|heart)\b',re.I)
G=[l.strip() for l in open(os.path.join(H,'rules_list.txt')) if l.strip()]
t0=time.time();B=float(sys.argv[1]) if len(sys.argv)>1 else 80
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',headless=True,args=['--mute-audio','--disable-gpu','--disable-dev-shm-usage'])
    for g in G:
        f=os.path.join(O,g.replace('/','__')+'.txt')
        if os.path.exists(f):continue
        if time.time()-t0>B:print('time');break
        c=b.new_context(viewport={'width':1100,'height':640});t=c.new_page();L=[]
        t.route('**/*',lambda r:r.abort() if r.request.resource_type in('image','media','font') or re.search(r'\.(png|jpe?g|webp|avif|gif|mp3|ogg|wav|mp4|webm|woff2?)(\?|$)',r.request.url) else r.continue_())
        t.on('response',lambda r:L.append(r) if 'engine.io' in r.url and r.status==200 and re.search(r'\.(m?js|json)(\?|$)',r.url) else None)
        try:
            t.goto('https://www.circus.fyi/casinos/demo/'+g,wait_until='domcontentloaded',timeout=40000);t.wait_for_timeout(3000)
            t.get_by_role('button',name='Play free demo').first.click(timeout=35000);t.wait_for_timeout(3000);t.get_by_role('button',name='Play demo').first.click(timeout=35000)
            t.wait_for_timeout(9000);T=[]
            for r in L:
                try:x=r.text()
                except Exception:continue
                for m in re.finditer(r'"((?:[^"\\\n]|\\.){24,700})"|\'((?:[^\'\\\n]|\\.){24,700})\'|`([^`$]{24,700})`',x):
                    s=next(q for q in m.groups() if q)
                    if s.count(' ')>3 and W.search(s) and not re.search(r'[{};=]|=>|function|attribute|uniform|https?:',s) and s not in T:T.append(s)
            open(f,'w',encoding='utf8').write('\n'.join(T));print(g,len(T),'files',len(L))
        except Exception as e:print(g,'failed',str(e)[:110].replace('\n',' '));open(f+'.fail','a').write('x')
        c.close();time.sleep(2)
