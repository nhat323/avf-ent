"""Boi canh LICH SU VIET NAM kieu Dong Ho / giay do, 5 lop parallax (troi 0.1, nui xa 0.25, lang/song/thanh 0.5, nhan vat 1, tien canh 1.3).
bg(name, cam, t, tone) -> (svg_sau, svg_truoc): sau = lop 1-3 (ve truoc nhan vat), truoc = tien canh + to mau tone.
cam = do lech may quay ngang (px, + = lia sang phai). tone: 'ngay' (Dong Ho sang) | 'dem' (toi, 1 nguon sang).
"""
import math
import random

W, H = 1080, 1920
INK = '#2a211b'
PAL = dict(son='#8F3029', vang='#C5A059', giay='#E8D9B7', muc='#302923', reu='#45594C', cham='#284A59', go='#79553B', da='#A49B88')
GROUND = 1500


def _f(v): return f'{v:.1f}'


DEFS = ('<defs>'
        '<filter id="giay" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="7"/>'
        '<feColorMatrix values="0 0 0 0 .35  0 0 0 0 .27  0 0 0 0 .18  0 0 0 .16 0"/></filter>'
        '<filter id="xo" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".012 .22" numOctaves="2" seed="3"/>'
        '<feColorMatrix values="0 0 0 0 .4  0 0 0 0 .3  0 0 0 0 .2  0 0 0 .1 0"/></filter>'
        '<radialGradient id="dem_sang" cx=".5" cy=".55" r=".6"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".6" stop-color="#0a0f1c" stop-opacity=".45"/><stop offset="1" stop-color="#05070e" stop-opacity=".82"/></radialGradient>'
        '<radialGradient id="ngay_vien" cx=".5" cy=".5" r=".75"><stop offset=".6" stop-color="#3a2a1a" stop-opacity="0"/><stop offset="1" stop-color="#3a2a1a" stop-opacity=".28"/></radialGradient>'
        '</defs>')


_PAPER = None


def paper():
    """lop giay do phu len tat ca (hat xo + vet loang). 29/11: ve 1 lan ra PNG roi dan lai (feTurbulence moi khung rat cham)."""
    global _PAPER
    if _PAPER is None:
        import os, subprocess, tempfile
        pth = os.path.join(tempfile.gettempdir(), 'ls_giay.png')
        try:
            if not os.path.exists(pth):
                sv = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}">{DEFS}'
                      f'<rect width="{W}" height="{H}" filter="url(#giay)"/><rect width="{W}" height="{H}" filter="url(#xo)"/></svg>')
                subprocess.run(['rsvg-convert', '-o', pth], input=sv.encode(), check=True)
            _PAPER = f'<image href="file://{pth}" x="0" y="0" width="{W}" height="{H}"/>'
        except Exception:
            _PAPER = f'<rect width="{W}" height="{H}" filter="url(#giay)"/><rect width="{W}" height="{H}" filter="url(#xo)"/>'
    return _PAPER


def tone_layer(tone):
    if tone == 'dem':
        return f'<rect width="{W}" height="{H}" fill="#1a2440" opacity=".38"/><rect width="{W}" height="{H}" fill="url(#dem_sang)"/>'
    return f'<rect width="{W}" height="{H}" fill="url(#ngay_vien)"/>'


def cloud(x, y, s, col):
    """may cuon kieu tranh dan gian."""
    p = (f'M{_f(x)},{_f(y)} q{_f(20 * s)},{_f(-34 * s)} {_f(52 * s)},{_f(-14 * s)} q{_f(18 * s)},{_f(-30 * s)} {_f(50 * s)},{_f(-8 * s)} '
         f'q{_f(36 * s)},{_f(-12 * s)} {_f(44 * s)},{_f(22 * s)} q{_f(24 * s)},{_f(4 * s)} {_f(10 * s)},{_f(26 * s)} L{_f(x)},{_f(y + 26 * s)}Z')
    sp = f'M{_f(x + 60 * s)},{_f(y + 4 * s)} q{_f(10 * s)},{_f(-16 * s)} {_f(22 * s)},{_f(-4 * s)} q{_f(-4 * s)},{_f(10 * s)} {_f(-12 * s)},{_f(6 * s)}'
    return f'<path d="{p}" fill="{col}" stroke="{INK}" stroke-width="3"/><path d="{sp}" stroke="{INK}" stroke-width="2.5" fill="none"/>'


def mountains(y0, cam, k, col, seed, amp=220, n=7):
    r = random.Random(seed); off = -cam * k
    pts = [(-200 + off, y0 + 200)]
    x = -200
    while x < W + 600:
        x += r.uniform(130, 220); pts.append((x + off, y0 - r.uniform(.4, 1) * amp)); x += r.uniform(90, 160); pts.append((x + off, y0 - r.uniform(.05, .3) * amp))
    pts.append((x + off, y0 + 200))
    d = 'M' + ' L'.join(f'{_f(a)},{_f(b)}' for a, b in pts) + 'Z'
    s = f'<path d="{d}" fill="{col}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
    for i in range(1, len(pts) - 1, 2):   # net van nui
        a, b = pts[i]
        s += f'<path d="M{_f(a)},{_f(b + 20)} q{_f(-30)},{_f(60)} {_f(-70)},{_f(110)}" stroke="{INK}" stroke-opacity=".35" stroke-width="2.5" fill="none"/>'
    return s


def hut(x, y, s, wall='#b48a5a'):
    return (f'<rect x="{_f(x - 60 * s)}" y="{_f(y - 70 * s)}" width="{_f(120 * s)}" height="{_f(70 * s)}" fill="{wall}" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M{_f(x - 85 * s)},{_f(y - 66 * s)} L{_f(x)},{_f(y - 140 * s)} L{_f(x + 85 * s)},{_f(y - 66 * s)}Z" fill="#c9a86a" stroke="{INK}" stroke-width="3"/>'
            f'<rect x="{_f(x - 14 * s)}" y="{_f(y - 46 * s)}" width="{_f(28 * s)}" height="{_f(46 * s)}" fill="#3a2a1a"/>')


def flag(x, y, h, t, col='#8F3029', ph=0.0):
    w = math.sin(t * 5 + ph) * 10
    return (f'<path d="M{_f(x)},{_f(y)} L{_f(x)},{_f(y - h)}" stroke="#4a3626" stroke-width="7"/>'
            f'<path d="M{_f(x)},{_f(y - h)} q{_f(40)},{_f(-10 + w)} {_f(90)},{_f(8 + w)} l{_f(-14)},{_f(34)} q{_f(-40)},{_f(-8 - w)} {_f(-76)},{_f(4)}Z" fill="{col}" stroke="{INK}" stroke-width="3"/>')


def reeds(x0, y, n, cam, k, t, seed, h=260, col='#5a6a3a'):
    r = random.Random(seed); s = []
    for i in range(n):
        x = x0 + i * r.uniform(30, 60) - cam * k
        hh = h * r.uniform(.6, 1.1); bend = math.sin(t * 1.6 + i * .7) * 14
        s.append(f'<path d="M{_f(x)},{_f(y)} Q{_f(x + bend * .4)},{_f(y - hh * .6)} {_f(x + bend)},{_f(y - hh)}" stroke="{INK}" stroke-width="9" fill="none" stroke-linecap="round"/>'
                 f'<path d="M{_f(x)},{_f(y)} Q{_f(x + bend * .4)},{_f(y - hh * .6)} {_f(x + bend)},{_f(y - hh)}" stroke="{col}" stroke-width="5" fill="none" stroke-linecap="round"/>')
        if i % 3 == 0:
            s.append(f'<ellipse cx="{_f(x + bend)}" cy="{_f(y - hh - 18)}" rx="9" ry="26" fill="#d8c08a" stroke="{INK}" stroke-width="2.5"/>')
    return ''.join(s)


def stakes(x0, y, n, cam, k):
    """chien luy coc tre ben song (song Nhu Nguyet 1077)."""
    s = []
    for i in range(n):
        x = x0 + i * 26 - cam * k; hh = 70 + (i % 3) * 12
        s.append(f'<path d="M{_f(x)},{_f(y)} L{_f(x + 4)},{_f(y - hh)} L{_f(x + 12)},{_f(y)}Z" fill="#c4a060" stroke="{INK}" stroke-width="2.5"/>')
    s.append(f'<path d="M{_f(x0 - cam * k)},{_f(y - 40)} L{_f(x0 + n * 26 - cam * k)},{_f(y - 40)}" stroke="{INK}" stroke-width="4"/>')
    return ''.join(s)


def water(y0, y1, t, cam, k):
    s = [f'<rect x="0" y="{y0}" width="{W}" height="{y1 - y0}" fill="#284A59"/>']
    r = random.Random(4)
    for j in range(14):
        yy = y0 + 20 + j * (y1 - y0 - 30) / 14; ph = r.uniform(0, 6)
        for i in range(-1, 7):
            x = (i * 220 + j * 60 - cam * k + t * 30) % (W + 440) - 220
            s.append(f'<path d="M{_f(x)},{_f(yy)} q{_f(20)},{_f(-10)} {_f(40)},0 q{_f(20)},{_f(10)} {_f(40)},0" stroke="#9fb7bd" stroke-width="3" fill="none" stroke-opacity=".7"/>')
    return ''.join(s)


def haze(y0, y1, col, op):
    """lop suong tao chieu sau (xa nhat mo nhat)."""
    return (f'<linearGradient id="hz{y0}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{col}" stop-opacity="0"/>'
            f'<stop offset=".6" stop-color="{col}" stop-opacity="{op}"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></linearGradient>'
            f'<rect x="0" y="{y0}" width="{W}" height="{y1 - y0}" fill="url(#hz{y0})"/>')


def birds(t, cam, k, n=6, y=620):
    s = []
    for i in range(n):
        x = (120 + i * 170 + t * 40 - cam * k) % (W + 200) - 100; yy = y + math.sin(t * 1.3 + i) * 18 + (i % 3) * 30
        f_ = 10 + 6 * math.sin(t * 9 + i)
        s.append(f'<path d="M{_f(x - 18)},{_f(yy - f_ * .4)} Q{_f(x - 8)},{_f(yy - f_)} {_f(x)},{_f(yy)} Q{_f(x + 8)},{_f(yy - f_)} {_f(x + 18)},{_f(yy - f_ * .4)}" stroke="{INK}" stroke-width="3" fill="none" stroke-linecap="round"/>')
    return ''.join(s)


def bamboo(x, y, h, t, s_=1.0, col='#6f8a4a'):
    """bui tre: nhieu than cong, la nhon."""
    o = []; r = random.Random(int(x))
    for k in range(7):
        bx = x + (k - 3) * 14 * s_; hh = h * r.uniform(.75, 1.05); lean = (k - 3) * 9 * s_ + math.sin(t * .9 + k) * 6
        o.append(f'<path d="M{_f(bx)},{_f(y)} Q{_f(bx + lean * .3)},{_f(y - hh * .6)} {_f(bx + lean)},{_f(y - hh)}" stroke="{INK}" stroke-width="{_f(8 * s_)}" fill="none" stroke-linecap="round"/>'
                 f'<path d="M{_f(bx)},{_f(y)} Q{_f(bx + lean * .3)},{_f(y - hh * .6)} {_f(bx + lean)},{_f(y - hh)}" stroke="{col}" stroke-width="{_f(4.5 * s_)}" fill="none" stroke-linecap="round"/>')
        for j in range(4):   # dot tre + chum la
            qq = .3 + j * .18; px, py = bx + lean * qq * qq, y - hh * qq
            o.append(f'<path d="M{_f(px - 4 * s_)},{_f(py)} l{_f(8 * s_)},0" stroke="{INK}" stroke-width="2"/>')
            for d in (-1, 1):
                o.append(f'<path d="M{_f(px)},{_f(py)} q{_f(d * 22 * s_)},{_f(-6 * s_)} {_f(d * 40 * s_)},{_f(6 * s_)} q{_f(-d * 16 * s_)},{_f(2 * s_)} {_f(-d * 40 * s_)},{_f(-6 * s_)}Z" fill="#8aa05a" stroke="{INK}" stroke-width="1.8"/>')
    return ''.join(o)


def tent(x, y, s_, col='#5a5a62'):
    return (f'<path d="M{_f(x - 50 * s_)},{_f(y)} L{_f(x)},{_f(y - 60 * s_)} L{_f(x + 50 * s_)},{_f(y)}Z" fill="{col}" stroke="{INK}" stroke-width="2.5"/>'
            f'<path d="M{_f(x)},{_f(y - 60 * s_)} L{_f(x)},{_f(y)}" stroke="{INK}" stroke-width="2"/><path d="M{_f(x)},{_f(y - 60 * s_)} l0,{_f(-14 * s_)}" stroke="{INK}" stroke-width="2"/>')


def tower(x, y, s_, t):
    """choi canh tre."""
    o = [f'<path d="M{_f(x - 40 * s_)},{_f(y)} L{_f(x - 28 * s_)},{_f(y - 170 * s_)} M{_f(x + 40 * s_)},{_f(y)} L{_f(x + 28 * s_)},{_f(y - 170 * s_)} M{_f(x - 36 * s_)},{_f(y - 60 * s_)} L{_f(x + 36 * s_)},{_f(y - 110 * s_)} M{_f(x + 36 * s_)},{_f(y - 60 * s_)} L{_f(x - 36 * s_)},{_f(y - 110 * s_)}" stroke="{INK}" stroke-width="{_f(6 * s_)}"/>',
         f'<rect x="{_f(x - 44 * s_)}" y="{_f(y - 190 * s_)}" width="{_f(88 * s_)}" height="{_f(24 * s_)}" fill="#a07a4a" stroke="{INK}" stroke-width="3"/>',
         f'<path d="M{_f(x - 60 * s_)},{_f(y - 190 * s_)} L{_f(x)},{_f(y - 240 * s_)} L{_f(x + 60 * s_)},{_f(y - 190 * s_)}Z" fill="#c9a86a" stroke="{INK}" stroke-width="3"/>',
         flag(x + 10 * s_, y - 240 * s_, 70 * s_, t, '#8F3029', x)]
    return ''.join(o)


def boat_small(x, y, s_):
    return (f'<path d="M{_f(x - 60 * s_)},{_f(y)} Q{_f(x)},{_f(y + 22 * s_)} {_f(x + 60 * s_)},{_f(y)} L{_f(x + 48 * s_)},{_f(y - 8 * s_)} L{_f(x - 48 * s_)},{_f(y - 8 * s_)}Z" fill="#6a4a2a" stroke="{INK}" stroke-width="2.5"/>'
            f'<path d="M{_f(x - 18 * s_)},{_f(y - 8 * s_)} Q{_f(x)},{_f(y - 34 * s_)} {_f(x + 18 * s_)},{_f(y - 8 * s_)}" fill="#c9a86a" stroke="{INK}" stroke-width="2"/>')


def tufts(y0, y1, cam, k, seed, n=40, col='#7a8a4a'):
    r = random.Random(seed); o = []
    for _ in range(n):
        x = r.uniform(-100, W + 300) - cam * k; y = r.uniform(y0, y1); s_ = .6 + (y - y0) / max(1, y1 - y0)
        o.append(f'<path d="M{_f(x - 8 * s_)},{_f(y)} l{_f(3 * s_)},{_f(-16 * s_)} l{_f(4 * s_)},{_f(14 * s_)} l{_f(4 * s_)},{_f(-18 * s_)} l{_f(3 * s_)},{_f(20 * s_)}" stroke="{col}" stroke-width="{_f(2.5 * s_)}" fill="none" stroke-linejoin="round"/>')
        if r.random() < .2: o.append(f'<ellipse cx="{_f(x + 30)}" cy="{_f(y)}" rx="{_f(12 * s_)}" ry="{_f(7 * s_)}" fill="#a49b88" stroke="{INK}" stroke-width="2"/>')
    return ''.join(o)


def song_nhu_nguyet(cam, t, tone):
    day = tone == 'ngay'
    b = [f'<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{"#e3d2a6" if day else "#2c3650"}"/><stop offset="1" stop-color="{"#f1e6c8" if day else "#46506a"}"/></linearGradient>',
         f'<rect width="{W}" height="{H}" fill="url(#sky)"/>']
    b.append(f'<circle cx="{_f(820 - cam * .1)}" cy="560" r="70" fill="{"#d8603a" if day else "#efe6c8"}" stroke="{INK}" stroke-width="3"/>')
    for i, (x, y, s_) in enumerate(((120, 500, 1.4), (560, 440, 1.1), (930, 600, 1.2), (330, 700, .8))):
        b.append(cloud(x - cam * .1 + math.sin(t * .3 + i) * 12, y, s_, '#f3ead2' if day else '#56627e'))
    b.append(birds(t, cam, .15))
    b.append(mountains(930, cam, .2, '#a9b4a0' if day else '#3d4a58', 2, 300))
    b.append(haze(780, 980, '#f1e6c8' if day else '#46506a', .55))
    b.append(mountains(1000, cam, .3, '#8a9c84' if day else '#34424a', 5, 200))
    b.append(haze(900, 1040, '#f1e6c8' if day else '#46506a', .4))
    # bo bac: trai quan Tong (lop xa .4)
    b.append(f'<rect x="0" y="1020" width="{W}" height="60" fill="{"#b8b88e" if day else "#4a5040"}"/>')
    for i in range(9): b.append(tent(40 + i * 150 - cam * .4, 1060, .8))
    for i in range(5): b.append(flag(80 + i * 260 - cam * .4, 1060, 100, t, '#3a3a42', i))
    b.append(f'<path d="M{_f(-50 - cam * .4)},1078 L{_f(W + 400 - cam * .4)},1078" stroke="{INK}" stroke-width="3"/>')
    b.append(water(1080, 1230, t, cam, .5))
    for i, x in enumerate((260, 720)): b.append(boat_small(x - cam * .5 + math.sin(t * .5 + i) * 10, 1150 + i * 30, .9))
    # bo nam: chien luy dat + coc tre + choi canh + bui tre (lop giua .7)
    b.append(f'<path d="M0,1230 L{W},1230 L{W},{H} L0,{H}Z" fill="#b89a6a"/>')
    b.append(f'<path d="M-40,1262 Q{W / 2},1236 {W + 40},1262 L{W + 40},1300 L-40,1300Z" fill="#9a7a4a" stroke="{INK}" stroke-width="3"/>')
    b.append(stakes(-200, 1262, 70, cam, .7))
    b.append(tower(930, 1262, .9, t)); b.append(bamboo(70 - cam * .7, 1262, 330, t, 1.0))
    for i in range(3): b.append(flag(260 + i * 300 - cam * .7, 1262, 140, t, '#8F3029', i + 2))
    b.append(f'<path d="M0,1300 L{W},1300 L{W},{H} L0,{H}Z" fill="#c9ab76"/>')
    b.append(f'<path d="M0,1300 L{W},1300" stroke="{INK}" stroke-width="3"/>')
    b.append(tufts(1310, 1440, cam, 1.0, 9, 26))
    f = [reeds(-120, H + 20, 14, cam, 1.3, t, 11, 360), reeds(820, H + 20, 10, cam, 1.3, t, 12, 320), tufts(1500, 1900, cam, 1.3, 21, 30, '#5a6a3a')]
    f.append(f'<path d="M{_f(W + 40 - cam * 1.3)},0 Q{_f(W - 160 - cam * 1.3)},120 {_f(W - 260 - cam * 1.3)},300" stroke="{INK}" stroke-width="14" fill="none" stroke-linecap="round"/>'
             f'<path d="M{_f(W + 40 - cam * 1.3)},0 Q{_f(W - 160 - cam * 1.3)},120 {_f(W - 260 - cam * 1.3)},300" stroke="#6f8a4a" stroke-width="8" fill="none" stroke-linecap="round"/>')
    for j in range(6):
        q = j / 6; px, py = W + 40 - cam * 1.3 - 300 * q, 300 * q * q + 40 * q
        f.append(f'<path d="M{_f(px)},{_f(py)} q{_f(-30)},{_f(20)} {_f(-70)},{_f(16)} q{_f(30)},{_f(-14)} {_f(70)},{_f(-16)}Z" fill="#8aa05a" stroke="{INK}" stroke-width="2"/>')
    return ''.join(b), ''.join(f)


