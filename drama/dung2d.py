# Máy dựng DRAMA 2D vẽ bằng code (series "Sau giờ tan ca").
# Chạy trên GitHub Actions qua editor/ksc_svg.py (style 'drama2d'): SPEC_JSON {style, tap, base}
#   base = gốc kho chứa giọng (…/avf-media/), giọng ở viego/tts/<tag>-<id>_0.mp3
# Chạy thử trên máy: PREVIEW=1 FRAMES="12.5,40" python3 dung2d.py  (độ dài giọng ước lượng)
import importlib, json, math, os, random, subprocess, sys, traceback, wave
from multiprocessing import Pool
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, 'kenh', 'drama'))
sys.path.insert(0, os.path.join(ROOT, 'editor'))
from nv import character, INK, CAST  # noqa
from canh import BG  # noqa
from canh2 import BG2  # noqa
BG.update(BG2)
from canh3 import BG3  # noqa
BG.update(BG3)
from canh4 import BG4  # noqa
BG.update(BG4)
import dienthoai as DT  # noqa

W, H, FPS, SR = 1080, 1920, 30, 48000
OUT = os.environ.get('OUT_DIR', 'out')
COLOR = {'MINH': '#3f8cff', 'LAN': '#ff7aa8', 'HUONG': '#ff5a4f', 'THAO': '#ffa62b', 'KE': '#9aa0ab', 'CON': '#7ed957',
         'MAI': '#2ec4b6', 'TUAN': '#8e7cc3', 'NV1': '#7f8c8d', 'NV2': '#b0a4c8', 'LA': '#555b66', 'BAN': '#7fb069',
         'KHAI': '#d4a017', 'NGOC': '#2e9bd6', 'VY': '#e0457b', 'HUNG': '#c0392b', 'DAT': '#3d5a99'}
NAME = {'MINH': 'MINH', 'LAN': 'LAN', 'HUONG': 'HƯƠNG', 'THAO': 'THẢO', 'KE': '', 'CON': 'BI',
        'MAI': 'MAI', 'TUAN': 'GĐ TUẤN', 'NV1': 'NHÂN VIÊN 1', 'NV2': 'NHÂN VIÊN 2', 'LA': 'NGƯỜI LẠ', 'BAN': 'BẠN HƯƠNG',
        'KHAI': 'KHẢI', 'NGOC': 'NGỌC', 'VY': 'VY', 'HUNG': 'TP. HÙNG', 'DAT': 'TRỢ LÝ ĐẠT'}
W88 = 'https://201-79-111-84.sslip.io/webhook/viego-tts-vbee-q8n2'
POSE = {
    'idle': dict(ra1=8, ra2=4, la1=-6, la2=-2), 'phone': dict(ra1=35, ra2=150), 'type': dict(ra1=55, ra2=92),
    'desk': dict(ra1=50, ra2=80), 'reach': dict(ra1=80, ra2=86), 'chest': dict(ra1=20, ra2=170),
    'wipe': dict(ra1=42, ra2=200), 'pat': dict(ra1=100, ra2=104), 'hold': dict(ra1=58, ra2=120),
    'show': dict(ra1=72, ra2=96), 'grab': dict(ra1=82, ra2=78), 'lap': dict(ra1=28, ra2=72),
    'cup': dict(ra1=68, ra2=92), 'hips': dict(ra1=-20, ra2=40, la1=20, la2=-40), 'hug': dict(ra1=30, ra2=110, la1=30, la2=110),
}
NUM = ('x', 'y', 'head_rot', 'lean', 'look', 'tears', 'pale', 'alpha', 'H', 'wet', 'stain')


def ease(u):
    u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)


def lerp(a, b, u):
    return a + (b - a) * u


# ------------------------------------------------------------------ dòng thời gian
def build_timeline(shots, durs):
    t, out = 0.0, []
    for s in shots:
        if s.get('line'):
            d = s.get('pre', 0.35) + durs[s['line']] + s.get('post', 0.45)
        else:
            d = s.get('dur', 2.0)
        out.append((t, d)); t += d
    return out, t


