import sys,time,json
from playwright.sync_api import sync_playwright
game=sys.argv[1]; W,H=int(sys.argv[2]),int(sys.argv[3])
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',headless=True,args=['--use-angle=d3d11','--enable-gpu','--ignore-gpu-blocklist','--mute-audio'])
    c=b.new_context(viewport={'width':W,'height':H},is_mobile=W<600,has_touch=W<600); t=c.new_page()
    t0=time.time()
    def rq(r):
        if r.method=='POST' : print(round(time.time()-t0,2),r.method,r.url[:160],(r.post_data or '')[:200])
    t.on('request',rq)
    def rs(r):
        if r.request.method=='POST' and ('wallet' in r.url or 'play' in r.url):
            try: print('   <-',r.status,r.text()[:600])
            except Exception as e: print('   <- err',e)
    t.on('response',rs)
    t.on('framenavigated',lambda f:print(round(time.time()-t0,2),'NAV',f.url[:400]))
    t.goto('https://www.circus.fyi/casinos/demo/'+game,wait_until='domcontentloaded',timeout=60000); t.wait_for_timeout(4000)
    t.screenshot(path=sys.argv[4]+'_a.png')
    t.get_by_role('button',name='Play free demo').first.click(); t.wait_for_timeout(5000)
    t.screenshot(path=sys.argv[4]+'_b.png')
    t.get_by_role('button',name='Play demo').first.click(); t.wait_for_timeout(12000)
    t.screenshot(path=sys.argv[4]+'_c.png')
    for e in t.query_selector_all('iframe'): print(e.get_attribute('src'),e.bounding_box(),e.get_attribute('allow'),e.get_attribute('sandbox'))
    b.close()