def dien_ly(cam, t, tone):
    day = tone == 'ngay'
    wall = '#8F3029' if day else '#4a1c1a'
    vx, vy = 540 - cam * .4, 900          # diem tu phoi canh
    b = [f'<rect width="{W}" height="{H}" fill="{wall}"/>']
    # tran + xa go (lop xa)
    b.append(f'<path d="M0,0 L{W},0 L{_f(vx + 360)},430 L{_f(vx - 360)},430Z" fill="#5a2a1e"/>')
    for i in range(7):
        q = i / 6; y = 430 * (1 - q * .9)
        b.append(f'<path d="M{_f(vx - 360 - (540 - 360) * q * 1.6)},{_f(y)} L{_f(vx + 360 + (540 - 360) * q * 1.6)},{_f(y)}" stroke="{INK}" stroke-width="{_f(4 + 6 * q)}"/>')
    # cua hau mo ra san (chieu sau)
    b.append(f'<rect x="{_f(vx - 120)}" y="560" width="240" height="420" fill="{"#efe1b8" if day else "#2a3044"}" stroke="{INK}" stroke-width="5"/>')
    b.append(f'<path d="M{_f(vx - 120)},880 L{_f(vx + 120)},860" stroke="#8a9c84" stroke-width="40"/>')
    b.append(f'<path d="M{_f(vx - 60)},680 L{_f(vx)},620 L{_f(vx + 60)},680Z" fill="#7a2a22" stroke="{INK}" stroke-width="3"/>')
    # tuong sau hoa van (lop .25)
    for i in range(-2, 12):
        x = i * 150 - cam * .25
        if abs(x + 75 - vx) < 160: continue
        b.append(f'<rect x="{_f(x + 10)}" y="460" width="130" height="520" fill="#7a2a22" stroke="{INK}" stroke-width="3"/>')
        b.append(f'<circle cx="{_f(x + 75)}" cy="660" r="36" fill="none" stroke="{PAL["vang"]}" stroke-width="4"/>')
        b.append(f'<path d="M{_f(x + 47)},660 q28,-38 56,0 q-28,38 -56,0" fill="none" stroke="{PAL["vang"]}" stroke-width="3"/>')
    # hoanh phi
    b.append(f'<rect x="{_f(vx - 230)}" y="330" width="460" height="100" rx="8" fill="#2a1a12" stroke="{PAL["vang"]}" stroke-width="6"/>')
    b.append(f'<path d="M{_f(vx - 170)},380 L{_f(vx + 170)},380" stroke="{PAL["vang"]}" stroke-width="3" stroke-dasharray="26 18"/>')
    # 2 hang cot lui xa (phoi canh)
    for side in (-1, 1):
        for k in range(3):
            q = k / 3; sc = 1 - q * .45
            x = vx + side * (470 - 170 * q) - cam * (.6 - .2 * q); top = 420 + 60 * q; bot = 1290 - 270 * q
            b.append(f'<rect x="{_f(x - 30 * sc)}" y="{_f(top)}" width="{_f(60 * sc)}" height="{_f(bot - top)}" fill="#8a2a1e" stroke="{INK}" stroke-width="{_f(4 * sc)}"/>')
            b.append(f'<rect x="{_f(x - 38 * sc)}" y="{_f(bot - 26 * sc)}" width="{_f(76 * sc)}" height="{_f(26 * sc)}" fill="#a49b88" stroke="{INK}" stroke-width="3"/>')
            b.append(f'<path d="M{_f(x - 18 * sc)},{_f(top + 60)} q{_f(30 * sc)},{_f(60)} 0,{_f(140)} q{_f(-30 * sc)},{_f(60)} 0,{_f(140)}" stroke="{PAL["vang"]}" stroke-width="{_f(3 * sc)}" fill="none"/>')
    # long + den
    for sd in (-1, 1):
        lx = vx + sd * 330
        b.append(f'<path d="M{_f(lx)},430 L{_f(lx)},520" stroke="{INK}" stroke-width="4"/><ellipse cx="{_f(lx)}" cy="580" rx="44" ry="60" fill="#d8603a" stroke="{INK}" stroke-width="4"/>')
        b.append(f'<path d="M{_f(lx - 44)},580 L{_f(lx + 44)},580 M{_f(lx - 36)},555 L{_f(lx + 36)},555 M{_f(lx - 36)},605 L{_f(lx + 36)},605" stroke="{INK}" stroke-opacity=".5" stroke-width="2"/>')
        b.append(f'<path d="M{_f(lx)},640 l0,30" stroke="{PAL["vang"]}" stroke-width="5"/>')
        b.append(f'<ellipse cx="{_f(lx)}" cy="580" rx="44" ry="60" fill="#ffd27a" opacity="{.22 + .1 * math.sin(t * 3 + sd)}"/>')
    # be + ngai + long (lop .5)
    hx = vx
    for k in range(3):
        w_ = 300 + k * 40; yy = 1140 + k * 24
        b.append(f'<rect x="{_f(hx - w_)}" y="{yy}" width="{2 * w_}" height="24" fill="{"#7a3a26" if k % 2 == 0 else "#6a2e1e"}" stroke="{INK}" stroke-width="3"/>')
    b.append(f'<path d="M{_f(hx - 140)},1140 L{_f(hx - 140)},960 Q{_f(hx)},880 {_f(hx + 140)},960 L{_f(hx + 140)},1140Z" fill="#d9a52a" stroke="{INK}" stroke-width="4"/>')
    b.append(f'<path d="M{_f(hx - 110)},990 Q{_f(hx)},930 {_f(hx + 110)},990" stroke="{INK}" stroke-width="3" fill="none"/>')
    for sd in (-1, 1):   # tay ngai dau rong cach dieu
        b.append(f'<path d="M{_f(hx + sd * 140)},1060 q{_f(sd * 40)},-20 {_f(sd * 46)},-60 q{_f(-sd * 6)},-20 {_f(-sd * 26)},-10" fill="#d9a52a" stroke="{INK}" stroke-width="3"/>')
        b.append(f'<path d="M{_f(hx + sd * 230)},1140 L{_f(hx + sd * 230)},880 M{_f(hx + sd * 230)},880 q{_f(-sd * 50)},-60 0,-80 q{_f(sd * 50)},20 0,80" stroke="{INK}" stroke-width="5" fill="#8F3029"/>')   # long
    # lu huong + khoi
    b.append(f'<path d="M{_f(hx - 40)},1300 L{_f(hx + 40)},1300 L{_f(hx + 30)},1250 L{_f(hx - 30)},1250Z" fill="#8a7a4a" stroke="{INK}" stroke-width="3"/>')
    for k in range(3):
        ph = (t * .4 + k * .33) % 1
        b.append(f'<path d="M{_f(hx + (k - 1) * 10)},1248 q{_f(20 * math.sin(ph * 6))},{_f(-60)} 0,{_f(-120 * (.6 + ph * .6))}" stroke="#d8cdb4" stroke-opacity="{.7 * (1 - ph):.2f}" stroke-width="4" fill="none"/>')
    # san gach phoi canh
    b.append(f'<path d="M0,1210 L{W},1210 L{W},{H} L0,{H}Z" fill="#5a3a26"/>')
    for i in range(-8, 9):
        b.append(f'<path d="M{_f(vx + i * 40)},1210 L{_f(vx + i * 220 - cam * .5)},{H}" stroke="{INK}" stroke-opacity=".3" stroke-width="3"/>')
    for yy in (1250, 1310, 1400, 1530, 1720): b.append(f'<path d="M0,{yy} L{W},{yy}" stroke="{INK}" stroke-opacity=".25" stroke-width="3"/>')
    # cot do + rem tien canh 1.3
    f = []
    for x0 in (-50, 1010):
        x = x0 - cam * 1.3
        f.append(f'<rect x="{_f(x)}" y="0" width="120" height="{H}" fill="#7a1f17" stroke="{INK}" stroke-width="5"/><rect x="{_f(x + 18)}" y="0" width="16" height="{H}" fill="#fff" opacity=".12"/>')
    f.append(f'<path d="M{_f(-20 - cam * 1.3)},0 L{_f(260 - cam * 1.3)},0 Q{_f(160 - cam * 1.3)},180 {_f(60 - cam * 1.3)},260 Q{_f(10 - cam * 1.3)},300 {_f(-20 - cam * 1.3)},420Z" fill="#c4a050" stroke="{INK}" stroke-width="4"/>')
    f.append(f'<path d="M{_f(W + 20 - cam * 1.3)},0 L{_f(W - 260 - cam * 1.3)},0 Q{_f(W - 160 - cam * 1.3)},180 {_f(W - 60 - cam * 1.3)},260 Q{_f(W - 10 - cam * 1.3)},300 {_f(W + 20 - cam * 1.3)},420Z" fill="#c4a050" stroke="{INK}" stroke-width="4"/>')
    return ''.join(b), ''.join(f)


SCENES = {'song_nhu_nguyet': song_nhu_nguyet, 'dien_ly': dien_ly}


def field_rows(y0, y1, cam, k, col='#8aa05a'):
    """ruong lua bac thang phoi canh: cac luong lua chay ve diem tu."""
    o = [f'<rect x="0" y="{y0}" width="{W}" height="{y1 - y0}" fill="#a8b878"/>']
    vx = 540 - cam * k
    for i in range(-10, 11):
        o.append(f'<path d="M{_f(vx + i * 30)},{y0} L{_f(vx + i * 260)},{y1}" stroke="#7a8a4a" stroke-width="3" stroke-opacity=".6"/>')
    for j, yy in enumerate((y0 + 30, y0 + 80, y0 + 150, y0 + 250)):
        if yy < y1: o.append(f'<path d="M0,{yy} L{W},{yy}" stroke="{INK}" stroke-opacity=".35" stroke-width="{2 + j}"/>')
    r = random.Random(17)
    for _ in range(46):   # khom ma lua
        x = r.uniform(-80, W + 260) - cam * k; y = r.uniform(y0 + 10, y1 - 10); s_ = .5 + (y - y0) / (y1 - y0)
        o.append(f'<path d="M{_f(x)},{_f(y)} l{_f(-6 * s_)},{_f(-18 * s_)} M{_f(x)},{_f(y)} l0,{_f(-22 * s_)} M{_f(x)},{_f(y)} l{_f(6 * s_)},{_f(-18 * s_)}" stroke="{col}" stroke-width="{_f(3 * s_)}" stroke-linecap="round"/>')
    return ''.join(o)


def dinh(x, y, s_):
    """dinh lang mai cong."""
    return (f'<rect x="{_f(x - 120 * s_)}" y="{_f(y - 90 * s_)}" width="{_f(240 * s_)}" height="{_f(90 * s_)}" fill="#a07a4a" stroke="{INK}" stroke-width="3"/>'
            + ''.join(f'<rect x="{_f(x - 110 * s_ + i * 52 * s_)}" y="{_f(y - 90 * s_)}" width="{_f(10 * s_)}" height="{_f(90 * s_)}" fill="#7a2a22"/>' for i in range(5)) +
            f'<path d="M{_f(x - 170 * s_)},{_f(y - 70 * s_)} Q{_f(x - 150 * s_)},{_f(y - 100 * s_)} {_f(x - 120 * s_)},{_f(y - 104 * s_)} L{_f(x - 70 * s_)},{_f(y - 170 * s_)} L{_f(x + 70 * s_)},{_f(y - 170 * s_)} L{_f(x + 120 * s_)},{_f(y - 104 * s_)} Q{_f(x + 150 * s_)},{_f(y - 100 * s_)} {_f(x + 170 * s_)},{_f(y - 70 * s_)}Z" fill="#6a4a3a" stroke="{INK}" stroke-width="3.5"/>'
            f'<path d="M{_f(x - 70 * s_)},{_f(y - 170 * s_)} L{_f(x + 70 * s_)},{_f(y - 170 * s_)}" stroke="{PAL["vang"]}" stroke-width="5"/>'
            f'<path d="M{_f(x - 130 * s_)},{_f(y - 120 * s_)} L{_f(x + 130 * s_)},{_f(y - 120 * s_)}" stroke="{INK}" stroke-opacity=".4" stroke-width="2" stroke-dasharray="10 8"/>')


def lang_que(cam, t, tone):
    day = tone == 'ngay'
    b = [f'<linearGradient id="skyl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{"#e8d8ae" if day else "#2c3650"}"/><stop offset="1" stop-color="{"#f3e9cc" if day else "#46506a"}"/></linearGradient>',
         f'<rect width="{W}" height="{H}" fill="url(#skyl)"/>']
    for i, (x, y, s_) in enumerate(((160, 520, 1.2), (700, 470, 1.0), (960, 640, .8))):
        b.append(cloud(x - cam * .1 + math.sin(t * .3 + i) * 10, y, s_, '#f6eed6' if day else '#56627e'))
    b.append(birds(t, cam, .15, 4, 600))
    b.append(mountains(940, cam, .2, '#b4bea6' if day else '#3d4a58', 8, 220))
    b.append(haze(820, 1000, '#f3e9cc' if day else '#46506a', .55))
    # luy tre lang + mai nha xa (lop .4)
    b.append(f'<rect x="0" y="960" width="{W}" height="80" fill="#8aa05a"/>')
    for i in range(-1, 9):
        x = i * 150 - cam * .4
        b.append(f'<path d="M{_f(x - 70)},1000 q30,-120 70,-140 q40,20 70,140Z" fill="#6f8a4a" stroke="{INK}" stroke-width="2.5"/>')
    b.append(dinh(800 - cam * .45, 1030, .9)); b.append(hut(230 - cam * .45, 1030, .9)); b.append(hut(420 - cam * .45, 1040, .7, '#c49a6a'))
    b.append(f'<path d="M0,1040 L{W},1040" stroke="{INK}" stroke-width="3"/>')
    b.append(field_rows(1040, 1250, cam, .6))
    # bo ruong + duong dat (lop nhan vat)
    b.append(f'<path d="M0,1250 L{W},1250 L{W},{H} L0,{H}Z" fill="#c9ab76"/><path d="M0,1250 L{W},1250" stroke="{INK}" stroke-width="3"/>')
    b.append(f'<path d="M{_f(380 - cam)},1250 Q{_f(500 - cam)},1500 {_f(300 - cam)},{H}" stroke="#b8955e" stroke-width="160" fill="none" stroke-opacity=".6"/>')
    b.append(tufts(1260, 1420, cam, 1.0, 31, 22))
    b.append(bamboo(980 - cam * .9, 1260, 380, t, 1.0))
    f = [reeds(-140, H + 20, 9, cam, 1.3, t, 41, 300, '#6a7a3a'), tufts(1520, 1900, cam, 1.3, 43, 24, '#5a6a3a')]
    return ''.join(b), ''.join(f)


def catapult(x, y, s_, arm):
    """may ban da kieu Tong (cau tre gat). arm 0..1 = dang vung."""
    a = math.radians(-60 + 120 * arm); L = 150 * s_
    ex, ey = x + math.cos(a) * L, y - 120 * s_ + math.sin(a) * L
    return (f'<path d="M{_f(x - 50 * s_)},{_f(y)} L{_f(x)},{_f(y - 120 * s_)} L{_f(x + 50 * s_)},{_f(y)}" stroke="{INK}" stroke-width="{_f(9 * s_)}" fill="none"/>'
            f'<path d="M{_f(x - 50 * s_)},{_f(y)} L{_f(x)},{_f(y - 120 * s_)} L{_f(x + 50 * s_)},{_f(y)}" stroke="#8a6a3a" stroke-width="{_f(5 * s_)}" fill="none"/>'
            f'<rect x="{_f(x - 70 * s_)}" y="{_f(y - 8 * s_)}" width="{_f(140 * s_)}" height="{_f(16 * s_)}" fill="#6a4a2a" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M{_f(2 * x - ex)},{_f(2 * (y - 120 * s_) - ey)} L{_f(ex)},{_f(ey)}" stroke="{INK}" stroke-width="{_f(10 * s_)}" stroke-linecap="round"/>'
            f'<path d="M{_f(2 * x - ex)},{_f(2 * (y - 120 * s_) - ey)} L{_f(ex)},{_f(ey)}" stroke="#a07a4a" stroke-width="{_f(6 * s_)}" stroke-linecap="round"/>'
            f'<circle cx="{_f(ex)}" cy="{_f(ey)}" r="{_f(10 * s_)}" fill="#7a6a5a" stroke="{INK}" stroke-width="2"/>')


def trai_tong(cam, t, tone):
    """trai quan Tong o bo bac: nhin tu phia Tong, xa la song + bo nam (phong tuyen Ly)."""
    day = tone == 'ngay'
    b = [f'<linearGradient id="skyt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{"#d9c9a0" if day else "#2a3048"}"/><stop offset="1" stop-color="{"#ece0bd" if day else "#4a4a5e"}"/></linearGradient>',
         f'<rect width="{W}" height="{H}" fill="url(#skyt)"/>']
    b.append(f'<circle cx="{_f(240 - cam * .1)}" cy="600" r="56" fill="{"#e9c46a" if day else "#efe6c8"}" stroke="{INK}" stroke-width="3" opacity=".9"/>')
    for i, (x, y, s_) in enumerate(((620, 500, 1.2), (180, 720, .8))): b.append(cloud(x - cam * .1, y, s_, '#efe4c4' if day else '#56627e'))
    b.append(mountains(960, cam, .2, '#9aa894' if day else '#3a4656', 12, 240))
    b.append(haze(860, 1010, '#ece0bd' if day else '#4a4a5e', .5))
    # bo nam xa: luy dat + coc + co do (phong tuyen Ly)
    b.append(f'<rect x="0" y="990" width="{W}" height="40" fill="#a8906a"/>')
    b.append(stakes(-120, 1012, 60, cam, .35))
    for i in range(6): b.append(flag(60 + i * 200 - cam * .35, 1000, 70, t, '#8F3029', i))
    b.append(water(1030, 1110, t, cam, .45))
    # bo bac: trai Tong (lop .7)
    b.append(f'<path d="M0,1110 L{W},1110 L{W},{H} L0,{H}Z" fill="#b8a27a"/><path d="M0,1110 L{W},1110" stroke="{INK}" stroke-width="3"/>')
    for i in range(7): b.append(tent(-40 + i * 190 - cam * .7, 1200, 1.4 + (i % 2) * .2))
    b.append(catapult(860 - cam * .7, 1230, 1.0, .5 + .5 * math.sin(t * 1.2)))
    for i in range(4): b.append(flag(140 + i * 280 - cam * .7, 1210, 170, t, '#3a3a42', i))
    b.append(f'<path d="M0,1250 L{W},1250" stroke="{INK}" stroke-opacity=".4" stroke-width="3"/>')
    b.append(tufts(1260, 1420, cam, 1.0, 51, 20, '#8a8a5a'))
    # khoi bep
    for k in range(3):
        ph = (t * .3 + k * .33) % 1
        b.append(f'<path d="M{_f(330 - cam * .7)},1180 q{_f(30 * math.sin(ph * 6))},-80 0,{_f(-200 * (.5 + ph))}" stroke="#d8cdb4" stroke-opacity="{.6 * (1 - ph):.2f}" stroke-width="10" fill="none" stroke-linecap="round"/>')
    f = [reeds(-100, H + 20, 8, cam, 1.3, t, 52, 280, '#7a7a4a'), tufts(1520, 1900, cam, 1.3, 53, 20, '#6a6a3a')]
    return ''.join(b), ''.join(f)


def den_dem(cam, t, tone):
    """den tho ben song ban dem: mai cong, huong khoi, den long, anh trang."""
    b = [f'<linearGradient id="skyd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c2440"/><stop offset="1" stop-color="#3a4462"/></linearGradient>',
         f'<rect width="{W}" height="{H}" fill="url(#skyd)"/>']
    b.append(f'<circle cx="{_f(830 - cam * .1)}" cy="560" r="64" fill="#efe6c8" stroke="{INK}" stroke-width="3"/><circle cx="{_f(830 - cam * .1)}" cy="560" r="120" fill="#efe6c8" opacity=".12"/>')
    r = random.Random(61)
    for _ in range(40): b.append(f'<circle cx="{_f(r.uniform(0, W))}" cy="{_f(r.uniform(260, 900))}" r="{_f(r.uniform(1.5, 3.5))}" fill="#efe6c8" opacity="{.4 + .4 * math.sin(t * 2 + _):.2f}"/>')
    b.append(mountains(980, cam, .2, '#2e3a4c', 14, 200))
    b.append(water(1000, 1100, t, cam, .4))
    # cay da co thu ben den (lop .6)
    tx = 150 - cam * .6
    b.append(f'<path d="M{_f(tx)},1260 Q{_f(tx + 20)},1100 {_f(tx - 10)},980" stroke="{INK}" stroke-width="44" fill="none"/><path d="M{_f(tx)},1260 Q{_f(tx + 20)},1100 {_f(tx - 10)},980" stroke="#4a3a2e" stroke-width="34" fill="none"/>')
    for i in range(7): b.append(f'<circle cx="{_f(tx - 130 + i * 50)}" cy="{_f(900 + (i % 3) * 40)}" r="{90 - (i % 2) * 20}" fill="#2e4a36" stroke="{INK}" stroke-width="3"/>')
    # den (lop .7)
    dx = 620 - cam * .7
    b.append(f'<rect x="{_f(dx - 240)}" y="1080" width="480" height="180" fill="#6a3a2a" stroke="{INK}" stroke-width="4"/>')
    for i in range(5): b.append(f'<rect x="{_f(dx - 220 + i * 105)}" y="1080" width="18" height="180" fill="#4a2018"/>')
    b.append(f'<rect x="{_f(dx - 60)}" y="1130" width="120" height="130" fill="#ffcf73" opacity="{.75 + .15 * math.sin(t * 7):.2f}" stroke="{INK}" stroke-width="3"/>')
    b.append(f'<path d="M{_f(dx - 320)},1100 Q{_f(dx - 290)},1050 {_f(dx - 240)},1046 L{_f(dx - 160)},960 L{_f(dx + 160)},960 L{_f(dx + 240)},1046 Q{_f(dx + 290)},1050 {_f(dx + 320)},1100Z" fill="#3a2a26" stroke="{INK}" stroke-width="4"/>')
    b.append(f'<path d="M{_f(dx - 160)},960 L{_f(dx + 160)},960" stroke="{PAL["vang"]}" stroke-width="6"/><path d="M{_f(dx - 330)},1100 q-20,-40 -6,-70 M{_f(dx + 330)},1100 q20,-40 6,-70" stroke="{INK}" stroke-width="7" fill="none"/>')
    for sd in (-1, 1):
        lx = dx + sd * 170
        b.append(f'<path d="M{_f(lx)},1100 l0,24" stroke="{INK}" stroke-width="3"/><ellipse cx="{_f(lx)}" cy="1150" rx="22" ry="30" fill="#d8603a" stroke="{INK}" stroke-width="3"/><ellipse cx="{_f(lx)}" cy="1150" rx="60" ry="70" fill="#ffd27a" opacity="{.18 + .06 * math.sin(t * 4 + sd):.2f}"/>')
    b.append(f'<path d="M0,1260 L{W},1260 L{W},{H} L0,{H}Z" fill="#4a4436"/><path d="M0,1260 L{W},1260" stroke="{INK}" stroke-width="3"/>')
    for k in range(3):   # khoi huong bay qua san
        ph = (t * .25 + k * .33) % 1
        b.append(f'<path d="M{_f(dx + (k - 1) * 40)},1250 q{_f(40 * math.sin(ph * 5))},-90 {_f(10)},{_f(-260 * (.5 + ph))}" stroke="#d8cdb4" stroke-opacity="{.45 * (1 - ph):.2f}" stroke-width="7" fill="none" stroke-linecap="round"/>')
    b.append(tufts(1270, 1420, cam, 1.0, 62, 18, '#5a6a4a'))
    f = [reeds(-120, H + 20, 10, cam, 1.3, t, 63, 320, '#3a4a32'), reeds(860, H + 20, 7, cam, 1.3, t, 64, 300, '#3a4a32')]
    return ''.join(b), ''.join(f)


