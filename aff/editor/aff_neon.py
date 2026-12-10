#!/usr/bin/env python3
"""Bí mật đồ vật – video affiliate "chữ động nền neon" (viết lại 05/12/2026 cho repo avf-ent).

Spec (JSON, do W83 node F0 tạo):
  {brand, ep, beats:[{say, mode: center|big|cards|cta, show:[{k:s|b, t, g}], cards:[[nhãn, giá trị]]}],
   voice_urls:[mp3 mỗi cụm], srt_urls:[srt mỗi cụm], pauses:[giây nghỉ sau mỗi cụm],
   texts:[chữ mỗi cụm] (tuỳ chọn), sents:[cụm thuộc câu nào] (tuỳ chọn),
   product_img: tên file ảnh SP (cùng thư mục spec) hoặc URL, music_url (tuỳ chọn), music}
Dùng:  SPEC_JSON=<file|chuỗi> python3 aff/editor/aff_neon.py → out/out.mp4, out/qc.jpg, out/cover.png
Soát khung: DRY=1 FRAMES_AT="0,2.5,9" … → out/at_*.png (không cần giọng)
"""
import hashlib, json, math, os, re, subprocess, sys, unicodedata, urllib.request, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__))
FD = os.path.join(HERE, 'fonts')
OUT = os.environ.get('OUT_DIR', 'out')
WORK = os.environ.get('WORK_DIR', 'work')
VP = (540, 900)                       # điểm tụ lưới phối cảnh
HEAD_Y = 242                          # dòng "BÍ MẬT ĐỒ VẬT"
GRADS = {
    'cyan': [(160, 238, 255), (80, 180, 250), (60, 120, 250)],
    'rainbow': [(238, 92, 112), (246, 160, 62), (236, 214, 80), (98, 206, 122), (66, 196, 226), (96, 128, 238), (162, 102, 228)],
    'gold': [(255, 236, 150), (255, 196, 92), (250, 146, 56)],
    'pink': [(255, 120, 176), (236, 96, 210), (176, 104, 250)],
    'white': [(255, 255, 255), (236, 246, 255), (196, 226, 255)],
}
CARD_G = ['white', 'cyan', 'gold']


def fnt(name, size, var=None):
    f = ImageFont.truetype(os.path.join(FD, name), size)
    if var:
        try:
            f.set_variation_by_name(var)
        except Exception:
            pass
    return f


def MONT(size, var='Black'):
    return fnt('Montserrat.ttf', size, var)


def LORA(size):
    return fnt('Lora-Italic.ttf', size, 'Italic')


def nfc(s):
    return unicodedata.normalize('NFC', str(s))


# ---------------------------------------------------------------- spec
def load_spec():
    s = os.environ.get('SPEC_JSON', '')
    if not s:
        sys.exit('thieu SPEC_JSON')
    base = os.getcwd()
    if os.path.exists(s):
        base = os.path.dirname(os.path.abspath(s))
        s = open(s, encoding='utf-8').read()
    spec = json.loads(s)
    if isinstance(spec, str):
        spec = json.loads(spec)
    spec['_base'] = base
    beats = []
    for b in spec.get('beats') or []:
        say = nfc(b.get('say', '')).strip()
        if not say:
            continue
        mode = b.get('mode') if b.get('mode') in ('center', 'big', 'cards', 'cta') else 'center'
        show = [{'k': 'b' if x.get('k') == 'b' else 's', 't': nfc(x.get('t', '')).strip(),
                 'g': x.get('g') if x.get('g') in GRADS else 'rainbow'} for x in (b.get('show') or []) if str(x.get('t', '')).strip()]
        cards = [[nfc(c[0]), nfc(c[1])] for c in (b.get('cards') or []) if len(c) >= 2 and str(c[0]).strip() and str(c[1]).strip()][:3]
        if mode == 'cards' and not cards:
            mode = 'center'
        beats.append({'say': say, 'mode': mode, 'show': show[:4], 'cards': cards})
    if not beats:
        sys.exit('spec khong co beat')
    beats[-1]['mode'] = 'cta' if beats[-1]['mode'] != 'cards' else 'cards'
    spec['beats'] = beats
    return spec


def words(s):
    s = unicodedata.normalize('NFC', s.lower())
    return [w for w in re.sub(r'[^\w\s]', ' ', s).split() if w]


