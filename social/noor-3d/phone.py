"""The screen of the phone in Real Life, drawn once as one long tape: the hour, then an endless feed. No real app, no real people, no words of anybody."""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
W, S, N = 432, 890, 13  # one screen is W x S pixels; the tape is N screens long
F = lambda s, n='newsreader': ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'phone.ttf'), s)
def photo(r, w, h):
    """a blurred picture: a light, a horizon, shapes. It says 'a photo' and nothing more"""
    P = [((255, 176, 96), (92, 40, 90)), ((130, 205, 240), (20, 70, 120)), ((250, 120, 120), (60, 20, 60)), ((170, 220, 150), (20, 70, 60)), ((250, 220, 160), (150, 90, 50)), ((190, 160, 250), (40, 30, 110))]; a, b = P[int(r.integers(len(P)))]; t = np.linspace(0, 1, h)[:, None, None]; im = Image.fromarray((np.array(a) * (1 - t) + np.array(b) * t).repeat(w, 1).astype(np.uint8)); d = ImageDraw.Draw(im); y = h * r.uniform(.45, .7)
    x = w * r.uniform(.2, .8); q = r.uniform(30, 60); d.ellipse((x - q, y - 1.6 * q, x + q, y + .4 * q), fill=(255, 244, 214)); p = [(0, h), (0, y)] + [(w * k / 9, y + r.uniform(-60, 40)) for k in range(1, 9)] + [(w, y), (w, h)]; d.polygon(p, fill=tuple(int(v * .55) for v in b)); p = [(0, h)] + [(w * k / 6, h * .82 + r.uniform(-50, 40)) for k in range(7)] + [(w, h)]; d.polygon(p, fill=tuple(int(v * .3) for v in b)); return im.filter(ImageFilter.GaussianBlur(3.5))
def draw():
    r = np.random.default_rng(12); im = Image.new('RGB', (W, S * N), '#0d0f14'); d = ImageDraw.Draw(im); y = np.linspace(0, 1, S)[:, None, None]; im.paste(Image.fromarray(((1 - y) * (38, 62, 120) + y * (150, 92, 130)).repeat(W, 1).astype(np.uint8)), (0, 0))
    d.text((W / 2, 190), '11:20', font=F(150), fill='white', anchor='mm'); 
    for i, c in enumerate(('#f0b04a', '#6fb7f0', '#ef7d8a')): t = 420 + i * 128; d.rounded_rectangle((26, t, W - 26, t + 108), 26, fill='#e9ecf6'); d.rounded_rectangle((44, t + 24, 104, t + 84), 16, fill=c); d.rounded_rectangle((124, t + 32, 124 + (150, 200, 120)[i], t + 48), 8, fill='#3c4457'); d.rounded_rectangle((124, t + 62, 124 + (240, 180, 220)[i], t + 74), 6, fill='#9aa3b8')
    d.rounded_rectangle((150, S - 22, W - 150, S - 14), 4, fill='white')
    for k in range(1, N):  # one short video to a screen, as people know it
        t = k * S; im.paste(photo(r, W, S), (0, t))
        for j in range(4): cy = t + 430 + j * 88; d.ellipse((W - 74, cy, W - 26, cy + 48), fill='#ffffff'); h = (W - 50, cy + 24); d.polygon([(h[0] - 11, h[1] - 4), (h[0], h[1] + 12), (h[0] + 11, h[1] - 4), (h[0] + 5, h[1] - 10), (h[0], h[1] - 5), (h[0] - 5, h[1] - 10)], fill='#e8455f') if j == 0 else d.rounded_rectangle((h[0] - 10, h[1] - 7, h[0] + 10, h[1] + 7), 5, fill='#3c4457')
        d.ellipse((24, t + S - 128, 72, t + S - 80), fill='#ffffff'); d.rounded_rectangle((86, t + S - 114, 86 + int(r.integers(90, 160)), t + S - 96), 9, fill='#ffffff'); d.rounded_rectangle((24, t + S - 60, 24 + int(r.integers(180, 290)), t + S - 46), 7, fill='#e6e9f2')
    return np.asarray(im)
def tape(K):
    im = K.image(draw(), 'tape'); im.pack()
    def f(n, l, p):
        c = n.new('ShaderNodeTexCoord'); m = n.new('ShaderNodeMapping'); m.name = 'SCROLL'; m.inputs['Scale'].default_value = (1, 1 / N, 1); t = n.new('ShaderNodeTexImage'); t.image = im; t.extension = 'EXTEND'; l.new(c.outputs['Generated'], m.inputs[0]); l.new(m.outputs[0], t.inputs[0]); l.new(t.outputs[0], p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value = 1.1
    return K.mat('tape', '#050505', .12, tex=f)
E_ = lambda x: (lambda x: x * x * x * (x * (6 * x - 15) + 10))(min(1., max(0., x)))
def tape_at(t):
    """where on the tape we are at second t: the hour first, then a flick, and another, faster and faster"""
    T = [1.15, 1.75, 2.25, 2.7, 3.15, 3.6, 4.1, 4.7, 5.4, 6.1, 6.8]; k = sum(E_((t - a) / .34) for a in T); return 1 - (k + 1) / N
