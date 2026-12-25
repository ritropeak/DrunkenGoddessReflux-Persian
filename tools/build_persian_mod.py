#!/usr/bin/env python3
"""Build Persian (fa) translation mod for Drunken Goddess Reflux (Steam AppID 4150720)
from the Ukrainian mod container + fa.csv.

Strategy (Plan B):
 - Keep the container structure identical to the Ukrainian mod (16 languages, uk slot at index 15).
 - Replace the uk column (index 15) of every key in all 17 DA_LocalizeTextData_*.uasset with Persian.
 - Set the UI language-name key SYS_05BTN_LNG_150 in all 16 slots to «فارسی» so the menu shows Persian.
 - Repack the 17 uassets into UkrainianTranslation_P-like .utoc/.ucas (uncompressed, block 64 KiB,
   16-byte aligned, SHA1 chunk metas) and keep the original DefaultGame.ini .pak untouched
   (CultureName stays "uk", SteamLanguage "ukrainian" -> same code path the working Ukrainian mod uses).

Usage:
  python build_persian_mod.py --mod-dir <path to Ukrainian mod files dir> --csv fa.csv --out out_dir
"""
import argparse, csv, hashlib, pathlib, shutil, struct, sys

BS = 65536
MAGIC = b'-==--==--==--==-'
LANG_INDEX_UK = 15

# ---------- uasset read/write ----------

def r_fstring(b, p):
    """Read FString at p. Returns (str, new_p)."""
    n = struct.unpack_from('<i', b, p)[0]; p += 4
    if n == 0:
        return '', p
    if n > 0:
        return b[p:p+n].decode('utf-8').rstrip('\0'), p + n
    ln = -n
    return b[p:p+2*ln].decode('utf-16-le').rstrip('\0'), p + 2*ln