# ---------------------------------------------------------------- audio
def fetch(url, path):
    if os.path.exists(path) and os.path.getsize(path) > 0:
        return path
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    last = None
    for _ in range(3):
        try:
            with urllib.request.urlopen(req, timeout=120) as r, open(path, 'wb') as f:
                f.write(r.read())
            return path
        except Exception as e:
            last = e
    raise last


def decode(path, sr=44100):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ac', '1', '-ar', str(sr), '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()


def parse_srt(txt):
    out = []
    for blk in re.split(r'\n\s*\n', txt.strip()):
        m = re.search(r'(\d+):(\d+):(\d+)[,.](\d+)\s*-->\s*(\d+):(\d+):(\d+)[,.](\d+)\s*\n(.*)', blk, re.S)
        if not m:
            continue
        g = [int(x) for x in m.groups()[:8]]
        a = g[0] * 3600 + g[1] * 60 + g[2] + g[3] / 1000
        b = g[4] * 3600 + g[5] * 60 + g[6] + g[7] / 1000
        out.append((a, b, ' '.join(m.group(9).split())))
    return out


def chunk_word_times(text, dur, srt):
    """Mốc bắt đầu (giây, tính từ đầu cụm) của từng chữ trong cụm."""
    ws = words(text)
    n = len(ws)
    if not n:
        return []
    if srt:
        times = []
        for a, b, t in srt:
            cw = words(t)
            for k in range(len(cw)):
                times.append(a + (b - a) * k / max(1, len(cw)))
        if len(times) >= n:
            return times[:n]
        if times:
            last = times[-1]
            rest = n - len(times)
            return times + [last + (dur - last) * (k + 1) / (rest + 1) for k in range(rest)]
    lead = min(0.18, dur * 0.1)
    return [lead + (dur - lead) * k / n for k in range(n)]


def timeline(spec, dry):
    beats = spec['beats']
    urls = spec.get('voice_urls') or []
    texts = [nfc(x) for x in (spec.get('texts') or [])]
    srts = spec.get('srt_urls') or []
    pauses = list(spec.get('pauses') or [])
    # cụm giọng: không có giọng thì mỗi beat 1 cụm giả
    if dry or not urls:
        chunks = [{'text': b['say'], 'audio': None, 'dur': max(1.4, len(words(b['say'])) * 0.255), 'srt': None,
                   'pause': 0.4} for b in beats]
    else:
        chunks = []
        for i, u in enumerate(urls):
            p = fetch(u, os.path.join(WORK, f'v{i:02d}.mp3'))
            a = decode(p)
            srt = None
            if i < len(srts) and srts[i]:
                try:
                    srt = parse_srt(open(fetch(srts[i], os.path.join(WORK, f'v{i:02d}.srt')), encoding='utf-8', errors='ignore').read())
                except Exception:
                    srt = None
            t = texts[i] if i < len(texts) else (' '.join(x[2] for x in srt) if srt else '')
            chunks.append({'text': t, 'audio': a, 'dur': len(a) / 44100, 'srt': srt,
                           'pause': float(pauses[i]) if i < len(pauses) else 0.4})
    # gắn chữ từng cụm vào dòng thời gian chung
    t = 0.35
    stream = []                        # (giây, chữ)
    for c in chunks:
        c['start'] = t
        for wt, w in zip(chunk_word_times(c['text'], c['dur'], c['srt']), words(c['text'])):
            stream.append((t + wt, w))
        t += c['dur'] + max(0.12, min(0.9, c['pause']))
    end_voice = t
    # gán chữ của beat vào dòng chữ đọc (theo thứ tự)
    bw = [words(b['say']) for b in beats]
    total_w = sum(len(x) for x in bw)
    if not stream:
        stream = [(0.35 + k * 0.25, '') for k in range(total_w)]
    scale = len(stream) / max(1, total_w)
    pos = 0
    for i, b in enumerate(beats):
        k0 = min(len(stream) - 1, int(round(pos * scale)))
        b['t0'] = stream[k0][0] - (0.12 if i else 0.35)
        b['wt'] = []
        for j in range(len(bw[i])):
            kk = min(len(stream) - 1, int(round((pos + j) * scale)))
            b['wt'].append(stream[kk][0])
        b['words'] = bw[i]
        pos += len(bw[i])
    beats[0]['t0'] = 0.0
    total = end_voice + 1.6
    for i, b in enumerate(beats):
        b['t1'] = beats[i + 1]['t0'] if i + 1 < len(beats) else total
    # mốc hiện từng cụm chữ trên hình = lúc đọc tới chữ đầu của cụm
    for b in beats:
        cur = 0
        for it in b['show']:
            tw = words(it['t'])
            at = None
            if tw:
                for j in range(cur, len(b['words']) - len(tw) + 1):
                    if b['words'][j:j + len(tw)] == tw:
                        at = j
                        break
                if at is None:
                    for j in range(cur, len(b['words'])):
                        if b['words'][j] == tw[0]:
                            at = j
                            break
            if at is None:
                at = cur
            # 10/12: cum chu khong khop loi doc -> cur vuot qua so chu -> IndexError. Kep lai.
            if b['wt']:
                at = max(0, min(at, len(b['wt']) - 1))
            it['at'] = b['wt'][at] - 0.05 if b['wt'] else b['t0']
            cur = at + max(1, len(tw))
        for k, c in enumerate(b['cards']):
            span = max(0.6, (b['t1'] - b['t0']) - 0.6)
            c.append(b['t0'] + 0.15 + span * k / max(1, len(b['cards'])))
        if b['show']:
            b['show'][0]['at'] = max(b['t0'] + 0.02, min(b['show'][0]['at'], b['t0'] + 0.25))
    return chunks, total


