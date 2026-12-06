"""Boi canh CHI TIET cho CCK cck3 (29/11/2026, chu che 'hinh minh hoa qua so sai'):
phong nha 1998, phong cap cuu, quan an via he dem, phong lam viec cong an, phong giam dinh, cong trai giam.
Toa do the gioi; mat san GY - 40 = 1210, chan nhan vat ~1290. Ve rong x -900..1980 de may quay khong lo mep.
"""
import math, random

GY = 1250
INK = '#111'
FONT = 'Be Vietnam Pro, Inter'
FL = GY - 40


def f_(v): return f'{v:.1f}'
def R(k): return random.Random(k)


def wall(col, band=None, band_h=260):
    o = [f'<rect x="-900" y="-500" width="2880" height="2900" fill="{col}"/>']
    if band: o.append(f'<rect x="-900" y="{FL - band_h}" width="2880" height="{band_h}" fill="{band}"/><path d="M-900,{FL - band_h} L1980,{FL - band_h}" stroke="{INK}" stroke-width="4" opacity=".5"/>')
    return ''.join(o)


def tiles(col='#8c9294', line='#6e7476', step=120):
    o = [f'<rect x="-900" y="{FL}" width="2880" height="1300" fill="{col}" stroke="{INK}" stroke-width="5"/>']
    for k in range(-10, 26): o.append(f'<path d="M{k * step},{FL} L{k * step * 1.9 - 540 * .9},{FL + 900}" stroke="{line}" stroke-width="3"/>')
    for j, yy in enumerate((FL + 60, FL + 150, FL + 280, FL + 460)): o.append(f'<path d="M-900,{yy} L1980,{yy}" stroke="{line}" stroke-width="3"/>')
    return ''.join(o)


def tube_light(x, y, w=260):
    return (f'<rect x="{x - w / 2}" y="{y}" width="{w}" height="22" rx="6" fill="#e8f0ec" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M{x - w / 2 + 20},{y - 30} L{x - w / 2 + 20},{y} M{x + w / 2 - 20},{y - 30} L{x + w / 2 - 20},{y}" stroke="{INK}" stroke-width="3"/>')


def clock(x, y, t, r=46, hh=11.5):
    a = (hh % 12) / 12 * 6.283; m = (t * .2) % 6.283
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#f2efe4" stroke="{INK}" stroke-width="5"/>'
            + ''.join(f'<path d="M{f_(x + (r - 6) * math.sin(k * .5236))},{f_(y - (r - 6) * math.cos(k * .5236))} L{f_(x + (r - 12) * math.sin(k * .5236))},{f_(y - (r - 12) * math.cos(k * .5236))}" stroke="{INK}" stroke-width="3"/>' for k in range(12))
            + f'<path d="M{x},{y} l{f_(r * .5 * math.sin(a))},{f_(-r * .5 * math.cos(a))} M{x},{y} l{f_(r * .75 * math.sin(m))},{f_(-r * .75 * math.cos(m))}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>')


def window(x, y, w, h, night=True, bars=True):
    sky = '#22304a' if night else '#a8c4d4'
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{sky}" stroke="{INK}" stroke-width="6"/>']
    r = R(x)
    for k in range(4):   # nha doi dien
        bx = x + 10 + k * w / 4; bh = r.uniform(.35, .7) * h
        o.append(f'<rect x="{f_(bx)}" y="{f_(y + h - bh)}" width="{f_(w / 4 - 8)}" height="{f_(bh)}" fill="#1a2234" />')
        if night and r.random() < .7: o.append(f'<rect x="{f_(bx + 10)}" y="{f_(y + h - bh + 16)}" width="16" height="14" fill="#ffd98a" opacity=".8"/>')
    if bars:
        for k in range(1, 6): o.append(f'<path d="M{x + k * w / 6},{y} L{x + k * w / 6},{y + h}" stroke="#3a3a3a" stroke-width="6"/>')
    o.append(f'<rect x="{x - 12}" y="{y + h}" width="{w + 24}" height="16" fill="#9a9488" stroke="{INK}" stroke-width="4"/>')
    return ''.join(o)


# ---------------- 1. PHONG NHA (Long Khanh 1997-98) ----------------
def dentist(t, night=False):
    o = [wall('#b9c7c2', '#e6ece8', 300)]
    for k in range(-8, 18):   # gach men chan tuong
        for j in range(4): o.append(f'<rect x="{k * 75 + (j % 2) * 37}" y="{FL - 300 + j * 75}" width="75" height="75" fill="none" stroke="#c8d2ce" stroke-width="2"/>')
    o.append(window(-300, 520, 300, 300, night))
    o.append(f'<rect x="80" y="450" width="200" height="150" fill="#f4ecd6" stroke="{INK}" stroke-width="5"/><rect x="96" y="466" width="168" height="118" fill="none" stroke="#c8962e" stroke-width="4"/>'
             f'<text x="180" y="515" font-family="Georgia, serif" font-weight="700" font-size="26" fill="#3a2a1a" text-anchor="middle">DIPLOM</text>'
             f'<path d="M120,545 L240,545 M130,565 L230,565" stroke="#8a7a6a" stroke-width="3"/><circle cx="235" cy="575" r="12" fill="#c4281f"/>')   # "bang hoc o Duc"
    o.append(f'<rect x="330" y="440" width="190" height="230" fill="#1e2a30" stroke="{INK}" stroke-width="6"/><rect x="345" y="455" width="160" height="200" fill="#c9e2ea"/>')   # den doc phim X-quang
    for k in range(4): o.append(f'<path d="M{365 + k * 36},{520} q8,-30 16,0 q0,40 -8,60 q-8,-20 -8,-60 Z" fill="#f6fbfc" stroke="#7a9aa4" stroke-width="2"/>')
    o.append(f'<rect x="560" y="300" width="360" height="100" rx="10" fill="#fff" stroke="{INK}" stroke-width="6"/>'
             f'<text x="740" y="372" font-family="{FONT}" font-weight="900" font-size="54" fill="#2e6ab0" text-anchor="middle">NHA KHOA</text>')
    # tu dung cu kinh
    o.append(f'<rect x="1080" y="560" width="300" height="{FL - 560}" fill="#d8dcd6" stroke="{INK}" stroke-width="6"/><rect x="1100" y="580" width="260" height="260" fill="#cfe6ec" stroke="{INK}" stroke-width="4"/>')
    for r_ in range(3):
        for c_ in range(5):
            o.append(f'<rect x="{1112 + c_ * 50}" y="{600 + r_ * 84}" width="30" height="54" rx="6" fill="{["#c8a24a", "#e8e2d2", "#7aa0b0", "#b84a3a", "#e8e2d2"][(r_ + c_) % 5]}" stroke="{INK}" stroke-width="3"/>')
    o.append(f'<path d="M1100,710 L1360,710 M1100,794 L1360,794" stroke="{INK}" stroke-width="3"/>')
    o.append(tiles('#c6ccc8', '#aab0ac'))
    # GHE NHA (ngả), chan de, khay dung cu, den chieu
    cx = 760
    o.append(f'<path d="M{cx - 40},{FL + 40} L{cx + 40},{FL + 40} L{cx + 20},{FL - 120} L{cx - 20},{FL - 120} Z" fill="#8a8e90" stroke="{INK}" stroke-width="5"/>'
             f'<path d="M{cx - 200},{FL - 150} Q{cx - 60},{FL - 200} {cx + 120},{FL - 170} L{cx + 260},{FL - 330} L{cx + 300},{FL - 300} L{cx + 150},{FL - 120} Q{cx - 60},{FL - 110} {cx - 210},{FL - 110} Z" fill="#3a7a8a" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
             f'<ellipse cx="{cx + 290}" cy="{FL - 340}" rx="40" ry="26" fill="#3a7a8a" stroke="{INK}" stroke-width="5"/>')
    o.append(f'<path d="M{cx - 260},{FL + 40} L{cx - 260},{FL - 520} L{cx - 20},{FL - 600}" fill="none" stroke="#6a6e70" stroke-width="12" stroke-linecap="round"/>'
             f'<ellipse cx="{cx + 10}" cy="{FL - 590}" rx="70" ry="38" fill="#e8ecee" stroke="{INK}" stroke-width="6"/><ellipse cx="{cx + 10}" cy="{FL - 578}" rx="48" ry="18" fill="#fff8d0"/>')
    o.append(f'<path d="M{cx - 330},{FL - 260} L{cx - 160},{FL - 260}" stroke="#6a6e70" stroke-width="10"/><rect x="{cx - 340}" y="{FL - 286}" width="180" height="26" fill="#d8dcd6" stroke="{INK}" stroke-width="4"/>'
             + ''.join(f'<path d="M{cx - 320 + k * 26},{FL - 286} l6,-34" stroke="#8a8e90" stroke-width="5" stroke-linecap="round"/>' for k in range(6)))
    o.append(f'<ellipse cx="{cx + 230}" cy="{FL - 150}" rx="40" ry="16" fill="#e8ecee" stroke="{INK}" stroke-width="4"/><rect x="{cx + 222}" y="{FL - 140}" width="16" height="180" fill="#8a8e90" stroke="{INK}" stroke-width="3"/>')   # bo nhổ
    # lavabo + guong
    o.append(f'<rect x="-250" y="{FL - 260}" width="200" height="40" fill="#f2f2ee" stroke="{INK}" stroke-width="5"/><rect x="-220" y="{FL - 470}" width="140" height="180" rx="8" fill="#9ab0b8" stroke="{INK}" stroke-width="5"/>')
    return ''.join(o)


# ---------------- 2. PHONG CAP CUU ----------------
def er(t, night=True):
    o = [wall('#c8d8cc', '#9ab8a6', 300)]
    for x in (40, 640, 1240): o.append(tube_light(x, 300))
    # cua cap cuu 2 canh + bien do
    o.append(f'<rect x="440" y="560" width="360" height="{FL - 560}" fill="#d8e4dc" stroke="{INK}" stroke-width="6"/><path d="M620,560 L620,{FL}" stroke="{INK}" stroke-width="5"/>'
             f'<rect x="470" y="620" width="120" height="90" fill="#9ab4c4" stroke="{INK}" stroke-width="4"/><rect x="650" y="620" width="120" height="90" fill="#9ab4c4" stroke="{INK}" stroke-width="4"/>'
             f'<rect x="460" y="460" width="320" height="76" rx="8" fill="#b3241c" stroke="{INK}" stroke-width="5"/>'
             f'<text x="620" y="514" font-family="{FONT}" font-weight="900" font-size="44" fill="#fff" text-anchor="middle">CẤP CỨU</text>')
    gl = .55 + .45 * (.5 + .5 * math.sin(t * 2.4))
    o.append(f'<circle cx="800" cy="470" r="16" fill="#ff5a4a" opacity="{f_(gl)}"/>')
    o.append(clock(980, 470, t, hh=10.5))
    # quay tiep nhan (trai)
    o.append(f'<rect x="-420" y="760" width="560" height="{FL - 760}" fill="#b8a888" stroke="{INK}" stroke-width="6"/><rect x="-440" y="740" width="600" height="30" fill="#8a7a5a" stroke="{INK}" stroke-width="5"/>'
             f'<rect x="-380" y="520" width="480" height="200" fill="#d8e8f0" fill-opacity=".5" stroke="{INK}" stroke-width="5"/>'
             f'<rect x="-300" y="470" width="320" height="56" fill="#f4ecd6" stroke="{INK}" stroke-width="4"/><text x="-140" y="510" font-family="{FONT}" font-weight="900" font-size="32" fill="#2a2a2a" text-anchor="middle">TIẾP NHẬN</text>')
    for k in range(4): o.append(f'<rect x="{-360 + k * 90}" y="{726 - k % 2 * 4}" width="70" height="14" fill="#f2efe4" stroke="{INK}" stroke-width="2"/>')   # chong so
    # ghe cho
    for k in range(4):
        x = 880 + k * 110
        o.append(f'<rect x="{x}" y="{FL - 150}" width="96" height="20" fill="#3a6a8a" stroke="{INK}" stroke-width="4"/><rect x="{x}" y="{FL - 230}" width="96" height="70" fill="#3a6a8a" stroke="{INK}" stroke-width="4"/>'
                 f'<path d="M{x + 10},{FL - 130} L{x + 10},{FL} M{x + 86},{FL - 130} L{x + 86},{FL}" stroke="{INK}" stroke-width="5"/>')
    o.append(tiles('#a6b2ac', '#8c9892'))
    # bang ca + cot truyen dich
    bx = 1420
    o.append(f'<rect x="{bx}" y="{FL - 140}" width="360" height="34" fill="#e8ecee" stroke="{INK}" stroke-width="5"/><rect x="{bx + 10}" y="{FL - 170}" width="340" height="30" rx="10" fill="#f6f6f2" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M{bx + 30},{FL - 106} L{bx + 30},{FL + 20} M{bx + 330},{FL - 106} L{bx + 330},{FL + 20}" stroke="{INK}" stroke-width="7"/><circle cx="{bx + 30}" cy="{FL + 30}" r="12" fill="#333"/><circle cx="{bx + 330}" cy="{FL + 30}" r="12" fill="#333"/>')
    o.append(f'<path d="M{bx - 60},{FL + 30} L{bx - 60},{FL - 560} M{bx - 100},{FL - 560} L{bx - 20},{FL - 560}" stroke="#7a7e80" stroke-width="8"/>'
             f'<rect x="{bx - 84}" y="{FL - 550}" width="46" height="80" rx="10" fill="#d8eef4" fill-opacity=".8" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M{bx - 61},{FL - 470} Q{bx - 40},{FL - 300} {bx + 20},{FL - 170}" stroke="#a8c8d0" stroke-width="3" fill="none"/>')
    if night: o.append(f'<rect x="-900" y="-500" width="2880" height="2900" fill="#0a0e1a" opacity=".22"/>')
    return ''.join(o)


