// Run the Rigby2D command line from the kit, with the editor set up for GPU renders.
// usage: node tools/rigby.mjs <command> [args]   e.g. node tools/rigby.mjs autorig char.psd --dry-run
import { spawnSync } from 'child_process';
import fs from 'fs';
import path from 'path';
import { kitPath } from './kitpaths.mjs';

const src = kitPath('rigby2d');
const cli = path.join(src, 'bin', 'rigby.js');
if (!fs.existsSync(cli)) { console.error(`Rigby2D CLI not found at ${cli}. Run setup.ps1 first.`); process.exit(2); }
const env = { ...process.env };
const editor = kitPath('editor');
if (editor && fs.existsSync(editor) && !env.RIGBY2D_APP) env.RIGBY2D_APP = editor;
const r = spawnSync(process.execPath, [cli, ...process.argv.slice(2)], { stdio: 'inherit', env });
process.exit(r.status ?? 1);
