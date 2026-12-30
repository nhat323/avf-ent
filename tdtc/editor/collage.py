#!/usr/bin/env python3
"""Tư Duy Tài Chính – kiểu "collage kinh tế" (chủ chốt 09/12/2026, bám video mẫu của kênh chủ
"Tại sao Việt Nam luôn mắc phải lời nguyền giải cứu nông sản").

Dọc 1080×1920, cắt cảnh nhanh theo câu: bản đồ vệ tinh lao xuống + viền vàng, chữ hẹp Oswald hiện từng chữ
trên nền đen lưới, vật thể cắt nền bay vào, thẻ ảnh viền trắng, thẻ bài báo tiêu đề tô vàng, ảnh dọc bo góc
trên nền đen, cột số liệu, gạch đỏ. Không phụ đề chạy dưới.

  SPEC_JSON=<file> python3 tdtc/editor/collage.py   → out/out.mp4, out/qc.jpg
  FRAMES_AT="1,5,9" (soát khung, không dựng)        → out/at_*.png
Spec: texts/sents/voice_urls/pauses (W87) + scenes:[{at, bg, el:[...]}] – xem tdtc/README_collage.md
"""
import json, math, os, sys, time, random, subprocess, hashlib
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import motion2 as m2  # dùng chung: load_spec, sentences, timeline, build_audio, fetch, get_image

HERE = os.path.dirname(os.path.abspath(__file__))
OSW = os.path.join(HERE, 'fonts', 'Oswald.ttf')
# 29/12/2026: chủ chê chữ lệch + font yếu → font chính Be Vietnam Pro (dựng cho tiếng Việt, đậm kiểu kênh Finpath)
BVP = {w: os.path.join(HERE, 'fonts', f'BeVietnamPro-{n}.ttf') for w, n in
       (('black', 'Black'), ('xb', 'ExtraBold'), ('b', 'Bold'), ('sb', 'SemiBold'), ('m', 'Medium'))}
FONT_MODE = 'bvp'  # spec 'font': 'oswald' để giữ kiểu cũ
LIME = (200, 242, 50)
OUT, WORK = m2.OUT, m2.WORK
W, H, FPS = 1080, 1920, 30
YEL = (238, 238, 40)
RED = (226, 38, 38)
WHITE = (250, 250, 250)
COLS = {'lime': (200, 242, 50), 'xanhchuoi': (200, 242, 50), 'yellow': YEL, 'vang': YEL, 'red': RED, 'do': RED, 'white': WHITE, 'cyan': (60, 190, 255),
        'green': (40, 170, 70), 'magenta': (205, 30, 140), 'gray': (150, 150, 150)}
_fc = {}


def col(c, d='white'):
    if isinstance(c, (list, tuple)):
        return tuple(c[:3])
    return COLS.get(str(c or d), COLS[d])


def osw(size, w='Medium'):
    k = (int(size), w)
    if k not in _fc:
        f = ImageFont.truetype(OSW, int(size))
        try:
            f.set_variation_by_name(w)
        except Exception:
            pass
        _fc[k] = f
    return _fc[k]


_WMAP = {'Medium': 'xb', 'Regular': 'm', 'SemiBold': 'black', 'Bold': 'black'}


def fnt(size, w='xb'):
    """Font chữ hiển thị: Be Vietnam Pro (mặc định) hoặc Oswald (spec font=oswald)."""
    if FONT_MODE == 'oswald':
        return osw(size, {'black': 'SemiBold', 'xb': 'Medium', 'b': 'SemiBold', 'sb': 'Medium', 'm': 'Regular'}.get(w, w))
    w = _WMAP.get(w, w)
    k = ('bvp', int(size), w)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(BVP.get(w, BVP['xb']), int(size))
    return _fc[k]


def fsize(size):
    """Cỡ chữ trong spec viết cho Oswald (hẹp) → Be Vietnam Pro rộng hơn ~1,3 lần."""
    return int(size) if FONT_MODE == 'oswald' else int(size * 0.9)


def tw(f, t):
    return f.getlength(t)


def ease(k):
    k = min(1, max(0, k))
    return k * k * (3 - 2 * k)


def eout(k):
    k = min(1, max(0, k))
    return 1 - (1 - k) ** 3


def back(k):
    k = min(1, max(0, k))
    c = 1.7
    return 1 + (c + 1) * (k - 1) ** 3 + c * (k - 1) ** 2


BOXES = None   # soát đè: danh sách (x0,y0,x1,y1,tag) khi bật (overlap.py)
CURTAG = None
_abox = {}


def _alpha_box(spr):
    k = id(spr)
    if k not in _abox:
        _abox[k] = (spr, spr.getchannel('A').point(lambda v: 255 if v > 140 else 0).getbbox())
    return _abox[k][1]


def put(dst, spr, cx, cy, a=1.0, s=1.0, rot=0.0):
    if spr is None or a <= 0.01:
        return
    if BOXES is not None and CURTAG is not None and a > 0.6:
        bb = _alpha_box(spr)
        if bb:
            ox, oy = cx - spr.width * s / 2, cy - spr.height * s / 2
            BOXES.append((ox + bb[0] * s, oy + bb[1] * s, ox + bb[2] * s, oy + bb[3] * s, CURTAG))
    if abs(s - 1) > 0.01:
        spr = spr.resize((max(1, int(spr.width * s)), max(1, int(spr.height * s))), Image.BILINEAR)
    if abs(rot) > 0.1:
        spr = spr.rotate(rot, resample=Image.BILINEAR, expand=True)
    if a < 0.99:
        spr = spr.copy()
        spr.putalpha(spr.getchannel('A').point(lambda v: int(v * a)))
    x, y = int(cx - spr.width / 2), int(cy - spr.height / 2)
    if x >= W or y >= H or x + spr.width <= 0 or y + spr.height <= 0:
        return
    sx, sy = max(0, -x), max(0, -y)
    dst.alpha_composite(spr.crop((sx, sy, spr.width, spr.height)), (max(0, x), max(0, y)))


# ------------------------------------------------------------------ nền
TINTS = {  # màu nền lưới theo chủ đề: (nền, đường lưới)
    'gray': ((18, 18, 18), (92, 92, 92)),
    'gold': ((34, 24, 6), (150, 112, 30)),
    'red': ((36, 8, 10), (150, 40, 44)),
    'green': ((6, 30, 16), (40, 140, 80)),
    'blue': ((6, 18, 40), (50, 100, 170)),
    'purple': ((24, 10, 36), (120, 70, 160)),
    'teal': ((4, 30, 32), (40, 140, 140)),
}
_gcache = {}


