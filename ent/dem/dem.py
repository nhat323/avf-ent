#!/usr/bin/env python3
"""Chuyện Đêm – truyện ma vẽ bằng code (viết lại 05/12/2026 cho repo nhat323/avf-ent).

Bám video mẫu 04/12 (Ca trực cuối cùng ở bệnh viện P1): khung 0 = bìa thumbnail
(nhãn CHUYỆN ĐÊM + khung cảnh viền đỏ + chữ to), rồi bìa tít giữ hết câu đầu
(nhãn TRUYỆN KINH DỊ, tít vàng kem 2 dòng, ô PHẦN x/y, tên truyện), cảnh phẳng tối
1 nguồn sáng + viền tối + hạt phim, nhân vật không mặt, phụ đề trắng neo đáy,
cuối cắt cứng sang màn đen CÒN TIẾP (đỏ) / HẾT.

Spec (JSON):
  sents | texts       : chữ từng đoạn giọng (W87 trả về)  – bắt buộc
  voice_urls, pauses  : mỗi đoạn 1 file mp3 + giây nghỉ SAU đoạn
  scenes              : [[chỉ số đoạn | cụm chữ đầu đoạn, tên preset | dict cảnh], ...]
  presets             : {tên: dict cảnh}
  title, loai, ten, part, end_text ('CÒN TIẾP'|'HẾT'), cliff (bool)
  thumb               : {text, hl, scene}  – bìa khung 0 (bỏ qua nếu không có)
  cover               : tên preset cảnh nền bìa tít (mặc định cảnh đầu)
  sfx                 : {tên preset: [[mixkit_id, giây_từ_đầu_cảnh, vol], ...]}
  ngang_tu            : [{url, cat_dau, cat_cuoi}, ...] → dựng bản NGANG 16:9 từ các bản dọc
Dùng:   SPEC_JSON=<file|chuỗi> python3 dem/dem.py          → out/out.mp4, out/qc.jpg
Soi:    DRY=1 FRAMES_AT="0.01,1,8,20" SPEC_JSON=...        → out/at_*.png (không cần giọng)
Không ghi token/địa chỉ máy chủ vào file này (repo công khai).
"""
import json, math, os, random, re, subprocess, sys, urllib.request, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__))
FD = os.environ.get('FONT_DIR') or os.path.join(HERE, '..', 'editor', 'fonts')
OUT = os.environ.get('OUT_DIR', 'out')
WORK = os.environ.get('WORK_DIR', 'work')
SR = 44100
SUB_BOTTOM = 1444
SUB_W = 780

CREAM = (250, 230, 176)
RED = (200, 34, 40)
RED_T = (150, 24, 28)
INK = (22, 20, 21)
SKIN = (118, 74, 50)


def F(name, size):
    p = os.path.join(FD, name)
    try:
        return ImageFont.truetype(p, size)
    except Exception:
        return ImageFont.truetype(os.path.join(FD, 'BeVietnamPro-Bold.ttf'), size)


def FB(s): return F('BeVietnamPro-Bold.ttf', s)
def FX(s): return F('BeVietnamPro-ExtraBold.ttf', s)
def FS(s): return F('BeVietnamPro-SemiBold.ttf', s)
def FA(s): return F('Anton-Regular.ttf', s)


def ease(k):
    k = max(0.0, min(1.0, k))
    return k * k * (3 - 2 * k)


# ================================================================ spec
def load_spec():
    s = os.environ.get('SPEC_JSON', '')
    if not s:
        sys.exit('thieu SPEC_JSON')
    if os.path.exists(s):
        s = open(s, encoding='utf-8').read()
    spec = json.loads(s)
    if isinstance(spec, str):
        spec = json.loads(spec)
    return spec


def clean(t):
    t = re.sub(r'\[ngh[iỉ][^\]]*\]', ' ', str(t))
    t = re.sub(r'\{[^:{}]*:\s*([^{}]*)\}', r'\1', t)
    return re.sub(r'\s+', ' ', t).strip()


def scene_list(spec, n):
    presets = spec.get('presets') or {}
    sents = spec['sents']
    marks = []
    for item in spec.get('scenes') or []:
        key, sc = item[0], item[1]
        idx = None
        if isinstance(key, (int, float)):
            idx = int(key)
        else:
            k = clean(key).lower()
            for i, s in enumerate(sents):
                if s.lower().startswith(k):
                    idx = i
                    break
            if idx is None:
                for i, s in enumerate(sents):
                    if k[:40] in s.lower():
                        idx = i
                        break
        if idx is None:
            print('canh khong khop:', key, flush=True)
            continue
        name = sc if isinstance(sc, str) else sc.get('name', 'c%d' % len(marks))
        d = dict(presets.get(sc, {'bg': 'black'})) if isinstance(sc, str) else dict(sc)
        d.setdefault('name', name)
        marks.append((idx, d))
    marks.sort(key=lambda x: x[0])
    out = []
    for i in range(n):
        cur = marks[0][1] if marks else {'bg': 'room', 'name': 'mac_dinh'}
        for idx, d in marks:
            if idx <= i:
                cur = d
        out.append(cur)
    return out


# ================================================================ âm thanh
def fetch(url, path):
    if os.path.exists(path) and os.path.getsize(path) > 0:
        return path
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req, timeout=120) as r, open(path, 'wb') as f:
        f.write(r.read())
    return path


def decode(path, sr=SR):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ac', '1', '-ar', str(sr), '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()


def mixkit(i):
    """Tải hiệu ứng Mixkit lúc dựng (không commit file âm thanh). Lỗi → None."""
    p = os.path.join(WORK, f'mk{i}.mp3')
    try:
        fetch(f'https://assets.mixkit.co/active_storage/sfx/{i}/{i}-preview.mp3', p)
        return decode(p)
    except Exception as e:
        print('mixkit loi', i, e, flush=True)
        return None


def make_amb(N):
    t = np.arange(N) / SR
    rng = np.random.default_rng(7)
    noise = rng.standard_normal(N).astype(np.float32)
    k = int(SR * 0.004)
    noise = np.convolve(noise, np.ones(k) / k, mode='same')
    drone = sum(g * np.sin(2 * np.pi * f * t + f) for f, g in ((41.2, .5), (55, .35), (58.3, .2)))
    return (0.25 * noise + 0.18 * drone * (0.7 + 0.3 * np.sin(2 * np.pi * 0.05 * t))).astype(np.float32)


def place(buf, clip, t, vol, maxdur=9.0):
    if clip is None:
        return
    i0 = int(max(0.0, t) * SR)
    seg = clip[: int(maxdur * SR)].copy()
    L = len(seg)
    fo = min(L, int(0.3 * SR))
    if fo > 0:
        seg[-fo:] *= np.linspace(1, 0, fo)
    seg = seg[: max(0, len(buf) - i0)]
    buf[i0:i0 + len(seg)] += vol * seg


