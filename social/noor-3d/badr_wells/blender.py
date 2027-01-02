"""The wells of Badr (The Wells of Badr): seventy camels between the palms, small fires, saddles and bags beside them, the wide valley, the night before, the morning after.
Those who camp here are Companions: nobody is shown and nothing stands for them, only what tired travellers leave beside a camel. The far shelter of palm branches stays dark and empty."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
import numpy as np
B = stage.load('wells', 'alive_wells/blender.py'); SHOTS = stage.shots('badr', 'wells'); SETTINGS = dict(B.SETTINGS); mix, S_ = stage.mix, stage.soft; G = B.ground
LATE = dict(sun=(.62, .78), high=.26, power=8.5, warm=(1., .68, .40)); NOON = dict(sun=(-.62, -.40), high=.62, power=9., warm=(1., .82, .62), sky=(.17, .36, .70), low=(.96, .80, .60), mid=(.62, .68, .74)); EARLY = dict(sun=(.30, .95), high=.13, power=6.5, warm=(1., .56, .32), sky=(.09, .19, .42), low=(1., .60, .36), mid=(.56, .48, .52), glow=1.4)
NIGHT = dict(sun=(-.55, .80), high=.50, power=.55, warm=(.52, .68, 1.), sky=(.006, .012, .034), low=(.020, .026, .046), mid=(.012, .019, .04), gain=1., glow=0.)
AIRL = B.AIR['late']; AIRD = dict(col=(.95, .78, .58), far=620., most=.80, power=.95); AIRE = dict(col=(1., .60, .38), far=340., most=.82, power=.85); AIRN = dict(col=(.05, .07, .12), far=420., most=.62, power=.30)
LIGHT = {'tired': (LATE, AIRL, .15, 26), 'fires': (LATE, AIRL, .15, 40), 'saddles': (LATE, AIRL, .20, 26), 'wide': (NOON, AIRD, .15, 20), 'dark': (NIGHT, AIRN, 1.7, 60), 'morning': (dict(EARLY, sun=(.96, -.12)), AIRE, .85, 20), 'basin': (EARLY, AIRE, .45, 20), 'verse': (dict(EARLY, sun=(.94, -.30)), AIRE, .75, 16)}
REST = (-1.65, 8.3)
def build(bpy, ctx):
    st = B.build(bpy, ctx); st['ns'] = stage.load('nightset', 'alive_night/blender.py'); import town as T, wear, things as I; I.mats()
    for o in bpy.data.objects:  # beside this camel lies what the close picture shows
        if o.name.split('.')[0] == 'goods' and math.dist(o.location[:2], REST) < .4: o.hide_render = True
    x, y = REST; g = lambda a, b: G(x + a, y + b); P = I.folded((x + .10, y + .25, g(.10, .25)), .62, .46, 4, 'dye-madder', 14, 3, .036) + I.satchel((x + .72, y - .05, g(.72, -.05)), 25, 1., .9) + I.waterskin((x - .58, y - .10, g(-.58, -.10)), 32, 1.) + I.bowl((x + .16, y - .38, g(.16, -.38)), .105, .062, 'turned', 2) + wear.roll((x + .15, y + .72, g(.15, .72) + .13), 1.15, .125, 'rug', 'rollend', (1, .16, 0), 4); T.put(P, 'rest'); T.finish(); return st
def sky(bpy, st, n, table):
    L, A, e, p = table[n]; T = st['T']; st['sky'] = st['cv'].heaven(old=st['sky'], **L); night = L.get('glow') == 0.; night and st['ns'].night(bpy, st['sky']['w']); T.haze(**A); T.finish(); bpy.context.scene.view_settings.exposure = e; k = tuple(.55 * c for c in A['col'])
    for m in st['smoke']: [setattr(x.inputs[0], 'default_value', (*((.05, .06, .09) if night else (.92, .66, .44) if n != 'wide' else (.80, .72, .62)), 1)) for x in m.node_tree.nodes if x.type == 'EMISSION']
    for f in st['fires']: f.p = p
def alive(st, t, loc):
    st['C'].set(t + 3); [f(t + 2, loc) for f in st['S']]
    if st.get('nr') != st['now']: st['nr'] = st['now']; [setattr(z, 'show_render', math.dist(a['o'].location[:2], loc[:2]) < 6.5) for a in st['C'].actors for z in a['o'].modifiers]
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']
    if st['now'] != n: st['now'] = n; sky(bpy, st, n, LIGHT); [setattr(o, 'hide_render', True) for o in bpy.data.objects if o.name.startswith(('thatch', 'posts'))]  # the empty shelter on the hill stays out of every picture
    aim = lambda a, b, to, to2=None, k=u, **w: stage.aim(st['K'], st['cam'], k, a, b, to, to2, **w); z = G(0, 0); st['cam'].data.clip_end = 6000
    if n == 'tired': loc = aim((3.2, 5.2, z + 1.15), (2.0, 5.0, z + 1.30), (6.5, 14.5, z + .75), (3.0, 16., z + .75), lens=32, fs=4., sharp=7.)
    if n == 'fires': g = G(-1., 27.); loc = aim((3.4, 20.6, g + 1.05), (2.7, 21.2, g + 1.05), (-2.6, 25.9, g + .55), lens=36, fs=4., sharp=(-1.6, 25.8, g + .3))
    if n == 'saddles': g = G(14., 20.); loc = aim((14.6, 21.5, g + 1.55), (13.6, 22.3, g + 1.60), (3.5, 13., z + .85), (3.0, 14.5, z + .85), lens=30, fs=4., sharp=8.)  # the whole camp from its other side: no single camel and no single bundle where Saad stands up
    if n == 'wide': loc = aim((-27, -20, 15), (-22, -19, 15.8), (4, 26, 0), lens=30, fs=8., sharp=45.)
    if n == 'dark': loc = aim((-3.4, 6.0, z + 2.2), (-3.2, 6.7, z + 2.3), (4.5, 28, z + 1.9), lens=28, fs=4., sharp=16.)
    if n == 'morning': loc = aim((-8.5, -5.5, z + 1.25), (-6.8, -5.7, z + 1.35), (2.2, 8, z + 1.5), lens=30, fs=4., sharp=8.)
    if n == 'basin': loc = aim((-2.0, -1.75, z + .72), (-1.8, -1.60, z + .70), (.7, 1.2, z + .38), lens=36, fs=2.8, sharp=(.8, .8, z + .42))
    if n == 'verse': loc = aim((-.6, -3.4, z + .80), (-.5, -2.9, z + .84), (.9, 6., z + 1.5), lens=28, fs=5.6, sharp=5.)
    alive(st, t, loc)
