"""Boi canh Viet Nam chi tiet cho CCK dang cck2 (chu chot 28/11: "nha cua duong pho qua so sai").
Toa do the gioi: mat dat GY = 1250, khung nhin ~ x -200..1280, y 450..1500. Moi nen co chuyen dong nho (may, quat, la, xe).
Nen: pho_ngay, pho_chieu, nha_pho (mat tien 1 can nha + cong sat, sh.gate_open_at), phong_khach, cau_thang, tang2, ngo_dem.
Cast them: 'to': [x, y], 'move_at': so cau, 'move_dur': giay -> nhan vat di toi (vd leo cau thang).
"""
import math
import random

import vh_svg as V

GY = V.GY; INK = V.INK
f_ = V.f_


def _r(k): return random.Random(k)


def sky(top='#b8cfd8', bot='#e6e0cc'):
    return (f'<defs><linearGradient id="skyv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bot}"/></linearGradient></defs>'
            f'<rect x="-900" y="-600" width="2880" height="2200" fill="url(#skyv)"/>')


def clouds(t, y=520, col='#f4f1e6'):
    o = []
    for k in range(4):
        x = (k * 520 + t * 12) % 2400 - 700
        o.append(f'<g opacity=".8"><ellipse cx="{f_(x)}" cy="{y + k % 2 * 60}" rx="120" ry="34" fill="{col}"/><ellipse cx="{f_(x + 70)}" cy="{y - 18 + k % 2 * 60}" rx="80" ry="30" fill="{col}"/></g>')
    return ''.join(o)


