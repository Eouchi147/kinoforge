# paper: cut-paper collage puppet theatre (colour)

One scene of "Saved by cereal", 13.9 s, 1080x1920, 30 fps, 417 frames. Built for `scenes/BRIEF.md` against the word
times in `scenes/cereal-scene/timeline.json`. Nothing here is committed or pushed by the builder.

## What it is
A tabletop paper kitchen at night, built in three.js and rendered with `harness/render.cjs`. Every element is its own
cut or torn piece of paper (painted paper, kraft, newsprint, printed stripes and dots) with a lighter paper core at the
cut edge, standing at its own depth so one key lamp throws real contact shadows between layers. The two founders are
jointed puppets with brass split pins at shoulder, elbow, wrist, hip, knee and neck; arms and legs are solved with
two-bone IK so hands land on what they hold and feet stay planted. Faces are cut paper: pupils that move inside the
whites, lids, brows, seven swap mouths, features that slide for a head turn.

- Puppets and props are sampled on twos (per shot) with a tiny seeded paper jitter; camera, light and the swinging lamp
  are on ones.
- Multiplane camera: background, puppet plane and foreground leaves render to separate targets, each with its own
  defocus, then stack. The camera only translates and dollies, so the layers give true parallax.
- Depth trick: the lamp sees true depth (shadows); the camera sees a remapped depth, so hands stay registered on props
  while the back wall and the leaves still slide.
- All words are set in code with web fonts: `2008` and `ELECTION 2008` on the TV (Bebas Neue), `NO` on the letters and
  `OBAMA O's`, `CAP'N McCAIN'S` on the boxes (Oswald 700, true lower case), `$40` on the tag (Playfair Display 900).
  The TV rally shows an empty podium, flags and balloons: no person, no likeness. The founders differ by build, hair
  and clothes only.
- Deterministic: every channel is a pure function of the frame number; all randomness is seeded.

## Shots (full plan with word times is the comment at the top of `main.js`)
1. 0.00 to 3.30: tight on the TV card (2008), pull back and rack focus to the table; B turns his wallet upside down on
   "out", only a moth comes out.
2. 3.30 to 9.50: two-shot; three NO letters land (3.50, 3.93, 4.43 on "no."); defeat; TV cuts to the rally; A looks
   TV, box, TV, box; idea at 7.60 (finger up, lamp flares); pencil from behind the ear; sketch 8.0 to 9.4; B doubts,
   then gets it at 9.2.
3. 9.50 to 13.90: the poster. A on his stool with OBAMA O's overhead, CAP'N McCAIN'S on the table under B's hand, the
   $40 tag swings in on the word from the lamp; second hoist on "a box."; they turn to us, then to each other, laugh.

## Files
- `index.html`: fonts, import map, loads `main.js`.
- `main.js`: shot plan, renderer, lights, multiplane post, per-frame staging, `window.KF`.
- `paper.js`: the paper toolkit (stocks, cut and torn edges, piece meshes, material, depth remap).
- `stage.js`: the kitchen set and the TV programme.
- `puppet.js`: the puppet class, IK, the two founders.
- `props.js`: table props, letters, boxes and their label art, the tag, the sketch.
- `act.js`: all choreography, camera and light channels.
- `stills.cjs`: render chosen frames for checking, for example
  `node social/busier-stories/scenes/paper/stills.cjs --frames 0-416:15 --w 540 --h 960 --out <dir> --sheet 7`.

## Re-render
From the repo root (about 1.5 s per frame on a free CPU, so run it in the background or in two chunks):

    node harness/render.cjs social/busier-stories/scenes/paper --w 1080 --h 1920 --fps 30 --jpg --out <scratch>/full --mp4

The mp4 lands as `<scratch>/full/paper.mp4` (silent). Then, from `social/busier-stories/`:

    python3 lib/finish.py <scratch>/paper-silent.mp4 scenes/cereal-scene <scratch>/paper.mp4 --hi F2C14E
    ffmpeg -i <scratch>/paper.mp4 -vf "fps=2,scale=270:-2,tile=7x4" -frames:v 1 <scratch>/paper-sheet.jpg

Debug view of any frame: add `?zoom=1&cx=540&cy=1000&focus=0` to the page URL (stills.cjs: `--param zoom=1`).

## Weak spots (honest)
- Faces are simple cut shapes with swap mouths; there is no lip sync and the head turn is a slide of the features, not
  a redrawn three-quarter head. It reads as puppet theatre, not as feature character animation.
- When A reaches for the pencil behind his ear (7.76 to 7.96) his near arm crosses his own face for about five frames.
- In the defeat beat (4.5 to 5.6) A's face is down on his arms, so the emotion there is carried by B and the lamp.
- The sketch on the pad is small on screen (the pad lies flat); the drawing action reads from the hand, the result
  reads better in the last shot.
- In the last shot the trophy box overlaps the top of A's hair by a few pixels, and B's raised arm passes in front of
  the back of his own head. A's stool appears under his feet across the cut (a time jump); nothing shows him climbing.
- The hold from 11.7 to 13.9 is alive (breathing, tag and lamp sway, moth, blinks, a shared laugh) but it is a hold;
  a studio would add one more piece of business.
- Depth of field is a three-plane approximation, and the lamp has no visible light cone in the air.
- Rendering runs on CPU WebGL: slow (about 10 minutes for the full scene).

## Last render (checked by the builder)
- Rendered in two background chunks (frames 0 to 208 and 209 to 416, about 7 minutes each at 1.5 s per frame), shot 1
  re-rendered once after the opening camera was lowered so B's hands and wallet clear the caption band.
- ffprobe on the finished file: h264, 1080x1920, 30 fps, 417 frames, 13.9 s, with the aac mix from `cereal-scene`.
- Contact sheet made from the finished file and looked at: captions sit on table legs, knees and floor in every shot;
  A's shoes on the stool are inside the caption band in the last shot but beside the caption, not under it.
- Captions highlight colour: F2C14E (the lamp's mustard).
