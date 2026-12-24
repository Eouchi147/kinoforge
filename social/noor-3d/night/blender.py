"""Real Life: the phone at night, for You opened it to check the time. The bedroom and the building of ../rooms, with an hour glass on the night stand, a page that turns a little every evening, and the phone asleep in the hall. Nobody is shown; metres."""
import importlib.util, math, os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, '..'); sys.path[:0] = [D, D + '/rooms']
from kit3d import *
q = importlib.util.spec_from_file_location('rooms1', D + '/rooms/blender.py'); RM = importlib.util.module_from_spec(q); q.loader.exec_module(RM)
SETTINGS = dict(RM.SETTINGS, samples=40); EACH = 10.; HX = 60.; PH = (-.46, 3.0, .79); CK = (.34, 3.50, 1.95); N = 13
def V(on, a, b, lens=(30, 30), stop=2.8, **k): return dict(on=on.split(), a=a, b=b, lens=lens, stop=stop, k=k)
SHOTS = [
 V('', ((-.425, 2.735, .905), (-.455, 3.0, .85)), ((-.412, 2.755, .925), (-.455, 3.0, .848)), (27, 28), 3.2, tape=(1.0, 1.0, 1.9), hour=20.),   # 0 the phone, close enough to read the hour; then a flick
 V('', ((-.40, 2.45, 1.02), (-.32, 3.2, 1.02)), ((.10, 1.95, 1.62), (.30, 3.5, 1.86)), (27, 30), 3.2, tape=(2.0, 6, 0), hour=(20., 60.)),          # 1 back from it, and the hands of the clock run
 V('', ((.02, 2.35, 1.90), (.34, 3.5, 1.93)), ((.10, 2.62, 1.92), (.34, 3.5, 1.94)), (40, 44), 2.8, tape=(8., 4, 0), hour=60.),                   # 2 the clock, in the light of the phone
 V('', ((1.25, .55, 1.25), (-.45, 3.1, .98)), ((.75, 1.15, 1.20), (-.45, 3.1, .92)), (25, 27), 2.8, tape=(3., 6, 0), hour=61.),                   # 3 the whole room, and the one light in it
 V('all', ((.6, -15.5, 3.6), (0, 3.3, 3.3)), ((.2, -18.2, 3.9), (0, 3.3, 3.8)), (33, 33), 1.4, tape=(4., 7, 0), hour=62.),                        # 4 all the rooms, every screen moves at the same moment
 V('', ((-.52, 2.80, .93), (-.458, 3.0, .852)), ((-.44, 2.80, .92), (-.458, 3.0, .852)), (30, 32), 3.2, tape=(1.5, 9, 0), hour=62.),               # 5 the screen again: one more, one more
 V('glass', ((.12, 2.55, .86), (.44, 3.24, .72)), ((.25, 2.68, .84), (.43, 3.24, .72)), (40, 44), 4., lamp=1, hour=62.),                          # 6 the night stand: an hour glass and a red apple
 V('', ((-.62, 2.74, 1.02), (-.458, 3.0, .85)), ((-.47, 2.78, .95), (-.458, 3.0, .85)), (30, 33), 3.2, tape=(9., 0, 0), dies=.35, hour=62.),       # 7 the screen goes dark
 V('book', ((1.05, 1.05, 1.35), (-.05, 3.2, .95)), ((.85, 1.35, 1.25), (0.0, 3.2, .92)), (27, 29), 2.8, lampin=.22, gone=1, hour=63.),             # 8 a lamp comes on in the room
 V('all', ((.2, -18.2, 3.9), (0, 3.3, 3.8)), ((-.2, -16.4, 3.7), (0, 3.3, 3.5)), (33, 33), 1.4, wave=1, gone=1, hour=63.),                       # 9 one lamp, then its neighbours, evening after evening
 V('book', ((.10, 2.62, 1.02), (.36, 3.17, .70)), ((.20, 2.60, .98), (.36, 3.17, .70)), (38, 40), 4., lamp=1, days=5, gone=1, hour=63.),          # 10 a book, one page every evening
 V('hall', ((HX - .50, 1.95, 1.42), (HX + .06, 2.76, .84)), ((HX - .20, 2.12, 1.26), (HX + .07, 2.76, .82)), (36, 38), 3.2),                            # 11 the phone sleeps in the hall
 V('book', ((.16, 2.74, 1.02), (.355, 3.18, .665)), ((.24, 2.80, .95), (.355, 3.18, .665)), (36, 38), 5., lamp=1, five=1, open=1, gone=1, hour=64.),   # 12 an open book, five lines
 V('book', ((.85, 1.25, 1.25), (0.0, 3.2, .92)), ((1.15, .75, 1.32), (0.0, 3.2, .95)), (28, 26), 2.8, lampout=.45, open=1, gone=1, hour=66.),          # 13 the lamp goes out, the room is quiet
 V('book', ((-1.35, .75, 1.55), (.15, 3.3, .95)), ((-1.05, 1.05, 1.45), (.15, 3.3, .92)), (28, 29), 2.8, lamp=1, gone=1, hour=64.),              # 14 the room from the other side, warm and quiet
 V('book', ((.92, 2.05, 1.25), (.30, 3.2, .82)), ((.70, 2.25, 1.18), (.32, 3.2, .80)), (30, 32), 3.2, lamp=1, open=1, gone=1, hour=64.)]        # 15 the book under the lamp
