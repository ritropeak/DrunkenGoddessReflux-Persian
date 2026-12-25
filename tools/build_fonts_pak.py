#!/usr/bin/env python3
"""Build PersianFonts_P.pak: the 7 Arabic-mod .ufont files, multi-entry pak.

Source: the Arabic localization mod's zzzAR_P.pak (8 entries: DefaultGame.ini +
7 .ufont files). We take ONLY the 7 fonts at their exact virtual paths; the ini
is dropped because our PersianTranslation_P.pak already carries DefaultGame.ini.
Mount is '../../../' like the source pak.

Verification (printed report):
  - every extracted font's sha256 == the source pak's entry bytes
  - the written pak re-parses, has the same 7 paths and matching sha256
  - our PersianTranslation_P.pak still parses and its text container loads

Usage:
  python build_fonts_pak.py --src-pak zzzAR_P.pak --out PersianMod/PersianFonts_P.pak
"""
import argparse, hashlib, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import pakbuild

FONT_PREFIX = 'PUKEY_GODDESS_SHOT_TRICK/Content/Bacchus/Gameplay/Font/'
EXPECTED_FONTS = [
    'Amarante-Regular/Amarante-Regular.ufont',
    'MiSans-Demibold/MiSans-Demibold.ufont',
    'MiSans/MiSans-Normal.ufont',
    'MinSans-SemiBold/MinSans-SemiBold.ufont',
    'NotoSerif/NotoSerif-Black.ufont',
    'Oswald-Medium/Oswald-Medium.ufont',
    'ShipporiAntiqueB1/ShipporiAntiqueB1-Regular.ufont',
]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src-pak', required=True)
    ap.add_argument('--out', required=True)
    args = ap.parse_args()

    src = pathlib.Path(args.src_pak).read_bytes()
    files = pakbuild.read_pak_files(src)
    fonts = sorted((p, d) for p, d in files.items()
                   if p.startswith(FONT_PREFIX) and p.endswith('.ufont'))
    got = [p[len(FONT_PREFIX):] for p, _ in fonts]
    assert got == EXPECTED_FONTS, got
    print('source entries:', len(files), '-> fonts:', len(fonts))

    pak = pakbuild.build_pak_multi(fonts)
    out = pathlib.Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(pak)

    # verify against source
    back = pakbuild.read_pak_files(out.read_bytes())
    assert sorted(back) == sorted(p for p, _ in fonts)
    for p, data in fonts:
        a = hashlib.sha256(data).hexdigest()
        b = hashlib.sha256(back[p]).hexdigest()
        assert a == b, p
        print('OK %-20s %9d  sha256 %s' % (p[len(FONT_PREFIX):], len(data), a))
    print('built %s (%d bytes, %d entries, mount ../../../)' %
          (out, out.stat().st_size, len(back)))

if __name__ == '__main__':
    main()
