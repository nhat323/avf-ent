#!/usr/bin/env python3
"""Mỗi Ngày Một Bước – dạng "đèn rọi, người biểu tượng" (viết lại 05/12/2026).

Spec (JSON): {texts, sents, voice_urls, pauses, hook, hook_sub, leads, poses, end_title?, end_sub?}
  - sents: chữ hiện trên hình (mỗi câu 1 phần tử). texts: chữ đọc (dự phòng khi thiếu sents).
  - voice_urls: mỗi câu 1 file mp3. pauses: giây nghỉ SAU mỗi câu.
  - leads: số chữ đầu mỗi câu in hoa màu cam.
  - poses: [[chỉ số câu | cụm chữ đầu câu, "dạng"], ...]
Dùng:  SPEC_JSON=<đường dẫn hoặc chuỗi JSON> python3 editor/mnmb2.py  → out/out.mp4, out/qc.jpg
Soát khung không cần giọng: DRY=1 FRAMES_AT="0.3,9,20" … → out/at_*.png
"""
import json, math, os, re, subprocess, sys, urllib.request
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, 'fonts', 'Lora.ttf')
OUT = os.environ.get('OUT_DIR', 'out')
WORK = os.environ.get('WORK_DIR', 'work')
FLOOR = 1430
TEXT_CY = int(0.382 * H)          # tâm khối chữ (tỷ lệ vàng)
CREAM = (226, 218, 204)
PROP = (128, 122, 115)
PROP_D = (92, 88, 83)
ORANGE = (247, 148, 40)
ORANGE_D = (120, 58, 8)
WHITE = (242, 238, 230)
DIM = (112, 107, 100)
NOW = (255, 226, 150)
MAXW_L = 640   # bề ngang cụm cam (theo mẫu đã duyệt)
MAXW_R = 730   # bề ngang chữ trắng


def font(size, weight='Bold'):
    f = ImageFont.truetype(FONT, size)
    try:
        f.set_variation_by_name(weight)
    except Exception:
        pass
    return f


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
    sents = spec.get('sents') or spec.get('texts') or []
    sents = [re.sub(r'\[ngh[iỉ][^\]]*\]', '', str(x)).strip() for x in sents]
    spec['sents'] = sents
    n = len(sents)
    if not n:
        sys.exit('spec khong co cau nao')
    leads = list(spec.get('leads') or [])
    spec['leads'] = [int(leads[i]) if i < len(leads) else 3 for i in range(n)]
    pauses = list(spec.get('pauses') or [])
    spec['pauses'] = [float(pauses[i]) if i < len(pauses) else 0.35 for i in range(n)]
    return spec


def pose_list(spec):
    n = len(spec['sents'])
    marks = []
    for item in spec.get('poses') or []:
        try:
            key, name = item[0], str(item[1])
        except Exception:
            continue
        idx = None
        if isinstance(key, (int, float)):
            idx = int(key)
        else:
            k = str(key).strip().lower()
            for i, s in enumerate(spec['sents']):
                if s.lower().startswith(k) or k in s.lower()[:max(len(k) + 4, 12)]:
                    idx = i
                    break
        if idx is not None and 0 <= idx < n:
            marks.append((idx, name))
    marks.sort()
    out = []
    for i in range(n):
        cur = 'dung'
        for idx, name in marks:
            if idx <= i:
                cur = name
        out.append(cur)
    return out


# ---------------------------------------------------------------- audio
def fetch(url, path):
    if os.path.exists(path) and os.path.getsize(path) > 0:
        return path
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req, timeout=120) as r, open(path, 'wb') as f:
        f.write(r.read())
    return path


def decode(path, sr=44100):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ac', '1', '-ar', str(sr), '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()


def timeline(spec, dry):
    """Trả về (starts, durs, voices, total). Câu 0 bắt đầu sau tiếng dum 0.45 s."""
    n = len(spec['sents'])
    urls = spec.get('voice_urls') or []
    voices, durs = [], []
    for i in range(n):
        if dry or i >= len(urls) or not urls[i]:
            words = len(spec['sents'][i].split())
            durs.append(max(1.2, words * 0.27))
            voices.append(None)
            continue
        p = fetch(urls[i], os.path.join(WORK, f'v{i:02d}.mp3'))
        a = decode(p)
        voices.append(a)
        durs.append(len(a) / 44100)
    starts, t = [], 0.45
    for i in range(n):
        starts.append(t)
        t += durs[i] + max(0.15, spec['pauses'][i])
    end_at = t + 0.25
    total = end_at + 2.8
    return starts, durs, voices, end_at, total


