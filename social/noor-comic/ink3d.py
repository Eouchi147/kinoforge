"""ink3d.py <films/film.py> <folder> [panel | panel:second ...] [--k .75]: films the places of an ink comic (light, distance, direction, which thing is where) and inks every picture: <folder>/<panel>-0000.png, red = ink, green = the one colour. Without panels: all of them, for as long as the page shows them (twelve pictures a second; step=2: every second one).
The places are built with the tools of noor-3d/ways, so everything made for the 3D films can stand in a comic."""
import importlib.util, json, math, os, sys, time
from pathlib import Path
H = Path(__file__).resolve().parent; sys.path[:0] = [str(H), str(H.parent / 'noor-3d')]; os.environ['INK_SHOOT'] = '1'
import bpy, cv2, numpy as np
import inkkit, pen
def load(p): m = importlib.util.module_from_spec(q := importlib.util.spec_from_file_location('film', p)); q.loader.exec_module(m); return m
W3 = inkkit.WAYS; CU = W3.CU; f32 = np.float32
FLOOR = {'fl', 'tiles', 'sand', 'gr', 'floor', 'ground', 'earth', 'mud'}
JOIN, PLAIN = {'clay', 'hide', 'key'}, {'crack', 'line', 'hot'}  # drawn as one thing; colour without ink on it
def setup(w, h, samples):
    bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; R = S.render; R.engine = 'CYCLES'; R.resolution_x, R.resolution_y, R.resolution_percentage = w, h, 100; c = S.cycles; c.samples = samples; c.use_adaptive_sampling = False; c.use_denoising = False; c.max_bounces = 2; c.diffuse_bounces = 1; c.pixel_filter_type = 'BLACKMAN_HARRIS'; c.use_light_tree = True
    R.use_persistent_data = True; R.film_transparent = True; S.view_settings.view_transform = 'Raw'; v = bpy.context.view_layer; v.use_pass_z = v.use_pass_normal = v.use_pass_object_index = v.use_pass_diffuse_direct = v.use_pass_diffuse_indirect = v.use_pass_diffuse_color = v.use_pass_emit = True; f = R.image_settings; f.media_type = 'MULTI_LAYER_IMAGE'; f.color_depth = '16'; f.exr_codec = 'ZIP'; return S
def number(T, spot):
    """every thing gets its own number, so that the pen draws a line where one ends; from 128 up: the coloured ones"""
    i = j = 0; one = {}; plain = PLAIN | {x[1:] for x in spot if x[0] == '!'}; spot = {x.lstrip('!') for x in spot}  # !name: its colour without any ink on it
    for o in T['col'].all_objects:
        n = o.name.split('.')[0]
        if n in spot: o.pass_index = 255 if n in plain else 128 + j % 120; j += 1
        elif n in JOIN: o.pass_index = one.setdefault((n, o.parent and o.parent.name), 10 + i % 110); i += 1
        elif n in FLOOR: o.pass_index = 1
        else: o.pass_index = 10 + i % 110; i += 1
    if spot and not j: print('  no thing called', spot, 'here:', ' '.join(sorted({o.name.split('.')[0] for o in T['col'].all_objects})))
def pose(S, p, u):
    T = CU.place(S, p['stage']); K = T['K']; f = vars(F).get('mv_' + p['stage']) if p['stage'] in vars(F) else getattr(CU, 'mv_' + p['stage'], None); f and f(T, K, p['k'], u); e = u * u * (3 - 2 * u) * .4 + u * .6; q = [np.array(x, float) + (np.array(y, float) - np.array(x, float)) * e for x, y in zip(p['a'], p['b'])]; K.look(T['cam'], tuple(q[0]), tuple(q[1]), lens=p['lens'][0] + (p['lens'][1] - p['lens'][0]) * e); T['cam'].data.dof.use_dof = False; return T
def film(path): bpy.context.scene.render.filepath = path; bpy.ops.render.render(write_still=True); R = pen.read(path); os.remove(path); return R
def paper(R): return (R['Diffuse Direct'] + .8 * R['Diffuse Indirect']).mean(-1) * R['Diffuse Color'].mean(-1)
def draw(R, p, norm, i, out, w):
    I = np.rint(R['Object Index']); t = paper(R) / norm + 3. * (R['Emission'].mean(-1) > .3); t = np.where(I >= 128, .46 + .5 * np.minimum(t, 1), t); n = R['Combined'].shape[:2]; R = dict(R); R['Diffuse Direct'] = np.repeat(t[..., None], 3, -1).astype(f32); R['Diffuse Color'] = np.ones_like(R['Diffuse Direct']); c, J, _ = pen.ink(R, boil=i // 3 % 3, sky=p['sky'], horizon=p['hz'], power=math.pi / (.40 * .92)); c = np.where(J == 255, 0, c)
    h = round(c.shape[0] * w / c.shape[1]); f = lambda a: cv2.resize(a.astype(f32), (w, h), interpolation=cv2.INTER_AREA); m = f((J >= 128).astype(np.uint8)); cv2.imwrite(out, (np.dstack([0 * m, m, f(c)]) * 255).astype(np.uint8))
if __name__ == '__main__':
    a = sys.argv[1:]; k = .75
    if '--k' in a: q = a.index('--k'); k = float(a[q + 1]); del a[q:q + 2]
    F = load(a[0]); dst = Path(a[1]); dst.mkdir(parents=True, exist_ok=True); import subprocess
    os.environ.pop('INK_SHOOT'); D = json.loads(subprocess.run([sys.executable, str(H / 'story.py'), a[0], '-', 'plan'], capture_output=True, text=True, check=True).stdout.splitlines()[-1]); S = dict(b=bpy, P={}); sc = None
    for x in a[2:] or list(D):
        n, _, u = x.partition(':'); p = inkkit.PANELS[n]; w, h, secs = D.get(n, (1000, 1840, 4.)); p['k'].setdefault('secs', secs); p['k']['secs'] = secs; t0 = time.time()
        if sc is None: sc = setup(round(w * k), round(h * k), getattr(F, 'SAMPLES', 12))
        sc.render.resolution_x, sc.render.resolution_y = round(w * k), round(h * k); T = CU.place(S, p['stage']); number(T, p['spot']); tmp = str(dst / f'{n}.exr')
        pose(S, p, .5 if not u else float(u)); R = film(tmp); q = paper(R)[np.rint(R['Object Index']) > 0]; norm = float(np.percentile(q, 90)) / 2 ** p['ex'] + 1e-6; N = max(1, round(secs * 12))
        if u: draw(R, p, norm, 0, str(dst / f'{n}-0000.png'), w); print(n, round(time.time() - t0, 1), 's', flush=True); continue
        for i in range(0, N, p['step']):
            o = dst / f'{n}-{i // p["step"]:04d}.png'
            if not o.exists(): pose(S, p, i / max(1, N - 1)); draw(film(tmp), p, norm, i, str(o), w)
        print(n, N // p['step'], 'pictures', round(time.time() - t0, 1), 's', flush=True)
