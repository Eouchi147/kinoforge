"""The verse over the sand once more, a little longer: a slower reader needs the time. cutfilm.py takes a picture from <scene>3 or <scene>2 when it is there."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'alive')); import tall
def longer(B): next(x for x in B.SHOTS if x['name'] == 'wind')['dur'] = 14.625
tall.of(globals(), 'cave_sand', True, fix=longer, wind=1.0)