def build_audio(chunks, total, music_path, path, sr=44100):
    N = int(total * sr) + sr
    voice = np.zeros(N, np.float32)
    act = np.zeros(N, np.float32)
    for c in chunks:
        if c['audio'] is None:
            continue
        i0 = int(c['start'] * sr)
        seg = c['audio'][: N - i0]
        voice[i0:i0 + len(seg)] += seg
        act[i0:i0 + len(seg)] = 1.0
    music = np.zeros(N, np.float32)
    if music_path:
        try:
            m = decode(music_path)
            if len(m):
                reps = int(math.ceil(N / len(m)))
                music = np.tile(m, reps)[:N] * 0.16
        except Exception:
            pass
    t = np.arange(N) / sr
    k_len = int(0.3 * sr)
    sm = np.convolve(act, np.ones(k_len, np.float32) / k_len, mode='same')
    duck = 1.0 - 0.45 * np.clip(sm, 0, 1)
    fade = np.clip((total - t) / 1.2, 0, 1) * np.clip(t / 0.4, 0, 1)
    pv = float(np.max(np.abs(voice))) or 1.0
    voice = voice / pv * 0.92
    mix = voice + music * duck * fade
    peak = float(np.max(np.abs(mix))) or 1.0
    if peak > 0.98:
        mix = mix / peak * 0.98
    mix = mix[: int(total * sr)]
    pcm = (np.clip(np.stack([mix, mix], 1), -1, 1) * 32767).astype('<i2').tobytes()
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes(pcm)


# ---------------------------------------------------------------- nền neon
def base_bg():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((xx - 540) / 1.0) ** 2 + ((yy - 900) / 1.15) ** 2)
    k = np.clip(1 - d / 820, 0, 1) ** 1.6
    c0 = np.array([2, 8, 17], np.float32)
    c1 = np.array([13, 58, 90], np.float32)
    img = c0[None, None, :] + (c1 - c0)[None, None, :] * k[..., None]
    return img


def grid_layer(t):
    """Lưới phối cảnh trần + sàn, sàn trôi chậm về phía người xem."""
    im = Image.new('L', (W, H), 0)
    d = ImageDraw.Draw(im)
    ph = (t * 0.32) % 1.0
    for side in (1, -1):
        span = (H - VP[1]) if side > 0 else VP[1]
        for n in range(-1, 30):
            z = n - ph
            if z < -0.99:
                continue
            f = 1.0 / (1 + 0.2 * (z + 1))
            y = VP[1] + side * span * f / (1 / (1 + 0.0))
            y = VP[1] + side * span * f
            dist = abs(y - VP[1]) / span
            a = int(255 * min(1, max(0, (dist - 0.12) / 0.5)) ** 1.1 * 0.8)
            if a > 3:
                d.line([(0, y), (W, y)], fill=a, width=2 if dist > 0.55 else 1)
        for k in range(-9, 10):
            xe = VP[0] + k * 205
            ye = H if side > 0 else 0
            # vẽ đoạn từ mép tới gần điểm tụ, mờ dần
            steps = 14
            for s in range(steps):
                a0, a1 = s / steps, (s + 1) / steps
                p0 = (xe + (VP[0] - xe) * a0 * 0.78, ye + (VP[1] - ye) * a0 * 0.78)
                p1 = (xe + (VP[0] - xe) * a1 * 0.78, ye + (VP[1] - ye) * a1 * 0.78)
                al = int(255 * 0.7 * (1 - a0) ** 1.2)
                if al > 3:
                    d.line([p0, p1], fill=al, width=2 if a0 < 0.4 else 1)
    return np.asarray(im, np.float32) / 255.0


