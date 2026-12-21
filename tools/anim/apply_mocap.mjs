// Put a tracked video performance onto a Rigby2D rig with Rigby2D's own solver (src/core/mocap.js).
// usage: node tools/anim/apply_mocap.mjs rig.rigby track.json out.rigby anim_name [mapping.json] [options.json]
//   mapping.json: bones that must NOT follow the actor, e.g. {"upperarm_r": null, "forearm_r": null, "hand_r": null}
//   options.json: e.g. {"rootMotion": false, "lockFeet": false, "scale": 1.2, "mirror": false}
import fs from 'fs';
import { rigby } from '../kitpaths.mjs';

const { loadProject } = await rigby('src/mcp/tools.js');
const { save } = await rigby('src/mcp/edits.js');
const { cleanTrack, unswap, solveMotion, restFrame, nearSide, facing } = await rigby('src/core/mocap.js');

const [rigFile, trackFile, outFile, name, mapFile, optFile] = process.argv.slice(2);
if (!name) { console.error('usage: node tools/anim/apply_mocap.mjs rig.rigby track.json out.rigby anim_name [mapping.json] [options.json]'); process.exit(2); }
const p = await loadProject(rigFile);
const track = JSON.parse(fs.readFileSync(trackFile, 'utf8'));
const opt = optFile ? JSON.parse(fs.readFileSync(optFile, 'utf8')) : {};
let clean = cleanTrack(track, { mirror: !!opt.mirror });
const sw = unswap(clean.frames); clean = { ...clean, frames: sw.frames };
const rest = restFrame(clean);
console.log(`track: ${clean.frames.length} frames @ ${clean.fps}, actor ${Math.round(clean.size)} px tall, rest frame ${rest}, near ${nearSide(clean)}, facing ${facing(clean, rest)}, swaps fixed ${sw.swapped}`);
const mapping = mapFile ? JSON.parse(fs.readFileSync(mapFile, 'utf8')) : {};
const { animation, report } = solveMotion(clean, p.doc, { name, replace: true, mapping, ...opt });
console.log(`animation '${animation.name}': ${report.frames} frames, keys kept ${report.keys.kept} of ${report.keys.dense}`);
console.log('mapped:', JSON.stringify(report.mapped));
const ws = { writable: async (o) => o, existing: async (o) => o };
console.log('saved', await save(ws, p, { output: outFile, overwrite: true }));
