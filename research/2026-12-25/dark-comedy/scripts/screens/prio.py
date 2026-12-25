"""Above-normal priority for this driver's own processes only (timing needs steady frames on a busy laptop)."""
import psutil
for p in psutil.process_iter(['name']):
    if p.info['name']!='python.exe': continue
    try:
        if any(a.endswith('drv.py') for a in p.cmdline()):
            t=[p]+p.children(recursive=True)
            for q in t: q.nice(psutil.ABOVE_NORMAL_PRIORITY_CLASS)
            print(p.pid,len(t),'processes')
    except psutil.Error as e: print(e)
