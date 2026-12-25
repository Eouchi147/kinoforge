"""You Asked: not even water? The glass, one day from dawn to sunset, the plate, the verse (recited, nothing else heard), the kitchen where nobody would know, the glass again, the sealed letter.
fast.py out.mp4 [from] [to] | fast.py still out.jpg sec...   Times: time-fast.json (fast_time.py). Everything is cut from paper here, nobody is drawn."""
import json, math, numpy as np, cv2
import white as V
from white import *
from PIL import ImageFont
T = json.load(open(H / 'time-fast.json')); g = T['on']; F.T, F.G, F.P = T, g, []; Q0, Q1 = T['quiet'][0]
XS[:] = [540 + 1500 * i for i in range(8)]; QF = lambda s: ImageFont.truetype(str(H.parent / 'noor-kalima/AmiriQuran-Regular.ttf'), s); BLUE, DEEP, PALE = map(hx, ('#8CC3CF', '#3E7E93', '#DCEBEA'))

def glue(c, q, x, y):  # q joined to the bare sheet c (which may be empty there), its middle at x, y
    h, w = q.shape[:2]; x, y = int(x - w / 2), int(y - h / 2); d = c[max(0, y):y + h, max(0, x):x + w]; q = q[max(0, -y):, max(0, -x):][:d.shape[0], :d.shape[1]]; A = q[..., 3:]; d[..., :3] = d[..., :3] * (1 - A) + q[..., :3] * A; d[..., 3:] = np.maximum(d[..., 3:], A); return c
def rnd(w, h, r, col, lip=6, rough=.5):  # a card with round corners
    t = np.linspace(0, np.pi / 2, 10); P = [(cx + r * math.cos(a + k * np.pi / 2), cy + r * math.sin(a + k * np.pi / 2)) for k, (cx, cy) in enumerate(((w - r, h - r), (r, h - r), (r, r), (w - r, r))) for a in t]; return piece(P, col, lip, rough)
def glass(w=440, h=640, full=.8):  # a glass of water: pale paper, two blues, a slip of light
    b = w * .36; p = piece([(0, 0), (w, 0), (w / 2 + b, h), (w / 2 - b, h)], PALE, 9, .5); e = lambda y: w / 2 - (w / 2 - b) * y / h; y0 = h * (1 - full); m = 5 + 19 * w / 440
    for col, y, dy in ((BLUE, y0, 0), (hx('#6FB0C0'), y0 + h * .24, 14), (hx('#5B9FB2'), y0 + h * .48, 10)):
        X = np.linspace(-1, 1, 40); top = [(w / 2 + (e(y) - m) * x, y + dy * w / 440 * math.sin(x * 5 + y)) for x in X]; q = np.array(top + [(w / 2 + e(h) - m, h - 34 * w / 440), (w / 2 - e(h) + m, h - 34 * w / 440)]) + 26; a = poly(q, p.shape[1], p.shape[0])[..., None]; p[..., :3] = p[..., :3] * (1 - a) + np.array(col, np.float32) * fibre(*p.shape[:2])[..., None] * a
    cv2.ellipse(p, (int(26 + w / 2), int(26 + y0)), (int(e(y0) - m), int(20 * w / 440)), 0, 0, 360, (*hx('#B7DCE2'), 1), -1, cv2.LINE_AA)
    a = poly(np.array([(w * .16, h * .06), (w * .24, h * .06), (w * .30, h * .86), (w * .25, h * .86)]) + 26., p.shape[1], p.shape[0])[..., None] * .62; p[..., :3] = p[..., :3] * (1 - a) + a; return p
def bubble(s, size, col, tc, side=1):  # somebody asks, again
    q = strip(s, size, col, tc, (40, 34), .3); h, w = q.shape[:2]; c = np.zeros((h + 60, w, 4), np.float32); x = w * (.3 if side > 0 else .7); glue(c, piece([(0, 0), (70, 0), (14 if side > 0 else 56, 78)], col, 5, .4), x, h - 8); return glue(c, q, w / 2, h / 2)
