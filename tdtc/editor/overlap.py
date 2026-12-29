#!/usr/bin/env python3
"""Soát chữ/hình đè nhau (29/12/2026 – chủ: "chữ và hình nhiều khi vẫn bị đè lên nhau").
Chạy từng khung (mặc định 0,25 s), lấy khung bao phần nhìn thấy của mọi chữ/ảnh đã vào xong, báo cặp đè nhau:
chữ–chữ (khác phần tử), chữ–hình (cut/card/vcard/article/badge/bars). Không dựng video.
  SPEC_JSON=tdtc/spec/<job>.json python3 tdtc/editor/overlap.py   (STEP=0.25, PAD=6 px)
Thoát mã 1 nếu còn chỗ đè.
"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import motion2 as m2
import collage as C

TXT = ('words', 'big')
IMG = ('cut', 'card', 'vcard', 'article', 'badge')


def main():
    spec = m2.load_spec()
    C.FONT_MODE = spec.get('font', 'bvp')
    st, en, total, _ = m2.timeline(spec, os.environ.get('DRY') == '1')
    scenes = C.build(spec, st, en, total)
    step, pad = float(os.environ.get('STEP', 0.25)), float(os.environ.get('PAD', 6))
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
            for i in range(len(bx)):
                for j in range(i + 1, len(bx)):
                    a, b = bx[i], bx[j]
                    ta, tb = a[4], b[4]
                    if ta[1] == tb[1]:
                        continue
                    if not ((ta[0] in TXT) or (tb[0] in TXT)):
                        continue
                    if ta[0] in IMG and tb[0] in IMG:
                        continue
                    ix = min(a[2], b[2]) - max(a[0], b[0]) - pad
                    iy = min(a[3], b[3]) - max(a[1], b[1]) - pad
                    if ix > 0 and iy > 0:
                        k = (si, S.raw.get('at'), ta[2], tb[2])
                        if k not in found:
                            found[k] = (round(t, 2), int(ix), int(iy))
        t += step
    for (si, at, a, b), (tt, ix, iy) in sorted(found.items()):
        print(f'canh {si} (cau {at}) t={tt}: "{a}" de "{b}" ({ix}x{iy}px)')
    print('tong', len(found), 'cho de')
    sys.exit(1 if found else 0)


if __name__ == '__main__':
    main()
