"""One Line, "Like these two fingers" (Sahih al-Bukhari 5304): a wet evening, seen from a warm kitchen. The mugs of a family stand steaming on the window sill, a big one, a tall one, and the next; and in the middle of them, no further away than the others, a very small one. No shoe, no open door and no pair of things: the words are the Prophet's."""
import os, sys, math
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'line')); from things_d import *; from things_c import mask_nodes, ramp, blend
W = when.film(H, 'line-orphan', lead=.9, wait={2: .3, 3: 1.}, top=True, up=190, logo=1470, src=1); DURATION = W.dur
SETTINGS = {'samples': 60, 'max_bounces': 8, 'look': 'AgX - Medium High Contrast', 'exposure': .45}
PY = .135  # the pane of glass
#      x, how far back, radius, height, colour, inside, handle turned
MUGS = [(-.420, .015, .043, .100, '#5b6b34', '#e9dfc8', -.5), (-.312, -.010, .040, .086, '#d9c9a8', '#efe6d4', -2.5), (-.200, .012, .044, .108, '#2c5673', '#e9dfc8', -.9), (-.092, -.004, .041, .090, '#c98f2d', '#f0e6d2', -2.3), (.000, -.016, .029, .056, '#c22a1e', '#f3ead8', -.95), (.094, .002, .043, .102, '#31503a', '#e9dfc8', -.6), (.206, -.012, .040, .084, '#8d3f2c', '#efe6d4', -2.4), (.312, .010, .042, .098, '#e2d8c4', '#efe6d4', -.7), (.420, .0, .041, .090, '#44618a', '#e9dfc8', -2.2)]
G = np.random.default_rng(31); NB = 1500; BX = np.stack([G.uniform(-.80, .80, NB), G.uniform(.03, 1.25, NB)], -1); BR = G.gamma(2.2, .00085, NB) + .0008  # drops that hang on the glass
NR = 16; RP = np.stack([G.uniform(-.55, .55, NR), G.uniform(0, 1, NR), G.uniform(.045, .13, NR), G.uniform(0, 6.3, NR)], -1); RL = 1.35  # drops that run down
def run(t):
    """(x, z, size) of the running drops: each waits, slips, waits again"""
    z = 1.28 - ((RP[:, 1] * RL + RP[:, 2] * (t + .55 * np.sin(1.1 * t + RP[:, 3]))) % RL); return RP[:, 0] + .006 * np.sin(z * 23 + RP[:, 3]) + .003 * np.sin(z * 61), z, .0034 + .0012 * np.sin(RP[:, 3] * 3)
def glaze(K, name, c):
    """thick glaze on fired clay: a little darker where it ran thin, small iron specks"""
    def f(n, l, p):
        a, _ = mask_nodes(n, l, 26, 4, .6); b, _ = mask_nodes(n, l, 330, 2, .5); k = tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)); d = '#%02x%02x%02x' % tuple(int(v * .62) for v in k); q = ramp(n, l, a, [(.30, d), (.60, c)]); l.new(blend(n, l, ramp(n, l, b, [(.70, 0.), (.76, .75)]), q, '#2a1a10'), p.inputs['Base Color'])
    return K.mat(name, c, .22, tex=f, bump=(38, .22, .0010), Coat_Weight=.6)
def cup(K, r, h, m, inner):
    """a thrown mug with a round, open handle along +x"""
    e = K.empty('mug'); K.lathe('cup', [(0, .003), (r * .72, .003), (r * .76, 0), (r * .86, .001), (r * .95, .006), (r * 1.0, .018), (r * 1.01, h * .45), (r * .985, h * .8), (r * 1.0, h - .004), (r * 1.0, h - .001), (r * .975, h + .0008), (r * .945, h - .001), (r * .935, h - .006)], m, 120, par=e); K.lathe('in', [(r * .935, h - .006), (r * .93, .014), (r * .8, .007), (0, .006)], inner, 120, par=e)
    a = np.linspace(-1.35, 1.35, 40); P = np.stack([r * .80 + .72 * r * np.cos(a) ** .8 + .10 * r, 0 * a, h * .53 + h * .30 * np.sin(a) / math.sin(1.35)], -1); o = tube(K, P, .0055 * (r / .042) ** .7, m, e, 20, name='handle'); o.scale = (1, 1.4, 1); return e
