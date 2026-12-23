"""The earth from space: NASA's Blue Marble (day) and Black Marble (night lights), public domain, and Arabia in more detail. Kept small."""
import io, os, sys, urllib.request
from PIL import Image
Image.MAX_IMAGE_PIXELS = None; out = sys.argv[1] + '/earth'; os.makedirs(out, exist_ok=True); B = 'https://eoimages.gsfc.nasa.gov/images/imagerecords/'; A = 'https://assets.science.nasa.gov/content/dam/science/esd/eo/images/bmng/'
def get(*us):
    for u in us:
        try: d = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0 (free film assets)'}), timeout=300).read(); print('ok', len(d), u, flush=True); return Image.open(io.BytesIO(d)).convert('RGB')
        except Exception as e: print('no', e, u, flush=True)
for n, us in (('night', [B + '144000/144898/BlackMarble_2016_3km.jpg', B + '144000/144897/BlackMarble_2016_3km.jpg', B + '79000/79765/dnb_land_ocean_ice.2012.13500x6750.jpg', B + '79000/79765/dnb_land_ocean_ice.2012.3600x1800.jpg']), ('day', [B + '73000/73909/world.topo.bathy.200412.3x5400x2700.jpg', B + '74000/74218/world.200412.3x5400x2700.jpg', A + 'bmng-topography-bathymetry/december/world.topo.bathy.200412.3x5400x2700.jpg'])):
    i = get(*us)
    if i: i.resize((8192, 4096) if n == 'night' and i.width > 9000 else (5400, 2700) if i.width >= 5400 else i.size, Image.LANCZOS).save(f'{out}/{n}.jpg', quality=88)
i = get(B + '73000/73909/world.topo.bathy.200412.3x21600x21600.C1.jpg', A + 'bmng-topography-bathymetry/december/world.topo.bathy.200412.3x21600x21600.C1.jpg')
if i: s = i.width / 90; i.crop((int(18 * s), int((90 - 48) * s), int(68 * s), int((90 - 6) * s))).resize((6000, 5040), Image.LANCZOS).save(f'{out}/arabia.jpg', quality=88)  # 18 to 68 east, 6 to 48 north
