"""MOTION (05/12/2026): video giai thich tai chinh kieu "do hoa chuyen dong" doc 9:16 (mau chu gui: nen toi, icon neon,
duong ke tu ve ra, so dem, so do lon dan, may quay zoom/keo ra). Ve hoan toan bang code (SVG -> rsvg), khong can anh AI.

spec: style='motion', format='vertical', tts=True, dao_dien=False, keys=[...], end_note='...',
  shots=[{say, mood, board:'A', cam:[x, y, z], els:[{...}]}]
  - board: cac canh cung board giu lai phan tu cu (so do cong don); doi board -> bang moi.
  - cam: tam may quay (toa do bang, khung 1080x1920 khi z=1), chuyen muot 0,7 s dau canh.
  - els: phan tu hien dung luc giong doc toi tu khoa:
      at: [i, 'tu khoa'] = cau thu i cua canh, luc doc toi tu khoa (uoc theo vi tri chu); at: [i] = dau cau i; at: 0 = dau canh
      t: icon|text|num|chip|line|arrow|bars|chart|ring|cross|check|box
      until: so canh (tinh tu dau video) thi bien mat; id: ten de canh sau doi (to:'...' cho num)
Chu chi nam trong vung an toan SAFE (x 80-940, y 260-1460) - kiem tra o check_safe() truoc khi dung, sai la dung may.
"""
import math, re, os, io, base64, urllib.request, hashlib

W, H = 1080, 1920
F = 'Montserrat'
NEON, RED, WHITE, GOLD, BLUE, GREY = '#d4ff3a', '#ff4a3d', '#ffffff', '#ffc93c', '#3ec7ff', '#8a8f98'
COL = {'neon': NEON, 'red': RED, 'white': WHITE, 'gold': GOLD, 'blue': BLUE, 'grey': GREY}
SAFE = (80, 260, 940, 1460)
CAM_T = .7


def _f(v): return f'{v:.1f}'
def ease(q): q = max(0.0, min(1.0, q)); return q * q * (3 - 2 * q)
def eout(q): q = max(0.0, min(1.0, q)); return 1 - (1 - q) ** 3
def back(q):
    q = max(0.0, min(1.0, q)); c = 1.7
    return 1 + (c + 1) * (q - 1) ** 3 + c * (q - 1) ** 2
def esc(s): return str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
def C(c): return COL.get(c, c or NEON)


DEFS = ('<defs>'
        '<filter id="gl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="7" result="b"/>'
        '<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
        '<filter id="gl2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14" result="b"/>'
        '<feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
        '<radialGradient id="vg" cx="50%" cy="45%" r="75%"><stop offset="55%" stop-color="#000" stop-opacity="0"/>'
        '<stop offset="100%" stop-color="#000" stop-opacity=".75"/></radialGradient>'
        '<pattern id="grid" width="90" height="90" patternUnits="userSpaceOnUse"><path d="M90 0H0V90" fill="none" stroke="#ffffff" stroke-opacity=".035" stroke-width="2"/></pattern>'
        '</defs>')


