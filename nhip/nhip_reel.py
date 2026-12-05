#!/usr/bin/env python3
"""Reels quảng cáo NHỊP – máy dựng viết lại 05/12/2026 (repo nhat323/avf-ent, thư mục nhip/).

Bám đúng mẫu reel đã đăng (24/11/2026, 6 cảnh, 9:16):
  1) đêm: đồng hồ + "Hôm nay đăng gì đây?" + ô soạn bài trống
  2) đêm: "Vài ngày không đăng" + biểu đồ tương tác tụt + dấu đỏ
  3) sáng: "Chỉ cần nói yêu cầu" – điện thoại, gõ yêu cầu, AI viết bài kèm ảnh + hashtag
  4) sáng: "Tự làm video Reels" – gõ yêu cầu, máy nhỏ dựng video
  5) sáng: "Tự đăng đúng giờ" – lịch tuần tự điền + chip nền tảng + AI trả lời
  6) xanh đậm: logo Nhịp + vòng sóng + "Bạn lo bán hàng. Nhịp lo nội dung mỗi ngày." + nút nhắn tin
Phụ đề: cụm ≤ 5 chữ, nền đen bo góc, gần đáy.

Spec (JSON): {job, lines:[6 câu], scene:{shop, avatar, s1_time, s1_sub, s2_title, s2_stamp, s3_req,
              s3_body:[...], s3_tags, s4_req, product, pcolor, pbg}, voice_urls:[6 link wav/mp3]}
Dùng:  SPEC_JSON=<file|chuỗi> python3 nhip/nhip_reel.py  → out/out.mp4, out/qc.jpg
Soát khung không cần giọng: DRY=1 FRAMES_AT="1,8,16,24,31,38" → out/at_*.png
"""
import json, math, os, re, subprocess, sys, urllib.request, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

S = 3                      # thiết kế ở hệ 360x640, vẽ ra 1080x1920
W, H, FPS = 360 * S, 640 * S, 30
HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, 'fonts')
OUT = os.environ.get('OUT_DIR', 'out')
WORK = os.environ.get('WORK_DIR', 'work')
SR = 44100

# màu
NIGHT_TOP, NIGHT_BOT = (13, 22, 44), (27, 36, 62)
GOLD = (247, 205, 104)
CARD_N = (31, 43, 72)
CARD_N2 = (23, 32, 56)
CREAM = (243, 241, 235)
MINT = (228, 239, 236)
TEAL = (15, 94, 87)
TEAL_L = (108, 207, 208)
BG6 = (6, 97, 92)
RED = (229, 83, 75)
ORANGE = (243, 146, 55)
INK = (40, 44, 52)
GREY = (138, 146, 160)


_fc = {}


def F(size, w='Bold'):
    k = (size, w)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(os.path.join(FONTS, f'BeVietnamPro-{w}.ttf'), int(size * S))
    return _fc[k]


def P(*v):
    return tuple(int(round(x * S)) for x in v)


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def mix(c1, c2, k):
    return tuple(int(c1[i] + (c2[i] - c1[i]) * k) for i in range(3))


# ---------------------------------------------------------------- spec
def load_spec():
    s = os.environ.get('SPEC_JSON', '')
    if not s:
        sys.exit('thieu SPEC_JSON')
    if os.path.exists(s):
        s = open(s, encoding='utf-8').read()
    spec = json.loads(s)
    if isinstance(spec, str):
        spec = json.loads(spec)
    lines = [re.sub(r'\s+', ' ', str(x)).strip() for x in (spec.get('lines') or [])]
    if len(lines) != 6:
        sys.exit('can dung 6 cau (lines)')
    spec['lines'] = lines
    sc = dict(spec.get('scene') or {})
    sc.setdefault('shop', 'Shop Của Bạn')
    sc['avatar'] = (str(sc.get('avatar') or sc['shop'][:1]) or 'N')[:1].upper()
    sc.setdefault('s1_time', '23:47')
    sc.setdefault('s1_sub', 'Hôm nay đăng gì đây?')
    sc.setdefault('s2_title', 'Vài ngày không đăng')
    sc.setdefault('s2_stamp', 'MẤT TƯƠNG TÁC')
    sc.setdefault('s3_req', 'Viết bài giới thiệu sản phẩm mới về shop')
    sc['s3_body'] = [str(x) for x in (sc.get('s3_body') or ['Sản phẩm mới đã về shop.'])][:3]
    sc.setdefault('s3_tags', '#shop #moive #hot')
    sc.setdefault('s4_req', 'Làm video Reels giới thiệu sản phẩm mới')
    sc.setdefault('product', 'bag')
    sc['pcolor'] = tuple(sc.get('pcolor') or (60, 120, 200))
    sc['pbg'] = tuple(sc.get('pbg') or (226, 236, 250))
    spec['scene'] = sc
    return spec


# ---------------------------------------------------------------- âm thanh
def fetch(url, path):
    if os.path.exists(path) and os.path.getsize(path) > 0:
        return path
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req, timeout=120) as r, open(path, 'wb') as f:
        f.write(r.read())
    return path


