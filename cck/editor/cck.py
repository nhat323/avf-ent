#!/usr/bin/env python3
"""Máy dựng Chuyện Chưa Kể – noir rối nước, mỗi câu đọc 1 beat (viết lại 06/12/2026, repo nhat323/avf-ent, thư mục cck/).

Spec JSON (pN_t.json do kịch bản cck/kb/<vu>_v3.py sinh, thêm phần giọng):
  job, series, part, total, part_tag ('P1'), end_text ('CÒN TIẾP'|'HẾT'), cliff, tempo (0.9), keys [...],
  shots: [{type: stage|insert|board, bg, opts, cam, cast, extras, props, cards, label, mood, say, beats:[...]}],
  voice: {voice_urls, texts, pauses}   (từ W87; thiếu thì DRY)
  music: {mood: url}                   (nhạc nền theo mood, tùy chọn)
Dùng:
  SPEC_JSON=<file> python3 cck/editor/cck.py            -> out/out.mp4, out/qc.jpg
  DRY=1 FRAMES_AT="0.5,4,9" SPEC_JSON=... python3 ...   -> out/at_*.png (soát khung, không cần giọng)
  SENT_FRAMES=1 ...                                     -> out/s_XX.png: 1 khung mỗi câu (đầu câu + 1.7 s) + out/luoi_*.jpg
"""
import json, math, os, re, subprocess, sys, unicodedata, urllib.request, wave
import numpy as np
import cairo
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ve  # noqa: E402

W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__))
FD = os.path.join(HERE, 'fonts')
OUT = os.environ.get('OUT_DIR', 'out')
WORK = os.environ.get('WORK_DIR', 'work')
SR = 44100

CREAM = (236, 230, 214)
GOLD = (246, 196, 64)
GRAYT = (176, 176, 170)
RED = (176, 34, 30)
SUB_Y = 1300          # đáy khối phụ đề
CARD_Y = 452          # tâm thẻ chữ thứ nhất (vùng trên)

_FC = {}


def F(size, w='Bold'):
    key = (size, w)
    if key not in _FC:
        name = {'Bold': 'BeVietnamPro-Bold.ttf', 'XB': 'BeVietnamPro-ExtraBold.ttf', 'Semi': 'BeVietnamPro-SemiBold.ttf',
                'Mono': 'IBMPlexMono-Bold.ttf'}[w]
        _FC[key] = ImageFont.truetype(os.path.join(FD, name), int(size))
    return _FC[key]


def nfc(s):
    return unicodedata.normalize('NFC', s)


PAUSE_RE = re.compile(r'\[ngh[iỉ][^\]]*\]')


def clean(s):
    return re.sub(r'\s+', ' ', PAUSE_RE.sub(' ', nfc(s))).strip()


def split_sents(text):
    t = clean(text)
    parts = re.split(r'(?<=[.!?…])\s+', t)
    return [p.strip() for p in parts if p.strip()]


# ------------------------------------------------------------------ spec -> danh sách câu/beat
def expand(spec):
    """Mỗi câu -> 1 scene đã gộp (shot gốc + beat). Trả list dict có 'text', 'shot', 'chain' (chỉ số câu đầu chuỗi cont)."""
    out = []
    for si, sh in enumerate(spec['shots']):
        sents = split_sents(sh.get('say', ''))
        beats = sh.get('beats') or [{} for _ in sents]
        if len(beats) != len(sents):
            sys.exit(f'shot {si}: {len(sents)} cau nhung {len(beats)} beat')
        base = {k: v for k, v in sh.items() if k not in ('beats', 'say')}
        prev = None
        for bi, (sent, b) in enumerate(zip(sents, beats)):
            if b.get('cont') and prev is not None:
                sc = json.loads(json.dumps(prev))
                chain = prev['chain']
            else:
                sc = json.loads(json.dumps(base))
                sc['board_cards'] = list(base.get('board_cards', []))
                chain = len(out)
            for k, v in b.items():
                if k in ('cont',):
                    continue
                if k == 'board_add':
                    sc.setdefault('board_cards', [])
                    sc['board_cards'] = sc.get('board_cards', []) + [dict(c, born=len(out)) for c in v]
                elif k == 'board_strike':
                    sc['board_strike'] = list(set(sc.get('board_strike', []) + v))
                elif k == 'board_link':
                    sc['board_links'] = sc.get('board_links', []) + [dict(l, born=len(out)) for l in v]
                else:
                    sc[k] = v
            sc['text'] = sent
            sc['shot'] = si
            sc['bi'] = bi
            sc['chain'] = chain
            out.append(sc)
            prev = sc
    return out


# ------------------------------------------------------------------ giọng + thời gian
def fetch(url, path):
    if os.path.exists(path) and os.path.getsize(path) > 0:
        return path
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req, timeout=180) as r, open(path, 'wb') as f:
        f.write(r.read())
    return path


