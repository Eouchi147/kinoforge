"""The places of the names on the tall maps (noor-3d/tall_roads), for trailer.py with TALL=1: frame() is called for every picture and nothing is drawn.
python3 tall_anchors.py <out folder>   writes <out folder>/anchors/00000.json ...: {place: [x, y, distance]}, x and y from 0 to 1.
The living scene writes the places for its own lens; the longer lens and the slide of tall.of are worked in here."""
import importlib.util, json, os, re, sys
import bpy
H = os.path.dirname(os.path.abspath(__file__)); D = H + '/../tall_roads'; W, HT = 810, 1440


class Timeline:  # the same as in harness/blender_render.py
    def __init__(self, shots):
        self.shots, t = [], 0.
        for i, s in enumerate(shots): self.shots.append({**s, 'i': i, 'start': t}); t += s['dur']
        self.total = t

    def at(self, t):
        s = next((x for x in self.shots if t < x['start'] + x['dur']), self.shots[-1]); q = t - s['start']
        return dict(i=s['i'], shot=s, t=q, u=max(0., min(1., q / s['dur'])), name=s['name'])


def main(out):
    k = importlib.util.spec_from_file_location('roads', D + '/blender.py'); m = importlib.util.module_from_spec(k); k.loader.exec_module(m)
    lens = {n: (float(a), float(b)) for n, a, b in re.findall(r'(\w+)=\(([-.\d]+), ([-.\d]+)\)', open(D + '/blender.py').read())}
    r = bpy.context.scene.render; r.resolution_x, r.resolution_y, r.fps = W, HT, 24
    T = Timeline(m.SHOTS); ctx = dict(W=W, H=HT, fps=24, duration=T.total, timeline=T, out=out); st = m.build(bpy, ctx); n = round(T.total * 24)
    for f in range(n):
        cam = bpy.context.scene.camera
        if cam: cam.data.shift_y = 0.
        m.frame(bpy, ctx, st, f, f / 24); a, slide = lens[T.at(f / 24 + 1e-6)['name']]; p = f'{out}/anchors/{f:05d}.json'; A = json.load(open(p))
        json.dump({q: [.5 + (x - .5) * a, .5 + (y - .5) * a + slide * W / HT, z] for q, (x, y, z) in A.items()}, open(p, 'w'))
    print(n, 'pictures')


if __name__ == '__main__': main(sys.argv[1])
