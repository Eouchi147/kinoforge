"""Key frames for the long films: every K frames one full picture, with how far away each pixel is and where the camera stood. between.py makes the frames between them.
keys.py <scene> <out> <w> <h> <samples> <frame> [frame ...]   → <out>/00012.png, <out>/00012.npz"""
import importlib.util, os, sys, time
import numpy as np
import bpy, OpenEXR
HERE = os.path.dirname(os.path.abspath(__file__)); name, out, w, h, spp = sys.argv[1], os.path.abspath(sys.argv[2]), *map(int, sys.argv[3:6]); F = list(map(int, sys.argv[6:])); FPS = 24
d = os.path.join(HERE, name); sys.path.insert(0, d); s = importlib.util.spec_from_file_location('scene', d + '/blender.py'); M = importlib.util.module_from_spec(s); s.loader.exec_module(M); os.makedirs(out, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; r = sc.render; S = M.SETTINGS; r.resolution_x, r.resolution_y, r.resolution_percentage, r.fps = w, h, 100, FPS; r.engine = 'CYCLES'; r.use_persistent_data = True
c = sc.cycles; c.device = 'CPU'; c.samples = spp or S['samples']; c.use_adaptive_sampling = True; c.adaptive_threshold = .02; c.adaptive_min_samples = 8; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = S.get('max_bounces', 4); c.sample_clamp_indirect = S.get('clamp_indirect', 4); c.use_light_tree = True
v = sc.view_settings; v.view_transform = 'AgX'; v.look = S['look']; v.exposure = S.get('exposure', 0); sc.view_layers[0].use_pass_z = True
t0 = time.time(); st = M.build(bpy, dict(W=w, H=h, fps=FPS, duration=M.DURATION)); print('built', round(time.time() - t0), 's', flush=True); I = r.image_settings
for i in F:
    t1 = time.time(); sc.frame_set(i); M.frame(bpy, {}, st, i, i / FPS); bpy.ops.render.render(); R = bpy.data.images['Render Result']; p = f'{out}/{i:05d}'
    I.media_type = 'IMAGE'; I.file_format = 'PNG'; I.color_mode = 'RGB'; I.color_depth = '8'; I.compression = 15; R.save_render(p + '.png', scene=sc)
    I.media_type = 'MULTI_LAYER_IMAGE'; I.file_format = 'OPEN_EXR_MULTILAYER'; I.color_depth = '32'; I.exr_codec = 'ZIP'; R.save_render(p + '.exr', scene=sc); I.media_type = 'IMAGE'
    with OpenEXR.File(p + '.exr', separate_channels=True) as f: z = next(np.array(c.pixels) for p_ in f.parts for k, c in p_.channels.items() if 'Depth' in k or 'Depth' in p_.name())
    os.remove(p + '.exr'); o = sc.camera; bpy.context.view_layer.update(); o.data; np.savez_compressed(p + '.npz', z=np.minimum(z, 1e6).astype(np.float32), m=np.array(o.matrix_world), f=o.data.lens / o.data.sensor_width * w); print(i, round(time.time() - t1), 's', flush=True)
