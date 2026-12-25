"""One Line, "Come one hand, I come one arm" (Sahih al-Bukhari 7405): a carpenter's folding ruler hangs closed on a nail. One piece of it, a hand long, tips over and falls. Then three. Then all the others, faster and faster, down and down. In the end we are back at the first piece: 20 centimetres. Only the ruler: nobody is at the other end."""
import os, sys, math
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'line')); from things_d import *
W = when.film(H, 'line-near', lead=.6, wait={0: .1, 3: .9}, top=[4], logo=285); DURATION = W.dur; words(H, src=(W.a(1) + .6, W.b(3) + .1))
SETTINGS = {'samples': 56, 'max_bounces': 6, 'look': 'AgX - Medium High Contrast', 'exposure': .75}
L, WD, TH, N = .2, .0205, .0036, 10; g = lambda a, b, n, p: [a + (b - a) * (1 - (1 - k) ** p) for k in np.linspace(0, 1, n)]
a1 = W.word(1, 'hand'); LAND = [a1 + .35] + [W.word(2, 'arm') - .25 + x for x in (0, .62, 1.18)] + [W.word(3, 'come') + .45 + x for x in (0, .74, 1.36, 1.86, 2.26)]; FLY = [1.05, .66, .60, .56, .72, .62, .52, .44, .40]; TIP = tip()  # when each joint has fallen open, and how long that took
def angle(m, t):
    """how far joint m (1..9) has fallen open, 0 to pi"""
    e, d = LAND[m - 1], FLY[m - 1]; k = (t - e + d) / d
    if k <= 0: return .055 * ease(e - d - .9, e - d, t) * (m == 1)
    if k < 1: return .055 * (m == 1) + (math.pi - .055 * (m == 1)) * float(np.interp(k, np.linspace(0, 1, len(TIP)), TIP))
    x = t - e; return math.pi - .10 * math.exp(-7 * x) * abs(math.sin(19 * x))
def pose(t):
    """joints (x, z) and angle of every piece; the whole chain swings a little from each blow"""
    sw = .022 * math.exp(-t / 2.5) * math.cos(6.4 * t) + .0025 * math.sin(2.1 * t); n = 1
    for m in range(1, N):
        x = t - LAND[m - 1]
        if x > 0: n = m + 1; sw += (.030 if m % 2 else -.030) * math.exp(-x / 1.5) * math.sin(x * math.sqrt(9.81 / (.14 + .13 * m))) * (.5 + .5 / m)
    P = [(0., 0.)]; A = []; tot = 0.
    for k in range(N):
        if k: tot += (1 if k % 2 else -1) * angle(k, t)
        a = k * math.pi + tot + sw * (1 - .02 * k); A.append(a); x, z = P[-1]; P.append((x + L * math.sin(a), z - L * math.cos(a)))
    return P, A
def low(t):
    P, _ = pose(t); return min(z for _, z in P)
