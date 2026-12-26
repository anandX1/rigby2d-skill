// node music_form.test.mjs : plays 200 made-up sessions on a pretend clock and checks every rule of music_form.mjs
import { makeForm } from './music_form.mjs';
let bad = 0, checks = 0; const ok = (c, what) => { checks++; if (!c && bad++ < 12) console.log('WRONG:', what); };
const seed = (a) => () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
const P = (kind, bars) => ({ kind, bars, buffer: {} }), KIND = { a: 'calm', b: 'calm', c: 'calm', rest: 'rest', lift: 'lift', hot: 'hot', hot2: 'hot', cool: 'cool' };
let calmRuns = 0, wins = 0;
for (let run = 0; run < 200; run++) {
  const rnd = seed(run + 1), bpm = [90, 116, 120, 128, 140][run % 5], beat = 60 / bpm, plays = [];
  const ctx = { currentTime: 0, createGain: () => ({ connect() {}, gain: { setValueAtTime() {}, cancelScheduledValues() {}, linearRampToValueAtTime(v, t) { this.zero = t; }, setTargetAtTime() {} } }),
    createBufferSource() { const s = { connect() {}, start(t) { this.t = t; plays.push(this); }, stop(t) { this.end = t; } }; return s; } };
  const parts = { a: P('calm', 16), b: P('calm', 16), c: P('calm', 8), rest: P('rest', 8), lift: P('lift', 1), hot: P('hot', 8), hot2: P('hot', 8), cool: P('cool', 4) }, names = [];
  const form = makeForm({ ctx, out: {}, rnd, song: { bpm, parts }, onPart: (n, t) => names.push([n, t]) }); form.start(0.05);
  let nextWin = 5 + rnd() * 60; const hits = [];
  for (ctx.currentTime = 0; ctx.currentTime < 600; ctx.currentTime += 0.1) {
    form.tick();
    if (ctx.currentTime >= nextWin) { const was = form.part, t = form.win(); wins++; hits.push(ctx.currentTime); if (t !== null) { ok(t - ctx.currentTime >= 0 && t - ctx.currentTime <= beat + 0.031, `win answered after ${t - ctx.currentTime}s`); ok(!['hot', 'hot2', 'lift'].includes(was), 'a win inside the hot part started it again'); } nextWin += rnd() < 0.3 ? 2 + rnd() * 8 : 20 + rnd() * 90; }
  }
  form.stop();
  // what was really heard: parts that were taken back before they started do not count
  const heard = plays.map((s, i) => ({ n: names[i][0], t: names[i][1], end: s.end })).filter((p) => p.t < 595 && !(p.end !== undefined && p.end <= p.t)).sort((x, y) => x.t - y.t);
  for (let i = 1; i < heard.length; i++) {
    const p = heard[i - 1], q = heard[i], full = p.t + parts[p.n].bars * 4 * beat, k = KIND[p.n], m = KIND[q.n], jumped = p.end !== undefined && p.end < full - 1e-6;
    ok(jumped ? Math.abs(p.end - 0.03 - q.t) < 1e-6 : Math.abs(full - q.t) < 0.02, `hole or overlap between ${p.n} and ${q.n}: ${full} / ${q.t}`);
    ok(!(k === 'calm' && m === 'calm' && p.n === q.n), 'the same calm part twice in a row');
    ok(!(m === 'hot' && k !== 'lift' && k !== 'hot'), `hot without a lift after ${p.n}`); ok(!(k === 'hot' && m !== 'hot' && m !== 'cool'), `hot fell straight to ${q.n}`);
    if (m === 'lift') ok(hits.some((h) => q.t - h >= -1e-6 && q.t - h < beat + 0.14), 'the music got hot without a win'); if (k === 'calm') calmRuns++;
    ok(!jumped || Math.abs((q.t - p.t) / beat - Math.round((q.t - p.t) / beat)) < 1e-6, 'a jump off the beat');
  }
  if (heard.filter((p) => KIND[p.n] === 'calm').length > 5) ok(heard.some((p) => p.n === 'rest'), 'no rest after five calm parts');
}
console.log(`${checks} checks over 200 sessions of 10 minutes, ${wins} wins, ${bad} wrong`); process.exit(bad ? 1 : 0);