def build_audio(starts, durs, voices, total, path, sr=44100):
    N = int(total * sr) + sr
    voice = np.zeros(N, np.float32)
    act = np.zeros(N, np.float32)
    for st, d, a in zip(starts, durs, voices):
        i0 = int(st * sr)
        if a is not None:
            seg = a[: N - i0]
            voice[i0:i0 + len(seg)] += seg
        act[i0:i0 + int(d * sr)] = 1.0
    t = np.arange(N) / sr
    # pad trầm (La thứ) có nhịp thở chậm
    pad = np.zeros(N, np.float32)
    for f, g in ((55.0, 0.5), (110.0, 0.35), (164.81, 0.22), (220.0, 0.12), (261.63, 0.08)):
        pad += g * np.sin(2 * np.pi * f * t + f) * (0.75 + 0.25 * np.sin(2 * np.pi * 0.07 * t + f))
    pad *= np.minimum(1.0, t / 2.5)
    # vài nốt piano nhẹ
    notes = [440.0, 523.25, 659.25, 587.33, 493.88, 392.0, 523.25, 440.0]
    pno = np.zeros(N, np.float32)
    k, tn = 0, 1.6
    while tn < total - 1.0:
        f = notes[k % len(notes)]
        i0 = int(tn * sr)
        L = min(int(3.2 * sr), N - i0)
        tt = np.arange(L) / sr
        env = np.exp(-tt * 1.6) * np.minimum(1, tt / 0.005)
        tone = (np.sin(2 * np.pi * f * tt) + 0.35 * np.sin(4 * np.pi * f * tt) + 0.12 * np.sin(6 * np.pi * f * tt)) * env
        pno[i0:i0 + L] += 0.16 * tone.astype(np.float32)
        tn += 3.6 if k % 3 != 2 else 4.8
        k += 1
    # tiếng "dum" mở đầu
    L = int(1.4 * sr)
    tt = np.arange(L) / sr
    dum = (np.sin(2 * np.pi * (48 + 30 * np.exp(-tt * 9)) * tt) * np.exp(-tt * 3.2)).astype(np.float32)
    music = 0.11 * pad + pno
    music[:L] += 0.55 * dum
    # nén nhạc khi có giọng (mượt 0.25 s)
    k_len = int(0.25 * sr)
    kern = np.ones(k_len, np.float32) / k_len
    sm = np.convolve(act, kern, mode='same')
    duck = 1.0 - 0.6 * np.clip(sm, 0, 1)
    fade = np.clip((total - t) / 1.5, 0, 1)
    mix = (voice * 1.0 + music * duck) * np.minimum(1, fade + (t < total - 1.5))
    peak = float(np.max(np.abs(mix))) or 1.0
    mix = (mix / peak * 0.89).astype(np.float32)
    mix = mix[: int(total * sr)]
    stereo = np.stack([mix, mix], 1)
    pcm = (np.clip(stereo, -1, 1) * 32767).astype('<i2').tobytes()
    import wave
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes(pcm)