def decode(path, tempo=1.0):
    af = ['-af', f'atempo={tempo}'] if abs(tempo - 1) > 1e-3 else []
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path] + af + ['-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()


def norm_letters(s):
    s = clean(s).lower()
    return ''.join(ch for ch in s if ch.isalnum())


def timeline(spec, scenes, dry):
    tempo = float(spec.get('tempo', 0.9))
    full = ' '.join(sc['text'] for sc in scenes)
    letters = norm_letters(full)
    # vị trí chữ cái đầu mỗi câu trong chuỗi letters
    sent_pos, acc = [], 0
    for sc in scenes:
        sent_pos.append(acc)
        acc += len(norm_letters(sc['text']))
    v = spec.get('voice') or {}
    urls = v.get('voice_urls') or []
    chunks = []  # (text, audio, pause)
    if dry or not urls:
        for sc in scenes:
            n = len(norm_letters(sc['text']))
            chunks.append((sc['text'], None, 0.35, max(1.0, n * 0.062 / tempo)))
    else:
        texts = v.get('texts') or []
        pauses = v.get('pauses') or []
        os.makedirs(WORK, exist_ok=True)
        for i, u in enumerate(urls):
            a = decode(fetch(u, os.path.join(WORK, f'v{i:03d}.mp3')), tempo)
            # cắt im lặng đầu/cuối dài
            thr = 0.01
            nz = np.where(np.abs(a) > thr)[0]
            if len(nz):
                a = a[max(0, nz[0] - int(0.03 * SR)): nz[-1] + int(0.08 * SR)]
            p = float(pauses[i]) if i < len(pauses) and pauses[i] is not None else 0.3
            tx = (texts[i] if i < len(texts) else '').strip()
            p = max(p, 0.62) if tx[-1:] in '.!?…' else max(p, 0.28)
            chunks.append((texts[i] if i < len(texts) else '', a, p, len(a) / SR))
    # map chunk -> khoảng chữ cái
    t = 0.6
    spans = []  # (letter_start, letter_end, t0, t1)
    pos = 0
    total_letters = len(letters)
    clen = [len(norm_letters(c[0])) for c in chunks]
    if sum(clen) == 0:
        clen = [1] * len(chunks)
    for i, (txt, a, p, d) in enumerate(chunks):
        L = clen[i]
        nt = norm_letters(txt)
        j = letters.find(nt, max(0, pos - 3)) if nt else -1
        if j >= 0 and j - pos < 40:
            s0 = j
        else:
            s0 = pos
        s1 = min(total_letters, s0 + L)
        spans.append((s0, s1, t, t + d))
        pos = s1
        t += d + max(0.12, p)
    if spans:
        last = list(spans[-1]); last[1] = max(last[1], total_letters); spans[-1] = tuple(last)
    voice_end = t

    def t_at(li):
        for (s0, s1, t0, t1) in spans:
            if li < s1 or (s0, s1, t0, t1) == spans[-1]:
                if s1 <= s0:
                    return t0
                k = min(1.0, max(0.0, (li - s0) / (s1 - s0)))
                return t0 + k * (t1 - t0)
        return voice_end

    starts = [t_at(p) for p in sent_pos]
    starts[0] = 0.0
    ends = starts[1:] + [voice_end + 0.3]
    # thời điểm từng chữ cái (cho karaoke)
    for i, sc in enumerate(scenes):
        sc['t0'] = starts[i]
        sc['t1'] = ends[i]
        sc['lpos'] = sent_pos[i]
    return chunks, spans, voice_end, t_at


# ------------------------------------------------------------------ camera
def cam_params(cam, t_in, dur):
    cam = cam or 'wide'
    if cam.startswith('mid'):
        x = float(cam.split(':')[1]) if ':' in cam else 540
        s, F_ = 1.38, 1185
    elif cam.startswith('close'):
        xy = cam.split(':')[1].split(',') if ':' in cam else ['540', '800']
        x = float(xy[0]); s, F_ = 1.85, 1245
    elif cam == 'two':
        x, s, F_ = 540, 1.16, 1150
    else:
        x, s, F_ = 540, 1.0, 1120
    push = 1.0 + 0.035 * min(1.0, t_in / max(1.0, dur))
    s *= push
    cy = ve.FEET - (F_ - 960) / s
    half = 540 / s
    x = min(max(x, half - 120), 1080 - half + 120)
    return x, cy, s


class Xf:
    def __init__(self, cx, cy, s, ox=0, oy=0):
        self.cx, self.cy, self.s, self.ox, self.oy = cx, cy, s, ox, oy

    def p(self, x, y):
        return ((x - self.cx) * self.s + 540 + self.ox, (y - self.cy) * self.s + 960 + self.oy)


# ------------------------------------------------------------------ chữ (PIL)
def text_w(d, s, f, track=0):
    if not s:
        return 0
    return d.textlength(s, font=f) + track * (len(s) - 1)


def draw_tracked(d, xy, s, f, fill, track=0, anchor='ls'):
    x, y = xy
    if track == 0:
        d.text((x, y), s, font=f, fill=fill, anchor=anchor)
        return
    for ch in s:
        d.text((x, y), ch, font=f, fill=fill, anchor='ls')
        x += d.textlength(ch, font=f) + track


def plate(d, cx, cy, s, f, fg, bg, border, pad=(22, 12), track=1, r=8):
    w = text_w(d, s, f, track)
    asc, desc = f.getmetrics()
    h = asc * 0.78 + pad[1] * 2
    x0, y0 = cx - w / 2 - pad[0], cy - h / 2
    d.rounded_rectangle([x0, y0, x0 + w + pad[0] * 2, y0 + h], radius=r, fill=bg, outline=border, width=3 if border else 0)
    draw_tracked(d, (cx - w / 2, cy + asc * 0.39 - 1), s, f, fg, track)
    return (x0, y0, x0 + w + pad[0] * 2, y0 + h)


def wrap(d, words, f, maxw):
    lines, cur = [], []
    for w_ in words:
        test = ' '.join(cur + [w_])
        if cur and d.textlength(test, font=f) > maxw:
            lines.append(cur); cur = [w_]
        else:
            cur.append(w_)
    if cur:
        lines.append(cur)
    return lines


def key_mask(words, keys):
    lw = [re.sub(r'[^\w/]', '', w.lower()) for w in words]
    mask = [False] * len(words)
    for k in keys or []:
        kw = [re.sub(r'[^\w/]', '', x.lower()) for x in nfc(k).split()]
        n = len(kw)
        for i in range(len(words) - n + 1):
            if lw[i:i + n] == kw:
                for j in range(i, i + n):
                    mask[j] = True
    return mask


def clauses(sent):
    parts = re.split(r'(?<=[,;:])\s+', sent)
    out = []
    for p in parts:
        if out and (len(out[-1]) < 14 or len(p) < 10) and len(out[-1]) + len(p) < 58:
            out[-1] = out[-1] + ' ' + p
        else:
            out.append(p)
    res = []
    for p in out:
        ws = p.split()
        L = len(p)
        n = (L + 59) // 60
        if n <= 1:
            res.append(p); continue
        target = L / n
        cur = []
        for w_ in ws:
            cur.append(w_)
            if len(' '.join(cur)) >= target and len(res) < 99:
                res.append(' '.join(cur)); cur = []
        if cur:
            if res and len(' '.join(cur)) < 12:
                res[-1] = res[-1] + ' ' + ' '.join(cur)
            else:
                res.append(' '.join(cur))
    return res


def draw_sub(d, sc, t, keys):
    sent = sc['text']
    cl = clauses(sent)
    tot = sum(len(c) for c in cl) or 1
    t0, t1 = sc['t0'], sc.get('t_voice_end', sc['t1'])
    dur = max(0.3, t1 - t0)
    acc = 0
    cur = 0
    for i, c in enumerate(cl):
        a0 = t0 + dur * acc / tot
        a1 = t0 + dur * (acc + len(c)) / tot
        if t >= a0:
            cur = i; ca0, ca1 = a0, a1
        acc += len(c)
    if 'ca0' not in locals():
        ca0, ca1 = t0, t0 + dur * len(cl[0]) / tot
    words = cl[cur].split()
    f = F(46, 'Bold')
    lines = wrap(d, words, f, 820)[:3]
    mask = key_mask(words, keys)
    lens = [len(w) + 1 for w in words]
    k = (t - ca0) / max(0.2, ca1 - ca0)
    cw = -1
    if 0 <= k <= 1.05:
        target = k * sum(lens)
        a = 0
        for i, L in enumerate(lens):
            a += L
            if a >= target:
                cw = i; break
    lh = 64
    y = SUB_Y - (len(lines) - 1) * lh
    wi = 0
    for ln in lines:
        s = ' '.join(ln)
        w = d.textlength(s, font=f)
        x = 540 - w / 2
        for wd in ln:
            col = GOLD if (mask[wi] or wi == cw) else CREAM
            d.text((x + 3, y + 3), wd, font=f, fill=(0, 0, 0), anchor='ls')
            d.text((x, y), wd, font=f, fill=col, anchor='ls', stroke_width=2, stroke_fill=(10, 10, 12))
            x += d.textlength(wd + ' ', font=f)
            wi += 1
        y += lh


# ------------------------------------------------------------------ khung hình
def light_overlay(ctx, sc, xf, bgname, t):
    lx, ly, kind = ve.LIGHT_BG.get(bgname, (540, 0, 'lamp'))
    if sc.get('light'):
        lx, ly, kind = sc['light']
    sx, sy = xf.p(lx, ly)
    s = xf.s
    if kind == 'lamp':
        g = cairo.LinearGradient(0, sy, 0, sy + 1100 * s)
        g.add_color_stop_rgba(0, 1.0, 0.86, 0.55, 0.20)
        g.add_color_stop_rgba(1, 1.0, 0.86, 0.55, 0.0)
        ctx.move_to(sx - 30 * s, sy); ctx.line_to(sx + 30 * s, sy)
        ctx.line_to(sx + 520 * s, sy + 1100 * s); ctx.line_to(sx - 520 * s, sy + 1100 * s); ctx.close_path()
        ctx.set_source(g); ctx.fill()
        rg = cairo.RadialGradient(sx, sy + 380 * s, 120 * s, sx, sy + 380 * s, 1100 * s)
        rg.add_color_stop_rgba(0, 0.02, 0.03, 0.05, 0.0)
        rg.add_color_stop_rgba(1, 0.02, 0.03, 0.05, 0.62)
    elif kind == 'window':
        ctx.move_to(sx - 140 * s, sy - 160 * s); ctx.line_to(sx + 140 * s, sy - 160 * s)
        ctx.line_to(sx + 760 * s, sy + 900 * s); ctx.line_to(sx + 300 * s, sy + 900 * s); ctx.close_path()
        ctx.set_source_rgba(1.0, 0.9, 0.7, 0.10); ctx.fill()
        rg = cairo.RadialGradient(sx + 200 * s, sy + 400 * s, 150 * s, sx + 200 * s, sy + 400 * s, 1200 * s)
        rg.add_color_stop_rgba(0, 0.02, 0.03, 0.05, 0.0)
        rg.add_color_stop_rgba(1, 0.02, 0.03, 0.05, 0.55)
    elif kind == 'sun':
        rg = cairo.RadialGradient(sx, sy, 200 * s, sx, sy, 1800 * s)
        rg.add_color_stop_rgba(0, 1.0, 0.85, 0.6, 0.10)
        rg.add_color_stop_rgba(0.4, 0.02, 0.03, 0.05, 0.12)
        rg.add_color_stop_rgba(1, 0.02, 0.03, 0.05, 0.55)
    else:  # night
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.04, 0.07, 0.14, 0.30); ctx.fill()
        rg = cairo.RadialGradient(sx, sy, 20 * s, sx, sy, 900 * s)
        rg.add_color_stop_rgba(0, 1.0, 0.85, 0.55, 0.18)
        rg.add_color_stop_rgba(0.35, 0.02, 0.03, 0.05, 0.15)
        rg.add_color_stop_rgba(1, 0.02, 0.03, 0.05, 0.55)
    ctx.rectangle(0, 0, W, H); ctx.set_source(rg); ctx.fill()


