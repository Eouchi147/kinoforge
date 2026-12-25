"""One Line, "Say something good, or say nothing" (Sahih al-Bukhari 6018): a phone on a table at night, a hard message typed and not sent. While it waits, the other one writes first: the phone shakes on the wood, the tea shivers. The words are taken back, letter by letter, and the screen goes to sleep."""
import os, sys, math
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'line')); from things import *
from PIL import Image, ImageDraw, ImageFont
W = when.film(H, 'line-silent', lead=1.1, wait={4: 2.4}, top=True, up=272, srcy=212, logo=280, src=1); DURATION = W.dur
SETTINGS = {'samples': 56, 'max_bounces': 8, 'look': 'AgX - Medium High Contrast', 'exposure': .7}
NAME, OLD, DRAFT, NEW = 'My brother', 'You forgot. Again.', "I'm done with you.", 'I saved you a plate.'  # the only words drawn in the picture
SW, SH = 540, 1120; BUZZ = W.b(3) - .15; BACK = W.b(4) + .25; KEY = .088; GONE = BACK + KEY * len(DRAFT); F_ = {}
def F(s): return F_.setdefault(s, ImageFont.truetype(os.path.join(H, '..', 'phone.ttf'), s))
def typed(t):
    """how much of the message stands in the field, and the key that is down"""
    n0 = 11; T = [.25 + .13 * i + .03 * math.sin(5 * i) for i in range(len(DRAFT) - n0)]; n = n0 + sum(t >= x for x in T); k = next((DRAFT[n0 + i].upper() for i, x in enumerate(T) if 0 <= t - x < .09), None)
    if t >= BACK: m = min(len(DRAFT), int((t - BACK) / KEY) + 1); n = len(DRAFT) - m; k = 'DEL' if t < GONE + .05 else None
    return n, k
def screen(t):
    im = Image.new('RGB', (SW, SH), '#10151d'); d = ImageDraw.Draw(im); new = ease(BUZZ, BUZZ + .28, t); lift = 112 * new; bub = lambda y, s, c, a=1.: (d.rounded_rectangle((22, y, 22 + d.textlength(s, F(44)) + 48, y + 88), 36, fill=c), d.text((46, y + 42), s, font=F(44), fill='#f4f1ea', anchor='lm'))
    bub(318 - lift, OLD, '#27303d'); d.text((46, 300 - lift), '21:40', font=F(24), fill='#77839a', anchor='ls')
    if new > .02: s = Image.new('RGB', (SW, 120), '#10151d'); q = ImageDraw.Draw(s); q.rounded_rectangle((22, 6, 22 + q.textlength(NEW, F(44)) + 48, 94), 36, fill='#27303d'); q.text((46, 48), NEW, font=F(44), fill='#fff6e0', anchor='lm'); im.paste(Image.blend(Image.new('RGB', (SW, 120), '#10151d'), s, new), (0, int(312 + 40 * (1 - new)))); d.rectangle((0, 432, SW, 470), fill='#10151d')
    d.rectangle((0, 0, SW, 148), fill='#18202b'); d.ellipse((28, 54, 100, 126), fill='#c98a4a'); d.ellipse((51, 66, 77, 92), fill='#f3dcb8'); d.chord((40, 92, 88, 140), 180, 360, fill='#f3dcb8'); d.rectangle((28, 127, 100, 147), fill='#18202b'); d.text((122, 90), NAME, font=F(44), fill='#f4f1ea', anchor='lm'); d.text((SW - 30, 24), '21:47', font=F(24), fill='#aab4c6', anchor='rm')
    d.rectangle((0, 470, SW, SH), fill='#18202b'); n, k = typed(t); s = DRAFT[:n]; d.rounded_rectangle((16, 488, SW - 98, 588), 46, fill='#0c1016', outline='#3a4658', width=2); d.text((38, 538), s, font=F(43), fill='#ffffff', anchor='lm'); x = 38 + d.textlength(s, F(43)) + 4
    if t < 1.2 or t > BACK - .05 and t < GONE + .3 or (t * 1.05) % 1 < .55: d.rounded_rectangle((x, 512, x + 5, 564), 2, fill='#62a8ff')
    c = '#2f7de0' if n else '#36414f'; d.ellipse((SW - 86, 496, SW - 12, 570 + 0), fill=c); a, b = SW - 49, 533; d.line((a, b + 17, a, b - 16), fill='white', width=6); d.line((a - 14, b - 2, a, b - 17, a + 14, b - 2), fill='white', width=6, joint='curve')
    def key(x, y, w, s, q): d.rounded_rectangle((x, y, x + w, y + 92), 12, fill='#8fb8ee' if q else '#2b3544'); s and d.text((x + w / 2, y + 44), s, font=F(36), fill='#0c1016' if q else '#eef1f6', anchor='mm')
    for r, row in enumerate(('QWERTYUIOP', 'ASDFGHJKL', 'ZXCVBNM')):
        x0 = 10 + (0, 27, 81)[r]
        for j, ch in enumerate(row): key(x0 + j * 52.4, 614 + r * 110, 46, ch, k == ch)
    y = 834; q = k == 'DEL'; key(SW - 10 - 70, y, 70, '', q); c = '#0c1016' if q else '#eef1f6'; x = SW - 68; d.polygon([(x, y + 46), (x + 16, y + 30), (x + 46, y + 30), (x + 46, y + 62), (x + 16, y + 62)], fill=c); g = '#8fb8ee' if q else '#2b3544'; d.line((x + 23, y + 39, x + 38, y + 54), fill=g, width=4); d.line((x + 38, y + 39, x + 23, y + 54), fill=g, width=4); key(10, y, 70, '', 0); d.polygon([(45, y + 26), (63, y + 48), (52, y + 48), (52, y + 64), (38, y + 64), (38, y + 48), (27, y + 48)], fill='#eef1f6')
    key(10, 944, 98, '123', 0); key(116, 944, 308, '', k == ' '); key(432, 944, 98, '.', k == '.'); d.rounded_rectangle((180, 1094, 360, 1101), 4, fill='#c8d0dc'); return np.asarray(im)