# ---------------------------------------------------------------- nền
def make_background():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    base = np.zeros((H, W, 3), np.float32)
    base[:] = (14, 13, 12)
    # chùm sáng từ đèn xuống sàn
    y0 = 175.0
    half = 30 + np.clip(yy - y0, 0, None) * 0.36
    dx = np.abs(xx - 540) / half
    along = np.clip((yy - y0) / (FLOOR - y0), 0, 1.2)
    beam = np.exp(-dx ** 2 * 1.9) * (yy > y0) * (0.92 - 0.55 * along) * (yy < FLOOR + 90)
    beam *= np.clip(1.0 - (yy - FLOOR) / 90.0, 0, 1)
    beam = np.clip(beam, 0, None)
    # quầng đèn
    glow = np.exp(-(((xx - 540) / 70) ** 2 + ((yy - 205) / 95) ** 2))
    # vũng sáng trên sàn
    pool = np.exp(-(((xx - 540) / 470) ** 2 + ((yy - FLOOR) / 55) ** 2))
    floor_band = (yy > FLOOR - 60) * np.exp(-((yy - FLOOR) / 140) ** 2) * np.exp(-((xx - 540) / 650) ** 2)
    light = beam * 0.55 + glow * 0.9 + pool * 0.45 + floor_band * 0.12
    warm = np.array([255, 244, 224], np.float32)
    img = base + light[..., None] * warm * 0.62
    # sàn tối hơn một chút bên dưới
    img *= np.where(yy > FLOOR + 40, 0.82, 1.0)[..., None]
    # vignette
    v = ((xx - 540) / 720) ** 2 + ((yy - 900) / 1250) ** 2
    img *= np.clip(1.15 - 0.75 * v, 0.25, 1)[..., None]
    img = np.clip(img, 0, 255).astype(np.uint8)
    im = Image.fromarray(img, 'RGB')
    d = ImageDraw.Draw(im)
    d.line([(540, 0), (540, 118)], fill=(70, 68, 66), width=4)
    d.rounded_rectangle([514, 116, 566, 152], radius=6, fill=(38, 36, 35))
    d.ellipse([518, 138, 562, 162], fill=(255, 246, 225))
    halo = Image.new('L', (W, H), 0)
    ImageDraw.Draw(halo).ellipse([500, 130, 580, 240], fill=170)
    halo = halo.filter(ImageFilter.GaussianBlur(28))
    im = Image.composite(Image.new('RGB', (W, H), (255, 246, 228)), im, halo)
    return im


# ---------------------------------------------------------------- người biểu tượng
def lerp(a, b, k):
    return (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)


def limb(d, a, b, w, col=CREAM):
    d.line([a, b], fill=col, width=w)
    r = w / 2
    for p in (a, b):
        d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=col)


def draw_body(d, J):
    """J: head, neck, hip, elb_l, hand_l, elb_r, hand_r, knee_l, foot_l, knee_r, foot_r (+ hr: bán kính đầu)."""
    # chân sau, tay sau
    limb(d, J['hip'], J['knee_r'], 44); limb(d, J['knee_r'], J['foot_r'], 40)
    limb(d, J['neck'], J['elb_r'], 32); limb(d, J['elb_r'], J['hand_r'], 30)
    fr = J['foot_r']; d.ellipse([fr[0] - 30, fr[1] - 12, fr[0] + 30, fr[1] + 14], fill=CREAM)
    # thân
    limb(d, J['neck'], J['hip'], 64)
    # chân trước, tay trước
    limb(d, J['hip'], J['knee_l'], 44); limb(d, J['knee_l'], J['foot_l'], 40)
    fl = J['foot_l']; d.ellipse([fl[0] - 30, fl[1] - 12, fl[0] + 30, fl[1] + 14], fill=CREAM)
    limb(d, J['neck'], J['elb_l'], 32); limb(d, J['elb_l'], J['hand_l'], 30)
    for k in ('hand_l', 'hand_r'):
        h = J[k]; d.ellipse([h[0] - 19, h[1] - 19, h[0] + 19, h[1] + 19], fill=CREAM)
    hr = J.get('hr', 42)
    hx, hy = J['head']
    d.ellipse([hx - hr, hy - hr, hx + hr, hy + hr], fill=CREAM)


def standing(u, x=540, sway=1.0):
    b = 3 * math.sin(u * 2.1) * sway
    return dict(head=(x, 1005 + b), neck=(x, 1078 + b), hip=(x, 1222 + b * 0.5),
                elb_l=(x - 42, 1150 + b), hand_l=(x - 52, 1225 + b), elb_r=(x + 42, 1150 + b), hand_r=(x + 52, 1225 + b),
                knee_l=(x - 16, 1322), foot_l=(x - 34, 1418), knee_r=(x + 16, 1322), foot_r=(x + 34, 1418))


