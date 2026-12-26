"""Faith or Culture (the second seventeen films) and Real Life (twenty-two films, numbers 2100 to 2369, files real_*.py). Every film keeps its own places in a file next to this one; the tools, and every place of the first four films, come from custom/blender.py. Nobody, no shadow of anybody; metres.
Numbers: each film has its own row of a hundred (luck 100, dowry 200, tribe 300 ...). STEP is written by steps.py from the step= of the shots."""
import importlib.util, math, os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, '..'); sys.path[:0] = [H, D]
_q = importlib.util.spec_from_file_location('ways_custom', D + '/custom/blender.py'); CU = importlib.util.module_from_spec(_q); _q.loader.exec_module(CU)
globals().update({k: v for k, v in vars(CU).items() if not k.startswith('__')}); H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, '..')
from kit3d import *
from PIL import Image, ImageDraw
SETTINGS = CU.SETTINGS
STEP = {100: 4, 101: 2, 102: 4, 103: 4, 105: 2, 106: 2, 107: 2, 108: 2, 109: 4, 110: 3, 111: 4, 201: 6, 202: 6, 203: 6, 210: 6, 211: 4, 300: 1, 301: 1, 302: 2, 303: 1, 310: 3, 312: 3, 313: 3, 320: 2, 321: 3, 322: 3, 401: 6, 403: 4, 404: 4, 406: 4, 412: 3, 500: 2, 510: 6, 511: 6, 520: 3, 521: 4, 600: 3, 601: 3, 604: 3, 605: 3, 700: 6, 701: 6, 703: 3, 704: 3, 705: 3, 810: 3, 900: 2, 901: 2, 904: 2, 910: 4, 911: 3, 920: 2, 921: 2, 1003: 3, 1004: 3, 1005: 2, 1020: 4, 1021: 6, 1022: 1, 1023: 6, 1110: 6, 1111: 6, 1112: 4, 1113: 4, 1140: 1, 1141: 1, 1142: 2, 1200: 6, 1201: 6, 1202: 6, 1203: 4, 1204: 4, 1205: 6, 1210: 6, 1211: 4, 1220: 4, 1221: 3, 1303: 4, 1304: 3, 1320: 4, 1321: 6, 1322: 6, 1323: 6, 1324: 6, 1325: 4, 1400: 4, 1401: 6, 1402: 4, 1403: 6, 1404: 4, 1420: 6, 1421: 6, 1422: 4, 1440: 4, 1500: 6, 1501: 6, 1510: 4, 1511: 2, 1512: 6, 1620: 6, 1621: 6, 1640: 4, 1641: 3, 1700: 4, 1701: 4, 1702: 4, 1703: 3, 1704: 3, 1705: 6, 1706: 3, 1710: 6, 1711: 2, 1712: 3, 1713: 1, 1821: 2, 2000: 1, 2001: 6, 2002: 1, 2010: 6, 2011: 6, 2012: 6, 2013: 1, 2014: 2, 2015: 1, 2016: 6, 2017: 1, 2018: 4, 2019: 6, 2100: 1, 2101: 2, 2102: 1, 2110: 6, 2111: 2, 2120: 6, 2121: 2, 2122: 6, 2130: 6, 2131: 6, 2132: 1, 2133: 6, 2134: 6, 2150: 1, 2151: 6, 2160: 4, 2161: 6, 2164: 1, 2165: 3, 2170: 3, 2171: 6, 2172: 4, 2173: 1, 2174: 2, 2175: 4, 2176: 6, 2180: 1, 2181: 1, 2182: 2, 2183: 6, 2184: 2, 2185: 3, 2186: 2, 2187: 1, 2188: 6, 2190: 2, 2191: 6, 2192: 6, 2193: 2, 2194: 2, 2195: 6, 2196: 3, 2200: 6, 2201: 3, 2202: 2, 2204: 2, 2207: 6, 2210: 2, 2211: 1, 2212: 6, 2213: 6, 2220: 1, 2221: 1, 2222: 1, 2240: 2, 2241: 2, 2242: 3, 2243: 3, 2244: 1, 2245: 1, 2246: 3, 2247: 2, 2248: 3, 2249: 2, 2250: 1, 2251: 3, 2252: 2, 2253: 1, 2254: 6, 2255: 2, 2256: 1, 2257: 1, 2260: 2, 2261: 1, 2262: 1, 2263: 1, 2264: 6, 2265: 6, 2270: 2, 2271: 2, 2272: 3, 2273: 6, 2274: 1, 2275: 6, 2280: 3, 2281: 2, 2282: 1, 2283: 3, 2284: 1, 2285: 6, 2286: 3, 2290: 6, 2291: 1, 2292: 2, 2293: 6, 2294: 2, 2296: 2, 2300: 1, 2310: 1, 2311: 6, 2312: 1, 2320: 6, 2321: 6, 2322: 2, 2323: 2, 2324: 1, 2326: 1, 2331: 2, 2332: 1, 2333: 2, 2336: 1, 2338: 2, 2344: 1, 2345: 1, 2350: 6, 2351: 3, 2352: 3, 2353: 6, 2354: 1, 2355: 1, 2356: 6, 2357: 2, 2358: 2, 2360: 2, 2361: 6, 2363: 1, 2365: 6, 2366: 1, 2367: 1, 3001: 2, 3002: 3, 3003: 4, 3004: 4, 3016: 4, 3020: 2, 3021: 2, 3024: 3, 3025: 2, 3026: 3, 3027: 2, 3028: 2, 3040: 4, 3043: 1, 3044: 1, 3046: 1, 3047: 2, 3048: 1, 3053: 1, 3054: 2, 3062: 2, 3080: 1, 3081: 2, 3082: 2, 3083: 1, 3084: 1, 3085: 1, 3086: 2, 3087: 2, 3088: 2, 3089: 3, 3090: 2, 3100: 4, 3101: 6, 3102: 4, 3110: 6, 3111: 6, 3112: 3, 3113: 2, 3114: 3, 3120: 3, 3121: 3, 3132: 1, 3133: 1, 3141: 2, 3180: 1}
def V(n, stage, a, b, lens=(45, 47), stop=4., ex=0., focus=None, step=12, **k): SHOTS[n] = dict(stage=stage, a=a, b=b, lens=lens, stop=stop, ex=ex, focus=focus, k=dict(dict(secs=3.), **k)); STEPS[n] = step
STEPS = {}
def moves(f): setattr(CU, f.__name__, f); return f  # what moves in a place: mv_<place>(T, K, k, u)
SANS, SERIF = 'Alexandria-latin.woff2', 'Newsreader-latin.woff2'
def fnt(s, w=500, serif=False): return font(SERIF if serif else SANS, int(s), weight=w)
# ---- the parts of a room
def tiles(K, c1='#d9cdb8', c2='#8a4f38', a=.30, n=(20, 26), loc=(0, .5), rough=.32, grout='#6f675c'):
    """Floor tiles, two colours, laid square: none quite like the next."""
    r = np.random.default_rng(6); q = 44; I = (np.arange(n[0])[None] + np.arange(n[1])[:, None]) % 2; C = np.where(I[..., None] == 0, [int(c1[i:i + 2], 16) for i in (1, 3, 5)], [int(c2[i:i + 2], 16) for i in (1, 3, 5)]) * (.90 + .16 * r.random((n[1], n[0], 1))); A = np.repeat(np.repeat(C, q, 0), q, 1); yy, xx = np.mgrid[:A.shape[0], :A.shape[1]]; A = A * (.90 + .18 * noise(xx / 40., yy / 40., 3, 3))[..., None]; A[(xx % q < 1) | (yy % q < 1)] = [int(grout[i:i + 2], 16) for i in (1, 3, 5)]; w, d = n[0] * a / 2, n[1] * a / 2; X, Y = np.meshgrid(np.linspace(-w, w, 4), np.linspace(-d, d, 4)); return uvgrid(K, 'tiles', X, Y, 0 * X, pic(K, 'tiles', np.clip(A, 0, 255).astype(np.uint8), rough, bump=300, Coat_Weight=.25), loc=(loc[0], loc[1], 0))
