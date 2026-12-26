"""Things people of old Makkah used, as numpy parts (see alive/wear.py): bowls, bread, bags, scales, pouches, reed pens, a hanging cradle. Metres; put(parts) makes the object."""
import math
import numpy as np
import town as T, wear, cast
from cast import Net
A_ = np.linspace(0, 2 * math.pi, 56, endpoint=False)
def turn(at, prof, m, uv=(4, 2), wob=.0, seed=0, sq=1.):
    """(r, z) points turned round z"""
    x, y, z = at; k = 1 + wob * np.sin(A_ * 3 + seed) + wob * .6 * np.sin(A_ * 5 + seed * 2); return wear.grid(np.array([np.stack([x + r * k * np.cos(A_), y + r * sq * k * np.sin(A_), np.full(56, z + h)], -1) for r, h in prof]), m, True, uv)
def bowl(at, r, h, m='turned', seed=0, fill=None, high=.62):
    t = .035 * r + .003; p = [(.001, .0), (.42 * r, .0), (.45 * r, .05 * h)] + [(r * (.45 + .55 * q ** .62), h * (.05 + .95 * q)) for q in np.linspace(.06, 1, 9)] + [(r - t * .4, h + t * .3), (r - t, h - t * .2)] + [((r - t) * (.40 + .60 * q ** .62), h * (.12 + .86 * q)) for q in np.linspace(.94, 0, 9)] + [(.001, h * .11)]; out = [turn(at, p, m, (3, 2), .012, seed)]
    if fill: out.append(T.heap((at[0], at[1], at[2] + h * high), r * .86, h * .45, fill, seed))
    return out
def liquid(at, r, m='milk'): return [turn(at, [(.001, 0), (r * .6, .0004), (r, .002)], m)]
def cup(at, r=.040, h=.075, m='clay', seed=0): return [turn(at, [(.001, 0), (r * .70, 0), (r * .92, h * .35), (r, h * .8), (r * 1.04, h), (r * .92, h * 1.0), (r * .86, h * .75), (r * .78, h * .3), (.001, h * .12)], m, (2, 1), .01, seed)]
def loaf(at, r=.13, seed=0, tilt=0.):
    g = np.random.default_rng(seed); v, f, u, m = turn((0, 0, 0), [(.001, .0), (r * .9, .0), (r, .010), (r * .97, .022), (r * .80, .031), (r * .5, .034), (r * .2, .029), (.001, .027)], 'bread', (1, 1), .03, seed); v = v + np.c_[0 * v[:, :2], .0035 * T.nz(v[:, 0] * 40, v[:, 1] * 40, seed) * (v[:, 2] > .012)]; c, s = math.cos(tilt), math.sin(tilt); v = v @ np.array([[c, 0, -s], [0, 1, 0], [s, 0, c]]).T; return [(v + np.array(at), f, u, m)]
def dates(at, n, r, seed=0, h=.03):
    g = np.random.default_rng(seed); o = []
    for i in range(n): a, q = g.uniform(0, 6.28), r * math.sqrt(g.random()); o += T.moved([wear.sack((0, 0, 0), (.040, .019, .018), 'date1' if i % 3 else 'date2', i, sag=0, n=9, m=12, e=.92)], (at[0] + q * math.cos(a), at[1] + q * math.sin(a), at[2] + .009 + h * (1 - (q / r) ** 2) * g.uniform(.5, 1)), g.uniform(0, 360))
    return o
