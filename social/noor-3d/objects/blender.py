"""The things of The Cave seen from close: the market table, the old scribe's table, lamps lit one from the other in the dark, the child's slate and the closed book. No person, no hands, no readable scripture; metres."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kit3d import *
from drape import drape
SETTINGS = {'samples': 64, 'look': 'AgX - Medium High Contrast', 'exposure': .7, 'max_bounces': 6}; EACH = 10.
def V(on, light, a, b, lens=(38, 42), lit=0): return dict(on=on, light=light, a=a, b=b, lens=lens, lit=lit)
# light: (sun power, sun from, sun colour, sky colour, sky power)
AM, NOON, EVE, DIM, NONE = (5.5, (-.7, -.95, .60), '#ffdcb0', '#a9bccf', 1.5), (5.5, (-.35, -1, .72), '#fff0d8', '#b9c8d6', 1.7), (4.2, (-.95, -.5, .34), '#ffb27a', '#8296b2', 1.0), (3.2, (.9, -.5, .7), '#ffe6c2', '#8496a8', .7), (0, (0, 0, 1), '#ffffff', '#0e1a30', .05)
SHOTS = [
 V('market', AM, ((-1.35, -1.25, 1.55), (-.25, .1, .82)), ((.75, -1.35, 1.45), (.35, .1, .82)), (34, 34)),                     # silk, spice, the scale
 V('market poor', EVE, ((1.05, -.75, 1.2), (1.42, .02, .82)), ((1.22, -.5, 1.05), (1.45, .02, .80)), (40, 44)),                  # the end of the table: an empty bowl, a rope
 V('market', AM, ((-.2, -2.2, 2.9), (0, .3, .7)), ((.3, -1.9, 2.5), (.1, .3, .7)), (30, 32)),                                   # from above, morning
 V('market', NOON, ((-.05, -.85, 1.06), (.12, .05, .99)), ((.08, -.62, 1.02), (.12, .05, .97)), (42, 48)),                       # the scale comes to rest, level
 V('market spill', NOON, ((-.95, -2.0, .5), (.1, -1.0, .06)), ((.6, -2.05, .42), (.15, -1.0, .06)), (36, 40)),                   # a spilled basket
 V('scribe', DIM, ((-.75, -.95, 1.25), (0, .05, .8)), ((.2, -1.0, 1.15), (.08, .05, .8)), (36, 40)),
 V('scribe', DIM, ((.05, -.62, 1.12), (.0, .05, .80)), ((-.05, -.4, 1.02), (-.03, .05, .80)), (44, 50)),
 V('scribe away', (2.0, (.9, -.4, .4), '#ffb27a', '#5f7088', .45), ((.1, -.62, 1.10), (.1, -.04, .77)), ((.35, -1.2, 1.35), (.05, .05, 1.18)), (40, 32)),
 V('lamps', NONE, ((0, -1.1, .42), (0, 0, .07)), ((0, -.75, .30), (0, 0, .07)), (44, 48), (1, 1)),
 V('lamps', NONE, ((.05, -.8, .32), (.05, .05, .06)), ((.35, -1.5, .75), (.35, .2, .04)), (44, 38), (1, 4.6)),                    # a second flame, a third, a fourth
 V('lamps gifts', NONE, ((-.45, -.75, .30), (-.25, .1, .06)), ((.75, -1.0, .42), (.65, .2, .06)), (38, 36), (4, 7)),               # a hammer, a shawl, a broken chain
 V('lamps many', NONE, ((.5, -1.2, 1.2), (.45, .5, .0)), ((.5, -.3, 4.6), (.45, .9, .0)), (34, 30), (7, 60)),                      # from above, like stars
 V('gifts2', NONE, ((-1.0, -1.15, .55), (-.55, .05, .06)), ((.95, -1.15, .5), (.75, .05, .06)), (36, 36), (3, 3)),                 # kindness: bowls, a full basket, bread, a load set down
 V('slate', AM, ((-.35, -.58, 1.22), (0, -.04, .79)), ((-.12, -.50, 1.18), (0, -.035, .79)), (40, 44)),
 V('book', EVE, ((.35, -.55, 1.12), (0, .02, .82)), ((.12, -.45, 1.02), (0, .02, .82)), (42, 46)),
# the letter, from the side, then very close (The Wells of Badr)
V('slate', AM, ((.38, -.30, 1.02), (.0, .04, .81)), ((.20, -.36, 1.06), (.0, .04, .81)), (50, 56)),
V('slate', AM, ((-.10, -.26, 1.04), (.0, .03, .81)), ((-.02, -.20, 1.00), (.0, .03, .81)), (54, 60))]
STEP = {9: 4, 11: 4}; DURATION = EACH * len(SHOTS)
def build(bpy, ctx):
    K = Kit(bpy); G = {}; rng = np.random.default_rng(5); W = K.world('#8fa8c4', .5)
    def g(k, *o): G.setdefault(k, []).extend(x for x in o if x); return o[0]
    T = lambda n, t, s, c, **k: tile(K, n, t, s, c, **k); wood = T('wood', 'wood_table_worn', 1.1, '#9a7350', bump=1.2); dark = T('dark', 'wood_table_worn', .7, '#5d4430', bump=1.5); linen = T('linen', 'rough_linen', .25, '#e8dcc2', rough=.95); wool = T('wool', 'rough_linen', .18, '#8a5a3a', rough=.98, bump=1.5); earth = T('earth', 'sandy_gravel', 1.8, '#c39c74', bump=.5, sat=.75); clayw = T('wall', 'plastered_wall_04', 2.2, '#d3b48f', bump=1.5, sat=.8); pot = K.mat('pot', '#a4643f', .75, bump=(18, .3, .006)); pale = K.mat('pale', '#c99a6b', .7, bump=(22, .25, .004)); leather = K.mat('leather', '#7a4b2b', .6, bump=(60, .35, .002)); brass = K.mat('brass', '#c79a45', .24, 1, bump=(30, .06, .002)); iron = K.mat('iron', '#3c3835', .5, .9, bump=(50, .3, .002)); parch = K.mat('parch', '#dcc595', .85, bump=(35, .35, .002))
    X, Y = np.meshgrid(np.linspace(-7, 7, 300), np.linspace(-6, 7, 300)); K.grid('ground', X, Y, .012 * (noise(X * 1.5, Y * 1.5, 3, 5) - .5), earth); wl = K.box('back', (9, .3, 3.4), clayw, .05, loc=(0, 1.9, 1.7)); g('_wall', wl)
    fl = K.box('fl', (12, 12, .1), None, 0, loc=(0, 0, -.05)); fl.hide_render = True
    # market: a long table under an awning
    top = K.box('top', (3.2, .8, .05), wood, .012, loc=(.1, .05, .765)); g('market', top, *[K.box('lg', (.07, .07, .74), dark, .01, loc=(.1 + x, .05 + y, .37)) for x in (-1.5, 1.5) for y in (-.32, .32)])
    for i, c in enumerate(('#8c1f3c', '#1f5f73', '#d9a53e', '#e9dfc8', '#4c6b3c')):  # rolls of silk
        m = K.mat('silk%d' % i, c, .3, Sheen_Weight=.8, bump=(120, .12, .001)); th = np.linspace(0, 26, 420); r = .012 + th * .0019; px, pz = r * np.cos(th), r * np.sin(th); L = .62; v = [(x, y, z) for x, z in zip(px, pz) for y in (-L / 2, L / 2)]; n = len(px); f = [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(n - 1)]; o = K.mesh('roll', v, f, m, loc=(-1.36 + (i % 4) * .125 + (.06 if i > 3 else 0), .1, .852 + (.108 if i > 3 else 0)), rot=(0, rng.uniform(0, 6), rng.uniform(-.04, .04))); q = o.modifiers.new('t', 'SOLIDIFY'); q.thickness = .0014; g('market', o)
    g('market', drape(K, 'mk_silk', (.55, .9), (-.72, -.12, .92), [top], K.mat('silkf', '#1f5f73', .3, Sheen_Weight=.8), .12, 90, 40, stiff=1, crumple=.05, seed=2))
    bowl = lambda s=1.: [(0, 0), (.045 * s, 0), (.05 * s, .008), (.10 * s, .05), (.115 * s, .075), (.108 * s, .076), (.092 * s, .052), (.04 * s, .014), (0, .012)]
    for i, (c, x, y) in enumerate((('#c4581f', -.33, .22), ('#d9a02b', -.10, .30), ('#7d2f1b', .52, .28), ('#6d7a35', .76, .22), ('#3a2a20', .66, -.02))):  # spice in heaps
        g('market', K.lathe('sb', bowl(1.05), pot if i % 2 else pale, 72, loc=(x, y, .79))); m = K.mat('sp%d' % i, c, .95, bump=(260, .8, .004)); g('market', K.lathe('heap', [(.105, .062), (.085, .085), (.05, .115), (.018, .137), (0, .140)], m, 64, loc=(x, y, .79)))
    # the brass scale, level
    sx, sy, sz = .12, .05, .79; g('market', K.lathe('foot', [(0, 0), (.085, 0), (.09, .008), (.05, .02), (.014, .035), (.010, .30), (.016, .31), (.010, .32), (.008, .36), (.013, .372), (0, .38)], brass, 64, loc=(sx, sy, sz)), K.lathe('arm', [(0, -.20), (.005, -.2), (.0085, -.03), (.011, 0), (.0085, .03), (.005, .2), (0, .2)], brass, 24, loc=(sx, sy, sz + .345), rot=(0, math.pi / 2, 0)))
    for d in (-1, 1):
        c = (sx + d * .195, sy, sz + .115); g('market', K.lathe('pan', [(0, 0), (.04, .003), (.072, .017), (.078, .026), (.073, .024), (.04, .008), (0, .005)], brass, 64, loc=c))
        for a in (0, 2.09, 4.19):
            p = np.array((c[0] + .074 * math.cos(a), c[1] + .074 * math.sin(a), c[2] + .024)); q = np.array((sx + d * .195, sy, sz + .345)); v = q - p; L = float(np.linalg.norm(v)); import mathutils; o = K.lathe('th', [(0, 0), (.0011, 0), (.0011, L), (0, L)], brass, 8, loc=tuple(p)); o.rotation_euler = mathutils.Vector(v).to_track_quat('Z', 'Y').to_euler(); g('market', o)
        if d < 0: [g('market', K.lathe('wt', [(0, 0), (.014 * s, 0), (.015 * s, .02 * s), (.006 * s, .026 * s), (.009 * s, .034 * s), (0, .036 * s)], brass, 32, loc=(c[0] + .024 * (i - 1), c[1] + .012 * (i % 2), c[2] + .007))) for i, s in enumerate((1.1, .85, .65))]
        else: g('market', K.lathe('gr', [(.05, .012), (.036, .026), (.012, .036), (0, .037)], K.mat('spg', '#d9a02b', .95, bump=(260, .8, .004)), 48, loc=c))
    g('market', drape(K, 'mk_hide', (.5, .6), (1.02, .22, .86), [top], leather, .3, 60, 30, stiff=20, crumple=.02, seed=5))
    g('market', K.lathe('eb', bowl(1.1), pale, 72, loc=(1.42, .10, .79))); hem = K.mat('hemp', '#b08d5c', .95, bump=(220, .8, .003)); c = K.D.curves.new('rope', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = .0085; c.bevel_resolution = 4; s = c.splines.new('NURBS'); pts = [(1.50 + (.052 + .0165 * i / 10.13) * math.cos(-i * .62), -.14 + (.044 + .0165 * i / 10.13) * math.sin(-i * .62), .799 + .0012 * math.sin(i * 1.7)) for i in range(26)] + [(1.44, -.245, .799), (1.40, -.30, .799), (1.385, -.345, .799), (1.38, -.372, .785), (1.38, -.378, .74), (1.382, -.38, .60), (1.385, -.38, .42)]; s.points.add(len(pts) - 1)
    for q, w in zip(s.points, pts): q.co = (*w, 1)
    s.use_endpoint_u = True; s.order_u = 4; g('market', K.add('rope', c, hem))
    xx, yy = np.meshgrid(np.linspace(-2.1, 2.3, 160), np.linspace(-.9, 1.6, 90)); g('market', K.grid('awning', xx, yy, 2.32 + .28 * (yy - .3) - .16 * np.sin((xx + 2.1) / 4.4 * 3 * math.pi) ** 2 + .015 * noise(xx * 3, yy * 3, 8, 3), T('aw', 'rough_linen', .5, '#c9a878', rough=.95))); [g('market', K.lathe('pole', [(0, 0), (.03, 0), (.026, 2.3), (0, 2.3)], dark, 16, loc=(x, y, 0))) for x in (-2.05, 2.2) for y in (-.85,)]
    bk = prop(K, 'wicker_basket_01'); jm = pot
    for i, (x, y, q) in enumerate(((-1.75, .9, 1.2), (-1.3, 1.25, 1.5), (1.9, .95, 1.3), (1.5, 1.35, 1.0))): g('market', K.lathe('jar', [(0, 0), (.10, 0), (.16, .10), (.175, .24), (.13, .37), (.075, .42), (.085, .46), (.07, .46), (.06, .42), (0, .3)], (pot, pale)[i % 2], 72, loc=(x, y, 0))); G['market'][-1].scale = (q,) * 3
    dates = K.mat('date', '#4a2413', .3, bump=(40, .5, .003), Coat_Weight=.4); dm = K.lathe('date', [(0, -.019), (.006, -.017), (.0098, -.006), (.0098, .006), (.006, .017), (0, .019)], dates, 14, loc=(0, 0, -5)).data
    if bk: o = g('spill', K.add('sbk', bk, loc=(-.30, -1.0, .19), rot=(0, 1.75, .35))); o.scale = (1.15,) * 3
    for i in range(170): d = rng.exponential(.23); a = rng.normal(0, .55); g('spill', K.add('dt', dm, loc=(-.08 + d * math.cos(a), -1.0 + d * math.sin(a), .010 + (rng.uniform(0, .035) if d < .14 else 0)), rot=(math.pi / 2, 0, rng.uniform(0, 6))))
    # the scribe, who can no longer see: one closed book in worn leather with its strap, tied rolls, loose leaves lying on their written side, a reed pen, an ink pot
    st = K.box('stop', (1.7, .9, .05), dark, .012, loc=(0, .1, .765)); g('scribe', st, *[K.box('lg', (.08, .08, .74), dark, .01, loc=(x, .1 + y, .37)) for x in (-.75, .75) for y in (-.36, .36)]); g('table2', K.box('t2', (1.4, .8, .05), wood, .012, loc=(0, .1, .765)))
    def ink(seed, lines=15):  # the back of a leaf: ruled lines, a row of stitch holes, folds, stains, brown edges; nothing written
        import cv2; r = np.random.default_rng(seed); w, h = 700, 960; a = np.full((h, w, 3), (150, 198, 221), np.float32); ln = np.zeros((h, w), np.uint8)
        for j in range(lines): y = int(90 + j * (h - 180) / lines); cv2.line(ln, (84, y), (w - 60, y + int(r.integers(-2, 3))), int(r.integers(60, 120)), 2, cv2.LINE_AA)
        [cv2.line(ln, (x, 60), (x + 2, h - 60), 90, 2, cv2.LINE_AA) for x in (84, w - 60)]; a *= (1 - .22 * cv2.GaussianBlur(ln, (3, 3), 0) / 255)[..., None]
        ho = np.zeros((h, w), np.uint8); [cv2.circle(ho, (30, int(y)), 6, 255, -1, cv2.LINE_AA) for y in np.linspace(120, h - 120, 7)]; a *= (1 - .8 * cv2.GaussianBlur(ho, (5, 5), 0) / 255)[..., None]
        X, Y = np.meshgrid(np.arange(w), np.arange(h)); ed = np.minimum(np.minimum(X, w - X), np.minimum(Y, h - Y)) + 26 * noise(X / 60, Y / 60, seed + 3, 4) - 13; a *= (1 - np.array([.62, .46, .30]) * np.exp(-np.clip(ed, 0, None) / 16)[..., None])
        for _ in range(4): cx, cy, q = r.uniform(80, w - 80), r.uniform(80, h - 80), r.uniform(30, 110); d = np.hypot(X - cx, (Y - cy) * r.uniform(.8, 1.2)) + 20 * noise(X / 40, Y / 40, seed + 9, 3); a *= (1 - np.array([.30, .20, .12]) * (.35 * (d < q) + .5 * np.exp(-((d - q) / 5) ** 2))[..., None])
        fy = h * r.uniform(.42, .58) + 5 * noise(X / 50, Y / 900, seed + 5, 3); a *= (1 - .28 * np.exp(-((Y - fy) / 3) ** 2) + .10 * np.exp(-((Y - fy - 8) / 5) ** 2))[..., None]
        n = noise(X / 90, Y / 90, seed, 6); f = noise(X / 5, Y / 5, seed + 1, 2); a *= (.66 + .46 * n + .08 * f)[..., None]; return np.clip(a[..., ::-1], 0, 255).astype(np.uint8)
    def leaf(k, x, y, z, a, seed, w=.21, h=.29, curl=.03):
        xx, yy = np.meshgrid(np.linspace(-w / 2, w / 2, 50), np.linspace(-h / 2, h / 2, 60)); zz = curl * (np.abs(xx) / (w / 2)) ** 3 + .006 * noise(xx * 18, yy * 18, seed, 3); im = K.image(ink(seed), 'ink%d' % seed)
        def f(n, l, p): c = n.new('ShaderNodeTexCoord'); m = n.new('ShaderNodeMapping'); m.inputs['Scale'].default_value = (1 / w, 1 / h, 1); m.inputs['Location'].default_value = (.5, .5, 0); l.new(c.outputs['Object'], m.inputs[0]); t = n.new('ShaderNodeTexImage'); t.image = im; l.new(m.outputs[0], t.inputs[0]); l.new(t.outputs[0], p.inputs['Base Color'])
        o = K.grid('leaf', xx, yy, zz, K.mat('lf%d' % seed, '#dcc595', .85, tex=f), loc=(x, y, z), rot=(0, 0, a)); q = o.modifiers.new('t', 'SOLIDIFY'); q.thickness = .0012; g(k, o)
    for i, (x, y, a) in enumerate(((.05, .10, -.22), (-.36, .16, .35), (.36, .20, -.25), (-.30, .02, -.1), (.10, .30, .1))): leaf('scribe', x, y, .793 + .003 * i, a, 20 + i)
    ct = K.mat('cordt', '#6b4a2a', .8); sp_ = K.mat('spir', '#8a6a42', .9)
    for i in range(6):
        e = K.empty('se', (-.62 + .045 * (i % 3) + .02 * (i // 3), .34, .812 + .037 * (i // 3)), None); e.rotation_euler = (math.pi / 2, 0, .06); g('scribe', K.lathe('sc', [(0, -.144), (.006, -.144), (.007, -.15), (.021, -.15), (.0215, -.10), (.021, .15), (.007, .15), (.006, .144), (0, .144)], parch, 40, par=e), *[K.lathe('sr', [(.0214, z - .0018), (.0236, z), (.0214, z + .0018)], ct, 40, par=e) for z in (-.022, -.016, .010)], *[K.lathe('ss', [(q, z), (q + .0012, z)], sp_, 40, par=e) for z in (-.1504, .1504) for q in (.010, .0135, .017)])
    bk_ = K.empty('codex', (-.03, .035, .7905)); bk_.rotation_euler = (0, 0, .09); hide = tile(K, 'hide', 'brown_leather', .22, '#a8693c', .58, .32, sat=.9); dk = K.mat('tool', '#2a170c', .7); pgs = [K.mat('cpg%d' % i, c, .95) for i, c in enumerate(('#d6bf93', '#c4a877', '#b3956a'))]; rp = np.random.default_rng(8)
    g('scribe', *[K.box('cp', (.186 + rp.uniform(-.002, .0015), .252 + rp.uniform(-.0025, .002), .00145), pgs[int(rp.integers(3))], 0, loc=(.004, rp.uniform(-.0008, .0008), .0107 + .00166 * i), par=bk_) for i in range(26)], *[K.box('cc', (.202, .270, .007), hide, .0032, loc=(.002, 0, z), par=bk_) for z in (.0065, .0565)], K.box('cs', (.012, .270, .050), hide, .0055, loc=(-.098, 0, .0315), par=bk_), *[K.box('rb', (.007, .012, .050), hide, .003, loc=(-.104, y, .0315), par=bk_) for y in (-.09, -.03, .03, .09)])
    g('scribe', *[K.box('fr', (w_, h_, .0009), dk, 0, loc=(.002 + x_, y_, .0601), par=bk_) for a_, b_ in ((.080, .114), (.074, .108)) for w_, h_, x_, y_ in ((2 * a_, .0013, 0, b_), (2 * a_, .0013, 0, -b_), (.0013, 2 * b_, a_, 0), (.0013, 2 * b_, -a_, 0))])
    st_ = K.mat('strap', '#3d2415', .6, bump=(200, .5, .001)); g('scribe', K.box('s1', (.112, .016, .0026), st_, .001, loc=(.048, .012, .0618), par=bk_), K.box('s2', (.0026, .016, .060), st_, .001, loc=(.1048, .012, .0335), par=bk_), K.lathe('pg_', [(0, 0), (.0062, 0), (.0062, .002), (.0036, .004), (.0036, .008), (.0062, .010), (.005, .013), (0, .014)], K.mat('peg', '#a5803f', .35, 1), 32, loc=(-.002, .012, .0628), par=bk_))
    pen = lambda k, p, r: g(k, K.lathe('pen', [(0, 0), (.0012, 0), (.0038, .022), (.0044, .03), (.004, .19), (0, .19)], K.mat('reed', '#b8925a', .6), 16, loc=p, rot=r)); g('scribe', K.lathe('inkpot', [(0, 0), (.028, 0), (.034, .012), (.03, .032), (.018, .04), (.02, .046), (.014, .046), (.012, .036), (0, .03)], pot, 48, loc=(.24, .02, .79))); pen('reedpen', (.17, -.12, .796), (math.pi / 2 - .02, 0, -.5))
    # small oil lamps; each can be lit
    LP = []; spots = [(0, 0), (.34, .10), (-.30, .16), (.66, .04), (1.0, .22), (.12, .46), (-.62, .10)]; r2 = np.random.default_rng(3)
    while len(spots) < 60:
        p = r2.normal((.45, .9), (1.3, 1.0))
        if p[1] > -.3 and all(math.hypot(p[0] - a, p[1] - b) > .24 for a, b in spots): spots.append(tuple(p))
    spots[7:] = sorted(spots[7:], key=lambda p: math.hypot(*p))
    for i, (x, y) in enumerate(spots):
        k = 'lamps' if i < 7 else 'many'; a = r2.uniform(-.7, .5); e = K.empty('l', (x, y, .002)); e.rotation_euler = (0, 0, a); q = K.lathe('lamp', [(0, 0), (.036, 0), (.058, .016), (.06, .03), (.034, .042), (.018, .042), (0, .03)], (pot, pale)[i % 2], 48, par=e); sp = K.lathe('spout', [(.017, 0), (.014, .045), (.009, .05), (0, .05)], (pot, pale)[i % 2], 20, loc=(.045, 0, .024), rot=(0, 1.25, 0), par=e); f = K.lathe('flame', [(.0001, 0), (.0062, .006), (.0074, .013), (.0052, .024), (.002, .036), (0, .042)], K.mat('fl%d' % i, '#ff9d3c', 1, emit=26), 20, loc=(.094, 0, .036), par=e); f.visible_shadow = f.visible_diffuse = False; pl = K.point((.10, 0, .10), 1, '#ffb978', .03, par=e); g(k, e, q, sp); LP.append((k, f, pl))
    # what the first ones owned: a hammer, a shawl, a broken chain
    g('gifts', K.box('hh', (.035, .035, .10), iron, .006, loc=(-.34, -.10, .02), rot=(math.pi / 2, 0, .5)), K.lathe('hs', [(0, 0), (.011, 0), (.013, .26), (0, .26)], dark, 20, loc=(-.32, -.07, .02), rot=(0, math.pi / 2, .5 + math.pi / 2)))
    G['gifts'][1].rotation_euler = (0, math.pi / 2, .55); u1 = K.box('u1', (.18, .14, .05), None, .02, loc=(.36, -.12, .025)); u1.hide_render = True; g('gifts', drape(K, 'ob_shawl', (.5, .42), (.36, -.12, .13), [u1, fl], wool, .5, 80, 40, crumple=.05, seed=7))
    def link(p, r, gap=0): t = np.linspace(gap, 6.283 - gap, 40); c = K.D.curves.new('lk', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = .0048; c.bevel_resolution = 4; s = c.splines.new('POLY'); s.points.add(39); s.use_cyclic_u = gap == 0; [setattr(q, 'co', (.024 * math.cos(w), .015 * math.sin(w), 0, 1)) for q, w in zip(s.points, t)]; return g('gifts', K.add('lk', c, iron, loc=p, rot=r))
    for i in range(9): x = .74 + .034 * i + (.05 if i > 4 else 0); link((x, -.08 + .03 * math.sin(i * .9) - (.03 if i > 4 else 0), .010), ((i % 2) * 1.25 + .15, 0, .4 * math.cos(i * .9)), .55 if i == 4 else 0)
    # kindness: bowls around a pot, a full basket, bread, a load set down
    for i in range(4): a = i * 1.57 + .5; g('gifts2', K.lathe('kb', bowl(.8), (pot, pale)[i % 2], 64, loc=(-.72 + .2 * math.cos(a), .06 + .18 * math.sin(a), .002)))
    g('gifts2', K.lathe('kp', [(0, 0), (.06, 0), (.11, .05), (.12, .1), (.09, .15), (.07, .165), (.08, .18), (.07, .18), (.06, .16), (0, .1)], iron, 72, loc=(-.72, .06, 0)))
    if bk: o = g('gifts2', K.add('kbk', bk, loc=(.05, .22, 0), rot=(0, 0, .2))); o.scale = (.9,) * 3
    for i in range(70): g('gifts2', K.add('dt', dm, loc=(.05 + rng.normal(0, .06), .22 + rng.normal(0, .045), .085 + rng.uniform(0, .03)), rot=(math.pi / 2, 0, rng.uniform(0, 6))))
    crust = K.mat('crust', '#c08a4e', .85, bump=(26, .6, .006))
    for i in range(3): g('gifts2', K.lathe('br', [(0, 0), (.085, .001), (.1, .012), (.09, .026), (.045, .034), (0, .033)], crust, 72, loc=(.46 + .01 * i, .02, .001 + .028 * i), rot=(.03 * i, .02, i)))
    b1 = K.box('b1', (.36, .26, .22), leather, .06, loc=(1.0, .2, .11), rot=(0, 0, .2)); g('gifts2', b1, drape(K, 'ob_load', (.62, .5), (1.0, .2, .32), [b1, fl], linen, .5, 80, 40, crumple=.03, seed=9))
    # the slate: a wooden board, whitened, one letter in wet ink; the closed book on its cloth
    def board(n, l, p):
        import cv2; from PIL import Image, ImageDraw, ImageFont; im = Image.new('RGB', (900, 1260), (236, 226, 203)); f = None
        for q in (os.path.join(os.path.dirname(os.path.abspath(__file__)), 'letter.png'),):
            if os.path.exists(q): a = Image.open(q).convert('L'); im.paste((38, 26, 18), ((900 - a.width) // 2, (1260 - a.height) // 2), a)
        a = np.asarray(im).astype(np.float32); nn = noise(*np.meshgrid(np.arange(900) / 120, np.arange(1260) / 700), 5, 6); a = np.clip(a * (.82 + .3 * nn)[..., None], 0, 255).astype(np.uint8); c = n.new('ShaderNodeTexCoord'); m = n.new('ShaderNodeMapping'); m.inputs['Scale'].default_value = (1 / .24, 1 / .336, 1); m.inputs['Location'].default_value = (.5, .5, 0); l.new(c.outputs['Object'], m.inputs[0]); t = n.new('ShaderNodeTexImage'); t.image = K.image(a, 'board'); l.new(m.outputs[0], t.inputs[0]); l.new(t.outputs[0], p.inputs['Base Color'])
    bo = K.box('slate', (.24, .336, .014), wood, .003, loc=(0, .02, .805), rot=(.05, 0, .10)); fc = K.grid('face', *np.meshgrid(np.linspace(-.108, .108, 4), np.linspace(-.155, .155, 4)), np.zeros((4, 4)) + .0074, K.mat('face', '#ece2cb', .55, tex=board), loc=(0, .02, .805), rot=(.05, 0, .10)); g('slate', bo, fc, K.lathe('hnd', [(0, 0), (.016, 0), (.014, .07), (.018, .09), (0, .095)], wood, 32, loc=(-.0168, .186, .813), rot=(-math.pi / 2 + .05, 0, .10)), K.lathe('ip2', [(0, 0), (.028, 0), (.034, .012), (.03, .032), (.018, .04), (.02, .046), (.014, .046), (.012, .036), (0, .03)], pot, 48, loc=(.22, -.04, .79))); pen('slate', (.19, -.19, .797), (math.pi / 2 - .02, 0, .3))
    cv = K.mat('cover', '#3f4a1c', .55, bump=(140, .3, .0015)); go = K.mat('gold', '#d9a441', .3, 1); g('book', K.box('pg', (.146, .206, .036), K.mat('pg', '#efe2c0', .9, bump=(300, .4, .001)), .003, loc=(.0, .02, .822), rot=(0, 0, .15)), *[K.box('cv', (.156, .216, .005), cv, .002, loc=(0, .02, z), rot=(0, 0, .15)) for z in (.8015, .8425)], *[K.box('ln', (w, h, .0012), go, 0, loc=(x * math.cos(.15) - y * math.sin(.15), .02 + x * math.sin(.15) + y * math.cos(.15), .8455), rot=(0, 0, .15)) for w, h, x, y in ((.128, .0016, 0, .092), (.128, .0016, 0, -.092), (.0016, .185, .064, 0), (.0016, .185, -.064, 0))], K.box('rb', (.007, .075, .0012), go, 0, loc=(.028, -.115, .8), rot=(.12, 0, .2)))
    tt = G['table2'][0]; g('book', drape(K, 'ob_cloth', (.62, .5), (0, .02, .82), [tt], linen, .15, 80, 20, crumple=.015, seed=3)); G['book'][-1].location.z -= .006
    sun = K.sun((0, 0, -1), 1); fill = K.area((0, -1.2, 2.2), (.2, .1, 0), 1.4, 0, '#ffc48f'); fill.visible_camera = False
    return dict(K=K, W=W, G=G, LP=LP, cam=K.cam(40, 0), sun=sun, fill=fill)
def shot(S, n, u):
    import mathutils
    K, s = S['K'], SHOTS[n]; on = set(s['on'].split()); L = s['light']; on |= {'table2'} if on & {'slate', 'book'} else set(); on |= {'lamps'} if 'gifts2' in on else set()
    if S.get('n') != n:
        S['n'] = n
        for k, obs in S['G'].items():
            for o in obs: o.hide_render = not (k in on or (k == '_wall' and on & {'market', 'scribe'}) or (k == 'reedpen' and 'scribe' in on and 'away' not in on))
        S['sun'].data.energy = L[0]; S['sun'].data.color = lin(L[2])[:3]; S['sun'].data.angle = .02; S['sun'].rotation_euler = mathutils.Vector([-q for q in L[1]]).to_track_quat('-Z', 'Y').to_euler(); b = S['W'].node_tree.nodes['Background']; b.inputs[0].default_value = lin(L[3]); b.inputs[1].default_value = L[4]
    c = mix(s['lit'][0], s['lit'][1], ease(.08, .92, u)) if s['lit'] else 0; tot = 0
    for i, (k, f, p) in enumerate(S['LP']): a = min(1, max(0, c - i)) if k in on else 0; a = a * a * (3 - 2 * a); f.hide_render = a < .02; f.scale = (max(.01, a),) * 3; p.data.energy = (2.6 if 'many' in on else 3.6) * a; tot += a
    S['fill'].data.energy = {'scribe': 16, 'market': 10}.get(s['on'].split()[0], min(7, 1.3 * tot)) * (.5 if 'away' in on else 1); e = u * u * (3 - 2 * u) * .35 + u * .65; at = lambda i: tuple(mix(np.array(s['a'][i], float), np.array(s['b'][i], float), e)); K.look(S['cam'], at(0), at(1), lens=mix(*s['lens'], e))
def frame(bpy, ctx, S, i, t): n = min(len(SHOTS) - 1, int(t / EACH)); shot(S, n, (t - n * EACH) / EACH)