def walking(u, x=540):
    ph = u * 2 * math.pi * 0.85
    s = math.sin(ph)
    bob = 6 * abs(math.cos(ph))
    hip = (x, 1222 - bob)
    def leg(sg):
        a = 0.42 * sg
        knee = (hip[0] + 102 * math.sin(a), hip[1] + 102 * math.cos(a))
        a2 = a - 0.30 * max(0, -sg) - 0.08
        foot = (knee[0] + 96 * math.sin(a2), knee[1] + 96 * math.cos(a2))
        foot = (foot[0], min(foot[1], 1418))
        return knee, foot
    kl, fl = leg(s); kr, fr = leg(-s)
    neck = (x + 8, 1078 - bob)
    def arm(sg):
        a = -0.45 * sg
        e = (neck[0] + 72 * math.sin(a), neck[1] + 72 * math.cos(a))
        h = (e[0] + 70 * math.sin(a + 0.25), e[1] + 70 * math.cos(a + 0.25))
        return e, h
    el, hl = arm(s); er, hr_ = arm(-s)
    return dict(head=(x + 14, 1005 - bob), neck=neck, hip=hip, elb_l=el, hand_l=hl, elb_r=er, hand_r=hr_,
                knee_l=kl, foot_l=fl, knee_r=kr, foot_r=fr)


def sitting_box(u):
    r = 4 * math.sin(u * 1.4)
    return dict(head=(598, 1188 + r), hr=40, neck=(572, 1222 + r), hip=(522, 1330),
                elb_l=(604, 1318 + r * 0.5), hand_l=(606, 1228 + r), elb_r=(592, 1312 + r * 0.5), hand_r=(590, 1226 + r),
                knee_l=(612, 1338), foot_l=(604, 1420), knee_r=(598, 1336), foot_r=(590, 1420))


def box(d):
    d.rectangle([470, 1336, 556, 1430], fill=PROP)
    d.rectangle([470, 1336, 556, 1346], fill=(150, 144, 136))


def desk(d, lamp=True, paper=False):
    d.rectangle([650, 1212, 872, 1228], fill=PROP)
    d.rectangle([660, 1228, 676, 1430], fill=PROP)
    d.rectangle([830, 1228, 846, 1430], fill=PROP)
    if lamp:
        d.rectangle([780, 1200, 830, 1212], fill=PROP)
        d.line([(805, 1200), (790, 1120)], fill=PROP, width=10)
        d.polygon([(735, 1118), (790, 1084), (810, 1118)], fill=PROP)
        warm = Image.new('L', (1, 1))
    if paper:
        d.polygon([(690, 1206), (770, 1206), (776, 1211), (684, 1211)], fill=(205, 200, 190))


def chair(d):
    d.rectangle([446, 1120, 464, 1430], fill=PROP)
    d.rectangle([446, 1292, 572, 1306], fill=PROP)
    d.rectangle([556, 1306, 570, 1430], fill=PROP)


def slumped(u):
    b = 3 * math.sin(u * 1.2)
    return dict(head=(712, 1168 + b), hr=44, neck=(650, 1196 + b), hip=(522, 1284),
                elb_l=(738, 1200 + b), hand_l=(788, 1196 + b), elb_r=(700, 1206), hand_r=(752, 1204),
                knee_l=(616, 1290), foot_l=(616, 1420), knee_r=(604, 1290), foot_r=(600, 1420))


def writing(u):
    w = 6 * math.sin(u * 9)
    b = 2 * math.sin(u * 1.6)
    return dict(head=(582, 1112 + b), hr=42, neck=(560, 1170 + b), hip=(522, 1284),
                elb_l=(612, 1236), hand_l=(700 + w, 1202), elb_r=(598, 1240), hand_r=(676, 1206),
                knee_l=(616, 1290), foot_l=(616, 1420), knee_r=(604, 1290), foot_r=(600, 1420))


def bed(d, clock=False):
    d.rectangle([300, 1318, 770, 1346], fill=PROP)
    d.rectangle([300, 1346, 316, 1430], fill=PROP)
    d.rectangle([754, 1346, 770, 1430], fill=PROP)
    d.rectangle([296, 1250, 314, 1346], fill=PROP)
    d.rounded_rectangle([322, 1284, 400, 1318], radius=14, fill=(160, 154, 146))
    if clock:
        d.rectangle([808, 1330, 900, 1430], fill=PROP_D)
        d.ellipse([826, 1282, 882, 1336], fill=PROP)
        d.ellipse([836, 1292, 872, 1326], fill=(40, 38, 36))


