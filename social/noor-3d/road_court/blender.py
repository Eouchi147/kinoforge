"""Tonight, somewhere in the world: people stand in straight rows in the courtyard of a mosque and bow together (The Road, \"he comes back with a gift: prayer\"). The set is alive_court: one imam alone in front, men in straight rows, women in their own rows behind the men."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
A = stage.load('court', 'alive_court/blender.py'); SHOTS = stage.shots('road', 'court'); SETTINGS = A.SETTINGS; S_ = stage.soft; build = A.build
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); u, tt = q['u'], q['t']; stage.aim(st['K'], st['cam'], S_(u), (-2.6, -12.2, 5.2), (-.6, -13.0, 8.2), (.2, 7., 2.2), (0, 9., 3.8), 26, 8, 16.); st['cam'].data.clip_end = 4000; st['C'].set(.62 + .16 * math.sin(tt * .9) if tt < 1.6 else .62 + .16 * math.sin(1.44) + (tt - 1.6)); st['L'](t)
