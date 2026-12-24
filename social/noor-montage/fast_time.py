"""Not even water?: writes time-fast.json, prints the line for the voice mix. The verse (2:183, al-Hudhaify, 16.6 s) is recited alone after line 3."""
from talk import Talk
k = Talk('asked-fast', [[0], [1], [2], [3], [4, 5], [6], [7]], {3: 16.6}); at = k.at
k.save(dict(noteven=at(0, 'not'), water=at(0, 'water'), every=at(0, 'every'), heard=at(0, 'heard'), ques=at(0, 'question'), no=at(1, 'no'), nw=at(1, 'not'), dawn=at(1, 'dawn'), sunset=at(1, 'sunset'), month=at(1, 'month') - .4,
    hunger=at(2, 'hunger') - .3, sick=at(2, 'sick'), travel=at(2, 'travelling'), later=at(2, 'later') - .2, reason=at(3, 'gives'), aware=at(3, 'so'), verse=k.quiet[3][0], think=at(4, 'think'), alone=at(4, 'home'), kitchen=at(4, 'kitchen'), nobody=at(4, 'nobody'),
    still=at(5, 'you'), drink=at(5, 'drink'), sees=at(5, 'who'), says=at(6, 'god'), forme=at(6, 'fasting'), reward=at(6, 'reward') - .2, secret=at(7, 'secret'), two=at(7, 'two'), you=at(7, 'you'), made=at(7, 'one')))
