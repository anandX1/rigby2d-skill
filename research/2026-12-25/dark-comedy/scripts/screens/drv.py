"""Capture driver (study only). Keeps ONE headless browser open and takes orders over http://127.0.0.1:5299/?q=<cmd>.
open <name> <studio/game|http url> <d|p>   fresh context; the public demo page hands out a play-money session, the game then opens full-window
shot <label> | click x y | key K | wait s | rec <label> | stop | spin <n> [label] | mash <s> | buyrun <label> <maxs> | js <code> | quit
Frames: studio/library/research/raw/games/<studio>__<game>/screens/<d|p>/frames/<label>/<ms since start>.jpg ; log: .../log.jsonl (network + marks, epoch seconds)."""
import asyncio, base64, json, os, sys, time, urllib.parse, re, traceback
from aiohttp import web
from playwright.async_api import async_playwright
ROOT=r'C:\Users\hp\AppData\Local\Temp\claude\s\153534786327\scratchpad\work'   # working folder; finish.py files it in studio/library/research/raw/games
S=dict(urls={},rec=None,plays=[],ends=[])
import queue,threading
Q=queue.Queue()
def writer():
    while True:
        p,x=Q.get()
        try:
            if p is None: open(x[0],'a',encoding='utf8').write(x[1])
            else: open(p,'wb').write(base64.b64decode(x))
        except Exception as ex: print('write',ex,flush=True)
        Q.task_done()
threading.Thread(target=writer,daemon=True).start()
async def drain():
    while Q.unfinished_tasks: await asyncio.sleep(.05)
LQ=[]
ARGS=['--use-angle=d3d11','--enable-gpu','--ignore-gpu-blocklist','--mute-audio','--disable-features=CalculateNativeWinOcclusion','--autoplay-policy=no-user-gesture-required']
def prio():
    import psutil
    me=psutil.Process()
    for q in [me]+me.children(recursive=True):
        try: q.nice(psutil.ABOVE_NORMAL_PRIORITY_CLASS)      # our own processes only: steady frames on a busy laptop
        except psutil.Error: pass
def log(k,**v):
    v={'t':round(time.time(),3),'k':k,**v}
    if S.get('dir'): Q.put((None,(os.path.join(S['dir'],'log.jsonl'),json.dumps(v)+'\n')))
async def getsession(game,phone):
    """open the public demo page and press its own play button; hold back the game's files (they load once, later, full-window)"""
    c=await S['b'].new_context(viewport={'width':1280,'height':720}); t=await c.new_page(); got={}
    async def hold(r):
        if r.request.is_navigation_request() and 'sessionID=' in r.request.url: got['u']=r.request.url
        await r.abort()
    await c.route(re.compile(r'https://[^/]*(live\.engine\.io|cdn\.stake-engine\.com)/'),hold)
    await t.goto('https://www.circus.fyi/casinos/demo/'+game,wait_until='domcontentloaded',timeout=60000); await t.wait_for_timeout(3500)
    await t.get_by_role('button',name='Play free demo').first.click(); await t.wait_for_timeout(3000)
    await t.get_by_role('button',name='Play demo').first.click()
    for i in range(40):
        if 'u' in got: break
        await t.wait_for_timeout(500)
    if 'u' not in got:
        fr=[e for e in [await x.get_attribute('src') for x in await t.query_selector_all('iframe')] if e]; await t.screenshot(path=os.path.join(ROOT,'_fail.png')); await c.close(); raise Exception('no session; iframes '+str(fr))
    await c.close(); return got['u']
