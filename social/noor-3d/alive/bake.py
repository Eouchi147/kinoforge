"""Bakes the people and animals of the living scenes into small moving meshes (cast/<name>.npz), from Microsoft Rocketbox (MIT licence).
   python3 bake.py <rocketbox folder> man-cord:walk ...   The scenes read them with cast.py; this file is only needed to add somebody."""
import bpy, os, sys, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
AV = {'m19': 'Avatars/Adults/Male_Adult_19', 'm21': 'Avatars/Adults/Male_Adult_21', 'm15': 'Avatars/Adults/Male_Adult_15', 'f10': 'Avatars/Adults/Female_Adult_10', 'f06': 'Avatars/Adults/Female_Adult_06'}
def fresh(): bpy.ops.wm.read_factory_settings(use_empty=True); bpy.context.scene.render.fps = 30
def fbx(p, anim):
    old = set(bpy.data.objects); bpy.ops.import_scene.fbx(filepath=p, use_anim=anim)
    new = [o for o in bpy.data.objects if o not in old]
    return next(o for o in new if o.type == 'ARMATURE'), [o for o in new if o.type == 'MESH']
def person(root, who, anim):
    fresh(); arm, me = fbx(f'{root}/Assets/{AV[who]}/Export/{os.path.basename(AV[who])}.fbx', False)
    src, _ = fbx(f'{root}/Assets/Animations/{anim}.fbx', True)
    pre = next(b.name for b in src.pose.bones if b.name.endswith('Pelvis'))[:-6]
    for b in arm.pose.bones:
        n = pre + b.name.split(' ', 1)[-1]  # a child's bones are called Bip02
        if n not in src.pose.bones: continue
        c = b.constraints.new('COPY_ROTATION'); c.target = src; c.subtarget = n
        if n.endswith('Pelvis'): c = b.constraints.new('COPY_LOCATION'); c.target = src; c.subtarget = n
    f0, f1 = src.animation_data.action.frame_range
    return arm, me[0], src, f0, f1
def frames(arm, me, src, f0, f1, n, bone='Bip01 Pelvis'):
    """n meshes along the loop [f0, f1), standing on the spot: the walked distance is taken out and returned as the stride"""
    S = bpy.context.scene; at = lambda: np.array(src.matrix_world @ src.pose.bones[bone].head)
    S.frame_set(int(f0)); a = at(); S.frame_set(int(f1)); d = at() - a; V = []
    for i in range(n):
        f = f0 + (f1 - f0) * i / n; S.frame_set(int(f), subframe=f - int(f)); dg = bpy.context.evaluated_depsgraph_get()
        e = me.evaluated_get(dg); m = e.to_mesh(); v = np.empty(len(m.vertices) * 3, np.float32); m.vertices.foreach_get('co', v); v = v.reshape(-1, 3)
        M = np.array(me.matrix_world); v = v @ M[:3, :3].T + M[:3, 3]; e.to_mesh_clear(); v[:, :2] -= d[:2] * i / n; V.append(v)
    return np.array(V), float(-d[1]), (f1 - f0) / S.render.fps
def rig(p):
    """an animal at rest: points, faces, uv, weights and its bones, all in world metres"""
    fresh(); arm, me = fbx(p, False); me = me[0]; m = me.data; M = np.array(me.matrix_world); A = np.array(arm.matrix_world)
    v = np.empty(len(m.vertices) * 3); m.vertices.foreach_get('co', v); v = v.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]
    B = [b.name for b in arm.data.bones]; ix = {b: i for i, b in enumerate(B)}; W = np.zeros((len(v), len(B)))
    for p_ in m.vertices:
        for g in p_.groups:
            n = me.vertex_groups[g.group].name
            if n in ix: W[p_.index, ix[n]] = g.weight
    W /= np.maximum(W.sum(1, keepdims=True), 1e-9); w4 = lambda x: (A @ np.array([*x, 1.]))[:3]
    uv = np.empty(len(m.loops) * 2, np.float32); m.uv_layers[0].data.foreach_get('uv', uv)
    sh = lambda s: s.split(' ', 1)[-1]
    return dict(v=v, faces=[tuple(p_.vertices) for p_ in m.polygons], uv=uv, w=W, bones=[sh(b) for b in B], par=[sh(b.parent.name) if b.parent else None for b in arm.data.bones], head=np.array([w4(b.head_local) for b in arm.data.bones]))
