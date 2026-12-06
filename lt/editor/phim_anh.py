"""PHIM ANH (01/12/2026): video tai lieu tai chinh 16:9 tu anh AI tinh + chuyen dong may quay (Ken Burns).

Chu: kenh tai chinh "Dark Financial Documentary" – anh Gemini (W72/W66 -> nhanh cp-assets), giong Nhat Khoa, phu de, nhac nen.
spec: style='anh', format='landscape', dao_dien=False, tts=True, img_base='<raw url thu muc anh>',
  shots=[{say, img:'s01.jpg', move:'in|out|left|right|up|down', cap:'CHU TREN MAN HINH', cap_at:<so cau>, cap_col:'gold|red|white', mood}]
Khong ve chu/so bang AI: moi chu tren hinh la lop chu o day.
"""
import base64, io, json, math, os, urllib.request

W, H = 1920, 1080
F = 'Be Vietnam Pro'
GOLD, RED, WHITE = '#e8c15a', '#e0483a', '#ffffff'
_IMG = {}


def _f(v): return f'{v:.1f}'


def ease(q): q = max(0.0, min(1.0, q)); return q * q * (3 - 2 * q)


def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def prep(sp, out):
    """tai anh 1 lan (truoc khi chia tien trinh), thu ve 1920 rong, luu jpg."""
    from PIL import Image
    d = os.path.join(out, 'anh'); os.makedirs(d, exist_ok=True)
    base = sp['img_base'].rstrip('/') + '/'
    for name in sorted({x for s in sp['shots'] for x in (s.get('img'), s.get('img2')) if x}):
        p = os.path.join(d, name.rsplit('.', 1)[0] + '.jpg')
        if os.path.exists(p): continue
        for k in range(3):
            try:
                with urllib.request.urlopen(base + name, timeout=60) as r: raw = r.read()
                break
            except Exception as ex:
                print('tai anh loi', name, k, type(ex).__name__)
        else:
            raise SystemExit('khong tai duoc anh ' + name)
        im = Image.open(io.BytesIO(raw)).convert('RGB')
        s = max(W / im.width, H / im.height) * 1.0
        im = im.resize((max(W, int(im.width * s)), max(H, int(im.height * s))), Image.LANCZOS)
        im.save(p, quality=88)
        print('anh', name, im.size)
    if sp.get('look') == 'vetay': prep_vetay(sp, out)


def _uri(out, name):
    if name not in _IMG:
        p = os.path.join(out, 'anh', name.rsplit('.', 1)[0] + '.jpg')
        _IMG[name] = 'data:image/jpeg;base64,' + base64.b64encode(open(p, 'rb').read()).decode()
    return _IMG[name]


def _layer(out, sh, u, k, op=1.0):
    """anh 1 canh o tien do u (0..1) cua canh: zoom/pan nhe, khong bao gio dung yen."""
    mv = sh.get('move') or ('in', 'out', 'left', 'right')[k % 4]
    q = ease(u) * .6 + u * .4
    z, dx, dy = 1.06, 0.0, 0.0
    if mv == 'in': z = 1.04 + .12 * q
    elif mv == 'out': z = 1.16 - .12 * q
    elif mv == 'left': z, dx = 1.12, 70 - 140 * q
    elif mv == 'right': z, dx = 1.12, -70 + 140 * q
    elif mv == 'up': z, dy = 1.12, 40 - 80 * q
    elif mv == 'down': z, dy = 1.12, -40 + 80 * q
    tr = f'translate({_f(W / 2 + dx)} {_f(H / 2 + dy)}) scale({z:.4f}) translate({-W / 2} {-H / 2})'
    return (f'<g opacity="{op:.3f}" transform="{tr}"><image href="{_uri(out, sh["img"])}" x="0" y="0" width="{W}" height="{H}" '
            f'preserveAspectRatio="xMidYMid slice"/></g>')


def _cap(sh, ts):
    t = sh.get('cap')
    if not t: return ''
    se = sh.get('_sent') or [0.0]; i = int(sh.get('cap_at', 0)); a = (se[i] if i < len(se) else 0.0) + .15
    if ts < a: return ''
    q = ease((ts - a) / .35); col = {'gold': GOLD, 'red': RED, 'white': WHITE}.get(sh.get('cap_col', 'gold'), GOLD)
    rows = t.split('|'); fs = int(sh.get('cap_fs', 78))
    while max(len(r) for r in rows) * fs * .62 > 1500 and fs > 44: fs -= 4
    y0 = 200 if sh.get('cap_pos') != 'mid' else H / 2 - (len(rows) - 1) * fs * .6
    sc = 1.08 - .08 * q
    o = [f'<g opacity="{q:.3f}" transform="translate({W / 2} {_f(y0)}) scale({sc:.3f}) translate({-W / 2} {_f(-y0)})">']
    for j, r in enumerate(rows):
        o.append(f'<text x="{W / 2}" y="{_f(y0 + j * fs * 1.2)}" text-anchor="middle" font-family="{F}" font-weight="800" font-size="{fs}" '
                 f'fill="{col}" stroke="#000" stroke-opacity=".85" stroke-width="{_f(fs * .12)}" paint-order="stroke" letter-spacing="2">{esc(r)}</text>')
    o.append('</g>')
    return ''.join(o)