async def openg(name,game,shape):
    if S.get('ctx'): await S['ctx'].close()
    ph=shape=='p'; S['dir']=os.path.join(ROOT,name,'screens',shape); os.makedirs(os.path.join(S['dir'],'frames'),exist_ok=True); S['rec']=None; S['plays']=[]; S['ends']=[]
    if game.startswith('http'): u=game
    else:
        u=S['urls'].get(game)
        if not u: u=S['urls'][game]=await getsession(game,ph)
        if ph: u=u.replace('device=desktop','device=mobile')
    S['ph']=ph; S['wh']=(390,844) if ph else (1280,720)
    c=S['ctx']=await S['b'].new_context(viewport={'width':S['wh'][0],'height':S['wh'][1]},is_mobile=ph,has_touch=ph,device_scale_factor=2 if ph else 1)
    await c.add_init_script('window.__raf=0;(function f(){window.__raf++;requestAnimationFrame(f)})()'); t=S['t']=await c.new_page(); cdp=S['cdp']=await c.new_cdp_session(t); S['bytes']=0; S['nreq']=0
    t.on('dialog',lambda d:asyncio.ensure_future(d.dismiss()))
    def rq(r):
        S['nreq']+=1; S['lastreq']=time.time()
        if r.method=='POST' and '/wallet/' in r.url and 'balance' not in r.url: log('req',u=r.url.split('/wallet/')[1],b=re.sub(r'"sessionID":"[^"]*",?','',r.post_data or '')[:200])
    async def rs(r):
        if r.request.method=='POST' and '/wallet/' in r.url and 'balance' not in r.url:
            try: j=await r.json()
            except Exception: return
            w=r.url.split('/wallet/')[1]; rd=j.get('round') or {}
            if 'play' in w:
                st=rd.get('state') or []; e={'pm':rd.get('payoutMultiplier'),'mode':rd.get('mode'),'n':len(st) if isinstance(st,list) else 0,'ev':[x.get('type') for x in st if isinstance(x,dict)][:80] if isinstance(st,list) else str(st)[:200],'err':j.get('error')}
                S['plays'].append((time.time(),e)); log('play',**e)
            else:
                log('res',u=w)
                if 'end-round' in w: S['ends'].append(time.time())
                if 'authenticate' in w: json.dump(j,open(os.path.join(S['dir'],'auth.json'),'w'))
    t.on('request',rq); t.on('response',lambda r:asyncio.ensure_future(rs(r)))
    async def fin(r):
        try: S['bytes']+=int((await (await r.response()).all_headers()).get('content-length',0))
        except Exception: pass
        S['lastfin']=time.time()
    t.on('requestfinished',lambda r:asyncio.ensure_future(fin(r)))
    def frame(e):
        asyncio.ensure_future(cdp.send('Page.screencastFrameAck',{'sessionId':e['sessionId']}))
        if S['rec']:
            d,t0,ts=S['rec']; ts0=e['metadata']['timestamp']; ts.append(ts0); Q.put((os.path.join(d,'%07d.jpg'%max(0,int((ts0-t0)*1000))),e['data']))
    cdp.on('Page.screencastFrame',frame)
    await rec('load'); log('goto'); S['tgo']=time.time()
    asyncio.ensure_future(t.goto(u,wait_until='commit',timeout=60000)); await asyncio.sleep(1); prio(); await asyncio.sleep(2); prio(); return 'opening '+name+' '+shape
async def rec(label):
    if S['rec']: await stop()
    d=os.path.join(S['dir'],'frames',label); i=2
    while os.path.exists(d): d=os.path.join(S['dir'],'frames',f'{label}_{i}'); i+=1
    os.makedirs(d); t0=time.time(); S['rec']=(d,t0,[]); open(os.path.join(d,'t0.txt'),'w').write(str(t0)); log('rec',label=os.path.basename(d))
    w,h=S['wh']; await S['cdp'].send('Page.startScreencast',{'format':'jpeg','quality':78,'maxWidth':w,'maxHeight':h,'everyNthFrame':2 if not S.get('slow') else 8}); S['raf0']=(await raf(),time.time()); return os.path.basename(d)
async def raf():
    try: return await asyncio.wait_for(S['t'].evaluate('window.__raf||0'),3)
    except Exception: return 0
