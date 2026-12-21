// Kit settings for the Node tools: kit.json in the kit folder (relative paths are read from the kit folder).
import fs from 'fs';
import path from 'path';
import { fileURLToPath, pathToFileURL } from 'url';

export const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');

export function settings() {
  for (const n of ['kit.json', 'kit.example.json']) {
    const p = path.join(ROOT, n);
    if (fs.existsSync(p)) return JSON.parse(fs.readFileSync(p, 'utf8'));
  }
  return {};
}

export function kitPath(key) {
  const v = settings()[key];
  if (!v) return null;
  return path.isAbsolute(v) ? v : path.resolve(ROOT, v);
}

// Import a module from the Rigby2D source folder, e.g. await rigby('src/core/mocap.js')
export async function rigby(rel) {
  const base = kitPath('rigby2d');
  const file = path.join(base, rel);
  if (!fs.existsSync(file)) throw new Error(`Rigby2D source not found at ${base} (run setup.ps1, or fix "rigby2d" in kit.json)`);
  return import(pathToFileURL(file).href);
}
