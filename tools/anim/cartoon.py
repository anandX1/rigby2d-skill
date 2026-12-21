"""Pose-to-pose cartoon timing (library/mascot/CARTOON-ANIMATION-RULES.md).

The animator gives the EXTREMES (time of arrival + value) per channel. The rules then add:
- anticipation: a move the opposite way before each action;
- a fast snap into the pose, accelerating;
- an overshoot past the extreme, settling back with one small bounce;
- holds between them.
The motion is never a formula. A Track is a channel's keys, evaluated like an animator's curve.

    from cartoon import Track
    head = Track([(0, 0), (0.35, 8), (0.5, -12, dict(over=0.25)), (2.0, -12, dict(ease='smooth')), (2.6, 0)])
    head(t) -> degrees

Key options (defaults = Track(...) arguments):
- ease: 'snap' (rules), 'smooth' (slow ease in-out from the previous key: holds, drifts) or 'linear' (spins, flights);
- antic: anticipation size as a fraction of the move (0.25; 0 when the previous key already is the wind-up);
- a_t: anticipation time (s);
- snap: snap time (s);
- over: overshoot fraction (0.15);
- settle: settle time (s).
A key that comes before the previous settle has finished cuts that settle, and starts from wherever the curve is.
Values may be numbers or tuples (x, y); tuple parts share the timing.
"""
import math


def _ease(u): return u * u * (3 - 2 * u)
def _in(u): return u * u                                                  # accelerate into the pose
def _lin(u): return u
def _bounce(u):
    """1 -> 0 with one small dip past zero: overshoot, back through, settle"""
    return math.cos(1.5 * math.pi * u) * (1 - u) ** 1.2


def _lerp(a, b, k):
    if isinstance(a, tuple): return tuple(x + (y - x) * k for x, y in zip(a, b))
    return a + (b - a) * k
def _add(a, b): return tuple(x + y for x, y in zip(a, b)) if isinstance(a, tuple) else a + b
def _sub(a, b): return tuple(x - y for x, y in zip(a, b)) if isinstance(a, tuple) else a - b
def _mul(a, k): return tuple(x * k for x in a) if isinstance(a, tuple) else a * k
def _mag(a): return math.hypot(*a) if isinstance(a, tuple) else abs(a)


class Track:
    def __init__(self, keys, antic=0.25, a_t=0.12, snap=0.08, over=0.15, settle=0.28, ease='snap', lag=0.0, tiny=0.3):
        self.D = dict(antic=antic, a_t=a_t, snap=snap, over=over, settle=settle, ease=ease)
        self.lag, self.segs = lag, []                                       # (start, end, kind, a, b)
        keys = [(k[0], k[1], {**self.D, **(k[2] if len(k) > 2 else {})}) for k in keys]
        for x, y in zip(keys, keys[1:]): assert y[0] > x[0], f'keys out of order at {y[0]}'
        self.t_first, self.first = keys[0][0], keys[0][1]
        c, p = keys[0][0], keys[0][1]                                       # where the curve is free from, and its pose
        for T, v, o in keys[1:]:
            mode = o['ease']
            A, S = (o['a_t'], o['snap']) if mode == 'snap' else (0.0, o['snap'] if mode == 'linear' else 0.0)
            start = T - S - A if mode != 'smooth' else c
            if start < c:                                                   # the last settle is still running: cut it
                cut = max(start, self.segs[-1][0] if self.segs else c)
                p = self._at(cut); self._trim(cut); c = cut
                if mode == 'smooth': start = c
                elif T - c < A + S: k = (T - c) / (A + S); A, S = A * k, S * k; start = c
            d = _sub(v, p)
            if mode == 'smooth' or _mag(d) < tiny:
                self._seg(c, T, 'e', p, v)
            elif mode == 'linear':
                self._seg(c, T - S, 'e', p, p); self._seg(T - S, T, 'l', p, v)
            else:
                a = _sub(p, _mul(d, o['antic']))                           # the move the other way
                ov = _mul(d, o['over'])                                    # how far past the pose
                self._seg(c, T - S - A, 'e', p, p)
                self._seg(T - S - A, T - S, 'e', p, a)
                self._seg(T - S, T, 'i', a, _add(v, ov))
                self._seg(T, T + o['settle'], 's', v, ov)
                c = T + o['settle']; p = v; continue
            c, p = T, v
        self.t_last, self.last = c, p

    def _seg(self, a, b, kind, p, q):
        if b > a + 1e-9: self.segs.append((a, b, kind, p, q))

    def _trim(self, t):
        self.segs = [s for s in self.segs if s[0] < t]
        if self.segs and self.segs[-1][1] > t:
            a, b, kind, p, q = self.segs[-1]
            if kind == 's': self.segs[-1] = (a, b, 'S', p, (q, t))         # a settle cut short keeps its own shape
            else: self.segs[-1] = (a, t, kind, p, _lerp(p, q, {'e': _ease, 'i': _in, 'l': _lin}[kind]((t - a) / (b - a))))

    @staticmethod
    def _val(s, t):
        a, b, kind, p, q = s
        u = min(1.0, max(0.0, (t - a) / (b - a)))
        if kind == 's': return _add(p, _mul(q, _bounce(u)))
        if kind == 'S': return _add(p, _mul(q[0], _bounce(min(u, (q[1] - a) / (b - a)))))
        return _lerp(p, q, {'e': _ease, 'i': _in, 'l': _lin}[kind](u))

    def _at(self, t):
        cur = None
        for s in self.segs:
            if s[0] <= t: cur = s
        return self.first if cur is None else self._val(cur, t)

    def __call__(self, t):
        t -= self.lag
        if t <= self.t_first: return self.first
        if t >= self.t_last: return self.last
        return self._at(t)
