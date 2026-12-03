# pixel: "Saved by cereal" as 16-bit pixel art

13.9 s, 417 frames, 30 fps, 1080x1920. Drawn in code into a 180x320 palette-index buffer, lit per pixel, scaled with nearest neighbour.
Files: `index.html`, `scene.js` (world, props, sprites, choreography, lighting, shots), `font.js` (hand-drawn 5x7, 4x5, 3x5 pixel fonts).

- Palette: 17 hue-shifted ramps of 5 shades, plus a cool twin of each for TV and moon light (about 85 warm shades, not 24 to 32).
- Light: lamp pool, flickering TV (blue, 12 fps), window moon, applied per pixel with 2x2 ordered dither (smooth on sprites). Labels are emissive.
- Shots: 1 wide (0 to 5.0 s, 9x), 2 punch-in (5.0 to 9.5, 12x), 3 hero (9.5 to 13.9, 12x). Cuts on "So," and "$40".
- Sprites: seated about 48 px visible, standing about 72 px; faces act (eyes, pupils, brows, mouth), poses keyed to word times, animated on twos (12 fps).
- Words (pixel type set in code): 2008, NO, OBAMA O's, CAP'N McCAIN'S, $40, tiny 2008 on the TV.

Re-render: from /home/user/kinoforge, `node harness/render.cjs social/busier-stories/scenes/pixel --w 1080 --h 1920 --fps 30 --jpg --out <dir> --mp4`, then `python3 lib/finish.py` (highlight FFC447).

Weak spots: more than 32 colours; characters are built from rectangles and rows rather than hand-placed sprite sheets, so hands and arms are blocky; B's face shading reads a little like a beard; no steam visible in the 2x shots; cut at 9.5 shows the box mid-rise over the TV; A's arms in the hero pose are simple.
