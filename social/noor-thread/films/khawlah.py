"""The Thread: Khawlah. Linen dipped in dusk, rose at the foot and night at the top. One short black line cuts a house in two; her rose thread knocks at another door, and what nobody else hears goes straight up the cloth, past the evening. The answer is sewn in gold from the very place where her thread ends, and comes down to mend the house."""
from thread import *
import json
VF, VT = .55, 13.25  # the part of the recording that is heard: 58:1 up to the pause mark, where the reciter breathes
T = Talk('thread-khawlah', [3, 4, 2, 2, 1, 3, 3, 3], hold={0: .5, 1: .5, 2: .5, 3: .5, 4: VT - VF + 2.6, 5: .7, 6: .8, 7: .6}); TOTAL = round(T.end + 6.0, 2); B = T.B + [T.end]; V0 = T.L[11][1] + .7; V1 = V0 + VT - VF
class Dusk(Work):
    def begin(s):  # the cloth was dyed: rose at the foot, deep night at the top
        super().begin(); h, a = s.h - 2 * M, s.w - 2 * M; q = np.linspace(0, 1, h); K = np.array([hexa(c) for c in ('#1c1836', '#241d44', '#3a2a5a', '#5d3d6b', '#7d4f74', '#6a4266')]); c = np.stack([np.interp(q, [0, .30, .47, .60, .73, 1.], K[:, i]) for i in range(3)], 1) / hexa(s.col); R = s.C[M:M + h, M:M + a]; R[:] = np.clip(R * c[:, None].astype(f32), 0, 255).astype(np.uint8); s.bare = s.C.copy(); return s
w = work = Dusk(3400, 7000, '#8a5a7e', 'linen', 'dark_wood', (.50, .42, .46), '#c3a4c4', '#4d3560', .16)
ROSE, ROSE2, LAMP, GOLD, CREAM, PLUM, BLACK, WALL, WALL2, WALL3, SAND, SAND2, WOOD, WOOD2 = '#ea7f96', '#c95d7b', '#ffd06a', '#f3c14d', '#f8eadf', '#33203f', '#15101a', '#cf968c', '#b0757a', '#8a5a66', '#dcb48f', '#b98a6c', '#7a4a3c', '#55303a'; rn = np.random.default_rng(58); GR = 4560
# ---- the two houses
def bx(p, x, y, a, h, col, blend=None, ang=0., th=7., most=70, edge=True, t=(0, 1)): p.fill(rect(a, h), (x - 4, y - 4), col, *t, ang, th, most, edge=edge, blend=blend)
def poly(p, P, col, blend=None, ang=0., th=6.4, edge=True, t=(0, 1)): P = np.array(P, float); o = P.min(0); p.fill(Shape(*(P.max(0) - o)).poly(P - o, False).m, o - 4, col, *t, ang, th, 60, edge=edge, blend=blend)
Wa, Ha = 960, 940; hm = Shape(Wa, Ha).poly([(60, 210), (520, 210), (520, 36), (880, 36), (880, 210), (900, 210), (900, 850), (640, 850), (640, 900), (300, 900), (300, 850), (60, 850)], False).m
def hers(p):  # a house of mud brick with a room on its roof and a lamp in the window
    bx(p, 520, 36, 360, 176, WALL2, WALL3); bx(p, 60, 210, 840, 640, WALL, WALL2, 0, 7.4, 84)
    for y in range(262, 850, 62): p.row([(74 + (y % 3) * 9, y), (890, y + 3)], WALL2, 0, 1, 40, 34, 5)
    for a, b, y in ((52, 908, 212), (512, 888, 38)): p.row([(a, y), (b, y)], WALL3, 0, 1, 34, -10, 22); p.row([(a, y - 14), (b, y - 14)], '#e3b0a2', 0, 1, 34, -10, 11)
    for x in range(120, 880, 84): p.knots([(x, 252)], WOOD2, 0, 1, 26)
    bx(p, 640, 96, 84, 116, PLUM, None, 1.571, 6); d = archway(190, 330); p.fill(cv2.dilate(np.pad(d, 26), np.ones((37, 37))), (385 - 26, 520 - 26), '#e3b0a2', 0, 1, 0, 6.6, 44, blend=WALL2); p.fill(d, (385, 520), WOOD, 0, 1, 1.571, 6.4, 70, blend=WOOD2); [p.row([(x, 560), (x, 846)], WOOD2, 0, 1, 26, -6, 6) for x in (432, 480, 528)]; p.knots([(548, 700)], GOLD, 0, 1, 24)
    bx(p, 690, 440, 146, 180, '#e3b0a2', None, 0, 7); bx(p, 706, 456, 114, 148, LAMP, '#ffb24e', 0, 6.4, 90); [p.row(q, WOOD, 0, 1, 20, -6, 9) for q in ([(744, 456), (744, 604)], [(782, 456), (782, 604)], [(706, 505), (820, 505)], [(706, 555), (820, 555)])]; bx(p, 160, 460, 96, 130, PLUM, None, 1.571, 6); bx(p, 300, 852, 340, 48, '#a9767c', WALL3, 0, 7)