def turned(r, ang, move=None): T = skin(r, ang, move)[1]; return np.array([T[b][:3] for b in r['bones']])
def skin(r, ang, move=None):
    """turns every bone by ang[bone] = (x, y, z) radians about its own head, in the world's axes, parents first; move = shift of the whole body"""
    T = {}; out = np.zeros_like(r['v'])
    for i, b in enumerate(r['bones']):
        a = ang.get(b); L = np.eye(4)
        if a is not None:
            x, y, z = a; cx, sx, cy, sy, cz, sz = math.cos(x), math.sin(x), math.cos(y), math.sin(y), math.cos(z), math.sin(z)
            R = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
            L[:3, :3] = R; L[:3, 3] = r['head'][i] - R @ r['head'][i]
        P = T.get(r['par'][i], np.eye(4))
        if r['par'][i] is None and move is not None: P = np.eye(4); P[:3, 3] = move
        T[b] = P @ L; w = r['w'][:, i]
        if w.any(): k = w > 0; out[k] += w[k, None] * (r['v'][k] @ T[b][:3, :3].T + T[b][:3, 3])
    return out, T
LEGS = {'front': ('UpperArm', 'Forearm', 'Hand', 'Finger0', 'Finger01'), 'hind': ('Thigh', 'Calf', 'Foot', 'Toe0', 'Toe01')}
def walk(r, n=36, stride=1.9, duty=.64, lift=.16, lag=.13, bob=.025, roll=.03, nod=.05, tail=.15, fold=(1.0, .75), neck=0.):
    """one walking cycle: the feet stay where they stand, knees fold forward in the swing, both legs of a side nearly together as camels go"""
    from scipy.optimize import least_squares
    H = dict(zip(r['bones'], r['head'])); fr = []; ph = {('hind', 'L'): 0., ('front', 'L'): lag, ('hind', 'R'): .5, ('front', 'R'): .5 + lag}; warm = {}
    def chain(kind, side, a, base):  # joints of a leg in the (y, z) plane after turning
        names = [f'{side} {x}' for x in LEGS[kind] if f'{side} {x}' in H]; P = [H[x][1:].copy() for x in names]; o = np.array(base) - (H[names[0]][1:] - H[names[0]][1:]); t = 0.; Q = [P[0] + o]
        for i in range(len(names) - 1):
            t += a[i]; d = P[i + 1] - P[i]; c, s = math.cos(t), math.sin(t); Q.append(Q[-1] + np.array([c * d[0] - s * d[1], s * d[0] + c * d[1]]))
        return Q, t + a[-1]
    for f in range(n * 2):  # twice round, the second is kept: the start is then smooth
        u = (f % n) / n; w = 2 * math.pi * u; up = bob * math.cos(2 * w) - bob * 1.2; ang = {}; rl = roll * math.sin(w)
        pitch = .008 * math.sin(2 * w)
        for (kind, side), p0 in ph.items():
            names = [f'{side} {x}' for x in LEGS[kind] if f'{side} {x}' in H]; q = (u - p0) % 1.; foot = H[names[-1]][1:].copy(); rest = foot.copy()
            if q < duty: k = q / duty; y = (k - .5) * stride * duty; z = 0.; sw = 0.
            else: k = (q - duty) / (1 - duty); e = k * k * (3 - 2 * k); y = (.5 - e) * stride * duty; z = lift * math.sin(math.pi * k) ** 1.3; sw = math.sin(math.pi * min(1, k * 1.25)) ** 1.0 if k < .8 else 0.
            foot += (y, z); pref = np.zeros(len(names))
            if kind == 'front': pref[1] = -.35 * fold[0] * sw; pref[2] = 1.25 * fold[0] * sw; pref[3] = .5 * sw
            else: pref[1] = .55 * fold[1] * sw; pref[2] = -.7 * fold[1] * sw; pref[3] = .5 * sw
            tilt = (.5 * sw if q >= duty else (.35 * max(0, (q / duty - .82) / .18)))
            def res(a):
                Q, t = chain(kind, side, a, (0, up)); return np.concatenate([(Q[-1] - foot) * 30, [(t - tilt) * 1.2], (a - pref) * np.array([.35, .5, .5, .5, .1])[:len(names)], np.maximum(0, (-a[2:3] - .05) if kind == 'front' else (a[2:3] - .12)) * 6])
            s = least_squares(res, warm.get((kind, side), pref)); warm[(kind, side)] = s.x
            for x, b in zip(s.x, names): ang[b] = (x, 0, 0)
        ang['Spine2'] = (pitch, rl * .4, 0); ang['Spine'] = (0, rl * .5, .02 * math.sin(w))
        g = nod * math.sin(2 * w + .6); ang['Neck'] = (g * .6 + neck, 0, .02 * math.sin(w)); ang['Neck1'] = (g * .5 + neck, 0, 0); ang['Neck2'] = (-g * .5 - neck, 0, .02 * math.sin(w + .5)); ang['Head'] = (-g * .7 - neck * .6, 0, 0)
        ang['Tail'] = (-1.15 * r.get('hang', 1.), 0, tail * math.sin(w)); ang['Tail1'] = (-.2, 0, tail * 1.3 * math.sin(w - .7)); ang['Tail2'] = (-.05, 0, tail * 1.5 * math.sin(w - 1.4))
        if f >= n: fr.append(turned(r, ang, (0, 0, up)))
    return np.array(fr, np.float32)
