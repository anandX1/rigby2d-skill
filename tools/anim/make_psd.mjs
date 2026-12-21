// Pack full-canvas part PNGs into one layered PSD that Rigby2D AutoRig can read.
// usage: node tools/anim/make_psd.mjs layers.json out.psd      (example: tools/anim/examples/layers.json)
// layers.json: {"folder": "parts", "layers": [["tail.png", "tail"], ["body.png", "body"], ...]}
//   - layers go bottom (back) to top (front);
//   - every PNG has the same canvas size (the size of the master), parts drawn where they sit on it;
//   - layer names use AutoRig's part words: body, head, arm_r, upperarm_l, forearm_l, hand_r, ear_l, tail, brow_l, pupil_l, mouth.
//   - "folder" is read from the folder of layers.json when it is not absolute.
import { createRequire } from 'module';
import fs from 'fs';
import path from 'path';
import { kitPath } from '../kitpaths.mjs';

const [cfgF, outF] = process.argv.slice(2);
if (!cfgF || !outF) { console.error('usage: node tools/anim/make_psd.mjs layers.json out.psd'); process.exit(2); }
const require = createRequire(path.join(kitPath('rigby2d'), 'package.json'));   // sharp + ag-psd come with Rigby2D
const sharp = require('sharp');
const { writePsdBuffer } = require('ag-psd');

const cfg = JSON.parse(fs.readFileSync(cfgF, 'utf8'));
const dir = path.resolve(path.dirname(path.resolve(cfgF)), cfg.folder ?? '.');
let W = 0, H = 0;
const children = [];
for (const [f, name] of cfg.layers) {
  const { data, info } = await sharp(path.join(dir, f)).ensureAlpha().raw().toBuffer({ resolveWithObject: true });
  if (!W) { W = info.width; H = info.height; }
  if (info.width !== W || info.height !== H) throw new Error(`${f} is ${info.width}x${info.height}, the first layer is ${W}x${H}: all parts need the same canvas`);
  // trim to the opaque box so the PSD layer sits exactly where it was drawn
  let x0 = W, y0 = H, x1 = -1, y1 = -1;
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) if (data[(y * W + x) * 4 + 3] > 0) {
    if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y;
  }
  if (x1 < 0) { console.log(name.padEnd(16), f, 'EMPTY, skipped'); continue; }
  const w = x1 - x0 + 1, h = y1 - y0 + 1, out = new Uint8ClampedArray(w * h * 4);
  for (let y = 0; y < h; y++) out.set(data.subarray(((y + y0) * W + x0) * 4, ((y + y0) * W + x0 + w) * 4), y * w * 4);
  children.push({ name, left: x0, top: y0, right: x0 + w, bottom: y0 + h, imageData: { width: w, height: h, data: out } });
  console.log(name.padEnd(16), f, `${w}x${h} @ ${x0},${y0}`);
}
fs.writeFileSync(outF, writePsdBuffer({ width: W, height: H, children }, { generateThumbnail: false, noBackground: true }));
console.log(`wrote ${outF} (${children.length} layers, ${W}x${H})`);
