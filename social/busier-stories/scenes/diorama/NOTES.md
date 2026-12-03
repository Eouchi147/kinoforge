# Saved by cereal: isometric toy diorama (three.js)

One continuous camera, one cutaway toy room, two chunky toy founders. Words (OBAMA O's, CAP'N McCAIN'S, $40, NO, 2008,
ELECTION 2008) are canvas textures set in code. No politician likeness; the election is a stage, flags and a year card.

Files: `set.js` the room and props (canvas textures, TV and window programs), `toy.js` the characters (capsule bodies, face
canvas with eyes, brows, mouth, two-bone IK arms and legs), `kit.js` palette, rim-lit matte materials, easing, keys,
`main.js` choreography on the word times, camera, lamp, tilt-shift post.

Render (about 0.9 s/frame on the CPU, about 6 minutes for 417 frames):
`node harness/render.cjs social/busier-stories/scenes/diorama --w 1080 --h 1920 --fps 30 --jpg --out <dir> --mp4`
then `python3 lib/finish.py <silent> scenes/cereal-scene <out.mp4> --crf 23` from `social/busier-stories`.

Beats: 0.47 TV year card, 1.51 wallet opens, 2.46 flipped and shaken, letters land 3.42 / 3.80 / 4.50, TV cut 5.15,
idea 7.62 (spark, lamp flare), sketch 8.05 to 9.4, boxes and tag pop at 9.46, laugh 12.55.

Weak spots: boxes pop in with a puff rather than being carried (deliberate time jump); IK hands are mitten blobs, no
fingers; A's head sinks into hair-only silhouette in the defeat beat; wide shots make faces small; the O box is gripped
mostly by one visible hand.