def person_rig(root, who):
    fresh(); f = f'{root}/Assets/{AV[who]}/Export/{os.path.basename(AV[who])}.fbx'; r = rig(f)
    fresh(); arm, me = fbx(f, False); m = me[0].data; r['mi'] = np.array([p.material_index for p in m.polygons]); r['mats'] = [x.name for x in m.materials]; return r
def moves(root, who, r, anims, fps=24, longest=96):
    """for every animation the turn and shift of each bone from rest, on the spot: {name: (T [frames, bones, 3, 4], stride, seconds, loop)}"""
    out = {}
    for a in anims:
        arm, me, src, f0, f1 = person(root, who, a); S = bpy.context.scene; n = round((f1 - f0) / 30 * fps); loop = n <= longest
        if not loop: f1 = f0 + longest * 30 / fps; n = longest
        A = np.array(arm.matrix_world); at = lambda: np.array(src.matrix_world @ src.pose.bones['Bip01 Pelvis'].head)
        S.frame_set(int(f0)); p0 = at(); S.frame_set(int(f1)); d = (at() - p0) if loop else np.zeros(3); d[2] = 0
        rest = {b.name: np.linalg.inv(A @ np.array(b.matrix_local)) for b in arm.data.bones}; T = np.zeros((n, len(r['bones']), 3, 4), np.float32); names = [b.name for b in arm.data.bones]
        for i in range(n):
            f = f0 + (f1 - f0) * i / n; S.frame_set(int(f), subframe=f - int(f)); bpy.context.view_layer.update(); sh = np.eye(4); sh[:3, 3] = -d * i / n
            for j, b in enumerate(names): T[i, j] = (sh @ A @ np.array(arm.pose.bones[b].matrix) @ rest[b])[:3]
        out[os.path.basename(a).replace('.max', '')] = (T, float(-d[1]), n / fps, loop); print(who, a, n, round(float(-d[1]), 2), flush=True)
    return out
def apply(T, v, w): return np.einsum('nij,nj->ni', np.einsum('nb,bij->nij', w, T[:, :3, :3]), v) + w @ T[:, :3, 3]
def stand(r, n=144, base=None, head=(0, 0, 0), chew=.06, look=.12, seed=0, move=(0, 0, 0)):
    """standing (or lying, with base = angles) and alive: it breathes, looks about, chews, flicks an ear and the tail. A closed loop."""
    fr = []; h = np.array(head, float)
    for f in range(n):
        w = 2 * math.pi * f / n; g = lambda k, p=0.: math.sin(k * w + p + seed); a = dict(base or {}); tail_ = r.get('hang', 1.); add = lambda b, x: a.__setitem__(b, tuple(np.array(a.get(b, (0, 0, 0)), float) + x))
        l = look * (g(1) + .5 * g(2, 1.3)); add('Neck', (h[0] * .5 + .02 * g(2, 2), 0, l * .4)); add('Neck1', (h[0] * .3, 0, l * .3)); add('Neck2', (h[1], 0, l * .3)); add('Head', (h[2] + .03 * g(1, 1) + .012 * g(9), 0, l * .4)); add('Xtra Mouth', (-chew * (.5 + .5 * g(9)), 0, chew * .5 * g(9, 1)))
        fl = max(0, g(3, .7)) ** 12 * .7; add('Ponytail1', (0, 0, -fl)); add('Ponytail2', (0, 0, fl * .4)); add('Tail', (-1.2 * tail_, 0, .10 * g(2))); add('Tail1', (-.15, 0, .18 * g(2, -.7))); add('Tail2', (-.05, 0, .22 * g(2, -1.4)))
        fr.append(turned(r, a, move))
    return np.array(fr, np.float32)
