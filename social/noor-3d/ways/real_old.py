# ---- Real Life: thirty years behind 2190
import calendar as cal_
NOTES = ('work', 'late shift', 'rent', 'call mum', 'gym', 'dentist', 'bus 7:10', 'exam', 'pay day', 'football', 'pick up car', 'dinner', 'flight', 'moving day', 'meeting', 'shopping', 'wedding', 'bank', 'party', 'day off')
def month_(y, m, seed, gap=None, w=480, h=640):
    """A calendar page that somebody has used: a word in almost every square."""
    g = np.random.default_rng(seed); im = blank(w, h, (238, 230, 210), seed, .06); d = ImageDraw.Draw(im); d.text((w / 2, 52), cal_.month_name[m].upper(), font=fnt(48, 700, True), fill=(150, 56, 40), anchor='mm'); d.text((w / 2, 98), str(y), font=fnt(32, 500), fill=(70, 62, 52), anchor='mm'); x0, y0, a, b_ = 22, 158, (w - 44) / 7, 78
    for i, n in enumerate('MTWTFSS'): d.text((x0 + a * (i + .5), y0 - 18), n, font=fnt(22, 600), fill=(90, 80, 66), anchor='mm')
    for r_, wk in enumerate(cal_.monthcalendar(y, m)):
        for c, n in enumerate(wk):
            if not n: continue
            X, Y = x0 + a * c, y0 + b_ * r_; d.rectangle((X, Y, X + a, Y + b_), outline=(150, 138, 116), width=2)
            if n == gap: d.rectangle((X + 2, Y + 2, X + a - 2, Y + b_ - 2), fill=(250, 246, 234)); d.text((X + 8, Y + 4), str(n), font=fnt(19, 600), fill=(90, 80, 66)); continue
            d.text((X + 8, Y + 4), str(n), font=fnt(19, 600), fill=(90, 80, 66)); q = NOTES[g.integers(len(NOTES))]; k = (56, 66, 108) if g.random() < .7 else (150, 60, 44)
            if g.random() < .86: [d.text((X + 7, Y + 30 + 19 * j), s, font=hand(21), fill=k) for j, s in enumerate(q.split(' ')[:2])]
    return im
def inked(im, seed, over=1.):
    w, h = im.size; yy, xx = np.mgrid[:h, :w]; e = np.minimum(np.minimum(xx, w - xx), np.minimum(yy, h - yy)) + 26 * (noise(xx / 40., yy / 40., seed, 4) - .5); A = np.array(im, float); k = np.clip((e - 8) / 6, 0, 1)[..., None] * over; ink = np.array((20, 20, 26.)) * (.8 + .5 * noise(xx / 90., yy / 60., seed + 3, 4))[..., None]; return Image.fromarray(np.clip(A * (1 - k) + ink * k, 0, 255).astype(np.uint8))
