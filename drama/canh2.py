# Bối cảnh drama 2D – phần 2 (tập 6–10). Dùng chung hàm vẽ của canh.py
import math, random
from canh import R, poly, floor, window, door, desk, chair, monitor, papers, plant, INK, X0, X1, Y0, Y1


def wall(c1, c2, gid):
    return (f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/>'
            f'<stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect x="{X0}" y="{Y0}" width="{X1 - X0}" height="{Y1 - Y0}" fill="url(#{gid})"/>')


def lamp_wall(x, y, warm='#ffd98a'):
    return (f'<path d="M{x - 26},{y} L{x + 26},{y} L{x + 18},{y + 40} L{x - 18},{y + 40} Z" fill="#f3e6c4" stroke="{INK}" stroke-width="5"/>'
            f'<circle cx="{x}" cy="{y + 60}" r="170" fill="{warm}" opacity="0.13"/>')


def chungcu(t, st):
    """Hành lang chung cư buổi tối: dãy cửa căn hộ có số."""
    s = [wall('#5b5068', '#7a6a78', 'ccw')]
    for i, (x, so) in enumerate(((-260, '1206'), (300, '1208'), (860, '1210'))):
        op = st.get('door', 0.0) if so == '1208' else 0.0
        s.append(door(x, 560, 300, 620, op, col='#5a3d2e', glass=False, light='#ffe9b8'))
        s.append(R(x + 100, 480, 100, 48, '#d4af37', 5, 6) + f'<text x="{x + 150}" y="516" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="30" fill="{INK}">{so}</text>')
        s.append(lamp_wall(x - 40, 420))
    s.append(f'<rect x="{X0}" y="1180" width="{X1 - X0}" height="{Y1 - 1180}" fill="#6e3b3b"/>'
             f'<rect x="{X0}" y="1180" width="{X1 - X0}" height="14" fill="#4a2626"/>')
    for i in range(-6, 16):
        s.append(f'<path d="M{540 + i * 120},1194 L{540 + i * 340},{Y1}" stroke="#5a2f2f" stroke-width="4" opacity="0.6"/>')
    s.append(f'<rect x="{X0}" y="{Y0}" width="{X1 - X0}" height="{Y1 - Y0}" fill="#1a1030" opacity="0.18"/>')
    return ''.join(s), ''


