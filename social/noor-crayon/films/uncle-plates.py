# the empty places of the book 'My Uncle Is a Castle' (meaning of the words: plates.py and mother-plates.py). All have 560 px of wall added above, so that 890 px of a painting fit into the upright picture
U = dict(up=560, trim=16, wide=180)
P = {
'cloth': dict(U, f='uc-04.png', rm=['unclefork', 'vase'], box=[(1825, 490, 1915, 655), (1585, 625, 1665, 705)], plain=['unclefork', 'vase', 0, 1], sky=(1000, 20, 1400, 400)),
'dawn': dict(up=560, trim=16, f='uc-08.png', box=[(185, 262, 750, 300)], plain=[0], avoid=[(1000, 0, 2048, 1024)], wide=420, sky=(20, 20, 900, 230)),
'front': dict(up=560, trim=16, wide=480, f='uc-12.png', rm=['boychair', 'stick', 'samosa', 'profile'], box=[(1120, 90, 1270, 345)], plain=['boychair', 'stick', 'samosa', 'profile', 0], sky=(20, 20, 1050, 280)),
'wall': dict(U, f='uc-26.png', rm=['babypoint', 'plate', 'longarm', 'unclekite', 'boyfar'], box=[(940, 845, 1980, 1000)], plain=['babypoint', 'plate', 'longarm', 'unclekite', 'boyfar', 0], sky=(20, 20, 1050, 480)),
'three': dict(U, f='p14.png', rm=['unclesit', 'babysit'], box=[(250, 0, 540, 350), (70, 360, 440, 995), (605, 360, 1135, 1005)], poly=[[(1520, 405), (1768, 405), (1768, 620), (1694, 630), (1694, 797), (1520, 797)]], plain=['unclesit', 'babysit', 0, 1, 2, 'p0'], avoid=[(1540, 600, 1790, 990)], sky=(560, 20, 1960, 340)),
'bowl': dict(U, f='uc-16.png', rm=['unclebowl', 'samlow'], plain=['unclebowl', 'samlow'], avoid=[(0, 0, 1040, 1024)], sky=(1060, 20, 1960, 220)),
'peek': dict(U, f='uc-16.png', sky=(20, 20, 380, 1000)),
'seat': dict(U, f='uc-24.png', rm=['unclefloor', 'boyfloor', 'feet'], to={'feet': (0, 0)}, plain=['unclefloor', 'boyfloor'], avoid=[(400, 640, 850, 900)], sky=(20, 20, 1040, 560)),
'kitchen': dict(U, f='uc-30.png', rm=['uncledroop', 'boypoint'], plain=['uncledroop', 'boypoint'], avoid=[(0, 380, 980, 1024)], sky=(1000, 20, 2000, 480)),
'board': dict(up=560, trim=16, f='uc-32.png', rm=['granny', 'boytab', 'uncletab', 'bitten', 'babyhand'], box=[(1462, 626, 1660, 752)], plain=['granny', 'boytab', 'uncletab', 'bitten', 'babyhand', 0], avoid=[(0, 220, 360, 760), (350, 400, 710, 745)], sky=(360, 20, 1560, 210), wide=480),
'sunset': dict(U, f='uc-34.png', sky=(20, 20, 960, 200), avoid=[]),
'blue': dict(f='uc-34.png', rm=['boydate', 'unclelaugh'], plain=['boydate', 'unclelaugh'], avoid=[(0, 0, 1210, 1024), (2020, 0, 2048, 1024)], wide=120, skyof='uc-36.png', skip=236, up=780, trim=20, sky=(1215, 240, 1415, 470)),
'night': dict(U, f='uc-36.png', rm=['boynight', 'unclenight'], plain=['boynight', 'unclenight'], avoid=[(0, 280, 1040, 900), (1360, 560, 1500, 860)], sky=(20, 20, 2000, 270)),
'end': dict(U, f='uc-40.png', rm=['boysweater', 'babydate'], plain=['boysweater', 'babydate'], sky=(100, 100, 1900, 760)),
'end38': dict(U, f='uc-38.png', rm=['samflag', 'baby38'], plain=['samflag', 'baby38'], sky=(100, 100, 1900, 700)),
}
