"""Two follow-up checks on steady3: classic reel names and the top-win band. Average daily players over the last 30 days, games 45+ days old, reel-type only."""
from steady import *
import untied as U
d=load();v=pd.to_numeric(d.daysum_30d,errors='coerce').fillna(0);d['v30']=v;old=(d.age_days>=45)&(d.launch_players>0)&(d.m>='2025-10');d['Y_v30']=np.where(old,np.log10(v+1),np.nan);M.CTRL['Y_v30']=M.CTRL['Y_reach'];e=d[(d.p_nonreel==0)&d.Y_v30.notna()].copy()
t=lambda r:'-' if not r else f"{r['eff']:+.0f}%({r['lo']:+.0f},{r['hi']:+.0f}) p{r['p']:.3f} n{r['n']} yes{r['yes']}"
def line(l,x,p,y='Y_v30'):
    s=x[x.small==1];c=x[x.clean==1];print(f'{l:26}',' | '.join(f'{k} {t(M.one(z,y,p,w))}' for k,z,w in(('all',x,0),('within',x,1),('no top3',x[~x.studio.isin(M.TOP3)],0),('clean',c,0),('clean within',c,1),('untied',x[x.untied_nopush==1],0),('untied within',x[x.untied_nopush==1],1),('small',s,0),('small within',s,1))))
c=e[e.theme=='classic'];print('classic reel names',len(c),'studios',c.studio.nunique(),'| biggest now:',', '.join(f'{a} {int(b/30)}/day' for a,b in c.sort_values('v30',ascending=False)[['key','v30']].head(16).values))
x=e[e.p_theme_classic.notna()];line('classic, known themes',x,'p_theme_classic');e['p_cl']=(e.theme=='classic')*1.;line('classic against every game',e,'p_cl')
f=e[(e.in_fair_sample==1)&e.max_win.notna()].copy()
for lo,hi in((25000,49999.9),(50000,99999.9),(100000,1e12)):
    z=f[((f.max_win>=10000)&(f.max_win<25000))|f.max_win.between(lo,hi)].copy();z['p_b']=(z.max_win>=lo)*1.;line(f'{lo:.0f}+ vs 10,000-24,999x',z,'p_b')
z=f.copy();z['p_b']=(z.max_win>=50000)*1.;line('50,000x+ no top3 etc',z,'p_b')
M.CTRL['Y_v30']=M.CTRL['Y_reach']+['p_sd','p_rtp_967'];zz=z[z.p_sd.notna()&z.p_rtp_967.notna()];line('50,000x+, SD+RTP held',zz,'p_b')
u0=U.load();u0['v30']=d.v30.values;u0['nr']=d.p_nonreel.values;u=U.prep(u0,False);a=(u.age_days>=45)
for h in(5,20,100):u[f'v{h}']=np.where(a,(u.v30>=30*h)*1.,np.nan)
U.OUTS=['v5','v20','v100','g1000'];T=[];R=u.nr==0
U.table(u,(u.theme=='classic')&R,'classic reel names',a,T,'x');U.table(u,(u.theme=='classic')&R&(u.small==1),'classic reel, small',a&(u.small==1),T,'x')
fs=(u.in_fair_sample==1)&R&u.max_win.notna()&a
for l,m in(('under 25,000x',u.max_win<25000),('25,000x+',u.max_win>=25000),('50,000x+',u.max_win>=50000)):U.table(u,m,l,fs,T,'x')
for r in T:
    g=lambda k:f"{r[k]}/{r[k+'_exp']:.1f} of {r[k+'_n']} {r[k+'_ratio']:.2f}({r[k+'_lo']:.2f}-{r[k+'_hi']:.2f}) p{r[k+'_p']:.3f}"
    print(r['group'],r['games'],'studios',r['studios'],'| 5+',g('v5'),'| 20+',g('v20'),'| 100+',g('v100'),'| launch 1,000+',g('g1000'))
