"""Hinh minh hoa theo TUNG CAU cho may dung lich su (29/11 chu: "noi gi phai thay nay" – quan Tong ben kia song, cam cay...).
Linh nho (mini) ve nhe de dung hang tram nguoi/khung. Moi ham tra ve svg; toa do man hinh 1080x1920.
"""
import math
import random

INK = '#2a211b'


def _f(v): return f'{v:.1f}'


def mini(x, y, s, col='#4a4a52', helm='#3a3a42', face=1, ph=0.0, spear=True, run=False, skin='#e0b08a', lie=False, bowed=False):
    """linh nho cao ~100*s px (chan cham y). ph: pha buoc chan."""
    if lie:
        return (f'<rect x="{_f(x - 45 * s)}" y="{_f(y - 14 * s)}" width="{_f(80 * s)}" height="{_f(16 * s)}" rx="{_f(7 * s)}" fill="{col}" stroke="{INK}" stroke-width="{_f(max(1.5, 3 * s))}"/>'
                f'<circle cx="{_f(x + 46 * s)}" cy="{_f(y - 12 * s)}" r="{_f(11 * s)}" fill="{skin}" stroke="{INK}" stroke-width="{_f(max(1.5, 3 * s))}"/>')
    sw = math.sin(ph * 2 * math.pi) * (16 if run else 9) * s; lw = max(1.4, 2.6 * s)
    lean = (8 if run else 0) * face * s + (10 * face * s if bowed else 0)
    hx, hy = x + lean, y - 82 * s
    o = [f'<path d="M{_f(x)},{_f(y - 38 * s)} L{_f(x + sw)},{_f(y)} M{_f(x)},{_f(y - 38 * s)} L{_f(x - sw)},{_f(y)}" stroke="{INK}" stroke-width="{_f(lw * 2.4)}" stroke-linecap="round"/>',
         f'<path d="M{_f(x - 14 * s)},{_f(y - 36 * s)} L{_f(hx - 11 * s)},{_f(hy + 12 * s)} L{_f(hx + 11 * s)},{_f(hy + 12 * s)} L{_f(x + 14 * s)},{_f(y - 36 * s)}Z" fill="{col}" stroke="{INK}" stroke-width="{_f(lw)}" stroke-linejoin="round"/>',
         f'<circle cx="{_f(hx)}" cy="{_f(hy)}" r="{_f(11 * s)}" fill="{skin}" stroke="{INK}" stroke-width="{_f(lw)}"/>',
         f'<path d="M{_f(hx - 13 * s)},{_f(hy - 1 * s)} Q{_f(hx)},{_f(hy - 22 * s)} {_f(hx + 13 * s)},{_f(hy - 1 * s)}Z" fill="{helm}" stroke="{INK}" stroke-width="{_f(lw)}"/>',
         f'<circle cx="{_f(hx + face * 5 * s)}" cy="{_f(hy + 2 * s)}" r="{_f(max(1.0, 1.8 * s))}" fill="{INK}"/>',
         f'<path d="M{_f(x - 12 * s)},{_f(y - 50 * s)} L{_f(x + 12 * s)},{_f(y - 50 * s)}" stroke="#2a211b" stroke-width="{_f(4 * s)}" opacity=".7"/>']
    if spear:
        a = -75 if not run else -35
        ex = hx + face * 30 * s + math.cos(math.radians(a)) * 0; ux, uy = math.cos(math.radians(a)) * face, math.sin(math.radians(a))
        bx, by = hx + face * 16 * s, hy + 26 * s
        o.append(f'<path d="M{_f(bx - ux * 40 * s)},{_f(by - uy * 40 * s)} L{_f(bx + ux * 80 * s)},{_f(by + uy * 80 * s)}" stroke="{INK}" stroke-width="{_f(lw * 1.2)}" stroke-linecap="round"/>'
                 f'<path d="M{_f(bx + ux * 80 * s)},{_f(by + uy * 80 * s)} l{_f(ux * 14 * s - uy * 5 * s)},{_f(uy * 14 * s + ux * 5 * s)} l{_f(uy * 10 * s)},{_f(-ux * 10 * s)}Z" fill="#c9c9c9" stroke="{INK}" stroke-width="{_f(lw * .6)}"/>')
    return ''.join(o)


def banner(x, y, h, s, t, col, ph=0.0):
    w = math.sin(t * 5 + ph) * 6 * s
    return (f'<path d="M{_f(x)},{_f(y)} L{_f(x)},{_f(y - h)}" stroke="{INK}" stroke-width="{_f(3 * s)}"/>'
            f'<path d="M{_f(x)},{_f(y - h)} l{_f(40 * s)},{_f(4 * s + w)} l{_f(-6 * s)},{_f(18 * s)} l{_f(-34 * s)},{_f(-4 * s)}Z" fill="{col}" stroke="{INK}" stroke-width="{_f(1.8 * s)}"/>')


def army(t, cam, k=.4, y0=1048, rows=3, n=26, q=1.0, col='#4a4a52', helm='#3a3a42', ban='#3a3a42', s0=.34, gap=46):
    """dai quan dung kin bo xa (q 0..1 = do 'lan' tu trai sang phai)."""
    o = []; r = random.Random(5)
    for j in range(rows):
        s = s0 + j * .06; y = y0 + j * 14
        for i in range(n):
            x = -40 + i * gap + (j % 2) * gap / 2 + r.uniform(-6, 6) - cam * k
            if x > -60 + (1220 * q): continue
            o.append(mini(x, y, s, col, helm, -1, (t * .3 + i * .17) % 1 * 0, True))
        if j == 0:
            for i in range(0, n, 4):
                x = -20 + i * gap - cam * k
                if x <= -60 + 1220 * q: o.append(banner(x, y - 30 * s, 70 * s / .34 * .34 + 50, 1.0, t, ban, i))
    return ''.join(o)


def runners(t, cam, x0, x1, y, n, s, dur, col='#4a4a52', helm='#3a3a42', face=None, t0=0.0, skin='#e0b08a', spear=True, run=True, s_k=.08):
    """nhom linh chay tu x0 -> x1 trong dur giay."""
    o = []; face = face or (1 if x1 > x0 else -1)
    for i in range(n):
        q = max(0.0, min(1.0, (t - t0 - i * .25) / dur))
        if t - t0 - i * .25 < 0: continue
        x = x0 + (x1 - x0) * q + (i % 3) * 30 * face * -1 - cam; yy = y + (i % 3) * 18
        o.append(mini(x, yy, s * (1 + (i % 3) * s_k), col, helm, face, (t * (2.2 if run else 1.1) + i * .3) % 1, spear, run, skin))
    return ''.join(o)