def _keys(txt, keys):
    """to vang cum tu khoa trong phu de."""
    out, i, low = [], 0, txt.lower()
    while i < len(txt):
        hit = next((k for k in keys if low.startswith(k.lower(), i)), None)
        if hit:
            out.append(f'<tspan fill="{GOLD}">{esc(txt[i:i + len(hit)])}</tspan>'); i += len(hit)
        else:
            j = i + 1
            while j < len(txt) and not any(low.startswith(k.lower(), j) for k in keys): j += 1
            out.append(esc(txt[i:j])); i = j
    return ''.join(out)


def _sub(M, txt, keys):
    txt = txt.replace('~', '\u00a0')   # doc_so noi so + don vi bang '~' (khong ngat dong)
    keys = [k.replace(' ', '\u00a0') if any(c.isdigit() for c in k) else k for k in keys] + list(keys)
    lines = M.split_lines(txt, 48); fs = 50
    while max(len(l) for l in lines) * fs * .55 > 1640 and fs > 38: fs -= 2
    lh = fs * 1.32; y1 = H - 70; y0 = y1 - lh * (len(lines) - 1)
    o = []
    for j, l in enumerate(lines):
        o.append(f'<text x="{W / 2}" y="{_f(y0 + j * lh)}" text-anchor="middle" font-family="{F}" font-weight="700" font-size="{fs}" '
                 f'fill="#fff" stroke="#000" stroke-opacity=".9" stroke-width="{_f(fs * .16)}" paint-order="stroke" xml:space="preserve">{_keys(l, keys)}</text>')
    return ''.join(o)


DEFS = (f'<defs><radialGradient id="vg" cx="50%" cy="50%" r="75%"><stop offset="55%" stop-color="#000" stop-opacity="0"/>'
        f'<stop offset="100%" stop-color="#000" stop-opacity=".78"/></radialGradient>'
        f'<linearGradient id="bt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0"/>'
        f'<stop offset="1" stop-color="#000" stop-opacity=".7"/></linearGradient></defs>')

XF = .45   # mo chong cheo giua 2 canh


def frame_svg(fi, M):
    if M.G['sp'].get('look') == 'vetay': return frame_vetay(fi, M)
    G = M.G; sp, st, ends, D, LEAD, TAIL, subs = G['sp'], G['st'], G['ends'], G['D'], G['LEAD'], G['TAIL'], G['subs']
    out = M.OUT
    tt = fi / M.FPS; tv = tt - LEAD; n = len(sp['shots'])
    k = max(i for i in range(n) if st[i] <= max(0.0, tv)); sh = sp['shots'][k]
    ts = max(0.0, tv - st[k]); dk = max(.5, ends[k] - st[k])
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">', DEFS, f'<rect width="{W}" height="{H}" fill="#000"/>']
    if k > 0 and ts < XF:   # canh truoc mo dan
        pk = sp['shots'][k - 1]; pd = max(.5, ends[k - 1] - st[k - 1])
        o.append(_layer(out, pk, min(1.0, (tv - st[k - 1]) / pd), k - 1))
        o.append(_layer(out, sh, ts / dk, k, ease(ts / XF)))
    else:
        o.append(_layer(out, sh, ts / dk, k))
    if sh.get('img2'):   # canh dai: doi sang anh thu 2 o giua canh (mo chong)
        a2 = float(sh.get('img2_at', .5)) * dk
        if ts > a2:
            s2 = dict(sh, img=sh['img2'], move=sh.get('move2', 'in'))
            o.append(_layer(out, s2, (ts - a2) / max(.5, dk - a2), k + 1, ease((ts - a2) / XF)))
    o.append(f'<rect width="{W}" height="{H}" fill="url(#vg)"/><rect y="{H - 330}" width="{W}" height="330" fill="url(#bt)"/>')
    end = tt >= D - TAIL
    if not end: o.append(_cap(sh, ts))
    cur = next((s for s in subs if s[0] - .05 <= tv < s[1] + .1), None)
    if cur and not end: o.append(_sub(M, cur[2], sp.get('keys', [])))
    if tt < .35: o.append(f'<rect width="{W}" height="{H}" fill="#000" opacity="{1 - tt / .35:.3f}"/>')
    if end:
        q = ease((tt - (D - TAIL)) / 1.2)
        o.append(f'<rect width="{W}" height="{H}" fill="#000" opacity="{q:.3f}"/>')
        if sp.get('end_note'):
            o.append(f'<text x="{W / 2}" y="{H / 2}" text-anchor="middle" font-family="{F}" font-weight="600" font-size="34" fill="#bbb" opacity="{q:.3f}">{esc(sp["end_note"])}</text>')
    o.append('</svg>')
    return ''.join(o)


