# joints of the figures of 'My Uncle Is a Castle', in the pixels of each cut out figure (see mother-rig.py)
import numpy as np, cv2, os, json
RIG = {
'face': dict(eyes=[(424, 402, 17), (605, 402, 17)], parts=dict(mous=((517, 515), [(517, 542, 185, 66)], 12), brows=((517, 330), [(407, 330, 85, 36), (638, 330, 85, 36)], 14), head=((517, 690), [(517, 340, 330, 380)], 50))),
'boychair': dict(eyes=[(302, 181, 6), (343, 179, 6)], parts=dict(head=((265, 250), [(245, 130, 155, 138)], 20))),
'stick': dict(),
'profile': dict(parts=dict(mous=((235, 440), [(160, 468, 140, 72)], 16), head=((420, 560), [(330, 270, 350, 320)], 60))),
'unclesit': dict(eyes=[(177, 116, 5), (232, 116, 5)], parts=dict(head=((190, 185), [(178, 95, 102, 100)], 16), mous=((203, 158), [(203, 163, 72, 28)], 7))),
'boyshout': dict(parts=dict(head=((110, 185), [(118, 95, 112, 96)], 15))),
'babysit': dict(eyes=[(80, 57, 5), (120, 68, 5)], parts=dict(head=((124, 118), [(124, 62, 78, 64)], 12))),
'boyup': dict(parts=dict(head=((165, 330), [(195, 258, 88, 82)], 14), arm=((95, 240), [(55, 90, 62, 130)], 20))),
'unclebowl': dict(eyes=[(158, 171, 6), (217, 169, 6)], parts=dict(head=((205, 245), [(200, 125, 128, 132)], 20), mous=((197, 208), [(197, 213, 72, 24)], 7))),
'unclefloor': dict(eyes=[(255, 145, 7), (326, 145, 7)], parts=dict(head=((294, 245), [(294, 125, 128, 134)], 20), mous=((286, 186), [(286, 190, 76, 30)], 8))),
'boyfloor': dict(eyes=[(77, 132, 5), (120, 130, 5)], parts=dict(head=((108, 190), [(115, 98, 118, 104)], 14))),
'babypoint': dict(eyes=[(142, 100, 6), (193, 85, 6)], parts=dict(head=((150, 178), [(130, 92, 112, 98)], 18), arm=((212, 165), [(290, 102, 92, 62)], 18))),
'unclekite': dict(eyes=[(400, 138, 6), (452, 142, 6)], parts=dict(head=((400, 262), [(405, 130, 145, 145)], 22))),
'boyfar': dict(eyes=[(79, 123, 5), (123, 131, 5)], parts=dict(head=((150, 182), [(147, 92, 114, 100)], 15))),
'bigface': dict(parts=dict(mous=((515, 470), [(515, 505, 250, 95)], 20), cheekL=((420, 480), [(300, 470, 140, 200)], 45), cheekR=((800, 430), [(770, 440, 160, 190)], 45), chin=((560, 560), [(560, 690, 270, 110)], 45), hand=((1180, 980), [(1090, 690, 215, 290)], 50))),
'boyhands': dict(parts=dict(head=((92, 148), [(88, 75, 84, 82)], 10))),
'uncledroop': dict(parts=dict(head=((180, 145), [(190, 75, 84, 84)], 12), mL=((163, 130), [(156, 192, 20, 48)], 8), mR=((238, 128), [(276, 172, 36, 46)], 8))),
'boypoint': dict(eyes=[(149, 74, 4), (171, 76, 4)], parts=dict(head=((180, 122), [(186, 62, 80, 70)], 11), arm=((135, 130), [(58, 112, 80, 34)], 10))),
'granny': dict(eyes=[(174, 115, 6), (230, 115, 6)], parts=dict(head=((175, 205), [(167, 105, 118, 112)], 18))),
'boytab': dict(eyes=[(45, 135, 5), (94, 145, 5)], parts=dict(head=((130, 200), [(115, 100, 122, 104)], 14))),
'uncletab': dict(eyes=[(368, 180, 8), (435, 180, 8)], parts=dict(head=((470, 290), [(436, 145, 150, 155)], 24), arm=((470, 480), [(110, 610, 190, 110)], 50), mous=((410, 222), [(405, 230, 85, 36)], 9))),
'boydate': dict(parts=dict(head=((85, 255), [(78, 182, 84, 82)], 12), arm=((165, 215), [(200, 95, 48, 118)], 16))),
'unclelaugh': dict(parts=dict(head=((200, 150), [(108, 110, 120, 118)], 20))),
'unclenight': dict(parts=dict(head=((200, 225), [(180, 115, 128, 122)], 20), fork=((45, 380), [(45, 200, 55, 170)], 16))),
'boynight': dict(parts=dict(head=((140, 172), [(128, 88, 108, 94)], 14), arm=((215, 150), [(300, 110, 78, 54)], 16))),
'boyrun': dict(parts=dict(head=((150, 205), [(160, 130, 95, 88)], 14), stick=((265, 240), [(345, 130, 110, 140)], 26), legL=((95, 310), [(30, 345, 58, 42)], 12), legR=((200, 330), [(235, 385, 48, 42)], 12))),
'unclecov': dict(eyes=[(175, 145, 6)], parts=dict(head=((220, 215), [(215, 110, 115, 120)], 18), mous=((175, 176), [(172, 182, 55, 24)], 6))),
'babycandle': dict(eyes=[(130, 86, 5), (170, 92, 5)], parts=dict(head=((180, 135), [(178, 70, 80, 72)], 12))),
'feet': dict(parts=dict(f1=((75, 80), [(76, 38, 34, 46)], 10), f2=((165, 80), [(190, 50, 34, 42)], 10))),
'uncleeat': dict(eyes=[(278, 166, 7), (348, 166, 7)], parts=dict(head=((280, 260), [(290, 130, 150, 135)], 24), cheek=((230, 205), [(225, 205, 52, 52)], 14), hands=((310, 330), [(315, 295, 125, 62)], 22))),
'boysweater': dict(eyes=[(383, 232, 9), (462, 232, 9)], parts=dict(head=((400, 330), [(390, 165, 190, 175)], 30))),
'babydate': dict(eyes=[(212, 160, 7), (261, 184, 7)], parts=dict(head=((300, 300), [(305, 190, 135, 120)], 20), arm=((185, 270), [(85, 120, 110, 150)], 30))),
}
B = os.environ.get('BOOKS', '/home/user/build/books') + '/uncle/'
def cut(s, n): return cv2.imread(f'{s.b}/cut/{n}.png', -1)
def soft(m, r=1.2): return cv2.GaussianBlur(m.astype(np.float32), (0, 0), r)
def tile(q, h, w): R = np.hstack([q, q[:, ::-1]]); R = np.vstack([R, R[::-1]]); return np.tile(R, (h // R.shape[0] + 1, w // R.shape[1] + 1, 1))[:h, :w].astype(np.float32)
def edge(s, m, w=7): e = soft((m > .5).astype(np.float32) - cv2.erode((m > .5).astype(np.uint8), np.ones((w, w))), 1.6); g = s.grain[:m.shape[0], :m.shape[1]]; return np.clip(e * (1 + .35 * g), 0, 1)[..., None]
def rgba(c, m): return np.dstack([np.clip(c, 0, 255), 255 * np.clip(m, 0, 1)]).astype(np.uint8)
def paper(s):
    """the books' own cream paper, large"""
    a = cv2.imread(os.environ.get('BOOKS', '/home/user/build/books') + '/mother/mb-22.png')[16:262, 20:2028].astype(np.float32); q = a - cv2.GaussianBlur(a, (0, 0), 20); R = np.vstack([q, q[::-1]] * 5)[:2100, :1500]; return np.clip(np.float32([202, 232, 250]) + R * 1.05, 0, 255).astype(np.uint8)
def uncletable(s):
    """the uncle at the table without the hole that the flowers left in him"""
    J = s.J['unclefork']; a = cut(s, 'unclefork'); p = cv2.imread(B + 'uc-04.png')[J['y']:J['y'] + J['h'], J['x']:J['x'] + J['w']]; m = np.zeros(a.shape[:2], np.float32); q = np.float32([(1480, 650), (1540, 681), (1640, 688), (1750, 700), (1835, 678), (1850, 600), (1800, 490), (1500, 530), (1478, 600)]) - [J['x'], J['y']]; cv2.fillPoly(m, [np.int32(q)], 1); m = np.maximum(soft(m, 1.5), a[:, :, 3] / 255.); V = s.J['vase']; v = cut(s, 'vase')[:, :, 3]; z = np.zeros(a.shape[:2], np.uint8); y, x = V['y'] - J['y'], V['x'] - J['x']; n = min(v.shape[0], z.shape[0] - y); z[y:y + n, x:x + v.shape[1]] = v[:n]; z = cv2.dilate(z, np.ones((13, 13))); cv2.rectangle(z, (x - 4, y + 70), (x + 148, y + 190), 255, -1); z = soft(z / 255., 3)[..., None]
    q = tile(p[205:325, 300:420], *a.shape[:2]); q = np.roll(q, (20, 40), (0, 1)); return rgba(p * (1 - z) + q * .97 * z, m)
def openface(s):
    """the face with its gate open: the chin goes down, a dark mouth under the moustache"""
    a = cut(s, 'face').astype(np.float32); h, w = a.shape[:2]; gy, gx = np.mgrid[0:h, 0:w].astype(np.float32); cx, y0, d = 517, 604, 78; side = np.exp(-((gx - cx) / 235) ** 4); low = np.clip((gy - y0) / 95, 0, 1); fade = np.clip((790 - gy) / 110, 0, 1); k = side * low * np.minimum(1, fade * 1.2); o = cv2.remap(a, gx, gy - d * k, cv2.INTER_LINEAR)
    m = np.zeros((h, w), np.float32); cv2.ellipse(m, (cx, 604), (108, 72), 0, 0, 360, 1, -1); m = soft(m, 1.4); c = np.float32([26, 22, 74]) * (1 + .12 * s.grain[:h, :w, None]); t = np.zeros((h, w), np.float32); cv2.ellipse(t, (cx + 6, 664), (66, 38), 0, 0, 360, 1, -1); t = soft(t, 2)[..., None]; c = c * (1 - t) + np.float32([88, 92, 206]) * (1 + .1 * s.grain[:h, :w, None]) * t; c = c * (1 - .6 * edge(s, m, 9)); o[:, :, :3] = o[:, :, :3] * (1 - m[..., None]) + c * m[..., None]
    b = a[:, :, :3]; dark = ((b.mean(2) < 92) & (gy > 480) & (gy < 612) & (abs(gx - cx) < 190)).astype(np.uint8); dark = soft(cv2.morphologyEx(dark, cv2.MORPH_CLOSE, np.ones((9, 9))), 1.2)[..., None]; o[:, :, :3] = o[:, :, :3] * (1 - dark) + b * dark; return np.clip(o, 0, 255).astype(np.uint8)
def noeyes(s):
    """the face without its two eyes (they are set again a little to the side when he looks left and right)"""
    a = cut(s, 'face'); m = np.zeros(a.shape[:2], np.uint8)
    for x in (424, 605): cv2.ellipse(m, (x, 402), (27, 34), 0, 0, 360, 255, -1)
    q = cv2.inpaint(a[:, :, :3], m, 7, cv2.INPAINT_TELEA).astype(np.float32); k = soft(m / 255., 3)[..., None]; q += 7 * s.grain[:a.shape[0], :a.shape[1], None] * k; a[:, :, :3] = np.clip(q, 0, 255); return a
def eye(s):
    a = cut(s, 'face')[362:442, 394:454]; m = np.zeros((80, 60), np.float32); cv2.ellipse(m, (30, 40), (17, 24), 0, 0, 360, 1, -1); return rgba(a[:, :, :3] * .8, soft(m, 1.4))
def bigstop(s):
    """the big face that has stopped chewing: the two happy eyes become two round ones"""
    a = cut(s, 'bigface'); h, w = a.shape[:2]; m = np.zeros((h, w), np.uint8)
    for x, y in ((402, 318), (642, 294)): cv2.ellipse(m, (x, y), (66, 34), 0, 0, 360, 255, -1)
    q = cv2.inpaint(a[:, :, :3], m, 9, cv2.INPAINT_TELEA).astype(np.float32); k = soft(m / 255., 4)[..., None]; q += 7 * s.grain[:h, :w, None] * k
    for x, y in ((405, 318), (640, 300)):
        for r, c in ((40, (240, 250, 255)), (18, (18, 20, 28))): z = np.zeros((h, w), np.float32); cv2.ellipse(z, (x, y), (int(r * .86), r), 0, 0, 360, 1, -1); z = np.clip(soft(z, 1.3) * (1 + .1 * s.grain[:h, :w]), 0, 1)[..., None]; q = q * (1 - z) + np.float32(c) * z
        z = np.zeros((h, w), np.float32); cv2.ellipse(z, (x, y), (35, 41), 0, 0, 360, 1, 5, cv2.LINE_AA); z = np.clip(soft(z, .9) * (.85 + .3 * s.grain[:h, :w]), 0, 1)[..., None]; q = q * (1 - z) + np.float32([40, 60, 96]) * z
    a[:, :, :3] = np.clip(q, 0, 255); return a
def bites(n):
    def f(s):
        """the candle without its flame, n bites taken from its top"""
        a = cv2.resize(cut(s, 'candle'), None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC); h, w = a.shape[:2]; m = np.ones((h, w), np.float32); q = a[:, :, :3].astype(np.float32)
        if n:
            for x, y, r in {1: [(20, 150, 46), (76, 168, 40), (130, 142, 50)], 2: [(24, 232, 44), (80, 252, 42), (134, 226, 50)]}[n]: cv2.circle(m, (x, y), r, 0, -1)
            m[:{1: 150, 2: 234}[n]] = 0
        else:
            gy, gx = np.mgrid[0:h, 0:w]; z = np.zeros((h, w), np.float32); cv2.ellipse(z, (78, 168), (76, 24), 0, 0, 360, 1, -1); m = ((gy >= 168) | (z > 0)).astype(np.float32); t = soft(z, 1.5)[..., None]; q = q * (1 - t) + np.float32([150, 214, 246]) * (1 + .09 * s.grain[:h, :w, None]) * t; cv2.polylines(q, [np.int32([(78, 168), (75, 146), (80, 122)])], False, (30, 40, 56), 9, cv2.LINE_AA); cv2.polylines(m, [np.int32([(78, 168), (75, 146), (80, 122)])], False, 1, 9, cv2.LINE_AA)
        m = soft(m, 1.2); q = q * (1 + .05 * s.grain[:h, :w, None]); al = np.maximum(a[:, :, 3] / 255., (m > .5) * (np.mgrid[0:h, 0:w][0] < 175)) * m; e = edge(s, al, 7); q = q * (1 - .45 * e); return rgba(q, al)
    return f
def potato(s):
    """a potato with the uncle's eyes and moustache"""
    h, w = 620, 860; g, gr = np.mgrid[0:h, 0:w].astype(np.float32), s.grain[:h, :w]; y, x = g; th = np.arctan2(y - 310, x - 430); r = np.hypot((x - 430) / 400, (y - 310) / 282); m = soft(np.clip((1 + .045 * np.sin(3 * th + .6) + .03 * np.sin(5 * th) - r) * 60, 0, 1), 1.2); lit = np.clip(1.08 - .34 * ((x - 430) / 400 * .5 + (y - 310) / 282 * .9), .7, 1.25); c = np.float32([78, 146, 200]) * lit[..., None] * (1 + .1 * gr[..., None]); rr = np.random.default_rng(3)
    for i in range(16): a, d = rr.uniform(0, 6.28), rr.uniform(.45, .88); z = np.zeros((h, w), np.float32); cv2.ellipse(z, (int(430 + 400 * d * np.cos(a)), int(310 + 282 * d * np.sin(a))), (int(rr.uniform(7, 15)), 5), rr.uniform(-30, 30), 0, 360, 1, -1); c *= 1 - .42 * soft(z, 2)[..., None]
    c *= 1 - .6 * edge(s, m, 13); f = cut(s, 'face')[300:612, 320:716].astype(np.float32); q = f[:, :, :3]; dk = soft(((q.mean(2) < 96)).astype(np.float32), 1.)[..., None]; oy, ox = 130, 232; R = c[oy:oy + f.shape[0], ox:ox + f.shape[1]]; R[:] = R * (1 - dk) + q * dk; return rgba(c, m)
def tower(s):
    """a tower of the castle, made of the stones of his sweater"""
    h, w = 1240, 300; q = cut(s, 'profile')[690:1000, 360:700, :3]; c = cv2.resize(tile(q, int(h / 1.25), int(w / 1.25)), (w, h), interpolation=cv2.INTER_CUBIC); m = np.zeros((h, w), np.float32); cv2.rectangle(m, (26, 150), (w - 26, h), 1, -1); cv2.rectangle(m, (4, 96), (w - 4, 196), 1, -1)
    for x in (4, 112, 220): cv2.rectangle(m, (x, 14), (x + 76, 110), 1, -1)
    m = soft(m, 2.4); x = np.linspace(-1, 1, w)[None, :, None]; c = c * (1.04 - .2 * x - .12 * x * x) * (1 - .62 * edge(s, m, 13)); z = np.zeros((h, w), np.float32); cv2.line(z, (30, 200), (w - 30, 200), 1, 7, cv2.LINE_AA); cv2.ellipse(z, (150, 360), (20, 24), 0, 180, 360, 1, -1); cv2.rectangle(z, (130, 360), (170, 470), 1, -1); z = np.clip(soft(z, 1.4) * (1 + .2 * s.grain[:h, :w]), 0, 1)[..., None]; c = c * (1 - z) + np.float32([40, 42, 50]) * z; return rgba(c, m)
def napkin(s):
    h, w = 230, 330; q = cv2.imread(B + 'uc-04.png')[700:770, 1100:1420]; c = tile(q, h, w); m = np.zeros((h, w), np.float32); cv2.fillPoly(m, [np.int32([(20, 90), (70, 30), (150, 46), (230, 16), (306, 70), (316, 140), (270, 200), (190, 190), (110, 218), (40, 178)])], 1); m = np.clip(soft(m, 7) * 4 - 1.5, 0, 1); z = np.zeros((h, w), np.float32); [cv2.polylines(z, [np.int32(p)], False, 1, 4, cv2.LINE_AA) for p in ([(150, 50), (168, 110), (150, 180)], [(70, 50), (104, 110), (100, 190)], [(236, 30), (222, 100), (246, 180)])]; c = c * (1.02 - .3 * soft(z, 2)[..., None]) * (1 - .5 * edge(s, m, 9)); return rgba(c, m)
def onlykite(s):
    """the uncle with the kite without the piece of his long arm (the book has painted three arms here: in the film the two are never seen together with it)"""
    a = cut(s, 'unclekite'); h, w = a.shape[:2]; m = np.ones((h, w), np.float32); cv2.fillPoly(m, [np.int32([(0, 540), (98, 556), (112, 620), (130, 712), (0, 720)])], 0); a[:, :, 3] = a[:, :, 3] * soft(m, 1.5); return a
def dark(s):
    """the cupboard shut: its own dark wood over the gap and the eye"""
    p = s.place('peek').astype(np.float32); h, w = p.shape[:2]; m = np.zeros((h, w), np.float32); m[:, 395:590] = 1; m = soft(m, 9)[..., None]; q = np.roll(p, 395 - 90, 1); return np.clip(p * (1 - m) + q * m, 0, 255).astype(np.uint8)
def sleeve(s):
    """the arm with the pinching hand in the colours of the big face and its blue wool"""
    a = cut(s, 'longarm').astype(np.float32); w = a.shape[1]; x = np.arange(w)[None, :, None]; c = a[:, :, :3]; skin = soft(((c[:, :, 2] - c[:, :, 0]) > 62).astype(np.float32), 2.)[..., None] * np.clip((170 - x) / 20, 0, 1); f = cut(s, 'face')[:, :, :3].astype(np.float32)[620:680, 430:600].reshape(-1, 3).mean(0); h = c[(skin[:, :, 0] > .9) & (a[:, :, 3] > 250)].mean(0); g = f / h; b = np.float32([1.0, .86, .8]); a[:, :, :3] = c * (skin * g + (1 - skin) * b); return np.clip(a, 0, 255).astype(np.uint8)
PAD = 150
def crown(s, a, pad=PAD, S=130):
    """the top of his hair, which the painting cuts off: his own hair drawn upward into a dome with tufts"""
    h, w = a.shape[:2]; on = np.where(a[:5, :, 3].min(0) > 150)[0]; x0, x1 = on.min() + 3, on.max() - 3; hw = (x1 - x0) / 2; xm = (x0 + x1) / 2; r = np.random.default_rng(11); n = pad + S; z = np.zeros((h, w), np.uint8); z[:18, x0 + 4:x1 - 3] = (a[:18, x0 + 4:x1 - 3, 3] < 235); a = np.dstack([cv2.inpaint(a[:, :, :3].copy(), z, 5, cv2.INPAINT_TELEA), np.where(z > 0, 255, a[:, :, 3])]); Y, X = np.mgrid[0:h + pad, 0:w].astype(np.float32); ys = np.where(Y < n, Y * S / n, Y - pad); b = a.astype(np.float32); inner = np.clip(X, x0 + 14, x1 - 14); o = cv2.remap(b, np.where(Y < pad, inner, X).astype(np.float32), ys.astype(np.float32), cv2.INTER_CUBIC); o[pad:, :, :3] = np.where(o[pad:, :, 3:] > 225, o[pad:, :, :3], b[:, :, :3]); o[pad:, :, 3] = b[:, :, 3]
    k = np.clip((Y - pad) / S, 0, 1)[..., None]; o[pad:, :, :3] = np.where(b[:, :, 3:] > 150, o[pad:, :, :3], b[:, :, :3]); H = (pad - 34) * np.clip(1 - ((np.arange(w) - xm) / hw) ** 2, 0, 1) ** .72; m = (((pad - Y) < H[None]) & (Y < pad + 1)).astype(np.float32)
    for i in range(17): x = x0 + (x1 - x0) * (i + .5 + r.uniform(-.3, .3)) / 17; y = pad - H[int(x)]; t = (x - xm) / hw; abs(t) < .78 and cv2.ellipse(m, (int(x), int(y + 12)), (int(r.uniform(26, 46)), int(r.uniform(9, 14))), float(-58 + 62 * max(0, t) + 26 * min(0, t) + r.uniform(-14, 14)), 0, 360, 1, -1)
    m[pad + 1:] = m[pad - 1]; m = soft(m, 1.5); m[:pad] *= 1 + .12 * s.grain[:pad, :w]; e = edge(s, np.pad((m[:pad] > .5).astype(np.float32), ((0, 30), (0, 0)), mode='edge'), 9)[:pad]; o[:pad, :, :3] *= 1 - .4 * e; o[:pad, :, 3] = 255 * np.clip(m[:pad], 0, 1); return np.clip(o, 0, 255).astype(np.uint8)
def bighead(s): return crown(s, cut(s, 'bigface'))
def ledge(s):
    """a piece of the long table, near the eye"""
    q = cv2.imread(B + 'uc-32.png')[778:1006, 300:1000].astype(np.float32); h, w = q.shape[:2]; m = np.ones((h, w), np.float32); m[:5] = 0; q *= 1 - .5 * np.exp(-np.arange(h) / 5.)[:, None, None]; return rgba(q, soft(m, 1.2))
def onestick(a):
    """the kite keeps one stick only (two would make a cross), and two little holes in its string are closed"""
    h, w = a.shape[:2]; o = a[:, :, :3].astype(np.float32); al = a[:, :, 3].copy(); z = np.zeros((h, w), np.uint8); P = np.array([(405, 754), (443, 719), (478, 685), (503, 664), (528, 647), (553, 635), (588, 626), (628, 622), (682, 621)], np.float32)
    cv2.polylines(z, [np.int32(P)], False, 255, 13, cv2.LINE_AA); k = np.zeros((h, w), np.uint8); cv2.line(k, (458, 569), (652, 804), 255, 9, cv2.LINE_AA); red = (o[:, :, 2] - o[:, :, 0] > 120) & (o[:, :, 2] - o[:, :, 1] > 95) & (al > 220); best = o.copy(); done = np.zeros((h, w), bool)
    for dx, dy in ((7, 17), (-7, -17), (12, 24), (-12, -24), (20, 8), (-20, 10), (4, -30), (30, 30)):
        M = np.float32([[1, 0, -dx], [0, 1, -dy]]); q = cv2.warpAffine(o, M, (w, h)); ok = (cv2.warpAffine(red.astype(np.uint8), M, (w, h)) > 0) & ~done; best[ok] = q[ok]; done |= ok
    m = (soft(z / 255., 1.2) * (1 - soft(k / 255., .8)) * done)[..., None]; o = o * (1 - m) + best * m; c, lab, st, _ = cv2.connectedComponentsWithStats((al < 200).astype(np.uint8)); hole = np.isin(lab, [i for i in range(1, c) if st[i][4] < 400]).astype(np.uint8); hole = cv2.dilate(hole, np.ones((5, 5), np.uint8)); u = cv2.inpaint(np.clip(o, 0, 255).astype(np.uint8), hole, 4, cv2.INPAINT_TELEA); al[hole > 0] = 255; return np.dstack([u, al])
EXTRA = {'paper': paper, 'uncletable': uncletable, 'faceopen': openface, 'facelook': noeyes, 'eye': eye, 'bigstop': bigstop, 'candle0': bites(0), 'candle1': bites(1), 'candle2': bites(2), 'potato': potato, 'tower': tower, 'napkin': napkin, 'kiteman': lambda s: onestick(onlykite(s)), 'dark': dark, 'profhead': lambda s: crown(s, cut(s, 'profile'), 110, 110), 'sleeve': sleeve, 'bighead': bighead, 'ledge': ledge, 'bigstop': lambda s: crown(s, bigstop(s))}
RIG['faceopen'] = RIG['facelook'] = RIG['face']; up = lambda p: (p[0], p[1] + PAD) + tuple(p[2:]); RIG['bighead'] = RIG['bigstop'] = dict(parts={k: (up(a), [up(e) for e in b], c) for k, (a, b, c) in RIG['bigface']['parts'].items()}); RIG['kiteman'] = RIG['unclekite']
RIG['uncletable'] = dict(eyes=[(199, 145, 6), (252, 145, 6)], parts=dict(head=((225, 225), [(222, 110, 110, 118)], 18), mous=((226, 178), [(226, 184, 68, 24)], 7), fork=((50, 380), [(60, 260, 55, 110)], 16)))
RIG['profhead'] = dict(parts={k: ((a[0], a[1] + 110), [(e[0], e[1] + 110) + tuple(e[2:]) for e in b], c) for k, (a, b, c) in RIG['profile']['parts'].items()}); RIG['uncletable']['eyes'] = [(198, 145, 6), (254, 147, 6)]
