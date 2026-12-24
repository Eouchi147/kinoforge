"""Little Lantern: the ant who warned her friends (Qur'an 27:18 and 19), the whole film in the felt world of ../lantern. One unbroken shot, timed on the narrator (time.json). The king is never shown: only the horses, a hoof that stops in the air, and a head that bends down to look. The characters move twelve times a second, like puppets moved by hand."""
import importlib.util, json, math, os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, '..'); sys.path[:0] = [D, D + '/lantern']
from kit3d import *
import toys
q = importlib.util.spec_from_file_location('lantern1', D + '/lantern/blender.py'); LN = importlib.util.module_from_spec(q); q.loader.exec_module(LN)
T = json.load(open(H + '/time.json')); st, w = T['st'], T['w']; DURATION = T['end']; SETTINGS = dict(LN.SETTINGS, samples=40); lz, HOME, DOOR, HERO, route = LN.lz, LN.HOME, LN.DOOR, LN.HERO, LN.route
STONE = np.array([-.75, 1.05]); TOP = 1.5; INN = (DOOR[0] + .02, DOOR[1] + 1.1); LAMP = (-4.72, -1.95); V0, V1 = T['verse'], T['vend']
STOP = w[1][4] + .15; HALT = w[6][0]; DUSK = w[8][-1] + .5; CLOSE = V1 + .12; OPEN = w[8][0] - .3
BOOM = [(w[1][8], .8), (w[1][9], 1.), (w[1][10], 1.25)]; b = w[1][10] + .85
while b < HALT - .3: BOOM.append((b, 1.05 if b < st[3] else .55 if b < V1 else 1.15)); b += .8
BOOM += [(w[2][15], 1.4), (w[2][17], 1.4), (w[7][4] + .1, .8)]
def key(t, K):  # a value that rests on each key and glides to the next
    if t <= K[0][0]: return K[0][1]
    for (a, x), (b, y) in zip(K, K[1:]):
        if t < b: return mix(x, y, ease(a, b, t))
    return K[-1][1]
