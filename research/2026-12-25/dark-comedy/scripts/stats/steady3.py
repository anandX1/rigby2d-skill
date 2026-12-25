"""steady.py / steady2.py again on reel-type games only (no plinko, number, table, scratch or crash word in the name), plus: how many untied hits were one-off jumps?
python -X utf8 steady3.py -> cache/stats/steady3.csv"""
from steady import *
import untied as U
def go3():
    d=load();v=pd.to_numeric(d.daysum_30d,errors='coerce').fillna(0);old=(d.age_days>=45)&(d.launch_players>0)&(d.m>='2025-10');d['Y_v30']=np.where(old,np.log10(v+1),np.nan);d['Y_v30h']=d.Y_v30;M.CTRL['Y_v30']=M.CTRL['Y_reach'];M.CTRL['Y_v30h']=M.CTRL['Y_keep']
    u0=U.load();h=U.prep(u0,False);j=d.set_index('key').jump.to_dict();h['jump']=h.key.map(j);r=h[h.released>='2026-09-25']
    for q in(5000,10000):
        z=r[r.best_month>=q];print(f'untied, no earlier hit, released since 25 Sep, {q}+ in a month: {len(z)}; daily curve known {int(z.jump.notna().sum())}; one-off jump {int((z.jump==1).sum())}:',', '.join(z[z.jump==1].key))
    print('jump games by tie:',d[d.jump==1].groupby(d.untied).size().to_dict(),'| small',int((d[d.jump==1].small==1).sum()));w=d[d.jump==1];print('steady 14-27 of jump games, middle',w.s14.median(),'n',int(w.s14.notna().sum()))
    names={c for c in P if c.startswith('p_theme_')}|{'p_later_in_week','p_sequel'};K=['launch, same games','all','within','clean','clean_within','strict','untied_nopush','small','small_within','early','late','launch size held'];e=d[d.p_nonreel==0];out=[]
    t=lambda r:'-' if not r else f"{r['eff']:+.0f}%({r['lo']:+.0f},{r['hi']:+.0f}) p{r['p']:.3f} n{r['n']}"
    for y,l in(('Y_v30','last 30 days'),('Y_s14','days 14-27')):
        rows=[]
        for p in P:
            if p=='p_nonreel':continue
            x=e[e[y].notna()&e[p].notna()]
            if p not in names or y=='Y_s14':x=x[x.in_fair_sample==1]
            if p in M.PAGE or p=='p_crumbs_under_14':x=x[(x.released>='2026-09-01')&(x.released<='2026-12-10')&(x.players_all>=100)]
            if not len(x):continue
            s=x[x.small==1];c=x[x.clean==1];cut=x.rdate.sort_values().iloc[int(len(x)*.6)]
            rows.append((p,{'launch, same games':M.one(x,'Y_reach',p),'all':M.one(x,y,p),'within':M.one(x,y,p,True),'clean':M.one(c,y,p),'clean_within':M.one(c,y,p,True),'strict':M.one(x[x.clean_strict==1],y,p),'untied_nopush':M.one(x[x.untied_nopush==1],y,p),'small':M.one(s,y,p),'small_within':M.one(s,y,p,True),'early':M.one(x[x.rdate<=cut],y,p),'late':M.one(x[x.rdate>cut],y,p),'launch size held':M.one(x,y+'h',p)}))
        ok=[i for i,(p,R) in enumerate(rows) if R['all']];q=dict(zip(ok,bh([rows[i][1]['all']['p'] for i in ok])));print(f'\nREEL-TYPE ONLY, {l}\n{"parameter":24} q | step | '+' | '.join(K))
        for i,(p,R) in enumerate(rows):
            a=R['all'] or {}
            if a:print(f'{p:24}',f"{q[i]:.3f}",'|',a.get('step','-'),a.get('yes',''),'|',' | '.join(t(R[k]) for k in K))
            out+=[dict(outcome=l,parameter=p,run=k,q_all=q.get(i),**R[k]) for k in K if R[k]]
    pd.DataFrame(out).to_csv(os.path.join(C,'steady3.csv'),index=False,encoding='utf-8-sig')
go3()