HOUSE = piece(hm, WALL, hers, 'linen', .5); ox, oy = 340, GR - 850; CR = np.array([(474, 200), (506, 280), (452, 372), (498, 462), (462, 556), (506, 650), (460, 742), (498, 826), (470, 912)], float); yy_ = np.arange(HOUSE[1].shape[0]); xc = np.interp(yy_ - 4, CR[:, 1], CR[:, 0]) + 4 + 3 * np.sin(yy_ / 5.); LEFT = (np.arange(HOUSE[1].shape[1])[None] < xc[:, None]).astype(f32); HL, HR = [HOUSE[0], HOUSE[1] * LEFT], [HOUSE[0], HOUSE[1] * (1 - LEFT)]
cut0, cut1 = -.75, T(0, .92); un0, un1 = T(12, .45), T(13, .25); mend = T(13, .15); TE = np.array([np.interp(np.arange(196, 922, 25), CR[:, 1], CR[:, 0]), np.arange(196, 922, 25)]).T
def gap(t): return go((t - cut0 - .5) / (cut1 - cut0)) * .8 + .55 * go((t - T(2) + .1) / 1.3) - 1.35 * go((t - mend) / 1.5)
def hers_now(t):
    g = gap(t)
    if t < cut0 + .5: w.put(HOUSE, ox, oy, about=(0, 0), lift=1.6)
    else: w.put(HL, ox + 60 - 26 * g, oy + 850, 1, -.040 * g, 1.6 + g, about=(64, 854)); w.put(HR, ox + 900 + 26 * g, oy + 850, 1, .040 * g, 1.6 + g, about=(904, 854))
    n = len(TE); b = w.box(ox + M + 330, oy + M + 150, ox + M + 650, oy + M + 960); a0, a1 = int(n * np.clip((t - cut0) / (cut1 - cut0), 0, 1)), int(n * np.clip((t - un0) / (un1 - un0), 0, 1)); k = 24 + 20 * max(0, g); q = hexa(BLACK)
    for i in range(0, a0): # the black line: a row of teeth across the crack; taken out again from the step up to the roof
        if n - 1 - i < a1: continue
        x, y = TE[i] + [ox + M, oy + M]; s_ = 1 if i % 2 else -1; w.one([x - s_ * k, y - 6, x + s_ * k, y + 20, 15, *q, 1.8])
    m = int((n - 1) * np.clip((t - mend - 1.1) / 1.6, 0, 1))
    for i in range(n - 1, n - 1 - m, -1): x, y = TE[i] + [ox + M, oy + M]; w.one([x - 17, y - 7, x + 17, y + 7, 9, *hexa(GOLD), 1.6])  # and sewn together in gold
