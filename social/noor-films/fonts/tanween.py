"""Amiri Quran, taught to read Tanzil's way of writing the open tanween. Tanzil (the text of every verse here) writes it as tanween + a small meem;
in the mushaf's own form it is one sign, and the small meem stays only where it is read (iqlab, with a single vowel). Without this the font draws a meem that does not belong there.
tanween.py <font file> ... changes the files in place (Amiri is under the SIL Open Font License, no reserved name). Run once; a font that has it is left alone."""
import sys
from fontTools.ttLib import TTFont, newTable
from fontTools.ttLib.tables import otTables as ot
import fontTools.merge.layout  # gives the tables their mapLookups
FAT, DAM, KAS, HIGH, LOW = 'uni064B', 'uni064C', 'uni064D', 'uni06E2', 'uni06ED'; OPEN = {(FAT, LOW): 'uni08F0', (DAM, LOW): 'uni08F1', (KAS, HIGH): 'uni08F2'}
def lookup(kind, *subs): l = ot.Lookup(); l.LookupType, l.LookupFlag, l.SubTable, l.SubTableCount = kind, 0, list(subs), len(subs); return l
def cover(f, glyphs): c = ot.Coverage(); c.glyphs = sorted(glyphs, key=f.getGlyphID); return c
def chain(f, first, after, to):
    c = ot.ChainContextSubst(); c.Format = 3; c.BacktrackCoverage, c.BacktrackGlyphCount = [], 0; c.InputCoverage, c.InputGlyphCount = [cover(f, first)], 1; c.LookAheadCoverage, c.LookAheadGlyphCount = [cover(f, after)], 1
    r = ot.SubstLookupRecord(); r.SequenceIndex, r.LookupListIndex = 0, to; c.SubstLookupRecord, c.SubstCount = [r], 1; return c
for p in sys.argv[1:]:
    f = TTFont(p); g = f['GSUB'].table; L = g.LookupList
    if any(l.LookupType == 4 and any(FAT in s.ligatures and any(x.LigGlyph == 'uni08F0' for x in s.ligatures[FAT]) for s in l.SubTable if hasattr(s, 'ligatures')) for l in L.Lookup): print(p, 'has it'); continue
    m = {i: i + 3 for i in range(len(L.Lookup))}; g.FeatureList.mapLookups(m); L.mapLookups(m)
    one = ot.SingleSubst(); one.mapping = {FAT: 'uni064E', DAM: 'uni064F', KAS: 'uni0650'}; lig = ot.LigatureSubst(); lig.ligatures = {}
    for (a, b), o in OPEN.items(): x = ot.Ligature(); x.LigGlyph, x.Component, x.CompCount = o, [b], 2; lig.ligatures[a] = [x]
    L.Lookup[:0] = [lookup(1, one), lookup(6, chain(f, [FAT, DAM], [HIGH], 0), chain(f, [KAS], [LOW], 0)), lookup(4, lig)]; L.LookupCount = len(L.Lookup); n = 0
    for r in g.FeatureList.FeatureRecord:
        if r.FeatureTag == 'ccmp': r.Feature.LookupListIndex = [1, 2] + r.Feature.LookupListIndex; r.Feature.LookupCount = len(r.Feature.LookupListIndex); n += 1
    f.save(p); print(p, n, 'ccmp', len(L.Lookup), 'lookups')