def pose_of(p):
    if isinstance(p, str):
        return dict(POSE['idle'], **POSE[p])
    return dict(POSE['idle'], **(p or {}))


def cast_state(shot, u, d):
    st = {}
    for name, base in shot.get('cast', {}).items():
        b = dict(dict(x=540, y=1560, facing=1, sit=False, expr='neutral', pose='idle', prop=None, head_rot=0, lean=0, look=0,
                      tears=0, pale=0, alpha=1, walk=False, tag=True, bag=True, H=100, wet=0, stain=0), **base)
        b['pose'] = pose_of(b['pose'])
        for (u0, u1, who, ch) in shot.get('keys', []):
            if who != name or u < u0:
                continue
            k = 1.0 if u1 <= u0 else ease((u - u0) / (u1 - u0))
            for key, v in ch.items():
                if key in NUM:
                    b[key] = lerp(b[key], v, k)
                elif key == 'pose':
                    tp = pose_of(v)
                    b['pose'] = {a: lerp(b['pose'][a], tp[a], k) for a in tp}
                elif key == 'walk':
                    b['walk'] = v and u < u1
                else:
                    b[key] = v
        st[name] = b
    return st


def bg_state(shot, u):
    out = {}
    for k, v in shot.get('st', {}).items():
        if isinstance(v, list):
            val = v[0][2]
            for (u0, u1, a, bb) in v:
                if u >= u0:
                    if isinstance(a, (int, float)) and isinstance(bb, (int, float)):
                        val = lerp(a, bb, ease((u - u0) / max(1e-6, u1 - u0)))
                    else:
                        val = bb
            out[k] = val
        else:
            out[k] = v
    return out


def camera(shot, u):
    keys = shot.get('cam') or [(0, 1.0, 540, 1100)]
    if u <= keys[0][0]:
        return keys[0][1:]
    for a, b in zip(keys, keys[1:]):
        if a[0] <= u <= b[0]:
            k = ease((u - a[0]) / max(1e-6, b[0] - a[0]))
            return tuple(lerp(a[i], b[i], k) for i in (1, 2, 3))
    return keys[-1][1:]


# ------------------------------------------------------------------ lớp chữ
def wrap(txt, n):
    out, cur = [], ''
    for w in txt.split():
        if len(cur) + len(w) + 1 > n and cur:
            out.append(cur); cur = w
        else:
            cur = (cur + ' ' + w).strip()
    if cur:
        out.append(cur)
    return out


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def subtitle(who, txt, al):
    lines = wrap(txt, 26)
    fs, lh = 46, 60
    w = max(len(l) for l in lines) * 25 + 80
    h = len(lines) * lh + 34
    yb = 1470
    y0 = yb - h
    s = [f'<g opacity="{al:.2f}"><rect x="{540 - w / 2:.0f}" y="{y0}" width="{w:.0f}" height="{h}" rx="22" fill="#000" opacity="0.62"/>']
    if NAME.get(who):
        nw = len(NAME[who]) * 22 + 44
        s.append(f'<rect x="{540 - w / 2 + 18:.0f}" y="{y0 - 40}" width="{nw}" height="50" rx="25" fill="{COLOR[who]}" stroke="{INK}" stroke-width="4"/>'
                 f'<text x="{540 - w / 2 + 18 + nw / 2:.0f}" y="{y0 - 5}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="28" fill="#fff">{NAME[who]}</text>')
    for i, l in enumerate(lines):
        s.append(f'<text x="540" y="{y0 + 30 + (i + 0.75) * lh:.0f}" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="{fs}" fill="#fff" stroke="#000" stroke-width="2.5" paint-order="stroke" xml:space="preserve">{esc(l)}</text>')
    s.append('</g>')
    return ''.join(s)


