# joints of the figures of 'My Mother Is a Burglar', in the pixels of each cut out figure. part: (turning point, [ellipses (x, y, rx, ry)], softness) ; eyes: (x, y, size)
import numpy as np, cv2, os, json
RIG = {
'momhush': dict(eyes=[(526, 129, 9), (577, 120, 9)], parts=dict(head=((480, 255), [(540, 126, 118, 138)], 26), hand=((600, 360), [(592, 225, 42, 70), (605, 320, 45, 60)], 16), sack=((330, 150), [(195, 320, 205, 195)], 30), shoes=((397, 515), [(395, 625, 70, 78)], 12), legL=((190, 760), [(190, 812, 62, 52)], 12), legR=((590, 760), [(607, 812, 82, 52)], 12))),
'momside': dict(eyes=[(762, 365, 14)], parts=dict(head=((640, 510), [(700, 385, 125, 140)], 34), sack=((430, 160), [(330, 470, 345, 345)], 60), shoes=((370, 920), [(275, 1040, 95, 115)], 20), legL=((330, 1370), [(315, 1440, 75, 70)], 16), legR=((790, 1370), [(826, 1440, 95, 60)], 16))),
'boypot': dict(eyes=[(110, 118, 6)], parts=dict(head=((100, 185), [(82, 86, 92, 95)], 18))),
'babytable': dict(eyes=[(174, 70, 6), (219, 65, 6)], parts=dict(head=((177, 140), [(177, 68, 76, 74)], 14), arm=((235, 180), [(298, 135, 52, 52)], 14))),
'boyscowl': dict(eyes=[(53, 131, 6), (84, 130, 6)], parts=dict(head=((105, 188), [(100, 95, 105, 98)], 18))),
'momstairs': dict(eyes=[(73, 185, 7)], parts=dict(head=((190, 215), [(120, 150, 105, 105)], 24), sack=((255, 90), [(390, 235, 170, 190)], 40), shoes=((75, 425), [(56, 500, 62, 62)], 12), scarf=((130, 250), [(145, 330, 40, 80)], 18))),
'boycreep': dict(eyes=[(155, 69, 5)], parts=dict(head=((110, 108), [(111, 52, 68, 62)], 12), armL=((78, 118), [(20, 85, 35, 42), (55, 112, 30, 22)], 9), armR=((150, 120), [(205, 88, 30, 38), (178, 112, 28, 22)], 9), legL=((95, 205), [(78, 268, 48, 52)], 12), legR=((140, 205), [(190, 262, 52, 56)], 12))),
'momcreep': dict(eyes=[(221, 74, 5)], parts=dict(head=((172, 122), [(183, 62, 64, 62)], 15), sack=((95, 95), [(67, 173, 76, 82)], 22), legL=((20, 400), [(25, 430, 28, 28)], 8), legR=((185, 420), [(185, 445, 35, 22)], 8))),
'dog': dict(eyes=[(133, 33, 5), (152, 27, 4)], parts=dict(head=((112, 88), [(146, 43, 92, 56)], 14), tail=((45, 178), [(14, 152, 26, 38)], 9))),
'mombend': dict(parts=dict(head=((185, 110), [(98, 112, 108, 112)], 24), arm=((115, 225), [(41, 350, 62, 48), (80, 300, 45, 55)], 18), sack=((250, 70), [(330, 120, 130, 95)], 30), scarf=((145, 180), [(155, 300, 40, 90)], 20))),
'momrun': dict(parts=dict(head=((440, 210), [(470, 108, 108, 112)], 24), arm=((440, 250), [(565, 216, 48, 62), (500, 262, 50, 45)], 18), scarf=((330, 110), [(140, 100, 170, 75)], 40), sack=((300, 100), [(190, 230, 110, 105)], 30), legL=((85, 420), [(38, 444, 55, 62)], 14), legR=((470, 490), [(508, 540, 82, 48)], 14))),
'momgo1': dict(eyes=[(224, 57, 5)], parts=dict(head=((185, 118), [(197, 57, 64, 64)], 15), sack=((115, 95), [(79, 175, 88, 88)], 24), legL=((62, 335), [(22, 355, 38, 42)], 10), legR=((232, 365), [(272, 388, 48, 36)], 10))),
'momgo3': dict(parts=dict(head=((130, 118), [(115, 57, 64, 64)], 15))),
'woman': dict(parts=dict(head=((115, 138), [(112, 78, 78, 82)], 16))),
'boytree': dict(eyes=[(70, 118, 6)], parts=dict(head=((68, 168), [(70, 85, 68, 92)], 15))),
'boywhistle': dict(eyes=[(170, 122, 6), (216, 117, 6)], parts=dict(head=((160, 188), [(158, 96, 108, 105)], 16), armL=((85, 235), [(32, 191, 48, 72), (62, 248, 34, 30)], 13), armR=((215, 215), [(293, 203, 62, 46), (250, 245, 34, 36)], 13))),
'momjump': dict(parts=dict(head=((300, 190), [(299, 86, 98, 98)], 24), armL=((215, 190), [(53, 153, 62, 52), (125, 175, 60, 40)], 20), armR=((420, 190), [(584, 86, 62, 56), (500, 130, 70, 50)], 20), scarf=((230, 110), [(140, 72, 75, 58)], 24), legL=((85, 380), [(33, 378, 48, 42)], 12), legR=((410, 490), [(458, 515, 58, 52)], 14))),
'pair': dict(parts=dict(mum=((115, 185), [(120, 94, 80, 112)], 24), boy=((265, 255), [(278, 194, 64, 66)], 14), legL=((215, 390), [(210, 451, 27, 58)], 9), legR=((270, 390), [(278, 445, 32, 50)], 9))),
'dadcounter': dict(eyes=[(270, 144, 8), (322, 143, 8)], parts=dict(all=((230, 450), [(230, 200, 260, 230)], 60))),
'boyshoe': dict(parts=dict(head=((225, 215), [(156, 117, 135, 128)], 20), arm=((150, 265), [(39, 344, 62, 48), (100, 312, 50, 40)], 16))),
'momrice': dict(parts=dict(head=((130, 165), [(138, 73, 95, 92)], 20))),
'runpair': dict(eyes=[(771, 352, 5), (812, 344, 5)], parts=dict(mum=((480, 170), [(506, 86, 80, 88)], 20), boy=((775, 405), [(789, 334, 78, 82)], 16), cloth=((245, 285), [(105, 285, 135, 75)], 30), m1=((175, 440), [(134, 455, 56, 50)], 12), m2=((470, 540), [(496, 572, 66, 40)], 12), b1=((650, 510), [(601, 520, 45, 40)], 10), b2=((780, 540), [(811, 585, 45, 36)], 10))),
'babysit': dict(eyes=[(99, 65, 6), (138, 73, 6)], parts=dict(head=((140, 128), [(144, 62, 78, 76)], 14))),
'boyback': dict(parts=dict(head=((75, 118), [(75, 58, 68, 64)], 12), legL=((45, 255), [(40, 320, 42, 60)], 14), legR=((105, 255), [(110, 320, 42, 60)], 14))),
'handL': dict(parts=dict(thumb=((120, 620), [(60, 420, 85, 190)], 40), fingers=((270, 520), [(300, 250, 260, 260)], 70))),
'handR': dict(parts=dict(thumb=((400, 620), [(450, 420, 85, 190)], 40), fingers=((240, 520), [(210, 250, 260, 260)], 70))),
}
B = os.environ.get('BOOKS', '/home/user/build/books') + '/mother/'
def cut(s, n): return cv2.imread(f'{s.b}/cut/{n}.png', -1)
def rough(s, h, w, k=14.): g = np.tile(s.grain, (2, 2))[:h, :w]; return g * k
def paper(s):
    """the book's own cream paper, large"""
    a = cv2.imread(B + 'mb-22.png')[16:262, 20:2028].astype(np.float32); q = a - cv2.GaussianBlur(a, (0, 0), 20); R = np.vstack([q, q[::-1]] * 5)[:2100, :1500]; L = np.float32([202, 232, 250]); return np.clip(L + R * 1.05, 0, 255).astype(np.uint8)