def build(bpy, ctx):
    K = Kit(bpy); S = dict(K=K); K.world('#33465e', .10); wd = tile(K, 'sill', 'wood_table_worn', .8, '#dcc3a2', rough=.5, bump=1.2); K.box('sill', (2.4, .62, .04), wd, .006, loc=(0, -.17, -.02)); fr = K.mat('frame', '#d6cab2', .5, bump=(60, .25, .0008), Coat_Weight=.2); K.box('rail', (2.4, .05, .036), fr, .005, loc=(0, PY + .012, .018))
    pane = clear(K, 'pane', '#dfeaf2', 1.02, 0., .97); K.box('pane', (2.4, .004, 1.9), pane, 0, loc=(0, PY + .004, .98)); dr = clear(K, 'drop', '#ffffff', 1.33); b = K.lathe('bead', [(0, -1), (.5, -.86), (.86, -.5), (1, 0), (.86, .5), (.5, .86), (0, 1)], dr, 14); b.hide_render = True
    for (x, z), r in zip(BX, BR): o = K.add('bead', b.data, loc=(x, PY + .0065, z)); o.scale = (r, r * .55, r * G.uniform(1., 1.35))
    S['run'] = [K.add('run', b.data) for _ in range(NR)]; S['trail'] = [[K.add('trail', b.data) for _ in range(9)] for _ in range(NR)]
    # the street in the rain: dark houses and many lit windows, far out of focus
    K.box('dusk', (30, .1, 16), K.mat('dusk', '#0a1422', 1., emit=1.5), 0, loc=(0, 13., 4.)); K.box('road', (30, 12, .05), K.mat('wet', '#10161d', .22), 0, loc=(0, 7.2, -1.2)); g = np.random.default_rng(8); lit = [K.mat(f'lit{i}', c, .9, emit=e) for i, (c, e) in enumerate((('#ffa03c', 2.6), ('#ffbc66', 1.9), ('#ff8a34', 2.2)))]; x = -7.
    while x < 7.:
        w, h = g.uniform(1.3, 2.1), g.uniform(1.9, 3.05); y = g.uniform(7.6, 9.2); K.box('house', (w - .05, 1.2, h), K.mat(f'h{len(K.D.materials)}', str(g.choice(['#1d2a3a', '#26303a', '#1a2430'])), .9), .02, loc=(x + w / 2, y + .6, h / 2 - 1.2))
        for i in range(int(w / .55)):
            for j in range(int(h / .85)):
                if g.random() < .62: K.box('win', (.26, .03, .40), lit[int(g.integers(3))], .0, loc=(x + .36 + i * .56, y - .02, -.62 + j * .84))
        x += w
    dk = K.mat('cocoa', '#3a1c0d', .22, Coat_Weight=.4); S['st'] = []; rim = K.mat('rim', '#2a1c14', .4)
    for i, (x, y, r, h, c, ci, a) in enumerate(MUGS):
        m = glaze(K, f'mug{i}', c); e = cup(K, r, h, m, K.mat(f'in{i}', ci, .3, Coat_Weight=.4)); e.location = (x, y, 0); e.rotation_euler = (0, 0, a); K.lathe('cocoa', [(0, h * .84), (r * .926, h * .84), (r * .930, h * .846)], dk, 90, par=e)
        S['st'].append(steam(K, (x, y, h * .88), .035 if r > .035 else .028, seed=i * 1.7))
    K.area((-.75, -1.05, .95), (0, 0, .03), .55, 27., '#ffc48a'); K.area((.95, -.75, .60), (.1, 0, .05), .5, 11., '#ffd9ae'); sky = K.area((.2, .9, 1.1), (0, 0, .05), 1.0, 7., '#7fa4d6'); sky.visible_camera = sky.visible_transmission = sky.visible_glossy = False; S['cam'] = K.cam(50, 3.2); return S
CAM = [(0, (-.40, -.50, .205), (-.33, .0, .072), 50, 3.0), (W.a(1), (-.28, -.53, .212), (-.22, .0, .072), 50, 3.0), (W.a(2) + .3, (-.02, -.60, .240), (.0, .0, .070), 50, 3.4), (W.a(3) - .2, (.02, -.62, .246), (.004, .0, .068), 50, 3.6), (W.b(3), (.02, -.47, .206), (.003, .0, .058), 52, 3.4), (DURATION, (.018, -.455, .202), (.003, .0, .057), 52, 3.4)]
def frame(bpy, ctx, S, i, t):
    x, z, r = run(t)
    for k, o in enumerate(S['run']):
        o.location = (x[k], PY + .0068, z[k]); o.scale = (r[k], r[k] * .6, r[k] * 1.5)
        for j, q in enumerate(S['trail'][k]):  # small drops it leaves behind
            u = z[k] + .016 + .021 * j + .004 * math.sin(j * 5 + k); q.location = (RP[k, 0] + .006 * math.sin(u * 23 + RP[k, 3]) + .003 * math.sin(u * 61), PY + .0066, u); q.scale = (r[k] * (.42 - .035 * j),) * 3
    for f in S['st']: f(t)
    shoot(S, CAM, t, .20, .5)
