_run2=globals().get('_run2') or run
async def run(q):
    if q.startswith('clicktext '):
        for f in S['t'].frames:
            l=f.get_by_text(q[10:],exact=True)
            for i in range(await l.count()):
                if await l.nth(i).is_visible(): await l.nth(i).click(timeout=4000); return 'clicked'
        return 'not found'
    if q.startswith('savetext '):
        o=[]
        for f in S['t'].frames:
            try: o.append(await f.evaluate('document.body.innerText'))
            except Exception: pass
        x='\n--\n'.join(o); open(os.path.join(S['dir'],'rules_'+q[9:]+'.txt'),'w',encoding='utf8').write(x); return str(len(x))+' chars: '+x[:200].replace('\n',' / ')
    return await _run2(q)
