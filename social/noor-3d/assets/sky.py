"""The real night sky: NASA's Deep Star Maps 2020 (public domain, svs.gsfc.nasa.gov/4851). Fetched and stored as a small picture, square root encoded."""
import os, sys, urllib.request
import numpy as np, OpenEXR
from PIL import Image
out = sys.argv[1]
for n in ('milkyway_2020_4k', 'starmap_2020_8k'):
    p = f'/tmp/{n}.exr'; urllib.request.urlretrieve(f'https://svs.gsfc.nasa.gov/vis/a000000/a004800/a004851/{n}.exr', p); c = OpenEXR.File(p).channels(); a = c['RGB'].pixels if 'RGB' in c else np.stack([c[k].pixels for k in 'RGB'], -1); a = np.asarray(a, np.float32); q = np.percentile(a, 99.9 if 'milky' in n else 99.97); print(n, a.shape, q); Image.fromarray((np.sqrt(np.clip(a / q, 0, 1)) * 255).astype(np.uint8)).save(f'{out}/{n}.jpg', quality=90)
