#!/usr/bin/env python3
"""TPO / Market Profile theo phien cho nen M30 XAU/USD (gio VN).

Phien (gio VN): A 06:00-14:00, Au 14:00-19:30, My 19:30-06:00 (sang hom sau).
Moi phien: ho so TPO o gia 1 USD (moi nen M30 = 1 chu cai), POC, vung gia tri 70% (VAH/VAL).
nPOC = POC cua phien da ket thuc ma gia SAU phien do chua cham lai.

Dung:
  python3 tpo.py candles.json            # in bang phien + nPOC
  from tpo import sessions, naked_pocs, pivots
candles: list {t:"dd/mm HH:MM", o,h,l,c} (hoac {"candles":[...]}).
"""
import json, math, sys

TEN = {'A': 'Á', 'U': 'Âu', 'M': 'Mỹ'}


def _hm(t):
    hh, mm = t.split(' ')[1].split(':')
    return int(hh) * 60 + int(mm)


def session_of(t):
    """Tra ma phien A/U/M cua nen bat dau luc t (gio VN)."""
    m = _hm(t)
    if 6 * 60 <= m < 14 * 60:
        return 'A'
    if 14 * 60 <= m < 19 * 60 + 30:
        return 'U'
    return 'M'


def clean(candles, min_range=1.0):
    """Bo nen phang cuoi tuan (h-l < min_range)."""
    return [c for c in candles if (c['h'] - c['l']) >= min_range]


def profile(cs, tick=1.0):
    prof = {}
    for c in cs:
        lo = math.floor(c['l'] / tick)
        hi = math.floor(c['h'] / tick)
        for k in range(lo, hi + 1):
            prof[k] = prof.get(k, 0) + 1
    return prof


def value_area(prof, tick=1.0, pct=0.70):
    if not prof:
        return None, None, None
    keys = sorted(prof)
    mx = max(prof.values())
    cand = [k for k in keys if prof[k] == mx]
    mid = (keys[0] + keys[-1]) / 2
    poc = min(cand, key=lambda k: abs(k - mid))
    total = sum(prof.values())
    inside = prof[poc]
    lo = hi = poc
    while inside < total * pct and (lo > keys[0] or hi < keys[-1]):
        up = prof.get(hi + 1, 0) + prof.get(hi + 2, 0) if hi < keys[-1] else -1
        dn = prof.get(lo - 1, 0) + prof.get(lo - 2, 0) if lo > keys[0] else -1
        if up >= dn:
            for _ in range(2):
                if hi < keys[-1]:
                    hi += 1
                    inside += prof.get(hi, 0)
        else:
            for _ in range(2):
                if lo > keys[0]:
                    lo -= 1
                    inside += prof.get(lo, 0)
    return (poc + 0.5) * tick, (hi + 1) * tick, lo * tick


def sessions(candles, tick=1.0):
    """Chia nen thanh cac phien lien tiep. Tra list dict:
    {code, name, i0, i1 (chi so cuoi, bao gom), prof, poc, vah, val, hi, lo, live}"""
    out = []
    for i, c in enumerate(candles):
        s = session_of(c['t'])
        if out and out[-1]['code'] == s and i - out[-1]['i1'] == 1:
            out[-1]['i1'] = i
        else:
            out.append({'code': s, 'name': TEN[s], 'i0': i, 'i1': i})
    for k, s in enumerate(out):
        cs = candles[s['i0']:s['i1'] + 1]
        s['prof'] = profile(cs, tick)
        s['poc'], s['vah'], s['val'] = value_area(s['prof'], tick)
        s['hi'] = max(c['h'] for c in cs)
        s['lo'] = min(c['l'] for c in cs)
        s['live'] = (k == len(out) - 1)
    return out


def naked_pocs(candles, sess):
    """POC cac phien da xong ma cac nen sau do chua cham lai."""
    res = []
    for s in sess[:-1]:
        p = s['poc']
        later = candles[s['i1'] + 1:]
        if later and not any(c['l'] <= p <= c['h'] for c in later):
            res.append({'p': round(p, 1), 'i0': s['i1'], 'name': s['name'], 't': candles[s['i0']]['t']})
    return res


def pivots(candles, left=3, right=3):
    """Dinh/day pivot (trai/phai 3 nen). Tra list {i, kind 'H'|'L', p}."""
    res = []
    n = len(candles)
    for i in range(left, n - right):
        h = candles[i]['h']
        l = candles[i]['l']
        if all(h >= candles[j]['h'] for j in range(i - left, i + right + 1) if j != i):
            res.append({'i': i, 'kind': 'H', 'p': h})
        if all(l <= candles[j]['l'] for j in range(i - left, i + right + 1) if j != i):
            res.append({'i': i, 'kind': 'L', 'p': l})
    return res


def load(path):
    d = json.load(open(path, encoding='utf-8'))
    return d['candles'] if isinstance(d, dict) else d


if __name__ == '__main__':
    cs = clean(load(sys.argv[1]))
    ss = sessions(cs)
    for s in ss:
        print(f"{s['name']:3} {cs[s['i0']]['t']} -> {cs[s['i1']]['t']}  POC {s['poc']:.1f}  VAH {s['vah']:.0f}  VAL {s['val']:.0f}  H {s['hi']:.2f} L {s['lo']:.2f}{'  (dang chay)' if s['live'] else ''}")
    for p in naked_pocs(cs, ss):
        print('nPOC', p)
