"""Code-made textures for the clay scene (PIL). Every word is drawn here, spelled exactly. Run: python3 -I tex.py <outdir>"""
import math, os, random, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

B = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
def F(s): return ImageFont.truetype(B, s)

def center_text(d, xy, txt, font, fill, stroke=0, sfill=None):
    bb = d.textbbox((0, 0), txt, font=font, stroke_width=stroke)
    d.text((xy[0] - (bb[0] + bb[2]) / 2, xy[1] - (bb[1] + bb[3]) / 2), txt, font=font, fill=fill, stroke_width=stroke, stroke_fill=sfill)

def paper_grain(im, amt=10, seed=1):
    r = random.Random(seed); px = im.load()
    for y in range(im.size[1]):
        for x in range(im.size[0]):
            n = r.randint(-amt, amt); p = px[x, y]
            px[x, y] = (max(0, min(255, p[0] + n)), max(0, min(255, p[1] + n)), max(0, min(255, p[2] + n)))
    return im

def ring(d, cx, cy, R, r, col):
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=col)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(0, 0, 0, 0) if len(col) == 4 else None)

def box_front(path, bg, band, text, tcol, tsize, accent, tint, rings_col, seed):
    W, H = 512, 704
    im = Image.new('RGB', (W, H), bg); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 120], fill=band)
    d.rectangle([0, H - 70, W, H], fill=band)
    # sunburst
    for k in range(18):
        a0 = k * 2 * math.pi / 18; a1 = a0 + math.pi / 18
        d.polygon([(W / 2, 330), (W / 2 + 700 * math.cos(a0), 330 + 700 * math.sin(a0)), (W / 2 + 700 * math.cos(a1), 330 + 700 * math.sin(a1))], fill=tint)
    d.rectangle([0, 0, W, 120], fill=band); d.rectangle([0, H - 70, W, H], fill=band)
    # ring cereal cluster (plain O shapes, no logos)
    r = random.Random(seed)
    for k in range(9):
        cx = 110 + (k % 3) * 150 + r.randint(-14, 14); cy = 410 + (k // 3) * 105 + r.randint(-10, 10)
        d.ellipse([cx - 52, cy - 52, cx + 52, cy + 52], fill=rings_col)
        d.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], fill=bg)
        d.arc([cx - 46, cy - 46, cx + 46, cy + 46], 200, 300, fill=(255, 245, 210), width=6)
    # title plate
    d.rounded_rectangle([26, 150, W - 26, 300], radius=40, fill=accent)
    center_text(d, (W / 2, 225), text, F(tsize), tcol, 5, (30, 30, 50))
    center_text(d, (W / 2, 52), 'CRUNCHY OATS', F(46), (255, 255, 255))
    center_text(d, (W / 2, H - 35), 'BREAKFAST CEREAL', F(32), (255, 255, 255))
    im.save(path)

def sketch(path, stage):
    W, H = 512, 704
    im = Image.new('RGB', (W, H), (245, 240, 225)); d = ImageDraw.Draw(im)
    for y in range(60, H, 34): d.line([(0, y), (W, y)], fill=(190, 205, 225), width=2)
    d.line([(60, 0), (60, H)], fill=(225, 140, 140), width=3)
    col = (55, 55, 70)
    strokes = [
        [(150, 200), (360, 195), (365, 470), (155, 478), (150, 200)],            # box front
        [(150, 200), (200, 150), (410, 148), (360, 195)],                         # top
        [(360, 195), (410, 148), (415, 425), (365, 470)],                         # side
        [(200, 300), (320, 300), (320, 390), (200, 390), (200, 300)],             # label plate
        [(220, 530), (260, 520), (270, 560), (225, 575), (220, 530)],             # ring
        [(300, 530), (340, 520), (350, 560), (305, 575), (300, 530)],             # ring
    ]
    for k, s in enumerate(strokes[:max(0, stage)]):
        d.line(s, fill=col, width=7, joint='curve')
    if stage >= 5:
        d.arc([120, 120, 440, 500], 20, 90, fill=(200, 60, 60), width=6)
    im.save(path)

