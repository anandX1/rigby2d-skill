"""Open one free demo, keep the sound files it loads by itself, log every sound call and record the page's own mix. For study only.
python -X utf8 sound_capture.py <studio/game> <name> <run> <seconds> [steps]
steps: ';' separated: key:Space  click:x,y (inside the 1280x720 page)  wait:ms  shot:name  spins:n (Space, waits for the result)"""
import sys, os, re, json, time, base64, hashlib
from playwright.sync_api import sync_playwright
G, NAME, RUN, SECS = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]); STEPS = sys.argv[5] if len(sys.argv) > 5 else 'spins:99'
HERE = os.path.dirname(os.path.abspath(__file__)); SH = os.path.join(HERE, '..', 'cache', 'sound', NAME); os.makedirs(SH, exist_ok=True)
AUD = os.path.join(HERE, '..', '..', '..', '..', 'studio', 'library', 'research', 'raw', 'games', G.replace('/', '__'), 'audio'); OUT = AUD + '/_log'; os.makedirs(OUT, exist_ok=True)   # sounds in audio/, recordings and call logs in audio/_log/
HOOK = r'''(()=>{ if(window.__S)return; const S=window.__S={ev:[],rec:[],n:0,frame:location.host}; const now=()=>performance.timeOrigin+performance.now();
const log=(k,o)=>{ if(S.ev.length<60000) S.ev.push(Object.assign({k,t:Math.round(now()*10)/10},o)); };
const BC=window.BaseAudioContext||window.AudioContext; if(!BC)return;
let nid=0; const id=n=>{ if(!n.__i) try{Object.defineProperty(n,'__i',{value:++nid})}catch(e){} return n.__i };
const dec=BC.prototype.decodeAudioData; BC.prototype.decodeAudioData=function(b,ok,no){ const len=b.byteLength; const u=new Uint8Array(b); let h=0; for(let i=0;i<Math.min(len,65536);i+=7)h=(h*31+u[i])>>>0; const t0=now();
  const tag=a=>{ try{ if(!a.__b){Object.defineProperty(a,'__b',{value:++S.n})} log('dec',{b:a.__b,len,h,dur:a.duration,ms:Math.round(now()-t0)}) }catch(e){} return a };
  const p=dec.call(this,b,a=>{tag(a);ok&&ok(a)},no); return p&&p.then?p.then(tag):p };
const AN=AudioNode.prototype,con=AN.connect,taps=new WeakMap();
const tap=c=>{ let m=taps.get(c); if(m)return m; m=c.createGain(); taps.set(c,m); con.call(m,c.destination); try{ const d=c.createMediaStreamDestination(); con.call(m,d); const r=new MediaRecorder(d.stream,{mimeType:'audio/webm;codecs=opus',audioBitsPerSecond:160000}); const R={t:0,ch:[]}; S.rec.push(R); r.onstart=()=>{R.t=now()}; r.ondataavailable=e=>{ if(e.data.size)R.ch.push(e.data) }; r.start(1000); R.r=r; log('ctx',{rate:c.sampleRate,state:c.state}); c.addEventListener('statechange',()=>log('state',{s:c.state})) }catch(e){log('taperr',{m:String(e)})} return m };
AN.connect=function(d,...a){ if(d&&d===this.context.destination&&!(this.context instanceof OfflineAudioContext)){ const m=tap(this.context); if(this!==m){ log('con',{a:id(this),b:id(m),ty:this.constructor.name}); con.call(this,m,...a); return d } } if(d instanceof AudioNode||(d&&d.context))log('con',{a:id(this),b:id(d),ty:this.constructor.name}); return con.call(this,d,...a) };
const P=AudioBufferSourceNode.prototype,st=P.start,sp=P.stop||AudioScheduledSourceNode.prototype.stop;
P.start=function(w,o,d){ const b=this.buffer; if(b&&b.duration>0.01)log('start',{n:id(this),b:b.__b||0,dur:b.duration,w:w?+(w-this.context.currentTime).toFixed(3):0,o:o||0,d:d===undefined?null:d,loop:this.loop,ls:this.loopStart,le:this.loopEnd,r:this.playbackRate.value}); return st.apply(this,arguments) };
P.stop=function(w){ log('stop',{n:id(this),w:w?+(w-this.context.currentTime).toFixed(3):0}); return sp.apply(this,arguments) };
if(window.OscillatorNode){const os=OscillatorNode.prototype.start;OscillatorNode.prototype.start=function(){log('osc',{f:this.frequency.value,ty:this.type});return os.apply(this,arguments)}}
const gd=Object.getOwnPropertyDescriptor(GainNode.prototype,'gain'); Object.defineProperty(GainNode.prototype,'gain',{get(){const g=gd.get.call(this); if(!g.__g)try{Object.defineProperty(g,'__g',{value:id(this)})}catch(e){} return g}});
const AP=AudioParam.prototype,vd=Object.getOwnPropertyDescriptor(AP,'value'); Object.defineProperty(AP,'value',{get(){return vd.get.call(this)},set(v){ if(this.__g&&this.__v!==v){ this.__v=v; log('g',{n:this.__g,v:+(+v).toFixed(4)}) } vd.set.call(this,v)}});
for(const f of ['setValueAtTime','linearRampToValueAtTime','exponentialRampToValueAtTime','setTargetAtTime']){ const o=AP[f]; AP[f]=function(v,t,c){ if(this.__g)log('g',{n:this.__g,v:+(+v).toFixed(4),f:f[0]+f[3],c:c||0,at:t}); return o.apply(this,arguments) } }
const M=HTMLMediaElement.prototype,pl=M.play,pa=M.pause; M.play=function(){ log('play',{src:(this.currentSrc||this.src).slice(0,160),v:this.volume,m:this.muted,loop:this.loop,tag:this.tagName,ct:this.currentTime}); return pl.apply(this,arguments) }; M.pause=function(){ log('pause',{src:(this.currentSrc||this.src).slice(0,160),ct:this.currentTime}); return pa.apply(this,arguments) };
window.__grab=async()=>{ const o=[]; for(const R of S.rec){ try{R.r.requestData()}catch(e){} await new Promise(r=>setTimeout(r,300)); const b=new Blob(R.ch); const u=await new Promise(r=>{const f=new FileReader();f.onload=()=>r(f.result);f.readAsDataURL(b)}); o.push([R.t,u]) } return {frame:S.frame,ev:S.ev,rec:o} };
})()'''
ART = ('png', 'webp', 'jpg', 'jpeg', 'avif', 'css', 'woff2', 'woff', 'ttf', 'svg', 'ktx2', 'skel', 'atlas')
def isaudio(d): return d[:4] in (b'OggS', b'fLaC') or (d[:4] == b'RIFF' and d[8:12] == b'WAVE') or d[:3] == b'ID3' or d[4:12] in (b'ftypM4A ', b'ftypdash', b'ftypisom', b'ftypmp42') or d[:2] in (b'\xff\xfb', b'\xff\xf3', b'\xff\xf1', b'\xff\xfa', b'\xff\xf9', b'\xff\xf2')
def H(d):
    h = 0
    for i in range(0, min(len(d), 65536), 7): h = (h * 31 + d[i]) & 0xffffffff
    return h
