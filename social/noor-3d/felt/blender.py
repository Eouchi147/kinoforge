"""Little Lantern (20 films): one toy world of felt. The tools and the light: kit.py; the puppets: kin.py; the places of each film: one file per film (row of twenty numbers each). Nobody of the stories is ever a puppet: only animals, things, and today's rabbit family.
A shot: V(number, place, (camera, looks at) at the start, the same at the end, lens, stop, focus, step, secs, f). A place: @stage def name(b, K) returns its things and base(t), which puts everybody back where they belong. f(T, t, u, L) then moves the puppets of this shot: t seconds, u from 0 to 1, L the length of the shot (t jumps by the step of the shot, as in real stop motion; the camera glides).
STEP is written by ../ways/steps.py felt from the step= of the shots."""
import importlib.util, math, os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, '..'); sys.path[:0] = [H, D]
_q = importlib.util.spec_from_file_location('felt_custom', D + '/custom/blender.py'); CU = importlib.util.module_from_spec(_q); _q.loader.exec_module(CU)
from kit import *; from kin import *
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, '..'); mix, ease, out = CU.mix, CU.ease, CU.out
SETTINGS = dict(samples=14, look='AgX - Medium High Contrast', exposure=.25, max_bounces=4, clamp_indirect=4)
HOLD = True  # between two key pictures the puppets keep still: the frame comes from the first key alone (film.py)
LEN = 0  # seconds of the shot in the film, set by film.py; without it the shot's own secs
DOWN = {105: .10, 106: .11, 119: .05, 120: .12, 331: .13, 332: .16, 344: .17, 205: .10, 211: .12, 216: .12, 217: .12, 218: .12, 219: .08, 404: .03, 406: .13, 408: .13, 412: .10, 416: .15, 494: .03, 617: .05, 619: .04, 622: .03, 623: .04,
        644: .07, 645: .07, 646: .11, 647: .15, 466: .02, 467: (.15, 1.28), 470: (.19, 1.8), 471: .03, 472: (.19, 1.8), 473: (.14, 1.28), 474: .02, 752: (.15, 1.15), 763: (.13, 1.1), 766: .14, 773: .08, 733: (.15, 1.15), 740: .09, 741: .18, 742: (.18, 1.3), 744: .09, 735: .08, 599: .1, 713: .04, 641: .12, 629: .17, 689: .04,
        804: .07, 805: .11, 315: .12, 316: .08, 612: .06}  # shots whose things stood too near the words: the camera looks up a little more, by this part of the picture's height (and stands this much further back)
