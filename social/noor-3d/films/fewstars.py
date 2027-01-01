"""fewstars.py <in.mp4> <out.mp4> <first frame> <last frame> [share of the height that is sky] [how bright]: the brightest large stars leave the sky, the small ones stay. For lines that name two people: two bright points side by side could be taken for them."""
import subprocess, sys
import cv2, numpy as np
def main(src, out, a, b, sky=.5, least=60):
    a, b, sky = int(a), int(b), float(sky); c = cv2.VideoCapture(src); w, h = int(c.get(3)), int(c.get(4)); n = k = 0
    o = subprocess.Popen(['ffmpeg', '-nostdin', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{w}x{h}', '-r', '24', '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-c:v', 'libx264', '-crf', '12', '-preset', 'fast', out], stdin=subprocess.PIPE)
    while True:
        ok, f = c.read()
        if not ok: break
        if a <= n < b:
            H = int(h * sky); g = cv2.cvtColor(f[:H], cv2.COLOR_BGR2GRAY).astype(np.float32); m = cv2.GaussianBlur(g, (0, 0), 1.7) - cv2.GaussianBlur(g, (0, 0), 9); m = (m > float(least)).astype(np.uint8); q, _, st, ce = cv2.connectedComponentsWithStats(m)   # large and bright: what still stands out after a blur
            for s, (x, y) in list(zip(st, ce))[1:]:
                if s[4] > 260: continue   # a rock in the light, not a star
                r = int(max(s[2], s[3]) * .5 + 11); x, y = int(x), int(y); x0, x1, y0, y1 = max(0, x - r), min(w, x + r), max(0, y - r), min(H, y + r)
                d = 3 * r if x1 + 3 * r < w else -3 * r; M = np.zeros((y1 - y0, x1 - x0), np.float32); cv2.circle(M, (x - x0, y - y0), r - 4, 1, -1); M = cv2.GaussianBlur(M, (0, 0), 2)[..., None]
                f[y0:y1, x0:x1] = (f[y0:y1, x0:x1] * (1 - M) + f[y0:y1, x0 + d:x1 + d] * M).astype(np.uint8); k += 1   # the sky beside it, with its grain
        o.stdin.write(f.tobytes()); n += 1
    o.stdin.close(); o.wait(); print(src, n, 'frames,', k, 'bright stars taken out')
if __name__ == '__main__': main(*sys.argv[1:])