def ground(K, tex, size, tint, rough=.5, bump=.8, w=12., loc=(0, 0), sat=1., coat=0): return K.box('fl', (w, w, .1), tile(K, 'fl' + tex[:5], tex, size, tint, rough, bump, coat, sat), 0, loc=(*loc, -.05))
def wall(K, tex, size, tint, y=1.5, x=0., w=14., h=6., sat=.8, bump=.7, skirt_=None, rough=.92):
    m = tile(K, f'wl{y}', tex, size, tint, rough, bump, sat=sat); K.box('w', (w, .1, h), m, 0, loc=(x, y + .05, h / 2 - .02))
    if skirt_: K.box('sk', (w, .02, .11), K.mat(f'sk{y}', skirt_, .5), .004, loc=(x, y - .01, .055))
    return m
def side(K, m, x, y0, y1, h=6.): return K.box('ws', (.1, y1 - y0, h), m, 0, loc=(x, (y0 + y1) / 2, h / 2 - .02))
def day(K, src, to, power, col='#ffe2bd', w=1., h=1.5, nx=2, nz=3, at=.24, bar=.035, size=40, r=.05):
    """Light through a window outside the picture: its bars fall with it."""
    s = spot(K, src, to, power, col, size, .4, r); window(K, src, to, K.mat('shade', '#000000', 1), w, h, nx, nz, at, bar); return s