def loop_to(clip, N):
    if clip is None or len(clip) < SR:
        return None
    reps = N // len(clip) + 1
    x = np.concatenate([clip] * reps)[:N]
    return x


def timeline(spec, dry):
    n = len(spec['sents'])
    urls = spec.get('voice_urls') or []
    pauses = list(spec.get('pauses') or [])
    voices, durs = [], []
    for i in range(n):
        if dry or i >= len(urls) or not urls[i]:
            words = len(spec['sents'][i].split())
            durs.append(max(1.2, words * 0.36))
            voices.append(None)
            continue
        a = decode(fetch(urls[i], os.path.join(WORK, f'v{i:03d}.mp3')))
        voices.append(a)
        durs.append(len(a) / SR)
    starts, t = [], 0.45
    for i in range(n):
        starts.append(t)
        p = float(pauses[i]) if i < len(pauses) and pauses[i] is not None else 0.35
        t += durs[i] + (max(0.12, p) if i < n - 1 else 0.0)
    end_at = t + 0.45           # cắt cứng 0,45 s sau lời cuối
    total = end_at + 2.8        # màn đen CÒN TIẾP / HẾT
    return starts, durs, voices, end_at, total


def build_audio(spec, scenes, starts, durs, voices, end_at, total, path):
    N = int(total * SR) + SR
    voice = np.zeros(N, np.float32)
    act = np.zeros(N, np.float32)
    for st, d, a in zip(starts, durs, voices):
        i0 = int(st * SR)
        if a is not None:
            seg = a[: N - i0]
            voice[i0:i0 + len(seg)] += seg
        act[i0:i0 + int(d * SR)] = 1.0
    bed = np.zeros(N, np.float32)    # nền + hiệu ứng trong lúc đọc (bị ép dưới giọng)
    hard = np.zeros(N, np.float32)   # tiếng ở điểm cắt (để to riêng)
    amb = loop_to(mixkit(2482), N)
    bed += 0.30 * (amb if amb is not None else make_amb(N))
    mus = loop_to(mixkit(671), N)
    if mus is not None:
        bed += 0.16 * mus
    cache = {}

    def mk(i):
        if i not in cache:
            cache[i] = mixkit(i)
        return cache[i]

    place(hard, mk(773), 0.0, 0.55)
    place(bed, mk(2630), 0.05, 0.5)
    place(bed, mk(1143), starts[0] + durs[0], 0.45)
    sfx = spec.get('sfx') or {}
    seen = set()
    for i, sc in enumerate(scenes):
        nm = sc.get('name', '')
        if i and scenes[i - 1] is sc:
            continue
        key = (nm, i)
        if key in seen:
            continue
        seen.add(key)
        t0 = starts[i] - (0.12 if i else 0)
        if nm.endswith('!') or sc.get('hit'):
            place(bed, mk(565), t0, 0.5)
            place(bed, mk(2484), t0 + 0.1, 0.35)
        for it in sfx.get(nm.rstrip('!'), []) + sfx.get(nm, []) if nm.rstrip('!') != nm else sfx.get(nm, []):
            place(bed, mk(int(it[0])), t0 + float(it[1]), float(it[2]) if len(it) > 2 else 0.4)
    rng = random.Random(11)
    tt = 25.0
    while tt < end_at - 20:
        place(bed, mk(rng.choice([1729, 302, 337])), tt, 0.28)
        tt += rng.uniform(35, 55)
    end_text = (spec.get('end_text') or 'CÒN TIẾP').upper()
    if spec.get('cliff', end_text != 'HẾT'):
        place(bed, mk(489), max(0, end_at - 15.5), 0.45, maxdur=16)
        place(bed, mk(561), max(0, end_at - 8.0), 0.35)
        place(hard, mk(773), end_at, 0.7)
        place(hard, mk(559), end_at, 0.5)
    else:
        place(bed, mk(561), max(0, end_at - 6.0), 0.22)
        place(hard, mk(773), end_at, 0.6)
        place(hard, mk(1729), end_at + 0.3, 0.3)
    # ép nền dưới giọng (mượt 0,3 s)
    k = int(0.3 * SR)
    sm = np.convolve(act, np.ones(k, np.float32) / k, mode='same')
    duck = 1.0 - 0.62 * np.clip(sm, 0, 1)
    t = np.arange(N) / SR
    bed *= duck
    bed[int(end_at * SR):] = 0           # cắt cứng
    mix = voice + bed + hard
    mix *= np.clip((total - t) / 1.2, 0, 1)
    mix = mix[: int(total * SR)]
    peak = float(np.max(np.abs(mix))) or 1.0
    mix = (mix / peak * 0.9).astype(np.float32)
    raw = os.path.join(WORK, 'mix_raw.wav')
    pcm = (np.clip(np.stack([mix, mix], 1), -1, 1) * 32767).astype('<i2').tobytes()
    with wave.open(raw, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11',
                    '-ar', str(SR), path], check=True)
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-af', 'ebur128', '-f', 'null', '-'],
                       capture_output=True, text=True)
    m = re.findall(r'I:\s+(-?[\d.]+) LUFS', r.stderr)
    print(json.dumps({'am_qc': {'lufs': m[-1] if m else None}}), flush=True)


# ================================================================ vẽ cảnh
PAL = {
    'cool': dict(wall=(150, 162, 176), floor=(92, 100, 110), ceil=(120, 130, 142), tint=(0.86, 0.95, 1.08)),
    'warm': dict(wall=(86, 80, 72), floor=(52, 48, 44), ceil=(66, 60, 54), tint=(1.08, 0.98, 0.84)),
    'dim': dict(wall=(70, 76, 88), floor=(42, 46, 54), ceil=(56, 60, 70), tint=(0.9, 0.95, 1.05)),
    'red': dict(wall=(120, 70, 74), floor=(64, 40, 42), ceil=(90, 56, 58), tint=(1.15, 0.80, 0.80)),
    'night': dict(wall=(34, 40, 54), floor=(26, 30, 38), ceil=(20, 24, 34), tint=(0.85, 0.95, 1.1)),
}


def pal(sc):
    return PAL.get(sc.get('light', 'cool'), PAL['cool'])


def shade(c, k):
    return tuple(max(0, min(255, int(v * k))) for v in c)