def buffalo(x, y, s, t, face=1, walk=True):
    """con trau kieu tranh Dong Ho: than den xam, sung cong, buoc cham."""
    ph = (t * .9) % 1 if walk else 0; sw = math.sin(ph * 2 * math.pi) * 10 * s; f = face
    body = '#4a4a50'
    o = []
    for lx, d in ((-60, sw), (-30, -sw), (45, -sw), (70, sw)):   # 4 chan
        o.append(f'<path d="M{_f(x + f * lx * s)},{_f(y - 50 * s)} L{_f(x + f * lx * s + d)},{_f(y)}" stroke="{INK}" stroke-width="{_f(18 * s)}" stroke-linecap="round"/>'
                 f'<path d="M{_f(x + f * lx * s)},{_f(y - 50 * s)} L{_f(x + f * lx * s + d)},{_f(y)}" stroke="{body}" stroke-width="{_f(11 * s)}" stroke-linecap="round"/>')
    o.append(f'<ellipse cx="{_f(x)}" cy="{_f(y - 78 * s)}" rx="{_f(95 * s)}" ry="{_f(44 * s)}" fill="{body}" stroke="{INK}" stroke-width="{_f(4 * s)}"/>')
    o.append(f'<path d="M{_f(x - f * 60 * s)},{_f(y - 100 * s)} q{_f(f * 40 * s)},{_f(-10 * s)} {_f(f * 90 * s)},{_f(-6 * s)}" stroke="#6a6a72" stroke-width="{_f(5 * s)}" fill="none"/>')   # vet sang lung
    o.append(f'<path d="M{_f(x - f * 92 * s)},{_f(y - 90 * s)} q{_f(-f * 20 * s)},{_f(20 * s)} {_f(-f * 10 * s)},{_f(50 * s)}" stroke="{INK}" stroke-width="{_f(4 * s)}" fill="none"/>')   # duoi
    hx, hy = x + f * 100 * s, y - 92 * s
    o.append(f'<ellipse cx="{_f(hx)}" cy="{_f(hy)}" rx="{_f(30 * s)}" ry="{_f(24 * s)}" fill="{body}" stroke="{INK}" stroke-width="{_f(4 * s)}"/>')
    o.append(f'<ellipse cx="{_f(hx + f * 22 * s)}" cy="{_f(hy + 10 * s)}" rx="{_f(14 * s)}" ry="{_f(10 * s)}" fill="#8a7a72" stroke="{INK}" stroke-width="{_f(3 * s)}"/>')
    o.append(f'<path d="M{_f(hx - f * 14 * s)},{_f(hy - 18 * s)} q{_f(-f * 40 * s)},{_f(-30 * s)} {_f(-f * 10 * s)},{_f(-56 * s)} M{_f(hx + f * 10 * s)},{_f(hy - 20 * s)} q{_f(f * 30 * s)},{_f(-34 * s)} {_f(f * 2 * s)},{_f(-58 * s)}" stroke="{INK}" stroke-width="{_f(9 * s)}" fill="none" stroke-linecap="round"/>'
             f'<path d="M{_f(hx - f * 14 * s)},{_f(hy - 18 * s)} q{_f(-f * 40 * s)},{_f(-30 * s)} {_f(-f * 10 * s)},{_f(-56 * s)} M{_f(hx + f * 10 * s)},{_f(hy - 20 * s)} q{_f(f * 30 * s)},{_f(-34 * s)} {_f(f * 2 * s)},{_f(-58 * s)}" stroke="#e8dcc0" stroke-width="{_f(5 * s)}" fill="none" stroke-linecap="round"/>')
    o.append(f'<circle cx="{_f(hx + f * 6 * s)}" cy="{_f(hy - 4 * s)}" r="{_f(3.5 * s)}" fill="{INK}"/>')
    return ''.join(o), (x - f * 70 * s, y - 70 * s)   # diem buoc day cay (vai trau)


def plough(x_hitch, y_hitch, x_hand, y_hand, y_ground, s):
    """cai cay go: day noi trau -> bap cay -> luoi cay cam dat, tay cam o (x_hand,y_hand)."""
    bx, by = x_hand + (x_hitch - x_hand) * .45, y_ground - 10 * s
    o = [f'<path d="M{_f(x_hitch)},{_f(y_hitch)} L{_f(bx)},{_f(by - 30 * s)}" stroke="#8a6a3a" stroke-width="{_f(4 * s)}"/>',
         f'<path d="M{_f(x_hand)},{_f(y_hand)} Q{_f(bx - (x_hitch - x_hand) * .05)},{_f(by - 60 * s)} {_f(bx)},{_f(by)} L{_f(bx + (x_hitch - x_hand) * .12)},{_f(y_ground + 6 * s)}" stroke="{INK}" stroke-width="{_f(14 * s)}" fill="none" stroke-linecap="round"/>',
         f'<path d="M{_f(x_hand)},{_f(y_hand)} Q{_f(bx - (x_hitch - x_hand) * .05)},{_f(by - 60 * s)} {_f(bx)},{_f(by)} L{_f(bx + (x_hitch - x_hand) * .12)},{_f(y_ground + 6 * s)}" stroke="#a07a4a" stroke-width="{_f(8 * s)}" fill="none" stroke-linecap="round"/>',
         f'<path d="M{_f(bx + (x_hitch - x_hand) * .12 - 6 * s)},{_f(y_ground)} l{_f(30 * s * (1 if x_hitch > x_hand else -1))},{_f(8 * s)} l{_f(-26 * s * (1 if x_hitch > x_hand else -1))},{_f(4 * s)}Z" fill="#9a9a9a" stroke="{INK}" stroke-width="2"/>']
    return ''.join(o)


def furrows(x0, x1, y, cam):
    return ''.join(f'<path d="M{_f(x0 - cam)},{_f(y + j * 12)} L{_f(x1 - cam)},{_f(y + j * 12)}" stroke="#7a5a3a" stroke-width="5" stroke-opacity=".55"/>' for j in range(3))


def so_linh(q, x=540, y=600, hl=True, F='Be Vietnam Pro, Inter, DejaVu Sans', title='SỔ LÍNH'):
    """so linh: cuon giay mo ra, cac dong ten viet muc, 1 dong khoanh do 'BẠN'."""
    if q <= 0: return ''
    w = 620; h = 360 * q
    o = [f'<g opacity="{min(1, q * 2):.2f}"><rect x="{x - w / 2}" y="{y}" width="{w}" height="{_f(h)}" fill="#efe1b8" stroke="{INK}" stroke-width="4"/>',
         f'<rect x="{x - w / 2 - 16}" y="{y - 14}" width="{w + 32}" height="24" rx="12" fill="#79553B" stroke="{INK}" stroke-width="3"/>',
         f'<rect x="{x - w / 2 - 16}" y="{_f(y + h - 10)}" width="{w + 32}" height="24" rx="12" fill="#79553B" stroke="{INK}" stroke-width="3"/>']
    if q > .7:
        o.append(f'<text x="{x}" y="{y + 60}" font-family="{F}" font-weight="800" font-size="40" fill="#8F3029" text-anchor="middle">{title}</text>')
        r = random.Random(9)
        for j in range(5):
            yy = y + 110 + j * 46
            o.append(f'<path d="M{x - 240},{yy} ' + ' '.join(f'q{r.randint(8, 16)},{r.randint(-8, 8)} {r.randint(18, 30)},0' for _ in range(14)) + f'" stroke="{INK}" stroke-width="4" fill="none" opacity=".75"/>')
        if hl:
            o.append(f'<ellipse cx="{x - 60}" cy="{y + 202}" rx="230" ry="30" fill="none" stroke="#c4281f" stroke-width="6"/>'
                     f'<text x="{x + 230}" y="{y + 214}" font-family="{F}" font-weight="800" font-size="34" fill="#c4281f" text-anchor="middle">BẠN</text>')
    o.append('</g>')
    return ''.join(o)


