"""Made by Muslims (22 films): one thing at a time on a plinth, in a studio of its own colour. The tools and the light: kit.py; the things of each film: one file per film, thirty numbers each. Nobody is ever drawn, nor a hand, nor a shadow of anybody.
A shot: V(number, place, (camera, looks at) at the start, the same at the end, lens, stop, focus, step, secs, up, f). A place: @stage def name(b, K) returns its things, base(t) puts them back. f(T, t, u, L) then moves what moves in this shot: t seconds, u from 0 to 1, L the length of the shot.
The thing we look at stands a little above the middle (up: by this part of the picture's height), because the words have the front of the plinth, at two thirds of the height.
STEP is written by ../ways/steps.py made from the step= of the shots."""
import importlib.util, math, os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, '..'); sys.path[:0] = [H, D]
def _load(n, p): q = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(q); q.loader.exec_module(m); return m
CU = _load('made_custom', D + '/custom/blender.py'); MK = _load('made_kit', H + '/kit.py'); globals().update({k: v for k, v in vars(MK).items() if not k.startswith('__')}); TH = _load('made_things', os.path.dirname(os.path.abspath(__file__)) + '/things.py'); TH.MK = MK; H = os.path.dirname(os.path.abspath(__file__)); mix, ease, out = CU.mix, CU.ease, CU.out
SETTINGS = dict(samples=20, look='AgX - Medium High Contrast', exposure=.15, max_bounces=5, clamp_indirect=4)
LEN = 0  # seconds of the shot in the film, set by film.py; without it the shot's own secs
UP = .135
STEP = {0: 2, 1: 2, 2: 4, 3: 2, 4: 2, 5: 2, 6: 2, 7: 2, 8: 2, 9: 4, 10: 3, 11: 2, 12: 2, 13: 2, 14: 4, 15: 2, 16: 2, 17: 2, 18: 2, 19: 2, 20: 2, 21: 3, 22: 2, 30: 3, 31: 2, 32: 2, 33: 2, 34: 2, 35: 2, 36: 2, 37: 2, 38: 2, 39: 2, 40: 2, 41: 3, 42: 3, 43: 2, 44: 2, 45: 3, 46: 2, 47: 2, 48: 3, 50: 3, 51: 2, 60: 2, 61: 2, 62: 3, 63: 3, 64: 2, 65: 2, 66: 2, 67: 2, 68: 2, 69: 2, 70: 3, 71: 2, 72: 3, 73: 2, 74: 2, 76: 6, 77: 8, 78: 2, 79: 2, 90: 2, 91: 2, 92: 2, 93: 2, 94: 2, 95: 2, 96: 2, 97: 2, 98: 2, 99: 2, 100: 2, 101: 2, 102: 2, 103: 2, 104: 2, 105: 2, 106: 6, 107: 6, 108: 2, 109: 3, 110: 3, 120: 2, 121: 2, 122: 2, 123: 2, 124: 2, 125: 2, 126: 2, 127: 4, 128: 2, 129: 2, 130: 2, 131: 2, 132: 4, 133: 2, 135: 2, 136: 2, 150: 3, 151: 3, 152: 6, 153: 6, 154: 6, 155: 2, 156: 4, 157: 2, 158: 3, 159: 2, 160: 2, 161: 2, 162: 2, 163: 2, 164: 2, 165: 4, 166: 2, 167: 6, 168: 6, 169: 4, 170: 2, 171: 4}
SHOTS, STAGES, STEPS = {}, {}, {}
def stage(f): assert f.__name__ not in STAGES, f.__name__; STAGES[f.__name__] = f; return f
def V(n, stage, a, b, lens=(70, 74), stop=4., ex=0., focus=None, step=4, secs=5., up=UP, **k): assert n not in SHOTS, n; SHOTS[n] = dict(stage=stage, a=a, b=b, lens=lens, stop=stop, ex=ex, focus=focus, secs=secs, up=up, k=k); STEPS[n] = step
def at(f, t0): return lambda T, t, u, L: f(T, t + t0, u, L)  # the same movement, t0 seconds later
FILMS = ['crank', 'clock', 'water', 'robot', 'zero', 'algorithm', 'coffee', 'soap', 'paper', 'tile', 'star', 'wings', 'dome', 'book', 'earth', 'history', 'hospital', 'library', 'lungs', 'pox', 'surgery', 'university']
for _f in FILMS:
    if os.path.exists(f'{H}/{_f}.py'): exec(compile(open(f'{H}/{_f}.py').read(), f'{H}/{_f}.py', 'exec'), dict(globals()))  # each film has its own helpers
EACH, DURATION = 4., 4. * (max(SHOTS) + 1); CU.SHOTS, CU.STAGES = SHOTS, STAGES; build = CU.build
def shot(S, n, u):
    s = SHOTS[n]; T = CU.place(S, s['stage']); K = T['K']; S['b'].context.scene.view_settings.exposure = SETTINGS['exposure'] + s['ex']; L = LEN or s['secs']; t = u * L; T['base'](t); f = s['k'].get('f'); f and f(T, t, u, L)
    e = u * u * (3 - 2 * u) * .4 + u * .6; p, q = [np.array([mix(x, y, e) for x, y in zip(*w)], float) for w in zip(s['a'], s['b'])]; lens = mix(*s['lens'], e); fo = np.array(s['focus'], float) if s['focus'] else q.copy(); g = (q - p) / np.linalg.norm(q - p); r = np.cross(g, (0, 0, 1.)); r /= np.linalg.norm(r); q -= np.cross(r, g) * s['up'] * np.linalg.norm(q - p) * 64 / lens
    c = T['cam'].data; K.look(T['cam'], tuple(p), tuple(q), lens=lens); c.dof.use_dof = s['stop'] > 0; c.dof.aperture_fstop = s['stop'] or 8; c.dof.focus_distance = float((fo - p) @ g)
def frame(bpy, ctx, S, i, t): n = int(t / EACH); shot(S, n, (t - n * EACH) / EACH)
