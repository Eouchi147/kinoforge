"""how-bow: how to bow in prayer. Sahih al-Bukhari 757 (pray again, three times; bow until you are at rest; then stand up straight),
828 (hands on the knees, the back straight), Sahih Muslim 498 (the head neither raised nor lowered), 772 (what is said)."""
import numpy as np, cv2
from PIL import Image
from manual import *
Z0 = -.8187; EL = 9
def cl(x, a, b): return float(np.clip((x - a) / (b - a), 0, 1))
def head(p, n, en, ar, src, size=96):
    y = 250
    if n: p.disc((140, y + 38), 62, GOLD, str(n), INK, 84); p.text(en, (236, y), size, lead=1.02)
    else: p.text(en, (84, y), size, lead=1.0)
    k = en.count('|') + 1; p.text(ar, (W - 84, y + k * size * 1.02 + 34), 62, SAGE, 700, True, 'ra', 1.35)
    if src: p.text(src, (84, 172), 34, SAGE, 700)
def back(P, y):
    v = P.shape(P.meshes[1]); m = (np.abs(v[:, 0]) < .04) & (np.abs(v[:, 1] - y) < .035); return v[m, 2].max()
def ghost(p, P, view, col, a=.5): p.person(P, view); return p.press(4, 0, only=col, alpha=a, k=view.k)
def glass(p, view, at, s=1., tilt=0., level=.62):
    """a glass of water; tilt: how far the water leans, in degrees"""
    k = view.k * s; x, y, _ = view(np.array([at], float))[0]; h, rt, rb = .115 * k, .036 * k, .028 * k; e = np.sin(view.el); t = np.linspace(0, 2 * np.pi, 48); w = max(2.6, .0045 * k)
    ry = rb + (rt - rb) * level; lean = np.tan(np.radians(tilt)); X = np.cos(t) * ry; top = np.stack([x + X, y - h * level - X * lean + np.sin(t) * ry * e], 1); low = np.stack([x + np.cos(t) * rb * .93, y - .006 * k + np.sin(t) * rb * e], 1)
    side = np.array([[x - ry * .97, y - h * level + ry * lean], [x - rb * .93, y - .006 * k], [x + rb * .93, y - .006 * k], [x + ry * .97, y - h * level - ry * lean]]); m = np.zeros((HT * SS, W * SS), np.uint8); q = lambda a: np.int32(a * SS * 8)
    body = np.array([[x - rt, y - h], [x - rb, y], [x + rb, y], [x + rt, y - h]]); cv2.fillPoly(m, [q(body)], 255, cv2.LINE_AA, 3); p.stamp(m, WHITE, alpha=.72); m[:] = 0; cv2.fillPoly(m, [q(side)], 255, cv2.LINE_AA, 3); cv2.fillPoly(m, [q(top)], 255, cv2.LINE_AA, 3); cv2.fillPoly(m, [q(low)], 255, cv2.LINE_AA, 3); p.stamp(m, SEA)
    p.line(np.vstack([top, top[:1]]), w * .7); rim = np.stack([x + np.cos(t) * rt, y - h + np.sin(t) * rt * e], 1); p.line(np.vstack([rim, rim[:1]]), w); p.line(body[[0, 1]], w); p.line(np.stack([x + np.cos(np.pi - t[:25]) * rb, y + np.sin(t[:25]) * rb * e], 1), w); p.line(body[[2, 3]], w); return p
SIDE = View(90, EL, 545, (0, -.06, Z0), (560, 1500))
def too_fast(p, t, P):
    p.text('Are you|bowing|too fast?', (84, 230), 148, wght=900, lead=.98); p.text('هل تركع بسرعة؟', (W - 84, 700), 70, SAGE, 700, True, 'ra'); v = View(90, EL, 440, (0, -.05, Z0), (570, 1610)); carpet(p, v, Z0)
    q = (t + .12) / .62; b = lambda q: float(np.sin(np.pi * (q % 1)) ** 1.3) * (q < 5.2); k = b(q); p.press(k=v.k)
    if 0 < q < 5.2:
        for d, a in ((.26, .22), (.13, .42)): bow(P, .62 * b(q - d), .92, hands=.45 * b(q - d)); ghost(p, P, v, RED, a)
    bow(P, .62 * k, .92, hands=.45 * k); p.person(P, v); p.press(k=v.k)
    x, y = 160, 1190; a = np.radians(np.linspace(-62, 34, 30)); c = np.stack([x + 190 + np.cos(np.pi + a) * 210, y - np.sin(a[::-1]) * -210], 1); down = (q % 1) < .5
    p.line(c if down else c[::-1], 15, RED, 1, head=52)