def decode(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(raw, dtype=np.float32).copy()
    # cắt lặng đầu/cuối (TTS hay dư lặng)
    thr = 0.012
    idx = np.where(np.abs(a) > thr)[0]
    if len(idx):
        a = a[max(0, idx[0] - int(0.04 * SR)): min(len(a), idx[-1] + int(0.12 * SR))]
    return a


def timeline(spec, dry):
    urls = spec.get('voice_urls') or []
    voices, durs = [], []
    for i, ln in enumerate(spec['lines']):
        if dry or i >= len(urls) or not urls[i]:
            dd = spec.get('dry_durs')
            durs.append(float(dd[i]) if dd else max(2.5, len(ln.split()) * 0.36))
            voices.append(None)
            continue
        ext = '.wav' if '.wav' in urls[i] else '.mp3'
        p = fetch(urls[i], os.path.join(WORK, f'v{i + 1}{ext}'))
        a = decode(p)
        voices.append(a)
        durs.append(len(a) / SR)
    starts, t = [], 0.3
    for i in range(6):
        starts.append(t)
        t += durs[i] + (0.35 if i < 5 else 0)
    total = t + 0.9
    # mốc đổi cảnh: ngay trước câu
    cuts = [0.0] + [starts[i] - 0.06 for i in range(1, 6)] + [total + 1]
    return starts, durs, voices, cuts, total


def build_audio(starts, voices, total, path):
    N = int(total * SR) + SR
    mixw = np.zeros(N, np.float32)
    for st, a in zip(starts, voices):
        if a is None:
            continue
        i0 = int(st * SR)
        seg = a[: N - i0]
        mixw[i0:i0 + len(seg)] += seg
    mixw = mixw[: int(total * SR)]
    peak = float(np.max(np.abs(mixw))) or 1.0
    mixw = mixw / peak * 0.9
    pcm = (np.clip(np.stack([mixw, mixw], 1), -1, 1) * 32767).astype('<i2').tobytes()
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm)


# ---------------------------------------------------------------- chữ
def word_times(line, start, dur):
    ws = line.split()
    wt = [len(w) + 2 + (4 if re.search(r'[,.!?]$', w) else 0) for w in ws]
    tot = float(sum(wt)) or 1.0
    acc, out = 0.0, []
    for x in wt:
        out.append(start + dur * acc / tot)
        acc += x
    return out


def chunks(line):
    """Cụm phụ đề ≤ 5 chữ, ngắt ở dấu phẩy/chấm."""
    ws = line.split()
    out, cur = [], []
    for i, w in enumerate(ws):
        cur.append(i)
        end = re.search(r'[,.!?]$', w)
        if len(cur) >= 6 or (end and len(cur) >= 2) or i == len(ws) - 1:
            out.append(cur); cur = []
    # cụm 1 chữ lẻ → gộp vào cụm trước
    fixed = []
    for c in out:
        if fixed and len(c) == 1 and len(fixed[-1]) < 6:
            fixed[-1] = fixed[-1] + c
        else:
            fixed.append(c)
    return fixed


def text_c(d, cx, y, s, f, fill, anchor='mt'):
    d.text((cx, y), s, font=f, fill=fill, anchor=anchor)


def wrap(d, s, f, maxw):
    lines, cur = [], ''
    for w in s.split():
        t = (cur + ' ' + w).strip()
        if cur and d.textlength(t, font=f) > maxw:
            lines.append(cur); cur = w
        else:
            cur = t
    if cur:
        lines.append(cur)
    return lines


def subtitle(im, s):
    if not s:
        return
    d = ImageDraw.Draw(im)
    f = F(15.5, 'Bold')
    tw = d.textlength(s, font=f)
    cx, cy = W / 2, 577 * S
    padx, h = 6 * S, 22 * S
    d.rounded_rectangle([cx - tw / 2 - padx, cy - h / 2, cx + tw / 2 + padx, cy + h / 2], radius=4 * S, fill=(8, 8, 10))
    d.text((cx, cy), s, font=f, fill=(255, 255, 255), anchor='mm')


def over(im, layer, alpha):
    """Dán layer RGBA với độ mờ alpha."""
    if alpha <= 0:
        return
    if alpha < 1:
        a = layer.getchannel('A').point(lambda v: int(v * alpha))
        layer = layer.copy(); layer.putalpha(a)
    im.alpha_composite(layer)


def shadow_card(size, box, radius, fill, blur=6, sh_alpha=40, outline=None):
    lay = Image.new('RGBA', size, (0, 0, 0, 0))
    sh = Image.new('L', size, 0)
    x0, y0, x1, y1 = box
    ImageDraw.Draw(sh).rounded_rectangle([x0, y0 + 2 * S, x1, y1 + 3 * S], radius=radius, fill=sh_alpha)
    sh = sh.filter(ImageFilter.GaussianBlur(blur * S / 2))
    lay.paste((0, 0, 0, 255), (0, 0), sh)
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle(box, radius=radius, fill=fill + (255,) if len(fill) == 3 else fill, outline=outline,
                        width=max(1, S) if outline else 0)
    return lay