def phong(t, st):
    """Phòng làm việc riêng (Minh) – st['gd']=True: phòng giám đốc. Bàn ở giữa, ghế sau bàn."""
    gd = st.get('gd')
    s = [wall('#e9e1d4', '#d6cbb8', 'pw') if not gd else wall('#d9d2c6', '#bfb3a0', 'pw')]
    s.append(window(560, 330, 760, 640, t, day=st.get('day', True), seed=41, panes=3))
    if st.get('chieu'):
        s.append('<rect x="560" y="330" width="760" height="640" fill="#ff9a3c" opacity="0.35"/>')
    # kệ sách bên trái
    s.append(R(-280, 380, 560, 760, '#7a5236', 9))
    for r in range(4):
        y = 420 + r * 180
        s.append(f'<rect x="-262" y="{y + 150}" width="524" height="16" fill="#5a3a24"/>')
        rr = random.Random(r + (7 if gd else 0))
        x = -250
        while x < 250:
            w = rr.randint(18, 40)
            s.append(f'<rect x="{x}" y="{y + 150 - rr.randint(90, 140)}" width="{w}" height="{150}" fill="{rr.choice(["#b03a2e", "#2e86c1", "#d4ac0d", "#239b56", "#7d3c98", "#e8e0d0"])}" stroke="{INK}" stroke-width="3"/>')
            x += w + rr.randint(2, 8)
    if gd:
        s.append(R(700, 210, 380, 80, '#2c2c34', 6, 6) + '<text x="890" y="262" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="34" fill="#FFD400">GIÁM ĐỐC</text>')
    if st.get('bien'):
        s.append(R(640, 210, 520, 80, '#20304f', 6, 6) + f'<text x="900" y="264" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="34" fill="#e8c34a">{st["bien"]}</text>')
    s.append(floor('#8a6f5c' if not gd else '#6f5a4c', '#6b5444', 1180))
    s.append(f'<ellipse cx="560" cy="1520" rx="560" ry="110" fill="#a33b3b" opacity="{0.35 if gd else 0.0}"/>')
    back = ''.join(s) + chair(560, 1, '#2a2a30') if False else ''.join(s)
    # ghế giám đốc lưng cao phía sau
    back += (f'<path d="M470,1400 L460,1060 Q560,1020 660,1060 L650,1400 Z" fill="#26262c" stroke="{INK}" stroke-width="8"/>'
             f'<rect x="470" y="1390" width="180" height="34" rx="10" fill="#26262c" stroke="{INK}" stroke-width="7"/>')
    dcol, ddark = ('#6b4228', '#4e2f1c') if gd else ('#a77a52', '#7c5638')
    front = (R(250, 1400, 620, 40, dcol, 9, 6) + R(270, 1440, 580, 140, ddark, 9)
             + monitor(700, 1400, s=0.8) + papers(300, 1382) + R(420, 1366, 150, 34, '#2c2c34', 5, 4)
             + f'<text x="495" y="1391" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="16" fill="#FFD400">{st.get("ten") or ("GĐ TUẤN" if gd else "TP. MINH")}</text>')
    if st.get('tu'):   # tủ hồ sơ 3 ngăn (tủ số ba = ngăn dưới) – vẽ trong lớp sau
        tx = 1040
        back += R(tx, 820, 300, 370, '#b9c0c8', 8, 6)
        for i in range(3):
            y = 840 + i * 115
            op = st.get('tu_mo', 0.0) if i == 2 else 0.0
            back += R(tx + 18 - 30 * op, y, 264, 100, '#cfd5dc', 6, 4) + f'<rect x="{tx + 125 - 30 * op:.0f}" y="{y + 40}" width="50" height="12" rx="4" fill="#1a1414"/>'
            back += f'<text x="{tx + 60 - 30 * op:.0f}" y="{y + 60}" font-family="Montserrat" font-weight="900" font-size="34" fill="#20304f">{i + 1}</text>'
    if st.get('ngan') is not None and st.get('ngan') is not False:   # ngăn bàn hé mở, lộ góc hồ sơ đỏ
        o = float(st.get('ngan') or 0)
        front += R(560, 1452, 260 + 40 * o, 60, '#5e3e26', 6, 4) + f'<rect x="{640 + 20 * o:.0f}" y="1476" width="70" height="10" rx="4" fill="#d4af37"/>'
        if o > 0.2:
            front += f'<path d="M{575 + 40 * o:.0f},1452 L{575 + 40 * o:.0f},1436 L{700 + 40 * o:.0f},1436 L{700 + 40 * o:.0f},1452 Z" fill="#c0392b" stroke="#1a1414" stroke-width="4"/>'
    if st.get('hoso'):
        front += R(330, 1372, 170, 30, '#c0392b', 6, 4) + '<rect x="345" y="1352" width="140" height="22" fill="#fbf8f0" stroke="#1a1414" stroke-width="4"/>'
    return back, front


