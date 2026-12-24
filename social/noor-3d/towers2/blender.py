"""The Last Days, the films: the desert of the preview (footprints, the tent, the towers that race each other), cut into shots for the film plans."""
import importlib.util, math, os, sys
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, D)
q_ = importlib.util.spec_from_file_location('scene_towers', D + '/towers/blender.py'); TO = importlib.util.module_from_spec(q_); q_.loader.exec_module(TO)
SETTINGS = dict(TO.SETTINGS); EACH = 10.
SHOTS = [(.4, 3.6), (4.7, 9.8), (11.0, 14.6), (3.0, 4.6)]  # footprints; the towers rise; the lit city behind the tent; the empty desert
STEP = {0: 3, 1: 1, 2: 2, 3: 3}; DURATION = EACH * len(SHOTS)
def build(bpy, ctx): return TO.build(bpy, ctx)
def shot(S, n, u): import bpy; a, b = SHOTS[n]; TO.frame(bpy, None, S, 0, a + (b - a) * u)
def frame(bpy, ctx, S, i, t): n = min(len(SHOTS) - 1, int(t / EACH)); shot(S, n, (t - n * EACH) / EACH)
