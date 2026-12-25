"""What each winner's studio did with its other games. python -X utf8 clean_studio.py"""
from clean_lib import *
def best(x):
    i=MONTHS.index(x['released'][:7]);return max(x['mp'][max(i,0):] or [0])
def share(x,n):
    """players n months after the best month, as a share of the best month (Dec 2026 is 24 days)"""
    i=MONTHS.index(x['released'][:7]);s=x['mp'][i:];p=s.index(max(s));return s[p+n]/s[p] if p+n<len(s) and s[p] else None
if __name__=='__main__':
    P=panel();B={}
    for k,x in P.items():
        if x.get('released') and x['released'][:7] in MONTHS:B.setdefault(k.split('/')[0],[]).append((x['released'],k,x))
    for k in WIN:
        x=P[k];q=k.split('/')[0];L=sorted(B[q],key=lambda z:(z[0],z[1]));d0=dt.date.fromisoformat(x['released'])
        n=[best(z) for r,g,z in L if g!=k and abs((dt.date.fromisoformat(r)-d0).days)<=90];al=[best(z) for r,g,z in L if g!=k]
        bef=[best(z) for r,g,z in L if r<x['released']]
        print(f"\n### {k} {x['name']} {x['released']} best {best(x)} | +1 {share(x,1)} +2 {share(x,2)} +3 {share(x,3)} | studio games {len(L)} before {len(bef)} median-before {st.median(bef) if bef else None} | within 90d n={len(n)} median {st.median(n) if n else None} x{best(x)/st.median(n) if n and st.median(n) else 0:.1f} | all others median {st.median(al) if al else None} max {max(al) if al else None} | rank in studio {1+sum(b>best(x) for b in al)}/{len(L)}")
        for r,g,z in L:
            s=z['mp'][MONTHS.index(r[:7]):]
            print(f"   {'*' if g==k else ' '} {r} {g.split('/')[1][:32]:32} {z['name'][:28]:28} best {best(z):6} dec {z['mp'][-1]:6} 30d {z['players_30d']} rtp {z['rtp'] and round(z['rtp'],2)} max {z['max_win']} | {s[:9]}")