GRID_COL = np.array([70, 172, 206], np.float32)


# ---------------------------------------------------------------- chữ
def grad_fill(size, stops, vertical=False):
    w, h = size
    n = len(stops)
    xs = np.linspace(0, 1, h if vertical else w)
    arr = np.zeros((len(xs), 3), np.float32)
    for i, x in enumerate(xs):
        p = x * (n - 1)
        j = min(n - 2, int(p))
        f = p - j
        arr[i] = np.array(stops[j]) * (1 - f) + np.array(stops[j + 1]) * f
    if vertical:
        return np.repeat(arr[:, None, :], w, 1)
    return np.repeat(arr[None, :, :], h, 0)


def spaced(draw, xy, text, font, fill, sp):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=font, fill=fill)
        x += draw.textlength(ch, font=font) + sp


def spaced_w(text, font, sp):
    d = ImageDraw.Draw(Image.new('L', (4, 4)))
    return sum(d.textlength(ch, font=font) for ch in text) + sp * (len(text) - 1)


_cache = {}


def big_text(text, grad, maxw=990, size=122):
    key = ('b', text, grad, maxw, size)
    if key in _cache:
        return _cache[key]
    text = text.upper()
    while True:
        f = MONT(size)
        bb = f.getbbox(text)
        if bb[2] - bb[0] <= maxw or size <= 56:
            break
        size -= 4
    pad = 30
    w, h = bb[2] - bb[0] + pad * 2, bb[3] - bb[1] + pad * 2
    m = Image.new('L', (w, h), 0)
    ImageDraw.Draw(m).text((pad - bb[0], pad - bb[1]), text, font=f, fill=255)
    col = grad_fill((w, h), GRADS.get(grad, GRADS['rainbow']))
    sh = m.filter(ImageFilter.GaussianBlur(7))
    out = np.zeros((h + 10, w, 4), np.float32)
    sha = np.asarray(sh, np.float32) / 255 * 0.85
    out[8:8 + h, :, 3] = sha[: h]
    ma = np.asarray(m, np.float32) / 255
    # chữ đè lên bóng
    a = ma
    out[:h, :, :3] = col * a[..., None] + out[:h, :, :3] * (1 - a[..., None])
    out[:h, :, 3] = a + out[:h, :, 3] * (1 - a)
    img = Image.fromarray(np.clip(out * [1, 1, 1, 255], 0, 255).astype(np.uint8), 'RGBA')
    _cache[key] = (img, pad)
    return _cache[key]


def small_text(text, maxw=960, size=58):
    key = ('s', text, maxw, size)
    if key in _cache:
        return _cache[key]
    d0 = ImageDraw.Draw(Image.new('L', (4, 4)))
    f = LORA(size)
    lines = [text]
    while d0.textlength(text, font=f) > maxw and size > 50:
        size -= 3
        f = LORA(size)
    if d0.textlength(text, font=f) > maxw:
        ws, lines, cur = text.split(), [], ''
        for w_ in ws:
            tt = (cur + ' ' + w_).strip()
            if d0.textlength(tt, font=f) > maxw and cur:
                lines.append(cur); cur = w_
            else:
                cur = tt
        lines.append(cur)
    lh = int(size * 1.32)
    wmax = int(max(d0.textlength(l, font=f) for l in lines))
    w, h = wmax + 40, lh * len(lines) + 30
    m = Image.new('L', (w, h), 0)
    dm = ImageDraw.Draw(m)
    for i, l in enumerate(lines):
        dm.text(((w - d0.textlength(l, font=f)) / 2, 12 + i * lh), l, font=f, fill=255)
    sh = np.asarray(m.filter(ImageFilter.GaussianBlur(5)), np.float32) / 255 * 0.8
    a = np.asarray(m, np.float32) / 255
    out = np.zeros((h, w, 4), np.float32)
    out[3:, 2:, 3] = sh[:-3, :-2]
    col = np.array([246, 247, 252], np.float32)
    out[..., :3] = col * a[..., None]
    out[..., 3] = a + out[..., 3] * (1 - a)
    img = Image.fromarray(np.clip(out * [1, 1, 1, 255], 0, 255).astype(np.uint8), 'RGBA')
    _cache[key] = (img, 12)
    return _cache[key]


