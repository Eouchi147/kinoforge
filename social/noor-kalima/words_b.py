"""Kalima: eleven more films for film.py, in the form of its own list. 'shade' is the window (shades_b.py), the pictures are in sketches_b.py. kalima-qalb keeps the palms of the first films: its own second line is about the palm.
The words of a verse are taken from the script file letter by letter; here only the places where a line ends are given (the number of the word after which it breaks)."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
def ayah(film, *ends):
    w = [x for x in json.load(open(f'{H}/../noor-films/scripts/{film}.json'))['verses'][0]['ar'].split() if x != '\u06da']; return [' '.join(w[a:b]) for a, b in zip((0,) + ends, ends)]
FILMS = {
 'kalima-ikhlas': dict(word='الإخلاص', shade='b:pane', draw={(0, 0): 'b_pot', (0, 1): 'b_jar', (3, 1): 'b_coinbox', (5, 1): 'b_strain'}),
 'kalima-insan': dict(word='إنسان', shade='b:wire', draw={(0, 1): 'b_eye', (2, 1): 'b_camp', (4, 2): 'b_fork', (4, 3): 'b_bench'}),
 'kalima-iqra': dict(word='اقرأ', shade='b:reeds', draw={(1, 0): 'a_hills', (2, 1): 'b_streams', (3, 0): 'b_rehal', (4, 1): 'b_stairs'}, verse=(1, ayah('kalima-iqra', 3, 5), '096001', .42, 4.62, 'Recite in the name of|your Lord who created.', "Qur'an 96:1")),
 'kalima-istighfar': dict(word='أستغفر الله', shade='b:washing', draw={(0, 1): 'b_dye', (2, 1): 'b_mail', (5, 1): 'b_empty', (6, 0): 'b_full'}, verse=(5, ayah('kalima-istighfar', 3, 6, 9, 10), 'aaqib-071010-071011', .14, 15.35, 'Ask forgiveness of your Lord. Indeed,|He is ever a Perpetual Forgiver.|He will send [rain from] the sky|upon you in [continuing] showers.', "Qur'an 71:10-11")),
 'kalima-jamil': dict(word='صبر جميل', shade='b:rain', draw={(0, 1): 'b_melt', (2, 0): 'b_well', (3, 1): 'b_lit', (4, 1): 'b_nights'}, verse=(3, ayah('kalima-jamil', 3, 7, 10, 13), '012086', .42, 14.72, 'He said, “I only complain of my|suffering and my grief to Allah,|and I know from Allah that which|you do not know.”', "Qur'an 12:86")),
 'kalima-kawthar': dict(word='الكوثر', shade='b:river', draw={(0, 3): 'b_loaded', (2, 1): 'b_cut', (4, 2): 'b_stars', (6, 1): 'b_drink'}, verse=(3, ayah('kalima-kawthar', 2, 3), '108001', .20, 6.55, 'Indeed, We have|granted you al-Kawthar.', "Qur'an 108:1")),
 'kalima-khushu': dict(word='الخشوع', shade='b:wheat', draw={(0, 1): 'b_dry', (1, 2): 'b_market', (3, 2): 'b_shoot'}, turn=[7.7], verse=(2, ayah('kalima-khushu', 3, 5, 7, 10, 13), 'aaqib-057017', .14, 15.94, 'Know that Allah gives life|to the earth after its lifelessness.||We have made clear to you the signs;|perhaps you will understand.', "Qur'an 57:17")),
 'kalima-mawadda': dict(word='مودة ورحمة', shade='b:almond', draw={(2, 0): 'b_vase', (2, 1): 'b_medicine', (2, 3): 'b_bottle', (3, 2): 'b_dish'}, verse=(5, ayah('kalima-mawadda', 4, 7, 10, 12, 14), '030021', .40, 19.62, 'And of His signs is that He created|for you from yourselves mates that you|may find tranquillity in them; and He|placed between you affection and mercy.', "Qur'an 30:21")),
 'kalima-nur': dict(word='النور', shade='b:lamp', draw={(0, 1): 'b_candle', (1, 1): 'b_blossom', (2, 1): 'b_niche', (3, 0): 'b_cat'}),
 'kalima-qadr': dict(word='ليلة القدر', shade='b:moonlit', draw={(0, 2): 'b_years', (2, 1): 'b_measure', (3, 1): 'b_crowd', (5, 1): 'b_ten'}, verse=(5, ayah('kalima-qadr', 2, 5), '097005', .32, 4.75, 'Peace it is until|the emergence of dawn.', "Qur'an 97:5")),
 'kalima-qalb': dict(word='القلب', draw={(0, 0): 'b_knocker', (1, 1): 'b_palmheart', (2, 1): 'b_bread', (3, 0): 'b_pillow'}),
}
if __name__ == '__main__':
    for f, c in FILMS.items(): print(f, c.get('shade'), *(c['verse'][1] if 'verse' in c else []), sep='\n   ')