def wc(t, st):
    """Nhà vệ sinh nữ: gương lớn, bồn rửa, gạch men."""
    s = [f'<rect x="{X0}" y="{Y0}" width="{X1 - X0}" height="{Y1 - Y0}" fill="#e7eef0"/>']
    for r in range(0, 40):
        for c in range(-6, 20):
            s.append(f'<rect x="{X0 + c * 110}" y="{Y0 + r * 110}" width="106" height="106" fill="#dfe8ea" stroke="#c8d3d6" stroke-width="3"/>')
    # gương dài phía sau bồn
    s.append(R(-150, 520, 1380, 560, '#bcd6e0', 10, 14))
    s.append('<path d="M-60,560 L120,560 L-60,800 Z" fill="#ffffff" opacity="0.35"/><path d="M700,560 L800,560 L560,1040 L460,1040 Z" fill="#ffffff" opacity="0.25"/>')
    for x in (60, 480, 900):
        s.append(lamp_wall(x, 430, '#fff6dc'))
    s.append(floor('#cfd8dc', '#b0bec5', 1180))
    s.append(f'<rect x="{X0}" y="{Y0}" width="{X1 - X0}" height="{Y1 - Y0}" fill="#7fd3ff" opacity="0.05"/>')
    back = ''.join(s)
    front = (R(-200, 1300, 1480, 50, '#f2f2f2', 9, 8) + R(-180, 1350, 1440, 220, '#d9dee0', 9))
    for x in (120, 540, 960):
        front += (f'<ellipse cx="{x}" cy="1318" rx="110" ry="20" fill="#ffffff" stroke="{INK}" stroke-width="6"/>'
                  f'<path d="M{x - 10},1300 L{x - 10},1250 Q{x - 10},1235 {x + 20},1235 L{x + 40},1235" fill="none" stroke="#9aa3ad" stroke-width="12" stroke-linecap="round"/>')
    return back, front


def canholan(t, st):
    """Căn hộ của Lan: giường bên trái, bàn làm việc + laptop bên phải, cửa sổ đêm."""
    dem = st.get('dem', True)
    s = [wall('#3e3a5c', '#5a4f6e', 'clw') if dem else wall('#efe3d0', '#ddcdb4', 'clw')]
    s.append(window(380, 360, 560, 600, t, day=not dem, seed=51, panes=2))
    s.append(f'<path d="M360,340 Q500,320 520,980 L360,980 Z" fill="#d98c8c" stroke="{INK}" stroke-width="6"/>'
             f'<path d="M960,340 Q820,320 800,980 L960,980 Z" fill="#d98c8c" stroke="{INK}" stroke-width="6"/>')
    s.append(R(1060, 560, 200, 260, '#f3ead8', 7) + '<path d="M1080,800 L1130,700 L1170,760 L1240,680 L1240,800 Z" fill="#7fb069"/>')
    s.append(floor('#7b5e4c', '#634a3b', 1180))
    s.append(f'<rect x="{X0}" y="{Y0}" width="{X1 - X0}" height="{Y1 - Y0}" fill="#0b0b30" opacity="{0.22 if dem else 0}"/>')
    # đèn ngủ
    s.append(f'<circle cx="-40" cy="1120" r="230" fill="#ffd98a" opacity="0.18"/>' + poly([(-80, 1090), (0, 1090), (-14, 1030), (-66, 1030)], '#f6e3b4', 6)
             + R(-100, 1090, 120, 200, '#8a5a3c', 7))
    back = ''.join(s)
    bed = st.get('giuong', True)
    front = ''
    if bed:
        back += R(-330, 1100, 120, 460, '#6b4a36', 9, 10)   # đầu giường
        front = (R(-300, 1380, 620, 120, '#f3eee6', 9, 20) + R(-300, 1480, 620, 90, '#8a6a52', 9, 6)
                 + R(-200, 1350, 160, 50, '#ffffff', 7, 20) + f'<path d="M0,1390 Q160,1350 320,1392 L320,1440 L0,1440 Z" fill="#c7b8e0" stroke="{INK}" stroke-width="7"/>')
    if st.get('ban', True):
        front += (R(640, 1400, 520, 36, '#c99a6b', 8, 4) + R(660, 1436, 480, 140, '#8f6a45', 8)
                  + f'<path d="M780,1400 L960,1400 L990,1290 L810,1290 Z" fill="#9aa3ad" stroke="{INK}" stroke-width="7"/>'
                  + f'<path d="M818,1298 L982,1298 L958,1392 L800,1392 Z" fill="#cfe8ff" opacity="{0.6 + 0.2 * math.sin(t * 2):.2f}"/>'
                  + f'<circle cx="890" cy="1340" r="200" fill="#bfe6ff" opacity="0.12"/>')
    return back, front


