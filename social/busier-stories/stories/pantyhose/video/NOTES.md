# The bathroom pitch: Vox style fashion-magazine paper collage explainer

Canvas 2D page, 1080x1920, 30 fps, length from `../timeline.json`. Engine copied from `stories/dominos/video/`
(camera, 12 fps piece stepping, motion blur on glides, grain, lockup) and re-directed: an oxblood display-cloth table
under glossy magazine pages, striped department store tissue, sewing pattern tissue, pinked fabric swatches (polka,
gingham, pinstripe, velvet, silk), a measuring tape, pearl head pins and washi tape. Marker is fashion red, the
highlighter is pink (multiply).

## How it is built

- `main.js`: boot (timeline, fonts: Playfair Display, Cormorant Garamond italic, Bebas Neue, Special Elite, Oswald,
  Permanent Marker, Instrument Sans), render with glide motion blur, overlays, lockup. Adds `spriteOf` so a draw prop
  can place extra sprites (the two scissor blades).
- `lib.js`: seeded random, easing, timeline lookup by word text and beat. A missing word logs `WORD NOT FOUND` and the
  boot logs `timeline misses:` with the list (also on `window.KF_MISSING`); a clean boot logs `timeline: all word lookups found`.
- `paper.js`: textures (new: rose, blush, sheer, gold, tissue, navy, the woven fabric table), torn sheets, halftone,
  marker and highlighter, and `paintFigure` (generic women: seller with bob and red blazer, buyer with bun, glasses
  and pearls, cover figure). No faces, no likeness.
- `props.js`: every prop (hook clipping, restroom door with a dress pictogram, sale tag, fax machine and sheet, doors
  strip, bulb and glow, envelope with wordless notes, $5,000 price tag, pantyhose laid flat split into body and two
  feet, scissor blades, prototype hang tag, department store facade, datebook, dress on hanger before and after,
  shelf and product boxes, magazine cover with a wordless masthead, text strips, Busier feature cards).
- `scene.js`: twelve stations on one table. Every arrival, annotation and camera key is a word or beat lookup.
  Camera keys are forced monotonic so a re-voice cannot fold the path back on itself.

## Beats

0 hook: clipping "her biggest sale happened in a BATHROOM" (circled from frame 0), restroom door, red sale tag, the
  seller figure; highlight on "biggest sale", tag swings on "sale", arrow and loop to the door sign on "bathroom".
1 "Sara Blakely" clipping, figure, "seven years" with seven tally marks, fax machine on "selling", sheet feeds out on
  "fax", a strip of three house doors on "door" with marker hops door to door.
2 "1998" clipping, bulb lands and lights (flicker, rays) on "idea", envelope of savings, "$5,000" price tag pinned on
  its word, "savings" written and underlined.
3 pantyhose laid flat on pattern tissue; dashed cut line and scissors snipping across the ankles on "cut", the feet
  drop off on "feet" and "off"; "control top" labelled; "pantyhose" clipping; "prototype" hang tag pinned and circled.
4 store facade on "landed", "Neiman Marcus" on the sign band, datebook slot circled on "meeting", buyer on "buyer";
  pan to the restroom door on "And", sign circled on "restroom", dress with visible lines on "Before.", smooth dress
  with gold sparkles on "After.", "Right there." with an arrow.
5 shelf, "Spanx" clipping, two product boxes drop into the gap on "went" and "store"; pan down on "And": "2012",
  magazine cover and "Forbes" on "Forbes", strip "the world's youngest / self made billionaire" with highlight and
  underline.
6 "No big budget." and "No permission." struck through on their words; "Just one person / who saw it work." with the
  buyer looking (arrow) at the after dress, tick on "work".
7 Busier: "Who needs to see yours?", boutique on "see", loop and map pin on "find you"; website card on "shows your work",
  photo tiles on "photos", service rows on "services"; "Google profile" card on "Google" with its completion bar
  filling and a tick on "completed"; phone with "review requests" on "review", request envelopes fly out on "requests", two
  customers on "so" and "happy", speech bubbles with hearts on "customers" and "say"; lockup card on "busier.ca", held to the end.

## Re-render

    node harness/render.cjs social/busier-stories/stories/pantyhose/video --w 1080 --h 1920 --fps 30 --jpg --out <scratch>/render --mp4
    cd social/busier-stories && python3 lib/finish.py <scratch>/render/video.mp4 stories/pantyhose <scratch>/pantyhose.mp4 --hi FF8FBF

Seconds per frame at 1080x1920 (measured 6 Dec, stills harness, includes JPEG encode): 0.19 on holds, 1.07 on a
blurred glide frame. Glides are about 0.55 s each, so expect roughly 0.3 s average.

## Weak spots

- Pantyhose are a flat sheer garment in a skin tone; tasteful, but at a glance the shape reads as legs.
- Figures are simple cut-outs without faces by design.
- Glides at beat starts are short because the narrator leaves no pause between beats: first props of a beat fly in
  while the camera is still settling.
- Customers in the last beat are the same generic figures as the story cast.
- The review requests, customers and bubbles get about 2 s before the lockup card covers them.
- The scissors cut lasts about 0.6 s, then the scissors hold briefly before leaving.
