# cereal: "Saved by cereal" as a pixel survival and shop-keeping game

Length comes from `../timeline.json` (`duration`), 30 fps, 1080x1920. Drawn in code into a 180x320 palette-index
buffer, lit per pixel with 2x2 ordered dither, scaled 6x with nearest neighbour (12x in the punch-ins). Engine and the
shared sprites are copied from `stories/shopify/video/` (`engine.js`, `sprites.js`, unchanged apart from line 1);
`props.js` and `main.js` are new for this story.

## Game grammar (not a road or platform level)
A survival HUD runs through the story: a cash meter with no number (red and blinking when low) and three hearts.
Money drains, doors close, then a crafting screen, a sales counter and a chest refill it.

## Screens (cuts on beat starts or on words)
1. Hook (2x shot): the two founders in a bare room hold the two boxes overhead, item-get rays; frame 0 already shows
   "Two broke founders" typed, cash meter red; coins fall away on "broke", sparkles on "cereal".
2. Apartment: 2x on a wall calendar, pages tear on "In", it reads 2008 on its word; cut wide on "Brian": name tags typed
   on the names, the CRT lights on "website" (a page with a mattress icon), two air mattresses inflate on "air mattresses".
3. Corridor of investor doors: three generic suits in doorways; doors slam with a red X on "kept", "saying", "no"
   (a heart lost on each of the first two, the last heart blinks); a window with two plain cards (no network marks),
   their bars fill and turn red on "maxed", MAXED OUT; the cash meter hits empty.
4. TV (seen from the couch): a ballot box and generic stars on screen, 2x punch-in on "presidential", idea bulb on "they".
5. Crafting screen: a blueprint grid; a pencil traces two box outlines from "designed" (they designed them, no gluing);
   each box fills in on its name with the name set under it as plain words: Obama Os, Cap'n McCain's. Patterns only
   (rings, stripes, a bowl), no faces, no party marks.
6. Sales counter: shelves of boxes, a queue of generic buyers, one sale every 0.55 s, each coin flies into the meter;
   $40 stamped on its word, $30,000 on its word; on "wasn't" the coins and the banner go grey, quest arrow on "real".
7. The door that opens: the corridor again with the three X'd doors; the founders walk in with a box, hold it up on
   "cereal", the gold door opens on "won", a generic mentor steps out with a heart on "over", name tag Paul Graham,
   the plate Y Combinator lights letter by letter on its words; he puts a chest down on "put", it opens on $20,000
   (stamp, coins, meter full, hearts back).
8. Evolution: an air mattress silhouette flickers with a house silhouette, faster and faster, and becomes a lit house
   on "Airbnb" (plain word in a banner, no logo).
9. Lesson: an hourglass runs low and stalls ("!") on "stalls", a box over a little counter turns into a coin on
   "sell something", the coin drops in on "Cash", the sand refills on "buys time"; the line typed on a wood tablet.
10. Busier (re-keyed for the 6 Dec script: "catches each one: every form, chat and call is answered, saved and sent to
    your phone, so you can follow up"): a bakery; turn line typed in a box, a walk-in with a coin on "customer";
    sign lights on "system"; an inbox window opens on "catches"; a form, a chat bubble and a ringing call land in
    their rows on their words; "answered" adds a reply line and a check to each, "saved" sweeps the rows and files
    each in a folder; on "sent" the three fly into a phone screen beside the owner, who now holds a phone; on
    "follow up" a reply bubble goes out, then "Booked" with a coin into the meter; lockup on "busier.ca".
    No logos, no numbers, no star counts, no quotes in the interface.

## Driven by timeline.json
Every action is looked up by word text and beat (`word()`, keys `K.<word><beat>`; a missing word logs and throws, so
the page never reports ready with a broken key). Dialogue and name tags type inside their words' spans. The sales
cadence starts just before "$40" and runs to "But"; the number of sales is derived, never shown.

## Re-render
From `/home/user/kinoforge`:
`node harness/render.cjs social/busier-stories/stories/cereal/video --w 1080 --h 1920 --fps 30 --jpg --out <dir> --mp4`,
then from `social/busier-stories`: `python3 lib/finish.py <dir>/video.mp4 stories/cereal <dir>/cereal.mp4 --hi FFC447`.
Speed: about 0.05 s per frame at 1080x1920 (measured on three frames), so a full render is about 1.5 min.

## Weak spots
- The lower third (floor boards, pavement) is a busy dark texture with little action: it is the caption band.
- Characters are joint-built 40 px figures; at 1x they read as game sprites, not as people with expression.
- The corridor and the apartment share the same wall texture; the corridor's top half is quiet.
- The inbox window in the Busier beat covers the bakery sign once it opens.
- The hook's item-get pose stretches the arms a little and the 2x ordered-dither rays are chunky on a phone.