# ----------------------------------------------------------------- icon (ve net neon, 100x100 quanh tam)
def icon_svg(name, col, sw=6):
    c = C(col); s = f'fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"'
    fd = f'fill="#15171b" stroke="{c}" stroke-width="{sw}" stroke-linejoin="round"'
    if name == 'person':
        return f'<circle cx="0" cy="-30" r="17" {fd}/><path d="M-30 46 V18 Q-30 -6 0 -6 Q30 -6 30 18 V46 Z" {fd}/>'
    if name == 'house':
        return f'<path d="M-44 -2 L0 -42 L44 -2" {s}/><path d="M-34 -10 V42 H34 V-10" {fd}/><rect x="-10" y="14" width="20" height="28" {s}/>'
    if name == 'bank':
        return (f'<path d="M-48 -18 L0 -46 L48 -18 Z" {fd}/><path d="M-44 40 H44" {s}/>'
                + ''.join(f'<path d="M{x} -10 V30" {s}/>' for x in (-30, -10, 10, 30)))
    if name == 'cash':
        return ''.join(f'<rect x="{-46 + d}" y="{-26 - d}" width="92" height="52" rx="6" {fd}/><circle cx="{d}" cy="{-d}" r="12" {s}/>' for d in (12, 6, 0))
    if name == 'coin':
        return f'<ellipse cx="0" cy="0" rx="40" ry="40" {fd}/><ellipse cx="0" cy="0" rx="28" ry="28" {s}/><text x="0" y="12" text-anchor="middle" font-family="{F}" font-weight="800" font-size="34" fill="{c}">đ</text>'
    if name == 'percent':
        return f'<circle cx="0" cy="0" r="44" {fd}/><text x="0" y="17" text-anchor="middle" font-family="{F}" font-weight="900" font-size="52" fill="{c}">%</text>'
    if name == 'bill':
        return f'<path d="M-32 -44 H20 L34 -30 V44 H-32 Z" {fd}/>' + ''.join(f'<path d="M-20 {y} H22" {s}/>' for y in (-18, 0, 18))
    if name == 'calendar':
        return f'<rect x="-40" y="-34" width="80" height="76" rx="8" {fd}/><path d="M-40 -14 H40 M-20 -44 V-26 M20 -44 V-26" {s}/>'
    if name == 'warn':
        return f'<path d="M0 -44 L46 38 H-46 Z" {fd}/><path d="M0 -14 V12" {s}/><circle cx="0" cy="26" r="4" fill="{c}"/>'
    if name == 'lever':
        return f'<path d="M-54 10 L54 -16" {s}/><path d="M0 8 L-16 40 H16 Z" {fd}/>'
    if name == 'chain':
        return ''.join(f'<rect x="{x - 16}" y="-10" width="32" height="20" rx="10" {s}/>' for x in (-36, -12, 12, 36))
    if name == 'clock':
        return f'<circle cx="0" cy="0" r="42" {fd}/><path d="M0 -26 V0 L18 12" {s}/>'
    if name == 'gauge':
        return f'<path d="M-44 20 A44 44 0 0 1 44 20" {s}/><path d="M0 20 L30 -14" stroke="{RED}" stroke-width="{sw}" stroke-linecap="round"/><circle cx="0" cy="20" r="7" fill="{c}"/>'
    if name == 'safe':
        return f'<rect x="-42" y="-40" width="84" height="80" rx="8" {fd}/><circle cx="0" cy="0" r="18" {s}/><path d="M0 -18 V-8" {s}/>'
    if name == 'eye':
        return f'<path d="M-46 0 Q0 -40 46 0 Q0 40 -46 0 Z" {fd}/><circle cx="0" cy="0" r="13" fill="{c}"/>'
    if name == 'question':
        return f'<circle cx="0" cy="0" r="42" {fd}/><text x="0" y="19" text-anchor="middle" font-family="{F}" font-weight="900" font-size="56" fill="{c}">?</text>'
    if name == 'spark':
        return f'<path d="M0 -44 L10 -10 L44 0 L10 10 L0 44 L-10 10 L-44 0 L-10 -10 Z" {fd}/>'
    # 05/12 (video vang tc17): them icon vang / phong thu / co phieu / mat ngu / khoa / dich
    if name == 'goldbar':
        return (f'<path d="M-50 30 L-34 -14 H34 L50 30 Z" fill="#2a2208" stroke="{c}" stroke-width="{sw}" stroke-linejoin="round"/>'
                f'<path d="M-34 -14 L-24 -34 H24 L34 -14" fill="#2a2208" stroke="{c}" stroke-width="{sw}" stroke-linejoin="round"/>'
                f'<path d="M-22 12 H22" {s}/>')
    if name == 'shield':
        return f'<path d="M0 -46 L40 -30 V4 Q40 32 0 48 Q-40 32 -40 4 V-30 Z" {fd}/><path d="M-16 2 L-4 14 L18 -10" {s}/>'
    if name == 'stock':
        return (f'<path d="M-46 40 H46" {s}/><path d="M-40 26 L-20 -4 L-4 14 L16 -26 L40 -6" {s}/>'
                f'<circle cx="16" cy="-26" r="5" fill="{c}"/>')
    if name == 'moon':
        return f'<path d="M14 -42 A44 44 0 1 0 40 16 A34 34 0 1 1 14 -42 Z" {fd}/><path d="M26 -30 h14 l-14 16 h14" {s}/>'
    if name == 'lock':
        return f'<path d="M-22 -8 V-24 Q-22 -44 0 -44 Q22 -44 22 -24 V-8" {s}/><rect x="-36" y="-8" width="72" height="54" rx="8" {fd}/><circle cx="0" cy="16" r="7" fill="{c}"/>'
    if name == 'target':
        return f'<circle cx="0" cy="0" r="42" {fd}/><circle cx="0" cy="0" r="26" {s}/><circle cx="0" cy="0" r="9" fill="{c}"/>'
    if name == 'down':
        return f'<path d="M0 -40 V36 M-24 12 L0 38 L24 12" {s}/>'
    if name == 'up':
        return f'<path d="M0 40 V-36 M-24 -12 L0 -38 L24 -12" {s}/>'
    return f'<circle cx="0" cy="0" r="40" {fd}/>'