def satchel(at, deg=0., k=1., full=1., m='hide', seed=2):
    """a leather bag with a flap, a cord and a shoulder strap that lies beside it"""
    p = [wear.sack((0, 0, .15 * full), (.40, .17 + .07 * full, .30 * full), m, seed, sag=.35, n=26, m=44, e=.55)]; U, V = np.meshgrid(np.linspace(-1, 1, 24), np.linspace(0, 1, 18)); y = -.085 - .035 * full; X = .185 * U * (1 - .22 * V ** 3); Z = .30 * full + .012 - .01 * np.abs(U) ** 3 - np.where(V < .3, 0, (V - .3) / .7) * .17 * full; Y = np.where(V < .3, .04 + (y - .02 - .04) * (V / .3), y - .02 - .012 * np.sin((V - .3) / .7 * math.pi)); p.append(wear.grid(np.stack([X, Y, Z], -1), m, False, (1, 1)))
    p += [wear.tube([(0, y - .03, .13 * full), (.01, y - .035, .09 * full), (.0, y - .03, .05 * full)], .005, 'rope', 6), wear.sack((0, y - .032, .135 * full), (.030, .018, .030), 'palmwood', 1, sag=0, n=9, m=12, e=.9)]; s = np.linspace(0, 1, 26); p.append(wear.tube(np.stack([-.19 + .38 * s + .0 * s, .10 + .26 * np.sin(s * math.pi) ** .8, .25 * full * (1 - np.sin(s * math.pi)) ** 1.5 + .012], -1), .012, 'leather', 8, squash=.45, uv=(1, 6))); return T.moved(p, at, deg, k)
def waterskin(at, deg=0., k=1.): s = np.linspace(0, 1, 18); return T.moved([wear.tube(np.stack([-.26 + .52 * s, .02 * np.sin(s * 5), .085 + .01 * np.sin(s * 3)], -1), .092 * np.sin(np.pi * np.clip(s * .93, 0, 1)) ** .55 + .0015, 'hide2', 22, squash=.86, uv=(2, 3)), wear.tube([(.25, .0, .09), (.31, .0, .10), (.35, .0, .115)], [.022, .015, .019], 'hide2', 10), wear.tube([(.295 + .0 * q, .017 * math.cos(q), .098 + .017 * math.sin(q)) for q in np.linspace(0, 6.28, 14)[:-1]], .004, 'rope', 5, closed=True), wear.tube([(-.24, .0, .12), (-.1, .14, .03), (.12, .15, .012), (.29, .02, .10)], .006, 'rope', 6)], at, deg, k)
def pouch(at, k=1., m='hide', cord='madder', seed=0, deg=0.):
    pr = [(.001, 0), (.045, .0), (.062, .018), (.064, .040), (.050, .064), (.024, .083), (.0175, .090), (.024, .100), (.031, .112), (.034, .121), (.026, .123), (.014, .115), (.004, .106), (.0005, .104)]; g = np.random.default_rng(seed); q = np.linspace(0, 1, 60); R_ = np.interp(q, np.linspace(0, 1, len(pr)), [a for a, b in pr]); Z_ = np.interp(q, np.linspace(0, 1, len(pr)), [b for a, b in pr]); f = np.clip((Z_ - .045) / .04, 0, 1)[:, None]; fold = 1 + f * .17 * np.sin(9 * A_ + seed) + f * .07 * np.sin(14 * A_ + 2 * seed) + .045 * np.sin(3 * A_ + seed); P = np.stack([R_[:, None] * fold * np.cos(A_), R_[:, None] * fold * np.sin(A_), np.repeat(Z_[:, None], 56, 1) + (Z_[:, None] > .11) * .004 * np.sin(5 * A_ + seed)], -1); P[:, :, 0] += .012 * (Z_[:, None] / .12) ** 2 * math.cos(seed); p = [wear.grid(P, m, True, (2, 2))]; p += [wear.tube([(.0195 * math.cos(q), .0195 * math.sin(q), .087 + z) for q in np.linspace(0, 6.28, 16)[:-1]], .0028, 'dye-' + cord, 6, closed=True) for z in (0, .005)] + [wear.tube([(.018, -.006, .087), (.045, -.02, .055), (.062 + .01 * s, -.035 + .03 * s, .012), (.075, -.05 + .05 * s, .004)], .0026, 'dye-' + cord, 5) for s in (0, 1)]; return T.moved(p, at, deg, k)
