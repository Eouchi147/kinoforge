"""The wooden board on which a child learns to write: the teacher's row of letters on top, the child's own rows below it (python3 board.py writes board.jpg)."""
import os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__)); W, Q = 1200, 1500; g = np.random.default_rng(6)
wood = cv2.imread(H + '/../assets/oak_veneer_01/diff.jpg'); wood = cv2.rotate(cv2.resize(wood, (1500, 1500)), cv2.ROTATE_90_CLOCKWISE)[:Q, :W].astype(np.float32) / 255; wood = cv2.GaussianBlur(wood, (0, 0), 1.2) * np.array([.62, .84, 1.02], np.float32) * .92 + .06
def letter(c, size): f = ImageFont.truetype(H + '/../../noor-story/Amiri-Bold.ttf', size); im = Image.new('L', (size * 2, size * 2)); ImageDraw.Draw(im).text((size, int(size * 1.35)), c, font=f, fill=255, anchor='ms', language='ar', direction='rtl'); return np.array(im)
ink = np.zeros((Q, W), np.float32)
def put(c, x, y, size, child):
    m = letter(c, size); h = m.shape[0]
    if child:  # a hand that is not sure yet: crooked, uneven strokes
        Y, X = np.mgrid[0:h, 0:h].astype(np.float32); n = [cv2.resize(g.normal(size=(5, 5)).astype(np.float32), (h, h), interpolation=cv2.INTER_CUBIC) * size * .055 for _ in range(2)]; m = cv2.remap(m, X + n[0], Y + n[1], cv2.INTER_LINEAR); m = cv2.warpAffine(m, cv2.getRotationMatrix2D((h / 2, h / 2), g.uniform(-13, 13), g.uniform(.86, 1.14)), (h, h)); y += g.uniform(-16, 16); x += g.uniform(-10, 10)
    x, y = int(x - h / 2), int(y - h * .62); a, b = max(0, -y), max(0, -x); part = m[a:h - max(0, y + h - Q), b:h - max(0, x + h - W)] / 255.; s = np.s_[y + a:y + a + part.shape[0], x + b:x + b + part.shape[1]]; ink[s] = np.maximum(ink[s], part * (.95 if not child else g.uniform(.72, .92)))
R = ['ا ب ج د هـ و ز', 'ا ب ج د', 'هـ و ز ا ب']
for i, c in enumerate(R[0].split()): put(c, W - 150 - i * 152, 300, 150, False)
for i, c in enumerate(R[1].split()): put(c, W - 200 - i * 262, 700, 270, True)
for i, c in enumerate(R[2].split()): put(c, W - 185 - i * 212, 1130, 235, True)
ink[425:431, 90:W - 90] = np.maximum(ink[425:431, 90:W - 90], .55); w = cv2.resize(g.random((90, 72)).astype(np.float32), (W, Q), interpolation=cv2.INTER_CUBIC); ink = cv2.GaussianBlur(ink, (0, 0), 1.1) * (.80 + .25 * w); out = wood * (1 - ink[..., None]) + np.array([.030, .040, .055], np.float32) * ink[..., None]
cv2.imwrite(H + '/board.jpg', (np.clip(out, 0, 1) * 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 88]); cv2.imwrite('/tmp/board.jpg', cv2.resize((np.clip(out, 0, 1) * 255).astype(np.uint8), (400, 500), interpolation=cv2.INTER_AREA))
