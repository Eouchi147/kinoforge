"""The leaves of the narrow valley once more: bowl, leaves and fireplace set down on the ground as it is drawn (they stood a few centimetres above it). cutfilm.py takes a picture from <scene>2 when it is there."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'alive')); import tall
def down(B):
    old = B.build
    def build(bpy, ctx):
        st = old(bpy, ctx); O = [o for o in bpy.data.objects if o.name.split('.')[0] in ('camp', 'leaves')]; x = B.cx(1.1) - .34; y = 1.18; was = [o.hide_viewport for o in O]
        for o in O: o.hide_viewport = True
        bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); D = []
        def under(p): z = float(B.g(*p)); hit = bpy.context.scene.ray_cast(dg, (*p, z + .5), (0, 0, -1)); return hit[1].z if hit[0] else z
        base = float(B.g(x, y)) - min(under((x + .05 * math.cos(k), y + .05 * math.sin(k))) for k in range(7)); L = next(o for o in O if o.name.startswith('leaves')); n = len(L.data.vertices) // 64
        for i in range(64):  # the leaves in the bowl go down with it, each of the others onto the ground below it
            V = [L.data.vertices[i * n + j] for j in range(n)]; c = [sum(v.co[k] for v in V) / n for k in (0, 1)]; z0 = base if i < 48 else min(v.co.z for v in V) - under(c) + .002; D.append(z0); z0 += .3 if i >= 48 and min(math.hypot(c[0] - x - u, c[1] - y - w) for u, w in ((.24, .11), (-.14, .20))) < .075 else 0  # two that hang over a small stone are left out
            for v in V: v.co.z -= z0
        print('down by', round(base, 3), [round(v, 3) for v in D[48:]], flush=True)
        for o, w in zip(O, was): o.hide_viewport = w; o.location.z -= base if o is not L else 0
        return st
    B.build = build
tall.of(globals(), 'road_gorge', True, fix=down, leaves=1.0)
