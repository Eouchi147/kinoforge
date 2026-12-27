"""The sky over the cave once more, longer, for a reader who takes his time over the first words of the Qur'an. cutfilm.py takes a picture from <scene>3 or <scene>2 when it is there."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'alive')); import tall
def longer(B): next(x for x in B.SHOTS if x['name'] == 'sky')['dur'] = 33.75
tall.of(globals(), 'cave_cave', True, fix=longer, sky=1.0)