def again(p, t, P):
    p.text('The Prophet ﷺ|told a man|to pray again.', (84, 240), 100, lead=1.02); p.text('أمر النبي ﷺ رجلًا أن يعيد صلاته', (W - 84, 590), 56, SAGE, 700, True, 'ra'); n = min(int(t / 1.0), 2); f = float(ease(cl(t - n * 1.0, 0, .78))); a = np.radians(np.linspace(-80, 232, 90)); c = np.stack([W / 2 + np.cos(a) * 262, 1070 + np.sin(a) * 262], 1)
    p.line(c, 40, hexa('#E3D8BD')); p.line(c, 40, GOLD if n < 2 else RED, f, head=128 if f > .2 else 0); p.text(str(n + 1), (W / 2, 1082), 330, INK, 900, anchor='mm')
    if t > 2.5: p.text('Three times.', (W / 2, 1440), 92, RED, 900, anchor='ma', alpha=cl(t, 2.5, 2.8))
    p.text('Sahih al-Bukhari 757', (84, 172), 34, SAGE, 700)
def knees(p, t, P):
    head(p, 1, 'Hands on|your knees.', 'ضع يديك على ركبتيك', 'Sahih al-Bukhari 828'); k = cl(t, .1, 1.9); g = float(ease(cl(t, .6, 2.6))); v = View(62 - 26 * g, 12, 520 + 430 * g, (0, -.02 - .05 * g, Z0 + .74 - .19 * g), (540, 1110)); carpet(p, v, Z0); bow(P, k); p.person(P, v); p.press(5.2 + g, 3.3 + g, k=v.k)
    if t > 2.0:
        f = float(ease(cl(t, 2.0, 2.7))); P_ = P.joint('wrist.L'), P.joint('wrist.R')
        for w, s in zip(P_, (1, -1)): x, y, _ = v(w[None])[0]; x += 118 * s; a = np.radians(np.linspace(-70, 28, 24)); p.line(np.stack([x + s * np.cos(a) * 62, y - 20 + np.sin(a) * 118], 1), 13, RED, f, head=44)
def flat_back(p, t, P):
    head(p, 2, 'Back flat.', 'اجعل ظهرك مستويًا', 'Sahih al-Bukhari 828'); v = View(90, EL, 600, (0, -.02, Z0), (560, 1500)); carpet(p, v, Z0); f = float(ease(cl(t, 0, 1.0))); bow(P, 1, .80 + .2 * f); y = .02; top = np.array([0, y, back(P, y)]); q = v(top[None])[0]; p.person(P, v); p.press(k=v.k)
    g = float(ease(cl(t, 1.7, 2.2))); L = float(ease(cl(t, .7, 1.6))); yy = q[1] - 7; p.line([(960, yy), (150, yy)], 7, RED, L, dash=(26, 17))
    if g > 0: C = p.C.copy(); glass(p, v, top + [0, 0, .008], 1.25, 9 * np.sin((t - 1.7) * 9) * np.exp(-(t - 1.7) * 2.6)); p.C = C + (p.C - C) * g  # it stands on the back, and does not fall: that is how flat
    if t > 2.7: p.tick((900, yy - 120), 58, cl(t, 2.7, 3.05))
