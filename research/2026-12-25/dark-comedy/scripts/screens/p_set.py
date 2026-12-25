_run3=globals().get('_run3') or run
async def run(q):
    if q.startswith('settle '): S['settle']=float(q.split()[1]); return 'ok'
    return await _run3(q)
