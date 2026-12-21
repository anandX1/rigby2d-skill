// The animator's pass on top of captured motion: push chosen bones bigger (cartoon), and layer a
// body beat (breath + slump) on bones the capture leaves still. Keys stay editable curves.
// usage: node tools/anim/push.mjs in.rigby out.rigby anim push.json   (example: tools/anim/examples/push.json)
// push.json: { "push": { "head": 1.8 }, "layer": { "hip": { "scale": [[t, sx, sy], ...] , "rotate": [[t, deg], ...] } } }
import fs from 'fs';
import { rigby } from '../kitpaths.mjs';

const { loadProject } = await rigby('src/mcp/tools.js');
const { save } = await rigby('src/mcp/edits.js');
const { EASE_IN_OUT } = await rigby('src/core/curve.js');

const [inF, outF, anim, cfgF] = process.argv.slice(2);
if (!cfgF) { console.error('usage: node tools/anim/push.mjs in.rigby out.rigby anim push.json'); process.exit(2); }
if (!fs.existsSync(inF)) { console.error('no such file: ' + inF); process.exit(2); }
const cfg = JSON.parse(fs.readFileSync(cfgF, 'utf8'));
const p = await loadProject(inF);
const A = p.doc.animations.find((a) => a.name === anim);
if (!A) { console.error(`no animation '${anim}' in ${inF}`); process.exit(1); }
const boneIx = (n) => { const i = p.doc.bones.findIndex((b) => b.name === n); if (i < 0) throw new Error('no bone ' + n); return i; };
const tl = (i) => {
  let t = A.bones.find((x) => x.bone === i);
  if (!t) { t = { bone: i, rotate: [], translate: [], scale: [], shear: [], translateX: [], translateY: [], scaleX: [], scaleY: [], shearX: [], shearY: [], inherit: [] }; A.bones.push(t); }
  return t;
};
for (const [name, k] of Object.entries(cfg.push ?? {})) {
  const t = tl(boneIx(name));
  if (!t.rotate.length) continue;
  const pivot = t.rotate[0].value;           // the loop's first pose stays put
  for (const key of t.rotate) key.value = pivot + k * (key.value - pivot);
  console.log(`pushed ${name} x${k} (${t.rotate.length} keys)`);
}
for (const [name, ch] of Object.entries(cfg.layer ?? {})) {
  const t = tl(boneIx(name));
  if (ch.scale) t.scale = ch.scale.map(([time, x, y]) => ({ time, value: [x, y], curve: EASE_IN_OUT }));
  if (ch.rotate) t.rotate = ch.rotate.map(([time, value]) => ({ time, value, curve: EASE_IN_OUT }));
  if (ch.translate) t.translate = ch.translate.map(([time, x, y]) => ({ time, value: [x, y], curve: EASE_IN_OUT }));
  console.log(`layered ${name}: ${Object.keys(ch).join(', ')}`);
}
// "closeLoop": seconds. The actor never ends exactly where he started, so every bone timeline eases
// back to its first key over the last N seconds (keys inside that window are dropped).
if (cfg.closeLoop) {
  const D = A.duration, from = D - cfg.closeLoop;
  for (const t of A.bones) for (const ch of ['rotate', 'translate', 'scale']) {
    const k = t[ch];
    if (k.length < 2) continue;
    const kept = k.filter((x) => x.time <= from + 1e-6);
    const first = k[0];
    kept[kept.length - 1].curve = EASE_IN_OUT;
    kept.push({ ...first, time: D, curve: 'linear', value: Array.isArray(first.value) ? [...first.value] : first.value });
    t[ch] = kept;
  }
  console.log(`closed the loop over the last ${cfg.closeLoop}s`);
}
const ws = { writable: async (o) => o, existing: async (o) => o };
console.log('saved', await save(ws, p, { output: outF, overwrite: true }));
