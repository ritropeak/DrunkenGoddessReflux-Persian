#!/usr/bin/env python3
"""Build the Persian (fa) drop-in package modelled on the working Arabic mod.

Inputs:
  --ar-dir   folder with the Arabic mod files zzzAR_P.utoc/.ucas/.pak
             (we take its 1.0.0 text tables, its 1.0.0 DefaultGame.ini and its
             7 .ufont fonts + the pak's path hash index)
  --ua-dir   folder with the Ukrainian mod files UkrainianTranslation_P.utoc/.ucas
             (container layout template: 17 IoStore chunks, ids, 64K blocks)
  --csv      translations/fa.csv (key,en,fa)
  --out-dir  output folder
  --name     output base name (default zzzFA_P)
  --font     optional TTF/OTF (e.g. fonts/Vazirmatn-DGR.ttf). When given, all
             7 font slots are rebuilt as .ufont = uint32le(len) + raw font
             bytes instead of copying the Arabic mod's fonts.

What it produces (same shape as the Arabic mod, so it loads the same way):
  zzzFA_P.utoc / zzzFA_P.ucas   17 DA_LocalizeTextData_*.uasset, 16 columns,
                                column 15 = Persian, table language code 'fa'
                                (Arabic mod had 'ar-ma' in column 15)
  zzzFA_P.pak                   one pak with DefaultGame.ini (registers
                                SupportedLanguages CultureName="fa", display
                                key SYS_05BTN_LNG_150) + the 7 game .ufont
                                fonts, mount '../../../', path hash index
                                carried over from the Arabic pak
"""
import argparse, csv, hashlib, pathlib, struct, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build_persian_mod as bpm
import pakbuild

LANG_INDEX = 15
CULTURE = 'fa'
STEAM_LANG = 'persian,english'
AR_SRC_LINE = ('+SupportedLanguages=(CultureName="ar-MA",DisplayName='
               'LOCTABLE("DA_LocalizeTextData_UI", "SYS_05BTN_LNG_150"),'
               'SteamLanguage="arabic,english")')
FA_DEST_LINE = ('+SupportedLanguages=(CultureName="fa",DisplayName='
                'LOCTABLE("DA_LocalizeTextData_UI", "SYS_05BTN_LNG_150"),'
                'SteamLanguage="' + STEAM_LANG + '")')


