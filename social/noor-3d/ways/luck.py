# ---- Can a black cat ruin your day?
def blackcat(K, loc, rot=0., h=.30, par=None):
    fur = K.D.materials.get('fur') or K.mat('fur', '#0b0a0b', .42, bump=(420, .55, .0016), Sheen_Weight=.35, Sheen_Roughness=.35); return put(K, 'concrete_cat_statue', loc, rot, h=h, par=par, mat=fur)
@stage
def catstreet(b, K):
    """An old street after rain, one lamp. A cat sits in the middle of the road; a car stands across it with its lights on. At sunrise the car is gone and a blue door stands a little open."""
    T = {'w2': sky(K, ((-1, '#c98f6a'), (-.02, '#ffcf96'), (.08, '#ffc58a'), (.25, '#d9b7b0'), (1, '#6f97c9')), .95), 'w': K.world('#1a2844', .30)}; r = np.random.default_rng(4); wet = tile(K, 'rd', 'cobblestone_floor_08', 2.2, '#8d8a86', .30, 1.3, .55, sat=.5); T['wet'] = wet; X, Y = np.meshgrid(np.linspace(-2.3, 2.3, 200), np.linspace(-7, 26, 800)); K.grid('rd', X, Y, -.035 * (X / 2.3) ** 2 + .012 * (noise(X * 1.3, Y * 1.3, 5, 4) - .5), wet)
    kb = tile(K, 'kb', 'stone_floor', 1.4, '#a8a096', .5, 1., .3, sat=.5); wa = [tile(K, f'h{i}', t, 2.6, c, .9, 1.) for i, (t, c) in enumerate((('worn_plaster_wall', '#b79f7e'), ('peeling_painted_wall', '#a9aa9a'), ('painted_plaster_wall', '#b98f6c'), ('worn_plaster_wall', '#a88a74')))]; dk = K.mat('dk', '#07090d', .3); wl = K.mat('wlit', '#ffb765', 1, emit=1.9); fr = tile(K, 'fr', 'weathered_planks', .9, '#6d5a48', .7, 1.); T['lit'] = wl
    for s in (-1, 1):
        K.box('kb', (.62, 34, .14), kb, .015, loc=(s * 2.60, 9.5, .035)); y = -7.
        for i in range(8):
            L = r.uniform(3.4, 4.8); h = r.uniform(4.6, 6.4); m = wa[(i + (s > 0)) % 4]; a, z = y, y + L
            if s > 0 and a < 1.2 < z: a_, z_ = .72, 1.62; [K.box('hs', q, m, 0, loc=l) for q, l in (((.4, a_ - a, h), (3.1, (a + a_) / 2, h / 2)), ((.4, z - z_, h), (3.1, (z + z_) / 2, h / 2)), ((.4, z_ - a_, h - 2.15), (3.1, (a_ + z_) / 2, 2.15 + (h - 2.15) / 2)))]
            else: K.box('hs', (.4, L, h), m, 0, loc=(s * 3.1, (a + z) / 2, h / 2)); K.box('do', (.05, .86, 2.02), fr, .005, loc=(s * 2.89, a + L * .30, 1.12)) if i % 2 else None
            for q in (.32, .72):
                for zz in (3.1, 5.2):
                    if zz + .7 > h or (s > 0 and a < 1.2 < z and zz < 3): continue
                    on = r.random() < .16; yy = a + L * q; K.box('wi', (.03, .78, 1.12), wl if on else dk, 0, loc=(s * 2.895, yy, zz)); [K.box('wf', q_, fr, .004, loc=l) for q_, l in (((.07, .07, 1.26), (s * 2.88, yy - .42, zz)), ((.07, .07, 1.26), (s * 2.88, yy + .42, zz)), ((.07, .04, 1.12), (s * 2.88, yy, zz)), ((.07, .92, .07), (s * 2.88, yy, zz + .6)), ((.12, 1.0, .07), (s * 2.86, yy, zz - .6)))]
            y = z
    # the lamp on its post
    ir = K.mat('ir', '#15181a', .45, .6); lx, ly = -2.42, 3.4; K.lathe('po', [(0, 0), (.09, 0), (.085, .22), (.045, .30), (.038, 3.35), (0, 3.35)], ir, 40, loc=(lx, ly, .1)); tube(K, [(lx, ly, 3.40), (lx + .1, ly, 3.70), (lx + .55, ly, 3.80), (lx + .85, ly, 3.70)], .022, ir); K.lathe('sh', [(.03, .16), (.06, .13), (.20, .0), (.195, 0), (.05, .12)], ir, 60, loc=(lx + .85, ly, 3.52)); T['bulb'] = K.mat('bu', '#ffcf8f', .3, emit=26.); K.lathe('bu', [(0, -.05), (.05, -.03), (.065, .02), (.04, .06), (0, .07)], T['bulb'], 40, loc=(lx + .85, ly, 3.53)); T['lamp'] = [spot(K, (lx + .85, ly, 3.50), (lx + .85, ly, 0), 1500, '#ffbf78', 128, .8, .06), K.point((lx + .85, ly, 3.40), 60, '#ffbf78', .06)]
    # the car: what the cat sees of it
    c = T['car'] = K.empty('car', (.25, 7.6, 0)); body = K.mat('body', '#0f1418', .16, .5, Coat_Weight=1., Coat_Roughness=.03); o = put(K, 'covered_car', par=c); o.data = o.data.copy(); o.data.materials.clear(); o.data.materials.append(body); hl = K.mat('hl', '#fff3d6', .2, emit=60.); T['hl'] = hl; tl = K.mat('tl', '#ff2a1a', .3, emit=7.); T['beam'] = []
    for s in (-1, 1):
        K.lathe('hlr', [(.0, 0), (.095, 0), (.10, .02)], hl, 50, loc=(s * .60, -2.16, .66), rot=(math.pi / 2, 0, 0), par=c); q = spot(K, (0, 0, 0), (0, -1, -.045), 1150, '#fff0d0', 44, .8, .05); q.parent = c; q.location = (s * .60, -2.22, .66); T['beam'].append(q); K.box('tl', (.22, .02, .09), tl, .01, loc=(s * .62, 2.17, .72), par=c)
    [K.lathe('wh', [(0, -.10), (.27, -.10), (.31, -.06), (.31, .06), (.27, .10), (0, .10)], K.mat('ty', '#0a0a0b', .8), 50, loc=(x, y, .31), rot=(0, math.pi / 2, 0), par=c) for x in (-.78, .78) for y in (-1.35, 1.35)]
    T['cat'] = blackcat(K, (.05, .25, .0), .25); T['cat2'] = blackcat(K, (2.42, 1.02, .106), 1.95)
    # the blue door, and home behind it
    bl = tile(K, 'bl', 'blue_painted_planks', 1.1, '#a9d4f2', .5, 1.); e = T['door'] = K.empty('dr', (2.90, .74, .12)); K.box('dl', (.045, .88, 2.02), bl, .006, loc=(0, .445, 1.01), par=e); K.lathe('kn', [(0, 0), (.012, 0), (.014, .03), (.026, .045), (.026, .06), (0, .07)], K.mat('kn', '#c29a4a', .25, 1), 30, loc=(-.02, .80, .98), rot=(0, -math.pi / 2, 0), par=e); [K.box('dj', q, fr, .006, loc=l) for q, l in (((.46, .08, 2.12), (3.08, .70, 1.10)), ((.46, .08, 2.12), (3.08, 1.64, 1.10)), ((.46, 1.0, .08), (3.08, 1.17, 2.18)))]
    K.box('rf', (3, 3, .06), tile(K, 'rf', 'old_wooden_floor_01', 1.4, '#a07a55', .5, .7), 0, loc=(4.4, 1.2, .09)); pl = K.mat('pl', '#d8b98c', .9); [K.box('rw', q, pl, 0, loc=l) for q, l in (((.06, 3, 3), (5.2, 1.2, 1.5)), ((3, .06, 3), (4.4, -.3, 1.5)), ((3, .06, 3), (4.4, 2.7, 1.5)), ((3, 3, .06), (4.4, 1.2, 2.9)))]; T['home'] = [K.point((3.9, 1.7, 1.7), 95, '#ffb968', .12)]; K.box('step', (.42, 1.1, .13), kb, .015, loc=(2.72, 1.17, .045)); T['sun'] = K.sun((.62, -1.0, -.42), 6.5, '#ffca8c', .012); T['sky'] = K.area((0, 24, 12), (0, 0, 0), 14, 900, '#ffd2a0'); return T