def lying(u, reach=0.0):
    b = 3 * math.sin(u * 1.0)
    J = dict(head=(370, 1272), hr=40, neck=(424, 1290 + b * 0.3), hip=(584, 1296 + b * 0.3),
             elb_l=(470, 1302), hand_l=(530, 1304), elb_r=(468, 1300), hand_r=(526, 1300),
             knee_l=(668, 1292), foot_l=(752, 1296), knee_r=(664, 1300), foot_r=(748, 1302))
    if reach > 0:
        J['elb_l'] = lerp((470, 1302), (560, 1240), reach)
        J['hand_l'] = lerp((530, 1304), (842, 1284), reach)
    return J


def lifting(u):
    J = standing(0.0, sway=0)
    cyc = (u % 2.2) / 2.2
    k = 0.5 - 0.5 * math.cos(cyc * 2 * math.pi)       # 0 ngực → 1 qua đầu
    hy = 1130 - 200 * k
    ey = 1150 - 120 * k
    J['elb_l'] = (480, ey); J['hand_l'] = (470, hy)
    J['elb_r'] = (600, ey); J['hand_r'] = (610, hy)
    J['knee_l'] = (512, 1322); J['foot_l'] = (488, 1418)
    J['knee_r'] = (568, 1322); J['foot_r'] = (592, 1418)
    return J, hy


def barbell(d, hy):
    d.rectangle([380, hy - 6, 700, hy + 6], fill=PROP)
    for x in (392, 668):
        d.rounded_rectangle([x, hy - 44, x + 22, hy + 44], radius=6, fill=PROP_D)
    for x in (418, 644):
        d.rounded_rectangle([x, hy - 32, x + 16, hy + 32], radius=5, fill=PROP)


def floor_dashes(d, u):
    off = (u * 160) % 120
    for i in range(-1, 11):
        x = i * 120 - off
        d.rectangle([x, 1426, x + 58, 1432], fill=(70, 67, 63))


def draw_pose(im, name, u):
    d = ImageDraw.Draw(im)
    if name == 'di':
        floor_dashes(d, u); draw_body(d, walking(u))
    elif name == 'ngoi':
        box(d); draw_body(d, sitting_box(u))
    elif name == 'dungday':
        k = min(1.0, max(0.0, (u - 0.6) / 1.6))
        k = k * k * (3 - 2 * k)
        A, B = sitting_box(u), standing(u)
        if k < 1:
            box(d)
        J = {key: lerp(A[key], B[key], k) for key in B}
        J['hr'] = 42
        draw_body(d, J)
    elif name == 'guc':
        chair(d); desk(d); draw_body(d, slumped(u))
    elif name == 'viet':
        chair(d); desk(d, paper=True); draw_body(d, writing(u))
    elif name == 'ngu':
        bed(d); draw_body(d, lying(u))
    elif name == 'bat':
        bed(d, clock=True)
        cyc = (u % 3.0) / 3.0
        reach = math.sin(min(1, cyc * 1.6) * math.pi) if cyc < 0.62 else 0
        draw_body(d, lying(u, reach))
    elif name == 'ta':
        J, hy = lifting(u)
        draw_body(d, J); barbell(d, hy)
    else:  # dung
        draw_body(d, standing(u))


# ---------------------------------------------------------------- chữ
def wrap(words, f, maxw, d):
    lines, cur = [], []
    for w in words:
        test = ' '.join(cur + [w])
        if cur and d.textlength(test, font=f) > maxw:
            lines.append(cur); cur = [w]
        else:
            cur.append(w)
    if cur:
        lines.append(cur)
    return lines