def draw_hall(d, sc, P):
    vx0, vy0, vx1, vy1 = 452, 250, 628, 860
    d.rectangle([0, 0, W, H], fill=P['wall'])
    d.polygon([(0, 0), (W, 0), (vx1, vy0), (vx0, vy0)], fill=P['ceil'])
    d.polygon([(0, H), (W, H), (vx1, vy1), (vx0, vy1)], fill=P['floor'])
    d.polygon([(0, 0), (vx0, vy0), (vx0, vy1), (0, H)], fill=shade(P['wall'], 0.9))
    d.polygon([(W, 0), (vx1, vy0), (vx1, vy1), (W, H)], fill=shade(P['wall'], 0.84))
    d.rectangle([vx0, vy0, vx1, vy1], fill=shade(P['wall'], 1.12))
    if sc.get('end_door', True):
        d.rectangle([505, 520, 575, 860], fill=(18, 18, 22))
    # đèn trần
    for k in range(6):
        f = 1 - k / 6.0
        y = vy0 - 10 - (vy0 - 10) * (1 - f) ** 1.6 * 0.0 - k * 0
        z = 0.15 + 0.85 * (f ** 2)
        yy = vy0 - (vy0 - 20) * z
        w2 = 30 + 150 * z
        d.rectangle([540 - w2 / 2, yy - 4 - 8 * z, 540 + w2 / 2, yy + 4 + 8 * z], fill=(236, 240, 246))
    # cửa hai bên
    for nd in sc.get('doors', []):
        side, z, label = nd[0], float(nd[1]), str(nd[2]) if len(nd) > 2 else ''
        # z: 0 xa → 1 gần
        top = vy0 + (0 - vy0) * z
        bot = vy1 + (H - vy1) * z
        xin = (vx0 if side == 'L' else vx1)
        xout = 0 if side == 'L' else W
        x_a = xin + (xout - xin) * (z * 0.9)
        x_b = xin + (xout - xin) * min(1, z * 0.9 + 0.18)
        def yat(x, y_edge0, y_edge1):
            k = abs(x - xin) / abs(xout - xin)
            return y_edge0 + (y_edge1 - y_edge0) * k
        ya_t = yat(x_a, vy0 + 200, 260); ya_b = yat(x_a, vy1, H - 60)
        yb_t = yat(x_b, vy0 + 200, 260); yb_b = yat(x_b, vy1, H - 60)
        col = shade(P['wall'], 0.7)
        d.polygon([(x_a, ya_t), (x_b, yb_t), (x_b, yb_b), (x_a, ya_b)], fill=col, outline=shade(col, 0.6))
        if label:
            f = FB(int(16 + 34 * z))
            d.text(((x_a + x_b) / 2, min(ya_t, yb_t) - 30 - 20 * z), label, font=f, fill=(40, 42, 48), anchor='mm')


def draw_room(d, sc, P):
    fy = sc.get('floor_y', 1380)
    d.rectangle([0, 0, W, fy], fill=P['wall'])
    d.rectangle([0, fy, W, H], fill=P['floor'])
    d.line([(0, fy), (W, fy)], fill=shade(P['wall'], 0.7), width=4)
    if sc.get('sign'):
        x0, y0 = sc.get('sign_xy', (100, 150))
        f = FX(34)
        tw = d.textlength(sc['sign'], font=f)
        d.rectangle([x0, y0, x0 + tw + 40, y0 + 220], fill=(222, 226, 232), outline=(60, 64, 70), width=6)
        d.text((x0 + 20, y0 + 30), sc['sign'], font=f, fill=(178, 30, 34))
    if sc.get('window'):
        x0, y0 = sc.get('window') if isinstance(sc.get('window'), (list, tuple)) else (820, 240)
        d.rectangle([x0, y0, x0 + 260, y0 + 300], fill=(16, 18, 26), outline=shade(P['wall'], 0.6), width=8)
    if sc.get('ceil_light'):
        d.rectangle([380, 60, 700, 110], fill=(236, 238, 240))


def draw_ext(d, sc, P):
    d.rectangle([0, 0, W, H], fill=(14, 16, 22))
    mx, my = sc.get('moon', (190, 330))
    d.ellipse([mx - 48, my - 48, mx + 48, my + 48], fill=(60, 64, 72))
    if sc.get('building', True):
        x0, x1, y0 = 170, 910, 560
        d.rectangle([x0, y0, x1, 1420], fill=(78, 84, 96))
        d.rectangle([480, 380, 600, y0], fill=(70, 76, 88))
        d.rectangle([520, 410, 560, 470], fill=(150, 30, 34))
        rng = random.Random(4)
        for r in range(4):
            for c in range(6):
                lit = rng.random() < 0.45
                xx = x0 + 45 + c * 118; yy = y0 + 55 + r * 180
                d.rectangle([xx, yy, xx + 70, yy + 70], fill=(150, 180, 214) if lit else (24, 26, 32))
        d.rectangle([460, 1180, 620, 1420], fill=(160, 186, 214))
    d.rectangle([0, 1420, W, H], fill=(20, 22, 26))


def draw_door(d, sc, P):
    d.rectangle([0, 0, W, H], fill=P['wall'])
    d.polygon([(0, H), (W, H), (W, 1500), (0, 1500)], fill=P['floor'])
    fx0, fy0, fx1, fy1 = 300, 640, 780, 1500
    d.rectangle([fx0 - 30, fy0 - 30, fx1 + 30, fy1], fill=(26, 28, 34))
    op = float(sc.get('open', 0))
    d.rectangle([fx0, fy0, fx1, fy1], fill=(6, 6, 8))
    w = (fx1 - fx0) * (1 - 0.85 * op)
    door = shade(P['wall'], 0.82)
    d.polygon([(fx0, fy0), (fx0 + w, fy0 + 30 * op), (fx0 + w, fy1 - 20 * op), (fx0, fy1)], fill=door)
    if op < 0.5:
        d.rectangle([fx0 + 30, fy0 + 30, fx0 + w - 30, fy1 - 30], outline=shade(door, 0.8), width=6)
        d.rectangle([fx0 + w - 70, 1080, fx0 + w - 50, 1092], fill=(220, 222, 226))
    if sc.get('door_text'):
        d.text((540, fy0 + 0 - 0), sc['door_text'], font=FX(46), fill=(205, 210, 216), anchor='mb')


def draw_paper(d, sc, P):
    d.rectangle([0, 0, W, H], fill=(20, 18, 16))
    pp = sc.get('paper', {})
    x0, y0, x1, y1 = 120, 200, 960, 1080
    d.rectangle([x0, y0, x1, y1], fill=(232, 200, 150) if sc.get('light') == 'warm' else (214, 220, 226),
                outline=(60, 50, 40), width=6)
    y = y0 + 50
    if pp.get('title'):
        d.text((540, y), pp['title'], font=FX(46), fill=(40, 36, 32), anchor='ma')
        y += 110
    red = set(pp.get('red', []))
    for i, ln in enumerate(pp.get('lines', [])):
        d.text((x0 + 50, y), ln, font=FB(42), fill=(170, 28, 30) if i in red else (40, 36, 32))
        y += 74


