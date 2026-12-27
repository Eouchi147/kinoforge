"""The morning over the hills once more, longer, for a reader who takes his time. cutfilm.py takes a picture from <scene>3 or <scene>2 when it is there."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'alive')); import tall
def longer(B): next(x for x in B.SHOTS if x['name'] == 'morning')['dur'] = 34.125
tall.of(globals(), 'cave_hills', True, fix=longer, morning=1.0)
