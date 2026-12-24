// "Beanie Studio presents": the first screen of every studio game. The studio's hat puts itself together while the game loads
// behind it. Needs intro.css and <div id="intro"><canvas></canvas></div> on the page from the first paint.
//   window.Hat.load(0-1)  how much of the game is in (a hairline fills under the hat if it has to wait)
//   window.Hat.next()     the next screen can be shown      await window.Hat.over    the hat has played and is gone
// ?nosplash skips it. A tap skips the rest once the next screen is ready.
const box = document.querySelector('#intro'), calm = matchMedia('(prefers-reduced-motion: reduce)').matches, st = { next: false, got: 0, shown: 0, gone: false };
const part = () => (st.shown = Math.min(st.got, st.shown + Math.max(0.004, (st.got - st.shown) * 0.08)));
let end; const over = new Promise((r) => (end = r));
const out = () => { if (st.gone) return; st.gone = true; box.style.transition = 'opacity .35s'; box.style.opacity = 0; setTimeout(() => box.remove(), 380); end(); };
window.Hat = { load: (v) => (st.got = v), next: () => { st.next = true; }, over };
const SHARDS = {"w":420,"h":432,"s":[[0,0,160,197,130,93],[162,0,99,133,304,180],[263,0,100,132,18,181],[0,199,282,115,24,317],[284,199,92,110,0,307],[378,199,91,110,329,307],[0,316,137,105,57,95],[139,316,137,105,227,95],[278,316,132,102,271,316],[412,316,83,95,145,0],[0,423,135,94,18,324],[137,423,80,72,116,221],[219,423,80,72,224,221],[301,423,173,54,124,302],[0,519,94,54,101,317],[96,519,58,50,216,44],[156,519,170,47,228,385],[328,519,44,43,224,5]]};
function intro(alive, done) {
  const c = box.querySelector('canvas'), x = c.getContext('2d'), S = SHARDS, at = new Image(); let w = 0, h = 0, d = 1;
  const fit = () => { d = Math.min(devicePixelRatio || 1, 2); w = innerWidth; h = innerHeight; c.width = w * d; c.height = h * d; }; fit(); addEventListener('resize', fit);
  let sd = 11; const r = () => (sd = sd * 16807 % 2147483647) / 2147483647, cl = v => Math.max(0, Math.min(1, v));
  const eo = u => 1 - (1 - u) ** 3, io = u => u < .5 ? 4 * u * u * u : 1 - (-2 * u + 2) ** 3 / 2;
  const cx = S.w / 2, cy = S.h / 2;
  const P = S.s.map(([sx, sy, sw, sh, dx, dy]) => ({ sx, sy, sw, sh, mx: dx + sw / 2 - cx, my: dy + sh / 2 - cy })).sort((p, q) => p.my - q.my);
  P.forEach((p, i) => { p.d = .15 + i * .035; const L = Math.hypot(p.mx, p.my) || 1, s = S.w * (.5 + r() * .35); p.ox = p.mx / L * s + (r() - .5) * 30; p.oy = p.my / L * s + (r() - .5) * 30; p.rot = (r() - .5) * .8; p.ht = 0; });
  const FLY = 1, LOCK = P[P.length - 1].d + FLY, SHINE = LOCK + .1, TEXT = LOCK + .2, EXIT = LOCK + 1.5, NAME = 'BEANIE STUDIO';
  const mk = (cw, ch, fn) => { const o = document.createElement('canvas'); o.width = cw; o.height = ch; fn(o.getContext('2d')); return o; };
  let whole, white, wat, band, bloom, grain, t0 = 0;
  const piece = (p, img, X, Y, rot, al) => { x.save(); x.globalAlpha = al; x.translate(X, Y); if (rot) x.rotate(rot); x.drawImage(img, p.sx, p.sy, p.sw, p.sh, -p.sw / 2, -p.sh / 2, p.sw, p.sh); x.restore(); };
  function frame(now) {
    if (!alive()) return;
    let t = (now - t0) / 1000; if (calm) t = Math.max(t, LOCK + .3);
    if (t > EXIT && (st.next)) return done();
    x.setTransform(d, 0, 0, d, 0, 0); x.globalCompositeOperation = 'source-over'; x.globalAlpha = 1;
    const LW = Math.min(w * .46, h * .34, 380), k = LW / S.w, LX = w / 2, LY = h * (h > w ? .41 : .37), R = Math.hypot(w, h);
    // the stage: graphite, a soft lift of light behind the hat
    x.fillStyle = '#09090b'; x.fillRect(0, 0, w, h);
    const lift = eo(cl(t / .9)), g1 = x.createRadialGradient(LX, LY, 0, LX, LY, R * .55);
    g1.addColorStop(0, 'rgba(62,60,64,' + lift + ')'); g1.addColorStop(.4, 'rgba(28,28,31,' + lift + ')'); g1.addColorStop(1, 'rgba(9,9,11,0)'); x.fillStyle = g1; x.fillRect(0, 0, w, h);
    const push = .965 + .035 * eo(cl(t / EXIT));   // a slow push in over the whole intro
    x.save(); x.translate(LX, LY); x.scale(k * push, k * push);
    // bloom: the metal's glow, rising as the pieces seat and peaking at the lock
    const bl = t < LOCK ? .1 * cl((t - LOCK + .5) / .5) : .1 + .28 * Math.exp(-(t - LOCK) * 3.5);
    if (bl > 0) { x.globalCompositeOperation = 'lighter'; x.globalAlpha = bl; x.drawImage(bloom, -cx - 64, -cy - 64); x.globalAlpha = 1; x.globalCompositeOperation = 'source-over'; }
    const sb = -1.1 + 2.4 * io(cl((t - SHINE) / .9));   // where the specular sweep is, in hat widths
    for (const p of P) {
      const u = cl((t - p.d) / FLY); if (u <= 0) continue; const e = io(u), al = cl(u / .35);
      if (u > .25 && u < .85) for (let j = 1; j <= 3; j++) { const v = io(cl(u - j * .03)); piece(p, at, p.mx + p.ox * (1 - v), p.my + p.oy * (1 - v), p.rot * (1 - v), .1 * al); }   // a touch of motion blur at speed
      piece(p, at, p.mx + p.ox * (1 - e), p.my + p.oy * (1 - e), p.rot * (1 - e), al);
      if (u >= 1 && !p.ht) p.ht = t;
      let gl = p.ht ? .35 * Math.max(0, 1 - (t - p.ht) / .25) : 0;   // a short catch of light as each piece seats
      const q = Math.abs((p.mx * .8 + p.my * .6) / S.w - sb); if (q < .2) gl = Math.max(gl, .2 * (1 - q / .2));
      if (gl > 0) { x.globalCompositeOperation = 'lighter'; piece(p, wat, p.mx, p.my, 0, gl); x.globalCompositeOperation = 'source-over'; }
    }
    if (t > LOCK) { const f = .22 * Math.max(0, 1 - (t - LOCK) / .45); if (f > 0) { x.globalCompositeOperation = 'lighter'; x.globalAlpha = f; x.drawImage(white, -cx, -cy); x.globalAlpha = 1; x.globalCompositeOperation = 'source-over'; } }
    if (t > SHINE && t < SHINE + .95) {   // one clean specular highlight across the metal, clipped to the hat
      const bx = (sb + .5) * S.w, b = band.getContext('2d'); b.globalCompositeOperation = 'copy'; b.drawImage(whole, 0, 0); b.globalCompositeOperation = 'source-in';
      const lg = b.createLinearGradient(bx - 70, -50, bx + 70, 50); lg.addColorStop(0, 'rgba(255,255,255,0)'); lg.addColorStop(.5, 'rgba(255,250,240,.6)'); lg.addColorStop(1, 'rgba(255,255,255,0)'); b.fillStyle = lg; b.fillRect(0, 0, S.w, S.h);
      x.globalCompositeOperation = 'lighter'; x.drawImage(band, -cx, -cy); x.globalCompositeOperation = 'source-over';
    }
    x.restore();
    // the name drops in letter by letter in brushed silver, a hairline draws out under it, then "presents"
    const sz = Math.min(LW * .2, 64), ty = LY + LW * S.h / S.w / 2 + sz * 1.45, u1 = cl((t - TEXT) / .9);
    if (u1 > 0) {
      x.font = '700 ' + sz + 'px Fredoka,system-ui,sans-serif'; x.textBaseline = 'middle'; x.textAlign = 'left';
      const sp = sz * .1, ws = [...NAME].map(ch => x.measureText(ch).width), tw = ws.reduce((a, b) => a + b, 0) + sp * (NAME.length - 1);
      const mg = x.createLinearGradient(0, ty - sz * .5, 0, ty + sz * .5); mg.addColorStop(0, '#ffffff'); mg.addColorStop(.45, '#d5d9de'); mg.addColorStop(.55, '#8f959d'); mg.addColorStop(1, '#eef0f2');
      let px = LX - tw / 2; [...NAME].forEach((ch, i) => { const u = cl((t - TEXT - i * .045) / .28); if (u > 0 && ch !== ' ') { const e = eo(u), s2 = 1 + (1 - e) * 1.4; x.save(); x.globalAlpha = u; x.translate(px + ws[i] / 2, ty); x.scale(s2, s2); x.lineWidth = sz * .1; x.lineJoin = 'round'; x.strokeStyle = '#141518'; x.strokeText(ch, -ws[i] / 2, 0); x.fillStyle = mg; x.fillText(ch, -ws[i] / 2, 0); x.restore(); } px += ws[i] + sp; });
      const u2 = eo(cl((t - TEXT - .4) / .7)), hw = (tw * .5 + sz) * u2; if (hw > 0) { const lg = x.createLinearGradient(LX - hw, 0, LX + hw, 0); lg.addColorStop(0, 'rgba(201,164,106,0)'); lg.addColorStop(.5, 'rgba(214,178,118,.9)'); lg.addColorStop(1, 'rgba(201,164,106,0)'); x.fillStyle = lg; x.fillRect(LX - hw, ty + sz * .82, hw * 2, 1); }
      const u3 = cl((t - TEXT - .65) / .6); if (u3 > 0) { const ps = sz * .38, word = 'PRESENTS', gap = ps * .7; x.font = '500 ' + ps + 'px Fredoka,system-ui,sans-serif'; const pw = [...word].map(ch => x.measureText(ch).width), tot = pw.reduce((a, b) => a + b, 0) + gap * (word.length - 1); let qx = LX - tot / 2; x.globalAlpha = u3; x.fillStyle = '#9da1a8'; [...word].forEach((ch, i) => { x.fillText(ch, qx, ty + sz * 1.5); qx += pw[i] + gap; }); x.globalAlpha = 1; }
    }
    // the game is still loading: the mark stays and a hairline fills under it
    const u4 = cl((t - EXIT) / .5); if (u4 > 0) { const bw = Math.min(LW * .8, 260), by = ty + sz * 2.6; x.globalAlpha = u4; x.fillStyle = 'rgba(255,255,255,.14)'; x.fillRect(LX - bw / 2, by, bw, 2); x.fillStyle = '#d6b276'; x.fillRect(LX - bw / 2, by, bw * part(), 2); x.globalAlpha = 1; }
    // vignette, film grain, and the fade up from black
    const vg = x.createRadialGradient(w / 2, h / 2, Math.min(w, h) * .3, w / 2, h / 2, R * .62); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, 'rgba(0,0,0,.6)'); x.fillStyle = vg; x.fillRect(0, 0, w, h);
    x.save(); x.globalAlpha = .07; x.translate(-(Math.random() * 128 | 0), -(Math.random() * 128 | 0)); x.fillStyle = grain; x.fillRect(0, 0, w + 128, h + 128); x.restore();
    if (t < .4) { x.globalAlpha = 1 - t / .4; x.fillStyle = '#000'; x.fillRect(0, 0, w, h); x.globalAlpha = 1; }
    requestAnimationFrame(frame);
  }
  const go = () => {
    whole = mk(S.w, S.h, o => P.forEach(p => o.drawImage(at, p.sx, p.sy, p.sw, p.sh, p.mx + cx - p.sw / 2, p.my + cy - p.sh / 2, p.sw, p.sh)));
    white = mk(S.w, S.h, o => { o.drawImage(whole, 0, 0); o.globalCompositeOperation = 'source-in'; o.fillStyle = '#fff'; o.fillRect(0, 0, S.w, S.h); }); band = mk(S.w, S.h, () => { });
    // bloom: a soft, warm-white blur of the hat. Canvas blur where the browser has it; otherwise shrink and grow back in small
    // steps, which blurs smoothly too.
    const BP = 64, warm = mk(S.w + BP * 2, S.h + BP * 2, o => { o.drawImage(whole, BP, BP); o.globalCompositeOperation = 'source-in'; o.fillStyle = '#ffe9cc'; o.fillRect(0, 0, o.canvas.width, o.canvas.height); });
    const probe = warm.getContext('2d'); probe.filter = 'blur(2px)';
    if (probe.filter === 'blur(2px)') { probe.filter = 'none'; bloom = mk(warm.width, warm.height, o => { o.filter = 'blur(26px)'; o.drawImage(warm, 0, 0); }); }
    else { let cur = warm; for (const f of [.5, .25, .125]) { const src = cur; cur = mk(Math.max(8, warm.width * f | 0), Math.max(8, warm.height * f | 0), o => { o.imageSmoothingQuality = 'high'; o.drawImage(src, 0, 0, o.canvas.width, o.canvas.height); }); } for (const f of [.25, .5, 1]) { const src = cur; cur = mk(warm.width * f | 0, warm.height * f | 0, o => { o.imageSmoothingQuality = 'high'; o.drawImage(src, 0, 0, o.canvas.width, o.canvas.height); }); } bloom = cur; }
    wat = mk(at.naturalWidth, at.naturalHeight, o => { o.drawImage(at, 0, 0); o.globalCompositeOperation = 'source-in'; o.fillStyle = '#fff'; o.fillRect(0, 0, at.naturalWidth, at.naturalHeight); });
    const n = mk(128, 128, o => { const im = o.createImageData(128, 128); for (let i = 0; i < im.data.length; i += 4) { const v = Math.random() * 255 | 0; im.data[i] = im.data[i + 1] = im.data[i + 2] = v; im.data[i + 3] = 255; } o.putImageData(im, 0, 0); }); grain = x.createPattern(n, 'repeat');
    t0 = performance.now(); requestAnimationFrame(frame);
  };
  
  at.onload = () => document.fonts.load('700 20px Fredoka').catch(() => {}).then(() => { if (alive()) go(); }); at.onerror = () => { const w8 = () => st.next ? done() : setTimeout(w8, 100); w8(); }; at.src = new URL('assets/brand_shards.webp', import.meta.url).href;
}
if (new URLSearchParams(location.search).has('nosplash')) { st.gone = true; box.remove(); end(); }
else { box.addEventListener('pointerdown', () => { if (st.next) out(); }); addEventListener('keydown', (e) => { if (!st.gone && st.next && (e.code === 'Space' || e.code === 'Enter')) out(); }); intro(() => !st.gone, out); }
