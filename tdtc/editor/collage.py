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
OUT, WORK = m2.OUT, m2.WORK
W, H, FPS = 1080, 1920, 30
YEL = (238, 238, 40)
RED = (226, 38, 38)
WHITE = (250, 250, 250)
COLS = {'yellow': YEL, 'vang': YEL, 'red': RED, 'do': RED, 'white': WHITE, 'cyan': (60, 190, 255),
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


def put(dst, spr, cx, cy, a=1.0, s=1.0, rot=0.0):
    if spr is None or a <= 0.01:
        return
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
def text_sprite(t, size, color=WHITE, weight='Medium', shadow=True, stroke=0):
    f = osw(size, weight)
    b = f.getbbox(t)
    w, h = b[2] - b[0] + 40, b[3] - b[1] + 40
    im = Image.new('RGBA', (int(w), int(h) + int(size * 0.3)), (0, 0, 0, 0))
    if shadow:
        sh = Image.new('RGBA', im.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).text((20 - b[0] + 4, 20 - b[1] + 6), t, font=f, fill=(0, 0, 0, 200), stroke_width=stroke)
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5)))
    ImageDraw.Draw(im).text((20 - b[0], 20 - b[1]), t, font=f, fill=color + (255,), stroke_width=stroke, stroke_fill=(0, 0, 0, 255))
    return im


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
    """Thẻ bài báo/nguồn: tiêu đề tô vàng, dòng nguồn + ngày, đoạn trích nguyên văn, bảng số (tuỳ chọn)."""
    f_h = osw(64, 'SemiBold')
    pad = 36
    from textwrap import wrap as _w
    def lines(t, f, mw):
        out, cur = [], ''
        for wd in t.split():
            nx = (cur + ' ' + wd).strip()
            if f.getbbox(nx)[2] > mw and cur:
                out.append(cur); cur = wd
            else:
                cur = nx
        return out + ([cur] if cur else [])
    fb = ImageFont.truetype(m2.FONT, 36)
    try:
        fb.set_variation_by_name('Regular')
    except Exception:
        pass
    fs = ImageFont.truetype(m2.FONT, 30)
    try:
        fs.set_variation_by_name('SemiBold')
    except Exception:
        pass
    hl = lines(e.get('title', ''), f_h, w - 2 * pad)
    bl = []
    for para in e.get('body', []):
        bl += lines(para, fb, w - 2 * pad) + ['']
    rows = e.get('rows', [])
    h = pad + len(hl) * 84 + 16 + 44 + 20 + len(bl) * 50 + (len(rows) * 56 + 30 if rows else 0) + pad
    im = Image.new('RGBA', (w + 60, h + 60), (0, 0, 0, 0))
    sh = Image.new('L', im.size, 0)
    ImageDraw.Draw(sh).rounded_rectangle([30, 40, 30 + w, 40 + h], radius=14, fill=180)
    im.paste(Image.new('RGBA', im.size, (0, 0, 0, 255)), (0, 0), sh.filter(ImageFilter.GaussianBlur(14)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([30, 30, 30 + w, 30 + h], radius=14, fill=(252, 252, 252, 255))
    y = 30 + pad
    for ln in hl:
        tw = f_h.getbbox(ln)[2]
        d.rectangle([30 + pad - 6, y + 12, 30 + pad + tw + 6, y + 80], fill=(244, 240, 40, 255))
        d.text((30 + pad, y), ln, font=f_h, fill=(25, 25, 25, 255))
        y += 84
    y += 16
    d.ellipse([30 + pad, y, 30 + pad + 40, y + 40], fill=(60, 110, 200, 255))
    d.text((30 + pad + 46, y + 2), e.get('source', ''), font=fs, fill=(60, 60, 60, 255))
    y += 60
    for ln in bl:
        d.text((30 + pad, y), ln, font=fb, fill=(40, 40, 40, 255))
        y += 50
    if rows:
        mx = max(abs(float(r[1])) for r in rows) or 1
        for lab, v in rows:
            d.text((30 + pad, y + 10), str(lab), font=fs, fill=(40, 40, 40, 255))
            bw = (w - 2 * pad - 330) * abs(float(v)) / mx
            d.rectangle([30 + pad + 260, y + 12, 30 + pad + 260 + bw, y + 40], fill=(40, 150, 70, 255) if float(v) >= 0 else (200, 40, 60, 255))
            d.text((30 + pad + 270 + bw, y + 10), str(v).replace('.', ',') + '%', font=fs, fill=(40, 40, 40, 255))
            y += 56
    return im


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


def layout_words(words, size, maxw=900, seed=0, cy=0.5):
    """Xếp chữ thành dòng, mỗi chữ lệch nhẹ (kiểu mẫu)."""
    rnd = random.Random(seed)
    f = osw(size)
    sp = f.getbbox(' ')[2] + size * 0.12
    lines, cur, cw = [], [], 0
    for w in words:
        ww = f.getbbox(w)[2]
        if cur and cw + sp + ww > maxw:
            lines.append((cur, cw)); cur, cw = [], 0
        cur.append((w, ww)); cw += (sp if cw else 0) + ww
    if cur:
        lines.append((cur, cw))
    lh = size * 1.28
    y0 = H * cy - lh * len(lines) / 2 + lh / 2
    pos = []
    for li, (ln, lw) in enumerate(lines):
        x = W / 2 - lw / 2
        for w, ww in ln:
            pos.append((x + ww / 2 + rnd.uniform(-8, 8), y0 + li * lh + rnd.uniform(-6, 6)))
            x += ww + sp
    return pos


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

    scenes = []
    for sc in spec['scenes']:
        S = Scene()
        S.raw = sc
        S.t0 = 0.0 if not scenes else T(sc.get('at'), 0) + float(sc.get('dt', 0))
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
            if e.get('out') is not None:
                e['tout'] = T(e['out'], None)
            ty = e.get('type')
            if ty == 'words':
                sid = e.get('at', sc.get('at'))
                t1 = E(sid) if sid is not None else e['t'] + 2.5
                ws = e['text'].split()
                e['wt'] = word_times(ws, e['t'], t1)
                e['wpos'] = layout_words(ws, e.get('size', 120), e.get('maxw', 900), seed=len(scenes), cy=e.get('y', 0.5))
                e['wspr'] = [text_sprite(w, e.get('size', 120), col(e.get('c')) if w not in e.get('hl', []) else YEL) for w in ws]
                e['strike'] = [i for i, w in enumerate(ws) if w in e.get('strike', [])]
            elif ty == 'big':
                e['spr'] = text_sprite(e['text'], e.get('size', 160), col(e.get('c', 'yellow')), weight=e.get('w', 'SemiBold'))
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
                e['spr'] = article_card(e, e.get('w', 900))
            S.els.append(e)
        scenes.append(S)
    for i, S in enumerate(scenes):
        S.t1 = scenes[i + 1].t0 if i + 1 < len(scenes) else total
    return scenes


def ent(e, t, kind='pop'):
    k = (t - e['t']) / float(e.get('in', 0.35))
    if k < 0:
        return None
    a = min(1, k * 2)
    if e.get('tout') is not None and t >= e['tout']:
        a *= max(0, 1 - (t - e['tout']) / 0.25)
    an = e.get('anim', kind)
    x, y = e.get('x', 0.5) * W, e.get('y', 0.5) * H
    s = 1.0
    if an == 'pop':
        s = 0.5 + 0.5 * back(k)
    elif an in ('left', 'right', 'up', 'down'):
        off = (1 - eout(k)) * 1.1
        x += {'left': -W, 'right': W}.get(an, 0) * off
        y += {'up': -H * 0.6, 'down': H * 0.6}.get(an, 0) * off
    elif an == 'fade':
        pass
    if e.get('bob'):
        y += 10 * math.sin((t - e['t']) * 2.2)
    return x, y, a, s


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
        cw, ch = im.width / z * (W / im.width) * (im.width / W) / 1.12, None
        sw, shh = int(W * 1.12 / z), int(H * 1.12 / z)
        x0, y0 = (im.width - sw) // 2, (im.height - shh) // 2
        fr.alpha_composite(im.crop((max(0, x0), max(0, y0), max(0, x0) + min(sw, im.width), max(0, y0) + min(shh, im.height))).resize((W, H), Image.BILINEAR))
    if S.raw.get('overlay'):  # phủ màu chủ đề lên nền ảnh/vệ tinh
        oc = col(S.raw['overlay'])
        fr.alpha_composite(Image.new('RGBA', (W, H), oc + (int(255 * float(S.raw.get('overlay_a', 0.28))),)))
    n = 0
    for e in S.els:
        if t < e['t']:
            continue
        ty = e['type']
        if ty == 'words':
            for i, (sp, (x, y), wt) in enumerate(zip(e['wspr'], e['wpos'], e['wt'])):
                if t < wt:
                    break
                k = (t - wt) / 0.18
                put(fr, sp, x, y + (1 - eout(k)) * 30, a=min(1, k * 1.5))
                n += 1
                if i in e['strike'] and t > wt + 0.5:
                    fk = eout((t - wt - 0.5) / 0.3)
                    d = ImageDraw.Draw(fr)
                    d.line([(x - sp.width / 2 + 16, y + 6), (x - sp.width / 2 + 16 + (sp.width - 32) * fk, y + 6)], fill=RED + (255,), width=10)
            continue
        r = ent(e, t, 'pop' if ty in ('big', 'cut') else 'up')
        if r is None:
            continue
        x, y, a, s = r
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
            continue
        if ty == 'strike':
            fk = eout((t - e['t']) / 0.35)
            x1, x2 = e['x1'] * W, e['x2'] * W
            ImageDraw.Draw(fr).line([(x1, y), (x1 + (x2 - x1) * fk, y)], fill=RED + (255,), width=int(e.get('lw', 12)))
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
                ImageDraw.Draw(fr).rectangle([bx - bw / 2, y - hh, bx + bw / 2, y], fill=cc + (255,))
                if e.get('labels'):
                    put(fr, text_sprite(str(e['labels'][j]), 46, WHITE), bx, y + 50, a=g)
                if e.get('tops'):
                    put(fr, text_sprite(str(e['tops'][j]), 54, YEL), bx, y - hh - 45, a=g)
            continue
        if e.get('spr') is not None:
            put(fr, e['spr'], x, y, a=a, s=s * e.get('scale', 1.0), rot=e.get('rot', 0))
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
        while s > 40 and osw(s, 'SemiBold').getbbox(t)[2] > 660:
            s -= 4
        sps.append(text_sprite(t, s, col(ln.get('c', 'white')), weight='SemiBold'))
    tot = sum(sp.height - 30 for sp in sps) + (80 if T.get('chip') else 0)
    y = max(20, (TH - tot) / 2)
    for sp in sps:
        im.alpha_composite(sp, (30, int(y - 15)))
        y += sp.height - 30
    if T.get('chip'):
        f = osw(40, 'SemiBold')
        t = str(T['chip']).upper()
        w = f.getbbox(t)[2] + 40
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([50, y + 10, 50 + w, y + 72], radius=10, fill=YEL + (255,))
        d.text((70, y + 12), t, font=f, fill=(20, 20, 20, 255))
    im.convert('RGB').save(path, quality=92)


def main():
    dry = os.environ.get('DRY') == '1'
    spec = m2.load_spec()
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(WORK, exist_ok=True)
    starts, ends, total, voice = m2.timeline(spec, dry)
    print(f'cau {len(starts)} tong {total:.1f} giay (collage)')
    scenes = build(spec, starts, ends, total)
    B = bg_black()

    def frame_at(t):
        si = max(i for i, S in enumerate(scenes) if S.t0 <= t + 1e-6)
        S = scenes[si]
        fr = (bg_grid(S.raw.get('tint', spec.get('tint', 'gray'))) if S.bg == 'grid' else B).copy()
        n = draw_scene(S, t, fr)
        if t - S.t0 < 0.12 and si > 0 and S.raw.get('flash', True):  # nháy cắt cảnh
            k = 1 - (t - S.t0) / 0.12
            fr = Image.blend(fr, Image.new('RGBA', (W, H), (255, 255, 255, 255)), 0.12 * k)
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
