# hawaiian-pizza: "Pineapple in Chatham", cut-paper map and diner (three.js)

49.3 s, 1080x1920, 30 fps, 1479 frames. Built for `stories/BRIEF.md` from `../timeline.json` (fetched at load).
Engine copied from `../../ben-jerry/video/` (renderer and multiplane post in `main.js`, `paper.js` unchanged, the
`Puppet` class in `puppet.js` with per-figure skin and an apron paint added, `stills.cjs`). World, people and direction
are new. Nothing here is committed or pushed by the builder.

## The grammar (not the ben-jerry stage, not the lululemon cutaway)
No proscenium, no page turns, no facade flats. The film is a paper road map: a single sheet in the front layer that
unfolds down over the stage along its creases (alternate panels shade as they squeeze) and folds back up to reveal the
set behind it, with the focus pulling between the sheet and the stage. Places on the map pop up from it.

| Beat | What happens |
| --- | --- |
| B0 hook | frame 0: a Hawaiian pizza lying on a paper map of North America. "invented": the pizza hops to the islands, a pin drops, tag "Hawaii", a torn red cross lands on it; "It was invented in": a dashed route runs to the Great Lakes with the pizza riding it; "Chatham": pin and tag "Chatham, Ontario" |
| B1 | the map folds up: a liner at dawn sails right to left. Sam at the rail; "Sam Panopoulos" drops on strings; "Canada": the far coast folds up, card drops; "Greece": the suitcase tag swings; "1954.": a stamp slaps on the case |
| B2 | the sea sinks, the restaurant folds up at dusk. "brothers": two brothers walk in; "ran": arms open; "Satellite": the sign lights, bulbs chase; "Restaurant": the satellite on the mast spins; "Chatham.": road sign folds up. Push into the lit window, cut inside |
| B3 | the counter and kitchen pass. "1962,": calendar page drops; "canned": Sam lifts the can; "pineapple" to "pizza.": six rings leap from the can and land on the pizza; "sweet and sour dishes": two bowls slide along the pass under their tag; "bet on sweet with savory": a balance drops, ring on one pan, slice on the other, levels on "savory" |
| B4 | close on the can: it turns until the plain word Hawaiian comes round ("brand", "can."). "People told him he was crazy": three customers frown, one taps his temple, one shakes his head, doubt squiggles; Sam shrugs |
| B5 | the map unfolds over the diner; "caught on": pizzas on pins pop up from Chatham outward; "far beyond": pull back over the whole map |
| B6 lesson | the map folds away. Sam pushes the pizza along ("new idea"), lifts a slice ("only works"), holds it out ("people"); the doubtful man takes it ("get") and bites ("try"): wide eyes, grin, little bursts, the others lean in |
| B7 Busier | a street map of a town today unfolds. A pizzeria pops up; "find": a blue pin drops on it with a ripple; "reach": a dashed path runs from a customer to the door and he walks it; "one system": a ribbon runs to three stations; "menu online": a tablet with the menu and tag "menu online"; "pickup orders sent to your phone": an order slip flies into the owner's phone, lands as an order card, tick on "phone" (tag "pickup orders"); "chat that answers questions": question bubble, the answer types then fills with a tick (tag "chat"), "day and night": the disc turns sun to moon. Each station gets its own close-up for 1.3 to 2 s. On "busier.ca" a cream sheet unfolds down with the lockup and holds about 4.4 s with a slow push |

- Words on screen (all set in code): Hawaii, Chatham, Ontario, Sam Panopoulos, Canada, Greece, 1954, Satellite
  Restaurant, Chatham, 1962, sweet and sour, sweet, savory, Hawaiian (the can, own type and drawing, no brand design),
  menu online, pickup orders, chat, and the lockup (Busier, More booked customers., busier.ca). The menu board and
  phone screens use drawn bars only. Fonts: Playfair Display, Bebas Neue, Oswald, Instrument Sans.
- People: seven generic paper figures (build, hair, clothes, skin tone only): Sam (shown twice: on the ship, and at the
  restaurant and counter), two brothers, three customers. No likeness.
- Lockup: drawn in code (`paintLockup` in `sets.js`) on an unlit card: ring #2f7df6, stroke 18% of its diameter, node
  #79b4ff on the ring at 45 degrees upper right, wordmark Instrument Sans 600.
- Timing: every action looks up its word by text and beat (`S('pickup', 7)`), a missing word throws; the camera keys in
  `act.js` are word keyed too. Puppets and props on twos, camera, light and folds on ones. Deterministic.

## Files
`index.html`, `main.js` (renderer, half resolution defocus, 1536 shadow map), `paper.js`, `puppet.js`, `sets.js`
(stocks, scaffolding, creases, pizza, rings, slice, can, pin, tag, lockup), `set_map.js` (map, sea), `set_diner.js`
(restaurant front, counter), `set_shop.js` (town, stations, lockup sheet), `act.js` (words, folds, camera, light),
`c_open.js`, `c_counter.js`, `c_end.js` (choreography), `stills.cjs`.

## Render cost (6 Dec, shared 4-core CPU, measured with harness/render.cjs at 1080x1920, excluding page load ~4 s)
Frames 240, 930, 1300: 0.51, 0.53, 0.42 s per frame (machine quiet at the time; expect more under load). Full film in
one process about 13 minutes.

## Re-render
From the repo root (or `chunks: 3` on GitHub):

    node harness/render.cjs social/busier-stories/stories/hawaiian-pizza/video --w 1080 --h 1920 --fps 30 --jpg --out <scratch> --mp4

then from `social/busier-stories/`: `python3 lib/finish.py <silent.mp4> stories/hawaiian-pizza <scratch>/hawaiian-pizza.mp4 --hi FFC83D`.
Stills: `node social/busier-stories/stories/hawaiian-pizza/video/stills.cjs --frames 0,300 --w 540 --h 960 --out DIR --sheet 6`.

## Weak spots (honest)
- The concertina is a 2D squeeze with alternating shading, not a true 3D fold; used four times (B0 to B1, B5 in and out, B7, lockup).
- Faces are simple swap mouths, no lip sync; the slice bite is a swap to a bitten cut.
- The rings and the slice are small on screen; the narration carries them.
- In B3 and B6 the lower third of the frame is mostly the red counter front (calm, but plain).
- B7 overview frames are small; each feature reads in its own close-up, the overview only lasts about 0.4 s.
- The sun and moon disc on the chat station is small.
- Not rendered end to end locally and not finished with sound (per instructions): checked with 540x960 stills, a
  1.5 s contact sheet and two 3 s motion ranges (14.5 to 17.5 s, 43.5 to 46.5 s).