def bag(s):
    """the sack of good rice whole (in the painting the blanket lies before its right half): the knot as painted, the body doubled"""
    a = cut(s, 'bagrice'); h, w = a.shape[:2]; c, y = 73, 58; o = np.zeros((h, 2 * c, 4), np.float32); o[:, :w - 11] = a[:, 11:]; m = np.zeros_like(o); m[:, :c] = a[:, :c]; m[:, c:] = m[:, :c][:, ::-1] * np.array([.84, .87, .9, 1]); v = np.clip((np.arange(h)[:, None, None] - y + 9) / 18, 0, 1); o = o * (1 - v) + m * v; o[:, :, :3] *= 1.12; return np.clip(o, 0, 255).astype(np.uint8)
def red(s):
    a = cut(s, 'bluecloth'); g = a[:, :, :3].astype(np.float32).mean(2); g = g / g[a[:, :, 3] > 200].mean(); o = a.copy(); o[:, :, :3] = np.clip(np.float32([42, 52, 196]) * g[..., None] * (.75 + .25 * g[..., None]), 0, 255); return o
def coat(s):
    a = cut(s, 'coat'); h, w = a.shape[:2]; g = a[:, :, :3].astype(np.float32).mean(2); l = g - cv2.GaussianBlur(g, (0, 0), 12); al = a[:, :, 3] > 128; e = cv2.GaussianBlur((al ^ (cv2.erode(al.astype(np.uint8), np.ones((5, 5))) > 0)).astype(np.float32), (0, 0), 1.6); c = np.float32([178, 104, 52]) * (1 + .11 * s.grain[:h, :w, None]) * (1 + np.clip(l * 3.2, -60, 25) / 100)[..., None] * (1 - .55 * e[..., None]); x = int(w * .5); cv2.line(c, (x, 40), (x + 4, h - 20), (92, 52, 26), 3, cv2.LINE_AA)
    for i in range(4): cv2.circle(c, (x - 12, 80 + i * 46), 5, (70, 190, 235), -1, cv2.LINE_AA)
    o = a.copy(); o[:, :, :3] = np.clip(c, 0, 255); return o
