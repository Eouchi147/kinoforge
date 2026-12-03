# Character scenes: one 14 second scene, acted by characters, in several techniques

Sam's verdict on the earlier samples (3 Dec 2026): the text-and-shapes videos were liked for voice and story, but the
"four looks" were "a reskin". His words: "I expected new types of videos, maybe with characters, like proper stories with
moving characters and all, some cartoon style, some paper collage, some 3d, and more ! I need to be blown away".
Bar (his words): "relevant, accurate, well directed and properly done". "Premium, not AI slop".

So: the same 14 seconds of narration, acted out by characters who move, think and react, each time in a different
animation technique. These are samples. He judges the technique. If it looks cheap, stiff or empty, it fails.

## The scene (same for every technique)

Narration (voice already made, do not change it): `scenes/cereal-scene/` holds `script.json`, `timeline.json`
(every word with start and end in seconds), `mix.wav` (voice, score, sound). Length 13.9 s, 30 fps, 417 frames, 1080x1920.

| Time (s) | Narration | What the characters do |
| --- | --- | --- |
| 0.0 to 3.3 | "2008. Two founders are out of money." | Night, a small apartment kitchen table. Two young founders. One has his head in his hands, the other turns a wallet upside down (nothing falls out) or flips through maxed credit cards and drops them on a pile. An election plays on a small TV in the background. |
| 3.3 to 5.0 | "Every investor says no." | Rejection: letters marked NO land on the table one after another (or a laptop pings NO, NO, NO). Each one makes them sink lower. A beat of real defeat. |
| 5.0 to 9.5 | "So, in the middle of a presidential election, they design a breakfast cereal." | The turn. One founder looks from the TV (election: a podium, flags, bunting, the year 2008; no person's likeness) to the plain cereal box and bowl on the table. The idea lands: he straightens, eyes wide, grabs a pencil and sketches fast. The other leans in, doubtful, then gets it. |
| 9.5 to 13.9 | "Forty dollars a box." (ends 11.1 s, then music) | Payoff. The finished cereal box is held up like a trophy: its label reads OBAMA O's. A second box, CAP'N McCAIN'S, stands beside it. A price tag swings in: $40. Both founders light up. Hold the hero pose with life in it (breathing, blink, tag swinging, TV flicker) to the last frame. |

Read the exact word times from `timeline.json` and hit them: an action lands on its word, never late.

## Accuracy (this is a true story about real people; these are hard limits)

- The two founders are generic stylised characters. Do not try to make them look like the real people. Distinguish
  them by build, hair and clothes (for example one tall in a hoodie, one shorter in a shirt), nothing more.
- No likeness of any politician anywhere. The election is shown by a podium, flags, bunting, a map, "2008".
- Do not show the founders gluing, folding or assembling boxes by hand: our sources do not support it. Designing
  (sketching on paper) is supported. The finished box simply appears as the result.
- The only words allowed on screen: `2008`, `NO`, `OBAMA O's`, `CAP'N McCAIN'S`, `$40`, and tiny incidental labels such as
  `ELECTION 2008`. Every word is set in code, spelled exactly. No brand logos (no card network marks, no real cereal
  brands, no Airbnb mark). No em dash, no en dash, no three dots, no emoji.
- No box counts, no debt figures, nothing else stated as fact.

## Craft bar

- Characters act. Anticipation before a move, overlap and settle after, weight, arcs. Eyes lead, then head, then body.
  Faces or heads show the feeling (defeat, the spark, pride). Nobody is ever frozen: breathing, blinks, small shifts.
- A living world: TV flicker on the wall, a window with night city light, steam, a hanging lamp that sways a little.
- Directed like film: 2 to 4 shots (or one shot with a motivated camera move), a reason for every cut, cuts land on
  narration beats. The hero frame at the end is a poster.
- Vertical 9:16 for Instagram Reels. Keep faces, hands and key props inside x 119..842, y 288..1250 (the app covers the
  right edge and the bottom). The picture itself fills the whole 1080x1920 frame edge to edge.
- Captions are burned in afterwards in a band around y 1330..1480: keep that band free of faces, hands and labels, but do
  not leave it empty either (table top, floor, foreground objects are fine there).
- Deterministic: every frame is a pure function of its frame number. No Math.random without a seed, no wall clock.
- No cheap tells: no limbs detached from bodies, no parts sliding without cause, no popping, no z-fighting, no
  placeholder shapes, no flat empty backgrounds, no default fonts, no perfectly linear moves.

## Files and tools

- Work only inside your own folder `social/busier-stories/scenes/<your style>/` in `/home/user/kinoforge`. Do not edit
  any other file. Do not run git commit, git push, npm install or pip install. Add a short `NOTES.md` there at the end
  (how it is built, how to re-render, weak spots).
- Scratch output (frames, mp4s, stills) goes in
  `/tmp/claude-0/-home-user/8cb9c912-7713-5653-b22c-03860a7fe2d7/scratchpad/scenes-out/<your style>/`, never in the repo.
- Browser techniques (canvas, WebGL, three.js): page sets `window.KF = { width, height, fps: 30, duration: 13.9, canvas,
  render(i, t) }` then `window.KF_READY = true`; width and height come from the `w` and `h` query parameters. Render from
  the repo root with
  `node harness/render.cjs social/busier-stories/scenes/<style> --w 1080 --h 1920 --fps 30 --jpg --out <scratch dir> --mp4`
  (`--start N --end M` renders a frame range for stills; frames land in `<out>/frames/`). three.js is at
  `/harness/node_modules/three/build/three.module.js` (import map as in `proto/sc-paper/index.html`), helpers in
  `harness/kit/film.js`, fonts in `/harness/node_modules/@fontsource/` and `social/busier-edu/fonts/`. Chromium renders
  WebGL on the CPU (SwiftShader), so heavy shaders are slow: measure seconds per frame early.
- Blender: `python3 -c "import bpy"` works (bpy 5.3.0, Cycles on CPU, no GPU; check which denoisers exist before relying
  on one).
- Finish (captions and sound): from `social/busier-stories/`, run
  `python3 lib/finish.py <silent.mp4> scenes/cereal-scene <out.mp4> [--hi RRGGBB]` (`--hi` is the highlight colour of the
  spoken word; pick one that fits your palette).
- The machine has 4 CPU cores shared with six other builders working at the same time. Iterate on single stills
  (cheap), and do full renders rarely. A foreground command is killed after 10 minutes: run long renders in the
  background (or in frame-range chunks) and wait with a loop such as `until [ -f done.flag ]; do sleep 10; done`.
- Look at your own frames with the Read tool (it shows images). Judge them as Sam would. A contact sheet:
  `ffmpeg -i x.mp4 -vf "fps=2,scale=270:-2,tile=7x4" -frames:v 1 sheet.jpg`.