def draw_tree(d, sc, P):
    d.rectangle([0, 0, W, H], fill=(14, 18, 22))
    d.ellipse([-200, 120, 1280, 1000], fill=(22, 30, 28))
    d.rectangle([420, 700, 660, 1440], fill=(30, 26, 24))
    rng = random.Random(3)
    for k in range(26):
        x = rng.uniform(80, 1000)
        d.line([(x, rng.uniform(600, 820)), (x + rng.uniform(-20, 20), rng.uniform(1000, 1380))], fill=(28, 26, 24), width=4)
    d.rectangle([0, 1420, W, H], fill=(24, 24, 26))
    if sc.get('lamp', True):
        d.rectangle([880, 400, 894, 1430], fill=(40, 40, 44))
        d.rectangle([840, 392, 900, 410], fill=(40, 40, 44))
        d.ellipse([826, 400, 870, 428], fill=(255, 220, 160))


def draw_black(d, sc, P):
    d.rectangle([0, 0, W, H], fill=(6, 6, 8))


BG = dict(hall=draw_hall, room=draw_room, ext=draw_ext, door=draw_door, paper=draw_paper,
          tree=draw_tree, black=draw_black)


def draw_prop(d, p, P, t):
    k = p.get('t')
    x = p.get('x', 540); y = p.get('y', 1380)
    if k == 'desk':
        w = p.get('w', 820)
        d.rectangle([x - w / 2, y - 330, x + w / 2, y - 300], fill=(150, 110, 70))
        d.rectangle([x - w / 2 + 40, y - 300, x - w / 2 + 80, y], fill=(130, 96, 60))
        d.rectangle([x + w / 2 - 80, y - 300, x + w / 2 - 40, y], fill=(130, 96, 60))
    elif k == 'counter':
        d.rectangle([0, y - 260, W, y - 20], fill=shade(P['wall'], 1.08), outline=shade(P['wall'], 0.7), width=4)
    elif k == 'files':
        d.rounded_rectangle([x - 90, y - 360, x + 90, y - 330], radius=6, fill=(200, 160, 110))
    elif k == 'phone':
        d.rounded_rectangle([x - 140, y - 420, x + 140, y - 330], radius=18, fill=(214, 176, 120), outline=(60, 44, 30), width=3)
        d.rounded_rectangle([x - 150, y - 450, x + 150, y - 405], radius=22, fill=(222, 186, 132))
        for r in range(3):
            for c in range(3):
                d.ellipse([x - 60 + c * 45, y - 405 + r * 24, x - 46 + c * 45, y - 391 + r * 24], fill=(60, 42, 30))
    elif k == 'monitor':
        red = p.get('alarm') and int(t * 4) % 2 == 0
        d.rectangle([x - 4, y - 120, x + 4, y], fill=(60, 62, 66))
        d.rectangle([x - 110, y - 250, x + 110, y - 110], fill=(14, 22, 18), outline=(70, 74, 80), width=8)
        col = (230, 50, 50) if red else (60, 220, 110)
        pts = []
        for i in range(40):
            xx = x - 95 + i * 4.8
            ph = (i / 40.0 + t * 0.8) % 1.0
            yy = y - 180 - (40 if abs(ph - 0.5) < 0.03 else 0) + (14 if abs(ph - 0.53) < 0.02 else 0)
            pts.append((xx, yy))
        d.line(pts, fill=col, width=3)
    elif k == 'bed':
        d.rectangle([x - 260, y - 230, x + 260, y - 190], fill=(200, 206, 214))
        d.rectangle([x - 250, y - 190, x - 230, y], fill=(80, 84, 90))
        d.rectangle([x + 230, y - 190, x + 250, y], fill=(80, 84, 90))
        d.ellipse([x - 240, y - 20, x - 210, y + 10], fill=(30, 30, 34))
        d.ellipse([x + 210, y - 20, x + 240, y + 10], fill=(30, 30, 34))
    elif k == 'cup':
        d.rectangle([x - 20, y - 50, x + 20, y], fill=(236, 230, 220))
        for j in range(2):
            ph = t * 2 + j
            pts = [(x - 6 + j * 10 + 6 * math.sin(ph + a / 6), y - 60 - a * 4) for a in range(14)]
            d.line(pts, fill=(200, 200, 200), width=3)
    elif k == 'xray':
        d.rectangle([x - 150, y - 120, x + 150, y + 120], fill=(18, 20, 26), outline=(60, 64, 72), width=6)
    elif k == 'cradle':
        sw = 18 * math.sin(t * 2.2) * p.get('swing', 1)
        d.line([(x, y - 520), (x + sw, y - 300)], fill=(60, 50, 40), width=4)
        d.ellipse([x - 120 + sw, y - 320, x + 120 + sw, y - 220], fill=(130, 100, 70))
    elif k == 'altar':
        d.rectangle([x - 200, y - 300, x + 200, y], fill=(90, 40, 30))
        d.rectangle([x - 40, y - 420, x + 40, y - 300], fill=(30, 26, 24))
        for j in (-120, 120):
            fl = 6 * math.sin(t * 9 + j)
            d.ellipse([x + j - 8, y - 350 + fl, x + j + 8, y - 320], fill=(255, 190, 90))
            d.rectangle([x + j - 6, y - 320, x + j + 6, y - 300], fill=(220, 210, 190))
    elif k == 'rect':
        d.rectangle(p['box'], fill=tuple(p.get('c', (60, 60, 60))))
    elif k == 'text':
        d.text((x, y), p['s'], font=FX(p.get('size', 46)), fill=tuple(p.get('c', (40, 42, 48))), anchor='mm')


# ---------------------------------------------------------------- nhân vật
OUTFIT = {
    'nurse': dict(coat=(232, 236, 240), leg=(222, 224, 228), cap=True),
    'doctor': dict(coat=(228, 232, 236), leg=(60, 64, 72), cap=False),
    'medic': dict(coat=(64, 102, 98), leg=(56, 90, 86), cap='medic'),
    'man': dict(coat=(70, 78, 96), leg=(46, 50, 60), cap=False),
    'woman': dict(coat=(150, 70, 70), leg=(60, 56, 60), cap=False, hair='long'),
    'oldwoman': dict(coat=(90, 70, 56), leg=(64, 54, 46), cap=False, hair='bun'),
    'child': dict(coat=(170, 140, 90), leg=(70, 60, 50), cap=False, scale=0.62),
    'ghost': dict(coat=(236, 238, 240), leg=(236, 238, 240), cap=False, hair='long', ghost=True),
    'patient': dict(coat=(110, 118, 140), leg=(90, 96, 110), cap=False),
}