def put(K, name, loc=(0, 0, 0), rot=0., h=None, w=None, par=None, mat=None):
    """A model, as high (h) or as wide (w) as it should be."""
    p = prop(K, name)
    if mat: p = p.copy(); p.materials.clear(); p.materials.append(mat)
    s = h / p['size'][2] if h else (w / max(p['size'][:2]) if w else 1.); o = K.add(name, p, loc=loc, rot=(0, 0, rot) if not isinstance(rot, tuple) else rot, par=par); o.scale = (s,) * 3; return o
def table(K, w, d, z, m, loc=(0, 0), leg=.05, over=.03, apron=.09, top=.035):
    x, y = loc; K.box('tt', (w, d, top), m, .006, loc=(x, y, z - top / 2)); a, b = w / 2 - over - leg / 2, d / 2 - over - leg / 2; [K.box('lg', (leg, leg, z - top), m, .004, loc=(x + s * a, y + t * b, (z - top) / 2)) for s in (-1, 1) for t in (-1, 1)]
    if apron: [K.box('ap', q, m, .003, loc=l) for q, l in (((2 * a, .02, apron), (x, y - b, z - top - apron / 2)), ((2 * a, .02, apron), (x, y + b, z - top - apron / 2)), ((.02, 2 * b, apron), (x - a, y, z - top - apron / 2)), ((.02, 2 * b, apron), (x + a, y, z - top - apron / 2)))]
def reading(K, loc, power=26, s=1., shade='#d9b98a', foot='#a8803c', emit=.9):
    """A small lamp with a cloth shade, on a table."""
    x, y, z = loc; K.lathe('ba', [(r * s, q * s) for r, q in ((0, 0), (.06, 0), (.062, .008), (.018, .020), (.010, .05), (.016, .09), (.010, .16), (.007, .22), (0, .22))], K.mat('lft', foot, .3, 1), 60, loc=loc); m = K.mat('lsh', shade, .8, emit=emit); K.lathe('shd', [(r * s, q * s) for r, q in ((.075, .32), (.115, .19), (.1135, .19), (.0735, .32))], m, 90, loc=loc)
    return [K.point((x, y, z + .25 * s), power, '#ffc27c', .025), K.point((x, y, z + .44 * s), power * 1.2, '#ffc27c', .06)], m
def hanging(K, loc, power=60, r=.20, col='#ffc27c', shade='#3d4128', drop=3., size=110):
    """A lamp hanging from the ceiling over a table: a painted metal shade, a bulb, and the light that comes from it."""
    x, y, z = loc; m = K.mat('hsh', shade, .35, .2, Coat_Weight=.4); K.lathe('hs', [(.028, .17), (.034, .15), (r * .55, .11), (r, 0), (r - .004, 0), (r * .53, .102), (.03, .14)], m, 90, loc=loc); w = K.mat('hin', '#efe6d2', .6); K.lathe('hi', [(r - .006, .001), (r * .52, .100), (.0, .132)], w, 90, loc=loc)
    K.lathe('co', [(.004, .17), (.004, drop)], K.mat('cord', '#181512', .7), 12, loc=loc); b = K.mat('bulb', '#ffd9a0', .3, emit=9.); K.lathe('bu', [(0, -.012), (.018, -.006), (.026, .016), (.022, .038), (.013, .058), (.012, .08), (0, .08)], b, 40, loc=(x, y, z + .025)); o = spot(K, (x, y, z + .03), (x, y, 0), power * 5, col, size, .7, .03); p = K.point((x, y, z - .03), power * .12, col, .03); return [o, p], b
