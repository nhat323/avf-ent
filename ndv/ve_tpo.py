#!/usr/bin/env python3
"""Ảnh 1: chart XAUUSD M30 + TPO theo phiên, 1080×1080 (viết lại 05/12/2026, bám mẫu đã đăng 04/12 19h).

Dùng:  python3 ndv/ve_tpo.py spec.json out.jpg

spec (mọi giá viết số thật, chỉ số nến i đếm từ 0 trong "candles"):
{
  "title": "XAUUSD · M30 · SMC + TPO theo phiên Á / Âu / Mỹ",
  "sub":   (mặc định dòng chú thích màu),
  "candles": [{t:"dd/mm HH:MM",o,h,l,c}, ...],      # ~50–80 nến, bắt đầu đầu phiên Á 06:00
  "price": 3657.81,                                  # mặc định = close nến cuối
  "labels": [{"i":52,"p":3753,"tx":"LH","pos":"above"|"below","color":"k"|"r"}],
  "waves":  [... giống labels; mặc định color k, "(A)(B)(C)" nên color "r"],
  "hlines": [{"p":3692,"i0":58,"i1":null,"tx":"BSL $$$ 3692","tpos":"L"|"l"|"r","style":"dash"|"solid"|"dot","color":"k"|"r"|"b"}],
  "zones":  [{"p0":3684,"p1":3691,"i0":58,"kind":"ob"|"fvg","tx":"OB 3684 - 3691"}],
  "trade":  {"side":"sell"|"buy","e1":3672,"e2":3679,"sl":3696,"tp1":3622,"tp2":3608,"tx":"Sell 3672-3679"},
  "tpo": true,                                       # vẽ hồ sơ TPO, VAH/VAL, POC, nPOC
  "cur_name": null                                   # tên phiên đang chạy, mặc định tự tính
}
"tpos": L = chữ bên trái điểm đầu (ngang đường), l = chữ dưới đường từ điểm đầu, r = chữ sau điểm cuối.
"""
import json
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tpo as T  # noqa: E402

S = 1080
BG = (178, 181, 190)
XL, XR = 25, 946          # mép trái/phải vùng vẽ
YT, YB = 121, 1030        # mép trên/dưới vùng vẽ
EXTRA = 29                # số ô nến tương lai (chỗ hộp lệnh + nhãn)
INK = (20, 22, 28)
CAN_DEN = (12, 12, 14)
TPO_XAM = (151, 154, 161)
TPO_TRANG = (241, 242, 246)
TPO_VANG = (238, 195, 58)
CAM = (232, 132, 42)
XANH_VA = (52, 82, 168)
HOP_DO = (222, 166, 177)
HOP_XANH = (160, 199, 198)
OB_MAU = (140, 162, 199)
FVG_MAU = (190, 147, 154)
GIA_XANH = (34, 160, 90)
DUONG_GIA = (86, 89, 98)
MAU = {'k': (28, 30, 36), 'r': (196, 32, 52), 'b': (38, 74, 172), 'o': CAM, 'g': (60, 62, 70)}
SUB_MAC_DINH = 'Xám: ngoài vùng giá trị · Trắng: vùng giá trị 70% · Vàng: phiên đang chạy · Cam: POC'

FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts')
_fc = {}


def F(w, s):
    k = (w, s)
    if k not in _fc:
        fn = {'R': 'Inter-Regular.otf', 'M': 'Inter-Medium.otf', 'S': 'Inter-SemiBold.otf', 'B': 'Inter-Bold.otf'}[w]
        _fc[k] = ImageFont.truetype(os.path.join(FD, fn), s)
    return _fc[k]


def mau(c, mac=INK):
    if c is None:
        return mac
    if isinstance(c, (list, tuple)):
        return tuple(c)
    return MAU.get(c, mac)


def gach(d, x0, x1, y, col, on=5, off=4, w=1):
    x = x0
    while x < x1:
        d.line([(x, y), (min(x + on - 1, x1), y)], fill=col, width=w)
        x += on + off


