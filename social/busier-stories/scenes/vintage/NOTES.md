# vintage: "Saved by cereal" as a 1930s rubber-hose reel

One 13.9 s scene, 1080x1920, 30 fps, black and white, drawn entirely in code on a 2D canvas and rendered with
`harness/render.cjs`. Brief: `../BRIEF.md`. Word times: `../cereal-scene/timeline.json`.
Built 3 Dec 2026. Not committed (the brief says so). Cost: 0 USD.

## What is on screen

| Shot | Time | What happens |
| --- | --- | --- |
| 1 TV insert | 0.00 to 1.50 | Iris-in on the television on the fridge (empty podium, flags, bunting, no person). The year card `2008` stamps on at 0.47, the set hops, the antenna twangs. |
| 2 Master | 1.50 to 9.50 | Kitchen table two-shot, cut on "Two". SLIM turns his wallet upside down and shakes it (2.47 to 2.9): a moth flies out. Six letters marked `NO` flap in like birds and land on the six stamp sounds of the mix (3.71 to 4.92), each one sinks both founders a notch. On "So," the TV flares, one push-in (5.0 to 6.5), SLIM looks from the TV to the plain cereal box (7.07), the take on "they" (7.60), the pencil from behind his ear, the sketch, BUD doubts, then gets it on "cereal." (8.67) and claps. Both crouch at 9.26. |
| 3 Hero | 9.50 to 13.90 | Cut on "$40". SLIM holds `OBAMA O's` overhead, `CAP'N McCAIN'S` stands on the table and takes a bow on "box." (10.37), the `$40` tag swings in on a string. The hold stays alive: bounce on the 0.6 s pulse (BUD half a beat off), blinks, glances, a wink at 12.94, sparkles, moth round the lamp, the discarded `NO` letters on the floor. A partial iris closes from 13.25. |

The full plan with every word time is the comment at the top of `scene.js`; a short version sits at the top of `main.js`.

Words on screen, all set in code: `2008`, `ELECTION 2008`, `NO`, `OBAMA O's`, `CAP'N McCAIN'S`, `$40`. Nothing else.
No likeness of anyone: the TV shows an empty podium, the boxes show bowls of cereal. Nobody assembles a box by hand.
The two founders are original designs: SLIM (tall, hoodie, spiky hair, pencil behind the ear) and BUD (short, round,
shirt and braces, curly hair with one sprig).

## How it is built

| File | Job |
| --- | --- |
| `index.html`, `main.js` | Page and the `window.KF` contract. `?mode=sheet` shows the model sheet (`sheet.js`). `?raw=1` skips the film pass. |
| `ink.js` | The pen: seeded boil, even-weight outlines (`S.ink = 6.2 / camera zoom`), splines, the rubber-hose `noodle()` limb. |
| `cast.js` | The two characters as one rig with two proportion sets (`SLIM`, `BUD`). A pose is a flat object of channels (`POSE0`). Pie-cut eyes, gloves with three back lines, five hand poses, squash and stretch on torso and head. |
| `set.js` | The kitchen as two cached greyscale watercolour paintings (room, table with tablecloth), plus the live parts: TV picture, lamp, clock pendulum, kettle steam, city lights. |
| `props.js` | Cereal boxes (sprites with the labels, bendable for the bow), `NO` letters with wings, wallet, moth, pad, pencil, price tag, and the effects (impact stars, puffs, sweat, take lines, look-line dashes, sparkles, sunburst). |
| `scene.js` | The film: plan, keyframe tracks for SLIM, BUD and the props, camera, the two cel layers and the iris. |
| `film.js` | The reel: gate weave, flicker, halation, vignette, grain, dust, a hair in the gate, scratches, one warm silver tint. |

Rules the code keeps:
- Drawings are on twos (`fi` in `scene.js`, restarted at each cut on frames 45 and 285). Camera and film damage are on ones.
- Everything is seeded by frame number (`hash`, `rng` in `ink.js`): the same frame always renders the same.
- Two cel layers (A: chairs, legs, bodies, heads. B: table props, held props, arms, effects) are composited over the
  paintings with a soft drop shadow and a small per-drawing misregistration.
- Idle bob follows the mix: strong pulse every 0.6 s, phase from `beatPh()` (anchors 3.392, 5.086, 9.511).
- The `NO` landings sit on the stamp sounds of the mix (`LT` in `scene.js`), not on guessed times.

## How to re-render

From the repo root (about 8 min on 4 shared cores, then about 4 min for the finish):

```
OUT=<scratch dir outside the repo>
node harness/render.cjs social/busier-stories/scenes/vintage --w 1080 --h 1920 --fps 30 --jpg --out $OUT/render --mp4
cp $OUT/render/vintage.mp4 $OUT/vintage-silent.mp4
cd social/busier-stories
python3 lib/finish.py $OUT/vintage-silent.mp4 scenes/cereal-scene $OUT/vintage.mp4 --hi E8452E
ffmpeg -i $OUT/vintage.mp4 -vf "fps=2,scale=270:-2,tile=7x4" -frames:v 1 -q:v 3 $OUT/vintage-sheet.jpg
```

Caption highlight is a poster red (`E8452E`): the only colour in the frame, it reads on the cream tablecloth.

### Caption overlap in `lib/finish.py` (found here, not fixed there)

`lib/finish.py` starts the first line of every caption group 0.04 s early (line 31) but ends the previous group at the
next word's start (line 29). Where two groups touch, both phrases are burned on top of each other for 1 to 2 frames
(seen at 2.43 and 8.63 in the first finish of this scene, and it will be the same for every scene finished with it).
I did not edit the shared file. The delivered `vintage.mp4` was finished with the unmodified `lib/finish.py`, pointed at
a scratch copy of the scene audio folder in which only the `end` of the last word of each caption group is pulled in to
`next group start - 0.39`, which makes each group end exactly where the next begins. Word starts, highlights and the mix
are untouched. The clean fix belongs in `lib/finish.py`: subtract the same 0.04 from the next group's start in line 29.

## Stills while working

Any frame can be rendered alone: open `index.html?w=1080&h=1920` through `harness/server.cjs` and call
`KF.render(i, i / 30)`. The model sheet is `index.html?mode=sheet`.

## Weak spots (honest)

- Motion was judged from stills (every half second plus close pairs around every fast move), never watched in real
  time. Spacing on the wallet flip, the letter landings and the two takes may want a pass after a real viewing.
- The hero is crowded: the trophy box hides SLIM's hair, his raised arm passes over BUD's hair (and grazes BUD's eye
  on the two arrival frames at 9.5), BUD's pointing arm covers his own ear and cheek, and the `$40` tag sits at the
  right edge of the safe box. BUD stands between two arms with about 15 px of air on each side of his eyes.
- BUD sits partly in the right UI zone during the master (his outer hand and shoulder pass x 842).
- After the last caption (11.1 s) the lower third is tablecloth and floor only. It is not empty, but nothing plays there.
- The push-in is modest (1.0 to 1.17) because a stronger one put the table letters in the caption band.
- The wallet reads as a dark folded shape; "upside down" is carried by the flip and the shake, not by the drawing.
- Frame 0 is mostly black (iris-in), so the default cover frame of the Reel is weak. Pick a cover from the hero.
- Faces are symmetric front views with limited turn: the heads slide and tilt but never truly rotate.
- The film grain is heavy for the encoder: about 63 MB at crf 20 (36 Mbit/s). Instagram will recompress and soften it.
  Lower `out.globalAlpha = 0.3` in the grain block of `film.js` if a lighter file is wanted.
- The 2008 television is drawn as a period tube set to suit the reel; it is a style choice, not a fact claim.