def header_img(text):
    key = ('h', text)
    if key in _cache:
        return _cache[key]
    f = MONT(33, 'ExtraBold')
    sp = 13
    w = int(spaced_w(text, f, sp)) + 20
    im = Image.new('RGBA', (w, 60), (0, 0, 0, 0))
    spaced(ImageDraw.Draw(im), (10, 8), text, f, (118, 196, 232, 255), sp)
    _cache[key] = im
    return im


def card_img(label, value, grad, cw=900, ch=182):
    key = ('c', label, value, grad)
    if key in _cache:
        return _cache[key]
    im = Image.new('RGBA', (cw, ch), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([4, 2, cw - 2, ch - 2], radius=26, fill=(8, 16, 30, 222), outline=(52, 84, 112, 255), width=2)
    d.rounded_rectangle([0, 0, 9, ch], radius=4, fill=(72, 186, 236, 255))
    d.ellipse([38, 33, 50, 45], fill=(80, 200, 245, 255))
    spaced(d, (62, 22), label.upper(), MONT(30, 'Bold'), (196, 232, 255, 255), 4)
    size = 96
    while True:
        f = MONT(size, 'ExtraBold')
        bb = f.getbbox(value)
        if bb[2] - bb[0] <= cw - 90 or size <= 50:
            break
        size -= 4
    m = Image.new('L', (cw, ch), 0)
    ImageDraw.Draw(m).text((36, ch - 36), value, font=f, fill=255, anchor='ls')
    col = grad_fill((cw, ch), GRADS[grad])
    a = np.asarray(m, np.float32)[..., None]
    vimg = Image.fromarray(np.concatenate([col, a], 2).astype(np.uint8), 'RGBA')
    im.alpha_composite(vimg)
    _cache[key] = im
    return im


# ---------------------------------------------------------------- sản phẩm
def load_product(spec):
    src = spec.get('product_img') or ''
    path = None
    if src:
        if re.match(r'https?://', src):
            path = fetch(src, os.path.join(WORK, 'sp_src'))
        else:
            for p in (os.path.join(spec['_base'], src), src):
                if os.path.exists(p):
                    path = p
                    break
    if not path:
        im = Image.new('RGBA', (600, 600), (0, 0, 0, 0))
        ImageDraw.Draw(im).rounded_rectangle([80, 80, 520, 520], 40, fill=(220, 230, 240, 255))
        return im
    im = Image.open(path).convert('RGB')
    arr = np.asarray(im, np.int16)
    h, w = arr.shape[:2]
    # tách nền trắng bằng loang từ mép (giữ phần trắng nằm bên trong sản phẩm)
    white = (arr.min(2) > 236) & ((arr.max(2) - arr.min(2)) < 18)
    bg = np.zeros((h, w), bool)
    from collections import deque
    q = deque()
    for x in range(w):
        for y in (0, h - 1):
            if white[y, x] and not bg[y, x]:
                bg[y, x] = True; q.append((y, x))
    for y in range(h):
        for x in (0, w - 1):
            if white[y, x] and not bg[y, x]:
                bg[y, x] = True; q.append((y, x))
    while q:
        y, x = q.popleft()
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            yy, xx = y + dy, x + dx
            if 0 <= yy < h and 0 <= xx < w and white[yy, xx] and not bg[yy, xx]:
                bg[yy, xx] = True; q.append((yy, xx))
    if bg.mean() < 0.08:      # ảnh không có nền trắng: giữ nguyên, bo góc
        a = Image.new('L', (w, h), 0)
        ImageDraw.Draw(a).rounded_rectangle([0, 0, w - 1, h - 1], radius=int(min(w, h) * 0.06), fill=255)
    else:
        a = Image.fromarray(((~bg) * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2))
    out = im.convert('RGBA')
    out.putalpha(a)
    bb = a.getbbox()
    if bb:
        out = out.crop(bb)
    return out


def fit(im, bw, bh):
    s = min(bw / im.width, bh / im.height)
    return im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)


_ring = {}


