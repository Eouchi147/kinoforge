// My garden will never end (Qur'an 18:32-43). Two men of long ago, without faces: the rich man and the poor friend. The name of a verse is spoken in its English meaning only.
const RI = ['The rich man', '#7A2E5E'], PO = ['The poor friend', '#5E7A44'], WHO = { '3,1': RI, '6,1': PO };
const rich = (x, y, k, t, o = {}) => man(x, y, k, { h: '#8E3E6A', i: '#F0D08A', sash: '#C9973F', tb: '#E8C27A', bd: '#2A201E', t, ...o });
const poor = (x, y, k, t, o = {}) => man(x, y, k, { h: '#8A8A6A', i: '#E3D6BC', sash: '#6E5A48', tb: '#D9CDB4', bd: '#5A4438', t, seed: 2, cape: 0, ...o });
const GATE = (t, st = 'green', o = {}) => { GARDEN(t, { s: 4, st, stream: 0, key: 'gate', ...o, f: () => { for (const [x, w] of [[-240, 500], [820, 500]]) { const p = rr(x, 830, w, 300, 10); fill(p, lin(0, 830, 0, 1130, '#E8C592', '#B98A5E')); daub(p, [x, 830, x + w, 1130], (u, v) => col('#F0D6A8', '#A8744A', .2 + .6 * v), { n: 220, len: 70, w: 18, a: .1, da: .2, seed: x + 9, al: .4, jit: .08 }); fill(rr(x, 812, w, 34, 12), '#F0D9AC') } for (const x of [236, 780]) { const p = rr(x, 640, 90, 510, 10); fill(p, lin(x, 0, x + 90, 0, '#F0D9AC', '#C99C6C', '#8E6444')); fill(rr(x - 14, 610, 118, 44, 10), '#E3B47A') } } }) };
const VIEW = (t, st, o = {}) => GARDEN(t, { s: 4, st, ...o });
const SHOTS = [
  S(0, 0, (t, u) => { VIEW(t, 'green'); rich(540, 1310, 1.2, t, { say: .7, L: [-160, -380], R: [160, -380] }); over(540, 1310, 1.24, 'A rich man', RI[1], at(u, .2, .6)) }, [1.02, 540, 830, 1.14, 540, 830]),
  S(0, 1, (t, u) => { VIEW(t, 'fallen'); dust(t, 1200, .4, '214,190,160', 10, 40) }, [1.2, 540, 880, 1.04, 540, 840], { soft: .6 }),
  S(1, 0, (t, u) => { VIEW(t, 'green'); birds(t, 260, 480) }, [1.24, 380, 900, 1.3, 700, 900], { lin: 1, soft: .4 }),
  S(1, 1, (t, u) => { VIEW(t, 'green', { s: 6 }); for (const [x, y, k] of [[150, 1310, 1.0], [330, 1345, 1.05]]) { sack(x, y, k); fruit(x, y - 170 * k) } dish(860, 1290, 110, () => fruit(860, 1290)) }, [1.02, 540, 830, 1.14, 500, 890]),
  S(2, 0, (t, u) => { GATE(t); rich(330, 1310, 1.12, t, { look: .5 }); poor(780, 1330, 1.08, t, { look: -.5 }); over(330, 1310, 1.16, RI[0], RI[1], at(u, .1, .5)); over(780, 1330, 1.12, PO[0], PO[1], at(u, .4, .8)) }, [1.02, 540, 830, 1.1, 540, 830], { soft: .4 }),
  S(2, 1, (t, u) => { GATE(t); poor(540, 1330, 1.3, t, { look: .2 }); over(540, 1330, 1.34, PO[0], PO[1], 1) }, [1.08, 540, 840, 1.16, 540, 830]),
  S(3, 0, (t, u) => { GATE(t); rich(330, 1310, 1.12, t, { look: .5, say: .7, R: [150, -380] }); poor(800, 1330, 1.08, t, { look: -.5 }); over(330, 1310, 1.16, RI[0], RI[1], 1) }, [1.12, 430, 840, 1.2, 440, 840]),
  S(3, 1, (t, u) => { VIEW(t, 'green', { s: 6 }); chest(330, 1290, 1.05, { open: 1 }); coins(620, 1320, 1.1, 50); for (const [x, k] of [[850, 1.0]]) sack(x, 1310, k); tag(300, 640, 'More money', RI[1], at(t, wd(3, 'money') - .1, wd(3, 'money') + .3), 56); tag(740, 780, 'More people', RI[1], at(t, wd(3, 'people') - .1, wd(3, 'people') + .3), 56) }, [1.04, 540, 850, 1.16, 540, 880]),
  S(4, 0, (t, u) => { VIEW(t, 'green'); rich(540, 1320, 1.3, t, { say: .8, L: [-180, -420], R: [180, -420] }); tag(540, 420, 'It will never end', RI[1], at(t, wd(4, 'never') - .1, wd(4, 'never') + .3), 66) }, [1.06, 540, 840, 1.14, 540, 830], { soft: .3 }),
  S(4, 1, (t, u) => { VIEW(t, 'green'); rich(330, 1320, 1.16, t, { say: .6, look: .4 }); poor(800, 1340, 1.12, t, { look: -.6 }); tag(540, 420, 'No Last Day', RI[1], at(t, wd(4, 'last') - .1, wd(4, 'last') + .3), 66) }, [1.04, 560, 840, 1.12, 580, 840]),
  S(5, 0, (t, u) => { GATE(t); poor(360, 1330, 1.16, t, { say: .7, look: .5, R: [150, -400] }); rich(810, 1310, 1.12, t, { look: -.4 }); over(360, 1330, 1.2, PO[0], PO[1], at(u, .1, .5)); }, [1.04, 520, 840, 1.12, 480, 840], { soft: .3 }),
  S(5, 1, (t, u) => { GATE(t); poor(360, 1330, 1.16, t, { say: .7, look: .5, R: [150, -400] }); rich(810, 1310, 1.12, t, { look: -.4 }); tag(540, 440, 'God made you from dust', PO[1], at(u, .1, .5), 60) }, [1.14, 480, 840, 1.2, 560, 840]),
  S(6, 0, (t, u) => { GATE(t) }, [1.04, 540, 830, 1.2, 540, 850], { soft: .4 }),
  S(6, 1, (t, u) => { GATE(t); tag(540, 380, 'This is what God wanted', PO[1], at(u, .1, .5), 58); tag(540, 510, 'No power except with God', PO[1], at(t, wd(6, 'power') - .1, wd(6, 'power') + .3), 58) }, [1.2, 540, 850, 1.26, 540, 840]),
  S(7, 0, (t, u) => { GATE(t, 'fallen', { sk: 'dawn' }); rich(540 - 20 * u, 1330 - 40 * u, 1.0 - .06 * u, t, { walk: t * 1.5 }); mood('dawn', [], .5) }, [1.04, 540, 840, 1.14, 540, 840], { soft: .4 }),
  S(7, 1, (t, u) => { VIEW(t, 'fallen'); for (const [x, y, s_] of [[230, 1190, 1], [430, 1250, 4], [790, 1200, 7], [900, 1270, 2]]) grapes(x, y, .7, s_, '#5E4A3E') }, [1.2, 420, 900, 1.26, 640, 900], { lin: 1 }),
  S(8, 0, (t, u) => { VIEW(t, 'fallen'); const q = Math.sin(u * 2.4); rich(540, 1320, 1.3, t, { L: [-120 - 14 * q, -330 + 20 * q], R: [120 + 14 * q, -330 - 20 * q] }); over(540, 1320, 1.34, RI[0], RI[1], at(u, .1, .5)); tag(540, 820, '', RI[1], 0) }, [1.06, 540, 840, 1.18, 540, 850], { soft: .3 }),
  S(8, 1, (t, u) => { VIEW(t, 'fallen', { s: 6 }); chest(540, 1300, 1.3, { open: 1, f: () => {} }); tag(540, 620, 'All the money he had spent', RI[1], at(u, .3, .7), 54) }, [1.06, 540, 860, 1.24, 540, 900]),
  S(9, 0, (t, u) => { VIEW(t, 'fallen', { s: 8 }); rich(540, 1300, .82, t, {}) }, [1.2, 540, 880, 1.0, 540, 820], { soft: .3 }),
  S(9, 1, (t, u) => { VIEW(t, 'fallen', { sk: 'dusk' }); rich(540, 1320, 1.24, t, { say: .5, L: [-60, -330], R: [60, -330] }); mood('dusk', [], .6) }, [1.06, 540, 840, 1.16, 540, 840]),
  S(10, 0, (t, u) => { VIEW(t, 'green'); tag(540, 440, 'A gift from God', PO[1], at(u, .1, .5), 72) }, [1.04, 540, 830, 1.14, 540, 830], { soft: .5 }),
  S(10, 1, (t, u) => { GATE(t, 'fallen'); poor(540, 1330, 1.16, t, {}); over(540, 1330, 1.2, PO[0], PO[1], at(u, .1, .5)) }, [1.04, 540, 840, 1.12, 540, 830]),
  S(11, 0, t => TODAY(t, { s: 9 }), undefined, { soft: .5 }),
  S(11, 1, (t, u) => { TODAY(t, { s: 9 }); tag(540, 380, 'This is what God wanted.', PO[1], at(u, .1, .5), 56); tag(540, 505, 'No power except with God.', PO[1], at(t, wd(11, 'power') - .1, wd(11, 'power') + .3), 56) }, [1.13, 540, 800, 1.2, 540, 790])];
