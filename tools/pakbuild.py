#!/usr/bin/env python3
"""Reader/writer for UE5 pak (v11) used by the DGR translation/font mods.

Verified against the Ukrainian mod pak (single entry): rebuilding from parsed
content reproduces it byte-for-byte. Verified against the Arabic mod pak
(8 entries, path-hash index present): all entries parse, sha1s match, and the
full directory index + encoded entry table decode identically.

Pak layout (uncompressed, unencrypted):
  entries            local FPakEntry header (53 bytes: off,size,unc,method=0,
                     sha1(data),flags=0,blockSize=0) + file content, repeated
  [path hash index]  optional, when bHasPathHashIndex=1
  [directory index]  full directory index (dirs -> files -> encoded-entry loc)
  primary index
  footer (221 bytes) FPakInfo

Primary index:
  FString mount
  uint32 NumEntries
  uint64 PathHashSeed
  uint32 bHasPathHashIndex
    if 1: int64 offset, int64 size, 20-byte sha1
  uint32 bHasFullDirectoryIndex
    if 1: int64 offset, int64 size, 20-byte sha1
  uint32 EncodedPakEntriesSize, bytes
  uint32 trailing (0)

Encoded entry (12 bytes): uint32 flags (0xE0000000 = uncompressed), uint32
offset (start of the 53-byte local header), uint32 size.
Full directory index: uint32 NumDirs, per dir: FString path (with trailing '/',
'/' for root), uint32 NumFiles, per file: FString name, int32 location
(byte offset into EncodedPakEntries, i.e. entry_index * 12).
"""
import hashlib, json, os, struct, sys

MAGIC = b'\xe1\x12\x6f\x5a'
FOOTER_LEN = 221
LOCAL_HDR_LEN = 53
ENC_FLAGS_UNCOMPRESSED = 0xE0000000

def fstr(s):
    raw = s.encode('utf-8') + b'\0'
    return struct.pack('<I', len(raw)) + raw

def build_dir_index(dir_rel, filename):
    # single-file template: NumDirs=2 -> "/" (0 files) + "<dir_rel>" (1 file)
    out = struct.pack('<I', 2)
    out += fstr('/') + struct.pack('<I', 0)
    out += fstr(dir_rel) + struct.pack('<I', 1)
    out += fstr(filename) + struct.pack('<I', 0)
    return out

def build_primary_index(mount, di_off, di_size, di_hash, fsize):
    out = fstr(mount)
    out += struct.pack('<I', 1)          # NumEntries
    out += struct.pack('<Q', 0)          # PathHashSeed
    out += struct.pack('<I', 0)          # bHasPathHashIndex
    out += struct.pack('<I', 1)          # bHasFullDirectoryIndex
    out += struct.pack('<q', di_off)
    out += struct.pack('<q', di_size)
    out += di_hash
    out += struct.pack('<I', 12)         # EncodedPakEntriesSize
    out += struct.pack('<III', ENC_FLAGS_UNCOMPRESSED, 0, fsize)  # flags, offset, size
    out += struct.pack('<I', 0)
    return out

def _local_header(fsize, fhash_sha1):
    local = struct.pack('<QQQI', 0, fsize, fsize, 0) + fhash_sha1 + b'\0' + struct.pack('<I', 0)
    assert len(local) == LOCAL_HDR_LEN
    return local

def _footer(pi_off, pi, pi_hash):
    footer = (b'\0' * 16 + b'\0' + MAGIC + struct.pack('<I', 11)
              + struct.pack('<q', pi_off) + struct.pack('<q', len(pi)) + pi_hash
              + b'\0' * 160)
    assert len(footer) == FOOTER_LEN
    return footer

def build_pak(dir_rel, filename, data, mount='../../../'):
    """dir_rel ends with '/', relative to mount (e.g. 'PUKEY_GODDESS_SHOT_TRICK/Config/'."""
    if not dir_rel.endswith('/'):
        raise ValueError(dir_rel)
    fsize = len(data)
    fhash = hashlib.sha1(data).digest()
    body = _local_header(fsize, fhash) + data
    di = build_dir_index(dir_rel, filename)
    di_off = len(body)
    body += di
    di_hash = hashlib.sha1(di).digest()
    pi = build_primary_index(mount, di_off, len(di), di_hash, fsize)
    pi_off = len(body)
    body += pi
    pi_hash = hashlib.sha1(pi).digest()
    return body + _footer(pi_off, pi, pi_hash)

def _all_dirs(rel_paths):
    """All directory paths (with trailing '/') including '/' and every ancestor."""
    dirs = {'/'}
    for rel in rel_paths:
        parts = rel.split('/')
        for j in range(1, len(parts)):
            dirs.add('/'.join(parts[:j]) + '/')
    return dirs

