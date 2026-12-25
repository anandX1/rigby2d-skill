"""What does the New Releases row bring? Games released in the week before a Friday that jump on that Friday. python -X utf8 clean_newrow.py"""
from clean_steady2 import *
d0=dt.date(2026,11,24);tot=[sum(v[2][i] for v in D.values()) for i in range(30)]
if __name__=='__main__':
    allr=[]
    for F in(dt.date(2026,11,27),dt.date(2026,12,4),dt.date(2026,12,11),dt.date(2026,12,18)):
        i=(F-d0).days;L=[];n=0
        for k,(nm,p,t) in D.items():
            x=P.get(k)
            if not x or not x.get('released'):continue
            r=(F-dt.date.fromisoformat(x['released'])).days
            if 1<=r<=7:
                n+=1;b=t[i-1]
                if t[i]>=150 and t[i]>=2.5*max(b,1):L.append((t[i],nm,k,r,t))
        L.sort(reverse=True);c=[z for z in L if grp(z[2],P[z[2]])=='clean'];print(F,'| games released in the week before',n,'| jumped on the Friday',len(L),'| untied',len(c))
        for v,nm,k,r,t in L[:40]:print('   ',nm[:24],k.split('/')[0][:20],grp(k,P[k]),'age',r,'| before',t[max(0,i-3):i],'| row',t[i:i+7],'| after',t[i+7:i+14])
        allr+=[(i,z) for z in c]
    f=[(st.mean(z[4][i:i+6]),st.mean(z[4][i+9:i+13]),sum(z[4][i:i+7]),z) for i,z in allr if i+13<=30]
    print('untied with two full weeks',len(f),'| in the row, middle a day %.0f'%st.median([a for a,_,_,_ in f]),'| player-days in the 7 days %.0f'%st.median([c for _,_,c,_ in f]),'| after, middle a day %.0f'%st.median([b for _,b,_,_ in f]))
