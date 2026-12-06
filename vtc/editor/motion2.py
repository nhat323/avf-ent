#!/usr/bin/env python3
"""Kênh TikTok vàng (@financialnews88888, @firefighter88888) – motion2 bản riêng vtc/ (06/12/2026).
Chép từ tdtc/editor/motion2.py (Tư Duy Tài Chính) rồi thêm cho giống video tc17/tc18 đã đăng 05/12:
ảnh khung viền neon + chữ chú thích màu (frame "neon"), vật thể cắt nền đen (type "cut"), góc khung đỏ.

Gốc tdtc: kiểu "đồ hoạ chuyển động" motion2 (viết lại 05/12/2026 trong nhat323/avf-ent/tdtc).

Bám video tc16 "Lãi suất ngân hàng tăng": nền tối lưới mờ, icon/chữ neon phát sáng, ảnh thẻ viền trắng
có chip chữ, số đếm, đường tự vẽ, chip câu hỏi đỏ, máy quay lướt/zoom theo phần tử mới, chuyển bảng
lướt ngang (slide) hoặc "xuyên qua" (through). Không phụ đề.

Dùng:
  SPEC_JSON=<file|chuỗi JSON> FORMAT=portrait|landscape python3 tdtc/editor/motion2.py
    → out/out.mp4, out/qc.jpg (+ out/thumb.jpg nếu spec có "thumb")
  Soát khung không cần giọng: DRY=1 FRAMES_AT="0.5,12,40" … → out/at_*.png
Spec: xem tdtc/README.md.
"""
import json, math, os, re, subprocess, sys, time, urllib.request, hashlib
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))           # gốc repo
FONT = os.path.join(HERE, 'fonts', 'Montserrat.ttf')
OUT = os.environ.get('OUT_DIR', 'out')
WORK = os.environ.get('WORK_DIR', 'work')
FPS = 30
IMG_BASE = os.environ.get('IMG_BASE', 'https://raw.githubusercontent.com/nhat323/avf-ent/tdtc-assets/tdtc/')

COL = {
    'red': (255, 64, 52), 'do': (255, 64, 52),
    'lime': (190, 244, 58), 'xanh': (190, 244, 58), 'green': (190, 244, 58),
    'yellow': (255, 196, 34), 'vang': (255, 196, 34),
    'white': (240, 240, 236), 'trang': (240, 240, 236),
    'cyan': (70, 196, 255), 'blue': (70, 196, 255),
    'orange': (255, 140, 40), 'cam': (255, 140, 40),
    'gray': (138, 143, 152), 'xam': (138, 143, 152),
}
BG = (11, 12, 15)


def col(c, default='white'):
    if isinstance(c, (list, tuple)):
        return tuple(int(v) for v in c[:3])
    if isinstance(c, str) and c.startswith('#') and len(c) == 7:
        return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))
    return COL.get(str(c or default).lower(), COL[default])


_fc = {}


def font(size, weight='ExtraBold'):
    k = (int(size), weight)
    if k not in _fc:
        f = ImageFont.truetype(FONT, max(8, int(size)))
        try:
            f.set_variation_by_name(weight)
        except Exception:
            pass
        _fc[k] = f
    return _fc[k]


def ease(k):
    k = min(1.0, max(0.0, k))
    return k * k * (3 - 2 * k)


def ease_out(k):
    k = min(1.0, max(0.0, k))
    return 1 - (1 - k) ** 3


def back_out(k):
    k = min(1.0, max(0.0, k))
    c = 1.70158
    return 1 + (c + 1) * (k - 1) ** 3 + c * (k - 1) ** 2


# ------------------------------------------------------------------ spec
def load_spec():
    s = os.environ.get('SPEC_JSON', '')
    if not s:
        sys.exit('thieu SPEC_JSON')
    if os.path.exists(s):
        s = open(s, encoding='utf-8').read()
    spec = json.loads(s)
    if isinstance(spec, str):
        spec = json.loads(spec)
    if spec.get('spec_path'):
        p = os.path.join(ROOT, spec['spec_path'])
        extra = {k: v for k, v in spec.items() if k != 'spec_path'}
        spec = json.load(open(p, encoding='utf-8'))
        spec.update(extra)
    return spec


def sentences(spec):
    """Trả (ds câu, ds chunk[(sent_idx, url|None, text, pause)])."""
    texts = spec.get('texts') or []
    sidx = spec.get('sents') or list(range(len(texts)))
    urls = spec.get('voice_urls') or [None] * len(texts)
    pauses = spec.get('pauses') or [0.3] * len(texts)
    chunks = []
    for i, t in enumerate(texts):
        si = int(sidx[i]) if i < len(sidx) and isinstance(sidx[i], (int, float)) else i
        chunks.append((si, urls[i] if i < len(urls) else None, str(t), float(pauses[i]) if i < len(pauses) else 0.3))
    n = (max(c[0] for c in chunks) + 1) if chunks else 0
    stext = [''] * n
    for si, _, t, _ in chunks:
        stext[si] = (stext[si] + ' ' + t).strip()
    return stext, chunks


# ------------------------------------------------------------------ audio
def fetch(url, path, tries=4):
    for k in range(tries):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=120) as r, open(path, 'wb') as f:
                f.write(r.read())
            if os.path.getsize(path) > 200:
                return True
        except Exception as e:
            print('tai loi', k, url[:80], e)
            time.sleep(2 + 3 * k)
    return False


def decode(path, sr=48000):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ac', '1', '-ar', str(sr), '-'],
                         capture_output=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def trim(a, sr, th=0.008):
    idx = np.where(np.abs(a) > th)[0]
    if len(idx) == 0:
        return a
    s = max(0, idx[0] - int(0.02 * sr))
    e = min(len(a), idx[-1] + int(0.06 * sr))
    return a[s:e]


def timeline(spec, dry):
    """Trả (sent_start[], sent_end[], total, voice ndarray|None)."""
    sr = 48000
    stext, chunks = sentences(spec)
    lead = float(spec.get('lead', 0.35))
    t = lead
    pieces = []
    starts = [None] * len(stext)
    ends = [0.0] * len(stext)
    os.makedirs(WORK, exist_ok=True)
    for i, (si, url, text, pause) in enumerate(chunks):
        if dry or not url:
            d = max(0.8, 0.068 * len(text))
            a = None
        else:
            p = os.path.join(WORK, f'v{i:03d}.mp3')
            if not fetch(url, p):
                sys.exit(f'LOI GIONG: khong tai duoc chunk {i}')
            a = trim(decode(p, sr), sr)
            d = len(a) / sr
        if starts[si] is None:
            starts[si] = t
        pieces.append((t, a))
        t += d
        ends[si] = t
        t += max(0.12, pause)
    for i in range(len(starts)):
        if starts[i] is None:
            starts[i] = starts[i - 1] if i else lead
    total = t + float(spec.get('tail', 1.6))
    voice = None
    if not dry:
        voice = np.zeros(int(total * sr) + sr, np.float32)
        for st, a in pieces:
            if a is None:
                continue
            o = int(st * sr)
            voice[o:o + len(a)] += a
    return starts, ends, total, voice


