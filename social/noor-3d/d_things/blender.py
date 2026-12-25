"""The Night of Decree, the things: the first Qur'an on stone, bone and leather; a satchel, a chest, five books, a washed board, a chain in a ship, ten lamps, a clock without hands. No person, no hand, no readable verse; metres.
The ground, bowls, ropes and lights are those of The Wells of Badr (b_things): its helpers are run here as they are written there."""
import math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..'))
from kit3d import *
from heavens import *
from lands import *
from drape import drape
B = open(os.path.join(HERE, '..', 'b_things', 'blender.py')).read(); DATE = B[B.index("def date(K"):B.index("def build(bpy")]; HELP = B[B.index("    K = Kit(bpy); H = Heavens"):B.index("    # a cup turned over on a mat")]
SETTINGS = {'samples': 64, 'look': 'AgX - Medium High Contrast', 'exposure': .5, 'max_bounces': 6}; EACH = 10.
P = {k: i * 12. for i, k in enumerate(('clock', 'shoe', 'stick', 'write', 'cloth', 'satchel', 'chest', 'five', 'leaves', 'wash', 'hold', 'desk', 'ten', 'mud', 'rain', 'coin', 'mat', 'bound'))}
def V(on, sky, a, b, lens=(42, 46), lamp=0, **k): return dict(on=on, sky=sky, a=a, b=b, lens=lens, lamp=lamp, k=k)
HOT = dict(toward=(.6, -.5), sun=6.5, height=1.1, sunc='#fff0d4', soft=.01); LATE = dict(toward=(-.9, .35), sun=5.5, height=.30, sunc='#ffbe86'); WALL = dict(toward=(-.85, -.75), sun=5.5, height=.42, sunc='#ffc48e'); BACK = dict(toward=(.55, .8), sun=6, height=.36, sunc='#ffcf9c'); DWN = dict(toward=(.9, .4), sun=4.6, height=.24, sunc='#ffc79c'); NT = dict(moon=2.4, moonto=(-.5, .5, -.6)); GREY = dict(toward=(.4, .9), sun=4.0, height=.6, sunc='#cfe0f2', soft=.3)
SHOTS = [
 V('clock', 'gold', ((-.62, -1.30, .64), (0, .12, .56)), ((-.14, -1.15, .58), (0, .12, .56)), (40, 44), **WALL),            # 0 a clock face without hands
 V('shoe', 'dawn', ((-.40, -.52, .26), (0, 0, .04)), ((.16, -.52, .20), (0, 0, .04)), (46, 52), toward=(.9, -.5), sun=4.6, height=.34, sunc='#ffc79c'),                    # 1 a small pair of shoes
 V('stick', 'gold', ((-.95, -1.25, .60), (0, .15, .42)), ((-.55, -1.15, .56), (0, .15, .46)), (38, 42), **WALL),            # 2 an old stick against a wall
 V('stick', 'dusk', ((-.35, -.75, .84), (0, .15, .78)), ((-.20, -.62, .84), (0, .15, .80)), (46, 52), toward=(-.9, -.4), sun=2.2, height=.2, sunc='#ffb27a'),
 V('write', 'gold', ((-.70, -.90, .55), (0, .02, .03)), ((-.30, -.80, .42), (0, .02, .03)), (38, 42), **BACK),              # 4 bone, stone, leather, palm rib
 V('write', 'gold', ((-.42, -.40, .22), (-.20, .0, .03)), ((.18, -.42, .22), (.24, .02, .03)), (48, 50), **LATE),           # 5 along them, close
 V('write', 'night', ((.42, -.52, .28), (.10, -.10, .04)), ((.24, -.42, .20), (.06, -.10, .04)), (46, 54), 60, **NT),       # 6 the pen and the ink
 V('cloth', 'dawn', ((-.95, -1.30, 1.15), (0, .02, .0)), ((.35, -1.20, 1.20), (.06, .02, .0)), (36, 40), **DWN),            # 7 every piece on one cloth
 V('cloth gap', 'night', ((-.28, -.62, .55), (.06, -.02, .0)), ((-.05, -.46, .42), (.06, -.02, .0)), (44, 50), 70, **NT),   # 8 one empty place
 V('cloth fill', 'night', ((.34, -.52, .36), (.06, -.02, .02)), ((.16, -.44, .30), (.06, -.02, .02)), (46, 52), 70, **NT),  # 9 the piece that was missing
 V('satchel', 'gold', ((-.80, -1.05, .74), (0, .12, .60)), ((-.35, -.90, .66), (0, .12, .58)), (42, 46), **WALL),           # 10 a satchel on a peg
 V('chest', 'night', ((-.75, -.95, .62), (0, .08, .16)), ((-.28, -.78, .50), (0, .08, .17)), (40, 46), 80, **NT),           # 11 pages in a chest
 V('chest', 'dawn', ((.70, -.85, .42), (.02, .08, .16)), ((.45, -.80, .44), (.02, .08, .17)), (42, 46), toward=(.9, -.5), sun=4.6, height=.4, sunc='#ffc79c'),             # 12
 V('five', 'dawn', ((-1.10, -1.05, .60), (-.25, .02, .06)), ((.75, -1.10, .52), (.25, .02, .06)), (40, 42), **DWN),         # 13 five books
 V('leaves', 'night', ((-.52, -.80, .62), (0, .02, .02)), ((-.10, -.56, .50), (0, .02, .02)), (42, 48), 60, moon=.6, moonto=(-.5, .5, -.6)),   # 14 two old leaves under glass
 V('leaves', 'night', ((.34, -.40, .30), (-.04, .03, .01)), ((.14, -.38, .30), (-.06, .04, .01)), (48, 52), 60, moon=.6, moonto=(-.5, .5, -.6)),
 V('wash', 'day', ((-.65, -.80, .55), (0, .05, .20)), ((-.20, -.72, .48), (0, .05, .20)), (42, 48), **HOT),                 # 16 a wooden board, just washed
 V('wash more', 'gold', ((-1.0, -1.25, .55), (.2, .15, .22)), ((.4, -1.30, .50), (.35, .15, .22)), (36, 40), **WALL),        # 17 boards against a wall
 V('hold', 'day', ((-.55, -.62, .36), (-.05, .06, .02)), ((-.12, -.60, .30), (.08, .08, .02)), (40, 46), toward=(-.25, .28), sun=9, height=2.2, sunc='#fff0d8', soft=.004),    # 18 a chain on the boards of a ship
 V('hold', 'day', ((.62, -.30, .20), (.44, .06, .02)), ((.52, -.28, .17), (.42, .06, .02)), (48, 54), toward=(-.25, .28), sun=9, height=2.2, sunc='#fff0d8', soft=.004),
 V('desk', 'night', ((-.62, -.78, .52), (.02, .02, .04)), ((-.26, -.62, .42), (.02, .02, .04)), (42, 48), 60, **NT),        # 20 paper, a pen in the ink
 V('desk', 'night', ((.20, -.30, .18), (-.02, .0, .01)), ((.06, -.26, .16), (-.03, .01, .01)), (54, 60), 50, **NT),
 V('ten l1', 'night', ((-1.05, -1.25, .42), (-.35, .0, .04)), ((-.75, -1.05, .36), (-.45, .0, .04)), (38, 44), **NT),       # 22 ten lamps in a row, one of them lit
 V('ten odd', 'night', ((-.95, -1.15, .38), (-.25, .0, .04)), ((.85, -1.20, .40), (.30, .0, .04)), (38, 40), **NT),          # 23 the odd ones
 V('ten all', 'night', ((1.05, -1.35, .60), (.1, .0, .03)), ((-.30, -1.60, .75), (.0, .0, .03)), (38, 36), **NT),            # 24 all ten
 V('mud', 'cloud', ((-.62, -.95, .55), (0, .05, .0)), ((-.18, -.72, .44), (0, .05, .0)), (40, 46), **GREY),                 # 25 a wet floor of earth
 V('mud', 'night', ((.34, -.52, .26), (.0, .02, .0)), ((.12, -.46, .24), (.0, .02, .0)), (46, 52), 40, **NT),
 V('rain', 'cloud', ((-.55, -.80, .34), (0, .1, .0)), ((-.30, -.72, .30), (0, .1, .0)), (42, 46), **dict(GREY, sun=5)),      # 27 the first drops on dry ground
 V('coin', 'gold', ((-.42, -.60, .34), (0, .0, .06)), ((-.18, -.52, .28), (0, .0, .06)), (46, 52), **LATE),                  # 28 a coin beside a small wooden box
 V('mat', 'night', ((-1.05, -1.20, .80), (-.02, .08, .02)), ((-.70, -1.10, .62), (-.06, .10, .03)), (36, 42), 50, **NT),    # 29 a lamp beside an empty mat
 V('mat', 'night', ((.95, -.75, .46), (.0, .10, .02)), ((.55, -.80, .40), (-.10, .12, .03)), (38, 44), 50, **NT),            # 30 from the other side
 V('mat', 'night', ((-.62, -.36, .16), (-.44, .14, .055)), ((-.54, -.24, .12), (-.44, .14, .06)), (52, 60), 26, **NT),       # 31 the flame
 V('mat', 'night', ((-.30, -.22, .11), (-.44, .14, .06)), ((-.36, -.16, .10), (-.44, .14, .062)), (60, 66), 26, **NT),       # 32 the flame, closer
 V('stick', 'day', ((.75, -1.15, .62), (0, .15, .44)), ((.40, -1.05, .60), (0, .15, .48)), (38, 42), toward=(.7, -.8), sun=5, height=.8, sunc='#fff0d8'),    # 33 the stick of a blind man
 V('stick', 'day', ((.34, -.60, .92), (0, .15, .80)), ((.16, -.54, .88), (0, .15, .81)), (48, 54), toward=(.7, -.8), sun=5, height=.8, sunc='#fff0d8'),      # 34
 V('satchel', 'gold', ((.55, -.62, .78), (.03, .12, .62)), ((.30, -.55, .74), (.05, .12, .66)), (48, 54), **WALL),           # 35 two pens in the satchel
 V('cloth fill', 'gold', ((.85, -1.30, 1.10), (.04, .02, .0)), ((.25, -1.15, 1.18), (.04, .02, .0)), (38, 40), **BACK),       # 36 every piece, none missing
 V('five', 'gold', ((1.05, -.62, .34), (.36, .02, .05)), ((-.10, -.72, .36), (-.36, .02, .05)), (42, 44), **BACK),           # 37 along the five books
 V('wash', 'day', ((.42, -.55, .34), (.16, .0, .08)), ((.26, -.50, .32), (.12, .02, .10)), (46, 50), **HOT),                 # 38 the water that took the ink
 V('ten', 'night', ((-.98, -.62, .24), (-.40, .0, .05)), ((-.80, -.55, .20), (-.40, .0, .05)), (46, 52), **NT),              # 39 the lamp has gone out
 V('ten', 'night', ((-.10, -.52, .20), (-.34, .0, .05)), ((-.22, -.40, .16), (-.36, .0, .05)), (50, 58), **NT),              # 40
 V('ten odd', 'night', ((-.02, -.60, .20), (.26, .0, .05)), ((.14, -.44, .16), (.28, .0, .055)), (48, 56), **NT),            # 41 the seventh
 V('ten all', 'night', ((1.15, -.34, .16), (.55, .0, .05)), ((.98, -.46, .18), (.50, .0, .05)), (44, 48), **NT),             # 42 the last lamps of the row
 V('bound', 'dusk', ((-.80, -.95, .46), (.0, .02, .10)), ((-.40, -.86, .38), (.0, .02, .10)), (40, 46), **LATE),             # 43 a bundle of books in dry grass
 V('write', 'night', ((.36, -.26, .25), (.275, .085, .045)), ((.345, -.13, .18), (.292, .100, .045)), (50, 56), 60, **NT)]   # 44 the first word, on leather
