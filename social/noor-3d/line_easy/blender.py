"""One Line, "Make it easy" (Sahih Muslim 1732): an old rope on a blue table, knitted loop through loop into a hard braid. It is pulled, and pulled, and it only gets harder. The pull lets go; a shutter opens and the sun comes in; the free end is drawn away, softly, and loop after loop falls open, till one easy line is left. (The rope is a real one: worked out in rope.py, kept in rope.npz. Whoever pulls is out of the picture.)"""
import os, sys, math
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'line')); from things_c import *
W = when.film(H, 'line-easy', lead=.7, gap=.5, wait={0: .5, 1: .2, 3: .9, 4: 1.}, logo=1310, src=1); DURATION = W.dur
SETTINGS = {'samples': 52, 'max_bounces': 5, 'look': 'AgX - Medium High Contrast', 'exposure': .55}
LET, OPEN, END, LAST = 5.2, 6.6, 15.2, 16.; SLACK, GO = W.b(0) + .35, W.word(2, 'good') + .1  # the rope's own clock, and when the film lets it run
def clock(t):
    if t < SLACK: return min(t + .05, LET)
    if t < GO: return min(LET + (t - SLACK), OPEN)
    return min(LAST - .05, OPEN + (t - GO))
RR = .0080; TURN = math.radians(27)
def build(bpy, ctx):
    K = Kit(bpy); S = dict(K=K); K.world('#9fb4d6', .32); K.box('table', (2.4, 2.4, .05), tile(K, 'wood', 'blue_painted_planks', 1.15, '#a4eef4', rough=.72, bump=1.4), .004, loc=(0, 0, -.025))
    P = S['P'] = np.load(os.path.join(H, 'rope.npz'))['p'].astype(np.float32) * 2e-5; n = S['n'] = P.shape[1]; S['m'] = (n - 1) * 3 + 1; S['tw'] = np.arange(S['m']) * .0072 / 3 / .030 * 2 * math.pi / 1.
    def hemp(nd, l, p):
        """twisted yarn: fine threads that follow the turn of the strands, darker in the grooves, grey where it is old"""
        a = nd.new('ShaderNodeAttribute'); a.attribute_name = 'pq'; x = nd.new('ShaderNodeSeparateXYZ'); l.new(a.outputs['Vector'], x.inputs[0]); c = nd.new('ShaderNodeCombineXYZ'); l.new(math_(nd, l, 'MULTIPLY', x.outputs[0], 38.), c.inputs[0]); l.new(math_(nd, l, 'MULTIPLY', x.outputs[1], 1.4), c.inputs[1]); t = nd.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = 1.; t.inputs['Detail'].default_value = 6; l.new(c.outputs[0], t.inputs['Vector']); w = nd.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value = 1.; w.inputs['Detail'].default_value = 4; q = nd.new('ShaderNodeCombineXYZ'); l.new(math_(nd, l, 'MULTIPLY', x.outputs[1], .35), q.inputs[1]); l.new(q.outputs[0], w.inputs['Vector'])
        k = ramp(nd, l, t.outputs[0], [(.30, '#8a5f2c'), (.48, '#c99d58'), (.66, '#ecd09a')]); k = blend(nd, l, ramp(nd, l, w.outputs[0], [(.45, 0.), (.72, .45)]), k, '#b9a58a'); l.new(blend(nd, l, x.outputs[2], '#5f3d1a', k), p.inputs['Base Color']); b = nd.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .9; b.inputs['Distance'].default_value = .0009; l.new(t.outputs[0], b.inputs['Height']); l.new(b.outputs[0], p.inputs['Normal'])
    sg = S['sg'] = 27; m = S['m']; e = S['e'] = K.empty('all'); e.rotation_euler = (0, 0, TURN); o = S['rope'] = K.mesh('rope', np.zeros((m * sg, 3)) + np.arange(m * sg)[:, None] * 1e-6, tube_f(m, sg), K.mat('hemp', '#c99d58', .88, tex=hemp, Sheen_Weight=.35), par=e)
    a = np.tile(np.arange(sg) / sg, m); u = np.repeat(np.arange(m) * .0024, sg); gr = np.abs(np.cos(3 * np.pi * np.arange(sg) / sg)); at = o.data.attributes.new('pq', 'FLOAT_VECTOR', 'POINT'); at.data.foreach_set('vector', np.stack([a * 3, u / .010, np.clip(np.tile(gr, m) * 1.7, 0, 1)], -1).astype(np.float32).reshape(-1))
    g = np.random.default_rng(3); N = S['N'] = 5200; S['hi'] = g.integers(6, m - 6, N); S['ha'] = g.uniform(0, 2 * math.pi, N); S['hl'] = g.uniform(.0018, .0075, N) * (1 + (g.random(N) < .08)); S['hs'] = g.normal(0, 1, (N, 2)); hc = K.D.hair_curves.new('fuzz'); hc.add_curves([4] * N); rd = hc.attributes.get('radius') or hc.attributes.new('radius', 'FLOAT', 'POINT'); rd.data.foreach_set('value', np.tile([.000075, .00007, .00005, .00002], N).astype(np.float32)); hc.materials.append(K.mat('fuzz', '#e2c794', .8)); S['fz'] = K.add('fuzz', hc, par=e)
    d = (.52, .50, .46); S['win'] = window(K, (.03, .03, 0), d, (.62, .86), (2, 1), 13., '#ffdba6', .009, 2.4, .05); L = S['slat'] = []; b = K.D.materials['gobo']
    for i in range(9):
        q = K.box('g', (.62, .104, .008), b, 0, loc=(0, -.43 + .86 * (i + .5) / 9, .02), par=S['win']); L.append(q)
        for v in ('visible_camera', 'visible_diffuse', 'visible_glossy', 'visible_transmission'): setattr(q, v, False)
    S['fill'] = K.area((-.8, -.5, 1.), (0, 0, 0), .9, 4., '#cfe0ff'); S['bounce'] = K.area((.7, .9, .6), (0, 0, 0), .7, 2.5, '#ffe6c0'); S['motes'] = motes(K, ((-.25, -.25, .01), (.25, .25, .3)), 60, .0004); S['cam'] = K.cam(55, 4.); return S
