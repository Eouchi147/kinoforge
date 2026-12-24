"""Why don't Muslims eat pork?: writes time-pork.json, prints the line for the voice mix. The end of 2:173 (al-Hudhaify, 14.3 s to 29.8 s) is recited alone after line 6."""
from talk import Talk
k = Talk('asked-pork', [[0], [1], [2], [3], [4], [5], [6], [7]], {6: 15.6}); at = k.at
k.save(dict(bacon=at(0, 'not'), why=at(0, 'why'), pork=at(0, 'pork'), short=at(1, 'short'), told=at(1, 'god'), many=at(1, 'you'), germs=at(1, 'germs'), hot=at(1, 'hot'), but=at(1, 'but'), clean=at(1, 'it', 'clean') - .5, only=at(2, 'and'), rule=at(2, 'rule') - .3, torah=at(2, 'torah'), real=at(3, 'real'), whyg=at(3, 'why'), lunch=at(3, 'lunch'),
    prophet=at(4, 'prophet'), man=at(4, 'man'), road=at(4, 'journey') - .4, dusty=at(4, 'dusty'), tired=at(4, 'tired'), hands=at(4, 'lifts'), lord=at(4, 'my'), food=at(4, 'food'), clothes=at(4, 'clothes'), so=at(4, 'so'), ins=at(5, 'goes'), out=at(5, 'changes'), out2=at(5, 'comes'),
    surprise=at(6, 'surprise'), starving=at(6, 'starving'), can=at(6, 'he'), nosin=at(6, 'no', 'sin') - .3, same=at(6, 'written'), verse=k.quiet[6][0], never=at(7, 'the'), remind=at(7, 'there'), three=at(7, 'three'), feeds=at(7, 'who')))