class TextBlock:
    """Bố cục 1 câu: phần cam (in hoa) + phần trắng karaoke."""

    def __init__(self, lead_text, rest_text, lead_size=76, rest_size=56, rest_state='karaoke'):
        tmp = ImageDraw.Draw(Image.new('RGB', (10, 10)))
        # cụm cam dài (hook) tự thu nhỏ để tối đa 3 dòng
        while True:
            self.fl = font(lead_size, 'Bold')
            self.lead_lines = wrap(lead_text.upper().split(), self.fl, MAXW_L if len(lead_text) < 30 else 860, tmp) if lead_text else []
            if len(self.lead_lines) <= (3 if lead_size >= 70 else 4) or lead_size <= 58:
                break
            lead_size -= 6
        self.fr = font(rest_size, 'SemiBold')
        self.rest_words = rest_text.split()
        self.rest_lines = wrap(self.rest_words, self.fr, MAXW_R, tmp) if rest_text else []
        self.lh_l = int(lead_size * 1.18)
        self.lh_r = int(rest_size * 1.32)
        gap = 14 if (self.lead_lines and self.rest_lines) else 0
        self.h = len(self.lead_lines) * self.lh_l + gap + len(self.rest_lines) * self.lh_r
        self.top = TEXT_CY - self.h // 2
        self.top = min(self.top, 935 - self.h)   # không chạm đầu người (đỉnh đầu ~960)
        self.top = max(self.top, 330)
        self.gap = gap
        self.cache = {}
        self.state = rest_state

    def render(self, cur):
        """cur: chỉ số chữ trắng đang đọc (-1 chưa tới, len = đọc xong)."""
        if self.state != 'karaoke':
            cur = 10 ** 6
        key = min(cur, len(self.rest_words))
        if key in self.cache:
            return self.cache[key]
        pad = 40
        bh = self.h + 2 * pad
        lay = Image.new('RGBA', (W, bh), (0, 0, 0, 0))
        sh = Image.new('L', (W, bh), 0)
        glow = Image.new('L', (W, bh), 0)
        d = ImageDraw.Draw(lay); ds = ImageDraw.Draw(sh); dg = ImageDraw.Draw(glow)
        y = pad
        for ln in self.lead_lines:
            s = ' '.join(ln)
            tw = d.textlength(s, font=self.fl)
            x = (W - tw) / 2
            ds.text((x + 3, y + 5), s, font=self.fl, fill=255)
            d.text((x, y + 4), s, font=self.fl, fill=ORANGE_D + (255,))
            d.text((x, y), s, font=self.fl, fill=ORANGE + (255,))
            y += self.lh_l
        y += self.gap
        idx = 0
        sp = d.textlength(' ', font=self.fr)
        for ln in self.rest_lines:
            tw = d.textlength(' '.join(ln), font=self.fr)
            x = (W - tw) / 2
            for w in ln:
                if idx < key:
                    col = WHITE
                elif idx == key:
                    col = NOW
                    dg.text((x, y), w, font=self.fr, fill=200)
                else:
                    col = DIM
                if idx <= key:
                    ds.text((x + 2, y + 4), w, font=self.fr, fill=230)
                d.text((x, y), w, font=self.fr, fill=col + (255,))
                x += d.textlength(w, font=self.fr) + sp
                idx += 1
            y += self.lh_r
        sh = sh.filter(ImageFilter.GaussianBlur(5))
        glow = glow.filter(ImageFilter.GaussianBlur(10))
        out = Image.new('RGBA', (W, bh), (0, 0, 0, 0))
        out.paste(Image.new('RGBA', (W, bh), (0, 0, 0, 215)), (0, 0), sh)
        out.paste(Image.new('RGBA', (W, bh), (255, 210, 120, 120)), (0, 0), glow)
        out = Image.alpha_composite(out, lay)
        res = (out, self.top - pad)
        self.cache[key] = res
        return res


def split_lead(sent, n):
    words = sent.split()
    n = max(0, min(n, len(words)))
    return ' '.join(words[:n]), ' '.join(words[n:])


def word_times(sent, lead_n, start, dur):
    """Mốc bắt đầu từng chữ TRẮNG (ước theo độ dài chữ)."""
    words = sent.split()
    wts = [len(w) + 2 for w in words]
    tot = float(sum(wts)) or 1.0
    acc, times = 0.0, []
    for i, w in enumerate(wts):
        if i >= lead_n:
            times.append(start + dur * 0.96 * acc / tot)
        acc += w
    return times