def rope(S, t):
    from scipy.interpolate import CubicSpline
    f = clock(t) * 24; P = S['P']; i = int(min(len(P) - 2, f)); p = mix(P[i], P[i + 1], min(1., f - i)).astype(float); return CubicSpline(np.arange(S['n']), p)(np.linspace(0, S['n'] - 1, S['m']))
CAM = [(0, (.07, -.36, .30), (-.010, -.005, .010), 66, 4.), (SLACK, (.03, -.40, .34), (-.005, .000, .010), 58, 4.), (GO + 1., (.0, -.42, .40), (.0, .005, .008), 52, 4.4), (GO + 6., (-.05, -.40, .50), (-.01, .010, .005), 50, 5.), (W.end, (-.05, -.38, .54), (.0, .005, .005), 50, 5.), (W.dur, (-.05, -.37, .55), (.0, .005, .005), 50, 5.)]; SHIFT = -.20
def frame(bpy, ctx, S, i, t):
    K = S['K']; P = rope(S, t); T, n, b = frames(P); r = RR * 1.04; V = tube_v(P, r, S['sg'], lobes=3, deep=.27, twist=S['tw'], N=n); setv(S['rope'].data, V)
    j, a = S['hi'], S['ha'] + S['tw'][S['hi']]; o = n[j] * np.cos(a)[:, None] + b[j] * np.sin(a)[:, None]; c = np.cross(T[j], o); d = o * .55 + T[j] * (.65 + .3 * S['hs'][:, :1]) + c * S['hs'][:, 1:] * .5; d /= np.linalg.norm(d, axis=1)[:, None]; L = S['hl'][:, None]; q = P[j] + o * RR * .82; C = np.stack([q, q + d * L * .4 + o * L * .10, q + d * L * .75 + o * L * .10 + T[j] * L * .1, q + d * L + T[j] * L * .3], 1); C[..., 2] = np.maximum(C[..., 2], .0002); S['fz'].data.attributes['position'].data.foreach_set('vector', C.astype(np.float32).reshape(-1)); S['fz'].data.update_tag()
    k = ease(W.a(1) + 1.2, GO + 1.6, t)
    for q in S['slat']: q.rotation_euler = (math.radians(mix(38, 86, k)), 0, 0)
    K.day.data.energy = mix(9., 14., k); S['bounce'].data.energy = mix(1.2, 4., k); S['motes'](t); shoot(S, CAM, t, SHIFT, focus=(0, -.01, .012))
if __name__ == '__main__': print(DURATION, 'slack', SLACK, 'go', GO, 'open till', GO + END - OPEN, [(round(x['a'], 1), x['en'][:18]) for x in W.L], W.end)