def build_pak_multi(files, mount='../../../', path_hash_index=None):
    """Build a multi-entry pak (full directory index; optional path hash index).

    files: list of (rel_path under mount, data bytes); rel_path uses '/' and
    starts at the mount (e.g. 'PUKEY_GODDESS_SHOT_TRICK/Content/.../x.ufont').
    Entries are ordered by path, like UnrealPak output.

    path_hash_index: raw bytes of a path-hash-index blob copied from a pak
    whose entries are the same paths in the same order (e.g. the Arabic mod
    pak, reused for our drop-in zzzFA_P.pak). When given, it is written and
    referenced from the primary index (bHasPathHashIndex=1).
    """
    files = sorted(files, key=lambda kv: kv[0])
    if len({p for p, _ in files}) != len(files):
        raise ValueError('duplicate path in file list')
    body = bytearray()
    entries = []  # (rel, header_offset, size)
    for rel, data in files:
        if rel.startswith('/') or '..' in rel.split('/'):
            raise ValueError('bad path: ' + rel)
        off = len(body)
        body += _local_header(len(data), hashlib.sha1(data).digest()) + data
        entries.append((rel, off, len(data)))
    enc = bytearray()
    location = {}
    for i, (rel, off, size) in enumerate(entries):
        enc += struct.pack('<III', ENC_FLAGS_UNCOMPRESSED, off, size)
        location[rel] = i * 12
    # full directory index: sorted directories, files sorted within each dir
    dir_files = {}
    for rel in _all_dirs(r for r, _, _ in entries):
        dir_files[rel] = []
    for rel, _, _ in entries:
        d, fn = rel.rsplit('/', 1)
        dir_files[d + '/'].append((fn, location[rel]))
    di = bytearray(struct.pack('<I', len(dir_files)))
    for d in sorted(dir_files):
        fl = sorted(dir_files[d])
        di += fstr(d) + struct.pack('<I', len(fl))
        for fn, loc in fl:
            di += fstr(fn) + struct.pack('<i', loc)
    di_off = len(body)
    body += di
    di_hash = hashlib.sha1(bytes(di)).digest()
    ph_off = ph_size = ph_hash = None
    if path_hash_index is not None:
        ph = bytes(path_hash_index)
        cnt = struct.unpack_from('<I', ph, 0)[0]
        assert cnt == len(entries), (cnt, len(entries))
        # locations in the template must follow the same entry order
        for i in range(cnt):
            h, loc = struct.unpack_from('<QI', ph, 4 + i * 12)
            assert loc == i * 12, (i, loc)
        ph_off = len(body)
        ph_size = len(ph)
        ph_hash = hashlib.sha1(ph).digest()
        body += ph
    pi = bytearray()
    pi += fstr(mount)
    pi += struct.pack('<I', len(entries))
    pi += struct.pack('<Q', 0)           # PathHashSeed
    if ph_off is not None:               # bHasPathHashIndex
        pi += struct.pack('<I', 1)
        pi += struct.pack('<q', ph_off)
        pi += struct.pack('<q', ph_size)
        pi += ph_hash
    else:
        pi += struct.pack('<I', 0)       # bHasPathHashIndex
    pi += struct.pack('<I', 1)           # bHasFullDirectoryIndex
    pi += struct.pack('<q', di_off)
    pi += struct.pack('<q', len(di))
    pi += di_hash
    pi += struct.pack('<I', len(enc)) + enc
    pi += struct.pack('<I', 0)
    pi = bytes(pi)
    pi_off = len(body)
    body += pi
    pi_hash = hashlib.sha1(pi).digest()
    return bytes(body) + _footer(pi_off, pi, pi_hash)

def parse_pak(d):
    magic = d.rfind(MAGIC)
    fstart = magic - 17
    assert d[fstart + 17:fstart + 21] == MAGIC
    ver = struct.unpack_from('<I', d, magic + 4)[0]
    pi_off, pi_size = struct.unpack_from('<qq', d, magic + 8)
    pi_hash = d[magic + 24:magic + 44]
    assert hashlib.sha1(d[pi_off:pi_off + pi_size]).digest() == pi_hash
    pi = d[pi_off:pi_off + pi_size]
    n = struct.unpack_from('<I', pi, 0)[0]
    mount = pi[4:4 + n].rstrip(b'\0').decode()
    p = 4 + n
    num = struct.unpack_from('<I', pi, p)[0]; p += 4
    seed = struct.unpack_from('<Q', pi, p)[0]; p += 8
    hasy = struct.unpack_from('<I', pi, p)[0]; p += 4
    ph = None
    if hasy:
        ph_off, ph_size = struct.unpack_from('<qq', pi, p); p += 16
        ph_hash = pi[p:p + 20]; p += 20
        assert hashlib.sha1(d[ph_off:ph_off + ph_size]).digest() == ph_hash
        ph = (ph_off, ph_size, ph_hash)
    hasd = struct.unpack_from('<I', pi, p)[0]; p += 4
    di_off, di_size = struct.unpack_from('<qq', pi, p); p += 16
    di_hash = pi[p:p + 20]; p += 20
    assert hashlib.sha1(d[di_off:di_off + di_size]).digest() == di_hash
    ez = struct.unpack_from('<I', pi, p)[0]; p += 4
    enc = pi[p:p + ez]; p += ez
    trail = pi[p:]
    # first local entry (single-file compatibility)
    off, size, unc, meth = struct.unpack_from('<QQQI', d, 0)
    hash_ = d[28:48]
    data = d[LOCAL_HDR_LEN:LOCAL_HDR_LEN + size]
    assert hashlib.sha1(data).digest() == hash_
    return dict(mount=mount, num=num, seed=seed, hasy=hasy, hasd=hasd,
                ph=ph, di_off=di_off, di_size=di_size, di_hash=di_hash,
                ez=ez, enc=enc, trail=trail, off=off, size=size,
                unc=unc, meth=meth, data=data, di=d[di_off:di_off + di_size])