def tv(path, kind):
    W, H = 512, 384
    im = Image.new('RGB', (W, H), (20, 30, 60)); d = ImageDraw.Draw(im)
    if kind == 0:   # podium + flags
        for y in range(H): d.line([(0, y), (W, y)], fill=(30 + y // 6, 50 + y // 8, 110 + y // 6))
        for sx in (70, 442):
            d.line([(sx, 60), (sx, 300)], fill=(220, 200, 150), width=6)
            for k in range(7):
                d.rectangle([min(sx, sx + 90 * (1 if sx < 256 else -1)), 60 + k * 10, max(sx, sx + 90 * (1 if sx < 256 else -1)), 70 + k * 10], fill=(210, 40, 50) if k % 2 == 0 else (240, 240, 240))
        d.rectangle([80, 70, 120, 100], fill=(30, 50, 140)) if False else None
        d.polygon([(190, 330), (322, 330), (300, 190), (212, 190)], fill=(140, 90, 55))
        d.rectangle([205, 175, 307, 200], fill=(170, 110, 70))
        d.ellipse([236, 118, 276, 158], fill=(120, 120, 130))     # generic mic stand head, no person
        d.line([(256, 158), (256, 180)], fill=(60, 60, 70), width=5)
        d.rectangle([0, 320, W, H], fill=(190, 25, 45)); center_text(d, (W / 2, 352), 'ELECTION 2008', F(34), (255, 255, 255))
    elif kind == 1:  # map
        d.rectangle([0, 0, W, H], fill=(25, 40, 80))
        r = random.Random(4)
        for k in range(26):
            x, y = 40 + (k % 6) * 72, 40 + (k // 6) * 62
            c = (200, 45, 55) if r.random() < .5 else (50, 90, 190)
            d.rounded_rectangle([x, y, x + 62, y + 52], radius=10, fill=c)
        d.rectangle([0, 320, W, H], fill=(20, 30, 70)); center_text(d, (W / 2, 352), 'ELECTION 2008', F(34), (255, 255, 255))
    else:           # bunting stage
        for y in range(H): d.line([(0, y), (W, y)], fill=(120 + y // 8, 30, 50 + y // 10))
        for k in range(8):
            x = 30 + k * 64
            d.polygon([(x, 40), (x + 56, 40), (x + 28, 120)], fill=[(240, 240, 240), (40, 70, 170), (210, 40, 50)][k % 3])
        d.line([(0, 40), (W, 40)], fill=(255, 255, 255), width=5)
        d.rectangle([60, 190, 452, 300], fill=(255, 255, 255)); d.rectangle([60, 190, 452, 215], fill=(210, 40, 50))
        center_text(d, (W / 2, 262), '2008', F(76), (30, 50, 140))
        d.rectangle([0, 320, W, H], fill=(30, 30, 80)); center_text(d, (W / 2, 352), 'ELECTION 2008', F(34), (255, 255, 255))
    for y in range(0, H, 4): d.line([(0, y), (W, y)], fill=(0, 0, 0), width=1)
    im = im.filter(ImageFilter.GaussianBlur(0.8)); im.save(path)

def letter(path):
    W, H = 512, 360
    im = Image.new('RGB', (W, H), (246, 242, 230)); d = ImageDraw.Draw(im)
    for y in range(190, H - 30, 26): d.line([(48, y), (W - 48, y)], fill=(170, 170, 180), width=4)
    d.rectangle([0, 0, W, 16], fill=(120, 130, 150))
    center_text(d, (W / 2, 100), 'NO', F(150), (200, 35, 40), 4, (120, 20, 25))
    im.save(path)

def tag(path):
    W, H = 400, 280
    im = Image.new('RGB', (W, H), (250, 225, 120)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([8, 8, W - 8, H - 8], radius=24, outline=(200, 40, 40), width=10)
    center_text(d, (W / 2 + 10, H / 2 + 4), '$40', F(170), (190, 30, 40))
    d.ellipse([22, 22, 62, 62], fill=(255, 255, 255), outline=(150, 120, 60), width=5) if False else None
    im.save(path)

def gingham(path):
    S = 512; im = Image.new('RGB', (S, S), (226, 214, 186)); d = ImageDraw.Draw(im)
    n = 16; c = S // n
    for i in range(n):
        if i % 2 == 0: d.rectangle([i * c, 0, i * c + c - 1, S], fill=(176, 96, 92))
    im2 = Image.new('RGB', (S, S), (226, 214, 186)); d2 = ImageDraw.Draw(im2)
    for i in range(n):
        if i % 2 == 0: d2.rectangle([0, i * c, S, i * c + c - 1], fill=(176, 96, 92))
    Image.blend(im, im2, 0.5).save(path)

def plain(path):
    im = Image.new('RGB', (512, 704), (204, 170, 120)); d = ImageDraw.Draw(im)
    d.rectangle([40, 60, 472, 120], fill=(190, 155, 105)); d.rectangle([40, 584, 472, 644], fill=(190, 155, 105))
    paper_grain(im, 8, 3); im.save(path)

if __name__ == '__main__':
    o = sys.argv[1]; os.makedirs(o, exist_ok=True)
    box_front(f'{o}/obama.png', (30, 70, 160), (200, 35, 45), "OBAMA O's", (255, 255, 255), 86, (210, 35, 45), (40, 85, 180), (245, 195, 70), 1)
    box_front(f'{o}/mccain.png', (225, 195, 90), (30, 60, 120), "CAP'N McCAIN'S", (255, 255, 255), 42, (30, 70, 140), (235, 205, 105), (200, 120, 50), 2)
    for k in range(6): sketch(f'{o}/sketch{k}.png', k)
    for k in range(3): tv(f'{o}/tv{k}.png', k)
    letter(f'{o}/letter.png'); tag(f'{o}/tag.png'); gingham(f'{o}/gingham.png'); plain(f'{o}/plain.png')