def mayin(t, st):
    """Khu máy in + máy pha cà phê trong văn phòng."""
    s = [wall('#eef1f4', '#dfe4ea', 'miw')]
    s.append(window(600, 330, 760, 600, t, day=True, seed=61, panes=3))
    s.append(R(-260, 420, 520, 140, '#ffffff', 6, 8) + '<text x="0" y="505" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="44" fill="#2f4f7f">PANTRY</text>')
    s.append(plant(1330, 1180, 1.0))
    s.append(floor('#b9a89a', '#8d7b6d', 1180))
    back = ''.join(s)
    # quầy + máy cà phê bên trái, máy in bên phải
    front = (R(-300, 1250, 560, 40, '#cfd6dd', 8, 4) + R(-280, 1290, 520, 280, '#aab4bf', 8)
             + R(-200, 1080, 150, 170, '#2c2c34', 7, 10) + R(-180, 1120, 110, 40, '#555', 5, 6) + '<circle cx="-125" cy="1200" r="16" fill="#e74c3c"/>'
             + f'<path d="M-140,1250 L-110,1250 L-112,1230 L-138,1230 Z" fill="#fff" stroke="{INK}" stroke-width="4"/>'
             + R(60, 1150, 120, 100, '#e8f4ff', 6, 10))
    front += (R(820, 1180, 420, 190, '#e6e9ed', 9, 12) + R(840, 1150, 380, 40, '#cfd4da', 7, 6)
              + R(860, 1370, 380, 200, '#b8bfc7', 9) + R(900, 1250, 200, 18, '#2c2c34', 5)
              + f'<rect x="920" y="{1240 - 20 * (0.5 + 0.5 * math.sin(t * 3)):.0f}" width="160" height="30" fill="#fbf8f0" stroke="{INK}" stroke-width="4"/>'
              + '<circle cx="1190" cy="1210" r="10" fill="#2ecc71"/>')
    return back, front


def quanan(t, st):
    """Quán ăn nhỏ: tường gạch men, bảng thực đơn, quạt trần, bàn inox."""
    s = [f'<rect x="{X0}" y="{Y0}" width="{X1 - X0}" height="{Y1 - Y0}" fill="#f3e2c6"/>',
         f'<rect x="{X0}" y="760" width="{X1 - X0}" height="420" fill="#e7cfa6"/>']
    for c in range(-6, 20):
        s.append(f'<path d="M{X0 + c * 90},760 L{X0 + c * 90},1180" stroke="#d6b98d" stroke-width="3"/>')
    s.append(R(320, 360, 440, 300, '#2f4a3a', 9, 8))
    for i, txt in enumerate(('PHỞ BÒ', 'CƠM RANG', 'BÚN CHẢ', 'TRÀ ĐÁ')):
        s.append(f'<text x="350" y="{420 + i * 62}" font-family="Montserrat" font-weight="800" font-size="34" fill="#f5f0e0">{txt}</text>'
                 f'<text x="730" y="{420 + i * 62}" text-anchor="end" font-family="Montserrat" font-weight="700" font-size="30" fill="#FFD400">{(45, 40, 40, 5)[i]}K</text>')
    a = t * 8
    s.append(f'<path d="M1060,{Y0} L1060,330" stroke="{INK}" stroke-width="6"/><circle cx="1060" cy="340" r="22" fill="#666" stroke="{INK}" stroke-width="5"/>'
             + ''.join(f'<ellipse cx="{1060 + 110 * math.cos(a + k * 2.09):.0f}" cy="{340 + 14 * math.sin(a + k * 2.09):.0f}" rx="100" ry="12" fill="#888" opacity="0.7"/>' for k in range(3)))
    s.append(window(-280, 380, 520, 560, t, day=True, seed=71, panes=2))
    s.append(floor('#c7b49a', '#a8957b', 1180))
    back = ''.join(s) + chair(250, 1, '#b03a2e') + chair(830, -1, '#b03a2e')
    front = (R(250, 1320, 580, 36, '#d9dde0', 8, 6) + f'<path d="M300,1356 L300,1560 M780,1356 L780,1560" stroke="{INK}" stroke-width="16"/>'
             + f'<path d="M420,1290 L470,1290 L465,1320 L425,1320 Z" fill="#f6e3b4" stroke="{INK}" stroke-width="5"/>'
             + f'<path d="M610,1290 L660,1290 L655,1320 L615,1320 Z" fill="#f6e3b4" stroke="{INK}" stroke-width="5"/>')
    if st.get('dt_ban'):
        front += f'<g transform="translate(540,1310) rotate(-6)">' + R(-36, -14, 72, 26, '#1e1e1e', 5, 6) + '<rect x="-30" y="-9" width="60" height="16" rx="3" fill="#bfe6ff"/></g>'
    return back, front