def ban_do(cam, t, tone):
    """ban do giay: Dai Viet - Tong, song Nhu Nguyet, Thang Long, Ung Chau, bien Dong Kenh. Ve kieu muc tren giay."""
    b = [f'<rect width="{W}" height="{H}" fill="{PAL["giay"]}"/><g transform="translate(0 -60)">']
    # bien phia dong
    b.append(f'<path d="M760,1400 Q860,1180 1000,1120 L1080,1080 L1080,1600 L700,1600Z" fill="#b8c8be" stroke="{INK}" stroke-width="3"/>')
    for j in range(5): b.append(f'<path d="M{820 + j * 40},{1300 + j * 40} q14,-8 28,0 q14,8 28,0" stroke="{PAL["cham"]}" stroke-width="2.5" fill="none"/>')
    # bien gioi (net dut)
    b.append(f'<path d="M60,820 Q300,780 520,900 T1060,880" stroke="{PAL["son"]}" stroke-width="5" stroke-dasharray="18 12" fill="none"/>')
    # nui
    r = random.Random(71)
    for _ in range(18):
        x, y = r.uniform(80, 1000), r.uniform(560, 1000)
        b.append(f'<path d="M{_f(x - 30)},{_f(y)} L{_f(x)},{_f(y - 44)} L{_f(x + 30)},{_f(y)}" fill="#c9b78a" stroke="{INK}" stroke-width="2.5"/>')
    # song Nhu Nguyet + song Hong
    b.append(f'<path d="M120,1040 Q360,1120 520,1100 T860,1240 L900,1300" stroke="{PAL["cham"]}" stroke-width="16" fill="none" stroke-linecap="round"/>')
    b.append(f'<path d="M80,1300 Q300,1240 460,1330 T760,1420" stroke="{PAL["cham"]}" stroke-width="12" fill="none" stroke-linecap="round" opacity=".7"/>')
    b.append(f'<path d="M150,1080 Q380,1160 530,1140 T850,1280" stroke="{PAL["son"]}" stroke-width="6" stroke-dasharray="4 10" fill="none"/>')   # phong tuyen
    b.append(f'<circle cx="420" cy="1300" r="16" fill="{PAL["son"]}" stroke="{INK}" stroke-width="3"/><circle cx="420" cy="1300" r="28" fill="none" stroke="{INK}" stroke-width="3"/>')
    b.append(f'<circle cx="330" cy="660" r="14" fill="#3a3a42" stroke="{INK}" stroke-width="3"/>')
    F = 'Be Vietnam Pro, Inter, DejaVu Sans'
    for x, y, txt, fs, col in ((560, 700, 'NHÀ TỐNG', 54, '#3a3a42'), (330, 720, 'Ung Châu', 34, INK), (700, 1010, 'ĐẠI VIỆT', 54, PAL['son']),
                               (640, 1150, 'sông Như Nguyệt', 32, PAL['cham']), (420, 1370, 'Thăng Long', 36, INK), (900, 1460, 'Đông Kênh', 32, PAL['cham'])):
        b.append(f'<text x="{x}" y="{y}" font-family="{F}" font-weight="800" font-size="{fs}" fill="{col}" text-anchor="middle" stroke="{PAL["giay"]}" stroke-width="6" paint-order="stroke">{txt}</text>')
    b.append('</g>')
    return ''.join(b), ''


SCENES.update({'lang_que': lang_que, 'trai_tong': trai_tong, 'den_dem': den_dem, 'ban_do': ban_do})


def palm(x, y, h, t, s_=1.0, ph=0.0):
    """cay dua mien Tay: than cong, tan la xoe."""
    lean = 30 * s_ + math.sin(t * .8 + ph) * 4
    tx, ty = x + lean, y - h
    o = [f'<path d="M{_f(x)},{_f(y)} Q{_f(x + lean * .2)},{_f(y - h * .6)} {_f(tx)},{_f(ty)}" stroke="{INK}" stroke-width="{_f(14 * s_)}" fill="none" stroke-linecap="round"/>',
         f'<path d="M{_f(x)},{_f(y)} Q{_f(x + lean * .2)},{_f(y - h * .6)} {_f(tx)},{_f(ty)}" stroke="#8a6a4a" stroke-width="{_f(9 * s_)}" fill="none" stroke-linecap="round"/>']
    for k in range(7):
        a = math.radians(-170 + k * 27 + math.sin(t * 1.2 + k + ph) * 4); L = (70 + (k % 2) * 20) * s_
        ex, ey = tx + math.cos(a) * L, ty + math.sin(a) * L * .7 + 30 * s_
        o.append(f'<path d="M{_f(tx)},{_f(ty)} Q{_f(tx + math.cos(a) * L * .5)},{_f(ty + math.sin(a) * L * .5 - 18 * s_)} {_f(ex)},{_f(ey)}" stroke="{INK}" stroke-width="{_f(9 * s_)}" fill="none" stroke-linecap="round"/>'
                 f'<path d="M{_f(tx)},{_f(ty)} Q{_f(tx + math.cos(a) * L * .5)},{_f(ty + math.sin(a) * L * .5 - 18 * s_)} {_f(ex)},{_f(ey)}" stroke="#6f8a4a" stroke-width="{_f(5 * s_)}" fill="none" stroke-linecap="round"/>')
    o.append(f'<circle cx="{_f(tx)}" cy="{_f(ty + 8 * s_)}" r="{_f(9 * s_)}" fill="#7a8a3a" stroke="{INK}" stroke-width="2"/>')
    return ''.join(o)


def nipa(x, y, s_, t):
    """dua nuoc ven bo: la dai moc tu goc."""
    o = []
    for k in range(6):
        a = math.radians(-160 + k * 28 + math.sin(t + k) * 3); L = 120 * s_
        o.append(f'<path d="M{_f(x)},{_f(y)} Q{_f(x + math.cos(a) * L * .5)},{_f(y + math.sin(a) * L * .7 - 20 * s_)} {_f(x + math.cos(a) * L)},{_f(y + math.sin(a) * L * .55)}" stroke="{INK}" stroke-width="{_f(10 * s_)}" fill="none" stroke-linecap="round"/>'
                 f'<path d="M{_f(x)},{_f(y)} Q{_f(x + math.cos(a) * L * .5)},{_f(y + math.sin(a) * L * .7 - 20 * s_)} {_f(x + math.cos(a) * L)},{_f(y + math.sin(a) * L * .55)}" stroke="#5f7a3a" stroke-width="{_f(6 * s_)}" fill="none" stroke-linecap="round"/>')
    return ''.join(o)


def song_tien(cam, t, tone):
    """song Tien (My Tho) 1785: mien Tay phang, song rong, cu lao dua giua dong, bo gan dua nuoc + bun."""
    day = tone == 'ngay'
    b = [f'<linearGradient id="skys" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{"#e6d6aa" if day else "#2c3650"}"/><stop offset="1" stop-color="{"#f4ead0" if day else "#46506a"}"/></linearGradient>',
         f'<rect width="{W}" height="{H}" fill="url(#skys)"/>']
    b.append(f'<circle cx="{_f(260 - cam * .1)}" cy="600" r="64" fill="{"#e9a24a" if day else "#efe6c8"}" stroke="{INK}" stroke-width="3"/>')
    for i, (x, y, s_) in enumerate(((620, 480, 1.3), (160, 720, .9), (900, 640, 1.0))):
        b.append(cloud(x - cam * .1 + math.sin(t * .3 + i) * 10, y, s_, '#f6eed6' if day else '#56627e'))
    b.append(birds(t, cam, .15, 5, 640))
    # bo xa: day dua thap (lop .25)
    b.append(f'<rect x="0" y="930" width="{W}" height="40" fill="{"#9aa880" if day else "#3a4a40"}"/>')
    for i in range(-2, 16):
        x = i * 80 - cam * .25
        b.append(palm(x, 960, 90 + (i % 3) * 20, t, .55, i))
    b.append(haze(880, 1000, '#f4ead0' if day else '#46506a', .45))
    # mat song rong
    b.append(water(965, 1250, t, cam, .5))
    # cu lao giua song (lop .45)
    cx = 640 - cam * .45
    b.append(f'<path d="M{_f(cx - 260)},1060 Q{_f(cx)},1020 {_f(cx + 260)},1060 Q{_f(cx)},1080 {_f(cx - 260)},1060Z" fill="#8aa05a" stroke="{INK}" stroke-width="3"/>')
    for k in range(6): b.append(palm(cx - 200 + k * 80, 1060, 70 + (k % 2) * 25, t, .5, k + 3))
    # bo gan: bun + dua nuoc (lop .8)
    b.append(f'<path d="M0,1250 Q{W / 2},1232 {W},1250 L{W},{H} L0,{H}Z" fill="#a8885a"/>')
    b.append(f'<path d="M0,1250 Q{W / 2},1232 {W},1250" stroke="{INK}" stroke-width="3" fill="none"/>')
    b.append(f'<path d="M0,1300 L{W},1300 L{W},{H} L0,{H}Z" fill="#c2a36e"/>')
    b.append(tufts(1300, 1440, cam, 1.0, 81, 20, '#6a7a3a'))
    for x in (-40, 1010): b.append(nipa(x - cam * .8, 1290, 1.1, t))
    f = [reeds(-140, H + 20, 10, cam, 1.3, t, 82, 320, '#5a6a3a'), tufts(1520, 1900, cam, 1.3, 83, 24, '#5a6a3a'),
         palm(1060 - cam * 1.3, H + 60, 900, t, 1.6, 9)]
    return ''.join(b), ''.join(f)


def ban_do_tac(cam, t, tone):
    """ban do chien thuat khuc song Tien Rach Gam – Xoai Mut (huong Bac len tren, nuoc chay trai -> phai ra bien)."""
    F = 'Be Vietnam Pro, Inter, DejaVu Sans'
    b = [f'<rect width="{W}" height="{H}" fill="{PAL["giay"]}"/>']
    b.append(f'<rect x="40" y="560" width="1000" height="860" rx="18" fill="#efe1b8" stroke="{INK}" stroke-width="4"/>')
    for gx in range(140, 1040, 100): b.append(f'<path d="M{gx},564 L{gx},1416" stroke="{INK}" stroke-opacity=".07" stroke-width="2"/>')
    # bo dat 2 ben + song
    b.append(f'<path d="M44,930 Q300,900 560,935 T1036,920 L1036,1140 Q800,1170 560,1135 T44,1150Z" fill="#9fb7bd" stroke="{INK}" stroke-width="4"/>')
    # 2 con rach phia bac
    for x, nm in ((260, 'Xoài Mút'), (840, 'Rạch Gầm')):
        b.append(f'<path d="M{x},918 Q{x - 30},800 {x + 10},640" stroke="#9fb7bd" stroke-width="34" fill="none"/>'
                 f'<path d="M{x},918 Q{x - 30},800 {x + 10},640" stroke="{INK}" stroke-width="3" fill="none" stroke-dasharray="2 0" opacity=".0"/>'
                 f'<text x="{x + 30}" y="700" font-family="{F}" font-weight="800" font-size="32" fill="{PAL["cham"]}">{nm}</text>')
    # cu lao
    b.append(f'<path d="M420,1030 Q560,990 700,1030 Q560,1062 420,1030Z" fill="#b6c08a" stroke="{INK}" stroke-width="3"/>')
    b.append(f'<path d="M760,1060 Q820,1040 880,1062 Q820,1080 760,1060Z" fill="#b6c08a" stroke="{INK}" stroke-width="3"/>')
    b.append(f'<text x="560" y="1100" font-family="{F}" font-weight="700" font-size="26" fill="{INK}" text-anchor="middle">cù lao Thới Sơn</text>')
    # nhan dia danh
    for x, y, nm in ((110, 880, 'Trà Tân'), (990, 880, 'Mỹ Tho')):
        b.append(f'<circle cx="{x}" cy="{y + 14}" r="12" fill="{PAL["son"] if nm == "Mỹ Tho" else "#2a3a6a"}" stroke="{INK}" stroke-width="3"/>'
                 f'<text x="{x}" y="{y - 10}" font-family="{F}" font-weight="800" font-size="34" fill="{INK}" text-anchor="middle">{nm}</text>')
    b.append(f'<text x="540" y="1230" font-family="{F}" font-weight="800" font-size="34" fill="{PAL["cham"]}" text-anchor="middle">sông Tiền → ra biển</text>')
    b.append(f'<path d="M980,1300 L980,1240 M960,1262 L980,1240 L1000,1262" stroke="{INK}" stroke-width="5" fill="none"/><text x="980" y="1340" font-family="{F}" font-weight="800" font-size="28" fill="{INK}" text-anchor="middle">BẮC</text>')
    return ''.join(b), ''


SCENES.update({'song_tien': song_tien, 'ban_do_tac': ban_do_tac})


# ---------------- 30/11: Ky Su Chien ky 9 (Mac Dang Dung) ----------------
def net_pole(x, y, s_):
    """gian luoi phoi tren bai (2 coc + luoi ke o)."""
    o = [f'<path d="M{_f(x - 80 * s_)},{_f(y)} L{_f(x - 80 * s_)},{_f(y - 170 * s_)} M{_f(x + 80 * s_)},{_f(y)} L{_f(x + 80 * s_)},{_f(y - 170 * s_)}" stroke="{INK}" stroke-width="{_f(7 * s_)}"/>',
         f'<path d="M{_f(x - 80 * s_)},{_f(y - 160 * s_)} Q{_f(x)},{_f(y - 120 * s_)} {_f(x + 80 * s_)},{_f(y - 160 * s_)} L{_f(x + 70 * s_)},{_f(y - 40 * s_)} Q{_f(x)},{_f(y - 10 * s_)} {_f(x - 70 * s_)},{_f(y - 40 * s_)}Z" fill="#8a7a5a" fill-opacity=".35" stroke="{INK}" stroke-width="2.5"/>']
    for k in range(1, 6):
        xx = x - 80 * s_ + k * 160 * s_ / 6
        o.append(f'<path d="M{_f(xx)},{_f(y - 150 * s_)} L{_f(xx)},{_f(y - 30 * s_)}" stroke="{INK}" stroke-opacity=".45" stroke-width="2"/>')
    for k in range(1, 5):
        yy = y - 150 * s_ + k * 24 * s_
        o.append(f'<path d="M{_f(x - 76 * s_)},{_f(yy)} Q{_f(x)},{_f(yy + 24 * s_)} {_f(x + 76 * s_)},{_f(yy)}" stroke="{INK}" stroke-opacity=".45" stroke-width="2" fill="none"/>')
    return ''.join(o)


def lang_chai(cam, t, tone):
    """lang chai ven bien (Co Trai, Hai Phong ngay nay): bien, thuyen, luoi phoi, nha tranh."""
    day = tone == 'ngay'
    b = [f'<linearGradient id="skyc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{"#e6d7ac" if day else "#2c3650"}"/><stop offset="1" stop-color="{"#f4ebcf" if day else "#46506a"}"/></linearGradient>',
         f'<rect width="{W}" height="{H}" fill="url(#skyc)"/>']
    for i, (x, y, s_) in enumerate(((180, 540, 1.1), (760, 480, .9))):
        b.append(cloud(x - cam * .1 + math.sin(t * .3 + i) * 10, y, s_, '#f6eed6' if day else '#56627e'))
    b.append(f'<circle cx="{_f(860 - cam * .05)}" cy="640" r="56" fill="{"#e2582a" if day else "#e8e0c0"}" opacity=".85"/>')
    b.append(birds(t, cam, .15, 5, 660))
    b.append(mountains(930, cam, .15, '#b4bea6' if day else '#3d4a58', 23, 120))
    # bien
    b.append(water(900, 1190, t, cam, .3))
    for j, (x, y, s_) in enumerate(((260, 1010, .9), (640, 960, .6), (900, 1060, 1.0))):
        xx = x - cam * .35 + math.sin(t * .5 + j) * 12; yy = y + math.sin(t * 1.3 + j) * 4
        b.append(boat_small(xx, yy, s_ * 1.4)); b.append(f'<path d="M{_f(xx)},{_f(yy - 12 * s_)} L{_f(xx)},{_f(yy - 120 * s_)}" stroke="{INK}" stroke-width="3"/>'
                                                         f'<path d="M{_f(xx)},{_f(yy - 116 * s_)} L{_f(xx + 50 * s_)},{_f(yy - 30 * s_)} L{_f(xx)},{_f(yy - 30 * s_)}Z" fill="#c9a86a" stroke="{INK}" stroke-width="2.5"/>')
    # bai cat + song vo bo
    b.append(f'<path d="M0,1190 Q270,1170 540,1192 T{W},1186 L{W},{H} L0,{H}Z" fill="#dcc89a" stroke="{INK}" stroke-width="3"/>')
    for i in range(-1, 8):
        x = (i * 170 + t * 25) % (W + 200) - 100 - cam * .5
        b.append(f'<path d="M{_f(x)},1200 q30,-10 60,0" stroke="#fff" stroke-width="4" fill="none" opacity=".7"/>')
    b.append(hut(120 - cam * .6, 1250, 1.0, '#a07a4a')); b.append(hut(980 - cam * .6, 1245, .85))
    b.append(net_pole(760 - cam * .7, 1270, 1.0))
    b.append(boat_small(380 - cam * .7, 1262, 2.0))
    b.append(tufts(1300, 1460, cam, 1.0, 51, 14, '#8a8a4a'))
    f = [tufts(1560, 1900, cam, 1.3, 53, 16, '#7a7a3a')]
    return ''.join(b), ''.join(f)


def ai_nam_quan(cam, t, tone, flag_col='#5a1a1a'):
    """cua ai Nam Quan: hai suon nui doc, tuong da chan ngang deo, cong co lau, co nha Minh tren tuong."""
    day = tone == 'ngay'
    b = [f'<linearGradient id="skyq" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{"#ddd2b0" if day else "#262e46"}"/><stop offset="1" stop-color="{"#efe6c8" if day else "#3e4862"}"/></linearGradient>',
         f'<rect width="{W}" height="{H}" fill="url(#skyq)"/>']
    b.append(cloud(200 - cam * .1, 470, 1.0, '#f2ead0' if day else '#56627e'))
    b.append(cloud(780 - cam * .1, 420, .8, '#f2ead0' if day else '#56627e'))
    b.append(mountains(860, cam, .12, '#b8c0aa' if day else '#3d4a58', 61, 260))
    b.append(haze(740, 900, '#efe6c8' if day else '#3e4862', .6))
    # hai suon nui doc ep vao deo (lop .3)
    gx = 540 - cam * .3
    b.append(f'<path d="M-60,1240 L-60,640 L120,560 L260,700 L{_f(gx - 210)},900 L{_f(gx - 150)},1240Z" fill="#7d8f6a" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>')
    b.append(f'<path d="M{W + 60},1240 L{W + 60},620 L940,540 L820,700 L{_f(gx + 210)},900 L{_f(gx + 150)},1240Z" fill="#6f8160" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>')
    for x0, y0 in ((60, 700), (180, 820), (940, 680), (860, 820)):
        b.append(f'<path d="M{_f(x0 - cam * .3)},{y0} q-30,70 -60,140" stroke="{INK}" stroke-opacity=".35" stroke-width="3" fill="none"/>')
    # tuong da chan deo
    wy = 1080
    b.append(f'<rect x="-60" y="{wy - 150}" width="{W + 120}" height="150" fill="#a49b88" stroke="{INK}" stroke-width="4"/>')
    for i in range(-2, 30):
        x = i * 44 - cam * .4
        b.append(f'<rect x="{_f(x)}" y="{wy - 176}" width="26" height="26" fill="#a49b88" stroke="{INK}" stroke-width="3"/>')
    for r_ in range(4):
        y = wy - 150 + r_ * 38
        for i in range(-1, 16):
            x = i * 90 + (r_ % 2) * 45 - cam * .4
            b.append(f'<path d="M{_f(x)},{y} l0,38" stroke="{INK}" stroke-opacity=".25" stroke-width="2"/>')
        b.append(f'<path d="M-60,{y} L{W + 60},{y}" stroke="{INK}" stroke-opacity=".25" stroke-width="2"/>')
    # cong + lau
    b.append(f'<path d="M{_f(gx - 90)},{wy} L{_f(gx - 90)},{wy - 90} Q{_f(gx)},{wy - 170} {_f(gx + 90)},{wy - 90} L{_f(gx + 90)},{wy}Z" fill="#2a1e16" stroke="{INK}" stroke-width="4"/>')
    b.append(f'<rect x="{_f(gx - 170)}" y="{wy - 290}" width="340" height="120" fill="#8F3029" stroke="{INK}" stroke-width="4"/>')
    for i in range(5): b.append(f'<rect x="{_f(gx - 150 + i * 70)}" y="{wy - 270}" width="30" height="80" fill="#5a1e16" stroke="{INK}" stroke-width="2"/>')
    b.append(f'<path d="M{_f(gx - 240)},{wy - 280} Q{_f(gx - 200)},{wy - 300} {_f(gx - 160)},{wy - 310} L{_f(gx - 80)},{wy - 390} L{_f(gx + 80)},{wy - 390} L{_f(gx + 160)},{wy - 310} Q{_f(gx + 200)},{wy - 300} {_f(gx + 240)},{wy - 280}Z" fill="#4a3a2e" stroke="{INK}" stroke-width="4"/>')
    b.append(f'<path d="M{_f(gx - 80)},{wy - 390} L{_f(gx + 80)},{wy - 390}" stroke="{PAL["vang"]}" stroke-width="6"/>')
    b.append(f'<rect x="{_f(gx - 120)}" y="{wy - 262}" width="240" height="64" rx="6" fill="#2a1a12" stroke="{PAL["vang"]}" stroke-width="4"/>')
    b.append(f'<text x="{_f(gx)}" y="{wy - 217}" font-family="Be Vietnam Pro, Inter, DejaVu Sans" font-weight="800" font-size="38" fill="{PAL["vang"]}" text-anchor="middle">NAM QUAN</text>')
    # co tren tuong (phia Minh)
    for i, x in enumerate((90, 260, 820, 990)):
        b.append(flag(x - cam * .4, wy - 176, 130, t, flag_col, i))
    # duong dat dan vao cong + nen
    b.append(f'<path d="M0,{wy} L{W},{wy} L{W},{H} L0,{H}Z" fill="#b89a6a"/><path d="M0,{wy} L{W},{wy}" stroke="{INK}" stroke-width="3"/>')
    b.append(f'<path d="M{_f(gx - 90)},{wy} L{_f(gx + 90)},{wy} L{_f(gx + 420 - cam * .6)},{H} L{_f(gx - 420 - cam * .6)},{H}Z" fill="#c9ab76" opacity=".8"/>')
    b.append(tufts(1110, 1440, cam, 1.0, 63, 26, '#6f7a44'))
    f = [tufts(1560, 1900, cam, 1.3, 65, 18, '#5a6a3a'), reeds(-120, H + 20, 6, cam, 1.3, t, 67, 260, '#6a7a3a')]
    return ''.join(b), ''.join(f)