def mound(cam, k, y, q, x0=-60, x1=1140):
    """luy dat dang dap cao dan (q 0..1)."""
    h = 20 + 70 * q
    return (f'<path d="M{_f(x0 - cam * k)},{_f(y)} Q{_f((x0 + x1) / 2 - cam * k)},{_f(y - h * 1.3)} {_f(x1 - cam * k)},{_f(y)}Z" fill="#9a7a4a" stroke="{INK}" stroke-width="3"/>'
            + ''.join(f'<path d="M{_f(x0 + i * 90 - cam * k)},{_f(y - h * .5)} l30,-6" stroke="{INK}" stroke-opacity=".35" stroke-width="3"/>' for i in range(14)))


def porters(t, cam, y, n=4, s=.9, x0=60, gap=260):
    """nguoi ganh dat (quang ganh 2 thung) di qua lai."""
    o = []
    for i in range(n):
        q = ((t * .08 + i / n) % 1); fc = 1 if i % 2 == 0 else -1
        x = (x0 + q * 1000) if fc > 0 else (x0 + 1000 - q * 1000); x += -cam
        o.append(mini(x, y + (i % 2) * 20, s, '#79553B', '#3a2a1e', fc, (t * 1.4 + i * .3) % 1, False, False, '#d9a070'))
        hx, hy = x, y + (i % 2) * 20 - 100 * s
        o.append(f'<path d="M{_f(hx - 60 * s)},{_f(hy)} L{_f(hx + 60 * s)},{_f(hy)}" stroke="{INK}" stroke-width="{_f(5 * s)}"/>')
        for d in (-1, 1):
            o.append(f'<path d="M{_f(hx + d * 55 * s)},{_f(hy)} L{_f(hx + d * 55 * s)},{_f(hy + 40 * s)}" stroke="{INK}" stroke-width="2"/>'
                     f'<path d="M{_f(hx + d * 55 * s - 18 * s)},{_f(hy + 40 * s)} l{_f(36 * s)},0 l{_f(-6 * s)},{_f(26 * s)} l{_f(-24 * s)},0Z" fill="#c4a060" stroke="{INK}" stroke-width="2.5"/>'
                     f'<ellipse cx="{_f(hx + d * 55 * s)}" cy="{_f(hy + 40 * s)}" rx="{_f(18 * s)}" ry="{_f(7 * s)}" fill="#8a6a3a"/>')
    return ''.join(o)


def stake_tiers(q, cam, k=1.15, y=1600):
    """3 tang coc tre vat nhon o tien canh, hien tung tang (q 0..3)."""
    o = []
    for tier in range(3):
        a = max(0.0, min(1.0, q - tier))
        if a <= 0: continue
        yy = y + tier * 110; hh = (150 + tier * 40) * a
        for i in range(16):
            x = -40 + i * 75 + tier * 30 - cam * k; ang = (-1) ** i * 8
            o.append(f'<path d="M{_f(x - 14)},{_f(yy)} L{_f(x + math.sin(math.radians(ang)) * hh)},{_f(yy - hh)} L{_f(x + 14)},{_f(yy)}Z" fill="#c9a86a" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
                     f'<path d="M{_f(x - 6)},{_f(yy - hh * .3)} l12,0" stroke="{INK}" stroke-width="2"/>')
        o.append(f'<path d="M-50,{_f(yy - 50 * a)} L1130,{_f(yy - 60 * a)}" stroke="{INK}" stroke-width="7"/><path d="M-50,{_f(yy - 50 * a)} L1130,{_f(yy - 60 * a)}" stroke="#8a6a3a" stroke-width="3"/>')
    return ''.join(o)


def ruler(q, x0=560, y0=1075, y1=1232, F='Be Vietnam Pro, Inter, DejaVu Sans'):
    """thuoc do be rong song (tu bo bac xuong bo nam)."""
    if q <= 0: return ''
    yy = y0 + (y1 - y0) * q
    o = [f'<path d="M{x0},{y0} L{x0},{_f(yy)}" stroke="#ffd400" stroke-width="7" stroke-dasharray="16 10"/>',
         f'<path d="M{x0 - 22},{y0} l44,0" stroke="#ffd400" stroke-width="7"/>']
    if q >= 1:
        o.append(f'<path d="M{x0 - 22},{y1} l44,0" stroke="#ffd400" stroke-width="7"/>'
                 f'<text x="{x0 + 40}" y="{(y0 + y1) / 2 + 16}" font-family="{F}" font-weight="800" font-size="44" fill="#ffd400" stroke="{INK}" stroke-width="6" paint-order="stroke">&gt; 100 m</text>')
    return ''.join(o)


def letter(x, y, q, F='Be Vietnam Pro, Inter, DejaVu Sans', t='HÒA'):
    """thu giang hoa (cuon nho) bay/mo ra canh nhan vat."""
    if q <= 0: return ''
    h = 170 * q
    return (f'<g opacity="{min(1, q * 2):.2f}"><rect x="{x - 90}" y="{y}" width="180" height="{_f(h)}" fill="#efe1b8" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="{x - 104}" y="{y - 12}" width="208" height="20" rx="10" fill="#8F3029" stroke="{INK}" stroke-width="3"/>'
            f'<rect x="{x - 104}" y="{_f(y + h - 8)}" width="208" height="20" rx="10" fill="#8F3029" stroke="{INK}" stroke-width="3"/>'
            + (f'<text x="{x}" y="{y + 70}" font-family="{F}" font-weight="800" font-size="{40 if len(t) <= 4 else 28}" fill="#8F3029" text-anchor="middle">{t}</text>'
               f'<path d="M{x - 60},{y + 105} l120,0 M{x - 60},{y + 135} l100,0" stroke="{INK}" stroke-width="4" opacity=".7"/>' if q > .8 else '') + '</g>')


def thang_long(x, y, s):
    """kinh thanh xa (tuong thanh + cong + lau) – dung o bia/minh hoa 'sau lung la Thang Long'."""
    return (f'<rect x="{_f(x - 200 * s)}" y="{_f(y - 60 * s)}" width="{_f(400 * s)}" height="{_f(60 * s)}" fill="#a49b88" stroke="{INK}" stroke-width="3"/>'
            + ''.join(f'<rect x="{_f(x - 200 * s + i * 40 * s)}" y="{_f(y - 74 * s)}" width="{_f(22 * s)}" height="{_f(14 * s)}" fill="#a49b88" stroke="{INK}" stroke-width="2"/>' for i in range(10)) +
            f'<rect x="{_f(x - 40 * s)}" y="{_f(y - 40 * s)}" width="{_f(80 * s)}" height="{_f(40 * s)}" rx="{_f(30 * s)}" fill="#3a2a1a"/>'
            f'<rect x="{_f(x - 70 * s)}" y="{_f(y - 130 * s)}" width="{_f(140 * s)}" height="{_f(56 * s)}" fill="#8F3029" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M{_f(x - 110 * s)},{_f(y - 126 * s)} L{_f(x)},{_f(y - 190 * s)} L{_f(x + 110 * s)},{_f(y - 126 * s)}Z" fill="#5a3a2a" stroke="{INK}" stroke-width="3"/>')


