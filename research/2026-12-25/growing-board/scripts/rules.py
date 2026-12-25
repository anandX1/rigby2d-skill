"""How a game explains its own rules. Opens the free play-money demo once, keeps the readable rule sentences and 12 small pictures.
python rules.py <studio/game> ...  -> data/rules/<game>.txt and .jpg   (study only)"""
import sys,os,re,io
from playwright.sync_api import sync_playwright
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__));O=os.path.join(H,'..','cache','rules');os.makedirs(O,exist_ok=True)
W=re.compile(r'\b(win|wins|symbols?|multiplier|wild|bonus|free spins?|scatter|reels?|spins?|pays?|cluster|collect)\b',re.I)
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',headless=True,args=['--use-angle=d3d11','--enable-gpu','--ignore-gpu-blocklist','--mute-audio'])
    for g in sys.argv[1:]:
        n=g.split('/')[1]
        if os.path.exists(os.path.join(O,n+'.txt')):continue
        import time;time.sleep(6);t=b.new_context(viewport={'width':1100,'height':640}).new_page();L=[]
        t.on('response',lambda r:L.append(r) if 'engine.io' in r.url and r.status==200 and re.search(r'\.(m?js|json)(\?|$)',r.url) else None)
        try:
            t.goto('https://www.circus.fyi/casinos/demo/'+g,wait_until='domcontentloaded',timeout=60000);t.wait_for_timeout(4000)
            t.get_by_role('button',name='Play free demo').first.click();t.wait_for_timeout(5000);t.get_by_role('button',name='Play demo').first.click()
            S=[]
            for i in range(4):
                t.wait_for_timeout(5000);S.append(t.screenshot())
                t.mouse.click(550,330)
            for i in range(4):
                t.keyboard.press('Space');t.wait_for_timeout(2200);S.append(t.screenshot())
            T=[]
            for r in L:
                try:x=r.text()
                except Exception:continue
                for m in re.finditer(r'"((?:[^"\\\n]|\\.){28,600})"|\'((?:[^\'\\\n]|\\.){28,600})\'|`([^`$]{28,600})`',x):
                    s=next(q for q in m.groups() if q)
                    if s.count(' ')>4 and W.search(s) and not re.search(r'[{};=]|=>|function|attribute|uniform|https?:',s) and s not in T:T.append(s)
            open(os.path.join(O,n+'.txt'),'w',encoding='utf8').write('\n'.join(T))
            C=Image.new('RGB',(4*440,3*256))
            for i,s in enumerate(S):C.paste(Image.open(io.BytesIO(s)).convert('RGB').resize((440,256)),(i%4*440,i//4*256))
            C.save(os.path.join(O,n+'.jpg'),quality=80);print(n,len(T),'sentences',flush=True)
        except Exception as e:print(n,'failed',str(e)[:150],flush=True)
        t.context.close()
