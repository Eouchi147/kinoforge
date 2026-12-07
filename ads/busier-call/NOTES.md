# The Call, Busier edition (7 Dec 2026)

From `ads/unmissed-v3` for Sam (Busier project thread "Make receptionist demo videos per industry").
`busier-call` is English, `busier-call-fr` French; both folders carry the same `index.html` (keep them identical: every
on-screen word comes from `ad.json` "text").

Steps: edit `prep.dialogue` in ad.json, run `codead.yml` mode `prep` (voices only the lines whose text changed), pull,
`python3 ads/busier-call/build.py ads/<id>` (timeline, captions, levels, score delay), push, run `codead.yml` mode `render`.

Changes from Unmissed v3: Busier name, mark (conic ring as on busier.ca) and tagline (the live homepage headline), busier.ca
on the end card, no "Demo with an invented business", no "Made with AI, checked by a person" (Sam, 7 Dec), and the last
line now confirms on the call ("You're booked for Saturday") because the receptionist sends no texts (site.config.js).
