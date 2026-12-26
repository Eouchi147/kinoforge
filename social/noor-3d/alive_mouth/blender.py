"""From the dark of the small cave, low: the feet of the men who search pass the opening, one of them stops, sand trickles down (the trailer and The Road, 'they will see us').
Nobody inside is shown and nothing stands for them; the men outside are nameless and seen up to the belt."""
import importlib.util, math, os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, '..', 'alive'), os.path.join(H, '..')]
SHOTS = [dict(name='feet', dur=4.1)]
SETTINGS = {'samples': 32, 'look': 'AgX - Medium High Contrast', 'exposure': .35, 'max_bounces': 5, 'denoising_prefilter': 'FAST'}
SUN = dict(sun=(-.42, .80), high=.62, power=10., warm=(1., .78, .54), sky=(.20, .38, .70), low=(.90, .72, .52), mid=(.66, .66, .66))
def rock(T, cast, name, size, tint):
    x = cast.Net(name, .95); A = f'{H}/../assets/rock_boulder_dry/'; p = T.pos(x, 1 / size); c = x.mul(x.tex(A + 'diff.jpg', vec=p, box=True).outputs[0], tint); x.l(x.mul(c, x.ramp(x.noise(T.pos(x, 1.), .9, 6), [(.3, (.66, .62, .58)), (.7, (1.12, 1.08, 1.04))])), x.p.inputs['Base Color']); x.l(x.bump(x.noise(T.pos(x, 1.), 34, 7), .012, 1., x.bump(x.tex(A + 'disp.jpg', True, p, True).outputs[0], .05)), x.p.inputs['Normal']); return x.m
