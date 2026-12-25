#!/usr/bin/env python3
"""Rebuild the Persian text mod (zzzFA_P.utoc/.ucas) from an existing build + an
updated translations/fa.csv, without needing the Arabic/Ukrainian source mods.

Why: the full build (tools/build_fa_package.py) starts from the Arabic mod's 1.0.0
tables and the Ukrainian mod's container layout. Once zzzFA_P.* exists, every later
translation pass (v1.1 cool pass and on) only changes column 15 (fa) of the same 17
tables, so the container can be rebuilt in place:

  - read zzzFA_P.utoc/.ucas (the current build; its layout is the one the game loads)
  - for each DA_LocalizeTextData_*.uasset: column 15 = translations/fa.csv (key -> fa),
    SYS_05BTN_LNG_150 = «فارسی» in all 16 columns, columns 0..14 untouched
  - write the 17 chunks back with the same ids / dir index / block layout

Verified in the script: 1445/1445 keys, fa column equals csv, other 15 columns
byte-equal to the source package, language code of column 15 is 'fa'.

Usage:
  python tools/patch_fa_text.py --src-dir PersianMod --csv translations/fa.csv --out-dir out
"""
import argparse, csv, hashlib, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build_persian_mod as bpm

LANG_INDEX = 15
CULTURE = 'fa'
LANG_NAME_KEY = 'SYS_05BTN_LNG_150'
LANG_NAME = 'فارسی'


def read_container(utoc_path, ucas_path):
    toc = bpm.parse_utoc(utoc_path)
    ucas = pathlib.Path(ucas_path).read_bytes()
    di = bpm.parse_dir_index(toc['di'])
    chunks = bpm.read_chunks(toc, ucas)
    names = {idx: path.split('/')[-1] for idx, path in di.items()}
    return toc, di, chunks, names


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src-dir', required=True)
    ap.add_argument('--csv', required=True)
    ap.add_argument('--out-dir', required=True)
    ap.add_argument('--name', default='zzzFA_P')
    args = ap.parse_args()

    tr = {}
    for r in csv.DictReader(open(args.csv, encoding='utf-8-sig')):
        k = r['key'].strip()
        assert k not in tr, 'dup key ' + k
        tr[k] = r['fa']
    print('translations in csv:', len(tr))

    src = pathlib.Path(args.src_dir)
    toc, di, chunks, names = read_container(src / (args.name + '.utoc'), src / (args.name + '.ucas'))
    assert len(set(range(len(chunks))) - set(di)) == 1, 'unexpected chunk layout'

    new_chunks = [None] * len(chunks)
    used = set()
    tables = []
    for idx in range(len(chunks)):
        if idx not in di:
            new_chunks[idx] = chunks[idx]  # container header chunk
            continue
        pkg = bpm.parse_uasset(chunks[idx])
        assert len(pkg['langs']) == 16 and pkg['langs'][LANG_INDEX].lower() == CULTURE, pkg['langs']
        assert bpm.build_uasset(pkg, pkg['entries']) == chunks[idx], 'rebuild-unchanged check failed'
        new_entries = []
        for key, vals in pkg['entries']:
            assert len(vals) == 16
            assert key in tr, 'missing fa for ' + key
            used.add(key)
            nv = list(vals)
            if key == LANG_NAME_KEY:
                nv = [LANG_NAME] * 16
            else:
                nv[LANG_INDEX] = tr[key]
            new_entries.append((key, nv))
        new_data = bpm.build_uasset(pkg, new_entries)
        assert bpm.parse_uasset(new_data)['entries'] == new_entries
        new_chunks[idx] = new_data
        tables.append((names[idx], len(new_entries), len(chunks[idx]), len(new_data)))

    print('keys translated: %d / %d (csv extra: %s)' % (
        len(used), sum(t[1] for t in tables), sorted(set(tr) - used)))

    out = pathlib.Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    new_utoc, new_ucas = bpm.build_container(toc, new_chunks, names)
    (out / (args.name + '.utoc')).write_bytes(new_utoc)
    (out / (args.name + '.ucas')).write_bytes(new_ucas)

    # ---- verification ----
    t2, d2, c2, _ = read_container(out / (args.name + '.utoc'), out / (args.name + '.ucas'))
    assert len(t2['ids']) == len(toc['ids']) and d2 == di
    total = 0
    for idx, path in d2.items():
        pkg = bpm.parse_uasset(c2[idx])
        srcpkg = bpm.parse_uasset(chunks[idx])
        smap = dict(srcpkg['entries'])
        assert pkg['langs'][LANG_INDEX].lower() == CULTURE
        assert len(pkg['entries']) == len(srcpkg['entries'])
        for key, vals in pkg['entries']:
            total += 1
            assert len(vals) == 16
            if key == LANG_NAME_KEY:
                assert vals == [LANG_NAME] * 16
            else:
                assert vals[LANG_INDEX] == tr[key], (key, vals[LANG_INDEX], tr[key])
                assert vals[:15] == list(smap[key][:15]), 'other column changed: ' + key
    print('verified: %d keys, fa column %d/%d, other 15 columns unchanged' % (total, total, total))
    print('utoc', len(new_utoc), hashlib.sha256(new_utoc).hexdigest())
    print('ucas', len(new_ucas), hashlib.sha256(new_ucas).hexdigest())


if __name__ == '__main__':
    main()
