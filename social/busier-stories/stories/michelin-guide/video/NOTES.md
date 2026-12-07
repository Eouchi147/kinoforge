# Michelin Guide, "The free red guide": motion graphics (canvas 2D)

Format: flat motion graphics with this film's own grammar: **one long road map**. Every beat is a stop on the same
sheet, and the camera travels down the road from stop to stop (0.65 s, eased). There are no cuts and no wipes; the
last stop is the night sheet of the same map (the day sheet ends on a paper edge). The wheel is the main shape: a
tire whose hub is a plate with a star (frame 0), the tire that follows the guide in the lesson, the ring of the Busier
mark. Engine (easing, springs, grain, impacts, odometer digits) is copied from the Mailchimp film by way of One more
star; palette, cast, layout and the travelling camera are new.

## Colour and type
Map paper `#efe4c9` with contour lines, woods, a river and towns kept to the margins and the lower third (so the
caption band never sits on a flat ground); ink `#232c38`; the guide's red `#c93a2e`; a flat gold star `#eaa92a` (not
the folded star of One more star); night `#0f192d` with warm town lights. Busier blues only in the last beat. Caption
highlight `--hi FFC24D`. Type: Bebas Neue (MICHELIN, 3,000, 35,000), Playfair Display italic (France, the cover's
Guide, "as the company tells it"), Oswald (years, 7 francs, THE LESSON), Instrument Sans (everything else).

## Beats (every cue is a word lookup in ../timeline.json)
- 0 Hook (frame 0 finished): MICHELIN over a tire whose hub is a plate with a gold star. The word kicks on each
  "Michelin"; the star bursts and two small stars pop on "stars"; a fork and a knife slide in on "restaurants"; the
  tire spins once from "makes" and squashes on "tires"; from "started" the wheel shrinks and makes room for "France"
  (on its word) and a roadside stone with 1900 (on its word).
- 1: a simplified outline of France with 22 small cars arriving outward from Paris (a scatter, not a count);
  "fewer than", "3,000", "cars" on their words; a red rule on "Few cars"; three tires drop on "few tires".
- 2: a driver in an early motor car (generic figure, no likeness); a road draws to a pin on "reason to drive" with the
  words under it; the car drives; the red guide drops and lands on "red"; it opens on "Maps" and a page turns for each
  thing it holds (map, tire and wrench, plate, bed), with the narration's words under it and four small tokens.
- 3: a tower of 75 red spines builds from "printed"; "35,000" and "copies" on their words; beside it, to the same
  scale, the block for 3,000 cars (the heights are 35,000 to 3,000). On "gave them away" the top copies fly to towns.
- 4: the stone's year rolls from 1900 to 1920 through "Twenty years later"; "as the company tells it" on its words
  (the workbench story is Michelin's own account); a map inset shows a workbench with one short leg on a stack of
  guides: a dashed ring on "found", the stack is pulled out on "propping" (the bench drops), pushed back on "workbench".
- 5: the stone shows 1920; a price tag swings onto the book on "price", "7 francs" on its words; the year rolls to 1926;
  the book opens on "the guide", a plate on "restaurants", a star rises out of the page on "stars" (rays, camera kick).
- 6 Lesson: "THE LESSON", "Be useful first" and "The sale follows" on their words; on a side road of the map the guide
  runs ahead on "useful" and the tire rolls in behind it on "sale follows".
- 7 Busier (night sheet): the question under the glowing guide; a lit garage on "garage"; "Busier is one system"; a
  blue route runs from the garage to three stops, one per feature, each a card that stays to the end: a fast website
  (loads at once), your Google profile completed (rows fill, ticks), a chat that answers day and night from your own
  information (bubbles, sun to moon, a document). Lockup on "busier.ca".

## The sameness rule (the three earlier motion graphics films, plus the last true stories)
| | Opening image | Palette | Camera and transitions | Lesson | Features |
| --- | --- | --- | --- | --- | --- |
| mailchimp | envelope and $12 billion on navy | navy, mint, coral | no cuts, shapes morph | type | cards |
| warby-parker | glasses over a 52 week track | bottle green, cream, amber | lens wipes | type and picture | phone storm |
| yelp-stars | folded star over 5 to 9 | espresso, bone, marigold | awning wipes, kerb line | type on gold | phone, profile card, review card |
| **this film** | a tire that is also a plate with a star | map cream, ink, guide red; night sheet | one travelling camera down a road map | type over a side road with guide and tire | a route with three stops |
Differs from each in all five. Frame 0 repeats no earlier cover. The film before it (turkey-line) is cut paper
theatre with narrator D; this one is motion graphics with narrator F.

## Re-render
`node harness/render.cjs social/busier-stories/stories/michelin-guide/video --w 1080 --h 1920 --fps 30 --jpg --out <scratch> --mp4`
(about 0.06 s per frame with encode on a 4 core machine). On GitHub: push a queue file with `michelin-guide`.

## Weak spots (named, kept)
- The book falls through the top of the frame in front of the small car for about four frames on its way down.
- In beat 4 the stack slides back while the bench is still settling (about three frames).
- The cards of the last beat are text first; their small pictures are simple.
- Not checked by ear: tone and pacing of the voice (the recognizer heard every word; digits only differ).
- Render (run 47811990743): at 28.0 s the book passes behind the caption for about two frames while the camera travels to the 1920 stop; the word Guide stays above the caption.