def line(t, K): return float(np.interp(t, [a for a, _ in K], [b for _, b in K]))
def shake(t): return sum(math.exp(-(t - b) * 5.5) * g * (t >= b) for b, g in BOOM)
# how far the army has come: the lead horse, and the others behind it
LEAD = [(0, 42), (w[1][8], 30), (w[2][10], 18), (st[4], 14.5), (V0, 14.4), (V1, 15), (HALT, 4.3), (w[7][3], 4.3), (w[7][5], 5.2), (DUSK, 5.2), (DUSK + 3.2, -27), (DURATION, -60)]
REST = [(0, 9), (w[1][8], 4), (w[2][10], -5), (st[4], -8), (V1, -9), (HALT, -17), (DUSK, -17), (DUSK + 3.2, -90), (DURATION, -120)]
def lead(t): return line(t, LEAD), 13.5 if t < V0 + 4 else key(t, [(DUSK, 3.7), (DUSK + 1.2, 10.5)])
OUT = {0: (-7.75, -.55, .15), 1: (-7.2, .05, -.45), 2: (-6.6, -.75, -.5), HERO: (-5.55, -1.0, -1.35), 4: (-4.75, .15, -1.7), 5: (-3.35, -.15, -2.3), 6: (-3.0, -1.15, 3.05), 7: (-8.2, .35, -.3)}  # the evening: around the little lamp
def ant(k, t):
    """x, y, z, heading, steps walked, look (0 down, 1 up), call, walking"""
    v = 1.05; s = v * min(t, STOP); x1 = -1.6 + 1.9 * (k - HERO); x = x1 + v * STOP - s; y = -.05 + .16 * math.sin(k * 2.3); up = ease(STOP + .1, STOP + .7, t)
    if t > OPEN:  # out again, she first, her friends in the evening
        a = w[8][5] - .6 if k == HERO else st[9] + .3 + .42 * (1, 2, 0, 0, 3, 4, 5, 6)[k]; X, Y, A = OUT[k]; mid = (DOOR[0] + .1, DOOR[1] - .5); d = 2.0 * max(0, t - a); full = math.dist(INN, mid) + math.dist(mid, (X, Y)); px, py, h = route([INN, mid, (X, Y)], min(d, full - 1e-3)); q = ease(-.3, .35, d - full); h0 = h; dh = (A - h0 + math.pi) % (2 * math.pi) - math.pi
        return px, py, 0, h0 + dh * q, d if d < full else full, (.55 if k == HERO else .15) * q, (.35 * ease(w[9][5], w[9][5] + .4, t) * (1 - ease(w[9][13], w[9][13] + .4, t)) if k == HERO else 0), d > 0 and d < full
    if k == HERO:
        c0, c1, j0 = w[2][1] - .1, w[2][5], V0 + 9.4; tc = w[4][6] - .1
        if t < c0: return x, y, 0, math.pi, s, up, 0, t < STOP
        if t < c1: q = ease(c0, c1, t); return mix(x1, STONE[0], q), mix(y, STONE[1], q), TOP * q + 1.0 * math.sin(math.pi * q), mix(math.pi, .95, ease(c0, c1, t)), s + q * 1.2, 1, 0, 0
        if t < j0:
            c = ease(tc, tc + .3, t) * (1 - ease(w[4][-1] + .4, w[4][-1] + .9, t)); hd = key(t, [(st[3] - .4, .95), (st[3] + .1, 2.9), (w[4][1], 2.9), (w[4][5], 3.75)])
            return STONE[0], STONE[1], TOP + .22 * c * abs(math.sin((t - tc) * 6.2)), hd, s, key(t, [(st[3] - .4, 1), (st[3], .25), (w[4][5], .4)]), c, 0
        if t < j0 + .7: q = ease(j0, j0 + .7, t); return mix(STONE[0], -2.1, q), mix(STONE[1], .05, q), TOP * (1 - q) + .5 * math.sin(math.pi * q), 3.4, s + q, 0, 0, 0
        P = [(-2.1, .05), (-4.6, -.25), (DOOR[0] + .12, DOOR[1] - .75)]; L = sum(math.dist(a, b) for a, b in zip(P, P[1:])); d = min(3.0 * (t - j0 - .7), L - 1e-3); X, Y, a = route(P, d); g = V1 - 3.0
        if t < g: q = ease(-.2, .5, t - (j0 + .7 + L / 3)); return X, Y, 0, mix(a, -.35, q), s + d, q, 0, d < L - .01  # last at the door, one look back
        q = max(0, t - g - .5); X, Y, _ = route([P[-1], INN], 1.6 * q); return X, Y, 0, mix(-.35, 1.6, ease(g, g + .6, t)), s + L + 1.6 * q, 1 - ease(g, g + .4, t), 0, q > 0
    r = {1: 0, 0: 1, 2: 2, 4: 3, 5: 4, 6: 5, 7: 6}[k]; go = w[4][11] + .12 * abs(k - HERO); arr = w[4][-1] + .4 + 1.75 * r; door = (DOOR[0] + .1, DOOR[1] - .6)
    P = [(x1, y), door, INN] if x1 < door[0] + 1 else [(x1, y), (max(DOOR[0] + 1.2, min(x1 - .1, -4.4)), -.3), door, INN]; L = sum(math.dist(a, b) for a, b in zip(P, P[1:])); q = max(0, t - go); d = L * min(1, q / (arr - go)); X, Y, a = route(P, max(0, d - 1e-3))
    if t < go: return x, y, 0, mix(math.pi, math.pi - .9 * (1 if k > HERO else .7), up), s, up, 0, t < STOP
    return X, Y, 0, a if a > 0 else a + 2 * math.pi, s + d, up * (1 - ease(go, go + .3, t)), 0, d < L
