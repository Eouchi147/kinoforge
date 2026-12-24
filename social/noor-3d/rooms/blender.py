"""Real Life, a preview: one bedroom at night, lit only by a phone. The camera leaves through the open wall and finds a whole building of the same rooms, cut open like a doll's house. Then one phone goes dark, a lamp comes on, and the light goes from room to room. Nobody is shown: only shapes under the covers. In metres."""
import math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..'))
from kit3d import *
from drape import drape
from phone import tape, tape_at
DURATION = 14.; SETTINGS = {'samples': 56, 'denoise': True, 'look': 'AgX - Medium High Contrast', 'max_bounces': 5, 'exposure': .8}
W, H, D, T = 3.7, 2.75, 3.6, .22; NC, NR = 5, 7; C0, R0 = 2, 3  # room size, wall thickness, columns, floors, and the room of the story
def org(c, r): return np.array([(c - C0) * (W + T), 0, (r - R0) * (H + T)])
def warm(c, r):  # the moment a room changes: nearest rooms first
    d = math.hypot((c - C0) * 1.0, (r - R0) * .8); q = np.random.default_rng(c * 31 + r * 7 + 2).random(); return 7.5 if d == 0 else 8.7 + d * .72 + q * .75
def quilt(K, mat, bx, hy, bw, bl):  # a real cover that fell on a real mattress
    bed = K.box('hitbed', (bw, bl, .22), None, .06, loc=(bx, hy - bl / 2 - .03, .47)); lump = [K.box('hit', w, None, .05, loc=p, rot=(0, 0, a)) for w, p, a in (((.5, .9, .07), (bx - .15, hy - 1.35, .60), .3), ((.34, .5, .06), (bx + .3, hy - 1.1, .60), -.5))]; o = drape(K, 'quilt', (1.9, 1.55), (bx, hy - 1.28, .82), [bed, *lump], mat, .06, 150, 50, stiff=3., thick=.022, crumple=.05, seed=8)
    for h in (bed, *lump): h.hide_render = True
    return o