def ban_do_mac(cam, t, tone, era='mac'):
    """ban do giay thoi Mac (the ky 16): Nha Minh o bac, ai Nam Quan, Thang Long, Co Trai ven bien, Thanh Hoa phia nam, vung bien gioi Kham Chau."""
    F_ = 'Be Vietnam Pro, Inter, DejaVu Sans'
    b = [f'<rect width="{W}" height="{H}" fill="{PAL["giay"]}"/><g transform="translate(162 -6) scale(.7)">']
    b.append(f'<path d="M700,1560 Q760,1300 860,1160 Q930,1020 1000,960 L1080,930 L1080,1700 L640,1700Z" fill="#b8c8be" stroke="{INK}" stroke-width="3"/>')
    for j in range(6): b.append(f'<path d="M{860 + j * 30},{1260 + j * 60} q14,-8 28,0 q14,8 28,0" stroke="{PAL["cham"]}" stroke-width="2.5" fill="none"/>')
    b.append(f'<path d="M40,830 Q260,760 420,820 Q600,880 760,820 Q880,780 1000,900" stroke="{PAL["son"]}" stroke-width="6" stroke-dasharray="18 12" fill="none"/>')
    r = random.Random(91)
    for _ in range(22):
        x, y = r.uniform(70, 840), r.uniform(560, 1120)
        if abs(y - 820) < 40: continue
        b.append(f'<path d="M{_f(x - 28)},{_f(y)} L{_f(x)},{_f(y - 40)} L{_f(x + 28)},{_f(y)}" fill="#c9b78a" stroke="{INK}" stroke-width="2.5"/>')
    b.append(f'<path d="M100,1080 Q330,1150 470,1240 T760,1380" stroke="{PAL["cham"]}" stroke-width="14" fill="none" stroke-linecap="round"/>')
    # ai Nam Quan (cong nho tren bien gioi)
    b.append(f'<rect x="372" y="792" width="56" height="34" fill="#a49b88" stroke="{INK}" stroke-width="3"/><path d="M364,794 L400,770 L436,794Z" fill="#8F3029" stroke="{INK}" stroke-width="3"/>')
    b.append(f'<circle cx="460" cy="1250" r="16" fill="{PAL["son"]}" stroke="{INK}" stroke-width="3"/><circle cx="460" cy="1250" r="28" fill="none" stroke="{INK}" stroke-width="3"/>')
    if era == 'mac':
        b.append(f'<circle cx="720" cy="1340" r="11" fill="{INK}"/>')
        b.append(f'<circle cx="330" cy="1600" r="12" fill="#284A59" stroke="{INK}" stroke-width="3"/>')
    else:
        b.append(f'<circle cx="520" cy="920" r="11" fill="{INK}"/>')
    LB = ((540, 680, 'NHÀ MINH', 58, '#5a1a1a'), (400, 870, 'Nam Quan', 32, INK), (600, 1060, 'ĐẠI VIỆT', 56, PAL['son']),
          (460, 1320, 'Thăng Long', 36, INK), (790, 1390, 'Cổ Trai', 32, INK), (330, 1660, 'Thanh Hóa', 34, '#284A59'), (880, 1560, 'biển', 32, PAL['cham']))
    if era == 'le':   # Le so (1459-1462): bo Co Trai/Thanh Hoa, them Lang Son, Quang Tay
        LB = ((540, 680, 'NHÀ MINH', 58, '#5a1a1a'), (230, 640, 'Quảng Tây', 34, '#5a1a1a'), (400, 870, 'Nam Quan', 32, INK), (520, 960, 'Lạng Sơn', 32, INK),
              (600, 1080, 'ĐẠI VIỆT', 56, PAL['son']), (460, 1320, 'Thăng Long', 36, INK), (880, 1560, 'biển', 32, PAL['cham']))
    for x, y, txt, fs, col in LB:
        b.append(f'<text x="{x}" y="{y}" font-family="{F_}" font-weight="800" font-size="{fs}" fill="{col}" text-anchor="middle" stroke="{PAL["giay"]}" stroke-width="6" paint-order="stroke">{txt}</text>')
    b.append(f'<path d="M980,700 L980,640 M960,662 L980,640 L1000,662" stroke="{INK}" stroke-width="5" fill="none"/><text x="980" y="740" font-family="{F_}" font-weight="800" font-size="28" fill="{INK}" text-anchor="middle">BẮC</text></g>')
    return ''.join(b), ''


SCENES.update({'lang_chai': lang_chai, 'ai_nam_quan': ai_nam_quan, 'ban_do_mac': ban_do_mac,
               'ban_do_le': lambda cam, t, tone: ban_do_mac(cam, t, tone, 'le')})


def bg(name, cam=0.0, t=0.0, tone='ngay'):
    back, front = SCENES[name](cam, t, tone)
    return DEFS + back, front + paper() + tone_layer(tone)


# ======================= 01/12 CSK 'XUYEN KHONG LAM LINH' – Chi Lang 1427 =======================
def karst(x, y, w, h, col, seed, cam_k_x=0.0):
    """khoi nui da voi Lang Son: vach dung, dinh nhon lo nho, net muc doc."""
    r = random.Random(seed); pts = [(x - w / 2, y)]
    n = 7
    for i in range(1, n):
        q = i / n; px = x - w / 2 + w * q
        bump = math.sin(q * math.pi) * h * (.75 + r.uniform(-.15, .25))
        pts.append((px + r.uniform(-12, 12), y - bump))
    pts.append((x + w / 2, y))
    d = 'M' + ' L'.join(f'{_f(a)},{_f(b)}' for a, b in pts) + 'Z'
    o = [f'<path d="{d}" fill="{col}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>']
    for i in range(3):
        xx = x - w * .3 + i * w * .3 + r.uniform(-10, 10)
        o.append(f'<path d="M{_f(xx)},{_f(y - h * .55)} q{_f(r.uniform(-14, 14))},{_f(h * .25)} {_f(r.uniform(-8, 8))},{_f(h * .5)}" stroke="{INK}" stroke-opacity=".3" stroke-width="3" fill="none"/>')
    for i in range(5):   # bui cay tren vach
        bx, by = x - w * .4 + r.uniform(0, w * .8), y - r.uniform(.15, .6) * h
        o.append(f'<ellipse cx="{_f(bx)}" cy="{_f(by)}" rx="{_f(r.uniform(18, 34))}" ry="{_f(r.uniform(10, 18))}" fill="#4f6a3a" stroke="{INK}" stroke-width="2.5"/>')
    return ''.join(o)


def _sky(idn, day, top, bot, top_n='#1c2238', bot_n='#3a3e58'):
    return (f'<linearGradient id="{idn}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top if day else top_n}"/><stop offset="1" stop-color="{bot if day else bot_n}"/></linearGradient>'
            f'<rect width="{W}" height="{H}" fill="url(#{idn})"/>')


def mud(y0, y1, cam, k, t, seed=81):
    r = random.Random(seed)
    o = [f'<path d="M-60,{y0} Q300,{y0 - 20} 540,{y0 + 6} T1140,{y0 - 8} L1140,{y1} L-60,{y1}Z" fill="#7a6040" stroke="{INK}" stroke-width="3"/>']
    for i in range(16):
        x = (r.uniform(-100, 1200) - cam * k) % 1300 - 110; y = r.uniform(y0 + 20, y1 - 20); w = r.uniform(50, 140)
        sh = math.sin(t * 1.5 + i) * 6
        o.append(f'<ellipse cx="{_f(x)}" cy="{_f(y)}" rx="{_f(w)}" ry="{_f(w * .16)}" fill="#8f9a9a" opacity=".55"/>'
                 f'<path d="M{_f(x - w * .5 + sh)},{_f(y)} l{_f(w * .4)},0" stroke="#d8dcd4" stroke-width="3" opacity=".6"/>')
    for i in range(10):
        x = (r.uniform(-100, 1200) - cam * k) % 1300 - 110; y = r.uniform(y0, y1)
        o.append(f'<path d="M{_f(x)},{_f(y)} q-6,-34 -14,-60 M{_f(x + 8)},{_f(y)} q4,-40 12,-70 M{_f(x + 16)},{_f(y)} q10,-26 22,-44" stroke="#5a6a3a" stroke-width="4" fill="none" stroke-linecap="round"/>')
    return ''.join(o)


def chi_lang(cam, t, tone):
    """ai Chi Lang: thung lung dai, hai ben vach nui da voi doc, giua la bun lay + duong mon; dinh nui hai ben (cho phuc binh / guong)."""
    day = tone == 'ngay'
    b = [_sky('skycl', day, '#cfd6c4', '#efe6c8')]
    b.append(cloud(260 - cam * .1, 470, 1.1, '#f4eed8' if day else '#4e5a76')); b.append(cloud(820 - cam * .1, 520, .8, '#f4eed8' if day else '#4e5a76'))
    b.append(mountains(900, cam, .12, '#b2bcaa' if day else '#3a4656', 91, 280))
    b.append(haze(760, 960, '#efe6c8' if day else '#3a3e58', .55))
    # nui xa cuoi thung lung (lop .25)
    for i, (x, w, h) in enumerate(((420, 260, 300), (640, 240, 260))):
        b.append(karst(x - cam * .25, 1000, w, h, '#93a283', 93 + i))
    b.append(haze(860, 1010, '#efe6c8' if day else '#3a3e58', .45))
    # vach nui hai ben (lop .55) – dinh trai ~ (130,560), dinh phai ~ (960,540)
    b.append(karst(120 - cam * .55, 1230, 560, 680, '#6f8460', 95))
    b.append(karst(980 - cam * .55, 1230, 560, 700, '#667a58', 96))
    b.append(mud(1120, 1330, cam, .7, t))
    b.append(f'<path d="M{_f(420 - cam * .7)},1120 Q{_f(560 - cam * .7)},1220 {_f(380 - cam * .8)},1330 L{_f(560 - cam * .8)},1330 Q{_f(700 - cam * .7)},1220 {_f(520 - cam * .7)},1120Z" fill="#b89a6a" opacity=".85"/>')   # duong mon
    b.append(f'<path d="M-60,1330 L{W + 60},1330 L{W + 60},{H} L-60,{H}Z" fill="#a08a5e"/><path d="M-60,1330 L{W + 60},1330" stroke="{INK}" stroke-width="3"/>')
    b.append(tufts(1340, 1460, cam, 1.0, 97, 24, '#6f7a44'))
    f = [tufts(1560, 1900, cam, 1.3, 98, 18, '#5a6a3a'), reeds(-120, H + 20, 7, cam, 1.3, t, 99, 280, '#6a7a3a')]
    return ''.join(b), ''.join(f)


def dinh_nui(cam, t, tone):
    """tren dinh nui nhin xuong ai: mom da tien canh, thung lung ngoan ngoeo ben duoi, dinh nui khac phia xa."""
    day = tone == 'ngay'
    b = [_sky('skydn', day, '#bfd0d4', '#f0e6c8')]
    b.append(f'<circle cx="{_f(820 - cam * .1)}" cy="560" r="60" fill="#f2d27a" stroke="{INK}" stroke-width="3"/>')
    for i in range(6):
        a = t * .4 + i * math.pi / 3
        b.append(f'<path d="M{_f(820 - cam * .1 + math.cos(a) * 80)},{_f(560 + math.sin(a) * 80)} L{_f(820 - cam * .1 + math.cos(a) * 120)},{_f(560 + math.sin(a) * 120)}" stroke="#e9b84a" stroke-width="6" stroke-linecap="round"/>')
    b.append(cloud(200 - cam * .1, 660, 1.0, '#f6f0dc'))
    b.append(mountains(1000, cam, .15, '#b8c2b0', 101, 200))
    # thung lung ben duoi (nhin tu cao): dai bun ngoan ngoeo giua hai day nui
    b.append(f'<rect x="-60" y="1000" width="{W + 120}" height="400" fill="#8a9a74"/>')
    b.append(f'<path d="M{_f(-60 - cam * .3)},1090 C{_f(300 - cam * .3)},1060 {_f(240 - cam * .3)},1200 {_f(560 - cam * .3)},1210 S{_f(900 - cam * .3)},1300 {_f(1200 - cam * .3)},1290 L{_f(1200 - cam * .3)},1340 C{_f(880 - cam * .3)},1350 {_f(560 - cam * .3)},1270 {_f(500 - cam * .3)},1260 S{_f(200 - cam * .3)},1120 {_f(-60 - cam * .3)},1140Z" fill="#8a6c46" stroke="{INK}" stroke-width="3"/>')
    for i, (x, y, w, h) in enumerate(((120, 1060, 220, 170), (420, 1040, 200, 140), (860, 1110, 260, 200), (1060, 1180, 200, 150))):
        b.append(karst(x - cam * .35, y, w, h, '#6f8460' if i % 2 else '#7a8e68', 103 + i))
    for i, (x, y, w, h) in enumerate(((300, 1300, 240, 160), (760, 1400, 280, 180))):
        b.append(karst(x - cam * .4, y, w, h, '#66795a', 107 + i))
    b.append(haze(1000, 1160, '#f0e6c8', .35))
    # mom da tien canh (nguoi dung o day, chan y ~1460)
    f_ = (f'<path d="M-80,1440 Q200,1400 420,1430 Q640,1460 860,1420 Q1000,1400 1160,1440 L1160,{H} L-80,{H}Z" fill="#9a907a" stroke="{INK}" stroke-width="4"/>'
          f'<path d="M120,1500 l60,40 M520,1520 l-40,50 M860,1490 l50,30" stroke="{INK}" stroke-opacity=".35" stroke-width="3"/>')
    b.append(f_)
    b.append(tufts(1450, 1560, cam, 1.0, 109, 14, '#6a7a44'))
    f = [tufts(1640, 1900, cam, 1.3, 110, 14, '#5a6a3a')]
    return ''.join(b), ''.join(f)


def bun_lay(cam, t, tone):
    """can canh bai lay giua ai: bun nuoc phan chieu, lau say, chan vach nui mo phia sau."""
    day = tone == 'ngay'
    b = [_sky('skybl', day, '#c8ccb8', '#e8dfc2')]
    b.append(karst(160 - cam * .3, 1060, 520, 600, '#7d8f6a', 111)); b.append(karst(940 - cam * .3, 1060, 520, 620, '#74865f', 112))
    b.append(haze(820, 1060, '#e8dfc2', .55))
    b.append(mud(1040, 1600, cam, .8, t, 113))
    b.append(f'<path d="M-60,1600 L{W + 60},1600 L{W + 60},{H} L-60,{H}Z" fill="#6a5034"/>')
    f = [reeds(-120, H + 20, 9, cam, 1.3, t, 114, 320, '#6a7a3a')]
    return ''.join(b), ''.join(f)


def phong_hd(cam, t, tone):
    """can phong hien dai ban dem (truoc khi xuyen khong): tuong, cua so thanh pho, ban, man hinh xanh."""
    b = [f'<rect width="{W}" height="{H}" fill="#2a3044"/>']
    wx = 560 - cam * .4
    b.append(f'<rect x="{_f(wx - 300)}" y="560" width="600" height="520" fill="#141a30" stroke="{INK}" stroke-width="8"/>')
    r = random.Random(121)
    for i in range(14):   # nha cao tang
        x = wx - 290 + i * 44; h = r.uniform(140, 380)
        b.append(f'<rect x="{_f(x)}" y="{_f(1080 - h)}" width="38" height="{_f(h)}" fill="#232a44"/>')
        for j in range(int(h / 34)):
            if r.random() < .5: b.append(f'<rect x="{_f(x + 8 + (j % 2) * 14)}" y="{_f(1080 - h + 12 + j * 34)}" width="8" height="12" fill="#f2d27a" opacity=".8"/>')
    b.append(f'<path d="M{_f(wx)},560 L{_f(wx)},1080 M{_f(wx - 300)},820 L{_f(wx + 300)},820" stroke="{INK}" stroke-width="8"/>')
    b.append(f'<rect x="-60" y="1180" width="{W + 120}" height="{H}" fill="#3a3040"/>')
    b.append(f'<rect x="{_f(120 - cam * .7)}" y="1180" width="840" height="40" fill="#6a4a34" stroke="{INK}" stroke-width="5"/>')   # mat ban
    b.append(f'<rect x="{_f(640 - cam * .7)}" y="1000" width="260" height="170" rx="8" fill="#1a1e28" stroke="{INK}" stroke-width="6"/>'
             f'<rect x="{_f(652 - cam * .7)}" y="1012" width="236" height="146" fill="#5ab0d8" opacity="{.75 + .1 * math.sin(t * 3):.2f}"/>'
             f'<rect x="{_f(752 - cam * .7)}" y="1170" width="40" height="12" fill="#1a1e28"/>')
    b.append(f'<radialGradient id="mhs" cx=".7" cy=".55" r=".5"><stop offset="0" stop-color="#7ac8f0" stop-opacity=".35"/><stop offset="1" stop-color="#7ac8f0" stop-opacity="0"/></radialGradient><rect width="{W}" height="{H}" fill="url(#mhs)"/>')
    return ''.join(b), ''


def trai_ls(cam, t, tone):
    """trai quan Lam Son giua rung nui chieu toi: leu tre, lua trai, co do, vach nui phia sau."""
    day = tone == 'ngay'
    b = [_sky('skyls', day, '#e0b880', '#f2dcae', '#2a2238', '#5a3a3a')]
    b.append(karst(240 - cam * .2, 1060, 600, 560, '#6a7a5a' if day else '#3a4048', 131)); b.append(karst(860 - cam * .2, 1060, 560, 520, '#62724f' if day else '#363c44', 132))
    b.append(haze(860, 1060, '#f2dcae' if day else '#5a3a3a', .5))
    b.append(f'<path d="M-60,1060 L{W + 60},1060 L{W + 60},{H} L-60,{H}Z" fill="#9a845a"/><path d="M-60,1060 L{W + 60},1060" stroke="{INK}" stroke-width="3"/>')
    for i in range(5):
        x = -60 + i * 280 - cam * .6
        b.append(f'<path d="M{_f(x)},1200 L{_f(x + 110)},1080 L{_f(x + 220)},1200Z" fill="#b89a5a" stroke="{INK}" stroke-width="4"/><path d="M{_f(x + 110)},1200 L{_f(x + 110)},1120" stroke="{INK}" stroke-width="3"/>')
        b.append(flag(x + 110, 1080, 90, t, '#c4281f', i))
    for i in range(3): b.append(bamboo(80 + i * 420 - cam * .8, 1240, 520, t, 1.0))
    fx_ = 540 - cam
    for m in range(3):
        fl = 34 + 16 * math.sin(t * 9 + m * 2)
        b.append(f'<path d="M{_f(fx_ - 30 + m * 30)},1300 q-18,{_f(-fl)} 8,{_f(-fl * 2)} q22,{_f(fl)} 8,{_f(fl * 2)}Z" fill="{["#e2582a", "#f2a23a", "#e2582a"][m]}" stroke="{INK}" stroke-width="2"/>')
    b.append(f'<path d="M{_f(fx_ - 50)},1304 l100,0" stroke="#5a3a2a" stroke-width="12" stroke-linecap="round"/>')
    b.append(f'<radialGradient id="lua" cx=".5" cy=".67" r=".35"><stop offset="0" stop-color="#ffb860" stop-opacity=".35"/><stop offset="1" stop-color="#ffb860" stop-opacity="0"/></radialGradient><rect width="{W}" height="{H}" fill="url(#lua)"/>')
    f = [tufts(1560, 1900, cam, 1.3, 133, 18, '#5a6a3a')]
    return ''.join(b), ''.join(f)