def coins(at, n, r, seed=0, m=('coin', 'silver')):
    """worn coins lying in a loose heap, no picture on them"""
    g = np.random.default_rng(seed); o = []
    for i in range(n): a, q = g.uniform(0, 6.28), r * math.sqrt(g.random()); z = .010 * max(0, 1 - q / r) * (i / n) * n / 26; v, f, u, mm = turn((0, 0, 0), [(.001, 0), (.0120, 0), (.0127, .0010), (.0120, .0020), (.0105, .0018), (.001, .0018)], m[0] if g.random() < .7 else m[1], (1, 1), .012, i); t = g.normal(size=2) * .22 * min(1, z / .006); R = np.array([[1, 0, t[0]], [0, 1, t[1]], [-t[0], -t[1], 1]]); o.append((v @ R.T + np.array([at[0] + q * math.cos(a), at[1] + q * math.sin(a), at[2] + .001 + z]), f, u, mm))
    return o
def folded(at, w, d, n, m, deg=0., seed=0, t=.026):
    """a blanket folded into layers, its edges round"""
    g = np.random.default_rng(seed); o = []
    for i in range(n):
        s = np.linspace(-1, 1, 30); q = np.linspace(-1, 1, 22); S, Q_ = np.meshgrid(s, q); ww, dd = w * (1 - .015 * g.random()), d * (1 - .02 * g.random()); top = t * (1 - np.abs(S) ** 14 * .5) * (1 - np.abs(Q_) ** 14 * .5) + .0035 * T.nz(S * 3 + i, Q_ * 3, seed + i); dx, dy = g.normal(size=2) * .006; z0 = i * t * .96; P = np.stack([S * ww / 2 + dx, Q_ * dd / 2 + dy, z0 + top], -1); B = np.stack([S * ww / 2 * .985 + dx, Q_ * dd / 2 * .985 + dy, np.full(S.shape, z0)], -1); o += [wear.grid(P, m, False, (w * 1.2, d * 1.2)), wear.grid(B[::-1], m, False, (1, 1))]; e = lambda L: np.concatenate([L[0], L[1:-1, -1], L[-1][::-1], L[1:-1, 0][::-1]]); o.append(wear.grid(np.stack([e(P), e(B)]), m, True, (6, .1)))
    return T.moved(o, at, deg)
def pen(at, deg=0., k=1.): return T.moved([wear.tube([(-.10, 0, .006), (0, .0, .006), (.075, 0, .006), (.088, 0, .0055), (.100, 0, .004)], [.0058, .0060, .0058, .0045, .0012], 'reed', 10, uv=(1, 3)), *[wear.tube([(x - .0015, 0, .006), (x + .0015, 0, .006)], .0068, 'reed', 10) for x in (-.03, .04)]], at, deg, k)
def inkpot(at, k=1.): x, y, z = at; return T.moved([turn((0, 0, 0), [(.001, 0), (.030, 0), (.036, .010), (.034, .026), (.020, .036), (.017, .042), (.021, .046), (.014, .046), (.012, .034), (.001, .030)], 'clay', (2, 1), .015), turn((0, 0, .033), [(.001, 0), (.012, 0)], 'inkblack')], at, 0, k)
def sheet(at, w, d, deg=0., seed=0, curl=.018, m='parchment'):
    s = np.linspace(-1, 1, 46); q = np.linspace(-1, 1, 34); S, Q_ = np.meshgrid(s, q); e = 1 + .012 * T.nz(Q_ * 4, S * 0 + seed, seed); Z = .002 + curl * np.clip(np.abs(S) - .62, 0, 1) ** 2 * 6.9 * .5 * (1 + .3 * np.sin(Q_ * 2 + seed)) + .0022 * (1 + T.nz(S * 2.2, Q_ * 2.2, seed)); return T.moved([wear.grid(np.stack([S * w / 2 * e, Q_ * d / 2 * (1 + .010 * T.nz(S * 5, Q_ * 0, seed + 3)), Z], -1), m, False, (1, 1))], at, deg)
