"""The two maps (the tall trailer): alive_roads seen through a phone's upright picture. The places of the names (anchors) are worked out by calling frame() without drawing."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'alive')); import tall
tall.of(globals(), 'alive_roads', north=(.80, .02), badr=(.80, -.18))
