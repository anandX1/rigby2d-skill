"""The fairest test in the data: games that all stood in the New Releases row in the same week. Who kept players after the row ended? python -X utf8 clean_newrow2.py"""
from clean_newrow import *
QN=re.compile(QK.pattern+r'|rocket',re.I)
if __name__=='__main__':
    R=[]
    for F,ln in((dt.date(2026,11,27),7),(dt.date(2026,12,4),7),(dt.date(2026,12,11),6)):
        i=(F-d0).days;n=0
        for k,(nm,p,t) in D.items():
            x=P.get(k)
            if not x or not x.get('released'):continue
            r=(F-dt.date.fromisoformat(x['released'])).days
            if not 1<=r<=7:continue
            n+=1;b=t[i-1] if r>1 else None;row=st.mean(t[i+1:i+ln]);aft=t[i+ln+1:i+ln+6]
            if t[i]>=100 and st.median(t[i+1:i+ln])>=.45*t[i] and st.median(t[i+1:i+ln])>=80 and (b is None or t[i]>=2*b) and len(aft)>=4 and st.mean(aft[:3])<.75*row:
                R.append((F,grp(k,x),nm,k,row,st.mean(aft),st.mean(aft)/row,t[i:i+ln],aft,r,x))
        print(F,'released in the week before',n,'| in the row',sum(z[0]==F for z in R),{g:sum(z[0]==F and z[1]==g for z in R) for g in('clean','push?','tied')})
    for g in('clean','push?','tied'):
        L=[z for z in R if z[1]==g]
        if L:print(g,len(L),'games | a day in the row, middle %.0f (quarter %.0f, three quarters %.0f)'%(st.median([z[4] for z in L]),*[st.quantiles([z[4] for z in L],n=4)[j] for j in(0,2)]),'| a day after, middle %.0f'%st.median([z[5] for z in L]),'| kept, middle %.0f%%'%(100*st.median([z[6] for z in L])))
    C=sorted([z for z in R if z[1]=='clean'],key=lambda z:-z[6]);print('\nuntied, best keepers first')
    for z in C:x=z[10];print(f"  {100*z[6]:3.0f}% {'Q' if QN.search(z[2]) else ' '} {z[2][:26]:26} {z[3].split('/')[0][:20]:20} row from {z[0]} {z[4]:5.0f} a day -> {z[5]:4.0f} | {z[8]} | rtp {x['rtp'] and round(x['rtp'],1)} max {x['max_win']} sd {x['sd'] and round(x['sd'],1)} rank {x['studio_rank_release']} | {(x.get('text') or '')[:120]!r}")
    v=[z for z in C if z[10]['rtp']];
    print('quick by name',[(z[2],round(100*z[6])) for z in C if QN.search(z[2])],'| all others middle %.0f%%'%(100*st.median([z[6] for z in C if not QN.search(z[2])])))
