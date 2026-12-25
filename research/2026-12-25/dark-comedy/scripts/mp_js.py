"""Look inside a captured demo script. python -X utf8 mp_js.py <game__dir> <before> <after> <max per word> word [word ...]"""
import sys,os,glob
H=os.path.dirname(os.path.abspath(__file__));g=sys.argv[1];b,a,mx=map(int,sys.argv[2:5])
F=[(f,open(f,encoding='utf8').read()) for f in sorted(glob.glob(os.path.join(H,'../cache/maths/demo',g,'js','*')),key=os.path.getsize,reverse=True)]
for w in sys.argv[5:]:
    n=0;print('########',w)
    for f,s in F:
        i=-1
        while n<mx:
            i=s.find(w,i+1)
            if i<0:break
            print(f'--- {os.path.basename(f)[:30]} @{i}/{len(s)}');print(s[max(0,i-b):i+a]);n+=1;i+=a
