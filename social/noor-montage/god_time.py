"""Is Allah a different God?: writes time-god.json, prints the line for the voice mix. 112:1 to 4 (al-Hudhaify, the four files whole, one after the other, 14.82 s) is recited alone after line 4."""
from ask1_time import Talk2
k = Talk2('asked-god', [[0], [1], [2], [3], [4, 5], [6], [7]], {4: 14.85}); at = k.at
k.save(dict(diff=at(0, 'different'), one=at(0, 'one'), nervous=at(0, 'nervous'), this=at(0, 'this', 'one') - .2, short=at(1, 'short'), arabic=at(1, 'arabic'), god=at(1, 'god'), arab=at(1, 'arab') if k.tk[1][1][8][1] == 'arab' else at(1, 'christians') - .3, christ=at(1, 'christians'), first=at(1, 'first'), bible=at(1, 'bible'),
    special=at(2, 'special'), english=at(2, 'english'), gods=at(2, 'gods'), goddess=at(2, 'goddess'), cannot=at(2, 'cannot'), noplural=at(2, 'no', 'plural') - .1, nomale=at(2, 'no', 'plural', 'no'), nofemale=at(2, 'female') - .1, only=at(2, 'only'),
    who=at(3, 'so'), people=at(3, 'people'), prophet=at(3, 'prophet'), tell=at(3, 'tell'), family=at(3, 'family'), wanted=at(3, 'wanted'), tree=at(3, 'tree'), answer=at(4, 'answer'), down=at(4, 'came'), four=at(4, 'four'), verse=k.quiet[4][0],
    heone=at(5, 'one'), needs=at(5, 'everyone'), noone=at(5, 'everyone', 'he') , child=at(5, 'child'), parent=at(5, 'parent'), like=at(5, 'nothing'), surprise=at(6, 'surprise') - .3, quran=at(6, "qur'an"), jews=at(6, 'jews'), our=at(6, 'our'), your=at(6, 'your'), isone=at(6, 'your', 'is'),
    notnew=at(7, 'not'), abraham=at(7, 'abraham'), moses=at(7, 'moses'), jesus=at(7, 'jesus'), you=at(7, 'you')))
