"""One Line, "Even what the thief takes" (Sahih Muslim 1552): a sapling by a garden wall grows through its years. A bird eats from it. At night a ladder comes up behind the wall, a branch is pulled down and springs back without its oranges. In the morning the tree stands there, and bears again."""
import os, sys, math
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'line')); from things import *
W = when.film(H, 'line-plant', lead=.4, wait={2: 1.5}, top=True, up=225, logo=270, src=3); DURATION = W.dur
SETTINGS = {'samples': 48, 'max_bounces': 5, 'look': 'AgX - Medium High Contrast', 'exposure': .55}
G = np.random.default_rng(21); BASE = np.array((-.36, -.34, 0.)); GROWN = W.a(1) + .1; BIRD = W.a(1) + .5; DUSK = W.a(2) - .5; THIEF = W.a(2) + 1.1; DAWN = W.a(4) - .5; WT = 1.52  # the top of the wall
def norm(v): return v / (np.linalg.norm(v) + 1e-9)
def tree():
    N = [dict(p=-1, d=np.zeros(3), r=.052, b=0., g=0, tip=0)]
    def run(p, d, n, L, r, b, lv, g, up=.10):
        for i in range(n):
            d = norm(d + G.normal(0, .13, 3) + np.array((0, 0, up))); rr = r * (1 - .6 * (i + 1) / n); b += .055 if lv else .05; N.append(dict(p=p, d=d * L, r=rr, b=b, g=g, tip=lv)); p = len(N) - 1
            if lv == 1 and i >= 1:
                for _ in range(2): e = norm(d * .6 + G.normal(0, .62, 3)); run(p, e, 3, .088, rr * .62, b, 2, g, .02)
            if lv == 2 and i == 1: e = norm(d * .5 + G.normal(0, .7, 3)); run(p, e, 2, .075, rr * .6, b, 3, g, 0)
        return p, d, b
    p, d, b = run(0, np.array((.04, .02, 1.)), 8, .150, .050, 0., 0, 0, .15)
    for k, a in enumerate(np.linspace(0, 2 * math.pi, 10, endpoint=False) + .35): run(p - (k % 3), norm(np.array((math.cos(a), .75 * math.sin(a), (.50, 1.0, 2.2)[k % 3]))), 5, .140, .026, b - .05 * (k % 3), 1, 0)
    run(p - 1, norm(np.array((.80, .66, .98))), 11, .155, .034, b - .05, 1, 1, -.035)  # the limb that leans over the wall
    return N
N = tree(); n_ = len(N); PA = np.array([q['p'] for q in N]); DV = np.array([q['d'] for q in N]); RR = np.array([q['r'] for q in N]); BB = np.array([q['b'] for q in N]); BB = BB / BB.max(); GR = np.array([q['g'] for q in N]); TP = np.array([q['tip'] for q in N]); LV = [i for i in range(n_) if TP[i] >= 1]
root1 = next(i for i in range(n_) if GR[i]); AX = norm(np.array((-.64, .77, 0.)))
def e5(x): x = np.clip(x, 0, 1); return x * x * x * (x * (6 * x - 15) + 10)
def posed(g, th, sway):
    """every node for growth g (0..1) and the pull th on the limb over the wall"""
    k = e5((g * 1.25 - .92 * BB) / .30) * (.45 + .55 * min(1, g * 1.1)); P = np.zeros((n_, 3)); c, s = math.cos(th), math.sin(th)
    for i in range(1, n_):
        d = DV[i] * k[i]
        if GR[i] and th: a = th * 1.55 * min(1., max(0., (BB[i] - BB[root1] - .16) / .20)); c, s = math.cos(a), math.sin(a); d = d * c + np.cross(AX, d) * s + AX * AX.dot(d) * (1 - c)
        P[i] = P[PA[i]] + d
    h = P[:, 2:3]; return P + BASE + np.hstack([sway[0] * h ** 2, sway[1] * h ** 2, 0 * h]), k
