"""The end of The Cave: 'You are holding a book that began with one word.' The Qur'an open on its stand in a dark room, only the street and the evening at the window; 'Turn the light back on': the lamp goes on. The set is alive_page, with its real pages (95 and 96 on the right, 97 and 98 on the left). Nobody is shown."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
A = stage.load('page', 'alive_page/blender.py'); SHOTS = stage.shots('cave', 'page'); SETTINGS = dict(A.SETTINGS, exposure=1.05); S_, mix = stage.soft, stage.mix; ON = 1.42  # on the word 'on'
def build(bpy, ctx):
    S = A.build(bpy, ctx); S['cool'] = S['K'].area((.35, .62, 1.05), (0, 0, .15), .7, 0, '#8fb0f0', .8); S['win'] = [o for o in bpy.data.objects if o.type == 'LIGHT']; return S
def frame(bpy, ctx, S, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']; K, cam = S['K'], S['cam']; on = 0. if n == 'page' or tt < ON else min(1., .72 + (tt - ON) / .30)
    S['key'].energy = 58 * on; S['fill'].data.energy = 3. * on; S['room'].data.energy = 9. * on; c = getattr(S['cool'], 'data', S['cool']); c.energy = 7.5 if n == 'page' else 5.; S['W'].set(t + 3)
    for o, v, p in S['str']: o.location = (v[0] + .05 * math.sin(t * 1.1 + p), v[1], v[2] + .02 * math.sin(t * 1.7 + p))
    if n == 'page':
        import mathutils; C0, ax, ay, nr = S['pg']; at = lambda x, y, z: tuple(C0 + ax * x + ay * y + nr * z); loc = stage.aim(K, cam, S_(u), at(-.004, -.060, .150), at(.036, -.066, .092), at(-.004, .012, 0), at(.036, -.010, 0), 56, 5.6)
        fw = mathutils.Vector(mix(at(-.004, .012, 0), at(.036, -.010, 0), S_(u))) - mathutils.Vector(loc); fw.normalize(); rt = mathutils.Vector(ax) - fw * fw.dot(mathutils.Vector(ax)); rt.normalize(); cam.rotation_euler = mathutils.Matrix((rt, rt.cross(fw), -fw)).transposed().to_euler()  # the reader's eye: the lines stand level
    else: k = S_(u); stage.aim(K, cam, k, (.16, -1.12, .62), (.03, -.62, .50), (.02, .1, .20), (.0, .03, .155), 28 + 6 * k, 2.8, (0, 0, .2))
    S['steam'](t, cam.location) if callable(S['steam']) else None