# ----------------------------------------------------------------- thoi diem xuat hien
def _sentences(say):
    return [x.strip() for x in re.findall(r'.+?(?:[.!?…]+(?=\s|$)|$)', say) if x.strip()]


def el_time(sh, at, dk):
    """giay (tinh tu dau canh) phan tu xuat hien."""
    if at is None or at == 0: return 0.0
    if isinstance(at, (int, float)): return float(at)
    se = list(sh.get('_sent') or [0.0]); ss = _sentences(sh.get('say', ''))
    i = min(int(at[0]), len(se) - 1)
    a = se[i]; b = se[i + 1] if i + 1 < len(se) else dk - .6
    if len(at) > 1 and at[1] and i < len(ss):
        s = ss[i].lower(); p = s.find(str(at[1]).lower())
        if p < 0: print('motion: khong thay tu khoa', at, 'trong', ss[i][:60]); p = 0
        return a + (b - a) * p / max(1, len(s)) - .1
    return a


# ----------------------------------------------------------------- 05/12: anh that (Gemini) – vat the cat nen / anh trong khung
_IMG = {}


def prep(sp, out):
    """tai anh 1 lan truoc khi chia tien trinh. 'o_*' = vat the tren nen den -> cat nen thanh PNG trong suot; con lai = anh khung."""
    from PIL import Image
    import numpy as np
    names = sorted({e['src'] for sh in sp['shots'] for e in sh.get('els', []) if e.get('t') == 'img'})
    if not names: return
    d = os.path.join(out, 'anh'); os.makedirs(d, exist_ok=True)
    base = (sp.get('img_base') or '').rstrip('/') + '/'
    for name in names:
        p = os.path.join(d, name)
        if not os.path.exists(p):
            for k in range(3):
                try:
                    with urllib.request.urlopen(base + name, timeout=60) as r: open(p, 'wb').write(r.read())
                    break
                except Exception as ex: print('tai anh loi', name, k, type(ex).__name__)
            else: raise SystemExit('khong tai duoc anh ' + name)
        im = Image.open(p).convert('RGB')
        cut = any(e.get('src') == name and e.get('cut', name.split('/')[-1].startswith('o_')) for sh in sp['shots'] for e in sh.get('els', []) if e.get('t') == 'img')
        if cut:
            im.thumbnail((720, 720), Image.LANCZOS); a = np.asarray(im).astype(np.float32)
            lum = np.maximum(a[..., 0], a[..., 1])   # bo qua kenh xanh duong: anh nen den hay co quang xanh
            al = (np.clip((lum - 26) / 50, 0, 1) * np.clip(1 - (a[..., 2] - lum) / 25, 0, 1)) ** .8   # mau xanh duong troi hon -> trong suot
            ys, xs = np.where(al > .15)
            if len(xs):   # cat sat vat the de 'w' = be rong vat the
                y0, y1, x0, x1 = max(0, ys.min() - 6), ys.max() + 7, max(0, xs.min() - 6), xs.max() + 7
                a = a[y0:y1, x0:x1]; al = al[y0:y1, x0:x1]
            rgba = np.dstack([a, al * 255]).astype(np.uint8); b = io.BytesIO(); Image.fromarray(rgba, 'RGBA').save(b, 'PNG', optimize=True)
            _IMG[name] = ('data:image/png;base64,' + base64.b64encode(b.getvalue()).decode(), rgba.shape[1], rgba.shape[0])
        else:
            im.thumbnail((900, 900), Image.LANCZOS); b = io.BytesIO(); im.save(b, 'JPEG', quality=86)
            _IMG[name] = ('data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode(), im.width, im.height)
        print('anh', name, im.size, 'cat nen' if cut else 'khung')


def _img(e, u, op, q):
    """e: src, x, y, w (rong hien thi), cut?, enter: pop|left|right|up|down, col (vien khung), tilt."""
    if e['src'] not in _IMG: return ''
    uri, iw, ih = _IMG[e['src']]; w = e.get('w', 420); h = w * ih / iw; x, y = e.get('x', 540), e.get('y', 900)
    en = e.get('enter', 'pop'); qe = eout(u / .55)
    dx = dy = 0.0; sc = 1.0
    if en == 'pop': sc = q
    elif en == 'left': dx = -700 * (1 - qe)
    elif en == 'right': dx = 700 * (1 - qe)
    elif en == 'up': dy = -500 * (1 - qe)
    elif en == 'down': dy = 600 * (1 - qe)
    ph = (x * .011 + y * .005) % 6.28
    y = y + dy + e.get('bob', 7) * math.sin(u * 1.8 + ph) * min(1, u / .6); x = x + dx
    rot = e.get('tilt', 0) + 1.2 * math.sin(u * 1.3 + ph)
    cut = e.get('cut', e['src'].split('/')[-1].startswith('o_'))
    tr = f'translate({_f(x)} {_f(y)}) rotate({rot:.2f}) scale({sc:.3f})'
    if cut:   # vat the: anh sang nen + bong mo duoi
        return (f'<g transform="{tr}" opacity="{op:.3f}"><ellipse cx="0" cy="{_f(h * .46)}" rx="{_f(w * .36)}" ry="{_f(w * .05)}" fill="#000" opacity=".55"/>'
                f'<image href="{uri}" x="{_f(-w / 2)}" y="{_f(-h / 2)}" width="{_f(w)}" height="{_f(h)}"/></g>')
    kb = 1.0 + .06 * min(1, u / 6)   # anh khung: zoom cham ben trong
    cid = 'c' + hashlib.md5(f'{e["src"]}{x:.0f}'.encode()).hexdigest()[:8]
    c = C(e.get('col', 'white'))
    return (f'<g transform="{tr}" opacity="{op:.3f}"><clipPath id="{cid}"><rect x="{_f(-w / 2)}" y="{_f(-h / 2)}" width="{_f(w)}" height="{_f(h)}" rx="22"/></clipPath>'
            f'<rect x="{_f(-w / 2 + 10)}" y="{_f(-h / 2 + 16)}" width="{_f(w)}" height="{_f(h)}" rx="22" fill="#000" opacity=".6"/>'
            f'<g clip-path="url(#{cid})"><image href="{uri}" x="{_f(-w / 2 * kb)}" y="{_f(-h / 2 * kb)}" width="{_f(w * kb)}" height="{_f(h * kb)}" preserveAspectRatio="xMidYMid slice"/></g>'
            f'<rect x="{_f(-w / 2)}" y="{_f(-h / 2)}" width="{_f(w)}" height="{_f(h)}" rx="22" fill="none" stroke="{c}" stroke-width="5" filter="url(#gl)"/></g>')


# ----------------------------------------------------------------- 05/12: nen song – hat sang troi, khung goc ve ra moi bang
def _particles(tv):
    o = []
    for i in range(34):
        r_ = (i * 7919) % 1000 / 1000; r2 = (i * 104729) % 1000 / 1000; r3 = (i * 1299709) % 1000 / 1000
        x = (r_ * 1080 + 18 * math.sin(tv * .4 + i)) % 1080; y = (1920 - ((r2 * 1920 + tv * (18 + 40 * r3)) % 2000)) + 40
        a = .10 + .25 * (.5 + .5 * math.sin(tv * 1.7 + i * 1.3))
        col = NEON if i % 3 == 0 else (GOLD if i % 3 == 1 else '#ffffff')
        o.append(f'<circle cx="{_f(x)}" cy="{_f(y)}" r="{_f(1.6 + 2.6 * r3)}" fill="{col}" opacity="{a:.3f}"/>')
    return ''.join(o)


def _deco(ts, seed):
    """2 khung goc vuong mau do tu ve ra o dau moi bang (kieu mau chu gui)."""
    q = ease(ts / .8); o = []
    ys = 330 + (seed * 37) % 120; yb = 1380 - (seed * 53) % 100
    for (x0, y0, dx, dy) in ((150, ys, 1, 1), (930, yb, -1, -1)):
        L1, L2 = 160 * q, 90 * q
        o.append(f'<path d="M{_f(x0)} {_f(y0 + dy * L2)} V{_f(y0)} H{_f(x0 + dx * L1)}" fill="none" stroke="{RED}" stroke-width="4" opacity=".75" filter="url(#gl)"/>')
    return ''.join(o)


# ----------------------------------------------------------------- ve 1 phan tu
def _txt(x, y, s, fs, col, anchor='middle', weight=800, op=1.0, glow=False):
    return (f'<text x="{_f(x)}" y="{_f(y)}" text-anchor="{anchor}" font-family="{F}" font-weight="{weight}" font-size="{fs}" '
            f'fill="{C(col)}" opacity="{op:.3f}"' + (' filter="url(#gl)"' if glow else '') + f'>{esc(s)}</text>')


def _fmt_num(v, dec):
    s = f'{v:,.{dec}f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
    return s


def draw(e, u, fade=1.0):
    """u = giay tinh tu luc phan tu xuat hien (>=0)."""
    t = e['t']; x, y = e.get('x', 540), e.get('y', 900); col = e.get('col', 'neon')
    q = back(u / .38); qe = eout(u / .5)
    op = min(1.0, u / .18) * fade
    if t == 'img':
        return _img(e, u, op, q)
    if t == 'icon':
        s = e.get('s', 1.0) * (q if e.get('pop', True) else 1)
        ph = (x * .013 + y * .007) % 6.28; y = y + 5 * math.sin(u * 2.1 + ph) * min(1, u / .6)   # 05/12: troi nhe lien tuc
        g = f'<g transform="translate({_f(x)} {_f(y)}) scale({s:.3f})" opacity="{op:.3f}" filter="url(#gl)">{icon_svg(e["name"], col, e.get("sw", 6))}</g>'
        if e.get('label'):
            g += _txt(x, y + 78 * e.get('s', 1.0) + e.get('fs', 40) * .35, e['label'], e.get('fs', 40), e.get('lcol', 'white'), op=op)
        return g
    if t == 'text':
        sc = q if e.get('pop', True) else 1.0
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({sc:.3f})">'
                + _txt(0, 0, e['s'], e.get('fs', 64), col, e.get('anchor', 'middle'), e.get('w', 800), op, e.get('glow', True)) + '</g>')
    if t == 'num':   # so dem len: from -> to (doi so sau 'to_at' giay neu co), dang '{v} TỶ'
        a, b = float(e.get('from', 0)), float(e['to']); dur = e.get('dur', .9)
        v = a + (b - a) * eout(u / dur)
        s = e.get('fmt', '{v}').replace('{v}', _fmt_num(v, e.get('dec', 0)))
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({(q if e.get("pop", True) else 1):.3f})">'
                + _txt(0, 0, s, e.get('fs', 110), col, e.get('anchor', 'middle'), 900, op, True) + '</g>')
    if t == 'chip':   # nhan nen do / vang chu trang - cau hoi chuong
        fs = e.get('fs', 40); s = e['s']; lines = s.split('|'); wd = max(len(l) for l in lines) * fs * .64 + 44; ht = len(lines) * fs * 1.22 + 22
        sc = .6 + .4 * q; bg = C(e.get('bg', 'red')); fc = e.get('fc', '#ffffff')
        o = f'<g transform="translate({_f(x)} {_f(y)}) scale({sc:.3f})" opacity="{op:.3f}"><rect x="{_f(-wd / 2)}" y="{_f(-ht / 2)}" width="{_f(wd)}" height="{_f(ht)}" rx="10" fill="{bg}"/>'
        for j, l in enumerate(lines):
            o += _txt(0, -ht / 2 + 11 + fs * 1.22 * j + fs * .98, l, fs, fc, op=1)
        return o + '</g>'
    if t in ('line', 'arrow'):   # duong neon tu ve ra theo cac diem
        pts = [list(p) for p in e['pts']]
        # 05/12: duong thang tuyet doi (ngang/doc) co bbox cao/rong 0 -> filter glow lam bien mat ca duong -> lech 1px
        if len({p[1] for p in pts}) == 1: pts[-1][1] += 1
        if len({p[0] for p in pts}) == 1: pts[-1][0] += 1
        L = sum(math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1))
        dr = L * (1 - ease(u / e.get('dur', .7)))
        d = 'M' + ' L'.join(f'{_f(a)} {_f(b)}' for a, b in pts)
        dash = f' stroke-dasharray="14 12"' if e.get('dash') else f' stroke-dasharray="{_f(L)} {_f(L)}" stroke-dashoffset="{_f(dr)}"'
        o = f'<path d="{d}" fill="none" stroke="{C(col)}" stroke-width="{e.get("sw", 7)}" stroke-linecap="round" stroke-linejoin="round"{dash} opacity="{op:.3f}" filter="url(#gl)"/>'
        if t in ('arrow', 'line') and dr < 1 and not e.get('dash') and e.get('spark', t == 'arrow'):   # 05/12: chấm sáng chạy dọc đường
            ft = ((u - e.get('dur', .7)) * .55) % 1.0; acc = 0.0; want = ft * L
            for i in range(len(pts) - 1):
                sl = math.dist(pts[i], pts[i + 1])
                if acc + sl >= want:
                    r_ = (want - acc) / max(1e-6, sl); px = pts[i][0] + (pts[i + 1][0] - pts[i][0]) * r_; py = pts[i][1] + (pts[i + 1][1] - pts[i][1]) * r_
                    o += f'<circle cx="{_f(px)}" cy="{_f(py)}" r="{_f(e.get("sw", 7) * 1.3)}" fill="#ffffff" opacity="{op * .9:.3f}" filter="url(#gl2)"/>'
                    break
                acc += sl
        if t == 'arrow' and dr < 1:
            (x0, y0), (x1, y1) = pts[-2], pts[-1]; a = math.atan2(y1 - y0, x1 - x0); hl = e.get('head', 26)
            o += (f'<path d="M{_f(x1 - hl * math.cos(a - .5))} {_f(y1 - hl * math.sin(a - .5))} L{_f(x1)} {_f(y1)} L{_f(x1 - hl * math.cos(a + .5))} {_f(y1 - hl * math.sin(a + .5))}" '
                  f'fill="none" stroke="{C(col)}" stroke-width="{e.get("sw", 7)}" stroke-linecap="round" stroke-linejoin="round" opacity="{op:.3f}" filter="url(#gl)"/>')
        return o
    if t == 'bars':   # cot so sanh: vals, labels, cols, max
        vals = e['vals']; n = len(vals); bw = e.get('bw', 120); gap = e.get('gap', 70); hmax = e.get('h', 360); mx = e.get('max', max(vals))
        x0 = x - (n * bw + (n - 1) * gap) / 2; o = f'<g opacity="{op:.3f}">'
        o += f'<path d="M{_f(x0 - 30)} {_f(y)} H{_f(x0 + n * bw + (n - 1) * gap + 30)}" stroke="{GREY}" stroke-width="4"/>'
        for j, v in enumerate(vals):
            hq = hmax * v / mx * eout((u - .15 * j) / .8); cx = x0 + j * (bw + gap)
            cc = C((e.get('cols') or ['neon'] * n)[j])
            o += f'<rect x="{_f(cx)}" y="{_f(y - hq)}" width="{bw}" height="{_f(max(0, hq))}" rx="6" fill="{cc}" fill-opacity=".22" stroke="{cc}" stroke-width="5" filter="url(#gl)"/>'
            if e.get('tops') and hq > 4: o += _txt(cx + bw / 2, y - hq - 18, e['tops'][j], e.get('tfs', 40), cc, op=min(1, (u - .15 * j) / .5))
            if e.get('labels'): o += _txt(cx + bw / 2, y + 48, e['labels'][j], e.get('lfs', 32), 'white')
        return o + '</g>'
    if t == 'ring':   # vong tron chia phan: parts=[(ti le, mau)]
        r = e.get('r', 150); acc = 0.0; o = f'<g transform="translate({_f(x)} {_f(y)}) rotate(-90)" opacity="{op:.3f}">'
        prog = ease(u / 1.0); L = 2 * math.pi * r
        for frac, cc in e['parts']:
            seg = max(0.0, min(frac, prog - acc))
            if seg > 0: o += f'<circle r="{r}" fill="none" stroke="{C(cc)}" stroke-width="{e.get("sw", 34)}" stroke-dasharray="{_f(L * seg)} {_f(L)}" stroke-dashoffset="{_f(-L * acc)}" filter="url(#gl)"/>'
            acc += frac
        return o + '</g>'
    if t == 'cross':
        s = e.get('s', 60) * q
        if u < .45: x = x + 9 * math.sin(u * 70) * (1 - u / .45)   # 05/12: rung khi gach
        return f'<g transform="translate({_f(x)} {_f(y)})" opacity="{op:.3f}" filter="url(#gl)"><path d="M{-s} {-s} L{s} {s} M{s} {-s} L{-s} {s}" stroke="{RED}" stroke-width="{e.get("sw", 12)}" stroke-linecap="round"/></g>'
    if t == 'check':
        s = e.get('s', 50) * q
        return f'<g transform="translate({_f(x)} {_f(y)})" opacity="{op:.3f}" filter="url(#gl)"><path d="M{-s} 0 L{-s * .3} {s * .7} L{s} {-s * .7}" fill="none" stroke="{C(col)}" stroke-width="{e.get("sw", 12)}" stroke-linecap="round" stroke-linejoin="round"/></g>'
    if t == 'box':   # khung chu nhat (vien neon / dut net), co nhan
        w_, h_ = e['w'], e['h']; d = ' stroke-dasharray="16 12"' if e.get('dash') else ''
        o = f'<rect x="{_f(x - w_ / 2)}" y="{_f(y - h_ / 2)}" width="{w_}" height="{h_}" rx="14" fill="{e.get("fill", "#15171b")}" stroke="{C(col)}" stroke-width="5"{d} opacity="{op:.3f}"/>'
        if e.get('s'): o += _txt(x, y + e.get('fs', 38) * .36, e['s'], e.get('fs', 38), e.get('fc', col), op=op)
        return o
    return ''