meta = {'date': '2026-12-25', 'game': G, 'run': RUN, 'marks': [], 'rounds': [], 'net': []}; T0 = time.time(); mark = lambda s: meta['marks'].append([round(time.time() * 1000), s])
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome', headless=True, args=['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist', '--mute-audio'])
    try:
        c = b.new_context(viewport={'width': 1280, 'height': 720}); c.add_init_script(HOOK); t = c.new_page(); L = []; plays = []
        def onres(r):
            h = r.url.split('/')[2]
            if h.endswith('engine.io') or 'stake-engine' in h: L.append(r)
            if r.request.method == 'POST' and 'circus.fyi' not in h: meta.setdefault('posts', []).append([round(time.time() * 1000), r.url.split('?')[0][-80:]])
            if '/play' in r.url and r.request.method == 'POST': plays.append((time.time(), r))
        t.on('response', onres)
        t.goto('https://www.circus.fyi/casinos/demo/' + G, wait_until='domcontentloaded', timeout=45000); t.wait_for_timeout(2500)
        t.get_by_role('button', name='Play free demo').first.click(timeout=90000); t.wait_for_timeout(3000); t.get_by_role('button', name='Play demo').first.click(timeout=60000); mark('open game')
        t.wait_for_timeout(12000); t.screenshot(path=f'{SH}/{RUN}_a.png')
        f = [f for f in t.frames if 'live.engine.io' in f.url or 'cdn.stake-engine' in f.url]; meta['frames'] = [re.sub(r'\?.*', '', q.url) for q in t.frames]
        if f:
            x = f[0].frame_element().bounding_box(); meta['box'] = x
            for i in range(9):          # intro pages: touch the lower middle until a spin really starts
                if plays: break
                mark('intro click'); t.mouse.click(x['x'] + x['width'] / 2, x['y'] + x['height'] * (.5 if i % 2 else .9)); t.wait_for_timeout(1500)
                if i > 1 and 'nospin' not in STEPS: mark('spin'); t.keyboard.press('Space'); t.wait_for_timeout(2500)
        t.screenshot(path=f'{SH}/{RUN}_b.png'); end = time.time() + SECS          # seconds of play after the intro
        for s in STEPS.split(';'):
            if time.time() > end: break
            k, _, a = s.strip().partition(':')
            if k == 'key': mark('key ' + a); t.keyboard.press(a); t.wait_for_timeout(250)
            elif k == 'click': q = a.split(','); mark('click ' + a); t.mouse.click(float(q[0]), float(q[1])); t.wait_for_timeout(250)
            elif k == 'wait': t.wait_for_timeout(float(a))
            elif k == 'shot': t.screenshot(path=f'{SH}/{RUN}_{a}.png'); mark('shot ' + a)
            elif k == 'ctl':            # driven by hand: commands are read from ctl.txt, one line at a time, until 'quit'
                f0 = f'{SH}/ctl.txt'; open(f0, 'w').close(); at = 0; q0 = time.time(); print('ready', flush=True)
                while time.time() - q0 < 600:
                    Q = open(f0).read().split('\n')[:-1]
                    if len(Q) <= at: t.wait_for_timeout(150); continue
                    k2, _, a2 = Q[at].strip().partition(':'); at += 1
                    if k2 == 'quit': break
                    if k2 == 'click': z = a2.split(','); mark('click ' + a2); t.mouse.click(float(z[0]), float(z[1]))
                    elif k2 == 'key': mark('key ' + a2); t.keyboard.press(a2)
                    elif k2 == 'wait': t.wait_for_timeout(float(a2))
                    elif k2 == 'shot': t.screenshot(path=f'{SH}/{RUN}_{a2}.png', type='png'); print('shot', a2, [r[1] for r in meta.get('posts', [])][-1:], len(plays), flush=True)
                    q0 = time.time()
            elif k == 'spins':
                for _ in range(int(a)):
                    if time.time() > end: break
                    n = len(plays); mark('spin'); t.keyboard.press('Space'); w = time.time()
                    while len(plays) == n and time.time() - w < 3: t.wait_for_timeout(100)
                    t.wait_for_timeout(2600)
        t.screenshot(path=f'{SH}/{RUN}_z.png'); mark('end'); R = []
        for q in t.frames:
            try:
                z = q.evaluate('()=>window.__grab?window.__grab():null')
                if z and (z['ev'] or z['rec']): R.append(z)
            except Exception as e: meta.setdefault('err', []).append(str(e)[:200])
        n = 0
        for z in R:
            z['recs'] = []
            for ts, u in z.pop('rec'):
                d = base64.b64decode(u.split(',', 1)[1]) if ',' in u else b''
                if len(d) > 2000: fn = f'{RUN}_mix{n}.webm'; open(f'{OUT}/{fn}', 'wb').write(d); z['recs'].append([ts, fn]); n += 1
        meta['hook'] = R
        for ts, r in plays:
            try:
                j = r.json(); q = j.get('round') or j; meta['rounds'].append({'t': round(ts * 1000), 'mult': q.get('payoutMultiplier'), 'mode': q.get('mode'), 'amount': q.get('amount'), 'payout': q.get('payout'), 'types': [e.get('type') for e in (q.get('state') or []) if isinstance(e, dict)][:400] if isinstance(q.get('state'), list) else None})
            except Exception as e: meta['rounds'].append({'t': round(ts * 1000), 'err': str(e)[:80]})
        meta['marks'].append([round(time.time() * 1000), 'files'])
        seen = set(); total = 0
        for r in sorted(L, key=lambda r: r.url.split('?')[0].endswith(('.js', '.mjs'))):
            u = r.url.split('?')[0]; e = u.rsplit('.', 1)[-1].lower()
            try: tm = r.request.timing; size = int(r.headers.get('content-length') or 0)
            except Exception: tm = {}; size = 0
            total += size
            if u not in seen and (e not in ART or size > 3e5): meta.setdefault('other', []).append([u[-120:], r.status, size])
            row = {'u': u, 's': r.status, 'size': size, 't': round(tm.get('startTime', 0)), 'end': round(tm.get('responseEnd', 0))}
            if u in seen or e in ART: continue
            seen.add(u)
            if u.startswith('blob:') or e in ('mp4',): continue
            if r.status not in (200, 206): continue
            if e in ('json', 'js', 'mjs') and not re.search(r'sound|audio|sfx|music', u, re.I) and (e == 'json' or any(q.get('kind') == 'audio' for q in meta['net'])): meta['net'].append(row); continue          # only the sound maps; code only when no sound file has been seen yet
            try: d = r.body()
            except Exception: row['nobody'] = 1; meta['net'].append(row); continue
            fn = re.sub(r'[^\w.-]', '_', '_'.join(u.split('/')[-2:]))[-90:]
            if isaudio(d) or e in ('mp3', 'ogg', 'wav', 'm4a', 'aac', 'opus', 'ac3', 'webm'): row.update(kind='audio', file=fn, h=H(d), size=len(d)); open(f'{AUD}/{fn}', 'wb').write(d); meta['net'].append(row)
            elif e in ('js', 'json', 'mjs') or b'sprite' in d[:3000]:
                k = 0
                for m in re.finditer(rb'data:audio/[a-z0-9+-]+;base64,([A-Za-z0-9+/=]+)', d):
                    z = base64.b64decode(m[1] + b'=' * (-len(m[1]) % 4))
                    if len(z) < 1500: continue
                    g = f'{fn}_in{k}'; k += 1; open(f'{AUD}/{g}', 'wb').write(z); meta['net'].append(dict(row, kind='audio', file=g, h=H(z), size=len(z), inline=1))
                if re.search(rb'[Hh]owl|\.mp3|\.ogg|\.m4a|audio|sound', d): open(f'{OUT}/{RUN}_{fn}'.replace('.json', '.map.json'), 'wb').write(d); row['kind'] = 'code'; meta['net'].append(row)
        meta['total'] = total
    finally: b.close()
json.dump(meta, open(f'{OUT}/{RUN}.json', 'w'))
A = [r for r in meta['net'] if r.get('kind') == 'audio']; E = [e for z in meta.get('hook', []) for e in z['ev']]; K = {}
for e in E: K[e['k']] = K.get(e['k'], 0) + 1
print(G, RUN, '| audio files', len(A), round(sum(r['size'] for r in A) / 1e6, 2), 'MB | page', round(meta.get('total', 0) / 1e6, 1), 'MB | rounds', len(meta['rounds']), [r.get('mult') for r in meta['rounds']], '| calls', K, '| mixes', [z['recs'] for z in meta.get('hook', [])], '| s', round(time.time() - T0), meta.get('err', ''))