# ---------------------------------------------------------------- dựng
def main():
    dry = os.environ.get('DRY') == '1'
    os.makedirs(OUT, exist_ok=True); os.makedirs(WORK, exist_ok=True)
    spec = load_spec()
    sents, leads = spec['sents'], spec['leads']
    n = len(sents)
    poses = pose_list(spec)
    starts, durs, voices, end_at, total = timeline(spec, dry)
    print(json.dumps({'sentences': n, 'duration': round(total, 2), 'poses': poses}, ensure_ascii=False))

    hook = (spec.get('hook') or '').strip()
    hook_sub = (spec.get('hook_sub') or '').strip()
    blocks = []
    for i, s in enumerate(sents):
        if i == 0 and hook:
            b = TextBlock(hook, hook_sub, 72, 56, rest_state='full')
        else:
            a, r = split_lead(s, leads[i])
            b = TextBlock(a, r)
        blocks.append(b)
    wt = [word_times(s, 0 if (i == 0 and hook) else leads[i], starts[i], durs[i]) for i, s in enumerate(sents)]
    endb = TextBlock(spec.get('end_title') or 'Mỗi ngày một bước', spec.get('end_sub') or 'Theo dõi để mai bước tiếp',
                     76, 46, rest_state='full')

    # đoạn dạng: mỗi lần đổi dạng thì đồng hồ dạng chạy lại
    seg_start = {}
    for i in range(n):
        if i == 0 or poses[i] != poses[i - 1]:
            seg_start[i] = starts[i] if i else 0.0

    bg = make_background()

    def frame(t):
        # câu đang hiện
        i = 0
        for k in range(n):
            if t >= starts[k] - (0.0 if k == 0 else 0.12):
                i = k
        im = bg.copy()
        if t >= end_at:
            pose, u = 'dung', t - end_at
        else:
            pose = poses[i]
            j = i
            while j > 0 and poses[j - 1] == pose:
                j -= 1
            u = t - (starts[j] if j else 0.0)
        draw_pose(im, pose, u)
        if t >= end_at:
            lay, y = endb.render(10 ** 6)
            a = min(1.0, (t - end_at) / 0.35)
        else:
            b = blocks[i]
            times = wt[i]
            cur = sum(1 for x in times if t >= x) - 1
            if t >= starts[i] + durs[i]:
                cur = len(times)
            lay, y = b.render(max(cur, 0) if t >= starts[i] else -1)
            a = 1.0 if (i == 0 or t >= starts[i]) else max(0.0, 1 - (starts[i] - t) / 0.12)
        if a < 1:
            lay = lay.copy(); lay.putalpha(lay.getchannel('A').point(lambda v: int(v * a)))
        im.paste(lay, (0, y), lay)
        return im

    at = os.environ.get('FRAMES_AT')
    if dry or at:
        pts = [float(x) for x in (at or '0.3,5,10,20,30,40').split(',')]
        for p in pts:
            frame(min(p, total - 0.05)).save(os.path.join(OUT, f'at_{p:g}.png'))
        if dry:
            return

    wav = os.path.join(WORK, 'mix.wav')
    build_audio(starts, durs, voices, total, wav)
    nfr = int(total * FPS)
    dst = os.path.join(OUT, 'out.mp4')
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', os.environ.get('X264_PRESET', 'veryfast'),
           '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', dst]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    qc_at = [int(nfr * k / 12) for k in range(12)]
    qc = []
    for f in range(nfr):
        im = frame(f / FPS)
        p.stdin.write(im.tobytes())
        if f in qc_at:
            qc.append(im.resize((270, 480)))
        if f % 300 == 0:
            print(f'frame {f}/{nfr}', flush=True)
    p.stdin.close()
    if p.wait() != 0:
        sys.exit('ffmpeg loi')
    sheet = Image.new('RGB', (270 * 6, 480 * 2))
    for k, q in enumerate(qc):
        sheet.paste(q, ((k % 6) * 270, (k // 6) * 480))
    sheet.save(os.path.join(OUT, 'qc.jpg'), quality=85)
    print(json.dumps({'ok': True, 'duration': round(total, 2), 'file': dst}))


if __name__ == '__main__':
    main()