def baixe(t, st):
    """Bãi đỗ xe tầng hầm buổi chiều: cột bê tông, vạch kẻ, ô tô."""
    s = [f'<rect x="{X0}" y="{Y0}" width="{X1 - X0}" height="{Y1 - Y0}" fill="#6f747a"/>',
         f'<rect x="{X0}" y="{Y0}" width="{X1 - X0}" height="300" fill="#5a5e63"/>']
    for x in range(-300, 1500, 420):
        s.append(f'<rect x="{x}" y="{Y0}" width="110" height="1500" fill="#8e9399" stroke="{INK}" stroke-width="7"/>'
                 f'<rect x="{x}" y="900" width="110" height="60" fill="#f1c40f"/><rect x="{x}" y="960" width="110" height="60" fill="#2c2c2c"/>')
    for lx in range(-200, 1500, 360):
        s.append(f'<rect x="{lx}" y="300" width="160" height="16" fill="#fffbe8"/><path d="M{lx - 60},316 L{lx + 220},316 L{lx + 330},1180 L{lx - 170},1180 Z" fill="#fffbe8" opacity="0.06"/>')
    s.append(R(140, 520, 260, 90, '#2e7d32', 6, 6) + '<text x="270" y="580" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="40" fill="#fff">B1 → EXIT</text>')
    s.append(floor('#585c61', '#43464a', 1180))
    for x in range(-300, 1500, 300):
        s.append(f'<path d="M{x},1200 L{x - 120},1700" stroke="#e8e8e8" stroke-width="8" opacity="0.7"/>')
    # ô tô phía sau
    for (x, col) in ((-120, '#c0392b'), (980, '#2e86c1')):
        s.append(f'<path d="M{x},1150 L{x + 40},1040 Q{x + 120},990 {x + 260},990 Q{x + 360},990 {x + 420},1050 L{x + 470},1150 Z" fill="{col}" stroke="{INK}" stroke-width="8"/>'
                 f'<path d="M{x + 80},1050 Q{x + 140},1010 {x + 250},1010 L{x + 250},1060 Z" fill="#bfe6ff" stroke="{INK}" stroke-width="5"/>'
                 f'<rect x="{x - 10}" y="1140" width="490" height="60" rx="16" fill="{col}" stroke="{INK}" stroke-width="8"/>'
                 f'<circle cx="{x + 90}" cy="1205" r="44" fill="#222" stroke="{INK}" stroke-width="6"/><circle cx="{x + 380}" cy="1205" r="44" fill="#222" stroke="{INK}" stroke-width="6"/>')
    s.append(f'<rect x="{X0}" y="{Y0}" width="{X1 - X0}" height="{Y1 - Y0}" fill="#ff9a3c" opacity="0.06"/>')
    return ''.join(s), ''


BG2 = {'chungcu': chungcu, 'phong': phong, 'wc': wc, 'canholan': canholan, 'mayin': mayin, 'quanan': quanan, 'baixe': baixe}