def build(bpy, ctx):
    K = Kit(bpy); S = dict(K=K); K.world('#8fb4e6', .55); W0 = .050
    K.box('wall', (4, .04, 5), tile(K, 'wall', 'blue_painted_planks', .95, '#5fa6ff', rough=.62, bump=1., sat=1.7), 0, loc=(.1, W0 + .02, -1.2)); D = (-.62, -.60, .74); K.sun(tuple(-np.array(D)), 5.2, '#ffe9c4', .010); S['leaf'] = [shade(K, (0, W0, z), D, 1.7, (1.5, 1.), 170, 3 + i, .085, stems=9) for i, z in enumerate((0, -.85, -1.7))]; K.area((.9, -1.1, .3), (0, 0, -.2), 1.2, 9, '#ffe2bd')
    def tx(i):
        def f(n, l, p):
            u = n.new('ShaderNodeUVMap'); im = pic(n, l, K, os.path.join(H, 'ruler.png'), 'Cubic', vec=u.outputs[0]); gr = noi(n, l, 1., 6, .6, stretch=(420, 200, 9)); wear = noi(n, l, 55 + i, 7, .65); edge = n.new('ShaderNodeTexCoord'); s = n.new('ShaderNodeSeparateXYZ'); l.new(edge.outputs['Object'], s.inputs[0]); e = math_(n, l, 'DIVIDE', math_(n, l, 'ABSOLUTE', s.outputs[0]), WD / 2)
            paint = mixc(n, l, '#ffc000', '#f2a200', ramp(n, l, gr, (.35, 0.), (.7, 1.))); wood = mixc(n, l, '#d7a266', '#8d5a2c', gr); k = ramp(n, l, math_(n, l, 'ADD', math_(n, l, 'MULTIPLY', math_(n, l, 'POWER', e, 7.), .20), wear), (.66, 0.), (.70, 1.)); c = mixc(n, l, mixc(n, l, paint, math_(n, l, 'POWER', im.outputs[0], 1.8), 1., 'MULTIPLY'), wood, k); l.new(mixc(n, l, c, '#6b4c22', ramp(n, l, noi(n, l, 22, 6), (.55, 0.), (.85, .55)), 'MULTIPLY'), p.inputs['Base Color']); l.new(ramp(n, l, k, (0, .30), (1, .62)), p.inputs['Roughness']); bump(n, l, p, gr, .25, .0004)
        return f
    th = np.linspace(0, math.pi, 13); out = [(WD / 2 * math.cos(x), .006 + (WD / 2 - .0045) * math.sin(x)) for x in th] + [(-WD / 2 * math.cos(x), -L - .006 - (WD / 2 - .0045) * math.sin(x)) for x in th]; n = len(out); br = K.mat('brass', '#c9973f', .28, 1., bump=(300, .2, .0004)); S['p'] = []
    for i in range(N):
        e = K.empty('p', (0, i * (TH + .0005), 0)); V = [(x, y, z) for y in (-TH / 2, TH / 2) for x, z in out]; F = [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(j, (j + 1) % n, n + (j + 1) % n, n + j) for j in range(n)]; o = K.mesh('piece', V, F, K.mat(f'wood{i}', '#ffb80f', .35, tex=tx(i), Coat_Weight=.35, Coat_Roughness=.18), False, par=e); uv(o, lambda c, i=i: np.stack([(i + .5 + c[:, 0] / .02 * .98) / 10, 1 - (.006 - c[:, 2]) / .212], -1)); q = o.modifiers.new('b', 'BEVEL'); q.width = .0007; q.segments = 2; q.limit_method = 'ANGLE'
        for z in (0, -L): K.lathe('rivet', [(0, .0012), (.0030, .0011), (.0046, .0004), (.0050, 0), (.0050, -TH - .0010), (0, -TH - .0010)], br, 40, loc=(0, -TH / 2, z), rot=(math.pi / 2, 0, 0), par=e)
        S['p'].append(e)
    K.lathe('nail', [(0, .0016), (.0034, .0012), (.0040, .0002), (.0038, -.0002), (.0014, -.0006), (.0014, -.075), (0, -.075)], K.mat('iron', '#4d4742', .5, .9, bump=(400, .5, .0004)), 32, loc=(0, -.0065, .0002), rot=(math.pi / 2 + .05, 0, 0))
    ir = K.mat('iron2', '#3b332d', .7, .7, bump=(300, .6, .0006))  # what else is on such a wall: old nails and a loop of string
    for x, z in ((-.150, .13), (.17, -.62), (-.15, -1.05), (.12, .30), (-.13, -1.62)): K.lathe('nail2', [(0, .002), (.0032, .0016), (.0036, 0), (.0014, -.001), (.0014, -.03), (0, -.03)], ir, 24, loc=(x, W0 - .012, z), rot=(math.pi / 2, 0, 0))
    u = np.linspace(0, 2 * math.pi, 130); R = np.stack([-.150 + .026 * np.sin(u) + .0018 * np.sin(7 * u), W0 - .0055 - .004 * np.sin(u / 2) ** 2 * 0 + 0 * u, .130 - .062 * (1 - np.cos(u)) + .003 * np.sin(3 * u)], -1); tube(K, R, .0013, K.mat('string', '#d8c49c', .95), twist=1700, lobes=3)
    zs = np.linspace(-.5, DURATION + .5, 700); from_ = np.array([low(t) for t in zs]); lo = np.minimum.accumulate(from_); w = np.exp(-np.linspace(-2.2, 2.2, 61) ** 2); S['low'] = (zs, np.convolve(np.pad(lo, 30, 'edge'), w / w.sum(), 'valid')); S['cam'] = K.cam(60, 4.); return S
BACK = W.a(4) - 1.55
def frame(bpy, ctx, S, i, t):
    K = S['K']; P, A = pose(t)
    for e, (x, z), a in zip(S['p'], P, A): e.location[0], e.location[2] = x, z; e.rotation_euler = (0, -a, 0)
    for f in S['leaf']: f(t)
    z = float(np.interp(t, *S['low'])); d = keys(t, (-.6, .27), (2.4, .40), (LAND[0] - .9, .40), (LAND[0] + .5, .54), (LAND[1] - .5, .54), (LAND[3] + .3, .78)); b = ease(BACK, BACK + 1.7, t); v = z + .064 * d; k0 = 1 - ease(.8, LAND[0] - .7, t)  # the lower end stands a little above the middle of the picture
    to = np.array([.0, 0, v - .012 * k0]); p = np.array([.31 * d, -d, v + .08 * d]); to2, p2 = np.array([.004, 0, -.098]), np.array([-.085, -.385, -.045]); dr = ease(W.a(4), DURATION, t); q = mix(p, p2 + np.array([.05, .02, .0]) * dr, b); T_ = mix(to, to2, b)
    K.look(S['cam'], tuple(q + np.array([.0025 * nz(t * .05, 1), 0, .0018 * nz(t * .06, 4)])), tuple(T_), lens=52); c = S['cam'].data; c.shift_y = mix(-.27, .10, b); c.dof.use_dof = True; c.dof.aperture_fstop = 4.; c.dof.focus_distance = float(np.linalg.norm(q - np.array([0, 0, mix(z, -.1, b)])))