WORDS = .275  # the words have the upper part of the picture for themselves: what hangs in the sky stays below this line
STEP = {1: 3, 2: 3, 3: 3, 4: 3, 5: 3, 6: 3, 7: 3, 8: 3, 11: 3, 12: 3, 13: 3, 14: 3, 16: 3, 17: 3, 18: 3, 100: 3, 101: 2, 102: 2, 103: 3, 104: 3, 105: 2, 106: 2, 107: 3, 108: 3, 109: 3, 110: 2, 111: 3, 112: 3, 113: 3, 114: 3, 115: 3, 116: 3, 117: 3, 118: 3, 119: 2, 120: 2, 200: 3, 201: 3, 202: 3, 203: 3, 204: 3, 205: 3, 206: 3, 207: 2, 208: 2, 209: 2, 210: 2, 211: 2, 212: 3, 213: 2, 214: 2, 215: 3, 216: 2, 217: 2, 218: 2, 219: 3, 220: 3, 221: 2, 222: 3, 223: 3, 224: 3, 225: 3, 300: 2, 301: 3, 302: 2, 303: 2, 304: 2, 305: 3, 306: 3, 307: 2, 308: 3, 309: 3, 310: 3, 311: 2, 312: 2, 313: 3, 314: 3, 315: 3, 316: 3, 317: 3, 318: 3, 319: 3, 330: 3, 331: 3, 332: 3, 333: 3, 334: 3, 335: 3, 336: 3, 337: 2, 338: 3, 339: 2, 340: 3, 341: 3, 342: 3, 343: 2, 344: 3, 345: 3, 346: 3, 400: 2, 401: 3, 402: 3, 403: 3, 404: 2, 405: 3, 406: 2, 407: 3, 408: 2, 409: 3, 410: 3, 411: 2, 412: 3, 413: 3, 414: 3, 415: 3, 416: 2, 417: 2, 430: 3, 431: 2, 432: 3, 433: 3, 434: 3, 435: 2, 436: 2, 437: 3, 438: 2, 439: 3, 440: 2, 441: 2, 442: 2, 443: 3, 444: 3, 445: 2, 446: 2, 460: 3, 461: 3, 462: 2, 463: 2, 464: 3, 465: 3, 466: 3, 467: 3, 468: 3, 469: 3, 470: 3, 471: 2, 472: 3, 473: 3, 474: 3, 475: 3, 476: 2, 480: 2, 481: 2, 482: 2, 483: 3, 484: 3, 485: 3, 486: 2, 487: 3, 488: 3, 489: 3, 490: 3, 491: 3, 493: 2, 494: 3, 495: 2, 510: 3, 511: 3, 512: 3, 513: 3, 514: 2, 515: 3, 516: 3, 517: 2, 518: 2, 519: 2, 520: 2, 521: 3, 522: 3, 523: 3, 524: 2, 525: 3, 526: 3, 530: 2, 531: 2, 532: 2, 533: 3, 534: 2, 535: 2, 536: 2, 537: 2, 538: 3, 539: 2, 540: 2, 541: 3, 542: 3, 543: 3, 544: 3, 545: 6, 546: 3, 550: 3, 551: 2, 552: 3, 553: 3, 554: 2, 555: 2, 556: 3, 557: 3, 558: 3, 559: 2, 560: 3, 561: 2, 562: 2, 570: 2, 571: 3, 572: 3, 573: 3, 574: 3, 575: 3, 576: 2, 577: 3, 578: 3, 579: 2, 580: 2, 581: 3, 582: 2, 583: 3, 584: 3, 585: 2, 586: 2, 587: 3, 590: 3, 591: 3, 592: 2, 593: 3, 594: 2, 595: 3, 596: 3, 597: 2, 598: 2, 599: 2, 600: 3, 601: 3, 602: 2, 603: 2, 604: 2, 605: 2, 606: 2, 607: 3, 608: 3, 609: 3, 610: 3, 611: 2, 612: 2, 615: 2, 616: 2, 617: 3, 618: 3, 619: 3, 620: 3, 621: 3, 622: 2, 623: 3, 624: 2, 625: 3, 626: 3, 627: 3, 628: 3, 629: 3, 630: 3, 631: 2, 632: 3, 633: 2, 634: 2, 635: 2, 640: 2, 641: 3, 642: 3, 643: 3, 644: 2, 645: 2, 646: 2, 647: 2, 648: 2, 649: 3, 650: 2, 651: 2, 652: 2, 653: 3, 654: 3, 655: 2, 656: 3, 657: 2, 658: 2, 659: 2, 660: 2, 661: 2, 662: 3, 663: 2, 665: 2, 666: 2, 667: 2, 668: 2, 669: 2, 670: 2, 671: 2, 672: 2, 673: 2, 674: 3, 675: 2, 676: 2, 677: 2, 678: 2, 679: 2, 680: 2, 681: 2, 682: 2, 683: 3, 684: 3, 685: 2, 686: 2, 687: 3, 688: 2, 689: 2, 695: 3, 696: 2, 697: 3, 698: 2, 699: 2, 700: 2, 701: 2, 702: 2, 703: 2, 704: 2, 705: 3, 706: 2, 707: 2, 708: 3, 709: 2, 710: 2, 711: 2, 712: 2, 713: 2, 714: 3, 715: 2, 716: 2, 717: 2, 718: 2, 725: 3, 726: 2, 727: 2, 728: 2, 729: 3, 730: 2, 731: 2, 732: 3, 733: 3, 734: 2, 735: 2, 736: 2, 737: 2, 738: 2, 739: 2, 740: 2, 741: 2, 742: 2, 743: 3, 744: 3, 745: 2, 746: 2, 750: 3, 751: 3, 752: 2, 753: 3, 754: 2, 755: 3, 756: 2, 757: 3, 758: 2, 759: 2, 760: 2, 761: 2, 762: 3, 763: 2, 764: 2, 765: 2, 766: 2, 767: 2, 768: 2, 769: 2, 770: 2, 771: 3, 772: 3, 773: 3, 774: 2, 775: 3, 776: 2, 777: 3, 780: 2, 781: 3, 782: 3, 783: 3, 784: 3, 785: 3, 786: 3, 787: 3, 788: 3, 789: 3, 790: 3, 791: 2, 792: 2, 793: 3, 794: 6, 795: 2, 796: 2, 797: 3, 798: 2, 799: 2, 800: 2, 801: 2, 802: 3, 803: 3, 804: 2, 805: 2, 806: 3}
SHOTS, STAGES, STEPS = {}, {}, {}
def stage(f): assert f.__name__ not in STAGES, f.__name__; STAGES[f.__name__] = f; return f
def V(n, stage, a, b, lens=(45, 47), stop=5., ex=0., focus=None, step=3, secs=4., **k): SHOTS[n] = dict(stage=stage, a=a, b=b, lens=lens, stop=stop, ex=ex, focus=focus, secs=secs, k=k); STEPS[n] = step
def seq(u, *a):
    """seq(u, (from, value), ...): the value that holds at u"""
    v = a[0][1]
    for q, x in a:
        if u >= q: v = x
    return v