STEP = {14: 4, 15: 4, 0: 1, 1: 1, 2: 2, 3: 2, 4: 1, 5: 1, 6: 4, 7: 1, 8: 1, 9: 1, 10: 1, 12: 1, 13: 1}; DURATION = EACH * len(SHOTS)
def build(bpy, ctx):
    S = RM.build(bpy, ctx); K = S['K']; G = S['G'] = {}
    def g(k, *o): G.setdefault(k, []).extend(o); return o[0]
    hero = next(r for r in S['room'] if r[11]); S['hero'] = hero; S['others'] = [o for o in K.D.objects if o.parent and o.parent.name.startswith('room') and o.parent is not hero[2].parent.parent]; S['bk'] = S['leafs'][0][0].parent; bk = S['bk']; G['book'] = [bk, *[o for h, _ in S['leafs'] for o in (h, *h.children)]]
    # one loose page, and five lines of light on the right one
    lf = K.empty('turn', (0, 0, .020), par=bk); g('book', lf); u = np.linspace(0, 1, 16); v = np.linspace(-.5, .5, 3); U, W_ = np.meshgrid(u, v); S['page'] = g('book', K.grid('pg', U * .126, W_ * .176, .010 * np.sin(U * math.pi), K.mat('page1', '#f8efd8', .8, Transmission_Weight=.0), par=lf)); S['turn'] = lf
    gm = K.mat('goldl', '#c98a1e', .5, emit=.5); S['line'] = [g('five', K.box('ln', (.092, .0050, .0012), gm, .0006, loc=(.068, .058 - .024 * i, .0202), par=S['leafs'][1][0])) for i in range(5)]
    # an hour glass and an apple on the stand
    e = g('glass', K.empty('hg', (.36, 3.17, .562))); wood = K.D.materials['wd1']; clear = K.mat('clear', '#ffffff', .01, Transmission_Weight=1., IOR=1.12); sand = K.mat('sand', '#e2b660', .95, bump=(900, .4, .0006)); z = np.linspace(-1, 1, 60); R = .006 + .040 * np.sqrt(np.clip(1 - (np.abs(z) * 2 - 1) ** 2, 0, 1)) ** .8 * (np.abs(z) > .02); R = np.convolve(np.pad(R, 3, 'edge'), np.ones(7) / 7, 'valid'); cg = g('glass', K.lathe('cg', [(float(a), .105 + .085 * float(b)) for a, b in zip(R, z)], clear, 80, par=e)); cg.visible_shadow = False
    for zz in (.012, .198): g('glass', K.lathe('cap', [(0, -.010), (.056, -.010), (.060, -.004), (.060, .004), (.056, .010), (0, .010)], wood, 80, loc=(0, 0, zz), par=e))
    for i in range(3): a = i * 2 * math.pi / 3 + .5; g('glass', K.lathe('post', [(.0045, 0), (.006, .05), (.0040, .09), (.006, .14), (.0045, .18)], wood, 20, loc=(.050 * math.cos(a), .050 * math.sin(a), .015), par=e))
    S['up'] = g('glass', K.lathe('su', [(0, 0), (.004, .002), (.022, .030), (.033, .046), (.030, .050), (.012, .045), (0, .040)], sand, 60, loc=(0, 0, .108), par=e)); S['dn'] = g('glass', K.lathe('sd', [(0, 0), (.028, 0), (.034, .012), (.030, .022), (.012, .036), (0, .044)], sand, 60, loc=(0, 0, .024), par=e)); g('glass', K.lathe('st', [(.0012, 0), (.0012, .075), (0, .075)], sand, 12, loc=(0, 0, .036), par=e))
    a = g('glass', K.empty('ap', (.52, 3.13, .562))); t = np.linspace(0, math.pi, 40); g('glass', K.lathe('apple', [(max(0., .036 * math.sin(x) ** .8 * (1 + .10 * math.cos(x))), .034 - .033 * math.cos(x) - .010 * math.exp(-(math.sin(x) / .30) ** 2) * (1 if x > 1.5 else -.6)) for x in t], K.mat('apple', '#b3261c', .28, bump=(60, .05, .002), Coat_Weight=.5), 80, par=a), K.lathe('stem', [(.0016, 0), (.0012, .022), (0, .022)], K.mat('stem', '#4a321c', .8), 12, loc=(0, 0, .055), rot=(.2, .1, 0), par=a))
    # the hall: a small table by the wall, keys in a bowl, the phone face down on a folded cloth
    wall = tile(K, 'hw', 'white_plaster_02', 2.2, '#a8a48c', .9, .6); oak = K.D.materials['wd0']; g('hall', K.box('w', (5, .1, 3), wall, 0, loc=(HX, 3.05, 1.5)), K.box('f', (5, 5, .1), K.D.materials['fl0'], 0, loc=(HX, 1, -.05)), K.box('sk', (5, .03, .1), K.D.materials['white'], .004, loc=(HX, 2.99, .05)), K.box('t', (.95, .36, .035), oak, .006, loc=(HX, 2.78, .765)))
    for sx in (-1, 1): [g('hall', K.box('lg', (.04, .04, .75), oak, .005, loc=(HX + sx * .43, 2.78 + sy * .14, .375))) for sy in (-1, 1)]
    g('hall', K.box('cl', (.19, .25, .016), K.D.materials['ln0'], .006, loc=(HX - .06, 2.74, .791), rot=(0, 0, .10))); p = g('hall', K.empty('hp', (HX - .06, 2.74, .806))); p.rotation_euler = (0, 0, .10); bm = K.mat('hback', '#24302e', .25, .3, Coat_Weight=1.); lm = K.mat('hlens', '#0b1030', .03, .2, Coat_Weight=1.); g('hall', K.box('b', (.076, .155, .009), bm, .004, par=p), K.box('cb', (.036, .040, .003), bm, .0012, loc=(-.015, .052, .0055), par=p), *[K.lathe('l', [(0, .0018), (.0060, .0014), (.0066, 0)], lm, 40, loc=(x, y, .0068), par=p) for x, y in ((-.0235, .061), (-.0235, .043), (-.0065, .052))])
    bw = g('hall', K.lathe('bowl', [(0, .006), (.045, .008), (.080, .040), (.092, .062), (.097, .062), (.086, .036), (.050, 0), (0, 0)], K.mat('cer', '#e9dcc2', .35, Coat_Weight=.4), 90, loc=(HX + .27, 2.78, .783))); br = K.mat('key', '#c59a4a', .3, 1)
    for i in range(3): k = g('hall', K.empty('k', (HX + .255 + .022 * i, 2.76 + .018 * i, .800 + .004 * i))); k.rotation_euler = (.25, .1 * i, .9 * i); g('hall', K.lathe('kr', [(.008, -.001), (.013, -.001), (.013, .001), (.008, .001), (.008, -.001)], br, 40, par=k), K.box('ks', (.034, .006, .002), br, .0006, loc=(.029, 0, 0), par=k), K.box('kt', (.006, .006, .002), br, .0005, loc=(.040, .004, 0), par=k))
    S['hl'] = [g('hall', K.area((HX - 1.6, 1.4, 1.5), (HX, 2.8, .7), .5, 22, '#ffb765')), g('hall', K.area((HX + 1.6, 0.4, 2.2), (HX, 2.9, .8), 1.4, 14, '#7f9fe0'))]
    S['suns'] = [o for o in K.D.objects if o.type == 'LIGHT' and o.data.type == 'SUN']; return S