def bg_grid(tint='gray'):
    """Nền lưới; tint đổi màu theo chủ đề (vàng cho vàng/giá cả, đỏ cho lỗ/khủng hoảng, xanh lá cho chứng khoán/tăng,
    xanh dương cho vĩ mô/lãi suất, tím cho bất động sản…)."""
    if tint in _gcache:
        return _gcache[tint]
    bgc, lc = TINTS.get(tint, TINTS['gray'])
    a = np.zeros((H, W, 3), np.float32) + np.array(bgc, np.float32)
    g = 120
    yy, xx = np.mgrid[0:H, 0:W]
    line = ((xx % g) < 2) | ((yy % g) < 2)
    a[line] = np.array(lc, np.float32)
    r = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H / 2) / H) ** 2)
    a *= (1.08 - 0.5 * r)[..., None]
    _gcache[tint] = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')
    return _gcache[tint]


def bg_black():
    return Image.new('RGBA', (W, H), (14, 14, 14, 255))


# ---- vệ tinh (Esri World Imagery, ghi nguồn cuối video)
TILE = 'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}'


def ll2px(lat, lon, z):
    n = 256 * 2 ** z
    x = (lon + 180) / 360 * n
    s = math.sin(math.radians(lat))
    y = (0.5 - math.log((1 + s) / (1 - s)) / (4 * math.pi)) * n
    return x, y


def tile(z, x, y):
    os.makedirs(os.path.join(WORK, 'tiles'), exist_ok=True)
    p = os.path.join(WORK, 'tiles', f'{z}_{x}_{y}.jpg')
    if not os.path.exists(p):
        m2.fetch(TILE.format(z=z, x=x, y=y), p, tries=3)
    try:
        return Image.open(p).convert('RGB')
    except Exception:
        return Image.new('RGB', (256, 256), (20, 40, 30))


