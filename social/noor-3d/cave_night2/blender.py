"""Two pictures of Makkah at night (about 610) once more: the house of stone with its roof, as it stood after the year 605. cutfilm.py takes a picture from <scene>2 when it is there."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'alive')); import tall
tall.of(globals(), 'cave_night', True, **{'roofs': 1.0, 'spread': 1.0})
