// c_end.js: choreography for B7 (the town map: find, reach, one system, menu online, pickup orders sent to your
// phone, a chat that answers questions day and night) and the lockup sheet on "busier.ca".
import { clamp, lerp, put } from './paper.js';
import { TW } from './set_shop.js';

export function chorTown(C) {
  const { S, B, SETS, ramp, settle, pop, tCa } = C;
  const H = SETS.Tw.h, b7 = B(7);
  const tFind = S('find', 7), tReach = S('reach', 7), tSys = S('system', 7), tOne = S('one', 7), tMenu = S('menu', 7), tPick = S('pickup', 7), tSent = S('sent', 7), tPhone = S('phone', 7),
    tChat = S('chat', 7), tAns = S('answers', 7), tQs = S('questions', 7), tDay = S('day', 7), tNight = S('night', 7);
  const pinL = tFind + 0.04, walk0 = tReach + 0.25, walk1 = tReach + 1.0, slipL = tSent;
  let scrKey = '', bubKey = '';
  function update(t, tp) {
    const f2 = Math.floor(tp * 30);
    // the pizzeria and the customer pop up as the map opens
    pop(H.shop, ramp(t, b7 + 0.3, b7 + 0.7, 'b'));
    const cu = ramp(t, b7 + 0.6, b7 + 0.95, 'b');
    // the customer walks the path on "reach" (a little bob per step), and waits by the door
    const wu = ramp(tp, walk0, walk1, 'io'), p = wu > 0 ? H.pathAt(wu * 0.96) : [TW.cust[0], TW.cust[1]];
    H.cust.position.set(wu > 0 ? p[0] - 0 : TW.cust[0], -((wu > 0 ? p[1] + 10 : TW.cust[1]) - 8 * Math.abs(Math.sin(wu * Math.PI * 7))), 7);
    pop(H.cust, cu * (1 + 0.03 * Math.sin(t * 3))); H.cust.rotation.z = 0.06 * Math.sin(wu * Math.PI * 7);
    // "find": the pin drops onto the roof, a ripple spreads on the map
    const pd = ramp(tp, pinL - 0.3, pinL, 'i');
    put(H.pin, TW.shop[0], lerp(TW.shop[1] - 860, TW.shop[1] - 300, pd) - settle(tp, pinL, 12, 20, 6), 0.02 * Math.sin(t * 1.4), 12, 1, 1 - 0.12 * settle(tp, pinL, 1, 30, 9)); H.pin.visible = tp > pinL - 0.3;
    const rp = (t - pinL) % 1.4, ru = t > pinL ? rp / 1.4 : 0;
    H.ripple.visible = t > pinL; H.ripple.scale.set(0.6 + 1.2 * ru, 0.6 + 1.2 * ru, 1); H.ripple.material.opacity = 0.7 * (1 - ru);
    // "reach": the dashed path runs from the customer to the door
    const pu = ramp(tp, tReach - 0.1, tReach + 0.45, 'io'); H.path.forEach((m) => { m.visible = pu > m.userData.u; });
    // "one system": the ribbon runs down from the shop and out to the three stations, the stations pop up
    const rb = ramp(t, tOne - 0.05, tSys + 0.25, 'io');
    H.ribbon.forEach((m, k) => { const u = clamp(rb * 3 - [0, 1, 2, 2, 2][k]); if (m.userData.v) m.scale.set(1, Math.max(0.001, u), 1); else m.scale.set(Math.max(0.001, u), 1, 1); m.visible = u > 0.01; if (k === 1) { const half = Math.max(0.001, u); m.scale.set(half, 1, 1); } });
    H.st.forEach((g, k) => pop(g, ramp(t, tSys - 0.05 + k * 0.08, tSys + 0.3 + k * 0.08, 'b')));
    // menu online
    pop(H.cont[0], ramp(t, tMenu - 0.18, tMenu + 0.16, 'b'));
    // pickup orders sent to your phone: the phone pops up, the slip flies from the shop door into it, lands, a tick on "phone"
    pop(H.cont[1], ramp(t, tPick - 0.2, tPick + 0.14, 'b'));
    const su = ramp(tp, tPick + 0.1, slipL, 'io');
    const a = [TW.shop[0] + 87, TW.shop[1] - 90], b = [TW.st[1][0], TW.st[1][1] - 160];
    put(H.slip, lerp(a[0], b[0], su), lerp(a[1], b[1], su) - 160 * Math.sin(su * Math.PI), 0.6 * Math.sin(su * Math.PI), 14, lerp(0.6, 0.8, su), lerp(0.6, 0.8, su)); H.slip.visible = su > 0 && su < 1;
    const mode = tp >= tPhone ? 2 : tp >= slipL ? 1 : 0, mu = ramp(tp, slipL, slipL + 0.2);
    const key = mode + ':' + Math.round(mu * 6); if (key !== scrKey) { H.screen2.userData.redraw({ mode, u: mu }); scrKey = key; }
    H.cont[1].rotation.z = tp > tPhone && tp < tPhone + 0.45 ? 0.03 * Math.sin(tp * 80) : 0;
    // chat: the question pops, the answer types on "answers" and fills on "questions"; the disc turns sun to moon
    pop(H.cont[2], ramp(t, tChat - 0.2, tChat + 0.14, 'b'));
    const qa = ramp(tp, tChat - 0.1, tChat + 0.2, 'b'); H.qBg.scale.set(qa, qa, 1); H.qBg.visible = qa > 0.01;
    const aa = ramp(tp, tAns - 0.15, tAns + 0.15, 'b'); H.aBg.scale.set(aa, aa, 1); H.aBg.visible = aa > 0.01;
    const bm = tp >= tQs - 0.05 ? 2 : tp >= tAns ? 1 : 0, bk = bm + ':' + (bm === 1 ? f2 : 0);
    if (bk !== bubKey) { H.aB.userData.redraw({ mode: bm, f: f2 }); bubKey = bk; }
    const fl = ramp(tp, tNight - 0.15, tNight + 0.2, 'io'), sx = Math.cos(fl * Math.PI), pulse = 1 + 0.12 * Math.sin(clamp((tp - tDay) / 0.4) * Math.PI);
    H.disc.scale.set(1.5 * Math.max(0.02, Math.abs(sx)) * pulse, 1.5 * pulse, 1); H.sun.visible = sx >= 0; H.moon.visible = sx < 0; H.sun.rotation.z = -t * 0.4;
    // life: the tags breathe a little
    for (const tg of [H.tagMenu, H.tagPick, H.tagChat]) tg.rotation.z = 0.015 * Math.sin(t * 1.3 + tg.id);
  }
  return { update, light: (t, L) => { } };
}

export function chorLock(C) {
  const { SETS, ramp, tCa } = C;
  const H = SETS.Lk.h;
  function update(t, tp) {
    const u = ramp(t, tCa - 0.05, tCa + 0.5, 'b');
    H.ring.rotation.z = -(0.3 + 0.3 * Math.sin(t * 0.8)); H.ring.position.y = -(TW.lock[1] + 330 + 4 * Math.sin(t * 1.4));
    H.pz.rotation.z = -(0.2 * Math.sin(t * 0.6 + 1)); H.pz.position.y = -(TW.lock[1] + 330 + 4 * Math.sin(t * 1.2 + 1));
    const s = 0.9 + 0.1 * u; H.card.scale.set(s, s, 1);
  }
  return { update, light: (t, L) => { } };
}