@stage
def cals(b, K):
    """A dark hallway, its wall full of old calendar pages, year after year. The light of a phone moves over them and stops at an empty square; some pages are black with ink. Later the window at the end of the hallway is bright, and the whole wall can be read."""
    T = {'w': K.world('#2c3a68', .12)}; wm = tile(K, 'cw', 'painted_plaster_wall', 2.0, '#8c8468', .92, .6); fm = tile(K, 'cf', 'old_wooden_floor_01', 1.5, '#83644a', .34, .6); passage(K, 1.44, 3.5, 2.55, wm, fm, win=(-.40, .40, .95, 2.05)); skirting(K, 1.44, 3.5, '#cfc7b4'); fr = K.mat('cfr', '#ddd5c2', .45); [K.box('wf', q, fr, .004, loc=l) for q, l in (((.90, .14, .05), (0, 3.55, .925)), ((.90, .10, .05), (0, 3.55, 2.075)), ((.05, .10, 1.15), (-.425, 3.55, 1.5)), ((.05, .10, 1.15), (.425, 3.55, 1.5)), ((.03, .05, 1.1), (0, 3.55, 1.5)), ((.80, .05, .03), (0, 3.55, 1.62)))]
    T['sky'] = K.mat('skw', '#dfe9f6', 1, emit=0); K.box('sky', (4, .02, 3), T['sky'], 0, loc=(0, 4.6, 1.5)); g = np.random.default_rng(5); T['p'] = []; i = 0
    for r_ in range(3):
        for c in range(8):
            y, z = -.32 + .46 * c, 2.02 - .52 * r_; yr, mo = 1998 + (i * 7 + 3) % 27, 1 + (i * 5) % 12; im = month_(yr, mo, i, gap=14 if (r_, c) == (1, 5) else None)
            if (r_, c) in ((1, 2), (0, 4), (2, 6)): im = inked(im, i)
            X, Z = np.meshgrid(np.linspace(-.165, .165, 14), np.linspace(-.22, .22, 18)); o = uvgrid(K, 'pg', X, -.004 - .016 * ((.22 - Z) / .44) ** 3 * (1 + .6 * np.sin(X * 14 + i)), Z, pic(K, f'cp{i}', np.array(im), .92), loc=(-.715, y, z), rot=(0, g.normal(0, .018), math.pi / 2)); o.modifiers.new('t', 'SOLIDIFY').thickness = .0006; K.lathe('na', [(0, 0), (.006, 0), (.005, .003), (0, .004)], M_(K, 'nl', '#8a8478', .35, 1), 12, loc=(-.712, y, z + .205), rot=(0, math.pi / 2, 0)); i += 1
    T['ph'] = spot(K, (.35, .2, 1.30), (-.72, .4, 1.5), 60, '#e8f0ff', 38, .45, .015); T['cool'] = K.area((.1, -1.8, 2.3), (-.3, 1.4, 1.2), 1.0, 14, '#8fa3e0'); T['sun'] = K.area((0, 3.42, 1.55), (-.5, .8, 1.3), .75, 0, '#ffe6c0', 1.05); T['sun'].visible_glossy = False; T['fi'] = K.area((.60, .6, 2.3), (-.72, 1.4, 1.4), 1.4, 0, '#ffeed2'); return T