w.move(hers_now, -9, 1e9, False); lampf = lambda t: (1 - .62 * go((t - T(1)) / 2.4) * (1 - go((t - mend - .4) / 1.4))) * (1 + .05 * np.sin(t * 7.3) + .03 * np.sin(t * 12.1)); w.lamp(ox + 763, oy + 530, 330, lambda t: 1.0 * lampf(t), '#ffb45c'); w.lamp(ox + 763, oy + 530, 900, lambda t: .30 * lampf(t), '#ff9c68')
for y, c, L in ((GR + 6, PLUM, 60), (GR + 34, '#8f5f7c', 46), (GR + 76, '#54365a', 40)): w.row([(60, y), (900, y + 8), (1700, y - 4), (3340, y + 6)], c, -8, -7, L, 6 if y > GR + 10 else -10, 12)
n0, m0 = w.now(), len(w.marks); w.words(T, 0, (ox + 480, 3270), 104, CREAM, t0=-1.6, t1=1.9, col2=ROSE, wide=940); n1 = w.now(); del w.marks[m0:]; w.unpick(n0, n1, T(4), T(4) + 1.6); CLEAN = {}
def smooth(z, ta, tb): w.at(ta, lambda: CLEAN.__setitem__(ta, w.C[z].copy())); w.at(tb, lambda: (w.C.__setitem__(z, CLEAN[ta]), w.bare.__setitem__(z, CLEAN[ta])))  # the cloth closes over pulled stitches while nobody looks
smooth(np.s_[M + 3130:M + 3700, M + 370:M + 1290], -1.7, T(7))
# the other door: palm beams and palm leaves on the roof, one wooden door on the left
Wb, Hb = 1250, 640; bxo, byo = 1970, GR - Hb; fm = rect(Wb, Hb)
def front(p):
    bx(p, 0, 0, Wb, Hb, SAND, SAND2, 0, 7.4, 90)
    for y in range(96, 640, 68): p.row([(20 + (y % 5) * 9, y), (Wb - 14, y - 3)], SAND2, 0, 1, 44, 40, 5)
    for x in range(60, Wb, 98): p.knots([(x, 52)], WOOD, 0, 1, 34)
    bx(p, 66, 224, 210, 416, '#c69a78', None, 0, 7); bx(p, 84, 244, 174, 396, WOOD, WOOD2, 1.571, 6.8, 80); [p.row([(x, 250), (x, 634)], WOOD2, 0, 1, 26, -6, 6) for x in (126, 170, 214)]; [p.row([(90, y), (252, y)], '#96624c', 0, 1, 30, -8, 13) for y in (300, 560)]; p.knots([(234, 440)], GOLD, 0, 1, 26)
    for x in (520, 900): bx(p, x, 250, 120, 120, '#c69a78', None, 0, 6.6); bx(p, x + 14, 264, 92, 92, PLUM, None, 1.571, 6)
def room(p):  # inside: a lamp and a mat, and a curtain down the middle
    bx(p, 0, 540, Wb, 100, '#a8705c', '#8a5650', 0, 7.4, 90); [p.row([(14, y), (Wb - 14, y)], '#d9a184', 0, 1, 24, 14, 6) for y in (566, 604)]; bx(p, 0, 0, 26, Hb, SAND2, None, 1.571, 7); bx(p, Wb - 26, 0, 26, Hb, SAND2, None, 1.571, 7); bx(p, 0, 0, Wb, 30, WOOD, WOOD2, 0, 7)
    p.row([(540, 58), (740, 58)], WOOD, 0, 1, 26, -8, 16)
    for i, x in enumerate(range(556, 728, 14)): p.row([(x, 66), (x + 5 * np.sin(i), 330), (x + 9 * np.sin(i * 1.7), 598)], ('#7d3f66', '#94517a', '#5d2f55')[i % 3], 0, 1, 40, -12, 17)
    [p.row([(552, y), (734, y + 3)], '#e7a5b2', 0, 1, 14, 8, 6) for y in (548, 566)]
    bx(p, 446, 470, 60, 74, WOOD, WOOD2, 1.571, 6); poly(p, [(436, 440), (516, 440), (500, 474), (452, 474)], '#d08a4e', '#9a5a38'); p.fill(Shape(30, 44).poly([(15, 2), (27, 26), (15, 42), (4, 26)]).m, (457, 394), '#fff0a8', 0, 1, 1.571, 5, 40)
    poly(p, [(1040, 470), (1130, 440), (1190, 480), (1180, 560), (1050, 560)], '#a8597a', '#7c3f62', .3); p.row([(1052, 488), (1176, 492)], '#e7a5b2', 0, 1, 12, 7, 5)