def post(ctx):
    # đáy tối dần (vùng phụ đề), viền tối 4 góc
    g = cairo.LinearGradient(0, 1080, 0, 1700)
    g.add_color_stop_rgba(0, 0.05, 0.055, 0.065, 0.0)
    g.add_color_stop_rgba(0.45, 0.05, 0.055, 0.065, 0.72)
    g.add_color_stop_rgba(1, 0.035, 0.037, 0.045, 1.0)
    ctx.rectangle(0, 1080, W, H - 1080); ctx.set_source(g); ctx.fill()
    ctx.rectangle(0, 1700, W, 220); ctx.set_source_rgb(0.035, 0.037, 0.045); ctx.fill()
    rg = cairo.RadialGradient(540, 760, 380, 540, 860, 1250)
    rg.add_color_stop_rgba(0, 0, 0, 0, 0)
    rg.add_color_stop_rgba(1, 0, 0, 0, 0.78)
    ctx.rectangle(0, 0, W, H); ctx.set_source(rg); ctx.fill()


def dust(ctx, t, n=26):
    import random
    rnd = random.Random(5)
    for i in range(n):
        x = (rnd.uniform(0, W) + t * rnd.uniform(-8, 8)) % W
        y = (rnd.uniform(0, 1250) - t * rnd.uniform(4, 14)) % 1250
        ctx.set_source_rgba(1, 0.95, 0.8, 0.10 + 0.08 * math.sin(t * 2 + i))
        ctx.arc(x, y, rnd.uniform(1.2, 2.6), 0, 6.3); ctx.fill()


