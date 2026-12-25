"""10-MATHS-PROVEN: the odds table a Paperclip game prints in its own rules page (volatility levels, bonus odds, dead rounds), read from the script its free demo loads.
python -X utf8 mp_pub.py paperclip__zephyrs-blessing ... -> cache/maths/pub_<game>.json"""
import re,json,sys,glob,os
H=os.path.dirname(os.path.abspath(__file__));C=os.path.join(H,'../cache/maths/')
for g in sys.argv[1:]:
    F=glob.glob(C+f'demo/{g}/js/*index-*.js')
    if not F:print(g,'no script yet');continue
    s=open(max(F,key=os.path.getsize),encoding='utf8').read();m=re.search(r'=\{BASE:\{(?:VLOW:|rtp:)',s)
    if not m:print(g,'no table; featureOneIn seen',s.count('featureOneIn'),'nsd',s.count('nsd:'));continue
    i=m.start()+1;d=0
    for j in range(i,i+40000):
        d+=(s[j]=='{')-(s[j]=='}')
        if d==0:break
    t=re.sub(r'([{,])([A-Za-z]\w*):',r'\1"\2":',s[i:j+1]);t=re.sub(r'(?<![\d.\w])\.(\d)',r'0.\1',t);o=json.loads(t);json.dump(o,open(C+f'pub_{g}.json','w'),indent=1)
    for a in o:
        for v,q in (o[a].items() if 'rtp' not in o[a] else [('',o[a])]):print(g.split('__')[1],a,v,{k:w for k,w in q.items() if k!='rtp'})
