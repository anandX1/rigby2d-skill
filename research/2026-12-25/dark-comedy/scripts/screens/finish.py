"""python -I finish.py <id> <source url> : files one game's captures in the owner's research library (raw, never in git).
screens/<d|p>/*.png, screens/frames/<d|p>_<clip>/*.jpg (thinned), video/<d|p>_<clip>.mp4, rules/, and its lines in manifest.json. Working copies are removed only after a count check."""
import sys,os,glob,json,shutil,subprocess,time
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from strip import R
L=r'F:\stake\studio\library\research\raw\games'; FF='ffmpeg'
CRF='30'; CAP=195e6
def video(src,dst,s):
    fs=sorted(glob.glob(os.path.join(src,'*.jpg')))
    if len(fs)<5: return False
    ts=[int(os.path.basename(f)[:-4])/1000 for f in fs]; lst=os.path.join(src,'list.txt')
    with open(lst,'w') as o:
        for i,f in enumerate(fs): o.write("file '%s'\nduration %.3f\n"%(os.path.basename(f),max(.001,(ts[i+1]-ts[i]) if i+1<len(fs) else .2)))
    r=subprocess.run([FF,'-y','-loglevel','error','-f','concat','-safe','0','-i',lst,'-vf','fps=25,scale=trunc(iw/2)*2:trunc(ih/2)*2,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf',CRF,'-threads','2',dst]); return r.returncode==0
def main(id_,url):
    src=os.path.join(R,id_,'screens'); dst=os.path.join(L,id_); items=[]; day=time.strftime('%Y-%m-%d')
    part=os.path.join(dst,'screens','manifest.part.json'); gone=set()   # an earlier run of this script: drop only its own frame folders, and only while the originals still exist
    if os.path.exists(part):
        for i in json.load(open(part,encoding='utf8')):
            q=i['path']
            if q.startswith('screens/frames/'):
                s_,c_=os.path.basename(q).split('_',1)
                if os.path.isdir(os.path.join(src,s_,'frames',c_)): shutil.rmtree(os.path.join(dst,q),ignore_errors=True); gone.add(q)
    def note(p,what): items.append(dict(path=os.path.relpath(p,dst).replace('\\','/'),what=what,source=url,date=day,bytes=(os.path.getsize(p) if os.path.isfile(p) else sum(os.path.getsize(os.path.join(p,f)) for f in os.listdir(p)))))
    for s in 'dp':
        d=os.path.join(src,s)
        if not os.path.isdir(d): continue
        nm={'d':'desktop 1280x720','p':'phone 390x844'}[s]; os.makedirs(os.path.join(dst,'screens',s),exist_ok=True)
        for f in sorted(os.listdir(d)):
            if f.endswith(('.png','.txt')):
                sub='rules' if f.startswith('rules') else os.path.join('screens',s); os.makedirs(os.path.join(dst,sub),exist_ok=True); o=os.path.join(dst,sub,(s+'_' if sub=='rules' else '')+f); shutil.copyfile(os.path.join(d,f),o); note(o,f'{nm}: {f[:-4]}')
            elif f=='log.jsonl': o=os.path.join(dst,'screens',s,'log.jsonl'); shutil.copyfile(os.path.join(d,f),o); note(o,nm+': times of presses, server answers and results (no session ids)')
        F=os.path.join(d,'frames'); lose=0
        for c in sorted(os.listdir(F)):
            if c.startswith('tmp'): continue
            a=os.path.join(F,c); os.makedirs(os.path.join(dst,'video'),exist_ok=True); v=os.path.join(dst,'video',f'{s}_{c}.mp4')
            if video(a,v,s): note(v,f'{nm}: film of {c} (every filmed frame, times kept, 25 fps)')
            keep=1/5. if c.startswith('spin_') else 1/3. if c.startswith('bonus') else None
            if 'lose' in c: lose+=1; keep=keep if lose<=2 else None
            if s=='p' and 'lose' in c and lose>1: keep=None
            if keep:
                o=os.path.join(dst,'screens','frames',f'{s}_{c}'); os.makedirs(o,exist_ok=True); last=-9
                for f in sorted(glob.glob(os.path.join(a,'*.jpg'))):
                    t=int(os.path.basename(f)[:-4])/1000
                    if c.startswith('bonus') and t>45: break
                    if t-last>=keep-.004: shutil.copyfile(f,os.path.join(o,os.path.basename(f))); last=t
                shutil.copyfile(os.path.join(a,'t0.txt'),os.path.join(o,'t0.txt')); note(o,f'{nm}: frames of {c}, name = ms since recording started')
    size=lambda: sum(os.path.getsize(os.path.join(r,f)) for r,_,fs in os.walk(dst) for f in fs)
    fr=sorted((i for i in items if i['path'].startswith('screens/frames/')),key=lambda i:('bonus' in i['path'],i['path'].split('/')[-1].startswith('d_'),-i['bytes']))
    while fr and size()>CAP:   # over 200 MB: loose frames go first, the films keep every frame
        i=fr.pop(0); shutil.rmtree(os.path.join(dst,i['path'])); items.remove(i); print('  left out loose frames (still in the film):',i['path'])
    json.dump(items,open(os.path.join(dst,'screens','manifest.part.json'),'w',encoding='utf8'),indent=0)
    m=os.path.join(dst,'manifest.json'); old=[]
    if os.path.exists(m):
        try: old=json.load(open(m,encoding='utf8'))
        except Exception as e: print('manifest unreadable, kept my part file only',e); return
    lst=old if isinstance(old,list) else old.setdefault('files',[]); base='studio/library/research/raw/games/'+id_+'/'   # the shared manifest uses paths from the repo root
    mine={i['path'] for i in items}|gone; mine|={base+q for q in mine}
    out=[dict(path=base+i['path'],what=i['what'],source_url=i['source'],date=i['date'],size=i['bytes'],by='screens') for i in items]
    lst[:]=[x for x in lst if not (isinstance(x,dict) and x.get('path') in mine)]+out
    json.dump(old,open(m,'w',encoding='utf8'),indent=0,ensure_ascii=False)
    tot=sum(os.path.getsize(os.path.join(r,f)) for r,_,fs in os.walk(dst) for f in fs); print(id_,len(items),'items; mine %.0f MB; folder %.0f MB'%(sum(i['bytes'] for i in items)/1e6,tot/1e6))
if __name__=='__main__': main(*sys.argv[1:3])
