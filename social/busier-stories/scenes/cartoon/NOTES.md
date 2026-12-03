# cartoon: "Saved by cereal" as a hand-drawn 2D cartoon

One scene, 13.9 s, 417 frames at 30 fps, 1080x1920. Drawn entirely in code on a 2D canvas and rendered with
`harness/render.cjs`. No image or video model, no external art. Brief: `../BRIEF.md`. Word times: `../cereal-scene/timeline.json`.

Status on 3 Dec 2026: rendered, finished with captions and sound, contact sheet looked at. Not committed (the task said
do not commit or push). Outputs are in the session scratch folder, not in the repo.

## What is in the film

| Shot | Time | What happens |
| --- | --- | --- |
| 1 wide, night kitchen | 0.00 to 5.00 s (frames 0..149) | Tall looks into his wallet, turns it upside down and shakes it on "out of money": one moth flutters out and goes to live at the lamp. Short has his face in his hands. Three letters stamped `NO` land on "Every", "investor", "no."; each one makes both of them sink, until Tall's chin is on the table and Short is down to his eyes. |
| 2 close on Tall | 5.00 to 7.73 s (frames 150..231) | A sigh. His eyes go to the TV (`ELECTION 2008`), his head follows, then eyes to the plain cereal box, TV, box. Squash, and on "they" he shoots upright with the idea. |
| 3 two shot | 7.73 to 9.50 s (frames 232..284) | Tall sketches fast with his tongue out, Short leans away with folded arms and one brow up. On "cereal." Tall turns the sheet to us (a cereal box); Short gets it. |
| 4 hero, dawn | 9.50 to 13.90 s (frames 285..416) | Cut on "$40": `OBAMA O's` goes up like a trophy, `CAP'N McCAIN'S` stands on the table under Short's hand, the `$40` tag swings in and settles, loops rain on the table. The pose then holds and lives: breathing, blinks, looks, a pat on the box, a small fist, the tag, the TV, the sunrise. |

Words on screen, all set in code: `2008` (wall calendar), `ELECTION 2008` (TV lower third), `NO`, `OBAMA O's`,
`CAP'N McCAIN'S`, `$40`. No likeness of any real person: the TV shows an empty podium with bunting, the founders are told
apart by build, hair and clothes only (lanky, mustard hoodie, dark mop; stocky, pale shirt, loose red tie, copper hair).

## How it is built

| File | Job |
| --- | --- |
| `index.html`, `main.js` | Page and harness contract (`window.KF`, `KF_READY`). Loads the three fonts, then `scene.js` (or `sheet.js` with `--param mode=sheet`). |
| `ink.js` | The drawing engine: seeded noise, easing, splines, tubes, the boil field `W()` (reseeded every 3 frames), variable width ink lines (`inkLine`), grouped shapes that share one silhouette (`group`), the one shadow tone (`crescent`), paper and gouache texture. |
| `rig.js` | The two characters as constructions: a flat pose object (`POSE0`), `solve()` (spine, shoulders, two bone IK with rubber stretch, optional elbow and hand angle overrides), `drawBody`, `drawArm`, `drawHand`, `drawLegs`, the face (eyes with lids and pupils, brows, mouth, nose, hair with follow-through). |
| `props.js` | Everything that is not a person: boxes and their lettering, wallet, letters, sketch, pencil, price tag, TV and its broadcast, lamp, bowl, mug, chair. |
| `set.js` | The painted kitchen in two moods (night, dawn): wall, tiles, counter, window with city, table. |
| `scene.js` | The film. The plan and word times are the comment at the top. Pose library per shot, `track()` (keys with easing on arrival), `twos()`, camera with parallax, light passes, rim light from the TV or the sun. |
| `sheet.js` | Pose sheet used early for design checks. Not part of the film. |

Rules the code follows: characters animate on twos (`twos(f)`), camera, effects, the pencil scribble and the box thrust on
ones. Every frame is a pure function of the frame number (seeded noise only, no `Math.random`, no clock). Fast moves get a
smear echo of the hand (`smearOf`), hair and hoodie strings lag behind the head (`lagOf`, clamped). A hand that changes grip
does it in one drawing (pose pop) instead of a blended in-between.