def plate(r): p = disc(r, hx('#EFE8D6'), 8); s = p.shape[0]; [cv2.circle(p, (s // 2,) * 2, int(r * k), (*hx(c), 1), t, cv2.LINE_AA) for k, c, t in ((.94, '#C9BFA4', 5), (.66, '#D9D0B8', 7), (.62, '#F7F2E6', -1))]; return p
def bottle():
    p = rnd(250, 330, 34, hx('#B8632F')); c = np.zeros((p.shape[0] + 96, p.shape[1], 4), np.float32); glue(c, p, p.shape[1] / 2, 96 + p.shape[0] / 2); glue(c, torn(200, 96, WHITE, .2, 4), p.shape[1] / 2, 74); [cv2.line(c, (x, 36), (x, 112), (*hx('#D5CDB8'), 1), 3, cv2.LINE_AA) for x in range(70, 240, 18)]
    glue(c, torn(216, 170, LIN, .3, 4), p.shape[1] / 2, 306); x, y = p.shape[1] // 2, 306; cv2.rectangle(c, (x - 60, y - 46), (x + 60, y - 32), (*OLIVE, 1), -1); [cv2.rectangle(c, (x - 60, y - 8 + 26 * i), (x + 60 - 30 * i, y + 2 + 26 * i), (*hx('#B9B29A'), 1), -1) for i in range(3)]; return c
def thermo():
    p = rnd(76, 470, 37, WHITE, 5); cv2.circle(p, (64, 26 + 432), 27, (*CLAY, 1), -1, cv2.LINE_AA); cv2.line(p, (64, 26 + 432), (64, 26 + 120), (*CLAY, 1), 16, cv2.LINE_AA); [cv2.line(p, (82, y), (96, y), (*INK, 1), 4, cv2.LINE_AA) for y in range(90, 400, 34)]; return p
def fridge(open_):
    w, h = 430, 980; p = rnd(w, h, 34, hx('#E7E2D0'))
    if not open_: cv2.line(p, (34, 26 + 300), (18 + w, 26 + 300), (*hx('#B8B29C'), 1), 6, cv2.LINE_AA); [glue(p, torn(18, k, INK, .15, 3), 26 + 56, y) for k, y in ((120, 210), (200, 470))]; glue(p, strip('Milk', 40, GOLD, INK, (16, 12), .3), 26 + 270, 520); return p
    c = np.zeros((h + 52, w + 52 + 250, 4), np.float32); c[:, :w + 52] = p[:h + 52, :w + 52]; q = rnd(w - 46, h - 46, 20, hx('#FBF3D2'), 0); glue(c, q, 26 + w / 2, 26 + h / 2)
    for y in (300, 530, 760): cv2.line(c, (54, y), (w - 2, y), (*hx('#B9C9C4'), 1), 9, cv2.LINE_AA)
    def stand(q, x, base): glue(c, q, x, base - q.shape[0] / 2 + 24)
    stand(torn(84, 170, hx('#E8893A'), .25, 5), 126, 298); stand(glue(torn(100, 190, hx('#BFD6DE'), .25, 5), strip('Milk', 34, WHITE, INK, (8, 8), .2), 76, 130), 250, 298); stand(piece([(26, 0), (62, 0), (62, 50), (88, 90), (88, 190), (0, 190), (0, 90), (26, 50)], DEEP, 5, .4), 364, 298)
    [stand(disc(38, hx(k), 5), x, 536) for k, x in (('#C4552D', 108), ('#8AA04A', 190), ('#C4552D', 272), ('#EDAD33', 354))]; stand(torn(270, 110, hx('#D8B36A'), .4, 6), 240, 758); stand(glass(110, 170, .8), 130, 966); stand(glass(110, 170, .8), 270, 966)
    d = piece([(0, 0), (210, 46), (210, h + 40), (0, h)], hx('#DAD4BF'), 6); d = d[:h + 52]; glue(c, d, 26 + w + 118, d.shape[0] / 2); return c
def clock(r=118):
    p = disc(r, WHITE, 7); s = p.shape[0] // 2; [cv2.line(p, (int(s + r * .80 * math.sin(a)), int(s - r * .80 * math.cos(a))), (int(s + r * .92 * math.sin(a)), int(s - r * .92 * math.cos(a))), (*INK, 1), 6, cv2.LINE_AA) for a in np.arange(12) * math.pi / 6]; cv2.line(p, (s, s), (int(s + r * .5 * math.sin(.9)), int(s - r * .5 * math.cos(.9))), (*INK, 1), 11, cv2.LINE_AA); cv2.circle(p, (s, s), 9, (*CLAY, 1), -1, cv2.LINE_AA); return p
def hand(r=118): s = 2 * r + 60; p = np.zeros((s, s, 4), np.float32); cv2.line(p, (s // 2, s // 2), (s // 2, int(s / 2 - r * .74)), (*CLAY, 1), 7, cv2.LINE_AA); return p
def tap():
    c = np.zeros((330, 330, 4), np.float32); k = hx('#9AA7A6'); glue(c, piece([(0, 280), (0, 60), (40, 10), (110, 0), (200, 6), (232, 50), (232, 110), (184, 110), (184, 70), (160, 50), (90, 50), (56, 84), (56, 280)], k, 6, .4), 165, 170); return glue(c, piece([(0, 0), (86, 0), (86, 30), (0, 30)], hx('#C4552D'), 5, .3), 96, 30)
def moon(r): p = disc(r, hx('#F6E3A8'), 6); s = p.shape[0]; y, x = np.mgrid[0:s, 0:s]; p[..., 3] *= np.clip((np.hypot(x - s / 2 + r * .46, y - s / 2 + r * .16) - r * .84), 0, 1); return p
def quran(s, size):  # one line of the verse, set in the Qur'an's own letters, bare ink
    m = ink_text(s, QF(size), True); m = np.pad(m, 14); return np.dstack([np.full((*m.shape, 3), 1, np.float32) * np.array(INK, np.float32) * .8, m]).astype(np.float32)
def envelope(w=780, h=520):
    p = torn(w, h, hx('#EFE4C8'), .3, 7); o = (*hx('#C8B98F'), 1); [cv2.line(p, a, b, o, 5, cv2.LINE_AA) for a, b in (((26, 20 + h), (26 + w // 2 - 40, 26 + h // 2 + 10)), ((26 + w, 20 + h), (26 + w // 2 + 40, 26 + h // 2 + 10)))]; return p
def flap(w=780, h=330): return piece([(0, 0), (w, 0), (w / 2 + 36, h - 14), (w / 2, h), (w / 2 - 36, h - 14)], hx('#F7EED8'), 6, .6)
def seal(r=92):
    p = splat(r, 5); p[..., :3] = p[..., :3] / np.array(hx('#6B4A2B'), np.float32) * np.array(hx('#B3402A'), np.float32); s = p.shape[0]; y, x = np.mgrid[0:s, 0:s]; q = np.hypot(x - s / 2, y - s / 2); a = np.arctan2(y - s / 2, x - s / 2); p[..., :3] *= (1 + .30 * np.exp(-((q - r * .72) / 5) ** 2) * np.sin(-a - .9) + .20 * np.exp(-((q - r * .62) / 5) ** 2) * np.sin(a + .9))[..., None]; return p
from five import splat

def build():
    L = []
    def add(k, img, x, y, *a, d=0., **q): c = XS[k]; s = S(img, c + (x - 540) / (1 + d), 960 + (y - 960) / (1 + d), *a, d=d, **{'z': len(L), **q}); L.append(s); return s
    away = lambda s, t, side=1: fall(s, t, side)
    # 1. the glass, and everybody asking
    add(0, torn(960, 1440, CLAY, 1.4, 12), 540, 850, -2, d=-.10); add(0, disc(410, hx('#E9A063')), 540, 1040, d=-.07); add(0, glass(430, 600), 540, 1040, 2, d=.05, lift=3, move=lambda q: (0, 0, .9 * math.sin(q * 1.7), 1))
    away(add(0, strip('Not even', 170), 390, 260, -4, d=.09, t=g['noteven'], lift=2), g['every'], -1); away(add(0, strip('water?', 210, GOLD, INK), 650, 460, 3, d=.12, t=g['water'], lift=2.6), g['every'] + .1, 1); e, q = g['every'], (g['ques'] - g['every'] + .1) / 5
    for i, (s, z, c, tc, x, y, r) in enumerate((('Not even water?', 88, WHITE, INK, 400, 290, -4), ('Really?', 100, GOLD, INK, 800, 470, 5), ('All day?', 100, OLIVE, WHITE, 270, 540, -5), ('No water?!', 92, WHITE, INK, 770, 1410, 4), ('Not one sip?', 84, GOLD, INK, 290, 1440, -3))): add(0, bubble(s, z, c, tc, 1 if x < 540 else -1), x, y, r, d=.10 + .02 * i, t=e + .4 + i * q, lift=2.4)
    # 2. from dawn until sunset, thirty times
    W2, H2 = 960, 1050; add(1, torn(W2, 1480, OLIVE, 1.4, 12), 540, 860, 2, d=-.10); d0, d1 = g['dawn'], g['sunset'] + .25; sk = [sky(880, 900, hx(a), hx(b), '#000000') for a, b in (('#4A5A6A', '#EDBE92'), ('#7FB0C2', '#CFE3DF'), ('#8E3B3A', '#EE9A4A'))]
    away(add(1, strip('No.', 380, CLAY, WHITE, (70, 44), .9), 540, 470, -4, d=.12, t=g['no'], lift=3), d0 - .25, -1); away(add(1, strip('Not even water.', 128), 540, 860, 2, d=.14, t=g['nw'], lift=2.4), d0 - .2, 1)
    for i, t in enumerate((d0 - .2, d0 + (d1 - d0) * .3, d0 + (d1 - d0) * .72)): add(1, sk[i], 540, 800, (-1) ** i * .8, d=-.03, t=t, how='right', lift=1.2)
    def sun(q): u = float(np.clip((q - d0) / (d1 - d0), 0, 1)); a = math.pi * u; return -320 * math.cos(a), 330 * (1 - math.sin(a)) - 60, 20 * u, 1
    add(1, disc(96, hx('#F6C65B')), 540, 760, d=-.01, t=d0 - .05, how='', lift=1.4, move=sun); add(1, hillp(890, 380, hx('#4C5022'), 3), 540, 1120, 0, d=.01, t=d0 - .2, how='down', lift=1.4)
    add(1, strip('Dawn', 92), 240, 1175, -3, d=.06, t=d0, lift=2); add(1, strip('Sunset', 92, GOLD, INK), 810, 1175, 3, d=.07, t=g['sunset'], lift=2); m = g['month']
    add(1, torn(860, 330, LIN, .5, 8), 540, 1450, -1, d=.05, t=m - .3, how='down', lift=2)
    for i in range(30): add(1, torn(58, 72, CLAY if i % 2 else hx('#D98A3A'), .3, 3), 540 - 4.5 * 80 + (i % 10) * 80, 1360 + (i // 10) * 90, d=.055, t=m + i * .028, lift=.7)
    add(1, strip('One month', 120, WHITE, INK), 540, 250, -3, d=.12, t=m + .3, lift=2.4)
    # 3. not hunger: the empty plate; the sick and the traveller wait
    add(2, torn(970, 1460, hx('#6E9C97'), 1.4, 12), 540, 860, -2, d=-.10); s0 = g['sick'] - .35; pl = add(2, plate(300), 540, 900, 0, d=.02, lift=2); [away(k, s0, w) for k, w in ((pl, 1), (add(2, cut('fork', 620), 150, 900, -3, d=.03, lift=2), -1), (add(2, cut('knife', 620), 930, 900, 3, d=.03, lift=2), 1), (add(2, strip('It is not about', 118), 500, 300, -3, d=.08, t=st0[2] + .1, lift=2), -1), (add(2, strip('hunger.', 200, CLAY, WHITE), 560, 900, 3, d=.12, t=g['hunger'], lift=2.8), 1))]
    add(2, strip('Sick?', 130), 270, 330, -4, d=.08, t=g['sick'] - .05, lift=2); add(2, bottle(), 270, 740, -4, 1.1, d=.05, t=g['sick'], lift=2.4); add(2, thermo(), 460, 860, 17, d=.08, t=g['sick'] + .18, lift=2); add(2, strip('Travelling?', 116), 740, 440, 3, d=.10, t=g['travel'] - .05, lift=2); add(2, suitcase(), 760, 1010, 4, .82, d=.06, t=g['travel'], lift=2.4)
    add(2, strip('Fast later.', 210, GOLD, INK, (50, 38)), 540, 1370, -3, d=.14, t=g['later'], lift=3)
    # 4. the verse, recited alone: evening sky, a page, a young moon
    add(3, sky(1010, 1560, hx('#1F2A44'), hx('#55618A'), '#000000'), 540, 870, 1, d=-.10); rr = np.random.default_rng(4)
    for i in range(26): add(3, disc(int(rr.integers(5, 10)), hx('#F6E3A8'), 1), rr.uniform(90, 990), rr.uniform(130, 560), d=-.08, lift=.3, t=-9 if i < 9 else Q0 + .3 * (i - 8), how='')
    add(3, moon(120), 770, 330, -14, d=-.05, lift=1.4, move=lambda q: (0, 60 * (1 - float(ease((q - Q0) / 9))), 0, 1)); away(add(3, strip("The Qur'an", 128), 360, 610, -3, d=.08, t=st0[3] + .15, lift=2), Q0 - .2, -1); away(add(3, strip('gives the reason', 118, GOLD, INK), 560, 790, 2, d=.10, t=g['reason'], lift=2), Q0 - .15, 1)
    away(add(3, strip('so that you', 130), 400, 1060, -2, d=.10, t=g['aware'], lift=2), Q0 - .1, -1); away(add(3, strip('stay aware of God', 118, CLAY, WHITE), 540, 1240, 2, d=.12, t=g['aware'] + .75, lift=2.4), Q0 - .05, 1)
    add(3, torn(930, 1010, WHITE, .8, 10), 540, 1010, -.6, d=.0, t=Q0 - .3, how='down', lift=2.4)
    for i, (s, t) in enumerate((('يَٰٓأَيُّهَا ٱلَّذِينَ ءَامَنُوا۟', 0), ('كُتِبَ عَلَيْكُمُ ٱلصِّيَامُ', 5.2), ('كَمَا كُتِبَ عَلَى ٱلَّذِينَ مِن قَبْلِكُمْ', 7.9), ('لَعَلَّكُمْ تَتَّقُونَ', 12.7))): add(3, quran(s, 84), 540, 640 + 150 * i, -.6, d=.0, t=Q0 + .15 + t, how='', lift=0, z=900 + i)
    for i, s in enumerate(('O you who have believed, decreed upon', 'you is fasting as it was decreed upon those', 'before you that you may become righteous.')): add(3, V_ink(s, 44), 540, 1262 + 60 * i, -.6, t=Q0 + .6, how='', lift=0, z=910 + i)
    add(3, V_ink("Qur'an 2:183", 38, SAGE), 540, 1456, -.6, t=Q0 + .6, how='', lift=0, z=915)
    # 5. the kitchen
    add(4, torn(1050, 1560, hx('#E7C58E'), 1.4, 12), 540, 870, -1, d=-.10); add(4, torn(1100, 330, hx('#A8653A'), .8, 8), 540, 1590, 0, d=-.05)
    [add(4, torn(118, 118, hx(('#F1E6CF', '#DCE3D2')[(i + j) % 2]), .15, 3), 560 + 126 * i, 800 + 126 * j, d=-.07, lift=.3) for i in range(5) for j in range(3)]
    k = g['kitchen'] - .1; add(4, fridge(False), 270, 1010, 0, d=-.01, t=-9, lift=2, until=k); add(4, fridge(True), 270 + 125, 1010, 0, d=-.01, t=k, how='', lift=2)
    add(4, torn(560, 60, hx('#7A4A2A'), .4, 6), 850, 1240, 0, d=.02, lift=2); add(4, torn(520, 300, hx('#C98F5E'), .5, 7), 860, 1420, 0, d=.0, lift=1.4); [add(4, disc(11, INK, 2), x, 1330, d=.01, lift=.6) for x in (800, 930)]
    add(4, flip(tap()), 885, 1085, 0, .95, d=.0, lift=1.4); add(4, glass(132, 168), 798, 1140, 0, d=.04, lift=1.6); add(4, clock(), 880, 620, 0, d=-.04, lift=1.6); add(4, hand(), 880, 620, 0, d=-.04, lift=.5, move=lambda q: (0, 0, 6 * math.floor(q * 1.5), 1))
    n = g['still'] - .1; away(add(4, strip('Home alone', 130), 400, 200, -3, d=.09, t=g['alone'], lift=2), g['nobody'] - .15, -1); away(add(4, strip('Nobody would know', 112, CLAY, WHITE), 540, 220, 2, d=.09, t=g['nobody'], lift=2), n, 1)
    away(add(4, strip("You still don't drink", 104), 540, 200, -2, d=.10, t=g['still'], lift=2), g['sees'] - .1, -1); add(4, strip('You know', 124, GOLD, INK), 330, 180, -3, d=.10, t=g['sees'] - .05, lift=2); add(4, strip('who sees you', 140, CLAY, WHITE), 600, 340, 2, d=.12, t=g['sees'] + .25, lift=2.4)
    # 6. fasting is for Me
    add(5, torn(970, 1460, OLIVE, 1.4, 12), 540, 860, 2, d=-.10); add(5, disc(300, hx('#6F7440')), 540, 1010, d=-.05); add(5, glass(330, 460), 540, 1010, -2, d=.05, lift=3, t=g['says'] - .7, move=lambda q: (0, 0, .8 * math.sin(q * 1.5), 1))  # the same full glass as at the start, still untouched
    add(5, strip('God says', 112), 300, 215, -4, d=.08, t=g['says'], lift=2); add(5, strip('Fasting', 170, WHITE, INK, (44, 32)), 400, 410, -3, d=.10, t=g['forme'], lift=2.4); add(5, strip('is for Me', 170, CLAY, WHITE, (44, 32)), 640, 610, 2, d=.13, t=g['forme'] + .5, lift=2.8); add(5, strip('and I reward it Myself', 96), 540, 1370, -2, d=.12, t=g['reward'], lift=2); add(5, strip('Sahih al-Bukhari 1904', 36, OLIVE, LIN, (18, 12), .3), 540, 1492, 0, d=.0, t=g['reward'] + .3, how='', lift=.6)
    # 7. a sealed letter
    add(6, torn(980, 1460, BLUE, 1.4, 12), 540, 860, -2, d=-.10); lt = add(6, torn(640, 460, WHITE, .4, 6), 540, 800, 1, d=.0, t=-9, lift=1.6, move=lambda q: (0, 60 * float(ease((q - st0[6]) / 1.1)) + 195 * float(ease((q - g['two'] + .75) / .6)), 0, 1)); add(6, envelope(), 540, 1050, -1, d=.02, lift=2.2); add(6, flap(), 540, 948, -1, d=.025, t=g['two'] - .1, how='down', lift=1.4); add(6, seal(), 545, 1090, 0, d=.04, t=g['two'] + .3, lift=1.6)
    add(6, strip('A secret', 170, WHITE, INK), 400, 260, -4, d=.09, t=g['secret'], lift=2.2); add(6, strip('between two', 128, GOLD, INK), 620, 450, 2, d=.11, t=g['two'] - .3, lift=2.2); add(6, strip('You', 130, CLAY, WHITE), 230, 1350, -4, d=.12, t=g['you'], lift=2.4); add(6, strip('the One who made you', 78), 600, 1475, 1, d=.12, t=g['made'], lift=2.4)
    # 8. the end
    add(7, torn(900, 1240, SAGE, 1.4, 12), 540, 830, -3, d=-.10); add(7, torn(800, 1060, WHITE, 1.1, 12), 540, 830, 1.5, d=-.03, lift=2); add(7, strip('What would', 128, GOLD, INK), 420, 470, -4, d=.08, t=g['end'], lift=2); add(7, strip('you ask?', 176, CLAY, WHITE), 580, 660, 3, d=.10, t=g['end'] + .35, lift=2.4)
    im = cv2.imread(str(H / 'cut/logo.png'), -1).astype(np.float32) / 255; im = cv2.resize(im[..., [2, 1, 0, 3]], None, fx=430 / im.shape[1], fy=430 / im.shape[1], interpolation=cv2.INTER_AREA); add(7, im, 540, 1080, 0, t=g['end'] + .8, how='drop', lift=.02)
    return L
def V_ink(s, size, col=INK): m = np.pad(ink_text(s, FT(size, 600, 90)), 8); return np.dstack([np.full((*m.shape, 3), 1, np.float32) * np.array(col, np.float32), m]).astype(np.float32)
st0 = [0.15] + [c + .25 for c in T['cuts']]
if __name__ == '__main__': F.L = build()
def cam(t):
    x, y, z, r = V.cam(t); return x, y, z, r
V.T = T; F.cam = cam
if __name__ == '__main__': F.main()
