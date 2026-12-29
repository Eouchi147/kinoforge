"""Kalima, films a: the word in gold, the pictures and where they are drawn, the verse, the window. Form as in film.py; the verse is taken letter by letter from the script."""
import json, os
D = os.path.dirname(os.path.abspath(__file__)) + '/../noor-films/scripts/kalima-'
def verse(film, after, sura, a, b, en, first, *n):
    """from word `first` of the verse on, lines of n words (a pause sign stays with the word before it)"""
    v = json.load(open(f'{D}{film}.json'))['verses'][0]; w = []
    for x in v['ar'].split(): w = w[:-1] + [w[-1] + ' ' + x] if len(x) == 1 else w + [x]
    o = []
    for k in n: o.append(' '.join(w[first:first + k])); first += k
    o[-1] = o[-1].split(' ' + o[-1][-1])[0] if o[-1][-2:-1] == ' ' else o[-1]; return after, o, sura, a, b, en, v['ref']
FILMS = {
 'kalima-allahumma': dict(word='اللهم', shade='a:Olive', draw={(0, 0): 'a_treaty', (2, 1): 'a_twopens', (4, 1): 'a_streams', (5, 1): 'a_mat'}, verse=verse('allahumma', 4, '010010', .39, 9.40, 'Their call therein will be, “Exalted|are You, O Allah,” and their|greeting therein will be, “Peace.”', 0, 2, 2, 3)),
 'kalima-amana': dict(word='الأمانة', shade='a:Lattice', draw={(0, 0): 'a_key', (2, 2): 'a_range', (4, 1): 'a_chair', (5, 0): 'a_pocket'}),
 'kalima-aya': dict(word='آية', shade='a:Eclipse', draw={(0, 2): 'a_eclipse', (3, 1): 'a_cairns', (4, 2): 'a_book', (5, 1): 'a_heart'}, verse=verse('aya', 4, '041053', .62, 14.0, 'We will show them Our signs in the|horizons and within themselves|until it becomes clear to them|that it is the truth.', 0, 2, 4, 3, 2)),
 'kalima-dhikr': dict(word='الذكر', shade='a:Curtain', draw={(0, 0): 'a_finger', (3, 0): 'a_tangle', (5, 1): 'a_nightwindow'}, verse=verse('dhikr', 3, '013028', 9.85, 15.35, 'Unquestionably, by the|remembrance of Allah|hearts are assured.', 6, 3, 2)),
 'kalima-dua': dict(word='الدعاء', shade='a:Rain', draw={(0, 1): 'a_street', (1, 2): 'a_rings', (3, 0): 'a_town', (5, 0): 'a_feather'}, turn=[11.3], verse=verse('dua', 4, 'aaqib-002186', .19, 20.45, 'And when My servants ask you|concerning Me, indeed I am near.|I respond to the invocation of the|supplicant when he calls upon Me.||So let them respond to Me|and believe in Me|that they may be guided.', 0, 3, 3, 3, 2, 2, 2, 2)),
 'kalima-fajr': dict(word='الفجر', shade='a:Water', draw={(0, 0): 'a_alarm', (1, 1): 'a_spring', (2, 2): 'a_sandals', (4, 1): 'a_dawnroofs'}, verse=verse('fajr', 1, '089001', .43, 2.1, 'By the dawn.', 0, 1)),
 'kalima-falaq': dict(word='الفلق', draw={(0, 0): 'a_palmstone', (1, 1): 'a_sprout', (4, 0): 'a_sea', (6, 1): 'a_dates'}, verse=verse('falaq', 3, 'aaqib-113001', .16, 3.98, 'Say, “I seek refuge|in the Lord of daybreak.”', 0, 2, 2)),
 'kalima-furqan': dict(word='الفرقان', shade='a:Reeds', draw={(0, 0): 'a_comb', (1, 1): 'a_path', (4, 2): 'a_message', (6, 1): 'a_combed'}, verse=verse('furqan', 2, '025001', .36, 8.40, 'Blessed is He who sent down the|Criterion upon His Servant that he|may be to the worlds a warner.', 0, 2, 2, 2, 3)),
 'kalima-ghafla': dict(word='الغفلة', draw={(0, 1): 'a_hour', (2, 3): 'a_footloop', (4, 0): 'a_fivesigns', (5, 0): 'a_sill'}, verse=verse('ghafla', 3, '021001', .24, 9.08, "[The time of] their account has|approached for the people, while they|are in heedlessness turning away.", 0, 3, 3, 1)),
 'kalima-hidaya': dict(word='الهداية', shade='a:Vine', draw={(0, 1): 'a_cane', (1, 1): 'a_parcel', (2, 1): 'a_twoplates', (4, 2): 'a_hands'}, turn=[12.75], verse=verse('hidaya', 3, 'aaqib-028056', .2, 17.11, 'Indeed, you do not guide whom|you like, but Allah guides|whom He wills.||And He is most knowing|of the [rightly] guided.', 0, 3, 2, 3, 2, 3)),
 'kalima-ihsan': dict(word='الإحسان', shade='a:Almond', draw={(0, 0): 'a_camera', (1, 2): 'a_needle', (3, 2): 'a_sheep', (4, 2): 'a_flower'}),
}
