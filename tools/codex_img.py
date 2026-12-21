"""Generate images through the Codex CLI (headless, signed in with your ChatGPT account).

Studio rule: every image session uses a lot of your ChatGPT allowance. One roll by default, at most
max_rolls (kit.json, default 2), run one after another (never in parallel), and only one codex_img run at a
time on this PC (lock file). Write the brief carefully so one roll is enough; review it before asking for another.

usage:
  python tools/codex_img.py --brief brief.txt --out work/art/hero_v1 \
      --ref work/ref/hero_sheet.png "character sheet: identity, outfit, colours" \
      --ref other.png "angle and rig-sheet layout only" [--rolls 1] [--timeout 900] [--no-rule]

The style rule (style_rule in kit.json, library/style-rule.txt by default: flat 2D art, no lighting) is added to
the end of every brief. Edit that file to change your house style, or pass --no-rule for one run.

Each roll is its own `codex exec` session with the reference images attached (-i). The brief is the
art prompt; each --ref takes a path and a short note saying what that reference is for, so the model
uses it the way an artist would (identity vs. angle vs. finish). Results are saved as
<out>_<k>.png (k = a, b). A roll that fails is reported and the others still finish.
Needs Node and `npm i -g @openai/codex`, signed in (`codex login`; check with `codex login status`).
Set CODEX_IMG_MODEL to pick a model if the CLI's default is unknown.
"""
import argparse, os, shutil, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kitpaths import path as kit_path, settings as kit_settings

GEN = os.path.expanduser('~/.codex/generated_images')
MAX_ROLLS = int(kit_settings().get('max_rolls', 2))   # image sessions use a lot of your allowance
LOCK = os.path.expanduser('~/.codex/codex_img.lock')
RULE = kit_path('style_rule')                          # added to the end of every brief


def find_codex():
    if kit_settings().get('node_dir'):                  # Node folder when it is not on PATH
        os.environ['PATH'] = kit_path('node_dir') + os.pathsep + os.environ.get('PATH', '')
    exe = shutil.which('codex.cmd') or shutil.which('codex')
    if not exe:
        sys.exit('codex CLI not found: npm i -g @openai/codex, then codex login')
    return exe


def task_text(brief, refs, out_png):
    lines = ['Generate exactly ONE image with your image generation tool from the art brief below.',
             'The attached images are references, in this order:']
    for i, (path, note) in enumerate(refs, 1):
        lines.append(f'  image {i} = {os.path.basename(path)}: {note}')
    lines += ['Use each reference only for what its note says.',
              'Do not write code and do not change any file except saving the result.',
              f'When the image is generated, copy the generated PNG to {out_png} (overwrite if it exists), then reply with only that path.',
              '', 'ART BRIEF:', brief.strip()]
    return '\n'.join(lines)


def roll(codex, brief, refs, out_png, cwd, timeout):
    t0 = time.time()
    cmd = [codex, 'exec', '-C', cwd, '-s', 'workspace-write', '--skip-git-repo-check']
    if os.environ.get('CODEX_IMG_MODEL'):  # the desktop app's default model may be unknown to this CLI
        cmd += ['-m', os.environ['CODEX_IMG_MODEL']]
    for p, _ in refs:
        cmd += ['-i', os.path.abspath(p)]
    cmd.append('-')  # prompt via stdin: a multi-line argv breaks through codex.cmd on Windows
    try:
        r = subprocess.run(cmd, input=task_text(brief, refs, out_png), capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=timeout)
    except subprocess.TimeoutExpired:
        return out_png, False, 'timeout'
    if os.path.exists(out_png) and os.path.getmtime(out_png) >= t0:
        return out_png, True, f'{time.time() - t0:.0f}s'
    # fallback: newest image Codex wrote after this roll started, from THIS roll's own session only (several rolls run at
    # once, so the newest file on disk can belong to another roll; codex prints 'session id: <uuid>')
    import re
    m = re.search(r'session id:\s*([0-9a-f-]{36})', (r.stdout or '') + (r.stderr or ''))
    if not m:
        return out_png, False, 'no saved file and no session id: ' + (r.stdout[-300:] + r.stderr[-300:]).strip()
    newest = None
    for root, _, files in os.walk(os.path.join(GEN, m.group(1))):
        for f in files:
            fp = os.path.join(root, f)
            if f.lower().endswith('.png') and os.path.getmtime(fp) >= t0 and (not newest or os.path.getmtime(fp) > os.path.getmtime(newest)):
                newest = fp
    if newest:
        shutil.copy(newest, out_png)
        return out_png, True, f'{time.time() - t0:.0f}s (copied from generated_images)'
    return out_png, False, (r.stdout[-600:] + r.stderr[-600:]).strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--brief', required=True, help='text file with the art prompt')
    ap.add_argument('--out', required=True, help='output path without extension; rolls add _a, _b, ...')
    ap.add_argument('--ref', nargs=2, action='append', default=[], metavar=('PATH', 'NOTE'))
    ap.add_argument('--rolls', type=int, default=1)
    ap.add_argument('--timeout', type=int, default=900)
    ap.add_argument('--no-rule', action='store_true', help='leave out the style rule for this run')
    a = ap.parse_args()
    if not 1 <= a.rolls <= MAX_ROLLS:
        sys.exit(f'at most {MAX_ROLLS} rolls per run (asked {a.rolls}); change max_rolls in kit.json if you really need more')
    if os.path.exists(LOCK) and time.time() - os.path.getmtime(LOCK) < 30 * 60:
        sys.exit(f'another codex_img run is going ({LOCK}); one image run at a time (delete the file if that run crashed)')
    open(LOCK, 'w').write(str(os.getpid()))
    try:
        run(a)
    finally:
        if os.path.exists(LOCK): os.remove(LOCK)


def run(a):
    codex = find_codex()
    brief = open(a.brief, encoding='utf-8').read()
    if not a.no_rule and RULE and os.path.exists(RULE):
        brief = brief.rstrip() + '\n\n' + open(RULE, encoding='utf-8').read()
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    cwd = os.path.dirname(os.path.abspath(a.out))
    outs = [os.path.abspath(f'{a.out}_{chr(97 + k)}.png') for k in range(a.rolls)]
    for o in outs:                                   # one after another: never parallel sessions
        out, ok, info = roll(codex, brief, a.ref, o, cwd, a.timeout)
        print(('OK   ' if ok else 'FAIL ') + out + '  ' + info, flush=True)


if __name__ == '__main__':
    main()