def render_world(ctx, sc, t, lt, dur, xf):
    typ = sc.get('type', 'stage')
    names = []  # (screen_x, screen_y, name)
    if typ == 'insert':
        fn = ve.INSERTS.get(sc.get('prop'), ve.ins_ho_so)
        fn(ctx, lt, sc.get('popts') or {})
        return 'insert', names
    if typ == 'board':
        ve.draw_board(ctx, lt, {})
        return 'board', names
    bgname = ve.draw_bg(ctx, sc.get('bg', 'office'), t, dict(sc.get('opts') or {}, _lt=lt))
    for pr in sc.get('props') or []:
        k = pr.get('k')
        if k == 'motorbike':
            mx = pr.get('x', 540)
            if pr.get('from') is not None:
                mx = pr['from'] + (pr['x'] - pr['from']) * ve.ease(lt / max(0.5, dur * 0.8))
            ve.motorbike(ctx, mx, pr.get('y', ve.FEET), pr.get('s', 1.0), tuple(pr.get('col', (150, 40, 46))), pr.get('face', 1))
        elif k == 'car':
            ve.car(ctx, pr.get('x', 540), pr.get('y', ve.FEET), pr.get('s', 1.0), tuple(pr.get('col', (110, 36, 46))))
        elif k == 'taxi':
            tx = pr.get('x', 540)
            if pr.get('from') is not None:
                tx = pr['from'] + (pr['x'] - pr['from']) * ve.ease(lt / max(0.5, dur * 0.8))
            ve.taxi(ctx, tx, pr.get('y', ve.FEET), pr.get('s', 1.0), pr.get('face', 1), door=pr.get('door', False))
        elif k == 'van':
            vx = pr.get('x', 540)
            if pr.get('from') is not None:
                vx = pr['from'] + (pr['x'] - pr['from']) * ve.ease(lt / max(0.5, dur * 0.8))
            ve.van16(ctx, vx, pr.get('y', ve.FEET), pr.get('s', 1.0), pr.get('face', 1), door=pr.get('door', False))
        elif k == 'bicycle':
            ve.bicycle(ctx, pr.get('x', 540), pr.get('y', ve.FEET), pr.get('s', 1.0), pr.get('face', 1), lt)
        elif k == 'cow':
            ve.cow(ctx, pr.get('x', 540), pr.get('y', ve.FEET), pr.get('s', 1.0), pr.get('face', 1))
        elif k == 'xe_tai':
            vx = pr.get('x', 540)
            if pr.get('from') is not None:
                vx = pr['from'] + (pr['x'] - pr['from']) * ve.ease(lt / max(0.5, dur * 0.8))
            ve.xe_tai(ctx, vx, pr.get('y', ve.FEET + 130), pr.get('s', 0.95), pr.get('face', 1), load=pr.get('load', 0))
        elif k == 'thung_xop':
            ve.thung_xop(ctx, pr.get('x', 540), pr.get('y', ve.FEET), pr.get('s', 0.9), pr.get('tilt', 0.0))
        elif k == 'bao':
            ctx.save(); ve.rr(ctx, pr.get('x', 540) - 120, pr.get('y', ve.FEET) - 90, 240, 90, 40); ve.fs(ctx, (150, 150, 140)); ctx.restore()
    for ex in sc.get('extras') or []:
        ex_y = ex.get('y', ve.FEET - 70)
        ve.puppet(ctx, ex.get('x', 200), ex_y, ex.get('who', 'dan_ong'), ex.get('act', 'wait'), lt + ex.get('x', 0) / 300.0, dur,
                  ex.get('face', 1), ex.get('s', 0.72))
    cast = sorted(sc.get('cast') or [], key=lambda c: c.get('y', ve.FEET))
    for c in cast:
        act = c.get('act', 'wait')
        x = c.get('x', 540)
        first = act.split('>')[0]
        if first in ('walk', 'run', 'sneak', 'flee', 'ride') and c.get('from') is not None:
            nseg = len(act.split('>'))
            k = ve.ease(lt / max(0.4, (dur / nseg) * 0.9))
            x = c['from'] + (x - c['from']) * k
        if first == 'exit' and c.get('to_x') is not None:
            k = ve.ease(lt / max(0.4, dur * 0.85))
            x = x + (c['to_x'] - x) * k
        y = c.get('y', ve.FEET)
        face = c.get('face', 1)
        if c.get('ride') == 'dap':
            ve.bicycle(ctx, x, y, c.get('s', 1.0) * 0.95, face, lt)
            y = y - 120 * c.get('s', 1.0)
        elif c.get('ride'):
            ve.motorbike(ctx, x, y, c.get('s', 1.0) * 0.9, tuple(c.get('bike', (60, 60, 66))), face)
            y = y - 150 * c.get('s', 1.0)
        top = ve.puppet(ctx, x, y, c.get('who', 'canbo'), 'ride' if c.get('ride') else act, lt, dur, face, c.get('s', 1.0))
        if c.get('name'):
            names.append((top[0], top[1], c['name']))
    return bgname, names


