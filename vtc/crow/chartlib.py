"""Vẽ chart kiểu Crow Concept (nền xám, nến đen trắng) – dùng chung cho kênh Elliott+Fibo và SMC+Liquidity."""
import json, math
from PIL import Image, ImageDraw, ImageFont

S = 2
W, H = 1080 * S, 1350 * S
BG, INK = (182, 186, 194), (20, 20, 24)
BLUE, RED, GREEN, GREY = (40, 90, 220), (200, 50, 60), (25, 130, 95), (90, 92, 100)
SER = '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
MON = '/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'


def M(sz, w='SemiBold'):
    f = ImageFont.truetype(MON, int(sz * S)); f.set_variation_by_name(w); return f


def SF(sz):
    return ImageFont.truetype(SER, int(sz * S))


def vn(p, dec=0):
    s = f'{p:,.{dec}f}'
    return s.replace(',', 'X').replace('.', ',').replace('X', '.')


class Chart:
    def __init__(self, candles, lo, hi, fut=28, title='', sub='', brand='CrowConcept'):
        self.c = candles; self.n = len(candles); self.fut = fut
        self.idx = {x['t']: i for i, x in enumerate(candles)}
        self.im = Image.new('RGB', (W, H), BG)
        self.d = ImageDraw.Draw(self.im, 'RGBA')
        self.X0, self.X1, self.Y0, self.Y1 = 30 * S, 940 * S, 250 * S, 1180 * S
        self.lo, self.hi = lo, hi
        self.cw = (self.X1 - self.X0 - 40 * S) / (self.n + fut)
        self.title, self.sub, self.brand = title, sub, brand
        self.top = []  # vẽ sau cùng

    def py(self, p): return self.Y1 - (p - self.lo) / (self.hi - self.lo) * (self.Y1 - self.Y0)
    def px(self, i):
        if isinstance(i, str): i = self.idx[i]
        return self.X0 + 20 * S + (i + 0.5) * self.cw

    # ---- nền
    def axis(self, step=10):
        d = self.d
        p = math.ceil(self.lo / step) * step
        while p <= self.hi:
            d.text((W - 18 * S, self.py(p)), f'{p:,.1f}', font=M(17, 'Medium'), fill=(70, 72, 80), anchor='rm')
            p += step
        d.line([(self.X1 + 8 * S, self.Y0 - 40 * S), (self.X1 + 8 * S, self.Y1 + 30 * S)], fill=(150, 154, 162), width=S)

    def zone(self, i0, i1, p0, p1, fill, label=None, lcol=INK, lpos='l'):
        x0, x1 = self.px(i0), self.px(i1)
        self.d.rectangle([x0, self.py(max(p0, p1)), x1, self.py(min(p0, p1))], fill=fill)
        if label:
            y = self.py((p0 + p1) / 2)
            if lpos == 'l': self.d.text((x0 + 8 * S, y), label, font=M(16, 'Bold'), fill=lcol, anchor='lm')
            else: self.d.text((x1 - 8 * S, y), label, font=M(16, 'Bold'), fill=lcol, anchor='rm')

    def position(self, entry, sl, tp, i0=None, i1=None):
        i0 = self.n + 6 if i0 is None else i0; i1 = self.n + self.fut - 1 if i1 is None else i1
        x0, x1 = self.px(i0), self.px(i1)
        up = tp > entry
        self.d.rectangle([x0, self.py(max(tp, entry)), x1, self.py(min(tp, entry))], fill=(70, 170, 160, 120))
        self.d.rectangle([x0, self.py(max(sl, entry)), x1, self.py(min(sl, entry))], fill=(230, 120, 140, 110))

    def candles(self):
        d = self.d; cw = self.cw
        for i, k in enumerate(self.c):
            x = self.px(i)
            d.line([(x, self.py(k['h'])), (x, self.py(k['l']))], fill=INK, width=S)
            a, b = sorted([self.py(k['o']), self.py(k['c'])])
            box = [x - cw * .32, a, x + cw * .32, max(b, a + S)]
            if k['c'] >= k['o']: d.rectangle(box, outline=INK, width=S, fill=BG)
            else: d.rectangle(box, fill=INK)

    # ---- nét
    def dash(self, p, i0, i1, col, label=None, lpos='l', size=17, gap=12, w=1):
        y = self.py(p); x0, x1 = self.px(i0), self.px(i1)
        xx = x0
        while xx < x1:
            self.d.line([(xx, y), (min(xx + gap // 2 * S, x1), y)], fill=col, width=w * S); xx += gap * S
        if label:
            if lpos == 'l': self.top.append(('t', (x0 + 4 * S, y - 5 * S), label, M(size), col, 'lb'))
            elif lpos == 'r': self.top.append(('t', (x1 - 4 * S, y - 5 * S), label, M(size), col, 'rb'))
            elif lpos == 'rb': self.top.append(('t', (x1 - 4 * S, y + 6 * S), label, M(size), col, 'rt'))
            else: self.top.append(('t', (x0 + 4 * S, y + 6 * S), label, M(size), col, 'lt'))

    def path(self, pts, col=INK, w=2, dots=True):
        P = [(self.px(i), self.py(p)) for i, p in pts]
        for a, b in zip(P, P[1:]):
            L = math.dist(a, b); k = max(int(L // (10 * S)), 1)
            for j in range(0, k, 2):
                t0, t1 = j / k, min((j + 1) / k, 1)
                self.d.line([(a[0] + (b[0] - a[0]) * t0, a[1] + (b[1] - a[1]) * t0),
                             (a[0] + (b[0] - a[0]) * t1, a[1] + (b[1] - a[1]) * t1)], fill=col, width=w * S)
        if dots:
            for p in P[1:]:
                self.d.ellipse([p[0] - 5 * S, p[1] - 5 * S, p[0] + 5 * S, p[1] + 5 * S], fill=(250, 250, 250), outline=col, width=S)
        return P

    def wave(self, i, p, txt, up, col=INK, circle=True, size=20, off=30):
        x = self.px(i); y = self.py(p) + (-off * S if up else off * S)
        self.top.append(('w', x, y, txt, col, circle, size))

    def tag(self, i, p, txt=None, dx=0):
        self.top.append(('g', self.px(i) + dx * S, self.py(p), txt or f'{p:,.3f}'))

    def text(self, i, p, txt, col=INK, size=17, anchor='mm', w='Bold'):
        self.top.append(('t', (self.px(i), self.py(p)), txt, M(size, w), col, anchor))

    # ---- xong
    def finish(self, out):
        d = self.d
        for it in self.top:
            if it[0] == 't':
                _, xy, t, f, col, an = it
                bb = d.textbbox(xy, t, font=f, anchor=an)
                d.rectangle([bb[0] - 3 * S, bb[1] - 2 * S, bb[2] + 3 * S, bb[3] + 2 * S], fill=BG + (170,))
                d.text(xy, t, font=f, fill=col, anchor=an)
            elif it[0] == 'w':
                _, x, y, t, col, circle, size = it
                if circle:
                    r = 15 * S
                    d.ellipse([x - r, y - r, x + r, y + r], outline=col, width=2 * S, fill=BG)
                d.text((x, y), t, font=SF(size), fill=col, anchor='mm')
            elif it[0] == 'g':
                _, x, y, t = it
                f = M(15, 'Bold'); bb = d.textbbox((x, y), t, font=f, anchor='mm')
                d.rounded_rectangle([bb[0] - 8 * S, bb[1] - 5 * S, bb[2] + 8 * S, bb[3] + 5 * S], 5 * S, fill=INK)
                d.text((x, y), t, font=f, fill=(250, 250, 250), anchor='mm')
        d.text((W // 2, 115 * S), self.title, font=SF(60), fill=INK, anchor='mm')
        d.text((W // 2, 190 * S), self.sub, font=M(28), fill=(50, 52, 60), anchor='mm')
        d.text((40 * S, 1235 * S), self.brand, font=M(30, 'Bold'), fill=INK)
        d.text((40 * S, 1280 * S), 'Thông tin tham khảo, không phải lời khuyên đầu tư.', font=M(20, 'Medium'), fill=(60, 62, 70))
        self.im.resize((1080, 1350), Image.LANCZOS).save(out)


def text_card(out, title, sub, body, cols, brand):
    S1 = 1
    im = Image.new('RGB', (1080, 1350), BG); d = ImageDraw.Draw(im)
    def m(sz, w='Medium'):
        f = ImageFont.truetype(MON, sz); f.set_variation_by_name(w); return f
    d.text((540, 110), title, font=ImageFont.truetype(SER, 54), fill=INK, anchor='mm')
    d.text((540, 172), sub, font=m(28, 'SemiBold'), fill=(60, 62, 70), anchor='mm')
    d.line([(80, 218), (1000, 218)], fill=(130, 134, 142), width=2)
    f = m(30); y = 255
    for para in body:
        line = ''
        for w in para.split():
            t = (line + ' ' + w).strip()
            if d.textlength(t, font=f) > 920: d.text((80, y), line, font=f, fill=INK); y += 44; line = w
            else: line = t
        d.text((80, y), line, font=f, fill=INK); y += 44 + 20
    y += 4
    d.rounded_rectangle([80, y, 1000, y + 92], 16, fill=(160, 165, 175))
    for i, (a, b, c) in enumerate(cols):
        cx = 80 + 920 * (i + .5) / len(cols)
        d.text((cx, y + 28), a, font=m(22, 'SemiBold'), fill=(60, 62, 70), anchor='mm')
        d.text((cx, y + 64), b, font=m(29, 'Bold'), fill=c, anchor='mm')
    d.text((80, 1230), brand, font=m(30, 'Bold'), fill=INK)
    d.text((80, 1275), 'Thông tin tham khảo, không phải lời khuyên đầu tư.', font=m(20), fill=(60, 62, 70))
    im.save(out)
    return y + 92
