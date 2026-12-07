# turkey-line: "Six phones and a turkey", cut paper theatre (three.js)

Status: built (7 Dec 2026). Pass 1 below was written before any code; "As built" at the end says what changed and what was checked.

## The five sameness comparisons (written before building)

The three finished cut paper theatre videos, from their NOTES.md, code and `<id>-sheet.jpg` in release `busier-stories`:

| | ben-jerry | lululemon | hawaiian-pizza | turkey-line (this) |
| --- | --- | --- | --- | --- |
| Opening image | 1970s kitchen at night, two friends at a table with the booklet, inside a proscenium with red curtains and footlights | a closed narrow house at night in rain, an umbrella passing | a Hawaiian pizza lying on a paper map of North America | a frontal, symmetric tableau: six figures in a row behind one long cream table, six red desk phones, a raw turkey on a cake stand in the middle, the year in cut letters on a mauve wall |
| Palette | harvest gold, red velvet, sky blue, teal, wood stage | rain grey, stucco, sage, coral, dark wet road | sea blue, cream map, cherry red, mint, checker | dusty mauve, plum ink, cream, walnut, roast gold, and one accent: telephone red (Busier blue replaces it only in the last beat) |
| Camera and transitions | proscenium; page turns, rail slides, folds; cards hang on strings | one street; crane up and down the house; facade flats fly on strings | concertina map folds over the stage; focus pulls; tags on strings | no proscenium, no strings, no page turns, no flats, no map: one world joined by red coiled phone cords, and the camera travels along a cord from place to place (tilt down to the town, track right through three rooms, a whip back along the cord), plus a wallpaper peel and a theatre blackout; every word is a set of cut paper letters that flip up on a hinge, one letter at a time |
| Lesson | Ben opens the shop door, warm light spills out | night street: windows light, a mat unrolls, passers-by turn back | Sam hands the doubtful man a slice, he bites | blackout, then one spot on a bare plum stage: one small house, one cord, one phone; when she answers, a warm glow runs back along the cord and the window turns gold |
| Features | phone on a plinth, chat bubbles on strings, an AI card swings in; Busier card drops on strings | a phone on a rod changes screens; a profile card drops; a blind rolls down with the lockup | three stations on a street map with tags, each in a close-up; a cream sheet unfolds down | the cord turns Busier blue and splits into two: a laptop on a shop counter at night (the chat on its website answers, cards of the shop's own information slide into the answer) and a phone on the counter (rings, the AI receptionist answers, its bubble carries the shop's own sign); each in its own close-up with cut letter labels; the lockup card flips up from the counter on its hinge |

Differs from each of the three in all five. Frame 0 does not repeat any earlier cover (checked against all 22
`<id>-cover.jpg`: no tableau of people in a row, no phones on a table). The two features were shown in the last three
videos (boston-pizza, mortons-steak, blockbuster), so they get a staging none of them used: a shop counter at night joined
by one cord, the chat drawing on paper cards of the shop's own information, the call answered with the shop's own sign.

## The grammar in one paragraph

A tabletop world of cut paper on real depth layers, lit by one key light: a 1981 phone room with a long table, a night
town of paper houses below it, three small rooms to its right, a bare stage and a shop at night to its left. Red coiled
phone cords join every place, and the camera only ever moves by following a cord (with motion blur on the fast moves).
Words are cut from paper letter by letter and flip up on their baseline hinge, overshoot and settle; they flip down when
the beat is done. Palette: mauve `#b98a8f`, plum `#2e2338`, cream `#f0e6d0`, walnut `#7a4e34`, roast gold `#d8963f`,
accent telephone red `#c8323c`. Type: Playfair Display 900 (cut letters), Instrument Sans 600 (the last beat's labels
and the lockup).

## Beat sheet (pass 1)

Times are from `../timeline.json` today; in code every action is looked up by its word and beat.