def level(p, t, P):
    head(p, 3, 'Head level|with your back.', 'ورأسك في مستوى ظهرك', 'Sahih Muslim 498'); v = View(90, EL, 860, (0, -.36, .36), (450, 1040)); carpet(p, v, Z0); up, dn = 46, -52; a = float(ease(cl(t, .2, .8))); b = float(ease(cl(t, 1.4, 2.1))); c = float(ease(cl(t, 2.7, 3.3))); l = up * a * (1 - b) + dn * b * (1 - c)
    for w, q in ((up, b), (dn, c)):
        if q > .25: bow(P, 1, lift=w); P2 = P.meshes; P.meshes = P2[:1]; p.person(P, v); P.meshes = P2; p.press(5, 0, only=RED, alpha=.55 * cl(q, .25, .9), k=v.k)
    bow(P, 1, lift=l); p.person(P, v); p.press(6, 3.8, k=v.k); y = v(np.array([[0, .02, back(P, .02)]]))[0][1] - 8
    if t > .8: p.cross((118, 965), 44, cl(t, .8, 1.1))
    if t > 2.1: p.cross((118, 1270), 44, cl(t, 2.1, 2.4))
    if t > 3.0: p.line([(1010, y), (70, y)], 7, SAGE, float(ease(cl(t, 3.0, 3.6))), dash=(26, 17)); p.tick((880, y - 105), 58, cl(t, 3.5, 3.8))
def still(p, t, P):
    head(p, 4, 'Wait until|you are still.', 'وابقَ حتى تسكن', 'Sahih al-Bukhari 757'); d = np.exp(-t * .95); s = np.sin(t * 7.2) * d; v = View(90, 13, 1500, (0, .06, .50), (540, 1300)); bow(P, 1, 1 + .012 * s); p.person(P, v); p.press(7, 4.4, k=v.k); top = np.array([0, .02, back(P, .02) - .004]); glass(p, v, top, 3.0, 17 * np.sin(t * 7.2 + .7) * d)
    x, y = 880, 860; a = np.radians(np.linspace(-90, 270, 80)); f = cl(t, .2, 3.4); c = np.stack([x + np.cos(a) * 74, y + np.sin(a) * 74], 1); p.line(c, 20, hexa('#E3D8BD')); p.line(c, 20, GOLD, f)
    if f >= 1: p.tick((x, y), 36, cl(t, 3.4, 3.7))
def say(p, t, P):
    p.disc((140, 288), 62, GOLD, '5', INK, 84); p.text('And say:', (236, 250), 96); g = float(ease(cl(t, 0, 4.6))); v = View(74 - 62 * g, 10 + 8 * g, 520, (0, -.12, Z0 + .5), (540, 1330)); carpet(p, v, Z0); bow(P, 1); p.person(P, v); p.press(k=v.k)
    p.text('سُبْحَانَ رَبِّيَ الْعَظِيمِ', (W / 2, 430), 118, INK, ar=True, anchor='ma', fnt='../noor-story/Amiri-Bold.ttf'); p.text('Glory to my Lord, the Most Great.', (W / 2, 672), 58, SAGE, 800, anchor='ma'); p.text('Sahih Muslim 772', (84, 172), 34, SAGE, 700)
def rise(p, t, P):
    head(p, 6, 'Stand up again,|all the way.', 'ثم قم حتى تعتدل', 'Sahih al-Bukhari 757'); v = View(90, EL, 500, (0, -.05, Z0), (580, 1530)); carpet(p, v, Z0); p.press(k=v.k); k = 1 - cl(t, .4, 2.6)
    if k < .97: bow(P, 1); ghost(p, P, v, SAGE, .6 * cl(1 - k, .03, .4))
    bow(P, k); p.person(P, v); p.press(k=v.k); a = np.radians(np.linspace(8, 74, 40)); p.line(np.stack([640 - np.cos(a) * 470, 1230 - np.sin(a) * 470], 1), 15, RED, float(ease(cl(t, .5, 2.6))), head=52)
    if t > 2.8: p.tick((860, 860), 58, cl(t, 2.8, 3.15))
LOGO = np.array(Image.open(H / 'logo.png').convert('RGBA').resize((640, 301), Image.LANCZOS), f32)
def COVER(p):
    m = LOGO[..., 3:] / 255; y, x = 760, (W - 640) // 2; r = np.s_[y:y + 301, x:x + 640]; p.C[r] = p.C[r] * (1 - m) + LOGO[..., :3] * m; p.text('noorcodex.com', (W / 2, 1130), 62, INK, 700, anchor='ma')
STEPS = [(0, too_fast), (3.3, again), (7.2, knees), (11.0, flat_back), (15.2, level), (20.0, still), (24.6, say), (29.4, rise)]; BACK, HOME = 33.2, 1.7
TOTAL = 37.0
