"""Three pictures of cave_home once more, with a second lamp: under the words of the Prophet no flame burns alone. cutfilm.py takes a picture from <scene>2 when it is there."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'alive')); import tall
tall.of(globals(), 'cave_home', True, doorlight=1.0, cloth=1.0, lamp2=1.0)
