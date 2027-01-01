"""The map of The Road once more: the Kaaba in the middle of Makkah is closed and has its flat roof, as it was since about 605 (alive_map, OLD). cutfilm.py takes a picture from <scene>2 when it is there."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'alive')); import tall
tall.of(globals(), 'road_map', True, sea=1.0, jerusalem=1.0, south=1.0)