# ---------------- 29/11: mo xe chien thuat (Rach Gam – Xoai Mut 1785) ----------------
def warship(x, y, s, t, flag='#2a3a6a', face=1, burn=0.0, ph=0.0):
    """chien thuyen lon: than cong, mui cao, lau, buom co, co hieu. burn 0..1 = chay/nghieng."""
    f = face; rock = math.sin(t * 1.4 + ph) * 2 + burn * 10 * f
    o = [f'<g transform="rotate({rock:.1f} {_f(x)} {_f(y)})">']
    o.append(f'<path d="M{_f(x - 110 * s * f)},{_f(y - 30 * s)} Q{_f(x - 90 * s * f)},{_f(y + 14 * s)} {_f(x)},{_f(y + 16 * s)} Q{_f(x + 90 * s * f)},{_f(y + 14 * s)} {_f(x + 130 * s * f)},{_f(y - 44 * s)} L{_f(x + 100 * s * f)},{_f(y - 22 * s)} L{_f(x - 96 * s * f)},{_f(y - 22 * s)}Z" fill="#6a4a2a" stroke="{INK}" stroke-width="{_f(3 * s + 1)}"/>')
    o.append(f'<path d="M{_f(x - 96 * s * f)},{_f(y - 14 * s)} L{_f(x + 104 * s * f)},{_f(y - 14 * s)}" stroke="#c9a86a" stroke-width="{_f(4 * s)}"/>')
    o.append(f'<rect x="{_f(x - 60 * s)}" y="{_f(y - 52 * s)}" width="{_f(70 * s)}" height="{_f(30 * s)}" fill="#8a6a3a" stroke="{INK}" stroke-width="2.5"/>')
    o.append(f'<path d="M{_f(x + 10 * s * f)},{_f(y - 22 * s)} L{_f(x + 10 * s * f)},{_f(y - 150 * s)}" stroke="{INK}" stroke-width="{_f(5 * s)}"/>')
    o.append(f'<path d="M{_f(x - 30 * s * f)},{_f(y - 140 * s)} Q{_f(x + 10 * s * f)},{_f(y - 150 * s)} {_f(x + 54 * s * f)},{_f(y - 138 * s)} L{_f(x + 48 * s * f)},{_f(y - 50 * s)} Q{_f(x + 10 * s * f)},{_f(y - 58 * s)} {_f(x - 24 * s * f)},{_f(y - 50 * s)}Z" fill="#d8c08a" stroke="{INK}" stroke-width="2.5"/>')
    for k in range(4): o.append(f'<path d="M{_f(x - 26 * s * f)},{_f(y - 120 * s + k * 20 * s)} L{_f(x + 50 * s * f)},{_f(y - 118 * s + k * 20 * s)}" stroke="{INK}" stroke-width="1.5" opacity=".5"/>')
    w = math.sin(t * 5 + ph) * 5 * s
    o.append(f'<path d="M{_f(x + 10 * s * f)},{_f(y - 150 * s)} l{_f(40 * s * f)},{_f(4 * s + w)} l{_f(-6 * s * f)},{_f(18 * s)} l{_f(-34 * s * f)},{_f(-4 * s)}Z" fill="{flag}" stroke="{INK}" stroke-width="2"/>')
    if burn > 0:
        for m in range(3):
            fl = (30 + 18 * math.sin(t * 9 + m * 2 + ph)) * s * burn
            o.append(f'<path d="M{_f(x - 40 * s + m * 30 * s)},{_f(y - 22 * s)} q{_f(-16 * s)},{_f(-fl)} {_f(8 * s)},{_f(-fl * 2.2)} q{_f(20 * s)},{_f(fl)} {_f(8 * s)},{_f(fl * 2.2)}Z" fill="{["#e2582a", "#f2a23a", "#e2582a"][m]}" stroke="{INK}" stroke-width="1.5"/>')
        o.append(f'<circle cx="{_f(x)}" cy="{_f(y - 190 * s - 40 * math.sin(t))}" r="{_f(40 * s)}" fill="#5a5048" opacity=".45"/>')
    o.append('</g>')
    return ''.join(o)


def cannon(x, y, s, face, t, fire_per=0.0, ph=0.0):
    """khau phao gang tren be go, nap sau bui; fire_per>0 = ban dinh ky (lua + khoi)."""
    f = face; o = []
    o.append(f'<rect x="{_f(x - 40 * s)}" y="{_f(y - 26 * s)}" width="{_f(80 * s)}" height="{_f(26 * s)}" fill="#6a4a2a" stroke="{INK}" stroke-width="3"/>')
    for wx in (-24, 24): o.append(f'<circle cx="{_f(x + wx * s)}" cy="{_f(y)}" r="{_f(14 * s)}" fill="#4a3424" stroke="{INK}" stroke-width="3"/>')
    o.append(f'<path d="M{_f(x - 34 * f * s)},{_f(y - 44 * s)} L{_f(x + 70 * f * s)},{_f(y - 60 * s)} L{_f(x + 72 * f * s)},{_f(y - 40 * s)} L{_f(x - 30 * f * s)},{_f(y - 24 * s)}Z" fill="#3a3a3e" stroke="{INK}" stroke-width="3"/>')
    o.append(f'<circle cx="{_f(x - 36 * f * s)}" cy="{_f(y - 34 * s)}" r="{_f(10 * s)}" fill="#3a3a3e" stroke="{INK}" stroke-width="3"/>')
    if fire_per > 0:
        q = ((t + ph) % fire_per) / fire_per
        if q < .18:
            a = 1 - q / .18; mx, my = x + 80 * f * s, y - 52 * s
            o.append(f'<path d="M{_f(mx)},{_f(my - 20 * s)} l{_f(60 * f * s * a + 20 * f * s)},{_f(20 * s)} l{_f(-60 * f * s * a - 20 * f * s)},{_f(20 * s)}Z" fill="#f2a23a" stroke="#e2582a" stroke-width="3" opacity="{a:.2f}"/>')
        if q < .6:
            b = q / .6
            o.append(f'<circle cx="{_f(x + (90 + 80 * b) * f * s)}" cy="{_f(y - (60 + 50 * b) * s)}" r="{_f((24 + 50 * b) * s)}" fill="#d8cdb4" opacity="{.7 * (1 - b):.2f}"/>')
    return ''.join(o)


def bush(x, y, s, col='#4f6a3a'):
    return ''.join(f'<circle cx="{_f(x + dx * s)}" cy="{_f(y + dy * s)}" r="{_f(r * s)}" fill="{col}" stroke="{INK}" stroke-width="3"/>'
                   for dx, dy, r in ((-60, -20, 46), (0, -44, 56), (60, -18, 46), (-20, 0, 40), (34, 4, 40)))


def splash(x, y, q, s=1.0):
    if q <= 0 or q >= 1: return ''
    o = []
    for k in range(5):
        a = math.radians(-150 + k * 30); d = 60 * s * q
        o.append(f'<path d="M{_f(x)},{_f(y)} l{_f(math.cos(a) * d)},{_f(math.sin(a) * d * 1.6)}" stroke="#cfe0e4" stroke-width="{_f(8 * s * (1 - q) + 2)}" stroke-linecap="round"/>')
    return ''.join(o)


