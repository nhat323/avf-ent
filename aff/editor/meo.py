#!/usr/bin/env python3
"""Bí mật đồ vật – carousel "Mẹo chọn đồ – lưu lại" 7 ảnh 1080×1350 (viết lại 05/12/2026 cho repo avf-ent).

Spec: {brand, title, sub, kicker?, tips:[5 × {icon, label?, h, b}], cta:{h, b, btn}}
icon: tem (nhãn chữ ≤4 ký tự trong ô xanh) | check | canh (tam giác cảnh báo) | giot | nhan | lop | thu |
      tien | dongho | sao | thuoc
Dùng: SPEC_JSON=<file|chuỗi> python3 aff/editor/meo.py → out/m1.jpg … m7.jpg + out/qc.jpg
"""
import json, os, re, sys, unicodedata
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1350
HERE = os.path.dirname(os.path.abspath(__file__))
FD = os.path.join(HERE, 'fonts')
OUT = os.environ.get('OUT_DIR', 'out')
BG = (255, 247, 232)
INK = (27, 27, 31)
RED = (232, 69, 44)
GREEN = (46, 125, 91)
MUTED = (112, 102, 92)
LINE = (232, 223, 207)
X0 = 90
MAXW = 900


def F(size, var='Black'):
    f = ImageFont.truetype(os.path.join(FD, 'Montserrat.ttf'), size)
    try:
        f.set_variation_by_name(var)
    except Exception:
        pass
    return f


def clean(s):
    s = unicodedata.normalize('NFC', str(s or ''))
    # bỏ emoji (Montserrat không có) – mũi tên/hand vẽ riêng
    return re.sub(r'[\U0001F000-\U0001FAFF☀-➿️]', '', s).strip()


def wrap(d, text, f, maxw):
    out, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=f) > maxw and cur:
            out.append(cur)
            cur = w
        else:
            cur = t
    if cur:
        out.append(cur)
    return out


def fit_lines(d, text, var, size, minsize, maxw, maxlines):
    while True:
        f = F(size, var)
        ls = wrap(d, text, f, maxw)
        if len(ls) <= maxlines or size <= minsize:
            return f, ls, size
        size -= 4


def spaced(d, xy, text, f, fill, sp):
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=f, fill=fill)
        x += d.textlength(ch, font=f) + sp


def frame(i, n, brand):
    im = Image.new('RGB', (W, H), BG)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([40, 40, W - 40, H - 40], radius=44, outline=LINE, width=4)
    spaced(d, (X0, 92), brand.upper(), F(31, 'ExtraBold'), RED, 5)
    pg = f'{i}/{n}'
    f = F(31, 'ExtraBold')
    d.text((W - X0 - d.textlength(pg, font=f), 90), pg, font=f, fill=MUTED)
    cx = W / 2 - (n - 1) * 14
    for k in range(n):
        x = cx + k * 28
        d.ellipse([x - 7, 1283, x + 7, 1297], fill=RED if k == i - 1 else (221, 214, 202))
    return im, d


def arrow_right(d, x, y, col, s=1.0):
    d.line([(x, y), (x + 22 * s, y)], fill=col, width=int(5 * s))
    d.polygon([(x + 16 * s, y - 9 * s), (x + 30 * s, y), (x + 16 * s, y + 9 * s)], fill=col)


def hand_down(d, x, y, col):
    # bàn tay chỉ xuống đơn giản
    d.rounded_rectangle([x - 15, y - 34, x + 15, y + 4], radius=10, fill=col)
    d.rounded_rectangle([x - 6, y - 6, x + 6, y + 30], radius=6, fill=col)
    d.rounded_rectangle([x + 10, y - 30, x + 22, y - 8], radius=6, fill=col)


