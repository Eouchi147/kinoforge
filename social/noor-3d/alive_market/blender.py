"""The market of Makkah, about the year 600: six pictures cut to the narrator's words (The Cave, 'If you are rich here, life is good').
Everybody in it is nameless, seen from behind or with the head cloth drawn across the face."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
SHOTS = [dict(name=n, dur=d) for n, d in (('rich', 2.75), ('silk', 1.625), ('spice', 1.0), ('leather', 1.375), ('poor', 2.625), ('owned', 3.875))]
SETTINGS = {'samples': 24, 'look': 'AgX - Medium High Contrast', 'exposure': .55, 'max_bounces': 4, 'denoising_prefilter': 'FAST'}
P = dict; COL = ['linen', 'wool', 'sand', 'rust', 'grey', 'cream', 'teal', 'olive', 'madder', 'indigo', 'saffron', 'brown']
def dress(i, **k): return {**dict(robe=COL[i % 12], head=COL[(i * 5 + 3) % 12], mantle=COL[(i * 7 + 1) % 12], robes=float(i % 3 == 0), mantles=float(i % 2), phase=(i * 7) % 24), **k}
M_, E_, W_ = 'man', 'elder', 'woman'; TV = ('turban', 'veil')
def walkers(n, y0, dy, seed=0, away=.5, wide=1.7):
    """people of the town going up and down the street; those who come toward us have the cloth across the face"""
    g = np.random.default_rng(seed); L = []; last = 9.
    for i in range(n):
        k = i % 7; who = (E_, M_, W_, E_, M_, E_, W_)[k]; x = g.uniform(-wide, wide)
        if abs(x - last) < .8: x = -x
        last = x; go = g.random() < away; mv = {E_: 'm_walk_stroll_01' if i % 2 else 'm_walk_neutral_02', M_: 'm_walk_neutral' if i % 2 else 'm_walk_slow_01', W_: 'f_walk_neutral' if i % 2 else 'f_walk_stroll_01'}[who]
        L.append((who, mv, () if who == W_ else TV if i % 3 else ('band', 'veil'), x, y0 + i * dy, (180 if go or who == W_ else 0) + g.normal() * 4, dress(i + seed, go=True, cloak=who != W_ and i % 5 < 2)))
    return L
HALTER = ('halter',)
CROWD = {
    'rich': [(E_, 'm_walk_neutral_02', ('turban',), -.55, 2.9, 180, dress(0, go=True, cloak=True, robe='cream', head='cream', mantle='madder', mantles=1.)), (M_, 'm_walk_slow_01', ('turban',), .95, 5.4, 183, dress(1, go=True, cloak=True, mantle='teal', head='saffron')), ('camel', 'walk', ('silk', 'halter'), .15, 9.6, 180, P(go=True)), (E_, 'm_walk_stroll_01', ('turban',), 1.05, 11.8, 180, dress(3, go=True, head='madder')),
             (W_, 'f_walk_neutral', (), -1.75, 7.4, 178, dress(2, go=True, robe='indigo')), (M_, 'm_walk_neutral', TV, -1.25, 15.2, 2, dress(5, go=True)), (E_, 'm_idle_look_around_01', TV, -2.05, 8.7, 70, dress(6, cloak=True)), (M_, 'm_gestic_talk_neutral_01', TV, 1.75, 8.3, -70, dress(7)), (M_, 'm_work_table', TV, 3.15, 5.0, 90, dress(9)), (M_, 'm_crouch_gestic', TV, -3.25, 4.5, -80, dress(10)), ('goat', 'walk', (), -1.55, 4.5, 176, P(go=True)), ('goat2', 'walk', (), -2.0, 3.7, 171, P(go=True, phase=8)), ('donkey', 'walk', ('panniers',), .9, 20.5, 1, P(go=True)), ('hen', 'rest', (), 1.9, 4.2, 40, P()), ('hen', 'rest', (), 2.05, 4.9, 200, P())] + walkers(16, 17., 1.35, 3),
    'silk': [(W_, 'f_gestic_talk_neutral_01', (), 1.42, 14.05, 118, dress(2, robe='indigo')), (E_, 'm_gestic_presentation_right_01', TV, 3.3, 14.6, 40, dress(6, robe='olive', head='saffron')), (W_, 'f_idle_look_around_01', (), .95, 15.6, 110, dress(2, robe='plum')), (W_, 'f_gestic_talk_neutral_01', (), .55, 16.5, 100, dress(9, robe='sand'))] + walkers(12, 17.5, 1.4, 11, .7, 1.2),
    'spice': [(M_, 'm_crouch_gestic', TV, 2.12, 5.0, 8, dress(10, robe='olive', head='indigo')), (W_, 'f_hold_bag_idle_01', (), .7, 5.6, 120, dress(3, robe='rust'))] + walkers(9, 7.5, 1.5, 21, .7, 1.4),
    'leather': [(M_, 'm_work_mid', TV, -3.35, 10.4, -20, dress(3, robe='brown', head='rust')), (E_, 'm_gestic_talk_relaxed_01', TV, -1.35, 11.7, -60, dress(4, cloak=False, robe='cream', head='teal')), ('goat', 'walk', (), -1.75, 9.75, 100, P(go=True)), ('goat2', 'walk', (), -2.55, 10.0, 98, P(go=True, phase=9)), ('camel', 'walk', ('sacks', 'halter'), 1.0, 15.5, 0, P(go=True))] + walkers(10, 14., 1.5, 31, .7, 1.4),
    'poor': [(M_, 'm_gestic_listen_neutral_01', ('veil',), -2.02, 16.62, -88, dress(4, robe='grey', head='wool', robes=0.)), (E_, 'm_work_table', TV, -3.62, 16.45, 88, dress(1, robe='saffron', head='madder', robes=1.)), (M_, 'm_gestic_listen_neutral_01', TV, -.5, 19.3, -120, dress(5, cloak=True, mantle='indigo'))] + walkers(12, 20.5, 1.4, 41, .7, 1.7),
    'owned': [(M_, 'm_walk_slow_01', ('veil', 'burden'), .10, 9.0, 180, dress(4, go=True, robe='grey', head='wool', robes=0., phase=6)), ('camel', 'walk', ('ride', 'halter'), .0, 12.9, 180, P(go=True, phase=5)), (E_, 'm_walk_stroll_01', ('turban',), -1.6, 14.2, 178, dress(6, go=True, cloak=True, mantle='brown')), (W_, 'f_walk_slow_01', (), 1.7, 15.5, 180, dress(3, go=True, robe='indigo')), (E_, 'm_idle_look_around_01', TV, 2.3, 10.6, 200, dress(8, cloak=True, mantle='sand')), ('goat', 'stand', (), -2.15, 10.3, 62, P()), ('sheep', 'stand', (), -2.7, 11.9, 40, P(phase=20)), ('camel', 'low', ('halter',), 2.0, 17.4, 230, P())] + walkers(9, 18.5, 1.6, 51, .9, 1.7)}
RIDER = {'owned': (E_, 'ride', ('turban',), .0, 12.9, 180, dress(0, robe='cream', head='cream', robes=0., phase=5))}
S_ = lambda u: u * u * (3 - 2 * u)
def cam(name, t, d):
    """camera: place, aim, lens, f-stop, distance of what is sharp"""
    u = t / d; e = S_(u); mix = lambda a, b, k=e: tuple(p + (q - p) * k for p, q in zip(a, b))
    if name == 'rich': return mix((-1.15, -.75, 1.35), (-.35, 1.7, 1.62), u), mix((.1, 9., 1.55), (.0, 11.5, 1.75), u), 32, 3.2, 3.7
    if name == 'silk': return mix((.05, 11.55, 1.40), (.55, 11.95, 1.46), u), mix((1.95, 13.7, 1.52), (2.15, 13.9, 1.45), u), 38, 2.4, 2.45
    if name == 'spice': return mix((.98, 1.75, 1.02), (1.22, 2.12, .80), u), mix((2.65, 3.7, .32), (2.65, 3.85, .34), u), 35, 2.2, mix((2.5,), (2.05,), u)[0]
    if name == 'leather': return mix((-.15, 7.3, 1.32), (-.45, 7.5, 1.25), u), mix((-2.0, 10.4, 1.12), (-2.1, 10.2, 1.12), u), 32, 2.8, 3.1
    if name == 'poor': return mix((-2.72, 14.62, 1.06), (-2.62, 14.80, 1.14), u), mix((-2.78, 16.4, .86), (-2.74, 16.5, 1.0), u), 33, 2.0, mix((1.1,), (1.85,), S_(min(1, max(0, (u - .25) / .4))))[0]
    if name == 'owned': return mix((-.75, 5.6, .62), (-.55, 6.7, .72), u), mix((.05, 12, 1.25), (.05, 14, 1.45), u), 36, 3.2, 3.6
LIGHT = {'rich': dict(exp=.8), 'leather': dict(sun=(.62, .62), high=.66, exp=.75), 'spice': dict(exp=.65), 'owned': dict(sun=(.10, .99), high=.20, power=8.5, warm=(1., .55, .26), exp=.65, air=dict(col=(.95, .55, .28), far=230., most=.80)), 'poor': dict(sun=(.30, .80), high=.60, exp=.7), 'silk': dict(sun=(-.35, .85), high=.60)}
def build(bpy, ctx):
    import set as M, town as T, cast
    m = M.Market(); st = P(m=m, M=M, T=T, cast=cast, now=None, sets={}); f, o = T.smoke(None, (3.1, 21, .9), 5, .4, .6); m.S.append(f); st['doves'] = M.Doves(14, (-3, 34, 7.5), (2, 18, 6.2), 6, 1.6, 1.2)
    # coins on the lender's table: worn silver and gold, no picture on them
    g = np.random.default_rng(5); p = []
    from town import box, put
    import wear
    p += T.table((-2.98, 16.35, 0), 1.7, .95, .66, 90, 7)
    for i in range(5): p += T.jar((-3.25 + .13 * (i % 2), 17.0 + .1 * i - .25, .69), .2 + .05 * (i % 3), 'brass', i, i % 3)
    for i in range(30):
        x, y = -2.62 - g.uniform(0, .46), 15.62 + g.uniform(0, .62); n = int(g.integers(3, 15))
        for k in range(n): q = np.array([x + g.normal() * .0012, y + g.normal() * .0012, .668 + k * .0024]); a = np.linspace(0, 2 * math.pi, 22, endpoint=False); r = .0135; ring = lambda rr, z: np.stack([q[0] + rr * np.cos(a), q[1] + rr * np.sin(a), 0 * a + q[2] + z], -1); p.append(wear.grid(np.stack([ring(.0005, 0), ring(r, 0), ring(r * 1.02, .0011), ring(r, .0022), ring(r * .86, .0021), ring(.0005, .0019)]), 'coin' if i % 3 else 'silver', True))
    for i in range(80): q = np.array([-2.60 - g.uniform(0, .55), 15.55 + g.uniform(0, 1.0), .669]); a = np.linspace(0, 2 * math.pi, 20, endpoint=False); ring = lambda rr, z: np.stack([q[0] + rr * np.cos(a), q[1] + rr * np.sin(a), 0 * a + q[2] + z], -1); p.append(wear.grid(np.stack([ring(.0005, 0), ring(.0135, 0), ring(.0135, .0022), ring(.0005, .0019)]), 'coin' if i % 3 else 'silver', True))
    p.append(wear.sack((-3.16, 15.78, .75), (.13, .14, .15), 'leather', 3, sag=.4)); p.append(wear.sack((-3.2, 16.0, .73), (.12, .11, .11), 'hide2', 4, sag=.5)); st['coins'] = put(p, 'coins')
    c = m.K.cam(35, 4.0); st['cam'] = c; T.haze(**m.air); st['air'] = dict(m.air); T.finish(); return st
def shot(bpy, st, name):
    m = st['m']; T = st['T']
    for k, (C, _) in st['sets'].items():
        for a in C.actors: a['o'].hide_render = k != name
    if name not in st['sets']:
        C = st['cast'].Cast(); gz = st['M'].gz
        for a in CROWD[name] + ([RIDER[name]] if name in RIDER else []): C.add(*a[:3], at=(a[3], a[4], 0), face=a[5], ground=gz, **a[6])
        ride = None
        if name in RIDER: r, b = C.actors[-1], [a for a in C.actors if a['q']['me'].name.startswith('camel') and a['at'][1] == RIDER[name][4]][0]; r['v'] = b['v']; r['ground'] = None; ride = (r, b)
        st['sets'][name] = (C, ride)
    L = dict(sun=(-.55, .80), high=.62, power=9., warm=(1., .80, .57), exp=SETTINGS['exposure']); L.update(LIGHT.get(name, {})); s = m.sun; import mathutils
    s.data.energy = L['power']; s.data.color = L['warm']; s.rotation_euler = mathutils.Vector((-L['sun'][0], -L['sun'][1], -L['high'])).to_track_quat('-Z', 'Y').to_euler(); bpy.context.scene.view_settings.exposure = L['exp']; T.haze(**{**st['air'], **L.get('air', {})}); T.finish()
    for o in bpy.data.objects:
        if o.name.startswith('hills'): o.visible_shadow = name != 'owned'
    st['coins'].hide_render = name != 'poor'
    for o in m.stalls[(-1, 16.8)]: o.hide_render = name == 'poor' and not o.name.startswith('cloth')
    st['now'] = name
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); name = q['name']; tt = q['t']; m = st['m']
    if st['now'] != name: shot(bpy, st, name)
    C, ride = st['sets'][name]; loc, to, lens, fs, sharp = cam(name, tt, q['shot']['dur']); c = st['cam']; m.K.look(c, loc, to); c.data.lens = lens; c.data.dof.aperture_fstop = fs; c.data.dof.focus_distance = sharp
    T0 = t + 2.; C.set(tt + .4); m.W.set(T0); [f(T0, loc) for f in m.S]; st['doves'](tt + 1.2)
    if ride: r, b = ride; o = r['o']; o.location = b['o'].location; o.location.z += 1.18
