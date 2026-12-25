"""Read every cached detail answer once -> cache/stats/details.pkl (facts, daily series, monthly series, texts). Incremental."""
import pickle
from common import *
OUT=os.path.join(C,'details.pkl')
def main():
    D=pickle.load(open(OUT,'rb')) if os.path.exists(OUT) else {}
    E=existing();n=0
    def slim(a,src):
        p=a.get('profile') or {};t=' '.join(str(p.get(x) or '') for x in('tagline','description')).strip()
        return dict(facts=a.get('facts') or {},text=t,range=src,series=a.get('series') or [],totals=a.get('totals') or {},to=a.get('to'))
    mine={}
    for f in os.listdir(C):
        if f.startswith('g_') and f.endswith('.json'):
            k,r=f[2:-5].rsplit('_',1);mine.setdefault(k.replace('__','/',1),{})[r]=os.path.join(C,f)
    for k in set(E)|set(mine):
        o=D.setdefault(k,{})
        for r,p in ({'all':E[k]} if k in E else {}).items():
            if 'all' not in o:
                a=J(p);n+=1
                if a and not a.get('_404'):o['all']=slim(a,'all')
                else:o['all']=None
        for r,p in mine.get(k,{}).items():
            if r not in o:
                a=J(p);n+=1;o[r]=None if a.get('_404') else slim(a,r)
    for k,g in J(os.path.join(ATL,'games.json')).items():
        o=D.setdefault(k,{})
        if g and 'atlas' not in o:o['atlas']=dict(facts=g.get('facts') or {},days=g.get('days') or [],d30=g.get('d30') or {})
    pickle.dump(D,open(OUT,'wb'));print('details',len(D),'read now',n,'with 90d',sum('90d' in v for v in D.values()),'with text',sum(bool((v.get('90d') or v.get('all') or {}).get('text')) for v in D.values()))
if __name__=='__main__':main()
