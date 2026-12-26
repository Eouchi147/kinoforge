"""Makes the cloth, skin and fur pictures of the cast (tex/*.jpg) from the Rocketbox textures (MIT licence) and draws the woven rugs. python3 tex.py <rocketbox folder>"""
import os, sys
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
H = os.path.dirname(os.path.abspath(__file__)); R = sys.argv[1] + '/Assets/'; O = H + '/tex/'; os.makedirs(O, exist_ok=True)
def op(p, s=1024): return Image.open(R + p).convert('RGB').resize((s, s), Image.LANCZOS)
def cloth(n, p, sat, dark, s=1024, area=None, soft=1.):
    """cloth turned into plain light grey folds (dyed later), skin and shoes kept; n-mask says which is which"""
    a = np.asarray(op(p + '_color.jpg', s), np.float32) / 255; mx, mn = a.max(2), a.min(2); S = (mx - mn) / (mx + 1e-3); lum = a.mean(2); m = (S < sat) & (lum > dark) & (lum > .02) if area is None else area(*np.meshgrid(np.linspace(0, 1, s), np.linspace(0, 1, s))); m = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.GaussianBlur(1.2)), np.float32) / 255
    g = (lum / np.median(lum[(m > .9) & (lum > .03)])) ** soft * .62; out = a * (1 - m[..., None]) + np.clip(g, 0, 1)[..., None] * m[..., None]; Image.fromarray((out * 255).astype(np.uint8)).save(O + n + '.jpg', quality=90); Image.fromarray((m * 255).astype(np.uint8)).resize((512, 512)).save(O + n + '-mask.jpg', quality=88); op(p + '_normal.jpg', s).save(O + n + '-n.jpg', quality=90)
M = 'Avatars/Adults/'; cloth('man', M + 'Male_Adult_19/Textures/m250_body', .22, .42); cloth('elder', M + 'Male_Adult_15/Textures/m204_body', .22, .42)
cloth('woman', M + 'Female_Adult_10/Textures/f201_body', 0, 0, area=lambda x, y: (y > .335) | ((x > .375) & (x < .625)), soft=.5)
k = op(M + 'Male_Adult_19/Textures/m250_keffiyeh_color.jpg').convert('L'); g = np.asarray(k.filter(ImageFilter.GaussianBlur(9)), np.float32); g = np.clip(g / np.median(g[g > 90]) * .62, .1, 1); Image.fromarray((g * 255).astype(np.uint8)).save(O + 'kerchief.jpg', quality=90); op(M + 'Male_Adult_19/Textures/m250_keffiyeh_normal.jpg').save(O + 'kerchief-n.jpg', quality=90)
for n, p in (('face-man', 'Male_Adult_19/Textures/m250_head'), ('face-elder', 'Male_Adult_15/Textures/m204_head'), ('face-woman', 'Female_Adult_10/Textures/f201_head')): op(M + p + '_color.jpg').save(O + n + '.jpg', quality=88)
for n, p, s in (('camel', 'Camel_OneHump_01/Textures/dromedar', 2048), ('goat', 'Goat_Brown_01/Textures/goat_brown', 1024), ('goat2', 'Goat_White_01/Textures/goat_white', 1024), ('sheep', 'Sheep_White_01/Textures/sheep_white', 1024), ('donkey', 'Donkey_Grey_01/Textures/donkey_gray', 1024), ('horse', 'Horse_Brown_Saddle_01/Textures/horse_brown_saddle', 1024), ('horse2', 'Horse_LightBrown_01/Textures/horse_lightbrown', 1024), ('hen', 'Bird_Chicken_Brown_01/Textures/chicken_brown', 1024)):
    op(f'Animals/{p}_color.jpg', s).save(O + n + '.jpg', quality=91); q = R + f'Animals/{p}_normal.jpg'; op(f'Animals/{p}_' + ('normal' if os.path.exists(q) else 'bump') + '.jpg', 1024).save(O + n + ('-n' if os.path.exists(q) else '-b') + '.jpg', quality=90)
Image.open(R + 'Animals/Bird_Sparrow_01/Textures/sparrow_color.png').resize((512, 512)).save(O + 'sparrow.png')
def rug(n, seed, cols, S=1024):
    """a flat-woven rug: bands of diamonds, steps and plain stripes, one thread at a time"""
    g = np.random.default_rng(seed); C = np.array([[int(c[i:i + 2], 16) for i in (1, 3, 5)] for c in cols], float); N = 256; a = np.zeros((N, N), int); y = 0
    while y < N:
        k = g.integers(0, 4); h = int(g.integers(3, 9)) if k == 0 else int(g.choice([24, 32, 40])); c = g.permutation(len(C))[:4]; Y, X = np.mgrid[0:h, 0:N]
        if k == 0: b = np.full((h, N), c[0])
        elif k == 1: d = np.abs(X % h - h / 2) + np.abs(Y - h / 2); b = np.where(d < h * .18, c[2], np.where(d < h * .34, c[1], np.where(d < h * .47, c[3], c[0])))
        elif k == 2: d = (np.abs((X // 3 * 3) % 24 - 12) + Y // 3 * 3) % 18; b = np.where(d < 6, c[1], np.where(d < 9, c[2], c[0]))
        else: d = np.abs(X % 16 - 8) + np.abs(Y % 16 - 8); b = np.where(d < 4, c[1], np.where((Y < 3) | (Y > h - 4), c[2], c[0]))
        a[y:y + h] = b[:max(0, min(h, N - y))]; y += h
    im = np.repeat(np.repeat(C[a], S // N, 0), S // N, 1); im *= (.86 + .22 * g.random((S, 1, 1))) * (.94 + .12 * g.random((S, S, 1))); w = (np.arange(S) % 4)[None, :] * .035 + ((np.arange(S) // 2) % 2)[:, None] * .05; im *= (1.0 - w)[..., None]; Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)).save(O + n + '.jpg', quality=88)
rug('rug-red', 4, ['#7a1f16', '#5a1610', '#c79a4a', '#e0cfa6', '#26344a', '#3a2417']); rug('rug-blue', 9, ['#26344a', '#1b2536', '#a8472a', '#dcc9a0', '#c08b3a', '#4a2c1c']); rug('rug-brown', 15, ['#5b3b22', '#3b2415', '#cdb88c', '#8a2f1d', '#d9a441', '#2f3f3a'])
