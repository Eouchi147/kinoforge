"""One Line, "He kept telling me about the neighbour" (Sahih al-Bukhari 6014): in a kitchen a family's blue mugs hang on their hooks, a name over each. A yellow one that is not theirs stands at the far edge of the table. Days go by in the light of the window: every time the light comes back it stands nearer. In the end it hangs on the fifth hook, with the family. Over it is a label with no name."""
import os, sys, math
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'line')); from things_d import *
W = when.film(H, 'line-neighbour', lead=.7, wait={0: .5, 1: .2, 3: .5}, logo=1300, src=1); DURATION = W.dur
SETTINGS = {'samples': 56, 'max_bounces': 6, 'look': 'AgX - Medium High Contrast', 'exposure': .55}
NIGHT = [W.a(0) + 2.7, W.a(1) + 2.0, W.a(2) - .15]; HZ, SP, X0 = .465, .112, -.232; HX = [X0 + SP * i for i in range(5)]  # the hooks
SIZE = [(.044, .084), (.041, .078), (.036, .066), (.031, .056), (.042, .076)]
def hang(e, i, sw=0., side=1):
    """the mug hangs with its handle over hook i, its mouth to the side; sw: swing"""
    r, h = SIZE[i]; reach = r + .0265 * 1.; a = sw; c = np.array([HX[i], .0, HZ - .0135]); mid = h * .55  # the handle is up: mug's x is the world's z
    M = mathutils.Matrix.Rotation(a, 4, 'Y') @ mathutils.Matrix.Translation((-side * mid, 0, -reach)) @ mathutils.Matrix.Rotation(-math.pi / 2 if side > 0 else math.pi / 2, 4, 'Y') @ (mathutils.Matrix.Rotation(math.pi, 4, 'Z') if side < 0 else mathutils.Matrix.Identity(4))
    M = mathutils.Matrix.Translation(tuple(c + (0, -.036, 0))) @ M; e.matrix_world = M
def stand(e, x, y, turn): e.matrix_world = mathutils.Matrix.Translation((x, y, 0)) @ mathutils.Matrix.Rotation(turn, 4, 'Z')
def build(bpy, ctx):
    K = Kit(bpy); S = dict(K=K); S['w'] = K.world('#ffe6d6', .5); wl = tile(K, 'wall', 'peeling_painted_wall', 1.15, '#ffb3a2', rough=.92, bump=.9, sat=1.05); K.box('wall', (5, .1, 5), wl, 0, loc=(.12, .05, .8)); K.box('table', (1.7, 1.15, .035), tile(K, 'wood', 'wood_table_worn', .8, '#efcfae', bump=1.), .005, loc=(0, -.62, -.0175))
    rail = tile(K, 'rail', 'white_planks_clean' if os.path.exists(os.path.join(H, '..', 'assets', 'white_planks_clean')) else 'white_plaster_02', .5, '#f3ead6', rough=.5, bump=.5, coat=.15); K.box('rail', (.66, .018, .105), rail, .004, loc=(-.008, -.009, HZ + .018)); br = K.mat('brass', '#b98a3c', .26, 1., bump=(260, .25, .0005))
    for x in (-.315, .299): K.lathe('screw', [(0, .0012), (.0030, .0010), (.0040, 0)], br, 24, loc=(x, -.018, HZ + .018), rot=(math.pi / 2, 0, 0))
    for i, x in enumerate(HX):
        u = np.linspace(0, 1, 30); a = np.pi * u; P = np.array([(x, -.014, HZ + .004), (x, -.022, HZ + .002)] + [(x, -.038 - .014 * math.sin(q - math.pi / 2) * 1., HZ - .0055 - .014 * math.sin(q) ** 1. * 1.) for q in np.linspace(.0, math.pi, 22)] + [(x, -.0535, HZ + .004)]); tube(K, P, .0021, br, seg=12); K.lathe('ros', [(0, .0030), (.0045, .0026), (.0062, 0)], br, 30, loc=(x, -.018, HZ + .004), rot=(math.pi / 2, 0, 0))
        o = K.box('label', (.078, .0012, .0195), K.mat(f'lb{i}', '#14264f', .22, tex=lambda n, l, p, i=i: (lambda im: (l.new(im.outputs[0], p.inputs['Base Color']), bump(n, l, p, im.outputs[0], .6, .0006)))(pic(n, l, K, os.path.join(H, 'labels.png'), 'Cubic', vec=n.new('ShaderNodeUVMap').outputs[0])), Coat_Weight=.4), .0003, loc=(x, -.0186, HZ + .046), rot=(0, [.02, -.03, .015, -.02, .03][i], 0)); uv(o, lambda c, i=i: np.stack([c[:, 0] / .078 + .5, 1 - (i + .5 - c[:, 2] / .0195 * .98) / 5], -1))
    wh = enamel(K, 'inside', '#f1ecdc', '#f1ecdc', (-.05, .13)); S['m'] = []
    for i, (r, h) in enumerate(SIZE): S['m'].append(mug(K, r, h, enamel(K, f'en{i}', '#2f6fb5' if i < 4 else '#ffb400', '#12264a' if i < 4 else '#2a2018', (0, h)), wh))
    tea = K.mat('tea', '#5a2208', .04, Coat_Weight=1.); S['tea'] = []
    for i in (4, 1): r, h = SIZE[i]; o = K.lathe('tea', [(0, h * .80), (r * .97, h * .80), (r * .978, h * .805)], tea, 90, par=S['m'][i]); S['tea'].append(o)
    S['win'] = window(K, (0, 0, .25), (-.6, -.6, .5), (.95, 1.05), (3, 3), 6., '#ffdcae', .012, 2.6, .045); S['fill'] = K.area((.9, -1.5, 1.3), (0, 0, .25), 1.2, 16., '#ffe0cc'); S['moon'] = K.area((-1.5, -1.2, 1.4), (0, 0, .25), .7, 0., '#7da2ff')
    K.lathe('plate', [(0, .003), (.05, .003), (.058, .006), (.078, .0135), (.0795, .0135), (.0795, .0120), (.060, .0030), (.052, 0), (0, 0)], enamel(K, 'pl', '#f1ecdc', '#2f6fb5', (0, .0136)), 128, loc=(-.335, -.115, 0)); sp = prop(K, 'wooden_spoon'); K.add('spoon', sp, loc=(-.345, -.150, .010), rot=(.02, 0, 1.15)); S['cam'] = K.cam(50, 4.); return S