def ship_icon(x, y, s, col):
    """thuyen ky hieu tren ban do."""
    return (f'<path d="M{_f(x - 22 * s)},{_f(y)} L{_f(x + 22 * s)},{_f(y)} L{_f(x + 14 * s)},{_f(y + 10 * s)} L{_f(x - 14 * s)},{_f(y + 10 * s)}Z" fill="{col}" stroke="{INK}" stroke-width="2"/>'
            f'<path d="M{_f(x)},{_f(y)} L{_f(x)},{_f(y - 22 * s)} L{_f(x + 14 * s)},{_f(y - 6 * s)}Z" fill="{col}" stroke="{INK}" stroke-width="2"/>')


def gun_icon(x, y, s=1.0):
    return (f'<rect x="{_f(x - 16 * s)}" y="{_f(y - 6 * s)}" width="{_f(32 * s)}" height="{_f(12 * s)}" rx="{_f(5 * s)}" fill="#3a3a3e" stroke="{INK}" stroke-width="2"/>'
            f'<circle cx="{_f(x - 10 * s)}" cy="{_f(y + 8 * s)}" r="{_f(6 * s)}" fill="#6a4a2a" stroke="{INK}" stroke-width="2"/><circle cx="{_f(x + 10 * s)}" cy="{_f(y + 8 * s)}" r="{_f(6 * s)}" fill="#6a4a2a" stroke="{INK}" stroke-width="2"/>')


def boom(x, y, q, s=1.0):
    if q <= 0 or q >= 1: return ''
    r = (14 + 46 * q) * s
    return (f'<circle cx="{_f(x)}" cy="{_f(y)}" r="{_f(r)}" fill="#f2a23a" opacity="{1 - q:.2f}"/>'
            f'<circle cx="{_f(x)}" cy="{_f(y)}" r="{_f(r * .55)}" fill="#e2582a" opacity="{1 - q:.2f}"/>')


# ---------------- 30/11: Ky Su Chien ky 9 (Mac Dang Dung) ----------------
def net_cast(x, y, s, t, q):
    """thuyen chai + nguoi tung luoi (q 0..1 = luoi bung ra)."""
    o = [f'<path d="M{_f(x - 110 * s)},{_f(y - 12 * s)} Q{_f(x)},{_f(y + 30 * s)} {_f(x + 110 * s)},{_f(y - 12 * s)} L{_f(x + 90 * s)},{_f(y - 26 * s)} L{_f(x - 90 * s)},{_f(y - 26 * s)}Z" fill="#6a4a2a" stroke="{INK}" stroke-width="{_f(3 * s)}"/>',
         f'<path d="M{_f(x - 90 * s)},{_f(y - 20 * s)} L{_f(x + 90 * s)},{_f(y - 20 * s)}" stroke="#c9a86a" stroke-width="{_f(4 * s)}"/>']
    o.append(mini(x - 30 * s, y - 24 * s, 1.1 * s, '#6a5a3a', '#3a2a1e', 1, 0, False, False, '#d49a68'))
    hx, hy = x - 14 * s, y - 120 * s
    r = (30 + 150 * q) * s; cx, cy = hx + (60 + 120 * q) * s, hy - (40 - 90 * q) * s
    o.append(f'<path d="M{_f(hx)},{_f(hy)} L{_f(cx - r * .3)},{_f(cy - r * .2)}" stroke="{INK}" stroke-width="2.5"/>')
    o.append(f'<ellipse cx="{_f(cx)}" cy="{_f(cy)}" rx="{_f(r)}" ry="{_f(r * .45)}" fill="#8a7a5a" fill-opacity=".25" stroke="{INK}" stroke-width="3"/>')
    for k in range(-3, 4):
        o.append(f'<path d="M{_f(cx - r * .3)},{_f(cy - r * .2)} L{_f(cx + k * r * .3)},{_f(cy + r * .42)}" stroke="{INK}" stroke-opacity=".5" stroke-width="2"/>')
    for k in range(7):
        a = k / 6 * math.pi
        o.append(f'<circle cx="{_f(cx - math.cos(a) * r)}" cy="{_f(cy + math.sin(a) * r * .45)}" r="{_f(4 * s)}" fill="#5a5a5a" stroke="{INK}" stroke-width="1.5"/>')
    return ''.join(o)


def crown(x, y, s=1.0, tilt=0.0):
    """mu mien (mu vua) roi nam tren nen."""
    return (f'<g transform="rotate({tilt:.1f} {_f(x)} {_f(y)})"><rect x="{_f(x - 46 * s)}" y="{_f(y - 40 * s)}" width="{_f(92 * s)}" height="{_f(40 * s)}" rx="{_f(8 * s)}" fill="#2a211b" stroke="{INK}" stroke-width="3"/>'
            f'<rect x="{_f(x - 70 * s)}" y="{_f(y - 54 * s)}" width="{_f(140 * s)}" height="{_f(14 * s)}" fill="#2a211b" stroke="#C5A059" stroke-width="3"/>'
            + ''.join(f'<path d="M{_f(x - 60 * s + k * 24 * s)},{_f(y - 40 * s)} l0,{_f(30 * s)}" stroke="#C5A059" stroke-width="{_f(3 * s)}"/><circle cx="{_f(x - 60 * s + k * 24 * s)}" cy="{_f(y - 8 * s)}" r="{_f(4 * s)}" fill="#c4281f"/>' for k in range(6))
            + f'<circle cx="{_f(x)}" cy="{_f(y - 24 * s)}" r="{_f(8 * s)}" fill="#C5A059"/></g>')


def tablet(x, y, name, q, F='Be Vietnam Pro, Inter, DejaVu Sans'):
    """bai vi go son do (de goi ten nguoi da mat, khong ve canh chet)."""
    if q <= 0: return ''
    return (f'<g opacity="{min(1, q * 2):.2f}"><rect x="{_f(x - 62)}" y="{_f(y - 300)}" width="124" height="300" rx="10" fill="#8F3029" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M{_f(x - 80)},{_f(y - 300)} Q{_f(x)},{_f(y - 360)} {_f(x + 80)},{_f(y - 300)}Z" fill="#C5A059" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="{_f(x - 84)}" y="{_f(y)}" width="168" height="34" fill="#5a3a26" stroke="{INK}" stroke-width="4"/>'
            + ''.join(f'<text x="{_f(x)}" y="{_f(y - 240 + i * 52)}" font-family="{F}" font-weight="800" font-size="40" fill="#C5A059" text-anchor="middle">{w}</text>' for i, w in enumerate(name.split()))
            + f'<ellipse cx="{_f(x)}" cy="{_f(y - 380)}" rx="10" ry="18" fill="#f2a23a" opacity=".85"/></g>')


