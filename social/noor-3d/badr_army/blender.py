"""The army of Makkah on its way (The Wells of Badr): almost a thousand men over the dune, spears, riders, camels that carry jars and a drum, and at night their camp with fires and music.
Nameless men only, from behind, far, or dark against the light with the cloth across the face; nobody is picked out."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
import numpy as np
B = stage.load('al_army', 'alive_army/blender.py'); SHOTS = stage.shots('badr', 'army'); SETTINGS = B.SETTINGS; mix, S_ = stage.mix, stage.soft; TV = ('turban', 'veil'); D = B.D
LOW = dict(B.SUN); SIDE = dict(sun=(.55, -.83), high=.30, power=9., warm=(1., .70, .42)); BACK = dict(sun=(-.86, .50), high=.24, power=9., warm=(1., .66, .38))
NIGHT = dict(sun=(.3, .9), high=.5, power=.10, warm=(.55, .68, 1.), sky=(.006, .012, .034), low=(.020, .026, .046), mid=(.012, .019, .04), gain=1., glow=0.)
AIR = dict(col=(1., .60, .32), far=300., most=.80, power=.92); AIRS = dict(col=(.96, .70, .46), far=700., most=.74, power=.9); AIRN = dict(col=(.05, .06, .10), far=500., most=.6, power=.3)
LIGHT = {'dune': (LOW, AIR, .05), 'iron': (LOW, AIR, .05), 'cups': (SIDE, AIRS, .25), 'halt': (BACK, AIRS, .45), 'march': (LOW, AIR, .30), 'wave': (LOW, AIR, .05), 'spears': (LOW, AIR, .0), 'music': (NIGHT, AIRN, 1.5)}
CAMP = 96.  # where the fires burn, far from the pictures of the day
def drum(I, T, wear, at, r=.24, h=.15, tilt=0., deg=0.):
    """a hand drum: a ring of wood with a skin over it"""
    P = [I.turn((0, 0, 0), [(r * .97, 0), (r, .01), (r, h - .01), (r * .99, h), (r * .95, h), (r * .95, .0), (r * .97, 0)], 'palmwood', (6, 1)), I.turn((0, 0, h - .004), [(.001, .002), (r * .6, .002), (r * .97, .003), (r * 1.012, -.006), (r * 1.015, -.045), (r * 1.004, -.050)], 'parchment', (3, 1)), wear.tube([(r * 1.022 * math.cos(a), r * 1.022 * math.sin(a), h - .040) for a in np.linspace(0, 2 * math.pi, 60)], .005, 'rope', 6)]; c, s = math.cos(tilt), math.sin(tilt); out = []
    for v, *k in P: v = np.asarray(v); out.append((np.stack([v[:, 0] * c + v[:, 2] * s, v[:, 1], -v[:, 0] * s + v[:, 2] * c], -1), *k))
    return T.moved(out, at, deg)
def build(bpy, ctx):
    import cast; add = cast.Cast.add; cast.Cast.add = lambda s, who, *a, **k: add(s, 'horse2' if who == 'horse' else who, *a, **k)  # no metal stirrups
    st = B.build(bpy, ctx); cast.Cast.add = add; K, C, cv = st['K'], st['C'], st['cv']; import cast, town as T, wear, things as I; I.mats(); ns = stage.load('nightset', 'alive_night/blender.py'); G = cv.ground; w = lambda y: float(cv.way(y)); st.update(T=T, now=None, sky=None, w=w, ns=ns); g = np.random.default_rng(8); bpy.context.scene.cycles.transparent_max_bounces = 64
    for o in [o for o in bpy.data.objects if o.type == 'LIGHT']: bpy.data.objects.remove(o)
    st['day'] = [a['o'] for a in C.actors]; J = st['J'] = cast.Cast()  # the camels with the jars, and those who lead them
    for i in range(4):
        y = 146 + i * 1.2; x = w(y) + 8 + i * 4.6; b = J.add('camel', 'walk', ('halter', 'jars') if i % 2 == 0 else ('halter', 'sacks'), at=(x, y + .3 * i, 0), face=270, go=True, phase=i * 17, ground=G, smooth=1, fur=[(1, 1, 1), (.62, .5, .42), (1.2, 1.15, 1.05), (.8, .66, .55)][i]); m = J.add(['man', 'elder'][i % 2], ['m_walk_neutral', 'm_walk_neutral_02'][i % 2], TV, at=(x - 1.75, y + .3 * i + .75, 0), face=270, go=True, phase=i * 9, ground=G, smooth=1, robe=D[i * 2 + 1], head=D[i + 3], mantle='brown'); m['v'] = b['v']
        if i == 0: st['cam1'] = b
    st['drum'] = T.put(drum(I, T, wear, (0, 0, 0), .25, .13, 1.45, -90), 'drum'); st['drum'].rotation_mode = 'XYZ'; st['day'] += [a['o'] for a in J.actors] + [st['drum']]
    # the camp: fires, men who sit and stand round them, camels that lie, cloths on poles, jars, a drum
    N = st['N'] = cast.Cast(); n0 = set(bpy.data.objects); st['fires'] = []; ux, uy = w(CAMP), CAMP; P = []
    for i, (dx, dy) in enumerate(((0, 0), (-7.5, 7.0), (8.5, 9.0), (1.5, 17.5), (-14, 20), (15, 23), (-4, 31), (24, 38), (-22, 40), (9, 46))):
        x, y = ux + dx, uy + dy; z = G(x, y); st['fires'].append(ns.Fire(bpy, T, (x, y, z), 110 if i < 3 else 80, .26, i)); near = i < 4
        for k in range(9 if near else 6):
            a = k / (9 if near else 6) * 6.283 + g.normal() * .12 + .35; r = g.uniform(1.75, 2.3)
            if i == 0 and abs((a + math.pi / 2 + math.pi) % (2 * math.pi) - math.pi) < .55: continue  # room for the camera to see the fire
            xx, yy = x + r * math.cos(a), y + r * math.sin(a); low = k % 3 != 0; mv = ['m_crouch_gestic', 'm_crouch_idle'][k % 2] if low else ['m_gestic_listen_neutral_01', 'm_gestic_talk_neutral_01', 'm_idle_look_around_01'][k % 3]
            N.add('man', mv, TV, at=(xx, yy, 0), face=math.degrees(math.atan2(y - yy, x - xx)) + 90, phase=[0, 23, 47][k % 3], ground=G, smooth=1 if i == 0 else 0, robe=D[int(g.integers(12))], head=D[int(g.integers(12))], mantle=D[int(g.integers(12))], robes=float(k % 2))
        for k in range(2): q = g.uniform(0, 6.3); xx, yy = x + 5.2 * math.cos(q), y + 3 + abs(5.2 * math.sin(q)); N.add('camel', 'low', ('halter', 'ride') if k else ('halter',), at=(xx, yy, 0), face=g.uniform(0, 360), ground=G, phase=k * 24, smooth=0)
    P += drum(I, T, wear, (ux - 1.05, uy - 1.75, G(ux - 1.05, uy - 1.75) + .02), .25, .13, .0, 20) + drum(I, T, wear, (ux - .48, uy - 2.0, G(ux - .48, uy - 2.0) + .075), .20, .10, .42, 250) + T.jar((ux + 1.15, uy - 1.95, G(ux + 1.15, uy - 1.95)), .55, 'clay', 3, 0) + T.jar((ux + 1.6, uy - 1.6, G(ux + 1.6, uy - 1.6)), .42, 'clay', 5, 1) + T.jar((ux - 1.2, uy + .0 + 2.9, G(ux - 1.2, uy + 2.9)), .5, 'clay', 6, 1); W = st['W'] = T.Winds()
    for i, (dx, dy, s) in enumerate(((-8.5, 1.5, 1.), (9.0, 2.5, 1.), (-2, 25, 1.1), (18, 30, 1.2), (-19, 29, 1.2))):
        x, y = ux + dx, uy + dy; z = G(x, y); a, b = 2.3 * s, 1.8 * s; W.add(T.awning((x - a, y - b, z + 1.95), (x + a, y - b, z + 2.05), (x + a, y + b, z + 1.15), (x - a, y + b, z + 1.10), .22, seed=i, amp=1.1), ['dye-rust', 'hide', 'dye-cream', 'hide2', 'dye-olive'][i], (6, 4)); P += [wear.tube([(x + sx * a, y + sy * b, z - .2), (x + sx * a, y + sy * b, z + h)], .04, 'pole', 8) for sx in (-1, 1) for sy, h in ((-1, 2.1), (1, 1.2))] + [wear.tube(wear.rope((x + sx * a, y - b, z + 2.0), (x + sx * (a + .9), y - b - 1.1, G(x + sx * (a + .9), y - b - 1.1)), .04), .010, 'rope', 5) for sx in (-1, 1)] + wear.roll((x, y + .4, z + .12), 1.4, .12, 'rug', 'rollend', (1, .1, 0), i)
    T.put(P, 'campthings'); st['smoke'] = [T.smoke(None, (f.at[0], f.at[1], f.at[2] + .3), 6., .5, .22, (.55, .34, .20), i) for i, f in enumerate(st['fires'][:6])]; st['camp'] = [o for o in bpy.data.objects if o not in n0]
    st['far'] = cv.Dust(80, lambda k, t: (w(212) + 44 + 34 * math.sin(k * 12.9), 212 + 40 * math.sin(k * 4.7), G(w(212) + 44, 212) + .2), col=(1., .78, .54), size=(1.2, 7.), dens=.30, life=4.5, seed=9); st['feet'] = cv.Dust(110, lambda k, t: (w(180) + 12 + 14 * math.sin(k * 7.3) - .6 * t, 177.6 + 2.2 * math.sin(k * 3.7), G(w(180) + 12, 178)), size=(.2, 1.6), dens=.40, life=2.2, seed=5); st['day'] += st['far'].o + st['feet'].o + st['dust'].o; T.finish(); return st
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']; cv, C, T, w, G = st['cv'], st['C'], st['T'], st['w'], st['cv'].ground; night = n == 'music'
    if st['now'] != n:
        st['now'] = n; L, A, e = LIGHT[n]; st['sky'] = cv.heaven(old=st['sky'], **L); night and st['ns'].night(bpy, st['sky']['w']); T.haze(**A); T.finish(); bpy.context.scene.view_settings.exposure = e; [setattr(o, 'hide_render', night) for o in st['day']]; [setattr(o, 'hide_render', not night) for o in st['camp']]
        for k, ns in (('dust', ('dune', 'iron', 'wave', 'spears')), ('far', ('halt',)), ('feet', ('march',))): [setattr(o, 'hide_render', n not in ns) for o in st[k].o]
    aim = lambda a, b, to, to2=None, k=u, **v: stage.aim(st['K'], st['cam'], k, a, b, to, to2, **v); st['cam'].data.clip_end = 6000; y = 219; x = w(y); g = lambda d, y: G(w(y) + d, y); t0 = {'dune': 0., 'iron': 1.5, 'halt': 2., 'march': 1., 'wave': 4., 'spears': 3.}.get(n, 0.)
    if n == 'dune': loc = aim((x - 13, y, g(-13, y) + 1.05), (x - 13, y + 2.6, g(-13, y) + 1.75), (x + 37, y + 2.5, g(-13, y) + 6.8), (x + 37, y + 5, g(-13, y) + 6.8), lens=52, fs=4., sharp=38)
    if n == 'iron': loc = aim((x + 6, y + 6, g(6, y + 6) + 1.25), (x + 6, y + 7.2, g(6, y + 6) + 1.35), (x + 24, y + 8, g(20, y + 8) + 3.0), lens=95, fs=3.2, sharp=17)
    if n == 'halt': loc = aim((x + 86, y - 46, g(60, y - 30) + 17), (x + 80, y - 40, g(60, y - 30) + 18), (x + 22, y + 6, g(20, y)), lens=34, fs=8., sharp=70)
    if n == 'march': X = w(176) + 15.5; loc = aim((X, 172.2, G(X, 172.2) + .42), (X - .8, 172.4, G(X, 172.4) + .50), (X + 3.2, 190, G(X, 186) + 2.9), lens=28, fs=5., sharp=8.)
    if n == 'wave': loc = aim((x + 1, y - 14, g(1, y - 14) + 1.5), (x + .4, y - 12.6, g(1, y - 13) + 1.6), (x + 30, y - 3, g(28, y - 3) + 2.6), lens=70, fs=3.6, sharp=22)
    if n == 'spears': loc = aim((x + 5, y - 32, g(5, y - 32) + .95), (x + 5, y - 31.4, g(5, y - 32) + 1.1), (x + 30, y - 24, g(28, y - 24) + 2.2), (x + 30, y - 24, g(28, y - 24) + 8.0), lens=48, fs=4., sharp=20)
    if n == 'cups':
        b = st['cam1']; st['J'].set(tt + 2.); p = b['o'].location; loc = aim((p.x - .3, 141.9, G(p.x, 142) + 1.55), (p.x - .3, 142.2, G(p.x, 142) + 1.6), (p.x + .5, 146.2, p.z + 1.62), k=u, lens=42, fs=3.2, sharp=(p.x, 145.8, p.z + 1.5)); s = .05 * math.sin(tt * 5.3); d = st['drum']; d.location = (p.x + .62, p.y - .58, p.z + 1.36 + .02 * math.sin(tt * 10.6)); d.rotation_euler = (s, .04 * math.sin(tt * 5.3 + 1), 0)
    if night:
        ux, uy = w(CAMP), CAMP; loc = aim((ux - .75, uy - 5.6, G(ux, uy - 5) + .85), (ux - .45, uy - 5.0, G(ux, uy - 5) + .95), (ux + .3, uy + 4, G(ux, uy) + 1.1), lens=29, fs=4., sharp=4.6); st['N'].set(tt + 2); [f(tt + 3, loc) for f in st['fires']]; [f(tt + 5, loc) for f, _ in st['smoke']]; st['W'].set(t)
    elif n != 'cups':
        C.set(tt + t0)
        for a in C.actors:
            if 'on' in a: b = a['on']['o']; a['o'].location = b.location; a['o'].location.z += a['up']; a['o'].rotation_euler = b.rotation_euler
        st['dust'](tt + 6, loc); st['far'](tt + 6, loc); st['feet'](tt + 6, loc)
    if st.get('nr') != n: st['nr'] = n; [setattr(z, 'show_render', math.dist(a['o'].location[:2], loc[:2]) < 6.5) for c in (C, st['J'], st['N']) for a in c.actors for z in a['o'].modifiers]