## How to render again

From the repo root (`<out>` is any folder outside the repo):

```
node harness/render.cjs social/busier-stories/scenes/cartoon --w 1080 --h 1920 --fps 30 --jpg --out <out>/render --mp4
cp <out>/render/cartoon.mp4 <out>/cartoon-silent.mp4
cd social/busier-stories && python3 lib/finish.py <out>/cartoon-silent.mp4 scenes/cereal-scene <out>/cartoon.mp4 --hi F2C14E
ffmpeg -i <out>/cartoon.mp4 -vf "fps=2,scale=270:-2,tile=7x4" -frames:v 1 <out>/cartoon-sheet.jpg
```

`render.cjs` names its file after the scene folder (`cartoon.mp4`), so render into a subfolder and copy it to
`cartoon-silent.mp4`. About 0.17 s per frame on a free machine, 2 to 5 minutes for the film when the cores are shared.
Useful switches: `--start N --end M` for a range, `--param safe=1` draws the safe box, the caption band and the frame
number, `--param norim=1` turns the rim light off, `--param mode=sheet` shows the pose sheet.

Evidence from the last run (3 Dec 2026): `ffprobe` on the final file gives h264 1080x1920, 30 fps, 13.9 s, 417 frames, plus
AAC audio 13.898 s. A frame difference scan of all 417 frames shows the three cuts at frames 150, 232 and 285 and no stray
single frame jumps. Contact sheet looked at after the last render.

`bash tools/verify.sh` on 3 Dec 2026: secrets, json, syntax, workflows, text, prompts, battlemap, social and docs pass.
The director gate fails on `test_free_sound` with `ModuleNotFoundError: No module named 'librosa'`: a missing Python
module in this container, not touched by this folder (installing was not allowed in this task).

## Lessons from this build

- `tube()` caps in `ink.js` were drawn concave for most of the build (the half circle swept the wrong way). It showed as
  "bites" at elbows and notches at shoulders, and I first treated the symptoms. Check a primitive with numbers
  (`node -e` on a straight tube) before staging around it.
- Blending between a pose with an elbow override and a pose without one throws the arm through nonsense. Pop the arm keys
  on one drawing instead (`ARMK` in `scene.js`).
- A raised lower lid with the full eye outline still drawn reads as glasses. The outline is now clipped below the lower lid.
- When a character lies flat on the table, his upper arms must pass behind his head: they are drawn once behind the body
  and again, clipped to the table top, in front of it.

## Weak spots (honest)

1. The hero hold is long (about 3.3 s after the tag settles) and the staging does not change: it breathes, blinks and
   looks around, but there is no second idea in it. A professional short would add one more beat.
2. Arms are tubes with two bones. Tight folds (Short's folded arms in shot 3, his small fist in shot 4) read, but they are
   the least elegant drawings in the film. Hands are simple three finger mitts; the grip on the wallet and on the hero box
   is a hand placed on the prop, not fingers wrapped around it.
3. In shots 1 and 4 the characters are fairly small in the frame, because the safe box, the caption band and the wide
   kitchen all have to fit. Faces are readable on a phone but not large.
4. The first second is quiet (a man looking into a wallet, a blink). As a hook for a Reel it is slow.
5. Short's "head in hands" and his sink behind the table edge are clear, but once sunk his arms are not drawn, only his
   hands on the edge. It reads as a cartoon convention, not as anatomy.
6. The sketch that Tall turns to us is a simple box drawing. The match cut from the sketch to the finished box works on
   colour and timing more than on exact position.
7. The boil is a global warp of the outlines, not redrawn lines, so it is gentler and more regular than real hand
   inking. The paper grain is an overlay, not pigment.
8. Lip sync is not attempted: the narration is a voice over, mouths act the mood only.
9. Not checked: playback on a phone with the Instagram interface on top. The safe box and caption band were checked with
   the `safe=1` overlay on stills only.