def draw_person(d, p, t, P):
    o = dict(OUTFIT.get(p.get('k', 'man'), OUTFIT['man']))
    o.update({k: tuple(v) for k, v in (p.get('c') or {}).items()})
    s = p.get('s', 1.0) * o.get('scale', 1.0)
    act = p.get('act', 'stand')
    x = float(p.get('x', 540)); fy = float(p.get('y', 1440))
    t0 = t - p.get('t0', 0)
    if act in ('walk', 'run') and 'to' in p:
        x0 = float(p.get('from', x)); x1 = float(p['to'])
        dur = p.get('dur', 6.0 if act == 'walk' else 2.5)
        x = x0 + (x1 - x0) * ease(t0 / dur)
        moving = t0 < dur
    else:
        moving = act in ('walk', 'run') and 'to' not in p
    if act == 'lie':
        draw_lying(d, x, fy, s, o, t)
        return
    sw = math.sin(t0 * (9 if act == 'run' else 5)) if moving else 0
    bob = abs(math.cos(t0 * (9 if act == 'run' else 5))) * 5 * s if moving else 1.5 * math.sin(t0 * 1.4) * s
    if act == 'shake':
        x += 4 * math.sin(t0 * 40) * s
    leg_h = 230 * s; body_h = 270 * s; bw = 150 * s
    hip = fy - leg_h - bob
    top = hip - body_h
    # chân
    for k, sg in ((0, -1), (1, 1)):
        lx = x + sg * 28 * s + (sg * sw * 26 * s)
        d.rectangle([lx - 18 * s, hip, lx + 18 * s, fy - 12 * s], fill=o['leg'])
        d.ellipse([lx - 32 * s, fy - 26 * s, lx + 32 * s, fy + 4 * s], fill=INK)
    # tóc dài sau lưng
    hy = top - 52 * s
    if o.get('hair') == 'long':
        d.rectangle([x - 46 * s, hy, x + 46 * s, top + 150 * s], fill=(14, 12, 12))
    # thân (áo choàng hình thang)
    d.polygon([(x - bw / 2 + 8 * s, top), (x + bw / 2 - 8 * s, top), (x + bw / 2 + 10 * s, hip + 40 * s),
               (x - bw / 2 - 10 * s, hip + 40 * s)], fill=o['coat'], outline=shade(o['coat'], 0.55))
    d.line([(x, top + 6 * s), (x, hip + 36 * s)], fill=shade(o['coat'], 0.8), width=max(1, int(2 * s)))
    # tay
    hx1, hy1 = x - bw / 2 - 2 * s, hip - 10 * s
    hx2, hy2 = x + bw / 2 + 2 * s, hip - 10 * s
    if act in ('reach', 'phone', 'point'):
        dirx = p.get('dir', 1)
        hx2 = x + dirx * (bw / 2 + 130 * s)
        hy2 = top + (40 * s if act == 'phone' else 70 * s)
        if act == 'phone':
            hx2 = x + dirx * 40 * s; hy2 = top - 40 * s
            d.rounded_rectangle([hx2 - 16 * s, hy2 - 40 * s, hx2 + 16 * s, hy2 + 40 * s], radius=10 * s, fill=(214, 176, 120))
        else:
            d.line([(x + dirx * bw / 2, top + 30 * s), (hx2, hy2)], fill=o['coat'], width=int(34 * s))
    elif act == 'up':
        hx1, hy1 = x - bw / 2 - 20 * s, top - 140 * s
        hx2, hy2 = x + bw / 2 + 20 * s, top - 140 * s
        d.line([(x - bw / 2 + 10 * s, top + 20 * s), (hx1, hy1)], fill=o['coat'], width=int(30 * s))
        d.line([(x + bw / 2 - 10 * s, top + 20 * s), (hx2, hy2)], fill=o['coat'], width=int(30 * s))
    elif moving:
        hy1 += sw * 18 * s; hy2 -= sw * 18 * s
    for hx, hy_ in ((hx1, hy1), (hx2, hy2)):
        d.ellipse([hx - 17 * s, hy_ - 17 * s, hx + 17 * s, hy_ + 17 * s], fill=SKIN)
    # đầu
    hr = 52 * s
    turn = p.get('turn', 0)
    d.rectangle([x - 12 * s, top - 22 * s, x + 12 * s, top + 2 * s], fill=INK)
    d.ellipse([x - hr, hy - hr, x + hr, hy + hr], fill=INK)
    if o.get('hair') == 'bun':
        d.ellipse([x - 24 * s, hy - hr - 30 * s, x + 24 * s, hy - hr + 14 * s], fill=INK)
    if o.get('cap') is True:
        d.ellipse([x - 64 * s, hy - hr - 26 * s, x + 64 * s, hy - hr + 22 * s], fill=(240, 242, 244), outline=(30, 32, 36), width=max(1, int(3 * s)))
    elif o.get('cap') == 'medic':
        d.ellipse([x - 54 * s, hy - hr - 12 * s, x + 54 * s, hy - hr + 24 * s], fill=(50, 84, 80))


def draw_lying(d, x, fy, s, o, t):
    y = fy - 210 * s
    d.rectangle([x - 150 * s, y - 34 * s, x + 170 * s, y + 34 * s], fill=o['coat'], outline=shade(o['coat'], 0.55))
    d.rectangle([x + 170 * s, y - 24 * s, x + 330 * s, y + 24 * s], fill=o['leg'])
    d.ellipse([x + 310 * s, y - 30 * s, x + 350 * s, y + 30 * s], fill=INK)
    d.ellipse([x - 250 * s, y - 50 * s, x - 150 * s, y + 50 * s], fill=INK)
    d.ellipse([x - 20 * s, y + 20 * s, x + 14 * s, y + 54 * s], fill=SKIN)