def title_card(scene, title, place, tl, d):
    al = min(1.0, tl / 0.4, max(0.0, (min(d, 3.2) - tl)) / 0.4)
    if al <= 0:
        return ''
    lines = wrap(title, 18)
    s = [f'<g opacity="{al:.2f}"><rect x="0" y="470" width="1080" height="{230 + 70 * len(lines)}" fill="#000" opacity="0.55"/>',
         f'<text x="540" y="545" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="40" fill="#FFD400" letter-spacing="4">{esc(scene)}</text>']
    for i, l in enumerate(lines):
        s.append(f'<text x="540" y="{625 + i * 70}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="60" fill="#fff">{esc(l)}</text>')
    s.append(f'<text x="540" y="{625 + len(lines) * 70 + 10}" text-anchor="middle" font-family="Montserrat" font-style="italic" font-weight="600" font-size="34" fill="#e8e8e8">{esc(place)}</text></g>')
    return ''.join(s)


BAND = ('<rect x="0" y="250" width="1080" height="84" fill="#0b0b12" opacity="0.72"/>'
        '<text x="540" y="292" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="40" fill="#FFD400" letter-spacing="3">SAU GIỜ TAN CA</text>'
        '<text x="540" y="324" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="24" fill="#fff">Tập 01 · Tôi đã trở thành người thứ ba</text>')
VIG = ('<defs><radialGradient id="vg" cx="0.5" cy="0.45" r="0.8"><stop offset="0.55" stop-color="#000" stop-opacity="0"/>'
       '<stop offset="1" stop-color="#000" stop-opacity="0.5"/></radialGradient></defs>')


# ------------------------------------------------------------------ khung hình
class Ep:
    pass


EP = Ep()


def frame(i):
    t = i / FPS
    k = 0
    while k + 1 < len(EP.tl) and EP.tl[k + 1][0] <= t:
        k += 1
    shot = EP.shots[k]; t0, d = EP.tl[k]; tl = t - t0; u = tl / d
    line = shot.get('line')
    who, kind, txt = (EP.lines[line][0], EP.lines[line][2], EP.lines[line][1]) if line else (None, None, None)
    vt = tl - shot.get('pre', 0.35)
    env = 0.0
    if line and kind == 'say' and 0 <= vt:
        e = EP.env[line]; j = int(vt * FPS)
        env = float(e[j]) if j < len(e) else 0.0
    speaker = shot.get('mouth', who if kind == 'say' else None)
    # nhân vật
    cs = cast_state(shot, u, d)
    chars = []
    for n, (name, b) in enumerate(cs.items()):
        seed = sum(map(ord, name)) % 7
        breath = math.sin(t * 2.1 + seed) * 2.2
        sway = math.sin(t * 0.8 + seed * 1.3) * 1.6
        talking = speaker == name
        m = env if talking else 0.0
        p = dict(b['pose'])
        if talking:
            p['ra2'] = p['ra2'] + math.sin(t * 3.3) * 7 * min(1, env * 2)
        r = random.Random(int((t + seed * 0.37) / 3.1))
        blink = ((t + seed * 0.37) % 3.1) < 0.11 or (r.random() < 0.3 and ((t + seed) % 1.7) < 0.09)
        walkph = ((t * 1.5 + seed * 0.1) % 1.0) if b['walk'] else None
        bob = (-abs(math.sin(t * 1.5 * 2 * math.pi)) * 8 if b['walk'] else breath)
        chars.append((b.get('z', n), character(name, b['x'], b['y'], H=b['H'], facing=b['facing'], expr=b['expr'], mouth=m, blink=blink,
                                              pose=p, head_rot=b['head_rot'] + sway + (m * 3 if talking else 0), lean=b['lean'], look=b['look'],
                                              walk=walkph, bob=bob, tag=b['tag'], sit=b['sit'], prop=b['prop'], tears=b['tears'], pale=b['pale'],
                                              alpha=b['alpha'], bag=b['bag'], wet=b['wet'], stain=b['stain'])))
    chars.sort(key=lambda c: c[0])
    back, front = BG[shot['bg']](t, bg_state(shot, u))
    extra = shot['extra'](t, tl, u) if shot.get('extra') else ''
    z, cx, cy = camera(shot, u)
    sx = sy = 0.0
    for (a, b2, amp) in shot.get('shake', []):
        if a <= tl <= b2:
            rr = random.Random(int(t * FPS / 2)); sx, sy = rr.uniform(-amp, amp), rr.uniform(-amp, amp)
    cam = f'translate({W / 2 + sx:.1f},{H / 2 + sy:.1f}) scale({z:.4f}) translate({-cx:.1f},{-cy:.1f})'
    world = f'<g transform="{cam}">{back}{"".join(c[1] for c in chars)}{front}{extra}</g>'
    over = [f'<rect width="{W}" height="{H}" fill="url(#vg)"/>']
    if shot.get('tint'):
        over.append(f'<rect width="{W}" height="{H}" fill="{shot["tint"][0]}" opacity="{shot["tint"][1]}"/>')
    if shot.get('phone'):
        over.append(shot['phone'](t, tl, u))
    if shot.get('title'):
        over.append(title_card(*shot['title'], tl, d))
    if not shot.get('noband'):
        bd = BAND.replace('Tập 01 · Tôi đã trở thành người thứ ba', EP.band) if getattr(EP, 'band', None) else BAND
        over.append(bd.replace('>SAU GIỜ TAN CA<', '>' + esc(getattr(EP, 'series', 'SAU GIỜ TAN CA')) + '<'))
    if line and kind == 'say' and -0.1 <= vt <= EP.durs[line] + 0.25:
        al = min(1.0, (vt + 0.1) / 0.12, (EP.durs[line] + 0.25 - vt) / 0.15)
        over.append(subtitle(who, txt, max(0.0, al)))
    if shot.get('over'):
        over.append(shot['over'](t, tl, u))
    # chuyển cảnh
    tr = shot.get('trans', 'cut')
    if tr == 'fade' and tl < 0.5:
        over.append(f'<rect width="{W}" height="{H}" fill="#000" opacity="{1 - tl / 0.5:.2f}"/>')
    if tr == 'flash' and tl < 0.25:
        over.append(f'<rect width="{W}" height="{H}" fill="#fff" opacity="{0.7 * (1 - tl / 0.25):.2f}"/>')
    if shot.get('out') == 'fade' and d - tl < 0.5:
        over.append(f'<rect width="{W}" height="{H}" fill="#000" opacity="{1 - (d - tl) / 0.5:.2f}"/>')
    if tr == 'punch' and tl < 0.22:
        pz = 1 + 0.12 * (1 - tl / 0.22)
        world = f'<g transform="translate(540,960) scale({pz:.3f}) translate(-540,-960)">{world}</g>'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{VIG}'
           f'<rect width="{W}" height="{H}" fill="#000"/>{world}{"".join(over)}</svg>')
    r = subprocess.run(['rsvg-convert', '-f', 'png'], input=svg.encode(), capture_output=True)
    if r.returncode != 0:
        raise RuntimeError('rsvg: ' + r.stderr.decode()[:300])
    return r.stdout


