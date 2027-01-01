"""The way up the mountain by night in The Road once more, without the goats: rock, grass and stars. cutfilm.py takes a picture from <scene>2 when it is there."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'alive')); import tall
def alone(B):
    old = B.frame
    def frame(bpy, ctx, st, i, t): old(bpy, ctx, st, i, t); [setattr(a['o'], 'hide_render', True) for a in st['C']['slope'][0].actors]
    B.frame = frame
tall.of(globals(), 'road_mountain', True, fix=alone, night2=1.0)