def ring(s):
    a = cut(s, 'donut1'); h, w = a.shape[:2]; m = np.zeros((h, w), np.float32); cv2.ellipse(m, (60, 58), (11, 12), 0, 0, 360, 1, -1); a[:, :, 3] = a[:, :, 3] * (1 - cv2.GaussianBlur(m, (0, 0), 1)); return a
def pale(s):
    a = cut(s, 'bone'); c = a[:, :, :3].astype(np.float32); sat = c[:, :, 2] - c[:, :, 0]; yy = np.arange(a.shape[0])[:, None]; k = ((sat < 62) & (yy > 14)).astype(np.uint8); k = cv2.morphologyEx(k, cv2.MORPH_CLOSE, np.ones((5, 5))); k = cv2.morphologyEx(k, cv2.MORPH_OPEN, np.ones((4, 4))); n, lab, st, _ = cv2.connectedComponentsWithStats(k); j = 1 + int(np.argmax(st[1:, 4])); a[:, :, 3] = a[:, :, 3] * cv2.GaussianBlur((lab == j).astype(np.float32), (0, 0), .9); return a
def sackfull(s):
    """the big sack without the mother before it: its lower left is filled with its own cloth"""
    a = cut(s, 'sack06'); h, w = a.shape[:2]; al = (a[:, :, 3] > 128).astype(np.uint8); b = al.copy(); b[:int(h * .27)] = 0; c = max(cv2.findContours(b, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=len); hu = np.zeros_like(al); cv2.fillPoly(hu, [np.vstack([cv2.convexHull(c)[:, 0], [[int(w * .07), int(h * .74)]]]).astype(np.int32)], 1); hu = np.zeros_like(al); q = np.vstack([c[:, 0], [[int(w * .09), int(h * .66)], [int(w * .2), int(h * .84)]]]); cv2.fillPoly(hu, [cv2.convexHull(q.astype(np.int32))], 1)
    new = (hu > 0) & (cv2.erode(al, np.ones((7, 7))) == 0); col = a[:, :, :3].astype(np.float32); src = np.roll(col, -int(w * .34), 1); src = np.where((np.roll(al, -int(w * .34), 1) > 0)[..., None], src, np.float32([34, 70, 112])); m = cv2.GaussianBlur(new.astype(np.float32), (0, 0), 4)[..., None]; col = np.where((al > 0)[..., None], col * (1 - m) + src * m, src); al2 = ((al | hu) > 0).astype(np.float32); e = al2 - cv2.erode(al2, np.ones((9, 9))); col *= (1 - .5 * cv2.GaussianBlur(e, (0, 0), 2.5))[..., None]
    return np.dstack([np.clip(col, 0, 255), 255 * np.clip((cv2.GaussianBlur(al2, (0, 0), 5) - .42) * 5, 0, 1)]).astype(np.uint8)
def beam(s):
    """the light of the torch alone: the painting minus the same place without it"""
    a = cv2.imread(B + 'mb-18.png').astype(np.float32); p = s.place('arrest')[300 - 24:, :].astype(np.float32); d = np.clip(cv2.GaussianBlur(a, (0, 0), .8)[:p.shape[0]] - p[:1024], 0, 255); m = np.zeros(d.shape[:2], np.float32); cv2.fillPoly(m, [np.array([(520, 590), (960, 340), (1010, 780), (520, 640)], np.int32)], 1); return d * cv2.GaussianBlur(m, (0, 0), 14)[..., None]
def family(s):
    """the family at the door as a picture on paper, with a white edge"""
    a = cv2.imread(B + 'mb-30.png')[30:960, 1030:1740]; h, w = a.shape[:2]; o = np.full((h + 56, w + 56, 4), 255, np.uint8); o[:, :, :3] = np.clip(np.float32([232, 246, 252]) + 5 * s.grain[:h + 56, :w + 56, None], 0, 255); o[28:28 + h, 28:28 + w, :3] = a; return o
def flat(s):
    """one of her shoes, seen from above, in the brown of the jump"""
    a = cut(s, 'momhush'); q = np.float32([[365.0, 556.4], [350.7, 562.1], [341.8, 580.7], [341.1, 605.7], [346.1, 637.9], [355.4, 662.9], [368.6, 682.5], [382.9, 692.1], [394.6, 688.6], [401.1, 673.6], [399.6, 648.6], [396.1, 623.6], [392.5, 602.1], [390.4, 584.3], [384.6, 580.0], [377.5, 577.9], [369.6, 570.0]]); m = np.zeros(a.shape[:2], np.float32); cv2.fillPoly(m, [np.int32(q * 16)], 1, cv2.LINE_AA, 4); a = a.astype(np.float32); a[:, :, 3] *= cv2.GaussianBlur(m, (0, 0), .8); a[:, :, :3] *= np.float32([.55, .62, .74]); x, y = np.int32(q.min(0)) - 3; X, Y = np.int32(q.max(0)) + 4; return np.clip(a[y:Y, x:X], 0, 255).astype(np.uint8)
EXTRA = {'flat': flat, 'family': family, 'paper': paper, 'bag': bag, 'red': red, 'coatblue': coat, 'ring': ring, 'bonefree': pale, 'sackfull': sackfull}
RIG['dogrun'] = dict(parts=dict(head=((110, 90), [(150, 60, 75, 60)], 16)))
