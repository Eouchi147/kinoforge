"""python3 draw.py [name ...] : draws the pictures of the studio into img/ (backdrops b-*, pages p-*, maps m-*). White lines on black = ink; pictures in colours are used as they are. Needs raqm for the Arabic, so it runs here and not on the farm.
Every word on a page is a real one: titles of the books themselves, or the words of the film."""
import json, math, os, sys
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__)); DRAW = {}; TAU = 2 * math.pi
def art(f): n = f.__name__.replace('_', '-'); assert n not in DRAW, n; DRAW[n] = f; return f  # one name, one picture, over all films
AM, NE, SE = H + '/../assets/rasm/Amiri.ttf', H + '/../phone.ttf', '/tmp/YoungSerif.ttf'  # Arabic; the letters of a phone; the letters of a book
if not os.path.exists(SE): from fontTools.ttLib import TTFont; f = TTFont(H + '/../../noor-films/fonts/YoungSerif-latin.woff2'); f.flavor = None; f.save(SE)
class C:
    """a sheet of w by h, drawn twice as large; units are points of the final picture"""
    def __init__(s, w=1536, h=1536, bg=0, col=False): s.w, s.h, s.a = w, h, np.full((h * 2, w * 2, 3) if col else (h * 2, w * 2), bg, np.uint8)
    def line(s, P, v=255, t=2., close=False): cv2.polylines(s.a, [np.round(np.array(P, float) * 32).astype(np.int32)], close, v, max(1, round(t * 2)), cv2.LINE_AA, 4); return s
    def fill(s, P, v=255): cv2.fillPoly(s.a, [np.round(np.array(P, float) * 32).astype(np.int32)], v, cv2.LINE_AA, 4); return s
    def circ(s, c, r, v=255, t=2., a0=0., a1=TAU, k=1., rot=0., n=160, fill=False):
        a = np.linspace(a0, a1, n); x, y = r * np.cos(a), k * r * np.sin(a); P = np.stack([c[0] + x * math.cos(rot) - y * math.sin(rot), c[1] + x * math.sin(rot) + y * math.cos(rot)], 1); return s.fill(P, v) if fill else s.line(P, v, t)
    def ticks(s, c, r, n, l=14, v=255, t=1.5, big=5, a0=0., a1=TAU): [s.line([(c[0] + q * math.cos(a), c[1] + q * math.sin(a)) for q in (r, r + (l * 1.8 if i % big == 0 else l))], v, t) for i, a in enumerate(np.linspace(a0, a1, n, endpoint=False))]; return s
    def text(s, t, xy, size, v=255, ar=False, anchor='mm', font=None):
        im = Image.fromarray(s.a); d = ImageDraw.Draw(im); kw = dict(direction='rtl', language='ar') if ar else {}; d.text((xy[0] * 2, xy[1] * 2), t, v, font=ImageFont.truetype(font or (AM if ar else SE), round(size * 2)), anchor=anchor, **kw); s.a = np.asarray(im).copy(); return s
    def para(s, t, box, size, v=255, ar=True, lead=1.75, just=True):
        """words set in lines between left and right"""
        im = Image.fromarray(s.a); d = ImageDraw.Draw(im); f = ImageFont.truetype(AM if ar else SE, round(size * 2)); kw = dict(direction='rtl', language='ar') if ar else {}; x0, y0, x1, y1 = [2 * q for q in box]; L = [[]]; W = t.split(); i = 0; y = y0 + size * lead; wd = lambda x: d.textlength(x, font=f, **kw)
        while y < y1:  # as many lines as the page has room for
            L = []
            while i < len(W) and wd(' '.join(L + [W[i]])) < x1 - x0: L.append(W[i]); i += 1
            if not L: break
            g = (x1 - x0 - sum(wd(q) for q in L)) / max(1, len(L) - 1) if just and i < len(W) else wd(' '); x = x1 if ar else x0
            for q in L: d.text((x, y), q, v, font=f, anchor='rs' if ar else 'ls', **kw); x += (-1 if ar else 1) * (wd(q) + g)
            y += size * 2 * lead
        s.a = np.asarray(im).copy(); return s
    def save(s, n):
        a = cv2.resize(s.a, (s.w, s.h), interpolation=cv2.INTER_AREA); a = a[..., ::-1] if a.ndim == 3 else (np.round(a / 17) * 17).astype(np.uint8); os.makedirs(H + '/img', exist_ok=True); cv2.imwrite(f'{H}/img/{n}.png', a, [cv2.IMWRITE_PNG_COMPRESSION, 9])