# ----------------------------------------------------------------- kiem vung an toan (chu)
def _text_boxes(e):
    """[(x0,y0,x1,y1)] cac khoi chu cua phan tu, toa do bang."""
    x, y = e.get('x', 540), e.get('y', 900); t = e['t']
    def tb(s, fs, cx, cy, anchor='middle'):
        w = len(s) * fs * .62
        x0 = cx - w / 2 if anchor == 'middle' else (cx if anchor == 'start' else cx - w)
        return (x0, cy - fs * .8, x0 + w, cy + fs * .25)
    if t == 'text': return [tb(e['s'], e.get('fs', 64), x, y, e.get('anchor', 'middle'))]
    if t == 'num':
        s = e.get('fmt', '{v}').replace('{v}', _fmt_num(max(abs(float(e.get('from', 0))), abs(float(e['to']))), e.get('dec', 0)))
        return [tb(s, e.get('fs', 110), x, y, e.get('anchor', 'middle'))]
    if t == 'chip':
        fs = e.get('fs', 40); ls = e['s'].split('|'); wd = max(len(l) for l in ls) * fs * .64 + 44; ht = len(ls) * fs * 1.22 + 22
        return [(x - wd / 2, y - ht / 2, x + wd / 2, y + ht / 2)]
    if t == 'icon' and e.get('label'):
        fs = e.get('fs', 40); return [tb(e['label'], fs, x, y + 78 * e.get('s', 1.0) + fs * .35)]
    if t == 'box' and e.get('s'): return [tb(e['s'], e.get('fs', 38), x, y + e.get('fs', 38) * .36)]
    if t == 'bars':
        n = len(e['vals']); bw = e.get('bw', 120); gap = e.get('gap', 70); x0 = x - (n * bw + (n - 1) * gap) / 2; o = []
        mx = e.get('max', max(e['vals']))
        for j in range(n):
            cx = x0 + j * (bw + gap) + bw / 2
            if e.get('labels'): o.append(tb(e['labels'][j], e.get('lfs', 32), cx, y + 48))
            if e.get('tops'): o.append(tb(e['tops'][j], e.get('tfs', 40), cx, y - e.get('h', 360) * e['vals'][j] / mx - 18))
        return o
    return []


