# Fifty names, no numbers: Vox style paper collage explainer

Canvas 2D page, 1080x1920, 30 fps, length from `../timeline.json` (50.641 s). Engine and helpers copied from
`stories/dominos/video/` (lib.js unchanged; paper.js re-coloured; sprite drawing, 12 fps piece stepping, grain and the
lockup in main.js), directed afresh for the phone book.

## Grammar (what makes it differ from dominos, chipotle, pantyhose)

- One printed page on an ink navy blotter becomes a book: yellow sheets drop onto it and the stack's page edges thicken.
  From then on the film is inside the book: transitions are page turns over a spine at the left edge (the outgoing
  frame cut in 40 vertical strips, curled toward the viewer with perspective, shading and a cast shadow) and dives
  (a hard zoom into a doorstep or a phone screen, matched to the next station, 4 subframes of motion blur, short cross dissolve).
- Palette: aged cream, directory yellow (pages printed with faint greeked listings and a binding gutter), navy blotter,
  ballpoint blue pen for every annotation, orange highlighter. Type: IM Fell English (1870s), Cinzel (years),
  Oswald (directory era and today), Permanent Marker (pen), Instrument Sans (lockup).

## Beats (every time is `T(word, beat)`; a missing word throws at boot)

0. Frame 0: the 1878 page with fifty greeked names and a blue "?" in every number slot, clipping "The first phone book".
   Highlighter counts down all fifty names on "fifty names"; "fifty names" note; "not one phone number" strip; pen loop round the empty number column.
1. Pull back: "1878" clip, a period box telephone (generic), "New Haven, Connecticut"; an ink roller passes on "printed";
   corner brackets and "one page list"; fifty tiny generic cameos pop beside the names on "fifty subscribers".
2. "1886"; sixteen yellow sheets fall and the book thickens; generic bowler hat bust and "Reuben Donnelley" (underlined
   on "credited"); the listing page lands on "Yellow", "the first Yellow Pages"; push in, trade headings (Baker, Plumber,
   Tailor, Grocer: generic trades) lit on "listed by trade"; three display ads stamp in on "ads" (icons, no numbers).
3. Page turn. "For a century,"; a book lands on each of four doorsteps; shopfronts rise on "businesses"; on "found" their
   windows light and pen arrows run from the books to the shops.
4. Dive into the second doorstep: the book in its delivery bag on the mat; "the internet", "mobile phones"; a hand with a
   lit phone; a reaching hand that stops short (pen line crossed out on "stopped"); leaves fall on the bag, a cobweb, dusk.
5. Page turn. "The lesson:", "customers look wherever / it is easiest."; a long winding sightline to the book, a short
   arrow to the phone on "easiest"; "Today," and the book slides off; pen loop round "their phone".
6. Dive into that phone. Search typed in greeked strokes, night sheet and moon on "tonight", greeked results and "?" on
   "find you?"; "Busier is one system" / "for today's phone book:" and the screen gets a yellow directory band. Features
   as cards in the phone, each landing on its words and staying: "a fast website", "Google profile" + pen tick and
   "completed", "review requests" (empty outline stars, no count), the phone rings on "Then", "answers" with a live voice
   wave, "Booked" ticket on "books", sun on "day", moon on "night". Lockup card on "busier.ca", taped, holds 4.4 s to the last frame.

## Re-render

    node harness/render.cjs social/busier-stories/stories/yellow-pages/video --w 1080 --h 1920 --fps 30 --jpg --out <scratch>/render --mp4
    cd social/busier-stories && python3 lib/finish.py <scratch>/render/video.mp4 stories/yellow-pages <scratch>/yellow-pages.mp4 --hi FFC629

Seconds per frame at 1080x1920 (single stills, 6 Dec): 0.11 s at 0 s (hook), 0.15 s at 13.6 s (sheets falling),
0.10 s at 47 s (lockup); dive frames about 0.37 s (4 subframes), flip frames about twice a still. Estimated full render
under 5 minutes of frame time. Not rendered in full locally (shared CPU); checked with 540x960 stills, a contact sheet
every 1.5 s and two short motion ranges (the first page turn and the first dive).

## Weak spots

- Beat 1 at the pulled back zoom: the page lines and cameos are small on a phone; they read as texture, the words do the work.
- The stack's thickness reads clearly only once the listing page lands; early sheets look like loose pages.
- Busier beat gap filled (coordinator, 6 Dec): on "Busier" the old yellow book drops into the screen, "one system" stamps under it on its words, and on "today's phone book" the book shrinks into the yellow directory band; "one system" leaves just before "fast".
- Feature card labels are about 37 px tall at 1080 wide: readable on a phone, not large. "completed" is small pen script.
- The lockup card covers the middle feature cards (by design); the sun and moon sit half under its edges.
- Dives show one or two frames of soft, blurred edge; the porch's lower edge can flash in the frame at the dive's widest point.
- The reaching hand and the "X" are a simple gesture for "stopped reaching"; readable, not elegant.
