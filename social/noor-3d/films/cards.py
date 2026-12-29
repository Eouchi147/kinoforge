"""Words written in ink on a skin, for the long films: python3 cards.py <film> writes cards/<film>-<card>.npz.
A: how much ink lies on each point; T: the second at which the pen passes it; F: the second at which it is washed out again (99 = never).
Arabic is written the way a pen goes (noor-kalima/pen.py), English from left to right. The picture itself is made by <film>_card/blender.py."""
import os, sys
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/../../noor-kalima'); from pen import order
W, Q = 1920, 1080; AR = H + '/../../noor-kalima/AmiriQuran-Regular.ttf'; AB = H + '/../../noor-story/Amiri-Bold.ttf'; EN = H + '/../../noor-films/fonts/Newsreader-latin.woff2'
def latin(size, weight=500):
    p = '/tmp/newsreader.ttf'
    if not os.path.exists(p): from fontTools.ttLib import TTFont; f = TTFont(EN); f.flavor = None; f.save(p)
    f = ImageFont.truetype(p, size)
    try: ax = f.get_variation_axes(); f.set_variation_by_axes([min(max({'Optical Size': 40, 'Weight': weight}.get(a['name'].decode() if isinstance(a['name'], bytes) else a['name'], a['default']), a['minimum']), a['maximum']) for a in ax])
    except OSError: pass
    return f