# ------------------------------------------------------------------ âm thanh
def sh(*a):
    r = subprocess.run(['ffmpeg', '-y', '-v', 'error', *a], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError('ffmpeg: ' + (r.stderr or '')[-400:])


def read_wav(p):
    with wave.open(p) as w:
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
        if w.getnchannels() == 2:
            x = x.reshape(-1, 2).mean(1)
    return x


def envelope(x):
    hop = SR // FPS
    n = len(x) // hop + 1
    e = np.array([np.sqrt(np.mean(x[i * hop:(i + 1) * hop] ** 2) + 1e-12) for i in range(n)])
    e = e / max(1e-6, np.percentile(e, 95))
    e = np.clip((e - 0.12) / 0.88, 0, 1)
    sm = np.copy(e)
    for i in range(1, len(e)):
        sm[i] = max(e[i], sm[i - 1] * 0.55)
    return sm


def my_sfx(kind, rng):
    t = lambda s: np.arange(int(s * SR)) / SR
    if kind == 'notify':
        tt = t(0.6); a = np.sin(2 * np.pi * 1320 * tt) * np.exp(-tt * 9); b = np.sin(2 * np.pi * 1760 * tt) * np.exp(-(tt - 0.12).clip(0) * 9) * (tt > 0.12)
        return (a + b) * 0.4
    if kind == 'vibrate':
        out = np.zeros(int(1.6 * SR), np.float32)
        for a0 in (0.0, 0.7):
            tt = t(0.45); z = np.sin(2 * np.pi * 150 * tt) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 30 * tt)))
            i = int(a0 * SR); out[i:i + len(tt)] += z * 0.5
        return out
    if kind == 'tick':
        out = np.zeros(int(0.7 * SR), np.float32)
        for a0, g in ((0.0, 1.0), (0.18, 0.6), (0.3, 0.35)):
            n = int(0.04 * SR); tt = np.arange(n) / SR
            out[int(a0 * SR):int(a0 * SR) + n] += (np.sin(2 * np.pi * 2400 * tt) * np.exp(-tt * 120) * g)
        return out
    if kind == 'ding':
        tt = t(1.6)
        return (np.sin(2 * np.pi * 988 * tt) * np.exp(-tt * 3) + np.sin(2 * np.pi * 784 * tt) * np.exp(-(tt - 0.35).clip(0) * 3) * (tt > 0.35)) * 0.35
    if kind == 'thud':
        tt = t(0.4)
        return np.sin(2 * np.pi * 90 * tt) * np.exp(-tt * 25) + rng.standard_normal(len(tt)) * np.exp(-tt * 60) * 0.2
    if kind == 'typing':
        out = np.zeros(int(2.0 * SR), np.float32)
        a0 = 0.0
        while a0 < 1.9:
            n = int(0.02 * SR); tt = np.arange(n) / SR
            i = int(a0 * SR); out[i:i + n] += rng.standard_normal(n) * np.exp(-tt * 300) * 0.4
            a0 += rng.uniform(0.07, 0.16)
        return out
    if kind == 'glass':
        tt = t(0.5)
        return np.sin(2 * np.pi * 2600 * tt) * np.exp(-tt * 18) * 0.3 + np.sin(2 * np.pi * 180 * tt) * np.exp(-tt * 40) * 0.5
    if kind == 'rain':      # mưa rào ~8 s, vào ra mềm
        n = int(8.0 * SR); x = rng.standard_normal(n).astype(np.float32)
        x = np.convolve(x, np.ones(40) / 40, 'same'); x = np.convolve(x, np.ones(12) / 12, 'same'); x = x / (np.abs(x).max() + 1e-6); env = np.minimum(1, np.minimum(np.arange(n) / (0.8 * SR), (n - np.arange(n)) / (0.8 * SR)))
        drops = np.zeros(n, np.float32)
        for _ in range(240):
            i = rng.integers(0, n - 400); drops[i:i + 400] += np.exp(-np.arange(400) / 40) * np.sin(np.arange(400) * 0.35) * rng.uniform(0.1, 0.4)
        return (x * 0.5 + drops * 0.15) * env
    if kind == 'car':       # ô tô chạy tới rồi dừng
        tt = t(3.0); f = 55 + 25 * np.exp(-tt * 1.2)
        ph = np.cumsum(2 * np.pi * f / SR)
        x = (np.sin(ph) + 0.5 * np.sin(2 * ph)) * np.minimum(1, tt / 0.8) * np.exp(-np.maximum(0, tt - 2.0) * 3)
        return x * 0.6 + rng.standard_normal(len(tt)) * 0.05 * np.minimum(1, tt / 0.8)
    if kind == 'splash':    # nước/cà phê đổ
        tt = t(0.8); x = rng.standard_normal(len(tt)) * np.exp(-tt * 7)
        return np.convolve(x, np.ones(4) / 4, 'same') * 0.7 + np.sin(2 * np.pi * 300 * tt * (1 + tt)) * np.exp(-tt * 12) * 0.3
    if kind == 'lift':      # thang máy ting + cửa mở
        tt = t(1.4)
        return np.sin(2 * np.pi * 1175 * tt) * np.exp(-tt * 4) * 0.4 + rng.standard_normal(len(tt)) * 0.04 * ((tt > 0.5) & (tt < 1.2))
    import dung_phim
    return dung_phim.sfx(kind, rng)