def build(bpy, ctx):
    S = LN.build(bpy, ctx); K, F = S['K'], S['F']; r = np.random.default_rng(9)
    for o in list(K.D.objects):
        if o.name.split('.')[0] in ('sp', 'thr') and o.parent is None and abs(o.location.x - STONE[0]) < .01: K.D.objects.remove(o)
    # the stone she climbs: grey wool, felted hard, with a few pale stitches
    z0 = lz(*STONE); S['merge']('stone', S['wool']((0, 0, 0), (.98, .78, .92), 9000, .05, 31, .10), F['grey'], loc=(*STONE, z0 + TOP - .92)); S['merge']('stitch', [S['tube']([(.5 + .1 * i, -.66 + .03 * i * i, .30 - .16 * i), (.56 + .1 * i, -.69 + .03 * i * i, .22 - .16 * i)], .018, 5) for i in range(3)], F['linen'], loc=(*STONE, z0 + TOP - .92))
    # the little lamp of the series, beside the door
    for q in [q for q in S['blade'] if q[0].name.startswith('blade') and math.dist(q[0].location[:2], LAMP) < .95]: S['blade'].remove(q); K.D.objects.remove(q[0])
    e = K.empty('lamp', (*LAMP, lz(*LAMP))); g = K.mat('flame', '#ffb04a', .9, emit=1.); S['flame'] = g; gl = K.mat('glass', '#ffe2a8', .5, emit=.05, Transmission_Weight=.6, IOR=1.1); S['glassm'] = gl
    K.lathe('lb', [(0, 0), (.30, 0), (.32, .05), (.30, .12), (.24, .16), (0, .16)], F['gold'], par=e); K.lathe('lt', [(.27, .66), (.30, .70), (.22, .80), (.12, .90), (.05, .96), (0, .97)], F['gold'], par=e); K.lathe('lg', [(.22, .16), (.26, .30), (.26, .52), (.22, .67)], gl, par=e).visible_shadow = False; K.lathe('fl', [(0, .20), (.06, .25), (.085, .33), (.05, .44), (0, .55)], g, 32, par=e).visible_shadow = False
    for i in range(4): a = i * math.pi / 2 + .4; S['merge']('lr', [S['tube']([(.27 * math.cos(a), .27 * math.sin(a), .12), (.30 * math.cos(a), .30 * math.sin(a), .4), (.27 * math.cos(a), .27 * math.sin(a), .70)], .025, 6)], F['gold'], par=e)
    a = np.linspace(-.3, math.pi + .3, 20); S['merge']('lh', [S['tube'](np.stack([.12 * np.cos(a), 0 * a, 1.05 + .12 * np.sin(a)], 1), .02, 6)], F['gold'], par=e); S['lp'] = K.point((0, 0, .40), 0, '#ffa64d', .07, par=e)
    # the paper room goes round the side: sky, hills and ground to the right
    old = K.D.objects['sky']; K.D.objects.remove(old); a = np.linspace(0, 2 * math.pi, 120); A, _ = np.meshgrid(a, range(7)); Q = np.array([92, 92, 90, 80, 55, 25, 0.])[:, None]; Z = np.array([-12, 120, 170, 215, 250, 268, 272.])[:, None] + 0 * A; dome = K.grid('dome', -8 + Q * np.cos(A), -44 + Q * np.sin(A), Z, K.D.materials['skyp']); dome.visible_shadow = dome.visible_diffuse = False
    K.mesh('far', [(-110, -110, -.5), (95, -110, -.5), (95, 50, -.5), (-110, 50, -.5)], [(0, 1, 2, 3)], K.D.materials['ground'])
    # the grass goes on to the hills
    n = 620000; px, py = r.uniform(-17, 36, n), r.uniform(-8, 15.4, n); on = ((px < -10.8) | (px > 8.7) | (py < -4.5) | (py > 6.5)) & (r.random(n) > LN.path(py, px) * .9); px, py = px[on], py[on]; c = r.random(len(px)) < .55
    for sel, mt in ((c, 'moss'), (~c, 'moss2')): P = np.stack([px[sel], py[sel], LN.land(px[sel][None], py[sel][None])[0]], 1); S['merge']('g5', [S['fuzz'](P, np.tile((0., 0., 1.), (len(P), 1)), .19, .011, r, wild=1.1)], F[mt])
    for o in [o for o in K.D.objects if o.name.split('.')[0] in ('hill', 'stitch') and o.location.y > 10]:
        c = o.copy(); K.C.objects.link(c); c.location = (o.location.y * 1.15 + 26, -6, 0); c.rotation_euler = (o.rotation_euler.x, 0, math.radians(-90))
    # birds on threads, and the stars that come down in the evening
    S['bird'] = [(toys.bird(S, *c, seed=i * 7, thread=120), i) for i, c in enumerate((('teal', 'linen'), ('coral', 'gold'), ('linen', 'grey'), ('gold', 'linen')))]
    S['star'] = []; sm = K.mat('star', '#f6cf6a', .9, emit=.9, bump=(22, .3, .02))
    for i in range(20):
        a = np.arange(10) * math.pi / 5 + math.pi / 2; R = np.where(np.arange(10) % 2, .42, .95) * r.uniform(.45, .85); x, z = -26 + 52 * ((i * .618) % 1), r.uniform(13, 26); e = K.empty('star', (x, 30 + 3 * (i % 3), z)); K.flat('sf', [list(zip(R * np.cos(a), R * np.sin(a)))], .10, .06, sm, par=e, rot=(math.radians(90), 0, 0)); S['merge']('sth', [S['tube']([(0, 0, .5), (0, 0, 60)], .03, 5)], F['linen'], par=e); S['star'].append((e, z, r.uniform(0, 1.6), r.uniform(0, 6)))
    S['sun'] = [(o, o.data.energy) for o in K.D.objects if o.type == 'LIGHT' and o.data.type == 'SUN']; S['area'] = [(o, o.data.energy) for o in K.D.objects if o.type == 'LIGHT' and o.data.type == 'AREA']; S['skym'] = K.D.materials['skyp'].node_tree.nodes['Principled BSDF']; S['bg'] = bpy.context.scene.world.node_tree.nodes['Background']; S['glow'] = K.D.materials['glow'].node_tree.nodes['Principled BSDF']; S['cl0'] = [e.location.z for e, *_ in S['cl']]; return S