def build(bpy, ctx):
    import mathutils; K = Kit(bpy); r = np.random.default_rng(4); S = dict(K=K, room=[]); K.world('#16233f', .8)
    WL = [tile(K, 'wall%d' % i, 'white_plaster_02', 2.2, c, .9, .6) for i, c in enumerate(('#b9b49a', '#7e8a6c', '#a5705a', '#6f8791', '#c9a86a', '#8c7a92', '#94a08f'))]; FL = [tile(K, 'fl%d' % i, t, 1.6, c) for i, (t, c) in enumerate((('herringbone_parquet', '#d8c0a0'), ('oak_veneer_01', '#c8a888'), ('wood_table_001', '#b89878')))]
    slab = tile(K, 'slab', 'clay_plaster', 3, '#5b5f66', .85, .8); wood = [tile(K, 'wd%d' % i, 'oak_veneer_01', .8, c) for i, c in enumerate(('#c79a6a', '#7a5236', '#e6d6bd'))]; LN = [tile(K, 'ln%d' % i, 'rough_linen', .5, c, .95, .8) for i, c in enumerate(('#e9e2d2', '#8fa3ad', '#c98e6b', '#7d8a5a', '#b9a3b4', '#d8b765'))]; dark = K.mat('dark', '#0c0d10', .12, .3); white = K.mat('white', '#efe9dc', .5); gold = K.mat('gold', '#d6a64a', .3, 1); clay = K.mat('claypot', '#a65f3e', .85); soil = K.mat('soil', '#2a1c12', 1)
    P = {n: prop(K, n) for n in ('potted_plant_01', 'anthurium_botany_01:b', 'calathea_orbifolia_01:a', 'WoodenChair_01', 'dining_chair_02', 'wooden_stool_01', 'ceramic_vase_01', 'ceramic_vase_02', 'wicker_basket_01', 'ArmChair_01', 'Rockingchair_01')}
    def put(n, x, y, z, h, rz, par):
        m = P.get(n)
        if m is None: return
        o = K.add(n, m, loc=(x, y, z), rot=(0, 0, rz), par=par); o.scale = (h / m['size'][2],) * 3 if 'size' in m else (1,) * 3
    def screen(seed):  # an endless feed: coloured cards that slide up
        q = np.random.default_rng(seed); a = np.full((1024, 128, 3), 18, np.uint8); y = 6
        while y < 1000: h = int(q.integers(60, 130)); a[y:y + h, 8:120] = np.array([(82, 130, 210), (220, 96, 110), (120, 200, 190), (235, 200, 120), (150, 110, 210), (225, 232, 240)][q.integers(6)]); a[y + h + 5:y + h + 10, 8:int(q.integers(50, 118))] = 170; y += h + 20
        im = K.image(a, 'feed%d' % seed); im.pack()
        def f(n, l, p):
            c = n.new('ShaderNodeTexCoord'); m = n.new('ShaderNodeMapping'); m.name = 'SCROLL'; m.inputs['Scale'].default_value = (1, .21, 1); t = n.new('ShaderNodeTexImage'); t.image = im; l.new(c.outputs['Generated'], m.inputs[0]); l.new(m.outputs[0], t.inputs[0]); l.new(t.outputs[0], p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value = 3
        return K.mat('screen%d' % seed, '#050505', .1, tex=f)
    def cover(seed, bw, bl):  # a cover over someone asleep or not: a long low body with a raised, lit tent near the head
        u = np.linspace(-1, 1, 120); v = np.linspace(0, 1, 190); U, V = np.meshgrid(u, v); X = U * (bw / 2 + .07); Y = -V * bl; b = .25 * np.exp(-(np.abs(U + .10 * np.sin(V * 5 + seed)) / .56) ** 3) * (.62 + .38 * np.cos((V - .2) * 2.2)) * np.clip((1 - V) * 9, 0, 1); knees = .17 * np.exp(-((U - .1) / .3) ** 2 - ((V - .62) / .13) ** 2); fold = .075 * (noise(U * 1.6 + V * 1.1 + seed, V * 2.6 - U * .9 + seed, seed, 6, .55, ridge=True) - .4); Z = b + knees + fold + .02; e = np.clip((np.abs(U) - .84) / .16, 0, 1); return X, Y, Z * (1 - e) - .26 * e ** 1.5
    for c in range(NC):
        for f in range(NR):
            o = org(c, f); q = np.random.default_rng(c * 17 + f * 101 + 5); e = K.empty('room', tuple(o)); hero = (c, f) == (C0, R0); wl = WL[6 if hero else int(q.integers(len(WL)))]; mir = 1 if hero or q.random() < .5 else -1
            # the shell, open to the front
            K.box('floor', (W + .02, D, .06), FL[0 if hero else int(q.integers(3))], 0, loc=(0, D / 2, .03), par=e); K.box('back', (W + .02, .05, H), wl, 0, loc=(0, D - .025, H / 2), par=e); [K.box('side', (.04, D, H), wl, 0, loc=(s * (W / 2 - .02), D / 2, H / 2), par=e) for s in (-1, 1)]; K.box('ceil', (W, D, .04), white, 0, loc=(0, D / 2, H - .02), par=e); [K.box('skirt', (W, .02, .1), white, .004, loc=(0, D - .06, .11), par=e)]
            m = K.empty('m', par=e); m.scale = (mir, 1, 1); bx = -.62; bw = 1.35; bl = 2.05; hy = D - .16
            K.box('head', (bw + .16, .07, 1.0), wood[int(q.integers(3))], .03, loc=(bx, hy, .5), par=m); K.box('base', (bw + .04, bl, .26), wood[1], .02, loc=(bx, hy - bl / 2 - .03, .25), par=m); K.box('mattress', (bw, bl, .22), LN[0], .07, loc=(bx, hy - bl / 2 - .03, .46), par=m); X, Y, Z = cover(int(q.integers(99)), bw, 1.62); ci = int(q.integers(1, 6)); (K.grid('cover', X, Y, Z, LN[ci], par=m, loc=(bx, hy - .46, .58)).modifiers.new('s', 'SOLIDIFY').__setattr__('thickness', .03) if not hero else quilt(K, LN[2], bx, hy, bw, bl))
            for s in (-1, 1):
                u = np.linspace(-1, 1, 40); U, V = np.meshgrid(u, u); z = .11 * (np.clip(1 - np.abs(U) ** 3, 0, 1) * np.clip(1 - np.abs(V) ** 3, 0, 1)) ** .55 * (1 + .25 * noise(U * 2 + s, V * 2, 5, 3)); [K.grid('pillow', U * .31, V * .21, z * k, LN[0], loc=(bx + s * .33, hy - .27, .66), rot=(.35, 0, .06 * s), par=m) for k in (1, -.5)]
            K.box('stand', (.44, .38, .5), wood[int(q.integers(3))], .015, loc=(bx + bw / 2 + .36, hy - .16, .31), par=m); lx, ly, lz = bx + bw / 2 + .44, hy - .10, .56; K.lathe('foot', [(0, 0), (.08, 0), (.08, .015), (.014, .03), (.014, .22), (0, .22)], gold, 40, loc=(lx, ly, lz), par=m); sh = K.mat('shade', '#f4e2bd', .9, Transmission_Weight=.0); sh.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value = lin('#ffb65e'); K.lathe('shade', [(.13, .19), (.085, .36)], sh, 48, loc=(lx, ly, lz), par=m)
            L = K.point((lx, ly - .02, lz + .30), 0, '#ffae58', .07, par=m); up = K.point((lx - .05, ly - .25, lz + .62), 0, '#ffb365', .22, par=m)
            # the phone in the hands of someone under the covers: we see its light and its screen
            ph = K.empty('ph', (bx + .10, hy - .80, .98), par=m); ph.rotation_euler = (math.radians(62), 0, .25); ph.location, ph.rotation_euler = ((bx + .16, hy - .44, .775), (math.radians(58), 0, .10)) if hero else (ph.location, ph.rotation_euler); K.box('case', (.105, .21, .012), dark, .005, par=ph); sc = screen(c * 9 + f) if not hero else tape(K); K.box('glass', (.096, .198, .002), sc, 0, par=ph, loc=(0, 0, .0075)); PL = K.area((0, 0, 0), (0, 0, 1), .16, 0, '#7fb4ff', .26); PL.parent = ph; PL.location = (0, 0, .03); PL.rotation_euler = (math.pi, 0, 0); BL = K.point((bx + .10, hy - .92, 1.22), 0, '#7fb4ff', .28, par=m)
            # a round clock, a window with the city, a rug, books, a plant, a chair: every home a little different
            ck = K.empty('clock', (.34 if hero else .95, D - .07, 1.95), par=m); K.lathe('cf', [(0, .012), (.17, .012), (.175, .03), (.195, .03), (.195, 0), (0, 0)], white, 64, rot=(math.pi / 2, 0, 0), par=ck); hh = []
            for ln, wd in ((.085, .014), (.14, .009)): h = K.empty('h', (0, -.02, 0), par=ck); K.box('hand', (wd, .006, ln), dark, 0, loc=(0, 0, ln / 2 - .015), par=h); hh.append(h)
            for k in range(12): a = k * math.pi / 6; K.box('tick', (.006, .004, .022), dark, 0, loc=(.148 * math.sin(a), -.014, .148 * math.cos(a)), rot=(0, a, 0), par=ck)
            if not hero and q.random() < .55: K.box('frame', (.62, .03, .78), wood[int(q.integers(3))], .01, loc=(bx, D - .07, 1.75), par=m); K.box('pic', (.52, .01, .68), LN[int(q.integers(1, 6))], 0, loc=(bx, D - .09, 1.75), par=m)
            K.lathe('rug', [(0, .012), (.72, .012), (.75, 0)], LN[int(q.integers(1, 6))], 64, loc=(.85, 1.05, .06), par=m)
            if hero or q.random() < .6:
                z = 1.25 if hero else q.uniform(1.2, 1.5); K.box('shelf', (.9, .2, .03), wood[1], .005, loc=(1.22, D - .15, z), par=m); x = .82
                while x < 1.5: w_ = q.uniform(.022, .05); hb = q.uniform(.17, .26); K.box('book', (w_, .15, hb), LN[int(q.integers(1, 6))], .003, loc=(x, D - .15, z + .015 + hb / 2), par=m); x += w_ + .003
            pn = ('potted_plant_01', 'anthurium_botany_01:b', 'calathea_orbifolia_01:a')[int(q.integers(3))]; ph_ = q.uniform(.6, 1.0); pz = q.uniform(0, 6)
            if pn == 'potted_plant_01': put(pn, 1.45, D - .5, .06, ph_, pz, m)
            else: K.lathe('pot', [(0, 0), (.115, 0), (.155, .24), (.172, .24), (.176, .29), (.158, .29), (.152, .262)], clay, 48, loc=(1.40, D - .52, .06), par=m); K.lathe('soil', [(0, .27), (.09, .268), (.153, .262)], soil, 32, loc=(1.40, D - .52, .06), par=m); put(pn, 1.40, D - .52, .318, .5 * ph_, pz, m)  # a pot of clay, earth in it, the plant standing in the earth
            if q.random() < .7: put(('WoodenChair_01', 'dining_chair_02', 'ArmChair_01', 'Rockingchair_01')[int(q.integers(4))], 1.2, 1.2, .07, .92, q.uniform(1.6, 3.6), m)
            if q.random() < .5: put('wicker_basket_01', -1.45, .7, .06, .34, 1, m)
            bk = None
            if hero:  # an open book on a small wooden stand, plain pages, no words invented
                bk = K.empty('bk', (.40, hy - .48, .60), par=m); bk.location = (bx + bw / 2 + .30, hy - .26, .60); bk.rotation_euler = (math.radians(38), 0, -.12); pg = K.mat('page', '#f6ecd2', .8); S['leafs'] = []
                for s in (-1, 1): h = K.empty('lf', par=bk); K.box('cov', (.135, .19, .006), K.mat('cov', '#2f4a34', .6), .002, loc=(s * .0675, 0, 0), par=h); K.box('pgs', (.128, .18, .016), pg, .004, loc=(s * .065, 0, .011), par=h); S['leafs'].append((h, s))
            S['room'].append((c, f, L, up, PL, sc, sh, hh, warm(c, f), q.uniform(0, 9), ph, hero, BL))
    # the building around them, cut like a cake, and the city behind
    x1 = (NC * (W + T)) / 2; z0, z1 = org(0, 0)[2] - T, org(0, NR - 1)[2] + H + T
    for c in range(NC + 1): K.box('wall', (T, D + .1, z1 - z0), slab, .02, loc=((c - C0) * (W + T) - (W + T) / 2, D / 2, (z0 + z1) / 2))
    for f in range(NR + 1): K.box('deck', (2 * x1 + T, D + .14, T), slab, .02, loc=(0, D / 2, z0 + T / 2 + f * (H + T)))
    K.box('roof', (2 * x1 + .7, D + .8, .25), slab, .03, loc=(0, D / 2, z1 + .1)); K.box('tank', (2.4, 1.8, 1.5), slab, .05, loc=(-5.5, 2.2, z1 + .95)); K.box('hut', (3.0, 2.4, 2.0), slab, .05, loc=(4.6, 2.4, z1 + 1.2)); [K.lathe('mast', [(.03, 0), (.02, 3.4), (0, 3.4)], dark, 12, loc=(x, 2, z1 + .2)) for x in (-2.2, 1.1)]
    K.box('street', (200, 160, .2), K.mat('road', '#15171c', .35, bump=(2, .3, .02)), 0, loc=(0, 40, z0 - .5)); bl = K.mat('far', '#11182a', .9); lit = [K.mat('lit%d' % i, c, 1, emit=e) for i, (c, e) in enumerate((('#7fa9e8', 2.2), ('#e8c084', 1.6), ('#9cc0f0', 1.3)))]; V, F_ = {0: [], 1: [], 2: []}, {0: [], 1: [], 2: []}
    for i in range(46):
        a = r.uniform(-1, 1); x = a * 95; y = r.uniform(22, 85); w = r.uniform(7, 15); h = r.uniform(9, 40) * (.6 + .4 * abs(a)); K.box('blk', (w, 8, h), bl, 0, loc=(x, y, z0 + h / 2))
        for gx in np.arange(-w / 2 + .9, w / 2 - .5, 1.7):
            for gz in np.arange(1.5, h - 1, 2.6):
                if r.random() < .34: k = int(r.choice(3, p=(.55, .2, .25))); n = len(V[k]); X, Z = x + gx, z0 + gz; V[k] += [(X - .45, y - 4.03, Z - .6), (X + .45, y - 4.03, Z - .6), (X + .45, y - 4.03, Z + .6), (X - .45, y - 4.03, Z + .6)]; F_[k].append((n, n + 1, n + 2, n + 3))
    for k in V: K.mesh('win%d' % k, V[k], F_[k], lit[k], False)
    K.sun((.5, .8, -.6), .35, '#8fa8e0', .05); S['front'] = K.area((-14, -22, 14), (0, 0, 0), 18, 4200, '#7f9fe0'); S['cam'] = K.cam(30, 2.8); return S
def frame(bpy, ctx, S, i, t):
    K = S['K']; ho = org(C0, R0)
    for c, f, L, up, PL, sc, sh, hh, tw, p, ph, hero, BL in S['room']:
        k = ease(tw, tw + .55, t); off = ease(tw - .28, tw + .05, t); st = t * 1.35 + p; jump = math.floor(st) + ease(.0, .42, st % 1); n = np.random.default_rng(int(math.floor(st)) * 7 + int(p * 99)); a, b = (np.random.default_rng((int(math.floor(st)) + d) * 7 + int(p * 99)).random(4) for d in (0, 1)); m = a + (b - a) * ease(0, .42, st % 1)
        BL.data.energy = 17 * (.65 + .6 * m[0]) * (1 - off); BL.data.color = (.36 + .28 * m[1], .58 + .2 * m[2], 1.); PL.data.energy = 3 * (.65 + .6 * m[0]) * (1 - off); PL.data.color = (.22 + .35 * m[1], .42 + .22 * m[2], 1.); q = sc.node_tree.nodes; q['SCROLL'].inputs['Location'].default_value = (0, -(jump * .13) % 1, 0); q['Principled BSDF'].inputs['Emission Strength'].default_value = 1.25 * (1 - off)
        L.data.energy = 30 * k; up.data.energy = 30 * k; sh.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 3.2 * k
        mn = (23.2 + p * .1) * 60 if not hero else 23 * 60 + 20 + 40 * ease(1.0, 3.6, t) + t * .02; hh[0].rotation_euler = (0, mn / 720 * 2 * math.pi, 0); hh[1].rotation_euler = (0, mn / 60 * 2 * math.pi, 0)
        for o in ph.children: o.hide_render = t > tw + .35  # taken to another room, as the words say
        if hero: q['SCROLL'].inputs['Location'].default_value = (0, tape_at(t), 0); q['Principled BSDF'].inputs['Emission Strength'].default_value = 1.4 * (1 - off); PL.data.energy *= .5; BL.data.energy *= 1.15; continue
        ph.location.z = mix(.98, .70, ease(tw - .3, tw + .3, t)); ph.rotation_euler = (math.radians(mix(62, 176, ease(tw - .45, tw + .1, t))), 0, .25)
    for h, s in S['leafs']: h.rotation_euler = (0, s * -mix(1.5, .16, ease(7.9, 9.0, t)), 0)
    # out through the open wall, over the whole building, and slowly home again
    u, v = ease(2.0, 6.4, t), ease(8.4, 13.7, t); far = 21.5; near = 6.0; Y0 = 1.62  # distances from the back of the room
    q = math.exp(mix(math.log(Y0 - .03 * min(t, 2)), math.log(far), u)); q = math.exp(mix(math.log(q), math.log(near), v)); y = 3.3 - q
    A, B, C = (np.array(w) for w in ((-.30 + .05 * t, 1.32), (1.6, 1.2), (.70, 1.55))); a = (q - Y0) / (far - Y0); xz = mix(mix(A, B, a), C, v); loc = np.array([xz[0], y, xz[1]])
    to = np.array([mix(mix(-.18, 0, u), .10, v), 3.3, mix(mix(1.60, 3.9, u), 2.05, v)]); w = ease(1.7, 4.6, t); c0, c1 = np.array([-.425 + .008 * t, 2.735 + .012 * t, .905]), np.array([-.455, 3.0, .85]); w2 = ease(2.3, 4.9, t)  # it begins at the phone, close enough to read the hour
    loc = mix(c0, loc, w ** 1.4); to = mix(c1, to, w2); K.look(S['cam'], ho + loc, ho + to, 0, focus=tuple(ho + np.array((-.46, 3.0, .78))), lens=mix(mix(27, 34, u), 33, v)); S['cam'].data.dof.aperture_fstop = mix(3.2, 1.2, u)
