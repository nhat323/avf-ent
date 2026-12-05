#!/usr/bin/env python3
"""Ve anh chart XAUUSD M30 + TPO theo phien, 1080x1080 (kieu chu duyet 01/12/2026).

Dung: python3 ve_tpo.py spec.json out.jpg
Xem README.md cung thu muc de biet cac truong cua spec. Mau: ../mau/mau_tpo_smc_chart.json, mau_tpo_ew_chart.json.
"""
import json, math, os, sys, urllib.request
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tpo  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = os.path.join(HERE, '..', 'fonts')
FONT_URL = 'https://raw.githubusercontent.com/google/fonts/main/ofl/inter/Inter%5Bopsz%2Cwght%5D.ttf'

BG = (183, 186, 195)
GRID_TXT = (60, 63, 70)
UP = (250, 250, 250)
DN = (20, 20, 22)
WICK = (30, 30, 32)
ORANGE = (230, 140, 50)
BLUE = (70, 100, 200)
RED = (205, 40, 40)
GREEN_BOX = (150, 205, 195)
RED_BOX = (232, 168, 178)
TPO_OUT = (140, 143, 150)
TPO_IN = (245, 245, 245)
TPO_LIVE = (232, 196, 80)
ZONE = {'blue': (120, 150, 215), 'red': (205, 110, 120), 'green': (110, 190, 150), 'gray': (150, 150, 160)}


def font(size, weight='Regular'):
    path = os.path.join(FONT_DIR, 'Inter.ttf')
    if not os.path.exists(path):
        os.makedirs(FONT_DIR, exist_ok=True)
        urllib.request.urlretrieve(FONT_URL, path)
    f = ImageFont.truetype(path, size)
    try:
        f.set_variation_by_name(weight)
    except Exception:
        pass
    return f


def nf(p):
    return str(int(round(p)))


def dashed(d, x0, y0, x1, y1, fill, width=1, dash=6, gap=5):
    L = math.hypot(x1 - x0, y1 - y0)
    if L == 0:
        return
    dx, dy = (x1 - x0) / L, (y1 - y0) / L
    s = 0.0
    while s < L:
        e = min(s + dash, L)
        d.line([(x0 + dx * s, y0 + dy * s), (x0 + dx * e, y0 + dy * e)], fill=fill, width=width)
        s = e + gap


