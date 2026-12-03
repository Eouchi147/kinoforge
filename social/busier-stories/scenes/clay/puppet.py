"""Clay puppets for the cereal scene: two generic founders (one tall in a hoodie, one shorter in a shirt).
A puppet is posed from a flat dict of channels (see Puppet.pose). Face parts are pressed onto the head by raycast so
nothing floats: eyes with movable pupils and upper and lower lids, clay-strip brows, replacement mouths, nose, ears, hair.
Arms are clay sausages re-posed every pose through a two-bone IK; mitten hands with a thumb.
The puppets face -Y (the lens). 'L' and 'R' are screen-left and screen-right."""
import math
import numpy as np
from kit import (D, clamp, lerp, jit, uv_sphere, tube, mesh_obj, lid_mesh, empty, torus, ArmTube, ik_elbow, sweep, round_caps, catmull)

def _rx(a):
    from mathutils import Matrix
    return Matrix.Rotation(a, 3, 'X')
def _ry(a):
    from mathutils import Matrix
    return Matrix.Rotation(a, 3, 'Y')
def _rz(a):
    from mathutils import Matrix
    return Matrix.Rotation(a, 3, 'Z')

MOUTHS = ('sad', 'flat', 'hmm', 'smile', 'o', 'awe', 'grin')