PH = (.0745, .1545, .0086)
def build(bpy, ctx):
    K = Kit(bpy); S = dict(K=K); K.world('#22304c', .34); K.box('table', (1.6, 1.6, .05), tile(K, 'wood', 'wood_table_worn', .55, '#9c7a60', bump=1.1), .006, loc=(0, .2, -.025))
    window(K, (-.02, .10, 0), (-.72, .50, .62), (.44, .62), (2, 3), 4.2, '#86aaf0', .012, 2.6, .03); K.area((.55, .75, .30), (0, .05, .02), .25, 2.4, '#ff9d54')  # the moon through a window; a lamp in the next room
    e = S['ph'] = K.empty('phone', (0, 0, 0)); e.rotation_euler = (0, 0, math.radians(-6)); w, h, z = PH; g = lambda w, h, r: [(sx * (w / 2 - r) + r * math.cos(a), sy * (h / 2 - r) + r * math.sin(a)) for sx, sy, q in ((1, 1, 0), (-1, 1, 1), (-1, -1, 2), (1, -1, 3)) for a in np.linspace(q * math.pi / 2, (q + 1) * math.pi / 2, 14)]
    K.flat('case', [g(w - .002, h - .002, .0105)], z - .002, .001, K.mat('metal', '#23262c', .28, .9), loc=(0, 0, z / 2), par=e); K.flat('front', [g(w - .0024, h - .0024, .0100)], .0004, .0002, K.mat('front', '#050607', .06, Coat_Weight=.6), loc=(0, 0, z + .0001), par=e)
    im = S['im'] = K.D.images.new('scr', SW, SH); S['px'] = np.ones((SH, SW, 4), np.float32); sw = w - .0062; sh = sw * SH / SW
    def tx(n, l, p): c = n.new('ShaderNodeTexCoord'); t = n.new('ShaderNodeTexImage'); t.image = im; l.new(c.outputs['Generated'], t.inputs[0]); l.new(t.outputs[0], p.inputs['Emission Color'])
    S['sm'] = K.mat('screen', '#020202', .05, tex=tx, Coat_Weight=.5); S['sm'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 2.; v = [(x, y, 0) for x, y in g(sw, sh, .0085)]; K.mesh('scr', v, [range(len(v))], S['sm'], smooth=False, loc=(0, 0, z + .0006), par=e)
    gl = clear(K, 'glass', '#ffffff', 1.47); R = .029; hg = .078; G_ = S['tea'] = K.empty('tea', (.092, .040, 0)); K.lathe('glass', [(0, 0), (R * .72, 0), (R * .78, .002), (R * .74, .016), (R * .70, .030), (R * .84, .055), (R, hg), (R - .0011, hg), (R * .84 - .0014, .055), (R * .70 - .0014, .030), (R * .74 - .0016, .016), (R * .66, .007), (0, .007)], gl, 120, par=G_)
    K.lathe('saucer', [(0, .0), (.026, 0), (.040, .005), (.048, .009), (.048, .0104), (.039, .0066), (.026, .0022), (0, .0022)], K.mat('china', '#d9d2c4', .2, Coat_Weight=.4), 96, loc=(.092, .040, 0)); G_.location.z = .0024
    A, M = 72, 24; S['A'] = A; S['M'] = M; S['ra'] = np.linspace(0, 1, M); S['an'] = np.linspace(0, 2 * math.pi, A, endpoint=False); lo = [(R * .84 - .0012, .055), (R * .70 - .0012, .030), (R * .74 - .0014, .016), (R * .66, .0072), (0, .0072)]; S['tz'] = .061; S['tr'] = R * .88 - .0013; v = np.zeros(((M + 5) * A, 3)); S['tv'] = v
    for i, (r, zz) in enumerate(lo): v[(M + i) * A:(M + i + 1) * A] = np.stack([r * np.cos(S['an']), r * np.sin(S['an']), 0 * S['an'] + zz], -1)
    S['tm'] = K.mesh('tea', v + 1e-7, [(i * A + j, i * A + A + j, i * A + A + (j + 1) % A, i * A + (j + 1) % A) for i in range(M + 4) for j in range(A)], clear(K, 'teaw', '#d9531a', 1.34, shade=.8), par=G_).data
    K.lathe('spoonh', [(0, 0), (.0016, 0), (.0012, .07), (.002, .092), (0, .094)], K.mat('steel', '#c9cdd4', .2, 1.), 16, loc=(.040, .092, .0105), rot=(math.radians(88), 0, math.radians(38))) if False else None
    S['L'] = K.area((0, 0, .035), (0, 0, 1), .07, .10, '#9fb8e6'); S['L'].visible_camera = False; S['cam'] = K.cam(60, 4.); return S
CAM = [(0, (.008, -.135, .182), (.001, -.006, .008), 66, 6.3), (1.6, (.008, -.140, .190), (.001, -.004, .008), 64, 6.3), (W.a(3), (.006, -.146, .210), (.003, .002, .006), 58, 6.3), (BUZZ + .8, (.002, -.148, .225), (.007, .006, .006), 55, 6.3), (W.b(4), (.006, -.135, .205), (.002, .002, .006), 60, 6.3), (GONE + .4, (.004, -.140, .210), (.003, .003, .006), 59, 6.3), (DURATION, (-.004, -.165, .240), (.010, .012, .006), 52, 6.3)]
def frame(bpy, ctx, S, i, t):
    K = S['K']; a = screen(t); S['px'][..., :3] = (a[::-1] / 255.); S['im'].pixels.foreach_set(S['px'].reshape(-1)); S['im'].update(); sl = 1 - .72 * ease(GONE + .9, GONE + 1.7, t); S['sm'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 2.7 * sl; S['L'].data.energy = .10 * sl
    b = sum((x := t - BUZZ - d) > 0 and x < .30 for d in (0, .42)); u = max(0, t - BUZZ); s = math.sin(2 * math.pi * 21 * t); mv = min(1, u / .3) * .5 + min(1, max(0, u - .42) / .3) * .5; S['ph'].location = (.0006 * s * b + .0022 * mv, .0005 * math.cos(2 * math.pi * 19 * t) * b - .0012 * mv, 0); S['ph'].rotation_euler = (0, 0, math.radians(-6 - .9 * mv + .25 * s * b))
    from scipy.special import j0
    q = S['ra']; am = (math.exp(-max(0, u - .7) / .9) if u > 0 else 0) * min(1, u / .1); z = S['tz'] + am * (.0011 * math.sin(38 * t) * j0(11.8 * q) + .0008 * math.sin(51 * t) * j0(18 * q)) + .0006 * q ** 12; v = S['tv']; v[:S['M'] * S['A']] = np.stack([S['tr'] * q[:, None] * np.cos(S['an']), S['tr'] * q[:, None] * np.sin(S['an']), np.repeat(z[:, None], S['A'], 1)], -1).reshape(-1, 3); setv(S['tm'], v); shoot(S, CAM, t, .115, sway=.5, focus=(0, .012, .009))
