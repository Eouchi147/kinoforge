"""The crowd on the hill and its turning once more, longer, for the clearer words. cutfilm.py takes a picture from <scene>3 or <scene>2 when it is there."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'alive')); import tall
LEN = {'crowd': 7.25, 'turn': 7.0}
def longer(B): [x.update(dur=LEN[x['name']]) for x in B.SHOTS if x['name'] in LEN]
tall.of(globals(), 'cave_hill', True, fix=longer, **{k: 1.0 for k in LEN})
