"""The Road, the three nights in the small cave: seen only from inside, empty; night at its mouth, then day, dust in the light, a thin line of day on the stone. The cave of hira/blender.py under other light, from the ground, and turned round (FLIP in noor-films/long/film.py). Nobody is in it, in no shot."""
import importlib.util, os
q = importlib.util.spec_from_file_location('hirascene', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'hira', 'blender.py')); HR = importlib.util.module_from_spec(q); q.loader.exec_module(HR)
SETTINGS = HR.SETTINGS; EACH = 10.; V, SK = HR.V, HR.CV.SKYIN
HR.SHOTS = SHOTS = [
 V('in bare', 'night', ((.42, -.9, .34), (.02, 4, 1.02)), ((.34, -.35, .38), (.02, 4, 1.08)), (21, 23), toward=(0, 1), beam=55, milky=SK),
 V('in bare dust', 'day', ((-.20, -.9, .60), (.05, 3.6, .95)), ((-.05, -.3, .66), (.05, 3.6, .98)), (25, 28), toward=(0, 1), milky=SK),
 V('in bare stone', 'dawn', ((-.05, 1.1, .82), (-1.4, 2.2, .85)), ((-.30, 1.25, .86), (-1.4, 2.15, .92)), (34, 40), toward=(0, 1), breath=.7),
 V('in bare', 'night', ((-.10, -.8, .8), (-.5, 3, .75)), ((-.10, -.7, .8), (-.5, 3, .75)), (26, 27), toward=(0, 1), beam=26, milky=SK)]
DURATION = EACH * len(SHOTS); build = HR.build
def shot(S, n, u):
    HR.shot(S, n, u)
    if n != 2 and S.get('kept') != n:  # what two travellers would have with them: a mat, water, the food that was brought to them; no lamp, they were hiding
        S['kept'] = n; [setattr(o, 'hide_render', False) for o in S['K'].D.objects if o.name.startswith(('mat', 'foodbag', 'jar'))]
def frame(bpy, ctx, S, i, t): n = min(len(SHOTS) - 1, int(t / EACH)); shot(S, n, (t - n * EACH) / EACH)
