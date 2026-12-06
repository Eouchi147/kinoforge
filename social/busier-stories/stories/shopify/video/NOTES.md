# shopify: "The snowboard shop" as a pixel game

48.993 s, 1470 frames (after the 6 Dec re-voice, narrator a), 30 fps, 1080x1920. Drawn in code into a 180x320 palette-index buffer, lit per pixel with 2x2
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
about 2 frames early. A re-voice re-times everything with no code edit. `K` is a Proxy: reading a key that was
never looked up throws (`timeline key missing`), and `word()` throws when a word is not in its beat, so a changed
script fails loudly instead of drawing at NaN. Only the hook's jump physics (first 2.7 s) is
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
10. Busier (rebuilt 6 Dec for Sam's direction: say what Busier does, show every named feature on its word).
    Barber next to an anvil, "You shouldn't have to build yours." typed; anvil vanishes on "yours". Four empty
    inventory slots pop in on "one", the shop sign lights on "system", sparkles on the facade on "built", the barber
    pole turns on "run", the barber hops on "you:". Then one RPG window per feature, label in the narration's words:
    "website" (the barber's own site: browser bar, awning header, picture, lines, a button, no words) on "website";
    "online booking" (calendar, pointer glides in and taps a slot on "booking", slot lights, "Booked" stamp pops);
    "quotes" and "invoices" item rows slide in, each on its word, with an arrow from quote to invoice; "AI receptionist"
    on "AI": the phone NPC hops in behind a desk on "and an", rings, answers on "AI" (talk bubble with a waveform),
    and three ringing call tokens turn into ticks on "answers", "every" and "call". Each window shrinks into its slot
    (icon flies with a sparkle trail) as the next word starts; on "call" the fourth slot fills and all four flash:
    one system. Lockup on "busier.ca" (holds 4.4 s to the last frame, ring breathing, node pulsing, snow falling).
    Sky drifts from day toward dusk from "answers" on. No numbers, no star counts, no logos, no quotes.

HUD: hearts, LEVEL 2004 / 2006 (only years the narration says); in the Busier beat the four feature slots.

## Re-render
From `/home/user/kinoforge`:
`node harness/render.cjs social/busier-stories/stories/shopify/video --w 1080 --h 1920 --fps 30 --jpg --out <dir>`,
then `ffmpeg -framerate 30 -i <dir>/frames/%05d.jpg -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p <dir>/video.mp4`
(the harness `--mp4` step works too), then from `social/busier-stories`:
`python3 lib/finish.py <dir>/video.mp4 stories/shopify <dir>/shopify.mp4 --hi FFC447`.
Speed (6 Dec, single stills at 1080x1920, shared CPU): frame 0 0.11 s, frame 1195 (Booked) 0.09 s, frame 1400
(lockup) 0.23 s; a full render in about 2 to 3 min.

## Weak spots
- The town map at full spread is a dense repeating tile pattern; it reads as "a lot of shops", but not as a varied town.
- The 2x shots make the ordered dither in the sky chunky (12 px checker), which is the pixel look but busy on a phone.
- Characters are built from joints and stamps, not hand-placed sprite sheets: hands are 3 px squares, and the hero's
  scarf reads as a yellow bundle at the shoulder in some poses.
- The road under the street scenes (lower third) is a dark speckled texture with reflections only once the shop is lit.
- The explosion's first 3 frames are a white silhouette of the machine (a flash frame by design, but blocky).
- The "website" window is on screen only about 0.6 s (the narration says the word fast); it reads as a site, not in detail.
- The quotes and invoices window shows for 1.1 s; "quotes" is spoken in 0.12 s, so its row lands just on time, not early.
- The talk bubble sits in front of the shop sign and can read as part of the sign.
- Feature windows cover the shop sign from "website" on.
- Lockup sits on the dimmed night street; it is clean and centred but the lower half of that frame is dark and quiet.
