"""The news in the market of The Road once more: the same three men of Makkah, seen from behind, as somebody hears them who stands in the street. cutfilm.py takes a picture from <scene>2 when it is there."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'alive')); import tall
def behind(B): L = B.A.CROWD['listen']; B.A.CROWD['listen'] = [(*p[:4], 23.7 - p[4], 180 - p[5], *p[6:]) for p in L[:3]] + list(L[3:])
tall.of(globals(), 'road_market', True, fix=behind, listen=1.0)