def sat_level(lat, lon, z, outline=None, ow=10):
    cx, cy = ll2px(lat, lon, z)
    mw, mh = W + 512, H + 512
    x0, y0 = cx - mw / 2, cy - mh / 2
    tx0, ty0 = int(x0 // 256), int(y0 // 256)
    tx1, ty1 = int((x0 + mw) // 256), int((y0 + mh) // 256)
    canvas = Image.new('RGB', ((tx1 - tx0 + 1) * 256, (ty1 - ty0 + 1) * 256))
    jobs = [(tx, ty) for ty in range(ty0, ty1 + 1) for tx in range(tx0, tx1 + 1)]
    with ThreadPoolExecutor(8) as ex:
        ims = list(ex.map(lambda t: tile(z, t[0] % (2 ** z), t[1]), jobs))
    for (tx, ty), im in zip(jobs, ims):
        canvas.paste(im, ((tx - tx0) * 256, (ty - ty0) * 256))
    ox, oy = x0 - tx0 * 256, y0 - ty0 * 256
    canvas = canvas.crop((int(ox), int(oy), int(ox) + mw, int(oy) + mh)).convert('RGBA')
    if outline:
        lay = Image.new('RGBA', canvas.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        for ring in outline:
            pts = []
            for lo, la in ring:
                px, py = ll2px(la, lo, z)
                pts.append((px - x0, py - y0))
            if len(pts) > 2:
                d.line(pts + [pts[0]], fill=YEL + (255,), width=int(ow), joint='curve')
        g = lay.filter(ImageFilter.GaussianBlur(4))
        canvas.alpha_composite(g)
        canvas.alpha_composite(lay)
    return canvas


def load_outline(name):
    if not name:
        return None
    url = {'vn': 'https://raw.githubusercontent.com/johan/world.geo.json/master/countries/VNM.geo.json'}.get(name, name)
    p = os.path.join(WORK, 'ol_' + hashlib.md5(url.encode()).hexdigest()[:8] + '.json')
    if not os.path.exists(p):
        m2.fetch(url, p, tries=3)
    try:
        gj = json.load(open(p))
    except Exception:
        return None
    rings = []
    for f in gj.get('features', [gj]):
        g = f.get('geometry', f)
        if g['type'] == 'Polygon':
            rings += [g['coordinates'][0]]
        elif g['type'] == 'MultiPolygon':
            rings += [p_[0] for p_ in g['coordinates']]
    return rings


class Sat:
    def __init__(self, sc):
        self.lat, self.lon = sc['lat'], sc['lon']
        self.z0, self.z1 = float(sc.get('z0', 3)), float(sc.get('z1', 7))
        ol = load_outline(sc.get('outline'))
        self.levels = {}
        for z in range(int(math.floor(self.z0)), int(math.floor(self.z1)) + 1):
            self.levels[z] = sat_level(self.lat, self.lon, z, ol, ow=max(4, 12 - (z - int(self.z0)) * 1.5))
        self.dur = float(sc.get('zoom_dur', 2.2))

    def frame(self, tl):
        k = eout(tl / self.dur)
        z = self.z0 + (self.z1 - self.z0) * k
        zi = min(max(int(math.floor(z)), min(self.levels)), max(self.levels))
        s = 2 ** (z - zi)
        im = self.levels[zi]
        cw, ch = (W + 512) / s, (H + 512) / s
        cx, cy = im.width / 2, im.height / 2
        cr = im.crop((int(cx - W / 2 / s), int(cy - H / 2 / s), int(cx + W / 2 / s), int(cy + H / 2 / s))).resize((W, H), Image.BILINEAR)
        sp = (1 - k)
        if sp > 0.08:  # vệt lao xuống
            acc = cr.copy()
            for j in range(1, 4):
                f = 1 + 0.06 * j * sp
                z2 = cr.resize((int(W * f), int(H * f)), Image.BILINEAR).crop((int(W * (f - 1) / 2), int(H * (f - 1) / 2), int(W * (f - 1) / 2) + W, int(H * (f - 1) / 2) + H))
                acc = Image.blend(acc, z2, 0.35)
            cr = acc
        return cr


# ------------------------------------------------------------------ sprite
def text_sprite(t, size, color=WHITE, weight='xb', shadow=True, stroke=0, pad=24):
    """Sprite chữ có đường chân chữ CỐ ĐỊNH theo cỡ (mọi chữ cùng cỡ cao bằng nhau, chân chữ ở cùng độ cao)
    → xếp cạnh nhau luôn thẳng hàng (lỗi 29/12: chữ lệch do mỗi chữ cắt theo khung riêng + rung ngẫu nhiên)."""
    f = fnt(size, weight)
    asc, desc = f.getmetrics()
    w = int(tw(f, t)) + 2 * pad
    h = asc + desc + 2 * pad
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    if shadow:
        sh = Image.new('RGBA', im.size, (0, 0, 0, 0))
        ds = max(3, size // 22)
        ImageDraw.Draw(sh).text((pad + ds, pad + asc + ds), t, font=f, fill=(0, 0, 0, 230), anchor='ls', stroke_width=stroke + 2, stroke_fill=(0, 0, 0, 230))
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(max(2, size // 30))))
    ImageDraw.Draw(im).text((pad, pad + asc), t, font=f, fill=tuple(color[:3]) + (255,), anchor='ls', stroke_width=stroke, stroke_fill=(0, 0, 0, 255))
    return im


def text_block(t, size, color=WHITE, weight='black', maxw=960, lh=1.34, colors=None):  # 29/12: giãn dòng, dấu tiếng Việt không chạm dòng trên
    """Khối chữ nhiều dòng CĂN GIỮA từng dòng, tự giảm cỡ cho vừa maxw, ngắt dòng cân đối."""
    words = str(t).split()
    while True:
        f = fnt(size, weight)
        lines = balance_lines(words, f, maxw)
        if max(tw(f, ' '.join(l)) for l in lines) <= maxw or size <= 40:
            break
        size -= 4
    sps = [text_sprite(' '.join(l), size, (colors[i % len(colors)] if colors else color), weight) for i, l in enumerate(lines)]
    step = int(size * lh)
    pad = 24
    bw = max(sp.width for sp in sps)
    bh = step * (len(sps) - 1) + sps[0].height
    im = Image.new('RGBA', (bw, bh), (0, 0, 0, 0))
    for i, sp in enumerate(sps):
        im.alpha_composite(sp, ((bw - sp.width) // 2, i * step))
    return im


def balance_lines(words, f, maxw):
    """Ngắt dòng: ít dòng nhất, rồi chia cho các dòng dài gần bằng nhau (không để 1 chữ lẻ loi dòng cuối)."""
    n = len(words)
    if n <= 1:
        return [words]
    sp = tw(f, ' ')
    ws = [tw(f, w) for w in words]
    for k in range(1, n + 1):
        best = None
        import itertools
        if k > 4:
            break
        for cut in itertools.combinations(range(1, n), k - 1):
            idx = (0,) + cut + (n,)
            lens = [sum(ws[idx[i]:idx[i + 1]]) + sp * (idx[i + 1] - idx[i] - 1) for i in range(k)]
            if max(lens) > maxw:
                continue
            sc = max(lens) - min(lens)
            if best is None or sc < best[0]:
                best = (sc, idx)
        if best:
            idx = best[1]
            return [words[idx[i]:idx[i + 1]] for i in range(k)]
    out, cur = [], []
    for w in words:
        if cur and tw(f, ' '.join(cur + [w])) > maxw:
            out.append(cur); cur = []
        cur.append(w)
    return out + ([cur] if cur else [])


def cutout(path, w):
    im = Image.open(path).convert('RGBA')
    bb = im.getchannel('A').point(lambda v: 255 if v > 20 else 0).getbbox()
    if bb:
        im = im.crop(bb)
    im = im.resize((int(w), int(im.height * w / im.width)), Image.LANCZOS)
    sh = Image.new('RGBA', (im.width + 60, im.height + 60), (0, 0, 0, 0))
    a = im.getchannel('A').point(lambda v: int(v * 0.55))
    blk = Image.new('RGBA', im.size, (0, 0, 0, 255))
    blk.putalpha(a)
    sh.alpha_composite(blk, (38, 46))
    sh = sh.filter(ImageFilter.GaussianBlur(12))
    sh.alpha_composite(im, (30, 30))
    return sh


def photo_card(path, w, ratio=None, border=10, radius=18, white=True):
    im = Image.open(path).convert('RGB')
    if ratio:
        im = ImageOps.fit(im, (int(w), int(w * ratio)), Image.LANCZOS)
    else:
        im = im.resize((int(w), int(im.height * w / im.width)), Image.LANCZOS)
    b = border if white else 0
    cw, ch = im.width + 2 * b, im.height + 2 * b
    out = Image.new('RGBA', (cw + 60, ch + 60), (0, 0, 0, 0))
    sh = Image.new('L', out.size, 0)
    ImageDraw.Draw(sh).rounded_rectangle([30, 40, 30 + cw, 40 + ch], radius=radius, fill=190)
    out.paste(Image.new('RGBA', out.size, (0, 0, 0, 255)), (0, 0), sh.filter(ImageFilter.GaussianBlur(14)))
    if white:
        ImageDraw.Draw(out).rounded_rectangle([30, 30, 30 + cw, 30 + ch], radius=radius, fill=(248, 248, 248, 255))
    mk = Image.new('L', im.size, 0)
    ImageDraw.Draw(mk).rounded_rectangle([0, 0, im.width - 1, im.height - 1], radius=max(4, radius - 6), fill=255)
    out.paste(im, (30 + b, 30 + b), mk)
    return out


def article_card(e, w=900):
    """Thẻ bài báo/nguồn kiểu ảnh chụp báo: tiêu đề đậm, dòng nguồn + ngày, đoạn trích, bảng số (tuỳ chọn).
    Trả (thẻ nền + chữ thân, lớp chữ tiêu đề, các ô tô vàng của tiêu đề) – ô tô vàng được QUÉT dần khi dựng."""
    pad = 44
    f_h = fnt(64, 'black')
    fb = fnt(42, 'sb')
    fs = fnt(32, 'b')

    def lines(t, f, mw):
        out, cur = [], ''
        for wd in str(t).split():
            nx = (cur + ' ' + wd).strip()
            if tw(f, nx) > mw and cur:
                out.append(cur); cur = wd
            else:
                cur = nx
        return out + ([cur] if cur else [])
    hl = lines(e.get('title', ''), f_h, w - 2 * pad)
    bl = []
    for para in e.get('body', []):
        bl += lines(para, fb, w - 2 * pad) + ['']
    rows = e.get('rows', [])
    LH, BH = 88, 58
    h = pad + len(hl) * LH + 22 + 44 + 26 + len(bl) * BH + (len(rows) * 56 + 30 if rows else 0) + pad - (BH if bl else 0)
    im = Image.new('RGBA', (w + 60, h + 60), (0, 0, 0, 0))
    sh = Image.new('L', im.size, 0)
    ImageDraw.Draw(sh).rounded_rectangle([30, 42, 30 + w, 42 + h], radius=16, fill=200)
    im.paste(Image.new('RGBA', im.size, (0, 0, 0, 255)), (0, 0), sh.filter(ImageFilter.GaussianBlur(16)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([30, 30, 30 + w, 30 + h], radius=16, fill=(252, 252, 250, 255))
    title = Image.new('RGBA', im.size, (0, 0, 0, 0))
    dt = ImageDraw.Draw(title)
    asc = f_h.getmetrics()[0]
    y = 30 + pad
    boxes = []
    for ln in hl:
        lw = tw(f_h, ln)
        boxes.append((30 + pad - 8, y + 10, 30 + pad + lw + 8, y + LH - 2))
        dt.text((30 + pad, y + asc * 0.95 + 4), ln, font=f_h, fill=(22, 22, 22, 255), anchor='ls')
        y += LH
    y += 22
    d.ellipse([30 + pad, y, 30 + pad + 40, y + 40], fill=(214, 40, 40, 255))
    d.text((30 + pad + 54, y + 20), e.get('source', ''), font=fs, fill=(90, 90, 90, 255), anchor='lm')
    y += 44 + 26
    for ln in bl:
        d.text((30 + pad, y), ln, font=fb, fill=(45, 45, 45, 255))
        y += BH
    if rows:
        mx = max(abs(float(r[1])) for r in rows) or 1
        for lab, v in rows:
            d.text((30 + pad, y + 26), str(lab), font=fs, fill=(40, 40, 40, 255), anchor='lm')
            bw = (w - 2 * pad - 330) * abs(float(v)) / mx
            d.rectangle([30 + pad + 260, y + 12, 30 + pad + 260 + bw, y + 40], fill=(40, 150, 70, 255) if float(v) >= 0 else (200, 40, 60, 255))
            d.text((30 + pad + 270 + bw, y + 26), str(v).replace('.', ',') + '%', font=fs, fill=(40, 40, 40, 255), anchor='lm')
            y += 56
    return im, title, boxes


def article_frame(e, k):
    """Thẻ bài báo tại tiến độ quét tô vàng k (0→1, từng dòng tiêu đề lần lượt)."""
    if k >= 1 and e.get('_done') is not None:
        return e['_done']
    base, title, boxes = e['layers']
    im = base.copy()
    d = ImageDraw.Draw(im)
    n = len(boxes) or 1
    hc = col(e.get('hlc', 'yellow'))
    for i, (x0, y0, x1, y1) in enumerate(boxes):
        ki = min(1, max(0, k * n - i))
        if ki > 0:
            d.rectangle([x0, y0, x0 + (x1 - x0) * eout(ki), y1], fill=hc + (255,))
    im.alpha_composite(title)
    if k >= 1:
        e['_done'] = im
    return im


def badge(path, w=380, color='red', label=None):
    """Chân dung trong khung lục giác viền màu + tên bên dưới (kiểu thẻ nhân vật)."""
    im = Image.open(path).convert('RGBA')
    s = int(w)
    im = ImageOps.fit(im, (s, s), Image.LANCZOS, centering=(0.5, 0.3))
    R = s / 2
    hexp = [(R + R * math.cos(math.radians(a)), R + R * math.sin(math.radians(a))) for a in range(-90, 270, 60)]
    mk = Image.new('L', (s, s), 0)
    ImageDraw.Draw(mk).polygon(hexp, fill=255)
    out = Image.new('RGBA', (s + 80, s + 80 + (110 if label else 0)), (0, 0, 0, 0))
    glow = Image.new('RGBA', out.size, (0, 0, 0, 0))
    c = col(color)
    ImageDraw.Draw(glow).polygon([(x + 40, y + 40) for x, y in hexp], outline=c + (255,), width=22)
    out.alpha_composite(glow.filter(ImageFilter.GaussianBlur(14)))
    out.paste(im, (40, 40), mk)
    ImageDraw.Draw(out).polygon([(x + 40, y + 40) for x, y in hexp], outline=c + (255,), width=9)
    if label:
        ls = text_sprite(str(label), 54, WHITE, 'black', stroke=0)
        out.alpha_composite(ls, ((out.width - ls.width) // 2, s + 50))
    return out


def bezier(p0, p1, p2, n=60):
    return [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0],
             (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]) for t in [i / n for i in range(n + 1)]]


def draw_arc(fr, e, k, t):
    """Đường cong phát sáng vẽ dần từ điểm A tới B, mũi tên + vòng nhấp nháy ở đích (nối 2 nước/2 nhân vật)."""
    x1, y1, x2, y2 = e['x1'] * W, e['y1'] * H, e['x2'] * W, e['y2'] * H
    bend = float(e.get('bend', 0.25))
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    nx, ny = -(y2 - y1), (x2 - x1)
    p1 = (mx + nx * bend, my + ny * bend)
    pts = bezier((x1, y1), p1, (x2, y2), 80)
    m = max(2, int(len(pts) * eout(k)))
    pts = pts[:m]
    c = col(e.get('c', 'red'))
    lw = int(e.get('lw', 10))
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    bx0, by0 = int(max(0, min(xs) - 60)), int(max(0, min(ys) - 60))
    bx1, by1 = int(min(W, max(xs) + 60)), int(min(H, max(ys) + 60))
    if bx1 <= bx0 or by1 <= by0:
        return
    lay = Image.new('RGBA', (bx1 - bx0, by1 - by0), (0, 0, 0, 0))
    lp = [(x - bx0, y - by0) for x, y in pts]
    ImageDraw.Draw(lay).line(lp, fill=c + (200,), width=lw * 3, joint='curve')
    lay = lay.filter(ImageFilter.GaussianBlur(lw))
    dl = ImageDraw.Draw(lay)
    dl.line(lp, fill=c + (255,), width=lw, joint='curve')
    dl.line(lp, fill=(255, 255, 255, 220), width=max(2, lw // 3), joint='curve')
    fr.alpha_composite(lay, (bx0, by0))
    d = ImageDraw.Draw(fr)
    d.ellipse([x1 - lw * 1.4, y1 - lw * 1.4, x1 + lw * 1.4, y1 + lw * 1.4], fill=c + (255,))
    if k >= 1:
        ph = ((t - e['t']) % 1.0)
        r = lw * (2 + 5 * ph)
        d.ellipse([x2 - r, y2 - r, x2 + r, y2 + r], outline=c + (int(255 * (1 - ph)),), width=5)
        d.ellipse([x2 - lw * 1.6, y2 - lw * 1.6, x2 + lw * 1.6, y2 + lw * 1.6], fill=c + (255,))


def count_text(txt, k):
    """'196 TỶ USD' → số chạy từ 0 tới 196 theo k (giữ định dạng dấu chấm/phẩy kiểu Việt)."""
    import re
    m = re.search(r'[-+]?\d[\d.,]*', txt)
    if not m or k >= 1:
        return txt
    raw = m.group(0)
    sign = raw[0] if raw[0] in '+-' else ''
    body = raw.lstrip('+-')
    dec = ''
    if ',' in body:
        body, dec = body.split(',', 1)
    v = float(body.replace('.', '') + ('.' + dec if dec else ''))
    cur = v * eout(k)
    if dec:
        s_ = f'{cur:.{len(dec)}f}'.replace('.', ',')
        ip, dp = s_.split(',')
    else:
        ip, dp = str(int(round(cur))), None
    ip = f'{int(ip):,}'.replace(',', '.') if '.' in body or len(ip) > 3 else ip
    return txt[:m.start()] + sign + ip + (',' + dp if dp else '') + txt[m.end():]


# ------------------------------------------------------------------ cảnh
class Scene:
    pass


def word_times(words, t0, t1):
    n = sum(len(w) + 1 for w in words) or 1
    ts, c = [], 0
    span = max(0.5, min((t1 - t0) * 0.75, 0.33 * len(words)))
    for w in words:
        ts.append(t0 + span * c / n)
        c += len(w) + 1
    return ts


def layout_words(words, size, maxw=900, seed=0, cy=0.5, weight='xb'):
    """Xếp chữ thành dòng cân đối, mỗi dòng CĂN GIỮA, chân chữ thẳng hàng tuyệt đối (bỏ rung ngẫu nhiên).
    Trả (vị trí tâm từng chữ, cỡ chữ đã chỉnh cho vừa, chỉ số dòng từng chữ)."""
    while True:
        f = fnt(size, weight)
        lines = balance_lines(words, f, maxw)
        if max(tw(f, ' '.join(l)) for l in lines) <= maxw or size <= 40:
            break
        size -= 4
    sp = tw(f, ' ') + size * 0.06
    lh = size * 1.36  # 29/12 chủ: dòng sát quá, dấu câu đè nhau
    y0 = H * cy - lh * (len(lines) - 1) / 2
    pos, li_of = [], []
    for li, ln in enumerate(lines):
        lw = sum(tw(f, w) for w in ln) + sp * (len(ln) - 1)
        x = W / 2 - lw / 2
        for w in ln:
            ww = tw(f, w)
            pos.append((x + ww / 2, y0 + li * lh))
            li_of.append(li)
            x += ww + sp
    return pos, size, li_of


def build(spec, starts, ends, total):
    stext = m2.sentences(spec)[0]
    nS = len(starts)

    def T(v, d):
        if v is None:
            return d
        if isinstance(v, str):
            key = v.lower()
            for i, s in enumerate(stext):
                if s.lower().startswith(key):
                    return starts[i]
            print('KHONG KHOP CAU', v)
            return d
        return starts[min(max(0, int(v)), nS - 1)]

    def E(v):  # thời điểm hết câu
        if isinstance(v, str):
            key = v.lower()
            for i, s in enumerate(stext):
                if s.lower().startswith(key):
                    return ends[i]
        return ends[min(max(0, int(v)), nS - 1)]

    WT = spec.get('wt') or []  # mốc từng từ (align.py)

    def sid_of(v):
        if isinstance(v, str):
            key = v.lower()
            for i, s in enumerate(stext):
                if s.lower().startswith(key):
                    return i
            return None
        return None if v is None else min(max(0, int(v)), nS - 1)

    def nz(w):
        import re as _re
        w = w.lower().replace('&', 'và')
        return _re.sub(r'[^\w]', '', w)

    def KW(sid, kw, nth=1):
        """Thời điểm từ khoá kw (1 hoặc nhiều từ) được đọc trong câu sid."""
        if sid is None or sid >= len(WT) or not WT[sid]:
            return None
        ks = [nz(x) for x in str(kw).split() if nz(x)]
        ws = [nz(x[0]) for x in WT[sid]]
        hit = 0
        for i in range(len(ws) - len(ks) + 1):
            if ws[i:i + len(ks)] == ks:
                hit += 1
                if hit == nth:
                    return WT[sid][i][1]
        for i, w in enumerate(ws):  # khớp lỏng: bắt đầu bằng
            if ks and w.startswith(ks[0]):
                return WT[sid][i][1]
        print('KHONG THAY TU KHOA', sid, kw)
        return None

    def sync_words(ws, sid, t0, t1):
        """Chữ trên màn hiện đúng lúc từ đó được đọc; chữ không có trong lời thì hiện nối tiếp."""
        if sid is None or sid >= len(WT) or not WT[sid]:
            return word_times(ws, t0, t1)
        sp = [(nz(w), t) for w, t in WT[sid]]
        out, j, last = [], 0, t0
        for w in ws:
            k = nz(w)
            found = None
            for q in range(j, len(sp)):
                if k and sp[q][0] == k:
                    found = q
                    break
            if found is not None and sp[found][1] >= last - 0.05:
                tt = max(t0, sp[found][1] - 0.06)
                j = found + 1
            else:
                tt = last + 0.14
            out.append(tt)
            last = tt
        return out

    scenes = []
    for sc in spec['scenes']:
        S = Scene()
        S.raw = sc
        S.t0 = 0.0 if not scenes else T(sc.get('at'), 0) + float(sc.get('dt', 0))
        if scenes and sc.get('kw'):
            kt = KW(sid_of(sc.get('at')), sc['kw'], sc.get('nth', 1))
            if kt is not None:
                S.t0 = kt - 0.08 + float(sc.get('dt', 0))
        S.bg = sc.get('bg', 'grid')
        S.sat = Sat(sc) if S.bg == 'sat' else None
        S.bgimg = None
        if S.bg == 'photo':
            p = m2.get_image(sc['src'])
            S.bgimg = ImageOps.fit(Image.open(p).convert('RGB'), (int(W * 1.12), int(H * 1.12)), Image.LANCZOS).convert('RGBA') if p else None
            if sc.get('dim'):
                S.bgimg = Image.blend(S.bgimg, Image.new('RGBA', S.bgimg.size, (0, 0, 0, 255)), float(sc['dim']))
        S.els = []
        for e in sc.get('el', []):
            e = dict(e)
            e['t'] = T(e.get('at'), S.t0) + float(e.get('dt', 0)) if e.get('at') is not None else S.t0 + float(e.get('dt', 0))
            if e.get('kw'):
                kt = KW(sid_of(e.get('at', sc.get('at'))), e['kw'], e.get('nth', 1))
                if kt is not None:
                    e['t'] = max(S.t0, kt - 0.06 + float(e.get('dt', 0)))
            if e.get('out') is not None:
                e['tout'] = T(e['out'], None)
            ty = e.get('type')
            if ty == 'words':
                sid = e.get('at', sc.get('at'))
                t1 = E(sid) if sid is not None else e['t'] + 2.5
                ws = e['text'].split()
                e['wt'] = sync_words(ws, sid_of(sid), e['t'], t1) if e.get('sync', True) else word_times(ws, e['t'], t1)
                wwt = e.get('w', 'xb')
                e['wpos'], sz, e['wline'] = layout_words(ws, fsize(e.get('size', 120)), e.get('maxw', 940), seed=len(scenes), cy=e.get('y', 0.5), weight=wwt)
                hl, bx = e.get('hl', []), e.get('box', [])
                hc = col(e.get('hlc', 'yellow'))
                e['wspr'] = [text_sprite(w, sz, (20, 20, 20) if w in bx else (hc if w in hl else col(e.get('c'))), wwt,
                                         shadow=w not in bx) for w in ws]
                e['wbox'] = [w in bx for w in ws]
                e['wsize'] = sz
                e['strike'] = [i for i, w in enumerate(ws) if w in e.get('strike', [])]
            elif ty == 'big':
                c_ = col(e.get('c', 'yellow'))
                sz = fsize(e.get('size', 160))
                e['_sz'] = sz
                e['_c'] = c_
                if e.get('count'):
                    e['spr'] = None
                    e['_cache'] = {}
                else:
                    e['spr'] = text_block(e['text'], sz, c_, e.get('w', 'black'), maxw=e.get('maxw', 960))
            elif ty == 'badge':
                p = m2.get_image(e['src'])
                e['spr'] = badge(p, e.get('w', 380), e.get('c', 'red'), e.get('label')) if p else None
            elif ty == 'arc':
                e['spr'] = None
            elif ty == 'cut':
                p = m2.get_image(e['src'])
                e['spr'] = cutout(p, e.get('w', 560)) if p else None
            elif ty in ('card', 'vcard'):
                p = m2.get_image(e['src'])
                if p:
                    if ty == 'vcard':
                        e['img'] = ImageOps.fit(Image.open(p).convert('RGB'), (int(e.get('w', 640) * 1.15), int(e.get('w', 640) * 1.6 * 1.15)), Image.LANCZOS)
                    else:
                        e['spr'] = photo_card(p, e.get('w', 640), e.get('ratio'))
            elif ty == 'article':
                e['layers'] = article_card(e, e.get('w', 900))
                e['spr'] = None
            S.els.append(e)
        scenes.append(S)
    for i, S in enumerate(scenes):
        S.t1 = scenes[i + 1].t0 if i + 1 < len(scenes) else total
    return scenes


def ent(e, t, kind='pop'):
    """Vị trí/độ mờ/tỉ lệ/góc của phần tử theo kiểu xuất hiện.
    pop: nảy từ nhỏ vượt quá rồi về; slam: đập từ to xuống (chữ số lớn); up/down/left/right: bay vào có quán tính;
    tilt: bay lên kèm xoay về thẳng (thẻ báo, ảnh); fade."""
    din = float(e.get('in', 0.42))
    k = (t - e['t']) / din
    if k < 0:
        return None
    a = min(1, k * 2.2)
    if e.get('tout') is not None and t >= e['tout']:
        a *= max(0, 1 - (t - e['tout']) / 0.25)
    an = e.get('anim', kind)
    x, y = e.get('x', 0.5) * W, e.get('y', 0.5) * H
    s, rot = 1.0, float(e.get('rot', 0))
    if an == 'pop':
        s = 0.35 + 0.65 * back(k)
    elif an == 'slam':
        kk = min(1, k * 1.4)
        s = 1 + 0.9 * (1 - eout(kk)) ** 2
        a = min(1, kk * 3)
    elif an in ('left', 'right', 'up', 'down'):
        off = 1 - back(min(1, k))
        x += {'left': -W, 'right': W}.get(an, 0) * off * 0.9
        y += {'up': -H * 0.55, 'down': H * 0.55}.get(an, 0) * off
    elif an == 'tilt':
        off = 1 - eout(min(1, k))
        y += H * 0.35 * off
        rot += 9 * off
        s = 0.88 + 0.12 * eout(min(1, k))
    if e.get('bob'):
        y += 10 * math.sin((t - e['t']) * 2.2)
    if k >= 1 and an not in ('fade',) and e.get('drift', True):  # trôi rất nhẹ sau khi vào, không đứng im
        s *= 1 + 0.025 * min(1, (t - e['t'] - din) / 4)
    return x, y, a, s, rot


def draw_scene(S, t, fr):
    tl = t - S.t0
    if S.bg == 'sat':
        fr.alpha_composite(S.sat.frame(tl).convert('RGBA'))
    elif S.bg == 'photo' and S.bgimg is not None:
        k = tl / max(1, S.t1 - S.t0)
        z = 1.0 + 0.1 * k
        if S.raw.get('punch'):  # mở đầu: lao vào ảnh rồi trôi chậm
            z = 1.0 + 0.06 * k + 0.35 * (1 - eout(tl / 0.8))
        im = S.bgimg
        sw, shh = int(W * 1.12 / z), int(H * 1.12 / z)
        x0, y0 = (im.width - sw) // 2, (im.height - shh) // 2
        fr.alpha_composite(im.crop((max(0, x0), max(0, y0), max(0, x0) + min(sw, im.width), max(0, y0) + min(shh, im.height))).resize((W, H), Image.BILINEAR))
    if S.raw.get('overlay'):  # phủ màu chủ đề lên nền ảnh/vệ tinh
        oc = col(S.raw['overlay'])
        fr.alpha_composite(Image.new('RGBA', (W, H), oc + (int(255 * float(S.raw.get('overlay_a', 0.28))),)))
    global CURTAG
    n = 0
    for ei, e in enumerate(S.els):
        if t < e['t']:
            continue
        ty = e['type']
        settled = t > e['t'] + float(e.get('in', 0.42)) + 0.15
        CURTAG = (ty, ei, (e.get('text') or e.get('title') or e.get('src') or '')[:28]) if settled and not e.get('over') else None  # 'over': chữ cố ý đặt lên hình (vd. giá trên thẻ) – overlap.py bỏ qua
        if ty == 'words':
            d = ImageDraw.Draw(fr)
            sz = e['wsize']
            for i, (sp, (x, y), wt) in enumerate(zip(e['wspr'], e['wpos'], e['wt'])):
                if t < wt:
                    break
                k = (t - wt) / 0.26
                sc = 0.55 + 0.45 * back(min(1, k))
                if e['wbox'][i]:  # ô màu quét ngang sau chữ khoá
                    kb = eout(min(1, (t - wt) / 0.3))
                    bw2 = (sp.width - 48) / 2 + sz * 0.16
                    asc = fnt(sz, e.get('w', 'xb')).getmetrics()[0]
                    yt, yb = y - sp.height / 2 + 24 - sz * 0.02, y - sp.height / 2 + 24 + asc + sz * 0.16
                    d.rounded_rectangle([x - bw2, yt, x - bw2 + 2 * bw2 * kb, yb], radius=10, fill=col(e.get('boxc', e.get('hlc', 'yellow'))) + (255,))
                put(fr, sp, x, y, a=min(1, k * 2.5), s=sc)
                n += 1
                if i in e['strike'] and t > wt + 0.5:
                    fk = eout((t - wt - 0.5) / 0.3)
                    hw = (sp.width - 48) / 2 + 6
                    d.line([(x - hw, y + 4), (x - hw + 2 * hw * fk, y + 4)], fill=RED + (255,), width=max(8, sz // 11))
            continue
        r = ent(e, t, {'big': 'slam', 'cut': 'pop', 'badge': 'pop', 'article': 'tilt', 'card': 'tilt'}.get(ty, 'up'))
        if r is None:
            continue
        x, y, a, s, rot = r
        n += 1
        if ty == 'vcard':
            img = e['img']
            k = (t - e['t']) / max(1, S.t1 - e['t'])
            z = 1.0 + 0.12 * k
            ww, hh = int(img.width / 1.15 / z * 1.0), int(img.height / 1.15 / z)
            cx, cy = img.width // 2, img.height // 2
            cr = img.crop((cx - ww // 2, cy - hh // 2, cx + ww // 2, cy + hh // 2)).resize((int(e.get('w', 640)), int(e.get('w', 640) * 1.6)), Image.BILINEAR)
            mk = Image.new('L', cr.size, 0)
            ImageDraw.Draw(mk).rounded_rectangle([0, 0, cr.width - 1, cr.height - 1], radius=26, fill=int(255 * a))
            fr.paste(cr, (int(x - cr.width / 2), int(y - cr.height / 2)), mk)
            if BOXES is not None and CURTAG is not None:
                BOXES.append((x - cr.width / 2, y - cr.height / 2, x + cr.width / 2, y + cr.height / 2, CURTAG))
            continue
        if ty == 'strike':
            fk = eout((t - e['t']) / 0.35)
            x1, x2 = e['x1'] * W, e['x2'] * W
            ImageDraw.Draw(fr).line([(x1, y), (x1 + (x2 - x1) * fk, y)], fill=RED + (255,), width=int(e.get('lw', 12)))
            continue
        if ty == 'arc':
            draw_arc(fr, e, (t - e['t']) / float(e.get('dur', 0.9)), t)
            continue
        if ty == 'article':
            kh = (t - e['t'] - float(e.get('in', 0.42)) - 0.1) / float(e.get('hl_dur', 0.7))
            put(fr, article_frame(e, max(0, min(1, kh))), x, y, a=a, s=s * e.get('scale', 1.0), rot=rot)
            continue
        if ty == 'big' and e.get('count'):
            kc = (t - e['t']) / float(e.get('count_dur', 0.9))
            txt = count_text(e['text'], min(1, max(0, kc)))
            spr = e['_cache'].get(txt)
            if spr is None:
                spr = text_block(txt, e['_sz'], e['_c'], e.get('w', 'black'), maxw=e.get('maxw', 960))
                if len(e['_cache']) < 400:
                    e['_cache'][txt] = spr
            put(fr, spr, x, y, a=a, s=s * e.get('scale', 1.0), rot=rot)
            continue
        if ty == 'bars':
            vals = e['vals']
            mx = max(vals)
            bw = e.get('bw', 110)
            for j, v in enumerate(vals):
                tj = e['t'] + j * e.get('step', 0.35)
                if t < tj:
                    continue
                g = eout((t - tj) / 0.6)
                hh = e.get('h', 600) * v / mx * g
                bx = x - (len(vals) - 1) * (bw + 40) / 2 + j * (bw + 40)
                cc = col(e.get('cols', ['green'])[j % len(e.get('cols', ['green']))])
                ImageDraw.Draw(fr).rounded_rectangle([bx - bw / 2, y - hh, bx + bw / 2, y], radius=min(14, int(bw / 6)), fill=cc + (255,))
                if e.get('labels'):
                    put(fr, text_sprite(str(e['labels'][j]), 40, WHITE, 'black'), bx, y + 48, a=g)
                if e.get('tops'):
                    tv = count_text(str(e['tops'][j]), g)
                    put(fr, text_sprite(tv, 46, YEL, 'black'), bx, y - hh - 42, a=g)
            continue
        if e.get('spr') is not None:
            put(fr, e['spr'], x, y, a=a, s=s * e.get('scale', 1.0), rot=rot)
    return n


def make_thumb(spec, path):
    """Ảnh bìa YouTube 1280×720 kiểu collage: nền lưới đen, ảnh thẻ viền trắng bên phải (nghiêng nhẹ),
    chữ Oswald to bên trái (trắng/vàng/đỏ), chip vàng dưới. spec.thumb = {lines:[{t,c,size}], img, chip}."""
    T = spec.get('thumb') or {}
    TW, TH = 1280, 720
    a = np.zeros((TH, TW, 3), np.uint8) + 18
    a[:, ::96] = 70
    a[::96, :] = 70
    im = Image.fromarray(a).convert('RGBA')
    if T.get('img'):
        p = m2.get_image(T['img'])
        if p:
            c = photo_card(p, 560, 0.75, border=12, radius=16).rotate(-4, resample=Image.BICUBIC, expand=True)
            im.alpha_composite(c, (TW - c.width + 10, (TH - c.height) // 2))
    if T.get('cut'):
        p = m2.get_image(T['cut'])
        if p:
            cs = cutout(p, int(T.get('cut_w', 300)))
            im.alpha_composite(cs, (TW - cs.width - 30, TH - cs.height + 20))
    sps = []
    for ln in T.get('lines', []):
        s = int(ln.get('size', 110))
        t = str(ln.get('t', '')).upper()
        s = fsize(s)
        while s > 36 and tw(fnt(s, 'black'), t) > 640:
            s -= 3
        sps.append(text_sprite(t, s, col(ln.get('c', 'white')), weight='black', pad=12))
    tot = sum(int(sp.height * 0.78) for sp in sps) + (80 if T.get('chip') else 0)
    y = max(20, (TH - tot) / 2)
    for sp in sps:
        im.alpha_composite(sp, (34, int(y - sp.height * 0.11)))
        y += int(sp.height * 0.78)
    if T.get('chip'):
        f = fnt(34, 'black')
        t = str(T['chip']).upper()
        w = tw(f, t) + 44
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([46, y + 10, 46 + w, y + 70], radius=10, fill=YEL + (255,))
        d.text((68, y + 40), t, font=f, fill=(20, 20, 20, 255), anchor='lm')
    im.convert('RGB').save(path, quality=92)


def main():
    global FONT_MODE
    dry = os.environ.get('DRY') == '1'
    spec = m2.load_spec()
    FONT_MODE = spec.get('font', 'bvp')
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(WORK, exist_ok=True)
    starts, ends, total, voice = m2.timeline(spec, dry)
    print(f'cau {len(starts)} tong {total:.1f} giay (collage)')
    scenes = build(spec, starts, ends, total)
    B = bg_black()
    TRS = ['zoom', 'slide', 'zoom', 'whip']

    def render(si, t):
        S = scenes[si]
        fr = (bg_grid(S.raw.get('tint', spec.get('tint', 'gray'))) if S.bg == 'grid' else B).copy()
        n = draw_scene(S, t, fr)
        # máy quay: trôi vào chậm suốt cảnh + rung ngắn khi chữ số lớn/vật đập xuống
        tl = t - S.t0
        z = 1.0 + 0.03 * min(1, tl / max(1.5, S.t1 - S.t0))
        sx = sy = 0.0
        for e in S.els:
            if e['type'] in ('big', 'cut', 'badge') and e.get('shake', e['type'] == 'big'):
                dk = t - e['t'] - float(e.get('in', 0.42)) * 0.55
                if 0 <= dk < 0.22:
                    amp = 14 * (1 - dk / 0.22)
                    sx += amp * math.sin(dk * 95)
                    sy += amp * math.cos(dk * 77)
        if z > 1.001 or sx or sy:
            fr = fr.transform((W, H), Image.AFFINE, (1 / z, 0, W / 2 - W / 2 / z - sx, 0, 1 / z, H / 2 - H / 2 / z - sy), Image.BILINEAR)
        return fr, n

    def frame_at(t):
        si = max(i for i, S in enumerate(scenes) if S.t0 <= t + 1e-6)
        S = scenes[si]
        fr, n = render(si, t)
        tl = t - S.t0
        TR = 0.3
        kind = S.raw.get('tr', TRS[si % len(TRS)])
        if si > 0 and tl < TR and kind != 'cut':  # chuyển cảnh có chuyển động (thay nháy trắng)
            k = eout(tl / TR)
            pv, _ = render(si - 1, t)
            if kind == 'zoom':  # cảnh mới lao từ to về, cảnh cũ lùi xa
                z = 1 + 0.35 * (1 - k)
                nw = fr.transform((W, H), Image.AFFINE, (1 / z, 0, W / 2 - W / 2 / z, 0, 1 / z, H / 2 - H / 2 / z), Image.BILINEAR)
                fr = nw  # 29/12: không hoà 2 cảnh (chủ thấy chữ 2 cảnh chồng nhau lúc chuyển)
            elif kind == 'slide':  # đẩy lên
                off = int(H * (1 - k))
                out = Image.new('RGBA', (W, H), (0, 0, 0, 255))
                if off > 0:
                    out.alpha_composite(pv.crop((0, H - off, W, H)), (0, 0))
                if off < H:
                    out.alpha_composite(fr.crop((0, 0, W, H - off)), (0, off))
                fr = out
            elif kind == 'whip':  # lia ngang có nhoè chuyển động
                off = int(W * (1 - k))
                out = Image.new('RGBA', (W, H), (0, 0, 0, 255))
                if off > 0:
                    out.alpha_composite(pv.crop((W - off, 0, W, H)), (0, 0))
                if off < W:
                    out.alpha_composite(fr.crop((0, 0, W - off, H)), (off, 0))
                if k < 0.85:
                    sm = out.resize((W // 8, H), Image.BILINEAR).resize((W, H), Image.BILINEAR)
                    out = Image.blend(out, sm, 0.55 * (1 - k))
                fr = out
            else:
                kf = 1 - tl / TR
                fr = Image.blend(fr, Image.new('RGBA', (W, H), (255, 255, 255, 255)), 0.15 * kf)
        if t > total - 0.8:
            fr = Image.blend(fr, B, min(1, (t - (total - 0.8)) / 0.8))
        return fr.convert('RGB'), n + (1 if S.bg in ('sat', 'photo') else 0)

    at = os.environ.get('FRAMES_AT')
    if at:
        for s in at.split(','):
            frame_at(float(s))[0].save(os.path.join(OUT, f'at_{float(s):07.2f}.png'))
        print('frames ok')
        return
    if spec.get('thumb'):
        make_thumb(spec, os.path.join(OUT, 'thumb.jpg'))
    pops = [e['t'] for S in scenes for e in S.els if e['type'] in ('cut', 'big', 'card')]
    wav = os.path.join(WORK, 'mix.wav')
    m2.build_audio(voice, total, [S.t0 - 0.1 for S in scenes[1:]] + pops, wav, music_db=float(spec.get('music_db', -33)))
    nfr = int(total * FPS)
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', os.environ.get('CRF', '25'),
           '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', os.path.join(OUT, 'out.mp4')]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    qc, empty, run = [], [], 0
    step = max(1, nfr // 24)
    t0 = time.time()
    for i in range(nfr):
        t = i / FPS
        im, n = frame_at(t)
        if n == 0:
            run += 1
        else:
            if run > FPS * 0.5:
                empty.append((round((i - run) / FPS, 1), round(i / FPS, 1)))
            run = 0
        if i % step == 0 and len(qc) < 24:
            qc.append((t, im.resize((W // 4, H // 4))))
        pr.stdin.write(im.tobytes())
        if i % (FPS * 30) == 0:
            print(f'  {t:.0f}/{total:.0f} s ({time.time() - t0:.0f} s)', flush=True)
    pr.stdin.close()
    pr.wait()
    if empty:
        print('MAN TRONG', empty)
    g = Image.new('RGB', (W // 4 * 6, H // 4 * 4))
    for j, (t, im) in enumerate(qc):
        g.paste(im, ((j % 6) * (W // 4), (j // 6) * (H // 4)))
        ImageDraw.Draw(g).text(((j % 6) * (W // 4) + 6, (j // 6) * (H // 4) + 4), f'{int(t // 60)}:{int(t % 60):02d}', font=osw(24), fill=(255, 220, 0))
    g.save(os.path.join(OUT, 'qc.jpg'), quality=85)
    print(f'ok {total:.1f} giay {nfr} frames')


if __name__ == '__main__':
    main()