def _parse_dir_index(di):
    """Returns list of (dir_path, [(filename, location), ...])."""
    q = 0
    def rstr(b, q):
        ln = struct.unpack_from('<I', b, q)[0]; q += 4
        s = b[q:q + ln - 1].decode('utf-8'); q += ln
        return s, q
    nd = struct.unpack_from('<I', di, q)[0]; q += 4
    out = []
    for _ in range(nd):
        dn, q = rstr(di, q)
        nf = struct.unpack_from('<I', di, q)[0]; q += 4
        fl = []
        for _ in range(nf):
            fn, q = rstr(di, q)
            loc = struct.unpack_from('<i', di, q)[0]; q += 4
            fl.append((fn, loc))
        out.append((dn, fl))
    assert q == len(di), (q, len(di))
    return out

def read_pak_files(d):
    """Parse a multi-entry (or single-entry) pak. Returns {rel_path: bytes}.

    Paths are relative to the mount point (e.g. 'PUKEY_GODDESS_SHOT_TRICK/...').
    Verifies the local header sha1 and sizes of every entry.
    """
    p = parse_pak(d)
    encs = [struct.unpack_from('<III', p['enc'], i * 12)
            for i in range(p['num'])]
    files = {}
    for dn, fl in _parse_dir_index(p['di']):
        for fn, loc in fl:
            if loc < 0 or loc % 12 or loc // 12 >= len(encs):
                raise ValueError('bad entry location %d for %s%s' % (loc, dn, fn))
            flags, off, size = encs[loc // 12]
            h = d[off:off + LOCAL_HDR_LEN]
            if len(h) != LOCAL_HDR_LEN:
                raise ValueError('truncated header for %s%s' % (dn, fn))
            o, cs, us, meth = struct.unpack_from('<QQQI', h, 0)
            sha = h[28:48]
            data = d[off + LOCAL_HDR_LEN:off + LOCAL_HDR_LEN + cs]
            if cs != size or len(data) != size:
                raise ValueError('size mismatch for %s%s' % (dn, fn))
            if hashlib.sha1(data).digest() != sha:
                raise ValueError('sha1 mismatch for %s%s' % (dn, fn))
            rel = (dn if dn != '/' else '') + fn
            files[rel] = data
    return files

if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd', required=True)
    a = sub.add_parser('build'); a.add_argument('dir_rel'); a.add_argument('filename'); a.add_argument('src'); a.add_argument('out')
    b = sub.add_parser('info'); b.add_argument('pak')
    c = sub.add_parser('extract'); c.add_argument('pak'); c.add_argument('outdir')
    ns = ap.parse_args()
    if ns.cmd == 'build':
        data = open(ns.src, 'rb').read()
        open(ns.out, 'wb').write(build_pak(ns.dir_rel, ns.filename, data))
        p = parse_pak(open(ns.out, 'rb').read())
        print('built', ns.out, 'size', len(data), 'mount', p['mount'])
    elif ns.cmd == 'info':
        d = open(ns.pak, 'rb').read()
        p = parse_pak(d)
        print('mount', p['mount'], 'entries', p['num'], 'size', p['size'])
        for dn, fl in _parse_dir_index(p['di']):
            for fn, loc in fl:
                flags, off, size = struct.unpack_from('<III', p['enc'], loc)
                print('FILE %-6d %s%s' % (size, p['mount'] + dn, fn))
    else:
        d = open(ns.pak, 'rb').read()
        files = read_pak_files(d)
        for rel, data in sorted(files.items()):
            out = os.path.join(ns.outdir, rel)
            os.makedirs(os.path.dirname(out), exist_ok=True)
            open(out, 'wb').write(data)
            print('EXTRACT', len(data), hashlib.sha256(data).hexdigest()[:16], rel)