def icon(im, kind, label, cx, cy, r=118):
    d = ImageDraw.Draw(im)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255), outline=INK, width=8)
    k = (kind or 'check').lower()
    if k == 'tem':
        t = clean(label or 'OK')[:5]
        f = F(64, 'Black')
        while d.textlength(t, font=f) > r * 1.18 and f.size > 30:
            f = F(f.size - 4, 'Black')
        tw = d.textlength(t, font=f)
        bw = max(tw + 44, r * 1.15)
        d.rounded_rectangle([cx - bw / 2, cy - 48, cx + bw / 2, cy + 48], radius=18, fill=GREEN)
        d.text((cx, cy + 2), t, font=f, fill=(255, 255, 255), anchor='mm')
    elif k == 'canh':
        d.polygon([(cx, cy - 64), (cx + 70, cy + 52), (cx - 70, cy + 52)], fill=(240, 190, 72), outline=INK, width=7)
        d.line([(cx, cy - 18), (cx, cy + 16)], fill=INK, width=12)
        d.ellipse([cx - 7, cy + 26, cx + 7, cy + 40], fill=INK)
    elif k == 'giot':
        d.polygon([(cx, cy - 66), (cx + 40, cy + 2), (cx - 40, cy + 2)], fill=(116, 186, 232))
        d.ellipse([cx - 44, cy - 22, cx + 44, cy + 64], fill=(116, 186, 232), outline=INK, width=6)
        d.line([(cx, cy - 66), (cx + 41, cy - 2)], fill=INK, width=6)
        d.line([(cx, cy - 66), (cx - 41, cy - 2)], fill=INK, width=6)
        d.rectangle([cx - 36, cy - 14, cx + 36, cy + 4], fill=(116, 186, 232))
    elif k == 'nhan':
        d.polygon([(cx - 60, cy - 40), (cx + 30, cy - 40), (cx + 66, cy), (cx + 30, cy + 40), (cx - 60, cy + 40)],
                  fill=(240, 190, 72), outline=INK, width=6)
        d.ellipse([cx + 14, cy - 10, cx + 34, cy + 10], fill=(255, 255, 255), outline=INK, width=4)
        d.line([(cx - 40, cy - 8), (cx - 2, cy - 8)], fill=INK, width=6)
        d.line([(cx - 40, cy + 12), (cx - 14, cy + 12)], fill=INK, width=6)
    elif k == 'lop':
        for j, col in enumerate([(116, 186, 232), GREEN, RED]):
            y = cy + 34 - j * 30
            d.polygon([(cx - 66, y), (cx, y - 26), (cx + 66, y), (cx, y + 26)], fill=col, outline=INK, width=5)
    elif k == 'thu':
        d.ellipse([cx - 52, cy - 56, cx + 26, cy + 22], fill=(220, 236, 248), outline=INK, width=9)
        d.line([(cx + 16, cy + 12), (cx + 56, cy + 52)], fill=INK, width=16)
    elif k == 'tien':
        d.ellipse([cx - 58, cy - 58, cx + 58, cy + 58], fill=(240, 190, 72), outline=INK, width=7)
        d.text((cx, cy + 2), 'đ', font=F(80, 'Black'), fill=INK, anchor='mm')
    elif k == 'dongho':
        d.ellipse([cx - 62, cy - 62, cx + 62, cy + 62], fill=(255, 255, 255), outline=INK, width=8)
        d.line([(cx, cy), (cx, cy - 40)], fill=INK, width=9)
        d.line([(cx, cy), (cx + 30, cy + 14)], fill=RED, width=9)
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=INK)
    elif k == 'sao':
        import math
        pts = []
        for j in range(10):
            a = -math.pi / 2 + j * math.pi / 5
            rr = 66 if j % 2 == 0 else 28
            pts.append((cx + rr * math.cos(a), cy + 6 + rr * math.sin(a)))
        d.polygon(pts, fill=(240, 190, 72), outline=INK, width=6)
    elif k == 'thuoc':
        d.rounded_rectangle([cx - 72, cy - 26, cx + 72, cy + 26], radius=8, fill=(240, 190, 72), outline=INK, width=6)
        for j in range(7):
            x = cx - 54 + j * 18
            d.line([(x, cy - 24), (x, cy - (2 if j % 2 else -6))], fill=INK, width=4)
    else:   # check
        d.line([(cx - 52, cy + 4), (cx - 14, cy + 42), (cx + 56, cy - 40)], fill=GREEN, width=22, joint='curve')


