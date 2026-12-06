# Yelp stars, "One more star": motion graphics (canvas 2D)

Format: flat motion graphics, with this film's own grammar. A folded paper star (light and dark facets) is the main
shape: it becomes a magnifying lens, the stars of a ratings ledger, the extra star that lifts one restaurant, the stars
that spread over a street, and a plate on a restaurant's website. Each new field arrives under a striped shop awning
that rolls down over the frame with a scalloped edge. Every scene stands on a kerb line (y 1262) with wet pavement
below it, a short mirrored strip of the shop fronts, so the caption band always sits on a dark ground. Type is
left aligned (editorial), not centred. Engine (easing, springs, grain, camera drift and impacts, odometer and burst
helpers) is copied from the Mailchimp film; palette, layout, cast and transitions are new.

## Colour system
Espresso `#1d1510` field with two swaying pendant-lamp pools and faint ledger rulings; bone paper `#fbf4e6` ledger
sheet on a dark desk; marigold `#f5b73b` stars (caption highlight `--hi F5B73B`); sage, apricot and plum for the
independent restaurants (each different); slate `#7a8591` for the chain units (all identical); night `#121624` with
twinkling star shapes for the last beat. No brand red anywhere. Busier blues only in the last beat.
Type: Instrument Sans (variable) and Oswald 600/700 (numbers, names, years).

## Beats (every cue is a word lookup in ../timeline.json)
- Hook (frame 0 finished): faceted star over "5 to 9" / "percent more revenue", an independent restaurant with a lamp
  and three revenue bars. Star kicks on "One", echoes on "more", bursts on "star"; "on Yelp" rises on "Yelp"; digits
  punch on "five", "nine", "percent"; bars grow with an arrow on "revenue"; window glows on "restaurant".
- Beat 1: text slides out, the star flies and morphs into a gold lens ring; the shop shrinks into a block. "Harvard
  Business School", "professor", "Michael Luca" rise on their words; a generic figure (round glasses, no likeness)
  holds the lens; on "studied" the lens drifts to the block and magnifies it (1.7x, live); the block builds on
  "restaurants"; skyline with a plain tower silhouette and "Seattle" on "Seattle".
- Beat 2 (awning to paper): a ledger: column frames slide together on "matched"; stars fill on "Yelp ratings";
  headers on "Washington State" and "revenue data"; bars grow; dotted connectors on "with"; ruler from "2003" to
  "2009" with a star playhead, bars shift per year.
- Beat 3: row 0 zooms to a hero row (3 stars, 2 empty slots); slot 4 glows on "extra"; a star drops in on "star"
  (burst, camera kick); a dashed line on "went"; the bar grows a hatched gold segment and "5 to 9 percent" rises on its
  word; "more revenue" on its words.
- Beat 4 (awning to street): four different independents pop on "independent"; a star lands on one on "restaurants"
  and lifts it on a gold column; identical chain units slide in in lockstep on "For chains"; stars fall on their
  roofs on "ratings", bounce, go grey; a flat line draws on "barely mattered".
- Beat 5: stars spread from the lifted shop to every independent on "spread"; 12 diners appear at the chain doors on
  "demand" and walk dotted routes up to the independents from "shifting"; chain windows dim on "away", independents
  glow on "toward"; the label swaps to "independents" on its word.
- Beat 6 (awning to gold): "The lesson:" and 13 words on their words; "who walks in." on an espresso bar; a phone
  lights on "find online", a dotted path to a door on "decides", a smiling diner walks it on "walks" and the door
  glows on "in".
- Beat 7 (awning to night): a customer's phone types on "look you up", moon on "tonight", blank results and a gold
  "?" on "find"; on "Busier" the phone moves into the website slot; a blue frame with a node draws on "system" round
  the owner's restaurant; connectors on "builds", dashed slots on "see". "your website": the phone becomes the site,
  a star drops and turns into a plate, menu lines, a blue button. "your Google profile": card with map, pin drop,
  blank name lines, hours, three action icons (no stars, no numbers). "review requests": owner's phone sends a blue
  bubble on an arc to a smiling customer whose phone lights, heart pops. "best customers speak for you": the customer
  glows and three wordless speech bubbles fly to the profile and the website. Each feature stays on screen from its
  word until the lockup (at least 3 s). On "busier.ca" everything sinks and the lockup builds and holds 4.5 s.

## Files
`index.html`, `main.js` (keys, backgrounds, cast, beats, awning wipe, reflection), `kit.js` (engine helpers plus
`starPath` with star to circle morph, `facetStar`, `starSlot`). `buildKeys` throws on any missing word, non-finite key,
or a lesson that is not 13 words from "for".

## Render (from the repo root)
```
O=/tmp/claude-0/-home-user/8cb9c912-7713-5653-b22c-03860a7fe2d7/scratchpad/stories-out/yelp-stars
node harness/render.cjs social/busier-stories/stories/yelp-stars/video --w 1080 --h 1920 --fps 30 --jpg --out $O --mp4
cd social/busier-stories && python3 lib/finish.py $O/video.mp4 stories/yelp-stars $O/yelp-stars.mp4 --hi F5B73B
```
Speed (6 Dec, 1559 frames, 51.98 s): 0.10 s per frame at 1080x1920 (render.cjs, frames 1300 to 1302); stills at frame
0 and 1559 took 0.09 s each. A full render is about 3 minutes plus the encode. Not rendered in full locally (shared
CPUs); checked with stills at 540x960 every 1.5 s, beat starts, and one 3 s motion range (frames 1418 to 1507).

## Weak spots
- The Busier beat's cards are small (website phone 300 px wide, cards 370 px); feature labels are pills 31 to 33 px.
- The lower third is pavement with a faint reflection only; the frame is weighted to the top by design.
- The hook text exit and the star-to-lens morph are quick (about 0.3 s) and the star loses its facets mid morph.
- Diners on the street are small (about 90 px tall) and walk on a flat 2D route between the rows, not in perspective.
- The block shops in beat 1 overlap slightly at their awnings.
- The gold lesson field uses the gold caption highlight; captions sit on the dark pavement band there, so it reads,
  but the highlight colour equals the field above.
