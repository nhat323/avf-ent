# Bối cảnh drama 2D – vẽ bằng code. Thế giới 1080x1920 (rộng thêm 2 bên để máy quay lia/zoom).
# Mỗi hàm trả (lớp_sau, lớp_trước): lớp trước (bàn, sofa...) đè lên chân nhân vật.
import math, random
INK = '#1a1414'
FLOOR = 1560
X0, X1, Y0, Y1 = -400, 1480, -300, 2220


def R(x, y, w, h, fill, sw=8, rx=0, extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" {extra}/>'


def poly(pts, fill, sw=8, extra=''):
    return f'<path d="M' + ' L'.join(f'{x:.0f},{y:.0f}' for x, y in pts) + f' Z" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'


def floor(col, line, y=1180, n=22):
    s = [f'<rect x="{X0}" y="{y}" width="{X1 - X0}" height="{Y1 - y}" fill="{col}"/>',
         f'<rect x="{X0}" y="{y}" width="{X1 - X0}" height="16" fill="{line}"/>']
    for i in range(-n, n):
        s.append(f'<path d="M{540 + i * 110},{y + 16} L{540 + i * 330},{Y1}" stroke="{line}" stroke-width="4" opacity="0.5"/>')
    return ''.join(s)


def city(x, y, w, h, t, day=True, seed=3):
    r = random.Random(seed)
    sky = ('#bfe3ff', '#e8f6ff') if day else ('#0b1330', '#2a2950')
    s = [f'<defs><linearGradient id="sk{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky[0]}"/><stop offset="1" stop-color="{sky[1]}"/></linearGradient></defs>',
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#sk{seed})"/>']
    if day:
        for i in range(3):
            cx = x + (i * 260 + t * 8) % w; cy = y + 60 + i * 50
            s.append(f'<ellipse cx="{cx:.0f}" cy="{cy}" rx="70" ry="22" fill="#fff" opacity="0.8"/>')
    bx = x
    while bx < x + w:
        bw = r.randint(50, 90); bh = r.randint(int(h * 0.3), int(h * 0.85))
        col = '#9fb4c8' if day else '#151b38'
        s.append(f'<rect x="{bx}" y="{y + h - bh}" width="{bw}" height="{bh}" fill="{col}"/>')
        for wy in range(y + h - bh + 14, y + h - 10, 26):
            for wx in range(bx + 8, bx + bw - 8, 16):
                if r.random() < (0.5 if day else 0.35):
                    if day:
                        s.append(f'<rect x="{wx}" y="{wy}" width="7" height="10" fill="#d9e7f2" opacity="0.8"/>')
                    else:
                        on = 0.6 + 0.4 * math.sin(t * 0.7 + wx * 0.1 + wy)
                        s.append(f'<rect x="{wx}" y="{wy}" width="7" height="10" fill="#ffd27a" opacity="{0.4 + 0.5 * on:.2f}"/>')
        bx += bw + r.randint(4, 14)
    return ''.join(s)


def window(x, y, w, h, t, day=True, seed=3, panes=4):
    s = [f'<clipPath id="cw{seed}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath>',
         f'<g clip-path="url(#cw{seed})">{city(x, y, w, h, t, day, seed)}</g>',
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{INK}" stroke-width="12"/>']
    for i in range(1, panes):
        px = x + w * i / panes
        s.append(f'<rect x="{px - 6:.0f}" y="{y}" width="12" height="{h}" fill="#e9e4dc" stroke="{INK}" stroke-width="4"/>')
    return ''.join(s)


def monitor(x, y, on=True, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})">' + R(-110, -150, 220, 140, '#2b2f36', 7, 10)
            + (f'<rect x="-98" y="-138" width="196" height="116" rx="4" fill="#cfe8ff"/><rect x="-86" y="-126" width="120" height="12" fill="#7fa7d6"/>'
               f'<rect x="-86" y="-104" width="170" height="8" fill="#9ab9dd"/><rect x="-86" y="-88" width="150" height="8" fill="#9ab9dd"/><rect x="-86" y="-72" width="160" height="8" fill="#9ab9dd"/>' if on else '')
            + poly([(-14, -10), (14, -10), (24, 22), (-24, 22)], '#2b2f36', 6) + '</g>')


def chair(x, facing=1, col='#2d2d35'):
    f = facing
    return (poly([(x - 70 * f, 1400), (x - 80 * f, 1120), (x - 40 * f, 1110), (x - 30 * f, 1400)], col, 7)
            + R(min(x - 80, x + 80), 1400, 160, 34, col, 7, 10)
            + f'<path d="M{x},1434 L{x},1520 M{x - 60},1555 L{x + 60},1555 M{x},1520 L{x - 55},1552 M{x},1520 L{x + 55},1552" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>')


def desk(x, w, col='#c99a6b', dark='#8f6a45', y=1330):
    return (R(x, y, w, 36, col, 8, 4) + R(x + 20, y + 36, w - 40, 1560 - y - 36 + 10, dark, 8)
            + f'<path d="M{x + 40},{y + 110} L{x + w - 40},{y + 110}" stroke="{INK}" stroke-width="5" opacity="0.4"/>')


def papers(x, y, n=3):
    return ''.join(R(x + i * 6, y - i * 14, 140, 22, '#fbf8f0', 5) for i in range(n))


def plant(x, y, s=1.0):
    leaves = ''.join(f'<ellipse cx="{x + math.sin(a) * 50 * s:.0f}" cy="{y - 90 * s - math.cos(a) * 60 * s:.0f}" rx="{22 * s:.0f}" ry="{55 * s:.0f}" transform="rotate({math.degrees(a):.0f} {x + math.sin(a) * 50 * s:.0f} {y - 90 * s - math.cos(a) * 60 * s:.0f})" fill="#4f9d5d" stroke="{INK}" stroke-width="5"/>' for a in (-1.1, -0.5, 0.1, 0.6, 1.2))
    return leaves + poly([(x - 45 * s, y - 70 * s), (x + 45 * s, y - 70 * s), (x + 34 * s, y), (x - 34 * s, y)], '#d9734a', 6)


def door(x, y, w, h, op=0.0, col='#8a6e5a', glass=True, light='#fff6dc'):
    s = [R(x - 10, y - 10, w + 20, h + 10, '#3a3036', 8)]
    if op > 0:
        s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{light}" opacity="{0.9 * op:.2f}"/>')
    pw = w * (1 - 0.82 * op)
    s.append(R(x, y, round(pw, 1), h, col, 7))
    if glass:
        s.append(f'<rect x="{x + pw * 0.15:.1f}" y="{y + 40}" width="{pw * 0.7:.1f}" height="{h * 0.4:.0f}" fill="#cfe0ec" opacity="0.7" stroke="{INK}" stroke-width="5"/>')
    s.append(f'<circle cx="{x + pw * 0.85:.1f}" cy="{y + h * 0.55:.0f}" r="12" fill="#d4af37" stroke="{INK}" stroke-width="4"/>')
    return ''.join(s)


# ------------------------------------------------------------------ các bối cảnh
def vp(t, st):
    """Văn phòng (phòng kế toán). st: light='sang'|'chieu', door=0..1"""
    light = st.get('light', 'sang')
    wall = {'sang': ('#eef1f4', '#dfe4ea'), 'chieu': ('#f3d9b8', '#d9a982')}[light]
    s = [f'<defs><linearGradient id="vpw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{wall[0]}"/><stop offset="1" stop-color="{wall[1]}"/></linearGradient></defs>',
         f'<rect x="{X0}" y="{Y0}" width="{X1 - X0}" height="{Y1 - Y0}" fill="url(#vpw)"/>']
    s.append(window(380, 330, 1000, 700, t, day=True, seed=11, panes=4))
    if light == 'chieu':
        s.append(f'<rect x="380" y="330" width="1000" height="700" fill="#ff9a3c" opacity="0.35"/>')
    s.append(R(-260, 330, 560, 120, '#ffffff', 6, 8))
    s.append(f'<text x="20" y="410" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="56" fill="#2f4f7f">{st.get("bien", "PHÒNG KẾ TOÁN")}</text>'.replace('font-size="56"', 'font-size="56"' if len(st.get("bien", "PHÒNG KẾ TOÁN")) < 15 else 'font-size="44"'))
    s.append(door(-230, 560, 300, 620, st.get('door', 0.0)))
    s.append(plant(1330, 1180, 1.1))
    s.append(f'<rect x="420" y="1040" width="900" height="140" fill="#d8dde3" stroke="{INK}" stroke-width="6"/>')  # tủ hồ sơ
    for i in range(6):
        s.append(R(440 + i * 145, 1060, 130, 100, '#c3cad3', 5, 4) + f'<rect x="{490 + i * 145}" y="1100" width="30" height="8" fill="{INK}"/>')
    s.append(floor('#b9a89a' if light == 'sang' else '#a88a74', '#8d7b6d', 1180))
    if light == 'chieu':
        s.append(f'<rect x="{X0}" y="{Y0}" width="{X1 - X0}" height="{Y1 - Y0}" fill="#ff8a2a" opacity="0.08"/>')
    back = ''.join(s)
    # ghế sau bàn (bàn Lan bên trái, bàn Thảo bên phải)
    back += chair(230, 1) + chair(880, -1)
    front = desk(280, 270, y=1410) + monitor(470, 1410, s=0.85) + papers(300, 1392) + desk(560, 270, y=1410) + monitor(650, 1410, s=0.85) + plant(1000, 1410, 0.45)
    if st.get('cup'):
        front += f'<path d="M380,1348 L420,1348 L416,1410 L384,1410 Z" fill="#dff3ff" stroke="{INK}" stroke-width="5"/><rect x="386" y="1370" width="28" height="38" fill="#9fd7ff"/>'
    return back, front


def cafe(t, st):
    s = [f'<rect x="{X0}" y="{Y0}" width="{X1 - X0}" height="{Y1 - Y0}" fill="#7a4a35"/>']
    # tường gạch
    for row in range(0, 40):
        y = Y0 + row * 46
        off = 0 if row % 2 else 50
        for col in range(-6, 16):
            x = X0 + off + col * 100
            s.append(f'<rect x="{x}" y="{y}" width="96" height="42" fill="#8d553c" opacity="{0.6 + 0.3 * ((row * 7 + col * 3) % 5) / 5:.2f}"/>')
    s.append(window(-280, 380, 640, 620, t, day=True, seed=21, panes=2))
    s.append(f'<rect x="-280" y="380" width="640" height="620" fill="#ffe3a8" opacity="0.25"/>')
    # đèn treo
    for lx in (300, 760, 1180):
        s.append(f'<path d="M{lx},{Y0} L{lx},560" stroke="{INK}" stroke-width="6"/>' + poly([(lx - 70, 640), (lx + 70, 640), (lx + 34, 560), (lx - 34, 560)], '#2c2c2c', 6)
                 + f'<ellipse cx="{lx}" cy="650" rx="60" ry="16" fill="#ffd98a"/><circle cx="{lx}" cy="760" r="240" fill="#ffd98a" opacity="0.12"/>')
    # kệ
    s.append(R(560, 820, 700, 26, '#5a3524', 6))
    for i, c in enumerate(('#e8d6b0', '#7fb069', '#d9734a', '#f2c14e', '#e8d6b0')):
        s.append(R(600 + i * 130, 740, 60, 80, c, 5, 8))
    s.append(plant(1300, 1180, 1.2))
    s.append(f'<rect x="{X0}" y="1080" width="{X1 - X0}" height="100" fill="#5a3524"/>')
    s.append(floor('#6b4a3a', '#4e3428', 1180))
    back = ''.join(s)
    # ghế 2 bên + bàn tròn giữa
    back += chair(250, 1, '#4a2f22') + chair(830, -1, '#4a2f22')
    front = (f'<ellipse cx="540" cy="1340" rx="300" ry="40" fill="#e9dcc3" stroke="{INK}" stroke-width="8"/>'
             f'<path d="M540,1380 L540,1540 M450,1555 L630,1555" stroke="{INK}" stroke-width="18" stroke-linecap="round"/>')
    for cx in (440, 640):
        front += (f'<path d="M{cx - 30},1290 L{cx + 30},1290 L{cx + 24},1336 L{cx - 24},1336 Z" fill="#fff" stroke="{INK}" stroke-width="5"/>'
                  f'<path d="M{cx + 28},1300 q20,6 0,24" fill="none" stroke="{INK}" stroke-width="5"/>'
                  f'<path d="M{cx - 8},1270 q-8,-14 0,-28 M{cx + 8},1270 q8,-14 0,-28" stroke="#fff" stroke-width="4" fill="none" opacity="{0.4 + 0.3 * math.sin(t * 3):.2f}"/>')
    ph = st.get('phone_table')
    if ph:
        front += (f'<g transform="translate(700,1322) rotate(-8)">' + R(-34, -16, 68, 30, '#1e1e1e', 5, 6)
                  + (f'<rect x="-28" y="-11" width="56" height="20" rx="3" fill="#8fd4ff" opacity="{0.6 + 0.4 * math.sin(t * 18):.2f}"/>' if ph == 'ring' else '') + '</g>')
    return back, front


def nha(t, st):
    s = [f'<rect x="{X0}" y="{Y0}" width="{X1 - X0}" height="{Y1 - Y0}" fill="#e8d9c4"/>',
         f'<rect x="{X0}" y="{Y0}" width="{X1 - X0}" height="{Y1 - Y0}" fill="#5a4a7a" opacity="0.18"/>']
    # tranh, cửa sổ đêm, đèn cây
    s.append(window(380, 380, 520, 520, t, day=False, seed=31, panes=2))
    s.append(f'<path d="M360,360 Q640,330 920,360 L920,960 Q880,700 900,380 Z" fill="#a65d57" stroke="{INK}" stroke-width="6"/>')
    s.append(R(-200, 480, 300, 220, '#f3ead8', 8) + '<path d="M-170,660 L-110,560 L-60,620 L0,540 L70,660 Z" fill="#7fb069"/><circle cx="20" cy="540" r="24" fill="#f2c14e"/>')
    s.append(f'<path d="M1150,1180 L1150,560" stroke="{INK}" stroke-width="10"/>' + poly([(1080, 600), (1220, 600), (1190, 500), (1110, 500)], '#f6e3b4', 7)
             + '<circle cx="1150" cy="620" r="260" fill="#ffd98a" opacity="0.16"/>')
    s.append(door(1260, 540, 300, 640, st.get('door', 0.0), col='#6e4e3a', glass=False, light='#3a3346'))
    # ánh TV hắt (TV ngoài khung bên trái)
    fl = 0.5 + 0.5 * math.sin(t * 7) * math.sin(t * 3.1)
    s.append(f'<rect x="{X0}" y="{Y0}" width="700" height="{Y1 - Y0}" fill="{("#6fd3ff", "#ffb36b", "#a8ff9a")[int(t * 1.5) % 3]}" opacity="{0.05 + 0.05 * fl:.3f}"/>')
    s.append(floor('#9b7a5e', '#7d6049', 1180))
    s.append(f'<ellipse cx="540" cy="1500" rx="600" ry="120" fill="#c9b79c" opacity="0.6"/>')
    back = ''.join(s)
    # sofa (lưng ghế ở sau nhân vật)
    back += (R(80, 1080, 760, 300, '#6c7fa8', 9, 40) + R(40, 1210, 90, 260, '#5b6d94', 9, 30) + R(790, 1210, 90, 260, '#5b6d94', 9, 30))
    front = R(100, 1380, 720, 120, '#7d90b9', 9, 26) + f'<path d="M140,1500 L140,1560 M780,1500 L780,1560" stroke="{INK}" stroke-width="14"/>'
    # bàn trà + điện thoại
    front += R(820, 1430, 420, 40, '#8a5a3c', 8, 10) + f'<path d="M860,1470 L860,1560 M1200,1470 L1200,1560" stroke="{INK}" stroke-width="14"/>'
    ph = st.get('phone_table')
    if ph:
        glow = ph == 'lit'
        front += (f'<g transform="translate(1020,1420) rotate(6)">' + R(-40, -14, 80, 28, '#1e1e1e', 5, 6)
                  + (f'<rect x="-34" y="-9" width="68" height="18" rx="3" fill="#bfe6ff"/><circle cx="0" cy="-40" r="70" fill="#bfe6ff" opacity="0.25"/>' if glow else '') + '</g>')
    return back, front


def hanhlang(t, st):
    s = [f'<rect x="{X0}" y="{Y0}" width="{X1 - X0}" height="{Y1 - Y0}" fill="#d6dbe2"/>',
         f'<rect x="{X0}" y="{Y0}" width="{X1 - X0}" height="420" fill="#c4cad3"/>']
    for lx in range(-300, 1500, 360):
        s.append(f'<ellipse cx="{lx}" cy="300" rx="90" ry="20" fill="#fffbe8" stroke="{INK}" stroke-width="5"/><path d="M{lx - 160},320 L{lx + 160},320 L{lx + 260},1180 L{lx - 260},1180 Z" fill="#fffbe8" opacity="0.10"/>')
    # thang máy bên trái
    op = st.get('lift', 0.0)
    s.append(R(-130, 480, 500, 720, '#9aa3ad', 9))
    s.append(f'<rect x="-110" y="500" width="460" height="680" fill="#fff6dc"/>')
    wl = 230 * (1 - op)
    s.append(R(-110, 500, round(wl, 1), 680, '#b8c0c9', 6) + R(round(350 - wl, 1), 500, round(wl, 1), 680, '#b8c0c9', 6))
    s.append(R(390, 760, 40, 90, '#555', 5, 8) + '<circle cx="410" cy="790" r="9" fill="#ffd34d"/><circle cx="410" cy="825" r="9" fill="#ffd34d"/>')
    s.append(R(0, 410, 240, 54, '#222', 5, 6) + f'<text x="120" y="450" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="34" fill="#ff5a4f">▲ 12</text>')
    # cửa phòng kế toán bên phải
    s.append(door(900, 520, 320, 660, st.get('door', 0.0), col='#c9a27c'))
    s.append(R(910, 440, 300, 60, '#2f4f7f', 5, 8) + f'<text x="1060" y="481" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="30" fill="#fff">{st.get("bien", "PHÒNG KẾ TOÁN")}</text>')
    s.append(plant(700, 1180, 1.0))
    s.append(floor('#9fa7b3', '#7f8794', 1180))
    return ''.join(s), ''


BG = {'vp': vp, 'cafe': cafe, 'nha': nha, 'hanhlang': hanhlang}