NL = 5600; LN = G.choice(LV, NL, p=np.array([1. + 1.4 * (TP[i] >= 2) for i in LV]) / sum(1. + 1.4 * (TP[i] >= 2) for i in LV)); LO = G.normal(0, .046, (NL, 3)); LB = G.uniform(0, .16, NL); LS = G.uniform(.75, 1.25, NL)
q_ = G.normal(0, 1, (NL, 3)) * (1, 1, .55) + (0, 0, -.25); q_ /= np.linalg.norm(q_, axis=1)[:, None]; w_ = np.cross(q_, G.normal(0, .45, (NL, 3)) + (0, 0, 1.)); w_ /= np.linalg.norm(w_, axis=1)[:, None]; z_ = np.cross(w_, q_); TX = np.array([(0, 0), (.30, .5), (.70, .42), (1., 0), (.70, -.42), (.30, -.5), (.5, 0)]); LT = q_[:, None] * (TX[:, :1] * .078)[None] + w_[:, None] * (TX[:, 1:] * .042)[None] + z_[:, None] * (np.array([0, .10, .10, -.10, .10, .10, 0]) * .05)[None, :, None]
SP = np.array([1, 2, 3, 3, 2, 4, 4]); JL = [(int(i), a) for i in (1, 1, 2, 2, 3, 3, 4, 4) for a in (G.uniform(0, 6.28),)]; JT = np.array([[(math.cos(a) * u * .075 - math.sin(a) * v * .036, math.sin(a) * u * .075 + math.cos(a) * v * .036, .055 * u - .03 * u * u) for u, v in TX] for _, a in JL])
TI = [i for i in range(n_) if TP[i] >= 2 and not GR[i] and i not in PA]; FR = list(G.permutation([i for i in TI if DV[i][1] < .06])[:34]); FO = list(G.permutation([i for i in range(n_) if TP[i] >= 2 and GR[i] and i not in PA])[:15]); FA = FR + FO
def bird(K):
    """a small brown garden bird: round body, short beak, a long tail; its wings open"""
    b, br, gr = K.mat('feather', '#7b5a40', .85, bump=(220, .4, .001)), K.mat('breast', '#c9a987', .9), K.mat('beak', '#2a221c', .5); e = K.empty('bird'); e.scale = (1.4,) * 3; u = np.linspace(0, 1, 22); prof = [(.0005 + .026 * math.sin(math.pi * x ** .72) ** .85, x) for x in u]; v, f = [], []
    for r, x in prof:
        for a in np.linspace(0, 6.283, 20, endpoint=False): v.append((-.045 + .085 * x, r * math.cos(a) * .92, r * math.sin(a) + .010 * x))
    f = [(i * 20 + j, i * 20 + (j + 1) % 20, i * 20 + 20 + (j + 1) % 20, i * 20 + 20 + j) for i in range(21) for j in range(20)]; K.mesh('body', v, f, b, par=e); K.lathe('breast', [(0, -.020), (.014, -.015), (.0205, 0), (.014, .016), (0, .021)], br, 24, loc=(.012, 0, -.004), par=e); h = K.empty('head', (.034, 0, .024), par=e); K.lathe('hd', [(0, -.0165), (.012, -.012), (.0165, 0), (.012, .012), (0, .0165)], b, 24, par=h); K.lathe('bk', [(.0045, 0), (.003, .007), (0, .014)], gr, 12, loc=(.014, 0, -.001), rot=(0, math.radians(97), 0), par=h)
    for s in (-1, 1): K.lathe('eye', [(0, -.002), (.002, 0), (0, .002)], K.mat('eye', '#050505', .1) if s < 0 else K.D.materials['eye'], 10, loc=(.008, s * .0128, .005), par=h)
    K.mesh('tail', [(-.030, -.008, 0), (-.030, .008, 0), (-.095, .013, .004), (-.095, -.013, .004), (-.03, 0, .006), (-.095, 0, .009)], [(0, 1, 4), (0, 4, 5, 3), (4, 1, 2, 5)], b, par=e); WN = []
    for s in (-1, 1):
        w = K.empty('wing', (.008, s * .016, .012), par=e); v = [(.022, 0, 0), (.026, s * .05, .003), (.006, s * .098, 0), (-.018, s * .080, 0), (-.030, s * .045, 0), (-.034, 0, 0), (0, s * .045, .006)]; K.mesh('wg', v, [(0, 1, 6), (1, 2, 6), (2, 3, 6), (3, 4, 6), (4, 5, 6), (5, 0, 6)], b, par=w); WN.append(w)
    return e, h, WN