FRONT, ROOM = piece(fm, SAND, front, 'linen', .5), piece(fm, '#e9c6a6', room, 'wool', .3); IN = [np.zeros((*fm.shape, 3), f32)]; at_ = np.s_[byo + M:byo + M + fm.shape[0], bxo + M:bxo + M + fm.shape[1]]
def lay(): w.put(ROOM, bxo, byo, about=(0, 0), lift=1.); IN[0][:] = w.C[at_]; w.bare[at_] = w.C[at_]; w.put(FRONT, bxo, byo, about=(0, 0), lift=1.6)
w.at(-6.5, lay); [w.add([[x + rn.normal(0, 4), byo - 62 + 26 * j + rn.normal(0, 6), x + rn.normal(0, 9), byo - 14 + 26 * j + rn.normal(0, 7), 10, *(hexa(('#a89a58', '#8c8a4c', '#c2ae6c', '#747a44')[int(rn.integers(4))]) * (1.08 - .14 * j)), 1.5] for x in np.arange(bxo - 34, bxo + Wb + 36, 8.5)], -6 + j * .2, -5.8 + j * .2) for j in (2, 1, 0)]; w.row([(bxo - 34, byo - 66), (bxo + Wb + 34, byo - 66)], WOOD, -5, -4.8, 34, -10, 16)
# ---- 1 her thread leaves the broken house, crosses the lane and knocks
dx = bxo + 171; w.trail([(ox + 482, GR + 22), (ox + 640, GR + 62), (1240, GR + 58), (1620, GR + 40), (dx - 90, GR + 56), (dx, GR + 18)], ROSE, T(3) - .2, T(3, .95), 15)
w.text('Khawlah', (1612, 4150), 116, ROSE, T(3, .4), T(4, .2)); w.text('خولة', (1612, 4300), 122, CREAM, T(3, .8), T(4, .4), ar=True); w.text('رضي الله عنها', (1612, 4405), 60, CREAM, T(4, .3), T(4, .8), ar=True)
kn = np.r_[T(4, .1) + .22 * np.arange(3), T(5, .15) + .22 * np.arange(3), T(6, .05) + (T(6, .95) - T(6, .05)) * np.linspace(0, 1, 8)]
for i, t in enumerate(kn): y = byo + 470 - 17 * i; w.row([(dx - 46 + 10 * (i % 2), y), (dx + 4 + 10 * (i % 2), y - 3)], (ROSE, '#f7a6b4')[i % 2], t, t + .07, 60, 0, 12)
def ring(t):  # the wood answers every knock
    i = int(np.searchsorted(kn, t)) - 1
    if i >= 0 and t - kn[i] < .5:
        u = (t - kn[i]) / .5
        for s_ in (-1, 1):
            for a in (-.55, 0, .55): e = np.array([s_ * np.cos(a), np.sin(a)]); c = np.array([dx, byo + 410]) + e * [118, 150]; w.strand(np.array([c + e * 60 * u, c + e * (60 * u + 46 * (1 - u) + 4)]), 9 * (1 - u) + 1, '#ffe3d6', 1, False)
w.move(ring, T(4), T(7) - .3, False)
# ---- 2 the wall lifts like a lid; on one side of the curtain every word, on the other only some
op = T(7) - .35; G = w.lift_off(fm, (bxo, byo), op, IN); w.move(lambda t: w.put(G, bxo + Wb / 2, byo + 4, about=(Wb / 2, 4), lift=2 + 10 * go((t - op) / 1.), squash=(1 + .10 * go((t - op) / 1.), max(.02, np.cos(1.571 * go((t - op) / 1.)))), light=1 - .35 * go((t - op) / 1.)), op, op + 1., False)
lf = lambda t: .46 * go((t - op - .3) / .8) * (1 - .5 * go((t - T(10)) / 2)) * (1 + .05 * np.sin(t * 8.1)); w.lamp(bxo + 476, GR - 226, 420, lf, '#ffbe70')
def said(cx, t0, t1, lost=()):
    f = lettering(82); y, k = byo + 168, 0; R = []
    for l in ('He used', 'up my', 'youth'):
        x = cx - f.getlength(l) / 2
        for q in l.split(): a = w.now(); w.text(q, (x, y), 82, '#5a2347', t0 + (t1 - t0) * k / 5, t0 + (t1 - t0) * (k + 1) / 5, anchor='l'); R.append((a, w.now())); x += f.getlength(q + ' '); k += 1
        y += 94
    [w.unpick(*R[i], *lost[1:]) for i in (lost[0] if lost else ())]