# ---------------------------------------------------------------- ánh sáng
class Scene:
    def __init__(self, sc):
        self.sc = sc
        P = dict(pal(sc))
        self.P = P
        im = Image.new('RGB', (W, H), P['wall'])
        d = ImageDraw.Draw(im)
        BG.get(sc.get('bg', 'room'), draw_room)(d, sc, P)
        self.static = [p for p in sc.get('props', []) if p.get('t') not in ('monitor', 'cup', 'cradle', 'altar')]
        self.dyn = [p for p in sc.get('props', []) if p.get('t') in ('monitor', 'cup', 'cradle', 'altar')]
        for p in self.static:
            draw_prop(d, p, P, 0)
        self.base = im
        # bản đồ sáng: 1 nguồn + ambient + viền tối
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        lx, ly = sc.get('lamp_xy', (540, 120 if sc.get('bg') != 'paper' else 600))
        rad = sc.get('lamp_r', 1150)
        dist = np.sqrt(((xx - lx) / rad) ** 2 + ((yy - ly) / (rad * 1.15)) ** 2)
        amb = sc.get('ambient', 0.18)
        light = amb + (1.05 - amb) * np.exp(-dist ** 2 * 1.6)
        v = ((xx - 540) / 760) ** 2 + ((yy - 960) / 1180) ** 2
        vig = np.clip(1.0 - 0.72 * np.clip(v - 0.25, 0, None), 0.18, 1)
        tint = np.array(P['tint'], np.float32) * float(sc.get('bright', 0.92))
        L = (light * vig)[..., None] * tint[None, None, :]
        self.L = np.clip(L * 256, 0, 1023).astype(np.uint16)
        self.Lred = None


GRAIN = None


def grain(f):
    global GRAIN
    if GRAIN is None:
        rng = np.random.default_rng(1)
        GRAIN = [rng.integers(-9, 10, (H // 2, W // 2, 1), dtype=np.int16).repeat(2, 0).repeat(2, 1) for _ in range(6)]
    return GRAIN[f % 6]


def render_scene(S, t, u, fidx, red_pulse=0.0):
    """t: giờ tuyệt đối; u: giây từ đầu cảnh."""
    sc = S.sc
    im = S.base.copy()
    d = ImageDraw.Draw(im)
    for p in S.dyn:
        draw_prop(d, p, S.P, t)
    ghosts = []
    for p in sc.get('people', []):
        if p.get('k') == 'ghost' or p.get('ghost'):
            ghosts.append(p)
            continue
        pp = dict(p); pp['t0'] = 0
        draw_person(d, pp, u, S.P)
    arr = np.asarray(im, dtype=np.uint16)
    L = S.L
    fl = 1.0
    if 'flicker' in sc.get('fx', []):
        ph = (u * 7.3) % 5.0
        fl = 0.35 if (ph < 0.18 or 1.1 < ph < 1.22) else 1.0
    out = (arr * L) >> 8
    if fl != 1.0:
        out = (out * int(fl * 256)) >> 8
    if red_pulse > 0 or 'red' in sc.get('fx', []):
        k = red_pulse if red_pulse > 0 else 0.35 + 0.15 * math.sin(u * 3)
        rgb = out.astype(np.int32)
        rgb[..., 0] = rgb[..., 0] + int(70 * k)
        rgb[..., 1] = (rgb[..., 1] * int(256 * (1 - 0.25 * k))) >> 8
        rgb[..., 2] = (rgb[..., 2] * int(256 * (1 - 0.25 * k))) >> 8
        out = rgb
    out = out.astype(np.int16) + grain(fidx)
    img = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), 'RGB')
    # bóng ma vẽ sau lớp sáng: trắng mờ
    for p in ghosts:
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        pp = dict(p); pp['k'] = 'ghost'; pp['t0'] = 0
        draw_person(ImageDraw.Draw(lay), pp, u, S.P)
        a = lay.getchannel('A').point(lambda v: int(v * p.get('alpha', 0.42)))
        glow = a.filter(ImageFilter.GaussianBlur(14))
        img.paste(Image.new('RGB', (W, H), (230, 236, 244)), (0, 0), glow)
        lay.putalpha(a)
        img.paste(lay, (0, 0), lay)
    # máy quay đẩy chậm
    z0, z1 = sc.get('zoom', (1.0, 1.06))
    dur = sc.get('_dur', 8.0)
    z = z0 + (z1 - z0) * min(1.0, u / max(dur, 1.0))
    if 'shake' in sc.get('fx', []):
        z = max(z, 1.03)
    if z > 1.001:
        fx_, fy_ = sc.get('focus', (540, 900))
        cw, ch = W / z, H / z
        x0 = min(max(fx_ - cw / 2, 0), W - cw); y0 = min(max(fy_ - ch / 2, 0), H - ch)
        if 'shake' in sc.get('fx', []):
            x0 = min(max(x0 + 8 * math.sin(u * 37), 0), W - cw); y0 = min(max(y0 + 6 * math.cos(u * 29), 0), H - ch)
        img = img.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))
    return img


# ================================================================ chữ
def wrap(text, f, maxw, d):
    words = text.split()
    lines, cur = [], []
    for w in words:
        test = ' '.join(cur + [w])
        if cur and d.textlength(test, font=f) > maxw:
            lines.append(' '.join(cur)); cur = [w]
        else:
            cur.append(w)
    if cur:
        lines.append(' '.join(cur))
    return lines


_SUB = {}


def subtitle(text):
    if text in _SUB:
        return _SUB[text]
    tmp = ImageDraw.Draw(Image.new('RGB', (8, 8)))
    size = 44
    while True:
        f = FB(size)
        lines = wrap(text, f, SUB_W, tmp)
        if len(lines) <= 7 or size <= 34:
            break
        size -= 4
    lh = int(size * 1.3)
    h = lh * len(lines) + 30
    lay = Image.new('RGBA', (W, h), (0, 0, 0, 0))
    sh = Image.new('L', (W, h), 0)
    d = ImageDraw.Draw(lay); ds = ImageDraw.Draw(sh)
    y = 10
    for ln in lines:
        ds.text((540 + 2, y + 4), ln, font=f, fill=235, anchor='ma')
        d.text((540, y), ln, font=f, fill=(250, 248, 244, 255), anchor='ma', stroke_width=2, stroke_fill=(20, 20, 22, 255))
        y += lh
    sh = sh.filter(ImageFilter.GaussianBlur(4))
    out = Image.new('RGBA', (W, h), (0, 0, 0, 0))
    out.paste(Image.new('RGBA', (W, h), (0, 0, 0, 190)), (0, 0), sh)
    out = Image.alpha_composite(out, lay)
    res = (out, SUB_BOTTOM - y + 4)
    _SUB[text] = res
    return res