def camera(t):
    hx = ant(HERO, min(t, STOP))[0]; L, _ = lead(t); dx, dy = DOOR; A = np.array
    K = [(0, (A([hx - 2.5, -2.0, .75]), A([hx + .5, .15, 1.25]), 28, A([hx, 0, .6]))), (w[0][8], (A([hx - 1.0, -3.1, .62]), A([hx - .05, .1, 1.35]), 30, A([hx, 0, .6]))), (w[2][0], (A([hx - 1.0, -3.1, .62]), A([hx - .05, .1, 1.35]), 30, A([hx, 0, .6]))),
         (w[2][6], (A([STONE[0] - 1.7, -3.8, .9]), A([STONE[0] + .3, 1.8, 2.7]), 27, A([*STONE, 2.0]))), (w[2][10], (A([STONE[0] - 1.9, -3.9, 1.0]), A([STONE[0] + 3.2, 6.0, 5.6]), 25, A([*STONE, 2.0]))), (w[2][12], (A([STONE[0] - 1.9, -3.9, 1.0]), A([STONE[0] + 3.2, 6.0, 5.6]), 25, A([*STONE, 2.0]))),
         (w[2][15], (A([3.3, -.2, 3.5]), A([L - 4.4, 12.5, 3.6]), 40, A([L - 4, 12.4, 1]))), (w[2][16] + .25, (A([3.4, -.1, 3.5]), A([L - 4.4, 12.5, 3.7]), 40, A([L - 4, 12.4, 1]))), (w[2][18] + .1, (A([3.0, -.6, 3.2]), A([L - 5.0, 12.5, 13.4]), 27, A([L - 6, 12.4, 16]))),
         (st[3] + .5, (A([.1, -4.0, 2.3]), A([-3.3, 1.5, 3.0]), 27, A([*STONE, 2.0]))), (st[4] - .1, (A([-.2, -4.1, 2.2]), A([-3.3, 1.5, 3.0]), 27, A([*STONE, 2.0]))),
         (w[4][6], (A([STONE[0] - 1.6, -3.4, 1.5]), A([STONE[0] - .1, 1.2, 3.15]), 28, A([*STONE, 2.0]))), (w[4][11], (A([STONE[0] - 2.4, -5.6, 1.7]), A([-2.7, 2.2, 3.1]), 26, A([STONE[0] - 1, .4, 1.2]))), (w[4][17], (A([STONE[0] - 2.7, -5.5, 1.6]), A([-3.2, 2.2, 3.1]), 26, A([-3, .4, 1.2]))),
         (V0, (A([dx + 1.3, -5.6, 1.3]), A([dx + .7, 1.2, 3.35]), 27, A([dx + .2, dy - .6, .7]))), (V1, (A([dx + .8, -4.9, 1.15]), A([dx + .3, 1.2, 3.05]), 27, A([dx, dy - .4, .7]))),
         (w[5][5], (A([-4.2, -6.2, 2.0]), A([max(L, 5) - 6.5, 4, 12.2]), 23, A([L - 4, 3, 7]))), (w[5][15], (A([-4.6, -6.3, 1.8]), A([max(L, 4) - 5.6, 4, 12.6]), 22, A([L - 4, 3, 7]))),
         (HALT - .1, (A([-3.6, -5.4, .9]), A([-5.2, 2.6, 6.3]), 23, A([HOME[0], .8, 2.5]))), (w[7][3], (A([-3.9, -4.9, .85]), A([-5.4, 2.6, 6.4]), 23, A([HOME[0], .8, 2.5]))), (w[7][6], (A([-7.6, -6.0, 1.0]), A([-4.3, 3.0, 6.6]), 22, A([-4.5, 2.5, 7]))), (st[8] - .2, (A([-7.9, -6.0, 1.0]), A([-4.3, 3.0, 6.7]), 22, A([-4.5, 2.5, 7]))),
         (w[8][4], (A([-6.2, -6.9, 2.0]), A([-2.2, 4.0, 8.2]), 16, A([-5, 1, 3]))), (DUSK, (A([-6.0, -6.9, 1.9]), A([-2.4, 4.0, 8.0]), 16, A([-5, 1, 3]))), (st[9] + .2, (A([-5.4, -5.2, .95]), A([-5.4, .4, 2.05]), 30, A([-5.5, -1.0, .7]))), (DURATION, (A([-5.35, -5.0, .9]), A([-5.35, .4, 2.2]), 31, A([-5.5, -1.0, .7])))]
    if t <= 0: return K[0][1]
    for (a, x), (b, y) in zip(K, K[1:]):
        if t < b: q = ease(a, b, t); return [mix(m, n, q) for m, n in zip(x, y)]
    return K[-1][1]
