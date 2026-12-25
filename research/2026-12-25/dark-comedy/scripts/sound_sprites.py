"""Names of the sounds inside one-file games: reads the sprite map the demo loaded (name -> start, length in ms)."""
import json, glob, re, os
def spritemap(D):
    out = {}
    for f in glob.glob(D + '/_log/*.map.json'):
        try: j = json.load(open(f, encoding='utf8'))
        except Exception: continue
        st = [j]
        while st:
            q = st.pop()
            if isinstance(q, dict):
                for k, v in q.items():
                    if k in ('sprite', 'spritemap') and isinstance(v, dict) and v:
                        for n, z in v.items():
                            if isinstance(z, list) and len(z) >= 2 and all(isinstance(a, (int, float)) for a in z[:2]): out[n] = (z[0] / 1000, z[1] / 1000)
                            elif isinstance(z, dict) and 'start' in z and 'end' in z: out[n] = (z['start'], z['end'] - z['start'])
                    elif isinstance(v, (dict, list)): st.append(v)
            elif isinstance(q, list): st += [v for v in q if isinstance(v, (dict, list))][:200]
    return out
