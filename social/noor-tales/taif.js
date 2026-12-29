// The hardest day (Sahih al-Bukhari 3231, Sahih Muslim 1795). The Prophet, Aishah and the angels are never drawn: only the land, the clouds, the two mountains and their names.
const PR = ['The Prophet \ufdfa', '#2F6E62'], AI = ['Aishah', '#A5602E'], GB = ['The angel Gabriel', '#2F6E8A'], AM = ['The angel of the mountains', '#6B5A8A'], MK = '#A5402E', WHO = {};
/* Makkah between its two mountains, seen from far */
const TWO = (t, o = {}) => LAND_(t, { s: 311, hor: 700, sk: 'day', far: 'rock', g: 'pale', gy: 960, rocks: 6, tufts: 30, key: 'tw', ...o, f: () => { mount(40, 1030, 780, 720, 4, { a: '#A5806A', b: '#54404A' }); mount(1040, 1030, 780, 760, 9, { a: '#A5806A', b: '#54404A' }); village(1060, 23, { n: 4, k: .5, x0: 330, x1: 760 }) } });
const WAY = (t, o = {}) => LAND_(t, { s: 313, hor: 690, sk: 'day', far: 'rock', near: 'dry', g: 'sand', gy: 880, rocks: 9, tufts: 40, key: 'wy', ...o, f: () => road([[500, 880], [560, 880], [640, 980], [700, 1120], [860, 1330], [1000, 2090], [120, 2090], [260, 1330], [420, 1120], [470, 980]], 0, '#E7C28E') });
const TAIF = (t, o = {}) => LAND_(t, { s: 315, hor: 640, sk: 'day', far: 'rock', near: 'green', g: 'grass', gy: 860, v: 6, vk: .6, trees: 9, key: 'ta', ...o });
/* the sky with its clouds, land low */
const SKYL = (t, o = {}) => LAND_(t, { s: 317, hor: 900, sk: 'day', far: 'rock', near: 'rock', g: 'sand', gy: 1040, trees: 5, tk: .7, rocks: 6, tufts: 30, key: 'sk', ...o });
const SHOTS = [
  S(0, 0, (t, u) => { TWO(t, { sk: 'storm', key: 'tw0' }); mood('storm', [], .5); tag(540, 400, 'Destroy them?', MK, at(t, wd(0, 'destroy') - .1, wd(0, 'destroy') + .3), 80) }, [1.02, 540, 820, 1.14, 540, 850]),
  S(0, 1, (t, u) => { TWO(t); plate(...PR, at(u, .1, .5), { y: 290 }); tag(540, 500, 'No', PR[1], at(t, wd(0, 'no') - .1, wd(0, 'no') + .3), 104) }, [1.08, 540, 830, 1.02, 540, 820], { soft: .4 }),
  S(1, 0, (t, u) => { MADINAH(t, { s: 15 }); plate(...AI, at(t, wd(1, 'aishah') - .1, wd(1, 'aishah') + .3), { y: 290, sub: "the Prophet's \ufdfa wife" }) }, [1.02, 540, 830, 1.1, 540, 840], { soft: .4 }),
  S(1, 1, (t, u) => { MADINAH(t, { s: 21, sk: 'dusk' }); mood('dusk', [], .5); tag(540, 320, 'Your hardest day?', AI[1], at(t, wd(1, 'hardest') - .2, wd(1, 'hardest') + .2), 74) }, [1.06, 480, 840, 1.12, 600, 840], { lin: 1 }),
  S(2, 0, (t, u) => { MAKKAH(t, { s: 4 }); label('Makkah', 540, 1210); tag(540, 420, 'Years before', '#7A5A34', at(u, .2, .6), 66) }, [1.02, 540, 820, 1.12, 540, 850], { soft: .4 }),
  S(2, 1, (t, u) => { TAIF(t); label('the city of Taif', 540, 1010); tag(540, 440, 'The leader said no', MK, at(t, wd(2, 'refused') - .4, wd(2, 'refused')), 64) }, [1.04, 480, 840, 1.12, 600, 840], { lin: 1 }),
  S(3, 0, (t, u) => { WAY(t, { sk: 'dusk', key: 'wy1' }); mood('dusk', [], .6) }, [1.02, 540, 820, 1.14, 540, 850], { soft: .3 }),
  S(3, 1, (t, u) => { WAY(t, { sk: 'pale', key: 'wy2', s: 319 }); mood('storm', [], .5); tag(540, 440, 'So sad', '#4A5A8A', at(t, wd(3, 'sad') - .1, wd(3, 'sad') + .3), 88) }, [1.1, 440, 850, 1.1, 640, 850], { lin: 1 }),
  S(4, 0, (t, u) => { SKYL(t); A(.16, () => fill(ell(540, 1250, 620, 120), '#2A2A44')) }, [1.12, 540, 900, 1.0, 540, 790], { soft: .4 }),
  S(4, 1, (t, u) => { SKYL(t); plate(...GB, at(t, wd(4, 'gabriel') - .2, wd(4, 'gabriel') + .2), { y: 420 }) }, [1.0, 540, 790, 1.06, 540, 780]),
  S(5, 0, (t, u) => { SKYL(t); plate(...GB, at(u, .0, .3), { y: 420 }); tag(540, 640, 'God has heard', GB[1], at(t, wd(5, 'heard') - .1, wd(5, 'heard') + .3), 68) }, [1.04, 500, 790, 1.08, 580, 790], { lin: 1, soft: .3 }),
  S(5, 1, (t, u) => { TWO(t); plate(...AM, at(t, wd(5, 'angel') - .1, wd(5, 'angel') + .3), { y: 290, z: 58 }) }, [1.02, 540, 820, 1.1, 540, 830], { soft: .3 }),
  S(6, 0, (t, u) => { TWO(t, { sk: 'pale', key: 'tw6' }); plate(...AM, at(u, .1, .5), { y: 290, z: 58 }) }, [1.12, 380, 840, 1.12, 700, 840], { lin: 1, soft: .3 }),
  S(6, 1, (t, u) => { const q = cl((t - wd(6, 'close')) / .5) * (1 - cl((t - wd(6, 'close') - 1.8) / .8)); T(5 * q * Math.sin(t * 47), 3 * q * Math.cos(t * 41), 1, 0, () => TWO(t, { sk: 'storm', key: 'tw0' })); mood('storm', [], .6); dust(t, 1080, q * .7, '200,170,150', 18, 120); tag(540, 400, 'Close the mountains?', AM[1], at(t, wd(6, 'close') - .1, wd(6, 'close') + .3), 60) }, [1.04, 540, 830, 1.14, 540, 850]),
  S(7, 0, (t, u) => { MAKKAH(t, { s: 4, sk: 'dusk' }); mood('dusk', [], .6); tag(540, 420, 'Years of pain', MK, at(t, wd(7, 'hurt') - .1, wd(7, 'hurt') + .3), 72) }, [1.04, 540, 830, 1.12, 540, 850], { soft: .3 }),
  S(7, 1, (t, u) => { TWO(t, { sk: 'dusk', key: 'tw7' }); mood('dusk', [], .5); tag(540, 400, 'One word', PR[1], at(t, wd(7, 'one') - .1, wd(7, 'one') + .3), 88) }, [1.04, 540, 830, 1.1, 540, 840]),
  S(8, 0, (t, u) => { TWO(t, { sk: 'dawn', key: 'tw8' }); mood('dawn', [], .4); plate(...PR, at(u, .1, .4), { y: 290 }); tag(540, 500, 'No', PR[1], at(t, wd(8, 'no') - .1, wd(8, 'no') + .2), 104) }, [1.06, 540, 830, 1.0, 540, 820], { soft: .5 }),
  S(8, 1, (t, u) => { LAND_(t, { s: 41, hor: 980, sk: 'dawn', far: 'rock', near: 'green', g: 'sand', gy: 1110, trees: 7, tufts: 60, key: 'ta8' }); mood('dawn', [], .3); birds(t, 260, 600, 7); tag(540, 440, 'I hope for their children', PR[1], at(t, wd(8, 'children') - .3, wd(8, 'children') + .1), 58) }, [1.04, 540, 820, 1.1, 540, 830]),
  S(9, 0, (t, u) => { MAKKAH(t, { s: 4 }); mass(t, 1280, 1470, .62, .86, 3, { s: 12 }); tag(540, 420, 'Now Muslims', PR[1], at(t, wd(9, 'muslims') - .2, wd(9, 'muslims') + .2), 80) }, [1.04, 540, 840, 1.12, 540, 850], { soft: .4 }),
  S(9, 1, (t, u) => { TAIF(t, { sk: 'dawn', key: 'ta9' }); mood('dawn', [], .3); birds(t, 300, 420, 7); tag(540, 440, 'Taif too', PR[1], at(t, wd(9, 'taif') - .1, wd(9, 'taif') + .3), 84) }, [1.04, 480, 840, 1.12, 600, 840], { lin: 1 }),
  S(10, 0, (t, u) => { TWO(t) }, [1.12, 380, 840, 1.12, 700, 840], { lin: 1, soft: .4 }),
  S(10, 1, (t, u) => { MAKKAH(t, { s: 4, sk: 'night' }); mood('night', [[180, 940, 110, .4], [480, 920, 110, .4], [820, 940, 120, .4]], .6); stars(t, 460, 90); mass(t, 1280, 1470, .62, .86, 3, { s: 14 }) }, [1.04, 540, 840, 1.12, 540, 850]),
  S(11, 0, (t, u) => { TODAY(t, { s: 37, sk: 'dusk' }) }, [1.1, 540, 830, 1.02, 540, 820], { soft: .4 }),
  S(11, 1, t => { SKYL(t, { sk: 'dawn', hor: 900, gy: 1040, near: 'green', trees: 7, tk: .7, v: 5, vk: .5, key: 'sk1' }); mood('dawn', [], .3); birds(t, 280, 560, 7) }, [1.12, 540, 840, 1.0, 540, 800], { soft: .5 })];