def book(x, y, title, num, q, col='#284A59', F='Be Vietnam Pro, Inter, DejaVu Sans'):
    """cuon sach su dong chi + so dong (dong) ghi trong sach."""
    if q <= 0: return ''
    sc = 1.15 - .15 * min(1.0, q)
    o = [f'<g opacity="{min(1, q * 2):.2f}" transform="translate({_f(x)} {_f(y)}) scale({sc:.2f}) translate({_f(-x)} {_f(-y)})">',
         f'<rect x="{_f(x - 130)}" y="{_f(y - 200)}" width="260" height="330" rx="10" fill="{col}" stroke="{INK}" stroke-width="5"/>',
         f'<rect x="{_f(x - 130)}" y="{_f(y - 200)}" width="34" height="330" fill="#1a1a1a" opacity=".35"/>']
    for k in range(4): o.append(f'<path d="M{_f(x - 130)},{_f(y - 160 + k * 80)} l34,0" stroke="#efe1b8" stroke-width="3"/>')
    o.append(f'<rect x="{_f(x - 80)}" y="{_f(y - 180)}" width="190" height="200" fill="#efe1b8" stroke="{INK}" stroke-width="3"/>')
    for i, w in enumerate(title.split('|')):
        o.append(f'<text x="{_f(x + 15)}" y="{_f(y - 130 + i * 46)}" font-family="{F}" font-weight="800" font-size="36" fill="#5a1a14" text-anchor="middle">{w}</text>')
    if num: o.append(f'<circle cx="{_f(x + 15)}" cy="{_f(y + 75)}" r="46" fill="#c4281f" stroke="{INK}" stroke-width="4"/><text x="{_f(x + 15)}" y="{_f(y + 92)}" font-family="{F}" font-weight="800" font-size="52" fill="#fff" text-anchor="middle">{num}</text>')
    o.append('</g>')
    return ''.join(o)


def exam_hall(t, cam, y=1280, n=5, s=1.0):
    """truong thi: hang leu nho, si tu ngoi viet (khoa thi)."""
    o = []
    for i in range(n):
        x = 110 + i * 215 - cam * .8; yy = y + (i % 2) * 40
        o.append(f'<path d="M{_f(x - 90 * s)},{_f(yy - 10)} L{_f(x)},{_f(yy - 190 * s)} L{_f(x + 90 * s)},{_f(yy - 10)}Z" fill="#c9b07a" stroke="{INK}" stroke-width="3"/>')
        o.append(f'<path d="M{_f(x)},{_f(yy - 190 * s)} L{_f(x)},{_f(yy - 10)}" stroke="{INK}" stroke-width="2"/>')
        bob = math.sin(t * 3 + i) * 2
        o.append(f'<ellipse cx="{_f(x)}" cy="{_f(yy - 6)}" rx="{_f(60 * s)}" ry="{_f(10 * s)}" fill="#8a6a3a" stroke="{INK}" stroke-width="2"/>')
        o.append(f'<path d="M{_f(x - 30 * s)},{_f(yy - 10)} Q{_f(x)},{_f(yy - 90 * s)} {_f(x + 30 * s)},{_f(yy - 10)}Z" fill="#284A59" stroke="{INK}" stroke-width="3"/>')
        o.append(f'<circle cx="{_f(x)}" cy="{_f(yy - 100 * s + bob)}" r="{_f(20 * s)}" fill="#e2ae80" stroke="{INK}" stroke-width="3"/>'
                 f'<path d="M{_f(x - 22 * s)},{_f(yy - 108 * s + bob)} Q{_f(x)},{_f(yy - 134 * s + bob)} {_f(x + 22 * s)},{_f(yy - 108 * s + bob)}Z" fill="#1b1511"/>')
        o.append(f'<rect x="{_f(x - 10 * s)}" y="{_f(yy - 54 * s)}" width="{_f(56 * s)}" height="{_f(34 * s)}" fill="#efe1b8" stroke="{INK}" stroke-width="2"/>'
                 f'<path d="M{_f(x + 16 * s)},{_f(yy - 60 * s)} l{_f(14 * s)},{_f(-26 * s)}" stroke="{INK}" stroke-width="3"/>')
    return ''.join(o)


# ======================= 01/12 CSK xuyen khong – Chi Lang =======================
def horse(x, y, s, t, face=1, col='#7a5a3a', gallop=True, sink=0.0, rider=None, rearing=False, ph=0.0):
    """ngua kieu Dong Ho (than tron, bom, 4 chan). sink 0..1 = lun xuong bun (an phan duoi). rider = (mau ao, mau mu)."""
    f = face; p = ((t * (2.6 if gallop else 1.0)) + ph) % 1; sw = math.sin(p * 2 * math.pi) * (26 if gallop else 10) * s
    by = y - 92 * s + (abs(math.sin(p * 2 * math.pi)) * 8 * s if gallop else 0)
    rot = (-18 * f if rearing else 0) + (math.sin(t * 7 + ph) * 4 if sink > 0 else 0)
    o = [f'<g transform="rotate({_f(rot)} {_f(x)} {_f(by)})">']
    for lx, d in ((-55, sw), (-32, -sw), (40, -sw), (62, sw)):
        if sink > .3: d = math.sin(t * 9 + lx) * 8 * s
        o.append(f'<path d="M{_f(x + f * lx * s)},{_f(by + 20 * s)} L{_f(x + f * lx * s + d * f)},{_f(y)}" stroke="{INK}" stroke-width="{_f(15 * s)}" stroke-linecap="round"/>'
                 f'<path d="M{_f(x + f * lx * s)},{_f(by + 20 * s)} L{_f(x + f * lx * s + d * f)},{_f(y)}" stroke="{col}" stroke-width="{_f(9 * s)}" stroke-linecap="round"/>')
    o.append(f'<ellipse cx="{_f(x)}" cy="{_f(by)}" rx="{_f(80 * s)}" ry="{_f(34 * s)}" fill="{col}" stroke="{INK}" stroke-width="{_f(4 * s)}"/>')
    o.append(f'<path d="M{_f(x - f * 78 * s)},{_f(by - 6 * s)} q{_f(-f * 36 * s)},{_f(10 * s + sw * .4)} {_f(-f * 30 * s)},{_f(54 * s)}" stroke="#2a1e16" stroke-width="{_f(10 * s)}" fill="none" stroke-linecap="round"/>')   # duoi
    nx, ny = x + f * 62 * s, by - 20 * s; hx, hy = x + f * 110 * s, by - 74 * s
    o.append(f'<path d="M{_f(nx - f * 10 * s)},{_f(ny + 20 * s)} L{_f(hx - f * 8 * s)},{_f(hy + 10 * s)} L{_f(hx + f * 14 * s)},{_f(hy + 26 * s)} L{_f(nx + f * 26 * s)},{_f(ny + 26 * s)}Z" fill="{col}" stroke="{INK}" stroke-width="{_f(4 * s)}" stroke-linejoin="round"/>')
    o.append(f'<path d="M{_f(hx - f * 14 * s)},{_f(hy - 2 * s)} l{_f(f * 54 * s)},{_f(22 * s)} l{_f(-f * 6 * s)},{_f(22 * s)} l{_f(-f * 50 * s)},{_f(-12 * s)}Z" fill="{col}" stroke="{INK}" stroke-width="{_f(4 * s)}" stroke-linejoin="round"/>')
    o.append(f'<path d="M{_f(nx - f * 18 * s)},{_f(ny + 4 * s)} L{_f(hx - f * 18 * s)},{_f(hy)}" stroke="#2a1e16" stroke-width="{_f(10 * s)}" stroke-linecap="round"/>')   # bom
    o.append(f'<circle cx="{_f(hx + f * 8 * s)}" cy="{_f(hy + 6 * s)}" r="{_f(3.5 * s)}" fill="{INK}"/><path d="M{_f(hx - f * 6 * s)},{_f(hy - 4 * s)} l{_f(-f * 4 * s)},{_f(-16 * s)} l{_f(f * 10 * s)},{_f(10 * s)}" fill="{col}" stroke="{INK}" stroke-width="{_f(3 * s)}"/>')
    if rider:
        rc, rh = rider; rx, ry = x - f * 6 * s, by - 30 * s
        o.append(f'<path d="M{_f(rx - 16 * s)},{_f(ry + 8 * s)} L{_f(rx - 10 * s)},{_f(ry - 50 * s)} L{_f(rx + 12 * s)},{_f(ry - 50 * s)} L{_f(rx + 18 * s)},{_f(ry + 8 * s)}Z" fill="{rc}" stroke="{INK}" stroke-width="{_f(3 * s)}"/>'
                 f'<circle cx="{_f(rx + f * 2 * s)}" cy="{_f(ry - 64 * s)}" r="{_f(14 * s)}" fill="#e0b08a" stroke="{INK}" stroke-width="{_f(3 * s)}"/>'
                 f'<path d="M{_f(rx - 15 * s)},{_f(ry - 64 * s)} Q{_f(rx)},{_f(ry - 90 * s)} {_f(rx + 15 * s)},{_f(ry - 64 * s)}Z" fill="{rh}" stroke="{INK}" stroke-width="{_f(3 * s)}"/>'
                 f'<path d="M{_f(rx + f * 8 * s)},{_f(ry - 40 * s)} L{_f(rx + f * 70 * s)},{_f(ry - 96 * s)}" stroke="{INK}" stroke-width="{_f(4 * s)}" stroke-linecap="round"/>')
    o.append('</g>')
    g = ''.join(o)
    if sink > 0:   # cat phan chan bang lop bun phu len
        cut = y - 90 * s * min(1.0, sink)
        g += (f'<path d="M{_f(x - 130 * s)},{_f(cut)} q{_f(65 * s)},{_f(-10 * s)} {_f(130 * s)},0 q{_f(65 * s)},{_f(10 * s)} {_f(130 * s)},0 L{_f(x + 130 * s)},{_f(y + 20 * s)} L{_f(x - 130 * s)},{_f(y + 20 * s)}Z" fill="#7a6040" stroke="{INK}" stroke-width="{_f(3 * s)}"/>')
        for k in range(3):
            q = (t * 1.3 + k * .33) % 1
            g += f'<circle cx="{_f(x - 60 * s + k * 60 * s)}" cy="{_f(cut - q * 40 * s)}" r="{_f(10 * s * (1 - q) + 3)}" fill="#7a6040" stroke="{INK}" stroke-width="2" opacity="{1 - q:.2f}"/>'
    return g


