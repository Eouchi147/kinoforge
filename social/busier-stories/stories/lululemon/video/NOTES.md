# lululemon: "Up a flight of stairs", cut-paper theatre (three.js)

Length, beats and every cue come from `../timeline.json` (52.3 s, 1570 frames at the time of writing). Engine copied
from `ben-jerry/video/` (renderer and multiplane post in `main.js`, `paper.js` unchanged, `puppet.js` class unchanged
apart from per-figure skin colours, `stills.cjs`); the world, the people and the direction are new for this story.

## The grammar (not the ben-jerry stage)
No proscenium, no page turns. One paper street in Vancouver on real depth layers (sky flat, torn paper mountains and
sea, far towers and firs, then the street). Our house is a narrow two storey building in cutaway: a drab flight of
stairs behind a plain street door, the quiet shop upstairs. Its two facade flats hang on strings and fly out to open
the house or drop back in to hide it. The camera cranes up and down the house instead of changing sets; the hour
changes the light (night rain, grey day, dawn and dusk in the shop windows, sun, night).

| Beat | What happens |
| --- | --- |
| B0 hook | frame 0: the closed house at night in rain, warm blinds upstairs, an umbrella passing. "hidden": upper flat flies (one staffer waiting in the shop); "flight": lower flat flies (the stairs, a bare bulb); tilt down; passers-by walk past, one glances up and walks on |
| B1 | grey day upstairs: "Chip Wilson" card drops on the founder at his cutting table, he cuts cloth on "founded", the hand-lettered "Lululemon" sign drops on the wall; on "Vancouver" the camera cranes out over the city and mountains, "Vancouver" banner and "1998" card fly in |
| B2 | flats drop in, grey street: "West 4th Avenue" sign folds up from the sidewalk; push on the plain door; on "up" the flats fly out, the bulb flickers on, tilt up the stairs |
| B3 | the staffer sighs at the counter ("Sales were low"), wheels a rack of samples down the stairs (tilted, bumping per step) and out; the lower flat drops: the rack stands by the plain door; a passer-by looks |
| B4 | dawn in the windows ("mornings"), dusk and lamps ("evenings"); two people push the racks aside, the teacher comes up the stairs, three mats unroll ("yoga"), arms up ("classes"), tree pose ("right in the shop"), second dawn and dusk |
| B5 | sun: three with rolled mats come up the stairs; upstairs one holds a top against herself ("saw the clothes"); then the stairs fill with five people ("came back with friends") |
| B6 lesson | night, flats drop: the house is hidden, two passers-by miss it; on "give" the windows light and the door opens, on "reason" a mat unrolls across the sidewalk, on "come" they turn back to the door |
| B7 Busier | pan to a present-day studio and shop next door; a paper phone rises on its rod and searches ("search"); the studio lights ("studio"); the phone shows a website ("website"); a "Google profile" card drops and ticks complete ("completed"); online booking picks a time ("booking"); "Booked" on the phone and in the window ("book on the spot"); a customer walks to the door; the Busier lockup rolls down on a paper blind on "busier.ca" and holds to the end |

- Words on screen: Chip Wilson, Lululemon, Vancouver, 1998, West 4th Avenue, Google profile, Booked, and the lockup
  (Busier, More booked customers., busier.ca). No logos; the phone and profile drawings carry no copy, numbers or stars.
- People: eight generic paper figures (build, hair, clothes, skin tone only), no likeness.
- Timing: `act.js` looks up every action by word text and beat (`S('reason', 6)`); a missing word throws with its name.
  Puppets on twos, camera, light and flats on ones. Deterministic (seeded random only).
- Lockup: drawn in code on the blind (unlit material): ring #2f7df6, stroke 18% of diameter, node #79b4ff at 45 degrees
  upper right, Instrument Sans 600; placed from the camera so it sits inside the safe area (centre x 480, roller y 400).
- Debug params (stills only): `cam=x,y,zoom` overrides the camera, `tl=file` loads another timeline. Not used in renders.

## Files
`index.html` fonts and import map; `main.js` renderer and post (key light follows the camera); `paper.js` paper
toolkit; `puppet.js` puppets and `makePerson`; `world.js` stocks, scaffolding, the street, the house, props, phone
screens, profile card, lockup; `act.js` words, flats, hour, the eight scenes, camera, light.

## Render
Seconds per frame at 1080x1920: 1.37 (measured over 3 frames, shared 4-core CPU), about 36 min single process,
about 12 min in 3 chunks. Stills: `node social/busier-stories/stories/lululemon/video/stills.cjs --frames 0,300 --w 540 --h 960 --out DIR --sheet 6`
Full film (on GitHub): `node harness/render.cjs social/busier-stories/stories/lululemon/video --w 1080 --h 1920 --fps 30 --jpg --out <scratch> --mp4`
then `python3 lib/finish.py <silent.mp4> stories/lululemon <scratch>/lululemon.mp4 --hi EE6A5B` (coral of the mats).

## Weak spots (honest)
- Not rendered end to end here (by instruction): checked with 540x960 stills, a 1.5 s contact sheet and two 3 s motion ranges.
- Faces are simple cut shapes with swap mouths, no lip sync; profile puppets only.
- Walks plant feet without sliding on flat ground; on the stairs feet snap to step tops and can sit on an edge.
- People on the stairs overlap the shop floor line (paper theatre layering, not a true section).
- The yoga mats and the welcome mat are thin side-on strips; they read small at wide framing.
- Road reflections are banded strokes; rain is the same streak set in every street shot.
- The studio in the last beat has no person inside; the customer outside carries the human moment.
- B7 is a long hold on one framing (phone, card, window); the props change, the camera barely moves.
