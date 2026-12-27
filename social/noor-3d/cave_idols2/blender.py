"""One picture of cave_idols once more: birds and goats in the shade of the wall instead of a rug. cutfilm.py takes a picture from <scene>2 when it is there."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'alive')); import tall
tall.of(globals(), 'cave_idols', True, rug=1.0)
