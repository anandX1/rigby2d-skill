"""Kit settings: kit.json in the kit folder (setup.ps1 writes it; kit.example.json shows the keys).
Relative paths are read from the kit folder, so the kit works wherever it is unpacked."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def settings():
    for name in ('kit.json', 'kit.example.json'):
        p = os.path.join(ROOT, name)
        if os.path.exists(p):
            return json.load(open(p, encoding='utf-8'))
    return {}


def path(key):
    v = settings().get(key)
    if not v:
        return None
    v = os.path.expandvars(os.path.expanduser(v))
    return v if os.path.isabs(v) else os.path.normpath(os.path.join(ROOT, v))
