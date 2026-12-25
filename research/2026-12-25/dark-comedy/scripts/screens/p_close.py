# hot patch: one browser at a time, closed after each queued game (the laptop is shared); it starts again by itself for the next one
S.setdefault('bt',S['b'].browser_type)
async def ensure():
    if not S['b'].is_connected(): S['ctx']=None; S['b']=await S['bt'].launch(channel='chrome',headless=True,args=ARGS); prio()
_open0=globals().get('_open0') or openg
async def openg(*a): await ensure(); return await _open0(*a)
async def closeb():
    try:
        if S.get('ctx'): await S['ctx'].close()
    except Exception: pass
    S['ctx']=None; await S['b'].close(); return 'browser closed'
async def runq():
    while S['q']:
        a=S['q'].pop(0); await auto(*a)
        if not S.get('hold'): await closeb()
    S.setdefault('auto',[]).append('QUEUE EMPTY')
_run0=globals().get('_run0') or run
async def run(q):
    if q=='closeb': return await closeb()
    if q.startswith('hold'): S['hold']=q.endswith('1'); return 'hold %s'%S['hold']
    return await _run0(q)