# ======================= KIEU VE TAY (look='vetay', chu chot 01/12) =======================
# Anh AI net muc den tren giay, diem vang kim -> "ban tay cam but ve dan" theo ban do thoi gian T (cum net trai -> phai).
PAPER = (244, 240, 228)
INKC = '#1d1b19'
HF = 'Patrick Hand'
_TM, _FR, _HAND = {}, {}, {}


def _comp_time(ink):
    """ink: mang bool (h, w) o luoi 1/4. Tra T (0..1) cho moi diem muc: tung cum net ve lan luot trai -> phai, trong cum tren -> duoi."""
    import numpy as np
    h, w = ink.shape; cs = 8
    gh, gw = (h + cs - 1) // cs, (w + cs - 1) // cs
    cell = np.zeros((gh, gw), bool)
    for i in range(gh):
        for j in range(gw):
            cell[i, j] = ink[i * cs:(i + 1) * cs, j * cs:(j + 1) * cs].any()
    lab = -np.ones((gh, gw), int); comps = []
    for i in range(gh):
        for j in range(gw):
            if cell[i, j] and lab[i, j] < 0:
                st = [(i, j)]; lab[i, j] = len(comps); cells = []
                while st:
                    a, b = st.pop(); cells.append((a, b))
                    for da in (-1, 0, 1):
                        for db in (-1, 0, 1):
                            x, y = a + da, b + db
                            if 0 <= x < gh and 0 <= y < gw and cell[x, y] and lab[x, y] < 0:
                                lab[x, y] = len(comps); st.append((x, y))
                comps.append(cells)
    T = np.zeros((h, w), np.float32)
    if not comps: return T
    info = []
    for k, cells in enumerate(comps):
        ys = [c[0] for c in cells]; xs = [c[1] for c in cells]
        info.append((sum(xs) / len(xs) + .25 * sum(ys) / len(ys), k, len(cells), min(ys), max(ys), min(xs), max(xs)))
    info.sort()
    wts = [max(1.0, n) ** .6 for _, _, n, *_ in info]; tot = sum(wts); t0 = 0.0
    rng = np.random.default_rng(3)
    yy, xx = np.mgrid[0:h, 0:w]
    for (_, k, n, y0, y1, x0, x1), wt in zip(info, wts):
        span = wt / tot
        m = np.kron((lab == k).astype(np.uint8), np.ones((cs, cs), np.uint8))[:h, :w].astype(bool)
        Y0, Y1, X0, X1 = y0 * cs, (y1 + 1) * cs, x0 * cs, (x1 + 1) * cs
        loc = .7 * (yy - Y0) / max(1, Y1 - Y0) + .3 * (xx - X0) / max(1, X1 - X0)
        T[m] = t0 + span * np.clip(loc[m] + rng.normal(0, .03, m.sum()), 0, 1)
        t0 += span
    return T


