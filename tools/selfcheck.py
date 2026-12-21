"""Check that the kit is ready: python tools/selfcheck.py"""
import os, shutil, subprocess, sys
os.environ.setdefault('GLOG_minloglevel', '2'); os.environ.setdefault('TF_CPP_MIN_LOG_LEVEL', '3')   # quiet MediaPipe's start-up log
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kitpaths import path, settings

bad = 0
def check(ok, what, fix=''):
    global bad
    print(('   ok  ' if ok else '   !!  ') + what + ('' if ok else f'  ->  {fix}'))
    bad += not ok

rig = path('rigby2d')
check(rig and os.path.exists(os.path.join(rig, 'bin', 'rigby.js')), f'Rigby2D source: {rig}', 'run setup.ps1')
for mod in ('sharp', 'ag-psd'):
    check(rig and os.path.isdir(os.path.join(rig, 'node_modules', mod)), f'Rigby2D package {mod}', 'npm install in the Rigby2D folder')
ed = path('editor')
check(ed and os.path.exists(ed), f'Rigby2D editor: {ed}', 'run setup.ps1 (or renders need: npx playwright install chromium)')
model = path('pose_model')
check(model and os.path.exists(model), f'pose model: {model}', 'run setup.ps1')
try:
    import cv2, mediapipe as mp
    from mediapipe.tasks.python import vision, BaseOptions
    vision.PoseLandmarker.create_from_options(vision.PoseLandmarkerOptions(base_options=BaseOptions(model_asset_path=model))).close()
    check(True, f'MediaPipe {mp.__version__} loads the tracker')
except Exception as e:
    check(False, f'MediaPipe tracker: {e}', 'pip install -r requirements.txt inside .venv')
rule = path('style_rule')
check(rule and os.path.exists(rule), f'style rule: {rule}', 'fix style_rule in kit.json')
codex = shutil.which('codex.cmd') or shutil.which('codex')
if codex:
    r = subprocess.run([codex, 'login', 'status'], capture_output=True, text=True)
    out = (r.stdout + r.stderr).strip().splitlines()
    check(r.returncode == 0, 'Codex CLI: ' + (out[-1] if out else 'installed'), 'codex login')
else:
    check(False, 'Codex CLI (image tool)', 'npm install -g @openai/codex, then codex login')
print('\nall good' if not bad else f'\n{bad} thing(s) to fix')
sys.exit(1 if bad else 0)