DURATION = EACH * len(SHOTS)

def build(bpy, ctx):
    env = dict(globals(), bpy=bpy, ctx=ctx); exec(DATE, env); exec(compile('if True:\n' + HELP, 'b_things helpers', 'exec'), env)
    K, H, G, g, at, floor, peb, rock, bowl, tube, twist, mat_, rng, F, LP = (env[k] for k in ('K', 'H', 'G', 'g', 'at', 'floor', 'peb', 'rock', 'bowl', 'tube', 'twist', 'mat_', 'rng', 'F', 'LP')); hard, sand, clay, wood, linen, wool, lea, pot, pale, brass, steel, water, blue, JAR = (env[k] for k in ('hard', 'sand', 'clay', 'wood', 'linen', 'wool', 'lea', 'pot', 'pale', 'brass', 'steel', 'water', 'blue', 'JAR'))
    bone = K.mat('bone', '#d9cdb2', .62, bump=(60, .35, .002)); chalk = tile(K, 'chalk', 'plastered_wall_04', .35, '#b9ad97', bump=2.2); ink = K.mat('inkm', '#120d08', .25); skin = K.mat('skin', '#c9a676', .72, bump=(90, .5, .0015)); paper = K.mat('paper', '#e2d3b0', .9, bump=(140, .35, .0008)); rib = K.mat('rib', '#a98a55', .8, bump=(70, .7, .002)); gilt = K.mat('gilt', '#c79a45', .35, 1)
    wall = tile(K, 'wallm', 'plastered_wall_04', 1.6, '#cdb594', bump=1.3); boards = tile(K, 'boards', 'wood_table_worn', 1.1, '#5a4433', bump=1.6); mudm = ground(K, 'mudm', [('sandy_gravel', 1.6)], '#8a6846', wet=.75)
    def sheet(k, w, d, m, loc, rot=0., curl=.012, seed=1, thick=.0012, rough=.004, name='sheet'):  # one sheet of paper or skin, its edge not cut straight
        x, y = np.meshgrid(np.linspace(-1, 1, 130), np.linspace(-1, 1, 150)); ex = 1 + rough * 6 * (noise(y * 2.2 + seed, x * .2, seed, 5) - .5); ey = 1 + rough * 6 * (noise(x * 2.2 + seed, y * .2, seed + 1, 5) - .5); z = curl * (np.abs(x) ** 3 * .7 + np.abs(y) ** 4 * .5 + .5 * (noise(x * 1.3 + seed, y * 1.3, seed + 2, 4) - .5)); o = g(k, K.grid(name, x * w / 2 * ex, y * d / 2 * ey, z, m, loc=loc, rot=(0, 0, rot))); q = o.modifiers.new('t', 'SOLIDIFY'); q.thickness = thick; return o
    WR = {}
    def written(name, col, rough=.35, page=None, base=None):  # real words (rasm.py) as ink: alone, clear between the letters, or drawn into a page of colour base with the text (w, d) of it wide
        key = (name, col, page)
        if key in WR: return WR[key]
        def f(n, l, p):
            N = lambda ty: n.new('ShaderNode' + ty); c = N('TexCoord'); a = N('SeparateXYZ'); l.new(c.outputs['Generated'], a.inputs[0]); v = N('CombineXYZ'); im = N('TexImage'); im.extension = 'CLIP'; im.image = K.D.images.load(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets', 'rasm', name + '.png'), check_existing=True); im.image.colorspace_settings.name = 'Non-Color'
            for i, s_ in enumerate(page or (1, 1)): q = N('MapRange'); q.clamp = False; q.inputs['From Min'].default_value = .5 - s_ / 2; q.inputs['From Max'].default_value = .5 + s_ / 2; l.new(a.outputs[i], q.inputs[0]); l.new(q.outputs[0], v.inputs[i])
            l.new(v.outputs[0], im.inputs[0]); t = N('TexNoise'); t.inputs['Scale'].default_value = 90; t.inputs['Detail'].default_value = 5; l.new(c.outputs['Object'], t.inputs[0]); r = N('MapRange'); r.inputs['From Min'].default_value = .30; r.inputs['From Max'].default_value = .52; r.inputs['To Min'].default_value = .45; r.inputs['To Max'].default_value = .96; l.new(t.outputs[0], r.inputs[0]); k_ = N('Math'); k_.operation = 'MULTIPLY'; l.new(im.outputs[0], k_.inputs[0]); l.new(r.outputs[0], k_.inputs[1])
            if base: mx = N('Mix'); mx.data_type = 'RGBA'; mx.inputs[6].default_value = lin(base); mx.inputs[7].default_value = lin(col); l.new(k_.outputs[0], mx.inputs[0]); l.new(mx.outputs[2], p.inputs['Base Color'])
            else: tr = N('BsdfTransparent'); ms = N('MixShader'); l.new(k_.outputs[0], ms.inputs[0]); l.new(tr.outputs[0], ms.inputs[1]); l.new(p.outputs[0], ms.inputs[2]); l.new(ms.outputs[0], n['Material Output'].inputs['Surface'])
        WR[key] = K.mat('wr_' + name, base or col, rough, bump=(120, .5, .001) if base else None, tex=f); return WR[key]
    def lines(k, w, d, loc, rot, name, col='#1a100a'):  # a few lines of it laid on a stone, a bone, a sheet
        x, y = np.meshgrid(np.linspace(-w / 2, w / 2, 3), np.linspace(-d / 2, d / 2, 3)); o = g(k, K.grid('wr', x, y, 0 * x, written(name, col), loc=loc, rot=(0, 0, rot))); o.visible_shadow = False; return o
    def smooth(P_, n=3):  # a thrown pot has no corners: each corner of the outline cut n times
        A = np.array(P_, float)
        for _ in range(n): A = np.concatenate([A[:1], np.stack([.75 * A[:-1] + .25 * A[1:], .25 * A[:-1] + .75 * A[1:]], 1).reshape(-1, 2), A[-1:]])
        return [tuple(q) for q in A]
    def fire(k, loc, s=1., par=None): o = g(k, K.flame('fl', .040, .0066, 9, loc=loc, par=par)); o.scale = (s,) * 3; o.visible_shadow = False; return o
    BODY = smooth([(0, 0), (.026, 0), (.034, .002), (.0455, .012), (.045, .021), (.036, .029), (.024, .0325), (.016, .0325), (.0135, .030), (.012, .024), (0, .021)]); NOSE = smooth([(.0135, 0), (.0125, .014), (.0098, .030), (.0088, .038), (.0070, .040), (.0052, .0385), (.0046, .032), (0, .031)])
    def lamp(k, x, y, z=0., on=True, s=1.):  # a small clay oil lamp, thrown and pinched, and its flame when it is lit
        e = g(k, K.empty('lp', at(k, x, y, z))); e.scale = (s,) * 3; g(k, K.lathe('lb', BODY, pot, 96, par=e), K.lathe('sp', NOSE, pot, 48, loc=(.034, 0, .015), rot=(0, 1.16, 0), par=e)); q = np.linspace(0, 1, 9); wk = g(k, K.lathe('wk', [(0, 0)] + [(.0021 * (1 - .35 * t), .013 * t) for t in q] + [(0, .0135)], ink, 14, loc=(.068, 0, .0285), rot=(0, .30, 0), par=e))
        if on: P[k + '*'] = P[k]; G.setdefault(k + '*', []); fire(k + '*', (.0715, 0, .0375), 1., e); LP[k] = (x + .066 * s, y, z + .085 * s)
        return e
    def book(k, x, y, z, w, d, h, m, rot=0.):
        e = g(k, K.empty('bk', at(k, x, y, z))); e.rotation_euler = (0, 0, rot); g(k, K.box('bl', (w * .96, d * .95, h * .78), paper, .002, loc=(.004, 0, h / 2), par=e)); [g(k, K.box('cv', (w, d, h * .11), m, .004, loc=(0, 0, q), par=e)) for q in (h * .055, h * .945)]; g(k, K.box('sn', (h * .12, d, h), m, h * .055, loc=(-w / 2, 0, h / 2), par=e))
        for q in ((-1, -1), (-1, 1), (1, -1), (1, 1)): g(k, K.lathe('ns', [(0, .004), (.004, .003), (.005, 0)], gilt, 16, loc=(q[0] * w * .42, q[1] * d * .42, h), par=e))
        o = g(k, K.lathe('md', [(0, .003), (d * .11, .003), (d * .13, .001), (d * .13, 0)], m, 60, loc=(0, 0, h), par=e)); return e
    # 0 a clock whose hands were never put on
    floor('clock', hard); g('clock', K.box('w', (4, .1, 2.6), wall, .01, loc=at('clock', 0, .22, 1.2))); f = at('clock', 0, .13, .56); up = (math.pi / 2, 0, 0); g('clock', K.lathe('cs', [(0, 0), (.27, 0), (.285, .012), (.28, .04), (.255, .046), (.245, .034), (0, .034)], wood, 160, loc=f, rot=up), K.lathe('fc', [(0, .036), (.243, .036)], K.mat('face', '#e9dfc6', .55, bump=(40, .15, .001)), 120, loc=f, rot=up), K.lathe('pn', [(0, .046), (.007, .045), (.009, .036)], brass, 32, loc=f, rot=up))
    for i in range(60): a = i * math.pi / 30; r, L, w = (.205, .036, .0085) if i % 5 == 0 else (.222, .010, .0026); g('clock', K.box('tk', (w, .002, L), ink, .0004, loc=(f[0] + r * math.sin(a), f[1] - .037, f[2] + r * math.cos(a)), rot=(0, a, 0)))
    # 1 a small pair of shoes
    floor('shoe', hard); mat_('shoe', 1.5, 1.0, .1); soft = tile(K, 'softl', 'rough_linen', .10, '#b9835a', rough=.8, bump=.8)
    for s, x, a in ((-1, -.044, .10), (1, .046, -.20)):  # a pair of sandals as long as a finger: a sole, a strap over the toes, one behind the heel
        e = g('shoe', K.empty('sh', at('shoe', x, s * .010, .036))); e.rotation_euler = (0, 0, a); q = np.linspace(0, 2 * math.pi, 72, endpoint=False); y = .062 * np.sin(q); w = .0215 + .0060 * np.clip(-y / .062, -1, 1) + .0035 * np.cos(y / .062 * 5); X = np.cos(q) * np.abs(np.cos(q)) ** -.25 * w + s * .004 * np.cos(y * 40)
        g('shoe', K.flat('so', [list(zip(X, y))], .006, .0022, lea, loc=(0, 0, .005), par=e), K.flat('si', [list(zip(X * .88, y * .92))], .001, .0006, soft, loc=(0, 0, .0108), par=e))
        def strap(f, wd, c=soft): t, v = np.meshgrid(np.linspace(0, 1, 50), np.linspace(-1, 1, 8)); C = np.array([f(u) for u in t[0]]); D = np.array([wd(u) for u in t[0]]); o = g('shoe', K.grid('sp', C[:, 0] + 0 * t, C[:, 1] + D[:, 0] * v, C[:, 2] + D[:, 1] * v, c, par=e)); o.modifiers.new('t', 'SOLIDIFY').thickness = .0018
        strap(lambda u: (.0275 * math.cos(math.pi * u), -.024, .008 + .021 * math.sin(math.pi * u) ** .8), lambda u: (.0095, 0)); strap(lambda u: (.0225 * math.cos(math.pi * u), .010, .008 + .032 * math.sin(math.pi * u) ** .8), lambda u: (.0055, .001))
        strap(lambda u: (.0225 * math.cos(math.pi * u), .012 + .044 * math.sin(math.pi * u) ** .7, .020 + .010 * math.sin(math.pi * u)), lambda u: (0, .0055)); g('shoe', K.lathe('bk', [(0, .002), (.0032, .0014), (.004, 0)], brass, 20, loc=(s * .0232, .010, .018), rot=(0, s * 1.4, 0), par=e))
    # 2 an old stick against a wall
    floor('stick', hard); g('stick', K.box('w', (4, .1, 2.6), wall, .01, loc=at('stick', 0, .30, 1.2))); pts = [(-.16 + .17 * z / .84, P['stick'] - .06 + .27 * z / .84, z) for z in np.linspace(0, .84, 16)] + [(.02 + .058 * (1 - math.cos(a)), P['stick'] + .215 + .004 * a, .84 + .058 * math.sin(a)) for a in np.linspace(.2, 3.5, 14)]; tube('stick', 'cane', pts, .0125, wood, 10)
    # 4 what they wrote on
    floor('write', hard); g('write', drape(K, 'd_cl', (1.5, 1.05), at('write', 0, 0, .05), [G['write'][0]], linen, .1, 90, 30, crumple=.03, seed=4)); z0 = .034
    sheet('write', .24, .19, written('skin1', '#1a100a', .72, (.17 / .24, .12 / .19), '#c9a676'), at('write', .24, .07, z0 + .010), .25, .020, 3, .002, .010)
    def flatstone(k, x, y, a, s, seed): r = 1; u, v = np.meshgrid(np.linspace(0, 2 * math.pi, 120), np.linspace(0, 1, 40)); rr = s * (1 + .30 * (noise(np.cos(u) * .55 + seed, np.sin(u) * .55, seed, 3) - .5) * 2) * np.sin(np.clip(v, 0, 1) * math.pi / 2) ** .35; return g(k, K.grid('fs', rr * np.cos(u) * 1.25, rr * np.sin(u), .015 * np.cos(v * math.pi / 2) ** .5 + .001 * noise(u * 3, v * 5, seed, 3), chalk, loc=at(k, x, y, z0), rot=(0, 0, a)))
    flatstone('write', -.09, .12, .3, .085, 5); lines('write', .12, .07, at('write', -.09, .12, z0 + .0165), .3, 'stone1'); flatstone('write', -.34, -.10, -.4, .065, 9); lines('write', .09, .05, at('write', -.34, -.10, z0 + .0165), -.4, 'stone2')
    u, v = np.meshgrid(np.linspace(0, 1, 90), np.linspace(-1, 1, 50)); wd = .018 + .078 * u ** 1.5; sb = g('write', K.grid('sb', (u - .5) * .30, v * wd, .010 + .020 * np.exp(-((v - .15) / .10) ** 2) * u + .012 * np.exp(-(u / .10) ** 2), bone, loc=at('write', -.33, .14, z0), rot=(0, 0, .9))); sb.modifiers.new('t', 'SOLIDIFY').thickness = .007; g('write', K.lathe('kn', [(0, -.016), (.014, -.012), (.018, 0), (.013, .012), (0, .016)], bone, 40, loc=at('write', -.33 - .150 * math.cos(.9), .14 - .150 * math.sin(.9), z0 + .014)))
    for i, (x, y, a, L) in enumerate(((.05, -.17, .06, .42), (.09, -.215, -.03, .38))): q, w = np.meshgrid(np.linspace(-1, 1, 80), np.linspace(-1, 1, 30)); o = g('write', K.grid('pr', q * L / 2, w * (.017 - .004 * q), .010 * np.sqrt(np.clip(1 - w ** 2, 0, 1)) + .0008 * noise(q * 3, w * 6, 4, 4), rib, loc=at('write', x, y, z0), rot=(0, 0, a))); lines('write', L * .6, L * .6 / 14, at('write', x, y, z0 + .0112), a, ('rib1', 'rib2')[i])
    g('write', K.lathe('iw', smooth([(0, 0), (.022, 0), (.028, .003), (.0325, .016), (.028, .030), (.017, .0345), (.0165, .040), (.0185, .0425), (.0150, .0425), (.0135, .034), (.013, .029), (0, .028)]), pot, 72, loc=at('write', .16, -.10, z0)), K.lathe('ik', [(0, .031), (.013, .031)], ink, 40, loc=at('write', .16, -.10, z0))); tube('write', 'pen', [(.165, P['write'] - .10, z0 + .034), (.19, P['write'] - .085, z0 + .09), (.23, P['write'] - .06, z0 + .165)], .0038, rib, 6); lamp('write', -.55, .02, .034, s=1.2)
    # 7 every piece on one cloth, one place empty
    floor('cloth', hard); g('cloth', drape(K, 'd_c2', (1.7, 1.25), at('cloth', 0, 0, .05), [G['cloth'][0]], blue, .05, 90, 30, crumple=.03, seed=7)); r_ = np.random.default_rng(6); n = 0
    for j in range(4):
        for i in range(6):
            x, y = -.55 + i * .22 + r_.uniform(-.018, .018), .36 - j * .22 + r_.uniform(-.015, .015); a = r_.uniform(-.25, .25); n += 1; k = 'cloth'
            if (i, j) == (3, 2): x, y, a, k = .06, -.06, .1, 'fill'; P['fill'] = P['cloth']
            kind = (n * 7 + j) % 3
            if k == 'fill' or kind == 0: sheet(k, .15, .12, written('last' if k == 'fill' else f'skin{n // 3 % 3 + 1}', '#1a100a', .72, (.11 / .15, .075 / .12), '#c9a676'), at(k, x, y, z0 + .006), a, .014, n, .002, .012)
            elif kind == 1: flatstone(k, x, y, a, .058, n); lines(k, .08, .045, at(k, x, y, z0 + .0165), a, f'stone{n // 3 % 3 + 1}')
            else: q, w = np.meshgrid(np.linspace(-1, 1, 60), np.linspace(-1, 1, 24)); g(k, K.grid('pr', q * .095, w * .015, .009 * np.sqrt(np.clip(1 - w ** 2, 0, 1)), rib, loc=at(k, x, y + .02, z0), rot=(0, 0, a))); g(k, K.grid('pr', q * .090, w * .014, .009 * np.sqrt(np.clip(1 - w ** 2, 0, 1)), rib, loc=at(k, x, y - .025, z0), rot=(0, 0, a * .6))); lines(k, .15, .15 / 14, at(k, x, y + .02, z0 + .0102), a, f'rib{n // 3 % 3 + 1}')
    lamp('cloth', -.24, .42, z0, s=1.2); lamp('cloth', -.72, -.05, z0, s=1.2); LP['cloth'] = (-.16, .42, z0 + .11)
    # 10 a satchel on a peg
    floor('satchel', hard); g('satchel', K.box('w', (4, .1, 2.6), wall, .01, loc=at('satchel', 0, .26, 1.2)), K.lathe('pg', [(0, 0), (.012, 0), (.011, .09), (.016, .10), (0, .106)], wood, 24, loc=at('satchel', 0, .21, .94), rot=(math.pi / 2 + .2, 0, 0))); u, v = np.meshgrid(np.linspace(-1, 1, 100), np.linspace(-1, 1, 90)); bulge = .055 * (np.clip(1 - np.abs(u) ** 4, 0, 1) * np.clip(1 - np.abs(v) ** 5, 0, 1)) ** .5; y0 = P['satchel'] + .20
    g('satchel', K.grid('bf', u * .17 * (1 - .05 * v), -bulge * (1.1 - .25 * v) + .004 * noise(u * 3, v * 3, 4, 4), v * .125, lea, loc=(0, y0 - .012, .55)), K.grid('fl', u * .176, -bulge * .95 - .008 - .012 * (v + 1) * 0, .045 + v * .085 * (1 - .18 * u ** 2), K.mat('lea2', '#5c3720', .6, bump=(40, .5, .002)), loc=(0, y0 - .014, .56)), K.lathe('bt', [(0, .006), (.008, .005), (.011, 0)], brass, 30, loc=(0, y0 - .092, .505), rot=(math.pi / 2, 0, 0))); G['satchel'][-2].modifiers.new('t', 'SOLIDIFY').thickness = .004
    for s in (-1, 1): tube('satchel', 'str', [(s * .165, y0 - .012, .66), (s * .12, y0 - .01, .78), (s * .035, y0 - .03, .925), (0, y0 - .045, .952)], .0065, lea, 6)
    for i, x in enumerate((.075, .092)): tube('satchel', 'pen', [(x, y0 - .035, .63), (x + .006, y0 - .034, .72), (x + .010 + .006 * i, y0 - .033, .79 - .02 * i)], .0036, rib, 6)
    # 11 the pages, tied between two boards, in a chest
    floor('chest', hard); mat_('chest', 1.7, 1.2, .06); W_, D_, H_ = .52, .34, .22; [g('chest', K.box('ch', s, wood, .006, loc=at('chest', x, y + .08, z + .03))) for s, x, y, z in (((W_, D_, .018), 0, 0, .009), ((W_, .018, H_), 0, -D_ / 2, H_ / 2), ((W_, .018, H_), 0, D_ / 2, H_ / 2), ((.018, D_, H_), -W_ / 2, 0, H_ / 2), ((.018, D_, H_), W_ / 2, 0, H_ / 2))]
    e = g('chest', K.empty('ld', at('chest', 0, .08 + D_ / 2, .03 + H_))); e.rotation_euler = (-1.80, 0, 0); g('chest', K.box('lid', (W_ + .01, D_ + .01, .02), wood, .006, loc=(0, -D_ / 2, .01), par=e)); [g('chest', K.box('bd', (.026, .006, H_ + .004), brass, .002, loc=at('chest', x, .08 - D_ / 2 - .011, .03 + H_ / 2))) for x in (-.17, .17)]; g('chest', K.box('lk', (.05, .010, .06), brass, .004, loc=at('chest', 0, .08 - D_ / 2 - .012, .03 + H_ - .035)))
    e = g('chest', K.empty('pg', at('chest', 0, .08, .15))); e.rotation_euler = (.10, 0, .06); g('chest', K.box('pp', (.30, .21, .060), paper, .003, par=e), K.box('b1', (.32, .225, .010), rib, .003, loc=(0, 0, .035), par=e), K.box('b2', (.32, .225, .010), rib, .003, loc=(0, 0, -.035), par=e)); [g('chest', K.box('ti', s, lea, .001, loc=l, par=e)) for s, l in (((.012, .232, .084), (-.07, 0, 0)), ((.012, .232, .084), (.07, 0, 0)))]; lamp('chest', -.45, -.12, .034)
    # 13 five books
    floor('five', hard); g('five', drape(K, 'd_c5', (2.4, .9), at('five', 0, 0, .05), [G['five'][0]], linen, 0, 90, 30, crumple=.02, seed=9))
    for i, c in enumerate(('#5b3420', '#3f4a2a', '#6a2f22', '#2f4550', '#70502a')): book('five', -.72 + i * .36, .03 * (-1) ** i, .034, .20, .27, .062, K.mat(f'cv{i}', c, .55, bump=(50, .45, .0015)), .12 * math.sin(i * 2.1))
    # 14 two old leaves under glass
    floor('leaves', hard); g('leaves', K.box('tb', (1.4, .9, .03), K.mat('felt', '#23291c', .97, bump=(300, .5, .001)), .004, loc=at('leaves', 0, 0, .0)))
    for x, s, q in ((-.17, 2, 'leaf_l'), (.17, 5, 'leaf_r')): sheet('leaves', .27, .35, written(q, '#3a2212', .75, (.205 / .27, .277 / .35), '#c8a878'), at('leaves', x, .02, .022), .02 * (s - 3), .006, s, .001, .006)
    g('leaves', K.box('gl', (.80, .50, .006), K.mat('glass', '#ffffff', .0, Transmission_Weight=1., IOR=1.1), .002, loc=at('leaves', 0, .02, .045))); [g('leaves', K.box('fr', s, brass, .002, loc=at('leaves', x, y + .02, .035))) for s, x, y in (((.82, .012, .03), 0, -.256), ((.82, .012, .03), 0, .256), ((.012, .52, .03), -.406, 0), ((.012, .52, .03), .406, 0))]; LP['leaves'] = (-.35, .55, .60)
    # 16 boards for learning, washed clean
    floor('wash', hard); g('wash', K.box('w', (6, .1, 2.0), wall, .01, loc=at('wash', 0, .42, .9)))
    def board(k, x, s, a, seed, wetc, n):  # a flat wooden board with a handle, leaning on the wall
        e = g(k, K.empty('bo', at(k, x, .16, 0))); e.rotation_euler = (-.36, a, 0); h = [(.118, 0), (.123, .30)] + [(.028 + .095 * math.cos(q) ** .8, .30 + .085 * math.sin(q)) for q in np.linspace(.15, 1.5, 9)] + [(.026, .42)] + [(.036 * math.cos(q), .455 + .036 * math.sin(q)) for q in np.linspace(-.5, 1.57, 9)]; c = h + [(-x_, z_) for x_, z_ in h[::-1][1:]]; o = g(k, K.flat('bd', [[(q[0] * s, q[1] * s) for q in c]], .014, .004, wetc, rot=(math.pi / 2, 0, 0), par=e)); r_ = np.random.default_rng(seed)
        w_ = .185 * s; h_ = w_ / (.9, .8, .85, .75)[n - 5 if n > 4 else 0]; x_, y_ = np.meshgrid(np.linspace(-w_ / 2, w_ / 2, 3), np.linspace(-h_ / 2, h_ / 2, 3))
        if n > 4: q = g(k, K.grid('wr', x_, y_, 0 * x_, written(f'board{n - 4}', '#1a100a'), loc=(0, -.0118, s * .305 - h_ / 2), rot=(math.pi / 2, 0, 0), par=e)); q.visible_shadow = False
        return e
    wetw = tile(K, 'wetw', 'wood_table_worn', .5, '#e0b27c', rough=.35, bump=1.); dryw = tile(K, 'dryw', 'wood_table_worn', .5, '#c79a68', rough=.8, bump=1.2); board('wash', 0, 1., .03, 3, wetw, 3); bowl('wash', .30, -.06, .12, .07, pot, .0); g('wash', K.lathe('wt', [(0, .050), (.100, .050), (.06, .02), (0, .018)], K.mat('inkw', '#2a231b', .02), 80, loc=at('wash', .30, -.06, 0))); [g('wash', K.lathe('dr', [(0, .002), (.004, .0015), (.006, 0)], water, 20, loc=at('wash', float(x), float(y), .004 + F['wash'](float(x), float(y))))) for x, y in rng.uniform((-.12, .0), (.14, .12), (16, 2))]
    P['more'] = P['wash']; [board('more', x, s, a, i + 8, dryw, n) for i, (x, s, a, n) in enumerate(((.55, .82, .05, 7), (.92, 1.1, -.04, 6), (-.48, .7, -.06, 5), (1.32, .74, .06, 8)))]
    # 18 the hold of a ship
    P['hold0'] = P['hold']; [g('hold', K.box('pl', (3.4, .20, .05), boards, .008, loc=at('hold', .1 * (i % 3), -.9 + i * .208, -.02 + .002 * (i % 2)))) for i in range(12)]; [g('hold', K.box('bm', (.14, 3, .16), boards, .015, loc=at('hold', x, .4, .05))) for x in (-1.15, 1.25)]; [g('hold', K.box('rf', (4.2, .318, .05), boards, .01, loc=at('hold', 0, -1.9 + i * .36, 1.5), rot=(0, 0, .012 * (i % 3 - 1)))) for i in range(14) if i not in (6, 7)]; [g('hold', K.box('rh', (1.05 if x < 0 else 1.9, .69, .05), boards, .01, loc=at('hold', x, .44, 1.5))) for x in (-1.68, 1.25)]; [g('hold', K.box('sd', q, boards, .01, loc=at('hold', *w_))) for q, w_ in [((4.2, .06, .29), (0, 1.62, .15 + .3 * i)) for i in range(5)] + [((4.2, .06, 1.6), (0, -2.1, .75)), ((.06, 4, 1.6), (-2.05, 0, .75)), ((.06, 4, 1.6), (2.05, 0, .75))]]
    iron = K.mat('iron', '#4a3b32', .55, .85, bump=(60, .8, .002)); c = [(-.42 + .036 * i, .05 + .10 * math.sin(i * .42) + .04 * math.sin(i * .9)) for i in range(26)]
    for i, (x, y) in enumerate(c):
        x2, y2 = c[min(i + 1, 25)] if i < 25 else (x + .036, y); a = math.atan2(y2 - y, x2 - x); g('hold', K.lathe('lk', [(.0135 + .0045 * math.cos(b), .0045 * math.sin(b)) for b in np.linspace(0, 6.283, 14)], iron, 40, loc=at('hold', x, y, .014 + .004 * (i % 2)), rot=((math.pi / 2 if i % 2 else 0) + .15, 0, a))); G['hold'][-1].scale = (1.75, 1, 1)
    g('hold', K.lathe('sk', [(.052 + .009 * math.cos(b), .013 * math.sin(b)) for b in np.linspace(0, 6.283, 18)], iron, 90, loc=at('hold', c[-1][0] + .075, c[-1][1], .02), rot=(.08, .05, 0)), K.lathe('sk', [(.052 + .009 * math.cos(b), .013 * math.sin(b)) for b in np.linspace(0, 6.283, 18)], iron, 90, loc=at('hold', c[0][0] - .075, c[0][1], .02), rot=(-.06, .05, 0)))
    # 20 paper, a pen, a lamp
    floor('desk', hard); g('desk', K.box('tb', (1.5, 1.0, .04), tile(K, 'deskw', 'wood_table_worn', .9, '#6b4a30', bump=1.2), .006, loc=at('desk', 0, 0, -.004))); [sheet('desk', .21, .29, paper, at('desk', x, y, .019 + .0015 * i), a, .010, i + 2, .0008, .002) for i, (x, y, a) in enumerate(((.02, .04, .16), (-.03, .0, -.05)))]; lines('desk', .15, .094, at('desk', -.03, .085, .0226), -.05, 'pen', '#4a2a14')
    g('desk', K.lathe('iw', smooth([(0, 0), (.027, 0), (.0325, .003), (.032, .012), (.025, .038), (.014, .044), (.0135, .050), (.0165, .0545), (.0125, .0545), (.0105, .046), (.010, .041), (0, .040)]), K.mat('iglass', '#2a3a34', .08, Coat_Weight=.6), 80, loc=at('desk', .19, .10, .016))); tube('desk', 'pen', [(.19, P['desk'] + .10, .058), (.225, P['desk'] + .115, .13), (.28, P['desk'] + .135, .215)], .0032, K.mat('quill', '#d8ccb4', .6), 6); lamp('desk', -.30, .16, .016)
    # 22 ten lamps in a row
    floor('ten', hard); P.update({q: P['ten'] for q in ('l1', 'odd', 'all')})
    for i in range(10):
        x = -.72 + i * .16; e = lamp('ten', x, 0, F['ten'](x, 0), on=False, s=1.25); w = ['all'] + (['odd'] if i % 2 == 0 else []) + (['l1'] if i == 2 else [])
        for q in w: fire(q, at('ten', x + .0825, 0, F['ten'](x, 0) + .045), 1.25); L = K.point(at('ten', x + .0825, 0, F['ten'](x, 0) + .085), .55, '#ff9d45', .012); g(q, L)
    # 25 a wet floor of earth, a small mark in it, a drop falling in a puddle
    mk = lambda x, y: -.0068 * np.exp(-(((x - .01) / .045) ** 2 + ((y - .02) / .035) ** 2) ** 2) - .012 * np.clip(noise(x * 2.2 + 3, y * 2.2, 15, 3) - .52, 0, 1) * 3; floor('mud', mudm, amp=.016, dig=mk, res=900); g('mud', K.grid('pd', *(lambda a, b: (a, b, a * 0 - .0075))(*np.meshgrid(np.linspace(-3, 3, 4), np.linspace(-3, 3, 4))), water, loc=at('mud'))); peb('mud', 60, 1.6, .004, .02, .15)
    # 27 the first drops on dry ground
    dr = [(float(x), float(y), float(s)) for x, y, s in zip(rng.uniform(-.8, .8, 90), rng.uniform(-.5, 1.4, 90), rng.uniform(.006, .016, 90))]; dg = lambda x, y: sum(-.35 * s * np.exp(-(np.hypot(x - a, y - b) / s) ** 2) + .16 * s * np.exp(-((np.hypot(x - a, y - b) - 1.5 * s) / (.45 * s)) ** 2) for a, b, s in dr); floor('rain', sand, amp=.02, dig=dg, res=1100); damp = K.mat('dampm', '#2a1c10', .9, bump=(200, .6, .002)); [g('rain', K.lathe('dp', [(0, .0010), (s * 1.0, .0010), (s * 1.12, .0002)], damp, 26, loc=at('rain', a, b, F['rain'](a, b) + .0006))) for a, b, s in dr]; peb('rain', 80, 1.4, .004, .03)
    # 28 a coin beside a small box
    floor('coin', hard); mat_('coin', 1.4, 1.0, .1); g('coin', K.box('bx', (.17, .12, .10), wood, .005, loc=at('coin', .06, .06, .082), rot=(0, 0, .3)), K.box('sl', (.052, .007, .002), ink, .0005, loc=at('coin', .06, .06, .1325), rot=(0, 0, .3))); CN = [(0, -.0011), (.0125, -.0011), (.0135, 0), (.0125, .0011), (0, .0011)]; silver = K.D.materials['silver']; [g('coin', K.lathe('cn', CN, silver, 48, loc=at('coin', x, y, .0315 + .0022 * q), rot=(r, 0, 0))) for x, y, q, r in ((-.10, -.06, 0, .02), (-.095, -.055, 1.1, .05), (-.055, -.085, 0, .0))]
    lp = K.point((0, 0, 0), 0, '#ffb060', .03); lp.visible_glossy = False
    # 29 a lamp and an empty mat
    floor('mat', hard); mat_('mat', 1.0, .62, .02); lamp('mat', -.50, .14, .012, s=1.15)
    # 43 books tied in leather, left on dry ground among dry grass
    floor('bound', sand, amp=.05); peb('bound', 60, 1.5, .004, .02); o = G['bound'][-1]; z = F['bound'](0, 0) + .004; [book('bound', q[0], q[1], z + i * .055, .21, .28, .055, K.mat(f'bv{i}', c, .6, bump=(50, .5, .0015)), q[2]) for i, (c, q) in enumerate((('#5b3420', (0, 0, .15)), ('#3f4a2a', (.012, -.008, .05)), ('#70502a', (-.006, .010, .22))))]
    for a, w, d in ((.12, .236, .0), (.12 + math.pi / 2, .306, .0)): c, s_ = math.cos(a), math.sin(a); tube('bound', 'st', [(c * x, P['bound'] + s_ * x, z + h) for x, h in ((-w / 2, .0), (-w / 2, .06), (-w / 2, .16), (-w / 2 + .01, .172), (0, .174), (w / 2 - .01, .172), (w / 2, .16), (w / 2, .06), (w / 2, .0))], .0045, lea, 6)
    q = np.random.default_rng(12); gm = [K.mat(f'gr{i}', c, .9) for i, c in enumerate(('#b59a62', '#9a8450', '#c7ae78'))]
    for i in range(46):
        a, r = q.uniform(0, 6.28), q.uniform(.28, 1.5); x, y = r * math.cos(a), r * math.sin(a) + .15
        if y < -.35 and abs(x) < .5: continue
        for _ in range(9): b, L_ = q.uniform(0, 6.28), q.uniform(.08, .24); l_ = q.uniform(.2, .7) * L_; x0, y0 = x + q.normal(0, .012), y + q.normal(0, .012); tube('bound', 'gr', [(x0, P['bound'] + y0, F['bound'](x0, y0) - .004), (x0 + .3 * l_ * math.cos(b), P['bound'] + y0 + .3 * l_ * math.sin(b), F['bound'](x0, y0) + L_ * .6), (x0 + l_ * math.cos(b), P['bound'] + y0 + l_ * math.sin(b), F['bound'](x0, y0) + L_ * .9)], .0011, gm[i % 3], 1)
    return dict(K=K, H=H, G=G, cam=K.cam(45, 4.), F=F, lp=lp, LP=LP)
def shot(S, n, u):
    s = SHOTS[n]; on = s['on'].split(); K = S['K']; org = P[on[0]]; vis = set(on) | ({on[0] + '*'} if s['lamp'] else set()) | ({'ten'} if on[0] == 'ten' else set())
    if S.get('n') != n:
        S['n'] = n; [setattr(o, 'hide_render', q not in vis) for q, obs in S['G'].items() for o in obs]; S['H'].set(s['sky'], **s['k'])
        for o in S['H'].stars: o.location = (0, org, 0)
        c = S['LP'].get(on[0], (-.6, .4, .6)); S['lp'].location = (c[0], org + c[1], c[2]); K.b.context.scene.cycles.samples = SETTINGS['samples']
    t = u * 11; S['lp'].data.energy = s['lamp'] * (1 + .05 * math.sin(5.1 * t) + .04 * math.sin(8.7 * t + 1)) * .22
    e, q = camera_move(s, u); [p.__setitem__(1, p[1] + org) for p in q]; f = float(np.linalg.norm(q[1] - q[0])); c = S['cam'].data; c.dof.use_dof = True; c.dof.focus_distance = f; c.dof.aperture_fstop = 5.6 if f > .8 else 9.; K.look(S['cam'], tuple(q[0]), tuple(q[1]), lens=mix(*s['lens'], e))
def frame(bpy, ctx, S, i, t): n = min(len(SHOTS) - 1, int(t / EACH)); shot(S, n, (t - n * EACH) / EACH)