# text, kind (ar: written letter by letter; an: small Arabic; en), size, x, y of its middle (or left: l, right: r), starts, takes, is washed out at, colour (0 ink, 1 red)
IQ = 'ٱقْرَأْ'
CARDS = {'trailer': {'read': [(IQ, 'ar', 430, 960, 455, .173, .92)]}, 'cave': {
    'name': [('مُحَمَّد', 'ar', 370, 960, 345, 2.10, 1.25), ('Muhammad ﷺ', 'en', 108, 960, 665, 2.75, .7), ('the one who is praised', 'en', 78, 960, 805, 5.35, 1.0)],
    'age': [('his father', 'en', 128, 'l330', 290, .15, .55, 2.95), ('أبوه', 'ar', 150, 'r1590', 280, .35, .5, 3.05), ('his mother', 'en', 128, 'l330', 500, .95, .55, 3.55), ('أمّه', 'ar', 150, 'r1590', 490, 1.15, .5, 3.65), ('his grandfather', 'en', 128, 'l330', 710, 1.75, .6, 4.15), ('جدّه', 'ar', 150, 'r1590', 700, 1.95, .5, 4.25)],
    'read1': [(IQ, 'ar', 350, 1500, 500, .12, .72)],
    'read2': [(IQ, 'ar', 350, 1500, 500, -9, .1), (IQ, 'ar', 350, 960, 500, .10, .70)],
    'read3': [(IQ, 'ar', 350, 1500, 500, -9, .1), (IQ, 'ar', 350, 960, 500, -9, .1), (IQ, 'ar', 350, 420, 500, .12, .74)],
    'read4': [(IQ, 'ar', 400, 960, 370, -9, .1), ('Read.', 'en', 170, 960, 800, 1.55, .55)],
    'khadijah': [('خديجة', 'ar', 400, 960, 360, 1.55, 1.2), ('Khadijah', 'en', 150, 960, 665, 2.2, .7), ('the first to believe', 'en', 78, 960, 815, 4.2, 1.1)],
    'seven': [('Khadijah', 'en', 112, 'l300', 205, .10, .55), ('his wife', 'en', 60, 'l830', 215, .35, .5), ('خديجة', 'ar', 120, 'r1770', 200, .30, .6),
              ('Ali', 'en', 112, 'l300', 385, 1.3, .4), ('his cousin, about ten years old', 'en', 60, 'l830', 395, 1.9, 1.2), ('عليّ', 'ar', 120, 'r1770', 380, 1.55, .5),
              ('Zayd', 'en', 112, 'l300', 565, 6.35, .45), ('once a slave, now like a son', 'en', 60, 'l830', 575, 7.3, 1.9), ('زيد', 'ar', 120, 'r1770', 560, 6.6, .5),
              ('Abu Bakr', 'en', 112, 'l300', 745, 10.75, .6), ('his friend, a merchant', 'en', 60, 'l830', 755, 11.5, 1.0), ('أبو بكر', 'ar', 120, 'r1770', 740, 11.0, .7)]}, 'road': {
    'paper': [('Against one family', 'en', 100, 'l230', 200, 2.75, 1.1), ('ضدّ عائلة واحدة', 'ar', 118, 'r1700', 190, 3.35, 1.1), ('no buying', 'en', 124, 'l230', 405, 5.45, .55), ('لا شراء', 'ar', 140, 'r1700', 395, 5.8, .5), ('no selling', 'en', 124, 'l230', 575, 6.95, .55), ('لا بيع', 'ar', 140, 'r1700', 565, 7.25, .45), ('no marriage', 'en', 124, 'l230', 745, 8.35, .55), ('لا زواج', 'ar', 140, 'r1700', 735, 8.7, .45), ('no talking', 'en', 124, 'l230', 915, 9.75, .5), ('لا كلام', 'ar', 140, 'r1700', 905, 10.0, .45)],
    'five': [('50', 'en', 170, 330, 195, .45, .5, 3.0), ('٥٠', 'ar', 130, 330, 365, .85, .4, 3.1), ('40', 'en', 170, 645, 195, 2.9, .3, 3.65), ('٤٠', 'ar', 130, 645, 365, 3.05, .3, 3.7), ('30', 'en', 170, 960, 195, 3.55, .3, 4.3), ('٣٠', 'ar', 130, 960, 365, 3.7, .3, 4.35), ('20', 'en', 170, 1275, 195, 4.2, .3, 4.95), ('٢٠', 'ar', 130, 1275, 365, 4.35, .3, 5.0), ('10', 'en', 170, 1590, 195, 4.85, .3, 5.75), ('١٠', 'ar', 130, 1590, 365, 5.0, .3, 5.8),
             ('5', 'en', 350, 560, 710, 6.35, .55), ('٥', 'ar', 190, 560, 945, 6.8, .4), ('=', 'en', 240, 960, 700, 9.85, .25), ('50', 'en', 350, 1370, 710, 10.1, .55), ('٥٠', 'ar', 190, 1370, 945, 10.5, .4)],
    'pledge': [('Visitors from the north', 'en', 84, 'l215', 200, 2.75, 1.5), ('زوّار من الشمال', 'ar', 104, 'r1760', 190, 3.6, 1.3), ('6', 'en', 330, 400, 560, 5.7, .45), ('٦', 'ar', 170, 400, 800, 6.1, .35), ('12', 'en', 330, 890, 560, 7.35, .5), ('١٢', 'ar', 170, 890, 800, 7.75, .35), ('70+', 'en', 330, 1480, 560, 9.45, .7), ('أكثر من ٧٠', 'ar', 150, 1480, 800, 9.95, .6)],
    'peace': [('Spread peace', 'en', 116, 'l200', 230, 2.35, .8), ('أفشوا السلام', 'ar', 132, 'r1730', 220, 2.75, .8), ('Feed each other', 'en', 116, 'l200', 430, 3.75, .75), ('وأطعموا الطعام', 'ar', 132, 'r1730', 420, 4.0, .8), ('Pray at night', 'en', 116, 'l200', 630, 4.75, .8), ('وصلّوا بالليل', 'ar', 132, 'r1730', 620, 5.15, .8), ('Enter Paradise in peace', 'en', 80, 'l200', 845, 6.95, 1.2), ('تدخلوا الجنة بسلام', 'ar', 104, 'r1730', 835, 7.5, 1.2)],
    'years': [('his birth', 'en', 130, 'l330', 250, 1.75, .7, 3.6), ('مولده', 'ar', 150, 'r1590', 240, 2.1, .6, 3.7), ('a victory', 'en', 130, 'l330', 460, 3.7, .6, 5.0), ('نصر', 'ar', 150, 'r1590', 450, 4.0, .45, 5.1), ('this road', 'en', 150, 'l330', 760, 5.25, .75), ('هذا الطريق', 'ar', 165, 'r1590', 750, 5.6, .8)]}, 'badr': {
    'places': [('monasteries', 'en', 124, 'l300', 210, 3.50, .75), ('صوامع', 'ar', 150, 'r1620', 200, 3.95, .6), ('churches', 'en', 124, 'l300', 400, 5.35, .6), ('بيع', 'ar', 150, 'r1620', 390, 5.70, .45), ('synagogues', 'en', 124, 'l300', 590, 6.30, .7), ('صلوات', 'ar', 150, 'r1620', 580, 6.70, .6), ('mosques', 'en', 124, 'l300', 780, 7.35, .6), ('مساجد', 'ar', 150, 'r1620', 770, 7.70, .6), ('Qur’an 22:40', 'en', 58, 960, 945, 9.9, .7)],
    'count': [('70', 'en', 330, 400, 400, .35, .55), ('dead', 'en', 96, 400, 655, 1.05, .35), ('٧٠ قتيلًا', 'ar', 125, 400, 825, 1.15, .5), ('70', 'en', 330, 960, 400, 1.85, .5), ('prisoners', 'en', 96, 960, 655, 2.45, .5), ('٧٠ أسيرًا', 'ar', 125, 960, 825, 2.6, .5), ('14', 'en', 330, 1520, 400, 3.60, .5), ('believers', 'en', 96, 1520, 655, 4.20, .5), ('١٤ شهيدًا', 'ar', 125, 1520, 825, 4.45, .55)],
    'letters': [('ا', 'ar', 230, 1590, 330, 2.55, .28), ('ب', 'ar', 230, 1380, 330, 2.88, .28), ('ج', 'ar', 230, 1170, 330, 3.22, .28), ('د', 'ar', 230, 960, 330, 3.55, .28), ('هـ', 'ar', 230, 750, 330, 3.89, .28), ('و', 'ar', 230, 540, 330, 4.22, .28), ('ز', 'ar', 230, 330, 330, 4.56, .28), ('ح', 'ar', 230, 1590, 700, 4.89, .28), ('ط', 'ar', 230, 1380, 700, 5.23, .28), ('ي', 'ar', 230, 1170, 700, 5.56, .28), ('ك', 'ar', 230, 960, 700, 5.90, .28), ('ل', 'ar', 230, 750, 700, 6.23, .28), ('م', 'ar', 230, 540, 700, 6.57, .28), ('ن', 'ar', 230, 330, 700, 6.91, .28)],
    'read': [(IQ, 'ar', 400, 960, 370, .12, .80), ('Read.', 'en', 170, 960, 800, 1.10, .45)]}, 'decree': {
    'twice': [('every year', 'en', 130, 'l300', 300, .55, .7), ('once', 'en', 130, 'l1010', 300, 1.55, .45), ('كلّ عام مرّة', 'ar', 150, 'r1640', 470, .9, 1.1), ('that year', 'en', 130, 'l300', 690, 3.75, .7), ('twice', 'en', 130, 'l1010', 690, 5.10, .5), ('وذلك العام مرّتين', 'ar', 150, 'r1640', 860, 4.1, 1.5)],
    'nights': [(str(21 + i), 'en', 210, 440 + 285 * (i % 5), 310 + 390 * (i // 5), 3.05 + .16 * i, .22, *([5.0] if i % 2 else [])) for i in range(10)] + [(f'{21 + i}'.translate({48 + k: 0x660 + k for k in range(10)}), 'ar', 100, 440 + 285 * (i % 5), 470 + 390 * (i // 5), 3.15 + .16 * i, .20, *([5.0] if i % 2 else [])) for i in range(10)],
    'ten': [('one night', 'en', 150, 960, 250, 2.15, .7, 3.75), ('ليلة واحدة', 'ar', 170, 960, 430, 2.45, .8, 3.85), ('ten nights', 'en', 190, 960, 660, 4.75, .7), ('عشر ليالٍ', 'ar', 200, 960, 865, 5.0, .75)],
    'dua': [('اللَّهُمَّ إِنَّكَ عَفُوٌّ', 'ar', 122, 960, 150, .95, 2.35), ('Allahumma innaka afuwwun', 'en', 60, 960, 312, 1.3, 2.0), ('تُحِبُّ الْعَفْوَ', 'ar', 122, 960, 475, 3.3, 1.45), ('tuhibbul afwa', 'en', 60, 960, 622, 3.5, 1.25), ('فَاعْفُ عَنِّي', 'ar', 122, 960, 780, 4.8, .95), ('fa’fu anni', 'en', 60, 960, 925, 4.95, .85)]}}
def write(items):
    A, T, F = np.zeros((Q, W), np.float32), np.full((Q, W), 99., np.float32), np.full((Q, W), 99., np.float32)
    for text, kind, size, x, y, t0, dur, *wash in items:
        ar = kind == 'ar'; f = ImageFont.truetype(AR if ar and size > 200 else AB, size) if ar else latin(size); kw = dict(direction='rtl', language='ar') if ar else {}; parts = [(text, f)]
        if 'ﷺ' in text: parts = [(text.replace('ﷺ', ''), f), ('ﷺ', ImageFont.truetype(AB, int(size * .92)))]
        wd = sum(g.getlength(s, **kw) for s, g in parts); im = Image.new('L', (int(wd) + 160, size * 3)); d = ImageDraw.Draw(im); cx = 80
        for s, g in parts: d.text((cx, size * 2), s, font=g, fill=255, anchor='ls', stroke_width=2 if ar and size > 200 else 0, **kw); cx += g.getlength(s, **kw)
        m = np.array(im); ys, xs = np.nonzero(m > 20); m = m[ys.min() - 3:ys.max() + 4, xs.min() - 3:xs.max() + 4]; h, w = m.shape
        if ar and size > 100:
            o = np.full(m.shape, -1, np.float32); gaps = [m.shape[1]] if ' ' not in text else None; o = order(m); lab = cv2.distanceTransformWithLabels((o < 0).astype(np.uint8), cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)[1]; z = np.zeros(lab.max() + 1, np.float32); z[lab[o >= 0]] = o[o >= 0]; o = z[lab]
        else: X, Y = np.meshgrid(np.linspace(0, 1, w), np.linspace(0, 1, h)); o = np.clip(X * .985 + .015 * Y, 0, 1)
        base = y + (0 if ar else int(size * .30)); top = int(y - h / 2) if ar else int(base - (np.nonzero((m > 90).sum(1) > 0)[0].max() + 1) + (int(size * .22) if any(c in text for c in 'gjpqy,') else 0)); left = int(x[1:]) if isinstance(x, str) and x[0] == 'l' else int(x[1:]) - w if isinstance(x, str) else x - w // 2
        a0, b0 = max(0, top), min(Q, top + h); a1, b1 = max(0, left), min(W, left + w); s = np.s_[a0:b0, a1:b1]; q = np.s_[a0 - top:b0 - top, a1 - left:b1 - left]; m = m[q] / 255.; new = m > A[s]; A[s] = np.maximum(A[s], m); dil = cv2.dilate(m, np.ones((3, 3))) > .02; T[s] = np.where(dil, t0 + dur * o[q], T[s]); F[s] = np.where(cv2.dilate(m, np.ones((25, 25))) > .02, wash[0] if wash else 99., F[s])
        assert left > 60 and left + w < W - 60, (text, left, left + w)
    return A, T, F
if __name__ == '__main__':
    film = sys.argv[1]
    for k, items in CARDS[film].items():
        A, T, F = write(items); np.savez_compressed(f'{H}/cards/{film}-{k}.npz', A=(A * 255).astype(np.uint8), T=np.clip((T + 10) * 400, 0, 65535).astype(np.uint16), F=np.clip(F * 100, 0, 65535).astype(np.uint16)); cv2.imwrite(f'/tmp/card-{k}.jpg', 255 - cv2.resize((A * 200).astype(np.uint8), (640, 360), interpolation=cv2.INTER_AREA)); print(k, os.path.getsize(f'{H}/cards/{film}-{k}.npz') // 1000, 'KB')