def shot(S, n, u):
    s, K = SHOTS[n], S['K']; k = s['k']; far = 'all' in s['on']; hall = 'hall' in s['on']; e = u * u * (3 - 2 * u) * .5 + u * .5
    if S.get('n') != n:
        S['n'] = n; [setattr(o, 'hide_render', q not in s['on']) for q, L in S['G'].items() for o in L]; [setattr(o, 'hide_render', not far) for o in S['others']]; [setattr(o, 'hide_render', not k.get('five')) for o in S['line']]
    pulse = lambda t: math.floor(t) + ease(0, .36, t % 1)
    a, m = (k['tape'][0], k['tape'][1]) if 'tape' in k else (1., 0); pos = a + (pulse(u * m + .45) if m > 1 else ease(.42, .60, u) * m); on = 'tape' in k
    if 'dies' in k: on = 1 - ease(k['dies'], k['dies'] + .05, u)
    lamp = k.get('lamp', 0) + (ease(k['lampin'], k['lampin'] + .10, u) if 'lampin' in k else 0) + (1 - ease(k['lampout'], k['lampout'] + .08, u) if 'lampout' in k else 0)
    day = u * k['days'] if 'days' in k else 0
    if day: d = day % 1; lamp = ease(0, .16, d) * (1 - ease(.84, 1., d))  # an evening: the lamp, a page, sleep
    h = k.get('hour', 60.); mn = 23 * 60 + (mix(h[0], h[1], ease(.05, .9, u)) if isinstance(h, tuple) else h + .1 * u)
    for c, f, L, up, PL, sc, sh, hh, tw, p, ph, hero, BL in S['room']:
        nd = sc.node_tree.nodes; q = nd['Principled BSDF'].inputs['Emission Strength']
        if hero: l, o_, x = lamp, on, pos
        elif 'wave' in k: w = .10 + math.hypot((c - RM.C0) * 1.0, (f - RM.R0) * .8) * .115 + .10 * np.random.default_rng(c * 31 + f * 7 + 2).random(); l = ease(w, w + .07, u); o_ = 1 - ease(w - .05, w, u); x = p + pulse(u * 5)
        else: l, o_, x = 0, 1, p + pos
        if hero and 'wave' in k: l = ease(.03, .10, u)
        r = np.random.default_rng(int(math.floor(x)) * 7 + int(p * 99)).random(4); r2 = np.random.default_rng(int(math.floor(x) + 1) * 7 + int(p * 99)).random(4); g = r + (r2 - r) * (x % 1)
        BL.data.energy = (19.5 if hero else 17) * (.65 + .6 * g[0]) * o_; BL.data.color = (.36 + .28 * g[1], .58 + .2 * g[2], 1.); PL.data.energy = (1.5 if hero else 3) * (.65 + .6 * g[0]) * o_; PL.data.color = (.22 + .35 * g[1], .42 + .22 * g[2], 1.); q.default_value = (1.4 if hero else 1.25) * o_; nd['SCROLL'].inputs['Location'].default_value = (0, 1 - ((x - 1) % (N - 1) + 1 if x >= 1.02 else 1) / N if hero else -(x * .13) % 1, 0)
        L.data.energy = up.data.energy = 30 * l; sh.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 3.2 * l; M = mn if hero else (23.2 + p * .1) * 60; hh[0].rotation_euler = (0, M / 720 * 2 * math.pi, 0); hh[1].rotation_euler = (0, M / 60 * 2 * math.pi, 0)
        for o in ph.children:
            if o.type != 'LIGHT': o.hide_render = bool(hero and k.get('gone')) or (not hero and (not far or o_ < .02))
    # the book: open while the lamp is on; one page goes over every evening
    op = 1 if k.get('open') or day else (ease(k['lampin'] + .10, k['lampin'] + .42, u) if 'lampin' in k else 0)
    for h_, s_ in S['leafs']: h_.rotation_euler = (0, s_ * -mix(1.5, .16, op), 0)
    t = ease(.30, .70, day % 1) if day else 0; S['turn'].rotation_euler = (0, -mix(.17, math.pi - .17, t), 0); S['page'].hide_render = not day or not .01 < t < .99
    for i, o in enumerate(S['line']): w = ease(.14 + .14 * i, .24 + .14 * i, u); o.scale = (max(.001, w), 1, 1); o.location.x = .068 - .046 * (1 - w)
    f = .15 + .7 * u; S['up'].scale = (1, 1, 1 - .45 * u); S['dn'].scale = (1, 1, .75 + .3 * u)
    q = [np.array([mix(x, y, e) for x, y in zip(*p)]) for p in zip(s['a'], s['b'])]; c = S['cam'].data; c.dof.use_dof = True; c.dof.aperture_fstop = s['stop']; K.look(S['cam'], tuple(q[0]), tuple(q[1]), lens=mix(*s['lens'], e)); c.dof.focus_distance = float(np.linalg.norm(q[1] - q[0]))
def frame(bpy, ctx, S, i, t): n = min(len(SHOTS) - 1, int(t / EACH)); shot(S, n, (t - n * EACH) / EACH)