async def stop():
    if not S['rec']: return 'no rec'
    r=S['rec']; f=(await raf()-S['raf0'][0])/max(.1,time.time()-S['raf0'][1]); await S['cdp'].send('Page.stopScreencast'); await asyncio.sleep(.1); S['rec']=None; await drain(); log('stop',label=os.path.basename(r[0]),fps=round(f,1),n=len(r[2]))
    return f'{os.path.basename(r[0])}: {len(r[2])} frames, game fps {f:.0f}'
async def press():
    if S.get('spinxy'):
        x,y=S['spinxy']; await (S['t'].touchscreen.tap(x,y) if S['ph'] else S['t'].mouse.click(x,y))
    else: await S['t'].keyboard.press('Space')
def msg(e): return f"pm={e['pm']} mode={e['mode']} n={e['n']} {'ERR '+str(e['err']) if e['err'] else ''} {','.join(map(str,e['ev']))[:260]}"
async def spin(n,label='spin',settle=4.0):
    out=[]
    for i in range(n):
        np_,ne=len(S['plays']),len(S['ends']); await rec('tmp'); log('press'); await press(); t0=time.time()
        while len(S['plays'])==np_ and time.time()-t0<5: await asyncio.sleep(.05)
        if len(S['plays'])==np_: out.append('NO PLAY'); await stop(); break
        e=S['plays'][-1][1]; pm=(e['pm'] or 0); pm=pm/100 if pm>=1 and isinstance(pm,int) and pm%1==0 and False else pm
        while time.time()-t0<settle: await asyncio.sleep(.1)
        if pm>0:
            while len(S['ends'])==ne and time.time()-t0<55: await asyncio.sleep(.1)
            await asyncio.sleep(2.5 if pm<1 else 5 if pm<5 else 10 if pm<20 else 18)
        d=S['rec'][0]; r=await stop(); k=f"{label}_{len(S['plays']):02d}_{'lose' if pm==0 else 'x'+str(pm).replace('.','p')}"; nd=os.path.join(os.path.dirname(d),k)
        while os.path.exists(nd): nd+='b'
        os.rename(d,nd); log('named',label=os.path.basename(nd)); out.append(f"{os.path.basename(nd)} {r.split(':')[1]} | dur {time.time()-t0:.1f}s end@{(S['ends'][-1]-t0) if len(S['ends'])>ne else -1:.2f} {msg(e)}")
    return '\n'.join(out)
async def brun(label,maxs,x,y,every):
    np_,ne=len(S['plays']),len(S['ends']); t0=time.time(); S['brun']='running'; lc=time.time()
    while time.time()-t0<maxs:
        await asyncio.sleep(.3)
        if len(S['ends'])>ne: break
        if time.time()-lc>every: lc=time.time(); log('tap'); await (S['t'].touchscreen.tap(x,y) if S['ph'] else S['t'].mouse.click(x,y))
    await asyncio.sleep(5); r=await stop(); S['brun']=f'done after {time.time()-t0:.0f}s ended={len(S["ends"])>ne} {r}'