def ring_img(r):
    r = int(r)
    if r in _ring:
        return _ring[r]
    S = r * 2 + 160
    c = S / 2
    yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
    d = np.sqrt((xx - c) ** 2 + (yy - c) ** 2)
    glow = np.exp(-np.clip(d - r, 0, None) / 26.0) * (d >= r - 2)
    edge = np.clip(1 - np.abs(d - r) / 2.2, 0, 1)
    inner = (d < r).astype(np.float32)
    rgba = np.zeros((S, S, 4), np.float32)
    # lòng tròn tối
    rgba[..., :3] = np.array([3, 9, 18]) * inner[..., None]
    rgba[..., 3] = inner * 0.96
    gcol = np.array([60, 170, 225], np.float32)
    ga = glow * 0.75
    rgba[..., :3] = rgba[..., :3] * (1 - ga[..., None]) + gcol * ga[..., None]
    rgba[..., 3] = np.maximum(rgba[..., 3], ga)
    ecol = np.array([150, 225, 250], np.float32)
    rgba[..., :3] = rgba[..., :3] * (1 - edge[..., None]) + ecol * edge[..., None]
    rgba[..., 3] = np.maximum(rgba[..., 3], edge)
    im = Image.fromarray(np.clip(rgba * [1, 1, 1, 255], 0, 255).astype(np.uint8), 'RGBA')
    _ring[r] = im
    return im


# ---------------------------------------------------------------- bố cục
def ease(x):
    x = min(1.0, max(0.0, x))
    return 1 - (1 - x) ** 3


def ease_back(x):
    x = min(1.0, max(0.0, x))
    c1 = 1.70158
    c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


GAP = {('s', 's'): 18, ('s', 'b'): 14, ('b', 's'): 10, ('b', 'b'): 22}


def stack(items, cy0):
    """Đặt tâm dọc từng cụm chữ, cụm đầu có tâm ở cy0. Trả về tâm dọc cụm cuối."""
    cy = cy0
    prev = None
    for e in items:
        if prev is not None:
            cy += GAP[(prev['it']['k'], e['it']['k'])] + (prev['th'] + e['th']) / 2
        e['cy'] = cy
        prev = e
    return cy + (prev['th'] / 2 if prev else 0)


def layout(b):
    """Vị trí chữ + vòng sản phẩm cho 1 beat. Trả về dict."""
    items = []
    big_sz = 150 if b['mode'] in ('big', 'cta') else 120
    for it in b['show']:
        if it['k'] == 'b':
            img, pad = big_text(it['t'], it['g'], size=big_sz)
            th = img.height - 2 * pad - 10
        else:
            img, pad = small_text(it['t'])
            th = img.height - 30 - 16
        items.append({'it': it, 'img': img, 'pad': pad, 'th': th})
    L = {'items': items, 'mode': b['mode']}
    m = b['mode']
    if m == 'big':
        L['circle'] = (540, 880, 330, 0.0)
        L['prod'] = (540, 870, 700, 660)
        stack(items, 1280)
        return L
    if m == 'cards':
        L['circle'] = (540, 520, 225, 1.0)
        L['prod'] = (540, 525, 360, 330)
        L['cards_y'] = [822 + k * 205 for k in range(3)]
        return L
    if m == 'cta':
        L['circle'] = (540, 800, 305, 1.0)
        L['prod'] = (540, 805, 520, 470)
        end = stack(items, 1160)
        L['arrow_y'] = end + 40
        return L
    # center: chữ trên; cụm IN HOA thứ 2 trở đi (và phần sau nó) xuống dưới vòng
    nb, split = 0, len(items)
    for i, e in enumerate(items):
        if e['it']['k'] == 'b':
            nb += 1
            if nb == 2:
                split = i
                break
    top, bot = items[:split], items[split:]
    end = stack(top, 335 + (top[0]['th'] - 64) / 2) if top else 300
    r = 305
    cy = max(915, end + 75 + r) if not bot else max(870, end + 60 + r)
    cy = min(cy, 1010)
    L['circle'] = (540, cy, r, 1.0)
    L['prod'] = (540, cy + 5, 520, 470)
    if bot:
        stack(bot, cy + r + 100)
    return L


