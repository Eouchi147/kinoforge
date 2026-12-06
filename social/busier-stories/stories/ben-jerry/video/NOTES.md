# ben-jerry: "The five dollar course", cut-paper puppet theatre (three.js)

52.88 s, 1080x1920, 30 fps, 1586 frames (re-voiced 6 Dec; the ending rebuilt for the new Busier beat). Built for `stories/BRIEF.md` from `stories/ben-jerry/timeline.json`.
Look and engine come from `scenes/paper/` (the 14 s sample Sam picked), copied here and extended; the old folder is
untouched. Nothing here is committed or pushed by the builder.

## What it is
A handmade paper theatre on a wooden stage with a velvet valance, curtain legs and footlights. Every set is its own
stack of cut and torn paper on real depth layers (one key light casts real soft shadows between layers), and every
set change is a paper move that starts on its beat:

| Beat | Set | How it arrives |
| --- | --- | --- |
| B0 hook | 1970s kitchen at night: the friends at the table, the course booklet open on a stand, a paper cone in a glass | frame 0, tight; the camera pulls back to reveal the stage |
| B1 | porch and mailbox, morning; sun rises on a string; name cards; torn bill posted; booklet springs out ("Penn State", "correspondence course"); ticked test, open book | the kitchen turns away like a page, hinged at the left edge |
| B2 | dusk street of empty shopfronts: golden bagel flown in, a steel machine rolls in on a wagon and is crossed out with torn red strips, cone flown down, scoop drops on "ice cream" | the porch slides off on its rails while the street rolls in |
| B3 | office desk: "Twelve thousand dollars", two stacks slammed down ("four thousand each"), a pop-up bank unfolds on the desk and pushes out the third stack ("a four thousand dollar bank loan") | the street folds flat, the office folds up layer by layer |
| B4 | Burlington, Vermont: snowy hills fold up in layers, calendar page "May fifth, 1978", the gas station pops up on "opened", pumps on "gas station", road sign "Burlington, Vermont", rain cloud on "fail", banner "Free ice cream", calendar page "first anniversary" with a cone and a candle | the office turns away like a page |
| B5 lesson | the shop door, close: Ben shrugs, tosses the booklet, opens the door; warm light spills out | two wall flats slide in on rails over the station |
| B6 Busier | Ben wedges the door open ("keep it open"); the cafe pops up on "Busier", the phone plinth on "system"; "never closes": the sun and moon wheel turns to night, the night flat drops, windows, bulbs and an "Open" sign on the door light up; "customers order ahead on your website": a paper phone folds up showing the cafe's own website (menu rows with cones, an "Order ahead" button), the button is tapped on "ahead", turns green with a tick on "website" and a paper order slip flies from the phone into the cafe door; "a chat answers their questions": a paper "?" bubble drops on "chat", a blue answer bubble swings in on "answers" with typing dots and fills with lines and a tick on "questions"; "an AI receptionist picks up every call": the phone rings on "an AI", the card "AI receptionist" swings in on "receptionist", the call is picked up on "picks" (caller, moving voice line); "day and night": the wheel turns to day and back to night; the bubbles and card fly out and the Busier card drops on strings on "busier.ca" and sways to the last frame (about 4.5 s hold). The camera visits each helper in turn (phone, chat, phone, back out for the sky, then the card) | the door set folds flat, the cafe folds up |

- Puppets: two generic friends, by build, hair and clothes only (no likeness). Jerry: taller, beard, plaid shirt with
  rolled sleeves. Ben: rounder, curly hair, ringer tee. Brass split pins at every joint, two-bone IK for arms and legs,
  cut-paper faces (pupils, lids, brows, swap mouths). Two copies of the pair exist so the set that leaves and the set
  that arrives can both hold them.
- Words on screen, all set in code: Penn State, correspondence course, Ben Cohen, Jerry Greenfield, Twelve thousand
  dollars, four thousand each, a four thousand dollar / bank loan, May fifth, 1978, Burlington, Vermont, Free ice
  cream, first anniversary, Booked, and the lockup (Busier, More booked customers., busier.ca). Fonts: Playfair Display,
  Cormorant Garamond, Oswald, Bebas Neue, Permanent Marker, Instrument Sans (lockup and Booked). No brand marks, no cow,
  no figures on the bill.
