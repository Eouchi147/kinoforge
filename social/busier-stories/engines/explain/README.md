# Explain engine (the five teaching series)

Made 6 Dec 2026 because Sam asked for more formats than After hours and true stories, so the feed never looks like
"the same thing over and over", with educational videos for side hustles with no presence, new businesses and growing
companies. One engine, five series, each with its own look so they never read as one template.

| Theme (`plan.theme`) | Series chip | Look | Scene kinds made for it |
| --- | --- | --- | --- |
| `found` | Zero to found | warm notebook, ink and orange, Playfair; scenes turn like pages | `kitchen` (`subject: 'dresser'` draws a garage instead), `sewing` (an evening workroom: a question bubble, then the answer), `driveway` (a driveway half washed, a neighbour who asks for a card), `lawns` (nine lawns, a question over each, then the list held in one head), `bench` (a workbench with three planter boxes, a question bubble, a price tag whose figure keeps changing), `shine` (a car being washed, then shining, and its owner walking in), `profile` (steps `category`, `area`, `hours`, `photos`, `describe`, `verify`, `answers` with `icons`, `town`, `week`, `top`, `beforeafter`, `daylight`, `hands`, `lines`, `sign`, `invoice`, `couch`, `list` with `stage` 1 to 3, `write`, `menu` with `stage` 1 to 4 (three sizes, a price each, what is included, the list sent), `bill` with `stage` 1 to 4 (the price agreed in writing, the invoice sent, how and when to pay, paid)) |
| `fix` | Fix this website | blueprint table, red marker for problems, green for fixes, Oswald and Permanent Marker; scenes rise | `site` (states, zoom, scroll, marker circles, tap, tag, notes). Trades: `plumber`, `photographer`, `landscaper`, `salon`, `electrician` (fixes `plain`, `trust`, `call`), `mover` (fixes `lines`, `phone`, `reviews`), `garage` (fixes `head`, `banner`, `faq`), `groomer` (fixes `popup`, `hours`; `screen: 'search'` with `linkOk`; the menu taps), `dance` (fixes `enter`, `age`, `signup`; cues `musicT`, `qT`, `printT`; `printed`), `roofer` (fixes `finish`, `dark`, `ask`; cue `sunT`). Lettering low on a page waits for its word (a grey bar until then) so the caption never sits over it. `cues: {name: '@word'}` hands the drawing the seconds since that word; a mark takes `delay`; mark kinds `circle`, `x`, `strike`, `under` |
| `myth` | Myth or fact | deep teal halftone, cream paper cards, Bebas verdicts; scenes flip | `quote`, `guess` (ring, Myth and Fact, verdict stamp), `dots` (100 dots, two phases, source line), `listing`, `reach` (far and near cards, both roads ending at one phone), `rank` (rows of bars in true proportion, the claim's row marked `hi` with a `tag`), `crowd` (thirty people, one becomes a shop) |
| `numbers` | By the numbers | charcoal, lime figures in Bebas, mono labels; scenes rise | `doc` (`headSize` for a long head), `bars`, `sites`, `trio` (one size for its three lines: 70 px, or 58 px on up to two lines when one is long), `weigh` (one bright review card over twenty dim stars), `bounce`, `hours` (a working day as eight blocks; `lost` blocks go grey on their word and come `back` on theirs), `field` (200 squares, a `few` lit, for a small percent), `grow` (three rows, a line that climbs or stays `flat`) |
| `asks` | Owner asks | a messaging app, violet replies; one thread that scrolls | `dm` (bubbles, typing, rich `log`, `night`, `option`) |

Shared kinds: `type` (kinetic type, `kicker`, `key`, `big`, `under`, `zero` for frame 0), `features` (the question,
"For a <trade>, Busier is one system:", each feature on its word), `lockup` (brand background and the Busier lockup).

How it works (same contract as After hours: `window.KF`, frames a pure function of time):
- A story page is `video/index.html` that imports `engines/explain/engine.js` and calls `boot()`.
- `plan.json`: `theme`, `scenes` (each has `kind`, `beat`, and an optional `at`), optional `example: false` (facts, so
  no Example tag), `allow` with `allowWhy` (extra on-screen words, for example a source name the voice does not read).
- Every value that starts with `@` is a spoken word (`@word`, `@b3:word`, `@word#2`, `@word^end`), never a second.
  Word ranges are `[from, to]` and draw the narration's own words as they are spoken.
- A base scene holds until the next base scene starts; `over: true` layers a scene on top for its beat.
- Load fails loudly on an unknown kind, theme or icon, a cue word that is not in the beat, or any on-screen word that
  the narration does not say.
- Layout: everything inside x 125..835, y 290..1320 (captions are burned in at y 1335..1490 by `lib/finish.py`).

Samples (6 Dec): `zf-google-profile`, `fw-landscaper-front-door`, `mf-reviews-nobody-reads`, `bn-two-in-five-phones`,
`oa-plumber-under-sink`. Plans are written by a small Python generator (one dict per story); a new episode of a series
is a new script plus a new plan with the same kinds.

## Where the closing feature list can be read

The `features` scene fades into `lockup` well before the `lockup` mark (the mark is the spoken `busier.ca`). Read the
finished list at about `lockup - 2` seconds; closer than that and the frame is mid fade or already the brand screen.

## A mark that draws itself must be checked after it has finished

On 7 Dec the strike through a Myth claim was found to keep growing past its card until the scene ended (its progress was
never clamped), in six rendered videos. A still at the middle of the beat showed it finished and inside the card. For any
mark that animates (strike, circle, underline), look at a still about 0.3 s before the scene ends as well.

## Charts must be checked at their last second

A chart that fills over time (dots, bars) can end its scene half filled if the fill is slower than the beat. On 7 Dec two shown videos said 82% and 98.2% over a grid with about 20 dots lit. For every chart scene, render a still at the last second of the scene and count what is lit against the number on screen.
