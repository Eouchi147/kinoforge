# shopify: "The snowboard shop" as a pixel game

44.909 s, 1347 frames (after the 5 Dec re-voice), 30 fps, 1080x1920. Drawn in code into a 180x320 palette-index buffer, lit per pixel with 2x2
ordered dither, scaled 6x with nearest neighbour (12x in the two punch-ins). Engine and look adapted from
`social/busier-stories/scenes/pixel/` (copied, the old folder is untouched).

## Files
- `engine.js`: palette (22 hue-shifted 5-step ramps, each with a cool moonlit twin), buffer, camera, primitives, sprite
  layers with outline pass, point-light resolve, a separate UI buffer (never zoomed, never lit), the 2x punch-in, and
  Press Start 2P rasterised at its native 8 px into 1-bit glyphs (the only pixel font; every word is set with it).
- `sprites.js`: joint-built characters (hero, partner, four shopkeepers, barber: generic figures, no likeness),
  snowboard and rider, the boss machine, the founder's tool (a gold screen with a small storefront, no logo), coins,
  sparkles, hearts, RPG windows, banners, pines, snowfall, shop fronts, the phone NPC.
- `main.js`: timeline keys, dialogue built from the narration's own words, every scene, HUD, transitions, shake, the
  Busier lockup (drawn crisp at full resolution in Instrument Sans 600, ring and node in code).

## Driven by timeline.json
Every action is looked up by word text and beat (`word()`, `K.<word><beat>`), never by second. Dialogue boxes are
built from the timeline words themselves (`dialog(beat, from, to)`): each character types inside its word's span,
about 2 frames early. A re-voice re-times everything with no code edit. Only the hook's jump physics (first 2.7 s) is
fixed time.

## Levels (cuts on beat starts or on words)
1. Hook, 2x shot: snowboarder mid-jump over a ridge at dusk; frame 0 already shows "He just wanted / to sell" typed.
2. Map screen (diamond wipe): LEVEL 2004 banner stamps on "2004", the hero token walks the path, OTTAWA pin on "Ottawa".
3. Street (iris in on the hero): name tags typed on "Tobi Lutke" and "Scott Lake", shutter up on "opened", SNOWDEVIL
   sign lights letter by letter on its word, facade dissolves into the shop interior on "online".
4. Boss battle (battle-stripe wipe): grey machine stomps in, HP bar, shake and falling bolts on "clunky", coins drained
   into its slot on "expensive", quest marker on "So", 2x punch-in on the forge (strikes on "built" and "his"), the tool
   rises on "own", beam, the machine shatters into chunks.
5. Queue: shopkeepers line up, "!" on "saw", bubbles with the tool and "?" on "asked".
6. Inventory: the board shrinks into a small slot on "became", the tool takes the main slot on "story".
7. Level-up fanfare (flash): LEVEL 2006 banner (HUD year flips 2004 to 2006 directly), tool launches on "launched",
   SHOPIFY title, burst and confetti on its word.
8. Town map: 2x on the first shop until "four", then the wide map fills with tiny shop fronts; the number is in words
   (the script says "four hundred thousand", so no digits).
9. Lesson: summit at sunrise, item-get pose, the machine's scrap in the snow, the lesson typed on a wood tablet.
10. Busier (re-keyed 5 Dec to "Busier is one system that gets you found, answers every customer and books the job"):
    barber next to an anvil ("You shouldn't have to build yours."), anvil vanishes on "yours", sign lights on "system",
    a search window opens and the barber's result climbs from the bottom to the top slot with a sparkle on "found",
    the phone NPC hops in behind a little desk, rings and answers through "answers every customer", "Booked" plus coin
    collect on "books", day to night on "day and night" with a second booking, lockup on "busier.ca" (holds, ring
    breathing, node pulsing, snow still falling behind). No on-screen "website", "AI" or "front desk".

HUD: hearts, LEVEL 2004 / 2006 (only years the narration says), coin icon with no number in the Busier beat.

## Re-render
From `/home/user/kinoforge`:
`node harness/render.cjs social/busier-stories/stories/shopify/video --w 1080 --h 1920 --fps 30 --jpg --out <dir>`,
then `ffmpeg -framerate 30 -i <dir>/frames/%05d.jpg -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p <dir>/video.mp4`
(the harness `--mp4` step works too), then from `social/busier-stories`:
`python3 lib/finish.py <dir>/video.mp4 stories/shopify <dir>/shopify.mp4 --hi FFC447`.
Speed: about 0.05 to 0.07 s per frame at 1080x1920, a full render in about 1.5 min.

## Weak spots
- The town map at full spread is a dense repeating tile pattern; it reads as "a lot of shops", but not as a varied town.
- The 2x shots make the ordered dither in the sky chunky (12 px checker), which is the pixel look but busy on a phone.
- Characters are built from joints and stamps, not hand-placed sprite sheets: hands are 3 px squares, and the hero's
  scarf reads as a yellow bundle at the shoulder in some poses.
- The road under the street scenes (lower third) is a dark speckled texture with reflections only once the shop is lit.
- The explosion's first 3 frames are a white silhouette of the machine (a flash frame by design, but blocky).
- Lockup sits on the dimmed night street; it is clean and centred but the lower half of that frame is dark and quiet.