def P(c, r, a): return c[0] + r * math.cos(a), c[1] + r * math.sin(a)
LAND = json.load(open(H + '/draw/land.json'))  # coasts: Natural Earth, public domain (world-atlas 50m)
def chart(lon0, lat0, lon1, lat1, w=1200, sea='#a9c4b8', land='#ead3a2', ink='#6b4a2a', towns=(), route=None, size=34):
    """an old looking map of a true coast; towns: (name, lon, lat, where the name stands)"""
    h2 = lambda c: tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)); k = math.cos(math.radians((lat0 + lat1) / 2)); h = round(w * (lat1 - lat0) / ((lon1 - lon0) * k)); X = lambda p: ((p[0] - lon0) / (lon1 - lon0) * w, (lat1 - p[1]) / (lat1 - lat0) * h); c = C(w, h, 0, True); c.a[:] = h2(sea); near = [p for p in LAND if any(lon0 - 30 < x < lon1 + 30 and lat0 - 25 < y < lat1 + 25 for x, y in p[0])]; m = tuple(int(a * .82) for a in h2(sea))
    for t in (26, 17, 9): [c.line([X(q) for q in r], tuple(int(a * (.80 + .006 * t)) for a in h2(sea)), t * 2, True) for p in near for r in p]
    for p in near: c.fill([X(q) for q in p[0]], h2(land)); [c.fill([X(q) for q in r], h2(sea)) for r in p[1:]]
    [c.line([X(q) for q in r], h2(ink), 2.4, True) for p in near for r in p]
    if route:
        R = np.array([X(q) for q in route], float); d = np.r_[0, np.cumsum(np.hypot(*np.diff(R, axis=0).T))]; [c.line([(np.interp(a + b, d, R[:, 0]), np.interp(a + b, d, R[:, 1])) for b in (0, 7, 14)], h2('#a8321f'), 5) for a in np.arange(0, d[-1] - 14, 26)]
    for n, lo, la, an in towns: p = X((lo, la)); c.circ(p, 8, h2('#a8321f'), fill=True); c.circ(p, 12, h2(ink), 2); c.text(n, (p[0] + (18 if an[0] == 'l' else -18 if an[0] == 'r' else 0), p[1] + (0 if an[0] != 'm' else -30)), size, h2('#3a2414'), anchor=an)
    c.line([(14, 14), (w - 14, 14), (w - 14, h - 14), (14, h - 14)], h2(ink), 3, True).line([(24, 24), (w - 24, 24), (w - 24, h - 24), (24, h - 24)], h2(ink), 1.4, True); return c
def script(f):  # the Arabic words of a film
    return ' '.join(l[1] for b in json.load(open(f'{H}/../../noor-films/scripts/made-{f}.json'))['beats'] for l in b)
for _f in sorted(os.listdir(H + '/draw')): _f.endswith('.py') and exec(compile(open(f'{H}/draw/{_f}').read(), _f, 'exec'))
@art
def w_jer():
    """the deed of the soup kitchen: the words of the film (Small World, Jerusalem), set as one long page"""
    c = C(640, 3200); T = 'فُتح هذا المطبخ عام ١٥٥٢ ومنذ اليوم الأول كان فيه حساء للفقراء بالأرزّ صباحًا وبالبرغل مساءً ومعهما البصل والسمن والحمّص وفيه تسع وأربعون وظيفة وفي بعض الأيام أطعموا ألف إنسان والقرآن يمدح الذين يطعمون الطعام على حبّه مسكينًا ويتيمًا وأسيرًا'
    [c.line([(q, q), (640 - q, q), (640 - q, 3200 - q), (q, 3200 - q)], t=t, close=True) for q, t in ((26, 5), (40, 2))]; return c.para(' '.join([T] * 9), (66, 470, 574, 3120), 52, lead=1.66)
@art
def w_tim():
    """a page of a Timbuktu book: the words of the film (Small World, Timbuktu)"""
    c = C(900, 1200); T = ' '.join(l[1] for b in json.load(open(f'{H}/../../noor-films/scripts/world-timbuktu.json'))['beats'] for l in b); [c.line([(q, q), (900 - q, q), (900 - q, 1200 - q), (q, 1200 - q)], t=t, close=True) for q, t in ((60, 5), (74, 2))]; return c.para(' '.join([T] * 2), (110, 90, 790, 1100), 46, lead=1.62)
if __name__ == '__main__':
    import re  # a film's name draws all its pictures
    for n in [k for a in sys.argv[1:] for k in ([q.replace('_', '-') for q in re.findall(r'@art\ndef (\w+)', open(f'{H}/draw/{a}.py').read())] if os.path.exists(f'{H}/draw/{a}.py') else [a])] or DRAW:
        c = DRAW[n](); c.save(n); print(n, os.path.getsize(f'{H}/img/{n}.png') // 1024, 'KB')
