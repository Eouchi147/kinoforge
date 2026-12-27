"""The two telephone screens of badr_now: a call, an alarm (python3 screens.py)."""
import os, math
from PIL import Image, ImageDraw, ImageFont
import sys; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/../films'); from cards import latin
def base(a, b):
    im = Image.new('RGB', (720, 1500))
    for y in range(1500): k = y / 1500; ImageDraw.Draw(im).line([(0, y), (720, y)], fill=tuple(int(p + (q - p) * k) for p, q in zip(a, b)))
    return im, ImageDraw.Draw(im)
def handset(d, x, y, down):  # a receiver: an arc with two thick ends
    q = [(x + 40 * math.cos(math.radians(a)), y + (26 if down else 0) + 40 * math.sin(math.radians(a)) * (.75)) for a in range(200, 341, 5)] if down else [(x + 8 + 44 * math.cos(math.radians(a)), y - 8 + 44 * math.sin(math.radians(a))) for a in range(75, 196, 5)]; d.line(q, fill='white', width=17, joint='curve'); [d.ellipse([p[0] - 15, p[1] - 15, p[0] + 15, p[1] + 15], fill='white') for p in (q[0], q[-1])]
im, d = base((38, 60, 74), (12, 18, 26)); d.text((360, 400), 'Dad', font=latin(190, 500), fill='#f8f2e5', anchor='mm'); d.text((360, 560), 'is calling', font=latin(76), fill='#c9c4b4', anchor='mm')
for x, c, dn in ((180, '#c8452f', True), (540, '#3f9a55', False)): d.ellipse([x - 92, 1130, x + 92, 1314], fill=c); handset(d, x, 1222, dn)
im.save(H + '/call.jpg', quality=88); im, d = base((14, 22, 48), (6, 8, 20)); d.text((360, 520), '5:10', font=latin(290, 500), fill='#ffe2ae', anchor='mm'); d.text((360, 720), 'Alarm', font=latin(90), fill='#cdbf9f', anchor='mm'); d.rounded_rectangle([150, 1150, 570, 1290], 70, outline='#ffe2ae', width=5); d.text((360, 1218), 'Stop', font=latin(80), fill='#ffe2ae', anchor='mm'); im.save(H + '/alarm.jpg', quality=88)