| Beat | Image | The action, on its word | Camera | Way into the next beat |
| --- | --- | --- | --- | --- |
| B0 0.25 to 6.56 | the 1981 phone room: mauve wallpaper, two pendant lamps, six home economists (generic paper figures) behind a long cream table, six red phones, a raw turkey on a cake stand in the middle, `1981` in cut letters on the wall, red cords falling from the table edge over the carpet | frame 0 is the finished tableau. `Butterball`: the word flips up letter by letter along the tablecloth. `six home economists`: a nod ripple left to right, each looks up. `six phones`: each hand settles on its handset in a ripple | slow push 1.0 to 1.05 | on `Anyone` the camera tilts down along the cords, through the torn edge of the floor |
| B1 6.56 to 10.74 | a night town of paper houses on a hill, every roof tied to a red cord from above | `Anyone`: the houses fold up row by row. `call`: one window lights, a caller lifts a receiver. `free`: a ring pulse leaves the house along its cord. `ask anything`: more windows light. `turkey`: the camera rides the pulse up to the table, phone one rings | tilt down, hold, tilt up with the pulse | the pulse arrives at phone one, it rings, she picks up |
| B2 10.74 to 14.65 | the table, closer; the wall behind | `That first season`: `1981` flips down. The phones ring one after another, each economist answers, and every answered call sends a cream `?` slip up onto the wallpaper; the rhythm doubles twice. `11,000`: the number flips up in cut letters where the year was. `questions`: the wall is thick with slips, all six on calls | push 1.12 to 1.2 | on `The most` the camera tracks right along the last cord, out of the room |
| B3 14.65 to 23.77 | three small rooms on the cord: a 1981 kitchen, a driveway at night, a sunny patio | kitchen: a frozen turkey in its wrap on the counter; `thaw`: frost falls away, drips, a puddle grows, the clock hands run. `Some are stranger`: track right. `turkey`: the turkey sits belted in the passenger seat of a parked car; `car`: the dome light glows; `overnight`: the paper moon arcs across and sets, frost creeps on the glass. `Another`: track right: a turkey in a roasting pan on a striped towel, a plain bottle; `basting`: a brush dabs; `suntan`: the paper sun swings up; `lotion`: the bottle squeezes, one drop lands. Played straight | track right along the cord, three stops | the cord snaps taut and reels the camera back in a whip |
| B4 23.77 to 26.53 | close on one economist, receiver at her ear, the turkey behind her now golden (it turned during the whip) | `line`: she nods. `one`: she settles. `answer`: she speaks, a soft sound line arcs from the receiver | whip in, settle at 2.3, slow push | she holds; the camera pulls back on `More` |
| B5 26.53 to 38.29 | the room again, then the present day | `forty years later`: the camera pulls back and the mauve wallpaper peels down in strips (slips and number go with it), the present day wall behind. `November`: the word flips up. `fifty experts`: three tiers of desks rise on rails behind the table, full of experts at phones. `100,000`: the number flips up big. `phone`: a wave of ring marks along the tiers. `text`: text bubbles fold up on the left. `chat`: chat bubbles with typing dots fold up on the right | pull back 2.3 to 1.0, then 0.84 | on `The lesson` the lights go out |
| B6 38.29 to 41.81 | blackout, then one spot on a bare plum stage: one small house, one red cord, one phone on a round side table, one economist | `people`: the window lights and a caller appears in it; a ring pulse runs along the cord; `remember`: the phone rings. `answered`: she lifts the receiver; a warm glow runs back along the cord and the window turns gold | still, slow push | on `Who` the camera tilts down along a second cord from the house |
| B7 41.81 to 53.98 | a small shop at night: counter, a laptop, a phone, a window with the moon, the shop's own sign | `questions`: `?` slips arrive along the cord and pile up beside a ringing phone nobody answers. `Busier`: the cord turns Busier blue from the house to the counter and splits in two; `system`: the laptop and the phone wake. `chat` (close on the laptop, 3.7 s): the chat opens on the shop's website, label `a chat on your website`; `answers`: the reply types; `day and night`: the window sky slides from day to night; `own information`: paper cards of the shop's details slide into the reply, a tick. `AI` (close on the phone, 3.7 s): it rings, label `AI receptionist`; `answers`: picked up, a voice line moves; `business's name`: the reply bubble carries the shop's own sign, label `in your business's name` | push to the laptop, move to the phone | on `busier.ca` the camera pulls back to the counter |
| Lockup 53.98 to end | the lockup card flips up from the counter on its hinge: ring and node drawn in code, `Busier` in Instrument Sans 600, `More booked customers.`, `busier.ca` | overshoot, settle, the blue cord keeps a slow pulse, the moon and lamp breathe | slow push to the last frame | |

