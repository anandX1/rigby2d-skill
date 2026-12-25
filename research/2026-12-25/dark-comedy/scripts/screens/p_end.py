S['q']=[]
for k in ('bgt','qt'):
    if S.get(k): S[k].cancel()
