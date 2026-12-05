#!/usr/bin/env python3
"""TPO theo phiên cho nến M30 XAU/USD (viết lại 05/12/2026 trong nhat323/avf-ent).

Phiên (giờ VN): Á 06:00–14:00, Âu 14:00–19:30, Mỹ 19:30–06:00. Ô giá 1 USD.
Mỗi phiên: POC, VAH/VAL (vùng giá trị 70%), nPOC = POC phiên đã xong mà chưa nến nào chạm lại.

Dùng:  python3 ndv/tpo.py candles.json        (candles = [{t:"dd/mm HH:MM",o,h,l,c}] hoặc {candles:[...]})
In ra JSON danh sách phiên: {ten, i0, i1, poc, vah, val, dem, xong, npoc}
"""
import json
import math
import sys

TEN = {'A': 'Á', 'U': 'Âu', 'M': 'Mỹ'}


def phien_cua(t):
    """'dd/mm HH:MM' -> (mã phiên 'A'|'U'|'M', khoá ngày của phiên)."""
    d, hm = t.split(' ')
    hh, mm = int(hm[:2]), int(hm[3:5])
    m = hh * 60 + mm
    if 360 <= m < 840:
        return 'A', d
    if 840 <= m < 1170:
        return 'U', d
    # Mỹ: 19:30 hôm nay tới 06:00 hôm sau -> gắn khoá theo ngày bắt đầu
    return 'M', (d if m >= 1170 else 'truoc-' + d)


def dem_tpo(nen):
    cnt = {}
    for c in nen:
        for p in range(math.floor(c['l']), math.floor(c['h']) + 1):
            cnt[p] = cnt.get(p, 0) + 1
    return cnt


def vung_gia_tri(cnt, ty_le=0.70):
    """Trả (poc, vah, val) theo ô 1 USD. vah = mép trên ô cao nhất (p+1), val = mép dưới ô thấp nhất."""
    if not cnt:
        return None, None, None
    ps = sorted(cnt)
    mid = (ps[0] + ps[-1]) / 2
    poc = max(ps, key=lambda p: (cnt[p], -abs(p - mid)))
    tong = sum(cnt.values())
    lo = hi = poc
    gom = cnt[poc]
    while gom < ty_le * tong:
        tren = cnt.get(hi + 1, 0) + cnt.get(hi + 2, 0)
        duoi = cnt.get(lo - 1, 0) + cnt.get(lo - 2, 0)
        if tren == 0 and duoi == 0:
            break
        if tren >= duoi:
            for k in (1, 2):
                if hi + 1 in cnt:
                    hi += 1
                    gom += cnt[hi]
                    if k == 1 and gom >= ty_le * tong:
                        break
        else:
            for k in (1, 2):
                if lo - 1 in cnt:
                    lo -= 1
                    gom += cnt[lo]
                    if k == 1 and gom >= ty_le * tong:
                        break
    return poc, hi + 1, lo


def cac_phien(nen):
    """nen: list nến theo thời gian. Trả list phiên kèm chỉ số nến đầu/cuối."""
    ds = []
    for i, c in enumerate(nen):
        ma, khoa = phien_cua(c['t'])
        if ds and ds[-1]['ma'] == ma and ds[-1]['khoa'] == khoa:
            ds[-1]['i1'] = i
        elif ds and ds[-1]['ma'] == ma and ma == 'M' and i == ds[-1]['i1'] + 1:
            ds[-1]['i1'] = i  # phiên Mỹ qua nửa đêm
        else:
            ds.append({'ma': ma, 'khoa': khoa, 'i0': i, 'i1': i})
    out = []
    for k, s in enumerate(ds):
        sub = nen[s['i0']:s['i1'] + 1]
        cnt = dem_tpo(sub)
        poc, vah, val = vung_gia_tri(cnt)
        xong = k < len(ds) - 1
        sau = nen[s['i1'] + 1:]
        cham = any(c['l'] <= poc + 0.5 and c['h'] >= poc for c in sau)
        out.append({'ma': s['ma'], 'ten': TEN[s['ma']], 'i0': s['i0'], 'i1': s['i1'],
                    'poc': poc, 'vah': vah, 'val': val, 'dem': cnt,
                    'xong': xong, 'npoc': xong and not cham})
    return out


def doc_nen(path):
    d = json.load(open(path, encoding='utf-8'))
    if isinstance(d, dict):
        d = d.get('candles', d)
    return [c for c in d if c['h'] - c['l'] >= 0.5 or c is d[-1]]


if __name__ == '__main__':
    nen = doc_nen(sys.argv[1])
    ps = cac_phien(nen)
    for p in ps:
        p = dict(p)
        p.pop('dem')
        p['t0'] = nen[p['i0']]['t']
        p['t1'] = nen[p['i1']]['t']
        print(json.dumps(p, ensure_ascii=False))
