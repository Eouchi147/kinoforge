# Tastes like cardboard: Vox style paper collage explainer

Canvas 2D page, 1080x1920, 30 fps, length from `../timeline.json` (46.344 s now).

## How it is built

- `main.js` boots: loads `../timeline.json`, the fonts (Playfair Display, Special Elite, Oswald, Permanent Marker from
  `/harness/node_modules/@fontsource/`, Instrument Sans from `social/busier-stories/fonts/`), builds every sprite once,
  then sets `window.KF` and `KF_READY`. Size comes from `?w=&h=`; everything scales from a 1080 wide world.
- `paper.js`: tileable paper textures made in code (kraft, board, newsprint, white, card, black, cheese, hot, yellow),
  torn edges with paper fibre fringe, sprites with a baked soft shadow, halftone printing, generic busts (chef, boss,
  customer), hand drawn marker shapes (loops, arrows, wobbly lines), highlighter swipes (multiply), marker words.
- `props.js`: every prop (hook clipping, bitten slice with corrugated cardboard in the bite, TV stills, brand study
  ranked chart, recipe card, ingredient chips, calendar pad, complaint slips, film camera, graph sheet and bar, store
  strip, night sheet, shop front, phone, Booked ticket, website card, lockup card, tape, film strip, background scraps).
- `scene.js`: one paper table with seven stations (hook, study, recipe, ads, chart, lesson, Busier). Every arrival,
  annotation and camera key is looked up by word text and beat (`tl.t('cardboard', 0)`), so a re-voice re-times it.
  Pieces land 3 frames before their word.
- Grammar: pieces move on 12 fps steps with seeded jitter (`pose()`), shadows lift while a piece moves; the camera
  glides smoothly between stations (quartic ease, small zoom dip, motion blur from 2 to 9 subframes over a 180 degree
  shutter) and drifts on holds; annotations draw on smoothly in sync with their words. Screen space lamp, vignette and
  a 12 fps paper grain boil on top.
- Lockup: drawn as vector on a printed card (ring stroke 18% of diameter in #2f7df6, node #79b4ff at 45 degrees upper
  right, Instrument Sans 600 wordmark, tagline, busier.ca), pressed onto the collage on `busier.ca`, taped, highlighter
  under the tagline, held to the last frame with camera drift. Centred on the safe area (x 480).
- Busier beat (re-keyed 5 Dec 2026 to "one system that gets you found, answers every customer and books the job"):
  a search card lands on "gets", the shop's result row rises to the top and a paper map pin drops on it on "found";
  the phone stops ringing, lights and shows a voice wave on "answers every customer"; the Booked ticket slides in on
  "books"; sun on "day", moon nudge on "night"; lockup on "busier.ca". No "website", "AI" or "front desk" anywhere.
  A missed word lookup now logs `WORD NOT FOUND` and the boot logs `timeline: all word lookups found` when clean.
- Only narrated words on screen (its pizza tasted like CARDBOARD, 2009, Domino's, brand study, price, convenience,
  taste, first, tied for last, recipe, two years, cardboard, early 2010, sales, US stores, more than, 14%, the lesson
  lines) plus Booked and the lockup. Fake print is drawn as grey bars, never letters. No logos, no likenesses.

## Re-render

From the repo root:

    node harness/render.cjs social/busier-stories/stories/dominos/video --w 1080 --h 1920 --fps 30 --jpg --out <scratch>/render --mp4
    cd social/busier-stories && python3 lib/finish.py <scratch>/render/video.mp4 stories/dominos <scratch>/dominos.mp4 --hi FFD93B

Seconds per frame: about 0.12 on holds, 0.6 to 0.85 on blurred glide frames, 0.22 average on 4 shared cores
(5 min of frames, 10.1 min including the slow x264 encode). Stills at 540x960 are cheaper.

## Weak spots

- The chart station sits on a mostly empty grid for about 4 s before the bar rises (the bar only moves on
  "more than fourteen percent", as the brief asks).
- The "2009" clipping lands while the camera is still gliding in, so it reads as motion rather than a clean landing.
- Ingredient chips before the rebuild are grey halftone discs: they read as "old" but not as specific ingredients.
- The customer bust with the phone at the ear is a simple blob silhouette; readable, not elegant.
- Busts have no faces by design (generic silhouettes).
