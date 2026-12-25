# hot patch: the standard capture, now reloading a game that lost its connection
async def enter_(sh,first=True):
    t=S['t']; t1=time.time(); await asyncio.sleep(9); x,y=(195,560) if sh=='p' else (640,400)
    while time.time()-t1<75 and time.time()-S.get('lastfin',0)<4: await asyncio.sleep(.3)
    await asyncio.sleep(2); r=''
    if first: await t.screenshot(path=os.path.join(S['dir'],'title.png'),scale='css'); r=sh+' title, last request %.1f s, %.1f MB, %d req, '%(S.get('lastfin',0)-S['tgo'],S['bytes']/1e6,S['nreq'])
    r+=await stop()
    if first: await rec('intro')
    for i in range(3): log('click'); await (t.touchscreen.tap(x,y) if sh=='p' else t.mouse.click(x,y)); await asyncio.sleep(2.5)
    if first: await stop()
    return r
async def auto(name,game,shapes='dp',nmax='26'):
    O=S.setdefault('auto',[]); say=lambda x:O.append(time.strftime('%H:%M:%S ')+name+' '+x)
    for sh in shapes:
        try:
            await openg(name,game,sh); t=S['t']; say(await enter_(sh)); await asyncio.sleep(1)
            await t.screenshot(path=os.path.join(S['dir'],'rest.png'),scale='css'); await rec('rest'); await asyncio.sleep(10); say(sh+' '+await stop())
            wins=loses=fail=again=i=0; N=int(nmax) if sh=='d' else 6; x,y=(195,560) if sh=='p' else (640,400)
            while i<N and not S.get('halt'):
                r=await spin(1,'spin',S.get('settle',4.0)); say(sh+' '+r[:230])
                if 'NO PLAY' in r:
                    fail+=1
                    if fail>=2:
                        again+=1; fail=0
                        if again>3: break
                        await S['t'].screenshot(path=os.path.join(S['dir'],f'stuck_{again}.png'),scale='css'); say(sh+' reload'); S['urls'].pop(game,None); p0,e0=S['plays'],S['ends']; await openg(name,game,sh); S['plays'],S['ends']=p0,e0; t=S['t']; await enter_(sh,False); await asyncio.sleep(1)
                    else: await (t.touchscreen.tap(x,y) if sh=='p' else t.mouse.click(x,y)); await asyncio.sleep(1.5)
                    continue
                fail=0; i+=1; pm=(S['plays'][-1][1]['pm'] or 0) if S['plays'] else 0; wins+=pm>1; loses+=pm==0
                if sh=='d' and loses>=5 and wins>=3 and i>=13: break
            await t.screenshot(path=os.path.join(S['dir'],'after.png'),scale='css'); say(sh+' sheet '+await asyncio.to_thread(sheet,name,sh))
        except Exception as e: say(sh+' ERR '+repr(e)[:300]); traceback.print_exc()
_auto0=auto