class Renderer:
    def __init__(self, spec):
        self.spec = spec
        self.beats = spec['beats']
        self.lays = [layout(b) for b in self.beats]
        self.prod = load_product(spec)
        self.bg = base_bg()
        self.head = header_img(nfc(spec.get('brand') or 'BÍ MẬT ĐỒ VẬT'))
        self._pc = {}

    def prod_fit(self, bw, bh):
        k = (int(bw), int(bh))
        if k not in self._pc:
            self._pc[k] = fit(self.prod, k[0], k[1])
        return self._pc[k]

    def beat_at(self, t):
        for i, b in enumerate(self.beats):
            if t < b['t1']:
                return i
        return len(self.beats) - 1

    def frame(self, t, cover=False):
        i = self.beat_at(t)
        b, L = self.beats[i], self.lays[i]
        dt = t - b['t0']
        # nền + lưới
        g = grid_layer(t)
        arr = self.bg + (GRID_COL[None, None, :] - self.bg) * g[..., None] * 0.9
        im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert('RGBA')
        im.alpha_composite(self.head, ((W - self.head.width) // 2, HEAD_Y - 30))
        # vòng + sản phẩm (nội suy từ beat trước)
        pc = self.lays[i - 1] if i > 0 else None
        k = 1.0 if (cover or pc is None) else ease(dt / 0.38)
        c0 = pc['circle'] if pc else L['circle']
        p0 = pc['prod'] if pc else L['prod']
        cx, cy, r, ca = [c0[j] + (L['circle'][j] - c0[j]) * k for j in range(4)]
        px, py, bw, bh = [p0[j] + (L['prod'][j] - p0[j]) * k for j in range(4)]
        intro = 1.0 if cover else ease_back((t - 0.12) / 0.42) if t < 0.6 else 1.0
        if not cover and t < 0.12:
            intro = 0.0
        sc = 0.8 + 0.2 * intro
        bob = math.sin(t * 2 * math.pi / 3.2) * 6
        if ca > 0.02:
            ring = ring_img(r * sc)
            ra = ring.copy()
            if ca * min(1, 0.35 + intro) < 0.999:
                al = np.asarray(ra.getchannel('A'), np.float32) * ca * min(1, 0.35 + intro)
                ra.putalpha(Image.fromarray(al.astype(np.uint8)))
            im.alpha_composite(ra, (int(cx - ra.width / 2), int(cy - ra.height / 2)))
        pimg = self.prod_fit(bw * sc, bh * sc)
        if intro < 0.999:
            al = np.asarray(pimg.getchannel('A'), np.float32) * (0.3 + 0.7 * intro)
            pimg = pimg.copy(); pimg.putalpha(Image.fromarray(al.astype(np.uint8)))
        im.alpha_composite(pimg, (int(px - pimg.width / 2), int(py + bob - pimg.height / 2)))
        # chữ
        out_fade = 1.0
        if not cover and t > b['t1'] - 0.12 and i < len(self.beats) - 1:
            out_fade = max(0.0, (b['t1'] - t) / 0.12)
        for e in L['items']:
            at = e['it']['at']
            if cover:
                p = 1.0
            else:
                if t < at:
                    continue
                p = (t - at) / (0.26 if e['it']['k'] == 'b' else 0.22)
            self.put_text(im, e, min(1.0, p), out_fade)
        if L['mode'] == 'cards':
            for kk, c in enumerate(b['cards']):
                at = c[2] if len(c) > 2 else b['t0']
                if not cover and t < at:
                    continue
                p = 1.0 if cover else ease((t - at) / 0.3)
                ci = card_img(c[0], c[1], CARD_G[kk % 3])
                y = L['cards_y'][kk] + (1 - p) * 40
                x = 90 - (1 - p) * 60
                if p < 0.999 or out_fade < 0.999:
                    ci = ci.copy()
                    al = np.asarray(ci.getchannel('A'), np.float32) * p * out_fade
                    ci.putalpha(Image.fromarray(al.astype(np.uint8)))
                im.alpha_composite(ci, (int(x), int(y)))
        if L['mode'] == 'cta' and (cover or t > (L['items'][-1]['it']['at'] if L['items'] else b['t0'])):
            self.arrow(im, L['arrow_y'] + abs(math.sin(t * 4.2)) * 18)
        return im.convert('RGB')

    def put_text(self, im, e, p, fade):
        img, pad = e['img'], e['pad']
        big = e['it']['k'] == 'b'
        q = ease(p)
        a = q * fade
        if a <= 0.01:
            return
        x = (W - img.width) // 2
        y = e['cy'] - e['th'] / 2 - pad + (0 if big else int((1 - q) * 26))
        if big and p < 1:
            # mở chữ từ giữa ra hai bên + phóng nhẹ
            s = 1.12 - 0.12 * q
            im2 = img.resize((int(img.width * s), int(img.height * s)), Image.BILINEAR)
            w2 = im2.width
            vis = int(w2 * min(1, 0.25 + 0.75 * q))
            mask = np.zeros((im2.height, w2), np.float32)
            l = (w2 - vis) // 2
            mask[:, l:l + vis] = 1
            al = np.asarray(im2.getchannel('A'), np.float32) * mask * a
            im2 = im2.copy(); im2.putalpha(Image.fromarray(al.astype(np.uint8)))
            im.alpha_composite(im2, (int(W / 2 - w2 / 2), int(y - (im2.height - img.height) / 2)))
            return
        if a < 0.999:
            img = img.copy()
            al = np.asarray(img.getchannel('A'), np.float32) * a
            img.putalpha(Image.fromarray(al.astype(np.uint8)))
        im.alpha_composite(img, (x, int(y)))

    def arrow(self, im, y):
        d = ImageDraw.Draw(im)
        col = (72, 190, 245, 255)
        d.rectangle([528, y, 552, y + 34], fill=col)
        d.polygon([(500, y + 30), (580, y + 30), (540, y + 74)], fill=col)


# ---------------------------------------------------------------- chạy
def music_file(spec):
    """Nhạc nền: music_url nếu có, không thì nhạc kèm trong aff/editor/music/<music>_*.mp3 (chọn theo job)."""
    u = spec.get('music_url') or ''
    if u:
        try:
            return fetch(u, os.path.join(WORK, 'music.mp3'))
        except Exception as e:
            print('nhac loi', e)
    md = os.path.join(HERE, 'music')
    kind = re.sub(r'[^a-z_]', '', str(spec.get('music') or 'vui')) or 'vui'
    fs = sorted(f for f in os.listdir(md) if f.endswith('.mp3')) if os.path.isdir(md) else []
    pick = [f for f in fs if f.startswith(kind + '_')] or [f for f in fs if f.startswith('vui_')] or fs
    if not pick:
        return None
    key = os.environ.get('JOB_ID') or spec.get('ep') or ''
    h = int(hashlib.md5(str(key).encode()).hexdigest(), 16)
    return os.path.join(md, pick[h % len(pick)])


def main():
    dry = os.environ.get('DRY') == '1'
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(WORK, exist_ok=True)
    spec = load_spec()
    chunks, total = timeline(spec, dry)
    R = Renderer(spec)
    print('beats', len(spec['beats']), 'cum', len(chunks), 'dai', round(total, 2))
    for b in spec['beats']:
        print(' beat %.2f-%.2f %s | %s' % (b['t0'], b['t1'], b['mode'], ' / '.join('%s@%.2f' % (x['t'], x['at']) for x in b['show'])))
    at = os.environ.get('FRAMES_AT')
    if at:
        for s in at.split(','):
            s = s.strip()
            if not s:
                continue
            if s == 'cover':
                R.frame(0, cover=True).save(os.path.join(OUT, 'at_cover.png'))
            else:
                R.frame(float(s)).save(os.path.join(OUT, f'at_{float(s):05.2f}.png'))
        if dry:
            return
    if dry:
        return
    cover = R.frame(0, cover=True)
    cover.save(os.path.join(OUT, 'cover.png'))
    audio = os.path.join(WORK, 'mix.wav')
    build_audio(chunks, total, music_file(spec), audio)
    nf = int(total * FPS)
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-i', audio, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p',
           '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', os.path.join(OUT, 'out.mp4')]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    qc_t = []
    for b in spec['beats']:
        qc_t.append(b['t0'] + 0.4)
        qc_t.append(max(b['t0'] + 0.5, b['t1'] - 0.2))
    qc_t = sorted(set(round(x * FPS) for x in qc_t))
    qc = {}
    for fi in range(nf):
        t = fi / FPS
        fr = cover if fi < 3 else R.frame(t)       # 0,1 giây đầu = ảnh bìa
        pr.stdin.write(fr.tobytes())
        if fi in qc_t:
            qc[fi] = fr.resize((270, 480))
    pr.stdin.close()
    if pr.wait() != 0:
        sys.exit('ffmpeg loi')
    tiles = [cover.resize((270, 480))] + [qc[k] for k in sorted(qc)]
    cols = 6
    rows = (len(tiles) + cols - 1) // cols
    sheet = Image.new('RGB', (cols * 270, rows * 480), 'black')
    for k, tl in enumerate(tiles):
        sheet.paste(tl, ((k % cols) * 270, (k // cols) * 480))
    sheet.save(os.path.join(OUT, 'qc.jpg'), quality=85)
    print('ok', round(total, 2), 'giay', nf, 'frames')


if __name__ == '__main__':
    main()
