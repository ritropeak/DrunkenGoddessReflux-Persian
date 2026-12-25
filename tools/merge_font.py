#!/usr/bin/env python3
"""Merge a few missing glyphs (box-drawing squares, geometric shapes, Roman
numerals Ⅰ–Ⅴ) from a donor TTF into Vazirmatn, so one font can render every
character used by the Persian translation of Drunken Goddess Reflux.

Why: Vazirmatn covers Arabic/Persian + Latin, but not U+25A0 ■, U+2588 █,
U+25CF ● or U+2160..U+2164 Ⅰ–Ⅴ, which the game text uses (censored goddess
name, soul names). Both fonts are 2048 upem, so no scaling is needed.

Usage:
  python merge_font.py --base Vazirmatn-Regular.ttf --donor DejaVuSans.ttf \
      --out Vazirmatn-DGR.ttf
"""
import argparse
from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen

EXTRA = ("\u25A0\u2588\u25CF"          # ■ █ ●  (censored name / gauge)
         "\u2160\u2161\u2162\u2163\u2164"  # Ⅰ Ⅱ Ⅲ Ⅳ Ⅴ  (soul names)
         "\u0420\u0443\u0441\u043A\u0438\u0439")  # Русский (language menu)


def merge(base_path, donor_path, out_path, chars=EXTRA):
    base = TTFont(base_path)
    donor = TTFont(donor_path)
    base_cmap = base.getBestCmap()
    donor_cmap = donor.getBestCmap()
    donor_set = donor.getGlyphSet()
    base_glyf = base["glyf"]
    base_hmtx = base["hmtx"].metrics
    added = []

    for ch in chars:
        cp = ord(ch)
        if cp in base_cmap:
            continue
        if cp not in donor_cmap:
            print(f"skip U+{cp:04X}: not in donor")
            continue
        dname = donor_cmap[cp]
        pen = TTGlyphPen(donor_set)
        donor_set[dname].draw(pen)
        glyph = pen.glyph()
        newname = f"uni{cp:04X}"
        while newname in base.getGlyphOrder():
            newname += "_"
        base_glyf[newname] = glyph
        base_hmtx[newname] = donor["hmtx"].metrics[dname]
        for table in base["cmap"].tables:
            if table.isUnicode():
                table.cmap[cp] = newname
        added.append((ch, cp, dname, newname))

    # advance widths / glyph count are recomputed on compile
    base.setGlyphOrder(base_glyf.glyphOrder)
    base["maxp"].numGlyphs = len(base.getGlyphOrder())
    base.save(out_path)
    for ch, cp, dname, newname in added:
        print(f"added U+{cp:04X} {ch}  <- {donor_path.split('/')[-1]}:{dname} as {newname}")
    return added


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", required=True)
    ap.add_argument("--donor", required=True)
    ap.add_argument("--out", required=True)
    ns = ap.parse_args()
    merge(ns.base, ns.donor, ns.out)
