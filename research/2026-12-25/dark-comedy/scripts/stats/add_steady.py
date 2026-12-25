"""Adds three columns to games-master.csv (run after build_master.py): visits_per_day_30d, median_players_days14_27, one_off_jump."""
from steady import *
import csv
d=load();v=(pd.to_numeric(d.daysum_30d,errors='coerce')/30).round(2);new={k:(a,b,c) for k,a,b,c in zip(d.key,v,d.s14,d.jump)}
p=os.path.join(DC,'games-master.csv');r=list(csv.reader(open(p,encoding='utf-8-sig',newline='')));h=r[0];N=['visits_per_day_30d','median_players_days14_27','one_off_jump']
if N[0] in h:
    i=h.index(N[0]);r=[q[:i]+q[i+3:] for q in r];h=r[0]
ik=h.index('key');f=lambda z:'' if z is None or z!=z else f'{z:g}'
out=[h+N]+[q+[f(z) for z in new.get(q[ik],(None,)*3)] for q in r[1:]]
bom=open(p,'rb').read(3)==b'\xef\xbb\xbf'
with open(p+'.tmp','w',encoding='utf-8-sig' if bom else 'utf-8',newline='') as w:csv.writer(w).writerows(out)
assert len({len(q) for q in out})==1 and len(out)==len(r);os.replace(p+'.tmp',p);print('games-master.csv',len(out)-1,'rows',len(out[0]),'columns; filled',[sum(q[-3+i]!='' for q in out[1:]) for i in range(3)])
