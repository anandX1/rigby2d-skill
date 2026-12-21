"""Move templates for Rigby2D (run inside Rigby2D's Python: `rigby call run_script --script_file`).

Templates give a move its TIMING STRUCTURE (antic, snap, overshoot, settle, hold). The poses come from us,
chosen per character and per move: templates never invent motion from formulas.

A pose is {bone: {channel: value}}; channels as in Rigby2D keys, relative to the setup pose:
  'rotate': degrees, 'translate': (x, y), 'scale': (x, y). IK targets are bones too: key them, not the arm bones.

Use: concatenate this file with a move script, or paste it in the editor's script window:
    exec(open(...).read())   # not available in the sandbox; build_move.py concatenates instead
"""
import rigby

FPS = 30


def fr(n):
    """Frames to seconds."""
    return n / FPS


def key_pose(anim, t, pose, curve='ease_in_out'):
    for b, chans in pose.items():
        bone = rigby.bone(b)
        for ch, v in chans.items():
            bone.key(ch, v, time=t, animation=anim, curve=curve)


def merge(*poses):
    """Later poses win per bone and channel."""
    out = {}
    for p in poses:
        for b, chans in p.items():
            out.setdefault(b, {}).update(chans)
    return out


def blend(a, b, k):
    """A breakdown k of the way from pose a to pose b (k may be >1 for an overshoot)."""
    out = {}
    for bone in set(a) | set(b):
        ca, cb = a.get(bone, {}), b.get(bone, {})
        for ch in set(ca) | set(cb):
            zero = 0 if ch == 'rotate' else ((1, 1) if ch == 'scale' else (0, 0))
            va, vb = ca.get(ch, zero), cb.get(ch, zero)
            if isinstance(va, tuple):
                v = tuple(x + (y - x) * k for x, y in zip(va, vb))
            else:
                v = va + (vb - va) * k
            out.setdefault(bone, {})[ch] = v
    return out


def sequence(anim, beats, start=0.0):
    """beats: [(pose, frames_until_next, curve)]. Returns the time after the last beat."""
    t = start
    for pose, frames, curve in beats:
        key_pose(anim, t, pose, curve)
        t += fr(frames)
    return t


# ---- the templates -------------------------------------------------------------------------------------------

def antic_hit_settle(anim, start, home, antic, hit, antic_f=7, snap_f=3, over=0.12, over_f=3, settle_f=6, hold_f=10,
                     back_f=8, end_home=True):
    """Classic action: home -> antic (opposite) -> snap to hit -> overshoot -> settle -> hold -> home."""
    beats = [(home, antic_f, 'ease_in_out'), (antic, snap_f, 'ease_in'),
             (blend(home, hit, 1 + over), over_f, 'ease_out'), (hit, settle_f + hold_f, 'ease_in_out')]
    if end_home:
        beats.append((hit, back_f, 'ease_in_out'))
    t = sequence(anim, beats, start)
    if end_home:
        key_pose(anim, t, home)
    return t


def squash(hip, x=1.08, y=0.92):
    return {hip: {'scale': (x, y)}}


def stretch(hip, x=0.94, y=1.08):
    return {hip: {'scale': (x, y)}}


def hop(anim, start, home, crouch, air, hip='hip', height=60, crouch_f=5, launch_f=3, air_f=8, land_f=2, wobble_f=6):
    """Crouch (squash) -> launch (stretch) -> air -> land (squash) -> wobble -> home. Feet stay planted by IK unless
    the air pose moves the foot targets."""
    up = merge(air, stretch(hip), {hip: {'translate': (0, height)}})
    land = merge(crouch, squash(hip, 1.1, 0.9))
    beats = [(home, crouch_f, 'ease_in_out'), (merge(crouch, squash(hip)), launch_f, 'ease_in'),
             (up, air_f, 'ease_out'), (merge(air, {hip: {'translate': (0, height * 0.6)}}), land_f, 'ease_in'),
             (land, 3, 'ease_out'), (merge(home, squash(hip, 0.97, 1.03)), wobble_f, 'ease_in_out')]
    t = sequence(anim, beats, start)
    key_pose(anim, t, home)
    return t


def slam(anim, start, home, lift, impact, hip='hip', event=None, lift_f=8, hang_f=3, down_f=2, recoil_f=6, hold_f=8):
    """Lift (stretch) -> hang -> down fast -> impact squash (+ event) -> recoil -> hold -> home."""
    beats = [(home, lift_f, 'ease_out'), (merge(lift, stretch(hip)), hang_f, 'ease_in_out'),
             (lift, down_f, 'ease_in'), (merge(impact, squash(hip, 1.12, 0.88)), 2, 'ease_out'),
             (impact, recoil_f, 'ease_in_out'), (impact, hold_f, 'ease_in_out')]
    t_impact = start + fr(lift_f + hang_f + down_f)
    t = sequence(anim, beats, start)
    key_pose(anim, t, home)
    if event:
        rigby.event(event).key(time=t_impact, animation=anim)
    return t + fr(8)


def take(anim, start, home, look, snap, look_f=4, hold_f=6, snap_f=3, hold2_f=10):
    """Double take: look -> hold -> snap back with a pop -> hold -> home."""
    t = sequence(anim, [(home, look_f, 'ease_in_out'), (look, hold_f, 'ease_in_out'), (look, snap_f, 'ease_in'),
                        (blend(look, snap, 1.15), 2, 'ease_out'), (snap, hold2_f, 'ease_in_out')], start)
    key_pose(anim, t + fr(8), home)
    return t + fr(8)


def breath(anim, bones_scale, dur=3.6, peak=0.45):
    """Loop-safe breath: each bone scales to its (x, y) at `peak` of the loop and back. bones_scale {bone: (x, y)}."""
    for b, s in bones_scale.items():
        bone = rigby.bone(b)
        bone.key('scale', (1, 1), time=0, animation=anim, curve='ease_in_out')
        bone.key('scale', s, time=dur * peak, animation=anim, curve='ease_in_out')
        bone.key('scale', (1, 1), time=dur, animation=anim, curve='ease_in_out')


def swap(anim, slot, frames):
    """Stepped image swaps: frames [(time_s, attachment or None)]."""
    s = rigby.slot(slot)
    for t, name in frames:
        s.key_attachment(name, time=t, animation=anim)


def blink_slow(anim, start, lid_slot, half, closed, open_):
    """Bun's lazy blink: half -> closed -> hold -> half -> open."""
    swap(anim, lid_slot, [(start, half), (start + fr(2), closed), (start + fr(7), half), (start + fr(10), open_)])
    return start + fr(10)
