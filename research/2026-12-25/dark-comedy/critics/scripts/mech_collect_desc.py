"""Critic 2: put every game description already on this disk into one small file, so twins of the ten templates can be searched.
Reads only. Sources: cache/mech/{all_desc,desc_more,corpus}.json and the 'profile' part of cache/census/d_*.json.  python -X utf8 collect_desc.py"""
import json,os,sys,time
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'));C=R+'/cache/';D={};src={}
def txt(p):
    if not p:return ''
    if isinstance(p,str):return p
    if isinstance(p,dict):return ' || '.join(str(p.get(k) or '') for k in('tagline','description')).strip(' |')
    return ''
def add(k,t,s):
    t=' '.join(t.split())
    if t and len(t)>len(D.get(k,'')):D[k]=t;src[k]=s
for f in('mech/all_desc.json','mech/desc_more.json','mech/corpus.json'):
    try:
        o=json.load(open(C+f,encoding='utf8'));it=o.items() if isinstance(o,dict) else enumerate(o);n=0
        for k,v in it:
            if isinstance(v,str):add(str(k),v,f);n+=1
            elif isinstance(v,dict):
                t=txt(v.get('text')) or txt(v.get('d')) or txt(v.get('desc')) or txt(v.get('profile'))
                if t:add(str(k),t,f);n+=1
        print(f,type(o).__name__,len(o),'with text',n,flush=True);del o
    except Exception as e:print(f,'ERR',e,flush=True)
t0=time.time();n=m=0
for f in os.scandir(C+'census'):
    if not(f.name.startswith('d_') and f.name.endswith('.json')):continue
    if time.time()-t0>105:print('time limit, files read',n);break
    n+=1
    try:
        s=open(f.path,encoding='utf8').read();i=s.rfind('"profile"')
        if i<0 or s[i+10:i+16].strip().startswith('null'):continue
        o=json.loads(s);t=txt(o.get('profile'))
        if t:add(o['team']['slug']+'/'+o['game']['slug'],t,'census');m+=1
    except Exception as e:print(f.name,e)
print('census files',n,'with text',m,'| games with any text',len(D),'| 200+ letters',sum(len(v)>200 for v in D.values()))
json.dump(D,open(os.path.join(os.path.dirname(__file__),'mech_desc.json'),'w',encoding='utf8'),ensure_ascii=False)