def cover(spec, n, brand):
    im, d = frame(1, n, brand)
    d.text((X0, 300), clean(spec.get('kicker') or 'LƯU LẠI TRƯỚC KHI MUA').upper(), font=F(40, 'ExtraBold'), fill=RED)
    f, ls, sz = fit_lines(d, clean(spec.get('title')), 'Black', 112, 72, MAXW, 4)
    y = 385
    for l in ls:
        d.text((X0, y), l, font=f, fill=INK)
        y += int(sz * 1.12)
    sub = clean(spec.get('sub'))
    if sub:
        fs = F(46, 'SemiBold')
        sl = wrap(d, sub, fs, 760)[:3]
        ys = max(y + 60, 1060 - len(sl) * 62 - 70)
        for l in sl:
            d.text((X0, ys), l, font=fs, fill=MUTED)
            ys += 62
    d.rounded_rectangle([X0, 1110, X0 + 440, 1194], radius=42, fill=INK)
    fb = F(36, 'ExtraBold')
    t = 'Vuốt sang xem'
    tw = d.textlength(t, font=fb)
    x = X0 + (440 - tw - 40) / 2
    d.text((x, 1152), t, font=fb, fill=(255, 255, 255), anchor='lm')
    arrow_right(d, x + tw + 12, 1153, (255, 255, 255), 0.9)
    return im


def tip(spec, i, n, brand, tp):
    im, d = frame(i, n, brand)
    d.text((X0 - 6, 178), str(i - 1), font=F(150, 'Black'), fill=RED)
    icon(im, tp.get('icon'), tp.get('label'), 840, 300)
    f, ls, sz = fit_lines(d, clean(tp.get('h')), 'Black', 70, 54, MAXW - 40, 3)
    y = 495
    for l in ls:
        d.text((X0, y), l, font=f, fill=INK)
        y += int(sz * 1.2)
    fb, bl, bs = fit_lines(d, clean(tp.get('b')), 'Medium', 46, 38, 800, 7)
    y += 70
    for l in bl:
        d.text((X0, y), l, font=fb, fill=INK)
        y += int(bs * 1.55)
    return im


def cta(spec, n, brand):
    c = spec.get('cta') or {}
    im, d = frame(n, n, brand)
    f, ls, sz = fit_lines(d, clean(c.get('h') or 'Lưu lại, gửi cho người cần'), 'Black', 78, 58, MAXW, 3)
    y = 290
    for l in ls:
        d.text((X0, y), l, font=f, fill=INK)
        y += int(sz * 1.13)
    fb, bl, bs = fit_lines(d, clean(c.get('b')), 'Bold', 44, 36, 820, 5)
    box_top = max(y + 120, 640)
    box_h = 80 + len(bl) * int(bs * 1.42)
    d.rounded_rectangle([X0, box_top, W - X0, box_top + box_h], radius=30, fill=(255, 255, 255), outline=INK, width=6)
    yy = box_top + 40
    for l in bl:
        d.text((X0 + 40, yy), l, font=fb, fill=INK)
        yy += int(bs * 1.42)
    by = box_top + box_h + 70
    d.rounded_rectangle([X0, by, W - X0, by + 108], radius=54, fill=RED)
    btn = clean(c.get('btn') or 'Link ở bình luận')
    ft = F(48, 'ExtraBold')
    tw = d.textlength(btn, font=ft)
    x = (W - tw - 50) / 2
    d.text((x, by + 54), btn, font=ft, fill=(255, 255, 255), anchor='lm')
    hand_down(d, x + tw + 34, by + 54, (255, 255, 255))
    return im


def main():
    s = os.environ.get('SPEC_JSON', '')
    if not s:
        sys.exit('thieu SPEC_JSON')
    if os.path.exists(s):
        s = open(s, encoding='utf-8').read()
    spec = json.loads(s)
    if isinstance(spec, str):
        spec = json.loads(spec)
    tips = [t for t in (spec.get('tips') or []) if t.get('h')][:8]
    if len(tips) < 3:
        sys.exit('can it nhat 3 meo')
    brand = clean(spec.get('brand') or 'BÍ MẬT ĐỒ VẬT')
    n = len(tips) + 2
    os.makedirs(OUT, exist_ok=True)
    pages = [cover(spec, n, brand)] + [tip(spec, k + 2, n, brand, t) for k, t in enumerate(tips)] + [cta(spec, n, brand)]
    for k, p in enumerate(pages):
        p.save(os.path.join(OUT, f'm{k + 1}.jpg'), quality=92)
    cols = 4
    rows = (n + cols - 1) // cols
    sheet = Image.new('RGB', (cols * 360, rows * 450), 'white')
    for k, p in enumerate(pages):
        sheet.paste(p.resize((360, 450)), ((k % cols) * 360, (k // cols) * 450))
    sheet.save(os.path.join(OUT, 'qc.jpg'), quality=85)
    print('ok', n, 'anh')


if __name__ == '__main__':
    main()