# ---------------------------------------------------------------- sản phẩm
def product_icon(d, cx, cy, sz, kind, col):
    """Vẽ biểu tượng sản phẩm phẳng, tâm (cx,cy) theo px thật, sz = nửa bề ngang."""
    dark = mix(col, (0, 0, 0), 0.25)
    light = mix(col, (255, 255, 255), 0.55)
    u = sz / 40.0
    def p(x, y):
        return (cx + x * u, cy + y * u)
    if kind == 'shoe':
        d.polygon([p(-36, 14), p(-34, -16), p(-22, -18), p(-8, -2), p(26, 6), p(38, 12), p(38, 18), p(-36, 18)], fill=col)
        d.rectangle([p(-37, 18), p(39, 23)], fill=(245, 245, 245))
        for k in range(3):
            x = -20 + k * 6
            d.line([p(x, -14 + k * 2), p(x + 9, -6 + k * 3)], fill=light, width=max(1, int(2 * u)))
    elif kind == 'cup':
        d.polygon([p(-24, -22), p(24, -22), p(18, 26), p(-18, 26)], fill=col)
        d.rounded_rectangle([p(-28, -30), p(28, -20)], radius=int(4 * u), fill=dark)
        d.ellipse([p(18, -10), p(36, 10)], outline=col, width=int(5 * u))
        d.rectangle([p(-22, -4), p(22, 6)], fill=light)
        for k in range(3):
            x = -10 + k * 10
            d.arc([p(x - 4, -48), p(x + 4, -32)], 90, 270, fill=light, width=max(1, int(2 * u)))
    elif kind == 'bottle':
        d.rounded_rectangle([p(-20, -12), p(20, 30)], radius=int(9 * u), fill=col)
        d.rectangle([p(-8, -26), p(8, -12)], fill=dark)
        d.rounded_rectangle([p(-12, -36), p(12, -26)], radius=int(3 * u), fill=mix(col, (40, 40, 40), 0.6))
        d.rounded_rectangle([p(-13, 0), p(13, 18)], radius=int(3 * u), fill=light)
    elif kind == 'cake':
        d.rounded_rectangle([p(-30, -2), p(30, 26)], radius=int(5 * u), fill=col)
        d.rounded_rectangle([p(-30, -6), p(30, 4)], radius=int(5 * u), fill=(255, 250, 245))
        for k in range(5):
            x = -24 + k * 12
            d.ellipse([p(x - 5, 0), p(x + 5, 10)], fill=(255, 250, 245))
        d.rectangle([p(-2, -24), p(2, -6)], fill=light)
        d.ellipse([p(-4, -34), p(4, -24)], fill=(255, 190, 80))
    elif kind == 'dress':
        d.polygon([p(-10, -30), p(10, -30), p(14, -6), p(32, 30), p(-32, 30), p(-14, -6)], fill=col)
        d.line([p(-10, -30), p(-6, -40)], fill=dark, width=int(3 * u))
        d.line([p(10, -30), p(6, -40)], fill=dark, width=int(3 * u))
        d.rectangle([p(-14, -8), p(14, -3)], fill=dark)
    else:  # bag
        d.arc([p(-16, -34), p(16, -2)], 180, 360, fill=dark, width=int(5 * u))
        d.rounded_rectangle([p(-30, -16), p(30, 28)], radius=int(6 * u), fill=col)
        d.rounded_rectangle([p(-30, -16), p(30, 0)], radius=int(6 * u), fill=dark)
        d.rounded_rectangle([p(-5, -4), p(5, 6)], radius=int(2 * u), fill=(240, 200, 110))


# ---------------------------------------------------------------- nền
def night_bg():
    y = np.linspace(0, 1, H)[:, None]
    top, bot = np.array(NIGHT_TOP, np.float32), np.array(NIGHT_BOT, np.float32)
    img = top + (bot - top) * y[..., None]
    img = np.repeat(img, W, axis=1)
    return Image.fromarray(img.astype(np.uint8), 'RGB').convert('RGBA')


rng = np.random.RandomState(7)
STARS = [(rng.uniform(0, 360), rng.uniform(0, 420), rng.uniform(0.6, 1.4), rng.uniform(0, 6.28), rng.uniform(0.6, 1.8))
         for _ in range(95)]


def draw_night(im, t):
    d = ImageDraw.Draw(im)
    for x, y, r, ph, sp in STARS:
        a = 0.45 + 0.55 * (0.5 + 0.5 * math.sin(t * sp + ph))
        c = int(160 + 95 * a)
        rr = r * S * 0.5
        d.ellipse([x * S - rr, y * S - rr, x * S + rr, y * S + rr], fill=(c, c, min(255, c + 10), int(255 * a)))
    # trăng khuyết
    cx, cy, r = 331 * S, 32 * S, 13 * S
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(250, 226, 150))
    d.ellipse([cx - r - 7 * S, cy - r - 4 * S, cx + r - 7 * S, cy + r - 4 * S], fill=mix(NIGHT_TOP, NIGHT_BOT, 0.05))