## As built (7 Dec 2026)

Files: `index.html`, `main.js` (page contract, three depth planes with their own defocus, key light that follows the
camera, motion blur from the camera's own move), `paper.js` (the shared cut paper toolkit, unchanged), `kit.js` (this
film's stocks and tools: `art` free drawn paper, `lay` one layer of paper inside a drawing, `word` cut letters on a hinge,
`cord` a coiled phone cord along a spline), `cast.js` (the six, the small experts, phones, turkeys), `places.js` (seven
places in one world: room, town, kitchen, drive, patio, stage, shop, each with four depth layers pivoted on its own
centre), `act.js` (every action looked up by its word, the camera path, the lights). Stills:
`node social/busier-stories/stories/turkey-line/video/stills.cjs --frames 0,300 --w 540 --h 960 --out DIR --sheet 6`.

Changed from pass 1:
- B3, the car: the turkey on the seat was too small to read in the wide shot. The camera now cuts close to the car
  window on `turkey` (belt, dome light), then pulls wide for the moon and the frost.
- B4: framed tighter and to the left (zoom 2.86), so the picture is the golden turkey and one home economist; the
  neighbours' faces are out of frame and the room dims to a pool of light. `11,000` flips down before the whip (it would
  be cut by the frame). Her speaking mouth is an open smile, lids calm; the sound arcs leave toward the open side.
- B5: the tiers are three shelves of small baked figures (8, 9 and 10 experts), not desks on rails.
- Frozen turkey: the same bird under a thin wrap with a net and a blank label (a first version read as a glass dome).

Checked on stills (local, 324 to 540 px wide; no full local render, by rule): one frame every 2 s of the whole film
against the caption band (screen y 1335 to 1490: it always falls on the floor, the carpet or the counter front, never on
a word, a face or a label); frame 0; each beat at its start and middle; the whip, the peel, the tiers, the lesson, both
feature close-ups and the lockup. Words on screen are only words the narration says (`1981`, `Butterball`, `11,000`,
`November`, `100,000`, `a chat on your website`, `AI receptionist`, `in your business's name`) plus the lockup. No logo:
the shop's sign is a paper tulip drawn here. The six are generic paper figures, no likeness.

Not checked locally: motion between the stills (the ride along the cord, the letter flips at speed), the captions as
burned in, and the sound. These are read on the rendered sheet and by ear.

Found on the first render (7 Dec, 07:32 UTC), with the captions burned in: when the camera rode the cord up to the
table at the end of B1 it landed close and to the left (zoom 1.3), so for about 0.7 s the word `Butterball` ran off the
right edge of the frame and sat under the caption. A check of one frame every 2 s missed it. The arrival is reframed
(centre 500, 985, zoom 1.18, settling to 540, 935) and B2 holds 35 px lower, so the sign stays whole and above the
caption band from the first sharp frame; stills at frames 312 to 456 checked with the band drawn on. Rendered again.
Second render (run 47773434501, 7 Dec 08:13 UTC) checked on frames every 0.2 s from 9.8 to 12.2 s: the sign is whole,
centred and above the caption from the first sharp frame. Known and kept: as the camera pulls back from the close-up at
the start of B5 (26.6 to 27.2 s) the sign rises through the bottom of the frame, so for about 0.4 s it is cut by the
lower edge and then passes behind the caption. It is a move, not a hold, and the caption stays readable.
The speech report heard "50 50" where the script says fifty (31.2 s). The sound wave shows four syllables there, with
a 0.4 s pause before them, which fits "fifty experts" said once; I cannot hear, so that second is for Sam's ear.

Weak spots, named: the six are small in the wide room shots (the table is the picture, not the faces); the lesson stage
is spare, with dark above and below the two figures; hands are simple mitts; the raw turkey on the stand is pale against
the cream table.