def ban_do_cl(cam, t, tone):
    """ban do giay: Nam Quan -> Chi Lang -> Dong Quan (1427)."""
    b = [f'<rect width="{W}" height="{H}" fill="{PAL["giay"]}"/><g transform="translate(0 110)">']
    r = random.Random(141)
    for _ in range(26):
        x, y = r.uniform(80, 1000), r.uniform(540, 1150)
        b.append(f'<path d="M{_f(x - 28)},{_f(y)} L{_f(x)},{_f(y - 46)} L{_f(x + 28)},{_f(y)}" fill="#c9b78a" stroke="{INK}" stroke-width="2.5"/>')
    b.append(f'<path d="M80,600 Q400,560 700,640 T1040,600" stroke="{PAL["son"]}" stroke-width="5" stroke-dasharray="18 12" fill="none"/>')
    b.append(f'<path d="M640,640 Q600,820 560,960 T420,1220" stroke="#a08a5e" stroke-width="14" fill="none" stroke-linecap="round"/>')   # duong Lang Son -> Dong Quan
    b.append(f'<path d="M520,930 Q560,1000 540,1070" stroke="{PAL["son"]}" stroke-width="24" fill="none" stroke-linecap="round" opacity=".55"/>')
    b.append(f'<circle cx="420" cy="1220" r="18" fill="{PAL["son"]}" stroke="{INK}" stroke-width="3"/>')
    F = 'Be Vietnam Pro, Inter, DejaVu Sans'
    for x, y, txt, fs, col in ((560, 600, 'NHÀ MINH', 54, '#5a1a1a'), (650, 700, 'Nam Quan', 32, INK), (760, 1000, 'Ải Chi Lăng', 42, PAL['son']),
                               (560, 1235, 'Đông Quan', 36, INK), (300, 850, 'LẠNG SƠN', 40, PAL['cham'])):
        b.append(f'<text x="{x}" y="{y}" font-family="{F}" font-weight="800" font-size="{fs}" fill="{col}" text-anchor="middle" stroke="{PAL["giay"]}" stroke-width="6" paint-order="stroke">{txt}</text>')
    b.append('</g>')
    return ''.join(b), ''


SCENES.update({'chi_lang': chi_lang, 'dinh_nui': dinh_nui, 'bun_lay': bun_lay, 'phong_hd': phong_hd, 'trai_ls': trai_ls, 'ban_do_cl': ban_do_cl})


# ======================= 01/12 phim dai tap THIEN MENH DAI VIET =======================
def song_cau_2026(cam, t, tone):
    """bo song Cau nam 2026: cau be tong, cot dien, bia di tich, troi giong."""
    b = [_sky('skyhd', True, '#6a7484', '#a8acb0')]
    for i in range(5): b.append(cloud(80 + i * 240 - cam * .1 + math.sin(t * .6 + i) * 20, 420 + (i % 2) * 70, 1.4, '#4e5664'))
    b.append(mountains(930, cam, .12, '#7a8478', 151, 120))
    b.append(f'<rect x="-60" y="900" width="{W + 120}" height="40" fill="#8a9088"/>')
    bx = 540 - cam * .3   # cau be tong
    b.append(f'<path d="M-80,860 L{W + 80},860 L{W + 80},884 L-80,884Z" fill="#b8b8b0" stroke="{INK}" stroke-width="4"/>')
    for i in range(6): b.append(f'<rect x="{_f(bx - 520 + i * 210)}" y="884" width="26" height="80" fill="#a8a8a0" stroke="{INK}" stroke-width="3"/>')
    for i in range(4):   # cot dien
        x = 120 + i * 300 - cam * .5
        b.append(f'<path d="M{_f(x)},1080 L{_f(x)},760 M{_f(x - 40)},780 L{_f(x + 40)},780" stroke="{INK}" stroke-width="6"/>')
    b.append(f'<path d="M-60,775 Q{_f(260 - cam * .5)},800 {_f(420 - cam * .5)},775 T{_f(1020 - cam * .5)},775 T1200,775" stroke="{INK}" stroke-width="2" fill="none"/>')
    b.append(water(940, 1180, t, cam, .45))
    b.append(f'<path d="M-60,1180 Q300,1150 540,1175 T1140,1170 L1140,{H} L-60,{H}Z" fill="#8a8a5a" stroke="{INK}" stroke-width="3"/>')
    sx = 820 - cam * .8   # bia di tich
    b.append(f'<rect x="{_f(sx - 90)}" y="1080" width="180" height="230" rx="10" fill="#9a968a" stroke="{INK}" stroke-width="5"/>'
             f'<rect x="{_f(sx - 110)}" y="1300" width="220" height="40" fill="#7a766a" stroke="{INK}" stroke-width="4"/>'
             f'<text x="{_f(sx)}" y="1140" font-family="Be Vietnam Pro, Inter" font-weight="800" font-size="22" fill="#2a2a22" text-anchor="middle">DI TÍCH</text>'
             f'<text x="{_f(sx)}" y="1170" font-family="Be Vietnam Pro, Inter" font-weight="800" font-size="18" fill="#2a2a22" text-anchor="middle">PHÒNG TUYẾN</text>'
             f'<text x="{_f(sx)}" y="1196" font-family="Be Vietnam Pro, Inter" font-weight="800" font-size="18" fill="#2a2a22" text-anchor="middle">NHƯ NGUYỆT</text>'
             + ''.join(f'<path d="M{_f(sx - 60)},{1220 + k * 18} l120,0" stroke="#4a4a40" stroke-width="3" opacity=".5"/>' for k in range(4)))
    b.append(tufts(1200, 1460, cam, 1.0, 153, 26, '#5a6a3a'))
    f = [reeds(-120, H + 20, 8, cam, 1.3, t, 154, 300, '#5a6a3a')]
    return ''.join(b), ''.join(f)


def duoi_nuoc(cam, t, tone):
    """chim duoi song: nuoc duc toi, tia sang mo phia tren, bot nuoc."""
    b = [_sky('skyuw', True, '#3e5a5a', '#0e1a1e')]
    for k in range(5):
        x = 200 + k * 180 - cam * .2 + math.sin(t + k) * 30
        b.append(f'<path d="M{_f(x)},250 L{_f(x - 120)},1400 L{_f(x + 40)},1400Z" fill="#9ac8b8" opacity=".07"/>')
    r = random.Random(161)
    for i in range(30):
        x = r.uniform(0, W); y0 = r.uniform(300, 1800); sp = r.uniform(60, 160)
        y = (y0 - t * sp) % 1600 + 300
        b.append(f'<circle cx="{_f(x + math.sin(t * 3 + i) * 8)}" cy="{_f(y)}" r="{_f(r.uniform(4, 14))}" fill="none" stroke="#cfe6dc" stroke-width="2" opacity=".6"/>')
    for i in range(14):
        x = r.uniform(0, W); y = r.uniform(400, 1700)
        b.append(f'<ellipse cx="{_f(x - cam * .3)}" cy="{_f(y)}" rx="{_f(r.uniform(20, 60))}" ry="6" fill="#5a4a30" opacity=".35"/>')
    return ''.join(b), ''


def ben_song(cam, t, tone):
    """ben song Cau nam 1075: song rong, bai lau, ben tre, nha tranh lang ven song, khong co cau, khong cot dien."""
    day = tone == 'ngay'
    b = [_sky('skybs', day, '#cfd4c0', '#efe6c8', '#2a3048', '#4a4a5e')]
    b.append(cloud(240 - cam * .1, 480, 1.1, '#f4eed8' if day else '#4e5a76')); b.append(cloud(800 - cam * .1, 560, .9, '#f4eed8' if day else '#4e5a76'))
    b.append(mountains(940, cam, .12, '#a8b4a0' if day else '#3a4656', 171, 160))
    b.append(haze(860, 980, '#efe6c8' if day else '#4a4a5e', .5))
    b.append(water(960, 1190, t, cam, .45))
    for i in range(4): b.append(hut(700 + i * 150 - cam * .5, 1000, .7 + (i % 2) * .1))   # lang xa bo ben kia
    b.append(f'<path d="M-60,1190 Q300,1160 540,1185 T1140,1180 L1140,{H} L-60,{H}Z" fill="#8a7a52" stroke="{INK}" stroke-width="3"/>')
    b.append(mud(1190, 1330, cam, .8, t, 172))
    bx = 860 - cam * .8   # ben tre
    b.append(f'<path d="M{_f(bx - 120)},1200 L{_f(bx + 60)},1200" stroke="#8a6a3a" stroke-width="16"/>' + ''.join(f'<path d="M{_f(bx - 110 + k * 50)},1200 l0,70" stroke="{INK}" stroke-width="6"/>' for k in range(4)))
    b.append(boat_small(bx - 40 - cam * .1, 1170, 1.4))
    b.append(tufts(1330, 1460, cam, 1.0, 173, 26, '#6f7a44'))
    f = [reeds(-120, H + 20, 9, cam, 1.3, t, 174, 320, '#6a7a3a')]
    return ''.join(b), ''.join(f)


def trong_dinh(cam, t, tone):
    """ben trong dinh lang ban dem: cot go lim, xa ngang, ban tho, den dau, bang go khac chu Han tren vach."""
    b = [f'<rect width="{W}" height="{H}" fill="#2a1e16"/>']
    b.append(f'<rect x="-60" y="380" width="{W + 120}" height="1000" fill="#4a3424"/>')
    for k in range(12): b.append(f'<path d="M-60,{420 + k * 80} L{W + 60},{420 + k * 80}" stroke="#3a281a" stroke-width="3"/>')
    px = 540 - cam * .3   # bang go
    b.append(f'<rect x="{_f(px - 170)}" y="560" width="340" height="120" rx="8" fill="#7a2a1a" stroke="{PAL["vang"]}" stroke-width="6"/>')
    for k in range(4): b.append(f'<path d="M{_f(px - 130 + k * 85)},585 l24,0 m-12,0 l0,70 m-20,30 l40,0 M{_f(px - 125 + k * 85)},615 l30,0 m-30,20 l30,0" stroke="{PAL["vang"]}" stroke-width="5" fill="none"/>')
    b.append(f'<rect x="{_f(px - 220)}" y="940" width="440" height="110" fill="#6a2a1a" stroke="{INK}" stroke-width="5"/>'
             f'<rect x="{_f(px - 60)}" y="900" width="120" height="40" fill="#c99a3a" stroke="{INK}" stroke-width="4"/>')
    for x in (140, 940):   # cot go
        xx = x - cam * .9
        b.append(f'<rect x="{_f(xx - 50)}" y="300" width="100" height="1200" fill="#5a3a22" stroke="{INK}" stroke-width="6"/><path d="M{_f(xx - 20)},300 l0,1200" stroke="#6a4a2e" stroke-width="10"/>')
    b.append(f'<path d="M-60,330 L{W + 60},330" stroke="#3a2416" stroke-width="40"/>')
    b.append(f'<rect x="-60" y="1380" width="{W + 120}" height="600" fill="#5a4a36"/>' + ''.join(f'<path d="M{k * 120 - 60},1380 l-80,600" stroke="#4a3a28" stroke-width="3"/>' for k in range(11)))
    lx, ly = 300 - cam * .6, 1060   # den dau
    fl = 22 + 4 * math.sin(t * 11)
    b.append(f'<rect x="{_f(lx - 30)}" y="{ly}" width="60" height="120" fill="#6a4a2e" stroke="{INK}" stroke-width="4"/><ellipse cx="{_f(lx)}" cy="{ly}" rx="36" ry="10" fill="#8a6a3a" stroke="{INK}" stroke-width="3"/>'
             f'<path d="M{_f(lx)},{_f(ly - fl - 10)} q-9,{_f(fl * .6)} 0,{_f(fl)} q9,{_f(-fl * .4)} 0,{_f(-fl)}Z" fill="#f2a23a" stroke="{INK}" stroke-width="2"/>')
    b.append(f'<radialGradient id="dau" cx="{(lx / W):.2f}" cy=".55" r=".55"><stop offset="0" stop-color="#ffb860" stop-opacity=".35"/><stop offset=".5" stop-color="#ffb860" stop-opacity=".08"/><stop offset="1" stop-color="#000" stop-opacity=".45"/></radialGradient><rect width="{W}" height="{H}" fill="url(#dau)"/>')
    return ''.join(b), ''


SCENES.update({'song_cau_2026': song_cau_2026, 'duoi_nuoc': duoi_nuoc, 'ben_song': ben_song, 'trong_dinh': trong_dinh})


# ---- 01/12 TMDV tap 2-3: nha tranh xom duoi, san chua lang, gian nha ngang cua chua, san dinh ----
def _lamp(x, y, t, s=1.0):
    fl = (22 + 4 * math.sin(t * 11)) * s
    return (f'<rect x="{_f(x - 22 * s)}" y="{_f(y)}" width="{_f(44 * s)}" height="{_f(26 * s)}" fill="#6a4a2e" stroke="{INK}" stroke-width="3"/>'
            f'<ellipse cx="{_f(x)}" cy="{_f(y)}" rx="{_f(28 * s)}" ry="{_f(8 * s)}" fill="#8a6a3a" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M{_f(x)},{_f(y - fl - 8 * s)} q{_f(-9 * s)},{_f(fl * .6)} 0,{_f(fl)} q{_f(9 * s)},{_f(-fl * .4)} 0,{_f(-fl)}Z" fill="#f2a23a" stroke="{INK}" stroke-width="2"/>')


def _glow(idn, cx, cy, r=.55, op=.35, dark=.45):
    return (f'<radialGradient id="{idn}" cx="{cx:.2f}" cy="{cy:.2f}" r="{r}"><stop offset="0" stop-color="#ffb860" stop-opacity="{op}"/>'
            f'<stop offset=".5" stop-color="#ffb860" stop-opacity=".08"/><stop offset="1" stop-color="#000" stop-opacity="{dark}"/></radialGradient><rect width="{W}" height="{H}" fill="url(#{idn})"/>')


def nha_tranh(cam, t, tone):
    """trong nha tranh xom duoi: vach dat, cot tre, mai la, chieu, bep kieng nồi dat boc hoi; dem = 3 tre nam dap chan, ngay = chieu trong + nang qua liep."""
    day = tone == 'ngay'
    b = [f'<rect width="{W}" height="{H}" fill="#2a1e16"/>']
    b.append(f'<path d="M-60,520 L540,300 L1140,520 L1140,600 L-60,600Z" fill="#6a5434" stroke="{INK}" stroke-width="4"/>')
    for k in range(14): b.append(f'<path d="M{_f(k * 90 - 80 - cam * .2)},560 L{_f(540 - cam * .2)},310" stroke="#4e3c22" stroke-width="3"/>')
    b.append(f'<rect x="-60" y="580" width="{W + 120}" height="600" fill="#8a6a46"/>')
    r = random.Random(181)
    for _ in range(40):
        x = r.uniform(-40, W + 40) - cam * .3; y = r.uniform(620, 1140)
        b.append(f'<path d="M{_f(x)},{_f(y)} l{_f(r.uniform(20, 60))},{_f(r.uniform(-6, 6))}" stroke="#6e5236" stroke-width="3" opacity=".6"/>')
    wx = 760 - cam * .4   # cua liep
    b.append(f'<rect x="{_f(wx - 120)}" y="660" width="240" height="300" fill="{"#f4e6b8" if day else "#1c2238"}" stroke="{INK}" stroke-width="6"/>'
             + ''.join(f'<path d="M{_f(wx - 120 + k * 40)},660 l0,300" stroke="#5a3a22" stroke-width="8"/>' for k in range(1, 6)))
    if not day: b.append(f'<circle cx="{_f(wx + 50)}" cy="740" r="26" fill="#e8e0c0" opacity=".7"/>')
    for x in (60, 1020): b.append(f'<rect x="{_f(x - cam * .9 - 26)}" y="300" width="52" height="1200" fill="#9a7a4a" stroke="{INK}" stroke-width="5"/>' + ''.join(f'<path d="M{_f(x - cam * .9 - 26)},{400 + j * 260} l52,0" stroke="{INK}" stroke-width="4"/>' for j in range(4)))
    b.append(f'<rect x="-60" y="1150" width="{W + 120}" height="800" fill="#6a5238"/>')
    cx = 420 - cam   # chieu
    b.append(f'<path d="M{_f(cx - 360)},1230 L{_f(cx + 300)},1230 L{_f(cx + 380)},1350 L{_f(cx - 420)},1350Z" fill="#c9a86a" stroke="{INK}" stroke-width="4"/>'
             + ''.join(f'<path d="M{_f(cx - 360 + k * 50)},1230 l{_f(-10 + k * 1.5)},120" stroke="#a8884a" stroke-width="3"/>' for k in range(14)))
    if not day:
        for j, (dx, s) in enumerate(((-260, 1.4), (20, 1.25), (270, 1.1))):
            x = cx + dx; br = 3 * math.sin(t * 2 + j)
            b.append(f'<path d="M{_f(x - 90 * s)},{_f(1300 - br)} Q{_f(x)},{_f(1240 - 30 * s - br)} {_f(x + 90 * s)},{_f(1300 - br)}Z" fill="#7a6a54" stroke="{INK}" stroke-width="4"/>'
                     f'<circle cx="{_f(x - 110 * s)}" cy="{_f(1278)}" r="{_f(30 * s)}" fill="#d0a070" stroke="{INK}" stroke-width="4"/>'
                     f'<path d="M{_f(x - 140 * s)},{_f(1268)} q{_f(30 * s)},{_f(-34 * s)} {_f(62 * s)},0" fill="#140f0c"/>')
    bx = 900 - cam * 1.0   # bep kieng + noi dat
    b.append(''.join(f'<rect x="{_f(bx - 80 + k * 60)}" y="1090" width="40" height="70" fill="#7a3a22" stroke="{INK}" stroke-width="4"/>' for k in range(3)))
    b.append(f'<path d="M{_f(bx - 110)},1010 Q{_f(bx - 120)},1100 {_f(bx)},1100 Q{_f(bx + 120)},1100 {_f(bx + 110)},1010Z" fill="#5a3a26" stroke="{INK}" stroke-width="5"/>'
             f'<ellipse cx="{_f(bx)}" cy="1010" rx="112" ry="22" fill="#3a2a1a" stroke="{INK}" stroke-width="4"/>')
    for m in range(3):
        fl = 26 + 12 * math.sin(t * 9 + m * 2)
        b.append(f'<path d="M{_f(bx - 50 + m * 40)},1165 q-16,{_f(-fl)} 8,{_f(-fl * 1.6)} q20,{_f(fl)} 8,{_f(fl * 1.6)}Z" fill="{["#e2582a", "#f2a23a", "#e2582a"][m]}" stroke="{INK}" stroke-width="2"/>')
    for m in range(4):   # hoi nuoc
        ph = (t * .45 + m * .25) % 1
        b.append(f'<path d="M{_f(bx - 40 + m * 26 + 20 * math.sin(ph * 6 + m))},{_f(990 - ph * 300)} q20,-30 0,-60 q-20,-30 0,-60" stroke="#e8e4da" stroke-width="{_f(10 * (1 - ph) + 3)}" fill="none" opacity="{.55 * (1 - ph):.2f}" stroke-linecap="round"/>')
    b.append(f'<rect x="{_f(110 - cam * .9)}" y="1120" width="110" height="90" fill="#5a3a22" stroke="{INK}" stroke-width="4"/>' + _lamp(165 - cam * .9, 1096, t, 1.7))
    b.append(_glow('gnt', (bx / W) if not day else .7, .7, .6, .3 if day else .38, .25 if day else .5))
    return ''.join(b), ''


