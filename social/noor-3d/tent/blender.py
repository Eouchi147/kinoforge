"""A leather tent in the desert (The Last Days, "The six signs in the tent"): from outside at dusk, inside by one lamp, and the way in. Nobody, no shadow of anybody; metres."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kit3d import *
from heavens import *
from lands import camera_move
SETTINGS = {'samples': 80, 'look': 'AgX - Medium High Contrast', 'exposure': .6, 'max_bounces': 8}; EACH = 10.
def V(sky, a, b, lens=(32, 34), stop=5.6, **k): return dict(sky=sky, a=a, b=b, lens=lens, stop=stop, k=k)
SHOTS = [
 V('dusk', ((-2.6, -7.2, 1.35), (.15, 0, 1.45)), ((-1.2, -6.0, 1.25), (.08, 0, 1.4)), (34, 36), toward=(-.6, 1), sun=1.6, height=.07, moon=1.6, moonto=(.5, .7, -.5)),   # 0 the tent from outside, a lamp in it
 V('dusk', ((-.95, -1.25, 1.10), (-.30, .8, .42)), ((-.62, -1.05, 1.02), (-.30, .8, .40)), (28, 30), toward=(-.6, 1), sun=1.6, height=.07, moon=1.2, moonto=(.5, .7, -.5)),   # 1 inside: a mat, a lamp, a waterskin
 V('dusk', ((.35, 1.5, .85), (.0, -2.2, .80)), ((.12, 1.1, .82), (.0, -2.2, .80)), (26, 27), toward=(.15, -1), sun=1.6, height=.07, moon=1.2, moonto=(.5, .7, -.5))]        # 2 the low way in, seen from inside
DURATION = EACH * len(SHOTS)
def build(bpy, ctx):
    K = Kit(bpy); H = Heavens(K, 3000.); G = []; rng = np.random.default_rng(6); g = lambda *o: (G.extend(x for x in o if x), o[0])[1]
    sand = tile(K, 'sand', 'sand_01', 2.2, '#c08c5c', .95, .8, haze=None) if False else tile(K, 'sand', 'sand_01', 2.2, '#c08c5c', .95, .8)
    q = np.concatenate([-np.geomspace(900, 7, 90), np.linspace(-6.8, 6.8, 280), np.geomspace(7, 900, 90)]); X, Y = np.meshgrid(q, q); r = np.hypot(X, Y); ht = lambda X, Y: .05 * (noise(X * .9, Y * .9, 3, 5) - .5) + np.clip((np.hypot(X, Y) - 12) / 60, 0, 1) * 3.2 * (noise(X / 34, Y / 34, 4, 4) - .42) + np.clip((np.hypot(X, Y) - 200) / 600, 0, 1) * 42 * noise(X / 210, Y / 210, 5, 5, ridge=True)
    g(K.grid('gd', X, Y, ht(X, Y), sand)); lea = K.mat('lea', '#6e4026', .55, bump=(26, .55, .006)); lea2 = K.mat('lea2', '#50301e', .6, bump=(22, .6, .006)); wood = tile(K, 'wood', 'wood_table_worn', .8, '#6a4a30', bump=1.2); hem = K.mat('hemp', '#b08d5c', .95, bump=(220, .8, .003)); seam = K.mat('seam', '#2c1a10', .7)
    top = lambda x, y: 1.98 - .10 * np.sin(np.pi * (x + 1.7) / 3.4 * 2) ** 2 - .62 * np.abs(y / 1.9) ** .82 - .13 * np.sin(np.pi * np.clip(np.abs(y) / 1.9, 0, 1)) + .012 * noise(x * 3, y * 3, 7, 3)
    x, y = np.meshgrid(np.linspace(-1.95, 1.95, 240), np.linspace(-1.9, 1.9, 240)); roof = g(K.grid('roof', x, y, top(x, y), lea)); m = roof.modifiers.new('t', 'SOLIDIFY'); m.thickness = .006
    for s in range(-2, 3):  # the hides are sewn together
        for k in range(0, 120): yy = -1.88 + k * .0316; xx = s * .78 + .02 * math.sin(yy * 3 + s); z = float(top(np.array([[xx]]), np.array([[yy]]))[0, 0]); g(K.box('st', (.030, .005, .004), seam, 0, loc=(xx, yy, z + .005)))
    def wall(pts, bot, mt, n=120, sw=.05, seed=0):  # hides that hang from the roof's edge to the sand
        p = np.array(pts, float); u = np.linspace(0, 1, n); c = np.stack([np.interp(u, np.linspace(0, 1, len(p)), p[:, i]) for i in (0, 1)], 1); d = np.gradient(c, axis=0); d /= np.linalg.norm(d, axis=1)[:, None]; w = np.linspace(0, 1, 40); v = []
        for zq in w:
            for i in range(n): tz = float(top(np.array([[c[i, 0]]]), np.array([[c[i, 1]]]))[0, 0]) - .004; f = sw * zq * math.sin(u[i] * n * .22 + seed) + .02 * zq * math.sin(u[i] * n * .5 + seed * 2); v.append((c[i, 0] - d[i, 1] * f, c[i, 1] + d[i, 0] * f, tz + (bot - tz) * zq))
        o = g(K.mesh('wall', v, [(a * n + b, a * n + b + 1, (a + 1) * n + b + 1, (a + 1) * n + b) for a in range(39) for b in range(n - 1)], mt)); t = o.modifiers.new('t', 'SOLIDIFY'); t.thickness = .005; return o
    wall([(-1.93, -1.88), (-1.93, 1.88)], -.03, lea2, seed=1); wall([(1.93, 1.88), (1.93, -1.88)], -.03, lea2, seed=2); wall([(-1.93, 1.88), (1.93, 1.88)], -.03, lea2, seed=3); wall([(-1.93, -1.88), (-.50, -1.88)], -.03, lea2, 60, seed=4); wall([(.52, -1.88), (1.93, -1.88)], -.03, lea2, 60, seed=5)
    def rod(p, q, r, mt): import mathutils; v = mathutils.Vector(q) - mathutils.Vector(p); o = g(K.lathe('rod', [(0, 0), (r, 0), (r * .9, v.length), (0, v.length)], mt, 16, loc=p)); o.rotation_euler = v.to_track_quat('Z', 'Y').to_euler(); return o
    for px in (-1.7, 0, 1.7): rod((px, 0, -.05), (px + .01, 0, 2.03), .032, wood)
    for sx, sy in ((-1.93, -1.88), (1.93, -1.88), (-1.93, 1.88), (1.93, 1.88), (-.5, -1.88), (.52, -1.88)): z = float(top(np.array([[sx]]), np.array([[sy]]))[0, 0]); rod((sx, sy, -.05), (sx, sy, z + .04), .022, wood); ex, ey = sx * 1.75 if abs(sx) > 1 else sx * 1.6, sy * 1.85; rod((sx, sy, z), (ex, ey, .02), .005, hem); rod((ex, ey, -.05), (ex * 1.02, ey * 1.03, .14), .014, wood)
    # inside: a mat of palm, a saddle rug, a lamp, a waterskin on its pole, a wooden bowl
    a, b = np.meshgrid(np.linspace(-1.0, 1.0, 220), np.linspace(-.65, .65, 150)); g(K.grid('mat', a, b, .012 + .004 * np.sin(a * 190) * np.sin(b * 190), K.mat('mat', '#b89a62', .85, bump=(140, .6, .002)), loc=(-.35, .75, .03))); g(K.box('rug', (.9, 1.3, .018), tile(K, 'rug', 'rough_linen', .35, '#7a2f24', rough=.98, bump=1.6), .006, loc=(1.15, .85, .045), rot=(0, 0, .06)))
    clay = K.mat('clay', '#b5653f', .8, bump=(60, .3, .002)); lx, ly = -.42, .55; g(K.lathe('lamp', [(0, 0), (.045, 0), (.062, .012), (.066, .026), (.050, .040), (.020, .044), (.016, .036), (0, .034)], clay, 80, loc=(lx, ly, .05)), K.lathe('noz', [(0, 0), (.018, 0), (.015, .055), (0, .055)], clay, 30, loc=(lx + .045, ly, .074), rot=(0, math.pi / 2, 0)))
    fl = K.mat('fl', '#ffb04e', 1, emit=26); g(K.lathe('flame', [(0, 0), (.0075, .012), (.0085, .022), (.0045, .044), (0, .062)], fl, 30, loc=(lx + .10, ly, .080)), K.point((lx + .10, ly, .125), 52, '#ffab58', .018))
    g(K.lathe('bowl', [(0, 0), (.05, 0), (.055, .008), (.105, .05), (.12, .075), (.113, .076), (.095, .052), (.04, .014), (0, .012)], wood, 90, loc=(.12, .62, .045))); dt = K.mat('date', '#4a2413', .3, bump=(40, .5, .003), Coat_Weight=.4); [g(K.lathe('d', [(0, -.019), (.006, -.017), (.0098, -.006), (.0098, .006), (.006, .017), (0, .019)], dt, 14, loc=(.12 + rng.normal(0, .028), .62 + rng.normal(0, .028), .068 + .006 * (i % 4)), rot=(rng.uniform(1.2, 1.9), 0, rng.uniform(0, 6)))) for i in range(16)]
    sk = g(K.lathe('skin', [(0, 0), (.05, .01), (.115, .10), (.135, .20), (.11, .32), (.055, .42), (.026, .47), (.030, .50), (0, .50)], lea, 60, loc=(-1.62, .16, .72))); sk.scale = (.72, 1., 1.); rod((-1.62, .16, 1.21), (-1.69, .0, 1.62), .004, hem)
    [g(K.box('fold', (.44, .32, .045), tile(K, 'wl%d' % i, 'rough_linen', .2, c, rough=.98, bump=1.5), .02, loc=(.0 - .95, 1.42, .06 + i * .046), rot=(0, 0, .05 * i))) for i, c in enumerate(('#6d6a52', '#cdbd98', '#8a5a3a'))]
    return dict(K=K, H=H, G=G, cam=K.cam(32, 5.6))
def shot(S, n, u):
    s = SHOTS[n]; K = S['K']
    if S.get('n') != n: S['n'] = n; S['H'].set(s['sky'], **s['k']); K.b.context.scene.cycles.samples = SETTINGS['samples']
    e, q = camera_move(s, u); c = S['cam'].data; c.dof.use_dof = True; c.dof.focus_distance = float(np.linalg.norm(q[1] - q[0])); c.dof.aperture_fstop = s['stop']; K.look(S['cam'], tuple(q[0]), tuple(q[1]), lens=mix(*s['lens'], e))
def frame(bpy, ctx, S, i, t): n = min(len(SHOTS) - 1, int(t / EACH)); shot(S, n, (t - n * EACH) / EACH)