def check_safe(sp):
    """moi chu dang hien trong canh k, nhin qua may quay dich cua canh k, phai nam trong SAFE."""
    bad = []
    live = {}
    for k, sh in enumerate(sp['shots']):
        if k == 0 or sh.get('board') != sp['shots'][k - 1].get('board'): live = {}
        for e in sh.get('els', []): live[e.get('id') or id(e)] = (k, e)
        cx, cy, z = sh.get('cam', [540, 900, 1.0])
        for kk, e in live.values():
            if e.get('until') is not None and e['until'] <= k: continue
            for x0, y0, x1, y1 in _text_boxes(e):
                X0, X1 = (x0 - cx) * z + 540, (x1 - cx) * z + 540; Y0, Y1 = (y0 - cy) * z + 960, (y1 - cy) * z + 960
                if X1 < 0 or X0 > W or Y1 < 0 or Y0 > H: continue   # ngoai khung han (may dang zoom cho khac) thi khong sao
                if X0 < SAFE[0] - 2 or X1 > SAFE[2] + 2 or Y0 < SAFE[1] - 2 or Y1 > SAFE[3] + 2:
                    bad.append(f'canh {k} phan tu {e.get("t")} "{e.get("s") or e.get("label") or e.get("fmt") or ""}" -> ({X0:.0f},{Y0:.0f})-({X1:.0f},{Y1:.0f})')
    return bad


