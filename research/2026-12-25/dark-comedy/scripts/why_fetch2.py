import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from why_fetch import *
U=[f'publishers/{p}?range=30d' for p in P]+[f'games/{g}?range=30d' for g in W+S]
t=time.time();todo=[u for u in U if not os.path.exists(fn(u))]
def one(u):
    if time.time()-t<80:get(u)
with ThreadPoolExecutor(2) as ex:list(ex.map(one,todo))
print('left',sum(not os.path.exists(fn(u)) for u in U))
