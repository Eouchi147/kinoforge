"""One Line, "Like one wall" (Sahih al-Bukhari 481): in a street at noon a ball knocks over one brick. Other bricks fall into place around it. The ball comes back, harder, and the wall sends it home."""
import os, sys, math
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'line')); from things import *
W = when.film(H, 'line-wall', lead=.45, wait={1: 1.5}, top=[0, 2, 3, 4, 5], up=272, srcy=208, ink=1, logo=285, src=2); DURATION = W.dur
SETTINGS = {'samples': 48, 'max_bounces': 5, 'look': 'AgX - Medium High Contrast', 'exposure': .25}
L_, D_, Z_ = .20, .098, .066; HIT1 = 1.2; RAIN = W.a(1) + .35; DONE = W.a(2) - .1; HIT2 = W.a(3) + .1; BR = .108; YF = 0.  # the wall's face
G = np.random.default_rng(5)
def plan():
    """(x, y, z, half, along): courses of a running bond around the brick that fell"""
    O = []; w = 4 * L_ + D_ + .012
    for c in range(7):
        z = c * (Z_ + .0015)
        if c % 2 == 0 and c == 0: xs = [(-D_ / 2 - .003 - L_ / 2 - L_ - .003, 0), (-D_ / 2 - .003 - L_ / 2, 0), (D_ / 2 + .003 + L_ / 2, 0), (D_ / 2 + .003 + L_ * 1.5 + .003, 0)]
        else:
            x = -w / 2; xs = []; seq = [1, 0, 0, 0, 0] if c % 2 == 1 else [0, 0, 0, 0, 1]
            for q in seq: b = L_ / 2 - .002 if q else L_; xs.append((x + b / 2, q)); x += b + .003
        xs = sorted(xs, key=lambda p: abs(p[0]) + G.uniform(0, .1)); O += [(x, YF + D_ / 2, z, q) for x, q in xs]
    return O
B = plan(); N = len(B); TL = np.array([RAIN + (DONE - RAIN) * ((i + .5) / N) ** .92 for i in range(N)]); JX = G.uniform(-.016, .016, (N, 2)); JR = G.uniform(-.12, .12, N); JT = G.uniform(-.10, .10, (N, 2)); SR = G.uniform(-.012, .012, N); SY = G.uniform(-.0025, .0025, N); g_ = 7.
def ball(t):
    """x, y, z of the ball and how far it has rolled"""
    if t < HIT1: u = HIT1 - t; y = -BR - .005 - .80 * u - .06 * u * u; return (.012 - .10 * u, y, BR, y)
    u = t - HIT1
    if t < HIT1 + 3.5: return (.012 + .62 * u, -BR - .005 - .55 * u + .02 * u * u, BR, -BR + .5 * u)
    u = HIT2 - t
    if u > 0: y = YF - BR - 2.7 * u; z = BR + max(0., .145 - .5 * 9.8 * u * u * 1.0 + 1.0 * u) * (u < .39) ; return (.03 + .05 * u, y, z, y)
    u = -u; y = YF - BR - (1.35 * u - .16 * u * u if u < 2.6 else 1.35 * 2.6 - .16 * 2.6 ** 2 + .518 * (1 - math.exp(-(u - 2.6)))); z, v, a = BR + .145, .2, u; T = (v + math.sqrt(v * v + 2 * 9.8 * .145)) / 9.8
    if a < T: z = BR + .145 + v * a - 4.9 * a * a
    else:
        a -= T; v = .95; z = BR
        for _ in range(5):
            d = 2 * v / 9.8
            if a < d: z = BR + v * a - 4.9 * a * a; break
            a -= d; v *= .55
    return (.03 + .16 * u, y, z, 3 * YF - y)
