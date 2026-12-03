# Anime drama: "Saved by cereal" (character scene sample)

One 13.9 s scene (417 frames, 30 fps, 1080x1920), drawn entirely in code on a 2D canvas and rendered with
`harness/render.cjs`. Limited animation, the way a drama anime stages it: composed drawings, lit like film, with full
animation only where it counts (eyes, hair, hands, the sketching hand, the price tag).

## Shots (word times from `scenes/cereal-scene/timeline.json`)

| Time (s) | Shot | What lands on which word |
| --- | --- | --- |
| 0.00 to 3.29 | The kitchen, wide, slow push in | title `2008` at 0.47; wallet turned over on "out" 2.47, shaken on "of money"; both sink before the cut |
| 3.29 to 4.99 | Split screen, both faces | letter 1 at 3.31 "Every", letter 2 at 3.70 "investor", the big stamp on "no." 4.41 with one negative impact frame; A's eyes go into shadow, B's close, a sweat drop |
| 4.99 to 9.51 | The turn, one setup | eyes lift 5.05, head 5.35, rack focus to the TV for "presidential election", eyes drop to the box 7.02, the idea 7.46 (crash push, flash, speed lines), sketching from 7.79 "design", the bowl on "cereal.", B's eye strip 8.55, he gets it 9.08 |
| 9.51 to 13.90 | The trophy, low angle | box thrust up on "$40", tag swings in, second box rises, B's fist on "box." 10.37, then a hold with life |

The eye panel, the sketch panel and B's eye strip in shot 3 are drawn-animation panels over one setup, not new shots.

## Files

- `index.html`, `main.js`: page boot and the `window.KF` contract. `?mode=sheet` shows the character sheet (`sheet.js`).
- `kit.js`: maths, easing, seeded noise, cel layers (rim light and core shadow by silhouette offset), bloom, grain,
  vignette, speed lines, streaks, dust.
- `chars.js`: the two founders in head units (cranium radius 100, three quarter view): face, eyes (iris gradient,
  two highlights, lash wedge, lid shadow), brows, mouth shapes, hair as locks with a highlight ring, hands, hoodie,
  shirt and tie, arms.
- `world.js`: the painted kitchen (cached once), the city window, the TV broadcast, lamp, props, the two cereal boxes,
  the price tag, the letters and the stamp. Every word on screen is set here in code.
- `film.js`: the four shots, the camera, the acting, the timing. The shot plan is the comment at the top.

Words on screen: `2008`, `ELECTION 2008`, `NO`, `OBAMA O's`, `CAP'N McCAIN'S`, `$40`. No likeness of anyone: the
election is an empty podium, flags and bunting; the founders are generic (tall with dark hair and a hoodie, shorter
with chestnut hair, shirt and loose tie). No brand marks. Nobody assembles a box.

## Re-render

From the repo root (frames and mp4 go to scratch, never the repo):

```
OUT=<scratch>/scenes-out/anime
node harness/render.cjs social/busier-stories/scenes/anime --w 1080 --h 1920 --fps 30 --jpg --out $OUT/full
ffmpeg -y -framerate 30 -i $OUT/full/frames/%05d.jpg -c:v libx264 -preset slow -crf 15 -pix_fmt yuv420p $OUT/anime-silent.mp4
cd social/busier-stories && python3 lib/finish.py $OUT/anime-silent.mp4 scenes/cereal-scene $OUT/anime.mp4 --hi FFD23E
ffmpeg -y -i $OUT/anime.mp4 -vf "fps=2,scale=270:-2,tile=7x4" -frames:v 1 $OUT/anime-sheet.jpg
```

Speed on 4 shared cores: shots 1 to 3 about 0.3 to 0.6 s per frame, shot 4 about 3 s per frame (blurred foreground
and the god rays). The full film took about 4 minutes in three parallel frame ranges (`--start`, `--end`).
Stills: add `--start N --end N+1`. Character sheet: add `--param mode=sheet --start 0 --end 3`.

## Weak spots (honest)

- The faces are clean vector anime, not hand-drawn key animation: line weight is uniform, and the three quarter head
  is one construction that slides its features, so head turns are small. The look-up pose in shot 4 is the weakest
  drawing (the jaw from below is only hinted).
- Hands are simple. The fist and the sketching hand read; the open hands in the wide shot and the fingers under the
  box are basic shapes.
- Shot 1: the wallet is small in the wide frame, so "turns it upside down, nothing falls" reads but is not loud.
  The lower quarter of the frame is plain floor.
- Shot 3 first half is dark above A's head; the papers on the table are flat parallelograms.
- Shot 4: B is partly behind the second box and close to the right edge of the safe area; the backdrop is a
  graphic burst, not a painted low-angle kitchen.
- While the price tag is still swinging (about 9.6 to 10.8 s) its tip crosses the last letter of `OBAMA`; at rest
  the label is clear. In the sketch panel the hand's lower edge comes within a few pixels of the caption band.
- The stamp in shot 2 covers the top of B's hair and touches A's chin.
- Not checked: the look on a phone screen with the Instagram interface on top; no human has watched it with sound.