def build_audio(voice, total, whooshes, path, music_db=-34.0, sr=48000):
    n = int(total * sr)
    v = voice[:n] if voice is not None else np.zeros(n, np.float32)
    pk = np.max(np.abs(v)) or 1.0
    v = v * (0.89 / pk)
    tt = np.arange(n) / sr
    # nền nhạc êm (pad) tự tổng hợp: hợp âm Am–F–C–G chậm, lọc mềm
    prog = [(220.0, 261.63, 329.63), (174.61, 220.0, 261.63), (130.81, 196.0, 261.63), (196.0, 246.94, 293.66)]
    pad = np.zeros(n, np.float32)
    seg = 8.0
    for k, ch in enumerate(prog * int(total / (seg * 4) + 2)):
        s0 = int(k * seg * sr)
        if s0 >= n:
            break
        s1 = min(n, int((k + 1) * seg * sr + sr))
        tl = np.arange(s1 - s0) / sr
        env = np.minimum(1, tl / 1.5) * np.minimum(1, (s1 - s0) / sr - tl)
        env = np.clip(env, 0, 1)
        sig = sum(np.sin(2 * np.pi * f * tl + j) + 0.3 * np.sin(2 * np.pi * f * 2 * tl) for j, f in enumerate(ch))
        pad[s0:s1] += (sig * env).astype(np.float32)
    kern = np.ones(40, np.float32) / 40
    pad = np.convolve(pad, kern, mode='same')
    pad *= (1 + 0.15 * np.sin(2 * np.pi * 0.07 * tt)).astype(np.float32)
    pad = pad / (np.max(np.abs(pad)) or 1) * (10 ** (music_db / 20)) * 1.6
    # vịt nhạc khi có giọng
    env = np.abs(v)
    w = int(0.25 * sr)
    env = np.convolve(env, np.ones(w, np.float32) / w, mode='same')
    duck = 1 - 0.45 * np.clip(env / 0.05, 0, 1)
    mix = v + pad * duck
    rng = np.random.default_rng(7)
    for ts in whooshes:
        o = int(ts * sr)
        L = int(0.55 * sr)
        if o + L > n or o < 0:
            continue
        nz = rng.standard_normal(L).astype(np.float32)
        nz = np.convolve(nz, np.ones(12, np.float32) / 12, mode='same')
        e = np.sin(np.linspace(0, np.pi, L)) ** 2
        mix[o:o + L] += nz * e * 0.06
    fo = int(1.0 * sr)
    mix[-fo:] *= np.linspace(1, 0, fo)
    mix = np.clip(mix, -0.98, 0.98)
    st = np.stack([mix, mix], 1).astype(np.float32)
    raw = os.path.join(WORK, 'mix.f32')
    st.tofile(raw)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(sr), '-ac', '2', '-i', raw, path], check=True)


# ------------------------------------------------------------------ vẽ neon
def glow_sprite(draw_fn, w, h, color, blur=10, glow=0.85, pad=None):
    """draw_fn(d, ox, oy) vẽ nét lên ảnh L-mode (255 = nét). Trả RGBA có quầng sáng."""
    pad = pad if pad is not None else int(blur * 2.2)
    W2, H2 = int(w + 2 * pad), int(h + 2 * pad)
    m = Image.new('L', (W2, H2), 0)
    draw_fn(ImageDraw.Draw(m), pad, pad)
    g = m.filter(ImageFilter.GaussianBlur(blur))
    g2 = m.filter(ImageFilter.GaussianBlur(blur * 0.35))
    a = np.maximum(np.asarray(m, np.float32), np.asarray(g, np.float32) * 1.6 * glow)
    a = np.maximum(a, np.asarray(g2, np.float32) * 1.2)
    a = np.clip(a, 0, 255).astype(np.uint8)
    core = np.asarray(m, np.float32) / 255.0
    c = np.array(color, np.float32)
    rgb = c[None, None, :] * (1 - core[..., None] * 0.35) + 255 * core[..., None] * 0.35
    out = np.dstack([np.clip(rgb, 0, 255).astype(np.uint8), a])
    return Image.fromarray(out, 'RGBA'), pad


def text_size(t, f):
    b = f.getbbox(t)
    return b[2] - b[0], b[3] - b[1], b


def wrap(t, f, maxw):
    words = str(t).split()
    lines, cur = [], ''
    for w in words:
        nx = (cur + ' ' + w).strip()
        if cur and text_size(nx, f)[0] > maxw:
            lines.append(cur)
            cur = w
        else:
            cur = nx
    if cur:
        lines.append(cur)
    return lines or ['']