def overlay(img, sc, t, lt, spec, xf, names, title_on, end_k):
    d = ImageDraw.Draw(img)
    typ = sc.get('type', 'stage')
    # bảng tên treo trên đầu (chỉ khi đầu nằm trong khung)
    for (wx, wy, nm) in names:
        sx, sy = xf.p(wx, wy - 18)
        ncard = len((sc.get('cards') or [])[:2])
        card_bot = (CARD_Y + 40 + (ncard - 1) * 86 + (80 if title_on else 0)) if ncard else (440 if title_on else 360)
        if 60 < sx < 1020 and card_bot + 30 < sy < 1150:
            f = F(28, 'Bold')
            pw = text_w(d, nm, f, 1) / 2 + 20
            if sx - pw < 24 or sx + pw > 1056:
                continue
            d.line([(sx - 60, sy + 6), (sx, sy - 22), (sx + 60, sy + 6)], fill=(50, 40, 30), width=3)
            d.ellipse([sx - 6, sy - 28, sx + 6, sy - 16], fill=(214, 170, 70))
            plate(d, sx, sy + 26, nm, f, (250, 236, 200), (150, 92, 30), (70, 40, 14), pad=(16, 10), track=1, r=6)
    # chữ trong vật chứng
    if typ == 'insert':
        draw_insert_text(d, sc, lt, xf)
    if typ == 'board':
        draw_board_text(d, sc, lt, xf)
    # nhãn đầu khung
    tag = f"HỒ SƠ VỤ ÁN • {spec.get('part_tag', 'P1')}"
    if not title_on:
        d.rectangle([80, 262, 85, 290], fill=RED)
        draw_tracked(d, (98, 288), tag, F(26, 'Bold'), GRAYT, 3)
        if sc.get('label'):
            draw_tracked(d, (98, 336), sc['label'], F(28, 'Mono'), (220, 180, 70), 2)
    # thẻ chữ vùng trên (tối đa 2)
    cards = (sc.get('cards') or [])[:2]
    yy = CARD_Y + (80 if title_on else 0)
    for c in cards:
        if isinstance(c, str):
            c = {'t': c}
        st = c.get('style', 'dark')
        f = F(38, 'XB')
        if st == 'red':
            box_ = plate(d, 540, yy, c['t'], f, (255, 246, 236), (178, 32, 28), None, pad=(26, 14), track=1)
        elif st == 'gold':
            box_ = plate(d, 540, yy, c['t'], f, (30, 24, 14), (236, 186, 60), None, pad=(26, 14), track=1)
        else:
            box_ = plate(d, 540, yy, c['t'], f, GOLD, (14, 15, 18), (40, 40, 44), pad=(26, 14), track=1)
        if c.get('strike'):
            k = min(1.0, max(0.0, (lt - c.get('strike_at', 0.6)) / 0.35))
            if k > 0:
                x0, y0, x1, y1 = box_
                d.line([(x0 - 8, (y0 + y1) / 2 + 4), (x0 - 8 + (x1 - x0 + 16) * k, (y0 + y1) / 2 - 4)], fill=(220, 40, 34), width=9)
        yy += 86
    # tiêu đề lớn ở cảnh đầu
    if title_on:
        d.rectangle([0, 276, W, 436], fill=(22, 22, 24))
        title = spec.get('series', '').upper()
        f = F(50, 'XB')
        tr = 2
        while text_w(d, title, f, tr) > 980 and f.size > 34:
            f = F(f.size - 2, 'XB')
        w = text_w(d, title, f, tr)
        draw_tracked(d, (540 - w / 2, 352), title, f, (226, 220, 204), tr)
        sub = tag
        f2 = F(28, 'Bold')
        w2 = text_w(d, sub, f2, 4)
        draw_tracked(d, (540 - w2 / 2, 408), sub, f2, (220, 180, 70), 4)
        d.rectangle([0, 432, W, 436], fill=RED)
    if sc.get('_sub_on', True):
        draw_sub(d, sc, t, spec.get('keys'))
    return img


def wtext(d, xf, x, y, s, size, fill, w='Bold', anchor='mm', maxw=None):
    sx, sy = xf.p(x, y)
    f = F(max(10, size * xf.s), w)
    if maxw:
        while d.textlength(s, font=f) > maxw * xf.s and f.size > 12:
            f = F(f.size - 1, w)
    d.text((sx, sy), s, font=f, fill=fill, anchor=anchor)