def _chua(x, y, s_):
    """tam quan / chinh dien chua lang: 2 tang mai cong ngoi do, cot do, chuong treo."""
    o = [f'<rect x="{_f(x - 200 * s_)}" y="{_f(y - 150 * s_)}" width="{_f(400 * s_)}" height="{_f(150 * s_)}" fill="#c9a06a" stroke="{INK}" stroke-width="4"/>']
    o += [f'<rect x="{_f(x - 185 * s_ + i * 88 * s_)}" y="{_f(y - 150 * s_)}" width="{_f(16 * s_)}" height="{_f(150 * s_)}" fill="#8F3029" stroke="{INK}" stroke-width="2"/>' for i in range(5)]
    o.append(f'<rect x="{_f(x - 40 * s_)}" y="{_f(y - 110 * s_)}" width="{_f(80 * s_)}" height="{_f(110 * s_)}" fill="#3a2a1a" stroke="{INK}" stroke-width="3"/>')
    for k, (w, yy, hh) in enumerate(((280, y - 150 * s_, 70), (190, y - 240 * s_, 60))):
        w *= s_; hh *= s_
        o.append(f'<path d="M{_f(x - w)},{_f(yy + 10 * s_)} Q{_f(x - w + 10 * s_)},{_f(yy - 30 * s_)} {_f(x - w + 50 * s_)},{_f(yy - 22 * s_)} L{_f(x - w * .55)},{_f(yy - hh)} L{_f(x + w * .55)},{_f(yy - hh)} L{_f(x + w - 50 * s_)},{_f(yy - 22 * s_)} Q{_f(x + w - 10 * s_)},{_f(yy - 30 * s_)} {_f(x + w)},{_f(yy + 10 * s_)}Z" fill="#8a3a26" stroke="{INK}" stroke-width="4"/>'
                 + ''.join(f'<path d="M{_f(x - w * .7 + j * w * .2)},{_f(yy - hh * .9)} l{_f(-8 * s_)},{_f(hh * .8)}" stroke="#6a2a1a" stroke-width="3"/>' for j in range(8)))
        if k == 0: o.append(f'<rect x="{_f(x - 120 * s_)}" y="{_f(yy - hh - 90 * s_)}" width="{_f(240 * s_)}" height="{_f(90 * s_)}" fill="#c9a06a" stroke="{INK}" stroke-width="3"/>')
    o.append(f'<path d="M{_f(x - 100 * s_)},{_f(y - 300 * s_)} L{_f(x + 100 * s_)},{_f(y - 300 * s_)}" stroke="{PAL["vang"]}" stroke-width="{_f(6 * s_)}"/>'
             f'<circle cx="{_f(x)}" cy="{_f(y - 318 * s_)}" r="{_f(14 * s_)}" fill="{PAL["vang"]}" stroke="{INK}" stroke-width="3"/>')
    return ''.join(o)


def _da(x, y, s_, t):
    """cay da co thu: than xoan, re phu, tan rong."""
    sw = 6 * math.sin(t * .8)
    o = [f'<path d="M{_f(x - 60 * s_)},{_f(y)} Q{_f(x - 30 * s_)},{_f(y - 200 * s_)} {_f(x - 10 * s_)},{_f(y - 380 * s_)} L{_f(x + 40 * s_)},{_f(y - 380 * s_)} Q{_f(x + 50 * s_)},{_f(y - 200 * s_)} {_f(x + 90 * s_)},{_f(y)}Z" fill="#6a5034" stroke="{INK}" stroke-width="5"/>']
    for j in range(6): o.append(f'<path d="M{_f(x - 160 * s_ + j * 60 * s_)},{_f(y - 330 * s_)} q{_f(6 * s_)},{_f(160 * s_)} {_f(-4 * s_)},{_f(320 * s_)}" stroke="#5a4028" stroke-width="{_f(4 * s_)}" fill="none"/>')
    for j, (dx, dy, rr) in enumerate(((-200, -420, 170), (0, -500, 210), (200, -420, 170), (-90, -340, 150), (110, -340, 150))):
        o.append(f'<circle cx="{_f(x + dx * s_ + sw)}" cy="{_f(y + dy * s_)}" r="{_f(rr * s_)}" fill="{["#4f6a3a", "#5a7a44", "#4f6a3a", "#6a8a4a", "#5a7a44"][j]}" stroke="{INK}" stroke-width="4"/>')
    return ''.join(o)


def san_chua(cam, t, tone):
    """san chua lang: chinh dien mai cong, cay da lon, san gach, chuong dong treo gia go, hang cau."""
    day = tone == 'ngay'
    b = [_sky('skysc', day, '#e8d8ae', '#f3e9cc', '#26304a', '#46506a')]
    b.append(cloud(200 - cam * .1, 470, 1.1, '#f6eed6' if day else '#56627e'))
    if not day: b.append(f'<circle cx="{_f(860 - cam * .05)}" cy="460" r="46" fill="#efe6c8" opacity=".85"/>')
    b.append(mountains(960, cam, .15, '#b4bea6' if day else '#3d4a58', 191, 180))
    for i in range(-1, 9): b.append(f'<path d="M{_f(i * 150 - cam * .35 - 70)},1010 q30,-110 70,-130 q40,20 70,130Z" fill="#6f8a4a" stroke="{INK}" stroke-width="2.5"/>')
    b.append(_chua(560 - cam * .5, 1180, 1.25))
    b.append(f'<rect x="-60" y="1180" width="{W + 120}" height="800" fill="#b89a6a"/>')
    for k in range(8): b.append(f'<path d="M-60,{1200 + k * 40 + k * k * 4} L{W + 60},{1200 + k * 40 + k * k * 4}" stroke="#9a7e52" stroke-width="3"/>')
    for k in range(-6, 16): b.append(f'<path d="M{_f(540 + (k * 90 - 540) * .5 - cam * .7)},1190 L{_f(540 + (k * 90 - 540) * 1.6 - cam * 1.2)},{H}" stroke="#9a7e52" stroke-width="3"/>')
    gx = 980 - cam * .9   # gia chuong
    b.append(f'<path d="M{_f(gx - 70)},1320 L{_f(gx - 70)},1060 L{_f(gx + 70)},1060 L{_f(gx + 70)},1320" stroke="#6a4a2a" stroke-width="16" fill="none"/>'
             f'<path d="M{_f(gx)},1060 l0,30" stroke="{INK}" stroke-width="4"/><path d="M{_f(gx - 40)},1180 Q{_f(gx - 44)},1090 {_f(gx)},1090 Q{_f(gx + 44)},1090 {_f(gx + 40)},1180Z" fill="#8a7a3a" stroke="{INK}" stroke-width="4"/>')
    b.append(_da(120 - cam * .8, 1320, 1.15, t))
    if not day: b.append(_glow('gsc', .5, .62, .6, .18, .5))
    f = [tufts(1700, 1900, cam, 1.3, 193, 18, '#6a7a3a')]
    return ''.join(b), ''.join(f)


def nha_ngang(cam, t, tone):
    """gian nha ngang cua chua ban dem: vach go, cua so chan song co trang, an thu thap, giay do, den dau, chieu."""
    day = tone == 'ngay'
    b = [f'<rect width="{W}" height="{H}" fill="#24180f"/>', f'<rect x="-60" y="420" width="{W + 120}" height="960" fill="#5a4028"/>']
    for k in range(-2, 14): b.append(f'<path d="M{_f(k * 100 - cam * .3)},420 l0,960" stroke="#4a321e" stroke-width="5"/>')
    wx = 300 - cam * .4
    b.append(f'<rect x="{_f(wx - 150)}" y="640" width="300" height="260" fill="{"#f4e6b8" if day else "#1c2238"}" stroke="{INK}" stroke-width="8"/>'
             + ('' if day else f'<circle cx="{_f(wx + 50)}" cy="720" r="38" fill="#efe6c8"/>' + f'<path d="M{_f(wx - 150)},860 q90,-60 160,-20 q80,30 140,-10 L{_f(wx + 150)},900 L{_f(wx - 150)},900Z" fill="#3a4a5a"/>')
             + ''.join(f'<path d="M{_f(wx - 150 + k * 50)},640 l0,260" stroke="#4a321e" stroke-width="10"/>' for k in range(1, 6)))
    b.append(f'<path d="M-60,420 L{W + 60},420" stroke="#3a2416" stroke-width="36"/>')
    b.append(f'<rect x="-60" y="1380" width="{W + 120}" height="600" fill="#4e3c28"/>')
    cx = 560 - cam
    b.append(f'<path d="M{_f(cx - 460)},1430 L{_f(cx + 420)},1430 L{_f(cx + 500)},1580 L{_f(cx - 520)},1580Z" fill="#b8985a" stroke="{INK}" stroke-width="4"/>')
    ax = 820 - cam   # an thu + giay + den
    b.append(f'<rect x="{_f(ax - 150)}" y="1300" width="300" height="34" fill="#6a3a22" stroke="{INK}" stroke-width="4"/>'
             f'<rect x="{_f(ax - 130)}" y="1334" width="22" height="80" fill="#5a3020" stroke="{INK}" stroke-width="3"/><rect x="{_f(ax + 108)}" y="1334" width="22" height="80" fill="#5a3020" stroke="{INK}" stroke-width="3"/>'
             f'<rect x="{_f(ax - 110)}" y="1282" width="130" height="20" fill="#efe1b8" stroke="{INK}" stroke-width="3"/><path d="M{_f(ax - 100)},1278 l110,0" stroke="#efe1b8" stroke-width="6"/>')
    b.append(_lamp(ax + 80, 1274, t, .9))
    if not day: b.append(_glow('gnn', (ax + 80) / W, .66, .55, .4, .55))
    return ''.join(b), ''


def san_dinh(cam, t, tone):
    """san dinh lang ban sang: dinh mai cong lon, cay da, mo go treo, dan lang dung xa (lop sau)."""
    day = tone == 'ngay'
    b = [_sky('skysd', day, '#e8d8ae', '#f3e9cc', '#2c3650', '#46506a')]
    for i, (x, y, s_) in enumerate(((180, 500, 1.1), (760, 450, 1.0))): b.append(cloud(x - cam * .1 + math.sin(t * .3 + i) * 10, y, s_, '#f6eed6' if day else '#56627e'))
    b.append(mountains(960, cam, .15, '#b4bea6' if day else '#3d4a58', 201, 200))
    for i in range(-1, 9): b.append(f'<path d="M{_f(i * 150 - cam * .35 - 70)},1020 q30,-110 70,-130 q40,20 70,130Z" fill="#6f8a4a" stroke="{INK}" stroke-width="2.5"/>')
    b.append(dinh(600 - cam * .5, 1170, 2.0))
    b.append(f'<rect x="-60" y="1170" width="{W + 120}" height="800" fill="#c2a472"/>')
    b.append(tufts(1180, 1260, cam, .8, 203, 14))
    mx = 960 - cam * .8   # mo go treo
    b.append(f'<path d="M{_f(mx - 50)},1330 L{_f(mx - 50)},1110 L{_f(mx + 50)},1110 L{_f(mx + 50)},1330" stroke="#6a4a2a" stroke-width="14" fill="none"/>'
             f'<ellipse cx="{_f(mx)}" cy="1180" rx="34" ry="44" fill="#8a5a2a" stroke="{INK}" stroke-width="4"/><path d="M{_f(mx - 18)},1180 l36,0" stroke="{INK}" stroke-width="6"/>')
    b.append(_da(80 - cam * .8, 1330, 1.0, t))
    f = [tufts(1720, 1900, cam, 1.3, 205, 18, '#6a7a3a')]
    return ''.join(b), ''.join(f)


SCENES.update({'nha_tranh': nha_tranh, 'san_chua': san_chua, 'nha_ngang': nha_ngang, 'san_dinh': san_dinh})


# ---- 02/12 TMDV tap 4-5: chinh dien chua (ban chep kinh), kho thoc cua chua ----
def _phat(x, y, s_, t):
    """tuong Phat ngoi thien (bong vang, khong chi tiet mat), hao quang tron."""
    gl = .5 + .08 * math.sin(t * 1.3)
    return (f'<circle cx="{_f(x)}" cy="{_f(y - 300 * s_)}" r="{_f(150 * s_)}" fill="#e8c46a" opacity="{gl:.2f}" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M{_f(x - 190 * s_)},{_f(y)} Q{_f(x - 200 * s_)},{_f(y - 120 * s_)} {_f(x - 90 * s_)},{_f(y - 190 * s_)} L{_f(x + 90 * s_)},{_f(y - 190 * s_)} Q{_f(x + 200 * s_)},{_f(y - 120 * s_)} {_f(x + 190 * s_)},{_f(y)}Z" fill="#c99a3a" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M{_f(x - 90 * s_)},{_f(y - 190 * s_)} Q{_f(x)},{_f(y - 250 * s_)} {_f(x + 90 * s_)},{_f(y - 190 * s_)} L{_f(x + 70 * s_)},{_f(y - 120 * s_)} L{_f(x - 70 * s_)},{_f(y - 120 * s_)}Z" fill="#d8aa48" stroke="{INK}" stroke-width="4"/>'
            f'<ellipse cx="{_f(x)}" cy="{_f(y - 300 * s_)}" rx="{_f(62 * s_)}" ry="{_f(76 * s_)}" fill="#d8aa48" stroke="{INK}" stroke-width="5"/>'
            f'<circle cx="{_f(x)}" cy="{_f(y - 384 * s_)}" r="{_f(26 * s_)}" fill="#b8862a" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M{_f(x - 30 * s_)},{_f(y - 300 * s_)} q15,8 26,0 M{_f(x + 6 * s_)},{_f(y - 300 * s_)} q15,8 26,0" stroke="{INK}" stroke-width="3" fill="none"/>'
            f'<ellipse cx="{_f(x)}" cy="{_f(y - 60 * s_)}" rx="{_f(110 * s_)}" ry="{_f(30 * s_)}" fill="#b8862a" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M{_f(x - 230 * s_)},{_f(y + 10 * s_)} Q{_f(x)},{_f(y - 60 * s_)} {_f(x + 230 * s_)},{_f(y + 10 * s_)}Z" fill="#c4504a" stroke="{INK}" stroke-width="4"/>')


def chinh_dien(cam, t, tone):
    """chinh dien chua lang: cot son do, ban tho + tuong Phat, hoanh phi tron (khong chu), nhang khoi, nen, tia nang xien qua cua; tien canh an thu chep kinh + chong kinh."""
    day = tone == 'ngay'
    b = [f'<rect width="{W}" height="{H}" fill="#2a1a12"/>', f'<rect x="-60" y="420" width="{W + 120}" height="980" fill="#4a2e1e"/>']
    for k in range(-2, 14): b.append(f'<path d="M{_f(k * 110 - cam * .25)},420 l0,980" stroke="#3a2216" stroke-width="4"/>')
    b.append(f'<path d="M-60,420 L{W + 60},420" stroke="#2a1810" stroke-width="40"/><path d="M-60,470 L{W + 60},470" stroke="#5a3a22" stroke-width="10"/>')
    px = 560 - cam * .45
    b.append(f'<rect x="{_f(px - 170)}" y="540" width="340" height="80" rx="10" fill="#8F3029" stroke="{INK}" stroke-width="5"/>'
             f'<rect x="{_f(px - 150)}" y="556" width="300" height="48" fill="none" stroke="#C5A059" stroke-width="4"/>')
    b.append(f'<rect x="{_f(px - 300)}" y="1080" width="600" height="300" fill="#6a3a22" stroke="{INK}" stroke-width="5"/>'
             f'<rect x="{_f(px - 320)}" y="1060" width="640" height="30" fill="#8a4a2a" stroke="{INK}" stroke-width="4"/>')
    b.append(_phat(px, 1060, 1.0, t))
    for dx in (-240, 240):   # nen
        fl = 16 + 4 * math.sin(t * 9 + dx)
        b.append(f'<rect x="{_f(px + dx - 10)}" y="980" width="20" height="80" fill="#e8e0c8" stroke="{INK}" stroke-width="3"/>'
                 f'<path d="M{_f(px + dx)},{_f(972 - fl)} q-8,{_f(fl * .6)} 0,{_f(fl)} q8,{_f(-fl * .4)} 0,{_f(-fl)}Z" fill="#f2a23a" stroke="{INK}" stroke-width="2"/>')
    b.append(f'<path d="M{_f(px - 50)},1060 L{_f(px + 50)},1060 L{_f(px + 40)},1020 L{_f(px - 40)},1020Z" fill="#8a7a3a" stroke="{INK}" stroke-width="3"/>')
    for m in range(3):   # khoi nhang
        ph = (t * .25 + m * .33) % 1
        b.append(f'<path d="M{_f(px - 14 + m * 14)},1010 q{_f(24 * math.sin(ph * 5 + m))},-60 0,-120 q{_f(-24 * math.sin(ph * 4))},-60 0,-120" stroke="#e8e4da" stroke-width="5" fill="none" opacity="{.5 * (1 - ph):.2f}" transform="translate(0 {_f(-ph * 120)})"/>')
    for x in (70, 1010):
        b.append(f'<rect x="{_f(x - cam * .9 - 30)}" y="420" width="60" height="1000" fill="#8F3029" stroke="{INK}" stroke-width="5"/>'
                 f'<rect x="{_f(x - cam * .9 - 40)}" y="1380" width="80" height="40" fill="#8a8070" stroke="{INK}" stroke-width="4"/>')
    if day:
        b.append(f'<path d="M-60,430 L240,430 L700,1400 L180,1400Z" fill="#f6e2a8" opacity=".14"/>')
        r = random.Random(211)
        for j in range(14):
            x = r.uniform(0, 600); y = 500 + ((r.uniform(0, 900) + t * 18) % 900)
            b.append(f'<circle cx="{_f(x + (y - 430) * .45)}" cy="{_f(y)}" r="3" fill="#f6e8c0" opacity=".55"/>')
    b.append(f'<rect x="-60" y="1400" width="{W + 120}" height="600" fill="#6a5034"/>')
    for k in range(6): b.append(f'<path d="M-60,{1420 + k * 36 + k * k * 4} L{W + 60},{1420 + k * 36 + k * k * 4}" stroke="#5a4028" stroke-width="3"/>')
    ax = 300 - cam   # an thu chep kinh
    b.append(f'<rect x="{_f(ax - 170)}" y="1310" width="340" height="30" fill="#6a3a22" stroke="{INK}" stroke-width="4"/>'
             f'<rect x="{_f(ax - 150)}" y="1340" width="22" height="70" fill="#5a3020" stroke="{INK}" stroke-width="3"/><rect x="{_f(ax + 128)}" y="1340" width="22" height="70" fill="#5a3020" stroke="{INK}" stroke-width="3"/>')
    for j in range(5): b.append(f'<rect x="{_f(ax + 20 + j * 4)}" y="{1290 - j * 12}" width="120" height="12" fill="#efe1b8" stroke="{INK}" stroke-width="2"/>')
    b.append(f'<rect x="{_f(ax - 140)}" y="1294" width="130" height="16" fill="#efe1b8" stroke="{INK}" stroke-width="2"/><circle cx="{_f(ax - 30)}" cy="1302" r="6" fill="{INK}"/>')
    b.append(_glow('gcd', px / W, .5, .6, .3 if day else .45, .35 if day else .55))
    return ''.join(b), ''


def _bo(x, y, s_, full=1.0):
    """bo thoc dan tre tron, thoc vang vun ngon."""
    o = [f'<path d="M{_f(x - 110 * s_)},{_f(y)} L{_f(x - 120 * s_)},{_f(y - 230 * s_)} L{_f(x + 120 * s_)},{_f(y - 230 * s_)} L{_f(x + 110 * s_)},{_f(y)}Z" fill="#a8844a" stroke="{INK}" stroke-width="4"/>']
    for j in range(7): o.append(f'<path d="M{_f(x - 118 * s_)},{_f(y - 30 * s_ - j * 30 * s_)} L{_f(x + 118 * s_)},{_f(y - 30 * s_ - j * 30 * s_)}" stroke="#7a5a2e" stroke-width="3"/>')
    o.append(f'<path d="M{_f(x - 120 * s_)},{_f(y - 230 * s_)} Q{_f(x)},{_f(y - 230 * s_ - 70 * s_ * full)} {_f(x + 120 * s_)},{_f(y - 230 * s_)}Z" fill="#d9b04a" stroke="{INK}" stroke-width="4"/>')
    return ''.join(o)


def kho_thoc(cam, t, tone):
    """kho thoc sau chua: vach go, cua mo nang chieu xien, bo thoc tron, bao tai, thang tre, bui bay."""
    day = tone == 'ngay'
    b = [f'<rect width="{W}" height="{H}" fill="#2a1e14"/>', f'<rect x="-60" y="440" width="{W + 120}" height="960" fill="#6a4a2e"/>']
    for k in range(-2, 14): b.append(f'<path d="M{_f(k * 90 - cam * .3)},440 l0,960" stroke="#5a3c22" stroke-width="6"/>')
    b.append(f'<path d="M-60,440 L540,300 L1140,440" fill="#3a2a1a" stroke="{INK}" stroke-width="6"/>')
    dx = 820 - cam * .4   # cua
    b.append(f'<rect x="{_f(dx - 110)}" y="760" width="220" height="640" fill="{"#f6e8bc" if day else "#1c2238"}" stroke="{INK}" stroke-width="8"/>')
    if day: b.append(f'<path d="M{_f(dx - 110)},760 L{_f(dx + 110)},760 L{_f(dx - 160)},1400 L{_f(dx - 560)},1400Z" fill="#f6e2a8" opacity=".16"/>')
    else: b.append(f'<circle cx="{_f(dx + 30)}" cy="860" r="30" fill="#efe6c8" opacity=".8"/>')
    b.append(_bo(160 - cam * .6, 1260, 1.0) + _bo(420 - cam * .6, 1230, .8, .7) + _bo(-40 - cam * .6, 1240, .9))
    lx = 620 - cam * .6
    b.append(f'<path d="M{_f(lx)},1400 L{_f(lx + 80)},800 M{_f(lx + 70)},1400 L{_f(lx + 150)},800" stroke="#8a7a4a" stroke-width="10"/>'
             + ''.join(f'<path d="M{_f(lx + 8 + j * 11)},{1340 - j * 80} l70,0" stroke="#8a7a4a" stroke-width="8"/>' for j in range(7)))
    b.append(f'<rect x="-60" y="1390" width="{W + 120}" height="600" fill="#7a5e3c"/>')
    r = random.Random(221)
    for _ in range(30): b.append(f'<ellipse cx="{_f(r.uniform(-40, W + 40) - cam * .8)}" cy="{_f(r.uniform(1410, 1600))}" rx="5" ry="2.5" fill="#d9b04a"/>')
    for j in range(12):
        y = 800 + ((j * 70 + t * 22) % 580); x = dx - 60 - (y - 760) * .5 + 40 * math.sin(t * .7 + j)
        b.append(f'<circle cx="{_f(x)}" cy="{_f(y)}" r="3" fill="#f6e8c0" opacity="{.5 if day else .2}"/>')
    if not day: b.append(_lamp(300 - cam * .9, 1380, t, 1.4) + _glow('gkt', (300 - cam * .9) / W, .7, .55, .38, .55))
    return ''.join(b), ''