def sheet(name,shape):
    from PIL import Image,ImageDraw
    import glob
    d=os.path.join(ROOT,name,'screens',shape); W,H=((400,225) if shape=='d' else (170,368)); n=3 if shape=='d' else 5; tiles=[]
    for q in ('title','rest','after'):
        p=os.path.join(d,q+'.png')
        if os.path.exists(p): tiles.append((q,Image.open(p)))
    cl=sorted(x for x in os.listdir(os.path.join(d,'frames')) if x.startswith('spin_')); L=[x for x in cl if x.endswith('lose')][:1]; Wn=[x for x in cl if '_x' in x]; Wn.sort(key=lambda x:float(x.split('_x')[1].rstrip('b').replace('p','.'))); Wn=(Wn[-1:]+Wn[:-1][-1:]) if shape=='d' else Wn[-1:]
    for c in L+Wn:
        fs=sorted(glob.glob(os.path.join(d,'frames',c,'*.jpg'))); k=9 if shape=='d' else 5
        for i in range(k): f=fs[(len(fs)-1)*i//(k-1)]; tiles.append((c+' '+os.path.basename(f)[:-6].lstrip('0'),Image.open(f)))
    S=Image.new('RGB',(W*n*(1 if shape=='d' else 1),H*((len(tiles)+n-1)//n))); D=ImageDraw.Draw(S)
    for i,(t,im) in enumerate(tiles): x,y=i%n*W,i//n*H; S.paste(im.convert('RGB').resize((W,H)),(x,y)); D.rectangle([x,y,x+7*len(t),y+12],fill=(0,0,0)); D.text((x+2,y),t,fill=(255,255,0))
    p=os.path.join(ROOT,name+'_'+shape+'.jpg'); S.save(p,quality=80); return p
async def auto(name,game,shapes='dp'):
    O=S.setdefault('auto',[]); say=lambda x:O.append(time.strftime('%H:%M:%S ')+name+' '+x)
    for sh in shapes:
        try:
            await openg(name,game,sh); t=S['t']; t1=time.time(); await asyncio.sleep(9)
            while time.time()-t1<75 and time.time()-S.get('lastfin',0)<4: await asyncio.sleep(.3)
            await asyncio.sleep(2); await t.screenshot(path=os.path.join(S['dir'],'title.png'),scale='css'); say(sh+' title, last request %.1f s, %.1f MB, %d req, '%(S.get('lastfin',0)-S['tgo'],S['bytes']/1e6,S['nreq'])+await stop())
            await rec('intro'); x,y=(195,560) if sh=='p' else (640,400)
            for i in range(3): log('click'); await (t.touchscreen.tap(x,y) if sh=='p' else t.mouse.click(x,y)); await asyncio.sleep(2.5)
            await stop(); await asyncio.sleep(1); await t.screenshot(path=os.path.join(S['dir'],'rest.png'),scale='css'); await rec('rest'); await asyncio.sleep(10); say(sh+' '+await stop())
            wins=loses=big=fail=0
            for i in range(26 if sh=='d' else 6):
                r=await spin(1); say(sh+' '+r[:230])
                if 'NO PLAY' in r:
                    fail+=1
                    if fail>2: break
                    await (t.touchscreen.tap(x,y) if sh=='p' else t.mouse.click(x,y)); await asyncio.sleep(1.5); continue
                pm=S['plays'][-1][1]['pm'] or 0; wins+=pm>1; loses+=pm==0; big+=pm>=8
                if sh=='d' and loses>=5 and wins>=3 and i>=12: break
            await t.screenshot(path=os.path.join(S['dir'],'after.png'),scale='css'); say(sh+' sheet '+await asyncio.to_thread(sheet,name,sh))
        except Exception as e: say(sh+' ERR '+repr(e)[:300]); traceback.print_exc()
async def runq():
    while S['q']: a=S['q'].pop(0); await auto(*a)
    S.setdefault('auto',[]).append('QUEUE EMPTY')
async def run(q):
    a=q.split(' '); c=a[0]; t=S.get('t')
    if c=='open': return await openg(*a[1:4])
    if c=='slow': S['slow']=a[1]=='1'; return 'ok'
    if c=='shot':
        p=os.path.join(S['dir'],a[1]+'.png'); await t.screenshot(path=p,scale='css'); log('shot',label=a[1]); return p
    if c=='click':
        x,y=float(a[1]),float(a[2]); log('click',x=x,y=y); await (t.touchscreen.tap(x,y) if S['ph'] else t.mouse.click(x,y)); return 'ok'
    if c=='move': await t.mouse.move(float(a[1]),float(a[2])); return 'ok'
    if c=='wheel': await t.mouse.wheel(0,float(a[1])); return 'ok'
    if c=='drag':
        x,y,x2,y2=map(float,a[1:5]); await t.mouse.move(x,y); await t.mouse.down()
        for i in range(1,13): await t.mouse.move(x+(x2-x)*i/12,y+(y2-y)*i/12); await asyncio.sleep(.02)
        await t.mouse.up(); return 'ok'
    if c=='spinxy': S['spinxy']=(float(a[1]),float(a[2])) if len(a)>2 else None; return 'ok'
    if c=='key': log('key',key=a[1]); await t.keyboard.press(a[1]); return 'ok'
    if c=='wait': await asyncio.sleep(float(a[1])); return 'ok'
    if c=='rec': return await rec(a[1])
    if c=='stop': return await stop()
    if c=='spin': return await spin(int(a[1]),a[2] if len(a)>2 else 'spin',float(a[3]) if len(a)>3 else 4.0)
    if c=='mash':
        n=len(S['plays']); t0=time.time(); log('mash')
        while time.time()-t0<float(a[1]): await press(); await asyncio.sleep(.12)
        ps=S['plays'][n:]; return ' '.join(f"{b[0]-a_[0]:.2f}({a_[1]['pm']})" for a_,b in zip(ps,ps[1:]))
    if c=='brun':   # brun <max s> <x y of a harmless tap> <every s>: keep the current recording going to the end of the bonus
        asyncio.ensure_future(brun('',float(a[1]),float(a[2]),float(a[3]),float(a[4]) if len(a)>4 else 6)); return 'started'
    if c=='ready':   # wait until loading has gone quiet (no request finished for 3 s), at most 80 s
        t1=time.time()
        while time.time()-t1<80:
            if time.time()-S['tgo']>6 and time.time()-S.get('lastfin',0)>3 and S.get('lastfin',0)>S['tgo']: break
            await asyncio.sleep(.3)
        return f"quiet {S.get('lastfin',0)-S['tgo']:.1f}s after open"
    if c=='py':     # py <file>: run a local patch file inside the driver (our own code only)
        exec(compile(open(a[1],encoding='utf8').read(),a[1],'exec'),globals()); return 'patched'
    if c=='clearq': S['q']=[]; return 'cleared'
    if c=='auto':    # auto <name> <game> [dp]: queue the standard capture of a game
        S.setdefault('q',[]).append(a[1:])
        if not S.get('qt') or S['qt'].done(): S['qt']=asyncio.ensure_future(runq())
        return 'queued %d'%len(S['q'])
    if c=='astat': k=int(a[1]) if len(a)>1 else 12; return '\n'.join(S.get('auto',[])[-k:])+'\nleft '+str(len(S.get('q',[])))
    if c=='bstat': return S.get('brun','none')
    if c=='last': return '\n'.join(f"{x[0]:.2f} {msg(x[1])}" for x in S['plays'][-int(a[1]) if len(a)>1 else -1:])+f"\nplays {len(S['plays'])} ends {len(S['ends'])} since end {time.time()-S['ends'][-1] if S['ends'] else -1:.1f}"
    if c=='net': return f"MB {S['bytes']/1e6:.1f} req {S['nreq']} last request finished {S.get('lastfin',0)-S['tgo']:.1f}s after open"
    if c=='js': return json.dumps(await t.evaluate(q[3:]))[:6000]
    if c=='text':
        o=[]
        for f in t.frames: o.append(await f.evaluate('document.body.innerText'))
        return '\n--\n'.join(o)[:15000]
    if c=='close': await S['ctx'].close(); S['ctx']=None; return 'closed'
    return '?'
async def h(r):
    o=[]
    for q in r.query['q'].split(';'):
        try: o.append(str(await run(q.strip())))
        except Exception as e: o.append('ERR '+repr(e)[:500]); break
    return web.Response(text='\n'.join(o))
async def quit_(r):
    asyncio.get_event_loop().call_later(.3,S['stop'].set); return web.Response(text='bye')
async def main():
    os.makedirs(ROOT,exist_ok=True); S['stop']=asyncio.Event()
    async with async_playwright() as p:
        S['b']=await p.chromium.launch(channel='chrome',headless=True,args=ARGS)
        app=web.Application(); app.router.add_get('/',h); app.router.add_get('/quit',quit_); r=web.AppRunner(app); await r.setup(); await web.TCPSite(r,'127.0.0.1',5299).start(); prio(); print('ready',flush=True)
        await S['stop'].wait(); await S['b'].close()
asyncio.run(main())