def build(bpy, ctx):
    K = Kit(bpy); S = dict(K=K); K.world('#a9c8ea', .85); gx, gy = np.meshgrid(np.linspace(-3, 3, 260), np.linspace(-4, 1.2, 230)); K.grid('ground', gx, gy, .010 * (noise(gx * 3 + 9, gy * 3 + 9, 2, 5) - .62) * np.clip(np.hypot(gx, gy) * 1.2, .15, 1), tile(K, 'ground', 'sandy_gravel', 1.2, '#f3dfc2', rough=.95, bump=1.2, sat=.8))
    K.box('house', (7, .2, 3.4), tile(K, 'house', 'beige_wall_001', 2.1, '#fff4e0', rough=.95, sat=.7, bump=1.4), 0, loc=(0, 1.22, 1.7 - .05)); K.box('band', (7, .012, .80), tile(K, 'band', 'beige_wall_001', 1.5, '#3fa3a8', rough=.8, sat=.35, bump=1.6), .003, loc=(0, 1.118, .36))
    K.box('step', (7, .16, .10), tile(K, 'step', 'stone_floor', .8, '#d9c7aa', rough=.95), .012, loc=(0, 1.06, .03)); K.sun((.80, .50, -.86), 6.4, '#ffeccb', .009)
    M = [tile(K, f'br{i}', 'clay_plaster', .34, c, rough=.95, bump=1.5, sat=.75) for i, c in enumerate(('#e39a72', '#d4835c', '#eeb088', '#c97c5c'))]
    def brick(i, half): o = K.box('brick', (L_ / 2 - .002 if half else L_, D_, Z_), M[i % 4], .0045, loc=(0, 0, 0)); o.data.transform(mathutils.Matrix.Translation((0, 0, Z_ / 2))); q = o.modifiers.new('sub', 'SUBSURF'); q.subdivision_type = 'SIMPLE'; q.levels = q.render_levels = 4; t = K.D.textures.get('chip') or K.D.textures.new('chip', 'CLOUDS'); t.noise_scale = .035; t.noise_depth = 3; r = o.modifiers.new('d', 'DISPLACE'); r.texture = t; r.strength = .005; r.mid_level = .55; r.texture_coords = 'GLOBAL' if False else 'LOCAL'; return o
    S['B'] = [brick(int(G.integers(4)), b[3]) for b in B]; S['one'] = K.box('one', (D_, Z_, L_), M[2], .0045); S['one'].data.transform(mathutils.Matrix.Translation((0, -Z_ / 2, L_ / 2)))
    me = prop(K, 'dirty_football'); S['ball'] = K.add('ball', me); s = 2 * BR / me['size'][2]; me.transform(mathutils.Matrix.Scale(s, 4) @ mathutils.Matrix.Translation((0, 0, -me['size'][2] / 2)))
    m = K.mat('crumb', '#b8623c', .95); c = K.lathe('crumb', [(0, -1), (.9, -.5), (.8, .4), (0, 1)], m, 6); c.hide_render = True; S['cr'] = [K.add('crumb', c.data) for _ in range(170)]; S['cv'] = [(int(G.integers(N)), G.uniform(-.1, .1), G.uniform(.02, .20), G.uniform(-.5, .25), G.uniform(.1, .7), G.uniform(.0012, .0042), G.uniform(0, 6)) for _ in range(170)]
    # a palm that stands outside the picture and moves in the wind: only its shade is seen
    gr = K.mat('leaf', '#3d5a2a', .8); S['palm'] = []
    for k, (ang, x0) in enumerate(((2.6, 0), (3.3, .1), (4.0, .0), (4.7, .15), (5.5, .1))):
        v, f = [], []
        for i in range(60):
            u = i / 59; r = 1.5 * u; dr = -.42 * u * u
            for sd in (-1, 1): L = .42 * math.sin(math.pi * min(1, .12 + .9 * u)) ** .7; b = len(v); v += [(r, 0, dr), (r + .022, 0, dr), (r + .30 * L + .01, sd * L, dr - .28 * L)]; f.append((b, b + 1, b + 2))
        o = K.mesh('palm', v, f, gr, loc=(-2.05 + x0, .02, 2.35), rot=(0, 0, ang)); o.visible_camera = False; S['palm'].append((o, ang))
    S['cam'] = K.cam(40, 5.6); return S