def sprite_text(t, size, color, weight='ExtraBold', maxw=None, align='center', glow=0.55, lh=1.12, strike=False):
    size = int(round(size))
    f = font(size, weight)
    lines = []
    for part in str(t).split('\n'):
        lines += wrap(part, f, maxw) if maxw else [part]
    asc, desc = f.getmetrics()
    lhp = int((asc + desc) * lh)
    ws = [text_size(l, f)[0] for l in lines]
    w, h = max(ws) if ws else 1, lhp * len(lines)

    def fn(d, ox, oy):
        for i, l in enumerate(lines):
            x = ox + (w - ws[i]) / 2 if align == 'center' else ox
            d.text((x, oy + i * lhp), l, font=f, fill=255)
            if strike:
                yy = oy + i * lhp + (asc + desc) * 0.52
                d.line([(x - 4, yy), (x + ws[i] + 4, yy)], fill=255, width=max(3, size // 9))

    return glow_sprite(fn, w, h, color, blur=max(5, size // 5), glow=glow)


def sprite_chip(t, size, bg, fg=(255, 255, 255), padx=None, pady=None, maxw=None):
    size = int(round(size))
    f = font(size, 'ExtraBold')
    lines = wrap(t, f, maxw) if maxw else [t]
    asc, desc = f.getmetrics()
    lhp = int((asc + desc) * 1.08)
    ws = [text_size(l, f)[0] for l in lines]
    padx = padx or int(size * 0.45)
    pady = pady or int(size * 0.22)
    w, h = max(ws) + 2 * padx, lhp * len(lines) + 2 * pady
    gp = int(size * 0.6)
    im = Image.new('RGBA', (w + 2 * gp, h + 2 * gp), (0, 0, 0, 0))
    gl = Image.new('L', im.size, 0)
    ImageDraw.Draw(gl).rounded_rectangle([gp, gp, gp + w, gp + h], radius=int(size * 0.18), fill=150)
    gl = gl.filter(ImageFilter.GaussianBlur(gp * 0.5))
    im.paste(Image.new('RGBA', im.size, bg + (255,)), (0, 0), gl)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([gp, gp, gp + w, gp + h], radius=int(size * 0.18), fill=bg + (255,))
    for i, l in enumerate(lines):
        d.text((gp + (w - ws[i]) / 2, gp + pady + i * lhp), l, font=f, fill=fg + (255,))
    return im, gp


def sprite_outline_box(t, size, color, maxw=None):
    size = int(round(size))
    f = font(size, 'ExtraBold')
    lines = wrap(t, f, maxw) if maxw else [t]
    asc, desc = f.getmetrics()
    lhp = int((asc + desc) * 1.08)
    ws = [text_size(l, f)[0] for l in lines]
    px, py = int(size * 0.55), int(size * 0.3)
    w, h = max(ws) + 2 * px, lhp * len(lines) + 2 * py

    def fn(d, ox, oy):
        d.rounded_rectangle([ox, oy, ox + w, oy + h], radius=int(size * 0.2), outline=255, width=max(2, size // 12))
        for i, l in enumerate(lines):
            d.text((ox + (w - ws[i]) / 2, oy + py + i * lhp), l, font=f, fill=255)

    return glow_sprite(fn, w, h, color, blur=max(5, size // 5), glow=0.6)


# ---- icon (nét neon, hộp chuẩn 100×100, phóng theo s)
def icon_paths(name, d, ox, oy, s, lw):
    def P(x, y):
        return (ox + x * s, oy + y * s)

    def R(x0, y0, x1, y1):
        return [P(x0, y0), P(x1, y1)]

    L = lambda pts: d.line([P(*p) for p in pts], fill=255, width=lw, joint='curve')
    nm = name
    if nm in ('person', 'nguoi'):
        d.ellipse(R(36, 6, 64, 34), outline=255, width=lw)
        d.rounded_rectangle(R(18, 44, 82, 96), radius=int(22 * s), outline=255, width=lw)
    elif nm in ('people', 'nhom'):
        d.ellipse(R(14, 16, 36, 38), outline=255, width=lw)
        d.rounded_rectangle(R(4, 46, 46, 90), radius=int(16 * s), outline=255, width=lw)
        d.ellipse(R(60, 10, 86, 36), outline=255, width=lw)
        d.rounded_rectangle(R(50, 44, 96, 94), radius=int(18 * s), outline=255, width=lw)
    elif nm in ('house', 'nha', 'home'):
        L([(8, 50), (50, 12), (92, 50)])
        L([(20, 40), (20, 92), (80, 92), (80, 40)])
        d.rectangle(R(42, 62, 58, 92), outline=255, width=lw)
    elif nm in ('money', 'tien', 'cash'):
        d.rounded_rectangle(R(4, 24, 96, 76), radius=int(8 * s), outline=255, width=lw)
        d.ellipse(R(38, 36, 62, 64), outline=255, width=lw)
        d.rounded_rectangle(R(12, 32, 88, 68), radius=int(4 * s), outline=255, width=max(1, lw // 2))
    elif nm in ('calendar', 'lich'):
        d.rounded_rectangle(R(10, 16, 90, 92), radius=int(10 * s), outline=255, width=lw)
        L([(10, 38), (90, 38)])
        L([(32, 6), (32, 24)])
        L([(68, 6), (68, 24)])
    elif nm in ('clock', 'dongho'):
        d.ellipse(R(8, 8, 92, 92), outline=255, width=lw)
        L([(50, 24), (50, 52), (68, 62)])
    elif nm in ('x', 'cross', 'sai'):
        L([(14, 14), (86, 86)])
        L([(86, 14), (14, 86)])
    elif nm in ('check', 'dung', 'tick'):
        L([(10, 54), (38, 82), (92, 18)])
    elif nm in ('gauge', 'dongho_ap'):
        d.arc(R(6, 18, 94, 106), 200, 340, fill=255, width=lw)
        L([(50, 62), (72, 36)])
        d.ellipse(R(44, 56, 56, 68), fill=255)
    elif nm in ('scale', 'canbang', 'seesaw'):
        L([(6, 44), (94, 30)])
        L([(50, 37), (34, 76), (66, 76), (50, 37)])
    elif nm in ('bank', 'nganhang'):
        L([(6, 36), (50, 8), (94, 36), (6, 36)])
        for x in (20, 40, 60, 80):
            L([(x, 42), (x, 80)])
        L([(6, 88), (94, 88)])
    elif nm in ('percent', 'phantram'):
        d.ellipse(R(6, 6, 94, 94), outline=255, width=lw)
        L([(30, 72), (70, 28)])
        d.ellipse(R(26, 26, 40, 40), outline=255, width=max(1, lw - 1))
        d.ellipse(R(60, 60, 74, 74), outline=255, width=max(1, lw - 1))
    elif nm in ('doc', 'giayto', 'file'):
        L([(20, 6), (64, 6), (82, 24), (82, 94), (20, 94), (20, 6)])
        for y in (40, 56, 72):
            L([(32, y), (70, y)])
    elif nm in ('eye', 'mat'):
        d.arc(R(4, 22, 96, 110), 200, 340, fill=255, width=lw)
        d.arc(R(4, -10, 96, 78), 20, 160, fill=255, width=lw)
        d.ellipse(R(38, 32, 62, 56), outline=255, width=lw)
    elif nm in ('question', 'hoi'):
        d.ellipse(R(6, 6, 94, 94), outline=255, width=lw)
        d.arc(R(34, 22, 66, 54), 180, 400, fill=255, width=lw)
        L([(54, 52), (50, 60), (50, 64)])
        d.ellipse(R(46, 72, 54, 80), fill=255)
    elif nm in ('up', 'len', 'arrow_up'):
        L([(50, 94), (50, 8)])
        L([(24, 34), (50, 8), (76, 34)])
    elif nm in ('down', 'xuong', 'arrow_down'):
        L([(50, 6), (50, 92)])
        L([(24, 66), (50, 92), (76, 66)])
    elif nm in ('right', 'phai', 'arrow'):
        L([(6, 50), (92, 50)])
        L([(66, 24), (92, 50), (66, 76)])
    elif nm in ('plus', 'cong'):
        L([(50, 14), (50, 86)])
        L([(14, 50), (86, 50)])
    elif nm in ('equal', 'bang'):
        L([(16, 36), (84, 36)])
        L([(16, 64), (84, 64)])
    elif nm in ('warning', 'canhbao'):
        L([(50, 8), (94, 88), (6, 88), (50, 8)])
        L([(50, 36), (50, 62)])
        d.ellipse(R(46, 70, 54, 78), fill=255)
    elif nm in ('chart', 'bieudo'):
        L([(8, 8), (8, 92), (94, 92)])
        L([(16, 74), (40, 52), (58, 64), (90, 22)])
        L([(72, 22), (90, 22), (90, 40)])
    elif nm in ('chart_down', 'giam'):
        L([(8, 8), (8, 92), (94, 92)])
        L([(16, 26), (40, 50), (58, 40), (90, 78)])
        L([(72, 78), (90, 78), (90, 60)])
    elif nm in ('coin', 'xu'):
        d.ellipse(R(8, 8, 92, 92), outline=255, width=lw)
        d.ellipse(R(22, 22, 78, 78), outline=255, width=max(1, lw // 2))
    elif nm in ('lock', 'khoa'):
        d.rounded_rectangle(R(16, 44, 84, 94), radius=int(8 * s), outline=255, width=lw)
        d.arc(R(28, 10, 72, 66), 180, 360, fill=255, width=lw)
        L([(28, 38), (28, 46)])
        L([(72, 38), (72, 46)])
    elif nm in ('card', 'the'):
        d.rounded_rectangle(R(4, 20, 96, 80), radius=int(8 * s), outline=255, width=lw)
        L([(4, 38), (96, 38)])
        L([(16, 64), (40, 64)])
    elif nm in ('target', 'muctieu'):
        d.ellipse(R(6, 6, 94, 94), outline=255, width=lw)
        d.ellipse(R(26, 26, 74, 74), outline=255, width=lw)
        d.ellipse(R(44, 44, 56, 56), fill=255)
    elif nm in ('bulb', 'bongden'):
        d.ellipse(R(20, 4, 80, 64), outline=255, width=lw)
        L([(36, 62), (36, 80), (64, 80), (64, 62)])
        L([(40, 92), (60, 92)])
    elif nm in ('shield', 'baove'):
        L([(50, 4), (90, 18), (86, 56), (50, 96), (14, 56), (10, 18), (50, 4)])
        L([(32, 50), (46, 64), (70, 36)])
    elif nm in ('phone', 'dienthoai'):
        d.rounded_rectangle(R(26, 4, 74, 96), radius=int(10 * s), outline=255, width=lw)
        L([(44, 84), (56, 84)])
    elif nm in ('power', 'nguon', 'safe', 'ket'):
        d.rounded_rectangle(R(8, 8, 92, 92), radius=int(10 * s), outline=255, width=lw)
        d.ellipse(R(30, 30, 70, 70), outline=255, width=lw)
        L([(50, 30), (50, 44)])
    elif nm in ('land', 'dat'):
        L([(4, 76), (30, 48), (52, 66), (70, 40), (96, 76), (4, 76)])
        L([(70, 40), (70, 14), (88, 22), (70, 30)])
    elif nm in ('gold', 'vang'):
        L([(10, 84), (24, 54), (76, 54), (90, 84), (10, 84)])
        L([(30, 54), (40, 26), (60, 26), (70, 54)])
    elif nm in ('car', 'xe'):
        L([(6, 66), (6, 50), (24, 46), (36, 26), (68, 26), (82, 46), (94, 50), (94, 66), (6, 66)])
        d.ellipse(R(18, 58, 38, 78), outline=255, width=lw)
        d.ellipse(R(62, 58, 82, 78), outline=255, width=lw)
    elif nm in ('book', 'sach'):
        L([(50, 20), (50, 92)])
        L([(50, 20), (8, 12), (8, 84), (50, 92), (92, 84), (92, 12), (50, 20)])
    elif nm in ('hourglass', 'donghocat'):
        L([(16, 6), (84, 6)])
        L([(16, 94), (84, 94)])
        L([(22, 6), (50, 50), (22, 94)])
        L([(78, 6), (50, 50), (78, 94)])
    elif nm in ('fire', 'lua'):
        L([(50, 4), (76, 40), (82, 64), (70, 88), (50, 96), (30, 88), (18, 64), (26, 44), (40, 60), (50, 4)])
    else:  # chấm tròn
        d.ellipse(R(20, 20, 80, 80), outline=255, width=lw)


def sprite_icon(name, size, color, ring=False, fill_dark=True):
    s = size / 100.0
    lw = max(4, int(size * 0.07))
    box = size * (1.5 if ring else 1.0)
    off = (box - size) / 2

    def fn(d, ox, oy):
        if ring:
            d.ellipse([ox, oy, ox + box, oy + box], outline=110, width=max(2, lw // 2))
        icon_paths(name, d, ox + off, oy + off, s, lw)

    return glow_sprite(fn, box, box, color, blur=max(6, size // 8), glow=0.9)


def sprite_photo_neon(path, w, h, cap=None, capc='lime', capsz=40):
    """Ảnh khung viền neon (mẫu tc17): viền màu phát sáng, chữ chú thích màu bên dưới."""
    try:
        im = Image.open(path).convert('RGB')
    except Exception:
        return None, 0
    im = ImageOps.fit(im, (int(w), int(h)), Image.LANCZOS)
    c = col(capc)
    r = 14
    fr, gp = glow_sprite(lambda d, ox, oy: d.rounded_rectangle([ox, oy, ox + w, oy + h], radius=r, outline=255, width=6),
                         w, h, c, blur=14, glow=0.9, pad=40)
    out = Image.new('RGBA', fr.size, (0, 0, 0, 0))
    mk = Image.new('L', (int(w), int(h)), 0)
    ImageDraw.Draw(mk).rounded_rectangle([0, 0, int(w) - 1, int(h) - 1], radius=r, fill=255)
    out.paste(im, (gp, gp), mk)
    out.alpha_composite(fr)
    if cap:
        lab, lp = sprite_text(str(cap).upper(), capsz, c, maxw=w * 1.1, glow=0.45)
        H2 = out.height + lab.height - 2 * lp + 6
        comb = Image.new('RGBA', (max(out.width, lab.width), int(H2)), (0, 0, 0, 0))
        comb.alpha_composite(out, ((comb.width - out.width) // 2, 0))
        comb.alpha_composite(lab, ((comb.width - lab.width) // 2, out.height - gp - lp + 18))
        return comb, gp
    return out, gp


def sprite_cut(path, w, thr=26):
    """Vật thể ảnh nền đen (prompt 'isolated on pure solid black background') → cắt nền theo độ sáng."""
    try:
        im = Image.open(path).convert('RGB')
    except Exception:
        return None, 0
    a = np.asarray(im, np.float32)
    lum = a.max(axis=2)
    al = np.clip((lum - thr) / 40.0, 0, 1)
    al = np.asarray(Image.fromarray((al * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)), np.float32) / 255
    ys, xs = np.where(al > 0.15)
    if len(xs) == 0:
        return None, 0
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    rgba = np.dstack([a, al * 255]).astype(np.uint8)[y0:y1 + 1, x0:x1 + 1]
    o = Image.fromarray(rgba, 'RGBA')
    k = w / o.width
    o = o.resize((int(w), max(1, int(o.height * k))), Image.LANCZOS)
    # bóng mờ dưới chân
    gp = 30
    out = Image.new('RGBA', (o.width + 2 * gp, o.height + 2 * gp), (0, 0, 0, 0))
    sh = Image.new('L', out.size, 0)
    ImageDraw.Draw(sh).ellipse([gp + o.width * 0.12, gp + o.height * 0.86, gp + o.width * 0.88, gp + o.height + 8], fill=150)
    out.paste(Image.new('RGBA', out.size, (0, 0, 0, 255)), (0, 0), sh.filter(ImageFilter.GaussianBlur(10)))
    out.alpha_composite(o, (gp, gp))
    return out, gp


def sprite_photo(path, w, h, cap=None, capc='lime', capsz=26):
    try:
        im = Image.open(path).convert('RGB')
    except Exception:
        return None, 0
    im = ImageOps.fit(im, (int(w), int(h)), Image.LANCZOS)
    b = 6
    r = 16
    gp = 34
    W2, H2 = int(w + 2 * b + 2 * gp), int(h + 2 * b + 2 * gp + (capsz * 1.2 if cap else 0))
    out = Image.new('RGBA', (W2, H2), (0, 0, 0, 0))
    sh = Image.new('L', (W2, H2), 0)
    ImageDraw.Draw(sh).rounded_rectangle([gp, gp + 10, gp + w + 2 * b, gp + h + 2 * b + 10], radius=r, fill=200)
    sh = sh.filter(ImageFilter.GaussianBlur(16))
    out.paste(Image.new('RGBA', out.size, (0, 0, 0, 255)), (0, 0), sh)
    d = ImageDraw.Draw(out)
    d.rounded_rectangle([gp, gp, gp + w + 2 * b, gp + h + 2 * b], radius=r, fill=(244, 244, 240, 255))
    mk = Image.new('L', (int(w), int(h)), 0)
    ImageDraw.Draw(mk).rounded_rectangle([0, 0, int(w) - 1, int(h) - 1], radius=r - 4, fill=255)
    out.paste(im, (gp + b, gp + b), mk)
    if cap:
        chip, cg = sprite_chip(str(cap).upper(), capsz, col(capc), fg=(18, 18, 18), maxw=w * 0.9)
        cx = int(gp + b + w / 2 - chip.width / 2)
        cy = int(gp + 2 * b + h - capsz * 0.55 - cg)
        out.alpha_composite(chip, (max(0, cx), max(0, cy)))
    return out, gp


# ------------------------------------------------------------------ ảnh nguồn
def get_image(src):
    if not src:
        return None
    os.makedirs(os.path.join(WORK, 'img'), exist_ok=True)
    loc = os.path.join(ROOT, 'vtc', src) if not src.startswith('http') else None
    if loc and os.path.exists(loc):
        return loc
    url = src if src.startswith('http') else IMG_BASE + src.lstrip('/')
    p = os.path.join(WORK, 'img', hashlib.md5(url.encode()).hexdigest()[:12] + os.path.splitext(url.split('?')[0])[1][:5])
    if os.path.exists(p) or fetch(url, p, tries=3):
        return p
    print('THIEU ANH', src)
    return None


# ------------------------------------------------------------------ bảng + phần tử
class Item:
    pass


def build(spec, fmt, starts, ends, total):
    if fmt == 'landscape':
        W, H, U = 1920, 1080, 0.62
    else:
        W, H, U = 1080, 1920, 1.0
    stext = sentences(spec)[0]
    nS = len(starts)

    def at_time(v, default):
        if v is None:
            return default
        if isinstance(v, str):
            key = v.strip().lower()
            for i, s in enumerate(stext):
                if s.lower().startswith(key) or key in s.lower():
                    return starts[i]
            print('KHONG KHOP CAU', v)
            return default
        if isinstance(v, float) and not float(v).is_integer():
            return float(v)
        i = int(v)
        return starts[min(max(0, i), nS - 1)] if nS else 0.0

    boards = []
    raw_boards = spec.get('boards') or []
    for bi, B in enumerate(raw_boards):
        bt0 = 0.0 if bi == 0 else at_time(B.get('from', B.get('at')), 0.0)
        boards.append({'t0': bt0, 'raw': B, 'items': [], 'trans': B.get('trans', 'slide' if bi else 'cut')})
    boards.sort(key=lambda b: b['t0'])
    for bi, b in enumerate(boards):
        b['t1'] = boards[bi + 1]['t0'] if bi + 1 < len(boards) else total
        B = b['raw']
        has_photo = any(it.get('type') == 'photo' for it in B.get('items', []))

        def mapxy(x, y, kind):
            x = float(x)
            y = float(y)
            if fmt != 'landscape':
                return x * W, y * H
            if kind == 'photo' and has_photo:
                return W * (0.06 + 0.30 * x) + W * 0.04, H * (0.1 + 0.8 * y)
            if has_photo:
                return W * (0.44 + 0.52 * x), H * (0.08 + 0.84 * (y - 0.1) / 0.8)
            return W * (0.12 + 0.76 * x), H * (0.06 + 0.88 * (y - 0.1) / 0.8)

        prev_t = b['t0']
        for k, it in enumerate(B.get('items', [])):
            I = Item()
            I.raw = it
            I.type = it.get('type', 'text')
            I.t = max(b['t0'], at_time(it.get('at'), prev_t)) + float(it.get('dt', 0))
            if bi == 0 and it.get('at') in (None, 0) and not it.get('dt'):
                I.t = 0.0
            prev_t = I.t
            I.out = at_time(it.get('out'), None) if it.get('out') is not None else None
            I.dim = at_time(it.get('dim'), None) if it.get('dim') is not None else None
            I.cx, I.cy = mapxy(it.get('x', 0.5), it.get('y', 0.5), I.type)
            c = col(it.get('c'), 'white')
            sz = float(it.get('size', 0)) * U
            I.anim = it.get('anim', 'pop')
            I.spr = None
            I.focus = it.get('focus', True)
            if I.type == 'text':
                sz = sz or 88 * U
                txt = it.get('t', '')
                if it.get('upper', True):
                    txt = str(txt).upper()
                I.spr, I.pad = sprite_text(txt, sz, c, weight=it.get('w', 'ExtraBold'),
                                           maxw=float(it.get('maxw', 0.8)) * W if fmt != 'landscape' else float(it.get('maxw', 0.8)) * W * 0.5,
                                           glow=float(it.get('glow', 0.5)), strike=bool(it.get('strike')))
                if it.get('strike_at') is not None:
                    I.strike_t = at_time(it.get('strike_at'), I.t)
                    I.strike_w = I.spr.width - 2 * I.pad
                    I.strike_c = col(it.get('strike_c', 'red'))
                    I.anim = it.get('anim', 'rise')
            elif I.type == 'chip':
                sz = sz or 50 * U
                bgc = col(it.get('c'), 'red')
                fg = (18, 18, 18) if it.get('c') in ('lime', 'yellow', 'xanh', 'vang', 'white') else (255, 255, 255)
                I.spr, I.pad = sprite_chip(str(it.get('t', '')).upper(), sz, bgc, fg=fg, maxw=float(it.get('maxw', 0.75)) * W)
            elif I.type == 'box':
                sz = sz or 48 * U
                I.spr, I.pad = sprite_outline_box(str(it.get('t', '')).upper(), sz, c, maxw=float(it.get('maxw', 0.6)) * W)
            elif I.type == 'icon':
                sz = sz or 240 * U
                I.spr, I.pad = sprite_icon(it.get('name', 'person'), sz, c, ring=bool(it.get('ring')))
                if it.get('label'):
                    lab, lp = sprite_text(str(it['label']).upper(), float(it.get('lsize', 46)) * U, col(it.get('lc', 'white')),
                                          maxw=float(it.get('lmaxw', 0.4)) * W, glow=0.35)
                    base = I.spr
                    nw = max(base.width, lab.width)
                    nh = base.height + lab.height - lp - I.pad + int(10 * U)
                    comb = Image.new('RGBA', (nw, nh), (0, 0, 0, 0))
                    comb.alpha_composite(base, ((nw - base.width) // 2, 0))
                    comb.alpha_composite(lab, ((nw - lab.width) // 2, base.height - I.pad - lp + int(10 * U)))
                    I.spr = comb
                    I.cy += (lab.height - 2 * lp) / 2
            elif I.type == 'photo':
                pw = float(it.get('w', 0.5)) * W if fmt != 'landscape' else W * 0.36 * min(1.15, float(it.get('w', 0.45)) / 0.45)
                ph = pw * float(it.get('ratio', 0.66))
                p = get_image(it.get('src'))
                if p:
                    if it.get('frame', 'neon') == 'neon':
                        I.spr, I.pad = sprite_photo_neon(p, pw, ph, it.get('cap'), it.get('capc', 'lime'), int(float(it.get('capsz', 40)) * U))
                    else:
                        I.spr, I.pad = sprite_photo(p, pw, ph, it.get('cap'), it.get('capc', 'lime'), int(34 * U))
                I.anim = it.get('anim', 'rise')
            elif I.type == 'cut':
                p = get_image(it.get('src'))
                if p:
                    I.spr, I.pad = sprite_cut(p, float(it.get('w', 0.4)) * W * (1 if fmt != 'landscape' else 0.6))
                    if I.spr is not None and it.get('label'):
                        lab, lp = sprite_text(str(it['label']).upper(), float(it.get('lsize', 46)) * U, col(it.get('lc', 'white')),
                                              maxw=float(it.get('lmaxw', 0.5)) * W, glow=0.35)
                        base = I.spr
                        nw = max(base.width, lab.width)
                        comb = Image.new('RGBA', (nw, base.height + lab.height - lp - I.pad + int(6 * U)), (0, 0, 0, 0))
                        comb.alpha_composite(base, ((nw - base.width) // 2, 0))
                        comb.alpha_composite(lab, ((nw - lab.width) // 2, base.height - I.pad - lp + int(6 * U)))
                        I.spr = comb
                I.anim = it.get('anim', 'pop')
            elif I.type == 'num':
                sz = sz or 150 * U
                I.num = it
                I.size = sz
                I.c = c
                v = float(it.get('v', 0))
                I.fmt = lambda x, it=it: (it.get('pre', '') + f"{x:,.{int(it.get('dec', 0))}f}".replace(',', '_').replace('.', ',').replace('_', '.') + it.get('suf', ''))
                I.spr, I.pad = sprite_text(I.fmt(v), sz, c, glow=0.6)
                I.count = float(it.get('count', 0.9))
                I._cache = {}
            elif I.type == 'list':
                sz = sz or 50 * U
                rows = []
                rt = I.t
                for r in it.get('rows', []):
                    mark, txt = (r[0], r[1]) if isinstance(r, (list, tuple)) else ('check', str(r))
                    rat = at_time(r[2], rt) if isinstance(r, (list, tuple)) and len(r) > 2 else rt
                    mc = {'x': 'red', 'check': 'lime', 'up': 'red', 'down': 'lime', 'dot': 'yellow'}.get(mark, 'white')
                    ic, ip = sprite_icon(mark if mark != 'dot' else 'coin', sz * 1.1, col(it.get('mc', mc)))
                    tx, tp = sprite_text(str(txt).upper(), sz, col(it.get('c', 'white')), maxw=float(it.get('maxw', 0.72)) * (W if fmt != 'landscape' else W * 0.5), glow=0.3, align='left')
                    rows.append((rat, ic, ip, tx, tp))
                    rt = rat + float(it.get('step', 0.7))
                I.rows = rows
                I.gap = max([float(it.get('gap', 1.7)) * sz] + [r[3].height - 2 * r[4] + 0.6 * sz for r in rows])
                I.rw = max([r[1].width - 2 * r[2] + 18 + r[3].width - 2 * r[4] for r in rows] or [0])
                hgt = I.gap * len(rows)
                I.box = (I.cx - 0.3 * W, I.cy - hgt / 2)
                I.anim = 'list'
            elif I.type in ('line', 'arrow'):
                I.p1 = mapxy(it.get('x1', 0.3), it.get('y1', 0.5), 'line')
                I.p2 = mapxy(it.get('x2', 0.7), it.get('y2', 0.5), 'line')
                I.cx, I.cy = (I.p1[0] + I.p2[0]) / 2, (I.p1[1] + I.p2[1]) / 2
                I.c = c if it.get('c') else (150, 150, 150)
                I.dash = bool(it.get('dash', I.type == 'line'))
                I.head = I.type == 'arrow' or bool(it.get('head'))
                I.lw = int(float(it.get('lw', 4)) * U)
                I.dur = float(it.get('draw', 0.6))
                I.anim = 'draw'
                I.focus = it.get('focus', False)
            elif I.type == 'bars':
                I.vals = [float(v) for v in it.get('vals', [])]
                I.labels = it.get('labels', [])
                I.tops = it.get('tops', [])
                I.cols = [col(x) for x in it.get('cols', ['lime', 'red', 'yellow', 'cyan'])]
                I.bw = float(it.get('w', 0.5)) * (W if fmt != 'landscape' else W * 0.5)
                I.bh = float(it.get('h', 0.18)) * H * (1 if fmt != 'landscape' else 1.4)
                I.step = float(it.get('step', 0.5))
                I.bts = [at_time(x, I.t) for x in it['ats']] if it.get('ats') else None
                I.lsz = 40 * U
                I.anim = 'bars'
            else:
                continue
            if I.type in ('photo', 'cut') and I.spr is None:
                continue
            b['items'].append(I)
        b['W'], b['H'] = W, H
        # góc khung đỏ (mẫu tc17): bao quanh vùng phần tử của bảng
        if B.get('corners', True) and b['items']:
            xs0, ys0, xs1, ys1 = [], [], [], []
            for I in b['items']:
                if getattr(I, 'spr', None) is not None:
                    hw, hh = I.spr.width / 2 - I.pad, I.spr.height / 2 - I.pad
                else:
                    hw, hh = 0.3 * W, 0.1 * H
                xs0.append(I.cx - hw); xs1.append(I.cx + hw); ys0.append(I.cy - hh); ys1.append(I.cy + hh)
            m = 60 * U
            b['corners'] = (max(0.07 * W, min(xs0) - m), max(0.05 * H, min(ys0) - m),
                            min(0.93 * W, max(xs1) + m), min(0.95 * H, max(ys1) + m))
        else:
            b['corners'] = None
        b['zoom0'] = float(B.get('zoom', 1.12)) if fmt != 'landscape' else min(1.03, float(B.get('zoom', 1.03)))
    return boards, W, H, U


# ------------------------------------------------------------------ máy quay
def camera_track(b, total_frames_range):
    """Trả hàm t -> (cx, cy, z) cho bảng b, mượt theo phần tử mới xuất hiện."""
    W, H = b['W'], b['H']
    keys = []
    vis = []
    for I in sorted(b['items'], key=lambda i: i.t):
        if not I.focus:
            continue
        vis.append(I)
        mx = sum(i.cx for i in vis) / len(vis)
        my = sum(i.cy for i in vis) / len(vis)
        n = len(vis)
        z = max(1.0, b['zoom0'] - 0.035 * (n - 1))
        fx = 0.55 * I.cx + 0.45 * mx
        fy = 0.55 * I.cy + 0.45 * my
        keys.append((I.t, fx, fy, z))
    if not keys:
        keys = [(b['t0'], W / 2, H / 2, 1.0)]
    t0, t1 = b['t0'], b['t1']
    ts = np.arange(t0 - 1.0, t1 + 1.0, 1.0 / FPS)
    cx, cy, z = keys[0][1], keys[0][2], keys[0][3] + 0.04
    res = []
    ki = 0
    for t in ts:
        while ki + 1 < len(keys) and keys[ki + 1][0] <= t:
            ki += 1
        _, tx, ty, tz = keys[ki]
        a = 1 - math.exp(-1.0 / FPS / 0.55)
        cx += (tx - cx) * a
        cy += (ty - cy) * a
        z += (tz - z) * a
        dz = 0.012 * math.sin((t - t0) * 0.35)
        res.append((cx + 10 * math.sin(t * 0.21), cy + 8 * math.cos(t * 0.17), z + dz))
    res = np.array(res)

    def f(t):
        i = int(round((t - (t0 - 1.0)) * FPS))
        i = min(max(0, i), len(res) - 1)
        x, y, zz = res[i]
        if W > H:  # bản ngang: giữ khung ảnh trái, chỉ lướt nhẹ
            x = W / 2 + 0.06 * (x - W / 2)
            y = H / 2 + 0.06 * (y - H / 2)
            zz = min(zz, 1.035)
            return x, y, zz
        # giữ khung trong bảng
        hw, hh = W / 2 / zz, H / 2 / zz
        x = min(max(x, hw * 0.92), W - hw * 0.92)
        y = min(max(y, hh * 0.92), H - hh * 0.92)
        return x, y, zz

    return f


# ------------------------------------------------------------------ vẽ khung
def make_bg(W, H):
    a = np.zeros((H, W, 3), np.float32)
    a[:] = BG
    yy, xx = np.mgrid[0:H, 0:W]
    r = np.sqrt(((xx - W / 2) / (W * 0.75)) ** 2 + ((yy - H / 2) / (H * 0.75)) ** 2)
    a += (np.clip(1 - r, 0, 1) ** 1.6 * 14)[..., None]
    g = 90
    grid = ((xx % g) < 2) | ((yy % g) < 2)
    a[grid] += 5
    rng = np.random.default_rng(3)
    a += rng.normal(0, 1.4, a.shape)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), 'RGB').convert('RGBA')


def scaled(spr, k):
    if abs(k - 1) < 0.01:
        return spr
    w, h = max(1, int(spr.width * k)), max(1, int(spr.height * k))
    return spr.resize((w, h), Image.BILINEAR)


def with_alpha(spr, a):
    if a >= 0.995:
        return spr
    s = spr.copy()
    s.putalpha(s.getchannel('A').point(lambda v: int(v * a)))
    return s


def put(layer, spr, cx, cy):
    x = int(round(cx - spr.width / 2))
    y = int(round(cy - spr.height / 2))
    if x >= layer.width or y >= layer.height or x + spr.width <= 0 or y + spr.height <= 0:
        return
    if x < 0 or y < 0:
        cl = spr.crop((max(0, -x), max(0, -y), spr.width, spr.height))
        layer.alpha_composite(cl, (max(0, x), max(0, y)))
    else:
        layer.alpha_composite(spr, (x, y))


def dashed(d, p1, p2, c, lw, frac, dash=18, gap=12):
    x1, y1 = p1
    x2, y2 = p2
    L = math.hypot(x2 - x1, y2 - y1) * frac
    if L < 1:
        return
    ux, uy = (x2 - x1) / max(1e-6, math.hypot(x2 - x1, y2 - y1)), (y2 - y1) / max(1e-6, math.hypot(x2 - x1, y2 - y1))
    s = 0
    while s < L:
        e = min(L, s + dash)
        d.line([(x1 + ux * s, y1 + uy * s), (x1 + ux * e, y1 + uy * e)], fill=c + (230,), width=lw)
        s = e + gap


def draw_board(b, t, layer):
    """Vẽ mọi phần tử của bảng b tại thời điểm t lên layer (RGBA W×H, đã xoá)."""
    d = ImageDraw.Draw(layer)
    if b.get('corners'):
        x0, y0, x1, y1 = b['corners']
        L = 0.1 * b['W']
        k = ease_out((t - b['t0']) / 0.5) if t > b['t0'] + 0.01 else 1.0
        rc = (236, 52, 48, int(235 * k))
        lw = 5
        d.line([(x0, y0 + L * k), (x0, y0), (x0 + L * k, y0)], fill=rc, width=lw, joint='curve')
        d.line([(x1, y1 - L * k), (x1, y1), (x1 - L * k, y1)], fill=rc, width=lw, joint='curve')
    nvis = 0
    for I in b['items']:
        if t < I.t:
            continue
        a_out = 1.0
        if I.out is not None and t >= I.out:
            a_out = 1 - ease((t - I.out) / 0.35)
            if a_out <= 0:
                continue
        if I.dim is not None and t >= I.dim:
            a_out *= 1 - 0.65 * ease((t - I.dim) / 0.4)
        k = (t - I.t) / 0.45 if I.t > 0.01 else 9.0   # phần tử hook hiện đủ từ khung 0
        nvis += 1
        if I.anim == 'draw':
            fr = ease_out((t - I.t) / max(0.05, I.dur))
            p2 = (I.p1[0] + (I.p2[0] - I.p1[0]) * fr, I.p1[1] + (I.p2[1] - I.p1[1]) * fr)
            cc = tuple(int(v * a_out) for v in I.c)
            if I.dash:
                dashed(d, I.p1, I.p2, cc, I.lw, fr)
            else:
                d.line([I.p1, p2], fill=cc + (60,), width=I.lw * 4)
                d.line([I.p1, p2], fill=cc + (255,), width=I.lw)
            if I.head and fr > 0.95:
                ang = math.atan2(I.p2[1] - I.p1[1], I.p2[0] - I.p1[0])
                hl = I.lw * 5
                for s in (-1, 1):
                    d.line([I.p2, (I.p2[0] - hl * math.cos(ang + s * 0.5), I.p2[1] - hl * math.sin(ang + s * 0.5))],
                           fill=cc + (255,), width=I.lw)
            continue
        if I.anim == 'list':
            for j, (rat, ic, ip, tx, tp) in enumerate(I.rows):
                if t < rat:
                    continue
                kk = ease_out((t - rat) / 0.4)
                y = I.box[1] + j * I.gap + I.gap / 2
                x0 = I.cx - I.rw / 2
                put(layer, with_alpha(ic, kk * a_out), x0 + (ic.width - 2 * ip) / 2 + (1 - kk) * -30, y)
                put(layer, with_alpha(tx, kk * a_out), x0 + ic.width - 2 * ip + 18 + (tx.width - 2 * tp) / 2 + (1 - kk) * 30, y)
            continue
        if I.anim == 'bars':
            n = len(I.vals)
            mx = max(I.vals) if I.vals else 1
            bw = I.bw / max(1, n) * 0.55
            gapw = I.bw / max(1, n)
            base = I.cy + I.bh / 2
            for j, v in enumerate(I.vals):
                tj = I.bts[j] if I.bts and j < len(I.bts) else I.t + j * I.step
                if t < tj:
                    continue
                g = ease_out((t - tj) / 0.6)
                hh = I.bh * v / mx * g
                x = I.cx - I.bw / 2 + gapw * (j + 0.5)
                cc = I.cols[j % len(I.cols)]
                d.rectangle([x - bw / 2, base - hh, x + bw / 2, base], fill=tuple(int(c * 0.35) for c in cc) + (255,),
                            outline=cc + (255,), width=3)
                if j < len(I.labels):
                    lab, lp = sprite_text(str(I.labels[j]).upper(), I.lsz * 0.8, (230, 230, 230), glow=0.2)
                    put(layer, with_alpha(lab, g * a_out), x, base + lab.height / 2 - lp + 8)
                if j < len(I.tops) and g > 0.6:
                    tp_, tpp = sprite_text(str(I.tops[j]), I.lsz, cc, glow=0.4)
                    put(layer, with_alpha(tp_, (g - 0.6) / 0.4 * a_out), x, base - hh - tp_.height / 2 + tpp - 6)
            continue
        spr = I.spr
        if I.type == 'num':
            kc = min(1.0, (t - I.t) / I.count)
            if kc < 1:
                v = float(I.num.get('v', 0)) * ease_out(kc)
                key = round(v, int(I.num.get('dec', 0)))
                if key not in I._cache:
                    I._cache[key] = sprite_text(I.fmt(key), I.size, I.c, glow=0.6)[0]
                spr = I._cache[key]
        if spr is None:
            continue
        if I.anim == 'rise':
            kk = ease_out(k)
            s2 = with_alpha(spr, kk * a_out)
            put(layer, s2, I.cx, I.cy + (1 - kk) * 40)
        elif I.anim == 'fade':
            put(layer, with_alpha(spr, ease(k) * a_out), I.cx, I.cy)
        else:  # pop
            sc = 0.6 + 0.4 * back_out(k) if k < 1 else 1.0
            put(layer, with_alpha(scaled(spr, sc), min(1, k * 2.2) * a_out), I.cx, I.cy)
        if getattr(I, 'strike_t', None) is not None and t >= I.strike_t:
            fr = ease_out((t - I.strike_t) / 0.4)
            y = I.cy
            x1 = I.cx - I.strike_w / 2 - 6
            d.line([(x1, y), (x1 + (I.strike_w + 12) * fr, y)], fill=I.strike_c + (255,), width=6)
    return nvis


def cam_affine(cx, cy, z, W, H, dx=0.0):
    # điểm khung (u,v) lấy từ bảng (x,y): x = cx + (u - W/2 - dx)/z
    return (1 / z, 0, cx - (W / 2 + dx) / z, 0, 1 / z, cy - H / 2 / z)


def render_board_frame(b, t, cam, W, H, dx=0.0, zmul=1.0, alpha=1.0):
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    n = draw_board(b, t, layer)
    cx, cy, z = cam(t)
    z *= zmul
    out = layer.transform((W, H), Image.AFFINE, cam_affine(cx, cy, z, W, H, dx), resample=Image.BILINEAR)
    if alpha < 0.999:
        out = with_alpha(out, alpha)
    return out, n


# ------------------------------------------------------------------ ảnh bìa
def make_thumb(spec, path):
    T = spec.get('thumb') or {}
    W, H = 1280, 720
    im = make_bg(W, H)
    if T.get('img'):
        p = get_image(T['img'])
        if p:
            ph, pg = sprite_photo(p, 520, 520 * 0.72, T.get('cap'), T.get('capc', 'lime'), 26)
            if ph:
                im.alpha_composite(ph, (W - ph.width - 10, (H - ph.height) // 2))
    y = 120
    for ln in T.get('lines', []):
        s, pd = sprite_text(str(ln.get('t', '')).upper(), float(ln.get('size', 86)), col(ln.get('c', 'white')),
                            maxw=640, glow=0.7)
        im.alpha_composite(s, (60 - pd + 0, int(y - pd)))
        y += s.height - 2 * pd + 18
    if T.get('chip'):
        c, cg = sprite_chip(str(T['chip']).upper(), 34, col(T.get('chipc', 'red')))
        im.alpha_composite(c, (60 - cg, int(y + 10 - cg)))
    im.convert('RGB').save(path, quality=92)


# ------------------------------------------------------------------ chính
def main():
    dry = os.environ.get('DRY') == '1'
    fmt = os.environ.get('FORMAT') or 'portrait'
    spec = load_spec()
    fmt = spec.get('format', fmt) if not os.environ.get('FORMAT') else fmt
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(WORK, exist_ok=True)
    starts, ends, total, voice = timeline(spec, dry)
    print(f'cau {len(starts)} tong {total:.1f} giay ({fmt})')
    boards, W, H, U = build(spec, fmt, starts, ends, total)
    if not boards:
        sys.exit('spec khong co boards')
    for b in boards:
        b['cam'] = camera_track(b, None)
    bg = make_bg(W, H)
    TR = 0.7  # giây chuyển bảng

    def frame_at(t):
        # bảng hiện tại
        bi = 0
        for i, b in enumerate(boards):
            if b['t0'] <= t + 1e-6:
                bi = i
        b = boards[bi]
        fr = bg.copy()
        n = 0
        if bi > 0 and t < b['t0'] + TR and b['trans'] != 'cut':
            a = boards[bi - 1]
            k = ease((t - b['t0']) / TR)
            if b['trans'] == 'through':
                la, _ = render_board_frame(a, t, a['cam'], W, H, zmul=1 + 2.2 * k, alpha=1 - k)
                lb, n = render_board_frame(b, t, b['cam'], W, H, zmul=0.55 + 0.45 * k, alpha=k)
                fr.alpha_composite(la)
                fr.alpha_composite(lb)
            else:
                la, _ = render_board_frame(a, t, a['cam'], W, H, dx=-k * W)
                lb, n = render_board_frame(b, t, b['cam'], W, H, dx=(1 - k) * W)
                fr.alpha_composite(la)
                fr.alpha_composite(lb)
                # vạch đứt ngăn bảng
                x = (1 - k) * W - 0.04 * W
                dd = ImageDraw.Draw(fr)
                dashed(dd, (x, H * 0.12), (x, H * 0.88), (120, 120, 125), 2, 1.0, 14, 12)
            n = max(n, 1)
        else:
            lb, n = render_board_frame(b, t, b['cam'], W, H)
            fr.alpha_composite(lb)
        if t > total - 1.0:
            k = (t - (total - 1.0)) / 1.0
            fr = Image.blend(fr, bg, min(1, k * 0.9))
        return fr.convert('RGB'), n

    at = os.environ.get('FRAMES_AT')
    if at:
        for s in at.split(','):
            t = float(s)
            im, n = frame_at(t)
            im.save(os.path.join(OUT, f'at_{t:07.2f}.png'))
        print('frames ok')
        return
    if spec.get('thumb') and fmt == 'landscape':
        make_thumb(spec, os.path.join(OUT, 'thumb.jpg'))
    whoosh = [b['t0'] - 0.15 for b in boards[1:] if b['trans'] != 'cut']
    wav = os.path.join(WORK, 'mix.wav')
    build_audio(voice, total, whoosh, wav, music_db=float(spec.get('music_db', -34)))
    nfr = int(total * FPS)
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', os.environ.get('X264_PRESET', 'veryfast'),
           '-crf', os.environ.get('CRF', '21'), '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000',
           '-movflags', '+faststart', '-shortest', os.path.join(OUT, 'out.mp4')]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    empty_run, empty_spans = 0, []
    qc = []
    qstep = max(1, nfr // 24)
    t0 = time.time()
    for i in range(nfr):
        t = i / FPS
        im, n = frame_at(t)
        if n == 0:
            empty_run += 1
        else:
            if empty_run > FPS * 0.5:
                empty_spans.append((round((i - empty_run) / FPS, 1), round(i / FPS, 1)))
            empty_run = 0
        if i % qstep == 0 and len(qc) < 24:
            qc.append((t, im.resize((W // 4, H // 4))))
        pr.stdin.write(im.tobytes())
        if i % (FPS * 30) == 0:
            print(f'  {t:.0f}/{total:.0f} s  ({time.time() - t0:.0f} s)', flush=True)
    pr.stdin.close()
    if pr.wait() != 0:
        sys.exit('ffmpeg loi')
    if empty_spans:
        print('MAN TRONG', empty_spans)
    cols = 6
    tw, th = qc[0][1].size
    grid = Image.new('RGB', (tw * cols, th * ((len(qc) + cols - 1) // cols)), (0, 0, 0))
    dq = ImageDraw.Draw(grid)
    for j, (t, im) in enumerate(qc):
        grid.paste(im, ((j % cols) * tw, (j // cols) * th))
        dq.text(((j % cols) * tw + 6, (j // cols) * th + 4), f'{int(t // 60)}:{int(t % 60):02d}', font=font(20, 'Bold'), fill=(255, 220, 0))
    grid.save(os.path.join(OUT, 'qc.jpg'), quality=85)
    print(f'ok {total:.1f} giay {nfr} frames')


if __name__ == '__main__':
    main()