def main(spec_path, out_path):
    sp = json.load(open(spec_path, encoding='utf-8'))
    W = H = int(sp.get('size', 1080))
    cs_all = sp.get('candles')
    if isinstance(cs_all, str):
        cs_all = tpo.load(os.path.join(os.path.dirname(os.path.abspath(spec_path)), cs_all))
    cs_all = tpo.clean(cs_all)
    T = [c['t'] for c in cs_all]
    i_from = T.index(sp['from']) if sp.get('from') in T else 0
    i_to = T.index(sp['to']) if sp.get('to') in T else len(T) - 1
    cs = cs_all[i_from:i_to + 1]
    T = [c['t'] for c in cs]
    n = len(cs)
    fut = int(sp.get('future', 20))

    def ix(v):
        if isinstance(v, (int, float)):
            return float(v)
        if v == 'end':
            return n - 1 + fut
        if v == 'now':
            return n - 1
        if isinstance(v, str) and v.startswith('+'):
            return n - 1 + float(v[1:])
        return float(T.index(v))

    ss = tpo.sessions(cs)
    npocs = tpo.naked_pocs(cs, ss)
    last = cs[-1]['c']
    od = sp.get('order') or {}

    # thang gia
    los = [c['l'] for c in cs] + [v for k, v in od.items() if k in ('sl', 'tp1', 'tp2', 'e1', 'e2')]
    his = [c['h'] for c in cs] + [v for k, v in od.items() if k in ('sl', 'tp1', 'tp2', 'e1', 'e2')]
    for z in sp.get('zones', []):
        los.append(z['lo']); his.append(z['hi'])
    pmin, pmax = (sp['scale'] if sp.get('scale') else (min(los), max(his)))
    pad = (pmax - pmin) * 0.06
    pmin, pmax = pmin - pad, pmax + pad

    L, TOP, BOT = 22, 120, H - 28
    R = W - 72                                   # duong ngang keo toi day
    CR = int(float(sp.get('candle_right', 0.63)) * W)   # mep phai vung nen
    xw = (CR - L) / n
    BX0 = CR + int(sp.get('box_gap', 26))        # hop lenh (pixel)
    BX1 = BX0 + int(sp.get('box_w', 150))

    def X(i):
        return L + (ix(i) + 0.5) * xw

    def Y(p):
        return TOP + (pmax - p) / (pmax - pmin) * (BOT - TOP)

    img = Image.new('RGB', (W, H), BG)
    d = ImageDraw.Draw(img)
    f_t = font(26, 'Bold'); f_lg = font(14); f_s = font(15, 'Medium'); f_ax = font(17); f_w = font(20, 'SemiBold')

    d.text((24, 26), sp.get('title', 'XAUUSD · M30 + TPO theo phiên'), font=f_t, fill=(15, 15, 18))
    d.text((24, 64), sp.get('legend', 'Xám: ngoài vùng giá trị · Trắng: vùng giá trị 70% · Vàng: phiên đang chạy · Cam: POC'), font=f_lg, fill=(55, 58, 66))

    # truc gia
    rng = pmax - pmin
    step = next(s for s in (1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500) if rng / s <= 9)
    axis = []
    p = math.ceil(pmin / step) * step
    while p <= pmax:
        axis.append(p)
        p += step

    # TPO profile tung phien
    late = []
    tw = xw * float(sp.get('tpo_w', 0.42))
    for s in ss:
        x0 = X(s['i0']) - xw / 2
        col_live = s['live'] and sp.get('live_yellow', True)
        for k, cnt in s['prof'].items():
            pr = k + 0.5
            inva = s['val'] <= pr <= s['vah']
            col = TPO_LIVE if col_live else (TPO_IN if inva else TPO_OUT)
            y0, y1 = Y(k + 1), Y(k)
            d.rectangle([x0, y0, x0 + cnt * tw, max(y1 - 0.5, y0)], fill=col)
        x1 = X(s['i1']) + xw / 2
        for pv in (s['vah'], s['val']):
            dashed(d, x0, Y(pv), x1, Y(pv), BLUE, 1, 4, 4)
        d.line([(x0, Y(s['poc'])), (x1, Y(s['poc']))], fill=ORANGE, width=2)
        if s['live']:
            d.line([(x1, Y(s['poc'])), (R, Y(s['poc']))], fill=ORANGE, width=1)
            late.append((Y(s['poc']), f"POC phiên {s['name']} {nf(s['poc'])}"))
    if sp.get('npoc', True):
        for q in npocs[-int(sp.get('npoc_max', 2)):]:
            y = Y(q['p'])
            d.line([(X(q['i0']), y), (R, y)], fill=ORANGE, width=2)
            late.append((y, f"nPOC {nf(q['p'])}"))

    # vung (OB, FVG...)
    for z in sp.get('zones', []):
        x0 = X(z['i0'] if 'i0' in z else z['t0']) - xw / 2
        x1 = X(z.get('i1', z.get('t1', 'now'))) + xw / 2
        col = ZONE.get(z.get('color', 'blue'), (150, 150, 160))
        ov = Image.new('RGBA', img.size, (0, 0, 0, 0))
        ImageDraw.Draw(ov).rectangle([x0, Y(z['hi']), x1, Y(z['lo'])], fill=col + (165,))
        img.paste(Image.alpha_composite(img.convert('RGBA'), ov).convert('RGB'))
        d = ImageDraw.Draw(img)
        if z.get('txt'):
            tc = (150, 30, 40) if z.get('color') == 'red' else (40, 60, 150)
            d.text((x0 - 4, (Y(z['hi']) + Y(z['lo'])) / 2), z['txt'], font=f_s, fill=tc, anchor='rm')

    # duong ngang
    for h in sp.get('hlines', []):
        y = Y(h['p'])
        x0 = X(h.get('i0', h.get('t0', 0)))
        x1 = X(h.get('i1', h.get('t1', 'now')))
        col = {'red': RED, 'blue': BLUE, 'black': (25, 25, 28), 'orange': ORANGE}.get(h.get('color', 'black'), (25, 25, 28))
        if h.get('dash', True):
            dashed(d, x0, y, x1, y, col, 1, 5, 4)
        else:
            d.line([(x0, y), (x1, y)], fill=col, width=2)
        if h.get('txt'):
            tx = h.get('tx', 'L')
            if tx == 'L':
                d.text((x0 - 5, y), h['txt'], font=f_s, fill=col, anchor='rm')
            elif tx == 'l':
                d.text((x0 + 3, y - 4), h['txt'], font=f_s, fill=col, anchor='ls')
            else:
                d.text((x1 - 3, y - 4), h['txt'], font=f_s, fill=col, anchor='rs')

    # nen
    bw = max(2.0, xw * 0.62)
    for i, c in enumerate(cs):
        x = X(i)
        d.line([(x, Y(c['h'])), (x, Y(c['l']))], fill=WICK, width=1)
        y0, y1 = sorted((Y(c['o']), Y(c['c'])))
        y1 = max(y1, y0 + 1)
        if c['c'] >= c['o']:
            d.rectangle([x - bw / 2, y0, x + bw / 2, y1], fill=UP, outline=WICK)
        else:
            d.rectangle([x - bw / 2, y0, x + bw / 2, y1], fill=DN, outline=DN)

    # gia hien tai
    yc = Y(last)
    dashed(d, X(0), yc, W - 150, yc, (70, 70, 75), 1, 3, 4)
    d.rectangle([W - 150, yc - 16, W - 58, yc + 16], fill=(34, 160, 90))
    d.text((W - 104, yc), f'{last:,.2f}', font=f_ax, fill=(255, 255, 255), anchor='mm')

    # hop lenh
    if od:
        bx0, bx1 = BX0, BX1
        side = od['side'].lower()
        e_far, e_near = (max(od['e1'], od['e2']), min(od['e1'], od['e2'])) if side == 'sell' else (min(od['e1'], od['e2']), max(od['e1'], od['e2']))
        ov = Image.new('RGBA', img.size, (0, 0, 0, 0))
        od_ = ImageDraw.Draw(ov)
        od_.rectangle([bx0, min(Y(od['sl']), Y(e_far)), bx1, max(Y(od['sl']), Y(e_far))], fill=RED_BOX + (235,))
        od_.rectangle([bx0, min(Y(e_near), Y(od['tp2'])), bx1, max(Y(e_near), Y(od['tp2']))], fill=GREEN_BOX + (235,))
        img = Image.alpha_composite(img.convert('RGBA'), ov).convert('RGB')
        d = ImageDraw.Draw(img)
        d.line([(bx0, Y(od['sl'])), (bx1, Y(od['sl']))], fill=(150, 60, 80), width=2)
        d.text(((bx0 + bx1) / 2, Y(od['sl']) + (-10 if side == 'sell' else 10)), f"SL {nf(od['sl'])}", font=f_w, fill=(30, 30, 30), anchor='md' if side == 'sell' else 'ma')
        dashed(d, bx0, Y(e_far), bx1, Y(e_far), (40, 40, 40), 1, 4, 3)
        dashed(d, bx0, Y(e_near), bx1, Y(e_near), (40, 40, 40), 1, 4, 3)
        lab = f"{'Sell' if side == 'sell' else 'Buy'} {nf(od['e1'])} - {nf(od['e2'])}"
        d.text((bx0 + 12, (Y(e_far) + Y(e_near)) / 2), lab, font=f_s, fill=(20, 20, 20), anchor='lm')
        dashed(d, bx0, Y(od['tp1']), bx1, Y(od['tp1']), (40, 40, 40), 1, 4, 3)
        # nhan TP: TP2 sat mep hop, TP1 canh duong TP1; gan nhau thi day TP1 ra phia kia duong
        sg = 1 if side == 'sell' else -1
        y2 = Y(od['tp2']) - sg * 30          # dinh nhan TP2 (sell: phia tren day hop)
        y1 = Y(od['tp1']) + sg * 4
        if sg == 1 and y1 + 26 > y2:
            y1 = Y(od['tp1']) - 28
        if sg == -1 and y1 - 26 < y2:
            y1 = Y(od['tp1']) + 4
        d.text((bx0 + 10, y1 if sg == 1 or y1 > Y(od['tp1']) else y1 - 22), f"TP1 {nf(od['tp1'])}", font=f_w, fill=(20, 20, 20))
        d.text((bx0 + 10, y2 if sg == 1 else Y(od['tp2']) + 6), f"TP2 {nf(od['tp2'])}", font=f_w, fill=(20, 20, 20))
        # mui ten du bao: 2 doan THANG net cham
        em = (od['e1'] + od['e2']) / 2
        r = abs(od['tp2'] - od['tp1'])
        P = [(X('now') + xw, Y(last)), (bx0 + 10, Y(em)), (bx0 + 0.82 * (bx1 - bx0), Y(od['tp2'] + (0.35 * r if side == 'sell' else -0.35 * r)))]
        for a, b in zip(P, P[1:]):
            dashed(d, a[0], a[1], b[0], b[1], (15, 15, 15), 3, 3, 6)
        (xa, ya), (xb, yb) = P[-2], P[-1]
        ang = math.atan2(yb - ya, xb - xa)
        for s_ in (-1, 1):
            d.line([(xb, yb), (xb - 14 * math.cos(ang + s_ * 0.45), yb - 14 * math.sin(ang + s_ * 0.45))], fill=(15, 15, 15), width=3)

    # nhan song / cau truc
    for w in sp.get('waves', []) + sp.get('labels', []):
        x = X(w.get('i', w.get('t')))
        col = RED if w.get('color') == 'red' else (20, 20, 22)
        above = w.get('above', True)
        y = Y(w['p']) + (-10 if above else 10)
        d.text((x, y), w['txt'], font=f_w if w.get('big', True) else f_s, fill=col, anchor='md' if above else 'ma')

    # nhan POC/nPOC (ve sau hop lenh de khong bi che), tren duong, can phai
    used = []
    for y, txt in late:
        yy = y - 4
        while any(abs(yy - u) < 18 for u in used):
            yy -= 18
        used.append(yy)
        d.text((R - 2, yy), txt, font=f_s, fill=ORANGE, anchor='rs')
    for p in axis:
        y = Y(p)
        if abs(y - yc) < 22 or any(abs(y - 10 - u) < 14 for u in used):
            continue
        d.text((W - 66, y), f'{p:,.2f}', font=f_ax, fill=GRID_TXT, anchor='rm')
    img.save(out_path, quality=92)
    print('ok', out_path, f'{n} nen', 'gia', last)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
