"""Try hand-written variants quickly: python -X utf8 tune.py <game> "[p,p,...]" "[...]" """
import sys,ast,numpy as np,mechsim as M
g=sys.argv[1]
for a in sys.argv[2:]:
    P=ast.literal_eval(a);M.PAR[g]['P']=P;B=M.run(g,False,200000);X=M.run(g,True,20000,5);w=B[:,0];b=X[:,0];o=M.odds;p=b.mean()/.96
    print(P,f"\n  base {w.mean():.3f} zero {(w<.05).mean():.1%} >1 {(w>1).mean():.1%} act {o((B[:,1]>0).mean())} 10+ {o((w>=10).mean())} 100+ {o((w>=100).mean())} 1000+ {o((w>=1000).mean())} | bonus {b.mean():.1f} med {np.median(b)/p:.0%} <1/4 {(b<p/4).mean():.0%} >p {(b>p).mean():.0%} 5p {o((b>5*p).mean())} 10p {o((b>10*p).mean())} max {o((b>=M.MAX).mean())} money in max {(b>=M.MAX).mean()*M.MAX/b.mean():.0%} end {X[:,2].mean():.1f}",flush=True)