def build(bpy, ctx):
    sp = importlib.util.spec_from_file_location('cv', os.path.join(H, '..', 'alive_caravan', 'set.py')); cv = importlib.util.module_from_spec(sp); sp.loader.exec_module(cv); import cast, town as T, wear
    from kit3d import Kit, noise, prop
    bpy.context.scene.cycles.transparent_max_bounces = 32; K = Kit(bpy); C = cast.Cast(); cv.heaven(**SUN); g = np.random.default_rng(8)
    gr = lambda x, y: .10 * T.nz(np.asarray(x) * .35 + 4, np.asarray(y) * .35, 3) + .035 * T.nz(np.asarray(x) * 1.7, np.asarray(y) * 1.7, 4) + .10 + np.clip(np.asarray(y), 0, 40) * .035
    # the opening: a low wide gap between leaning rocks; the walls open toward us
    a = np.linspace(0, 2 * math.pi, 460, endpoint=True); s = np.concatenate([np.linspace(-.34, 0, 40)[:-1], np.linspace(0, 1, 260)]); A, S = np.meshgrid(a, s); wob = 1 + .10 * np.sin(A * 3 + .6) + .06 * np.sin(A * 5 + 2.) + .03 * np.sin(A * 11 + 1); w, h = 1.42 * wob, .56 * wob * (1 + .22 * np.sin(A * 2 + .9)); sq = lambda v, e: np.sign(v) * np.abs(v) ** e
    k = np.where(S > 0, 1 + 1.9 * np.abs(S) ** .72, 1 + 1.1 * np.abs(S)); X = w * k * sq(np.cos(A), .86); Z = .52 + h * k * sq(np.sin(A), .80) * np.where(np.sin(A) < 0, .92, 1.15); Y = np.where(S > 0, -3.4 * S, -S * 1.9)
    n = noise(X * .9 + 7, Z * .9 + Y * .8 + 3, 5, 7, .55, ridge=True); n2 = noise(X * 3.1 + 2, Z * 3.1 + Y * 2.7 + 5, 6, 6, .55); r = np.hypot(X, Z - .52) + 1e-6; q = (.34 * (n - n.mean()) + .09 * n2) * np.clip(.35 + np.abs(S) * 2.2, 0, 1); X = X + X / r * q; Z = Z + (Z - .52) / r * q; Y = Y + .28 * n2 * np.clip(np.abs(S) * 3, 0, 1); o = K.grid('mouth', X, Y, np.maximum(Z, -.35), rock(T, cast, 'rock', 2.2, (.92, .70, .52)))
    x = np.concatenate([-np.geomspace(3, 260, 50)[::-1], np.linspace(-2.9, 2.9, 180), np.geomspace(3, 260, 50)]); y = np.concatenate([np.linspace(-3.6, 5, 240), np.geomspace(5.1, 420, 90)]); X, Y = np.meshgrid(x, y); far = np.clip((Y - 9) / 60, 0, 1); K.grid('ground', X, Y, gr(X, Y) - .10 * np.clip(-Y, 0, 1) - far * 9 + far * 5 * T.nz(X * .03, Y * .03, 6), T.mat('street')); hi = importlib.util.spec_from_file_location('mk', os.path.join(H, '..', 'alive_market', 'set.py')); mk = importlib.util.module_from_spec(hi); hi.loader.exec_module(mk); hh = mk.hills(9, 150., 1400.); hh.location = (0, 30, -26); hh.scale.z = .75
    for i in range(46):  # stones on the threshold and outside
        m = prop(K, ['namaqualand_boulder_02', 'namaqualand_boulder_05', 'rock_09'][i % 3])
        if not m: continue
        xx, yy = g.uniform(-3.4, 3.4), g.uniform(-1.1, 9) if i % 3 else g.uniform(-1.4, .3); z = .05 * 7 ** g.random() * (1 if yy < 2.4 else 2.4) / max(m['size'])
        if .5 < yy < 2.3 and abs(xx) < 2.6: z *= .4
        K.add('stone', m, loc=(xx, yy, float(gr(xx, yy)) - .02 - .10 * min(1, max(0, -yy))), rot=(g.uniform(-.3, .3), g.uniform(-.3, .3), g.uniform(0, 6))).scale = (z,) * 3
    gz = lambda x, y: float(gr(x, y))
    C.add('elder', 'm_idle_look_around_01', ('turban', 'veil'), at=(.34, 1.25, 0), face=22, ground=gz, robe='wool', head='madder', phase=20, robes=1.)  # the one who stops
    for i, (who, mv, x0, y0, go, rb) in enumerate((('man', 'm_walk_neutral', 2.3, 1.75, 270, 'olive'), ('man', 'm_walk_slow_01', 4.3, 2.2, 268, 'rust'), ('elder', 'm_walk_stroll_01', 6.6, 1.9, 272, 'indigo'), ('man', 'm_walk_neutral', -5.5, 3.6, 95, 'wool'), ('elder', 'm_walk_neutral_02', 8.2, 4.6, 264, 'sand'))): C.add(who, mv, ('turban', 'veil', 'spear'), at=(x0, y0, 0), face=go, go=True, ground=gz, robe=rb, head='linen', phase=i * 7, cloak=i == 1, mantle='brown')
    grains = [K.add('grain', prop(K, 'rock_09'), loc=(0, 0, -9)) for _ in range(46)]; G = [(g.normal() * .10 + .42 + (i % 3) * .06, -.10 + g.normal() * .05, g.uniform(1.75, 2.75) + (.9 if i % 4 == 0 else 0), g.uniform(.006, .017)) for i in range(46)]
    for o_, q_ in zip(grains, G): o_.scale = (q_[3] / max(o_.data['size']),) * 3
    dust = cv.Dust(60, lambda k, t: (g_ := np.random.default_rng(k), (g_.uniform(-1.6, 1.6), g_.uniform(-.4, 2.6), .25 + g_.uniform(0, .5)))[1], size=(.25, 1.1), dens=.16, life=3.2, seed=4); T.haze(col=(.92, .74, .54), far=240., most=.80); T.finish(); return dict(K=K, C=C, cam=K.cam(30, 2.8), dust=dust, grains=grains, G=G)
def frame(bpy, ctx, st, i, t):
    u = t / 4.1; c = st['cam']; loc = (-.34 + .10 * u, -2.75 + .30 * u, .47); st['K'].look(c, loc, (.10, 1.2, .60)); c.data.lens = 29; c.data.dof.aperture_fstop = 2.8; c.data.dof.focus_distance = 3.9; st['C'].set(t + .4); st['dust'](t + 5, loc)
    for o, (x, y, a, s) in zip(st['grains'], st['G']): q = t - a; z = 1.10 - 4.9 * q * q if q > 0 else 9; o.location = (x, y, max(z, .09) if q > 0 else 9); o.rotation_euler = (q * 7, q * 5, 0)