def ve(spec, out):
    nen = [c for c in spec['candles'] if c['h'] - c['l'] >= 0.5]
    if spec['candles'] and nen[-1] is not spec['candles'][-1]:
        nen.append(spec['candles'][-1])
    n = len(nen)
    gia = float(spec.get('price') or nen[-1]['c'])
    tr = spec.get('trade') or {}
    ps = [c['h'] for c in nen] + [c['l'] for c in nen] + [gia]
    for k in ('sl', 'tp1', 'tp2', 'e1', 'e2'):
        if tr.get(k) is not None:
            ps.append(float(tr[k]))
    for z in spec.get('zones', []):
        ps += [z['p0'], z['p1']]
    hi, lo = max(ps), min(ps)
    if spec.get('scale'):
        lo, hi = spec['scale']
    pad = 0.047 * (hi - lo)
    hi += pad
    lo -= pad
    dx = (XR - XL) / (n + EXTRA)

    def X(i):
        return XL + (i + 0.5) * dx

    def Y(p):
        return YT + (hi - p) * (YB - YT) / (hi - lo)

    END = X(n - 1) + 1.6 * dx          # mép phải đường/vùng trên nến
    BX0, BX1 = X(n + 1.9), X(n + 17.7)  # hộp lệnh
    POC_X1 = XR - 53                   # nPOC/POC phiên chạy kéo tới đây, nhãn sau đó

    im = Image.new('RGB', (S, S), BG)
    d = ImageDraw.Draw(im)
    d.text((33, 40), spec.get('title', 'XAUUSD · M30 · TPO theo phiên'), font=F('B', 21), fill=INK, anchor='ls')
    d.text((33, 64), spec.get('sub') or SUB_MAC_DINH, font=F('M', 14), fill=(52, 55, 63), anchor='ls')

    # thang giá bên phải
    rng = hi - lo
    buoc = 25 if rng < 260 else (50 if rng < 520 else 100)
    p = math.ceil(lo / buoc) * buoc
    while p <= hi:
        y = Y(p)
        if YT - 8 < y < YB + 26:
            d.text((1027, y), f'{p:,.2f}', font=F('M', 16.5), fill=INK, anchor='rm')
        p += buoc

    sess = T.cac_phien(nen) if spec.get('tpo', True) else []
    rows = (YB - YT) / (hi - lo)   # px cho 1 USD

    # 1) hồ sơ TPO (dưới nến)
    for k, s in enumerate(sess):
        dang = (k == len(sess) - 1)
        xs = X(s['i0']) - 0.5 * dx
        for p_, c in s['dem'].items():
            if dang:
                col = TPO_VANG
            else:
                col = TPO_TRANG if s['val'] <= p_ < s['vah'] else TPO_XAM
            y0 = Y(p_ + 1) + 0.5
            y1 = Y(p_) - 0.5
            if rows < 2.2:
                y1 = Y(p_)
            d.rectangle([round(xs), round(y0), round(xs + c * 0.39 * dx) - 1, max(round(y0), round(y1) - 1)], fill=col)
    # 2) VAH/VAL + POC
    for k, s in enumerate(sess):
        dang = (k == len(sess) - 1)
        xs = X(s['i0']) - 0.5 * dx
        xe = min(X(s['i1']) + 2 * dx, END) if not dang else END
        for p_ in (s['vah'], s['val']):
            gach(d, round(xs), round(xe), round(Y(p_)), XANH_VA, 6, 4)
        y = round(Y(s['poc'] + 0.5))
        if dang or s['npoc']:
            d.line([(round(xs), y), (POC_X1, y)], fill=CAM, width=2)
        else:
            d.line([(round(xs), y), (round(min(X(s['i1']) + 3 * dx, END + dx)), y)], fill=CAM, width=2)
    # 3) đường giá hiện tại
    yg = round(Y(gia))
    gach(d, XL, XR, yg, DUONG_GIA, 3, 3)

    hoan = []  # chữ vẽ sau nến để không bị nến che

    def tx_(*a, **k):
        hoan.append((a, k))

    # 4) vùng OB/FVG
    for z in spec.get('zones', []):
        kind = z.get('kind', 'ob')
        col = tuple(z['fill']) if z.get('fill') else (OB_MAU if kind == 'ob' else FVG_MAU)
        x0 = X(z.get('i0', n - 8)) + 0.5 * dx
        x1 = X(z['i1']) if z.get('i1') is not None else END
        ya, yb = sorted((Y(z['p0']), Y(z['p1'])))
        d.rectangle([round(x0), round(ya), round(x1), round(yb)], fill=col)
        if z.get('tx'):
            tc = mau(z.get('color'), MAU['b'] if kind == 'ob' else MAU['r'])
            tx_((round(x0) - 18, (ya + yb) / 2), z['tx'], font=F('S', 12.5), fill=tc, anchor='rm')

    # 5) đường ngang (BSL/SSL/BOS/Fibo/mức sai đếm)
    for h in spec.get('hlines', []):
        y = round(Y(h['p']))
        x0 = X(h['i0']) if h.get('i0') is not None else X(n - 10)
        x1 = X(h['i1']) if h.get('i1') is not None else END
        col = mau(h.get('color'), (24, 26, 32))
        st = h.get('style', 'dash')
        if st == 'solid':
            d.line([(round(x0), y), (round(x1), y)], fill=col, width=1)
        elif st == 'dot':
            gach(d, round(x0), round(x1), y, col, 1, 2)
        else:
            gach(d, round(x0), round(x1), y, col, 5, 3)
        if h.get('tx'):
            tp = h.get('tpos', 'L')
            tc = mau(h.get('tcolor') or h.get('color'), (34, 36, 42))
            f = F('S', 12.5)
            if tp == 'L':
                tx_((round(x0) - 4, y), h['tx'], font=f, fill=tc, anchor='rm')
            elif tp == 'l':
                tx_((round(x0) + 3, y + 4), h['tx'], font=f, fill=tc, anchor='lt')
            elif tp == 'a':
                tx_((round(x0) + 3, y - 4), h['tx'], font=f, fill=tc, anchor='lb')
            else:
                tx_((round(x1) + 5, y), h['tx'], font=f, fill=tc, anchor='lm')

    # 6) nến
    bw = max(3, round(0.78 * dx))
    for i, c in enumerate(nen):
        x = round(X(i))
        xa, xb = x - bw // 2, x - bw // 2 + bw - 1
        d.line([(x, round(Y(c['h']))), (x, round(Y(c['l'])))], fill=CAN_DEN, width=1)
        cc = gia if i == n - 1 else c['c']
        y0, y1 = sorted((round(Y(c['o'])), round(Y(cc))))
        if y1 - y0 < 1:
            y1 = y0 + 1
        if cc >= c['o']:
            d.rectangle([xa, y0, xb, y1], fill=(255, 255, 255), outline=CAN_DEN)
        else:
            d.rectangle([xa, y0, xb, y1], fill=CAN_DEN)

    for a_, k_ in hoan:
        d.text(*a_, **k_)

    # 7) nhãn POC/nPOC bên phải
    used = []
    for k, s in enumerate(sess):
        dang = (k == len(sess) - 1)
        if not (dang or s['npoc']):
            continue
        y = round(Y(s['poc'] + 0.5))
        tx = (f"POC phiên {spec.get('cur_name') or s['ten']} {s['poc']}" if dang else f"nPOC {s['poc']}")
        if any(abs(y - u) < 16 for u in used) or abs(y - yg) < 20:
            continue
        used.append(y)
        d.text((POC_X1 + 5, y), tx, font=F('S', 14.5), fill=CAM, anchor='lm')

    # 8) hộp lệnh
    if tr:
        sell = tr.get('side', 'sell') == 'sell'
        e1, e2 = float(tr['e1']), float(tr['e2'])
        near, far = (min(e1, e2), max(e1, e2)) if sell else (max(e1, e2), min(e1, e2))
        sl, tp1, tp2 = float(tr['sl']), float(tr['tp1']), float(tr['tp2'])
        x0, x1 = round(BX0), round(BX1)
        ya, yb = sorted((Y(sl), Y(far)))
        d.rectangle([x0, round(ya), x1, round(yb)], fill=HOP_DO)
        tp_edge = tp2 - (pad if sell else -pad)
        ya2, yb2 = sorted((Y(near), Y(tp_edge)))
        d.rectangle([x0, round(max(YT, ya2)), x1, round(min(YB, yb2))], fill=HOP_XANH)
        for e in (near, far):
            gach(d, x0, x1, round(Y(e)), (36, 30, 36), 4, 3)
        ysl = round(Y(sl))
        d.line([(x0, ysl), (x1, ysl)], fill=(30, 24, 30), width=2)
        f = F('M', 16.5)
        if sell:
            d.text(((x0 + x1) / 2, ysl - 10), f'SL {fmt(sl)}', font=f, fill=INK, anchor='md')
        else:
            d.text(((x0 + x1) / 2, ysl + 10), f'SL {fmt(sl)}', font=f, fill=INK, anchor='ma')
        tx = tr.get('tx') or f"{'Sell' if sell else 'Buy'} {fmt(min(e1, e2))}-{fmt(max(e1, e2))}"
        sg = 1 if sell else -1
        pts = [(X(n - 1), Y(gia)), (x0 + 8, Y(far) - sg * 12), (x1 - 15, Y(tp2))]
        ym = (Y(near) + Y(far)) / 2
        # nhãn giữa 2 giá vào: né đường mũi tên (đoạn 2 cắt ngang khe)
        (ax, ay), (bx, by) = pts[1], pts[2]
        xc = ax + (bx - ax) * (ym - ay) / (by - ay) if by != ay else ax
        lx = x0 + 14
        tw = F('S', 16).getlength(tx)
        if lx + 6 < xc < lx + tw + 8:
            lx = min(xc + 12, x1 - tw - 4)
        d.text((lx, ym), tx, font=F('S', 16), fill=INK, anchor='lm')
        y1 = round(Y(tp1))
        gach(d, x0, x1, y1, (22, 46, 52), 1, 2)
        d.text((x0 + 11, y1 + sg * 17), f'TP1 {fmt(tp1)}', font=f, fill=INK, anchor='lm')
        d.text((x0 + 11, Y(tp2) + sg * 23), f'TP2 {fmt(tp2)}', font=f, fill=INK, anchor='lm')
        # mũi tên dự báo: 2 đoạn thẳng nét chấm
        cham(d, pts)

    # 9) nhãn sóng / cấu trúc
    for lb in spec.get('labels', []) + spec.get('waves', []):
        i = lb['i']
        p = float(lb['p'])
        x = X(i)
        col = mau(lb.get('color'), (24, 26, 32))
        sz = lb.get('size', 16)
        if lb.get('pos', 'above') == 'above':
            d.text((x, Y(p) - 20), lb['tx'], font=F('M', sz), fill=col, anchor='md')
        else:
            d.text((x, Y(p) + 21), lb['tx'], font=F('M', sz), fill=col, anchor='ma')

    # 10) ô giá hiện tại
    d.rectangle([950, yg - 17, 1045, yg + 17], fill=GIA_XANH)
    d.text((997.5, yg), f'{gia:,.2f}', font=F('S', 16), fill=(255, 255, 255), anchor='mm')
    im.save(out, quality=93)
    return {'n': n, 'lo': lo, 'hi': hi, 'sess': [{k: v for k, v in s.items() if k != 'dem'} for s in sess]}