CAM = [(0, (.215, -1.20, .235), (.075, -.62, .060), 50, 4.), (NIGHT[0], (.205, -1.22, .275), (.055, -.55, .085), 50, 4.), (NIGHT[1], (.13, -1.17, .33), (.025, -.30, .185), 47, 5.), (NIGHT[2] - .3, (.06, -1.12, .38), (.010, -.10, .275), 45, 5.6), (NIGHT[2] + 2.6, (.02, -1.06, .42), (.004, 0, .335), 44, 5.6), (W.a(4) - .9, (.05, -.98, .43), (.030, 0, .345), 45, 5.6), (W.a(4) + 1.3, (.150, -.60, .470), (.170, 0, .400), 50, 5.), (DURATION, (.165, -.545, .475), (.180, 0, .403), 50, 5.)]
DAY = [(-1.2, NIGHT[0]), (NIGHT[0], NIGHT[1]), (NIGHT[1], NIGHT[2]), (NIGHT[2], DURATION + 9)]
def frame(bpy, ctx, S, i, t):
    K = S['K']; d = sum(t >= n for n in NIGHT); a, b = DAY[d]; dark = max(math.exp(-((t - n) / .30) ** 4) for n in NIGHT); M = S['m']; k = (t - a) / (b - a); k = k if d < 3 else .30 + .22 * (1 - math.exp(-(t - a) / 5))
    az = mix(-.95, .75, k); el = .62 + .50 * math.sin(math.pi * min(1, max(0, k))); D = mathutils.Vector((math.sin(az) * 1.0, -math.cos(az) * 1., el)).normalized(); to = mathutils.Vector((.10 - .10 * k, -.10, .20)); e = S['win']; e.location = to + D * 2.6; e.rotation_quaternion = D.to_track_quat('Z', 'Y'); K.day.rotation_euler = (-D).to_track_quat('-Z', 'Y').to_euler(); K.day.data.energy = 6.5 * (1 - dark) * (.55 + .45 * math.sin(math.pi * min(1, max(0, k)))); K.day.data.color = [mix(x, y, abs(2 * k - 1) ** 2) for x, y in zip(lin('#ffe9c6')[:3], lin('#ffa55c')[:3])]
    S['w'].node_tree.nodes['Background'].inputs[1].default_value = mix(.55, .035, dark); S['fill'].data.energy = mix(15, .5, dark); S['moon'].data.energy = 3.2 * dark; g = lambda j: .05 * math.sin(3.1 * j + 7 * d)
    for j in range(4): hang(M[j], j, g(j), 1)
    x = t - NIGHT[2]
    if d == 0: stand(M[4], .090, -.655, .55)
    elif d == 1: stand(M[4], .055, -.375, 2.6)
    elif d == 2: stand(M[4], .100, -.150, -.5); stand(M[1], -.035, -.170, 3.5)
    else: hang(M[4], 4, .03 + .26 * math.exp(-(x - .2) / 1.3) * math.sin(6.6 * x), 1)
    S['tea'][0].hide_render = d not in (1, 2); S['tea'][1].hide_render = d != 2
    f = np.array([(.09, -.69, .05), (.055, -.40, .06), (.06, -.17, .06), (.02, -.04, .42)][d]); shoot(S, CAM, t, -.20, 1., focus=f if t < W.a(4) - .5 else np.array([HX[4], -.05, .42]))
