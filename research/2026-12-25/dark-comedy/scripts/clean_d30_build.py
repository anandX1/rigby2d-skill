import sys,glob;sys.path.insert(0,r'F:\stake\docs\research\dark-comedy\scripts')
from clean_lib import *
import time;t=time.time()
CEN=os.path.join(R,'cache','census');fs=sorted(glob.glob(os.path.join(CEN,'rank_30d_p*.json')));print(len(fs))
d=json.load(open(fs[0],encoding='utf8'));print({k:(v if not isinstance(v,(list,dict)) else type(v).__name__) for k,v in d.items()});e=d['games'][0];print({k:(v if not isinstance(v,list) else (len(v),v[-5:])) for k,v in e.items()})
T={}
for f in fs:
    for e in json.load(open(f,encoding='utf8'))['games']:T[e['team']['slug']+'/'+e['game']['slug']]=[e['game']['name'],e['players'],e['trend']]
    if time.time()-t>70:print('stopped at',f);break
json.dump(T,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'d30.json'),'w'));print(len(T),time.time()-t)
print(T['vandal/hard-hat-havoc'])