class Scales:
    """a hand balance on a stand: the beam swings until it is level"""
    def __init__(s, K, at, deg=0., k=1.):
        s.b = K.empty('scales', at); s.b.rotation_euler.z = math.radians(deg); s.b.scale = (k,) * 3; base = T.put([turn((0, 0, 0), [(.001, 0), (.085, 0), (.080, .014), (.03, .026), (.013, .05), (.011, .20), (.016, .22), (.011, .235), (.010, .40), (.016, .41), (.001, .43)], 'brass', (3, 5))], 'stand'); base.parent = s.b; s.beam = K.empty('beam', (0, 0, .405), par=s.b); bm = T.put([wear.tube([(-.20, 0, .004), (-.1, 0, .010), (0, 0, .012), (.1, 0, .010), (.20, 0, .004)], [.004, .006, .0085, .006, .004], 'brass', 10), wear.tube([(0, 0, .012), (0, 0, .075)], [.005, .0015], 'brass', 8)], 'beam'); bm.parent = s.beam; s.p = []
        for q in (-1, 1): e = K.empty('pan', (q * .20, 0, .004), par=s.beam); o = T.put([turn((0, 0, -.235), [(.001, 0), (.05, .004), (.072, .016), (.078, .022), (.075, .022), (.05, .008), (.001, .004)], 'brass', (3, 1)), *[wear.tube([(.074 * math.cos(a), .074 * math.sin(a), -.214), (0, 0, 0)], .0011, 'rope', 5) for a in (.5, 2.6, 4.7)], *((T.heap((0, 0, -.229), .045, .028, 'spice-resin', 2),) if q < 0 else (turn((0, 0, -.228), [(.001, 0), (.020, 0), (.022, .012), (.020, .026), (.008, .030), (.008, .036), (.001, .037)], 'iron'), turn((.032, .012, -.227), [(.001, 0), (.013, 0), (.014, .008), (.013, .017), (.001, .018)], 'iron')))], 'pan'); o.parent = e; s.p.append(e)
    def __call__(s, t, cam=None):
        a = .16 * math.exp(-t * .62) * math.cos(t * 2.5 + .3); s.beam.rotation_euler.y = a
        for e in s.p: e.rotation_euler.y = -a + .02 * math.exp(-t * .4) * math.sin(t * 5)
def mats():
    """the few stuffs that town and cast don't have"""
    def add(n, col, rough=.6, **k): x = Net(n, rough); x.p.inputs['Base Color'].default_value = (*col, 1); [setattr(x.p.inputs[a.replace('_', ' ')], 'default_value', v) for a, v in k.items()]; T._t[n] = x.m; return x
    x = add('turned', (.3, .2, .1), .55); u = x.n('TexCoord'); w = x.tex(f'{cast.HERE}/../assets/oak_veneer_01/diff.jpg', vec=x.rest(4.), box=True).outputs[0]; x.l(x.mul(w, (.66, .48, .34)), x.p.inputs['Base Color'])
    add('darkiron', (.055, .048, .044), .55, Metallic=1.); x = add('tray', (.62, .39, .15), .34, Metallic=1.); x.l(x.bump(x.noise(x.rest(), 38, 5), .0009), x.p.inputs['Normal']); add('milk', (.80, .76, .68), .25); add('inkblack', (.004, .003, .003), .10); x = add('date1', (.085, .028, .012), .32); x.l(x.bump(x.noise(x.rest(), 160, 4), .0015), x.p.inputs['Normal']); x = add('date2', (.17, .062, .020), .30); x.l(x.bump(x.noise(x.rest(), 160, 4), .0015), x.p.inputs['Normal'])
    x = add('reed', (.52, .34, .13), .5); x.l(x.ramp(x.noise(x.rest((8., 400., 400.)), 1., 3), [(.3, (.40, .24, .085)), (.7, (.60, .42, .19))]), x.p.inputs['Base Color'])
    x = add('parchment', (.70, .56, .36), .72); r = x.rest(); c = x.ramp(x.noise(r, 9, 6), [(.30, (.56, .40, .22)), (.55, (.74, .60, .39)), (.75, (.80, .67, .46))]); c = x.mul(c, x.ramp(x.noise(r, 120, 3), [(.3, (.90, .88, .85)), (.7, (1.04, 1.03, 1.02))])); x.l(c, x.p.inputs['Base Color']); x.l(x.bump(x.noise(r, 70, 6), .0012), x.p.inputs['Normal'])
