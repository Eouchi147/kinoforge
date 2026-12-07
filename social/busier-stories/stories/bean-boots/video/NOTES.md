# A Maine hunting boot, 1912, "Ninety came back": words on screen (canvas 2D)

Format: words on screen with this film's own grammar: **the screen is the boot**. The upper half is tan leather and
the words on it are branded in (dark, with a lit lower edge). The lower half is the dark rubber sole and the words on
it are raised in cream. One stitched seam joins the two. There is no camera and there are no cuts: the seam moves
from beat to beat, a staging leaves by sinking into the seam, the seam opens on "came apart" and a needle sews it
shut on "fixed the boot". One Canvas 2D page (`index.html`, `main.js`, `kit.js`), no images. Every cue is a word
lookup in `../timeline.json` (`buildKeys`); a missing word stops the page before `KF_READY` and sets `data-error`.

## Colour and type
- Leather `#c48d50`, ink `#2b190e`, rubber `#2a211c`, cream `#f4e8cc`, thread `#f1e3c0`, and brass `#e3b04b` as the
  one accent (the 90, the doorbell, the counter). The last beat is the same boot in Busier navy with blue thread.
- Playfair Display 800, roman and italic (the big words), Special Elite (typed asides, the address), Instrument Sans
  (the Busier beat and the lockup).
- Words on screen are narration words only, plus `Booked` and the lockup lines. The seal reads SATISFACTION and OR
  YOUR MONEY BACK (the promise as narrated) with 1912 in the middle. No logo, no company name, no likeness.

## Beats
0. Frame 0 is the finished poster: "In 1912, a man in Maine sold / 100 / pairs of hunting boots / by mail." on the
   leather, "90 / came back." on the rubber. The seam drops, the leather takes the frame and each word is branded in
   as it is said; on "90" the seam snaps back and the number lands.
1. The name, one word a line. "wet feet." on the rubber, with drops that gather, fall and ring low in the frame.
2. An envelope with the typed address ("to hunters / from out of state,") slides in and leaves; the promise is
   stamped as a round seal, its two arcs burning in on their words; the same words large on the rubber.
3. "came apart" sits across the seam. On "apart" the seam opens (leather up 86, rubber down 100), the stitches fly
   off and threads hang; the word is torn into its leather half and its rubber half.
4. "He kept the promise." on the lifted leather. Inside the open seam a counter rolls to 90 beside "He refunded /
   every one,". On "and" the seam closes; a needle crosses and the stitches return left to right; "fixed the boot."
   sits across the closed seam.
5. A brass doorbell on the seam. It rings on "came back", twelve hour marks and one turn of a hand on "at all
   hours"; "Bean always answered" presses it and its light stays on; then "day" on the leather and "night." on the
   rubber, which darkens and gets stars.
6. The lesson branded into the leather, the small seal stamped under it; "People remember." on the rubber.
7. Navy. The question over the lit doorbell; the headline large, then as the header of three stitched rows, one per
   feature the narration names: a slot picked and `Booked` with the open slots lighting in turn, a chat answered
   while a sun turns to a moon, a review request with five empty stars and a customer's bubble. Then the lockup.

## The sameness rule (against the three earlier words on screen films)
| | instagram | long-call | first-hour | bean-boots |
| --- | --- | --- | --- | --- |
| Opening image | DID TOO MUCH, huge and cropped, night poster | the readout 10:43:00 with giant digits | a sentence over a clock face with a hot wedge | a poster in two materials: 100 on leather over 90 on rubber, a stitched seam between |
| Palette | night blue, amber | night teal, call green, peach | warm paper, vermilion, frost | tan leather, dark rubber, cream thread, brass |
| Camera and transitions | camera pushes, whips with smear | a rolling clock digit, hard cuts under the clock | a second hand wipes round the clock | no camera; the seam moves and lines sink into it; it opens and is sewn |
| Lesson staging | ONE huge, FRIENDS echoing out | a high bar: TEN HOURS is struck, the bar drops, PICKING UP stands on it | the clock on a cold night with frost | branded into leather with the seal stamped under it |
| Feature staging | one card per feature, carousel cuts | one phone screen that answers, books and passes on an urgent call | the clock face as a lens, each feature wiped in inside it | three stitched rows on the navy boot, each with a small live picture |

## Checked on stills (ten rounds, 540 by 960, then the fast moments at 0.1 s steps)
Fixed on the way: frame 0 was empty (the first beat was not drawn before its first word); a word across the seam was
hidden by the stitching (it is now drawn over the seam and the stitches under it step aside); the envelope left
through the headline with ghost copies; the counter showed "03"; the first five seconds were a dim ghost of the
poster (now the leather opens and the seam snaps back on 90); the leather was empty while the doorbell line was
typed below (the answer is now set large on the leather); the Busier headline sat small at the top for two seconds
(now large in the middle, then the header); feature words too small for a phone (titles 56, lines 44).

## Kept weak spots
- The lower third is the sole's tread with a slow sheen; nothing happens there except the drops in beat 1 and the
  stars in beat 5.
- Between beats 6 and 7 the leather passes through a grey brown for about a third of a second while it turns navy.
- The upper half of a word across the seam is only about a third of its height, so "came apart" and "fixed the
  boot." read mostly from their cream lower halves.
- Not checked by ear: tone and pacing of the voice (the recognizer heard every word; it wrote 1912 as digits).

## Render
Run 47817724531 (7 Dec 2026), 55.7 s, speech report 96%. Looked at 18 frames of the finished file: as on the stills, captions clear of all lettering.

## Re-render
Stills: `node <ahstills> bean-boots --times 0,5.3,19.2,25.5 --out DIR --w 540 --h 960` from the repository root.
On GitHub: push a queue file with `bean-boots`.
