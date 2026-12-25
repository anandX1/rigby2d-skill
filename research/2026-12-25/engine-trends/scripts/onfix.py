"""Step 31. Run another step again on the score without the release-week flaw: python onfix.py predict_untied.py [args]. Files it writes get the prefix fix_."""
import sys,json,os,builtins,robust
for l in open('../cache/scored_fix.jsonl',encoding='utf8'):
    x=json.loads(l)
    if x['k'] in robust.Q:robust.Q[x['k']].update(reach=x['reach'],norm=x['norm'],x=x['x'])
for r in robust.R:
    if r['k'] in robust.Q and r is not robust.Q[r['k']]:r.update({k:robust.Q[r['k']][k] for k in('reach','norm','x')})
real=builtins.open
def safe(p,mode='r',*a,**k):
    if any(c in mode for c in'wax'):d,b=os.path.split(str(p));p=os.path.join(d,'fix_'+b)
    elif os.path.basename(str(p))=='scored.jsonl':p=os.path.join(os.path.dirname(str(p)),'scored_fix.jsonl')
    return real(p,mode,*a,**k)
builtins.open=safe;f=sys.argv[1];sys.argv=sys.argv[1:];exec(compile(real(f,encoding='utf8').read(),f,'exec'),{'__name__':'__main__','__file__':os.path.abspath(f)})