@moves
def mv_cals(T, K, k, u):
    m = k.get('m', 0); y = mix(.10, 1.98, ease(.04, .66, u)) if m == 0 else mix(.42, .62, u); z = 1.72 - .22 * ease(.2, .66, u) if m == 0 else 1.5; o = T['ph']; o.location = (.40, y - .45, 1.28); o.rotation_euler = (mathutils.Vector((-.72, y, z)) - o.location).to_track_quat('-Z', 'Y').to_euler(); d = ease(-.2, .8, u) if m == 2 else 0; o.data.energy = 60 if m < 2 else 0; T['sun'].data.energy = 95 * d; T['fi'].data.energy = 55 * d; T['sky'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .02 + 2.2 * d; T['w'].node_tree.nodes['Background'].inputs['Strength'].default_value = .12 + .3 * d
V(2190, 'cals', ((.42, -1.05, 1.58), (-.66, .75, 1.58)), ((.16, 1.30, 1.52), (-.71, 1.98, 1.50)), (30, 37), 4., focus=(-.7, 1.5, 1.5), step=2, m=0)                       # 2190 a dark hallway full of old calendar pages; the light of a phone moves over them and stops at an empty square
V(2191, 'cals', ((.34, -.35, 1.56), (-.71, .52, 1.52)), ((.28, -.12, 1.55), (-.71, .56, 1.51)), (38, 41), 2.8, focus=(-.7, .55, 1.5), step=6, m=1)                          # 2191 some pages are black with ink from edge to edge
V(2192, 'cals', ((.40, -1.45, 1.55), (-.40, 2.2, 1.44)), ((.36, -.85, 1.54), (-.36, 2.4, 1.46)), (27, 29), 4., focus=(-.7, 1.2, 1.5), step=6, m=2)                          # 2192 the whole wall of calendars, lit from the window at the end of the hallway
@stage
def inkpage(b, K):
    """One page of the calendar, black with ink. The ink loosens, runs together and becomes a tree with leaves."""
    T = {'w': K.world('#7f90b8', .14)}; wall(K, 'painted_plaster_wall', 1.6, '#8c8468', .30); W, H_ = 480, 640; base = np.array(month_(2009, 6, 77), float); mk = Image.new('L', (W, H_), 0); d = ImageDraw.Draw(mk); g = np.random.default_rng(12); tips = []
    def br(x, y, a, L, w, n):
        x2, y2 = x + L * math.sin(a), y - L * math.cos(a); d.line((x, y, x2, y2), fill=255, width=max(2, int(w))); d.ellipse((x2 - w / 2, y2 - w / 2, x2 + w / 2, y2 + w / 2), fill=255)
        if n == 0: tips.append((x2, y2)); return
        if n < 4: tips.append((x2, y2))
        for q in ((-.42, .42) if n % 2 else (-.55, .06, .50)): br(x2, y2, a + q + g.normal(0, .09), L * g.uniform(.70, .82), w * .66, n - 1)
    br(240, 560, .03, 118, 30, 6); d.polygon([(205, 575), (228, 520), (252, 520), (282, 575)], fill=255)
    for x, y in tips:
        if y < 470:
            for _ in range(2): a, l = g.uniform(0, 6.28), g.uniform(8, 14); px, py = x + g.normal(0, 9), y + g.normal(0, 9); c, s = math.cos(a), math.sin(a); d.polygon([(px + l * c, py + l * s), (px - .42 * l * s, py + .42 * l * c), (px - l * c, py - l * s), (px + .42 * l * s, py - .42 * l * c)], fill=255)
    from PIL import ImageFilter; yy, xx = np.mgrid[:H_, :W]; nz = noise(xx / 38., yy / 38., 5, 5) - .5; T['s'] = []; N_ = 34; ink = np.array((22, 24, 28.)) * (.85 + .4 * noise(xx / 90., yy / 60., 8, 4))[..., None]; X, Z = np.meshgrid(np.linspace(-.165, .165, 14), np.linspace(-.22, .22, 18))
    for i in range(N_): t = i / (N_ - 1); B = np.array(mk.filter(ImageFilter.GaussianBlur(1.0 + 95 * (1 - t) ** 2.2)), float); B /= B.max(); v = B + .55 * (1 - t) ** 1.3 * nz - (-.45 + .95 * t ** .75) + np.clip(.35 - t, 0, 1) * 2; k = np.clip(v / (.05 + .06 * t) + .5, 0, 1)[..., None] * .97; o = uvgrid(K, 'ik', X, -.004 - .012 * ((.22 - Z) / .44) ** 3 * (1 + .6 * np.sin(X * 14)), Z, pic(K, f'ik{i}', np.clip(base * (1 - k) + ink * k, 0, 255).astype(np.uint8), .85), loc=(0, .294, 1.5)); T['s'].append(o)
    K.lathe('na', [(0, 0), (.006, 0), (.005, .003), (0, .004)], M_(K, 'nl', '#8a8478', .35, 1), 12, loc=(0, .286, 1.705), rot=(math.pi / 2, 0, 0)); [uvgrid(K, 'pg', X, -.004 - .012 * ((.22 - Z) / .44) ** 3, Z, pic(K, f'nb{i}', np.array(month_(2009 + i, 1 + (6 + 2 * i) % 12, 60 + i)), .92), loc=(x, .294, z), rot=(0, .02 * i, 0)) for i, (x, z) in enumerate(((-.42, 1.47), (.42, 1.52), (.02, .98), (-.40, .96), (.44, 1.0), (0., 2.02)))]
    T['a'] = K.area((-.75, -.9, 1.9), (0, .3, 1.5), .6, 26, '#ffe4be'); K.area((.9, -.9, 1.2), (0, .3, 1.4), .6, 6, '#a9bcf0'); return T
@moves
def mv_inkpage(T, K, k, u): only(T['s'], int(round((len(T['s']) - 1) * ease(.08, .92, u) ** 1.)))
V(2193, 'inkpage', ((.10, -.62, 1.50), (.0, .3, 1.50)), ((.02, -.42, 1.51), (.0, .3, 1.50)), (36, 38), 4., focus=(0, .29, 1.5), step=2)                                     # 2193 the ink on one page runs together and becomes a tree with leaves
@stage
def oldchest(b, K):
    """An old wooden chest, open: everything is still there, wrapped in cloth. A broken chain, a bowl, a small shoe."""
    T = {'w': K.world('#7d8cb4', .16)}; clayroom(K); wd = tile(K, 'owd', 'weathered_brown_planks', .7, '#a87c56', .75, 1.2); ir = K.mat('oir', '#4c4742', .5, .85, bump=(90, .5, .001)); w, d_, h = .86, .50, .40; y0 = .30; [K.box('cb', q, wd, .006, loc=l) for q, l in (((w, .03, h), (0, y0 - d_ / 2, h / 2 + .03)), ((w, .03, h), (0, y0 + d_ / 2, h / 2 + .03)), ((.03, d_, h), (-w / 2, y0, h / 2 + .03)), ((.03, d_, h), (w / 2, y0, h / 2 + .03)), ((w, d_, .03), (0, y0, .045)))]; [K.box('ib', (.045, .006, h + .01), ir, .002, loc=(x, y0 - d_ / 2 - .017, h / 2 + .03)) for x in (-.28, .28)]
    e = T['lid'] = K.empty('lid', (0, y0 + d_ / 2, h + .03)); K.box('ld', (w + .03, d_ + .03, .035), wd, .008, loc=(0, -d_ / 2, .018), par=e); [K.box('ib', (.045, d_ + .04, .006), ir, .002, loc=(x, -d_ / 2, .038), par=e) for x in (-.28, .28)]
    X, Y = np.meshgrid(np.linspace(-1, 1, 150), np.linspace(-1, 1, 110)); li = tile(K, 'oli', 'rough_linen', .34, '#c9b48e', .95, 1.2); q = np.maximum(np.abs(X), np.abs(Y)); Zb = .20 + .15 * np.clip((q - .74) / .24, 0, 1) ** 1.6 + .045 * (noise(X * 2.6, Y * 2.0, 4, 5) - .5) + .012 * np.sin(X * 14 + 5 * Y) * np.clip(q - .3, 0, 1); K.grid('li', X * .405, y0 + Y * .225, Zb, li).modifiers.new('t', 'SOLIDIFY').thickness = .003
    a = np.linspace(0, 2 * math.pi, 40)
    def link(p, r, op=0): c = [(.026 * math.cos(t) * 1., .016 * math.sin(t), 0) for t in (np.linspace(.5, 2 * math.pi - .5, 30) if op else np.linspace(0, 2 * math.pi, 30, endpoint=False))]; o = tube(K, c, .0046, ir, cyc=not op, res=4); o.location = p; o.rotation_euler = r
    pts = np.stack([np.linspace(-.30, .05, 11), y0 - .02 + .05 * np.sin(np.linspace(0, 4, 11)), .235 + .008 * np.cos(np.linspace(0, 9, 11))], 1); [link(tuple(p), (0 if i % 2 else 1.45, 0, .35 * math.cos(i * .4)), i in (5,)) for i, p in enumerate(pts) if i != 6]; cf = K.lathe('cu', [(.050, -.018), (.056, -.018), (.056, .018), (.050, .018), (.050, -.018)], ir, 60, loc=(-.31, y0 + .02, .262), rot=(1.25, .2, .3))
    put(K, 'wooden_bowl_01', (.17, y0 + .07, .222), .3, w=.19); lea, so = tile(K, 'ole', 'brown_leather', .25, '#8c5c38', .7, 1.), tile(K, 'ols', 'brown_leather', .25, '#b98a5c', .8, 1.); p = K.empty('sd', (.20, y0 - .12, .222)); p.rotation_euler = (0, .06, 1.1); p.scale = (.52,) * 3; sandal(K, lea, so, p, 1); fc = tile(K, 'ofc', 'rough_linen', .3, '#9c4a34', .95, 1.2); blanket(K, (-.12, y0 + .15, .215), .12, '#a9664a', 2, .26, .16, .022); T['s'] = day(K, (-2.4, -1.6, 2.3), (0, .3, .2), 900, '#ffd29a', .9, 1.1); K.area((1.4, -1.2, 1.9), (0, .2, .3), 1.1, 60, '#c3d2f2'); return T
@moves
def mv_oldchest(T, K, k, u): T['lid'].rotation_euler = (-1.72 * ease(-.3, .45, u) if 'open' in k else -1.72, 0, 0)
V(2194, 'oldchest', ((.50, -1.25, 1.20), (.0, .3, .30)), ((.30, -.85, 1.06), (.0, .28, .26)), (32, 35), 4., focus=(0, .2, .28), step=2, open=1)                          # 2194 an old chest opens: a broken chain, a bowl, a small shoe, wrapped in cloth
V(2195, 'oldchest', ((-.10, -.12, 1.02), (-.04, .27, .22)), ((.06, -.10, .96), (.06, .26, .22)), (36, 38), 2.8, focus=(.08, .2, .24), step=6)                               # 2195 near: the chain, the small shoe
@stage
def firsts(b, K):
    """A kitchen table at first light: an old recipe card, a trowel, a child's coat with a new button, a phone number on a scrap of paper. The light moves over them and stops on one."""
    T = {'w': K.world('#7f95c8', .30)}; wl = wall(K, 'painted_plaster_wall', 2.2, '#a7ab8e', 1.5); wd = tile(K, 'qwd', 'wood_table_001', 1.1, '#b48a62', .45, .7); K.box('tt', (1.6, .9, .04), wd, .01, loc=(0, .30, .74)); ground(K, 'stone_floor', 1.0, '#a89a86', .5, .7); K.box('ap', (1.5, .02, .09), wd, .003, loc=(0, -.10, .675)); [K.box('lg', (.06, .06, .72), wd, .004, loc=(s * .73, y, .36)) for s in (-1, 1) for y in (-.09, .70)]; z = .761
    im = blank(900, 620, (240, 230, 204), 3, .06); d = ImageDraw.Draw(im); d.line((50, 130, 850, 130), fill=(178, 70, 50), width=4); d.text((60, 85), "Grandma's bread", font=hand(92), fill=(52, 58, 96), anchor='lm'); [d.text((60, 195 + 80 * i), s, font=hand(62), fill=(52, 58, 96), anchor='lm') for i, s in enumerate(('flour, 4 cups', 'warm water, salt', 'let it rise by the window', 'share it while it is hot', 'one for next door'))]; sheet(K, 'rc', np.array(im), .175, .120, (-.36, .16, z), .22, .004, 2); im = blank(560, 320, (236, 232, 222), 5, .05); d = ImageDraw.Draw(im); d.text((280, 105), 'Aunt Salma', font=hand(80), fill=(40, 44, 60), anchor='mm'); d.text((280, 215), 'call her!', font=hand(84), fill=(160, 56, 40), anchor='mm'); sheet(K, 'nm', np.array(im), .110, .063, (.34, .10, z), -.18, .006, 4)
    put(K, 'trowel_01', (-.06, .44, z), 1.2, w=.26); co = tile(K, 'qco', 'cotton_jersey', .22, '#5a7486', .95, 1.3, sat=.7); X, Y = np.meshgrid(np.linspace(-1, 1, 90), np.linspace(-1, 1, 110)); ho = lambda x, y: .012 + .016 * np.clip(1 - np.maximum(np.abs(x) ** 5, np.abs(y) ** 7), 0, 1) ** .5 + .006 * noise(x * 3, y * 3, 6, 4); K.grid('co', .40 + X * .15 * (1 - .05 * Y), .42 + Y * .19, z + ho(X, Y), co); [K.grid('sl', .40 + s * (.12 + .035 * X) + .02 * s * Y, .46 + Y * .15, z + .018 + .020 * np.sqrt(np.clip(1 - X ** 2, 0, 1)) + .002 * np.sin(Y * 12), co) for s in (-1, 1)]; K.box('pl', (.032, .36, .003), co, .001, loc=(.40, .42, z + .0335))
    bu = lambda y, c: (K.lathe('bt', [(0, .001), (.006, .001), (.0085, .0025), (.0095, .0045), (.0088, .0050), (0, .0030)], M_(K, 'bt' + c, c, .3, Coat_Weight=.6), 40, loc=(.40, y, z + .0345)), [K.lathe('bh', [(0, .0034), (.0009, .0034)], M_(K, 'bho', '#1a1512', .9), 8, loc=(.40 + .0022 * a, y + .0022 * c_, z + .0345)) for a in (-1, 1) for c_ in (-1, 1)]); [bu(.30 + .075 * i, '#d9a03a' if i == 1 else '#33434e') for i in range(4)]; put(K, 'ceramic_vase_02', (-.52, .58, z), 0, h=.20); mug(K, (.06, .12, z), '#d9d2c0', .8, '#3a1c0c')
    T['sp'] = spot(K, (-2.2, -1.2, 2.0), (-.3, .2, .76), 3600, '#ffcf96', 15, .5, .03); K.area((1.2, -1.4, 2.0), (0, .2, .7), 1.2, 60, '#c0d0f4'); return T
@moves
def mv_firsts(T, K, k, u): x = mix(-.36, .35, ease(.05, .75, u)); y = .16 + .22 * math.sin(math.pi * ease(.05, .75, u)) - .05 * ease(.6, .8, u); o = T['sp']; o.rotation_euler = (mathutils.Vector((x, y, .77)) - o.location).to_track_quat('-Z', 'Y').to_euler()
V(2196, 'firsts', ((.0, -.62, 1.62), (.0, .28, .76)), ((.10, -.50, 1.50), (.08, .27, .76)), (33, 35), 4., focus=(0, .25, .78), step=3)                                      # 2196 first light on a kitchen table: a recipe card, a trowel, a child's coat with a new button, a name on a scrap; the light stops there