class Puppet:
    def __init__(self, bpy, coll, name, spec, M):
        self.bpy, self.coll, self.name, self.sp, self.M = bpy, coll, name, spec, M
        self.world = {}
        self._build_body(); self._build_head(); self._build_arms()

    # ------------------------------------------------------------------------------------------ body
    def _build_body(self):
        bpy, coll, sp, M, nm = self.bpy, self.coll, self.sp, self.M, self.name
        self.chest = empty(bpy, nm + '_chest', coll)
        prof = sp['torso']                                   # [(z, half width, half depth)]
        smp = catmull([(0.0, 0.0, z, a, b) for z, a, b in prof], 40)
        C, A, B = smp[:, :3], smp[:, 3], smp[:, 4]
        C, A, B = round_caps(C, A, B, start=True, end=True)
        v, f = sweep(C, A, B, ring=40, lateral=(1, 0, 0))
        torso = mesh_obj(bpy, nm + '_torso', v, f, M['cloth'], coll, noise_amp=0.0007, noise_freq=45.0, seed=sp['seed'])
        torso.parent = self.chest
        self.torso = torso
        nk = tube(bpy, nm + '_neck', [(0, 0, sp['neck'] - 0.012), (0, 0, sp['neck']), (0, -0.002, sp['neck'] + 0.016)], [0.0105, 0.0098, 0.0095],
                  M['skin'], coll, n=10, ring=16, lateral=(1, 0, 0), seed=sp['seed'] + 1)
        nk.parent = self.chest
        sh, sw, dp = sp['sh'], sp['sw'], prof[-3][2]
        if sp['kind'] == 'hoodie':
            # the hood: a fat clay crescent round the back of the neck, and two drawstrings with knotted ends
            pts = [(-sw * 0.78, -dp * 0.55, sh + 0.004), (-sw * 0.80, dp * 0.35, sh + 0.010), (0.0, dp * 1.05, sh + 0.014), (sw * 0.80, dp * 0.35, sh + 0.010), (sw * 0.78, -dp * 0.55, sh + 0.004)]
            hood = tube(bpy, nm + '_hood', pts, [0.0070, 0.0105, 0.0125, 0.0105, 0.0070], M['cloth'], coll, n=36, ring=18, lateral=(0, 0, 1), noise_amp=0.0005, seed=sp['seed'] + 2)
            hood.parent = self.chest
            for s in (-1, 1):
                p0 = (s * 0.0085, -dp * 0.98, sh + 0.002); p1 = (s * 0.0105, -dp * 1.18, sh - 0.014); p2 = (s * 0.0125 + 0.002, -dp * 1.20, sh - 0.030 - (0.004 if s > 0 else 0.0))
                st = tube(bpy, nm + f'_string{s}', [p0, p1, p2], [0.0013, 0.0013, 0.0013], M['string'], coll, n=12, ring=8, lateral=(1, 0, 0), seed=sp['seed'] + 3)
                st.parent = self.chest
                kn = uv_sphere(bpy, nm + f'_knot{s}', 0.0022, M['string'], coll, seg=12, rings=8); kn.parent = self.chest; kn.location = p2
            # pocket seam line across the belly
            pk = tube(bpy, nm + '_seam', [(-sw * 0.62, -prof[1][2] * 1.0, 0.028), (0, -prof[1][2] * 1.07, 0.031), (sw * 0.62, -prof[1][2] * 1.0, 0.028)], [0.0012, 0.0012, 0.0012], M['cloth_d'], coll, n=14, ring=8, lateral=(0, 0, 1))
            pk.parent = self.chest
        else:
            # shirt: a collar of two pressed clay leaves, a placket strip and three buttons
            for s in (-1, 1):
                col = uv_sphere(bpy, nm + f'_collar{s}', 1.0, M['cloth_l'], coll, seg=20, rings=12, scale=(0.0115, 0.0045, 0.0070), noise_amp=0.0003, noise_freq=150.0, seed=sp['seed'] + 4)
                col.parent = self.chest; col.location = (s * 0.0105, -dp * 0.86, sh + 0.0045); col.rotation_euler = (D(-28), D(s * 30), D(s * -14))
            from mathutils import Vector
            from mathutils.bvhtree import BVHTree
            bv = BVHTree.FromPolygons([vv.co[:] for vv in torso.data.vertices], [tuple(pp.vertices) for pp in torso.data.polygons])
            pl = []
            for z in np.linspace(sh - 0.004, 0.012, 9):
                hit = bv.ray_cast(Vector((0, -0.2, z)), Vector((0, 1, 0)))
                if hit[0] is not None: pl.append((0.0, hit[0].y - 0.0003, z))
            plk = tube(bpy, nm + '_placket', pl, [0.0030] * len(pl), M['cloth_l'], coll, n=24, ring=10, lateral=(1, 0, 0), seed=sp['seed'] + 5)
            plk.parent = self.chest; plk.scale = (1.0, 0.45, 1.0)
            for k, z in enumerate((sh - 0.014, sh - 0.030, sh - 0.046)):
                hit = bv.ray_cast(Vector((0, -0.2, z)), Vector((0, 1, 0)))
                if hit[0] is None: continue
                bt = uv_sphere(bpy, nm + f'_button{k}', 1.0, M['button'], coll, seg=14, rings=8, scale=(0.0022, 0.0012, 0.0022))
                bt.parent = self.chest; bt.location = (0, hit[0].y - 0.0016, z)

    # ------------------------------------------------------------------------------------------ head
    def _build_head(self):
        from mathutils import Vector, Quaternion
        from mathutils.bvhtree import BVHTree
        bpy, coll, sp, M, nm = self.bpy, self.coll, self.sp, self.M, self.name
        R = sp['R']; hs = sp['hscale']; pear = sp['pear']
        self.head = empty(bpy, nm + '_headpivot', coll)
        HC = Vector((0.0, -0.002, sp['head_up']))             # head centre in the head frame
        self.HC = HC

        def shape(x, y, z):
            w = 1.0 + pear * max(0.0, -z) - 0.05 * max(0.0, z)
            yy = y * (0.94 if y < 0 else 1.0) * (1.0 + 0.04 * max(0.0, -z))
            return x * w * hs[0], yy * hs[1], z * hs[2]
        hm = uv_sphere(bpy, nm + '_head', R, M['skin'], coll, seg=56, rings=36, shape=shape, noise_amp=R * 0.014, noise_freq=55.0, seed=sp['seed'] + 10)
        hm.parent = self.head; hm.location = HC
        bv = BVHTree.FromPolygons([vv.co[:] for vv in hm.data.vertices], [tuple(pp.vertices) for pp in hm.data.polygons])

        def surf(u, v, push=0.0, dy=-1.0):
            d = Vector((u, dy, v)).normalized()
            loc, nrm, _, _ = bv.ray_cast(Vector((0, 0, 0)), d)
            if loc is None: loc = d * R; nrm = d
            return loc + nrm * push + HC, nrm
        self.surf = surf

        # eyes: white clay balls pressed into the face, nearly touching; glossy bead pupils; upper and lower lids
        er = sp['eye_r'] * R
        self.er = er
        self.eye_c, self.eyes, self.lid_u, self.lid_d, self.pupils = {}, {}, {}, {}, {}
        for side, s in (('L', -1), ('R', 1)):
            pnt, nrm = surf(s * sp['eye_u'], sp['eye_v'])
            c = pnt - nrm * er * sp.get('eye_in', 0.42)
            self.eye_c[side] = c
            ey = uv_sphere(bpy, f'{nm}_eye{side}', er, M['eye'], coll, seg=36, rings=24, noise_amp=er * 0.01, noise_freq=160.0, seed=sp['seed'] + 12)
            ey.parent = self.head; ey.location = c
            lv, lf = lid_mesh(er * 1.03, er * 1.15, seg=36, rings=10)
            lu = mesh_obj(bpy, f'{nm}_lidU{side}', lv, lf, M['skin'], coll, noise_amp=er * 0.01, noise_freq=200.0, seed=sp['seed'] + 13)
            lu.parent = ey
            ld = mesh_obj(bpy, f'{nm}_lidD{side}', [(x, y, -z) for x, y, z in lv], lf, M['skin'], coll, noise_amp=er * 0.01, noise_freq=200.0, seed=sp['seed'] + 14)
            ld.parent = ey
            pu = uv_sphere(bpy, f'{nm}_pupil{side}', 1.0, M['pupil'], coll, seg=24, rings=14, scale=(er * 0.36, er * 0.14, er * 0.36))
            pu.parent = self.head; pu.rotation_mode = 'QUATERNION'
            self.eyes[side], self.lid_u[side], self.lid_d[side], self.pupils[side] = ey, lu, ld, pu

        # nose and ears
        pnt, nrm = surf(0.0, sp['nose_v'])
        nr = R * sp.get('nose_r', 0.17)
        no = uv_sphere(bpy, nm + '_nose', nr, M['nose'], coll, seg=24, rings=16, scale=(1.0, 1.0, 0.92), noise_amp=nr * 0.03, noise_freq=120.0, seed=sp['seed'] + 15)
        no.parent = self.head; no.location = pnt + nrm * nr * 0.35
        for s in (-1, 1):
            d = Vector((s, 0.12, -0.05)).normalized(); loc, nrm2, _, _ = bv.ray_cast(Vector((0, 0, 0)), d)
            ea = uv_sphere(bpy, f'{nm}_ear{s}', 1.0, M['skin'], coll, seg=20, rings=14, scale=(R * 0.10, R * 0.15, R * 0.22), noise_amp=0.0003, noise_freq=150.0, seed=sp['seed'] + 16)
            ea.parent = self.head; ea.location = loc + HC + nrm2 * R * 0.02; ea.rotation_euler = (0, 0, D(s * 24))

        # brows: clay strips that slide and tilt on the forehead
        self.brows = {}
        bl = R * sp.get('brow_len', 0.50)
        for side, s in (('L', -1), ('R', 1)):
            pnt, nrm = surf(s * sp['brow_u'], sp['brow_v'], push=R * 0.012)
            pts = []
            for k in range(5):
                x = (k / 4 - 0.5) * bl
                pts.append((x, 0.75 * x * x / R, R * 0.035 * (1 - (2 * x / bl) ** 2)))
            br = tube(bpy, f'{nm}_brow{side}', pts, [R * 0.034, R * 0.052, R * 0.056, R * 0.052, R * 0.034], M['hair'], coll, n=18, ring=12, lateral=(0, 1, 0), noise_amp=0.00015, seed=sp['seed'] + 17)
            br.parent = self.head; br.rotation_mode = 'QUATERNION'
            up = Vector((0, 0, 1)); up = (up - nrm * up.dot(nrm)).normalized()
            qa = Vector((0, -1, 0)).rotation_difference(nrm)
            self.brows[side] = (br, pnt, nrm, up, qa, s)

        # replacement mouths: pressed-in lines and open shapes with a lip roll, teeth and tongue
        mv = sp['mouth_v']; mw = sp.get('mouth_w', 1.0)
        self.mouths = {k: [] for k in MOUTHS}
        def line(key, f_uv, u0, u1, rad=0.026, n=9):
            pts = []
            for k in range(n):
                u = lerp(u0, u1, k / (n - 1)) * mw
                pnt, nrm = surf(u, mv + f_uv(u / mw), push=-R * rad * 0.35)
                pts.append(tuple(pnt))
            radii = [R * rad * 0.55] + [R * rad] * (n - 2) + [R * rad * 0.55]
            ob = tube(bpy, f'{nm}_mouth_{key}', pts, radii, M['mouth'], coll, n=26, ring=10, lateral=(0, 1, 0), seed=sp['seed'] + 20)
            ob.parent = self.head; self.mouths[key].append(ob)
        line('sad', lambda u: 0.035 - 0.13 * (u / 0.25) ** 2, -0.25, 0.25)
        line('flat', lambda u: 0.012 * math.sin(u * 14), -0.19, 0.19)
        line('hmm', lambda u: -0.02 + 0.10 * (u / 0.22), -0.10, 0.22)
        line('smile', lambda u: -0.075 + 0.15 * (u / 0.34) ** 2, -0.34, 0.34, rad=0.028, n=11)

        def patch(key, tag, top, bot, w, mat, push, r0=0.0, r1=1.0, s0=0.0, s1=1.0, ns=16, nr=7):
            V, F = [], []
            for j in range(nr + 1):
                r = lerp(r0, r1, j / nr)
                for i in range(ns + 1):
                    sx = lerp(s0, s1, i / ns); u = lerp(-w, w, sx) * mw
                    v = lerp(top(u / mw), bot(u / mw), r)
                    pnt, nrm = surf(u, mv + v, push=R * push); V.append(tuple(pnt))
            for j in range(nr):
                for i in range(ns):
                    a = j * (ns + 1) + i; F.append((a, a + 1, a + ns + 2, a + ns + 1))
            ob = mesh_obj(bpy, f'{nm}_mouth_{key}_{tag}', V, F, mat, coll); ob.parent = self.head; self.mouths[key].append(ob)
        def lip(key, top, bot, w, rad=0.022, n=14):
            pts = []
            for k in range(n + 1):
                u = lerp(-w, w, k / n) * mw; pnt, _ = surf(u, mv + top(u / mw), push=R * 0.004); pts.append(tuple(pnt))
            for k in range(1, n):
                u = lerp(w, -w, k / n) * mw; pnt, _ = surf(u, mv + bot(u / mw), push=R * 0.004); pts.append(tuple(pnt))
            pts.append(pts[0])
            ob = tube(bpy, f'{nm}_mouth_{key}_lip', pts, [R * rad] * len(pts), M['lip'], coll, n=60, ring=10, lateral=(0, 1, 0), seed=sp['seed'] + 21)
            ob.parent = self.head; self.mouths[key].append(ob)
        # grin: a wide D, corners up, upper teeth, tongue
        gw = 0.40
        g_top = lambda u: 0.055 + 0.075 * (u / gw) ** 2
        g_bot = lambda u: g_top(u) - 0.36 * max(0.0, 1 - (u / gw) ** 2) ** 0.62
        patch('grin', 'in', g_top, g_bot, gw, M['mouth'], 0.004)
        patch('grin', 'teeth', g_top, g_bot, gw * 0.93, M['teeth'], 0.014, r0=0.03, r1=0.34)
        patch('grin', 'tongue', g_top, g_bot, gw, M['tongue'], 0.012, r0=0.66, r1=0.96, s0=0.24, s1=0.76, ns=8, nr=4)
        lip('grin', g_top, g_bot, gw)
        for key, (ru, rv, cv) in (('o', (0.105, 0.115, -0.03)), ('awe', (0.16, 0.20, -0.07))):
            e_top = lambda u, ru=ru, rv=rv, cv=cv: cv + rv * math.sqrt(max(0.0, 1 - (u / ru) ** 2))
            e_bot = lambda u, ru=ru, rv=rv, cv=cv: cv - rv * math.sqrt(max(0.0, 1 - (u / ru) ** 2))
            patch(key, 'in', e_top, e_bot, ru, M['mouth'], 0.004, ns=12, nr=8)
            if key == 'awe': patch(key, 'teeth', e_top, e_bot, ru * 0.80, M['teeth'], 0.012, r0=0.05, r1=0.22, ns=10, nr=3)
            lip(key, e_top, e_bot, ru, rad=0.024)
        self.mouth_now = None

        # hair: a clay cap that follows the skull, then pressed-on lumps
        hd = sp['hair']
        def hair_shape(x, y, z):
            hx, hy, hz = shape(x, y, z)
            hor = math.hypot(x, y); yy = y / hor if hor > 1e-6 else 0.0
            thr = hd['front'] + (hd['back'] - hd['front']) * (lambda u: u * u * (3 - 2 * u))(clamp((yy + 0.85) / 1.45))
            thr += hd.get('part', 0.0) * x * (1.0 if y < 0 else 0.0)
            w = clamp((z - thr + 0.05) / 0.10); w = w * w * (3 - 2 * w)
            k = 0.90 + (hd['thick'] + 0.10) * w
            return hx * k, hy * k, hz * k
        cap = uv_sphere(bpy, nm + '_haircap', R, M['hair'], coll, seg=56, rings=36, shape=hair_shape, noise_amp=R * hd.get('lump', 0.03), noise_freq=hd.get('lump_freq', 90.0), seed=sp['seed'] + 30)
        cap.parent = self.head; cap.location = HC
        for k, (u, v, dy, r, sc, push) in enumerate(hd['lumps']):
            pnt, nrm = surf(u, v, push=R * push, dy=dy)
            lp = uv_sphere(bpy, f'{nm}_hair{k}', R * r, M['hair'], coll, seg=20, rings=14, scale=sc, noise_amp=R * r * 0.10, noise_freq=140.0, seed=sp['seed'] + 31 + k)
            lp.parent = self.head; lp.location = pnt
            lp.rotation_euler = (jit(k, nm + 'hx', 0.5), jit(k, nm + 'hy', 0.5), jit(k, nm + 'hz', 1.5))

    # ------------------------------------------------------------------------------------------ arms
    def _build_arms(self):
        bpy, coll, sp, M, nm = self.bpy, self.coll, self.sp, self.M, self.name
        self.arms, self.hands = {}, {}
        ar = sp['arm_r']
        for side, s in (('L', -1), ('R', 1)):
            self.arms[side] = ArmTube(bpy, f'{nm}_arm{side}', M['cloth'], coll, [ar * 1.06, ar * 1.0, ar * 0.96, ar * 0.93, ar * 0.90, ar * 1.08, ar * 1.10], n=22, ring=16)
            hsz = sp['hand']
            h = empty(bpy, f'{nm}_hand{side}', coll)
            palm = uv_sphere(bpy, f'{nm}_palm{side}', 1.0, M['skin'], coll, seg=24, rings=16, scale=hsz, noise_amp=0.0004, noise_freq=130.0, seed=sp['seed'] + 40 + s)
            palm.parent = h
            th = uv_sphere(bpy, f'{nm}_thumb{side}', 1.0, M['skin'], coll, seg=16, rings=12, scale=(hsz[0] * 0.42, hsz[1] * 0.62, hsz[2] * 0.56), noise_amp=0.0002, noise_freq=160.0, seed=sp['seed'] + 42 + s)
            th.parent = h; th.location = (-s * hsz[0] * 0.92, -hsz[1] * 0.25, -hsz[2] * 0.18); th.rotation_euler = (0, D(-s * 38), 0)
            self.hands[side] = h

    # ------------------------------------------------------------------------------------------ posing
    def pose(self, st, p, gaze, ov=None):
        """st channels: root (dx, dy, dz), lean (forward, side, twist deg), sq (squash z), shrug (L, R m),
        head (yaw, pitch, roll deg; yaw + = screen right, pitch + = down), hsq (head squash),
        hl / hr (hand target: x, y relative to the seat, z absolute), hlf / hrf (finger direction or None),
        hlb / hrb (back-of-hand direction), pl / pr (elbow pole), lid (upper L, upper R, lower), brow (raise L, tilt L,
        raise R, tilt R; tilt + = sad), mouth (name), pup (pupil scale). gaze: world point the eyes look at.
        ov: {'hl': (world pos, finger dir, back dir)} overrides for hands that hold a prop."""
        from mathutils import Vector, Matrix, Quaternion
        sp = self.sp; ov = ov or {}
        o = Vector((sp['x'] + st['root'][0] + jit(p, self.name + 'rx', 0.00012), sp['y'] + st['root'][1], sp['hip'] + st['root'][2]))
        fwd, side_, yaw = (D(a) for a in st['lean'])
        Rc = _rz(yaw) @ _rx(fwd) @ _ry(side_)
        sq = st['sq']; sxy = sq ** -0.5
        Mc = Matrix.Translation(o) @ Rc.to_4x4()
        self.chest.matrix_world = Mc @ Matrix.Diagonal((sxy, sxy, sq, 1.0))
        neck = Mc @ Vector((0, 0, sp['neck'] * sq))
        hy, hp, hr = st['head']
        k = sp.get('head_follow', 0.45)
        Rh = _rz(D(hy + jit(p, self.name + 'hy', 0.30)) + yaw * k) @ _rx(D(hp + jit(p, self.name + 'hp', 0.30)) + fwd * k) @ _ry(D(hr) + side_ * k)
        hsq = st.get('hsq', 1.0); hxy = hsq ** -0.5
        Mh = Matrix.Translation(neck) @ Rh.to_4x4()
        self.head.matrix_world = Mh @ Matrix.Diagonal((hxy, hxy, hsq, 1.0))
        self.world['head'] = Mh @ self.HC; self.world['Mh'] = Mh; self.world['Mc'] = Mc
        Mhi = Mh.inverted()

        # eyes
        g_local = Mhi @ Vector(gaze)
        for side in ('L', 'R'):
            c = self.eye_c[side]; d = (g_local - c)
            if d.length < 1e-6: d = Vector((0, -1, 0))
            d.normalize()
            fw = Vector((0, -1, 0)); ang = fw.angle(d)
            mx = D(40)
            if ang > mx: d = fw.slerp(d, mx / ang)
            pu = self.pupils[side]; ps = st.get('pup', 1.0)
            pu.location = c + d * self.er * 0.90
            pu.rotation_quaternion = fw.rotation_difference(d)
            pu.scale = (ps, 1.0, ps)
        lu_l, lu_r, ldn = st['lid']
        self.lid_u['L'].rotation_euler = (D(-lu_l), 0, 0); self.lid_u['R'].rotation_euler = (D(-lu_r), 0, 0)
        for side in ('L', 'R'): self.lid_d[side].rotation_euler = (D(ldn), 0, 0)
        # brows
        rl, al, rr_, ar_ = st['brow']
        for side, (ra, an) in (('L', (rl, al)), ('R', (rr_, ar_))):
            br, pnt, nrm, up, qa, s = self.brows[side]
            raise_m = ra * sp['R'] * 0.1
            br.location = pnt + up * raise_m + nrm * (abs(raise_m) * 0.12)
            br.rotation_quaternion = qa @ Quaternion((0, 1, 0), D(an) * s)
        # mouth
        mo = st['mouth']
        if mo != self.mouth_now:
            for key, obs in self.mouths.items():
                for ob in obs: ob.hide_render = (key != mo); ob.hide_viewport = (key != mo)
            self.mouth_now = mo

        # arms and hands
        shr = st.get('shrug', (0.0, 0.0))
        for side, s, hk, fk, bk, pk, sh_up in (('L', -1, 'hl', 'hlf', 'hlb', 'pl', shr[0]), ('R', 1, 'hr', 'hrf', 'hrb', 'pr', shr[1])):
            S = Mc @ Vector((s * sp['sw'], 0.0, sp['sh'] * sq + sh_up))
            if hk in ov:
                H, f, b = ov[hk]; H = Vector(H)
            else:
                x, y, z = st[hk]; H = Vector((sp['x'] + x, sp['y'] + y, z)); f = st.get(fk); b = st.get(bk)
            H = H + Vector((jit(p, self.name + hk + 'x', 0.00015), jit(p, self.name + hk + 'y', 0.00015), jit(p, self.name + hk + 'z', 0.00015)))
            pole = st.get(pk) or (s * 0.7, 0.45, -0.75)
            E = ik_elbow(S, H, sp['l1'], sp['l2'], pole)
            self.arms[side].pose(S, E, H)
            fa = (H - Vector(E)).normalized()
            f = Vector(f).normalized() if f is not None else fa
            b = Vector(b) if b is not None else Vector((0, 0, 1))
            b = b - f * b.dot(f)
            if b.length < 1e-5: b = Vector((0, 1, 0)) - f * f.y
            b.normalize(); xax = b.cross(f)
            Rm = Matrix((xax, b, f)).transposed()
            hc = H + f * sp['hand'][2] * 0.55
            self.hands[side].matrix_world = Matrix.Translation(hc) @ Rm.to_4x4()
            self.world['hand' + side] = hc; self.world['wrist' + side] = H; self.world['Rhand' + side] = Rm; self.world['sh' + side] = S; self.world['el' + side] = Vector(E)
