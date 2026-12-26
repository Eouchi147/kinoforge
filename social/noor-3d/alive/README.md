# alive: people and animals for the long films

- `bake.py` turns the free Microsoft Rocketbox figures (MIT licence, see `LICENSE-rocketbox.md`) into small files in `cast/`: men, an elder, a woman, camel, goats, sheep, donkey, horses, hens, sparrow, dressed for the time and moving.
- `cast.py` puts them in a scene: `C.add(who, move, parts, at, face, go, cloak, robe=...)`, then `C.set(t)`. Everybody faces -y at face 0.
- `wear.py` sews: turbans, cloaks (a real cloth simulation), camel loads, ropes. `town.py` builds: houses, stalls, awnings, baskets, smoke, air. `tex.py` prepares the pictures on them.
- Anybody turned to the camera wears the head cloth across the face ('veil'). Never use these figures for prophets, Companions or their families.
- Scenes: `../alive_city`, `../alive_market`, `../alive_caravan` (a thousand camels, forty riders).
