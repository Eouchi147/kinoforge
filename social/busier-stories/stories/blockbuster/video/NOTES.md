# blockbuster: "Fifty million, no thanks" as a pixel strategy game with a boss

30 fps, 1080x1920, length = `timeline.json` `duration` (49.876 s, 1496 frames). Drawn in code into a 180x320 palette-index
buffer, lit per pixel with ordered dither, scaled 6x nearest neighbour. Engine, joint-built figure, sparkles, RPG window,
dialogue helpers and the Busier lockup are copied from `stories/shopify/video/` (untouched). Genre, levels, sprites,
palette, transitions and HUD are new: a real-time-strategy map with fog of war, selection brackets, waypoints, a command
console and minimap, plus a front-view boss (shopify is a platformer with an RPG battle; nike is a sports/racing game).

## Files
- `engine.js`: copied engine plus seven ramps (giant violet, challenger mint, ochre land, deep sea, envelope cream, disc
  silver, rust). No blue and yellow for Blockbuster, no red for Netflix: both names are plain words in Press Start 2P.
- `sprites.js`: copied figure (plus glasses and a tie), sparkles, `uiBox`, `banner`, `skyGrad`, `stars`; new: cast (two
  founders, the executive, customers: generic, no likeness), the tape-case giant (a store front head with window eyes,
  shutter mouth and marquee crown, a body of stacked tape cases, a lit store window in its belly), map store and depot icons,
  envelope with a disc, houses with mailboxes, phone, selection bracket, health bar, hand cursor, handshake icon, moon.
- `main.js`: timeline keys, words from the timeline, every level, console, transitions (fog of war, blinds), lockup.

## Driven by timeline.json
Every action is looked up by word text and beat (`K.<word><beat>`, `word()`, `dialog()`); a missing word throws, and `K` is
a Proxy that throws on a key that was never looked up. All on-screen words come from the timeline (labels via `WD()`).

## Levels
0. Boss screen at dusk (frame 0 finished): the giant over a parking lot, BLOCKBUSTER health bar with its portrait, a small
   mint item labelled NETFLIX on a pedestal, console below. 2000 badge stamps on its word, the giant stomps on its name,
   reaches for the item on "bought", stops short; $50 MILLION price tag drops on its word.
1. Strategy map (fog wipe): founders appear on "Netflix", selection bracket on "founders", REED HASTINGS and MARC RANDOLPH
   typed on their names, waypoint and route on "went", DALLAS pin, the giant's HQ rises out of the fog on "meet Blockbuster".
2. Pull-back: the camera zooms out while violet territory and stores flood the continent from Dallas; ALMOST NINE THOUSAND
   STORES typed; on "Netflix" a ping on the tiny mint camp; NETFLIX WAS SMALL AND LOSING MONEY typed, coins fall out,
   console coins drain.
3. Throne room (blinds): the offer typed while Marc holds out an envelope; CHIEF EXECUTIVE / JOHN ANTIOCO tag; a choice
   box (handshake icon or NO), cursor drops to NO on "said", confirms on "no" with a big red NO stamp and shake.
4. Same room: the giant smirks, then laughs on "laughed" (bounce, shutter mouth, shock rings, rhythmic shake); the founders
   are blown out to the left and a door slams on "room"; "nearly laughed out of the room." typed.
5. Growth level (fog wipe): envelopes with discs arc to mailboxes in three waves, house screens light; below, the store's
   aisles empty and lights die; health bar drains from "kept" to zero on "bankruptcy"; 2010 badge, a filing drops on
   "filed", BANKRUPTCY banner, portrait eyes go out.
6. Lesson (blinds): pathfinding on a tactics grid; customer selected on "customers", long red route to the far store and
   short mint route home previewed on "move"; long route greys and is crossed on "whatever"; the customer walks home and
   lifts the envelope on "easiest"; lesson typed on a tablet.
7. Busier (fog wipe): night street, the question typed; customer selected, phone glows on "phone", a signal stops at the
   dark shop; build bar on "Busier", shop lights on "system". Three feature windows open on their words and stay to the
   lockup: "fast website" (instant load bar, page), "online booking" (week grid, pointer taps a slot, Booked, "open times"
   glow and label), "chat" (question bubble, typing dots, answer on "answers", the owner asleep with a moon on "sleep").
   Lockup on "busier.ca", holds 4.6 s to the last frame.

## Re-render
From `/home/user/kinoforge`:
`node harness/render.cjs social/busier-stories/stories/blockbuster/video --w 1080 --h 1920 --fps 30 --jpg --out <dir> --mp4`,
then from `social/busier-stories`: `python3 lib/finish.py <dir>/video.mp4 stories/blockbuster <dir>/blockbuster.mp4 --hi 7FE8B0`.
Speed (6 Dec, stills at 1080x1920 incl. JPEG encode, shared CPU): frame 0 0.11 s, frame 700 0.07 s, frame 1400 0.06 s.
Full render a few minutes. Not rendered locally (per brief); checked with stills, a contact sheet and two 3 s ranges.

## Weak spots
- The giant's tape body reads as a colourful block mass at phone size; its arms are not very distinct.
- Beat 1 fog of war is dark and covers most of the map until Dallas lifts.
- The growth level's houses are a thin strip; envelopes are 11 px and read small.
- Busier beat: the lower half (pavement) is quiet; about 1 s between the question closing and "fast website" shows only
  the lit shop. The sleeping owner icon is small.
- Throne room lower third is checker floor and carpet only.
- Shelves in the throne room read as books as much as tapes.
