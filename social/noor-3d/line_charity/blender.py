"""One Line, "No wealth was ever less" (Sahih Muslim 2588): ten beads on a bent brass wire in low sun. One slides off the end and rolls away. Nine are left; on the wall there are still ten shadows."""
import os, sys, math
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'line')); from things import *
W = when.film(H, 'line-charity', lead=.5, wait={0: .9, 4: 1.8}, logo=1310, src=2); DURATION = W.dur
SETTINGS = {'samples': 52, 'max_bounces': 6, 'look': 'AgX - Medium High Contrast', 'exposure': .35}
R = .0142; Z0 = .178; XL, XR = -.222, .232; GO = W.word(0, 'you') - .1; X0 = -.176
def wire():
    """the rod: up from its board, along, and down again to an open end"""
    a = np.linspace(0, math.pi / 2, 16); r = .034; P = [(XL, 0, z) for z in np.linspace(.012, Z0 - r, 12)] + [(XL + r - r * math.cos(q), 0, Z0 - r + r * math.sin(q)) for q in a] + [(x, 0, Z0 - .0030 * math.sin(math.pi * (x - XL) / (XR - XL)) * (1 if x < .11 else 1)) for x in np.linspace(XL + r, XR - .075, 40)] + [(XR - .075 + .075 * math.sin(q), 0, Z0 - .075 + .075 * math.cos(q)) for q in a] + [(XR, 0, z) for z in np.linspace(Z0 - .080, .058, 8)]
    P = np.array(P); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; return P, d
P, D = wire(); at = lambda s: np.array([np.interp(s, D, P[:, k]) for k in range(3)])
S0 = float(np.interp(X0, P[16 + 12 - 4:68, 0], D[16 + 12 - 4:68])); SB = [S0 + i * (2 * R + .0046) for i in range(10)]
def away(t):
    """the tenth bead: creeps, slides, drops off the end, bounces, rolls out of the picture"""
    u = t - GO; s = SB[9]
    if u <= 0: return at(s), 0.
    s = s + .012 * u + .050 * u ** 2.1; e = D[-1] - .001; ue = 1.
    for _ in range(40): ue = ue - (SB[9] + .012 * ue + .050 * ue ** 2.1 - e) / (.012 + .105 * ue ** 1.1)
    if s < e: return at(s), s / R
    v = u - ue; z = .058; zt = .018 + R; T = math.sqrt(2 * (z - zt) / 6.); x = XR
    if v < T: return np.array((x, 0, z - 3. * v * v)), 0.
    b = v - T; h = 0.
    for k, (t0, hh) in enumerate(((0, .012), (.127, .004), (.20, .0012))):
        w = 2 * math.sqrt(2 * hh / 6.); h = max(h, 4 * hh * ((b - t0) / w) * (1 - (b - t0) / w) if 0 < b - t0 < w else 0)
    d = .10 * b + .035 * b * b; edge = max(0, d - .055); return np.array((x + d * .93, -.36 * d, zt - min(.018, edge * 1.2) + h)), d / R
def build(bpy, ctx):
    K = Kit(bpy); S = dict(K=K); K.world('#93a6cc', .42); K.box('table', (2.2, 1.5, .05), tile(K, 'wood', 'wood_table_001', .8, '#c08a5e', bump=.8, coat=.1), .006, loc=(0, -.52, -.025)); K.box('wall', (5, .05, 3), tile(K, 'wall', 'white_plaster_02', 1.3, '#efd6b0', rough=.95, bump=1.2), 0, loc=(0, .205, 1.2))
    window(K, (.05, .10, .13), (-.34, -.80, .47), (.60, .60), (1, 1), 7.5, '#ffb36a', .006, 2.4, .028); br = K.mat('brass', '#c1913f', .22, 1.); wd = tile(K, 'board', 'dark_wood', .3, '#8a5a3c', rough=.5, bump=.6, coat=.2); K.box('board', (.55, .088, .018), wd, .004, loc=(.012, 0, .009))
    K.lathe('foot', [(0, 0), (.013, 0), (.013, .003), (.006, .006), (0, .006)], br, 32, loc=(XL, 0, .018)); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; an = np.linspace(0, 2 * math.pi, 13)[:-1]; N = np.cross(T, (0, 1., 0)); r = .0021; V = P[:, None] + r * (N[:, None] * np.cos(an)[None, :, None] + np.array((0, 1., 0))[None, None] * np.sin(an)[None, :, None]); K.mesh('wire', V.reshape(-1, 3), [(i * 12 + j, i * 12 + (j + 1) % 12, i * 12 + 12 + (j + 1) % 12, i * 12 + 12 + j) for i in range(len(P) - 1) for j in range(12)] + [tuple(range((len(P) - 1) * 12, len(P) * 12))], br)
    a = np.linspace(-1.36, 1.36, 26); prof = [(.0027, -R * math.sin(1.36))] + [(R * math.cos(x), R * math.sin(x)) for x in a] + [(.0027, R * math.sin(1.36))] + [(.0027, -R * math.sin(1.36))]; cols = ['#1f7f86', '#22878a', '#1b7480', '#2a8f92', '#1f7f86', '#238a88', '#1a7079', '#27898f', '#1f7f86', '#d8902a']
    S['B'] = []
    for i in range(10): m = K.mat(f'glaze{i}', cols[i], .16, bump=(60, .25, .0008), Coat_Weight=.7, Coat_Roughness=.08); e = K.empty('b'); o = K.lathe('bead', prof, m, 48, rot=(0, math.pi / 2, 0), par=e); S['B'].append(e)
    g = K.lathe('shade', prof, K.D.materials['glaze9'], 48, loc=tuple(at(SB[9])), rot=(0, math.pi / 2, 0)); S['ghost'] = g  # what was given still counts: only its shadow is there
    for q in ('visible_camera', 'visible_glossy', 'visible_diffuse', 'visible_transmission'): setattr(g, q, False)
    S['motes'] = motes(K, ((-.3, -.35, .03), (.3, .15, .5)), 60, .0004); S['cam'] = K.cam(55, 4.); return S
CAM = [(0, (.04, -.66, .205), (.012, 0, .128), 54, 3.2), (GO + 1.2, (.05, -.66, .205), (.018, 0, .126), 54, 3.2), (W.a(2), (.005, -.68, .205), (.000, 0, .120), 54, 4.), (W.a(4), (-.022, -.67, .190), (-.004, .05, .112), 54, 4.), (DURATION, (-.040, -.66, .185), (-.002, .10, .104), 54, 4.)]
def frame(bpy, ctx, S, i, t):
    K = S['K']; g = 1 if t > GO else 0
    for k, e in enumerate(S['B'][:9]): e.location = at(SB[k]); e.rotation_euler = (.7 * k, 0, 0)
    p, r = away(t); e = S['B'][9]; e.location = p; e.rotation_mode = 'XYZ'; s = SB[9] + .012 * max(0, t - GO) + .050 * max(0, t - GO) ** 2.1; j = int(np.clip(np.searchsorted(D, s), 1, len(P) - 1)); tn = P[j] - P[j - 1]; e.rotation_euler = (0, math.atan2(-tn[2], tn[0]) if s < D[-1] else math.pi / 2 + r, -.35 if s >= D[-1] else 0); S['ghost'].hide_render = t < GO - .05
    S['motes'](t); k = ease(W.a(4) - .3, W.a(4) + 1.4, t); shoot(S, CAM, t, -.15, focus=mix(np.array((.02, -.01, .17)), np.array((.06, .18, .11)), k))
