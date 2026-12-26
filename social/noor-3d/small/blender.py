"""Small World (19 films): Muslim cities as tiny models. A round board on a dark table, one lamp over it; the land, the houses and the small lights: kit.py; the things of each city: one file per film, ten numbers each.
A shot: V(number, place, (camera, looks at) at the start, the same at the end, lens, stop, focus, step, secs, up, f) as in ../made. The remark behind it begins with @line: the line of the script at which the picture starts; it stands until the next one.
STEP is written by ../ways/steps.py small from the step= of the shots."""
import importlib.util, math, os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, '..'); sys.path[:0] = [H, D]
def _load(n, p): q = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(q); q.loader.exec_module(m); return m
CU = _load('small_custom', D + '/custom/blender.py'); SK = _load('small_kit', H + '/kit.py'); globals().update({k: v for k, v in vars(SK).items() if not k.startswith('__')}); H = os.path.dirname(os.path.abspath(__file__))
SETTINGS = dict(samples=24, look='AgX - Medium High Contrast', exposure=.30, max_bounces=5, clamp_indirect=4)
LEN = 0  # seconds of the shot in the film, set by film.py; without it the shot's own secs
UP = .10
STEP = {0: 2, 1: 4, 2: 6, 3: 2, 4: 2, 5: 2, 6: 3, 7: 8, 8: 3, 9: 8, 20: 2, 21: 3, 22: 3, 23: 8, 24: 3, 25: 3, 26: 3, 27: 8, 40: 2, 41: 8, 42: 6, 43: 4, 44: 8, 45: 3, 46: 4, 47: 3, 48: 2, 60: 2, 61: 5, 62: 3, 63: 3, 64: 4, 65: 6, 66: 8, 67: 5, 68: 6, 80: 2, 81: 8, 82: 4, 83: 5, 84: 3, 85: 6, 86: 6, 87: 2, 88: 4, 100: 3, 101: 2, 102: 4, 103: 5, 104: 2, 105: 4, 106: 2, 107: 4, 108: 5, 120: 4, 121: 6, 122: 3, 123: 2, 124: 3, 125: 3, 126: 3, 127: 5, 128: 4, 140: 1, 141: 4, 142: 3, 143: 4, 144: 2, 145: 3, 146: 6, 147: 1, 148: 5, 149: 3, 150: 5, 151: 4, 152: 4, 160: 2, 161: 2, 162: 2, 163: 3, 164: 6, 165: 3, 166: 2, 167: 3, 168: 5, 169: 2, 170: 5, 171: 2, 180: 2, 181: 5, 182: 5, 183: 3, 184: 5, 185: 3, 186: 2, 187: 3, 188: 3, 189: 3, 200: 4, 201: 2, 202: 2, 203: 2, 204: 2, 205: 4, 206: 2, 207: 2, 208: 3, 209: 2, 220: 3, 221: 5, 222: 5, 223: 2, 224: 6, 225: 2, 226: 3, 227: 3, 228: 3, 240: 3, 241: 4, 242: 5, 243: 3, 244: 3, 245: 3, 246: 3, 247: 3, 248: 4, 249: 3, 260: 3, 261: 4, 262: 3, 263: 2, 264: 4, 265: 4, 266: 3, 267: 4, 268: 5, 269: 5, 280: 2, 281: 3, 282: 3, 283: 2, 284: 5, 285: 3, 286: 2, 287: 2, 288: 3, 289: 3, 290: 5, 291: 2, 300: 4, 301: 2, 302: 5, 303: 3, 304: 2, 305: 2, 306: 2, 307: 3, 308: 2, 320: 3, 321: 5, 322: 2, 323: 5, 324: 4, 325: 4, 326: 3, 327: 5, 328: 2, 329: 3, 330: 3, 331: 5, 340: 2, 341: 4, 342: 3, 343: 2, 344: 3, 345: 3, 346: 3, 347: 5, 348: 2, 349: 2, 350: 5, 351: 3, 360: 3, 361: 4, 362: 2, 363: 5, 364: 3, 365: 4, 366: 3, 367: 3, 368: 4, 369: 2, 370: 2, 371: 5, 372: 2, 373: 3}
SHOTS, STAGES, STEPS = {}, {}, {}
def stage(f): assert f.__name__ not in STAGES, f.__name__; STAGES[f.__name__] = f; return f
def V(n, stage, a, b, lens=(46, 50), stop=2., ex=0., focus=None, step=3, secs=5., up=UP, **k): assert n not in SHOTS, n; SHOTS[n] = dict(stage=stage, a=a, b=b, lens=lens, stop=stop, ex=ex, focus=focus, secs=secs, up=up, k=k); STEPS[n] = step
def at(f, t0): return lambda T, t, u, L: f(T, t + t0, u, L)  # the same movement, t0 seconds later
FILMS = ['djenne', 'makkah', 'madinah', 'aqsa', 'arafat', 'cairo', 'cordoba', 'delhi', 'fez', 'granada', 'istanbul', 'java', 'jerusalem', 'kilwa', 'samarkand', 'sarajevo', 'timbuktu', 'xian', 'zanzibar']
for _f in FILMS:
    if os.path.exists(f'{H}/{_f}.py'): exec(compile(open(f'{H}/{_f}.py').read(), f'{H}/{_f}.py', 'exec'), dict(globals()))  # each film has its own helpers
EACH, DURATION = 4., 4. * (max(SHOTS) + 1); CU.SHOTS, CU.STAGES = SHOTS, STAGES; build = CU.build
def shot(S, n, u):
    s = SHOTS[n]; T = CU.place(S, s['stage']); K = T['K']; S['b'].context.scene.view_settings.exposure = SETTINGS['exposure'] + s['ex']; L = LEN or s['secs']; t = u * L; T['base'](t); T['S'].sky(); f = s['k'].get('f'); f and f(T, t, u, L)  # f may leave T['aim'] = (looks at, camera): the camera follows a thing
    e = u * u * (3 - 2 * u) * .4 + u * .6; p, q = [np.array([mix(x, y, e) for x, y in zip(*w)], float) for w in zip(s['a'], s['b'])]; aim = T.pop('aim', None); q, p = [np.array(x, float) for x in aim] if aim else (q, p); lens = mix(*s['lens'], e); fo = np.array(s['focus'], float) if s['focus'] else q.copy(); g = (q - p) / np.linalg.norm(q - p); r = np.cross(g, (0, 0, 1.)); r /= np.linalg.norm(r); w = np.cross(r, g); d = np.linalg.norm(q - p); q = q - w * s['up'] * d * 64 / lens
    c = T['cam'].data; K.look(T['cam'], tuple(p), tuple(q), lens=lens); c.dof.use_dof = s['stop'] > 0; c.dof.aperture_fstop = s['stop'] or 8; c.dof.focus_distance = float((fo - p) @ g)
def frame(bpy, ctx, S, i, t): n = int(t / EACH); shot(S, n, (t - n * EACH) / EACH)