def title_card(spec):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    # nền tối phía trên để chữ nổi
    grad = Image.linear_gradient('L').resize((W, 900)).transpose(Image.FLIP_TOP_BOTTOM)
    band = Image.new('RGBA', (W, 900), (8, 8, 10, 0))
    band.putalpha(grad.point(lambda v: int(v * 0.78)))
    lay.alpha_composite(band, (0, 0))
    loai = (spec.get('loai') or 'TRUYỆN KINH DỊ').upper()
    f = FX(40)
    tw = d.textlength(loai, font=f)
    d.rounded_rectangle([540 - tw / 2 - 26, 290, 540 + tw / 2 + 26, 352], radius=8, fill=(150, 22, 26))
    d.text((540, 321), loai, font=f, fill=(250, 240, 230), anchor='mm')
    title = (spec.get('title') or '').upper()
    tmp = ImageDraw.Draw(Image.new('RGB', (8, 8)))
    size = 98
    while True:
        ft = FX(size)
        lines = wrap(title, ft, 900, tmp)
        if len(lines) <= 2 or size <= 64:
            break
        size -= 6
    if len(lines) == 2:   # chia 2 dòng cân (TIẾNG GỌI / TỪ PHÒNG 13)
        ws = title.split()
        best = min(range(1, len(ws)), key=lambda k: max(tmp.textlength(' '.join(ws[:k]), font=ft),
                                                           tmp.textlength(' '.join(ws[k:]), font=ft)))
        lines = [' '.join(ws[:best]), ' '.join(ws[best:])]
    y = 470 - (len(lines) - 2) * 0
    y = 412
    sh = Image.new('L', (W, H), 0)
    dsh = ImageDraw.Draw(sh)
    for ln in lines:
        dsh.text((540 + 3, y + 6), ln, font=ft, fill=255, anchor='ma')
        y += int(size * 1.08)
    sh = sh.filter(ImageFilter.GaussianBlur(5))
    lay.paste(Image.new('RGBA', (W, H), (0, 0, 0, 230)), (0, 0), sh)
    d = ImageDraw.Draw(lay)
    y = 412
    for ln in lines:
        d.text((540, y), ln, font=ft, fill=CREAM + (255,), anchor='ma')
        y += int(size * 1.08)
    part = (spec.get('part') or spec.get('badge') or '').upper()
    y += 16
    if part:
        fp = FX(62)
        pw = d.textlength(part, font=fp)
        d.rounded_rectangle([540 - pw / 2 - 30, y, 540 + pw / 2 + 30, y + 88], radius=14, fill=(244, 236, 222))
        d.text((540, y + 44), part, font=fp, fill=(150, 24, 28), anchor='mm')
        y += 110
    ten = (spec.get('ten') or '').upper()
    if ten:
        d.text((540, y + 18), ten, font=FS(34), fill=(208, 206, 204), anchor='mm')
    return lay


