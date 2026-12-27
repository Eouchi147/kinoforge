"""Who stands beside you (the Eid film): the wheel of a truck last night, and a white coat with its stethoscope in the corridor of a hospital. Nobody is shown."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
import numpy as np
SHOTS = stage.shots('eid', 'work'); SETTINGS = {'samples': 44, 'look': 'AgX - Medium High Contrast', 'exposure': .7, 'max_bounces': 10, 'denoising_prefilter': 'FAST'}; AT = dict(cab=(0., 0.), ward=(60., 0.)); LOOK = dict(cab=('#2a3a62', .70, 1.95), ward=('#9aa8b4', .45, .95))
def build(bpy, ctx):
    import flat, corners; F = flat.Flat(bpy, AT, LOOK, 5); K, T, I, wear = F.K, F.T, F.I, F.wear; S = dict(F=F, K=K); T._t['steel_'] = F.steel; ru = K.mat('tube', '#7d2430', .35, Coat_Weight=.4); T._t['tubem'] = ru; T._t['coat'] = K.mat('coat', '#f2f1ec', .9, bump=(260, .4, .0008), Subsurface_Weight=.05)
    def cab(x, y):
        corners.cab(F, x, y); K.area((x + .9, y - .3, 1.38), (x - .35, y + .5, .95), .5, 11, '#ffc58a'); K.area((x - 1.2, y + .2, 1.5), (x - .3, y + .6, .95), .5, 8, '#8fb0f0')
        # what a driver has with him: a cup with a lid, a folded cloth
        K.lathe('mug', [(0, 0), (.032, 0), (.036, .004), (.041, .13), (.042, .135), (.042, .15), (.036, .158), (0, .158)], K.mat('mugm', '#3f7a6a', .35, Coat_Weight=.4), 60, loc=(x + .10, y + .80, .955)); T.put(I.folded((x + .42, y + .84, .952), .22, .16, 2, 'dye-saffron', 20, 3, .02), 'cloth2')
    def ward(x, y):
        corners.corridor(F, x, y); K.box('rail', (.03, .70, .09), F.oak, .006, loc=(x - 1.285, y - 1.2, 1.72)); T.put([wear.tube([(x - 1.28, y - 1.2, 1.72), (x - 1.21, y - 1.2, 1.70), (x - 1.19, y - 1.2, 1.74)], .008, 'steel_', 8)], 'hook')
        # the coat: shoulders on a hanger, two sleeves, a pocket with a pen; the stethoscope round its collar
        U, V = np.meshgrid(np.linspace(-1, 1, 90), np.linspace(0, 1, 70)); w = .13 + .10 * np.clip(V / .10, 0, 1) ** .6 + .03 * V; fold = .016 * np.sin(U * 13 + 1) * V + .010 * np.sin(U * 29) * V ** 2; D = .055 + .05 * V; X = x - 1.17 + .0 * V + D * np.cos(U * math.pi / 2) - .03 + fold; Y = y - 1.2 + w * np.sin(U * math.pi / 2); T.put([wear.grid(np.stack([X, Y, 1.64 - .95 * V], -1), 'coat')], 'coat')
        for sg in (-1, 1): k = np.linspace(0, 1, 24); T.put([wear.tube(np.stack([x - 1.15 + .015 * np.sin(k * 5), y - 1.2 + sg * (.185 + .07 * k + .01 * np.sin(k * 7)), 1.60 - .58 * k], -1), .052 + .010 * np.sin(k * 9 + sg) - .006 * k, 'coat', 18, squash=.7)], 'sleeve'); T.put([wear.grid(np.array([[(x - 1.092, y - 1.2 + sg * .012, 1.63), (x - 1.100, y - 1.2 + sg * .085, 1.63)], [(x - 1.070, y - 1.2 + sg * .012, 1.36), (x - 1.083, y - 1.2 + sg * .060, 1.44)]]), 'coat')], 'lapel')
        K.box('pocket', (.004, .10, .12), T._t['coat'], .001, loc=(x - 1.078, y - 1.10, 1.36), rot=(0, 0, -.30)); [T.put([wear.tube([(x - 1.072, y - 1.08 + .018 * i, 1.33), (x - 1.070, y - 1.08 + .018 * i, 1.445)], .0042, m, 8)], 'pen') for i, m in enumerate(('dye-indigo', 'dye-madder'))]
        q = np.linspace(0, 1, 40); L = np.stack([x - 1.050 - .055 * np.sin(q * math.pi), y - 1.2 + .085 * np.cos(q * math.pi), 1.42 + .24 * np.sin(q * math.pi)], -1); T.put([wear.tube(L, .0065, 'tubem', 10), wear.tube([tuple(L[0]), (x - 1.045, y - 1.13, 1.33), (x - 1.050, y - 1.17, 1.24)], .0065, 'tubem', 10), wear.tube([tuple(L[-1]), (x - 1.045, y - 1.27, 1.36)], .0065, 'tubem', 10), wear.tube([(x - 1.045, y - 1.27, 1.36), (x - 1.040, y - 1.255, 1.29)], .004, 'steel_', 8), wear.tube([(x - 1.045, y - 1.27, 1.36), (x - 1.040, y - 1.30, 1.29)], .004, 'steel_', 8)], 'steth'); K.lathe('bell', [(0, -.006), (.020, -.006), (.023, 0), (.021, .008), (.008, .014), (0, .015)], F.steel, 50, loc=(x - 1.040, y - 1.175, 1.225), rot=(0, math.pi / 2, 0))
        K.area((x + .6, y - 2.4, 2.2), (x - 1.1, y - 1.2, 1.4), .6, 22, '#fff2de')
    F.group('cab', cab); F.group('ward', ward); S['cam'] = K.cam(35, 2.8); return S
def frame(bpy, ctx, S, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u = q['name'], q['u']; F, K = S['F'], S['K']; k = dict(truck='cab', corridor='ward')[n]; F.show(k, n); x, y = AT[k]; F.W.set(t + 2)
    if n == 'truck': stage.aim(K, S['cam'], u, (x + .34, y - .44, 1.26), (x + .24, y - .30, 1.23), (x - .16, y + .95, 1.00), lens=26, fs=2.4, sharp=(x - .30, y + .52, 1.0))
    else: stage.aim(K, S['cam'], u, (x + .10, y - 2.75, 1.56), (x - .12, y - 2.45, 1.52), (x - .72, y + .3, 1.36), (x - .80, y + .1, 1.36), lens=33, fs=2.2, sharp=(x - 1.06, y - 1.2, 1.4))
