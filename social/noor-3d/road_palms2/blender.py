"""The street of Madinah where the doors fly open (The Road) once more, without the hens and the goat: nothing is in the street while all run to meet the Prophet. cutfilm.py takes a picture from <scene>2 when it is there."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'alive')); import tall
def clear(B):
    old = B.frame
    def frame(bpy, ctx, st, i, t): old(bpy, ctx, st, i, t); [setattr(a['o'], 'hide_render', True) for a in st['C'].actors]
    B.frame = frame
tall.of(globals(), 'road_palms', True, fix=clear, doors=1.0)