def fmt(v):
    v = float(v)
    return str(int(round(v))) if abs(v - round(v)) < 0.05 else f'{v:.1f}'


def cham(d, pts, buoc=10, r=1.6):
    """Đường nét chấm tròn qua các điểm, đầu mũi tên ở cuối."""
    du = 0.0
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
        L = math.hypot(xb - xa, yb - ya)
        t = du
        while t < L - 12 or ((xa, ya), (xb, yb)) != (pts[-2], pts[-1]) and t < L:
            x, y = xa + (xb - xa) * t / L, ya + (yb - ya) * t / L
            d.ellipse([x - r, y - r, x + r, y + r], fill=(0, 0, 0))
            t += buoc
        du = t - L
    (xa, ya), (xb, yb) = pts[-2], pts[-1]
    L = math.hypot(xb - xa, yb - ya)
    ux, uy = (xb - xa) / L, (yb - ya) / L
    a = (xb, yb)
    b = (xb - 11 * ux + 4.5 * uy, yb - 11 * uy - 4.5 * ux)
    c = (xb - 11 * ux - 4.5 * uy, yb - 11 * uy + 4.5 * ux)
    d.polygon([a, b, c], fill=(0, 0, 0))


if __name__ == '__main__':
    sp = json.load(open(sys.argv[1], encoding='utf-8'))
    info = ve(sp, sys.argv[2])
    print(json.dumps(info, ensure_ascii=False))