def wav_write(p, x):
    x = np.clip(x, -1, 1); y = (np.stack([x, x], 1) * 32000).astype(np.int16)
    with wave.open(p, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(y.tobytes())


def tsec(v, d):
    return float(v[1:]) * d if isinstance(v, str) and v.startswith('f') else float(v)


def main():
    sp = json.loads(os.environ.get('SPEC_JSON') or '{}')
    preview = os.environ.get('PREVIEW') == '1'
    tap = sp.get('tap', 't01')
    mod = importlib.import_module(tap)
    if hasattr(mod, 'E'):
        EP.band = f'Tập {mod.E.so:02d} · {mod.E.ten.capitalize()}'
        EP.series = getattr(mod.E, 'series', 'SAU GIỜ TAN CA')
    EP.lines = {i: (w, txt, k) for (i, w, txt, k) in mod.LINES}
    os.makedirs(OUT, exist_ok=True)
    tag = sp.get('tag', 'd2' + tap)
    EP.durs, EP.env, wavs = {}, {}, {}
    if preview:
        est = json.load(open(os.path.join(HERE, 'dur_uoc.json'))) if tap == 'tap01' else {}
        for i in EP.lines:
            EP.durs[i] = est.get(i, 0.5 + len(EP.lines[i][1]) / 14.0)
            rr = np.random.default_rng(int(i))
            EP.env[i] = np.clip(rr.random(int(EP.durs[i] * FPS) + 1) * 1.2 - 0.1, 0, 1)
    else:
        import urllib.request
        from concurrent.futures import ThreadPoolExecutor
        base = sp['base']
        voices = getattr(mod, 'VOICE', {})

        def lay(i):
            url = f'{base}viego/tts/{tag}-{i}_0.mp3'
            mp = os.path.join(OUT, f'v{i}.mp3')
            try:
                urllib.request.urlretrieve(url, mp); return i
            except Exception:
                pass
            who, txt, _k = EP.lines[i]
            for a in range(3):
                try:
                    body = json.dumps({'text': txt, 'voice_code': voices[who], 'tag': f'{tag}-{i}', 'speed': 1}).encode()
                    rq = urllib.request.Request(W88, data=body, headers={'Content-Type': 'application/json'})
                    res = json.loads(urllib.request.urlopen(rq, timeout=180).read().decode() or '{}')
                    us = res.get('voice_urls') or [url]
                    parts = []
                    for n, u in enumerate(us):
                        pp = os.path.join(OUT, f'v{i}_{n}.mp3'); urllib.request.urlretrieve(u, pp); parts.append(pp)
                    if len(parts) == 1:
                        os.replace(parts[0], mp)
                    else:
                        lst = os.path.join(OUT, f'v{i}.txt')
                        open(lst, 'w').write(''.join(f"file '{os.path.abspath(p)}'" + chr(10) for p in parts))
                        sh('-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', mp)
                    return i
                except Exception as ex:
                    if a == 2:
                        raise RuntimeError(f'tts {i}: {ex}')
        with ThreadPoolExecutor(6) as px:
            list(px.map(lay, list(EP.lines)))
        print('giong xong', len(EP.lines), flush=True)
        for i in EP.lines:
            mp = os.path.join(OUT, f'v{i}.mp3'); wv = os.path.join(OUT, f'v{i}.wav')
            sh('-i', mp, '-ac', '1', '-ar', str(SR), wv)
            x = read_wav(wv)
            nz = np.where(np.abs(x) > 0.01)[0]                   # cắt lặng 2 đầu
            if len(nz):
                x = x[max(0, nz[0] - int(0.03 * SR)):nz[-1] + int(0.08 * SR)]
            wavs[i] = x; EP.durs[i] = len(x) / SR; EP.env[i] = envelope(x)
    EP.shots = mod.shots(EP)
    EP.tl, D = build_timeline(EP.shots, EP.durs)
    print(f'canh {len(EP.shots)} thoi luong {D:.1f}s', flush=True)
    only = os.environ.get('FRAMES')
    if only:
        for f in only.split(','):
            open(os.path.join(OUT, f'f_{f}.png'), 'wb').write(frame(int(float(f) * FPS)))
        return
    if os.environ.get('BOARD') == '1':
        for k, (a, d) in enumerate(EP.tl):
            open(os.path.join(OUT, f'b_{k:03d}.png'), 'wb').write(frame(int((a + d * 0.7) * FPS)))
        return
    n = int(D * FPS)
    raw = os.path.join(OUT, 'raw.mp4')
    if not (os.environ.get('REUSE_RAW') == '1' and os.path.exists(raw)):
        ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', str(FPS), '-i', '-',
                               '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', raw], stdin=subprocess.PIPE)
        import multiprocessing as _mp
        with _mp.get_context('fork').Pool(int(os.environ.get('NPROC', '4'))) as p:
            for j, png in enumerate(p.imap(frame, range(n), chunksize=6)):
                ff.stdin.write(png)
                if j % 600 == 0:
                    print(f'khung {j}/{n}', flush=True)
        ff.stdin.close(); ff.wait()
        if ff.returncode != 0:
            raise RuntimeError('ffmpeg video loi')
    if preview:
        os.replace(raw, os.path.join(OUT, 'out.mp4')); print('ok (khong tieng)'); return
    # ---- âm thanh
    N = int(D * SR) + SR
    voice = np.zeros(N, np.float32); fx = np.zeros(N, np.float32)
    rng = np.random.default_rng(7)
    import dung_phim
    amb = dung_phim.ambience(D, 'office', rng); fx[:len(amb)] += amb[:N]
    for (a, d), s in zip(EP.tl, EP.shots):
        if s.get('line'):
            x = wavs[s['line']]; i = int((a + s.get('pre', 0.35)) * SR)
            voice[i:i + len(x)] += x[:N - i] * 0.95
        for ev in s.get('sfx', []):
            at = tsec(ev[0], d); g = float(ev[2]) if len(ev) > 2 else 0.7
            x = my_sfx(ev[1], rng); x = x / max(1e-6, float(np.abs(x).max())) * 0.9 * g
            i = int((a + at) * SR)
            if i < N:
                fx[i:i + len(x)] += x[:N - i]
    vw = os.path.join(OUT, 'voice.wav'); fw = os.path.join(OUT, 'fx.wav')
    wav_write(vw, voice); wav_write(fw, fx)
    mus = None
    try:
        import nhac_cam
        marks, last = [], None
        for (a, d), s in zip(EP.tl, EP.shots):
            m = s.get('mood') or last or 'mo'
            if m != last:
                marks.append((a, m)); last = m
        mus = os.path.join(OUT, 'nhac.wav')
        try:
            nhac_cam.build_kho(mus, marks, D, sp['base'], seed='drama2d', get=dung_phim.get)
        except Exception as ex:
            print('kho nhac loi, dung nhac tong hop:', ex)
            nhac_cam.build(mus, marks, D)
    except Exception as ex:
        print('khong tao duoc nhac:', ex); mus = None
    ins = ['-i', raw, '-i', vw, '-i', fw] + (['-i', mus] if mus else [])
    fc = ('[1:a]highpass=f=80,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2[vx];[vx]asplit=2[v][vk];[2:a]volume=0.9[s];')
    if mus:
        fc += '[3:a]volume=0.2[m0];[m0][vk]sidechaincompress=threshold=0.03:ratio=8:attack=25:release=450[m];[v][s][m]amix=inputs=3:duration=first:normalize=0'
    else:
        fc += '[vk]anullsink;[v][s]amix=inputs=2:duration=first:normalize=0'
    fc += f',atrim=0:{D:.2f},afade=t=out:st={D - 1.0:.2f}:d=1.0,loudnorm=I=-14:TP=-1.5[a]'
    sh(*ins, '-filter_complex', fc, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k',
       '-movflags', '+faststart', os.path.join(OUT, 'out.mp4'))
    print(f'ok {D:.2f} frames {n} canh {len(EP.shots)}')


if __name__ == '__main__':
    try:
        main()
    except Exception as ex:
        print('::error::drama2d ' + type(ex).__name__ + ': ' + str(ex)[:500])
        print('::error::trace ' + traceback.format_exc()[-900:].replace(chr(10), ' | '))
        sys.exit(1)