# ---------------- 3. QUAN AN VIA HE (toi) ----------------
def street_food(t):
    o = ['<rect x="-900" y="-500" width="2880" height="2900" fill="#1c2436"/>']
    r = R(7)
    for k in range(-4, 12):   # day nha ong toi
        x = k * 230; h = r.uniform(620, 900)
        o.append(f'<rect x="{x}" y="{FL - h}" width="226" height="{h}" fill="{["#3a3e4a", "#44404a", "#38424a"][k % 3]}" stroke="{INK}" stroke-width="5"/>')
        for j in range(int(h // 170)):
            on = r.random() < .55
            o.append(f'<rect x="{x + 50}" y="{FL - h + 40 + j * 170}" width="126" height="80" fill="{"#e8c070" if on else "#2a3040"}" stroke="{INK}" stroke-width="4"/>')
    # day bong den treo
    o.append(f'<path d="M-400,560 Q540,660 1500,560" stroke="#222" stroke-width="3" fill="none"/>')
    for k in range(12):
        x = -360 + k * 160; y = 560 + 100 * math.sin(math.pi * (x + 400) / 1900) * .95
        o.append(f'<circle cx="{f_(x)}" cy="{f_(y + 16)}" r="11" fill="#ffd27a"/><circle cx="{f_(x)}" cy="{f_(y + 16)}" r="26" fill="#ffd27a" opacity=".18"/>')
    # xe day / tu kinh hu tieu
    o.append(f'<rect x="-120" y="{FL - 420}" width="380" height="260" fill="#d8e4e8" fill-opacity=".55" stroke="{INK}" stroke-width="6"/><rect x="-140" y="{FL - 160}" width="420" height="160" fill="#2e6ab0" stroke="{INK}" stroke-width="6"/>'
             f'<text x="70" y="{FL - 370}" font-family="{FONT}" font-weight="900" font-size="40" fill="#b3241c" text-anchor="middle">HỦ TIẾU</text>'
             f'<ellipse cx="0" cy="{FL - 200}" rx="70" ry="22" fill="#9a9488" stroke="{INK}" stroke-width="4"/><rect x="-70" y="{FL - 300}" width="140" height="100" fill="#8a8e90" stroke="{INK}" stroke-width="5"/>')
    for k in range(3):
        yy = FL - 310 - ((t * 40 + k * 30) % 110)
        o.append(f'<path d="M{f_(-20 + k * 20 + 8 * math.sin(t * 2 + k))},{f_(yy)} q12,-16 0,-32" stroke="#fff" stroke-width="5" fill="none" opacity="{f_(.45 - k * .1)}"/>')
    o.append(f'<rect x="-900" y="{FL}" width="2880" height="1300" fill="#3a3a3e" stroke="{INK}" stroke-width="5"/>')
    for k in range(-6, 20): o.append(f'<path d="M{k * 160},{FL} L{k * 300 - 900},{FL + 900}" stroke="#2e2e32" stroke-width="3"/>')
    # ban + ghe nhua
    for bx, col in ((620, '#2e6ab0'), (1180, '#b3241c')):
        o.append(f'<rect x="{bx - 150}" y="{FL - 150}" width="300" height="20" fill="#e8e2d2" stroke="{INK}" stroke-width="5"/>'
                 f'<path d="M{bx - 130},{FL - 130} L{bx - 150},{FL + 30} M{bx + 130},{FL - 130} L{bx + 150},{FL + 30}" stroke="#7a7a7a" stroke-width="8"/>'
                 f'<ellipse cx="{bx - 60}" cy="{FL - 158}" rx="42" ry="14" fill="#f4f0e4" stroke="{INK}" stroke-width="4"/><ellipse cx="{bx + 60}" cy="{FL - 158}" rx="42" ry="14" fill="#f4f0e4" stroke="{INK}" stroke-width="4"/>'
                 f'<rect x="{bx - 10}" y="{FL - 196}" width="20" height="40" fill="#c4281f" stroke="{INK}" stroke-width="3"/>')
        for sx in (-230, 210):
            o.append(f'<rect x="{bx + sx}" y="{FL - 60}" width="70" height="16" fill="{col}" stroke="{INK}" stroke-width="4"/><path d="M{bx + sx + 6},{FL - 44} L{bx + sx},{FL + 30} M{bx + sx + 64},{FL - 44} L{bx + sx + 70},{FL + 30}" stroke="{col}" stroke-width="8"/>')
    return ''.join(o)


# ---------------- 4. PHONG LAM VIEC CONG AN ----------------
def office(t, night=True):
    o = [wall('#b8b098', '#8a8064', 220)]
    # ban do cac tinh phia Nam voi ghim + day do
    o.append(f'<rect x="40" y="380" width="520" height="420" fill="#e8dcb8" stroke="{INK}" stroke-width="6"/>'
             f'<path d="M120,430 C220,420 300,470 360,520 C430,580 480,640 500,720 L470,770 C380,760 300,720 230,700 C170,650 110,560 120,430 Z" fill="#c8d4a8" stroke="#6a7a4a" stroke-width="4"/>'
             f'<path d="M260,470 L240,700 M150,560 L470,640" stroke="#9a8a6a" stroke-width="2" stroke-dasharray="8 6"/>')
    pins = [(210, 560), (330, 520), (300, 640), (400, 690)]
    for a in range(len(pins)):
        for b in range(a + 1, len(pins)):
            o.append(f'<path d="M{pins[a][0]},{pins[a][1]} L{pins[b][0]},{pins[b][1]}" stroke="#c4281f" stroke-width="3" opacity=".8"/>')
    for x, y in pins: o.append(f'<circle cx="{x}" cy="{y}" r="11" fill="#c4281f" stroke="{INK}" stroke-width="3"/>')
    # bang ghim giay to
    o.append(f'<rect x="640" y="400" width="380" height="300" fill="#8a6a46" stroke="{INK}" stroke-width="6"/>')
    r = R(3)
    for k in range(6):
        x = 660 + (k % 3) * 118 + r.uniform(-6, 6); y = 420 + (k // 3) * 138 + r.uniform(-6, 6)
        o.append(f'<rect x="{f_(x)}" y="{f_(y)}" width="98" height="118" fill="#f2ecdc" stroke="{INK}" stroke-width="3" transform="rotate({f_(r.uniform(-5, 5))} {f_(x + 49)} {f_(y + 59)})"/>'
                 f'<path d="M{f_(x + 14)},{f_(y + 30)} l70,0 M{f_(x + 14)},{f_(y + 52)} l56,0 M{f_(x + 14)},{f_(y + 74)} l64,0" stroke="#8a8070" stroke-width="3"/><circle cx="{f_(x + 49)}" cy="{f_(y + 6)}" r="6" fill="#c8a24a"/>')
    o.append(window(1120, 420, 300, 280, night, bars=False))
    for k in range(8): o.append(f'<path d="M1120,{434 + k * 34} L1420,{434 + k * 34}" stroke="#c8c0a8" stroke-width="10" opacity=".85"/>')   # rem la sach
    o.append(tiles('#7a6a52', '#665844', 150))
    # ban lam viec + chong ho so + may danh chu + den ban
    o.append(f'<rect x="420" y="{FL - 220}" width="760" height="40" fill="#6a4a2e" stroke="{INK}" stroke-width="6"/><rect x="440" y="{FL - 180}" width="240" height="{180}" fill="#5a3e26" stroke="{INK}" stroke-width="5"/>'
             f'<path d="M1150,{FL - 180} L1150,{FL + 20}" stroke="{INK}" stroke-width="10"/>')
    for k in range(5): o.append(f'<rect x="{470 - k * 2}" y="{FL - 262 - k * 22}" width="200" height="22" fill="{["#c8a24a", "#e8dcb8", "#b8c4a8", "#e8dcb8", "#c8a24a"][k]}" stroke="{INK}" stroke-width="3"/>')
    o.append(f'<rect x="760" y="{FL - 300}" width="200" height="80" rx="10" fill="#3a3e44" stroke="{INK}" stroke-width="5"/><rect x="790" y="{FL - 350}" width="140" height="60" fill="#f6f2e6" stroke="{INK}" stroke-width="3"/>'
             + ''.join(f'<circle cx="{786 + k * 22}" cy="{FL - 250}" r="7" fill="#d8d8d0"/>' for k in range(8)))
    o.append(f'<path d="M1060,{FL - 220} L1060,{FL - 340} L1010,{FL - 400}" stroke="#2a3a2a" stroke-width="8" fill="none"/><path d="M960,{FL - 400} L1060,{FL - 420} L1050,{FL - 370} Z" fill="#2e5a3a" stroke="{INK}" stroke-width="4"/>')
    # tu ho so
    o.append(f'<rect x="-320" y="560" width="280" height="{FL - 560}" fill="#6a7a6a" stroke="{INK}" stroke-width="6"/>'
             + ''.join(f'<rect x="-300" y="{580 + k * 150}" width="240" height="130" fill="#7a8a7a" stroke="{INK}" stroke-width="4"/><rect x="-210" y="{630 + k * 150}" width="60" height="14" rx="6" fill="#c8c0a8"/>' for k in range(4)))
    return ''.join(o)


# ---------------- 5. PHONG GIAM DINH ----------------
def lab(t):
    o = [wall('#d6dcd8', '#eef2f0', 360)]
    for k in range(-8, 18):
        for j in range(5): o.append(f'<rect x="{k * 72 + (j % 2) * 36}" y="{FL - 360 + j * 72}" width="72" height="72" fill="none" stroke="#c4ccc8" stroke-width="2"/>')
    o.append(tube_light(300, 300)); o.append(tube_light(900, 300))
    # tu hut khi doc
    o.append(f'<rect x="-360" y="380" width="420" height="{FL - 380}" fill="#c8ccc8" stroke="{INK}" stroke-width="6"/><rect x="-330" y="420" width="360" height="300" fill="#b8d8e4" fill-opacity=".6" stroke="{INK}" stroke-width="5"/>'
             f'<rect x="-330" y="720" width="360" height="40" fill="#8a8e90" stroke="{INK}" stroke-width="4"/>')
    # ke chai lo
    o.append(f'<path d="M140,520 L1000,520 M140,660 L1000,660" stroke="#7a6a52" stroke-width="12"/>')
    r = R(11)
    for row, y in enumerate((520, 660)):
        x = 160
        while x < 980:
            h = r.uniform(50, 100); w = r.uniform(34, 56); col = r.choice(['#8a5a2a', '#e8e2d2', '#5a7a8a', '#c8a24a', '#3a5a3a'])
            o.append(f'<rect x="{f_(x)}" y="{f_(y - h)}" width="{f_(w)}" height="{f_(h)}" rx="6" fill="{col}" stroke="{INK}" stroke-width="3"/><rect x="{f_(x + 6)}" y="{f_(y - h * .6)}" width="{f_(w - 12)}" height="14" fill="#f6f2e6"/>')
            x += w + r.uniform(10, 26)
    o.append(tiles('#c0c6c2', '#a8aeaa'))
    # ban thi nghiem + kinh hien vi + gia ong nghiem + binh tam giac
    o.append(f'<rect x="200" y="{FL - 260}" width="1100" height="40" fill="#2a3a3e" stroke="{INK}" stroke-width="6"/><rect x="220" y="{FL - 220}" width="1060" height="220" fill="#d8dcd6" stroke="{INK}" stroke-width="5"/>'
             + ''.join(f'<path d="M{220 + k * 212},{FL - 220} L{220 + k * 212},{FL}" stroke="{INK}" stroke-width="4"/>' for k in range(1, 5)))
    o.append(f'<path d="M980,{FL - 262} L1060,{FL - 262} L1040,{FL - 300} L1030,{FL - 420} L1070,{FL - 470} L1050,{FL - 490} L1000,{FL - 430} L1010,{FL - 300} Z" fill="#3a3e44" stroke="{INK}" stroke-width="5"/>'
             f'<rect x="1046" y="{FL - 520}" width="26" height="60" fill="#3a3e44" stroke="{INK}" stroke-width="4" transform="rotate(-25 1059 {FL - 490})"/>')
    o.append(f'<rect x="740" y="{FL - 300}" width="180" height="40" fill="#6a4a2e" stroke="{INK}" stroke-width="4"/>'
             + ''.join(f'<rect x="{752 + k * 32}" y="{FL - 380}" width="18" height="100" rx="9" fill="#e8f4f8" stroke="{INK}" stroke-width="3"/><rect x="{752 + k * 32}" y="{FL - 330}" width="18" height="50" rx="9" fill="{["#c4281f", "#e8c23a", "#3a7a8a", "#e8c23a", "#8a5a9a"][k]}"/>' for k in range(5)))
    o.append(f'<path d="M560,{FL - 262} L620,{FL - 262} L600,{FL - 330} L600,{FL - 380} L580,{FL - 380} L580,{FL - 330} Z" fill="#e8f4f8" stroke="{INK}" stroke-width="4"/><path d="M566,{FL - 280} L614,{FL - 280}" stroke="#e8c23a" stroke-width="16"/>')
    return ''.join(o)


# ---------------- 6. CONG TRAI GIAM (dem) ----------------
def prison_gate(t):
    o = ['<rect x="-900" y="-500" width="2880" height="2900" fill="#141a28"/>']
    r = R(21)
    for k in range(40): o.append(f'<circle cx="{f_(r.uniform(-900, 1980))}" cy="{f_(r.uniform(-300, 400))}" r="{f_(r.uniform(1, 2.6))}" fill="#e8ecf4" opacity="{f_(r.uniform(.3, .8))}"/>')
    # tuong cao + day thep gai
    o.append(f'<rect x="-900" y="520" width="2880" height="{FL - 520}" fill="#6e6c66" stroke="{INK}" stroke-width="6"/>')
    for rr in range(9):
        for c in range(-8, 20): o.append(f'<rect x="{c * 150 + (rr % 2) * 75}" y="{540 + rr * 76}" width="150" height="76" fill="none" stroke="#5c5a54" stroke-width="3"/>')
    o.append(f'<path d="M-900,500 L1980,500" stroke="#3a3a3a" stroke-width="5"/>')
    for k in range(-30, 70):
        x = k * 40; o.append(f'<path d="M{x},500 l12,-18 l12,18 l12,-18" stroke="#4a4a4a" stroke-width="3" fill="none"/>')
    for x in range(-900, 1980, 300): o.append(f'<path d="M{x},520 L{x},420 L{x + 40},400" stroke="#3a3a3a" stroke-width="7" fill="none"/>')
    # cong sat lon (mo he)
    gx, gw = 300, 480
    o.append(f'<rect x="{gx - 40}" y="560" width="{gw + 80}" height="{FL - 560}" fill="#3a3a38" stroke="{INK}" stroke-width="6"/>'
             f'<rect x="{gx}" y="610" width="{gw}" height="{FL - 610}" fill="#0c0f16"/>')
    op = .5 + .5 * math.sin(min(1.0, t / 4) * 1.5708)
    for side in (0, 1):
        x0 = gx + side * gw / 2; w = gw / 2 * (1 - .55 * op) if side == 0 else gw / 2 * (1 - .55 * op)
        xx = x0 if side == 0 else gx + gw - w
        o.append(f'<rect x="{f_(xx)}" y="610" width="{f_(w)}" height="{FL - 610}" fill="#2e3a44" stroke="{INK}" stroke-width="5"/>'
                 + ''.join(f'<path d="M{f_(xx + k * w / 6)},610 L{f_(xx + k * w / 6)},{FL}" stroke="#1a2228" stroke-width="7"/>' for k in range(1, 6)))
    o.append(f'<rect x="{gx + 40}" y="520" width="{gw - 80}" height="64" fill="#e8e2d2" stroke="{INK}" stroke-width="5"/>'
             f'<text x="{gx + gw / 2}" y="565" font-family="{FONT}" font-weight="900" font-size="38" fill="#7a1f1a" text-anchor="middle">TRẠI TẠM GIAM</text>')
    # chot gac + den
    o.append(f'<rect x="980" y="{FL - 320}" width="200" height="320" fill="#5a6a5a" stroke="{INK}" stroke-width="6"/><path d="M960,{FL - 320} L1080,{FL - 400} L1200,{FL - 320} Z" fill="#3a4a3a" stroke="{INK}" stroke-width="5"/>'
             f'<rect x="1010" y="{FL - 270}" width="140" height="90" fill="#ffd98a" stroke="{INK}" stroke-width="4"/>')
    o.append(f'<path d="M-200,{FL} L-200,640 L-120,620" stroke="#2a2a2a" stroke-width="10" fill="none"/><ellipse cx="-110" cy="628" rx="34" ry="14" fill="#ffe8a8"/>')
    o.append(f'<rect x="-900" y="{FL}" width="2880" height="1300" fill="#2a2c30" stroke="{INK}" stroke-width="5"/><path d="M-900,{FL + 120} L1980,{FL + 120}" stroke="#d8d2c0" stroke-width="6" stroke-dasharray="60 50"/>')
    return ''.join(o)


# ---------------- 7. PHONG XU AN ----------------
def court(t):
    o = [wall('#a88a62', '#7a5a3a', 340)]
    for k in range(-10, 22): o.append(f'<path d="M{k * 110},380 L{k * 110},{FL - 340}" stroke="#967650" stroke-width="5"/>')
    # bang chu tren cao + rem do
    o.append(f'<rect x="200" y="330" width="680" height="90" fill="#8a1e16" stroke="{INK}" stroke-width="6"/>'
             f'<text x="540" y="392" font-family="{FONT}" font-weight="900" font-size="46" fill="#f0c95a" text-anchor="middle">PHIÊN TÒA HÌNH SỰ</text>')
    for x in (-260, 1180): o.append(f'<path d="M{x},300 Q{x + 80},700 {x + 20},{FL - 340} L{x + 160},{FL - 340} Q{x + 120},700 {x + 160},300 Z" fill="#8a1e16" stroke="{INK}" stroke-width="5"/>')
    # ban hoi dong xet xu (cao, phia sau)
    o.append(f'<rect x="60" y="{FL - 420}" width="960" height="120" fill="#7a2418" stroke="{INK}" stroke-width="6"/><rect x="40" y="{FL - 440}" width="1000" height="26" fill="#5a3a22" stroke="{INK}" stroke-width="5"/>')
    for x in (300, 540, 780): o.append(f'<rect x="{x - 50}" y="{FL - 560}" width="100" height="130" rx="14" fill="#3a2a22" stroke="{INK}" stroke-width="5"/>')   # ghe tua cao
    o.append(tiles('#6e5238', '#5c442e', 160))
    # vanh mong ngua (rao go thap) o giua tien canh + hang ghe du khan
    o.append(f'<path d="M380,{FL + 10} L380,{FL - 120} L700,{FL - 120} L700,{FL + 10}" fill="none" stroke="#5a3a22" stroke-width="18"/>'
             + ''.join(f'<path d="M{400 + k * 36},{FL - 120} L{400 + k * 36},{FL}" stroke="#5a3a22" stroke-width="8"/>' for k in range(9)))
    for k in range(3):
        o.append(f'<rect x="{-500 + k * 140}" y="{FL - 140}" width="120" height="24" fill="#6a4a2e" stroke="{INK}" stroke-width="4"/><rect x="{1080 + k * 140}" y="{FL - 140}" width="120" height="24" fill="#6a4a2e" stroke="{INK}" stroke-width="4"/>')
    return ''.join(o)


# ---------------- 8. PHONG HOI CUNG ----------------
def interrogation(t):
    o = [wall('#5a6064', '#464c50', 280)]
    o.append(f'<rect x="720" y="420" width="420" height="260" fill="#1a2028" stroke="{INK}" stroke-width="8"/><rect x="740" y="440" width="380" height="220" fill="#2a3440" opacity=".8"/>')   # kinh mot chieu
    o.append(clock(300, 470, t, hh=3.0))
    o.append(tiles('#4a4e50', '#3e4244', 140))
    o.append(f'<rect x="200" y="{FL - 200}" width="680" height="34" fill="#6a6e70" stroke="{INK}" stroke-width="6"/>'
             f'<path d="M230,{FL - 166} L230,{FL + 20} M850,{FL - 166} L850,{FL + 20}" stroke="{INK}" stroke-width="10"/>'
             f'<rect x="420" y="{FL - 236}" width="160" height="36" fill="#e8dcb8" stroke="{INK}" stroke-width="3"/><rect x="600" y="{FL - 230}" width="90" height="28" fill="#c8a24a" stroke="{INK}" stroke-width="3"/>')
    o.append(f'<path d="M540,-200 L540,{FL - 560}" stroke="#222" stroke-width="4"/>')
    return ''.join(o)


# ---------------- 9. SHOP QUAN AO ----------------
def clothing_shop(t):
    o = [wall('#c8b494', '#a8946e', 220)]
    o.append(f'<rect x="200" y="330" width="680" height="90" fill="#3a6a8a" stroke="{INK}" stroke-width="6"/><text x="540" y="392" font-family="{FONT}" font-weight="900" font-size="44" fill="#f4ecd6" text-anchor="middle">SHOP QUẦN ÁO</text>')
    o.append(f'<path d="M-200,520 L1300,520" stroke="#5a5a5a" stroke-width="8"/>')
    r = R(5)
    for k in range(14):
        x = -160 + k * 100; col = r.choice(['#b8402e', '#2e6a8a', '#c8962e', '#3a7a4a', '#8a5a9a', '#e8e2d2'])
        o.append(f'<path d="M{x},520 l0,24" stroke="#5a5a5a" stroke-width="3"/><path d="M{x - 40},560 L{x - 16},544 L{x + 16},544 L{x + 40},560 L{x + 30},584 L{x + 22},580 L{x + 22},700 L{x - 22},700 L{x - 22},580 L{x - 30},584 Z" fill="{col}" stroke="{INK}" stroke-width="3"/>')
    o.append(tiles('#b8a888', '#a29270'))
    o.append(f'<rect x="740" y="{FL - 220}" width="420" height="220" fill="#7a5a3a" stroke="{INK}" stroke-width="6"/><rect x="720" y="{FL - 240}" width="460" height="28" fill="#5a3e26" stroke="{INK}" stroke-width="5"/>'
             f'<rect x="1000" y="{FL - 300}" width="110" height="60" fill="#2a2a2a" stroke="{INK}" stroke-width="4"/>')
    for k in range(3): o.append(f'<rect x="{780 + k * 70}" y="{FL - 262 - k * 6}" width="60" height="22" fill="{["#b8402e", "#2e6a8a", "#c8962e"][k]}" stroke="{INK}" stroke-width="3"/>')
    return ''.join(o)



# ---------------- 10. NHA DEM (mat tien + cong + CUA LACH ben hong, den duong) – CCK Hung Yen 30/11 ----------------
def rain(t, n=70, op=.22, seed=3, x0=-900, x1=1980, y0=-300, y1=1300):
    r = R(seed); o = []
    for k in range(n):
        x = r.uniform(x0, x1); sp = r.uniform(900, 1400); y = y0 + ((r.uniform(0, 1600) + t * sp) % (y1 - y0))
        o.append(f'<path d="M{f_(x)},{f_(y)} l-10,46" stroke="#b8c8dc" stroke-width="2.5" opacity="{f_(op)}"/>')
    return ''.join(o)


def house_night(t):
    import canh_vn as CV
    o = ['<rect x="-900" y="-500" width="2880" height="2900" fill="#121a28"/>']
    o.append(CV.tube_house(-620, 380, 760, '#4a4e58', 31, t, night=True, sign=False))
    o.append(CV.tube_house(1180, 420, 700, '#44505a', 32, t, night=True, sign=False))
    # nha chinh 2 tang (toi, cua so tat)
    x, w, h = -200, 1300, 860; y0 = FL - h
    o.append(f'<rect x="{x}" y="{y0}" width="{w}" height="{h}" fill="#7a7866" stroke="{INK}" stroke-width="6"/>'
             f'<rect x="{x - 12}" y="{y0 - 18}" width="{w + 24}" height="22" fill="#3e3e38" stroke="{INK}" stroke-width="4"/>')
    for k in range(3):
        o.append(f'<rect x="{x + 120 + k * 380}" y="{y0 + 90}" width="220" height="170" fill="#1c2430" stroke="{INK}" stroke-width="5"/><path d="M{x + 230 + k * 380},{y0 + 90} l0,170" stroke="{INK}" stroke-width="4"/>')
    o.append(f'<rect x="{x - 10}" y="{y0 + 330}" width="{w + 20}" height="20" fill="#7a7a72" stroke="{INK}" stroke-width="4"/>')
    # tuong rao + cong sat dong
    o.append(f'<rect x="-900" y="{FL - 330}" width="1560" height="330" fill="#958e7e" stroke="{INK}" stroke-width="6"/>')
    for k in range(-6, 6): o.append(f'<path d="M{k * 130},{FL - 330} l0,330" stroke="#6a6458" stroke-width="3"/>')
    o.append(f'<rect x="-900" y="{FL - 350}" width="1560" height="24" fill="#8a8478" stroke="{INK}" stroke-width="4"/>')
    gx0, gx1 = 80, 520
    o.append(f'<rect x="{gx0}" y="{FL - 380}" width="{gx1 - gx0}" height="380" fill="#20262e" stroke="{INK}" stroke-width="6"/>')
    for k in range(1, 12): o.append(f'<path d="M{gx0 + k * 40},{FL - 380} l0,380" stroke="#3a4048" stroke-width="7"/>')
    o.append(f'<path d="M{gx0},{FL - 300} L{gx1},{FL - 300} M{gx0},{FL - 80} L{gx1},{FL - 80}" stroke="#3a4048" stroke-width="10"/>')
    # loi di ben hong + CUA LACH he mo (anh den vang hat ra)
    o.append(f'<rect x="660" y="{FL - 520}" width="440" height="520" fill="#2a2a26" stroke="{INK}" stroke-width="5"/>')
    dx = 760
    o.append(f'<rect x="{dx}" y="{FL - 420}" width="170" height="420" fill="#ffd98a" opacity=".75"/>'
             f'<path d="M{dx},{FL - 420} L{dx + 70},{FL - 400} L{dx + 70},{FL + 10} L{dx},{FL}" fill="#5a3e26" stroke="{INK}" stroke-width="5"/>'
             f'<rect x="{dx - 8}" y="{FL - 428}" width="186" height="428" fill="none" stroke="{INK}" stroke-width="6"/>'
             f'<path d="M{dx + 170},{FL} L{dx + 420},{FL + 260} L{dx + 40},{FL + 260} L{dx},{FL} Z" fill="#ffd98a" opacity=".12"/>')
    o.append(f'<rect x="1100" y="{FL - 330}" width="500" height="330" fill="#7a7468" stroke="{INK}" stroke-width="6"/>')
    # cot den duong (nguon sang duy nhat)
    o.append(f'<path d="M560,{FL + 40} L560,560 Q560,520 620,510 L700,510" stroke="#2a2a2a" stroke-width="14" fill="none"/>'
             f'<path d="M670,502 L740,502 L730,526 L680,526 Z" fill="#3a3a3a" stroke="{INK}" stroke-width="4"/><ellipse cx="705" cy="528" rx="28" ry="10" fill="#ffe8a8"/>'
             f'<path d="M680,528 L300,{FL} L1120,{FL} L730,528 Z" fill="#ffe8a8" opacity=".10"/>')
    # duong uot phan chieu
    o.append(f'<rect x="-900" y="{FL}" width="2880" height="1300" fill="#24282e" stroke="{INK}" stroke-width="5"/>')
    for k in range(10): o.append(f'<path d="M{-160 + k * 6},{FL + 40 + k * 26} l{60 - k * 4},0" stroke="#ffe8a8" stroke-width="5" opacity="{f_(.25 - k * .02)}"/>')
    o.append(rain(t))
    return ''.join(o)


# ---------------- 11. PHONG NGU DEM (khong ve nguoi) ----------------
def bedroom_night(t, tro=False):
    wallc = '#66707c' if not tro else '#74746a'
    o = [wall(wallc)]
    for k in range(-10, 22): o.append(f'<path d="M{k * 96},300 L{k * 96},{FL}" stroke="#454b55" stroke-width="3" opacity=".6"/>')
    # cua so mua
    wx, wy, ww, wh = 60, 420, 360, 330
    o.append(f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" fill="#1a2232" stroke="{INK}" stroke-width="7"/><path d="M{wx + ww / 2},{wy} l0,{wh} M{wx},{wy + wh / 2} l{ww},0" stroke="{INK}" stroke-width="5"/>')
    r = R(9)
    for k in range(16):
        x = wx + r.uniform(10, ww - 10); y = wy + ((r.uniform(0, wh) + t * r.uniform(40, 90)) % (wh - 20))
        o.append(f'<path d="M{f_(x)},{f_(y)} q3,10 0,22" stroke="#9ab0c8" stroke-width="3" fill="none" opacity=".6"/>')
    o.append(f'<path d="M{wx - 30},{wy - 20} Q{wx + 40},{wy + 200} {wx - 10},{wy + wh + 60} L{wx - 60},{wy + wh + 60} L{wx - 60},{wy - 20} Z" fill="#6a4a5a" stroke="{INK}" stroke-width="4"/>')
    o.append(f'<rect x="-900" y="{FL}" width="2880" height="1300" fill="{"#5a4632" if not tro else "#6a6a62"}" stroke="{INK}" stroke-width="6"/>')
    for k in range(-8, 20): o.append(f'<path d="M{k * 130},{FL} L{k * 130 - 260},{FL + 600}" stroke="#4a3a2a" stroke-width="3" opacity=".6"/>')
    if not tro:
        # giuong go + man + chan nhau (khong nguoi)
        bx = 480
        o.append(f'<rect x="{bx}" y="{FL - 320}" width="40" height="320" fill="#5a3a22" stroke="{INK}" stroke-width="5"/><rect x="{bx + 640}" y="{FL - 260}" width="36" height="260" fill="#5a3a22" stroke="{INK}" stroke-width="5"/>'
                 f'<rect x="{bx + 20}" y="{FL - 180}" width="660" height="70" fill="#6a4a2e" stroke="{INK}" stroke-width="5"/>'
                 f'<rect x="{bx + 30}" y="{FL - 210}" width="640" height="36" rx="8" fill="#d8d2c4" stroke="{INK}" stroke-width="4"/>'
                 f'<rect x="{bx + 50}" y="{FL - 250}" width="150" height="48" rx="18" fill="#f2ece0" stroke="{INK}" stroke-width="4"/>'
                 f'<path d="M{bx + 240},{FL - 206} Q{bx + 360},{FL - 270} {bx + 470},{FL - 214} Q{bx + 560},{FL - 250} {bx + 660},{FL - 206} L{bx + 680},{FL - 150} L{bx + 240},{FL - 160} Z" fill="#6a7aa0" stroke="{INK}" stroke-width="4"/>')
        o.append(f'<path d="M{bx + 10},{FL - 560} L{bx + 690},{FL - 560}" stroke="#8a8a80" stroke-width="5"/>'
                 f'<path d="M{bx + 20},{FL - 560} Q{bx + 60},{FL - 380} {bx + 30},{FL - 220} M{bx + 680},{FL - 560} Q{bx + 640},{FL - 380} {bx + 670},{FL - 220}" stroke="#dcdcd4" stroke-width="4" fill="none" opacity=".55"/>'
                 f'<rect x="{bx + 20}" y="{FL - 560}" width="660" height="340" fill="#e8e8e0" opacity=".08"/>')
        # ban dau giuong + DIEN THOAI SAC (man hinh sang)
        tx = 1240
        o.append(f'<rect x="{tx}" y="{FL - 200}" width="200" height="200" fill="#6a4a2e" stroke="{INK}" stroke-width="5"/><rect x="{tx - 10}" y="{FL - 214}" width="220" height="20" fill="#5a3e26" stroke="{INK}" stroke-width="4"/>'
                 f'<rect x="{tx + 20}" y="{FL - 120}" width="160" height="12" rx="6" fill="#c8a24a"/>')
        gl = .6 + .4 * (.5 + .5 * math.sin(t * 1.3))
        o.append(f'<rect x="{tx + 70}" y="{FL - 236}" width="56" height="24" rx="5" fill="#111" stroke="{INK}" stroke-width="3"/><rect x="{tx + 75}" y="{FL - 233}" width="46" height="17" rx="3" fill="#9ad0ff" opacity="{f_(gl)}"/>'
                 f'<circle cx="{tx + 98}" cy="{FL - 226}" r="60" fill="#9ad0ff" opacity="{f_(.12 * gl)}"/>'
                 f'<path d="M{tx + 70},{FL - 226} Q{tx + 10},{FL - 260} {tx - 10},{FL - 330} L{tx - 10},{FL - 420}" stroke="#ddd" stroke-width="4" fill="none"/><rect x="{tx - 30}" y="{FL - 450}" width="40" height="34" fill="#e8e2d2" stroke="{INK}" stroke-width="3"/>')
        # tu quan ao
        o.append(f'<rect x="-460" y="{FL - 620}" width="300" height="620" fill="#5a3e26" stroke="{INK}" stroke-width="6"/><path d="M-310,{FL - 620} l0,620" stroke="{INK}" stroke-width="5"/>')
    else:
        # phong tro: dem tren san, quat cay, tu nhua, dien thoai sac sat goi
        o.append(f'<rect x="420" y="{FL - 80}" width="620" height="80" rx="10" fill="#c8b48a" stroke="{INK}" stroke-width="5"/><rect x="450" y="{FL - 120}" width="140" height="44" rx="16" fill="#e8e2d2" stroke="{INK}" stroke-width="4"/>'
                 f'<path d="M640,{FL - 78} Q760,{FL - 130} 880,{FL - 84} Q960,{FL - 110} 1030,{FL - 80}" fill="#7a8a6a" stroke="{INK}" stroke-width="4"/>')
        gl = .6 + .4 * (.5 + .5 * math.sin(t * 1.3))
        o.append(f'<rect x="300" y="{FL - 24}" width="60" height="22" rx="5" fill="#111"/><rect x="305" y="{FL - 21}" width="50" height="15" rx="3" fill="#9ad0ff" opacity="{f_(gl)}"/>'
                 f'<circle cx="330" cy="{FL - 14}" r="54" fill="#9ad0ff" opacity="{f_(.12 * gl)}"/><path d="M300,{FL - 14} Q220,{FL - 20} 200,{FL - 200} L200,{FL - 300}" stroke="#ddd" stroke-width="4" fill="none"/>')
        ang = t * 300
        o.append(f'<path d="M1200,{FL} L1200,{FL - 380}" stroke="#3a3a3a" stroke-width="10"/><circle cx="1200" cy="{FL - 420}" r="70" fill="none" stroke="#4a4a4a" stroke-width="6"/>'
                 f'<g transform="translate(1200 {FL - 420}) rotate({f_(ang)})">' + ''.join(f'<ellipse cx="0" cy="-34" rx="16" ry="32" fill="#5a8ab0" transform="rotate({k * 120})"/>' for k in range(3)) + '</g>')
        o.append(f'<rect x="-420" y="{FL - 520}" width="300" height="520" rx="10" fill="#4a7a9a" stroke="{INK}" stroke-width="6"/><path d="M-270,{FL - 520} l0,520" stroke="{INK}" stroke-width="4"/>')
    # cua phong he mo, vet sang hanh lang
    o.append(f'<rect x="1560" y="{FL - 600}" width="260" height="600" fill="#2a2620" stroke="{INK}" stroke-width="6"/>'
             f'<rect x="1570" y="{FL - 590}" width="60" height="590" fill="#ffd98a" opacity=".35"/>')
    return ''.join(o)


# ---------------- 12. HANH LANG KHOA SAN (dem) ----------------
def ward_night(t):
    o = [wall('#b8c8c0', '#88a898', 320)]
    o.append(tube_light(200, 300)); o.append(tube_light(1000, 300))

    for k, x in enumerate((-400, 200, 860, 1460)):
        o.append(f'<rect x="{x}" y="560" width="260" height="{FL - 560}" fill="#d8e0dc" stroke="{INK}" stroke-width="6"/><rect x="{x + 30}" y="600" width="90" height="110" fill="#7a9aaa" stroke="{INK}" stroke-width="4"/>'
                 f'<rect x="{x + 70}" y="520" width="120" height="34" fill="#2a4a6a" stroke="{INK}" stroke-width="3"/><text x="{x + 130}" y="546" font-family="{FONT}" font-weight="800" font-size="24" fill="#fff" text-anchor="middle">P.0{k + 1}</text>'
                 f'<circle cx="{x + 230}" cy="{FL - 280}" r="9" fill="#8a8a8a"/>')
    o.append(f'<rect x="216" y="560" width="70" height="{FL - 560}" fill="#ffd98a" opacity=".3"/>')   # P.02 he mo
    o.append(f'<rect x="480" y="600" width="360" height="90" rx="8" fill="#f4f2ea" stroke="{INK}" stroke-width="6"/>'
             f'<rect x="496" y="616" width="56" height="56" fill="#fff"/><path d="M524,620 l0,48 M500,644 l48,0" stroke="#c4281f" stroke-width="14"/>'
             f'<text x="700" y="664" font-family="{FONT}" font-weight="900" font-size="46" fill="#2a4a6a" text-anchor="middle">KHOA SẢN</text>')
    o.append(clock(660, 790, t, hh=2.0))
    o.append(tiles('#a6b2ac', '#8c9892'))
    # bang ghe cho + tui xach tren ghe
    for k in range(3):
        x = 560 + k * 100
        o.append(f'<rect x="{x}" y="{FL - 140}" width="90" height="20" fill="#3a6a8a" stroke="{INK}" stroke-width="4"/><rect x="{x}" y="{FL - 220}" width="90" height="70" fill="#3a6a8a" stroke="{INK}" stroke-width="4"/>'
                 f'<path d="M{x + 10},{FL - 120} L{x + 10},{FL} M{x + 80},{FL - 120} L{x + 80},{FL}" stroke="{INK}" stroke-width="5"/>')
    o.append(f'<rect x="-120" y="{FL - 200}" width="160" height="200" fill="#c8ccc8" stroke="{INK}" stroke-width="5"/><rect x="-100" y="{FL - 260}" width="120" height="70" fill="#e8f4f8" stroke="{INK}" stroke-width="4"/>')   # binh nuoc
    o.append(f'<rect x="-900" y="-500" width="2880" height="2900" fill="#0a0e1a" opacity=".28"/>')
    return ''.join(o)


# ---------------- 13. HANH LANG CHUNG CU CU (Q.5 Sai Gon, 2003) ----------------
def apartment_hall(t, night=False):
    """hanh lang chung cu cu: day cua sat xep + cua go can ho, lan can sat nhin ra troi, cau thang be tong ben phai,
    day phoi do, chau cay, dong ho nuoc, bang tin to dan pho. Ve rong -900..1980."""
    wc = '#c9b98a' if not night else '#6a6450'
    o = [wall(wc, '#a8986c' if not night else '#58523e', 200)]
    r = R(41)
    for k in range(40):   # vet loang tuong cu
        x = r.uniform(-900, 1980); y = r.uniform(300, FL - 260)
        o.append(f'<ellipse cx="{f_(x)}" cy="{f_(y)}" rx="{f_(r.uniform(30, 90))}" ry="{f_(r.uniform(12, 40))}" fill="#8a7a52" opacity=".12"/>')
    # tran + dam be tong + day dien chay doc
    o.append(f'<rect x="-900" y="180" width="2880" height="90" fill="#9a8c66" stroke="{INK}" stroke-width="6"/>'
             f'<path d="M-900,300 L1980,300" stroke="#2a2a2a" stroke-width="4"/><path d="M-900,316 L1980,316" stroke="#3a3a3a" stroke-width="3"/>')
    # day can ho: cua sat xep keo + cua go ben trong, so phong, bang ten
    for k, x in enumerate((-640, -100, 440, 980)):
        o.append(f'<rect x="{x}" y="{FL - 560}" width="300" height="560" fill="#5a3e26" stroke="{INK}" stroke-width="6"/>'
                 f'<rect x="{x + 20}" y="{FL - 540}" width="120" height="250" fill="#6a4a2e" stroke="{INK}" stroke-width="4"/><rect x="{x + 160}" y="{FL - 540}" width="120" height="250" fill="#6a4a2e" stroke="{INK}" stroke-width="4"/>'
                 f'<circle cx="{x + 270}" cy="{FL - 270}" r="9" fill="#c8a24a"/>')
        for j in range(9):   # cua sat xep phia ngoai
            o.append(f'<path d="M{x + 10 + j * 35},{FL - 570} L{x + 10 + j * 35},{FL}" stroke="#3a3e44" stroke-width="6"/>')
        o.append(f'<path d="M{x},{FL - 470} L{x + 300},{FL - 400} M{x},{FL - 400} L{x + 300},{FL - 470} M{x},{FL - 200} L{x + 300},{FL - 130} M{x},{FL - 130} L{x + 300},{FL - 200}" stroke="#3a3e44" stroke-width="4" opacity=".8"/>')
        o.append(f'<rect x="{x + 306}" y="{FL - 440}" width="64" height="40" fill="#e8e2d2" stroke="{INK}" stroke-width="4"/>'
                 f'<text x="{x + 338}" y="{FL - 410}" font-family="{FONT}" font-weight="800" font-size="28" fill="#2a2a2a" text-anchor="middle">{["A1", "A2", "A3", "A4"][k]}</text>')
        o.append(f'<rect x="{x + 300}" y="{FL - 90}" width="70" height="90" fill="#7a6a4a" stroke="{INK}" stroke-width="4"/><circle cx="{x + 335}" cy="{FL - 54}" r="18" fill="#c8ccc8" stroke="{INK}" stroke-width="3"/>')   # dong ho nuoc
    # chau cay + dep truoc cua
    for x in (-310, 770):
        o.append(f'<path d="M{x - 40},{FL} L{x - 30},{FL - 80} L{x + 30},{FL - 80} L{x + 40},{FL} Z" fill="#9a4a2a" stroke="{INK}" stroke-width="4"/>'
                 + ''.join(f'<path d="M{x},{FL - 80} Q{x + (j - 2) * 30},{FL - 180} {x + (j - 2) * 55 + 10 * math.sin(t + j)},{FL - 230}" stroke="#3a6a3a" stroke-width="10" fill="none" stroke-linecap="round"/>' for j in range(5)))
    o.append(f'<rect x="200" y="{FL - 16}" width="70" height="16" rx="6" fill="#c8402e"/><rect x="290" y="{FL - 16}" width="70" height="16" rx="6" fill="#2e5a8a"/>')
    # bang tin to dan pho
    o.append(f'<rect x="250" y="{FL - 520}" width="170" height="210" fill="#7a5a3a" stroke="{INK}" stroke-width="5"/><rect x="262" y="{FL - 508}" width="146" height="186" fill="#e8dcb8"/>'
             f'<text x="335" y="{FL - 478}" font-family="{FONT}" font-weight="900" font-size="20" fill="#7a1f1a" text-anchor="middle">TỔ DÂN PHỐ</text>'
             + _lines(272, FL - 455, 126, 6))
    # day phoi do tren cao + quan ao (dung nhe)
    o.append(f'<path d="M-900,360 Q540,420 1980,360" stroke="#5a5a5a" stroke-width="3" fill="none"/>')
    for k in range(9):
        x = -700 + k * 300; y = 360 + 60 * (1 - ((x - 540) / 1440) ** 2) - 0; sw = 6 * math.sin(t * 1.4 + k)
        col = r.choice(['#b8402e', '#2e6a8a', '#e8e2d2', '#c8962e', '#5a7a5a'])
        o.append(f'<g transform="rotate({f_(sw)} {x} {f_(y)})"><path d="M{x - 40},{f_(y + 6)} L{x + 40},{f_(y + 6)} L{x + 34},{f_(y + 110)} L{x - 34},{f_(y + 110)} Z" fill="{col}" stroke="{INK}" stroke-width="3"/></g>')
    # cau thang be tong len tang tren (mep phai)
    sx = 1330
    for k in range(9):
        o.append(f'<rect x="{sx + k * 44}" y="{FL - (k + 1) * 50}" width="400" height="50" fill="#a8a294" stroke="{INK}" stroke-width="4"/>')
    o.append(f'<path d="M{sx - 20},{FL - 120} L{sx + 400},{FL - 560}" stroke="#3a3e44" stroke-width="10"/>'
             + ''.join(f'<path d="M{sx + k * 46},{FL - 120 - k * 48} l0,90" stroke="#3a3e44" stroke-width="5"/>' for k in range(10)))
    # san gach bong
    o.append(tiles('#a89c84' if not night else '#5a5446', '#968a70' if not night else '#4a4438', 130))
    # lan can hanh lang phia truoc (nhin ra troi) – o tien canh duoi, thanh sat
    o.append(f'<rect x="-900" y="{FL + 330}" width="2880" height="20" fill="#3a3e44"/>')
    for k in range(-20, 44): o.append(f'<path d="M{k * 46},{FL + 330} L{k * 46},{FL + 600}" stroke="#3a3e44" stroke-width="6"/>')
    if night:
        o.append(f'<rect x="-900" y="-500" width="2880" height="2900" fill="#0a0e1a" opacity=".38"/>'
                 f'<rect x="440" y="{FL - 560}" width="300" height="560" fill="#ffd98a" opacity=".05"/>')
    return ''.join(o)


def _lines(x, y, w, n, gap=22, col='#4a4a4a'):
    return ''.join(f'<path d="M{x},{y + j * gap} l{w * (.6 + .4 * ((j * 37) % 10) / 10):.0f},0" stroke="{col}" stroke-width="3"/>' for j in range(n))


# ---------------- 14. CAN HO (phong khach + cua phong tam, khong ve nguoi) ----------------
def apartment_room(t, night=False):
    """phong khach can ho kha gia 2003: sofa da, tu kinh trung bay, ket sat goc phong, cua so rem, CUA PHONG TAM ben phai co bang phong toa vang.
    dem: tu kinh vo (manh kinh tren san), ban ghe xo lech. Dau chan mo + bien danh dau vat chung tren san (khong mau loang)."""
    wc = '#d6cbb0' if not night else '#7a7262'
    o = [wall(wc, '#b8a888' if not night else '#605848', 160)]
    for k in range(-10, 22): o.append(f'<path d="M{k * 80},280 L{k * 80},{FL - 160}" stroke="#c4b896" stroke-width="2" opacity=".5"/>')
    # cua so + rem
    o.append(window(-20, 380, 380, 300, night=night, bars=True))
    o.append(f'<path d="M-60,340 Q10,520 -40,720 L-90,720 L-90,340 Z M400,340 Q330,520 380,720 L430,720 L430,340 Z" fill="#7a3e3a" stroke="{INK}" stroke-width="4"/><path d="M-100,334 L440,334" stroke="#3a2a1a" stroke-width="8"/>')
    # dong ho treo tuong + tranh
    o.append(clock(560, 470, t, hh=8.5 if night else 9.0))
    o.append(f'<rect x="660" y="400" width="250" height="170" fill="#c8a24a" stroke="{INK}" stroke-width="6"/><rect x="676" y="416" width="218" height="138" fill="#5a7a6a"/>'
             f'<path d="M676,554 L740,480 L790,520 L840,460 L894,554 Z" fill="#3a5a4a"/>')
    # tu kinh trung bay (do su, binh)
    kx = 600
    o.append(f'<rect x="{kx}" y="{FL - 470}" width="330" height="470" fill="#5a3e26" stroke="{INK}" stroke-width="6"/>'
             f'<rect x="{kx + 20}" y="{FL - 450}" width="290" height="300" fill="#a8c8d4" fill-opacity="{.35 if not night else .15}" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M{kx + 20},{FL - 350} l290,0 M{kx + 20},{FL - 250} l290,0" stroke="#3a2a1a" stroke-width="5"/>')
    for j, (dx, dy, c) in enumerate(((40, -380, '#e8e2d2'), (120, -390, '#2e5a8a'), (210, -375, '#c8962e'), (60, -280, '#8a3a2a'), (170, -285, '#e8e2d2'))):
        o.append(f'<ellipse cx="{kx + dx + 20}" cy="{FL + dy}" rx="20" ry="30" fill="{c}" stroke="{INK}" stroke-width="3"/>')
    if night:   # kinh vo: duong nut + manh kinh tren san
        o.append(f'<path d="M{kx + 160},{FL - 300} l-70,-120 M{kx + 160},{FL - 300} l90,-110 M{kx + 160},{FL - 300} l-110,60 M{kx + 160},{FL - 300} l120,80 M{kx + 160},{FL - 300} l10,140" stroke="#e8f4f8" stroke-width="3" opacity=".8"/>')
        rr = R(77)
        for k in range(12):
            x = kx + rr.uniform(-80, 420); y = FL + rr.uniform(20, 140)
            o.append(f'<path d="M{f_(x)},{f_(y)} l{f_(rr.uniform(10, 30))},{f_(rr.uniform(-12, 6))} l{f_(rr.uniform(-6, 8))},{f_(rr.uniform(8, 18))} Z" fill="#cfe4ee" opacity=".7" stroke="#5a6a70" stroke-width="2"/>')
    # sofa da + ban kinh
    o.append(f'<rect x="-120" y="{FL - 250}" width="560" height="130" rx="24" fill="#5a2e22" stroke="{INK}" stroke-width="6"/>'
             f'<rect x="-140" y="{FL - 140}" width="600" height="80" rx="16" fill="#6a3a2a" stroke="{INK}" stroke-width="6"/>'
             f'<rect x="-120" y="{FL - 60}" width="24" height="60" fill="#2a1a12"/><rect x="416" y="{FL - 60}" width="24" height="60" fill="#2a1a12"/>')
    rot = -6 if night else 0
    o.append(f'<g transform="rotate({rot} 200 {FL + 60})"><rect x="40" y="{FL + 10}" width="330" height="20" fill="#bcd4dc" fill-opacity=".6" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M60,{FL + 30} l0,90 M350,{FL + 30} l0,90" stroke="{INK}" stroke-width="6"/></g>')
    # KET SAT goc phong
    sx = 1010
    o.append(f'<rect x="{sx}" y="{FL - 250}" width="190" height="250" rx="10" fill="#4a5660" stroke="{INK}" stroke-width="6"/><rect x="{sx + 18}" y="{FL - 232}" width="154" height="200" rx="6" fill="#5a6670" stroke="{INK}" stroke-width="4"/>'
             f'<circle cx="{sx + 80}" cy="{FL - 150}" r="34" fill="#c8c0ae" stroke="{INK}" stroke-width="4"/><rect x="{sx + 138}" y="{FL - 170}" width="14" height="60" rx="6" fill="#c8c0ae" stroke="{INK}" stroke-width="3"/>')
    rr = R(5)
    for k in range(7):
        a = rr.uniform(0, 6.28); r0 = rr.uniform(30, 44)
        o.append(f'<path d="M{f_(sx + 145 + r0 * math.cos(a))},{f_(FL - 140 + r0 * math.sin(a))} l{f_(18 * math.cos(a + .2))},{f_(18 * math.sin(a + .2))}" stroke="#dfe6ea" stroke-width="3" opacity=".8"/>')
    # CUA PHONG TAM (phai) he mo, anh den, BANG PHONG TOA vang cheo
    dx = 1250
    o.append(f'<rect x="{dx}" y="{FL - 560}" width="260" height="560" fill="#2a2e30" stroke="{INK}" stroke-width="6"/>'
             f'<rect x="{dx + 10}" y="{FL - 550}" width="60" height="550" fill="#cfe0e4" opacity=".25"/>'
             f'<path d="M{dx + 260},{FL - 560} L{dx + 330},{FL - 540} L{dx + 330},{FL + 14} L{dx + 260},{FL}" fill="#e8e2d2" stroke="{INK}" stroke-width="5"/>'
             f'<rect x="{dx + 60}" y="{FL - 620}" width="140" height="40" fill="#e8e2d2" stroke="{INK}" stroke-width="3"/><text x="{dx + 130}" y="{FL - 590}" font-family="{FONT}" font-weight="800" font-size="22" fill="#2a2a2a" text-anchor="middle">WC</text>')
    for k, (y0, y1) in enumerate(((FL - 430, FL - 330), (FL - 250, FL - 360))):
        o.append(f'<g transform="rotate({-8 + k * 14} {dx + 130} {(y0 + y1) / 2})"><rect x="{dx - 30}" y="{(y0 + y1) / 2 - 18}" width="320" height="36" fill="{"#ffd21f"}" stroke="{INK}" stroke-width="3"/>'
                 f'<text x="{dx + 130}" y="{(y0 + y1) / 2 + 10}" font-family="{FONT}" font-weight="900" font-size="24" fill="#111" text-anchor="middle" letter-spacing="2">PHONG TỎA</text></g>')
    # san gach + DAU CHAN mo (nau sam, rat nhat) + bien danh dau
    o.append(tiles('#c8bca0' if not night else '#6a6252', '#b2a68a' if not night else '#5a5244', 120))
    for k in range(5):
        x = 620 + k * 110; y = FL + 160 - k * 26 + (k % 2) * 30
        o.append(f'<g transform="rotate({-14 + k * 3} {x} {y})" opacity=".62"><ellipse cx="{x}" cy="{y}" rx="18" ry="34" fill="#4a2a1e"/><ellipse cx="{x}" cy="{y + 44}" rx="14" ry="16" fill="#4a2a1e"/></g>')
    for k, (x, y) in enumerate(((560, FL + 230), (870, FL + 150), (1180, FL + 90))):
        o.append(f'<path d="M{x - 26},{y + 20} L{x},{y - 30} L{x + 26},{y + 20} Z" fill="#ffd21f" stroke="{INK}" stroke-width="4"/><text x="{x}" y="{y + 14}" font-family="{FONT}" font-weight="900" font-size="26" fill="{INK}" text-anchor="middle">{k + 1}</text>')
    if night: o.append(f'<rect x="-900" y="-500" width="2880" height="2900" fill="#0a0e1a" opacity=".30"/>')
    return ''.join(o)


# ---------------- 15. BAI BIEN VUNG TAU (chieu muon) ----------------
def beach(t):
    o = ['<defs><linearGradient id="bbsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a6a8a"/><stop offset=".7" stop-color="#d8a07a"/><stop offset="1" stop-color="#e8c49a"/></linearGradient></defs>'
         '<rect x="-900" y="-500" width="2880" height="1400" fill="url(#bbsky)"/>']
    o.append('<circle cx="-160" cy="560" r="70" fill="#ffe0a8" opacity=".9"/>')
    # nui Nho xa + tuong Chua (bong mo)
    o.append(f'<path d="M-900,820 Q-500,600 -200,760 Q100,640 420,800 L420,900 L-900,900 Z" fill="#4a5a6a" opacity=".8"/>')
    # bien + song
    o.append(f'<rect x="-900" y="820" width="2880" height="260" fill="#3a5a7a"/>')
    for k in range(7):
        y = 850 + k * 34; ph = t * (0.6 + k * .1) + k
        d = f'M-900,{y}' + ''.join(f' q{60},{f_(-10 * math.sin(ph + j))} 120,0' for j in range(24))
        o.append(f'<path d="{d}" stroke="#cfe0ea" stroke-width="{3 + k * .4:.1f}" fill="none" opacity="{f_(.25 + k * .06)}"/>')
    o.append('<path d="M-160,830 L-120,1060 L-200,1060 Z" fill="#ffe0a8" opacity=".25"/>')   # vet nang tren mat bien
    # bo cat
    o.append(f'<path d="M-900,1070 Q540,1040 1980,1080 L1980,2400 L-900,2400 Z" fill="#d8c49a" stroke="{INK}" stroke-width="5"/>')
    r = R(13)
    for k in range(60): o.append(f'<circle cx="{f_(r.uniform(-900, 1980))}" cy="{f_(r.uniform(1100, 1500))}" r="{f_(r.uniform(2, 5))}" fill="#b8a47a" opacity=".6"/>')
    # hang dua
    for k, x in enumerate((-380, 260, 1600)):
        sw = 8 * math.sin(t * .8 + k)
        o.append(f'<path d="M{x},{FL + 40} Q{x + 40},{FL - 300} {x + 20 + sw},{FL - 620}" stroke="#5a4a32" stroke-width="22" fill="none"/>')
        for j in range(6):
            a = -2.6 + j * .55
            o.append(f'<path d="M{f_(x + 20 + sw)},{FL - 620} Q{f_(x + 20 + sw + 140 * math.cos(a))},{f_(FL - 690 + 80 * math.sin(a))} {f_(x + 20 + sw + 230 * math.cos(a))},{f_(FL - 560 + 120 * math.sin(a) + 60)}" stroke="#2e5a3a" stroke-width="18" fill="none" stroke-linecap="round"/>')
    # ghe bo + du
    o.append(f'<path d="M560,{FL - 30} L840,{FL - 30} L880,{FL + 40} M600,{FL - 30} L560,{FL + 40} M800,{FL - 30} L840,{FL + 40}" stroke="#3a3a3a" stroke-width="7" fill="none"/>'
             f'<rect x="560" y="{FL - 46}" width="280" height="20" fill="#2e6a8a" stroke="{INK}" stroke-width="3"/>'
             f'<path d="M700,{FL - 30} L700,{FL - 380}" stroke="#3a3a3a" stroke-width="7"/><path d="M500,{FL - 330} Q700,{FL - 470} 900,{FL - 330} Z" fill="#c4402e" stroke="{INK}" stroke-width="5"/>')
    # THUNG RAC cong cong (diem nhan)
    bx = 1250
    o.append(f'<rect x="{bx - 70}" y="{FL - 170}" width="140" height="190" rx="10" fill="#2e6a4a" stroke="{INK}" stroke-width="6"/>'
             f'<rect x="{bx - 80}" y="{FL - 186}" width="160" height="26" rx="6" fill="#245a3c" stroke="{INK}" stroke-width="5"/>'
             f'<text x="{bx}" y="{FL - 90}" font-family="{FONT}" font-weight="900" font-size="22" fill="#e8f0e4" text-anchor="middle">RÁC</text>'
             f'<path d="M{bx - 30},{FL - 186} q20,-40 60,-10" stroke="#5a5a5a" stroke-width="6" fill="#6a6a6a"/>')
    o.append(f'<rect x="-900" y="-500" width="2880" height="2900" fill="#1a1020" opacity=".12"/>')
    return ''.join(o)


# ---------------- 16. THAM MY VIEN (phong mo nho, Ha Noi 2013) – khong ve nguoi benh ----------------
def lead(x, y, s=1.0, col='#c8c2b4', bag=True, face=1):
    """xe tay ga kieu Lead dung chan chong: chia khoa cam o o, tui xach treo moc truoc (03/12 CCK Cat Tuong)."""
    g = [f'<g transform="translate({f_(x)} {f_(y)}) scale({f_(s * face)} {f_(s)})">']
    g.append(f'<ellipse cx="0" cy="44" rx="190" ry="16" fill="#000" opacity=".35"/>')
    g.append(f'<circle cx="-120" cy="10" r="38" fill="#1e1e1e" stroke="{INK}" stroke-width="6"/><circle cx="-120" cy="10" r="16" fill="#8a8a88"/>'
             f'<circle cx="125" cy="10" r="38" fill="#1e1e1e" stroke="{INK}" stroke-width="6"/><circle cx="125" cy="10" r="16" fill="#8a8a88"/>')
    g.append(f'<path d="M-175,-20 Q-170,-120 -60,-128 L40,-120 Q70,-60 60,-24 L-150,-20 Z" fill="{col}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'   # than sau
             f'<path d="M40,-24 L70,-200 Q90,-232 120,-226 L150,-40 Q150,-10 120,-12 L60,-12 Z" fill="{col}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'   # yem truoc
             f'<path d="M-150,-128 Q-60,-160 30,-134 L28,-118 Q-60,-140 -152,-112 Z" fill="#2a2a2a" stroke="{INK}" stroke-width="5"/>'   # yen
             f'<path d="M105,-226 L95,-300 M60,-300 L140,-292" stroke="#3a3a3a" stroke-width="12" stroke-linecap="round"/>'   # co lai + ghi dong
             f'<rect x="70" y="-326" width="60" height="30" rx="8" fill="#e8e6dc" stroke="{INK}" stroke-width="4"/>'   # den
             f'<path d="M-40,-20 L-10,30 M-10,30 L20,30" stroke="#3a3a3a" stroke-width="7"/>')   # chan chong
    # chia khoa: o khoa tren yem + moc chia + mac khoa lac nhe
    g.append(f'<circle cx="92" cy="-176" r="11" fill="#c8c4b8" stroke="{INK}" stroke-width="3"/><path d="M92,-176 l22,6" stroke="#d8c070" stroke-width="7" stroke-linecap="round"/>'
             f'<path d="M114,-170 q6,26 -6,44" stroke="#9a9a9a" stroke-width="3" fill="none"/><rect x="96" y="-130" width="22" height="30" rx="6" fill="#c4281f" stroke="{INK}" stroke-width="2"/>')
    if bag:   # tui xach treo moc
        g.append(f'<path d="M58,-150 q-4,40 10,58 M58,-150 q34,10 30,58" stroke="#3a2a1a" stroke-width="5" fill="none"/>'
                 f'<path d="M44,-96 L104,-96 L112,-30 L36,-30 Z" fill="#7a3a4a" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
                 f'<path d="M48,-80 L108,-80" stroke="#5a2a36" stroke-width="3"/><circle cx="74" cy="-70" r="5" fill="#d8b04a"/>')
    g.append('</g>')
    return ''.join(g)


def car(x, y, s=1.0, col='#3a3e46', face=1, lights=True):
    """o to con 4 cho nhin ngang (dem: den pha sang)."""
    g = [f'<g transform="translate({f_(x)} {f_(y)}) scale({f_(s * face)} {f_(s)})">', '<ellipse cx="0" cy="40" rx="320" ry="20" fill="#000" opacity=".4"/>']
    g.append(f'<path d="M-300,10 L-300,-70 Q-290,-100 -240,-104 L-150,-110 L-90,-190 Q-70,-204 -30,-204 L120,-204 Q160,-204 190,-160 L230,-110 L290,-100 Q320,-90 318,-50 L318,10 Z" fill="{col}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
             f'<path d="M-76,-176 L-30,-190 L40,-190 L40,-116 L-130,-114 Z" fill="#6a7e90" stroke="{INK}" stroke-width="5"/>'
             f'<path d="M58,-190 L120,-190 Q150,-188 176,-150 L206,-116 L58,-116 Z" fill="#6a7e90" stroke="{INK}" stroke-width="5"/>'
             f'<path d="M-280,-50 L300,-50" stroke="#20242a" stroke-width="4"/><rect x="-10" y="-90" width="30" height="8" rx="3" fill="#bbb"/><rect x="150" y="-90" width="30" height="8" rx="3" fill="#bbb"/>')
    g.append(f'<circle cx="-190" cy="14" r="46" fill="#1a1a1a" stroke="{INK}" stroke-width="6"/><circle cx="-190" cy="14" r="20" fill="#7a7a7a"/>'
             f'<circle cx="200" cy="14" r="46" fill="#1a1a1a" stroke="{INK}" stroke-width="6"/><circle cx="200" cy="14" r="20" fill="#7a7a7a"/>')
    if lights: g.append('<path d="M310,-70 L760,-150 L760,40 L310,-40 Z" fill="#fff2c0" opacity=".14"/><rect x="296" y="-80" width="24" height="26" rx="5" fill="#fff4cf"/><rect x="-306" y="-80" width="16" height="24" rx="4" fill="#d83a2a"/>')
    g.append('</g>')
    return ''.join(g)


def clinic(t, night=False):
    """phong mo nho cua tham my vien (khong giay phep): ban mo trong + khan phu, den mo tron, monitor, cot truyen dich, binh oxy,
    tu thuoc kinh, rem ngan, bien 'THAM MY' tren tuong. Dem: den mo tat, chi con monitor sang."""
    o = [wall('#cfc6c4' if not night else '#6e6866', '#e2dcda' if not night else '#5a5654', 280)]
    for k in range(-8, 18):
        for j in range(4): o.append(f'<rect x="{k * 75 + (j % 2) * 37}" y="{FL - 280 + j * 70}" width="75" height="70" fill="none" stroke="#bfb8b6" stroke-width="2" opacity=".6"/>')
    # bien ten tren tuong (lech trai, tranh vung den)
    o.append(f'<rect x="-330" y="640" width="420" height="96" rx="10" fill="#f6f0ee" stroke="{INK}" stroke-width="6"/>'
             f'<text x="-120" y="704" font-family="{FONT}" font-weight="900" font-size="50" fill="#a83a5a" text-anchor="middle" letter-spacing="3">THẨM MỸ</text>')
    # tu thuoc kinh (trai)
    o.append(f'<rect x="-420" y="{FL - 420}" width="330" height="420" fill="#e8e6e0" stroke="{INK}" stroke-width="6"/><rect x="-400" y="{FL - 400}" width="290" height="220" fill="#cfe2e8" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M-400,{FL - 290} l290,0" stroke="{INK}" stroke-width="3"/>')
    for r_ in range(2):
        for c_ in range(6):
            o.append(f'<rect x="{-390 + c_ * 46}" y="{FL - 380 + r_ * 110}" width="26" height="{54 + (c_ % 3) * 10}" rx="5" fill="{["#e8e2d2", "#c8a24a", "#7aa0b0", "#e8e2d2", "#b84a3a", "#9ab09a"][c_]}" stroke="{INK}" stroke-width="3"/>')
    # rem ngan (phai) treo ray
    o.append(f'<path d="M1200,380 L1700,380" stroke="#6a6e70" stroke-width="8"/>')
    for k in range(6):
        sw = 4 * math.sin(t * .8 + k)
        o.append(f'<path d="M{1210 + k * 80},{384} Q{f_(1240 + k * 80 + sw)},{(FL + 380) / 2} {1210 + k * 80 + sw:.0f},{FL - 30} L{1290 + k * 80 + sw:.0f},{FL - 30} Q{f_(1260 + k * 80 + sw)},{(FL + 380) / 2} {1290 + k * 80},384 Z" fill="{"#a8c4bc" if not night else "#5a6e68"}" stroke="{INK}" stroke-width="3"/>')
    o.append(tiles('#b8b4b0' if not night else '#5e5a58', '#a09c98' if not night else '#4e4a48', 120))
    # BAN MO trong + khan phu nhau
    bx = 560
    o.append(f'<path d="M{bx - 30},{FL + 50} L{bx + 30},{FL + 50} L{bx + 18},{FL - 130} L{bx - 18},{FL - 130} Z" fill="#8a8e90" stroke="{INK}" stroke-width="5"/>'
             f'<rect x="{bx - 120}" y="{FL + 40}" width="240" height="20" rx="8" fill="#6a6e70" stroke="{INK}" stroke-width="4"/>'
             f'<rect x="{bx - 330}" y="{FL - 170}" width="660" height="46" rx="12" fill="#9aa4a8" stroke="{INK}" stroke-width="6"/>'
             f'<path d="M{bx - 320},{FL - 168} Q{bx - 100},{FL - 190} {bx + 60},{FL - 172} Q{bx + 200},{FL - 186} {bx + 320},{FL - 166} L{bx + 300},{FL - 100} Q{bx + 100},{FL - 86} {bx - 300},{FL - 104} Z" fill="{"#7aa8b8" if not night else "#4a6a74"}" stroke="{INK}" stroke-width="4" opacity=".95"/>'
             f'<rect x="{bx - 320}" y="{FL - 196}" width="120" height="34" rx="14" fill="#e8ecee" stroke="{INK}" stroke-width="4"/>')
    # DEN MO tron tren cao
    on = 0 if night else 1
    o.append(f'<path d="M{bx},{-100} L{bx},{FL - 640} L{bx + 120},{FL - 600}" stroke="#6a6e70" stroke-width="12" fill="none"/>'
             f'<ellipse cx="{bx + 150}" cy="{FL - 590}" rx="120" ry="52" fill="#d8dcde" stroke="{INK}" stroke-width="6"/>'
             + ''.join(f'<circle cx="{bx + 150 + (k - 2) * 40}" cy="{FL - 580}" r="14" fill="{"#fffbe0" if on else "#5a5e60"}" stroke="{INK}" stroke-width="2"/>' for k in range(5)))
    # MONITOR tren xe day + duong song
    mx = 1010
    o.append(f'<rect x="{mx - 10}" y="{FL - 250}" width="20" height="250" fill="#6a6e70" stroke="{INK}" stroke-width="4"/><rect x="{mx - 90}" y="{FL - 40}" width="180" height="20" fill="#4a4e50" stroke="{INK}" stroke-width="3"/>'
             f'<rect x="{mx - 130}" y="{FL - 470}" width="260" height="210" rx="12" fill="#2a2e32" stroke="{INK}" stroke-width="6"/><rect x="{mx - 112}" y="{FL - 452}" width="224" height="150" fill="#0e1a16"/>')
    ph = (t * 90) % 224
    if night:   # dem: duong thang
        o.append(f'<path d="M{mx - 112},{FL - 378} l224,0" stroke="#3ad27a" stroke-width="3" opacity=".7"/>')
    else:
        d = f'M{mx - 112},{FL - 378}' + ''.join(f' l{14},{(-36 if (k % 4 == 1) else (24 if k % 4 == 2 else 0))}' for k in range(16))
        o.append(f'<path d="{d}" stroke="#3ad27a" stroke-width="3" fill="none"/><circle cx="{f_(mx - 112 + ph)}" cy="{FL - 378}" r="5" fill="#9affc0"/>')
    o.append(f'<rect x="{mx - 112}" y="{FL - 296}" width="70" height="22" fill="#3a3e42"/><rect x="{mx - 30}" y="{FL - 296}" width="70" height="22" fill="#3a3e42"/>')
    # cot truyen dich + binh oxy xanh
    o.append(f'<path d="M{bx - 420},{FL + 30} L{bx - 420},{FL - 560} M{bx - 460},{FL - 560} L{bx - 380},{FL - 560}" stroke="#7a7e80" stroke-width="8"/>'
             f'<rect x="{bx - 444}" y="{FL - 550}" width="46" height="80" rx="10" fill="#d8eef4" fill-opacity=".8" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M{bx - 421},{FL - 470} Q{bx - 400},{FL - 300} {bx - 300},{FL - 180}" stroke="#a8c8d0" stroke-width="3" fill="none"/>')
    o.append(f'<rect x="{1120}" y="{FL - 330}" width="70" height="330" rx="30" fill="#2e7a5a" stroke="{INK}" stroke-width="5"/><rect x="1140" y="{FL - 370}" width="30" height="46" fill="#9a9a9a" stroke="{INK}" stroke-width="4"/>')
    # khay dung cu (khong ve dao/hung khi ro: chi bong gac + lo)
    o.append(f'<rect x="{bx + 330}" y="{FL - 260}" width="170" height="16" fill="#c8ccce" stroke="{INK}" stroke-width="4"/><path d="M{bx + 415},{FL - 244} L{bx + 415},{FL + 30}" stroke="#7a7e80" stroke-width="7"/>'
             f'<rect x="{bx + 345}" y="{FL - 290}" width="40" height="30" rx="6" fill="#f4f4f0" stroke="{INK}" stroke-width="3"/><circle cx="{bx + 430}" cy="{FL - 274}" r="16" fill="#f6f6f2" stroke="{INK}" stroke-width="3"/>')
    if night: o.append(f'<rect x="-900" y="-500" width="2880" height="2900" fill="#0a0e1a" opacity=".34"/>')
    return ''.join(o)


def clinic_front(t):
    """mat tien tham my vien tren duong lon ban ngay: tang tret cua kinh, bien hieu hong, bac tam cap, xe may dung truoc."""
    import canh_vn as CV
    o = [CV.sky(), CV.clouds(t)]
    o.append(CV.tube_house(-560, 420, 640, '#c9b89a', 21, t))
    o.append(CV.tube_house(1060, 420, 600, '#b8c4b0', 22, t))
    x, w, h = 160, 780, 760; y0 = FL - h
    o.append(f'<rect x="{x}" y="{y0}" width="{w}" height="{h}" fill="#e8dcd8" stroke="{INK}" stroke-width="6"/>')
    for i in (1, 2):
        yy = FL - 260 - (i - 1) * 230
        o.append(f'<rect x="{x + 60}" y="{yy - 200}" width="{w - 120}" height="150" fill="#6a7a84" stroke="{INK}" stroke-width="5"/>'
                 f'<path d="M{x + w / 2},{yy - 200} L{x + w / 2},{yy - 50}" stroke="{INK}" stroke-width="5"/>')
    o.append(f'<rect x="{x - 20}" y="{FL - 330}" width="{w + 40}" height="90" fill="#c8507a" stroke="{INK}" stroke-width="6"/>'
             f'<text x="{x + w / 2}" y="{FL - 270}" font-family="{FONT}" font-weight="900" font-size="54" fill="#fff" text-anchor="middle" letter-spacing="4">THẨM MỸ VIỆN</text>'
             f'<rect x="{x + 30}" y="{FL - 220}" width="{w - 60}" height="220" fill="#a8c4cc" fill-opacity=".55" stroke="{INK}" stroke-width="6"/>'
             f'<path d="M{x + w / 2},{FL - 220} L{x + w / 2},{FL}" stroke="{INK}" stroke-width="5"/>'
             f'<rect x="{x + w - 110}" y="{FL - 390}" width="80" height="50" fill="#2e5a8a" stroke="{INK}" stroke-width="4"/><text x="{x + w - 70}" y="{FL - 354}" font-family="{FONT}" font-weight="900" font-size="30" fill="#fff" text-anchor="middle">45</text>')
    o.append(f'<rect x="-900" y="{FL}" width="2880" height="70" fill="#a8a294" stroke="{INK}" stroke-width="5"/>'
             f'<rect x="-900" y="{FL + 70}" width="2880" height="900" fill="#5a5c60" stroke="{INK}" stroke-width="5"/>')
    for k in range(-6, 16): o.append(f'<rect x="{k * 180}" y="{FL + 240}" width="90" height="10" fill="#e8e2c8" opacity=".7"/>')
    o.append(CV.moto(-120, FL + 48, '#2e5a8a') + CV.moto(1240, FL + 48, '#3a7a4a', -1))
    for k, (sp, yy, c) in enumerate([(240, FL + 170, '#c8962e'), (-190, FL + 330, '#b83a2a')]):
        o.append(CV.moto((k * 900 + t * sp) % 2600 - 800, yy, c, 1 if sp > 0 else -1))
    return ''.join(o)


def street_bike_night(t):
    """duong Co Linh dem: day nha thua, cot den duong NGAY GIUA khung, via he rong, chiec Lead dung chan chong, chia con cam, tui treo."""
    import canh_vn as CV
    o = [CV.sky('#141a2c', '#262c40')]
    cols = ['#8a7e6a', '#7a6a5a', '#6e7a6a', '#8a7a62']
    for k, (x, w, h) in enumerate([(-700, 260, 520), (-380, 240, 640), (1180, 260, 560), (1500, 240, 680)]):
        o.append(CV.tube_house(x, w, h, cols[k % 4], k + 30, t, True))
    o.append(CV.tree(-60, t, 1.0) + CV.tree(1080, t, .9))
    # cot den duong giua khung (nguon sang that)
    lx = 760
    o.append(f'<rect x="{lx - 10}" y="{FL - 720}" width="20" height="720" fill="#5a5e62" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M{lx},{FL - 710} Q{lx - 40},{FL - 760} {lx - 140},{FL - 740}" stroke="#5a5e62" stroke-width="12" fill="none"/>'
             f'<path d="M{lx - 190},{FL - 744} L{lx - 100},{FL - 744} L{lx - 120},{FL - 724} L{lx - 170},{FL - 724} Z" fill="#2a2e34" stroke="{INK}" stroke-width="4"/>'
             f'<ellipse cx="{lx - 145}" cy="{FL - 722}" rx="22" ry="8" fill="#ffe6a0"/>'
             f'<path d="M{lx - 168},{FL - 722} L{lx - 420},{FL + 80} L{lx + 130},{FL + 80} L{lx - 122},{FL - 722} Z" fill="#ffd98a" opacity=".10"/>')
    o.append(f'<rect x="-900" y="{FL}" width="2880" height="110" fill="#7a766c" stroke="{INK}" stroke-width="5"/>')
    for k in range(-10, 24): o.append(f'<path d="M{k * 110},{FL} L{k * 110 - 30},{FL + 110}" stroke="#66625a" stroke-width="3"/>')
    o.append(f'<rect x="-900" y="{FL + 110}" width="2880" height="900" fill="#25282e" stroke="{INK}" stroke-width="5"/>')
    for k in range(-6, 16): o.append(f'<rect x="{k * 200}" y="{FL + 300}" width="100" height="10" fill="#d8d2b8" opacity=".5"/>')
    # xe chay vut qua (den pha)
    x = (t * 520) % 3400 - 1100
    o.append(f'<g opacity=".8">{CV.moto(x, FL + 230, "#3a3a3a")}</g><path d="M{f_(x + 60)},{FL + 200} l300,-30 l0,70 Z" fill="#fff2c0" opacity=".12"/>')
    # CHIEC LEAD bo lai
    o.append(lead(560, FL + 40, 1.0))
    return ''.join(o)


def bridge_night(t):
    """giua cau lon qua song dem: mat cau (nhan vat dung), lan can sat phia sau, cot den cau cach deu, song toi phia duoi xa,
    den thanh pho bo kia; o to dung sat lan can, den pha sang."""
    o = ['<defs><linearGradient id="bnsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0c1020"/><stop offset="1" stop-color="#232a40"/></linearGradient></defs>'
         '<rect x="-900" y="-600" width="2880" height="1700" fill="url(#bnsky)"/>']
    r = R(91)
    for k in range(40): o.append(f'<circle cx="{f_(r.uniform(-900, 1980))}" cy="{f_(r.uniform(-300, 500))}" r="{f_(r.uniform(1, 2.4))}" fill="#e8ecf4" opacity="{f_(r.uniform(.2, .6))}"/>')
    # bo kia: day nha thap + den
    o.append(f'<path d="M-900,820 L1980,820 L1980,900 L-900,900 Z" fill="#141826"/>')
    for k in range(60):
        x = -900 + k * 50; h = r.uniform(20, 90)
        o.append(f'<rect x="{x}" y="{f_(820 - h)}" width="44" height="{f_(h)}" fill="#1a1e2e"/>')
        if r.random() < .6: o.append(f'<rect x="{x + 14}" y="{f_(830 - h)}" width="8" height="8" fill="#ffd98a" opacity=".7"/>')
    # mat song + phan chieu
    o.append(f'<rect x="-900" y="880" width="2880" height="1400" fill="#0e1422"/>')
    for k in range(14):
        y = 900 + k * 40; ph = t * .7 + k
        o.append(f'<path d="M-900,{y}' + ''.join(f' q60,{f_(-6 * math.sin(ph + j))} 120,0' for j in range(24)) + f'" stroke="#3a4a6a" stroke-width="2" fill="none" opacity="{f_(.2 + k * .03)}"/>')
    for k in range(9): o.append(f'<rect x="{-700 + k * 330}" y="900" width="10" height="{260}" fill="#ffd98a" opacity=".06"/>')
    # dam cau + lan can phia sau
    o.append(f'<rect x="-900" y="{FL - 150}" width="2880" height="22" fill="#4a4e56" stroke="{INK}" stroke-width="4"/>')
    for k in range(-20, 44): o.append(f'<path d="M{k * 46},{FL - 128} L{k * 46},{FL - 10}" stroke="#4a4e56" stroke-width="6"/>')
    # cot den cau (moi cot 1 qua den vang)
    for k, x in enumerate((-640, -40, 560, 1160, 1760)):
        o.append(f'<rect x="{x - 8}" y="{FL - 700}" width="16" height="690" fill="#5a5e66" stroke="{INK}" stroke-width="3"/>'
                 f'<path d="M{x},{FL - 690} q0,-40 60,-46" stroke="#5a5e66" stroke-width="10" fill="none"/><ellipse cx="{x + 64}" cy="{FL - 732}" rx="22" ry="9" fill="#ffd27a"/>'
                 f'<circle cx="{x + 64}" cy="{FL - 720}" r="170" fill="#ffc86a" opacity=".16"/>')
    # mat cau
    o.append(f'<rect x="-900" y="{FL}" width="2880" height="900" fill="#484c55" stroke="{INK}" stroke-width="5"/>')
    for k in range(-6, 16): o.append(f'<rect x="{k * 200}" y="{FL + 160}" width="100" height="10" fill="#e8e2c8" opacity=".5"/>')
    o.append(f'<rect x="-900" y="{FL - 10}" width="2880" height="16" fill="#6a6e76"/>')
    o.append(car(880, FL + 70, .95, '#3e4450', -1))
    o.append(f'<rect x="-900" y="-500" width="2880" height="2900" fill="#0a0e1a" opacity=".04"/>')
    return ''.join(o)


def river_search(t):
    """song Hong ban ngay u am: mat nuoc nau phu sa, bai boi + bo de xa, nhieu thuyen tim kiem (bong nguoi tren thuyen), bo song gan (nhan vat dung)."""
    o = ['<defs><linearGradient id="rssky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a96a0"/><stop offset="1" stop-color="#c8ccc4"/></linearGradient></defs>'
         '<rect x="-900" y="-600" width="2880" height="1500" fill="url(#rssky)"/>']
    import canh_vn as CV
    o.append(CV.clouds(t, 460, '#dadcd4'))
    o.append(f'<path d="M-900,760 Q-300,720 300,750 Q900,730 1980,760 L1980,800 L-900,800 Z" fill="#6a7a5a"/>')   # bo xa
    r = R(17)
    for k in range(30):
        x = -900 + k * 100; o.append(f'<path d="M{x},{760} q{f_(r.uniform(10, 30))},-{f_(r.uniform(40, 90))} {f_(r.uniform(40, 70))},0" fill="#4a5a3e"/>')
    o.append(f'<rect x="-900" y="790" width="2880" height="460" fill="#8a6e52"/>')
    for k in range(10):
        y = 810 + k * 42; ph = t * .5 + k
        o.append(f'<path d="M-900,{y}' + ''.join(f' q60,{f_(-5 * math.sin(ph + j))} 120,0' for j in range(24)) + f'" stroke="#a88a6a" stroke-width="3" fill="none" opacity=".5"/>')
    # thuyen tim kiem: bong nguoi cam sao
    for k, (x0, y, s) in enumerate(((-300, 880, .7), (420, 930, .9), (1200, 860, .6), (1650, 960, 1.0))):
        x = x0 + 30 * math.sin(t * .3 + k); bob = 4 * math.sin(t * 1.3 + k)
        o.append(f'<g transform="translate({f_(x)} {f_(y + bob)}) scale({s})"><path d="M-130,0 L130,0 L100,34 L-100,34 Z" fill="#4a3a2a" stroke="{INK}" stroke-width="5"/>'
                 f'<circle cx="-30" cy="-70" r="16" fill="#2a2a2a"/><path d="M-30,-54 L-30,0 M-30,-40 L20,-80" stroke="#2a2a2a" stroke-width="10" stroke-linecap="round"/><path d="M20,-80 L80,60" stroke="#5a4a32" stroke-width="5"/>'
                 f'<circle cx="60" cy="-60" r="14" fill="#2a2a2a"/><path d="M60,-46 L60,0" stroke="#2a2a2a" stroke-width="10"/><path d="M40,-64 Q60,-90 80,-64" fill="#c8b070" stroke="#2a2a2a" stroke-width="3"/></g>')
    # bo gan (dat bai): nhan vat dung
    o.append(f'<path d="M-900,{FL - 30} Q540,{FL - 60} 1980,{FL - 20} L1980,2400 L-900,2400 Z" fill="#9a8a6a" stroke="{INK}" stroke-width="5"/>')
    for k in range(50): o.append(f'<path d="M{f_(r.uniform(-900, 1980))},{f_(r.uniform(FL - 20, FL + 400))} l6,-26 l6,26" stroke="#6a7a4a" stroke-width="4" fill="none"/>')
    return ''.join(o)


def riverbank(t):
    """bai song ngoai thanh (xa Van Duc, Gia Lam): bai co, khom chuoi, bo de xa co cot dien, mep nuoc phu sa; day phong toa vang + bien danh dau.
    KHONG ve thi the."""
    import canh_vn as CV
    o = [CV.sky('#9aa6ae', '#d4d6cc'), CV.clouds(t, 480, '#e0e2da')]
    o.append(f'<path d="M-900,700 L1980,680 L1980,780 L-900,800 Z" fill="#7a8a62" stroke="{INK}" stroke-width="4"/>')   # de
    for x in (-500, 300, 1100, 1800):
        o.append(f'<rect x="{x - 6}" y="520" width="12" height="200" fill="#5a5a5a"/><path d="M{x - 30},530 l60,0" stroke="#5a5a5a" stroke-width="5"/>')
    o.append(f'<path d="M-900,560 Q-300,600 300,540 Q900,580 1980,550" stroke="#3a3a3a" stroke-width="2" fill="none"/>')
    # khom chuoi + bui
    for k, x in enumerate((-420, 120, 1480)):
        sw = 6 * math.sin(t * .9 + k)
        o.append(f'<path d="M{x},{FL - 20} L{x + 6},{FL - 360}" stroke="#5a6a3a" stroke-width="22"/>'
                 + ''.join(f'<path d="M{x + 6},{FL - 360} Q{f_(x + 6 + 150 * math.cos(a) + sw)},{f_(FL - 420 + 60 * math.sin(a))} {f_(x + 6 + 230 * math.cos(a) + sw)},{f_(FL - 300 + 90 * math.sin(a))}" stroke="#4a7a3a" stroke-width="34" fill="none" stroke-linecap="round" opacity=".95"/>' for a in (-2.8, -2.2, -.9, -.3, -1.6)))
    # mep nuoc phu sa phia truoc (duoi)
    o.append(f'<path d="M-900,{FL - 40} Q540,{FL - 70} 1980,{FL - 30} L1980,2400 L-900,2400 Z" fill="#a8946e" stroke="{INK}" stroke-width="5"/>')
    o.append(f'<path d="M-900,{FL + 300} Q540,{FL + 260} 1980,{FL + 310} L1980,2400 L-900,2400 Z" fill="#7a6248"/>')
    for k in range(6):
        y = FL + 320 + k * 30
        o.append(f'<path d="M-900,{y}' + ''.join(f' q60,{f_(-4 * math.sin(t * .6 + k + j))} 120,0' for j in range(24)) + f'" stroke="#9a8064" stroke-width="3" fill="none" opacity=".6"/>')
    r = R(23)
    for k in range(60): o.append(f'<path d="M{f_(r.uniform(-900, 1980))},{f_(r.uniform(FL - 30, FL + 250))} l5,-22 l5,22" stroke="#6a7a44" stroke-width="4" fill="none"/>')
    # day phong toa + coc + bien danh dau
    o.append(f'<path d="M820,{FL - 10} L820,{FL - 170} M1360,{FL + 40} L1360,{FL - 120}" stroke="#6a4a2a" stroke-width="10"/>'
             f'<path d="M820,{FL - 150} Q1090,{FL - 110} 1360,{FL - 100}" stroke="#ffd21f" stroke-width="14" fill="none"/>'
             f'<path d="M820,{FL - 150} Q1090,{FL - 110} 1360,{FL - 100}" stroke="#111" stroke-width="14" fill="none" stroke-dasharray="20 40" opacity=".7"/>')
    for k, (x, y) in enumerate(((980, FL + 90), (1200, FL + 140))):
        o.append(f'<path d="M{x - 26},{y + 20} L{x},{y - 30} L{x + 26},{y + 20} Z" fill="#ffd21f" stroke="{INK}" stroke-width="4"/><text x="{x}" y="{y + 14}" font-family="{FONT}" font-weight="900" font-size="26" fill="{INK}" text-anchor="middle">{k + 1}</text>')
    return ''.join(o)


# ---------------- 04/12 CCK "Chiec xe bo hoang va mon no" (Hai Duong 2020) ----------------
def suv(x, y, s=1.0, col='#8a1e24', face=1, dust=0.0, lights=False):
    """o to gam cao 5 cho (kieu CX5) nhin ngang; dust>0: phu bui + la kho tren nap/kinh (xe dung lau)."""
    g = [f'<g transform="translate({f_(x)} {f_(y)}) scale({f_(s * face)} {f_(s)})">', '<ellipse cx="0" cy="44" rx="330" ry="22" fill="#000" opacity=".4"/>']
    g.append(f'<path d="M-310,14 L-312,-90 Q-306,-120 -270,-128 L-190,-134 L-120,-230 Q-100,-248 -60,-248 L150,-246 Q190,-244 220,-200 L262,-136 L300,-124 Q328,-112 326,-70 L324,14 Z" fill="{col}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
             f'<path d="M-104,-218 L-60,-234 L44,-234 L44,-142 L-170,-138 Z" fill="#5e7282" stroke="{INK}" stroke-width="5"/>'
             f'<path d="M64,-234 L148,-232 Q178,-230 202,-196 L236,-142 L64,-142 Z" fill="#5e7282" stroke="{INK}" stroke-width="5"/>'
             f'<path d="M-300,-62 L316,-62" stroke="#3a0e12" stroke-width="4"/><rect x="-14" y="-110" width="34" height="9" rx="3" fill="#ccc"/><rect x="160" y="-110" width="34" height="9" rx="3" fill="#ccc"/>'
             f'<path d="M-312,-6 L324,-6" stroke="#1a1a1a" stroke-width="16"/>'
             f'<rect x="298" y="-104" width="26" height="22" rx="5" fill="#e8e6dc" stroke="{INK}" stroke-width="3"/><rect x="-316" y="-108" width="16" height="26" rx="4" fill="#a8261c"/>'
             f'<rect x="-268" y="-40" width="120" height="30" rx="4" fill="#f2f2ea" stroke="{INK}" stroke-width="3"/><text x="-208" y="-17" font-family="{FONT}" font-weight="900" font-size="22" fill="#222" text-anchor="middle">34A</text>')
    g.append(f'<circle cx="-200" cy="16" r="52" fill="#1a1a1a" stroke="{INK}" stroke-width="6"/><circle cx="-200" cy="16" r="24" fill="#8a8a8a"/>'
             f'<circle cx="210" cy="16" r="52" fill="#1a1a1a" stroke="{INK}" stroke-width="6"/><circle cx="210" cy="16" r="24" fill="#8a8a8a"/>')
    if dust > 0:
        r = R(77)
        g.append(f'<path d="M-104,-218 L-60,-234 L44,-234 L44,-142 L-170,-138 Z M64,-234 L148,-232 Q178,-230 202,-196 L236,-142 L64,-142 Z" fill="#c8b890" opacity="{f_(.45 * dust)}"/>'
                 f'<path d="M-312,-90 L-312,14 L324,14 L326,-70 Q328,-112 300,-124 L-270,-128 Z" fill="#b8a888" opacity="{f_(.30 * dust)}"/>')
        for k in range(26):
            lx, ly = r.uniform(-280, 300), r.choice((r.uniform(-250, -234), r.uniform(-132, -120), r.uniform(-60, 0)))
            g.append(f'<ellipse cx="{f_(lx)}" cy="{f_(ly)}" rx="{f_(r.uniform(7, 13))}" ry="5" fill="{r.choice(("#8a6a3a", "#a8803e", "#6e5a32"))}" transform="rotate({f_(r.uniform(-40, 40))} {f_(lx)} {f_(ly)})" opacity="{f_(.9 * dust)}"/>')
        g.append(f'<path d="M-250,30 Q-200,40 -150,32" stroke="#6a8a4a" stroke-width="5" fill="none"/>')   # co moc canh banh
    if lights: g.append('<path d="M318,-100 L760,-170 L760,30 L318,-70 Z" fill="#fff2c0" opacity=".14"/>')
    g.append('</g>')
    return ''.join(g)


def kdt_parking(t, night=False):
    """duong noi bo khu do thi (kieu Kim Van - Kim Lu): toa chung cu cao tang phia sau, hang cay, via he lat gach, cot den,
    chiec SUV do do sat le duong duoi goc cay, phu bui la (do lau, khong ai trong). Xe chinh x~600."""
    import canh_vn as CV
    o = [CV.sky('#141a2c', '#262c40') if night else CV.sky('#a8b8c2', '#dcd8c8')]
    if not night: o.append(CV.clouds(t, 300, '#e8e6dc'))
    r = R(55)
    for k, (x, w, h, c) in enumerate([(-820, 360, 1100, '#b8b0a4'), (-380, 320, 1250, '#c8c0b0'), (1120, 340, 1180, '#aeb4b0'), (1520, 380, 1050, '#bcb2a2')]):
        y0 = FL - 140 - h
        o.append(f'<rect x="{x}" y="{y0}" width="{w}" height="{h}" fill="{c if not night else "#2a2e3a"}" stroke="{INK}" stroke-width="5"/>')
        for j in range(int(h // 70)):
            for i in range(int((w - 40) // 56)):
                lit = night and r.random() < .35
                o.append(f'<rect x="{x + 24 + i * 56}" y="{y0 + 30 + j * 70}" width="36" height="40" fill="{"#ffd98a" if lit else ("#3a4250" if night else "#6e7c86")}" opacity="{.95 if lit else .8}"/>')
    # toa giua xa hon (mo)
    o.append(f'<rect x="20" y="{FL - 1280}" width="1000" height="1140" fill="{"#1e222c" if night else "#c4c8c6"}" opacity=".7"/>')
    for j in range(15):
        o.append(f'<path d="M40,{FL - 1240 + j * 70} L1000,{FL - 1240 + j * 70}" stroke="{"#2e3440" if night else "#9aa2a4"}" stroke-width="10" opacity=".7"/>')
    # bo rao + bon hoa + via he gach
    o.append(f'<rect x="-900" y="{FL - 140}" width="2880" height="140" fill="{"#2a3226" if night else "#6e8a5a"}" stroke="{INK}" stroke-width="4"/>')
    for k in range(-9, 22): o.append(f'<circle cx="{k * 110 + 40}" cy="{FL - 140}" r="46" fill="{"#24301f" if night else "#5e7e4a"}" stroke="{INK}" stroke-width="3"/>')
    o.append(f'<rect x="-900" y="{FL}" width="2880" height="90" fill="{"#4a4a48" if night else "#b4aa98"}" stroke="{INK}" stroke-width="5"/>')
    for k in range(-14, 30): o.append(f'<path d="M{k * 80},{FL} L{k * 80},{FL + 90}" stroke="{"#3a3a38" if night else "#9a907e"}" stroke-width="3"/>')
    o.append(f'<rect x="-900" y="{FL + 90}" width="2880" height="900" fill="{"#23262c" if night else "#55585c"}" stroke="{INK}" stroke-width="5"/>')
    for k in range(-6, 16): o.append(f'<rect x="{k * 200}" y="{FL + 330}" width="100" height="10" fill="#e8e2c8" opacity=".55"/>')
    # cay lon tren via he (tan che xe) + cot den
    o.append(CV.tree(300, t, 1.25) + CV.tree(1300, t, 1.1))
    lx = 960
    o.append(f'<rect x="{lx - 9}" y="{FL - 640}" width="18" height="640" fill="#5a5e62" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M{lx},{FL - 630} Q{lx - 30},{FL - 680} {lx - 120},{FL - 660}" stroke="#5a5e62" stroke-width="10" fill="none"/>'
             f'<path d="M{lx - 160},{FL - 664} L{lx - 84},{FL - 664} L{lx - 100},{FL - 646} L{lx - 144},{FL - 646} Z" fill="#2a2e34" stroke="{INK}" stroke-width="4"/>')
    if night:
        o.append(f'<ellipse cx="{lx - 122}" cy="{FL - 644}" rx="20" ry="7" fill="#ffe6a0"/><path d="M{lx - 142},{FL - 644} L{lx - 380},{FL + 100} L{lx + 120},{FL + 100} L{lx - 102},{FL - 644} Z" fill="#ffd98a" opacity=".10"/>')
    # la kho tren via he
    for k in range(40): o.append(f'<ellipse cx="{f_(r.uniform(-500, 1600))}" cy="{f_(r.uniform(FL + 10, FL + 140))}" rx="9" ry="4" fill="#8a6a3a" opacity=".8"/>')
    # CHIEC XE do lau (mau do sam, phu bui)
    o.append(suv(600, FL + 120, 1.0, dust=1.0))
    # xe may chay qua (song dong nen)
    x = (t * 300) % 3200 - 1000
    o.append(CV.moto(x, FL + 300, '#2e5a8a') if not night else '')
    return ''.join(o)


def pharmacy(t, night=False):
    """hieu thuoc tang tret nha thue (kieu 126 Nguyen Thuong Man): ke thuoc hop nhieu mau, quay kinh, bien chu thap xanh lech trai,
    cau thang go doc len gac xep ben phai (san gac y~700, lan can), cua cuon phia truoc ben trai. Dem: tat den, chi con chu thap xanh."""
    o = [wall('#d8d4c8' if not night else '#6a6e70', '#c8c2b0' if not night else '#55595a', 200)]
    r = R(61)
    # bien chu thap xanh (lech trai, tranh vung den 520-640)
    gx, gy = -260, 760
    o.append(f'<rect x="{gx - 70}" y="{gy - 70}" width="140" height="140" rx="12" fill="#1e2a22" stroke="{INK}" stroke-width="5"/>'
             f'<path d="M{gx - 20},{gy - 52} h40 v32 h32 v40 h-32 v32 h-40 v-32 h-32 v-40 h32 Z" fill="#3ad06a" opacity="{f_(.85 + .15 * math.sin(t * 2))}"/>')
    if night: o.append(f'<circle cx="{gx}" cy="{gy}" r="260" fill="#3ad06a" opacity=".07"/>')
    # ke thuoc lon
    for kx in (-60, 360):
        o.append(f'<rect x="{kx}" y="660" width="380" height="{FL - 260 - 660}" fill="#8a6a46" stroke="{INK}" stroke-width="6"/>')
        for j in range(4):
            yy = 690 + j * 70
            o.append(f'<rect x="{kx + 10}" y="{yy + 52}" width="360" height="10" fill="#6a4e32"/>')
            for i in range(9):
                c = r.choice(('#e8e2d4', '#c8dcec', '#f2d4b4', '#d4ecd0', '#ecc8c8', '#f6f0c8'))
                h = r.uniform(30, 50)
                o.append(f'<rect x="{kx + 16 + i * 39}" y="{f_(yy + 52 - h)}" width="34" height="{f_(h)}" fill="{c}" stroke="{INK}" stroke-width="2"/>'
                         f'<rect x="{kx + 20 + i * 39}" y="{f_(yy + 58 - h)}" width="26" height="6" fill="{r.choice(("#2e6ab0", "#c4281f", "#3a8a4a"))}"/>')
    # quay kinh
    o.append(f'<rect x="-120" y="{FL - 260}" width="900" height="260" fill="#a8b8bc" fill-opacity=".55" stroke="{INK}" stroke-width="6"/>'
             f'<rect x="-120" y="{FL - 280}" width="900" height="24" fill="#6a4a2e" stroke="{INK}" stroke-width="5"/>')
    for i in range(10): o.append(f'<rect x="{-90 + i * 86}" y="{FL - 210}" width="60" height="44" fill="{r.choice(("#e8e2d4", "#f2d4b4", "#c8dcec"))}" stroke="{INK}" stroke-width="2" opacity=".8"/>')
    o.append(f'<rect x="560" y="{FL - 320}" width="90" height="40" rx="6" fill="#3a3e44" stroke="{INK}" stroke-width="3"/>')   # may tinh tien
    # gac xep: san gac + cau thang go ben phai
    o.append(f'<rect x="1080" y="680" width="900" height="34" fill="#6a4a2e" stroke="{INK}" stroke-width="6"/>'
             f'<rect x="1080" y="560" width="900" height="120" fill="{"#3a3430" if night else "#a89a84"}" stroke="{INK}" stroke-width="4"/>')
    for i in range(12): o.append(f'<path d="M{1100 + i * 70},{600} L{1100 + i * 70},{680}" stroke="#4a3420" stroke-width="7"/>')
    o.append(f'<path d="M1080,600 L1980,600" stroke="#4a3420" stroke-width="8"/>')
    for k in range(9):
        sx = 1150 - k * 44; sy = 714 + k * 55
        o.append(f'<rect x="{sx - 40}" y="{sy}" width="110" height="16" fill="#7a5a3a" stroke="{INK}" stroke-width="3"/>')
    o.append(f'<path d="M1190,714 L790,{FL}" stroke="#5a3e26" stroke-width="14"/><path d="M1100,714 L700,{FL}" stroke="#5a3e26" stroke-width="10" opacity=".7"/>')
    # cua cuon truoc (trai) + vet anh sang
    o.append(f'<rect x="-900" y="560" width="520" height="{FL - 560}" fill="{"#2a2c30" if night else "#9aa0a2"}" stroke="{INK}" stroke-width="6"/>')
    for i in range(1, 22): o.append(f'<path d="M-900,{560 + i * 30} L-380,{560 + i * 30}" stroke="#6a6e70" stroke-width="3"/>')
    o.append(tiles('#bab2a2' if not night else '#4a4844', '#a49c8c' if not night else '#3a3834', 140))
    if night: o.append('<rect x="-900" y="-500" width="2880" height="2900" fill="#0a0e18" opacity=".10"/>')
    return ''.join(o)


def mezzanine(t):
    """gac xep tren hieu thuoc: tran thap, mai ton doc, thung carton thuoc chat dong, o cua so nho, quat cu. Phong trong – KHONG ve nan nhan, KHONG ve hung khi."""
    o = [wall('#a8987e', '#8a7c62', 200)]
    o.append(f'<path d="M-900,-500 L1980,-500 L1980,420 L-900,520 Z" fill="#6e655a"/>')
    for k in range(-10, 24): o.append(f'<path d="M{k * 120},{520 - (k + 10) * 3} L{k * 120 + 60},-500" stroke="#4a443e" stroke-width="6"/>')
    o.append(f'<rect x="760" y="640" width="200" height="140" fill="#c8d0c8" stroke="{INK}" stroke-width="6"/><path d="M860,640 L860,780 M760,710 L960,710" stroke="{INK}" stroke-width="5"/>')
    r = R(8)
    for k in range(14):
        x = -500 + (k % 7) * 160 + r.uniform(-20, 20); y = FL - 140 - (k // 7) * 130
        if 300 < x < 760 and k // 7: continue
        o.append(f'<rect x="{f_(x)}" y="{y}" width="150" height="130" fill="#b8925a" stroke="{INK}" stroke-width="4"/><path d="M{f_(x)},{y + 30} l150,0" stroke="#8a6a3a" stroke-width="3"/>'
                 f'<rect x="{f_(x + 40)}" y="{y + 60}" width="70" height="30" fill="#e8e2d4" stroke="{INK}" stroke-width="2"/>')
    o.append(f'<circle cx="1300" cy="{FL - 200}" r="70" fill="none" stroke="#3a3a3a" stroke-width="8"/><path d="M1300,{FL - 130} L1300,{FL}" stroke="#3a3a3a" stroke-width="10"/>'
             f'<g transform="rotate({f_(t * 40)} 1300 {FL - 200})"><path d="M1300,{FL - 200} l0,-60 M1300,{FL - 200} l52,30 M1300,{FL - 200} l-52,30" stroke="#5a5a5a" stroke-width="14"/></g>')
    o.append(f'<rect x="-900" y="{FL}" width="2880" height="1300" fill="#6a4a2e" stroke="{INK}" stroke-width="5"/>')
    for k in range(-10, 26): o.append(f'<path d="M-900,{FL + k * 40} L1980,{FL + k * 40}" stroke="#5a3e26" stroke-width="3" opacity=".6"/>')
    return ''.join(o)


def riverside(t, night=False, saplings=False):
    """bo song Kim Son (TP Hai Duong): song hep ngang khung (y 640-930), bo kia nha thap, bo gan dat + co lau + khom tre TRONG khung (x 60, 1010),
    coc tre rao tam; ngay: cay moi trong (cay non + coc) x 380-760; dem: trang + vet sang tren mat nuoc, cot den xa bo kia.
    KHONG ve thi the, KHONG ve lua dot."""
    import canh_vn as CV
    o = [CV.sky('#1c2438', '#34405a') if night else CV.sky('#a4b2b8', '#dcdcd0')]
    if not night: o.append(CV.clouds(t, 300, '#e4e4dc'))
    r = R(31)
    if night: o.append(f'<circle cx="760" cy="300" r="44" fill="#eeead6" opacity=".9"/><circle cx="760" cy="300" r="170" fill="#eeead6" opacity=".08"/>')
    for k in range(22):   # bo kia
        x = -900 + k * 135; h = r.uniform(90, 230)
        o.append(f'<rect x="{x}" y="{f_(600 - h)}" width="120" height="{f_(h)}" fill="{"#2a3044" if night else r.choice(("#c8b89a", "#b8c4b0", "#d4c4a8"))}" stroke="{INK}" stroke-width="3"/>')
        if night and r.random() < .6: o.append(f'<rect x="{x + 40}" y="{f_(630 - h)}" width="26" height="22" fill="#ffd98a" opacity=".85"/>')
    o.append(f'<rect x="-900" y="600" width="2880" height="40" fill="{"#2a3428" if night else "#7a8a5a"}"/>')
    o.append(f'<rect x="-900" y="640" width="2880" height="300" fill="{"#2c3e5c" if night else "#7a8c86"}"/>')   # mat song
    for k in range(9):
        y = 656 + k * 32
        o.append(f'<path d="M-900,{y}' + ''.join(f' q60,{f_(-4 * math.sin(t * .6 + k + j))} 120,0' for j in range(24)) + f'" stroke="{"#4a5e80" if night else "#8a9a94"}" stroke-width="3" fill="none" opacity=".7"/>')
    if night:   # vet trang tren nuoc + den bo kia
        for k in range(7): o.append(f'<rect x="{f_(700 + 30 * math.sin(t + k))}" y="{660 + k * 38}" width="{120 - k * 10}" height="6" fill="#eeead6" opacity=".35"/>')
        o.append(f'<rect x="1090" y="380" width="12" height="230" fill="#5a5e62"/><circle cx="1096" cy="378" r="14" fill="#ffe6a0"/><rect x="1080" y="660" width="30" height="200" fill="#ffd98a" opacity=".12"/>')
    # bo gan
    o.append(f'<path d="M-900,940 Q540,910 1980,950 L1980,2400 L-900,2400 Z" fill="{"#5a5444" if night else "#a8987a"}" stroke="{INK}" stroke-width="5"/>')
    o.append(f'<path d="M-900,{FL - 10} Q540,{FL - 40} 1980,{FL} L1980,2400 L-900,2400 Z" fill="{"#6a634e" if night else "#b4a47e"}"/>')
    for x in (130, 880):   # khom tre
        for j in range(6):
            sw = 8 * math.sin(t * .8 + j + x)
            c = "#4a6a3e" if night else "#6a9a4a"
            o.append(f'<path d="M{x + j * 22},{FL} Q{f_(x + j * 22 + 30 + sw)},{FL - 320} {f_(x + j * 34 + 70 + sw)},{FL - 640}" stroke="{c}" stroke-width="11" fill="none"/>')
            o.append(f'<ellipse cx="{f_(x + j * 34 + 70 + sw)}" cy="{FL - 640}" rx="70" ry="26" fill="{c}" opacity=".85"/>')
    for k in range(90):   # co lau
        xx = r.uniform(-900, 1980); yy = r.uniform(950, FL + 260)
        o.append(f'<path d="M{f_(xx)},{f_(yy)} l6,-30 l6,30" stroke="{"#5a6a44" if night else "#6a7a44"}" stroke-width="4" fill="none"/>')
    for k, x in enumerate((-120, 200, 1250)):   # coc rao tam
        o.append(f'<rect x="{x}" y="{FL - 150}" width="12" height="160" fill="#7a5a3a" stroke="{INK}" stroke-width="2"/>')
    o.append(f'<path d="M-120,{FL - 120} L200,{FL - 110}" stroke="#7a5a3a" stroke-width="5"/>')
    if night:
        lx = 640
        o.append(f'<rect x="{lx - 9}" y="{FL - 620}" width="18" height="620" fill="#6a6e72" stroke="{INK}" stroke-width="4"/>'
                 f'<path d="M{lx},{FL - 610} Q{lx + 30},{FL - 660} {lx + 110},{FL - 640}" stroke="#6a6e72" stroke-width="10" fill="none"/>'
                 f'<path d="M{lx + 80},{FL - 644} L{lx + 156},{FL - 644} L{lx + 140},{FL - 626} L{lx + 96},{FL - 626} Z" fill="#2a2e34" stroke="{INK}" stroke-width="4"/>'
                 f'<ellipse cx="{lx + 118}" cy="{FL - 624}" rx="20" ry="7" fill="#ffe6a0"/>'
                 f'<path d="M{lx + 98},{FL - 624} L{lx - 160},{FL + 120} L{lx + 400},{FL + 120} L{lx + 138},{FL - 624} Z" fill="#ffd98a" opacity=".13"/>')
    if saplings:
        for k, x in enumerate((380, 560, 740)):
            sw = 4 * math.sin(t * 1.2 + k)
            o.append(f'<ellipse cx="{x}" cy="{FL + 34}" rx="60" ry="16" fill="#6a4e32" stroke="{INK}" stroke-width="3"/>'
                     f'<path d="M{x + 30},{FL + 30} L{x + 30},{FL - 200}" stroke="#7a5a3a" stroke-width="8"/>'
                     f'<path d="M{x},{FL + 20} L{x + sw},{FL - 160}" stroke="#5a4a2a" stroke-width="7"/>'
                     + ''.join(f'<ellipse cx="{f_(x + sw + dx)}" cy="{FL - 160 + dy}" rx="30" ry="14" fill="#5e9a44" stroke="{INK}" stroke-width="2" transform="rotate({rt} {f_(x + sw + dx)} {FL - 160 + dy})"/>' for dx, dy, rt in ((-26, 10, -30), (26, 0, 30), (0, -24, 0), (-20, 40, -20), (22, 36, 20))))
    return ''.join(o)


def install(B):
    B.BG.update({'dentist': lambda t: dentist(t), 'hospital': lambda t: er(t, False), 'er': lambda t: er(t, True), 'er_day': lambda t: er(t, False),
                 'market': street_food, 'quan_an': street_food, 'office': lambda t: office(t), 'office_day': lambda t: office(t, False),
                 'lab': lab, 'prison': prison_gate, 'trai_giam': prison_gate,
                 'court': court, 'toa_an': court, 'hoi_cung': interrogation, 'shop_quan_ao': clothing_shop,
                 'nha_dem': house_night, 'phong_ngu_dem': lambda t: bedroom_night(t), 'phong_tro': lambda t: bedroom_night(t, True), 'khoa_san': ward_night,
                 'chung_cu': lambda t: apartment_hall(t), 'chung_cu_dem': lambda t: apartment_hall(t, True),
                 'can_ho': lambda t: apartment_room(t), 'can_ho_dem': lambda t: apartment_room(t, True), 'bai_bien': beach,
                 'tham_my': lambda t: clinic(t), 'tham_my_dem': lambda t: clinic(t, True), 'tmv_ngoai': clinic_front,
                 'pho_xe_dem': street_bike_night, 'cau_dem': bridge_night, 'song_tim': river_search, 'bai_song': riverbank,
                 'kdt_xe': lambda t: kdt_parking(t), 'kdt_xe_dem': lambda t: kdt_parking(t, True), 'nha_thuoc': lambda t: pharmacy(t), 'nha_thuoc_dem': lambda t: pharmacy(t, True),
                 'gac_xep': mezzanine, 'bo_song': lambda t: riverside(t, saplings=True), 'bo_song_dem': lambda t: riverside(t, True)})