def light_bg(base):
    im = Image.new('RGBA', (W, H), base + (255,))
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    teal = mix(base, (170, 210, 205), 0.35)
    d.ellipse(P(-90, -40, 110, 160), fill=teal + (255,))
    d.ellipse(P(240, 420, 440, 620), fill=teal + (255,))
    d.ellipse(P(-12, 512, 52, 576), fill=(250, 214, 190, 255))
    im.alpha_composite(lay)
    return im


def badge(im):
    d = ImageDraw.Draw(im)
    f = F(11, 'Bold')
    tw = d.textlength('Nhịp', font=f)
    x1, y0 = 342 * S, 15 * S
    x0 = x1 - tw - 22 * S
    d.rounded_rectangle([x0, y0, x1, y0 + 19 * S], radius=10 * S, fill=TEAL)
    d.ellipse([x0 + 7 * S, y0 + 7 * S, x0 + 12 * S, y0 + 12 * S], fill=ORANGE)
    d.text((x0 + 15 * S, y0 + 9.5 * S), 'Nhịp', font=f, fill=(255, 255, 255), anchor='lm')


def titles(im, title, sub, sub_a, col=TEAL):
    d = ImageDraw.Draw(im)
    d.text((W / 2, 70 * S), title, font=F(24.5, 'ExtraBold'), fill=col, anchor='mm')
    if sub and sub_a > 0:
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(lay).text((W / 2, 102 * S), sub, font=F(14, 'SemiBold'), fill=(45, 45, 45, 255), anchor='mm')
        over(im, lay, sub_a)


# ---------------------------------------------------------------- cảnh 1
def scene1(im, t, sc):
    draw_night(im, t)
    d = ImageDraw.Draw(im)
    d.text((W / 2, 72 * S), sc['s1_time'], font=F(48, 'ExtraBold'), fill=GOLD, anchor='mm')
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(lay).text((W / 2, 121 * S), sc['s1_sub'], font=F(19, 'Bold'), fill=(232, 236, 244, 255), anchor='mm')
    over(im, lay, ease((t - 0.35) / 0.4))
    k = ease((t - 0.6) / 0.45)
    if k > 0:
        dy = (1 - k) * 14 * S
        box = (30 * S, 200 * S + dy, 330 * S, 372 * S + dy)
        card = shadow_card((W, H), box, 14 * S, CARD_N, blur=10, sh_alpha=90, outline=(48, 62, 98))
        cd = ImageDraw.Draw(card)
        ax, ay = 61 * S, 230 * S + dy
        cd.ellipse([ax - 15 * S, ay - 15 * S, ax + 15 * S, ay + 15 * S], fill=(245, 185, 113))
        cd.text((ax, ay), sc['avatar'], font=F(13, 'Bold'), fill=(110, 60, 20), anchor='mm')
        cd.text((86 * S, 222 * S + dy), sc['shop'], font=F(13, 'Bold'), fill=(238, 240, 246), anchor='lm')
        cd.text((86 * S, 238 * S + dy), 'Tạo bài viết', font=F(8.5, 'Medium'), fill=(140, 150, 172), anchor='lm')
        cd.rounded_rectangle([46 * S, 260 * S + dy, 314 * S, 325 * S + dy], radius=8 * S, fill=CARD_N2)
        cd.text((60 * S, 281 * S + dy), 'Bạn đang nghĩ gì?', font=F(12, 'Medium'), fill=(138, 148, 173), anchor='lm')
        if int(t * 2.2) % 2 == 0:
            cd.rectangle([60 * S, 292 * S + dy, 61.2 * S, 309 * S + dy], fill=(230, 232, 240))
        cd.text((46 * S, 346 * S + dy), 'Bài gần nhất: 3 ngày trước', font=F(10, 'Bold'), fill=(232, 119, 107), anchor='lm')
        over(im, card, k)


# ---------------------------------------------------------------- cảnh 2
CHART = [(50, 253), (88, 240), (128, 246), (170, 233), (210, 287), (250, 330), (280, 352), (310, 372)]


