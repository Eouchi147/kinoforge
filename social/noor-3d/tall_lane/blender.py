"""A lane at night (the tall trailer): alive_lane seen through a phone's upright picture."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'alive')); import tall
tall.of(globals(), 'alive_lane', lamp=1.0, close=1.0)