SCENES.update({'chinh_dien': chinh_dien, 'kho_thoc': kho_thoc})


# ---- 04/12 TMDV tap 6-7: duong de ven song, cho phien, cong thanh Thang Long (chi tiet GIA DINH: thanh dat, cong go, hao nuoc) ----
def duong_de(cam, t, tone):
    """duong de dat ven song: song phia xa ben trai, ruong vua cay ben phai, bui tre, coc tieu, con co trang."""
    day = tone == 'ngay'
    b = [_sky('skydd', day, '#e6d6aa', '#f4ead0', '#2a3450', '#4a4e64')]
    b.append(f'<circle cx="{_f(860 - cam * .05)}" cy="520" r="58" fill="{"#e8a050" if day else "#efe6c8"}" stroke="{INK}" stroke-width="3" opacity=".9"/>')
    for i, (x, y, s_) in enumerate(((140, 560, 1.1), (600, 480, .9))): b.append(cloud(x - cam * .1 + math.sin(t * .3 + i) * 10, y, s_, '#f6eed6' if day else '#56627e'))
    b.append(birds(t, cam, .15, 5, 640))
    b.append(mountains(960, cam, .15, '#b0baa2' if day else '#3a4656', 241, 170))
    b.append(haze(860, 1000, '#f4ead0' if day else '#4a4e64', .55))
    b.append(water(990, 1080, t, cam, .35))
    for i in range(3): b.append(boat_small(160 + i * 380 - cam * .35 + math.sin(t * .4 + i) * 12, 1050, .7))
    b.append(f'<rect x="0" y="1080" width="{W}" height="60" fill="#9aae6a"/>')
    b.append(field_rows(1140, 1330, cam, .6, '#7a9a4a'))
    r = random.Random(242)
    for _ in range(18):   # nuoc ruong loang anh troi
        x = r.uniform(-40, W + 200) - cam * .6; y = r.uniform(1160, 1320)
        b.append(f'<ellipse cx="{_f(x)}" cy="{_f(y)}" rx="{_f(r.uniform(30, 70))}" ry="5" fill="#dfe6d0" opacity=".5"/>')
    for i in range(3):   # co trang loi ruong
        x = (300 + i * 260 - cam * .6) % (W + 200) - 60; y = 1230 + i * 30; nod = 6 * math.sin(t * 1.5 + i)
        b.append(f'<ellipse cx="{_f(x)}" cy="{_f(y)}" rx="18" ry="11" fill="#f4f0e4" stroke="{INK}" stroke-width="2"/>'
                 f'<path d="M{_f(x + 12)},{_f(y - 6)} q10,-22 4,-34 l14,{_f(4 + nod)}" stroke="{INK}" stroke-width="3" fill="none"/><path d="M{_f(x - 4)},{_f(y + 10)} l-4,22 M{_f(x + 4)},{_f(y + 10)} l2,22" stroke="{INK}" stroke-width="2"/>')
    # mat de dat (lop nhan vat): dai cao cheo, mep co
    b.append(f'<path d="M-60,1330 L{W + 60},1300 L{W + 60},{H} L-60,{H}Z" fill="#c4a26a" stroke="{INK}" stroke-width="3"/>')
    b.append(f'<path d="M-60,1335 L{W + 60},1305" stroke="#6f8a4a" stroke-width="10"/>')
    for k in range(6): b.append(f'<path d="M{_f((k * 230 - cam * 1.0) % (W + 300) - 120)},{1420 + k * 12} q60,-8 120,0" stroke="#a8864e" stroke-width="5" fill="none"/>')
    b.append(bamboo(60 - cam * .9, 1320, 420, t, 1.1) + bamboo(1000 - cam * .9, 1310, 360, t, .95))
    for k in range(3): b.append(f'<rect x="{_f(300 + k * 300 - cam * .95)}" y="1270" width="12" height="60" fill="#8a6a3a" stroke="{INK}" stroke-width="2"/>')
    if not day: b.append(_glow('gdd', .8, .3, .7, .1, .5))
    f = [tufts(1620, 1900, cam, 1.3, 243, 22, '#6a7a3a')]
    return ''.join(b), ''.join(f)


def _sap(x, y, s_, goods, seed):
    """sap hang cho: mai la tren 4 cot tre, chieu, thung/met hang."""
    o = [f'<path d="M{_f(x - 110 * s_)},{_f(y)} l0,{_f(-150 * s_)} M{_f(x + 110 * s_)},{_f(y)} l0,{_f(-150 * s_)}" stroke="#7a5a32" stroke-width="{_f(9 * s_)}"/>',
         f'<path d="M{_f(x - 150 * s_)},{_f(y - 140 * s_)} L{_f(x - 70 * s_)},{_f(y - 210 * s_)} L{_f(x + 70 * s_)},{_f(y - 210 * s_)} L{_f(x + 150 * s_)},{_f(y - 140 * s_)}Z" fill="#c9a86a" stroke="{INK}" stroke-width="3"/>']
    o += [f'<path d="M{_f(x - 120 * s_ + j * 30 * s_)},{_f(y - 145 * s_)} l{_f(8 * s_)},{_f(-55 * s_)}" stroke="#a8884a" stroke-width="2"/>' for j in range(9)]
    o.append(f'<path d="M{_f(x - 130 * s_)},{_f(y)} L{_f(x + 130 * s_)},{_f(y)} L{_f(x + 150 * s_)},{_f(y + 26 * s_)} L{_f(x - 150 * s_)},{_f(y + 26 * s_)}Z" fill="#b8955e" stroke="{INK}" stroke-width="3"/>')
    r = random.Random(seed)
    for j in range(3):
        mx = x - 80 * s_ + j * 80 * s_; my = y + 4 * s_; g = goods[j % len(goods)]
        o.append(f'<ellipse cx="{_f(mx)}" cy="{_f(my)}" rx="{_f(36 * s_)}" ry="{_f(12 * s_)}" fill="#8a6a3a" stroke="{INK}" stroke-width="2.5"/>')
        if g == 'muoi': o.append(f'<path d="M{_f(mx - 30 * s_)},{_f(my - 4 * s_)} Q{_f(mx)},{_f(my - 44 * s_)} {_f(mx + 30 * s_)},{_f(my - 4 * s_)}Z" fill="#f4f2ea" stroke="{INK}" stroke-width="2"/>')
        elif g == 'trau': o += [f'<path d="M{_f(mx - 24 * s_ + k * 12 * s_)},{_f(my - 6 * s_)} q{_f(6 * s_)},{_f(-22 * s_)} {_f(14 * s_)},{_f(-2 * s_)}Z" fill="#5f8a3a" stroke="{INK}" stroke-width="1.6"/>' for k in range(4)]
        elif g == 'cau': o += [f'<circle cx="{_f(mx - 16 * s_ + k * 16 * s_)}" cy="{_f(my - 12 * s_ - (k % 2) * 8 * s_)}" r="{_f(9 * s_)}" fill="#c99a3a" stroke="{INK}" stroke-width="2"/>' for k in range(3)]
        elif g == 'ca': o += [f'<path d="M{_f(mx - 26 * s_)},{_f(my - 8 * s_ - k * 9 * s_)} q{_f(24 * s_)},{_f(-12 * s_)} {_f(44 * s_)},0 l{_f(10 * s_)},{_f(-8 * s_)} l0,{_f(16 * s_)} l{_f(-10 * s_)},{_f(-8 * s_)} q{_f(-20 * s_)},{_f(12 * s_)} {_f(-44 * s_)},0Z" fill="#a8885a" stroke="{INK}" stroke-width="1.6"/>' for k in range(2)]
        elif g == 'vai': o.append(f'<rect x="{_f(mx - 30 * s_)}" y="{_f(my - 34 * s_)}" width="{_f(60 * s_)}" height="{_f(30 * s_)}" rx="6" fill="{["#5a6a7a", "#8F3029", "#c9b88a"][j]}" stroke="{INK}" stroke-width="2"/>')
        elif g == 'dau': o.append(f'<path d="M{_f(mx - 20 * s_)},{_f(my - 30 * s_)} L{_f(mx + 20 * s_)},{_f(my - 30 * s_)} L{_f(mx + 16 * s_)},{_f(my)} L{_f(mx - 16 * s_)},{_f(my)}Z" fill="#9a7a4a" stroke="{INK}" stroke-width="2.5"/>')
    return ''.join(o)


def cho_phien(cam, t, tone):
    """cho phien ven duong: cay da lon, 2 day sap mai la, met muoi/trau cau/ca kho/vai, non la, khoi bep."""
    day = tone == 'ngay'
    b = [_sky('skycp', day, '#ead9ac', '#f5ecd2', '#2a3450', '#4a4e64')]
    b.append(cloud(260 - cam * .1, 500, 1.0, '#f6eed6' if day else '#56627e')); b.append(cloud(820 - cam * .1, 450, .8, '#f6eed6' if day else '#56627e'))
    b.append(mountains(960, cam, .15, '#b4bea6' if day else '#3d4a58', 251, 160))
    for i in range(-1, 9): b.append(f'<path d="M{_f(i * 150 - cam * .35 - 70)},1010 q30,-110 70,-130 q40,20 70,130Z" fill="#6f8a4a" stroke="{INK}" stroke-width="2.5"/>')
    b.append(f'<rect x="-60" y="1000" width="{W + 120}" height="1000" fill="#c8a872"/>')
    for i, (x, g) in enumerate(((140, ('vai', 'vai', 'vai')), (480, ('ca', 'ca', 'dau')), (820, ('trau', 'cau', 'trau')), (1160, ('muoi', 'dau', 'muoi')))):   # day sap xa
        b.append(_sap(x - cam * .55, 1070, .75, g, 250 + i))
    for k in range(5):   # khoi bep
        ph = (t * .3 + k * .2) % 1
        b.append(f'<circle cx="{_f(560 - cam * .55 + 30 * math.sin(ph * 5))}" cy="{_f(1000 - ph * 280)}" r="{_f(20 + ph * 30)}" fill="#e8e4da" opacity="{.35 * (1 - ph):.2f}"/>')
    r = random.Random(252)
    for _ in range(10):   # non la nguoi di cho xa
        x = r.uniform(-40, W + 300) - cam * .7; y = r.uniform(1110, 1160); s_ = .8
        b.append(f'<path d="M{_f(x - 26 * s_)},{_f(y)} L{_f(x)},{_f(y - 22 * s_)} L{_f(x + 26 * s_)},{_f(y)}Z" fill="#e8d6a0" stroke="{INK}" stroke-width="2"/>'
                 f'<rect x="{_f(x - 12 * s_)}" y="{_f(y)}" width="{_f(24 * s_)}" height="{_f(40 * s_)}" fill="{r.choice(["#6a5a44", "#5a6a7a", "#7a5a3a"])}" stroke="{INK}" stroke-width="2"/>')
    for i, (x, g) in enumerate(((60, ('muoi', 'muoi', 'dau')), (980, ('trau', 'cau', 'ca')))):   # sap gan (2 ben canh)
        b.append(_sap(x - cam * .9, 1330, 1.2, g, 260 + i))
    b.append(_da(560 - cam * .45, 1040, .75, t))
    for k in range(-6, 16): b.append(f'<path d="M{_f(540 + (k * 90 - 540) * .5 - cam * .7)},1180 L{_f(540 + (k * 90 - 540) * 1.6 - cam * 1.2)},{H}" stroke="#b08e5a" stroke-width="2" stroke-opacity=".5"/>')
    if not day: b.append(_glow('gcp', .5, .6, .6, .2, .5))
    f = [tufts(1700, 1900, cam, 1.3, 253, 14, '#6a7a3a')]
    return ''.join(b), ''.join(f)


def cong_thanh(cam, t, tone):
    """cong thanh Thang Long thoi Ly (GIA DINH): luy dat cao phu co, vong canh, cong go 2 tang mai ngoi, co do, hao nuoc + cau van go."""
    day = tone == 'ngay'
    b = [_sky('skyct', day, '#e4d2a4', '#f3e8cc', '#283250', '#484c64')]
    b.append(cloud(180 - cam * .1, 470, 1.2, '#f6eed6' if day else '#56627e')); b.append(cloud(760 - cam * .1, 420, 1.0, '#f6eed6' if day else '#56627e'))
    b.append(birds(t, cam, .15, 5, 560))
    for i in range(5): b.append(f'<path d="M{_f(120 + i * 220 - cam * .25)},900 q50,-160 110,-170 q60,20 110,170Z" fill="#7f9a5a" stroke="{INK}" stroke-width="2.5" opacity=".8"/>')
    b.append(f'<path d="M-60,1120 L-60,900 Q200,880 420,900 L{W - 420},900 Q{W - 200},880 {W + 60},900 L{W + 60},1120Z" fill="#9a7a4e" stroke="{INK}" stroke-width="5"/>')   # luy dat
    b.append(f'<path d="M-60,905 Q200,885 420,905 L{W - 420},905 Q{W - 200},885 {W + 60},905" stroke="#6f8a4a" stroke-width="16" fill="none"/>')
    for k in range(-2, 16): b.append(f'<path d="M{_f(k * 80 - cam * .5)},{930 + (k % 3) * 20} l30,60" stroke="#7e6040" stroke-width="3"/>')
    for i in range(-1, 14):   # hang coc rao tren luy
        x = (i * 90 - cam * .5) % (W + 180) - 90
        if abs(x - (540 - cam * .5)) > 190: b.append(f'<path d="M{_f(x)},900 l0,-40 l6,-10 l6,10 l0,40" fill="#8a6a3a" stroke="{INK}" stroke-width="2.5"/>')
    gx = 540 - cam * .5
    b.append(f'<rect x="{_f(gx - 170)}" y="860" width="340" height="260" fill="#8a3a26" stroke="{INK}" stroke-width="6"/>')
    b.append(f'<path d="M{_f(gx - 90)},1120 L{_f(gx - 90)},980 Q{_f(gx)},920 {_f(gx + 90)},980 L{_f(gx + 90)},1120Z" fill="#2a1e14" stroke="{INK}" stroke-width="5"/>')
    b.append(f'<path d="M{_f(gx - 86)},1118 L{_f(gx - 86)},990 L{_f(gx - 10)},970 L{_f(gx - 10)},1118Z" fill="#6a4a2a" stroke="{INK}" stroke-width="3"/>' + ''.join(f'<circle cx="{_f(gx - 70 + k * 18)}" cy="{1010 + j * 34}" r="4" fill="{PAL["vang"]}"/>' for k in range(4) for j in range(3)))
    b.append(_chua(gx, 860, .95))
    b.append(flag(gx - 230, 900, 170, t, '#8F3029', 1) + flag(gx + 230, 900, 170, t, '#8F3029', 2) + flag(gx - 420, 905, 130, t, PAL['vang'], 3) + flag(gx + 420, 905, 130, t, PAL['vang'], 4))
    b.append(water(1120, 1210, t, cam, .6))
    b.append(f'<path d="M{_f(gx - 110)},1120 L{_f(gx + 110)},1120 L{_f(gx + 150)},1215 L{_f(gx - 150)},1215Z" fill="#9a7a4a" stroke="{INK}" stroke-width="4"/>' + ''.join(f'<path d="M{_f(gx - 118 - k * 4)},{1132 + k * 16} L{_f(gx + 118 + k * 4)},{1132 + k * 16}" stroke="#6a4a2a" stroke-width="3"/>' for k in range(5)))
    b.append(f'<rect x="-60" y="1210" width="{W + 120}" height="800" fill="#c4a46e"/><path d="M-60,1212 L{W + 60},1212" stroke="{INK}" stroke-width="3"/>')
    b.append(f'<path d="M{_f(gx - 150)},1215 L{_f(gx + 150)},1215 L{_f(gx + 420 - cam * .3)},{H} L{_f(gx - 420 - cam * .3)},{H}Z" fill="#b08e5a" opacity=".5"/>')
    b.append(tufts(1230, 1360, cam, 1.0, 261, 18))
    if not day: b.append(_glow('gct', .5, .55, .6, .2, .5))
    f = [tufts(1700, 1900, cam, 1.3, 262, 16, '#6a7a3a')]
    return ''.join(b), ''.join(f)


SCENES.update({'duong_de': duong_de, 'cho_phien': cho_phien, 'cong_thanh': cong_thanh})


# ---- 04/12 TMDV tap 8: pho kinh ven song To Lich, lo ren, chua Mot Cot (Dien Huu, dung 1049), Hoang thanh, bang yet thi, nha nguc (chi tiet GIA DINH) ----
def _nha_pho(x, y, s_, roof='la', seed=0):
    """nha pho tre/go: mai la (vang) hoac mai ngoi (do), vach phen, cua so song, mai hien."""
    r = random.Random(seed)
    w = 150 * s_; h = 120 * s_
    o = [f'<rect x="{_f(x - w / 2)}" y="{_f(y - h)}" width="{_f(w)}" height="{_f(h)}" fill="{r.choice(["#b48a5a", "#a87e50", "#c09a68"])}" stroke="{INK}" stroke-width="3"/>']
    o += [f'<path d="M{_f(x - w / 2 + k * w / 6)},{_f(y - h)} l0,{_f(h)}" stroke="#8a6a3a" stroke-width="2"/>' for k in range(1, 6)]
    o.append(f'<rect x="{_f(x - 22 * s_)}" y="{_f(y - 70 * s_)}" width="{_f(44 * s_)}" height="{_f(70 * s_)}" fill="#3a2a1a" stroke="{INK}" stroke-width="2"/>')
    o.append(f'<rect x="{_f(x + 30 * s_)}" y="{_f(y - 95 * s_)}" width="{_f(34 * s_)}" height="{_f(28 * s_)}" fill="#2a1e14" stroke="{INK}" stroke-width="2"/>'
             + ''.join(f'<path d="M{_f(x + 36 * s_ + k * 8 * s_)},{_f(y - 95 * s_)} l0,{_f(28 * s_)}" stroke="#a87e50" stroke-width="2"/>' for k in range(4)))
    col = '#c9a86a' if roof == 'la' else '#9a3a26'
    o.append(f'<path d="M{_f(x - w / 2 - 30 * s_)},{_f(y - h + 6 * s_)} L{_f(x - w / 2 + 14 * s_)},{_f(y - h - 80 * s_)} L{_f(x + w / 2 - 14 * s_)},{_f(y - h - 80 * s_)} L{_f(x + w / 2 + 30 * s_)},{_f(y - h + 6 * s_)}Z" fill="{col}" stroke="{INK}" stroke-width="3"/>')
    if roof == 'ngoi': o += [f'<path d="M{_f(x - w / 2 + k * 18 * s_)},{_f(y - h - 74 * s_)} l{_f(-14 * s_)},{_f(76 * s_)}" stroke="#6a2a1a" stroke-width="2.5"/>' for k in range(1, 10)]
    else: o += [f'<path d="M{_f(x - w / 2 + k * 20 * s_)},{_f(y - h - 76 * s_)} l{_f(-10 * s_)},{_f(78 * s_)}" stroke="#a8884a" stroke-width="2"/>' for k in range(1, 9)]
    return ''.join(o)


