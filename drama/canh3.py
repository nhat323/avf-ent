# Bối cảnh drama 2D – phần 3 (tập 2–5): căn hộ bí mật, phòng ăn nhà Minh, trung tâm thương mại
import math
from canh import R, poly, floor, window, door, chair, plant, INK, X0, X1, Y0, Y1


def _wall(c1, c2, gid):
    return (f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/>'
            f'<stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect x="{X0}" y="{Y0}" width="{X1 - X0}" height="{Y1 - Y0}" fill="url(#{gid})"/>')


def canho(t, st):
    """Căn hộ dịch vụ bí mật: tường xám ấm, cửa sổ đêm lớn, sofa xám, đèn vàng. st: door (cửa ra vào bên phải), dem."""
    dem = st.get('dem', True)
    s = [_wall('#4b4452', '#6a5d66', 'chw') if dem else _wall('#e6ddd2', '#cfc3b4', 'chw')]
    s.append(window(-200, 360, 900, 640, t, day=not dem, seed=81, panes=3))
    s.append(f'<path d="M-230,340 Q-80,330 -60,1000 L-230,1000 Z" fill="#c9b89a" stroke="{INK}" stroke-width="6"/>'
             f'<path d="M730,340 Q580,330 560,1000 L730,1000 Z" fill="#c9b89a" stroke="{INK}" stroke-width="6"/>')
    s.append(door(1200, 540, 300, 640, st.get('door', 0.0), col='#3e3a3a', glass=False, light='#ffe9b8'))
    s.append(f'<path d="M940,1180 L940,620" stroke="{INK}" stroke-width="9"/>' + poly([(880, 650), (1000, 650), (975, 560), (905, 560)], '#f6e3b4', 7)
             + '<circle cx="940" cy="680" r="240" fill="#ffd98a" opacity="0.18"/>')
    s.append(floor('#8b7a6c', '#6e5f53', 1180))
    s.append(f'<ellipse cx="420" cy="1500" rx="560" ry="110" fill="#d8cfc2" opacity="0.5"/>')
    s.append(f'<rect x="{X0}" y="{Y0}" width="{X1 - X0}" height="{Y1 - Y0}" fill="#1a1030" opacity="{0.15 if dem else 0}"/>')
    back = ''.join(s)
    back += (R(20, 1080, 760, 300, '#7a7d86', 9, 40) + R(-20, 1210, 90, 260, '#666a73', 9, 30) + R(730, 1210, 90, 260, '#666a73', 9, 30))
    front = R(40, 1380, 720, 120, '#8a8d96', 9, 26) + f'<path d="M80,1500 L80,1560 M720,1500 L720,1560" stroke="{INK}" stroke-width="14"/>'
    front += R(800, 1430, 300, 36, '#3e3a3a', 7, 8) + f'<path d="M830,1466 L830,1560 M1070,1466 L1070,1560" stroke="{INK}" stroke-width="12"/>'
    if st.get('tui'):
        front += poly([(880, 1430), (990, 1430), (980, 1370), (890, 1370)], '#b03a2e', 6) + f'<path d="M905,1372 q30,-50 60,0" fill="none" stroke="{INK}" stroke-width="6"/>'
    return back, front


def bep(t, st):
    """Phòng ăn nhà Minh–Hương: bàn ăn giữa, ghế 2 bên, ghế trống của bố bên phải. st: an (món ăn), toi."""
    toi = st.get('toi', True)
    s = [_wall('#efe3cf', '#e1d1b8', 'bpw')]
    s.append(window(300, 360, 480, 480, t, day=not toi, seed=91, panes=2))
    s.append(R(-260, 420, 420, 300, '#f6efe2', 8) + ''.join(R(-230 + i * 130, 450, 100, 120, ('#d9734a', '#7fb069', '#f2c14e')[i], 5, 8) for i in range(3)))
    s.append(R(900, 420, 420, 520, '#d8c3a5', 8) + R(930, 450, 360, 220, '#f6efe2', 6))
    for k in range(3):
        s.append(f'<circle cx="{560 + k * 220}" cy="300" r="20" fill="#ffd98a"/><circle cx="{560 + k * 220}" cy="300" r="140" fill="#ffd98a" opacity="0.10"/>')
    s.append(floor('#a88a6a', '#8a6e52', 1180))
    s.append(f'<rect x="{X0}" y="{Y0}" width="{X1 - X0}" height="{Y1 - Y0}" fill="#3a2a5a" opacity="{0.10 if toi else 0}"/>')
    back = ''.join(s) + chair(170, 1, '#8a5a3c') + chair(910, -1, '#8a5a3c')
    front = R(230, 1330, 620, 40, '#9a6a44', 8, 8) + f'<path d="M280,1370 L280,1560 M800,1370 L800,1560" stroke="{INK}" stroke-width="16"/>'
    if st.get('an', True):
        for x, c in ((340, '#f3d27a'), (470, '#7fb069'), (600, '#d9734a'), (730, '#f3eee6')):
            front += f'<ellipse cx="{x}" cy="1322" rx="52" ry="16" fill="#fff" stroke="{INK}" stroke-width="5"/><ellipse cx="{x}" cy="1312" rx="34" ry="12" fill="{c}"/>'
        if not st.get('nguoi', False):
            front += ''.join(f'<path d="M{x - 12},1296 q-8,-16 0,-30 M{x + 12},1296 q8,-16 0,-30" stroke="#fff" stroke-width="4" fill="none" opacity="0"/>' for x in (340, 470))
    return back, front


def ttm(t, st):
    """Trung tâm thương mại: hành lang sáng, cửa hàng thời trang có túi xách trưng bày."""
    s = [f'<rect x="{X0}" y="{Y0}" width="{X1 - X0}" height="{Y1 - Y0}" fill="#f2efe9"/>',
         f'<rect x="{X0}" y="{Y0}" width="{X1 - X0}" height="300" fill="#dcd6cc"/>']
    for lx in range(-300, 1500, 300):
        s.append(f'<rect x="{lx}" y="230" width="180" height="18" rx="9" fill="#fffbe8"/>')
    # 2 mặt tiền cửa hàng
    for (x, w, name, col) in ((-320, 760, 'LUXE', '#2c2c34'), (520, 980, 'BELLA', '#8e1f33')):
        s.append(R(x, 380, w, 800, '#fbfaf7', 8) + R(x, 380, w, 110, col, 8))
        s.append(f'<text x="{x + w / 2}" y="455" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="54" fill="#fff" letter-spacing="10">{name}</text>')
        s.append(f'<rect x="{x + 30}" y="520" width="{w - 60}" height="620" fill="#cfe3ef" opacity="0.55" stroke="{INK}" stroke-width="6"/>')
        for k in range(int((w - 100) / 170)):
            bx = x + 70 + k * 170
            s.append(R(bx, 900, 130, 14, '#d8cbb5', 5) + poly([(bx + 15, 900), (bx + 115, 900), (bx + 105, 820), (bx + 25, 820)], ('#b03a2e', '#2f4f7f', '#d4a373', '#1f1f24')[k % 4], 6)
                     + f'<path d="M{bx + 40},822 q25,-50 50,0" fill="none" stroke="{INK}" stroke-width="6"/>')
    s.append(plant(460, 1180, 1.1))
    s.append(floor('#e4ddd2', '#cfc6b8', 1180, n=14))
    s.append(f'<ellipse cx="540" cy="1420" rx="700" ry="90" fill="#ffffff" opacity="0.35"/>')
    return ''.join(s), ''


BG3 = {'canho': canho, 'bep': bep, 'ttm': ttm}
