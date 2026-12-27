"""The clock of a drawn film whose picture has to wait for a reciter with another pace. WARP = [[new second, old second], ...] in the environment
(made by noor-voices/reciter/swap.py plan, kept in noor-films/warp/<engine>-<film>.json, set by noor-films/waits.sh). Without it nothing changes."""
import json, os
Z = json.loads(os.environ.get('WARP') or '[]')
LONGER = Z[-1][0] - Z[-1][1] if Z else 0.0  # how many seconds the new film has more than the old one
def clock(t):
    for (a, x), (b, y) in zip(Z, Z[1:]):
        if t < b: return x + (y - x) * (t - a) / (b - a)
    return t - LONGER
