// Music that leaves its loop. The song is cut into parts of whole bars; this file decides which part plays next and when.
//   calm parts take turns (never the same one twice in a row), a "rest" part gives the ear a break now and then,
//   a real win jumps on the next beat into lift -> hot, stays while wins keep coming, and comes back through cool.
// Only a win that has already landed on screen, above the price paid, may call win(). Never call it early, never call it for a tease.
//
// const form = makeForm({ ctx, out: musicBus, song: { bpm: 120, parts: {
//   a: { kind: 'calm', bars: 16, buffer }, b: {...}, c: {...}, rest: { kind: 'rest', bars: 8, buffer },
//   lift: { kind: 'lift', bars: 1, buffer }, hot: { kind: 'hot', bars: 8, buffer }, hot2: {...}, cool: { kind: 'cool', bars: 4, buffer } } } });
// form.start(); const at = form.win(); // at = the moment the lift begins (audio clock): place the amount's slam on it. form.stop();
// A buffer may be longer than its bars: what is left rings on over the next part, so the change has no hole. Parts share tempo and key.

/** The order of parts, without any sound: easy to test. rnd: () => 0..1 */
export function makeOrder(song, rnd = Math.random) {
  const of = (kind) => Object.keys(song.parts).filter((n) => song.parts[n].kind === kind), pick = (list, not) => { const l = list.length > 1 ? list.filter((n) => n !== not) : list; return l[Math.floor(rnd() * l.length)]; };
  const calm = of('calm'), rest = of('rest'), lift = of('lift'), hot = of('hot'), cool = of('cool'), every = song.restEvery ?? 4;
  if (!calm.length) throw Error('a song needs at least one calm part');
  let last = null, lastHot = null, since = 0, heat = 0;      // heat: how many hot parts are still owed
  return {
    get hot() { return heat > 0; },
    back(n) { if (song.parts[n].kind === 'rest') since = every; },      // a part that was lined up but never heard: a missed rest is still owed
    win(parts = song.hotParts ?? 2) { heat = Math.max(heat, hot.length ? parts : 0); },
    next(from) {      // from: the part that just ended (null at the start), jump: a win cuts in
      const kind = from && song.parts[from].kind;
      if (heat > 0) {
        if (kind !== 'lift' && kind !== 'hot' && lift.length) return pick(lift);
        heat--; return lastHot = pick(hot, lastHot);
      }
      if (kind === 'hot' && cool.length) return pick(cool);
      if (rest.length && since >= every) { since = 0; return pick(rest); }
      since++; return last = pick(calm, last);
    },
  };
}

export function makeForm({ ctx, out, song, rnd, ahead = 0.35, cut = 0.02, onPart = () => {} }) {
  const beat = 60 / song.bpm, len = (n) => song.parts[n].bars * (song.beats ?? 4) * beat, order = makeOrder(song, rnd);
  let now = null, queued = null, timer = 0;      // now, queued: { n, t, s, g }
  const put = (n, t) => {
    const s = ctx.createBufferSource(), g = ctx.createGain(); s.buffer = song.parts[n].buffer; g.gain.setValueAtTime(1, t); s.connect(g); g.connect(out); s.start(t); onPart(n, t); return { n, t, s, g };
  };
  const drop = (p, t) => { p.g.gain.cancelScheduledValues(t); p.g.gain.setValueAtTime(1, t); p.g.gain.linearRampToValueAtTime(0, t + cut); p.s.stop(t + cut + 0.01); };
  const end = (p) => p.t + len(p.n);
  function tick() {
    if (queued && ctx.currentTime >= queued.t) { now = queued; queued = null; }
    if (now && !queued && end(now) - ctx.currentTime < ahead) queued = put(order.next(now.n), Math.max(end(now), ctx.currentTime + 0.01));
  }
  return {
    tick,      // called by the timer; tests call it themselves
    get part() { return now && now.n; },
    start(at = ctx.currentTime + 0.05) { if (now) return; now = put(order.next(null), at); timer = setInterval(tick, 100); },
    /** returns the moment the music changes, or null if it is already hot (it then simply stays hot for longer) */
    win(parts) {
      if (!now) return null; tick(); const kind = song.parts[now.n].kind; order.win(parts); if (!order.hot) return null;
      if (kind === 'hot' || kind === 'lift') {      // already up there: only take back a "cool" that was lined up
        if (queued && song.parts[queued.n].kind === 'cool') { const t = queued.t; queued.s.stop(0); queued = put(order.next(now.n), t); } return null;
      }
      const reach = (p) => p.t + Math.max(0, Math.ceil((ctx.currentTime + 0.03 - p.t) / beat - 1e-6)) * beat;      // the next beat that can still be reached
      let t = reach(now); if (t > end(now) + 1e-6 && queued) { now = queued; queued = null; t = Math.max(reach(now), now.t + beat); }      // the part is all but over: let the next one begin, jump on its second beat
      if (queued) { queued.s.stop(0); order.back(queued.n); queued = null; } drop(now, t); queued = put(order.next(now.n), t); return t;
    },
    stop(fade = 0.4) { clearInterval(timer); const t = ctx.currentTime; for (const p of [now, queued]) if (p) { p.g.gain.cancelScheduledValues(t); p.g.gain.setTargetAtTime(0, t, fade / 3); p.s.stop(t + fade * 1.5); } now = queued = null; },
  };
}
