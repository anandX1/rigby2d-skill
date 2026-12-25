# hot patch for drv.py: our own games have no server, so their state is read from the test hooks they already carry (nothing in them is changed)
HOOK={
'gullet':"""(()=>{const g=window.__gullet; if(!g) return null; const l=g.W.ledger; return {n:l.length,busy:!!g.W.busy,pm:l.length?l[l.length-1].pm/100:null,bal:g.W.balance/1e6}})()""",
'chuckles':"""(()=>{const c=window.chuckles,R=window.RGS; if(!c||!R) return null; if(!R.__w){const p=R.play; R.__w={n:0,pm:null}; R.play=async(...a)=>{const r=await p(...a); R.__w.n++; R.__w.pm=r.gross/100; R.__w.ev=(r.events||[]).map(e=>e.type).slice(0,60); return r}} return {n:R.__w.n,busy:!!c.W.busy,pm:R.__w.pm,bal:c.W.balance/1e6,ev:R.__w.ev}})()""",
'missprint':"""(()=>{const g=window.greybox; if(!g) return null; const s=g.state; return {n:0,busy:!!s.busy,pm:null,bal:s.balance,bet:s.bet}})()"""}
async def lst():
    try: return await asyncio.wait_for(S['t'].evaluate(HOOK[S['local']]),4)
    except Exception as e: return None
async def lspin(n,label='spin',tail=2.0,maxs=60):
    out=[]
    for i in range(n):
        a=await lst()
        if not a: out.append('NO HOOK'); break
        await rec('tmp'); log('press'); await press(); t0=time.time(); seen=False; b=None
        while time.time()-t0<maxs:
            await asyncio.sleep(.08); b=await lst()
            if b and b['busy']: seen=True
            if seen and b and not b['busy']: break
            if not seen and time.time()-t0>4: break
        done=time.time()-t0; log('idle'); await asyncio.sleep(max(tail,4.2-done))
        r=await stop(); d=os.path.join(S['dir'],'frames'); src=sorted([x for x in os.listdir(d) if x.startswith('tmp')])[-1]
        pm=b['pm'] if b and b['pm'] is not None else (round((b['bal']-a['bal'])/(1)+1,2) if b else None)
        S['lc']=S.get('lc',0)+1; k=f"{label}_{S['lc']:02d}_{'lose' if not pm else 'x'+str(pm).replace('.','p')}"; nd=os.path.join(d,k)
        while os.path.exists(nd): nd+='b'
        os.rename(os.path.join(d,src),nd); log('named',label=os.path.basename(nd)); S['lastpm']=pm; out.append(f"{os.path.basename(nd)} {r.split(':')[1]} | free again after {done:.2f}s {'' if seen else '(never busy)'} {','.join((b or {}).get('ev') or [])[:200]}")
    return '\n'.join(out)
async def lauto(name,url,kind,shapes='dp',nmax=20):
    O=S.setdefault('auto',[]); say=lambda x:O.append(time.strftime('%H:%M:%S ')+name+' '+x); S['local']=kind
    for sh in shapes:
        try:
            S['lc']=0; await openg(name,url,sh); t=S['t']; t1=time.time(); await asyncio.sleep(9)
            while time.time()-t1<75 and time.time()-S.get('lastfin',0)<4: await asyncio.sleep(.3)
            await asyncio.sleep(2); await t.screenshot(path=os.path.join(S['dir'],'title.png'),scale='css'); say(sh+' title, last request %.1f s, %.1f MB, %d req, '%(S.get('lastfin',0)-S['tgo'],S['bytes']/1e6,S['nreq'])+await stop())
            await rec('intro'); x,y=(195,560) if sh=='p' else (640,400)
            if kind=='gullet': log('click'); await t.keyboard.press('Space'); await asyncio.sleep(9)
            else:
                for i in range(3): log('click'); await (t.touchscreen.tap(x,y) if sh=='p' else t.mouse.click(x,y)); await asyncio.sleep(3)
            await stop(); await asyncio.sleep(1.5); await t.screenshot(path=os.path.join(S['dir'],'rest.png'),scale='css'); await rec('rest'); await asyncio.sleep(10); say(sh+' '+await stop())
            wins=loses=0
            for i in range(nmax if sh=='d' else 5):
                r=await lspin(1); say(sh+' '+r[:230])
                if 'never busy' in r or 'NO HOOK' in r: break
                pm=S.get('lastpm') or 0; wins+=pm>1; loses+=pm==0
                if sh=='d' and loses>=5 and wins>=3 and i>=11: break
            await t.screenshot(path=os.path.join(S['dir'],'after.png'),scale='css'); say(sh+' sheet '+await asyncio.to_thread(sheet,name,sh))
        except Exception as e: say(sh+' ERR '+repr(e)[:300]); traceback.print_exc()
_auto0=globals().get('_auto0') or auto
async def auto(*a):
    if len(a)>1 and str(a[1]).startswith('http'): return await lauto(*a)
    S['local']=None; return await _auto0(*a)