def teaglass(K, loc, fill=.066, saucer=True, par=None, col='#a3470f'):
    x, y, z = loc; g = K.D.materials.get('tg_glass') or K.mat('tg_glass', '#ffffff', .02, Transmission_Weight=1., IOR=1.45); t = K.D.materials.get('tg_tea') or K.mat('tg_tea', col, .02, Transmission_Weight=1., IOR=1.33); z0 = z
    if saucer: c = K.D.materials.get('tg_cer') or K.mat('tg_cer', '#e7e1d3', .15, Coat_Weight=.6); K.lathe('sa', [(0, 0), (.032, 0), (.058, .010), (.056, .012), (.031, .004), (0, .003)], c, 80, loc=loc, par=par); z0 = z + .005
    K.lathe('tg', [(0, 0), (.022, 0), (.024, .004), (.029, .085), (.0272, .085), (.023, .009), (0, .009)], g, 70, loc=(x, y, z0), par=par)
    return K.lathe('tt', [(0, .0095), (.0225, .0095), (.0225 + (fill - .0095) * .0655, fill), (0, fill)], t, 60, loc=(x, y, z0), par=par) if fill else None
def sheet(K, name, arr, w, h, loc, rot=0., curl=.004, seed=1, rough=.85, par=None, tilt=(0, 0), n=40):
    """A piece of paper with something printed on it, a little uneven, lying flat."""
    r = np.random.default_rng(seed); X, Y = np.meshgrid(np.linspace(-w / 2, w / 2, n), np.linspace(-h / 2, h / 2, n)); Z = .0012 + curl * (noise(X / w * 1.7 + seed, Y / h * 1.7, seed, 2) - .15).clip(0) + curl * 1.2 * (np.abs(X / w) * np.abs(Y / h) * 4) ** 2.5
    o = uvgrid(K, name, X, Y, Z, pic(K, name, arr, rough), loc=loc, rot=(*tilt, rot), par=par); o.modifiers.new('t', 'SOLIDIFY').thickness = .0004; return o
def blank(w, h, col=(243, 238, 226), seed=1, amt=.05):
    yy, xx = np.mgrid[:h, :w]; return Image.fromarray(np.clip(np.array(col, float) * (1 - amt + 2 * amt * noise(xx / 160., yy / 160., seed, 5))[..., None], 0, 255).astype(np.uint8))
def handset(K, scr, loc, rot=0., par=None, emit=1.15):
    """A phone with a list of screens drawn beforehand; only one of them is on at a time."""
    w, h = .0745, .154; P_ = K.empty('ph', loc, par=par); P_.rotation_euler = (0, 0, rot); bz = K.mat('bz', '#17191d', .25, .6, Coat_Weight=.5); q = np.linspace(0, 2 * math.pi, 120, endpoint=False); sx = np.sign(np.cos(q)) * np.abs(np.cos(q)) ** .22, np.sign(np.sin(q)) * np.abs(np.sin(q)) ** .115
    K.flat('bd', [list(zip(sx[0] * (w / 2 + .0028), sx[1] * (h / 2 + .0028)))], .0062, .0012, bz, loc=(0, 0, .0043), par=P_); K.flat('gs', [list(zip(sx[0] * (w / 2 + .0012), sx[1] * (h / 2 + .0012)))], .0006, .0001, K.mat('gls', '#05070a', .05, Coat_Weight=1.), loc=(0, 0, .0088), par=P_); X, Y = np.meshgrid(np.linspace(-w / 2 + .0012, w / 2 - .0012, 2), np.linspace(-h / 2 + .0012, h / 2 - .0012, 2))
    return P_, [uvgrid(K, 'sc', X, Y, X * 0 + .00935, pic(K, f'sc{i}', np.array(s), .08, emit=emit, Coat_Weight=.6), par=P_) for i, s in enumerate(scr)]
