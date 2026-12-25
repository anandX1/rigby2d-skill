"""Tied studios only: growing board against their other described games, and against siblings. python tiedonly.py"""
import sys,collections,statistics as st,math
sys.argv=['x','300'];import untied as U
from tied import TIED,CREATOR
G=U.G;M=U.M
print('\n=== tied only');A=[x for x in G if x['s'] in TIED and x['k'] in M]
U.row('tied, against their other games with text',A,[x for x in G if x['s'] in TIED and x['k'] not in M and x['desc']])
U.row('tied without Donut and Valkyrie',[x for x in A if x['s'] not in CREATOR],[x for x in G if x['s'] in TIED-CREATOR and x['k'] not in M and x['desc']])
U.row('tied without Paperclip',[x for x in A if x['s']!='paperclip'],[x for x in G if x['s'] in TIED-{'paperclip'} and x['k'] not in M and x['desc']])
for f in('adj','adj2'):
    D=collections.defaultdict(list)
    for x in A:
        sib=[y[f] for y in G if y['s']==x['s'] and y['k'] not in M]
        if len(sib)>=2:D[x['s']].append(x[f]/st.median(sib))
    v={s:round(st.median(z),2) for s,z in D.items()};up=sum(z>1 for z in v.values());n=len(v);print('siblings, tied only',f,up,'of',n,'middle',st.median(v.values()),'luck',round(sum(math.comb(n,k) for k in range(up,n+1))/2**n,2),v)
