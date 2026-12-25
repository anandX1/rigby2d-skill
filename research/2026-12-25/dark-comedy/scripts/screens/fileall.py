"""Files every captured game in the research library, quietly (below-normal priority), one after the other."""
import sys,os,psutil,time,traceback
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); psutil.Process().nice(psutil.BELOW_NORMAL_PRIORITY_CLASS)
import finish
for a in sys.argv[1:]:
    g,_,q=a.partition('@'); finish.CRF=q or '30'
    try: print(time.strftime('%H:%M:%S'),flush=True); finish.main(g,'https://www.circus.fyi/casinos/demo/'+g.replace('__','/')); 
    except Exception: traceback.print_exc()
    sys.stdout.flush()
print('ALL FILED',flush=True)