def pho_kinh(cam, t, tone):
    """pho kinh thanh ven song To Lich: 2 day nha tre mai la xen mai ngoi, song nho giua pho co thuyen cho gao/go, cau go, nguoi qua lai."""
    day = tone == 'ngay'
    b = [_sky('skypk', day, '#e6d4a6', '#f4eacc', '#283250', '#484c64')]
    b.append(cloud(220 - cam * .1, 460, 1.1, '#f6eed6' if day else '#56627e')); b.append(cloud(820 - cam * .1, 520, .9, '#f6eed6' if day else '#56627e'))
    b.append(birds(t, cam, .15, 4, 600))
    b.append(f'<path d="M-60,900 L{W + 60},900 L{W + 60},960 L-60,960Z" fill="#8a6a44" stroke="{INK}" stroke-width="3"/>')   # La thanh xa
    for i in range(-1, 14): b.append(f'<path d="M{_f((i * 90 - cam * .2) % (W + 180) - 90)},900 l0,-24 l5,-8 l5,8 l0,24" fill="#7a5a3a" stroke="{INK}" stroke-width="2"/>')
    for i in range(9): b.append(_nha_pho((i * 170 - cam * .4) % (W + 340) - 170, 1060, .75, 'ngoi' if i % 3 == 1 else 'la', 300 + i))
    b.append(water(1060, 1170, t, cam, .5))
    for i in range(3):   # thuyen cho hang
        x = (i * 420 + t * 18 - cam * .55) % (W + 300) - 150
        b.append(boat_small(x, 1120 + i * 14, 1.3) + f'<path d="M{_f(x - 30)},{_f(1104 + i * 14)} l20,-26 l40,0 l10,26Z" fill="{["#e8e0c8", "#8a6a3a", "#e8e0c8"][i]}" stroke="{INK}" stroke-width="2"/>')
    cx = 820 - cam * .55   # cau go
    b.append(f'<path d="M{_f(cx - 120)},1090 Q{_f(cx)},1040 {_f(cx + 120)},1090" stroke="#6a4a2a" stroke-width="12" fill="none"/>' + ''.join(f'<path d="M{_f(cx - 90 + k * 45)},{_f(1080 - 22 * math.sin((k + 1) / 6 * math.pi))} l0,80" stroke="#5a3a22" stroke-width="6"/>' for k in range(5)))
    b.append(f'<rect x="-60" y="1170" width="{W + 120}" height="800" fill="#c4a46e"/><path d="M-60,1172 L{W + 60},1172" stroke="{INK}" stroke-width="3"/>')
    for i in range(4): b.append(_nha_pho((i * 360 - cam * .85) % (W + 720) - 360, 1250, 1.35, 'la' if i % 2 else 'ngoi', 320 + i))
    r = random.Random(331)
    for _ in range(8):   # nguoi qua lai xa (non la)
        x = (r.uniform(0, W + 300) + t * r.choice([-14, 14]) - cam * .7) % (W + 300) - 150; y = r.uniform(1190, 1230)
        b.append(f'<path d="M{_f(x - 20)},{_f(y)} L{_f(x)},{_f(y - 18)} L{_f(x + 20)},{_f(y)}Z" fill="#e8d6a0" stroke="{INK}" stroke-width="2"/><rect x="{_f(x - 10)}" y="{_f(y)}" width="20" height="34" fill="{r.choice(["#6a5a44", "#5a6a7a", "#7a5a3a"])}" stroke="{INK}" stroke-width="2"/>')
    for k in range(-6, 16): b.append(f'<path d="M{_f(540 + (k * 90 - 540) * .5 - cam * .7)},1270 L{_f(540 + (k * 90 - 540) * 1.6 - cam * 1.2)},{H}" stroke="#a8864e" stroke-width="2" stroke-opacity=".5"/>')
    if not day: b.append(_glow('gpk', .5, .6, .6, .2, .5))
    f = [tufts(1720, 1900, cam, 1.3, 333, 12, '#6a7a3a')]
    return ''.join(b), ''.join(f)


def lo_ren(cam, t, tone):
    """lo ren ven song: mai la tren cot go, lo dat do lua, de sat, ong be thoi, tia lua bay, gia treo giao/dao."""
    day = tone == 'ngay'
    b = [_sky('skylr', day, '#e2cc9a', '#f0e2c0', '#283250', '#484c64')]
    b.append(water(980, 1060, t, cam, .3))
    for i in range(5): b.append(_nha_pho((i * 260 - cam * .35) % (W + 520) - 260, 980, .6, 'la', 340 + i))
    b.append(f'<rect x="-60" y="1060" width="{W + 120}" height="900" fill="#8a6e4e"/>')
    b.append(f'<path d="M-60,720 L{W + 60},720 L{W + 60},780 L-60,800Z" fill="#c9a86a" stroke="{INK}" stroke-width="4"/>' + ''.join(f'<path d="M{k * 70 - 60},722 l-14,74" stroke="#a8884a" stroke-width="3"/>' for k in range(18)))
    for x in (60, 1020): b.append(f'<rect x="{_f(x - 22 - cam * .9)}" y="780" width="44" height="560" fill="#5a3a22" stroke="{INK}" stroke-width="4"/>')
    gx = 860 - cam * .7   # gia giao
    b.append(f'<path d="M{_f(gx - 80)},900 L{_f(gx + 80)},900" stroke="#5a3a22" stroke-width="10"/>' + ''.join(f'<path d="M{_f(gx - 60 + k * 30)},890 l0,330" stroke="#6a4a2a" stroke-width="5"/><path d="M{_f(gx - 60 + k * 30)},890 l-8,-40 l8,-12 l8,12Z" fill="#9aa0a8" stroke="{INK}" stroke-width="2"/>' for k in range(5)))
    lx = 330 - cam * .8   # lo dat
    b.append(f'<path d="M{_f(lx - 130)},1300 L{_f(lx - 100)},1080 Q{_f(lx)},1030 {_f(lx + 100)},1080 L{_f(lx + 130)},1300Z" fill="#8a4a2a" stroke="{INK}" stroke-width="5"/>')
    fl = 1 + .15 * math.sin(t * 9)
    b.append(f'<ellipse cx="{_f(lx)}" cy="1180" rx="{_f(60 * fl)}" ry="{_f(44 * fl)}" fill="#f2a23a" stroke="{INK}" stroke-width="3"/><ellipse cx="{_f(lx)}" cy="1186" rx="{_f(30 * fl)}" ry="22" fill="#ffe08a"/>')
    r = random.Random(int(t * 7))
    for _ in range(10):   # tia lua
        a = r.uniform(-2.6, -.5); d = r.uniform(40, 160)
        b.append(f'<circle cx="{_f(lx + 200 + math.cos(a) * d)}" cy="{_f(1230 + math.sin(a) * d)}" r="{_f(r.uniform(2, 5))}" fill="#ffd060"/>')
    b.append(f'<path d="M{_f(lx + 150)},1300 l120,0 l-10,-40 l-100,0Z" fill="#4a4a52" stroke="{INK}" stroke-width="4"/><rect x="{_f(lx + 175)}" y="1300" width="50" height="70" fill="#5a3a22" stroke="{INK}" stroke-width="3"/>')   # de sat
    b.append(f'<rect x="-60" y="1370" width="{W + 120}" height="600" fill="#6a5440"/>')
    b.append(f'<radialGradient id="glr" cx="{(lx / W):.2f}" cy=".62" r=".5"><stop offset="0" stop-color="#ff9a40" stop-opacity=".35"/><stop offset="1" stop-color="#000" stop-opacity="{.15 if day else .5}"/></radialGradient><rect width="{W}" height="{H}" fill="url(#glr)"/>')
    return ''.join(b), ''


def chua_mot_cot(cam, t, tone):
    """chua Mot Cot (Dien Huu, dung 1049): ho vuong lat gach, 1 cot tron giua ho, toa dien nho mai cong ngoi do tren cot, sen, lan can."""
    day = tone == 'ngay'
    b = [_sky('skymc', day, '#e8d6aa', '#f5ecd2', '#26304a', '#46506a')]
    b.append(cloud(200 - cam * .1, 480, 1.2, '#f6eed6' if day else '#56627e')); b.append(cloud(860 - cam * .1, 430, .9, '#f6eed6' if day else '#56627e'))
    b.append(birds(t, cam, .15, 5, 580))
    for i in range(-1, 9): b.append(f'<path d="M{_f(i * 150 - cam * .3 - 70)},1010 q30,-120 70,-140 q40,20 70,140Z" fill="#6f8a4a" stroke="{INK}" stroke-width="2.5"/>')
    b.append(f'<rect x="-60" y="1000" width="{W + 120}" height="1000" fill="#b89a6a"/>')
    hx = 540 - cam * .5
    b.append(f'<path d="M{_f(hx - 380)},1060 L{_f(hx + 380)},1060 L{_f(hx + 460)},1240 L{_f(hx - 460)},1240Z" fill="#9a8a6a" stroke="{INK}" stroke-width="5"/>')   # bo ho gach
    b.append(f'<path d="M{_f(hx - 360)},1070 L{_f(hx + 360)},1070 L{_f(hx + 430)},1228 L{_f(hx - 430)},1228Z" fill="#284A59"/>')
    r = random.Random(351)
    for _ in range(14):   # gon nuoc + la sen
        x = hx + r.uniform(-380, 380); y = r.uniform(1090, 1215)
        b.append(f'<path d="M{_f(x - 18 + 6 * math.sin(t + x))},{_f(y)} q18,-6 36,0" stroke="#9fb7bd" stroke-width="2.5" fill="none"/>')
    for _ in range(9):
        x = hx + r.uniform(-360, 360); y = r.uniform(1150, 1220)
        b.append(f'<ellipse cx="{_f(x)}" cy="{_f(y)}" rx="26" ry="9" fill="#5f7a44" stroke="{INK}" stroke-width="2"/>')
    b.append(f'<rect x="{_f(hx - 20)}" y="920" width="40" height="230" fill="#a49b88" stroke="{INK}" stroke-width="4"/>')   # cot
    b.append(f'<ellipse cx="{_f(hx)}" cy="1150" rx="40" ry="10" fill="#8a826e" stroke="{INK}" stroke-width="3"/>')
    b.append(f'<path d="M{_f(hx - 110)},930 L{_f(hx + 110)},930 L{_f(hx + 80)},910 L{_f(hx - 80)},910Z" fill="#6a4a2a" stroke="{INK}" stroke-width="3"/>'   # be do
             + ''.join(f'<path d="M{_f(hx + d * 20)},925 Q{_f(hx + d * 70)},940 {_f(hx + d * 100)},928" stroke="#5a3a22" stroke-width="6" fill="none"/>' for d in (-1, 1)))
    b.append(f'<rect x="{_f(hx - 90)}" y="800" width="180" height="110" fill="#c9a06a" stroke="{INK}" stroke-width="4"/>'
             + ''.join(f'<rect x="{_f(hx - 86 + k * 42)}" y="800" width="10" height="110" fill="#8F3029"/>' for k in range(5))
             + f'<rect x="{_f(hx - 26)}" y="830" width="52" height="80" fill="#3a2a1a" stroke="{INK}" stroke-width="3"/>')
    b.append(f'<path d="M{_f(hx - 170)},812 Q{_f(hx - 160)},770 {_f(hx - 120)},776 L{_f(hx - 70)},700 L{_f(hx + 70)},700 L{_f(hx + 120)},776 Q{_f(hx + 160)},770 {_f(hx + 170)},812Z" fill="#9a3a26" stroke="{INK}" stroke-width="4"/>'
             + ''.join(f'<path d="M{_f(hx - 100 + k * 25)},706 l-6,96" stroke="#6a2a1a" stroke-width="3"/>' for k in range(9))
             + f'<path d="M{_f(hx - 70)},700 L{_f(hx + 70)},700" stroke="{PAL["vang"]}" stroke-width="6"/><circle cx="{_f(hx)}" cy="684" r="12" fill="{PAL["vang"]}" stroke="{INK}" stroke-width="3"/>')
    b.append(f'<path d="M{_f(hx - 470)},1250 L{_f(hx + 470)},1250" stroke="#6a5a44" stroke-width="10"/>' + ''.join(f'<path d="M{_f(hx - 460 + k * 46)},1250 l0,30" stroke="#6a5a44" stroke-width="6"/>' for k in range(21)))
    b.append(_da(80 - cam * .85, 1330, 1.0, t))
    for k in range(-6, 16): b.append(f'<path d="M{_f(540 + (k * 90 - 540) * .5 - cam * .7)},1280 L{_f(540 + (k * 90 - 540) * 1.6 - cam * 1.2)},{H}" stroke="#9a7e52" stroke-width="2" stroke-opacity=".5"/>')
    if not day: b.append(_glow('gmc', .5, .5, .6, .2, .5))
    f = [tufts(1720, 1900, cam, 1.3, 353, 12, '#6a7a3a')]
    return ''.join(b), ''.join(f)


def hoang_thanh(cam, t, tone, board=False):
    """tuong Hoang thanh (GIA DINH): tuong gach cao, cong 3 cua mai ngoi do 2 tang, co vang, cam quan dung gac xa; board=True: bang yet thi go o tien canh trai."""
    day = tone == 'ngay'
    b = [_sky('skyht', day, '#e6d2a2', '#f4e8ca', '#283250', '#484c64')]
    b.append(cloud(240 - cam * .1, 460, 1.2, '#f6eed6' if day else '#56627e')); b.append(cloud(840 - cam * .1, 400, .9, '#f6eed6' if day else '#56627e'))
    b.append(f'<rect x="-60" y="880" width="{W + 120}" height="240" fill="#9a6a4a" stroke="{INK}" stroke-width="5"/>')
    for j in range(6):
        for i in range(-1, 16):
            b.append(f'<rect x="{_f((i * 80 + (j % 2) * 40 - cam * .45) % (W + 160) - 80)}" y="{884 + j * 39}" width="80" height="39" fill="none" stroke="#7a4e34" stroke-width="2"/>')
    for i in range(-1, 18): b.append(f'<rect x="{_f((i * 70 - cam * .45) % (W + 140) - 70)}" y="856" width="40" height="28" fill="#8a5a3a" stroke="{INK}" stroke-width="2"/>')
    gx = 540 - cam * .45
    b.append(f'<rect x="{_f(gx - 240)}" y="820" width="480" height="300" fill="#8a3a26" stroke="{INK}" stroke-width="6"/>')
    for dx, w in ((-150, 60), (0, 80), (150, 60)):
        b.append(f'<path d="M{_f(gx + dx - w)},1120 L{_f(gx + dx - w)},{1000 - w // 2} Q{_f(gx + dx)},{940 - w // 2} {_f(gx + dx + w)},{1000 - w // 2} L{_f(gx + dx + w)},1120Z" fill="#2a1e14" stroke="{INK}" stroke-width="4"/>')
    b.append(_chua(gx, 820, 1.05))
    for k, x in enumerate((-380, -300, 300, 380)): b.append(flag(gx + x, 860, 180, t, PAL['vang'] if k % 3 == 0 else '#8F3029', k))
    b.append(f'<rect x="-60" y="1120" width="{W + 120}" height="900" fill="#c4a46e"/><path d="M-60,1122 L{W + 60},1122" stroke="{INK}" stroke-width="3"/>')
    for k in range(-6, 16): b.append(f'<path d="M{_f(540 + (k * 90 - 540) * .5 - cam * .7)},1130 L{_f(540 + (k * 90 - 540) * 1.6 - cam * 1.2)},{H}" stroke="#a8864e" stroke-width="2" stroke-opacity=".5"/>')
    if board:
        bx = 820 - cam * .9
        b.append(f'<path d="M{_f(bx - 170)},1330 l0,-330 M{_f(bx + 170)},1330 l0,-330" stroke="#5a3a22" stroke-width="16"/>'
                 f'<path d="M{_f(bx - 200)},960 L{_f(bx)},900 L{_f(bx + 200)},960Z" fill="#9a3a26" stroke="{INK}" stroke-width="4"/>'
                 f'<rect x="{_f(bx - 160)}" y="970" width="320" height="250" fill="#efe2c0" stroke="{INK}" stroke-width="5"/>')
        for col in range(6):
            for row in range(7):
                yy = 990 + row * 30; xx = bx + 120 - col * 48
                b.append(f'<path d="M{_f(xx - 10)},{yy} l20,0 m-10,0 l0,20 m-8,-6 l16,0" stroke="{INK}" stroke-width="3" fill="none"/>')
    if not day: b.append(_glow('ght', .5, .55, .6, .2, .5))
    f = [tufts(1720, 1900, cam, 1.3, 363, 12, '#6a7a3a')]
    return ''.join(b), ''.join(f)


def bang_yet(cam, t, tone):
    return hoang_thanh(cam, t, tone, board=True)


def nha_nguc(cam, t, tone):
    """nha nguc kinh thanh (GIA DINH): tuong dat, xa go, song go day o nua phai, ban go quan coi nguc + so + nghien muc ben trai, den dau, rom tren nen, o cua so nho co song."""
    day = tone == 'ngay'
    b = [f'<rect width="{W}" height="{H}" fill="#2a2018"/>']
    b.append(f'<rect x="-60" y="360" width="{W + 120}" height="1020" fill="#6a543c"/>')
    r = random.Random(371)
    for _ in range(40): b.append(f'<path d="M{_f(r.uniform(-60, W + 60) - cam * .3)},{_f(r.uniform(380, 1360))} l{_f(r.uniform(20, 60))},{_f(r.uniform(-4, 4))}" stroke="#5a4630" stroke-width="3"/>')
    wx = 760 - cam * .3   # cua so nho
    b.append(f'<rect x="{_f(wx - 70)}" y="520" width="140" height="90" fill="{"#e8d6a0" if day else "#1a2238"}" stroke="{INK}" stroke-width="5"/>' + ''.join(f'<path d="M{_f(wx - 50 + k * 25)},520 l0,90" stroke="#3a2a1a" stroke-width="8"/>' for k in range(5)))
    if day: b.append(f'<path d="M{_f(wx - 70)},610 L{_f(wx + 70)},610 L{_f(wx + 260)},1380 L{_f(wx - 160)},1380Z" fill="#f4e8c0" opacity=".12"/>')
    b.append(f'<path d="M-60,380 L{W + 60},380" stroke="#3a2416" stroke-width="44"/>')
    for x in (120, 980): b.append(f'<rect x="{_f(x - 40 - cam * .9)}" y="380" width="80" height="1000" fill="#4a3220" stroke="{INK}" stroke-width="5"/>')
    b.append(f'<rect x="-60" y="1380" width="{W + 120}" height="600" fill="#5a4a32"/>')
    for _ in range(30):   # rom
        x = r.uniform(-60, W + 60) - cam; y = r.uniform(1390, 1700)
        b.append(f'<path d="M{_f(x)},{_f(y)} l{_f(r.uniform(-40, 40))},{_f(r.uniform(-8, 8))}" stroke="#c9a85a" stroke-width="3"/>')
    tx = 300 - cam * .8   # ban quan + so
    b.append(f'<rect x="{_f(tx - 170)}" y="1180" width="340" height="30" fill="#6a4a2a" stroke="{INK}" stroke-width="4"/><path d="M{_f(tx - 150)},1210 l0,140 M{_f(tx + 150)},1210 l0,140" stroke="#5a3a22" stroke-width="14"/>'
             f'<path d="M{_f(tx - 120)},1180 l90,0 l0,-16 l-90,0Z" fill="#efe2c0" stroke="{INK}" stroke-width="3"/><path d="M{_f(tx - 30)},1180 l90,0 l0,-16 l-90,0Z" fill="#e4d6b0" stroke="{INK}" stroke-width="3"/>'
             f'<rect x="{_f(tx + 90)}" y="1166" width="40" height="14" fill="#2a2a30" stroke="{INK}" stroke-width="2"/>' + _lamp(tx - 140, 1154, t, 1.0))
    if not day: b.append(_glow('gng', (tx - 140) / W if 0 < tx < W else .3, .6, .6, .35, .6))
    fr = []   # song go tien canh (nua phai)
    for k in range(7):
        x = 640 + k * 70 - cam * 1.2
        fr.append(f'<rect x="{_f(x - 13)}" y="300" width="26" height="1620" fill="#4a3220" stroke="{INK}" stroke-width="4"/><path d="M{_f(x - 4)},300 l0,1620" stroke="#5e4430" stroke-width="5"/>')
    fr.append(f'<rect x="{_f(600 - cam * 1.2)}" y="700" width="560" height="26" fill="#3a2616" stroke="{INK}" stroke-width="4"/>')
    return ''.join(b), ''.join(fr)


def nha_nguc_trong(cam, t, tone):
    """ben trong buong giam nhin ra: song go ca khung (tien canh ngoai le), tu nhan nam rom (dung fx sick/kneelers), o cua so cao."""
    day = tone == 'ngay'
    b = [f'<rect width="{W}" height="{H}" fill="#241a12"/>', f'<rect x="-60" y="420" width="{W + 120}" height="960" fill="#5a4630"/>']
    r = random.Random(381)
    for _ in range(36): b.append(f'<path d="M{_f(r.uniform(-60, W + 60) - cam * .3)},{_f(r.uniform(440, 1360))} l{_f(r.uniform(20, 60))},{_f(r.uniform(-4, 4))}" stroke="#4a3824" stroke-width="3"/>')
    wx = 540 - cam * .3
    b.append(f'<rect x="{_f(wx - 80)}" y="560" width="160" height="100" fill="{"#e8d6a0" if day else "#1a2238"}" stroke="{INK}" stroke-width="5"/>' + ''.join(f'<path d="M{_f(wx - 56 + k * 28)},560 l0,100" stroke="#3a2a1a" stroke-width="8"/>' for k in range(5)))
    if not day: b.append(f'<circle cx="{_f(wx + 40)}" cy="590" r="16" fill="#efe6c8" opacity=".8"/>')
    b.append(f'<path d="M{_f(wx - 80)},660 L{_f(wx + 80)},660 L{_f(wx + 300)},1380 L{_f(wx - 200)},1380Z" fill="{"#f4e8c0" if day else "#a8b8d8"}" opacity=".1"/>')
    b.append(f'<rect x="-60" y="1380" width="{W + 120}" height="600" fill="#4a3c28"/>')
    for _ in range(40):
        x = r.uniform(-60, W + 60) - cam; y = r.uniform(1390, 1750)
        b.append(f'<path d="M{_f(x)},{_f(y)} l{_f(r.uniform(-40, 40))},{_f(r.uniform(-8, 8))}" stroke="#b8984a" stroke-width="3"/>')
    b.append(_glow('gnt2', .5, .35, .7, .12 if day else .05, .55 if day else .7))
    fr = [f'<rect x="-60" y="300" width="{W + 120}" height="30" fill="#3a2616" stroke="{INK}" stroke-width="4"/>']
    for x in (30, 1050): fr.append(f'<rect x="{_f(x - 16 - cam * 1.2)}" y="300" width="32" height="1620" fill="#4a3220" stroke="{INK}" stroke-width="4"/>')
    return ''.join(b), ''.join(fr)


SCENES.update({'pho_kinh': pho_kinh, 'lo_ren': lo_ren, 'chua_mot_cot': chua_mot_cot, 'hoang_thanh': hoang_thanh, 'bang_yet': bang_yet,
               'nha_nguc': nha_nguc, 'nha_nguc_trong': nha_nguc_trong})