@moves
def mv_catstreet(T, K, k, u):
    d = k.get('dawn', 0.); on = 1 - d; [setattr(q.data, 'energy', e * on) for q, e in zip(T['lamp'], (1500, 60))]; T['bulb'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 26 * on + .2; K.b.context.scene.world = T['w2' if d else 'w']; T['sun'].hide_render = T['sky'].hide_render = not d; T['lit'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 1.9 * on + .15 * d
    K.show(T['car'], not d); a = k.get('turn', (0, 0)); T['car'].rotation_euler = (0, 0, mix(a[0], a[1], ease(0, 1, u) * .5 + u * .5)); T['car'].location = (mix(.25, .55, u) if a[1] else .25, 7.6, 0)
    T['cat'].hide_render = 'home' in k; T['cat2'].hide_render = 'home' not in k; h = k.get('home', (.0, .0)); T['door'].rotation_euler = (0, 0, -mix(h[0], h[1], ease(.05, .85, u))); T['home'][0].data.energy = 95 if 'home' in k else 40
V(100, 'catstreet', ((-.42, -2.3, .34), (.03, 1.2, .56)), ((-.26, -1.55, .30), (.03, 1.2, .50)), (34, 35), 4., focus=(.05, .25, .15), step=4)          # 100 the cat in the road, the headlights behind it
V(101, 'catstreet', ((-1.35, -1.6, .95), (.3, 6.6, .72)), ((-1.25, -1.2, .95), (.55, 7.0, .72)), (36, 37), 4., focus=(.25, 7.0, .7), step=2, turn=(0., 1.75), secs=2.4)   # 101 the car turns round
V(102, 'catstreet', ((-.42, -1.05, .24), (.05, .25, .165)), ((-.30, -.80, .22), (.05, .25, .165)), (50, 53), 2.8, focus=(.05, .16, .17), step=4)          # 102 the cat, near
V(103, 'catstreet', ((.62, -.95, .20), (.05, .28, .16)), ((.46, -.82, .19), (.05, .28, .16)), (52, 54), 2.8, focus=(.05, .16, .17), step=4)              # 103 the cat from the other side
V(104, 'catstreet', ((-1.0, -4.8, 1.35), (.2, 6, 1.45)), ((-.75, -3.4, 1.30), (.2, 6, 1.45)), (30, 31), 0, dawn=1.)                                       # 104 the same street at sunrise, empty but for her
V(105, 'catstreet', ((-.25, -1.15, .62), (2.75, 1.15, .74)), ((.35, -.60, .56), (2.78, 1.15, .66)), (36, 38), 4., focus=(2.42, 1.02, .3), dawn=1., home=(.12, .34), step=2, ex=.1)     # 105 she sits before a blue door
V(106, 'catstreet', ((1.20, .10, .42), (2.75, 1.12, .48)), ((1.42, .28, .40), (2.75, 1.12, .46)), (40, 43), 2.8, focus=(2.42, 1.02, .28), dawn=1., home=(.34, .95), step=2, secs=2.6, ex=.1)     # 106 the door opens, warm light falls on her
@stage
def months(b, K):
    """A calendar in a shop window at night. The second month is crossed out in red."""
    K.world('#26385c', .22); wall(K, 'weathered_planks', 1.5, '#8d7f6e', y=.0, bump=1.1); W, Hh = 1500, 2100; im = blank(W, Hh, (240, 233, 216), 3); d = ImageDraw.Draw(im); ink = (44, 48, 30); N_ = ('MUHARRAM', 'SAFAR', 'RABI I', 'RABI II', 'JUMADA I', 'JUMADA II', 'RAJAB', "SHA'BAN", 'RAMADAN', 'SHAWWAL', "DHUL QI'DAH", 'DHUL HIJJAH')
    d.rectangle((0, 0, W, 250), fill=(76, 80, 34)); d.text((W / 2, 128), 'THE YEAR', font=fnt(120, 650, True), fill=(248, 242, 229), anchor='mm')
    for i, s in enumerate(N_):
        x, y = 60 + (i % 3) * 470, 320 + (i // 3) * 435; d.text((x + 215, y + 28), s, font=fnt(48, 650), fill=ink, anchor='mm'); [d.ellipse((x + 38 + (q % 7) * 59 - 11, y + 100 + (q // 7) * 58 - 11, x + 38 + (q % 7) * 59 + 11, y + 100 + (q // 7) * 58 + 11), fill=(150, 148, 122) if q % 7 != 5 else (198, 146, 44)) for q in range(29 + i % 2)]
    w, h = .50, .70; e = K.empty('cal', (0, -.018, 1.45)); X, Z = np.meshgrid(np.linspace(-w / 2, w / 2, 40), np.linspace(-h / 2, h / 2, 50)); uvgrid(K, 'cal', X, -.004 - .010 * (1 - (Z + h / 2) / h) ** 2 * (1 + .5 * np.sin(X * 9)), Z, pic(K, 'cal', np.array(im), .8, bump=500), par=e); K.box('bar', (.52, .016, .022), K.mat('bar', '#3b2a1c', .5), .004, loc=(0, -.004, h / 2), par=e); tube(K, [(-.09, -.004, h / 2 + .01), (0, -.004, h / 2 + .085), (.09, -.004, h / 2 + .01)], .0015, K.mat('str', '#c9b48c', .8), par=e, order=2); K.lathe('nl', [(0, 0), (.007, 0), (.007, .004), (.003, .006), (.003, .03), (0, .03)], K.mat('nl', '#8c8f94', .3, 1), 20, loc=(0, .016, h / 2 + .087), rot=(math.pi / 2, 0, 0), par=e)
    red = K.mat('red', '#c3160f', .45, Coat_Weight=.3); T = {'x': []}; cx, cz = (60 + 470 + 215) / W * w - w / 2, h / 2 - (320 + 175) / Hh * h
    for q, (a, z) in enumerate((((-.066, .066), (.068, -.064)), ((.070, .060), (-.064, -.070)))): t = np.linspace(0, 1, 40); P_ = np.array(a) + (np.array(z) - a) * t[:, None]; P_[:, 1] += .004 * np.sin(t * 7 + q * 2); n_ = np.array((-(z[1] - a[1]), z[0] - a[0])); n_ = n_ / np.linalg.norm(n_); wd = (.0062 + .0016 * np.sin(t * 5 + q))[:, None]; L_, R_ = P_ - n_ * wd, P_ + n_ * wd; o = K.grid('x', np.stack([L_[:, 0], R_[:, 0]]), np.zeros((2, 40)), np.stack([L_[:, 1], R_[:, 1]]), red, loc=(cx, -.0165 - .001 * q, cz), par=e); T['x'].append((o, L_, R_))
    T['l'] = day(K, (-1.5, -2.3, 2.5), (.02, 0, 1.45), 330, '#ffc98a', .8, 1.0, 2, 3, .30, .03, 34); T['f'] = K.area((1.6, -1.6, 1.5), (0, 0, 1.4), 1., 10, '#8fa9de'); return T
@moves
def mv_months(T, K, k, u):
    for i, (o, L_, R_) in enumerate(T['x']):
        a, z = (.06 + .22 * i, .24 + .22 * i) if 'draw' in k else (0, 0); g = ease(a, z, u) if 'draw' in k else 1.
        if 'wipe' in k: g = 1 - ease(.12 + .16 * i, .42 + .16 * i, u)
        o.hide_render = g < .01; j = np.clip(np.arange(40), 0, max(1, 39 * g)); q0, q1 = np.floor(j).astype(int), np.ceil(j).astype(int); f = (j - q0)[:, None]; A, B = (L_[q0] * (1 - f) + L_[q1] * f), (R_[q0] * (1 - f) + R_[q1] * f); o.data.vertices.foreach_set('co', np.stack([np.concatenate([A[:, 0], B[:, 0]]), np.zeros(80), np.concatenate([A[:, 1], B[:, 1]])], -1).reshape(-1).astype(np.float32)); o.data.update()
    m = k.get('morning', 0); T['l'].data.energy = 520 if m else 330; T['l'].data.color = lin('#fff0d2' if m else '#ffc98a')[:3]; T['f'].data.energy = 34 if m else 10
V(107, 'months', ((-.34, -1.45, 1.30), (.0, 0, 1.52)), ((-.16, -1.10, 1.44), (.0, 0, 1.53)), (42, 44), 4., focus=(0, 0, 1.55), step=2, draw=1, secs=2.6)            # 107 a month is crossed out in red
V(108, 'months', ((.24, -1.05, 1.50), (.0, 0, 1.55)), ((.12, -.92, 1.52), (.0, 0, 1.55)), (42, 44), 4., focus=(0, 0, 1.55), step=2, wipe=1, morning=1, secs=2.8)     # 108 the red goes away
@stage
def catbowl(b, K):
    """Morning, a stone step. The washing bowl leans on a pebble, so that a cat can reach the water; wet paw prints lead to it."""
    K.world('#c9d6e6', .45); st = tile(K, 'st', 'stone_floor', 1.5, '#d8ccb8', .75, 1.3, sat=.5); K.box('s1', (4, 1.3, .16), st, .02, loc=(0, .35, -.08)); K.box('s2', (6, 3, .16), st, .02, loc=(0, -1.75, -.25)); mud = tile(K, 'mu', 'clay_plaster', 1.6, '#d9bd98', .95, 1.4, sat=.55); K.box('w', (6, .3, 3), mud, 0, loc=(0, 1.1, 1.4)); T = {}
    tp = math.radians(9.5); cl = clay(K, 'bw', '#a8623a', .5, .15); e = K.empty('b', (0, 0, .004)); e.rotation_euler = (0, tp, 0); K.lathe('bw', [(0, 0), (.062, 0), (.068, .008), (.108, .036), (.140, .074), (.146, .088), (.139, .089), (.130, .076), (.100, .042), (.055, .014), (0, .012)], cl, 110, par=e, loc=(-.062, 0, 0)); bo = prop(K, 'namaqualand_boulder_04'); o = K.add('pb', bo, loc=(-.150, .0, .0), rot=(0, 0, .8)); o.scale = (.075 / max(bo['size'][:2]),) * 3
    wa = K.mat('wa', '#0e1c22', .015, Coat_Weight=1., IOR=1.5, Specular_IOR_Level=1.); th, q = np.meshgrid(np.linspace(0, 2 * math.pi, 160), np.linspace(0, 1, 90)); rx, ry = .108, .118; T['w'] = K.grid('wa', q * rx * np.cos(th), q * ry * np.sin(th), 0 * q, wa, loc=(-.040, 0, .066)); T['g'] = (q, th, rx, ry)
    T['cat'] = blackcat(K, (.245, .035, .0), -math.pi / 2 - .12, .30); wt = K.mat('wt', '#4a3a2c', .08, Coat_Weight=1.); r = np.random.default_rng(2)
    for i in range(7):  # wet paw prints: one pad, four toes
        x, y = .42 + i * .105, -.02 - .05 * i + (.028 if i % 2 else -.028); g = K.empty('pw', (x, y, .0006)); g.rotation_euler = (0, 0, math.pi / 2 + .42); g.scale = (1. - .06 * i,) * 3; K.lathe('pd', [(0, .0008), (.008, .0006), (.0105, 0)], wt, 24, par=g).scale = (1.15, .9, 1); [K.lathe('pt', [(0, .0007), (.0035, .0005), (.0048, 0)], wt, 16, loc=(a, c, 0), par=g) for a, c in ((-.0125, .010), (-.0045, .0165), (.0045, .0165), (.0125, .010))]
    for i in range(12): a, z = r.uniform(0, 6.28), r.uniform(.17, .30); s = r.uniform(.003, .009); K.lathe('sp', [(0, .0010), (s * .7, .0008), (s, 0)], wt, 16, loc=(z * math.cos(a) - .04, z * math.sin(a), .0003))
    ja = clay(K, 'ja', '#b8794c', .5); jar(K, ja, (-.55, .42, 0), .4, s=1.2); day(K, (-1.7, -1.5, 1.7), (.05, 0, .08), 520, '#ffdca4', .8, 1.0, 2, 2, .3, .03, 42); K.area((1.4, -1.2, 1.1), (0, 0, .1), 1., 14, '#b9cdf0'); return T
@moves
def mv_catbowl(T, K, k, u):
    q, th, rx, ry = T['g']; t = k.get('t', 0) + u * k['secs']; x, y = q * rx * np.cos(th), q * ry * np.sin(th); d = np.hypot(x - .085, y); z = .0006 * np.sin(d * 190 - 9 * t) * np.exp(-d * 11) * np.clip((1.02 - q) * 8, 0, 1); T['w'].data.vertices.foreach_set('co', np.stack([x, y, z], -1).reshape(-1).astype(np.float32)); T['w'].data.update()
V(109, 'catbowl', ((-.40, -1.15, .62), (.12, .05, .13)), ((-.28, -.95, .54), (.12, .05, .13)), (40, 42), 4., focus=(.1, 0, .1), step=4)                 # 109 a bowl on a step, a cat at the water
V(110, 'catbowl', ((-.10, -.62, .30), (.06, .02, .105)), ((-.02, -.55, .27), (.07, .02, .105)), (48, 51), 2.8, focus=(.02, -.03, .08), step=3, t=3.)       # 110 the bowl leans towards her
V(111, 'catbowl', ((.82, -.72, .46), (.12, .05, .08)), ((.66, -.70, .42), (.10, .05, .09)), (42, 44), 2.8, focus=(.2, 0, .1), step=4, t=6.)               # 111 her wet steps on the stone