def parse_container(utoc_path, ucas_path):
    toc = bpm.parse_utoc(utoc_path)
    ucas = pathlib.Path(ucas_path).read_bytes()
    di = bpm.parse_dir_index(toc['di'])
    chunks = bpm.read_chunks(toc, ucas)
    return toc, di, chunks


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--ar-dir', required=True)
    ap.add_argument('--ua-dir', required=True)
    ap.add_argument('--csv', required=True)
    ap.add_argument('--out-dir', required=True)
    ap.add_argument('--name', default='zzzFA_P')
    ap.add_argument('--font', default=None,
                    help='TTF/OTF to wrap into all 7 .ufont slots')
    args = ap.parse_args()

    tr = {}
    for r in csv.DictReader(open(args.csv, encoding='utf-8-sig')):
        k = r['key'].strip()
        assert k not in tr, 'dup key ' + k
        tr[k] = r['fa']
    print('translations in csv:', len(tr))

    ar = pathlib.Path(args.ar_dir)
    ua = pathlib.Path(args.ua_dir)
    ar_files = pakbuild.read_pak_files((ar / 'zzzAR_P.pak').read_bytes())
    ar_fonts = sorted((p, d) for p, d in ar_files.items() if p.endswith('.ufont'))
    assert len(ar_fonts) == 7, len(ar_fonts)
    if args.font:
        font_bytes = pathlib.Path(args.font).read_bytes()
        magic = font_bytes[:4]
        assert magic in (b'\x00\x01\x00\x00', b'OTTO', b'true'), magic
        ufont = struct.pack('<I', len(font_bytes)) + font_bytes
        fonts = [(p, ufont) for p, _ in ar_fonts]
        print('font: %s (%d bytes) wrapped as .ufont (%d bytes) x7, sha256 %s' % (
            args.font, len(font_bytes), len(ufont),
            hashlib.sha256(font_bytes).hexdigest()))
    else:
        fonts = ar_fonts
        print('fonts: keeping the 7 Arabic-mod .ufont entries')
    ar_ini = ar_files['PUKEY_GODDESS_SHOT_TRICK/Config/DefaultGame.ini']
    ar_pak = (ar / 'zzzAR_P.pak').read_bytes()
    ar_pak_info = pakbuild.parse_pak(ar_pak)
    ph_blob = ar_pak[ar_pak_info['ph'][0]:ar_pak_info['ph'][0] + ar_pak_info['ph'][1]]

    # ---- ini ----
    ini_text = ar_ini.decode('utf-8')
    assert ini_text.count(AR_SRC_LINE) == 1, 'ar-MA line not found exactly once'
    new_ini = ini_text.replace(AR_SRC_LINE, FA_DEST_LINE)
    assert 'CultureName="uk"' not in new_ini
    new_ini_bytes = new_ini.encode('utf-8')
    print('ini: %d -> %d bytes, fa line: %s' % (len(ar_ini), len(new_ini_bytes), FA_DEST_LINE))

    # ---- tables: source = Arabic mod's 1.0.0 tables (same game version as owner) ----
    ar_toc, ar_di, ar_chunks = parse_container(ar / 'zzzAR_P.utoc', ar / 'zzzAR_P.ucas')
    ar_tables = {}
    for idx, path in ar_di.items():
        if path.endswith('.uasset') and 'DA_LocalizeTextData_' in path:
            ar_tables[path.split('/')[-1]] = ar_chunks[idx]
    assert len(ar_tables) == 17, len(ar_tables)

    # ---- container layout template = Ukrainian mod (17 chunks + header chunk) ----
    ua_toc, ua_di, ua_chunks = parse_container(
        ua / 'UkrainianTranslation_P.utoc', ua / 'UkrainianTranslation_P.ucas')
    names = {idx: p.split('/')[-1] for idx, p in ua_di.items()}
    new_chunks = [None] * len(ua_chunks)
    report = []
    used_keys = set()
    for idx in range(len(ua_chunks)):
        if idx not in ua_di:
            new_chunks[idx] = ua_chunks[idx]  # container header chunk
            continue
        fname = names[idx]
        assert fname in ar_tables, fname
        pkg = bpm.parse_uasset(ar_tables[fname])
        assert len(pkg['langs']) == 16 and pkg['langs'][LANG_INDEX].lower() == 'ar-ma', pkg['langs']
        assert pkg['data'] == ar_tables[fname]
        # sanity: rebuilt unchanged reproduces source bytes
        assert bpm.build_uasset(pkg, pkg['entries']) == ar_tables[fname]
        langs = list(pkg['langs'])
        langs[LANG_INDEX] = CULTURE
        pkg['langs'] = langs
        new_entries = []
        for key, vals in pkg['entries']:
            assert len(vals) == 16
            assert key in tr, 'missing fa for ' + key
            used_keys.add(key)
            nv = list(vals)
            if key == 'SYS_05BTN_LNG_150':
                nv = ['فارسی'] * 16
            else:
                nv[LANG_INDEX] = tr[key]
            new_entries.append((key, nv))
        new_data = bpm.build_uasset(pkg, new_entries)
        # verify by parsing the result again
        re_pkg = bpm.parse_uasset(new_data)
        assert re_pkg['langs'][LANG_INDEX] == CULTURE
        assert len(re_pkg['entries']) == len(pkg['entries'])
        new_chunks[idx] = new_data
        report.append((fname.replace('DA_LocalizeTextData_', '').replace('.uasset', ''),
                       len(new_entries), len(ar_tables[fname]), len(new_data)))

    print('keys translated: %d / %d (csv extra: %s)' % (
        len(used_keys), sum(r[1] for r in report),
        sorted(set(tr) - used_keys)))

    out = pathlib.Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    new_utoc, new_ucas = bpm.build_container(ua_toc, new_chunks, names)
    (out / (args.name + '.utoc')).write_bytes(new_utoc)
    (out / (args.name + '.ucas')).write_bytes(new_ucas)

    # ---- pak: ini + fonts, keeping the Arabic pak's path hash index ----
    pak_files = [('PUKEY_GODDESS_SHOT_TRICK/Config/DefaultGame.ini', new_ini_bytes)] + fonts
    new_pak = pakbuild.build_pak_multi(pak_files, path_hash_index=ph_blob)
    (out / (args.name + '.pak')).write_bytes(new_pak)

    # ---- verification ----
    print('--- verify container ---')
    t2, d2, c2 = parse_container(out / (args.name + '.utoc'), out / (args.name + '.ucas'))
    assert len(t2['ids']) == len(ua_toc['ids'])
    total_keys = total_fa = 0
    for idx, path in d2.items():
        assert path.endswith('.uasset')
        pkg = bpm.parse_uasset(c2[idx])
        assert pkg['langs'][15] == CULTURE
        for key, vals in pkg['entries']:
            total_keys += 1
            assert len(vals) == 16
            if key == 'SYS_05BTN_LNG_150':
                assert vals == ['فارسی'] * 16
            else:
                assert vals[15] == tr[key], (key, vals[15], tr[key])
            total_fa += 1
        # other columns untouched vs Arabic source
        src = bpm.parse_uasset(ar_tables[path.split('/')[-1]])
        smap = dict(src['entries'])
        for key, vals in pkg['entries']:
            if key == 'SYS_05BTN_LNG_150':
                continue
            assert vals[:15] == list(smap[key][:15]), key
    print('verified: %d keys, fa column %d/%d, other 15 columns unchanged' % (
        total_keys, total_fa, total_keys))

    print('--- verify pak ---')
    b2 = pakbuild.read_pak_files((out / (args.name + '.pak')).read_bytes())
    assert len(b2) == 8 and b2['PUKEY_GODDESS_SHOT_TRICK/Config/DefaultGame.ini'] == new_ini_bytes
    for p, d in fonts:
        assert b2[p] == d, p
        assert struct.unpack_from('<I', d, 0)[0] == len(d) - 4, p
        assert d[4:8] == b'\x00\x01\x00\x00' or d[4:8] == b'OTTO', p
    if args.font:
        for p, d in fonts:
            assert d[4:] == font_bytes, p
        print('verified 7/7 ufont headers: uint32le len == %d, raw TTF bytes == %s' % (
            len(font_bytes), args.font))
    pk = pakbuild.parse_pak((out / (args.name + '.pak')).read_bytes())
    assert pk['hasy'] == 1 and pk['mount'] == '../../../'
    assert (out / (args.name + '.pak')).read_bytes().count(b'CultureName="fa"') >= 1
    print('pak entries:', len(b2), 'hasy:', pk['hasy'], 'mount:', pk['mount'])

    for r in report:
        print('%-12s keys=%3d %8d -> %8d' % r)
    print('sizes: utoc %d ucas %d pak %d' % (
        len(new_utoc), len(new_ucas), (out / (args.name + '.pak')).stat().st_size))
    print('sha256:')
    for ext in ('pak', 'utoc', 'ucas'):
        f = out / (args.name + '.' + ext)
        print(' ', f.name, hashlib.sha256(f.read_bytes()).hexdigest())


if __name__ == '__main__':
    main()