def only(L, i): [setattr(o, 'hide_render', q != i) for q, o in enumerate(L)]
def book(K, loc, rot=0., w=.14, h=.20, t=.03, col='#24402f', gold=True, par=None):
    e = K.empty('bk', loc, par=par); e.rotation_euler = (0, 0, rot); m = K.mat('bk' + col, col, .5, bump=(160, .3, .0012)); K.box('pg', (w - .008, h - .008, t - .008), K.mat('pg', '#e9dfc6', .9, bump=(600, .4, .0006)), .001, loc=(.002, 0, t / 2), par=e); [K.box('cv', (w, h, .004), m, .0015, loc=(0, 0, z), par=e) for z in (.002, t - .002)]; K.box('sp', (.004, h, t), m, .0015, loc=(-w / 2 + .001, 0, t / 2), par=e)
    if gold: g = K.mat('bkg', '#d9a441', .3, 1); [K.box('g', q, g, 0, loc=(l[0], l[1], t + .0002), par=e) for q, l in (((w * .8, .0016, .0006), (0, h * .41)), ((w * .8, .0016, .0006), (0, -h * .41)), ((.0016, h * .82, .0006), (-w * .40, 0)), ((.0016, h * .82, .0006), (w * .40, 0)))]
    return e
def mail(K, name='mail', scale=170.):
    """Iron rings, row after row, one through the next."""
    m = K.mat(name, '#8d939a', .36, 1); n, l = m.node_tree.nodes, m.node_tree.links; c = n.new('ShaderNodeUVMap'); q = n.new('ShaderNodeMapping'); q.inputs['Scale'].default_value = (scale, scale, 1); l.new(c.outputs[0], q.inputs[0]); s = n.new('ShaderNodeSeparateXYZ'); l.new(q.outputs[0], s.inputs[0])
    def mt(op, a, b=None): x = n.new('ShaderNodeMath'); x.operation = op; [l.new(v, x.inputs[i]) if hasattr(v, 'links') else setattr(x.inputs[i], 'default_value', v) for i, v in enumerate((a, b)) if v is not None]; return x.outputs[0]
    row = mt('FLOOR', s.outputs['Y']); fx = mt('SUBTRACT', mt('FRACT', mt('ADD', s.outputs['X'], mt('MULTIPLY', row, .5))), .5); fy = mt('SUBTRACT', mt('FRACT', s.outputs['Y']), .5); d = mt('SQRT', mt('ADD', mt('MULTIPLY', fx, fx), mt('MULTIPLY', fy, fy))); ring = mt('SUBTRACT', 1., mt('MINIMUM', mt('MULTIPLY', mt('ABSOLUTE', mt('SUBTRACT', d, .36)), 7.), 1.))
    b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = 1.; b.inputs['Distance'].default_value = .003; l.new(ring, b.inputs['Height']); p = n['Principled BSDF']; l.new(b.outputs[0], p.inputs['Normal']); r = n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = lin('#0d0e10'); r.color_ramp.elements[1].color = lin('#b4bac1'); r.color_ramp.elements[0].position = .12; r.color_ramp.elements[1].position = .7; l.new(ring, r.inputs[0]); l.new(r.outputs[0], p.inputs['Base Color']); return m
FILMS = ['luck', 'dowry', 'tribe', 'widow', 'sad', 'guests', 'obey', 'inherit', 'cup', 'waste', 'grave', 'late', 'child', 'orphan', 'trade', 'kiss', 'talk', 'forced', 'real_body', 'real_home', 'real_night', 'real_doors', 'real_out', 'real_old', 'real_town', 'real_last', 'last']
for _f in FILMS:
    if os.path.exists(f'{H}/{_f}.py'): exec(compile(open(f'{H}/{_f}.py').read(), f'{H}/{_f}.py', 'exec'), globals())
DURATION = EACH * (max(SHOTS) + 1)
CU.SHOTS, CU.STAGES = SHOTS, STAGES; build, shot, frame = CU.build, CU.shot, CU.frame