def vortex(x, y, r, t, q=1.0):
    """xoay xuyen khong: cac vong xoan quay, loi sang."""
    o = [f'<radialGradient id="vtx" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff7d0" stop-opacity="{q:.2f}"/><stop offset=".5" stop-color="#7ab8f0" stop-opacity="{.6 * q:.2f}"/><stop offset="1" stop-color="#2a3a8a" stop-opacity="0"/></radialGradient>',
         f'<circle cx="{_f(x)}" cy="{_f(y)}" r="{_f(r * 1.3 * q)}" fill="url(#vtx)"/>']
    for k in range(5):
        a0 = t * (2.4 + k * .3) + k * 1.26; pts = []
        for i in range(40):
            a = a0 + i * .16; rr = r * q * (1 - i / 44)
            pts.append(f'{_f(x + math.cos(a) * rr)},{_f(y + math.sin(a) * rr * .8)}')
        o.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{["#f2d27a", "#7ab8f0", "#ffffff", "#c99af0", "#7ab8f0"][k]}" stroke-width="{_f(10 - k)}" stroke-linecap="round" opacity=".85"/>')
    return ''.join(o)


def glint(x, y, q, s=1.0):
    """chop sang guong: ngoi sao 8 tia + quang. q 0..1 (1 = sang nhat)."""
    if q <= 0: return ''
    o = [f'<circle cx="{_f(x)}" cy="{_f(y)}" r="{_f(90 * s * q)}" fill="#fff6c8" opacity="{.45 * q:.2f}"/>',
         f'<circle cx="{_f(x)}" cy="{_f(y)}" r="{_f(28 * s * q)}" fill="#ffffff" stroke="#f2d27a" stroke-width="4"/>']
    for k in range(8):
        a = k * math.pi / 4; L_ = (150 if k % 2 == 0 else 80) * s * q
        o.append(f'<path d="M{_f(x)},{_f(y)} L{_f(x + math.cos(a) * L_)},{_f(y + math.sin(a) * L_)}" stroke="#fff6c8" stroke-width="{_f(8 * s)}" stroke-linecap="round" opacity="{q:.2f}"/>')
    return ''.join(o)


def smoke(x, y, q, s=1.0, seed=0):
    """cuc khoi sung tan dan (q 0..1)."""
    r = random.Random(seed); o = []
    for k in range(5):
        dx, dy = r.uniform(-40, 60) * s, r.uniform(-30, 10) * s
        rr = (20 + 50 * q) * s * r.uniform(.7, 1.2)
        o.append(f'<circle cx="{_f(x + dx + q * 60 * s)}" cy="{_f(y + dy - q * 50 * s)}" r="{_f(rr)}" fill="#e8e2d4" stroke="{INK}" stroke-width="2.5" opacity="{max(0, .9 - q * .9):.2f}"/>')
    return ''.join(o)


def muzzle(x, y, q, face=1, s=1.0):
    if q <= 0 or q >= 1: return ''
    L_ = 70 * s * (1 - q)
    return (f'<path d="M{_f(x)},{_f(y - 18 * s)} L{_f(x + face * L_)},{_f(y)} L{_f(x)},{_f(y + 18 * s)} L{_f(x + face * L_ * .5)},{_f(y)}Z" fill="#f2a23a" stroke="{INK}" stroke-width="2"/>'
            f'<circle cx="{_f(x + face * 10 * s)}" cy="{_f(y)}" r="{_f(16 * s * (1 - q))}" fill="#fff2b0"/>')