def build(bpy, ctx):
    K = Kit(bpy); S = dict(K=K); w = K.world('#7fb3d9', .6); n, l = w.node_tree.nodes, w.node_tree.links; c = n.new('ShaderNodeTexCoord'); s = n.new('ShaderNodeSeparateXYZ'); r = n.new('ShaderNodeValToRGB'); l.new(c.outputs['Generated'], s.inputs[0]); l.new(s.outputs[2], r.inputs[0]); l.new(r.outputs[0], n['Background'].inputs[0]); e = r.color_ramp.elements; e[1].position = .75; S['sky'] = e; S['bg'] = n['Background']
    gx, gy = np.meshgrid(np.linspace(-4, 4, 320), np.linspace(-5, .3, 240)); rr = np.hypot(gx - BASE[0], gy - BASE[1]); K.grid('ground', gx, gy, .035 * (noise(gx * 2 + 9, gy * 2 + 9, 2, 6) - .55) - .02 * np.exp(-(rr / .16) ** 2) + .026 * np.exp(-((rr - .24) / .05) ** 2), tile(K, 'ground', 'farm_soil', 1.6, '#f0d4b4', rough=.95, bump=1.2))
    K.grid('wet', gx[140:240, 100:220] * .11, -.5 + (gy[140:240, 100:220] + 1.) * .2, gx[140:240, 100:220] * 0 - .5, K.mat('wet', '#1c120b', .4)) if False else None
    pl = tile(K, 'wall', 'clay_plaster', 1.6, '#f6dfc4', rough=.95, bump=1.0, sat=.62); K.box('wall', (9, .24, WT + .3), pl, .03, loc=(0, .24, WT / 2 - .15)); gx, gt = np.meshgrid(np.linspace(-4.5, 4.5, 400), np.linspace(0, math.pi, 16)); K.grid('cap', gx, .24 - .155 * np.cos(gt), WT - .01 + .065 * np.sin(gt) + .012 * (noise(gx * 6 + 40, gt * 2 + 5, 3, 4) - .5), pl)
    S['tw'] = K.D.meshes.new('wood'); K.add('wood', S['tw'], K.mat('bark', '#6d5643', .9, bump=(60, .8, .004))); S['lf'] = K.D.meshes.new('leaves')
    def lt(n, l, p): g = n.new('ShaderNodeNewGeometry'); r = n.new('ShaderNodeValToRGB'); l.new(g.outputs['Random Per Island'], r.inputs[0]); e = r.color_ramp.elements; e[0].color = lin('#2f5a24'); e[1].color = lin('#7f9a3a'); e.new(.6).color = lin('#456f2a'); l.new(r.outputs[0], p.inputs['Base Color'])
    K.add('leaves', S['lf'], K.mat('leaf', '#3f6a2a', .42, tex=lt, Transmission_Weight=0., Subsurface_Weight=.25, Subsurface_Radius=(.01, .02, .004), Subsurface_Scale=.4)); F = [(6, 0, 1), (6, 1, 2), (6, 2, 3), (6, 3, 4), (6, 4, 5), (6, 5, 0)]; T = NL + len(JL); S['lf'].from_pydata([(0, 0, 0)] * (T * 7), [], [tuple(i * 7 + k for k in f) for i in range(T) for f in F]); S['lf'].shade_smooth()
    S['tw'].from_pydata([(0, 0, 0)] * (n_ * 12), [], [(i * 12 + j, i * 12 + (j + 1) % 6, i * 12 + 6 + (j + 1) % 6, i * 12 + 6 + j) for i in range(1, n_) for j in range(6)]); S['tw'].shade_smooth()
    u = np.linspace(0, math.pi, 22); me = K.lathe('orange', [(.050 * math.sin(x), -.047 * math.cos(x)) for x in u], K.mat('peel', '#ee7a12', .42, bump=(420, .5, .0009), Subsurface_Weight=.2, Subsurface_Radius=(.02, .008, .002), Subsurface_Scale=.4), 36); me.hide_render = True; S['fr'] = [K.add('orange', me.data) for _ in FA]
    sp = prop(K, 'rusted_spade_01'); S['spade'] = K.add('spade', sp, loc=(BASE[0] + .22, -.27, -.19), rot=(.10, -.14, .5))
    S['bird'] = bird(K); wd = K.mat('lad', '#8d6a45', .8, bump=(40, .5, .003)); S['lad'] = K.empty('lad', (.98, .56, 0))
    for x in (-.19, .19): K.lathe('pole', [(0, 0), (.022, 0), (.019, 2.25), (0, 2.27)], wd, 16, loc=(x, 0, -.4), par=S['lad'])
    for z in np.arange(.2, 1.85, .27): K.lathe('rung', [(0, -.21), (.014, -.21), (.014, .21), (0, .21)], wd, 12, loc=(0, 0, z), rot=(0, math.pi / 2, 0), par=S['lad'])
    S['sun'] = K.sun((0, 0, -1), 4., '#fff0d6', .012); S['moon'] = K.sun((.45, .55, -.75), 0., '#8fb2ee', .02); S['cam'] = K.cam(40, 5.6); return S
