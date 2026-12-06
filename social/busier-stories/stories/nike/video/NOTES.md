# nike: "Out of the trunk" as a pixel game

30 fps, 1080x1920, length = `timeline.json` `duration`. Drawn in code into a 180x320 palette-index buffer, lit per pixel with
ordered dither, scaled 6x nearest neighbour (12x in the handshake punch-in). Engine, joint-built figure, sparkles, RPG window,
dialogue helpers and the Busier lockup are copied from `stories/shopify/video/` (that folder is untouched). Levels, sprites,
palette and transitions are new for this story.

## Files
- `engine.js`: copied engine plus eight new ramps (cinder track, Oregon grass, the sea-foam car, cream, low sun, rain sky,
  grey hair, sign green).
- `sprites.js`: copied figure (now with shorts, stride and arm swing options), coin, sparkles, `uiBox`, `skyGrad`, `stars`;
  new: cast (salesman, old coach, four runners), plain running shoe and shoebox (no stripes, no marks), the car side view
  with an opening trunk and its rear view for the chase camera (no badge, blank plate), small runners, Douglas firs, rain,
  the blue ribbon rosette.
- `main.js`: timeline keys, words on screen built from the timeline, every level, HUD, transitions, lockup.

## Driven by timeline.json
Every action is looked up by word text and beat (`K.<word><beat>`, `word()`, `dialog()`), never by second. A missing word
throws and logs `[nike] TIMELINE KEY MISSING`, so the page never reports ready on a wrong timeline. Words on screen are
taken from the timeline and checked against the expected text (title, 1964, BLUE RIBBON SPORTS, TRACK MEETS, $8,000, NIKE).
`?tl=<file>` overrides the timeline path for local tests only; the film fetches `../timeline.json`.

## Levels (cuts on beat starts or words)
0. Title screen at golden hour by a cinder track: NIKE, OUT OF THE TRUNK (narration words) over a man holding up a shoe at
   the open trunk of his car; runners and a crowd behind; frame 0 is finished. Pumps on "selling" and "shoes", trunk on "trunk", lights on "car".
1. Player select (mosaic): 1964 drops in on its word; P1 and P2 cards light from silhouettes on "Phil" and "old", names typed
   on their words, COACH tag, "&" on "and".
1b. Handshake in the Portland rain (shutter): river, truss bridge, firs; 12x punch-in on the hands on "shook hands", 2P joins
   the HUD, PARTNERSHIP pops, PORTLAND, OREGON typed as the location tag.
2. Name entry (mosaic): BLUE RIBBON SPORTS typed letter by letter as the cursor jumps the letter grid; rosette on "Ribbon".
2b. Dock (staircase wipe): a ship glides in, the crane lifts a crate, drops it on "Japan", JAPAN stamped, shoes bounce out.
3. Pseudo-3D road (shutter): chase camera behind the car through firs toward a snowy peak; "Knight went to the customers."
   dialogue, PLYMOUTH VALIANT callout, an overhead TRACK MEETS sign that arrives on its words and passes over.
3b. Cross country meet (staircase): CROSS COUNTRY banner unfurls, runners stream over the hill, the trunk opens on "sold",
   three sales on "sold", "from", "trunk": box arcs to each runner, coin flies to the HUD, a shoe leaves the stock.
4. Tally (mosaic): FIRST YEAR, coins fill a cash tin and a meter, ABOUT, $8,000 stamps on its word.
4b. Evolution (flash): rosette and BLUE RIBBON SPORTS flicker faster and faster into NIKE on "Nike" (plain word, no mark).
5. Lesson (mosaic): top-down map; a shop waits (hourglass on "wait", "?" on "find you"), the crowd is already at the track,
   the car drives out on "Go" and arrives on "looking"; the lesson typed on a wooden tablet.
6. Busier (staircase): a small running shop, the owner with a phone, the old car parked at the curb. Thought bubble with
   the track on "track meet" becomes the phone on "phone"; search on "search", the shop climbs to the top result on "there";
   then one screen per named feature, each landing on its words: WEBSITE (page snaps in, speed bolt) on "fast website",
   GOOGLE PROFILE card whose rows tick through to a check on "completed", REVIEW REQUESTS (messages with a star fly out),
   a ringing call answered then chat bubbles on "answers every customer", a booking page with a day and a time picked and
   "Booked" on "books", night falls on "day and night" with a second booking, lockup on "busier.ca" holding to the end.

## Re-render
From `/home/user/kinoforge`:
`node harness/render.cjs social/busier-stories/stories/nike/video --w 1080 --h 1920 --fps 30 --jpg --out <dir> --mp4`,
then from `social/busier-stories`: `python3 lib/finish.py <dir>/video.mp4 stories/nike <dir>/nike.mp4 --hi F39A58`.
Speed: 0.04 to 0.10 s per frame at 1080x1920 measured on three stills (including PNG encode), so a full render is a few minutes.

## Weak spots
- Figures are joint-built and small at 1x (about 34 px of 320): readable, not hand-animated sprite sheets.
- Lower thirds of the road and Busier street are plain asphalt; the meet and hook bottoms use foreground props to fill.
- The JAPAN stencil on the crate is red on wood and reads small on a phone.
- The meet's queue overlaps a little (figures 16 px apart).
- The Busier feature screens are simple invented interface drawings with no copy except the narration's own words and "Booked".
