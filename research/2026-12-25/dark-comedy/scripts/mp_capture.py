"""10-MATHS-PROVEN step 2. Opens ONE free play-money demo from its public page and keeps, for study only, the script/JSON files the demo loads by itself,
the demo rounds the game itself receives (session ids removed), and screenshots.
python -X utf8 mp_capture.py <studio/game> [seconds] [clicks]     clicks = "x,y;x,y;w3;kEscape;r400" after the spins, one screenshot each (menu -> rules pages); r = wheel scroll"""
import sys,os,re,json,time,hashlib
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__));C=os.path.join(H,'../cache/maths/demo')
g=sys.argv[1];LIM=float(sys.argv[2]) if len(sys.argv)>2 else 110;CL=[c for c in (sys.argv[3] if len(sys.argv)>3 else '').split(';') if c];SP=int(os.environ.get('SPINS','30'))
n=g.replace('/','__');O=os.path.join(C,n);os.makedirs(O+'/js',exist_ok=True);t0=time.time();left=lambda:LIM-(time.time()-t0)
SID=re.compile(r'"(sessionID|id)"\s*:\s*"[^"]{20,}"')
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',headless=True,args=['--use-angle=d3d11','--enable-gpu','--ignore-gpu-blocklist','--mute-audio'])
    t=b.new_context(viewport={'width':1280,'height':720}).new_page();L=[];R=open(O+'/rounds.jsonl','a',encoding='utf8');log=[];cnt=[0]
    def on(r):
        u=r.url
        if 'circus.fyi' in u or r.status!=200 or 'typekit' in u or 'google' in u:return
        log.append(f'{r.request.method} {u[:220]}')
        if r.request.method=='POST' and re.search(r'/wallet/(play|authenticate)|/bet/',u):L.append(r)
        elif u.startswith('blob:') or r.request.resource_type=='script' or re.search(r'\.(m?js|json|txt|html|csv|ya?ml)(\?|$)',u):L.append(r)
    t.on('response',on)
    def flush():
        while L and left()>1:
            r=L.pop(0)
            try:x=r.text()
            except Exception:continue
            if r.request.method=='POST':R.write(SID.sub(r'"\1":"-"',json.dumps({'u':r.url.split('/')[-1],'q':json.loads(r.request.post_data or '{}'),'r':json.loads(x)}))+'\n');cnt[0]+=1;continue
            if len(x)>2.5e7 or len(x)<40 or '\x00' in x[:200] or '\ufffd' in x[:200]:continue
            nm=re.sub(r'[^\w.-]','_',r.url.split('?')[0].split('/')[-1])[-60:];open(f"{O}/js/{hashlib.md5(r.url.encode()).hexdigest()[:6]}_{nm}",'w',encoding='utf8').write(x)
        R.flush()
    try:
        t.goto('https://www.circus.fyi/casinos/demo/'+g,wait_until='domcontentloaded',timeout=60000);t.wait_for_timeout(3000)
        t.get_by_role('button',name='Play free demo').first.click(timeout=30000);t.wait_for_timeout(3000)
        try:t.get_by_role('button',name='Play demo').first.click(timeout=15000)
        except Exception:pass
        t.wait_for_timeout(15000);t.screenshot(path=O+'/s0.png');flush()
        for i in range(4):t.mouse.click(640,360);t.wait_for_timeout(1800)
        t.screenshot(path=O+'/s1.png');flush()
        for i in range(SP):
            if left()<12+4*len(CL):break
            t.keyboard.press('Space');t.wait_for_timeout(1300);flush()
            if i in(4,12):t.screenshot(path=O+f'/s{i}.png')
        for i,c in enumerate(CL):
            if c[0]=='w':t.wait_for_timeout(int(float(c[1:])*1000));continue
            if c[0]=='m':t.mouse.move(*map(int,c[1:].split(',')));continue
            if c[0]=='k':t.keyboard.press(c[1:])
            elif c[0]=='r':t.mouse.wheel(0,int(c[1:]))
            elif c[0]=='s':                                    # s<css>: click the first match in any frame
                for fr in t.frames:
                    try:
                        q=fr.locator(c[1:]).first
                        if not q.count():continue
                        bb=q.bounding_box(timeout=4000);t.mouse.click(bb['x']+bb['width']/2,bb['y']+bb['height']/2);log.append(f'clicked {c[1:]} at {bb}');break
                    except Exception as e:log.append('no '+c[1:]+' '+str(e)[:80])
            elif c[0]=='d':                                    # d: keep the words the game shows now
                for j,fr in enumerate(t.frames):
                    try:x=fr.evaluate('document.body.innerText')
                    except Exception:continue
                    if len(x)>200 and 'circus.fyi' not in fr.url:open(O+f'/text{i:02d}_{j}.txt','w',encoding='utf8').write(x)
                continue
            elif c[0]=='h':                                    # h: list the pictures and buttons in the game's page, to find the menu
                for j,fr in enumerate(t.frames):
                    if 'circus.fyi' in fr.url:continue
                    try:x=fr.evaluate("[...document.querySelectorAll('button,img,[role=button],a')].map(e=>{const r=e.getBoundingClientRect();return [e.tagName,(e.getAttribute('aria-label')||e.alt||e.innerText||'').slice(0,40),(e.src||e.className||'').toString().slice(-90),r.x|0,r.y|0,r.width|0,r.height|0].join(' ; ')}).join('\\n')")
                    except Exception as e:x=str(e)
                    open(O+f'/dom{i:02d}_{j}.txt','w',encoding='utf8').write(fr.url.split('?')[0]+'\n'+x)
                continue
            else:x,y=c.split(',');t.mouse.click(int(x),int(y))
            t.wait_for_timeout(1500);t.screenshot(path=O+f'/c{i:02d}.png')
        t.screenshot(path=O+'/s9.png');flush()
        print(n,'files',len(os.listdir(O+'/js')),'rounds+auth',cnt[0],round(time.time()-t0),'s',flush=True)
    except Exception as e:
        print(n,'failed',str(e)[:200].replace('\n',' '),flush=True)
        try:t.screenshot(path=O+'/err.png',timeout=5000)
        except Exception:pass
    open(O+'/urls.txt','w',encoding='utf8').write('\n'.join(log));R.close()
    try:b.close()
    except Exception:pass