said(bxo + 318, op + .8, T(7, .95)); said(bxo + 985, T(8) - .1, T(8, .4), ((1, 3), T(8, .45), T(8, .95)))
# ---- 3 it stops going sideways, turns, and goes straight up, past the roof, past the evening
UP = 1010; w.trail([(dx, GR + 18), (dx - 64, GR - 30), (dx - 80, GR - 160), (dx - 80, 3400), (dx - 80, 2200), (dx - 80, UP)], ROSE, T.L[8][1] - .3, T(10, .55), 15); X0 = dx - 80; n0, m0 = w.now(), len(w.marks); w.words(T, 9, (X0 - 545, 3190), 118, CREAM, col2=ROSE, wide=860, t0=T(9) - .15, t1=T(9, .72)); del w.marks[m0:]; w.unpick(n0, w.now(), V0 + 2, V0 + 6); smooth(np.s_[M + 3060:M + 3810, M + 1080:M + 1960], T(9) - .2, V1)
for _ in range(150):
    x, y = rn.uniform(60, 3340), 60 + 3300 * rn.uniform(0, 1) ** 1.25
    if abs(x - X0) > 90 and not (560 < x < 2250 and 640 < y < 1800) and not (300 < x < 1980 and y > 2960) and not (1240 < x < 1940 and 1840 < y < 2760): w.knots([(x, y)], ('#cfc6e6', '#fff6e4', '#a79cc9')[int(rn.integers(3))], -7, -6.9, rn.uniform(7, 13))
# ---- 4 the verse, in gold, from the place where her thread ends, word after word as it is recited
AY = 'قَدْ سَمِعَ ٱللَّهُ قَوْلَ ٱلَّتِى تُجَٰدِلُكَ|فِى زَوْجِهَا وَتَشْتَكِىٓ إِلَى ٱللَّهِ|وَٱللَّهُ يَسْمَعُ تَحَاوُرَكُمَآ'; TR = ['Certainly has Allah heard the speech', 'of the one who argues with you,', '[O Muhammad], concerning her husband', 'and directs her complaint to Allah.', 'And Allah hears your dialogue', "Qur'an 58:1"]
WT = [q[0] for q in json.load(open(H / '../noor-voices/heard/058001.json'))][:14] if (H / '../noor-voices/heard/058001.json').exists() else [.55, .8, 1.34, 1.7, 2.72, 3.14, 4.38, 4.7, 5.58, 8.44, 8.84, 9.4, 10.32, 11.22]
def verse(txt, xr, y, size, pitch, col, times, th=4.6):
    """sews a verse, each word when the reciter says it; xr: its right edge"""
    f = lettering(size, True); kw = dict(direction='rtl', language='ar'); k = 0
    for l in txt.split('|'):
        W_ = l.split(); L_ = f.getlength(l, **kw); a = w.now(); w.text(l, (xr - L_ / 2, y), size, col, 0, 1, ar=True, w=th); it = w.items[a:]; del w.items[a:]; X = [xr - f.getlength(' '.join(W_[:i]), **kw) if i else xr + 60 for i in range(len(W_))] + [-1e9]
        for i in range(len(W_)):
            t0 = times[k]; t1 = min(times[k + 1] if k + 1 < len(times) else t0 + 1.2, t0 + 1.5) - .04; k += 1
            for j, (_, _, q, s_) in enumerate(it):
                c = (q[:, 0] + q[:, 2]) / 2; q = q[(c <= X[i]) & (c > X[i + 1])]
                if len(q): w.items.append((t0 + .10 * (j > 0), t1, q, s_))
        y += pitch