# ----------------------------------------------------------------- khung hinh
def _cam(sp, k, ts, st):
    sh = sp['shots'][k]; tgt = sh.get('cam', [540, 900, 1.0])
    same = k > 0 and sp['shots'][k - 1].get('board') == sh.get('board')
    if same and ts < CAM_T:
        pv = sp['shots'][k - 1].get('cam', [540, 900, 1.0]); q = ease(ts / CAM_T)
        cx, cy, z = (pv[i] + (tgt[i] - pv[i]) * q for i in range(3))
    else:
        cx, cy, z = tgt
        if not same and ts < .9: z = z * (1.10 - .10 * eout(ts / .9))   # bang moi: dap vao
        if not same and k > 0 and ts < .42: cx = cx - 640 * (1 - eout(ts / .42))   # 05/12: luot ngang vao bang moi
    return cx, cy, z * (1 + .012 * ts)   # may luon troi rat nhe


def frame_svg(fi, M):
    G = M.G; sp, st, ends, D, LEAD, TAIL = G['sp'], G['st'], G['ends'], G['D'], G['LEAD'], G['TAIL']
    tt = fi / M.FPS; tv = tt - LEAD; shots = sp['shots']; n = len(shots)
    k = max(i for i in range(n) if st[i] <= max(0.0, tv)); sh = shots[k]; ts = max(0.0, tv - st[k])
    bd = sh.get('board'); k0 = k
    while k0 > 0 and shots[k0 - 1].get('board') == bd: k0 -= 1
    cx, cy, z = _cam(sp, k, ts, st)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">', DEFS,
         f'<rect width="{W}" height="{H}" fill="#0d0f12"/>']
    o.append(f'<g transform="translate(540 960) scale({z:.4f}) translate({_f(-cx)} {_f(-cy)})">')
    o.append(f'<rect x="-3000" y="-3000" width="7000" height="8000" fill="url(#grid)"/>')
    if sp.get('deco', True): o.append(_deco(max(0.0, tv) - st[k0], k0))
    for j in range(k0, k + 1):
        shj = shots[j]; dj = max(.5, ends[j] - st[j])
        for e in shj.get('els', []):
            t0 = st[j] + el_time(shj, e.get('at'), dj)
            if max(0.0, tv) < t0: continue
            un = e.get('until')
            fade = 1.0
            if un is not None:
                if k >= un: continue
                if un == k + 1 and tv > ends[k] - .35: fade = max(0.0, (ends[k] - tv) / .35)
            o.append(draw(e, max(0.0, tv) - t0 + (10.0 if (t0 == 0 and j == 0 and not e.get('pop', True)) else 0.0), fade))
    o.append('</g>')
    if sp.get('particles', True): o.append(_particles(max(0.0, tv)))
    if k0 == k and k > 0 and ts < .3:   # 05/12: vet sang ngang khi luot sang bang moi
        o.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#ffffff" opacity="{(1 - ts / .3) * .10:.3f}"/>')
    o.append(f'<rect width="{W}" height="{H}" fill="url(#vg)"/>')
    end = tt >= D - TAIL
    if end:
        q = ease((tt - (D - TAIL)) / 1.0)
        o.append(f'<rect width="{W}" height="{H}" fill="#000" opacity="{q * .92:.3f}"/>')
        if sp.get('end_note'):
            words = sp['end_note'].split(); l1 = ' '.join(words[:len(words) // 2]); l2 = ' '.join(words[len(words) // 2:])
            o.append(_txt(540, 900, l1, 34, '#bbbbbb', weight=600, op=q) + _txt(540, 950, l2, 34, '#bbbbbb', weight=600, op=q))
    o.append('</svg>')
    return ''.join(o)


def sfx(sp, st, ends, LEAD):
    """tieng 'pop' nho khi icon/chip/so bat ra, 'whoosh' khi doi bang."""
    ev = []
    for k, sh in enumerate(sp['shots']):
        dk = max(.5, ends[k] - st[k])
        if k == 0 or sh.get('board') != sp['shots'][k - 1].get('board'): ev.append((LEAD + st[k], 'whoosh', .35))
        for e in sh.get('els', []):
            if e['t'] in ('icon', 'chip', 'num', 'check', 'cross') and e.get('pop', True):
                ev.append((LEAD + st[k] + el_time(sh, e.get('at'), dk), 'pop', .22 if e['t'] != 'chip' else .35))
    return ev