def draw_insert_text(d, sc, lt, xf):
    prop = sc.get('prop')
    o = sc.get('popts') or {}
    if prop == 'dien_thoai':
        wtext(d, xf, 540, 372, o.get('head', 'TIN NHẮN'), 30, (240, 240, 236), 'XB', maxw=420)
        msgs = o.get('msgs', [])
        y = 440
        shown = int(1 + lt / max(0.4, o.get('every', 0.9))) if o.get('every') else len(msgs)
        for m in msgs[:shown]:
            me = m.get('me', False)
            lines = m['t'].split('|')
            hgt = 44 * len(lines) + 30
            x0, x1 = (380, 760) if me else (320, 700)
            sx0, sy0 = xf.p(x0, y)
            sx1, sy1 = xf.p(x1, y + hgt)
            d.rounded_rectangle([sx0, sy0, sx1, sy1], radius=int(22 * xf.s), fill=(70, 120, 200) if me else (200, 202, 208))
            for q, ln in enumerate(lines):
                wtext(d, xf, (x0 + x1) / 2, y + 38 + q * 44, ln, 30, (255, 255, 255) if me else (28, 28, 30), 'Bold', maxw=350)
            y += hgt + 24
        if o.get('foot'):
            wtext(d, xf, 540, 1080, o['foot'], 24, (110, 110, 116), 'Semi', maxw=440)
    elif prop == 'thong_bao':
        wtext(d, xf, 540, 395, o.get('head', 'TRUY TÌM TUNG TÍCH'), 40, (255, 246, 236), 'XB', maxw=600)
        for q, ln in enumerate(o.get('lines', [])):
            wtext(d, xf, 540, 860 + q * 60, ln, 30, (40, 36, 32), 'Bold', maxw=580)
    elif prop == 'giay_cam_do':
        wtext(d, xf, 540, 427, o.get('head', 'GIẤY CẦM ĐỒ'), 38, (255, 246, 236), 'XB', maxw=560)
    elif prop == 'ho_so':
        wtext(d, xf, 600, 400, o.get('head', 'HỒ SƠ'), 40, (60, 40, 30), 'XB', maxw=420)
    elif prop == 'lich':
        wtext(d, xf, 540, 485, o.get('head', 'THÁNG'), 44, (255, 246, 236), 'XB', maxw=560)
    elif prop in ('nut_ao', 'nu_trang'):
        wtext(d, xf, 540, 448 if prop == 'nut_ao' else 488, o.get('head', 'VẬT CHỨNG'), 28, (255, 246, 236), 'XB', maxw=560)
    elif prop == 'camera':
        wtext(d, xf, 540, 445, o.get('head', 'REC'), 26, (236, 236, 230), 'Mono', maxw=400)
        if o.get('sub'):
            wtext(d, xf, 540, 1040, o['sub'], 28, (150, 230, 210), 'Mono', maxw=560)
    elif prop == 'dep':
        wtext(d, xf, 540, 430, o.get('head', 'VẬT CHỨNG'), 28, (255, 246, 236), 'XB', maxw=560)
    elif prop == 'so_do':
        wtext(d, xf, 540, 430, o.get('head', 'BẢN PHOTO • GIẤY TỜ ĐẤT'), 30, (60, 30, 30), 'XB', maxw=440)
    elif prop == 'bien_ban':
        wtext(d, xf, 540, 790, o.get('word', 'BÁN NHÀ'), 92, (40, 24, 18), 'XB', maxw=560)
    elif prop in ('o_to', 'gieng', 'ong_hut', 'bat_huong', 'vong_tay', 'atm', 'gang_tay', 'vi_nhan', 'so_do_vuc', 'so_do_nha', 'hai_bao', 'ho_nong'):
        if o.get('head'):
            wtext(d, xf, 540, 430, o['head'], 30, (236, 236, 230), 'XB', maxw=560)
    elif prop == 'cam_thu_phi':
        wtext(d, xf, 540, 445, o.get('head', 'TRẠM THU PHÍ • CAM 02'), 26, (236, 236, 230), 'Mono', maxw=560)
        if o.get('plate'):
            wtext(d, xf, 540, 838, o['plate'], 30, (20, 20, 24), 'XB', maxw=130)
        if o.get('sub'):
            wtext(d, xf, 540, 1000, o['sub'], 28, (150, 230, 210), 'Mono', maxw=600)
    elif prop == 'giay_no':
        wtext(d, xf, 540, 450, o.get('head', 'GIẤY NHẬN NỢ'), 40, (40, 30, 30), 'XB', maxw=480)
        if o.get('sum'):
            wtext(d, xf, 540, 560, o['sum'], 46, (150, 30, 30), 'XB', maxw=500)
    elif prop == 'tuong_trinh':
        wtext(d, xf, 540, 428, o.get('head', 'BẢN TƯỜNG TRÌNH'), 36, (246, 240, 228), 'XB', maxw=520)
    elif prop == 'thung_xop':
        if o.get('head'):
            wtext(d, xf, 540, 430, o['head'], 30, (236, 236, 230), 'XB', maxw=560)
    elif prop == 'day_du':
        for (x, y, q) in o.get('txt', []):
            wtext(d, xf, x, y, q, 34, (246, 236, 200), 'XB', maxw=760)
    elif prop == 'dong_ho':
        v = min(1.0, lt / max(0.5, o.get('run', 3.0))) * o.get('to', 8.94)
        wtext(d, xf, 540, 892, f'{v:.2f}'.replace('.', ',') + ' s', 50, (150, 230, 210), 'Mono', maxw=220)
    elif prop == 'ban_do':
        for (x, y, s) in o.get('pins', []):
            wtext(d, xf, x, y, s, 30, (30, 26, 22), 'XB', maxw=360)
    # nhãn vật chứng (ev) dưới vật
    if sc.get('ev'):
        plate(d, 540, 1132, sc['ev'], F(34, 'XB'), GOLD, (14, 15, 18), (40, 40, 44), pad=(22, 12), track=1)
    # dải giấy đánh máy
    for i, key in enumerate(('tag1', 'tag2')):
        if sc.get(key):
            appear = 0.35 + i * 0.6
            if lt < appear:
                continue
            txt = sc[key]
            f = F(26, 'Mono')
            lines = txt.split('|')
            wmax = max(d.textlength(l, font=f) for l in lines)
            hh = 40 * len(lines) + 24
            im = Image.new('RGBA', (int(wmax + 50), int(hh)), (0, 0, 0, 0))
            dd = ImageDraw.Draw(im)
            dd.rectangle([0, 0, im.width - 1, im.height - 1], fill=(232, 230, 222, 245), outline=(40, 40, 40, 255), width=3)
            for q, l in enumerate(lines):
                dd.text((25, 22 + q * 40), l, font=f, fill=(30, 30, 30), anchor='lt')
            im = im.rotate(3 if i == 0 else -2.5, expand=True, resample=Image.BICUBIC)
            px = int(540 - im.width / 2 + (-90 if i == 0 else 90))
            py = int((sc.get('tag_y') or (930 if prop == 'dien_thoai' else 560)) + i * 120)
            d._image.paste(im, (px, py), im)
    # dấu đỏ
    if sc.get('stamp'):
        st_at = sc.get('_stamp_at', 0.8)
        if lt >= st_at:
            k = min(1.0, (lt - st_at) / 0.18)
            sc_ = 1.6 - 0.6 * k
            f = F(int(54 * sc_), 'XB')
            s = sc['stamp']
            tw = d.textlength(s, font=f)
            im = Image.new('RGBA', (int(tw + 60), int(f.size * 1.7)), (0, 0, 0, 0))
            dd = ImageDraw.Draw(im)
            dd.rectangle([4, 4, im.width - 5, im.height - 5], outline=(200, 30, 28, 230), width=7)
            dd.text((im.width / 2, im.height / 2), s, font=f, fill=(200, 30, 28, 230), anchor='mm')
            im = im.rotate(-12, expand=True, resample=Image.BICUBIC)
            d._image.paste(im, (int(540 - im.width / 2 + 120), int(960 - im.height / 2)), im)


def draw_board_text(d, sc, lt, xf):
    cards = sc.get('board_cards') or []
    strike = set(sc.get('board_strike') or [])
    pos = {}
    cur = sc.get('_idx', 0)
    for i, c in enumerate(cards):
        x, y = c.get('x', 540), c.get('y', 800)
        pos[c['t']] = (x, y)
    for l in sc.get('board_links') or []:
        if l['a'] in pos and l['b'] in pos:
            a, b = xf.p(*pos[l['a']]), xf.p(*pos[l['b']])
            k = 1.0 if l.get('born', -1) < cur else min(1.0, max(0.0, (lt - 0.4) / 0.6))
            d.line([a, (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)], fill=(170, 30, 28), width=5)
    for c in cards:
        x, y = c.get('x', 540), c.get('y', 800)
        new = c.get('born', -1) == cur
        if new and lt < 0.15:
            continue
        sx, sy = xf.p(x, y)
        f = F(30, 'XB')
        wv = d.textlength(c['t'], font=f) + 36
        col = (240, 236, 222) if c.get('style') != 'red' else (178, 32, 28)
        fg = (30, 28, 24) if c.get('style') != 'red' else (255, 246, 236)
        d.rectangle([sx - wv / 2, sy - 28, sx + wv / 2, sy + 28], fill=col, outline=(30, 30, 30), width=3)
        d.text((sx, sy), c['t'], font=f, fill=fg, anchor='mm')
        d.ellipse([sx - 8, sy - 38, sx + 8, sy - 22], fill=(170, 30, 28))
        if c['t'] in strike:
            d.line([(sx - wv / 2 - 6, sy + 10), (sx + wv / 2 + 6, sy - 10)], fill=(220, 40, 34), width=8)
            d.line([(sx - wv / 2 - 6, sy - 10), (sx + wv / 2 + 6, sy + 10)], fill=(220, 40, 34), width=8)