# ---- 02/12 TMDV tap 4-5: but dam (to giay net but long), so cot (ke cot), hai cai dau dong thoc ----
def _glyph(cx, cy, s, r, shaky=0.0):
    """mot 'chu' but long tuong trung (net ngang/doc/phay), KHONG phai chu Han that."""
    o = []
    for _ in range(r.randint(3, 6)):
        kind = r.choice('hvpd')
        j = lambda: r.uniform(-shaky, shaky) * s
        if kind == 'h': x0, y0, x1, y1 = cx - r.uniform(.2, .45) * s, cy + r.uniform(-.35, .35) * s, cx + r.uniform(.2, .45) * s, None
        elif kind == 'v': x0, y0, x1, y1 = cx + r.uniform(-.3, .3) * s, cy - r.uniform(.25, .45) * s, None, cy + r.uniform(.25, .45) * s
        elif kind == 'p': x0, y0, x1, y1 = cx + r.uniform(-.1, .2) * s, cy - r.uniform(.1, .4) * s, cx - r.uniform(.2, .45) * s, cy + r.uniform(.2, .45) * s
        else: x0, y0, x1, y1 = cx - r.uniform(-.1, .1) * s, cy - r.uniform(0, .2) * s, cx + r.uniform(.2, .45) * s, cy + r.uniform(.25, .45) * s
        if x1 is None: x1 = x0
        if y1 is None: y1 = y0
        o.append(f'<path d="M{_f(x0 + j())},{_f(y0 + j())} Q{_f((x0 + x1) / 2 + j() * 2)},{_f((y0 + y1) / 2 + j() * 2)} {_f(x1 + j())},{_f(y1 + j())}" stroke="{INK}" stroke-width="{_f(s * (.09 + shaky * .1))}" stroke-linecap="round" fill="none"/>')
    return ''.join(o)


def but_dam(x, y, q, rows, F='Be Vietnam Pro, Inter, DejaVu Sans', w=640, seed=3):
    """to giay do; rows = [(so_chu, 'giai nghia quoc ngu', run, co), ...] hien dan theo q (0..1)."""
    if q <= 0: return ''
    h = 120 + 150 * len(rows)
    o = [f'<g opacity="{min(1, q * 3):.2f}"><rect x="{_f(x - w / 2)}" y="{_f(y)}" width="{w}" height="{h}" fill="#efe1b8" stroke="{INK}" stroke-width="4"/>'
         f'<path d="M{_f(x - w / 2 + 14)},{_f(y + 14)} l{w - 28},0" stroke="#d8c898" stroke-width="3"/>']
    r = random.Random(seed); n_all = sum(rw[0] for rw in rows); shown = q * 1.25 * n_all; k = 0
    for i, rw in enumerate(rows):
        n, gl = rw[0], rw[1]; shaky = rw[2] if len(rw) > 2 else 0.0; co = rw[3] if len(rw) > 3 else 1.0
        shaky = min(shaky, .25); s = min(78 * co, (w - 70) / (n * 1.24)); x0 = x - (n - 1) * s * .62
        yy = y + 90 + i * 150
        for j in range(n):
            if k < shown: o.append(_glyph(x0 + j * s * 1.24 + (r.uniform(-8, 8) * shaky * 4), yy + r.uniform(-6, 6) * shaky * 4, s * (1 + r.uniform(0, .5) * shaky), r, shaky))
            k += 1
        if gl and k <= shown + 1:
            o.append(f'<text x="{_f(x)}" y="{_f(yy + 92)}" font-family="{F}" font-weight="700" font-size="30" fill="#8F3029" text-anchor="middle">{gl}</text>')
    o.append('</g>')
    return ''.join(o)


def so_cot(x, y, q, head, rows, hl=None, F='Be Vietnam Pro, Inter, DejaVu Sans', w=720, title=''):
    """so ke cot cua Khai: head = ['NGÀY','NHẬP','XUẤT','CÒN'], rows = [[...], ...] hien dan; hl = chi so dong khoanh do."""
    if q <= 0: return ''
    nc = len(head); cw = w / nc; rh = 58; top = 70 if title else 0; h = top + rh * (len(rows) + 1) + 24
    o = [f'<g opacity="{min(1, q * 3):.2f}"><rect x="{_f(x - w / 2 - 20)}" y="{_f(y)}" width="{w + 40}" height="{_f(h)}" fill="#efe1b8" stroke="{INK}" stroke-width="4"/>']
    if title: o.append(f'<text x="{_f(x)}" y="{_f(y + 52)}" font-family="{F}" font-weight="800" font-size="38" fill="#8F3029" text-anchor="middle">{title}</text>')
    for c in range(1, nc): o.append(f'<path d="M{_f(x - w / 2 + c * cw)},{_f(y + top + 12)} l0,{_f(h - top - 24)}" stroke="{INK}" stroke-width="3"/>')
    o.append(f'<path d="M{_f(x - w / 2)},{_f(y + top + rh + 8)} l{w},0" stroke="{INK}" stroke-width="4"/>')
    for c, t_ in enumerate(head): o.append(f'<text x="{_f(x - w / 2 + (c + .5) * cw)}" y="{_f(y + top + 50)}" font-family="{F}" font-weight="800" font-size="30" fill="{INK}" text-anchor="middle">{t_}</text>')
    nshow = q * 1.3 * len(rows)
    for i, rw in enumerate(rows):
        if i >= nshow: break
        yy = y + top + rh * (i + 1) + 50
        for c, t_ in enumerate(rw): o.append(f'<text x="{_f(x - w / 2 + (c + .5) * cw)}" y="{_f(yy)}" font-family="{F}" font-weight="600" font-size="32" fill="#302923" text-anchor="middle">{t_}</text>')
        if hl is not None and i == hl:
            o.append(f'<ellipse cx="{_f(x)}" cy="{_f(yy - 12)}" rx="{_f(w / 2 + 6)}" ry="34" fill="none" stroke="#c4281f" stroke-width="6"/>')
    o.append('</g>')
    return ''.join(o)


def hai_dau(x, y, q, t, F='Be Vietnam Pro, Inter, DejaVu Sans', labels=('ĐẤU CHÙA', 'ĐẤU HÀO TRƯỞNG'), k2=.88):
    """hai cai dau go dong thoc dat canh nhau, cai thu hai nho hon; thoc rot tu tren xuong."""
    o = []
    for i, (lab, s) in enumerate(((labels[0], 1.0), (labels[1], k2))):
        cx = x - 170 + i * 340; w = 200 * s; hh = 150 * s
        o.append(f'<path d="M{_f(cx - w / 2)},{_f(y - hh)} L{_f(cx - w / 2 * .86)},{_f(y)} L{_f(cx + w / 2 * .86)},{_f(y)} L{_f(cx + w / 2)},{_f(y - hh)}Z" fill="#8a5a2e" stroke="{INK}" stroke-width="5"/>'
                 f'<path d="M{_f(cx - w / 2)},{_f(y - hh)} Q{_f(cx)},{_f(y - hh - 40 * s * min(1, q * 1.4))} {_f(cx + w / 2)},{_f(y - hh)}Z" fill="#d9b04a" stroke="{INK}" stroke-width="3"/>')
        if q < .8:
            for j in range(10):
                yy = y - hh - 260 + ((j * 26 + t * 300) % 260)
                o.append(f'<ellipse cx="{_f(cx + math.sin(j * 3) * 10)}" cy="{_f(yy)}" rx="5" ry="2.5" fill="#d9b04a"/>')
        o.append(f'<text x="{_f(cx)}" y="{_f(y + 52)}" font-family="{F}" font-weight="800" font-size="30" fill="#efe1b8" stroke="{INK}" stroke-width="6" paint-order="stroke" text-anchor="middle">{lab}</text>')
    return ''.join(o)
