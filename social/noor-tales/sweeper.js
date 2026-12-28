// The woman nobody told him about (Sahih al-Bukhari 458, 1337, Sahih Muslim 956; her name in the older reports, al-Bayhaqi). Umm Mihjan, the Prophet and the Companions are never drawn: only the mosque, the town and quiet ground.
const UM = ['Umm Mihjan', '#A5602E'], PR = ['The Prophet \ufdfa', '#2F6E62'], PP = ['The people', '#7A5A34'], WHO = {};
const MO = (t, sk = 'day') => { MOSQUE(t, { s: 5, sk }); if (sk !== 'day' && sk !== 'pale') mood(sk, [], sk === 'night' ? .6 : .4) };
const LANDS = (t, o = {}) => LAND_(t, { s: 301, hor: 700, sk: 'day', far: 'dry', near: 'green', g: 'sand', gy: 890, v: 5, vk: .58, rocks: 5, tufts: 60, key: 'sw', ...o });
/* the graveyard outside the town: many low mounds of earth, small plain stones, all alike */
const GRAVES = (t, o = {}) => LANDS(t, { key: 'gr', v: 7, vk: .44, vy: 890, ...o, f: () => { for (let j = 0; j < 4; j++) for (let i = 0; i < 6; i++) { const y = 990 + j * 88, k = .5 + j * .16, x = -60 + i * (210 + j * 26) + (j % 2) * 90 - j * 60; T(x, y, k, 0, () => { shade(6, 4, 130, 14, .3); fill(D('M-130 6C-110 -46 -40 -62 10 -60C70 -58 120 -34 134 6Z'), lin(0, -60, 0, 8, '#E3BC8A', '#B98A5E')); stone(-128, 6, 20, i + j * 7, '#A89A86') }) } } });
const leaves = (t, n = 16) => { const r = rnd(6); for (let i = 0; i < n; i++) fill(ell(60 + 960 * r(), 1090 + 230 * r(), 13, 6), ['#A98A4A', '#8E9A54', '#B9804E'][i % 3]) };
const TOWNN = (t, o = {}) => MADINAH(t, { s: 21, ...o });
const SHOTS = [
  S(0, 0, (t, u) => { MO(t); leaves(t); jarC(700, 1240, 1.0); jarC(960, 1290, .8, '#A8643E'); T(860, 1296, .95, -.2, () => broom(0, 0, 1, 0)); tag(540, 520, "The Prophet's mosque", PR[1], at(t, wd(0, 'mosque') - .3, wd(0, 'mosque') + .1), 56) }, [1.02, 540, 840, 1.14, 580, 870]),
  S(0, 1, (t, u) => { TOWNN(t, { sk: 'night' }); mood('night', [[260, 1000, 200, .6], [720, 990, 200, .6]], .6); stars(t, 480, 90); plate(...PR, at(t, wd(0, 'nobody') - .1, wd(0, 'nobody') + .3), { y: 280, sub: 'nobody told him' }) }, [1.04, 540, 830, 1.12, 540, 840], { soft: .4 }),
  S(1, 0, (t, u) => { TOWNN(t); label('Madinah', 540, 1200); birds(t, 320, 380, 6) }, [1.02, 540, 820, 1.12, 540, 850], { soft: .4 }),
  S(1, 1, (t, u) => { MO(t); plate(...UM, at(t, wd(1, 'mihjan') - .4, wd(1, 'mihjan')), { y: 480, sub: 'she swept the mosque' }) }, [1.06, 480, 850, 1.12, 580, 850], { lin: 1 }),
  S(2, 0, (t, u) => { GRAVES(t, { sk: 'night', key: 'grn' }); mood('night', [], .6); stars(t, 480, 90) }, [1.04, 540, 840, 1.12, 540, 860], { soft: .4 }),
  S(2, 1, (t, u) => { TOWNN(t, { sk: 'dawn' }); mood('dawn', [], .4); tag(540, 320, 'Not important enough?', PP[1], at(t, wd(2, 'important') - .1, wd(2, 'important') + .3), 62) }, [1.06, 480, 840, 1.12, 600, 840], { lin: 1 }),
  S(3, 0, (t, u) => { MO(t); leaves(t, 40); plate(...PR, at(u, .1, .5), { y: 480 }); tag(540, 900, 'Somebody is missing', PR[1], at(t, wd(3, 'somebody') - .1, wd(3, 'somebody') + .3), 56) }, [1.04, 540, 850, 1.1, 540, 870], { soft: .3 }),
  S(3, 1, (t, u) => { MO(t); leaves(t, 40); tag(540, 520, 'Where is Umm Mihjan?', PR[1], at(t, wd(3, 'what') - .1, wd(3, 'what') + .3), 60) }, [1.16, 460, 890, 1.16, 620, 890], { lin: 1 }),
  S(4, 0, (t, u) => { TOWNN(t); tag(540, 320, 'She died', PP[1], at(t, wd(4, 'she') - .1, wd(4, 'she') + .3), 82) }, [1.04, 540, 830, 1.1, 540, 840], { soft: .3 }),
  S(4, 1, (t, u) => { MO(t, 'pale'); plate(...PR, at(u, .1, .5), { y: 480 }); tag(540, 900, 'Why did you not tell me?', PR[1], at(t, wd(4, 'why') - .1, wd(4, 'why') + .3), 54) }, [1.04, 540, 850, 1.1, 540, 860]),
  S(5, 0, (t, u) => { TOWNN(t, { sk: 'night' }); mood('night', [[260, 1000, 200, .6], [720, 990, 200, .6]], .6); stars(t, 480, 90); tag(540, 320, 'We did not want to wake you', PP[1], at(t, wd(5, 'wake') - .5, wd(5, 'wake') - .1), 50) }, [1.04, 540, 830, 1.1, 540, 840], { soft: .4 }),
  S(5, 1, (t, u) => { MO(t); tag(540, 520, 'Show me her grave', PR[1], at(t, wd(5, 'show') - .1, wd(5, 'show') + .3), 66) }, [1.1, 580, 860, 1.14, 480, 860], { lin: 1, soft: .4 }),
  S(6, 0, (t, u) => { GRAVES(t, { sk: 'dawn', key: 'grd' }); mood('dawn', [], .4) }, [1.04, 480, 850, 1.1, 600, 860], { lin: 1, soft: .4 }),
  S(6, 1, (t, u) => { GRAVES(t, { sk: 'day' }); birds(t, 280, 430, 6); tag(540, 440, 'He prayed for her', PR[1], at(t, wd(6, 'prayed') - .1, wd(6, 'prayed') + .3), 72) }, [1.1, 540, 860, 1.02, 540, 830]),
  S(7, 0, (t, u) => { TOWNN(t); mood('dusk', [], .0); tag(540, 320, 'He led a whole city', PR[1], at(t, wd(7, 'leading') - .1, wd(7, 'leading') + .3), 66) }, [1.12, 540, 850, 1.02, 540, 830], { soft: .4 }),
  S(7, 1, (t, u) => { MO(t); leaves(t, 40); jarC(820, 1260, 1.0); jarC(930, 1290, .8, '#A8643E'); tag(540, 520, 'And he noticed her', PR[1], at(t, wd(7, 'noticed') - .1, wd(7, 'noticed') + .3), 64) }, [1.06, 540, 850, 1.14, 540, 870]),
  S(8, 0, (t, u) => { TODAY(t, { s: 31, sk: 'dawn' }); tag(540, 440, '1,400 years later', '#7A5A34', at(u, .2, .6), 66) }, [1.04, 540, 830, 1.12, 540, 840], { soft: .4 }),
  S(8, 1, (t, u) => { LANDS(t, { sk: 'dawn', v: 0, hor: 900, gy: 1040, key: 'sw8', trees: 7 }); mood('dawn', [], .3); birds(t, 260, 560, 7); plate(...UM, at(u, .1, .5), { y: 290, sub: 'we know her, because he asked' }) }, [1.02, 540, 820, 1.1, 540, 830]),
  S(9, 0, (t, u) => { HOME(t, { s: 53 }); T(300, 1300, 1.05, .16, () => broom(0, 0, 1, 0)); bucket(540, 1310, 1.0); T(760, 1300, 1, 0, () => { fill(D('M-90 0C-100 -40 -60 -66 0 -66C60 -66 100 -40 90 0Z'), '#6E8D8A'); line(D('M-60 -50C-20 -20 30 -24 70 -46'), 'rgba(40,60,58,.4)', 7) }) }, [1.06, 540, 870, 1.14, 540, 890], { soft: .4 }),
  S(9, 1, t => { TODAY(t, { s: 31, sk: 'dusk' }) }, [1.12, 540, 840, 1.0, 540, 800], { soft: .5 })];