def thumb_card(spec, scene_img):
    th = spec.get('thumb') or {}
    bg = scene_img.resize((W // 8, H // 8)).filter(ImageFilter.GaussianBlur(3)).resize((W, H))
    bg = Image.blend(bg, Image.new('RGB', (W, H), (18, 20, 26)), 0.72)
    d = ImageDraw.Draw(bg)
    # khung cảnh viền đỏ
    fx_, fy_ = th.get('focus_xy', (540, 760))
    crop = scene_img.crop((max(0, fx_ - 540), max(0, fy_ - 280), max(0, fx_ - 540) + 1080, max(0, fy_ - 280) + 560)).resize((996, 516))
    m = Image.new('L', crop.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, crop.size[0] - 1, crop.size[1] - 1], radius=26, fill=255)
    bg.paste(crop, (42, 400), m)
    d.rounded_rectangle([40, 398, 1040, 918], radius=28, outline=(214, 30, 36), width=5)
    lab = 'CHUYỆN ĐÊM'
    f = FX(44)
    tw = d.textlength(lab, font=f)
    d.rounded_rectangle([70, 300, 70 + tw + 56, 386], radius=43, fill=(196, 26, 34))
    d.text((70 + 28 + tw / 2, 343), lab, font=f, fill=(255, 255, 255), anchor='mm')
    text = (th.get('text') or spec.get('title') or '').upper()
    hl = set((th.get('hl') or '').upper().split())
    tmp = ImageDraw.Draw(Image.new('RGB', (8, 8)))
    size = 210
    while True:
        fa = FA(size)
        lines = wrap(text, fa, 960, tmp)
        if len(lines) <= 2 or size <= 120:
            break
        size -= 10
    y = 1080
    for ln in lines:
        words = ln.split()
        widths = [d.textlength(w, font=fa) for w in words]
        sp = d.textlength(' ', font=fa)
        x = 540 - (sum(widths) + sp * (len(words) - 1)) / 2
        for w, wd in zip(words, widths):
            col = (238, 52, 52) if w in hl else (255, 255, 255)
            d.text((x, y), w, font=fa, fill=col, stroke_width=10, stroke_fill=(10, 10, 12))
            x += wd + sp
        y += int(size * 1.08)
    return bg


def end_card(spec, t_in):
    im = Image.new('RGB', (W, H), (8, 8, 9))
    txt = (spec.get('end_text') or 'CÒN TIẾP').upper()
    d = ImageDraw.Draw(im)
    col = (226, 36, 40) if txt != 'HẾT' else (236, 228, 214)
    d.text((540, 950), txt, font=FX(92), fill=col, anchor='mm')
    return im


# ================================================================ dựng
def main():
    dry = os.environ.get('DRY') == '1'
    os.makedirs(OUT, exist_ok=True); os.makedirs(WORK, exist_ok=True)
    spec = load_spec()
    if spec.get('ngang_tu'):
        return build_ngang(spec)
    sents = [clean(x) for x in (spec.get('sents') or spec.get('texts') or [])]
    sents = [s for s in sents]
    spec['sents'] = sents
    n = len(sents)
    if not n:
        sys.exit('spec khong co cau nao')
    scenes = scene_list(spec, n)
    starts, durs, voices, end_at, total = timeline(spec, dry)
    # khoảng của từng cảnh
    segs = []
    for i in range(n):
        if i == 0 or scenes[i] is not scenes[i - 1]:
            segs.append([i, starts[i] - (0 if i == 0 else 0.12), None])
    for k in range(len(segs)):
        segs[k][2] = segs[k + 1][1] if k + 1 < len(segs) else end_at
    objs = {}
    for k, (i, a, b) in enumerate(segs):
        sc = scenes[i]
        sc['_dur'] = b - a
        objs[k] = Scene(sc)
    print(json.dumps({'sentences': n, 'duration': round(total, 2), 'scenes': len(segs),
                      'ten_canh': [scenes[s[0]].get('name') for s in segs]}, ensure_ascii=False), flush=True)
    cover_name = spec.get('cover')
    cover_sc = (spec.get('presets') or {}).get(cover_name) if cover_name else None
    cover = Scene(dict(cover_sc, name=cover_name)) if cover_sc else objs[0]
    tcard = title_card(spec)
    thumb_img = None
    if spec.get('thumb'):
        tsn = (spec['thumb'] or {}).get('scene')
        tsc = (spec.get('presets') or {}).get(tsn) if tsn else None
        tS = Scene(dict(tsc, name=tsn)) if tsc else cover
        thumb_img = thumb_card(spec, render_scene(tS, 2.0, 2.0, 0))
    hook_end = starts[0] + durs[0]
    cliff = spec.get('cliff', (spec.get('end_text') or 'CÒN TIẾP').upper() != 'HẾT')

    def seg_at(t):
        k = 0
        for j, (i, a, b) in enumerate(segs):
            if t >= a:
                k = j
        return k

    def frame(t, fidx=0):
        if t >= end_at:
            return end_card(spec, t - end_at)
        if thumb_img is not None and t < 0.25:
            return thumb_img
        k = seg_at(t)
        i, a, b = segs[k]
        red = 0.0
        if cliff and t > end_at - 15:
            red = 0.25 + 0.25 * max(0.0, math.sin((t - (end_at - 15)) * 2 * math.pi * 1.1)) ** 4
        if t < hook_end + 0.4:
            S = cover; u = t
        else:
            S = objs[k]; u = t - a
        img = render_scene(S, t, u, fidx, red)
        # mờ dần 0,6 s giữa hai cảnh
        if k > 0 and t - a < 0.6 and t >= hook_end + 0.4 + 0.6:
            pi_, pa, pb = segs[k - 1]
            prev = render_scene(objs[k - 1], t, t - pa, fidx, red)
            img = Image.blend(prev, img, ease((t - a) / 0.6))
        if t < hook_end + 0.4:
            al = 1.0 if t < hook_end else 1 - (t - hook_end) / 0.4
            lay = tcard if al >= 1 else Image.fromarray(
                (np.asarray(tcard) * np.array([1, 1, 1, al])).astype(np.uint8), 'RGBA')
            img = img.convert('RGBA'); img.alpha_composite(lay); img = img.convert('RGB')
            if al < 1:
                nxt = render_scene(objs[k], t, t - a, fidx, red)
                img = Image.blend(nxt, img, max(0.0, al))
        # phụ đề: đoạn đang đọc (ra trước 0,12 s), giữ tới đoạn sau
        j = 0
        for q in range(n):
            if t >= starts[q] - (0 if q == 0 else 0.12):
                j = q
        sub, y = subtitle(sents[j])
        img.paste(sub, (0, y), sub)
        return img

    at = os.environ.get('FRAMES_AT')
    if dry or at:
        pts = [float(x) for x in (at or '0.01,1,6,15,30').split(',')]
        for p in pts:
            frame(min(p, total - 0.05), int(p * FPS)).save(os.path.join(OUT, f'at_{p:g}.png'))
        if dry:
            return
    wav = os.path.join(WORK, 'mix.wav')
    build_audio(spec, scenes, starts, durs, voices, end_at, total, wav)
    nfr = int(total * FPS)
    dst = os.path.join(OUT, 'out.mp4')
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', os.environ.get('X264_PRESET', 'veryfast'),
           '-b:v', '2600k', '-maxrate', '3000k', '-bufsize', '6000k', '-pix_fmt', 'yuv420p',
           '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', dst]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    qc_at = sorted(set([0, int(1.5 * FPS)] + [int(nfr * k / 12) for k in range(2, 12)] + [nfr - 30]))
    qc = []
    for f in range(nfr):
        im = frame(f / FPS, f)
        p.stdin.write(im.tobytes())
        if f in qc_at:
            qc.append(im.resize((270, 480)))
        if f % 600 == 0:
            print(f'frame {f}/{nfr}', flush=True)
    p.stdin.close()
    if p.wait() != 0:
        sys.exit('ffmpeg loi')
    sheet = Image.new('RGB', (270 * 7, 480 * 2))
    for k, q in enumerate(qc[:14]):
        sheet.paste(q, ((k % 7) * 270, (k // 7) * 480))
    sheet.save(os.path.join(OUT, 'qc.jpg'), quality=85)
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', dst, '-af', 'silencedetect=n=-45dB:d=2', '-f', 'null', '-'],
                       capture_output=True, text=True)
    sil = len(re.findall(r'silence_start', r.stderr))
    print(json.dumps({'ok': True, 'duration': round(total, 2), 'silences_2s': sil,
                      'mb': round(os.path.getsize(dst) / 1e6, 1)}), flush=True)


# ================================================================ bản ngang 16:9
def build_ngang(spec):
    parts = spec['ngang_tu']
    files = []
    for k, pt in enumerate(parts):
        src = fetch(pt['url'], os.path.join(WORK, f'p{k}.mp4'))
        dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src],
                                   capture_output=True, text=True).stdout.strip())
        a = float(pt.get('cat_dau', 0)); b = dur - float(pt.get('cat_cuoi', 0))
        out = os.path.join(WORK, f'n{k}.mp4')
        fc = ('[0:v]trim=start=%.3f:end=%.3f,setpts=PTS-STARTPTS,split[a][b];'
              '[a]scale=1920:-2,crop=1920:1080,boxblur=24:2,eq=brightness=-0.12[bg];'
              '[b]scale=-2:1080[fg];[bg][fg]overlay=(W-w)/2:0,fps=30,format=yuv420p[v];'
              '[0:a]atrim=start=%.3f:end=%.3f,asetpts=PTS-STARTPTS[au]') % (a, b, a, b)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-filter_complex', fc, '-map', '[v]', '-map', '[au]',
                        '-c:v', 'libx264', '-preset', 'veryfast', '-b:v', '3500k', '-maxrate', '4000k', '-bufsize', '8000k',
                        '-c:a', 'aac', '-b:a', '160k', '-ar', '44100', out], check=True)
        files.append(out)
    lst = os.path.join(WORK, 'list.txt')
    with open(lst, 'w') as f:
        for x in files:
            f.write(f"file '{os.path.abspath(x)}'\n")
    dst = os.path.join(OUT, 'out.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy',
                    '-movflags', '+faststart', dst], check=True)
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', dst],
                               capture_output=True, text=True).stdout.strip())
    ims = []
    for k in range(12):
        p = os.path.join(WORK, f'q{k}.png')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(dur * k / 12 + 0.05), '-i', dst, '-frames:v', '1',
                        '-vf', 'scale=320:180', p], check=True)
        ims.append(Image.open(p))
    sheet = Image.new('RGB', (320 * 4, 180 * 3))
    for k, q in enumerate(ims):
        sheet.paste(q, ((k % 4) * 320, (k // 4) * 180))
    sheet.save(os.path.join(OUT, 'qc.jpg'), quality=85)
    print(json.dumps({'ok': True, 'duration': round(dur, 2), 'ngang': True,
                      'mb': round(os.path.getsize(dst) / 1e6, 1)}), flush=True)


if __name__ == '__main__':
    main()
