#!/usr/bin/env python3
"""Soát chữ/hình đè hoặc sát nhau (29/12/2026 – chủ: "chữ và hình đè lên nhau", "chữ xếp gần quá, dấu câu đè nhau").
Chạy từng khung (STEP, mặc định 0,25 s), lấy khung bao phần nhìn thấy (gồm cả dấu tiếng Việt) của mọi chữ/ảnh đã vào xong,
báo cặp chữ–chữ (khác phần tử) hoặc chữ–hình cách nhau < GAP px (mặc định 16).
  SPEC_JSON=tdtc/spec/<job>.json python3 tdtc/editor/overlap.py            → báo cáo, thoát 1 nếu còn
  AUTOFIX=1 SPEC_JSON=... python3 tdtc/editor/overlap.py                   → tự dời 'y' phần tử dưới xuống (hoặc phần tử trên lên)
                                                                              cho đủ khoảng cách, lặp tới sạch, ghi đè spec
"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import motion2 as m2
import collage as C

TXT = ('words', 'big')
IMG = ('cut', 'card', 'vcard', 'article', 'badge')


def scan(spec, st, en, total, step, gap):
    scenes = C.build(spec, st, en, total)
    found = {}
    t = 0.0
    while t < total - 0.5:
        si = max(i for i, S in enumerate(scenes) if S.t0 <= t + 1e-6)
        S = scenes[si]
        if t - S.t0 > 0.35:
            C.BOXES = []
            fr = C.bg_black().copy()
            C.draw_scene(S, t, fr)
            bx = C.BOXES
            C.BOXES = None
            # gộp khung theo phần tử (chữ chạy = nhiều sprite)
            agg = {}
            for x0, y0, x1, y1, tag in bx:
                k = tag[1]
                if k in agg:
                    a = agg[k]
                    agg[k] = (min(a[0], x0), min(a[1], y0), max(a[2], x1), max(a[3], y1), tag)
                else:
                    agg[k] = (x0, y0, x1, y1, tag)
            # chữ chạy: so từng dòng/sprite để không coi cả khối là 1 hình chữ nhật quá rộng
            items = [b for b in bx if b[4][0] == 'words'] + [v for v in agg.values() if v[4][0] != 'words']
            for i in range(len(items)):
                for j in range(i + 1, len(items)):
                    a, b = items[i], items[j]
                    ta, tb = a[4], b[4]
                    if ta[1] == tb[1]:
                        continue
                    if not ((ta[0] in TXT) or (tb[0] in TXT)):
                        continue
                    ix = min(a[2], b[2]) - max(a[0], b[0])
                    iy = min(a[3], b[3]) - max(a[1], b[1]) + gap
                    if ix > 4 and iy > 0:
                        up, lo = (a, b) if (a[1] + a[3]) <= (b[1] + b[3]) else (b, a)
                        k = (si, up[4][1], lo[4][1])
                        need = up[3] + gap - lo[1]
                        if k not in found or need > found[k][1]:
                            found[k] = (round(t, 2), need, up[4][2], lo[4][2], S.raw.get('at'), up[1], lo[3])
        t += step
    return found


def main():
    path = os.environ['SPEC_JSON']
    spec = m2.load_spec()
    C.FONT_MODE = spec.get('font', 'bvp')
    st, en, total, _ = m2.timeline(spec, os.environ.get('DRY') == '1')
    step, gap = float(os.environ.get('STEP', 0.25)), float(os.environ.get('GAP', 16))
    fix = os.environ.get('AUTOFIX') == '1'
    for it in range(12 if fix else 1):
        found = scan(spec, st, total and en, total, step, gap)
        for (si, eu, el_), (tt, need, a, b, at, uptop, lobot) in sorted(found.items()):
            print(f'canh {si} (cau {at}) t={tt}: "{a}" sat/de "{b}" (thieu {int(need)}px)')
        print('lan', it, 'tong', len(found), 'cho')
        if not found or not fix:
            break
        for (si, eu, el_), (tt, need, a, b, at, uptop, lobot) in found.items():
            els = spec['scenes'][si]['el']
            lo, up = els[el_], els[eu]
            dy = (need + 4) / C.H
            if lo.get('type') != 'bars' and lobot / C.H + dy < 0.93:
                lo['y'] = round(float(lo.get('y', 0.5)) + dy, 4)
            elif up.get('type') != 'bars' and uptop / C.H - dy > 0.05:
                up['y'] = round(float(up.get('y', 0.5)) - dy, 4)
            else:
                print('  khong doi duoc', si, a, b)
    if fix:
        json.dump(spec, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        print('da ghi', path)
    sys.exit(1 if found else 0)


if __name__ == '__main__':
    main()