verse(AY, X0 - 60, UP + 70, 136, 236, GOLD, [V0 + q - VF for q in WT])
# ---- 5 the answer comes down to the first house, and the black line is taken out
dn = V1 + 1.15; w.trail([(X0 - 1180, UP + 600), (560, 2060), (470, 2700), (640, 3300), (ox + 474, oy + 196)], GOLD, dn, un0 + .1, 15)
LO = [(296 + 122 * (i % 10), 5178 + 108 * (i // 10)) for i in range(60)]; LO = [q for r in range(6) for q in (LO[r * 10:r * 10 + 10] if r % 2 == 0 else LO[r * 10:r * 10 + 10][::-1])]; l0, l1 = T(14) - .15, T.L[14][1] + .35
w.trail([(ox + 474, GR + 60), (330, 4740), (216, 4960), (236, 5150)], BLACK, un1 - .3, l0 + .1, 12, False)
for i, (x, y) in enumerate(LO):  # bread for sixty: long loaves, three cuts across each
    t = l0 + (l1 - l0) * i / 60; a = -.32 + .1 * np.sin(i * 2.3); m = disc(55, 35, a); c, d = np.cos(a), np.sin(a); w.fill(m, (x - 59, y - 59), '#a9622b', t, t + .16, a + 1.571, 6.2, 60); w.fill(disc(43, 24, a), (x - 47, y - 50), '#ffce86', t + .1, t + .22, a + 1.571, 6.2, 60, edge=False, blend='#e6a257')
    for k in (-20, 0, 20): w.row([(x + c * (k - 8) - d * -15, y - 3 + d * (k - 8) + c * -15), (x + c * (k + 8) - d * 13, y - 3 + d * (k + 8) + c * 13)], '#fbe6b8', t + .2, t + .26, 32, 0, 7)
# ---- 6 one basket of dates, and hers beside it
bw, bh = 560, 470; by = 5190
def weave(p):
    m = Shape(bw, bh).poly([(26, 120), (534, 120), (500, 330), (440, 452), (120, 452), (60, 330)]).m; p.fill(m, (0, 0), '#d7a057', 0, 1, 0, 8, 60, blend='#a3692f')
    for j, y in enumerate(range(150, 450, 34)):
        for i, x in enumerate(range(20, 540, 52)):
            x += 26 * (j % 2)
            if m[min(y + 14, bh), min(x + 6, bw - 1)] > 127 and m[min(y + 14, bh), min(x + 30, bw - 1)] > 127: [p.row([(x + o, y + 1), (x + o, y + 31)], ('#8d5727', '#b57c3c')[(i + j) % 2], 0, 1, 34, 0, 9) for o in (0, 10, 20)]
    p.row([(22, 122), (280, 158), (538, 122)], '#8d5727', 0, 1, 26, -8, 24); p.row([(22, 116), (280, 150), (538, 116)], '#e9bd74', 0, 1, 26, -8, 12)
FR = piece(np.maximum(Shape(bw, bh).poly([(26, 116), (150, 146), (280, 154), (410, 146), (534, 116), (500, 330), (440, 452), (120, 452), (60, 330)], False).m, Shape(bw, bh).line([(22, 122), (150, 150), (280, 158), (410, 150), (538, 122)], 24).m), '#a3692f', weave, 'linen', .6); BK = piece(Shape(bw, bh).oval(280, 118, 258, 52).m, '#5b3620', lambda p: p.row([(24 + 256 * (1 - np.cos(a)), 118 - 50 * np.sin(a)) for a in np.linspace(0, 3.14, 40)], '#c98f49', 0, 1, 24, -8, 18), 'felt', 1.)
dm = disc(33, 21); DA = [piece(dm, c, lambda p, c=c, d=d: (p.fill(dm, (0, 0), c, 0, 1, .1, 5, 60, blend=d, edge=False), p.row([(16, 25), (42, 25)], '#d98a5c', 0, 1, 28, 0, 5)), 'silk', 1.2) for c, d in (('#8a3a24', '#5a1f18'), ('#a34a2a', '#6b2a1c'), ('#742a20', '#4a1814'))]
def heap(n, seed): r = np.random.default_rng(seed); return sorted([((280 + 215 * u * (1 - .30 * k), 128 - 40 * k + 14 * abs(u) + r.uniform(-7, 7)), r.uniform(-.6, .6), int(r.integers(3))) for k in range(4) for u in np.linspace(-1, 1, max(3, 9 - 2 * k)) + r.uniform(-.05, .05, max(3, 9 - 2 * k))], key=lambda q: q[0][1])[:n]
H1, H2 = heap(24, 3), heap(24, 9); X1, X2 = 1640, 2330; b1, b2 = T(15) - .5, T(17, .05)
def basket(t, x, H_, fall, y=by):
    w.put(BK, x, y, about=(0, 0), lift=.6)
    for i, (p, a, c) in enumerate(H_):
        u = min(1, max(0, t - fall - .055 * i) / .42) if fall else 1
        if u > 0: w.put(DA[c], x + p[0], y + p[1] - 620 * (1 - u * u), 1, a + 2 * (1 - u), .8 + 8 * (1 - u))
    w.put(FR, x, y, about=(0, 0), lift=1.6)
def first(t): u = go((t - b1) / .7); w.put(FR, X1 - 300 * (1 - u), by, about=(0, 0), lift=2 + 6 * (1 - u)) if u < 1 else basket(t, X1, H1, T(16) - .1)
def second(t): u = go((t - b2) / 1.5); x = X2 + 1150 * (1 - u); basket(t, x, H2, 0); w.strand(curve([(X1 + 545, by + 124), ((X1 + 545 + x) / 2, by + 150 - 40 * (1 - u)), (x + 16, by + 122)]), 15, ROSE, 2)
w.move(first, b1, 1e9, False); w.move(second, b2, 1e9, False)
tie = b2 + 1.5; mx = (X1 + X2 + bw) / 2 - 2; [w.trail(P, ROSE, tie + .28 * i, tie + .28 * i + .4, 14, False) for i, P in enumerate(([(mx, by + 146), (mx - 60, by + 60), (mx - 128, by + 74), (mx - 96, by + 142), (mx, by + 146)], [(mx, by + 146), (mx + 60, by + 60), (mx + 128, by + 74), (mx + 96, by + 142), (mx, by + 146)], [(mx, by + 146), (mx - 30, by + 200), (mx - 62, by + 244)], [(mx, by + 146), (mx + 26, by + 204), (mx + 58, by + 240)]))]; w.knots([(mx, by + 146)], '#f7a6b4', tie + 1.1, tie + 1.15, 40)
# ---- 7 night: her window, one rose thread out of the picture; other windows, each with its own
XA = ox + 763; w.trail([(XA, oy + 440), (XA, 3300), (XA, 2300), (XA, 1640)], ROSE, T(18) - .2, T(19) + .3, 14); r = np.random.default_rng(21); TOWN = [(200, 3560, 1.), (1400, 3560, 1.), (1790, 3600, 1.), (2330, 3600, 1.), (2700, 3560, 1.), (3080, 3610, 1.), (330, 3080, .82), (1430, 3110, .82), (1740, 3070, .82), (2290, 3130, .82), (2610, 3070, .82), (2960, 3130, .82)]; tw = T(19, .2)
for i in range(3): w.row([(40, 3640 - 520 * i), (800, 3622 - 520 * i), (1700, 3650 - 520 * i), (2500, 3628 - 520 * i), (3340, 3650 - 520 * i)], '#54365a', T(18) + .1 * i, T(18, .8) + .1 * i, 40, 12, 8) if i < 2 else None
for i, (x, y, k) in enumerate(TOWN):
    y = np.interp(x, [40, 800, 1700, 2500, 3340], np.array([3640, 3622, 3650, 3628, 3650]) - (520 if y < 3300 else 0)) - 4  # they stand on their street
    t = T(18, .1) + .1 * i; a, h = 230 * k * r.uniform(.9, 1.15), 190 * k * r.uniform(.9, 1.2); bx(w, x - a / 2, y - h, a, h, '#4b3059', '#3a254b', 0, 7, 70, True, (t, t + .5)); w.row([(x - a / 2 - 8, y - h), (x + a / 2 + 8, y - h)], '#7a5480', t + .4, t + .5, 28, -9, 12); s_ = 1 if i % 2 else -1; wx, wy = x + s_ * a * .22, y - h * .58; tt = tw + (T.L[20][1] - tw) * ((i * 7) % 12) / 12 * .8; bx(w, wx - 24 * k, wy - 30 * k, 48 * k, 60 * k, LAMP, '#ffae4a', 0, 6, 60, True, (tt, tt + .15)); bx(w, x - s_ * a * .22 - 24 * k, y - 84 * k, 48 * k, 84 * k, '#2c1b3a', None, 1.571, 6, 60, True, (t + .4, t + .5))
    w.lamp(wx, wy, 150 * k, (lambda tt, i: lambda t: .9 * go((t - tt) / .4) * (1 + .06 * np.sin(t * 6 + i)))(tt, i), '#ffb45c'); tx = wx + r.uniform(-20, 20); up = (wy - r.uniform(150, 330) if 1250 < x < 1950 else 1640); w.trail([(wx, wy - 34 * k), (tx, wy + (up - wy) * .4), (tx + r.uniform(-14, 14), wy + (up - wy) * .7), (tx, up)], ('#e9c37a', '#b9a5dd', '#f0a9b0', '#8fb7c9', '#f4e6d2')[i % 5], tt + .15, tt + 2.6, 9, False)
yy2 = w.words(T, 19, (1586, 2010), 128, CREAM, col2=ROSE, wide=680, k=1.1, t0=T(19) - .05, t1=T(19) + 1.2); w.words(T, 20, (1586, yy2 + 200), 92, CREAM, col2=ROSE, wide=620, k=1.1, t0=T(20) - .05, t1=T(20) + 1.6)
f_ = lambda y, ac: y + (960 - 1408) * ac / W  # where the camera looks, so that the printed line lies on empty cloth at y
CAM = [(0, ox + 500, 4160, 1240, .10, .02), (T(1), ox + 480, 4150, 1300, .10, .01), (T.L[2][1], ox + 480, 4170, 1340, .09, 0), (T(3, .7), 1580, 4240, 1400, .10, 0), (T(4, .5), dx - 330, 4240, 1300, .10, 0), (T(5, .5), dx - 260, 4240, 1240, .10, 0), (T.L[6][1], dx - 230, 4240, 1200, .10, 0), (T(7, .45), bxo + 610, 4270, 1500, .08, 0), (T.L[8][1] - .1, bxo + 625, 4270, 1460, .08, 0), (T(9, .12), X0 - 370, 3800, 1720, .09, 0), (T(9, .62), X0 - 420, 3300, 1660, .08, 0), (T(10), X0 - 540, 2080, 1640, .05, 0), (T(10, .5), X0 - 580, 1700, 1660, .05, 0), (T.L[10][1] + .4, X0 - 590, 1500, 1700, .04, 0), (V1 + .7, X0 - 590, 1500, 1660, .04, 0),
    (dn + .7, 760, 2000, 1500, .06, 0), (un0, 740, 4190, 1340, .10, 0), (T(13), 716, 4170, 1300, .10, 0), (T.L[13][1], 716, 4170, 1270, .10, 0), (T(14, .4), 1085, 5180, 1700, .08, 0), (l1 + .1, 1085, 5180, 1690, .08, 0), (T(15, .5), 1940, 5190, 1410, .10, 0), (T(16), 1940, 5190, 1400, .10, 0), (T.L[16][1], 1940, 5188, 1395, .10, 0), (T(17, .45), 2215, 5080, 1850, .08, 0), (T.L[17][1] - .35, 2215, 5080, 1850, .08, 0), (T.L[18][0] + .05, 1092, 4120, 1740, .08, 0), (T.L[18][1] - .1, 1092, 4120, 1750, .08, 0), (T(19, .9), 1520, 2760, 1840, .05, 0), (T(20, .9), 1600, 3100, 2240, .03, 0), (T.end + 2.0, 1755, 4275, 2950, .02, 0), (TOTAL, 1755, 4275, 2970, .02, 0)]
def over(img, t):
    e = min(go((t - V0 - .3) / .8), go((V1 + .55 - t) / .5))
    if e > 0: k = Image.new('L', (W, 420)); d = ImageDraw.Draw(k); [d.text((464, 36 + 57 * i + 18 * (i == 5)), l, font=lettering(40 if i < 5 else 33, weight=560), fill=255 if i < 5 else 200, anchor='mm') for i, l in enumerate(TR)]; m = np.array(k, f32)[..., None] / 255 * e; img[1150:1570] = img[1150:1570] * (1 - m) + hexa(CREAM) * m
    return ending(subtitle(img, t, T, CREAM, t1=TOTAL - 2.7), t, TOTAL - 2.6)
if __name__ != '__main__' and 'frames' in sys.argv: print('voice:', ' '.join(f'{a} {round(b * 1000)}' for a, b in T.clips), f'| verse {V0:.2f} to {V1:.2f} hudhaify-058001.mp3 from {VF} for {VT - VF:.2f} | seconds {TOTAL}')
