import re,sys,pop
P=pop.load();n=int(sys.argv[1])
W=re.compile(r'cells?|squares?|positions?|tiles?|spots?|grid|board|marks?|multipl|doubl|x\d|×\d|free spin|bonus|grow|stay|reset|cost|max',re.I)
for g in sys.argv[2:]:
    for k in [k for k in P if k==g or k.split('/')[1]==g]:
        v=P[k];S=[s.strip() for s in re.split(r'(?<=[.!?])\s+|\n+|\|\|',v['desc'].split(' ## ')[0]) if W.search(s)]
        print(f"## {k} p={v['p']} rel={v['rel']} dpp={sum(v['trend'])/max(1,v['p']):.2f}\n",' '.join(S)[:n])