FILMS = ['cast', 'anger', 'ark', 'basket', 'camel', 'cat', 'dog', 'hands', 'hoopoe', 'kisses', 'long', 'moon', 'nughayr', 'race', 'seed', 'share', 'sleep', 'spring', 'stars', 'truth', 'whale']
for _f in FILMS:
    if os.path.exists(f'{H}/{_f}.py'): exec(compile(open(f'{H}/{_f}.py').read(), f'{H}/{_f}.py', 'exec'), dict(globals()))  # each film has its own helpers
EACH, DURATION = 4., 4. * (max(SHOTS) + 1); CU.SHOTS, CU.STAGES = SHOTS, STAGES; build = CU.build
def way(n, u):
    """where the camera stands, what it looks at and through which lens, at the moment u (0 to 1) of shot n"""
    s = SHOTS[n]; e = u * u * (3 - 2 * u) * .4 + u * .6; p, q = [np.array([mix(x, y, e) for x, y in zip(*w)], float) for w in zip(s['a'], s['b'])]; lens = mix(*s['lens'], e); d = DOWN.get(n, 0); d, k = d if isinstance(d, tuple) else (d, 1.)
    p = q + (p - q) * k; q[2] += d * np.linalg.norm(q - p) * 64 / lens; return p, q, lens
def seen(P, p, q, lens):
    """where points of the world stand in the picture: x and y from 0 (left, top) to 1, and how far away"""
    f = (q - p) / np.linalg.norm(q - p); r = np.cross(f, (0, 0, 1.)); r /= np.linalg.norm(r); up = np.cross(r, f); v = np.atleast_2d(P) - p; d = v @ f; k = lens / 64 / np.where(np.abs(d) < 1e-3, 1e-3, d); return .5 + (v @ r) * k * 16 / 9, .5 - (v @ up) * k, d  # 36 mm of film are the width, 64 the height
