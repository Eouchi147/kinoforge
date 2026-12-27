"""The market street of Makkah in The Cave: the pictures of alive_market and six more, each with its own hour of the day. Everybody is nameless, from behind or with the cloth across the face."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
A = stage.load('alive_market_', 'alive_market/blender.py'); import numpy as np
SHOTS = stage.shots('cave', 'market'); SETTINGS = A.SETTINGS; P = dict; M_, E_, W_, TV, dress, walkers = A.M_, A.E_, A.W_, A.TV, A.dress, A.walkers; mix = stage.mix; S_ = stage.soft
A.CROWD.update({
    'day': walkers(24, 14.5, 1.05, 61, .55, 1.6) + [('camel', 'walk', ('jars', 'halter'), .4, 24.5, 0, P(go=True, phase=7)), ('donkey', 'walk', ('panniers',), -1.0, 16.5, 180, P(go=True, fur=(.74, .84, .92))), ('goat', 'walk', (), 1.2, 15.0, 180, P(go=True)), ('goat2', 'walk', (), .8, 15.9, 176, P(go=True, phase=11))],
    'talk': [(E_, 'm_gestic_talk_neutral_01', TV, .62, 11.55, -62, dress(5, robe='cream', head='madder', robes=0.)), (E_, 'm_gestic_listen_neutral_01', TV, -.42, 12.0, 58, dress(8, robe='olive', head='linen', cloak=False)), (M_, 'm_gestic_listen_neutral_01', ('turban',), -.12, 10.75, 158, dress(1, robe='rust', head='saffron', cloak=False))] + walkers(12, 14., 1.4, 71, .6, 1.7) + [('camel', 'low', ('rugs', 'halter'), -1.7, 15.2, 120, P())],
    'porter': [(M_, 'm_walk_slow_01', ('veil', 'burden'), .55, 9.7, 180, dress(4, go=True, robe='wool', head='linen', robes=0.)), (M_, 'm_walk_slow_01', ('veil', 'burden'), -.35, 11.6, 178, dress(7, go=True, robe='olive', head='wool', robes=0., phase=11)), (M_, 'm_crouch_idle', TV, -1.55, 10.9, 62, dress(3, robe='grey', head='rust', robes=0.)), ('donkey', 'stand', ('panniers',), 1.55, 11.3, 118, P(fur=(.74, .84, .92))), (E_, 'm_gestic_talk_relaxed_01', TV, 1.95, 13.0, -60, dress(6, robe='saffron', head='indigo'))] + walkers(9, 18., 1.6, 81, .6, 1.6),
    'poor2': [(W_, 'f_crouch_idle', (), -1.18, 16.75, 138, dress(4, robe='grey', head='wool', robes=0.)), (E_, 'm_crouch_idle', ('turban', 'veil'), -1.15, 17.85, 60, dress(4, robe='wool', head='grey', robes=0.)), (E_, 'm_walk_neutral_02', ('turban',), .62, 14.9, 180, dress(0, go=True, cloak=True, robe='cream', head='cream', mantle='teal', mantles=1.)), (M_, 'm_walk_neutral', ('turban',), 1.5, 15.0, 181, dress(0, go=True, robe='cream', head='madder', robes=1., cloak=True, mantle='madder'))] + walkers(8, 19., 1.6, 91, .7, 1.4),
    'chain': walkers(16, 9.2, 1.0, 101, .5, 1.1) + [('camel', 'walk', ('silk', 'halter'), -.2, 16.5, 0, P(go=True, phase=3)), ('goat', 'walk', (), .2, 11.6, 0, P(go=True)), ('goat2', 'walk', (), .5, 12.3, 0, P(go=True, phase=7))],
    'laugh': [(M_, 'm_gestic_talk_neutral_01', TV, .95, 21.4, -58, dress(1, robe='rust', head='cream', robes=1.)), (E_, 'm_gestic_talk_relaxed_01', TV, -.40, 21.9, 52, dress(4, robe='indigo', head='saffron', robes=0., cloak=False)), (M_, 'm_gestic_presentation_right_01', TV, .25, 22.6, 8, dress(6, robe='sand', head='madder')), (E_, 'm_gestic_listen_neutral_01', ('turban',), .30, 20.35, 178, dress(9, robe='cream', head='indigo', cloak=False)), (W_, 'f_gestic_talk_neutral_01', (), -1.45, 21.2, 100, dress(3, robe='plum', head='plum', robes=0.)), (W_, 'f_idle_look_around_01', (), -1.75, 22.3, 60, dress(5, robe='teal', head='teal'))] + walkers(12, 25., 1.4, 111, .6, 1.7)})
A.LIGHT.update({'day': dict(sun=(.72, .50), high=.42, warm=(1., .74, .48), exp=.95), 'talk': dict(sun=(.55, .78), high=.36, power=9., warm=(1., .68, .40), exp=1.0), 'porter': dict(sun=(-.30, .60), high=.80, exp=.62), 'poor2': dict(sun=(.22, .80), high=.70, exp=.80), 'chain': dict(sun=(.30, -.80), high=.60, power=8., warm=(1., .76, .52), exp=.45), 'laugh': dict(sun=(.20, .62), high=.78, power=9.5, warm=(1., .86, .68), exp=.45)})
_cam = A.cam
def cam(name, t, d):
    u = t / d; e = S_(u)
    if name == 'day': return mix((1.5, 10.6, 3.75), (.7, 12.2, 2.35), e), mix((-.5, 21, .9), (-.2, 23, 1.5), e), 30, 5.6, 8.
    if name == 'talk': return mix((1.55, 8.75, 1.62), (1.15, 8.95, 1.60), u), (.05, 11.6, 1.42), 44, 2.4, 2.95
    if name == 'porter': return mix((-.9, 6.6, .95), (-.55, 7.3, 1.05), u), mix((-.3, 11.5, 1.15), (.05, 11.6, 1.25), u), 34, 2.8, 4.2
    if name == 'poor2': return mix((-.35, 13.9, .80), (-.42, 14.3, .78), u), mix((-.85, 16.9, .62), (-.9, 16.9, .60), u), 36, 2.4, 2.8
    if name == 'chain': return mix((-1.00, 7.10, .62), (-.86, 6.86, .72), e), mix((-1.12, 8.1, .64), (-.98, 8.1, .76), e), 38, 2.2, mix((.92,), (1.14,), e)[0]
    if name == 'laugh': return mix((1.15, 17.3, 1.60), (.75, 18.2, 1.56), u), mix((-.25, 21.7, 1.32), (-.35, 21.7, 1.36), u), 36, 2.8, 3.8
    return _cam(name, t, d)
A.cam = cam
A.CROWD['day'] = [(*a[:2], TV if a[2] and a[2][0] == 'band' else a[2], *a[3:]) for a in A.CROWD['day']]
def build(bpy, ctx):
    st = A.build(bpy, ctx); T = st['T']; import wear
    # a post at the edge of the street with an iron ring and a chain that hangs from it, open at its end
    x, y = -1.22, 8.10; z0 = st['M'].gz(x, y); p = [wear.tube([(x, y, z0 - .2), (x + .01, y, z0 + .6), (x, y, z0 + 1.35)], .075, 'pole', 14, uv=(1, 3))]; ring = lambda c, r, k, ax, sq=1.: wear.tube([np.array(c) + r * (math.cos(a) * np.array(ax[0]) * sq + math.sin(a) * np.array(ax[1])) for a in np.linspace(0, 2 * math.pi, 22)[:-1]], k, 'iron', 9, closed=True)
    p.append(ring((x + .02, y - .10, z0 + .82), .075, .011, ((1, 0, 0), (0, .3, 1)))); c = wear.rope((x + .02, y - .11, z0 + .76), (x + .52, y - .52, z0 + .05), .22, 26); c = np.asarray(c)
    for i in range(1, len(c) - 1):
        d = c[i + 1] - c[i - 1]; d /= np.linalg.norm(d); s = np.cross(d, (0, 0, 1)); s /= np.linalg.norm(s) + 1e-9; w = np.cross(d, s); p.append(ring(c[i], .021, .0052, (s if i % 2 else w, d), .62) if False else wear.tube([c[i] + .030 * math.sin(a) * d + .015 * math.cos(a) * (s if i % 2 else w) for a in np.linspace(0, 2 * math.pi, 18)[:-1]], .0048, 'iron', 8, closed=True))
    e = c[-2]; p += [ring(e + [.03, -.03, .0], .052, .010, ((1, 0, 0), (0, 1, .15))), ring(e + [.14, -.10, .0], .052, .010, ((1, 0, 0), (0, 1, -.1)))]; st['chain'] = T.put(p, 'chain'); q = A.sys.modules['cast'].material('iron').node_tree.nodes['Principled BSDF']; q.inputs['Base Color'].default_value = (.095, .085, .078, 1); q.inputs['Roughness'].default_value = .52
    # an empty bowl on the ground in front of the two by the wall
    T.put([wear.sack((-.78, 16.35, st['M'].gz(-.78, 16.35) + .035), (.23, .23, .08), 'palmwood', 2, sag=0, n=10, m=24, e=.7)], 'bowl'); T.finish(); return st
def frame(bpy, ctx, st, i, t):
    n = ctx['timeline'].at(t + 1e-6)['name']; st['chain'].hide_render = n != 'chain'
    for o in st['m'].stalls[(1, 13.8)]:
        if any(k.name.startswith('dye-silk') for k in o.data.materials): o.hide_render = n == 'day'  # seen from above they would come through the roof
    A.frame(bpy, ctx, st, i, t)
