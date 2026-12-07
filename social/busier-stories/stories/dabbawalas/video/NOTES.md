# dabbawalas: "The lunch relay" as a pixel relay and sorting game

30 fps, 1080x1920, length = `timeline.json` `duration` (56.773 s). Drawn in code into a 180x320 palette-index buffer, lit
per pixel with ordered dither, scaled 6x nearest neighbour; five scenes are shot 2x closer (`cfg.zoom`), with their words in
the UI buffer so the lettering stays sharp. Engine, the joint-built figure, sparkles, the RPG window, the dialogue helpers
and the Busier lockup are copied from `stories/shopify/video/` (untouched). Genre, levels, sprites, palette and
transitions are new: a relay game. One box with a marigold mark is followed from hand to hand; nobody fights anybody.

## Files
- `engine.js`: copied engine plus seven ramps (sandstone, marigold, the train's teal, terracotta, palm green, morning
  haze, tiffin steel).
- `sprites.js`: copied figure (plus a plain white cap), sparkles, `uiBox`, `banner`, `skyGrad`, `stars`; new: `tiffin`
  (the stacked steel lunch box, at any size), `lidTop`, `bicycle`, `coach`, `crate`, `flats` (with a tall doorway),
  `palm`, `skyline`, `mini` (a small carrier), `phone`, `handset`, `bubble`, `calendar`, `browser`.
- `main.js`: every cue is a word lookup in `../timeline.json` (table `K`); a missing word throws before `KF_READY` and
  sets `data-error`. Words on screen are spelled from the timeline (`WD`, `dialog`).

## Words on screen
Only words, numbers and years the narration says, plus `Booked` and the lockup lines. The code on the lid (`D 4 S / 8P2`)
is invented in the shape the source describes and states no fact. No one is named, no logo, no likeness: the carriers
are generic figures in a plain white cap.

## Levels (pushes from the right on beat starts, like a hand-off; one iris; one drop)
0. Title poster: a giant tiffin at dawn over a parade of small carriers; MUMBAI, 5,000 LUNCH CARRIERS, 200,000 LUNCHES A
   DAY. Frame 0 is the lit poster; at the first word it goes dim and each line lights on its word. Steam on "home
   cooked". ALMOST NEVER / LOST ONE with a check on the box.
1. The doorway (2x): a carrier walks in, DABBAWALAS banner, 1890, the door opens and one customer hands him one box.
2. Three bands, one above the other: bicycle (leaving the house), train (crates in the open luggage door), a crate on a
   carrier's head. The second and third wait as dark slots and slide in on "then" and "in". Blinking brackets mark our box.
3. The relay map (2x): four carriers, each walks only his own stretch; the travelled part of the route glows.
3b. Iris into the lid from above: the code, and STATION, BUILDING, FLOOR light their character on their words.
4. The station (2x): carriers run crates into the luggage door, the stack inside grows; a bar fills and stops before
   the mark; UNDER / 40 / SECONDS.
4b. The same doorway at dusk: the box goes back to the customer; BY EVENING, BACK HOME.
5. A game window types HARVARD BUSINESS SCHOOL / studied the system; a paper page slides up: CASE STUDY, ON TIME
   DELIVERY, EVERY TIME., five boxes ticked one by one.
6. The lesson (2x): a sorting board. Boxes leave three homes, share one trunk and each reaches the office with its own
   colour; a check for every arrival. The lesson is typed above.
7. Busier at night: a phone, a line with a gap, a calendar; customers fall through the gap and pile up while the
   question is typed. On "one system" the gap closes in blue and customers reach the calendar. Then one panel per feature
   on a blue rail: AI RECEPTIONIST (the handset turns green, a voice wave, every call), CHAT (bubbles in a browser, on
   your website), EVERY BOOKING (calendar, phone, `Booked`). Lockup on "busier.ca".

## The sameness rule (against the four earlier pixel films)
| | shopify | nike | cereal | blockbuster | dabbawalas |
| --- | --- | --- | --- | --- | --- |
| Genre | platformer with an RPG battle | sports and racing | survival and shop keeping | strategy map with a boss | relay and sorting, nobody to beat |
| Opening image | a snowboarder mid jump at dusk | a title screen at golden hour: a man holds up a shoe at an open car trunk | two founders hold two boxes overhead | boss screen: the giant and the small item | a title poster: one giant steel tiffin, two big numbers |
| Palette | snow, pine, dusk | cinder track, grass, sea foam, rain | bare room, cereal colours | violet, mint, ochre, deep sea | dawn haze, marigold, train teal, sandstone, steel |
| Camera and transitions | cuts, two punch ins | shutter, mosaic, staircase wipes | cuts on words | fog of war and blinds | pushes from the right like a hand-off, an iris into the lid, three stacked bands |
| Lesson staging | summit at sunrise, typed on a wood tablet | top down map, a car drives to the crowd | an hourglass and a coin | pathfinding on a tactics grid | a sorting board where every box reaches its own colour |
| Feature staging | one RPG window per feature | one screen per feature | an inbox window | three windows on a night street | a phone and a calendar joined by one blue line, three panels on a rail |
Shared on purpose: the engine, the figure, the pixel font, the lockup. Close and kept: nike also opens on a title screen in
warm low light (its subject is a man and a car, this one is a single giant object and two numbers); blinking selection
brackets (blockbuster has them on its map).

## Checked on stills (eight rounds, 540 by 960, plus a sweep of 44 frames)
Fixed on the way: figures were 12% of the frame height (five scenes are now shot 2x closer); "5,000" read as "5, 000"
(commas take half a cell); the three bands left the lower two thirds black for 1.7 s (dark waiting slots, board
behind); the code ran off the lid (larger lid); the crate hid the runner's face; the page arrived a second early (the
cue matched the wrong "the"); feature titles touched the panel edge; the big tiffin read as a bin (tier seams, a lid
clasp); empty flat ground (paving rows).

## Kept weak spots
- Below the caption line the frame is ground, board or night sky: nothing happens there.
- "ALMOST NEVER" and "BACK HOME" are set in tall narrow letters (the font stretched to twice its height).
- The feature panels use the left two thirds of the width (the safe area); the right edge is empty.
- In the question, the lost customers are small grey marks.
- Not checked by ear: how the narrator says "dabbawalas" (the recognizer heard one word).

## Render
Run 47823409258 (7 Dec 2026), 56.8 s, speech report 90% (the figures are heard as digits, "dabbawalas" as one word). Looked at 18 frames of the finished file and six more through the station scene: as on the stills, captions clear of all lettering.

## Re-render
Stills: `node <ahstills> dabbawalas --times 0,6,19,36 --out DIR --w 540 --h 960` from the repository root.
On GitHub: push a queue file with `dabbawalas`.
