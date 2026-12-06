# Tastes like cardboard: Vox style paper collage explainer

Canvas 2D page, 1080x1920, 30 fps, length from `../timeline.json` (48.696 s now, re-voiced 6 Dec 2026).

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
- Busier beat (rebuilt 6 Dec 2026 for "For a restaurant, Busier is one system: your menu on your own website, orders
  ahead for pickup, and an AI receptionist that answers every call, day and night."): the shop closed at night, the
  customer, the phone rings on "calls" and stops unanswered after "hours?"; "For a restaurant," is pasted on the shop's
  blank sign; on "Busier" a clean ruled sheet slides over the night, the clip lifts to its head and the typed strip
  "Busier is one system:" lands ("one system" highlighted on its words). Then one visual per feature: a web page with
  the word "menu" and dish rows as grey print lands on "menu", the browser bar is circled on "own website" with the
  caption "your own website"; an arrow leaves the menu on "orders" and a "pickup" order ticket (clock for "ahead") lands,
  circled on "pickup", caption "orders ahead"; the same phone rings again on "an", the caption "AI receptionist" writes
  on with an arrow to it, it lights and shows a live voice wave on "answers", is circled on "every call"; a sun lands on
  "day", a moon on "night". The lockup card is pressed on over the menu and ticket on "busier.ca" (captions fade under
  it) and holds 4.3 s to the last frame with the phone still answering below it. No numbers, stars, prices or quotes.
  Every word lookup now throws (`timeline: word ... not found`), so a re-voice that drops a keyed word fails at boot;
  the boot logs `timeline: all word lookups found` when clean. No typed seconds: every time is `T(word, beat)`.
- Only narrated words on screen (its pizza tasted like CARDBOARD, 2009, Domino's, brand study, price, convenience,
  taste, first, tied for last, recipe, two years, cardboard, early 2010, sales, US stores, more than, 14%, the lesson
  lines) plus, in the last beat, For a restaurant, Busier is one system:, menu, your own website, pickup, orders ahead,
  AI receptionist, and the lockup. Fake print is drawn as grey bars, never letters. No logos, no likenesses.

## Re-render

From the repo root:

    node harness/render.cjs social/busier-stories/stories/dominos/video --w 1080 --h 1920 --fps 30 --jpg --out <scratch>/render --mp4
    cd social/busier-stories && python3 lib/finish.py <scratch>/render/video.mp4 stories/dominos <scratch>/dominos.mp4 --hi FFD93B

Seconds per frame at 1080x1920 (single stills, 6 Dec): 0.15 s at 20.0 s (chart hold), 0.17 s at 40.5 s (Busier
beat, five features on screen), 0.19 s at 45.5 s (lockup). Blurred glide frames cost about 4 times more. Stills at
540x960 are cheaper.

## Weak spots

- The chart station sits on a mostly empty grid for about 4 s before the bar rises (the bar only moves on
  "more than fourteen percent", as the brief asks).
- The "2009" clipping lands while the camera is still gliding in, so it reads as motion rather than a clean landing.
- Ingredient chips before the rebuild are grey halftone discs: they read as "old" but not as specific ingredients.
- The customer bust with the phone at the ear is a simple blob silhouette; readable, not elegant.
- Busts have no faces by design (generic silhouettes).
- Busier beat: the clean sheet sits mostly empty for about 1.8 s ("Busier is one system:") before the menu lands, with
  only the dark phone on it.
- The paper clip on the pickup ticket overlaps its second item line and the menu card edge.
- The menu card and pickup ticket are small at phone size (about 360 and 230 px wide at 1080): readable as shapes and
  their one word each, not in detail.