def prep_vetay(sp, out):
    """anh ve tay: dua nen giay ve dung mau PAPER, tinh ban do thoi gian ve + duong di cua ngoi but."""
    import numpy as np
    from PIL import Image, ImageFilter
    d = os.path.join(out, 'anh')
    for name in sorted({x for s in sp['shots'] for x in (s.get('img'), s.get('img2')) if x}):
        p = os.path.join(d, name.rsplit('.', 1)[0] + '.jpg'); tp = p[:-4] + '_t.png'; fp = p[:-4] + '_f.json'
        if os.path.exists(tp): continue
        im = np.asarray(Image.open(p).convert('RGB')).astype(np.float32)
        h, w, _ = im.shape
        border = np.concatenate([im[:20].reshape(-1, 3), im[-20:].reshape(-1, 3), im[:, :20].reshape(-1, 3), im[:, -20:].reshape(-1, 3)])
        bg = np.median(border, 0)
        im = np.clip(im * (np.array(PAPER, np.float32) / np.maximum(bg, 1)), 0, 255)
        Image.fromarray(im.astype(np.uint8)).save(p, quality=90)
        sm = np.asarray(Image.fromarray(im.astype(np.uint8)).resize((w // 4, h // 4), Image.BILINEAR)).astype(np.float32)
        diff = np.abs(sm - np.array(PAPER, np.float32)).max(2)
        ink = diff > 28
        T = _comp_time(ink)
        T[~ink] = 0.0
        # vung giay quanh net: lay T lon nhat lan can (de mau to/bong hien cung net)
        Ti = Image.fromarray((T * 250 + 3).astype(np.uint8) * ink.astype(np.uint8)).filter(ImageFilter.MaxFilter(5))
        Ti.resize((w, h), Image.BILINEAR).save(tp)
        Tn = np.asarray(Ti).astype(np.float32) / 255.0
        fr = []
        for i in range(101):
            q = i / 100.0; sel = (T > q - .03) & (T <= q) & ink
            if sel.sum() < 3: fr.append(fr[-1] if fr else [w / 2, h / 2]); continue
            ys, xs = np.nonzero(sel); fr.append([float(xs.mean() * 4), float(ys.mean() * 4)])
        json.dump(fr, open(fp, 'w'))
        print('ve tay', name, int(ink.sum()), 'diem muc')


def _hand(out):
    if 'u' not in _HAND:
        from PIL import Image
        import numpy as np
        src = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ent', 'editor', 'wb', 'hand.png')
        im = Image.open(src).convert('RGB'); a = np.asarray(im).astype(np.int16)
        alpha = np.clip((255 - a.min(2)) * 6, 0, 255).astype(np.uint8)   # nen trang -> trong suot
        rgba = np.dstack([a.astype(np.uint8), alpha]); hp = os.path.join(out, 'anh', '_hand.png')
        Image.fromarray(rgba, 'RGBA').resize((560, 560)).save(hp)
        _HAND['u'] = 'data:image/png;base64,' + base64.b64encode(open(hp, 'rb').read()).decode()
    return _HAND['u']


def _tmap(out, name):
    if name not in _TM:
        b = os.path.join(out, 'anh', name.rsplit('.', 1)[0])
        _TM[name] = 'data:image/png;base64,' + base64.b64encode(open(b + '_t.png', 'rb').read()).decode()
        _FR[name] = json.load(open(b + '_f.json'))
    return _TM[name]


def _draw_layer(out, name, tl, dk, k, z0=1.0):
    """1 anh ve dan: tl = giay tu luc bat dau ve, dk = do dai doan."""
    dur = max(1.3, min(3.4, dk * .7)); p = max(0.0, min(1.0, tl / dur)); p = 1 - (1 - p) ** 1.6
    after = max(0.0, tl - dur); z = z0 + .05 * ease(after / max(1.0, dk - dur))
    tr = f'translate({W / 2} {H / 2}) scale({z:.4f}) translate({-W / 2} {-H / 2})'
    kk = 18.0; ic = kk * (p + .02)
    o = [f'<defs><filter id="tf{k}" color-interpolation-filters="linearRGB"><feComponentTransfer>'
         f'<feFuncR type="linear" slope="{-kk}" intercept="{ic:.3f}"/><feFuncG type="linear" slope="{-kk}" intercept="{ic:.3f}"/>'
         f'<feFuncB type="linear" slope="{-kk}" intercept="{ic:.3f}"/></feComponentTransfer></filter>'
         f'<mask id="mk{k}" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><image href="{_tmap(out, name)}" x="0" y="0" width="{W}" height="{H}" preserveAspectRatio="none" filter="url(#tf{k})"/></mask></defs>']
    o.append(f'<g transform="{tr}"><image href="{_uri(out, name)}" x="0" y="0" width="{W}" height="{H}" preserveAspectRatio="xMidYMid slice" mask="url(#mk{k})"/></g>')
    if p < 1.0:   # ban tay cam but o dau net dang ve
        fr = _FR[name]; i = min(100, int(p * 100)); x, y = fr[i]
        x = W / 2 + (x - W / 2) * z; y = H / 2 + (y - H / 2) * z
        jx = 6 * math.sin(tl * 23); jy = 5 * math.cos(tl * 19)
        o.append(f'<image href="{_hand(out)}" x="{_f(x - 90 + jx)}" y="{_f(y - 275 + jy)}" width="560" height="560"/>')
    elif after < .5:   # tay rut ra khoi khung
        fr = _FR[name]; x, y = fr[-1]; q = ease(after / .5)
        o.append(f'<image href="{_hand(out)}" x="{_f(x - 90 + 500 * q)}" y="{_f(y - 275 + 700 * q)}" width="560" height="560"/>')
    return ''.join(o)


def _cap_vt(sh, ts):
    t = sh.get('cap')
    if not t: return ''
    se = sh.get('_sent') or [0.0]; i = int(sh.get('cap_at', 0)); a = (se[i] if i < len(se) else 0.0) + .2
    if ts < a: return ''
    q = min(1.0, (ts - a) / .9)   # chu hien dan nhu dang viet
    rows = t.split('|'); fs = int(sh.get('cap_fs', 84))
    while max(len(r) for r in rows) * fs * .5 > 1500 and fs > 48: fs -= 4
    col = '#c0392b' if sh.get('cap_col') == 'red' else INKC
    o = [f'<defs><clipPath id="cw"><rect x="0" y="0" width="{_f(W * q)}" height="{H}"/></clipPath></defs><g clip-path="url(#cw)">']
    for j, r in enumerate(rows):
        y = 118 + j * fs * 1.1; ln = len(r) * fs * .46
        o.append(f'<path d="M{_f(W / 2 - ln / 2 - 20)},{_f(y + 14)} Q{W / 2},{_f(y + 4)} {_f(W / 2 + ln / 2 + 20)},{_f(y + 12)}" stroke="#e2b23a" stroke-width="{_f(fs * .42)}" stroke-linecap="round" fill="none" opacity=".75"/>')
        o.append(f'<text x="{W / 2}" y="{_f(y)}" text-anchor="middle" font-family="{HF}" font-size="{fs}" fill="{col}">{esc(r)}</text>')
    o.append('</g>')
    return ''.join(o)


def _sub_vt(M, txt, keys):
    txt = txt.replace('~', ' ')
    keys = [k.replace(' ', ' ') if any(c.isdigit() for c in k) else k for k in keys] + list(keys)
    lines = M.split_lines(txt, 50); fs = 48
    while max(len(l) for l in lines) * fs * .55 > 1640 and fs > 36: fs -= 2
    lh = fs * 1.3; y1 = H - 52; y0 = y1 - lh * (len(lines) - 1)
    return ''.join(f'<text x="{W / 2}" y="{_f(y0 + j * lh)}" text-anchor="middle" font-family="{F}" font-weight="700" font-size="{fs}" '
                   f'fill="{INKC}" stroke="rgb{PAPER}" stroke-width="{_f(fs * .22)}" paint-order="stroke" xml:space="preserve">'
                   f'{_keys(l, keys).replace(GOLD, "#b8860b")}</text>' for j, l in enumerate(lines))


def frame_vetay(fi, M):
    G = M.G; sp, st, ends, D, LEAD, TAIL, subs = G['sp'], G['st'], G['ends'], G['D'], G['LEAD'], G['TAIL'], G['subs']
    out = M.OUT
    tt = fi / M.FPS; tv = tt - LEAD; n = len(sp['shots'])
    k = max(i for i in range(n) if st[i] <= max(0.0, tv)); sh = sp['shots'][k]
    ts = max(0.0, tv - st[k]); dk = max(.5, ends[k] - st[k])
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">', f'<rect width="{W}" height="{H}" fill="rgb{PAPER}"/>']
    end = tt >= D - TAIL
    if sh.get('img2') and ts > float(sh.get('img2_at', .5)) * dk:
        a2 = float(sh.get('img2_at', .5)) * dk
        o.append(_draw_layer(out, sh['img2'], ts - a2, dk - a2, 2))
    else:
        o.append(_draw_layer(out, sh['img'], ts, dk if not sh.get('img2') else float(sh.get('img2_at', .5)) * dk, 1))
    if k > 0 and ts < .25:   # trang giay moi lat sang
        o.append(f'<rect x="{_f(-W + W * ease(ts / .25) * 0)}" width="{W}" height="{H}" fill="rgb{PAPER}" opacity="{1 - ts / .25:.3f}"/>')
    if not end: o.append(_cap_vt(sh, ts))
    cur = next((s for s in subs if s[0] - .05 <= tv < s[1] + .1), None)
    if cur and not end: o.append(_sub_vt(M, cur[2], sp.get('keys', [])))
    if end:
        q = ease((tt - (D - TAIL)) / 1.0)
        o.append(f'<rect width="{W}" height="{H}" fill="rgb{PAPER}" opacity="{q:.3f}"/>')
        if sp.get('end_note'):
            o.append(f'<text x="{W / 2}" y="{H / 2}" text-anchor="middle" font-family="{HF}" font-size="46" fill="{INKC}" opacity="{q:.3f}">{esc(sp["end_note"])}</text>')
    o.append('</svg>')
    return ''.join(o)
