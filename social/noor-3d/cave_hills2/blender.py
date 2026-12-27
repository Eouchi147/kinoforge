"""Three pictures of cave_hills once more: a flock in the evening instead of one lamb, and the morning without the disc of the sun. cutfilm.py takes a picture from <scene>2 when it is there."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'alive')); import tall
tall.of(globals(), 'cave_hills', True, lamb=1.0, before=1.0, morning=1.0)