def kneel():
    a = {}
    for s in 'LR': k = 1 if s == 'L' else -1; a[f'{s} UpperArm'] = (-.30, 0, 0); a[f'{s} Forearm'] = (-1.34, .06 * k, 0); a[f'{s} Hand'] = (3.12, 0, 0); a[f'{s} Finger0'] = (.3, 0, 0); a[f'{s} Thigh'] = (-.75, .10 * k, 0); a[f'{s} Calf'] = (1.75, 0, 0); a[f'{s} Foot'] = (-2.45, 0, 0); a[f'{s} Toe0'] = (.9, 0, 0)
    return a
def normals(V, F):
    T = np.array([t for f in F for t in ((f[0], f[i], f[i + 1]) for i in range(1, len(f) - 1))]); N = np.zeros_like(V); a = V[T]; n = np.cross(a[:, 1] - a[:, 0], a[:, 2] - a[:, 0])
    for i in range(3): np.add.at(N, T[:, i], n)
    return N / (np.linalg.norm(N, axis=1, keepdims=True) + 1e-12)
def save(name, r, parts, moves_, extra=None):
    """rest points, four bone weights each, faces, uv, a part number and a material number for every face; the moves as bone turns"""
    v = r['v']; W = r['w']; F = list(r['faces']); U = [r['uv'].reshape(-1, 2)]; mi = list(r.get('mi', [0] * len(F))); mats = list(r.get('mats', ['skin'])); pi = [0] * len(F); names = ['body']
    for pn, P, w in parts:
        for q, f, u, m in P:
            if m not in mats: mats.append(m)
            if pn not in names: names.append(pn)
            o = len(v); v = np.concatenate([v, q]); W = np.concatenate([W, w(q)]); F += [tuple(i + o for i in x) for x in f]; U.append(np.asarray(u, np.float32).reshape(-1, 2)); mi += [mats.index(m)] * len(f); pi += [names.index(pn)] * len(f)
    k = np.argsort(-W, 1)[:, :4]; w4 = np.take_along_axis(W, k, 1); w4 /= w4.sum(1, keepdims=True); d = dict(v=v.astype(np.float32), wi=k.astype(np.uint8), ww=w4.astype(np.float32), fl=np.concatenate(F).astype(np.int32), fn=np.array([len(f) for f in F], np.uint8), uv=np.concatenate(U).astype(np.float32), mi=np.array(mi, np.uint8), pi=np.array(pi, np.uint8), mats=np.array(mats), parts=np.array(names), bones=np.array(r['bones']), head=r['head'].astype(np.float32))
    for a, (T, st, sec, loop) in moves_.items(): d['T_' + a] = np.asarray(T, np.float32); d['i_' + a] = np.array([st, sec, loop], np.float32)
    d.update(extra or {}); os.makedirs(HERE + '/cast', exist_ok=True); np.savez_compressed(f'{HERE}/cast/{name}.npz', **d); print(name, len(v), 'points', os.path.getsize(f'{HERE}/cast/{name}.npz') // 1024, 'KB', flush=True)
MEN = ['walk/m_walk_neutral', 'walk/m_walk_neutral_02', 'walk/m_walk_slow_01', 'walk/m_walk_stroll_01'] + ['all_animations_max_motextr_static/' + x + '.max' for x in ('m_gestic_talk_neutral_01', 'm_gestic_talk_relaxed_01', 'm_gestic_listen_neutral_01', 'm_idle_look_around_01', 'm_crouch_gestic', 'm_crouch_idle', 'm_work_table', 'm_work_mid', 'm_sit_chair_idle_neutral_01', 'm_sit_chair_gestic_thoughtful', 'm_gestic_presentation_right_01', 'm_hold_bag_idle')]
WOMEN = ['walk/f_walk_neutral', 'walk/f_walk_slow_01', 'walk/f_walk_stroll_01'] + ['all_animations_max_motextr_static/' + x + '.max' for x in ('f_idle_look_around_01', 'f_gestic_talk_neutral_01', 'f_hold_bag_idle_01', 'f_idle_neutral_02', 'f_crouch_idle')]
CLOAKED = {'m19': ['m_walk_neutral', 'm_walk_slow_01', 'm_gestic_listen_neutral_01'], 'm15': ['m_walk_stroll_01', 'm_walk_neutral_02', 'm_idle_look_around_01']}
def ride(r, n=36):
    """astride a camel or a horse, swaying with its steps, one hand forward on the rein, the other holding a spear upright. The seat is at the pelvis' height"""
    fr = []
    for f in range(n):
        w = 2 * math.pi * f / n; g = lambda k, p=0.: math.sin(k * w + p); sw = .05 * g(2); a = {'Spine': (.06 + sw, 0, 0), 'Spine1': (-sw * .5, .02 * g(1), 0), 'Spine2': (-.02, .02 * g(1), .03 * g(1)), 'Neck': (-.02 - sw * .4, 0, 0), 'Head': (.04, 0, .05 * g(1, 1))}
        for s, k in (('L', 1), ('R', -1)): a[f'{s} Thigh'] = (-1.02 - sw, .52 * -k, 0); a[f'{s} Calf'] = (1.0, .42 * k, 0); a[f'{s} Foot'] = (-.05, 0, 0)
        a['L UpperArm'] = (-.45, .62, 0); a['L Forearm'] = (-.75, .10, -.35); a['R UpperArm'] = (-.35, -.42, 0); a['R Forearm'] = (-1.0, .05, .15); fr.append(turned(r, a))
    return np.array(fr, np.float32)
def nape(v, faces):
    """the head cloth wound once round the back of the head and the neck, under the turban: rest points v and the faces of the head"""
    import wear; hv = v[sorted({i for f in faces for i in f})]; hv = hv[hv[:, 2] > 1.42]; n, m = 22, 56; w = np.linspace(-2.25, 2.25, m); zs = np.linspace(1.785, 1.475, n); E = np.zeros((n, m, 3)); R = np.zeros((n, m)); mid = np.array([0, -.01])
    for i, z in enumerate(zs):
        for j, x in enumerate(w): d = np.array([math.sin(x), math.cos(x)]); s = hv[np.abs(hv[:, 2] - z) < .022][:, :2] - mid; R[i, j] = np.clip((s @ d)[np.abs(s @ np.array([d[1], -d[0]])) < .025].max(initial=.062), .062, .135)
    for _ in range(4): R[1:-1] = np.maximum(R[1:-1], (R[:-2] + 2 * R[1:-1] + R[2:]) / 4); R[:, 1:-1] = (R[:, :-2] + 2 * R[:, 1:-1] + R[:, 2:]) / 4
    for i, z in enumerate(zs):
        k = i / (n - 1); f = np.sin(k * 21 + 1.1 * w + .9 * np.sin(1.7 * w)) * (.0042 + .004 * k) + .003 * np.sin(k * 38 - 2.3 * w); r = R[i] + .013 + .010 * k ** 2 + f; E[i] = np.stack([r * np.sin(w), mid[1] + r * np.cos(w), z - .020 * np.cos(w) * k + .006 * np.sin(2.2 * w + 3 * k)], 1)
    return [wear.grid(E, 'turban', False, (5, 2))]
def seam(v, faces, z=1.70):
    """closes the gap that the old head cord left in the kerchief: a strip of cloth between the two open edges above the height z"""
    import collections, wear; key = lambda i: tuple(np.round(v[i], 4)); E = collections.Counter(tuple(sorted((key(a), key(b)))) for f in faces for a, b in zip(f, tuple(f[1:]) + tuple(f[:1]))); G = collections.defaultdict(list); seen = set(); L = []
    for (a, b), c in E.items():
        if c == 1: G[a].append(b); G[b].append(a)
    for s in list(G):
        q = [] if s in seen else [s]; l = []; seen.add(s)
        while q: x = q.pop(); l.append(x); n = [y for y in dict.fromkeys(G[x]) if y not in seen]; seen.update(n); q += n
        if l and min(x[2] for x in l) > z: L.append(np.array(l))
    lo, hi = sorted(L, key=lambda l: l[:, 2].mean()); w = np.linspace(-math.pi, math.pi, 49)[:-1]
    def ring(l): c = lo.mean(0); a = np.arctan2(l[:, 0] - c[0], l[:, 1] - c[1]); k = np.argsort(a); return np.stack([np.interp(w, a[k], l[k, i], period=2 * math.pi) for i in range(3)], 1)
    a, b = ring(lo), ring(hi); return [wear.grid(np.stack([a * (1 - k) + b * k + (a - a.mean(0)) * [1, 1, 0] * .16 * math.sin(math.pi * k) - [0, 0, .004 * (1 - k)] for k in np.linspace(0, 1, 6)]), 'turban', True, (5, .4))]
def napew(r):
    """follows the head above, the neck and shoulders below"""
    import wear
    def f(q): h = np.zeros((len(q), len(r['bones']))); h[:, r['bones'].index('Head')] = 1; k = np.clip((q[:, 2] - 1.50) / .12, 0, 1)[:, None]; return h * k + wear.dress(r, q) * (1 - k)
    return f
def more(name, pn, made, weights):
    """adds a piece of clothing to a figure that is already saved, as part pn"""
    p = f'{HERE}/cast/{name}.npz'; d = dict(np.load(p)); mats = [str(x) for x in d['mats']]; o = len(d['v'])
    for q, f, u, m in made:
        W = weights(q); k = np.argsort(-W, 1)[:, :4]; w4 = np.take_along_axis(W, k, 1); w4 /= w4.sum(1, keepdims=True)
        for key, x in dict(v=q, wi=k, ww=w4, fl=np.array(f).reshape(-1) + o, fn=np.full(len(f), 4), uv=np.asarray(u), mi=np.full(len(f), mats.index(m)), pi=np.full(len(f), list(d['parts']).index(pn))).items(): d[key] = np.concatenate([d[key], x.astype(d[key].dtype)])
        o += len(q)
    np.savez_compressed(p, **d); print(name, pn, o, 'points')
def people(root, who):
    import wear
    r = person_rig(root, who); uv = r['uv'].reshape(-1, 2); k = 0; keep = []; cu = []
    for i, f in enumerate(r['faces']):
        u = uv[k:k + len(f)].mean(0); z = r['v'][list(f)][:, 2].mean(); m = r['mi'][i]
        cord = who == 'm19' and m == 2 and u[1] > .76 and .29 < u[0] < .72; hat = who == 'm15' and m == 1 and u[1] < .36 and u[0] > .1 and (u[0] > .68 or u[1] > .2) and z > 1.70
        if not (cord or hat): keep.append(i); cu.append(uv[k:k + len(f)])
        k += len(f)
    F0 = r['faces']; r['faces'] = [F0[i] for i in keep]; r['mi'] = r['mi'][keep]; r['uv'] = np.concatenate(cu).reshape(-1); near = lambda q: wear.dress(r, q); P = []
    def head(q): w = np.zeros((len(q), len(r['bones']))); w[:, r['bones'].index('Head')] = 1; return w
    if who[0] == 'm':
        c = np.array([0, -.029, 1.762 if who == 'm19' else 1.755]); a, b = (.094, .116) if who == 'm19' else (.091, .112); P.append(('turban', wear.turban(c, a, b, .10, 'turban', 3 if who == 'm19' else 8), head))
        P.append(('band', wear.turban(c, a, b, .06, 'band', 5, turns=2, h=.022, thick=.011), head))
        if who == 'm19': P.append(('band', seam(r['v'], [f for f, m in zip(r['faces'], r['mi']) if m == 2]), head))
        if who == 'm15':
            t = np.linspace(0, math.pi / 2, 12); w = np.linspace(0, 2 * math.pi, 40, endpoint=False); D = np.stack([.090 * np.cos(t)[:, None] * np.cos(w), .111 * np.cos(t)[:, None] * np.sin(w), np.repeat(.075 * np.sin(t)[:, None], 40, 1)], -1) + c; D[..., 2] += .004 * np.sin(D[..., 0] * 90 + D[..., 1] * 50); P.append(('turban', [wear.grid(D, 'turban', True, (4, 3))], head))
            y = np.linspace(0, 1, 12); C = np.stack([.02 + .015 * np.sin(y * 5), .085 + .035 * np.sin(y * 2.6), 1.76 - .36 * y], 1); P.append(('turban', [wear.tube(C, .030 + .008 * np.sin(y * 9), 'turban', 10, squash=1.5, uv=(2, 6))], near))
            P.append(('turban', nape(r['v'], [f for f, m in zip(r['faces'], r['mi']) if m == 1]), napew(r)))
        # the end of the head cloth drawn over nose and mouth against the dust
        q = r['v']; hv = q[sorted({i for f, m in zip(r['faces'], r['mi']) if m == 1 for i in f})]; hv = hv[hv[:, 2] > 1.45]; w = np.linspace(-2.1, 2.1, 40); zs = np.linspace(1.50, 1.672, 12); E = np.zeros((12, 40, 3))
        for i, z in enumerate(zs):
            for j, x in enumerate(w): d = np.array([math.sin(x), -math.cos(x)]); s = hv[np.abs(hv[:, 2] - z) < .03][:, :2] - [0, -.02]; E[i, j] = [*(np.array([0, -.02]) + d * (np.clip((s @ d)[(np.abs(s @ np.array([d[1], -d[0]])) < .03)].max(initial=.06), .06, .16) + .011)), z + .012 * math.cos(x) - .004]
        for _ in range(3): E[1:-1] = (E[:-2] + 2 * E[1:-1] + E[2:]) / 4; E[:, 1:-1] = (E[:, :-2] + 2 * E[:, 1:-1] + E[:, 2:]) / 4
        ang = np.arctan2(E[..., 0], -E[..., 1]); E += np.stack([E[..., 0], E[..., 1], 0 * E[..., 2]], -1) * (.05 * np.sin(E[..., 2] * 260 + ang * 2.5))[..., None]; P.append(('veil', [wear.grid(E, 'veil', False, (3, 1.2))], head))
    if who[0] == 'm':
        P.append(('burden', [wear.sack((.02, .27, 1.33), (.52, .36, .66), 'hessian', 4, sag=.5), wear.tube([(-.16, .12, 1.46), (-.13, -.10, 1.40), (-.12, -.16, 1.22), (-.15, -.02, 1.05), (-.16, .14, 1.06)], .012, 'rope', 6), wear.tube([(.16, .12, 1.46), (.13, -.10, 1.40), (.12, -.16, 1.22), (.15, -.02, 1.05), (.16, .14, 1.06)], .012, 'rope', 6)], lambda q: np.eye(len(r['bones']))[np.full(len(q), r['bones'].index('Spine2'))]))
    M = moves(root, who, r, MEN if who[0] == 'm' else WOMEN); X = {}
    if who[0] == 'm': M['ride'] = (ride(r), 0, 1.5, 1)
    if who[0] == 'm':  # a spear, upright in the right hand of a rider
        j = r['bones'].index('R Hand'); A = M['ride'][0][0][j]; h = A[:, :3] @ r['head'][j] + A[:, 3] + [0, -.07, -.03]; q = [wear.tube([h + [0, 0, -1.0], h + [0, .02, 1.35]], .013, 'wood', 8), wear.tube([h + [0, .02, 1.33], h + [0, .02, 1.40], h + [0, .02, 1.62]], [.016, .030, .002], 'iron', 6, squash=.4)]
        q = [((p_ - A[:, 3]) @ A[:, :3], f_, u_, m_) for p_, f_, u_, m_ in q]; P.append(('spear', q, lambda q_, j=j: np.eye(len(r['bones']))[np.full(len(q_), j)]))
    for a in CLOAKED.get(who, []):
        T, st, sec, loop = M[a]; T = np.asarray(T, float); V = np.array([apply(t, r['v'], r['w']) for t in T]); Ns = [normals(v, r['faces']) for v in V]; robe = [f for f, m_ in zip(r['faces'], r['mi']) if m_ == 0]; ro = np.array(sorted({i for f in robe for i in f})); ix_ = {v: i for i, v in enumerate(ro)}; tri = np.array([[ix_[f[0]], ix_[f[i]], ix_[f[i + 1]]] for f in robe for i in range(1, len(f) - 1)]); more = lambda x: np.concatenate([x, x[tri].mean(1), (x[tri[:, 0]] + x[tri[:, 1]]) / 2]); unit = lambda x: x / (np.linalg.norm(x, axis=1, keepdims=True) + 1e-9); v0, f, u, sh, flat, hold = wear.cloak(V[0][ro]); nu = sh[1]; j = r['bones'].index('Spine2'); sq = lambda t: np.vstack([t[j], [0, 0, 0, 1]]); inv = np.linalg.inv(sq(T[0]))
        pin = [np.array([(sq(t) @ inv @ np.array([*x, 1.]))[:3] for x in v0[hold]]) for t in T]; B_ = [more(x[ro]) for x in V]; N_ = [unit(more(x[ro])) for x in Ns]; ax = lambda b: np.median(b[b[:, 2] > .8][:, :2], axis=0); keep = [((b[:, :2] - ax(b)) * n[:, :2]).sum(1) > .012 for b, n in zip(B_, N_)]; hide = lambda b, k: np.where(k[:, None], b, b * [1, 1, 0] - [0, 0, 5.]); C = wear.drape([hide(b, k) for b, k in zip(B_, keep)], N_, v0, sh, flat, hold, pin, loops=3 if loop else 1, wind=(.10, .35 * st / sec / 1.4 if loop else .12, 0)); X['C_' + a] = C.astype(np.float16); X['cf'] = np.array(f, np.int32); X['cu'] = np.array(u, np.float32); X['cr'] = np.stack([flat[:, 0], np.full(len(flat), .55), 1.45 - flat[:, 1]], 1).astype(np.float32); print('cloak', a, C.shape, flush=True)
    save({'m19': 'man', 'm15': 'elder', 'f10': 'woman', 'm21': 'man2'}[who], r, P, M, X)
def animals(root):
    import wear
    A = f'{root}/Assets/Animals/'; get = lambda n: rig(f'{A}{n}/Export/{n}.fbx')
    r = get('Camel_OneHump_01'); r['mats'] = ['camel']; near = lambda q, r=r: wear.dress(r, q, 10, only=lambda x: x[2] > .95 and -.75 < x[1] < .95)
    def hd(q, r=r): w = np.zeros((len(q), len(r['bones']))); w[:, r['bones'].index('Head')] = 1; return w
    H, tie = wear.halter(r); P = [('halter', H, hd)] + [(k, wear.load(r, k, i), near) for i, k in enumerate(('sacks', 'silk', 'jars', 'rugs', 'ride'))]
    save('camel', r, P, {'walk': (walk(r), 1.9, 1.5, 1), 'stand': (stand(r), 0, 6, 1), 'low': (stand(r, base=kneel(), move=(0, 0, -.95), seed=2, look=.25), 0, 6, 1), 'proud': (stand(r, n=96, head=(-.12, -.1, .25), chew=.12, look=.10, seed=4), 0, 4, 1)}, dict(tie=tie))
    for n, f, w, hang in (('goat', 'Goat_Brown_01', dict(n=22, stride=.75, lift=.07, lag=.25, bob=.01, duty=.62, nod=.04, neck=-.10), .1), ('goat2', 'Goat_White_01', dict(n=22, stride=.75, lift=.07, lag=.25, bob=.01, duty=.62, nod=.04, neck=-.12), .1), ('sheep', 'Sheep_White_01', dict(n=20, stride=.62, lift=.06, lag=.25, bob=.01, duty=.62, nod=.04), 1.), ('donkey', 'Donkey_Grey_01', dict(n=26, stride=1.25, lift=.1, lag=.25, bob=.012, duty=.62, nod=.04), 1.), ('horse', 'Horse_Brown_Saddle_01', dict(n=28, stride=1.7, lift=.14, lag=.25, bob=.015, duty=.62, nod=.05), .8), ('horse2', 'Horse_LightBrown_01', dict(n=28, stride=1.7, lift=.14, lag=.25, bob=.015, duty=.62, nod=.05), .8)):
        r = get(f); r['hang'] = hang; r['mats'] = [n]; D = [] if n != 'donkey' else [('panniers', wear.panniers(r), lambda q, r=r: wear.dress(r, q, 10))]
        M = {'walk': (walk(r, **w), w['stride'], w['n'] / 24, 1), 'stand': (stand(r, look=.25), 0, 6, 1)}
        if n in ('goat', 'goat2', 'sheep'): M['graze'] = (stand(r, head=(.55, .35, .25), chew=.14, look=.18, seed=3), 0, 6, 1)
        save(n, r, D, M)
    for n, f in (('hen', 'Bird_Chicken_Brown_01'), ('sparrow', 'Bird_Sparrow_01')): r = get(f); print(n, r['bones']); r['mats'] = [n]; save(n, r, [], {'rest': (np.array([turned(r, {})]), 0, 1, 1)})
if __name__ == '__main__':
    root = sys.argv[1]
    for w in sys.argv[2:]: animals(root) if w == 'animals' else people(root, w)
