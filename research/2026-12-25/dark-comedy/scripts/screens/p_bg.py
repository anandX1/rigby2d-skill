# hot patch: long scripts run inside the driver, so the slow shell does not matter. bg a|b|c ; blog shows what it did
async def bg_(cmds):
    L=S.setdefault('blog',[])
    for c in cmds:
        c=c.strip()
        try:
            if c=='waitb':
                while S.get('brun')=='running': await asyncio.sleep(.3)
                L.append(time.strftime('%H:%M:%S ')+S.get('brun','')); continue
            if c=='waitq':
                while S.get('qt') and not S['qt'].done(): await asyncio.sleep(.3)
                L.append(time.strftime('%H:%M:%S ')+'queue done'); continue
            r=str(await run(c)); L.append(time.strftime('%H:%M:%S ')+c[:60]+' -> '+r[:300])
        except Exception as e: L.append('ERR '+c+' '+repr(e)[:200])
    L.append('BG DONE')
async def brun(label,maxs,x,y,every):
    np_,ne=len(S['plays']),len(S['ends']); t0=time.time(); S['brun']='running'; lc=time.time(); quiet=None
    while time.time()-t0<maxs:
        await asyncio.sleep(.3)
        if len(S['ends'])>ne and time.time()-S['ends'][-1]>S.get('after_end',6): break
        if time.time()-lc>every: lc=time.time(); log('tap'); await (S['t'].touchscreen.tap(x,y) if S['ph'] else S['t'].mouse.click(x,y))
    r=await stop(); S['brun']=f'done after {time.time()-t0:.0f}s ended={len(S["ends"])>ne} {r}'
_run1=globals().get('_run1') or run
async def run(q):
    if q.startswith('bg '): S['blog']=[]; S['bgt']=asyncio.ensure_future(bg_(q[3:].split('|'))); return 'bg started'
    if q=='blog': return '\n'.join(S.get('blog',[])[-40:])
    if q.startswith('after_end '): S['after_end']=float(q.split()[1]); return 'ok'
    return await _run1(q)