def scene2(im, t, sc):
    draw_night(im, t + 7)
    d = ImageDraw.Draw(im)
    d.text((W / 2, 73 * S), sc['s2_title'], font=F(28, 'ExtraBold'), fill=GOLD, anchor='mm')
    box = (30 * S, 157 * S, 330 * S, 415 * S)
    card = shadow_card((W, H), box, 12 * S, CARD_N, blur=10, sh_alpha=90, outline=(45, 58, 92))
    cd = ImageDraw.Draw(card)
    cd.text((47 * S, 182 * S), 'Tương tác của page', font=F(12, 'Bold'), fill=(236, 238, 244), anchor='lm')
    for y in (233, 283, 333, 383):
        cd.line([47 * S, y * S, 313 * S, y * S], fill=(52, 65, 98), width=max(1, S // 2 + 1))
    im.alpha_composite(card)
    # vẽ đường dần
    prog = clamp(t / 1.5) * (len(CHART) - 1)
    pts = [(x * S, y * S) for x, y in CHART]
    end = None
    for i in range(len(pts) - 1):
        if prog <= i:
            break
        k = clamp(prog - i)
        a, b = pts[i], pts[i + 1]
        q = (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)
        col = TEAL_L if i < 4 else RED
        d.line([a, q], fill=col, width=int(2.6 * S))
        d.ellipse([q[0] - 1.3 * S, q[1] - 1.3 * S, q[0] + 1.3 * S, q[1] + 1.3 * S], fill=col)
        end = (q, col)
    if end:
        q, col = end
        r = 4 * S
        d.ellipse([q[0] - r, q[1] - r, q[0] + r, q[1] + r], fill=col)
    # dấu đỏ
    ks = (t - 1.9) / 0.18
    if ks > 0:
        sz = 1.0 + 0.35 * (1 - ease(ks))
        f = F(21, 'ExtraBold')
        tw = ImageDraw.Draw(im).textlength(sc['s2_stamp'], font=f)
        bw, bh = tw + 30 * S, 58 * S
        st = Image.new('RGBA', (int(bw + 20 * S), int(bh + 20 * S)), (0, 0, 0, 0))
        sd = ImageDraw.Draw(st)
        sd.rounded_rectangle([10 * S, 10 * S, 10 * S + bw, 10 * S + bh], radius=7 * S, outline=RED, width=int(3 * S))
        sd.text((10 * S + bw / 2, 10 * S + bh / 2), sc['s2_stamp'], font=f, fill=RED, anchor='mm')
        st = st.rotate(-7, resample=Image.BICUBIC, expand=True)
        if sz != 1.0:
            st = st.resize((int(st.width * sz), int(st.height * sz)), Image.BICUBIC)
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        lay.alpha_composite(st, (int(W / 2 - st.width / 2), int(466 * S - st.height / 2)))
        over(im, lay, ease(ks))


# ---------------------------------------------------------------- điện thoại
def phone(tab):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle(P(50, 157, 310, 548), radius=24 * S, fill=(250, 250, 248, 255), outline=(22, 22, 24), width=int(3.4 * S))
    d.rounded_rectangle(P(150, 168, 210, 180), radius=6 * S, fill=(20, 20, 22))
    d.text(P(72, 176), '09:00', font=F(9.5, 'SemiBold'), fill=INK, anchor='lm')
    d.ellipse(P(70, 199, 76, 205), fill=ORANGE)
    d.text(P(80, 202), 'Nhịp', font=F(12, 'ExtraBold'), fill=TEAL, anchor='lm')
    d.text(P(296, 202), tab, font=F(9, 'Medium'), fill=(150, 150, 150), anchor='rm')
    return lay


def input_box(lay, text, n_chars, sent, cursor_on):
    lay.alpha_composite(shadow_card((W, H), P(63, 220, 297, 268), 8 * S, (255, 255, 255), blur=6, sh_alpha=35))
    d = ImageDraw.Draw(lay)
    f = F(10.6, 'SemiBold')
    shown = text[:n_chars]
    ls = wrap(d, shown, f, 172 * S) if shown else []
    y = 237 * S if len(ls) > 1 else 244 * S
    for i, l in enumerate(ls[:2]):
        d.text((77 * S, y + i * 14 * S), l, font=f, fill=INK, anchor='lm')
    if cursor_on and not sent:
        if ls:
            lx = 77 * S + d.textlength(ls[min(len(ls), 2) - 1], font=f)
            ly = y + (min(len(ls), 2) - 1) * 14 * S
        else:
            lx, ly = 77 * S, 244 * S
        d.rectangle([lx + 1 * S, ly - 6 * S, lx + 1.8 * S, ly + 6 * S], fill=INK)
    c = (280 * S, 244 * S)
    r = 10 * S
    d.ellipse([c[0] - r, c[1] - r, c[0] + r, c[1] + r], fill=ORANGE if sent else TEAL)
    d.polygon([(c[0] - 3 * S, c[1] - 5 * S), (c[0] - 3 * S, c[1] + 5 * S), (c[0] + 5 * S, c[1])], fill=(255, 255, 255))


def scene3(im, t, sc, dur):
    titles(im, 'Chỉ cần nói yêu cầu', 'AI tự viết bài + ảnh + hashtag', ease((t - 0.5) / 0.4))
    badge(im)
    lay = phone('Viết bài')
    req = sc['s3_req']
    t_type0, t_type1 = 0.45, min(2.0, dur * 0.3)
    n = int(len(req) * clamp((t - t_type0) / (t_type1 - t_type0)))
    sent = t >= t_type1 + 0.25
    input_box(lay, req, n, sent, int(t * 2.4) % 2 == 0)
    tc = t_type1 + 0.45
    k = ease((t - tc) / 0.35)
    if k > 0:
        card = shadow_card((W, H), P(63, 283, 297, 530), 8 * S, (255, 255, 255), blur=8, sh_alpha=40)
        cd = ImageDraw.Draw(card)
        cd.rounded_rectangle(P(75, 293, 285, 407), radius=4 * S, fill=sc['pbg'])
        cd.ellipse(P(130, 300, 230, 400), fill=(253, 240, 224))
        product_icon(cd, 180 * S, 350 * S, 42 * S, sc['product'], sc['pcolor'])
        # chữ bài viết hiện dần theo từng chữ
        body = ' '.join(sc['s3_body'])
        words = body.split()
        tb0, tb1 = tc + 0.4, max(tc + 1.4, dur * 0.74)
        nw = int(len(words) * clamp((t - tb0) / (tb1 - tb0)))
        f = F(9.6, 'Medium')
        y = 425 * S
        for para in sc['s3_body']:
            pw = para.split()
            take = pw[:max(0, nw)]
            nw -= len(pw)
            if not take:
                break
            for l in wrap(cd, ' '.join(take), f, 196 * S):
                cd.text((76 * S, y), l, font=f, fill=INK, anchor='lm')
                y += 14.5 * S
        if t >= tb1 + 0.1:
            cd.text((76 * S, y + 4 * S), sc['s3_tags'], font=F(9.2, 'Bold'), fill=(44, 123, 196), anchor='lm')
        if t >= tb1 + 0.4:
            cd.text((285 * S, 515 * S), 'AI viết xong · 10 giây', font=F(8.4, 'SemiBold'), fill=TEAL, anchor='rm')
        lay2 = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        lay2.alpha_composite(card, (0, int((1 - k) * 10 * S)))
        over(lay, lay2, k)
    im.alpha_composite(lay)


# ---------------------------------------------------------------- cảnh 4
SCREENS = [(220, 212, 240), (251, 215, 182), (196, 228, 222), (220, 212, 240)]


def scene4(im, t, sc, dur):
    titles(im, 'Tự làm video Reels', 'đúng chủ đề, đúng kênh của bạn', ease((t - 0.5) / 0.4))
    badge(im)
    lay = phone('Video')
    req = sc['s4_req']
    t_type0, t_type1 = 0.4, min(1.8, dur * 0.3)
    n = int(len(req) * clamp((t - t_type0) / (t_type1 - t_type0)))
    sent = t >= t_type1 + 0.2
    input_box(lay, req, n, sent, int(t * 2.4) % 2 == 0)
    tm = t_type1 + 0.4
    k = ease((t - tm) / 0.35)
    if k > 0:
        m = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        md = ImageDraw.Draw(m)
        md.rounded_rectangle(P(125, 283, 235, 480), radius=10 * S, fill=(30, 36, 62))
        t_done = max(tm + 1.6, dur * 0.62)
        done = t >= t_done
        if done:
            ci = int((t - t_done) / 0.9) % len(SCREENS)
            scr = SCREENS[1 + (ci % 2)]
        else:
            scr = SCREENS[0]
        md.rounded_rectangle(P(133, 291, 227, 448), radius=5 * S, fill=scr)
        product_icon(md, 180 * S, 370 * S, 38 * S, sc['product'], sc['pcolor'])
        if done:
            md.ellipse(P(166, 358, 194, 386), fill=(255, 255, 255))
            md.polygon([P(176, 365), P(176, 379), P(188, 372)], fill=(25, 30, 50))
            md.rounded_rectangle(P(137, 457, 223, 462), radius=2 * S, fill=ORANGE)
            md.text(P(180, 494), 'Video xong · có giọng đọc, phụ đề, nhạc', font=F(8.6, 'SemiBold'), fill=TEAL, anchor='mm')
        else:
            pc = clamp((t - tm) / (t_done - tm))
            md.rounded_rectangle(P(137, 457, 223, 462), radius=2 * S, fill=(70, 76, 100))
            md.rounded_rectangle([137 * S, 457 * S, (137 + 86 * pc) * S, 462 * S], radius=2 * S, fill=ORANGE)
            md.text(P(180, 451), f'Đang dựng... {int(pc * 100)}%', font=F(7, 'Bold'), fill=(40, 40, 60), anchor='mm')
        lay2 = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        lay2.alpha_composite(m, (0, int((1 - k) * 12 * S)))
        over(lay, lay2, k)
    im.alpha_composite(lay)


# ---------------------------------------------------------------- cảnh 5
DAYS = ['T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'CN']
CHIPS = [('Facebook', (24, 119, 242)), ('Instagram', (225, 64, 120)), ('TikTok', (17, 17, 17)), ('Zalo OA', (0, 104, 255))]


def scene5(im, t, sc, dur, t_ai):
    titles(im, 'Tự đăng đúng giờ', 'đều đặn mỗi ngày', ease((t - 0.7) / 0.4))
    badge(im)
    lay = shadow_card((W, H), P(22, 140, 338, 418), 12 * S, (255, 255, 255), blur=10, sh_alpha=35)
    d = ImageDraw.Draw(lay)
    d.text(P(40, 165), 'Lịch đăng tuần này', font=F(13, 'Bold'), fill=INK, anchor='lm')
    for i, day in enumerate(DAYS):
        y = 196 + i * 31.5
        d.text(P(42, y), day, font=F(11, 'SemiBold'), fill=(110, 110, 110), anchor='lm')
        filled = t >= 0.5 + i * 0.34
        if filled:
            d.rounded_rectangle(P(73, y - 10, 320, y + 10), radius=5 * S, fill=(226, 241, 237))
            d.text(P(83, y), ('Bài viết' if i % 2 == 0 else 'Reels') + '  ·  19:30', font=F(10, 'Bold'), fill=(40, 52, 58), anchor='lm')
            d.text(P(298, y), 'Đã đăng', font=F(7.6, 'SemiBold'), fill=(46, 140, 110), anchor='rm')
            d.ellipse(P(303, y - 4, 311, y + 4), fill=(46, 158, 126))
        else:
            d.rounded_rectangle(P(73, y - 10, 320, y + 10), radius=5 * S, fill=(238, 238, 236))
    im.alpha_composite(lay)
    t_chip = 0.5 + 7 * 0.34 + 0.2
    f = F(10, 'Bold')
    widths = [d.textlength(n, font=f) + 20 * S for n, _ in CHIPS]
    gap = 5 * S
    x = W / 2 - (sum(widths) + gap * 3) / 2
    for i, (name, col) in enumerate(CHIPS):
        k = ease((t - t_chip - i * 0.12) / 0.25)
        if k > 0:
            c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            cd = ImageDraw.Draw(c)
            cd.rounded_rectangle([x, 437 * S, x + widths[i], 459 * S], radius=10 * S, fill=col)
            cd.text((x + widths[i] / 2, 448 * S), name, font=f, fill=(255, 255, 255), anchor='mm')
            over(im, c, k)
        x += widths[i] + gap
    k = ease((t - t_ai) / 0.3)
    if k > 0:
        c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        cd = ImageDraw.Draw(c)
        s = '+ AI trả lời bình luận & tin nhắn'
        f2 = F(9, 'SemiBold')
        tw = cd.textlength(s, font=f2)
        cd.rounded_rectangle([W / 2 - tw / 2 - 9 * S, 480 * S, W / 2 + tw / 2 + 9 * S, 500 * S], radius=9 * S, fill=(252, 231, 214))
        cd.text((W / 2, 490 * S), s, font=f2, fill=(226, 120, 50), anchor='mm')
        over(im, c, k)


# ---------------------------------------------------------------- cảnh 6
def scene6(im, t, tw_ban, tw_nhip, tw_nhan):
    d = ImageDraw.Draw(im)
    cx, cy = W / 2, 270 * S
    sp = 62.0
    for i in range(-1, 12):
        r = 100 + i * sp + (t * 7.0) % sp
        if r < 92:
            continue
        a = clamp((r - 92) / 25) * 0.92
        rr = r * S
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=(255, 255, 255, int(255 * a)), width=max(2, int(0.9 * S)))
    k = ease(t / 0.4)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lay)
    f = F(60, 'ExtraBold')
    tw = ld.textlength('Nhịp', font=f)
    ld.text((cx - 9 * S, cy - 6 * S), 'Nhịp', font=f, fill=(255, 255, 255), anchor='mm')
    dx = cx - 9 * S + tw / 2 + 8 * S
    ld.ellipse([dx - 7 * S, cy + 4 * S, dx + 7 * S, cy + 18 * S], fill=ORANGE)
    over(im, lay, k)
    items = [
        (0.35, 329, 'Viết bài · Làm video · Tự đăng', F(15, 'SemiBold'), (242, 212, 155)),
        (tw_ban, 362, 'Bạn lo bán hàng.', F(19.5, 'Bold'), (255, 255, 255)),
        (tw_nhip, 391, 'Nhịp lo nội dung mỗi ngày.', F(19.5, 'Bold'), (255, 255, 255)),
    ]
    for t0, y, s, ff, col in items:
        a = ease((t - t0) / 0.3)
        if a > 0:
            l2 = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(l2).text((cx, y * S), s, font=ff, fill=col, anchor='mm')
            over(im, l2, a)
    a = ease((t - tw_nhan) / 0.3)
    if a > 0:
        l2 = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        ld = ImageDraw.Draw(l2)
        sc_ = 0.92 + 0.08 * a
        bw, bh = 268 * S * sc_, 47 * S * sc_
        ld.rounded_rectangle([cx - bw / 2, 463 * S - bh / 2, cx + bw / 2, 463 * S + bh / 2], radius=24 * S, fill=(255, 255, 255))
        ld.text((cx, 463 * S), 'Nhắn tin cho page Nhịp', font=F(16.5, 'Bold'), fill=TEAL, anchor='mm')
        ld.text((cx, 504 * S), 'để được tư vấn', font=F(12, 'Medium'), fill=(220, 236, 232), anchor='mm')
        over(im, l2, a)


# ---------------------------------------------------------------- dựng
def main():
    dry = os.environ.get('DRY') == '1'
    os.makedirs(OUT, exist_ok=True); os.makedirs(WORK, exist_ok=True)
    spec = load_spec()
    sc, lines = spec['scene'], spec['lines']
    starts, durs, voices, cuts, total = timeline(spec, dry)
    print(json.dumps({'job': spec.get('job'), 'duration': round(total, 2), 'durs': [round(x, 2) for x in durs]}, ensure_ascii=False))

    wts = [word_times(l, starts[i], durs[i]) for i, l in enumerate(lines)]
    subs = []   # (t0, t1, text)
    for i, l in enumerate(lines):
        ws = l.split()
        cs = chunks(l)
        for j, c in enumerate(cs):
            t0 = wts[i][c[0]]
            t1 = wts[i][cs[j + 1][0]] if j + 1 < len(cs) else (starts[i + 1] - 0.06 if i < 5 else total)
            subs.append((t0 if j else max(cuts[i], t0 - 0.05), t1, ' '.join(ws[k] for k in c)))

    def word_at(i, pat, default_frac):
        ws = lines[i].split()
        for k, w in enumerate(ws):
            if re.match(pat, w, re.I):
                return wts[i][k] - cuts[i]
        return durs[i] * default_frac

    t_ai = word_at(4, r'^AI$', 0.62)
    # câu 6: "Bạn lo bán hàng, Nhịp lo nội dung mỗi ngày. Nhắn tin ..."
    ws6 = lines[5].split()
    k_nhip = next((k for k, w in enumerate(ws6) if k > 0 and w.lower().startswith('nhịp')), None)
    k_nhan = next((k for k, w in enumerate(ws6) if w.lower().startswith('nhắn')), None)
    tw_ban = 0.55
    tw_nhip = (wts[5][k_nhip] - cuts[5]) if k_nhip is not None else durs[5] * 0.3
    tw_nhan = (wts[5][k_nhan] - cuts[5]) if k_nhan is not None else durs[5] * 0.55

    nbg = night_bg()
    cbg = light_bg(CREAM)
    mbg = light_bg(MINT)

    def frame(t):
        i = 0
        for k in range(6):
            if t >= cuts[k]:
                i = k
        u = t - cuts[i]
        dur = cuts[i + 1] - cuts[i] if i < 5 else total - cuts[i]
        if i in (0, 1):
            im = nbg.copy()
            (scene1 if i == 0 else scene2)(im, u, sc)
        elif i == 2:
            im = cbg.copy(); scene3(im, u, sc, dur)
        elif i == 3:
            im = mbg.copy(); scene4(im, u, sc, dur)
        elif i == 4:
            im = cbg.copy(); scene5(im, u, sc, dur, t_ai)
        else:
            im = Image.new('RGBA', (W, H), BG6 + (255,))
            scene6(im, u, tw_ban, tw_nhip, tw_nhan)
        cur = ''
        for a, b, s in subs:
            if a <= t < b:
                cur = s
        subtitle(im, cur)
        # chớp trắng khi đổi cảnh
        if i > 0 and u < 0.28:
            a = 0.72 * (1 - u / 0.28)
            im = Image.blend(im, Image.new('RGBA', (W, H), (255, 255, 255, 255)), a)
        return im.convert('RGB')

    at = os.environ.get('FRAMES_AT')
    if dry or at:
        pts = [float(x) for x in (at or '1,8,16,24,31,38').split(',')]
        for p in pts:
            frame(min(p, total - 0.05)).save(os.path.join(OUT, f'at_{p:g}.png'))
        if dry:
            print(json.dumps({'cuts': [round(c, 2) for c in cuts[:6]], 'total': round(total, 2)}))
            return

    wav = os.path.join(WORK, 'mix.wav')
    build_audio(starts, voices, total, wav)
    nfr = int(total * FPS)
    dst = os.path.join(OUT, 'out.mp4')
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', os.environ.get('X264_PRESET', 'veryfast'),
           '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', dst]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    qc_at = {int(FPS * (cuts[i] + 0.9)) for i in range(6)} | {int(FPS * (cuts[i] + (cuts[i + 1] - cuts[i]) * 0.85)) for i in range(5)} | {nfr - 5}
    qc = {}
    for fi in range(nfr):
        im = frame(fi / FPS)
        p.stdin.write(im.tobytes())
        if fi in qc_at:
            qc[fi] = im.resize((270, 480))
        if fi % 300 == 0:
            print(f'frame {fi}/{nfr}', flush=True)
    p.stdin.close()
    if p.wait() != 0:
        sys.exit('ffmpeg loi')
    ks = sorted(qc)
    sheet = Image.new('RGB', (270 * 6, 480 * 2), (0, 0, 0))
    for k, fi in enumerate(ks[:12]):
        sheet.paste(qc[fi], ((k % 6) * 270, (k // 6) * 480))
    sheet.save(os.path.join(OUT, 'qc.jpg'), quality=85)
    print(json.dumps({'ok': True, 'duration': round(total, 2), 'file': dst}))


if __name__ == '__main__':
    main()