CAM = [(0, (BASE[0] + .16, -1.26, .36), (BASE[0] + .07, BASE[1], .19), 40, 3.2), (.8, (BASE[0] + .16, -1.34, .40), (BASE[0] + .07, BASE[1], .21), 40, 3.2), (GROWN, (-.12, -3.35, 1.35), (.08, 0, 1.22), 40, 5.6), (DUSK + 1., (-.05, -3.25, 1.40), (.14, 0, 1.26), 40, 5.6), (THIEF + 2., (.14, -3.10, 1.45), (.20, 0, 1.28), 40, 5.6), (DURATION, (.0, -3.40, 1.38), (.10, 0, 1.24), 40, 5.6)]
def frame(bpy, ctx, S, i, t):
    K = S['K']; g = keys(t, (0, .22), (.7, .25), (GROWN, 1.)); yr = ease(.35, GROWN, t); v = t - THIEF; pull = keys(v, (.9, 0), (1.7, .62), (2.0, .50), (2.6, .95), (3.3, .95)) if v < 3.3 else 0.
    if v >= 3.3: x = v - 3.3; pull = .95 * math.exp(-x / .42) * math.cos(9.5 * x)
    pull += .035 * math.sin(15 * v) * (1.6 < v < 3.2); wind = .010 * (1 + 5 * ease(.3, 1, t) * (1 - ease(GROWN - .6, GROWN + .4, t))); P, k = posed(g, pull, (wind * nz(t * .16, 1), wind * .6 * nz(t * .14, 5))); r = RR * np.clip(g * 1.15 - .8 * BB, .02, 1) ** .9
    D = P - P[np.maximum(PA, 0)]; L = np.linalg.norm(D, axis=1)[:, None] + 1e-9; D = D / L; a = np.cross(D, (.3, .1, .02)); a /= np.linalg.norm(a, axis=1)[:, None] + 1e-9; b = np.cross(D, a); q = np.linspace(0, 6.283, 6, endpoint=False); ring = a[:, None] * np.cos(q)[None, :, None] + b[:, None] * np.sin(q)[None, :, None]; pa = np.maximum(PA, 0); setv(S['tw'], np.concatenate([P[pa][:, None] + ring * r[pa][:, None, None] * .92, P[:, None] + ring * r[:, None, None]], 1))
    s = e5((g * 1.25 - .92 * BB[LN] - .08 - LB) / .22) * LS; fl = .10 * np.sin(5 * t + LB * 90)[:, None, None] * TX[None, :, :1] * z_[:, None] * .05; V = (P[LN] + LO * s[:, None])[:, None] + (LT + fl) * s[:, None, None]; js = min(1, g / .20) * (1 - ease(.30, .5, g)); J = np.stack([P[i] for i, _ in JL])[:, None] + JT * js * 1.9; setv(S['lf'], np.concatenate([V, J]))
    for j, (o, nd) in enumerate(zip(S['fr'], FA)):
        z = ease(.80 + .005 * (j % 34), 1.0, g); up = 1.
        if j >= len(FR): m = j - len(FR); gone = THIEF + 2.1 + .07 * m; z *= (t < gone) + ease(DAWN + .3 + .06 * m, DAWN + 1.9 + .06 * m, t) * (t >= gone)
        o.scale = (max(z, .001),) * 3; o.location = P[nd] + (0, 0, -.045 * z - .008); o.hide_render = bool(z < .02)
    S['spade'].hide_render = bool(t > 1.05); day = ease(.45, GROWN - .1, t); ph = (5 * day) % 1. if day < 1 else .62; el = math.sin(math.pi * (.16 + .68 * ph)); az = -1.25 + 2.5 * ph; dip = (1 - .75 * math.exp(-(min(ph, 1 - ph) / .10) ** 2)) if .001 < day < 1 else 1.; dk = ease(DUSK, DUSK + 1.7, t) * (1 - ease(DAWN, DAWN + 1.6, t)); dw = ease(DAWN - .2, DAWN + 1.5, t)
    if t < .45 + 1e-3: ph = 0; el, az = math.sin(math.pi * .16), -1.25
    if dw > 0: el, az = mix(.18, .42, dw), -1.0
    elif t > GROWN - .1: u = ease(GROWN - .1, DUSK + 1.2, t); el, az = mix(el, .12, u), mix(az, 1.25, u)
    d = np.array((-math.sin(az), .55, -max(.12, el * 1.1))); S['sun'].rotation_euler = mathutils.Vector(d).to_track_quat('-Z', 'Y').to_euler(); warm = np.clip((el - .15) / .6, 0, 1); S['sun'].data.color = tuple(np.array(lin('#ffb066')[:3]) * (1 - warm) + np.array(lin('#fff1da')[:3]) * warm); S['sun'].data.energy = 6.5 * dip * (1 - dk); S['moon'].data.energy = 3.2 * dk
    A, B = [np.array(lin('#f3c48e')) * (1 - warm) + np.array(lin('#a4cbe4')) * warm, np.array(lin('#1c6cb4'))], [np.array(lin(c)) for c in ('#5a7fb4', '#142a5c')]; S['sky'][0].color = tuple(A[0] * (1 - dk) + B[0] * dk); S['sky'][1].color = tuple(A[1] * (1 - dk) + B[1] * dk); S['bg'].inputs[1].default_value = mix(.80, .62, dk) * (.55 + .45 * dip)
    # the bird comes from the left, sits by an orange, eats, leaves
    e, h, WN = S['bird']; nd = min((x for x in FR), key=lambda x: P[x][0] + 1.2 * abs(P[x][2] - 1.95) + .5 * P[x][1]); st = P[nd] + (-.095, -.03, -.030); x = t - BIRD; leave = DUSK + .1 - BIRD; fly = (1 - ease(0, .9, x)) if x < leave else ease(leave, leave + .9, x); sd = -1 if x < leave else 1; off = np.array((-1.9 * sd * -1 * -1, -.6, .55)) * fly if x < leave else np.array((-2.0, -.4, 1.1)) * fly; e.location = st + off; e.hide_render = False; vis = -.05 < x < leave + 1.2
    for o in (e, *e.children_recursive): o.hide_render = not vis
    fp = min(1, fly * 6); yaw = 0 if x < leave else math.pi * min(1, fly * 5); e.rotation_euler = (0, -.25 - .2 * fp, yaw); pk = sum(math.exp(-((x - q) / .10) ** 2) for q in (1.5, 1.95, 2.6, 3.0, 3.35)); h.rotation_euler = (0, .5 * pk, .35 * math.sin(2.1 * x) * (1 - min(1, pk))); h.location = (.034 + .016 * pk, 0, .024 - .004 * pk)
    for w, s_ in zip(WN, (-1, 1)): fd = 1 - fp; w.rotation_euler = (s_ * (.75 * math.sin(38 * t) * fp + .0) - s_ * 1.25 * fd, 0, s_ * -1.25 * fd)
    y = keys(v, (-.6, -2.2), (.25, 0), (4.2, 0), (5.0, -2.2)); hit = math.exp(-max(0, v - .25) / .15) * abs(math.sin(22 * (v - .25))) if v > .25 else 0; S['lad'].location = (.98 + .012 * math.sin(6 * v) * (1.2 < v < 3.4), .56, y); S['lad'].rotation_euler = (math.radians(8) - .05 * hit - .10 * (1 - ease(-.1, .25, v)), 0, .03); shoot(S, CAM, t, mix(.02, .10, ease(.6, GROWN, t)), focus=mix(np.array(BASE), np.array((0, -.3, 1.4)), ease(.6, GROWN, t)))
