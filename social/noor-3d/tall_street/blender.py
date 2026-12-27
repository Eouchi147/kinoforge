"""A street in Ramadan (the tall trailer): alive_street seen through a phone's upright picture."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'alive')); import tall
tall.of(globals(), 'alive_street', walk=1.05, lanterns=1.0)