def make_frame(spec, scenes, t, end_at, total):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(surf)
    ctx.set_source_rgb(0.035, 0.037, 0.045); ctx.paint()
    if t >= end_at:
        img = Image.frombuffer('RGBA', (W, H), bytes(surf.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB')
        d = ImageDraw.Draw(img)
        k = min(1.0, (t - end_at) / 0.5)
        txt = spec.get('end_text', 'CÒN TIẾP')
        f = F(70, 'XB')
        w = text_w(d, txt, f, 4)
        a = int(255 * k)
        draw_tracked(d, (540 - w / 2, 990), txt, f, (a * 236 // 255, a * 230 // 255, a * 214 // 255), 4)
        d.rectangle([540 - 70 * k, 1022, 540 + 70 * k, 1027], fill=(int(176 * k), int(34 * k), int(30 * k)))
        return img
    i = 0
    for j, sc in enumerate(scenes):
        if sc['t0'] <= t:
            i = j
    sc = scenes[i]
    sc['_idx'] = i
    c0 = scenes[sc['chain']]['t0']
    lt = t - c0
    chain_end = sc['t1']
    for j in range(i + 1, len(scenes)):
        if scenes[j]['chain'] == sc['chain']:
            chain_end = scenes[j]['t1']
        else:
            break
    dur = max(0.8, chain_end - c0)
    # dấu đóng theo câu k của shot
    if sc.get('stamp') is not None:
        ss = sc.get('stamp_s')
        if ss is not None:
            cand = [s for s in scenes if s['shot'] == sc['shot'] and s['bi'] == ss]
            sc['_stamp_at'] = (cand[0]['t0'] - c0) if cand else 0.8
        else:
            sc['_stamp_at'] = max(0.5, (sc['t1'] - sc['t0']) * 0.5) + (sc['t0'] - c0)
    cx, cy, s = cam_params(sc.get('cam', 'wide') if sc.get('type', 'stage') == 'stage' else 'insert', lt, dur)
    if sc.get('type', 'stage') != 'stage':
        s = 0.78 * (1.0 + 0.04 * min(1.0, lt / max(1.0, dur))); cx, cy = 540, 760 - (800 - 960) / s
    ox = oy = 0
    if sc.get('shake'):
        bt = t - sc['t0']
        if bt < 0.9:
            amp = float(sc['shake']) * 9 * (1 - bt / 0.9)
            ox, oy = amp * math.sin(bt * 70), amp * math.cos(bt * 53)
    xf = Xf(cx, cy, s, ox, oy)
    ctx.save()
    ctx.translate(540 + ox, 960 + oy); ctx.scale(s, s); ctx.translate(-cx, -cy)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    bgname, names = render_world(ctx, sc, t, lt, dur, xf)
    ctx.restore()
    if bgname not in ('insert', 'board'):
        light_overlay(ctx, sc, xf, bgname, t)
    else:
        rg = cairo.RadialGradient(540, 760, 200, 540, 760, 1100)
        rg.add_color_stop_rgba(0, 1, 0.9, 0.7, 0.06); rg.add_color_stop_rgba(1, 0, 0, 0, 0.5)
        ctx.rectangle(0, 0, W, H); ctx.set_source(rg); ctx.fill()
    dust(ctx, t)
    post(ctx)
    surf.flush()
    img = Image.frombuffer('RGBA', (W, H), bytes(surf.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB')
    first_shot_end = max(s_['t1'] for s_ in scenes if s_['shot'] == 0)
    title_on = t < min(9.0, first_shot_end)
    sc['_sub_on'] = True
    return overlay(img, sc, t, lt, spec, xf, names, title_on, None)


# ------------------------------------------------------------------ âm thanh
def synth_cliff(n, total, sr=SR):
    t = np.arange(n) / sr
    out = np.zeros(n, np.float32)
    start = max(0.0, total - 15.0)
    # tim đập dồn dần
    tb = start
    period = 1.0
    while tb < total - 0.3:
        for off, g in ((0, 1.0), (0.18, 0.7)):
            i0 = int((tb + off) * sr)
            L = int(0.25 * sr)
            if i0 + L >= n:
                continue
            tt = np.arange(L) / sr
            env = np.exp(-tt * 18)
            out[i0:i0 + L] += (g * np.sin(2 * np.pi * 52 * tt) * env).astype(np.float32) * (0.4 + 0.6 * (tb - start) / 15)
        tb += period
        period = max(0.45, period * 0.95)
    # riser
    i0 = int((total - 5.0) * sr)
    if i0 > 0:
        L = n - i0
        tt = np.arange(L) / sr
        noise = np.random.RandomState(1).randn(L).astype(np.float32)
        noise = np.convolve(noise, np.ones(8) / 8, mode='same')
        out[i0:] += 0.18 * noise * (tt / 5.0) ** 2
    return out


def build_audio(chunks, spans, total, end_at, music_path, cliff, path):
    N = int(total * SR) + SR
    voice = np.zeros(N, np.float32)
    act = np.zeros(N, np.float32)
    for (txt, a, p, d), (s0, s1, t0, t1) in zip(chunks, spans):
        if a is None:
            continue
        i0 = int(t0 * SR)
        seg = a[: N - i0]
        voice[i0:i0 + len(seg)] += seg
        act[i0:i0 + len(seg)] = 1.0
    music = np.zeros(N, np.float32)
    if music_path:
        try:
            m = decode(music_path)
            if len(m):
                reps = int(N / len(m)) + 1
                m = np.tile(m, reps)[:N]
                music = m * float(os.environ.get("MUSIC_GAIN", 0.08))  # 02/01/2027: 0,16 -> 0,08 (chủ: nhạc quá to)
        except Exception as e:
            print('nhac loi', e)
    kl = int(0.3 * SR)
    sm = np.convolve(act, np.ones(kl, np.float32) / kl, mode='same')
    duck = 1.0 - 0.55 * np.clip(sm, 0, 1)  # ~ -7 dB khi có giọng
    tt = np.arange(N) / SR
    fade_in = np.clip(tt / 1.0, 0, 1)
    music = music * duck * fade_in
    # cắt đen: nhạc tắt ở end_at
    music[int(end_at * SR):] *= np.exp(-np.arange(N - int(end_at * SR)) / (0.25 * SR)).astype(np.float32)
    fx = np.zeros(N, np.float32)
    if cliff:
        fx = synth_cliff(N, end_at)
    # impact khi cắt đen
    i0 = int(end_at * SR)
    L = min(int(1.6 * SR), N - i0)
    if L > 0:
        t2 = np.arange(L) / SR
        fx[i0:i0 + L] += (0.8 * np.sin(2 * np.pi * (40 + 40 * np.exp(-t2 * 8)) * t2) * np.exp(-t2 * 2.5)).astype(np.float32)
    mix = voice + music + fx * 0.6
    mix = mix[: int(total * SR)]
    pk = float(np.max(np.abs(mix))) or 1.0
    mix = mix / pk * 0.9
    pcm = (np.clip(np.stack([mix, mix], 1), -1, 1) * 32767).astype('<i2').tobytes()
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm)


# ------------------------------------------------------------------ chính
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


def pick_music(spec):
    mus = spec.get('music') or {}
    url = mus.get('url')
    if not url:
        moods = [sh.get('mood') for sh in spec['shots'] if sh.get('mood')]
        for m in moods:
            if m in mus:
                url = mus[m]; break
    if not url:
        return None
    try:
        return fetch(url, os.path.join(WORK, 'nhac.mp3'))
    except Exception as e:
        print('khong tai duoc nhac', e)
        return None


def grid(paths, out, cols=4, scale=0.3):
    ims = [Image.open(p) for p in paths]
    if not ims:
        return
    w, h = int(W * scale), int(H * scale)
    rows = (len(ims) + cols - 1) // cols
    G = Image.new('RGB', (w * cols, h * rows), (0, 0, 0))
    for i, im in enumerate(ims):
        G.paste(im.resize((w, h)), ((i % cols) * w, (i // cols) * h))
    G.save(out, quality=82)


def main():
    dry = os.environ.get('DRY') == '1'
    os.makedirs(OUT, exist_ok=True); os.makedirs(WORK, exist_ok=True)
    spec = load_spec()
    scenes = expand(spec)
    chunks, spans, voice_end, t_at = timeline(spec, scenes, dry)
    for i, sc in enumerate(scenes):
        nxt = scenes[i + 1]['lpos'] if i + 1 < len(scenes) else None
        sc['t_voice_end'] = t_at(nxt) if nxt is not None else voice_end
    end_at = voice_end + 0.5
    total = end_at + 2.6
    print(f'{len(scenes)} cau, giong {voice_end:.1f}s, tong {total:.1f}s')
    at = os.environ.get('FRAMES_AT')
    if os.environ.get('SENT_FRAMES') == '1':
        paths = []
        for i, sc in enumerate(scenes):
            tt = min(sc['t0'] + 1.7, (sc['t0'] + sc['t1']) / 2 if sc['t1'] - sc['t0'] < 2.2 else sc['t0'] + 1.7)
            p = os.path.join(OUT, f's_{i:02d}.png')
            make_frame(spec, scenes, tt, end_at, total).save(p)
            paths.append(p)
        for g in range(0, len(paths), 12):
            grid(paths[g:g + 12], os.path.join(OUT, f'luoi_{g // 12}.jpg'))
        p = os.path.join(OUT, 'bia.png'); make_frame(spec, scenes, 0.5, end_at, total).save(p)
        json.dump([{'i': i, 't0': round(sc['t0'], 2), 'text': sc['text']} for i, sc in enumerate(scenes)],
                  open(os.path.join(OUT, 'cau.json'), 'w'), ensure_ascii=False, indent=1)
        return
    if at:
        for k, x in enumerate(at.split(',')):
            make_frame(spec, scenes, float(x), end_at, total).save(os.path.join(OUT, f'at_{k:02d}.png'))
        return
    wav = os.path.join(WORK, 'mix.wav')
    build_audio(chunks, spans, total, end_at, pick_music(spec), spec.get('cliff', True), wav)
    nf = int(total * FPS)
    tmp = os.path.join(WORK, 'v.mp4')
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-c:v', 'libx264', '-preset', os.environ.get('X264_PRESET', 'veryfast'), '-crf', '20', '-pix_fmt', 'yuv420p', tmp]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    qc = []
    for fi in range(nf):
        t = fi / FPS
        im = make_frame(spec, scenes, t, end_at, total)
        pr.stdin.write(im.tobytes())
        if fi % (FPS * 6) == 0:
            qc.append(im.resize((270, 480)))
        if fi % (FPS * 20) == 0:
            print(f'  khung {fi}/{nf}', flush=True)
    pr.stdin.close()
    if pr.wait() != 0:
        sys.exit('ffmpeg video loi')
    final = os.path.join(OUT, 'out.mp4')
    r = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                        '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '44100', '-c:a', 'aac', '-b:a', '192k',
                        '-shortest', '-movflags', '+faststart', final])
    if r.returncode != 0:
        sys.exit('ffmpeg ghep loi')
    cols = 6
    rows = (len(qc) + cols - 1) // cols
    G = Image.new('RGB', (270 * cols, 480 * rows))
    for i, im in enumerate(qc):
        G.paste(im, ((i % cols) * 270, (i // cols) * 480))
    G.save(os.path.join(OUT, 'qc.jpg'), quality=80)
    print(f'ok {total:.1f} {nf} frames')


if __name__ == '__main__':
    main()