def frame(bpy, ctx, S, i, t):
    K = S['K']; h = math.floor(t * 12 + 1e-6) / 12; sh = shake(h); quiet = ease(HALT, HALT + .3, h); night = ease(DUSK, DUSK + 3.4, h); breath = sum(math.exp(-(h - a) * 1.6) * (h > a) for a in (w[7][5] + .3, w[7][13]))
    for e, b, hd, an, lg, ld, k in S['ant']:
        x, y, z, a, s, up, call, mv = ant(k, h); carry = sum(math.sin(math.pi * min(1, max(0, (h - c + .05) / .5))) for c in w[0][8:11]); e.location = (x, y, lz(x, y) + z + (.10 * abs(math.sin(h * 40)) * min(1, sh) if z == 0 else 0) + .10 * carry); e.rotation_euler = (0, 0, a); g = s * (8 if h < STOP + 1 else 6.5); mv = float(mv) * (1 if up < .5 else 0)
        e.scale = (1, 1, 1); b.location.z = .035 * math.sin(g * 2) * mv; b.rotation_euler = (.05 * math.sin(g) * mv, -.10 * up, 0); hd.rotation_euler = (.12 * math.sin(h * 5 + k) * up, -.42 * up - .25 * call * abs(math.sin((h - w[4][6]) * 6.2)), (.35 * math.sin(h * 2.1 + k * 1.7)) * up * (0 if k == HERO and h < V0 else 1) * (.4 if h > OPEN else 1))
        for j, o in enumerate(an): o.rotation_euler = (.0, -.35 * up + .16 * math.sin(h * 7 + j * 1.3 + k) - .3 * call * math.sin(h * 13 + j * 2), .12 * math.sin(h * 5 + j + k))
        for o, sd, q in lg: f = g + math.pi * (q % 2) + (0 if sd > 0 else math.pi); o.rotation_euler = (-sd * .30 * max(0, math.cos(f)) * mv, 0, .42 * math.sin(f) * mv * (1 if sd > 0 else -1) * -1)
        if ld:
            f = max(0, h - (w[1][8] + .06 * abs(k - HERO))); q = min(1, f * 2.6); ld.parent = None; X, Y, _, A, *_ = ant(k, min(h, STOP)); c, n = math.cos(math.pi), math.sin(math.pi); L = (X + .46 * c, Y, lz(X, Y) + .98 + .035 * math.sin(g * 2) * mv + .24 * carry); ld.location = (L[0] + .25 * c * q, L[1] - .55 * q * (1 if k % 2 else -.9), mix(L[2], lz(X, Y) + .16, q * q) + .06 * min(1, sh) * q); ld.rotation_euler = (q * 1.4, 0, math.pi)
    for o, rot, p, g in S['blade']: o.rotation_euler = (rot[0] + g * (.03 * math.sin(h * 1.7 + p) + .09 * sh * math.sin(h * 26 + p) + .10 * breath * math.sin(h * 9 + p)), rot[1] + g * (.03 * math.sin(h * 1.3 + p * 2) + .07 * sh * math.cos(h * 23 + p) - .22 * breath), rot[2])
    for o, z, g, q in S['peb']: o.location.z = z + sum(g * .30 * k * max(0, math.sin(math.pi * min(1, max(0, (h - b) / .3)))) for b, k in BOOM); o.rotation_euler = (q * min(h, HALT) * .4 * (h > w[1][8]), 0, q)
    # the sky on its threads: by day the sun and the clouds, in the evening the stars
    S['sunp'].location = (key(h, [(st[3], 5.5), (st[4], 9.5)]), 38, 21 - 24 * ease(DUSK - .2, DUSK + 2.6, h)); S['sunp'].rotation_euler = (0, .10 * math.sin(h * .9), .06 * math.sin(h * .7))
    for (e, x, j), z in zip(S['cl'], S['cl0']): e.location.x = x + .06 * h; e.location.z = z * .62 + 1 + 60 * ease(DUSK, DUSK + 3, h); e.rotation_euler = (0, 0, .05 * math.sin(h * .8 + j))
    for e, z, d, p in S['star']: e.location.z = z + 45 * (1 - ease(DUSK + .5 + d, DUSK + 2.6 + d, h)); e.rotation_euler = (0, .12 * math.sin(h * 1.1 + p), .5 * math.sin(h * .6 + p))
    for o, e0 in S['sun']: o.data.energy = e0 * mix(1, .16, night); o.data.color = [mix(a, b, night) for a, b in zip(lin('#ffe0ac'), lin('#8fa9e8'))][:3]
    for o, e0 in S['area']: o.data.energy = e0 * mix(1, .30, night)
    S['skym'].inputs['Base Color'].default_value = [mix(a, b, night) for a, b in zip(lin('#f5d9a0'), lin('#33475f'))]; S['skym'].inputs['Emission Color'].default_value = [mix(a, b, night) for a, b in zip(lin('#f5d9a0'), lin('#3a5270'))]; S['skym'].inputs['Emission Strength'].default_value = mix(.38, .30, night); S['bg'].inputs[0].default_value = [mix(a, b, night) for a, b in zip(lin('#cfd9d2'), lin('#5a78b8'))]; S['bg'].inputs[1].default_value = mix(.55, .22, night)
    n = ease(DUSK + 1.2, DUSK + 2.2, h) * (1 + .05 * math.sin(h * 11) + .04 * math.sin(h * 17)); S['lp'].data.energy = 85 * n; S['flame'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 4.5 * n; S['glassm'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .22 * n
    for e, lg, hx, hy, j in S['horse']:
        go = 1 - quiet if h < DUSK else ease(DUSK, DUSK + .8, h); x, y = lead(h) if j == 0 else (hx + line(h, REST), hy); f0 = h * 3.75 + 9 * max(0, min(h, DUSK + 3.4) - DUSK); bob = go * abs(math.sin(h * 3.6 + j)); e.location = (x, y, .22 * bob - .1); e.rotation_euler = (0, 0, math.pi)
        bend = key(h, [(w[7][3] + .1, 0), (w[7][6] + .5, 1), (DUSK - .3, 1), (DUSK + 1.6, 0)]) if j == 0 else 0; S['neck'][j][0].rotation_euler = (0, .07 * math.sin(h * 3.6 * max(go, .25) + j) + 1.42 * bend, 0)
        for g, n in lg:
            f = f0 + j * 1.1 + (0, math.pi, math.pi * 1.5, math.pi * .5)[n]; g.rotation_euler = (0, -.20 * math.sin(f) * go, 0); g.location.z = 11.6 + .9 * max(0, math.cos(f)) * go
            if j == 0 and n == 1:  # the hoof over the little house: up, still, and back down beside it
                u = key(h, [(HALT - 1.1, 0), (HALT + .25, 1), (w[7][3], 1), (w[7][4] + .15, 0)]); g.rotation_euler = (0, mix(g.rotation_euler.y, -.62 + .012 * math.sin(h * 9), u), 0); g.location.z = mix(g.location.z, 13.7, u)
    for B, j in S['bird']:  # they pass by the king's horse while the narrator says he understood the animals
        u = ease(w[5][11] - .3 + .2 * j, w[5][15] + .25 * j, h) * (1 - ease(HALT - 1.5, HALT - .1, h)); a = h * .9 + j * math.pi / 2; x, y = lead(h); B['e'].location = (x - 9.0 - 34 * (1 - u) * (1 if h < HALT - 1.8 else -1.6) + 4.4 * math.cos(a), y - 3.4 + 1.6 * math.sin(a), 9.0 + 1.0 * math.sin(a * 1.4 + j) + (0 if u > .003 else 900) + 4 * (1 - u)); B['e'].rotation_euler = (0, 0, a + math.pi / 2); B['e'].scale = (1.9,) * 3; toys.flap(B, h + j * .4, 10)
    q = ease(CLOSE, CLOSE + .55, t) * (1 - ease(OPEN, OPEN + .9, t)); S['leaf'].location = (1.5 * (1 - q), -.16, 0); S['leaf'].rotation_euler = (0, 2.2 * (1 - q), 0); S['lamp'].data.energy = 9 * (1 - .5 * q) * (1 + .06 * math.sin(h * 9)) * (1 + 1.2 * night); S['glow'].inputs['Emission Strength'].default_value = mix(1.7, 3.2, night)
    for o, a, g in S['dust']: k = h - CLOSE - .5; s = max(0, min(1, k * 6)) * (1 - ease(.25, .8, k)); o.scale = (s * g * 1.6,) * 3; o.location = (DOOR[0] + .1 + (.6 + 1.0 * out(0, .8, k)) * math.cos(a), DOOR[1] - .30 - .3 * abs(math.sin(a)), lz(*DOOR) + .12 + .35 * out(0, .8, k) * g)
    loc, to, lens, foc = camera(t); j = .035 * min(1.3, shake(t)) * np.array([math.sin(t * 61), 0, math.cos(t * 53)]); K.look(S['cam'], loc + j, to + j, 0, focus=tuple(foc), lens=lens)