def tube_house(x, w, h, col, k, t, night=False, sign=True):
    """nha ong VN: tang tret cua cuon/ca phe, ban cong co cay, bien hieu (khong chu)."""
    y0 = GY - 40 - h; r = _r(k); o = []
    o.append(f'<rect x="{x}" y="{y0}" width="{w}" height="{h}" fill="{col}" stroke="{INK}" stroke-width="5"/>')
    o.append(f'<rect x="{x - 8}" y="{y0 - 14}" width="{w + 16}" height="18" fill="#7a6a5a" stroke="{INK}" stroke-width="4"/>')
    fl = 150; nfl = int(h // fl)
    for i in range(1, nfl):
        yy = GY - 40 - i * fl
        o.append(f'<rect x="{x + 14}" y="{yy - 96}" width="{w - 28}" height="80" fill="{"#ffd98a" if (night and r.random() < .6) else "#5a6a74"}" stroke="{INK}" stroke-width="4"/>')
        o.append(f'<path d="M{x + 14},{yy - 56} L{x + w - 14},{yy - 56}" stroke="{INK}" stroke-width="3"/>')
        o.append(f'<rect x="{x + 4}" y="{yy - 14}" width="{w - 8}" height="12" fill="#8a8a8a" stroke="{INK}" stroke-width="3"/>')   # lan can
        for j in range(3):   # chau cay ban cong, la lay
            px = x + 30 + j * (w - 60) / 2; sw = 3 * math.sin(t * 1.6 + k + j)
            o.append(f'<rect x="{f_(px - 10)}" y="{yy - 30}" width="20" height="16" fill="#a0603a" stroke="{INK}" stroke-width="2"/>'
                     f'<path d="M{f_(px)},{yy - 30} q{f_(-14 + sw)},-26 {f_(-4 + sw)},-34 M{f_(px)},{yy - 30} q{f_(14 + sw)},-24 {f_(6 + sw)},-32" stroke="#4e7a3a" stroke-width="6" fill="none" stroke-linecap="round"/>')
    gy = GY - 40
    o.append(f'<rect x="{x + 12}" y="{gy - 120}" width="{w - 24}" height="120" fill="#4a4a50" stroke="{INK}" stroke-width="4"/>')
    for i in range(1, 8): o.append(f'<path d="M{x + 12},{gy - 120 + i * 15} L{x + w - 12},{gy - 120 + i * 15}" stroke="#3a3a40" stroke-width="2"/>')
    if sign:
        sc = ['#b8402e', '#2e6a8a', '#c8962e', '#3a7a4a'][k % 4]
        o.append(f'<rect x="{x + 10}" y="{gy - 168}" width="{w - 20}" height="40" fill="{sc}" stroke="{INK}" stroke-width="4"/>'
                 f'<rect x="{x + 26}" y="{gy - 158}" width="{(w - 52) * .7:.0f}" height="8" fill="#f2e6c8" opacity=".8"/><rect x="{x + 26}" y="{gy - 144}" width="{(w - 52) * .45:.0f}" height="6" fill="#f2e6c8" opacity=".6"/>')
    return ''.join(o)


def power_lines(t):
    o = []
    for px in (-120, 640, 1320):
        o.append(f'<rect x="{px - 9}" y="{GY - 560}" width="18" height="520" fill="#8a8a88" stroke="{INK}" stroke-width="4"/>'
                 f'<rect x="{px - 50}" y="{GY - 540}" width="100" height="10" fill="#6a6a68" stroke="{INK}" stroke-width="3"/>')
    for k in range(5):
        sag = 40 + k * 8 + 3 * math.sin(t * .8 + k)
        o.append(f'<path d="M-120,{GY - 536 + k * 6} Q260,{GY - 536 + k * 6 + sag} 640,{GY - 536 + k * 6} Q980,{GY - 536 + k * 6 + sag} 1320,{GY - 536 + k * 6}" stroke="#222" stroke-width="2.5" fill="none"/>')
    return ''.join(o)


def tree(x, t, s=1.0):
    sw = 6 * math.sin(t * 1.3 + x)
    return (f'<rect x="{x - 12 * s}" y="{GY - 40 - 300 * s}" width="{24 * s}" height="{300 * s}" fill="#6a4a30" stroke="{INK}" stroke-width="4"/>'
            f'<g transform="translate({f_(sw)} 0)"><circle cx="{x}" cy="{GY - 40 - 330 * s}" r="{110 * s}" fill="#5a8a4a" stroke="{INK}" stroke-width="4"/>'
            f'<circle cx="{x - 80 * s}" cy="{GY - 40 - 280 * s}" r="{70 * s}" fill="#4e7a40" stroke="{INK}" stroke-width="4"/>'
            f'<circle cx="{x + 80 * s}" cy="{GY - 40 - 285 * s}" r="{74 * s}" fill="#628f50" stroke="{INK}" stroke-width="4"/></g>')


def moto(x, y, col='#b83a2a', face=1):
    return (f'<g transform="translate({f_(x)} {f_(y)}) scale({face} 1)"><circle cx="-46" cy="0" r="22" fill="#222" stroke="{INK}" stroke-width="4"/><circle cx="46" cy="0" r="22" fill="#222" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M-50,-10 L-10,-40 L40,-40 L56,-6" fill="none" stroke="{INK}" stroke-width="8"/><path d="M-30,-34 Q0,-62 40,-40 L30,-18 L-34,-18 Z" fill="{col}" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="-36" y="-56" width="50" height="14" rx="6" fill="#2a2a2a" stroke="{INK}" stroke-width="3"/></g>')


def street(t, tone='ngay'):
    night = tone == 'dem'
    o = [sky('#1a2238', '#2e3448') if night else (sky('#e2b88a', '#f2dcb4') if tone == 'chieu' else sky())]
    if not night: o.append(clouds(t))
    cols = ['#d8c4a0', '#c9a98a', '#b8c4b0', '#e0cfa8', '#c4b4c8', '#d8b49a']
    xs = [(-420, 250, 700), (-160, 230, 560), (80, 270, 760), (360, 240, 620), (610, 260, 700), (880, 230, 580), (1120, 260, 680)]
    for k, (x, w, h) in enumerate(xs): o.append(tube_house(x, w, h, cols[k % len(cols)], k, t, night))
    o.append(power_lines(t))
    o.append(tree(-40, t, .9) + tree(1150, t, 1.0))
    o.append(f'<rect x="-900" y="{GY - 40}" width="2880" height="70" fill="#a8a294" stroke="{INK}" stroke-width="5"/>')   # via he
    for k in range(-10, 24): o.append(f'<path d="M{k * 90},{GY - 40} L{k * 90},{GY + 30}" stroke="#8e887a" stroke-width="3"/>')
    o.append(f'<rect x="-900" y="{GY + 30}" width="2880" height="900" fill="{"#2e3036" if night else "#5a5c60"}" stroke="{INK}" stroke-width="5"/>')
    for k in range(-6, 16): o.append(f'<rect x="{k * 180 - (t * 0) % 180}" y="{GY + 200}" width="90" height="10" fill="#e8e2c8" opacity=".7"/>')
    o.append(moto(180, GY + 8, '#2e5a8a') + moto(980, GY + 8, '#b83a2a', -1))
    # xe chay ngang tren duong (chuyen dong nen)
    for k, (sp, yy, c) in enumerate([(260, GY + 130, '#c8962e'), (-200, GY + 290, '#3a7a4a')]):
        x = (k * 900 + t * sp) % 2600 - 800
        o.append(moto(x, yy, c, 1 if sp > 0 else -1))
    if night:
        o.append(f'<circle cx="640" cy="{GY - 560}" r="90" fill="#ffd98a" opacity=".16"/>')
    return ''.join(o)


def house_front(t, sh=None):
    """mat tien nha ba Thu (nha 3 tang, cong sat keo, so nha, ban cong cay xanh). sh.gate_open_at: cau mo cong."""
    sh = sh or {}
    o = [sky(), clouds(t)]
    o.append(tube_house(-560, 420, 640, '#c9b89a', 11, t, sign=False))
    o.append(tube_house(1020, 420, 600, '#b8c4b0', 12, t, sign=False))
    x, w, h = 170, 740, 720; y0 = GY - 40 - h
    o.append(f'<rect x="{x}" y="{y0}" width="{w}" height="{h}" fill="#e6d8b8" stroke="{INK}" stroke-width="6"/>')
    o.append(f'<path d="M{x - 30},{y0} L{x + w / 2},{y0 - 90} L{x + w + 30},{y0} Z" fill="#a84a32" stroke="{INK}" stroke-width="6"/>')
    for i in (1, 2):
        yy = GY - 40 - i * 230
        o.append(f'<rect x="{x + 60}" y="{yy - 150}" width="{w - 120}" height="120" fill="#6a7a84" stroke="{INK}" stroke-width="5"/>'
                 f'<path d="M{x + w / 2},{yy - 150} L{x + w / 2},{yy - 30}" stroke="{INK}" stroke-width="5"/>'
                 f'<rect x="{x - 10}" y="{yy - 24}" width="{w + 20}" height="20" fill="#9a9a96" stroke="{INK}" stroke-width="4"/>')
        for j in range(5):
            px = x + 60 + j * (w - 120) / 4; sw = 4 * math.sin(t * 1.4 + j + i)
            o.append(f'<rect x="{f_(px - 14)}" y="{yy - 50}" width="28" height="26" fill="#a0603a" stroke="{INK}" stroke-width="3"/>'
                     f'<path d="M{f_(px)},{yy - 50} q{f_(-18 + sw)},-30 {f_(-6 + sw)},-44 M{f_(px)},{yy - 50} q{f_(18 + sw)},-30 {f_(8 + sw)},-42" stroke="#4e7a3a" stroke-width="8" fill="none" stroke-linecap="round"/>')
    # cua chinh + cong sat keo
    gx0, gx1, gy = x + 120, x + w - 120, GY - 40
    o.append(f'<rect x="{gx0}" y="{gy - 250}" width="{gx1 - gx0}" height="250" fill="#6a4a2e" stroke="{INK}" stroke-width="6"/>'
             f'<rect x="{gx0 + 30}" y="{gy - 230}" width="{(gx1 - gx0) / 2 - 40}" height="230" fill="#8a5e38" stroke="{INK}" stroke-width="4"/>'
             f'<rect x="{(gx0 + gx1) / 2 + 10}" y="{gy - 230}" width="{(gx1 - gx0) / 2 - 40}" height="230" fill="#8a5e38" stroke="{INK}" stroke-width="4"/>')
    op = 0.0
    if sh.get('gate_open_at') is not None:
        ta = V.at(sh, int(sh['gate_open_at']), 99); op = V.ease((t - ta) / 1.2) if t >= ta else 0.0
    gw = (gx1 - gx0 + 80) * (1 - .75 * op)
    for k in range(int(gw // 22) + 1):
        xx = gx0 - 40 + k * 22
        o.append(f'<path d="M{xx},{gy - 270} L{xx},{gy}" stroke="#3a3a3a" stroke-width="5"/>')
    o.append(f'<rect x="{gx0 - 40}" y="{gy - 280}" width="{f_(gw)}" height="14" fill="#3a3a3a"/><rect x="{gx0 - 40}" y="{gy - 10}" width="{f_(gw)}" height="10" fill="#3a3a3a"/>')
    o.append(f'<rect x="{x + w - 110}" y="{gy - 330}" width="80" height="44" rx="6" fill="#2e5a8a" stroke="{INK}" stroke-width="4"/>'
             f'<rect x="{x + w - 98}" y="{gy - 318}" width="56" height="8" fill="#f2e6c8"/>')   # bien so nha (khong ghi so that)
    o.append(f'<rect x="-900" y="{GY - 40}" width="2880" height="70" fill="#a8a294" stroke="{INK}" stroke-width="5"/>'
             f'<rect x="-900" y="{GY + 30}" width="2880" height="900" fill="#5a5c60" stroke="{INK}" stroke-width="5"/>')
    o.append(moto(1000, GY + 8, '#3a3a3a', -1))
    return ''.join(o)


def living_room(t, night=False):
    wall = '#cdbf9e' if not night else '#6a6252'
    o = [f'<rect x="-900" y="-500" width="2880" height="2900" fill="{wall}"/>']
    for k in range(-10, 20): o.append(f'<path d="M{k * 90},420 L{k * 90},{GY - 40}" stroke="#bfae8a" stroke-width="3" opacity=".6"/>')
    o.append(f'<rect x="-900" y="{GY - 40}" width="2880" height="1000" fill="#9a7a52" stroke="{INK}" stroke-width="6"/>')
    for k in range(-8, 18): o.append(f'<path d="M{k * 120},{GY - 40} L{k * 120 - 200},{GY + 400}" stroke="#86683f" stroke-width="3"/>')
    # ban tho tren cao + anh gia dinh + dong ho
    o.append(f'<rect x="380" y="560" width="320" height="26" fill="#7a2a1e" stroke="{INK}" stroke-width="5"/>'
             f'<rect x="500" y="500" width="80" height="60" fill="#c8962e" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M430,560 l0,-34 M650,560 l0,-34" stroke="#c4281f" stroke-width="8"/>')
    fl = .5 + .5 * math.sin(t * 9)
    o.append(f'<circle cx="430" cy="522" r="{f_(5 + 2 * fl)}" fill="#ffb84a"/><circle cx="650" cy="522" r="{f_(5 + 2 * (1 - fl))}" fill="#ffb84a"/>')
    o.append(f'<rect x="120" y="640" width="170" height="130" fill="#e8dcc0" stroke="{INK}" stroke-width="6"/><rect x="138" y="656" width="134" height="98" fill="#9aa8b0"/>'
             f'<circle cx="180" cy="700" r="16" fill="#d6a272"/><circle cx="228" cy="700" r="16" fill="#d6a272"/><rect x="160" y="716" width="90" height="38" fill="#5a6a7a"/>')
    a = t * 6.28 / 60
    o.append(f'<circle cx="880" cy="690" r="56" fill="#f4efe0" stroke="{INK}" stroke-width="6"/><path d="M880,690 l0,-36 M880,690 l{f_(30 * math.sin(a))},{f_(-30 * math.cos(a))}" stroke="{INK}" stroke-width="5"/>')
    # quat tran quay
    ang = t * 260
    o.append(f'<path d="M540,420 L540,470" stroke="{INK}" stroke-width="6"/><g transform="translate(540 476) scale(1 .25) rotate({f_(ang)})">'
             + ''.join(f'<rect x="-8" y="0" width="16" height="140" rx="8" fill="#8a6a46" stroke="{INK}" stroke-width="5" transform="rotate({k * 120})"/>' for k in range(3)) + '</g>')
    # sofa go + ban nuoc + am chen + tu tivi
    o.append(f'<rect x="90" y="{GY - 200}" width="420" height="40" rx="10" fill="#7a4a2a" stroke="{INK}" stroke-width="6"/>'
             f'<rect x="90" y="{GY - 300}" width="420" height="110" rx="14" fill="#8a5a34" stroke="{INK}" stroke-width="6"/>'
             f'<rect x="100" y="{GY - 160}" width="20" height="120" fill="#6a3e22" stroke="{INK}" stroke-width="4"/><rect x="480" y="{GY - 160}" width="20" height="120" fill="#6a3e22" stroke="{INK}" stroke-width="4"/>')
    o.append(f'<rect x="560" y="{GY - 150}" width="260" height="22" fill="#6a3e22" stroke="{INK}" stroke-width="5"/><rect x="580" y="{GY - 128}" width="16" height="88" fill="#6a3e22"/><rect x="784" y="{GY - 128}" width="16" height="88" fill="#6a3e22"/>'
             f'<ellipse cx="650" cy="{GY - 172}" rx="30" ry="24" fill="#e8e2d2" stroke="{INK}" stroke-width="4"/><rect x="700" y="{GY - 176}" width="22" height="22" rx="4" fill="#e8e2d2" stroke="{INK}" stroke-width="3"/><rect x="734" y="{GY - 176}" width="22" height="22" rx="4" fill="#e8e2d2" stroke="{INK}" stroke-width="3"/>')
    for k in range(3):   # hoi nuoc che bay
        yy = GY - 200 - ((t * 30 + k * 20) % 60)
        o.append(f'<path d="M{650 + 6 * math.sin(t * 3 + k)},{f_(yy)} q8,-10 0,-20" stroke="#fff" stroke-width="3" fill="none" opacity="{f_(.5 - k * .12)}"/>')
    o.append(f'<rect x="880" y="{GY - 230}" width="300" height="190" fill="#6a4a2e" stroke="{INK}" stroke-width="6"/><rect x="920" y="{GY - 330}" width="200" height="110" fill="#222" stroke="{INK}" stroke-width="6"/>')
    # chan cau thang o mep phai (dan sang canh cau thang)
    for k in range(5): o.append(f'<rect x="{1180 + k * 50}" y="{GY - 40 - (k + 1) * 46}" width="120" height="46" fill="#b0906a" stroke="{INK}" stroke-width="4"/>')
    if night: o.append(f'<rect x="-900" y="-500" width="2880" height="2900" fill="#0a0e1a" opacity=".35"/>')
    return ''.join(o)


def staircase(t):
    o = [f'<rect x="-900" y="-500" width="2880" height="2900" fill="#c8b894"/>']
    o.append(f'<rect x="-900" y="{GY - 40}" width="2880" height="1000" fill="#9a7a52" stroke="{INK}" stroke-width="6"/>')
    # bac cau thang tu trai duoi len phai tren
    for k in range(12):
        x = 60 + k * 70; y = GY - 40 - (k + 1) * 52
        o.append(f'<rect x="{x}" y="{y}" width="{1100 - x}" height="52" fill="#b8946a" stroke="{INK}" stroke-width="4"/>')
    o.append(f'<path d="M60,{GY - 200} L900,{GY - 40 - 12 * 52 - 160}" stroke="#5a3a22" stroke-width="16" stroke-linecap="round"/>')
    for k in range(12):
        x = 90 + k * 70; y = GY - 40 - (k + 1) * 52
        o.append(f'<path d="M{x},{y} L{x},{f_(y - 150)}" stroke="#5a3a22" stroke-width="7"/>')
    o.append(f'<rect x="900" y="{GY - 40 - 12 * 52 - 300}" width="220" height="300" fill="#3a2a1e" stroke="{INK}" stroke-width="6"/>')   # cua tang 2 toi
    o.append(f'<rect x="200" y="560" width="160" height="200" fill="#e6dcc4" stroke="{INK}" stroke-width="6"/><path d="M280,560 L280,760 M200,660 L360,660" stroke="{INK}" stroke-width="4"/>')
    ln = .08 + .04 * math.sin(t * 2)
    o.append(f'<path d="M200,560 L-200,{GY} L520,{GY} L360,560 Z" fill="#fff6d8" opacity="{f_(ln)}"/>')
    return ''.join(o)


def upstairs(t):
    o = [f'<rect x="-900" y="-500" width="2880" height="2900" fill="#b8a88a"/>']
    o.append(f'<rect x="-900" y="{GY - 40}" width="2880" height="1000" fill="#8a6a46" stroke="{INK}" stroke-width="6"/>')
    o.append(f'<rect x="60" y="{GY - 520}" width="300" height="480" fill="#7a5232" stroke="{INK}" stroke-width="6"/><path d="M210,{GY - 520} L210,{GY - 40}" stroke="{INK}" stroke-width="5"/>'
             f'<circle cx="190" cy="{GY - 290}" r="8" fill="#d8a93a"/><circle cx="230" cy="{GY - 290}" r="8" fill="#d8a93a"/>')   # tu quan ao
    o.append(f'<rect x="420" y="{GY - 200}" width="420" height="80" fill="#e8e2d2" stroke="{INK}" stroke-width="6"/><rect x="420" y="{GY - 260}" width="40" height="220" fill="#6a4a2e" stroke="{INK}" stroke-width="5"/>'
             f'<rect x="470" y="{GY - 230}" width="120" height="40" rx="14" fill="#f4efe6" stroke="{INK}" stroke-width="4"/>')   # giuong
    o.append(f'<rect x="900" y="640" width="200" height="220" fill="#2a3458" stroke="{INK}" stroke-width="6"/><path d="M1000,640 L1000,860" stroke="{INK}" stroke-width="5"/>')
    sw = 10 * math.sin(t * .7)
    o.append(f'<path d="M880,620 Q{f_(930 + sw)},760 900,880 L940,880 Q{f_(950 + sw)},760 930,620 Z" fill="#7a3a2a" stroke="{INK}" stroke-width="4"/>')
    o.append(f'<rect x="-900" y="-500" width="2880" height="2900" fill="#0a0e1a" opacity=".18"/>')
    return ''.join(o)


def install(B):
    B.BG.update({'pho_ngay': lambda t: street(t), 'pho_chieu': lambda t: street(t, 'chieu'), 'pho_dem': lambda t: street(t, 'dem'),
                 'phong_khach': lambda t: living_room(t), 'phong_khach_dem': lambda t: living_room(t, True),
                 'cau_thang': staircase, 'tang2': upstairs})
    B._HOUSE = house_front