def w_fstring(s):
    """Serialize FString the way UE does in cooked assets."""
    try:
        s.encode('ascii')
        is_ascii = True
    except UnicodeEncodeError:
        is_ascii = False
    if is_ascii:
        raw = s.encode('ascii') + b'\0'
        return struct.pack('<i', len(raw)) + raw
    raw = s.encode('utf-16-le') + b'\0\0'
    return struct.pack('<i', -(len(raw)//2)) + raw

def parse_uasset(data):
    """Parse the cooked Zen package wrapper + DataAsset export data.
    Supports the exact layout of the 17 DA_LocalizeTextData files."""
    hsize = struct.unpack_from('<I', data, 4)[0]
    export_map_off = struct.unpack_from('<I', data, 0x20)[0]
    export_count = (struct.unpack_from('<I', data, 0x24)[0] - export_map_off) // 72
    assert export_count == 1, export_count
    serial_offset, serial_size = struct.unpack_from('<QQ', data, export_map_off)
    p = hsize
    assert data[p:p+2] == b'\x01\x05', data[p:p+2]
    p += 2
    lc = struct.unpack_from('<i', data, p)[0]; p += 4
    langs = []
    for _ in range(lc):
        s, p = r_fstring(data, p); langs.append(s)
    kc = struct.unpack_from('<i', data, p)[0]; p += 4
    entries = []
    for _ in range(kc):
        assert data[p:p+2] == b'\x00\x05', data[p:p+2]
        p += 2
        key, p = r_fstring(data, p)
        c = struct.unpack_from('<i', data, p)[0]; p += 4
        vals = []
        for _ in range(c):
            s, p = r_fstring(data, p); vals.append(s)
        entries.append((key, vals))
    assert data[p:p+4] == b'\0\0\0\0', data[p:p+4]
    assert data[p+4:p+8] == b'\xc1\x83\x2a\x9e', data[p+4:p+8]
    assert p + 8 == len(data), (p, len(data))
    assert serial_offset == 0
    assert serial_size == (p - hsize) + 4, (serial_size, p - hsize)
    return {
        'hsize': hsize, 'export_map_off': export_map_off,
        'serial_size': serial_size, 'langs': langs,
        'entries': entries, 'tail': data[p:p+8],
        'data': data,
    }

def build_uasset(pkg, entries):
    """Serialize entries back into the same package wrapper, updating CookedSerialSize."""
    data = pkg['data']; hsize = pkg['hsize']
    out = bytearray()
    out += b'\x01\x05'
    out += struct.pack('<i', len(pkg['langs']))
    for s in pkg['langs']:
        out += w_fstring(s)
    out += struct.pack('<i', len(entries))
    for key, vals in entries:
        out += b'\x00\x05'
        out += w_fstring(key)
        out += struct.pack('<i', len(vals))
        for v in vals:
            out += w_fstring(v)
    assert len(out) == pkg['serial_size'] or True
    new_size = len(out) + 4
    head = bytearray(data[:hsize])
    # update CookedSerialSize (u64 at export_map_off + 8)
    struct.pack_into('<Q', head, pkg['export_map_off'] + 8, new_size)
    return bytes(head) + bytes(out) + pkg['tail']

# ---------- container read/write ----------

def parse_utoc(path):
    d = pathlib.Path(path).read_bytes()
    (magic, version, r0, r1, hsize, nent, nblk, bces, mcount, mlen, bs, dis,
     pcount, cid, keyguid, flags, encmeth, r4, seeds, psize, nohash, src,
     ivcount, r5, r6) = struct.unpack_from('<16sBBHIIIIIIIIIQ16sBBHIQIIII32s', d, 0)
    assert magic == MAGIC and version == 8 and bces == 12 and hsize == 144
    p = hsize
    ids = [d[p+12*i:p+12*i+12] for i in range(nent)]; p += 12*nent
    offlen = []
    for i in range(nent):
        b = d[p+10*i:p+10*i+10]
        offlen.append((int.from_bytes(b[0:5], 'big'), int.from_bytes(b[5:10], 'big')))
    p += 10*nent
    seed_arr = list(struct.unpack_from('<%di' % seeds, d, p)) if seeds else []; p += 4*seeds
    nohash_arr = list(struct.unpack_from('<%di' % nohash, d, p)) if nohash else []; p += 4*nohash
    blocks = []
    for i in range(nblk):
        raw = d[p+12*i:p+12*i+12]
        blocks.append((int.from_bytes(raw[0:5], 'little'), int.from_bytes(raw[5:8], 'little'),
                       int.from_bytes(raw[8:11], 'little'), raw[11]))
    p += 12*nblk
    p += 12*ivcount
    methods = ['None'] + [d[p+mlen*i:p+mlen*(i+1)].split(b'\0')[0].decode() for i in range(mcount)]
    p += mlen*mcount
    if flags & 4:
        hs = struct.unpack_from('<i', d, p)[0]; p += 4 + 2*hs + 20*nblk
    if flags & 32:
        p += nent
    di = d[p:p+dis]; p += dis
    metas = []
    for i in range(nent):
        m = d[p+24*i:p+24*i+24]
        metas.append((m[:20], m[20], m[21:24]))
    p += 24*nent
    assert p == len(d), (p, len(d))
    return {
        'version': version, 'hsize': hsize, 'flags': flags, 'bs': bs,
        'container_id': cid, 'key_guid': keyguid, 'encmeth': encmeth,
        'seeds': seed_arr, 'nohash': nohash_arr, 'psize': psize,
        'ids': ids, 'offlen': offlen, 'blocks': blocks, 'methods': methods,
        'di': di, 'metas': metas,
    }

def parse_dir_index(b):
    def fs(p):
        n = struct.unpack_from('<i', b, p)[0]; p += 4
        if n == 0: return '', p
        if n < 0: return b[p:p-2*n].decode('utf-16-le').rstrip('\0'), p-2*n
        return b[p:p+n].decode('latin-1').rstrip('\0'), p+n
    p = 0; mount, p = fs(p)
    nd = struct.unpack_from('<i', b, p)[0]; p += 4
    dirs = [struct.unpack_from('<IIII', b, p+16*i) for i in range(nd)]; p += 16*nd
    nf = struct.unpack_from('<i', b, p)[0]; p += 4
    files = [struct.unpack_from('<III', b, p+12*i) for i in range(nf)]; p += 12*nf
    ns = struct.unpack_from('<i', b, p)[0]; p += 4
    strs = []
    for _ in range(ns):
        s, p = fs(p); strs.append(s)
    out = {}; none = 0xFFFFFFFF
    stack = [(0, mount)] if nd else []
    while stack:
        d, prefix = stack.pop()
        while d != none:
            name, child, sib, ff = dirs[d]
            path = prefix + (strs[name] + '/' if name != none else '')
            f = ff
            while f != none:
                fn, nxt, ud = files[f]; out[ud] = path + strs[fn]; f = nxt
            if child != none: stack.append((child, path))
            d = sib
    return out

def read_chunks(toc, ucas):
    out = []
    bs = toc['bs']
    for off, ln in toc['offlen']:
        buf = bytearray(); p = off
        while len(buf) < ln + (off % bs):
            bi = p // bs
            bo, cs, us, m = toc['blocks'][bi]
            buf += ucas[bo:bo+cs]
            p += us
        s = off % bs
        out.append(bytes(buf[s:s+ln]))
    return out

def build_container(toc, chunks, entries_name_by_idx):
    """Write uncompressed IoStore container (utoc+ucas) preserving ids/dirindex/structure."""
    bs = toc['bs']
    ucas = bytearray()
    blocks = []
    offlen = []
    metas = []
    # assign block-aligned uncompressed offsets, 16-byte aligned ucas offsets
    uncomp_off = 0
    for i, data in enumerate(chunks):
        ln = len(data)
        offlen.append((uncomp_off, ln))
        start_block = uncomp_off // bs
        # pad ucas to 16
        if len(ucas) % 16:
            ucas += b'\0' * (16 - len(ucas) % 16)
        pos = 0
        while pos < ln:
            part = data[pos:pos+bs]
            blocks.append((len(ucas), len(part), len(part), 0))
            ucas += part
            pos += len(part)
        nblocks = (ln + bs - 1) // bs
        uncomp_off = (start_block + nblocks) * bs
        metas.append((hashlib.sha1(data).digest(), 0, b'\0\0\0'))
    # header
    hdr = bytearray(144)
    hdr[0:16] = MAGIC
    struct.pack_into('<BBH', hdr, 16, toc['version'], 0, 0)
    struct.pack_into('<IIIIIIIII', hdr, 20, 144, len(toc['ids']), len(blocks), 12, 0, 32, bs, len(toc['di']), 1)
    struct.pack_into('<Q', hdr, 56, toc['container_id'])
    hdr[64:80] = toc['key_guid']
    hdr[80] = toc['flags']; hdr[81] = toc['encmeth']
    struct.pack_into('<H', hdr, 82, 0)
    struct.pack_into('<I', hdr, 84, len(toc['seeds']))
    struct.pack_into('<Q', hdr, 88, toc['psize'])
    struct.pack_into('<I', hdr, 96, len(toc['nohash']))
    struct.pack_into('<I', hdr, 100, 0)
    struct.pack_into('<32s', hdr, 104, b'\0'*32)
    out = bytearray(hdr)
    for cid in toc['ids']:
        out += cid
    for off, ln in offlen:
        out += off.to_bytes(5, 'big') + ln.to_bytes(5, 'big')
    for s in toc['seeds']:
        out += struct.pack('<i', s)
    for s in toc['nohash']:
        out += struct.pack('<i', s)
    for (bo, cs, us, m) in blocks:
        out += bo.to_bytes(5, 'little') + cs.to_bytes(3, 'little') + us.to_bytes(3, 'little') + bytes([m])
    out += toc['di']
    for (h, fl, pad) in metas:
        out += h + bytes([fl]) + pad
    return bytes(out), bytes(ucas)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--mod-dir', required=True)
    ap.add_argument('--csv', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--name', default='PersianTranslation_P')
    args = ap.parse_args()
    mod = pathlib.Path(args.mod_dir)
    outdir = pathlib.Path(args.out); outdir.mkdir(parents=True, exist_ok=True)

    tr = {}
    for r in csv.DictReader(open(args.csv, encoding='utf-8-sig')):
        k = r['key'].strip()
        assert k not in tr, 'dup key ' + k
        tr[k] = r['fa']
    print('translations', len(tr))

    utoc_path = mod / 'UkrainianTranslation_P.utoc'
    ucas_path = mod / 'UkrainianTranslation_P.ucas'
    toc = parse_utoc(utoc_path)
    ucas = ucas_path.read_bytes()
    chunks = read_chunks(toc, ucas)
    path_by_idx = parse_dir_index(toc['di'])
    names = {}
    for idx, path in path_by_idx.items():
        names[idx] = path.split('/')[-1]

    new_chunks = [None] * len(chunks)
    report = []
    for idx in range(len(chunks)):
        if idx not in path_by_idx:
            new_chunks[idx] = chunks[idx]  # container header
            continue
        fname = names[idx]
        pkg = parse_uasset(chunks[idx])
        assert len(pkg['langs']) == 16 and pkg['langs'][15].lower() in ('uk', 'ukrainian')
        table = fname.replace('DA_LocalizeTextData_', '').replace('.uasset', '')
        new_entries = []
        missing = []
        for key, vals in pkg['entries']:
            assert len(vals) == 16
            if key not in tr:
                missing.append(key); fa = vals[15]
            else:
                fa = tr[key]
            nv = list(vals)
            nv[LANG_INDEX_UK] = fa
            if key == 'SYS_05BTN_LNG_150':
                nv = ['فارسی'] * 16
            new_entries.append((key, nv))
        if missing:
            raise SystemExit('missing translations in %s: %s' % (table, missing[:5]))
        new = build_uasset(pkg, new_entries)
        new_chunks[idx] = new
        report.append((table, len(pkg['entries']), len(chunks[idx]), len(new)))
    new_utoc, new_ucas = build_container(toc, new_chunks, names)
    (outdir / (args.name + '.utoc')).write_bytes(new_utoc)
    (outdir / (args.name + '.ucas')).write_bytes(new_ucas)
    # copy DefaultGame.ini pak unchanged
    shutil.copyfile(mod / 'UkrainianTranslation_P.pak', outdir / (args.name + '.pak'))
    for t in report:
        print('%-12s keys=%3d %8d -> %8d' % t)
    print('utoc', len(new_utoc), 'ucas', len(new_ucas), 'pak', (outdir / (args.name + '.pak')).stat().st_size)

if __name__ == '__main__':
    main()