CAM = [(0, (.20, -.86, .20), (.03, 0, .135), 36, 3.6), (HIT1 + .6, (.18, -.92, .22), (.03, .05, .135), 36, 3.6), (RAIN + .5, (.12, -1.30, .33), (0, .05, .20), 36, 5.6), (DONE, (-.05, -1.52, .40), (0, .05, .235), 36, 5.6), (HIT2 + .5, (-.12, -1.48, .38), (0, .05, .23), 36, 5.6), (DURATION, (-.17, -1.58, .41), (0, .05, .23), 36, 5.6)]
def frame(bpy, ctx, S, i, t):
    K = S['K']; u = t - HIT1  # one brick on its end: struck, it goes over on its back edge
    a = 0. if u < 0 else min(math.pi / 2, .30 * (math.exp(5.4 * u) - 1) * .30 + 1.1 * u); T = .455; a = a if u < T or a < math.pi / 2 else math.pi / 2; b = max(0, u - T)
    if a >= math.pi / 2 - 1e-6: a = math.pi / 2 - .07 * abs(math.sin(9 * b)) * math.exp(-6 * b)
    S['one'].location = (0, YF + Z_, 0); S['one'].rotation_euler = (-a, 0, 0); sh = max(0, t - HIT2); q = math.exp(-sh / .12) * math.sin(60 * sh) if sh > 0 else 0
    if t > RAIN - .5: k = ease(RAIN - .5, RAIN, t); S['one'].location = (0, YF + Z_ * (1 - k), 0)  # it slides a hand's breadth into line as the others come
    for o, (x, y, z, h), tl, j, r, w, sr, sy in zip(S['B'], B, TL, JX, JR, JT, SR, SY):
        v = t - tl; o.hide_render = bool(v < -.62)
        if v < 0: o.location = (x + j[0], y + j[1], z + .5 * g_ * v * v + .8 * -v); o.rotation_euler = (w[0] * min(1, -v * 4), w[1] * min(1, -v * 4), r)
        else: k = 1 - math.exp(-v / .07); d = math.exp(-((x - .03) / .18) ** 2 - ((z - .21) / .12) ** 2); o.location = (x + j[0] * (1 - k), y + j[1] * (1 - k) + sy + .004 * q * d, z + .008 * abs(math.sin(22 * v)) * math.exp(-v / .06)); o.rotation_euler = (0, 0, r * (1 - k) + sr * k)
    x, y, z, d = ball(t); o = S['ball']; o.location = (x, y, z); o.rotation_mode = 'XYZ'; o.rotation_euler = (.6 - d / BR, .25, .5); o.hide_render = bool(HIT1 + 3.4 < t < HIT2 - 1.7)
    for o, (n, dx, vz, vy, f, s, r) in zip(S['cr'], S['cv']):
        tl = TL[n] if f > .2 else HIT2; v = t - tl; bx, by, bz, _ = B[n]; vy = vy if f > .2 else -.4 * abs(vy); g0 = bz + .5 * Z_; z = g0 + vz * v - 4.9 * v * v; fall = (vz + math.sqrt(vz * vz + 2 * 9.8 * g0)) / 9.8; w = min(v, fall); out_ = by - D_ / 2 + vy * w; rest = z <= .002; o.hide_render = bool(v < 0 or (rest and out_ > YF - .003)); o.location = (bx + dx, out_ - (.01 if vy < 0 else 0), max(.002, z)); o.scale = (s, s * .8, s * .7); o.rotation_euler = (r + 9 * w, r, 5 * w)
    for k, (o, an) in enumerate(S['palm']): o.rotation_euler = (.05 * nz(t * .12, k), .05 * nz(t * .10, k + 3), an + .05 * nz(t * .09, k + 7))
    shoot(S, CAM, t, mix(.13, .15, ease(1, 6, t)), focus=(0, YF, .15))