def clear(S, B, n):
    """The sky behind the words stays empty: clouds, the sun and the moon hang lower, stars that would stand between the letters are taken away for this shot."""
    W = SHOTS[n]['k'].get('words', WORDS); lo, W = W if isinstance(W, tuple) else (0., W); C = [way(n, u) for u in (0, .33, .67, 1)]; box = [lambda x, y, d: (d > 0) & (x > -.03) & (x < 1.03) & (y > -.02) & (y < W)]
    hang = [(e, .85, i) for i, (e, x) in enumerate(getattr(B, 'cl', []))] + ([(B.sunp, 2.0, 0)] if hasattr(B, 'sunp') else []) + [(e, R, 0) for e, R in getattr(B, 'moons', [])]
    for e, R, i in hang:
        l = np.array(e.matrix_world.translation if e.parent else e.location); low = []
        for p, q, lens in C:
            x, y, d = [float(v[0]) for v in seen(l, p, q, lens)]
            if d < .5 or not -.35 < x < 1.35 or y < -.05 or y > 1: continue
            f = (q - p) / np.linalg.norm(q - p); r = np.cross(f, (0, 0, 1.)); r /= np.linalg.norm(r); up = np.cross(r, f); k = (.5 - W - .065 * (i * .618 % 1)) * 64 / lens; a, b = l - p, up - k * f; low.append((-(a[0] * b[0] + a[1] * b[1]) / b[2]) + p[2] - R)
        if low and min(low) < l[2]: e.location.z = min(low)
    if getattr(B, 'st', None) and S.get('skyn') != (n, id(B)):
        S['skyn'] = (n, id(B)); B.hid = [e for e, z, d, p in B.st if any(box[0](*[float(v[0]) for v in seen(np.array(e.location), *c)]) for c in C)]
        for o, P, V in getattr(B, 'tiny', []):
            m = np.any([box[0](*seen(P, *c)) for c in C], 0); X = V.copy(); X[np.repeat(m, len(V) // len(P))] = (0, 0, -90); o.data.vertices.foreach_set('co', X.reshape(-1)); o.data.update()
    [show_(e, False) for e in B.hid]
    for o in getattr(B, 'fall', ()):  # rain comes out of the cloud, not from above it
        k = float(np.clip((seen(np.array(o.location), *C[1])[1][0] - W - .05) / .04, .001, 1)); o.scale = (1.6 * k,) * 3
    for o, y0, back in getattr(B, 'fold', ()):  # steps in a wall slide back into it before they come to the words
        y = seen(np.array((o.location.x, y0, o.location.z)), *way(n, S['u']))[1][0]; o.location.y = y0 + back * (1 - ease(.01, .07, float(max(lo - y, y - W))))
def shot(S, n, u):
    s = SHOTS[n]; T = CU.place(S, s['stage']); K = T['K']; B = T.get('S'); S['u'] = u; S['b'].context.scene.view_settings.exposure = SETTINGS['exposure'] + s['ex']; L = LEN or s['secs']; q = STEPS[n] / 24; t = math.floor(u * L / q + 1e-4) * q if STEPS[n] < 12 else u * L; u_ = min(1., t / L)
    if B is not None:  # everything in the sky goes back to where it was hung before this shot touches it
        if not hasattr(B, 'sky0'): B.sky0 = [(e, e.location.z) for e in [c[0] for c in getattr(B, 'cl', [])] + ([B.sunp] if hasattr(B, 'sunp') else []) + [m[0] for m in getattr(B, 'moons', [])]]; B.hid = []
        for e, z in B.sky0: e.location.z = z
        [show_(e, True) for e in B.hid]
    T.get('base') and T['base'](t); f = s['k'].get('f'); f and f(T, t, u_, L); p, q, lens = way(n, u); B is not None and clear(S, B, n)
    c = T['cam'].data; K.look(T['cam'], tuple(p), tuple(q), lens=lens); fo = s['focus']; c.dof.use_dof = s['stop'] > 0; c.dof.aperture_fstop = s['stop'] or 8; c.dof.focus_distance = float(np.linalg.norm((np.array(fo) if fo else q) - p))
def frame(bpy, ctx, S, i, t): n = int(t / EACH); shot(S, n, (t - n * EACH) / EACH)
