# Clay stop motion scene (Blender Cycles, bpy 5.3)

Two clay founders (tall one in an orange hoodie, shorter one with glasses in a mustard shirt) act the four beats at a
miniature kitchen table: pendant lamp, window with bokeh city, TV with election screens (podium, map, stage), bunting.

- `tex.py`: every word is drawn in code with PIL (OBAMA O's, CAP'N McCAIN'S, NO, $40, ELECTION 2008, 2008 on the TV).
  The big clay 2008 is a Blender text object. Sketch pad textures (6 stages) show the design being drawn.
- `scene.py`: whole scene and animation. Every channel is a pure function of the pose number (209 poses, each shown on
  2 frames of 30 fps = animated on twos). Faces are built from parts (eyes, lids, pupils that track a look target, brow
  strips, bead-roll lips). Arms use 2-bone IK. Per-pose hand jitter is seeded (crc32).
- Re-render: `python3 -I scene.py --out OUT --poses 0 209 --spp 6 --nosss --bounces 3 --threads 1` (frames p0000.jpg...),
  or `--still FRAME30` for one frame. Then `ffmpeg -framerate 15 -i p%04d.jpg -vf fps=30 -frames:v 417 ...`.
- Budget: about 30 CPU-s per pose at 720x1280, 6 spp + OIDN. Subsurface scattering is switched off for speed
  (it was 3x slower), so the clay reads matte rather than waxy.

Weak spots: mouths are a roll of beads and read slightly odd up close; faces are small in frame; hands are mittens only;
nothing is held in fingers (pencil floats near the fist); hero box partly covers the second founder; no fingerprint
detail at this resolution; a deterministic but slight shimmer between poses from low sample counts.