- Lockup: drawn in code on a cream card (unlit material so the colours stay true): ring #2f7df6 with a stroke of 18%
  of its diameter, node #79b4ff on the ring at the upper right, wordmark Instrument Sans 600.
- Timing: `act.js` looks every action up by word text and beat (`S('equipment', 2)`), so a re-voice re-times it; a
  missing word throws (`word "x" not in beat n`). Blinks are fractions of a beat's span (`blinkAt`), the opening pull
  starts from `B(0)`: no typed-in seconds anywhere. The B6 camera keys live in `chorShop().cam`, also word-keyed.
  Puppets and props are sampled on twos, camera, light and set moves on ones. Every frame is a pure function of its
  index (seeded random only; look-at targets are solved in two passes inside the frame).

## Files
- `index.html` fonts and import map; `main.js` renderer, lights, multiplane post (bg, mid, fg each with its own
  defocus; during a page turn the turning set is drawn last), `window.KF`.
- `paper.js` the paper toolkit (copied unchanged from the sample).
- `puppet.js` puppet class (from the sample, generalised) and the two friends.
- `sets.js` stocks, set scaffolding (wrappers per depth layer, flaps hinged on the floor line, strings), shared props,
  the theatre. `set_kitchen.js`, `set_mid.js`, `set_end.js` the seven sets.
- `act.js` word lookup, transitions, camera, lights; `c_kitchen.js`, `c_mid.js`, `c_end.js` choreography per beat.
- `stills.cjs` render chosen frames: `node social/busier-stories/stories/ben-jerry/video/stills.cjs --frames 0,300 --w 540 --h 960 --out DIR --sheet 6`

## Render cost (6 Dec, measured on the shared 4-core CPU, 1080x1920)
Frames 600, 1262, 1500: about 1.5 s per frame after page load (load about 5.5 s), so roughly 40 minutes in one process for 1586 frames.

## Re-render
From the repo root, two chunks in parallel (about 1.35 s per frame per process on the shared 4-core CPU, about
0.7 s per frame effective, about 20 minutes for the film):

    node harness/render.cjs social/busier-stories/stories/ben-jerry/video --w 1080 --h 1920 --fps 30 --jpg --out <scratch>/full --start 0 --end 793
    node harness/render.cjs social/busier-stories/stories/ben-jerry/video --w 1080 --h 1920 --fps 30 --jpg --out <scratch>/full --start 793 --end 1586
    ffmpeg -framerate 30 -i <scratch>/full/frames/%05d.jpg -c:v libx264 -crf 16 -pix_fmt yuv420p <scratch>/silent.mp4

Then from `social/busier-stories/`:

    python3 lib/finish.py <scratch>/silent.mp4 stories/ben-jerry <scratch>/ben-jerry.mp4 --hi F4B942

Captions highlight colour: F4B942 (the harvest gold of the kitchen and the sun).

## Weak spots (honest)
- Faces are simple cut shapes with swap mouths, no lip sync; a head turn is a slide of the features.
- Folds backwards read as the set receding into depth (the depth remap exaggerates far layers), not as a perfectly
  flat fold onto a page; during a fold there are a few frames of bare stage.
- The page turn is a 2D squeeze toward the left edge with a shade, a cast-shadow fin and a light edge, not a curled
  3D page.
- Puppets keep their feet planted except Ben's short walk to the door; the walk is a simple step cycle.
- The booklet on its spring and the money stacks are small on screen; the narration carries them.
- Hung cards cast hard-edged shadows on the backdrops that can read as a second blank card.
- B6: the order slip is small and on screen for about 0.7 s; the phone and plinth stay lit and partly behind the
  Busier card during the hold; the moon wheel's arm reads as a stick above the cafe roof.
- B6 has no puppet: the cafe and props carry the beat after Ben's door set folds away.
