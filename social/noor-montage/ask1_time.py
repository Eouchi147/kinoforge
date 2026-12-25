"""Times of god, words and death: Talk with the English line beside the Arabic one in every subtitle."""
import json
from talk import Talk, H
class Talk2(Talk):
    def save(s, on, ask=('What would you ask?', 'ما السؤال الذي تودّ أن تسأله؟')):
        super().save(on, ask[1]); p = f"{H}/time-{s.film.split('-')[1]}.json"; d = json.load(open(p)); en = [l[0] for b in s.B for l in b] + ['']; assert len(en) == len(d['say']); d['say'] = [[*x, e] for x, e in zip(d['say'], en)]; json.dump(d, open(p, 'w'), ensure_ascii=False, indent=1)  # the last card has its English words on the paper already
