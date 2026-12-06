# Bối cảnh drama 2D – series TỔNG TÀI GIẢ NGHÈO (Tập 1). Dùng chung hàm vẽ của canh.py
import math, random
from canh import R, poly, floor, window, city, door, desk, chair, monitor, papers, plant, INK, X0, X1, Y0, Y1
from nv import character


def _wall(c1, c2, gid):
    return (f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/>'
            f'<stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect x="{X0}" y="{Y0}" width="{X1 - X0}" height="{Y1 - Y0}" fill="url(#{gid})"/>')


def rain(x, y, w, h, t, n=70, seed=5, col='#cfe3f5', op=0.55, ln=60):
    r = random.Random(seed)
    s = []
    for i in range(n):
        rx = x + r.random() * w; sp = 900 + r.random() * 500; ph = r.random()
        ry = y + ((ph * h + t * sp) % h)
        s.append(f'<path d="M{rx:.0f},{ry:.0f} l-10,{ln}" stroke="{col}" stroke-width="3" opacity="{op}" stroke-linecap="round"/>')
    return ''.join(s)


def xe(x, y, brake=0.0, lights=True):
    """Sedan đen bóng, không logo. (x,y) = điểm giữa gầm xe."""
    s = (f'<g transform="translate({x:.1f},{y:.1f})">'
         f'<ellipse cx="0" cy="8" rx="300" ry="18" fill="#000" opacity="0.35"/>'
         f'<path d="M-300,0 L-290,-70 Q-280,-100 -220,-108 L-150,-112 Q-90,-190 20,-192 Q130,-192 190,-118 L270,-104 Q305,-96 305,-60 L300,0 Z" fill="#15161c" stroke="{INK}" stroke-width="7"/>'
         f'<path d="M-130,-116 Q-80,-176 10,-178 L10,-116 Z" fill="#7d93a8" stroke="{INK}" stroke-width="5"/>'
         f'<path d="M30,-178 Q120,-176 168,-116 L30,-116 Z" fill="#7d93a8" stroke="{INK}" stroke-width="5"/>'
         f'<path d="M-260,-80 L260,-84" stroke="#ffffff" stroke-opacity="0.25" stroke-width="6"/>'
         f'<path d="M-10,-112 L-10,-20 M20,-112 L20,-20" stroke="#000" stroke-width="3" opacity="0.6"/>'
         f'<rect x="-40" y="-70" width="28" height="7" rx="3" fill="#888"/><rect x="40" y="-70" width="28" height="7" rx="3" fill="#888"/>'
         + (f'<path d="M280,-70 L304,-66 L302,-46 L278,-48 Z" fill="#fff3c4"/><path d="M302,-60 L560,-110 L560,10 L302,-46 Z" fill="#fff3c4" opacity="0.22"/>' if lights else '')
         + f'<rect x="-300" y="-72" width="18" height="22" rx="4" fill="#ff3b30" opacity="{0.4 + 0.6 * brake:.2f}"/>'
         + (f'<circle cx="-292" cy="-60" r="40" fill="#ff3b30" opacity="{0.25 * brake:.2f}"/>' if brake > 0 else '')
         + f'<circle cx="-185" cy="0" r="50" fill="#111" stroke="{INK}" stroke-width="6"/><circle cx="-185" cy="0" r="24" fill="#8a8f99"/>'
         f'<circle cx="185" cy="0" r="50" fill="#111" stroke="{INK}" stroke-width="6"/><circle cx="185" cy="0" r="24" fill="#8a8f99"/></g>')
    return s


def cafemua(t, st):
    """Quán cà phê ven đường, chiều mưa. Cửa kính lớn phía sau (x -320..720). st: xe=-1..1 (vị trí ô tô: 0 = đỗ giữa kính),
    brake, tien (tờ 500 nghìn trên bàn), toi (0..1 trời tối dần)."""
    s = [_wall('#6a4a3c', '#4d342a', 'cmw')]
    for row in range(0, 40):
        y = Y0 + row * 46; off = 0 if row % 2 else 50
        for col in range(-6, 16):
            x = X0 + off + col * 100
            s.append(f'<rect x="{x}" y="{y}" width="96" height="42" fill="#7d5340" opacity="{0.45 + 0.3 * ((row * 7 + col * 3) % 5) / 5:.2f}"/>')
    # khung kính + đường phố mưa
    gx, gy, gw, gh = -320, 330, 1040, 700
    street = [f'<rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" fill="#7b8794"/>']
    r = random.Random(9); bx = gx
    while bx < gx + gw:
        bw = r.randint(90, 170); bh = r.randint(260, 520)
        street.append(f'<rect x="{bx}" y="{gy + gh - 230 - bh}" width="{bw}" height="{bh}" fill="{r.choice(["#5d6874", "#66717e", "#55606b"])}"/>')
        for wy in range(gy + gh - 230 - bh + 20, gy + gh - 250, 44):
            for wx in range(bx + 14, bx + bw - 20, 34):
                street.append(f'<rect x="{wx}" y="{wy}" width="16" height="22" fill="{"#ffd98a" if r.random() < 0.3 else "#8995a3"}" opacity="0.8"/>')
        bx += bw + 8
    street.append(f'<rect x="{gx}" y="{gy + gh - 230}" width="{gw}" height="60" fill="#8a8f96"/>')            # vỉa hè
    street.append(f'<rect x="{gx}" y="{gy + gh - 170}" width="{gw}" height="170" fill="#3d434b"/>')           # mặt đường ướt
    for i in range(8):
        street.append(f'<rect x="{gx + 40 + i * 140}" y="{gy + gh - 90}" width="70" height="8" fill="#e8e8e8" opacity="0.5"/>')
    # phản chiếu đèn trên đường ướt
    for i in range(6):
        street.append(f'<rect x="{gx + 60 + i * 170}" y="{gy + gh - 168}" width="10" height="{60 + 20 * math.sin(t * 2 + i)}" fill="#ffd98a" opacity="0.25"/>')
    xv = st.get('xe', -2)
    if xv > -1.8:
        street.append(xe(gx + gw / 2 + xv * 900, gy + gh - 40, brake=st.get('brake', 0)))
    street.append(rain(gx, gy, gw, gh, t, n=90, seed=3))
    street.append(f'<rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" fill="#1b2a3a" opacity="{0.25 + 0.3 * st.get("toi", 0):.2f}"/>')
    s.append(f'<clipPath id="cmk"><rect x="{gx}" y="{gy}" width="{gw}" height="{gh}"/></clipPath><g clip-path="url(#cmk)">{"".join(street)}</g>')
    # giọt nước chảy trên kính
    rr = random.Random(4)
    for i in range(26):
        dx = gx + 20 + rr.random() * (gw - 40); sp = 30 + rr.random() * 60
        dy = gy + ((rr.random() * gh + t * sp) % gh)
        s.append(f'<path d="M{dx:.0f},{dy - 40:.0f} L{dx:.0f},{dy:.0f}" stroke="#e8f4ff" stroke-width="3" opacity="0.45"/><circle cx="{dx:.0f}" cy="{dy:.0f}" r="5" fill="#e8f4ff" opacity="0.6"/>')
    s.append(f'<rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" fill="none" stroke="{INK}" stroke-width="14"/>')
    for px in (gx + gw / 3, gx + 2 * gw / 3):
        s.append(f'<rect x="{px - 7:.0f}" y="{gy}" width="14" height="{gh}" fill="#3a2a22" stroke="{INK}" stroke-width="4"/>')
    s.append(f'<text x="{gx + gw / 2:.0f}" y="{gy + 90}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="54" fill="#ffffff" opacity="0.18" transform="scale(-1,1) translate({-2 * (gx + gw / 2):.0f},0)">CÀ PHÊ GÓC PHỐ</text>')
    # đèn treo
    for lx in (120, 560, 1180):
        s.append(f'<path d="M{lx},{Y0} L{lx},520" stroke="{INK}" stroke-width="6"/>' + poly([(lx - 60, 590), (lx + 60, 590), (lx + 30, 520), (lx - 30, 520)], '#2c2c2c', 6)
                 + f'<ellipse cx="{lx}" cy="598" rx="50" ry="14" fill="#ffd98a"/><circle cx="{lx}" cy="700" r="230" fill="#ffd98a" opacity="0.10"/>')
    s.append(R(840, 760, 520, 24, '#4a2f22', 6))
    for i, c in enumerate(('#e8d6b0', '#7fb069', '#d9734a', '#f2c14e')):
        s.append(R(870 + i * 120, 680, 56, 80, c, 5, 8))
    s.append(plant(1320, 1180, 1.2))
    s.append(f'<rect x="{X0}" y="1080" width="{X1 - X0}" height="100" fill="#4a2f22"/>')
    s.append(floor('#5e4134', '#45302a', 1180))
    s.append(f'<rect x="{X0}" y="{Y0}" width="{X1 - X0}" height="{Y1 - Y0}" fill="#1b2a3a" opacity="{0.10 + 0.15 * st.get("toi", 0):.2f}"/>')
    back = ''.join(s) + chair(300, 1, '#3b2519') + chair(800, -1, '#3b2519')
    front = (f'<ellipse cx="550" cy="1340" rx="280" ry="38" fill="#e9dcc3" stroke="{INK}" stroke-width="8"/>'
             f'<path d="M550,1378 L550,1540 M460,1555 L640,1555" stroke="{INK}" stroke-width="18" stroke-linecap="round"/>')
    for cx in (440, 660):
        front += (f'<path d="M{cx - 30},1290 L{cx + 30},1290 L{cx + 24},1336 L{cx - 24},1336 Z" fill="#fff" stroke="{INK}" stroke-width="5"/>'
                  f'<ellipse cx="{cx}" cy="1290" rx="30" ry="7" fill="#6b3f22" stroke="{INK}" stroke-width="4"/>'
                  f'<path d="M{cx + 28},1300 q20,6 0,24" fill="none" stroke="{INK}" stroke-width="5"/>')
    if st.get('tien'):
        front += (f'<g transform="translate(540,1318) rotate(-9)"><rect x="-75" y="-22" width="150" height="62" rx="4" fill="#7ed0d6" stroke="{INK}" stroke-width="5"/>'
                  f'<text x="0" y="18" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="24" fill="#16525a">500.000</text></g>')
    return back, front


def chutich(t, st):
    """Phòng chủ tịch tầng 39, đêm. Vách kính (x 140..1480) nhìn xuống thành phố; tường gỗ bên trái có ảnh ba và logo."""
    s = [_wall('#2a2420', '#1c1714', 'ctw')]
    s.append(f'<clipPath id="ctk"><rect x="140" y="250" width="1340" height="930"/></clipPath><g clip-path="url(#ctk)">'
             + city(140, 250, 1340, 930, t, day=False, seed=77)
             + f'<rect x="140" y="250" width="1340" height="930" fill="#0b1330" opacity="0.25"/>'
             + ''.join(f'<circle cx="{200 + i * 130}" cy="{1120 + 10 * math.sin(i)}" r="3" fill="#ffd27a" opacity="{0.5 + 0.5 * math.sin(t * 3 + i):.2f}"/>' for i in range(10))
             + '</g>')
    s.append(f'<rect x="140" y="250" width="1340" height="930" fill="none" stroke="{INK}" stroke-width="14"/>')
    for px in (590, 1040):
        s.append(f'<rect x="{px - 6}" y="250" width="12" height="930" fill="#3a3a44" stroke="{INK}" stroke-width="3"/>')
    s.append('<path d="M180,280 L420,280 L180,700 Z" fill="#ffffff" opacity="0.05"/>')
    # tường gỗ trái
    s.append(R(X0, 160, 540, 1020, '#5a3a26', 9))
    for i in range(6):
        s.append(f'<rect x="{X0 + 20 + i * 86}" y="180" width="70" height="980" fill="#6b4630" opacity="0.6"/>')
    s.append(f'<text x="-130" y="300" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="64" fill="#e8c34a" letter-spacing="6">VẠN PHÁT</text>')
    s.append('<path d="M-300,330 L40,330" stroke="#e8c34a" stroke-width="5"/>')
    # ảnh ba
    s.append(R(-280, 400, 300, 380, '#c9a14a', 10, 6) + '<rect x="-258" y="422" width="256" height="336" fill="#d9cfbd"/>')
    s.append(f'<clipPath id="ctb"><rect x="-258" y="422" width="256" height="336"/></clipPath><g clip-path="url(#ctb)">'
             + character('BA', -125, 1180, H=110, expr='neutral', tag=False) + '<rect x="-258" y="422" width="256" height="336" fill="#a08050" opacity="0.18"/></g>')
    s.append('<path d="M-210,800 L-50,800" stroke="#1a1414" stroke-width="10"/><path d="M-200,790 L-60,790" stroke="#e8c34a" stroke-width="4"/>')
    if st.get('nen'):
        s.append(f'<circle cx="-130" cy="590" r="{230 + 10 * math.sin(t * 2):.0f}" fill="#ffd98a" opacity="0.10"/>')
    s.append(floor('#2e2a2a', '#1f1b1b', 1180))
    s.append('<ellipse cx="600" cy="1480" rx="620" ry="110" fill="#5a1f24" opacity="0.5"/>')
    s.append(f'<rect x="{X0}" y="{Y0}" width="{X1 - X0}" height="{Y1 - Y0}" fill="#0b1330" opacity="0.18"/>')
    back = ''.join(s)
    back += (f'<path d="M920,1400 L905,1040 Q1010,1000 1115,1040 L1100,1400 Z" fill="#141418" stroke="{INK}" stroke-width="8"/>'
             f'<rect x="920" y="1390" width="180" height="34" rx="10" fill="#141418" stroke="{INK}" stroke-width="7"/>')
    front = ''
    if st.get('ban', True):
        front = (R(720, 1420, 640, 40, '#3b2416', 9, 6) + R(740, 1460, 600, 120, '#2a1a10', 9)
                 + R(820, 1386, 200, 36, '#1a1a1a', 5, 4) + '<text x="920" y="1412" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="20" fill="#e8c34a">CHỦ TỊCH</text>'
                 + monitor(1220, 1420, s=0.7) + f'<path d="M1080,1416 l40,-6 l10,6 Z" fill="#e8c34a"/>')
    return back, front


def sanh(t, st):
    """Sảnh chi nhánh Thành Phát. Thang máy trái (st lift 0..1), quầy lễ tân giữa-phải (lớp trước), cột phải (st cot).
    st: toi (0..1 buổi tối, đèn tắt bớt)."""
    toi = st.get('toi', 0)
    s = [_wall('#efe8dc', '#ddd2c0', 'shw')]
    for i in range(-4, 12):
        s.append(f'<rect x="{i * 140}" y="240" width="136" height="940" fill="#e6ddcc" opacity="0.6"/>')
    s.append(R(300, 600, 840, 120, '#20304f', 6, 10))
    s.append('<text x="720" y="672" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="58" fill="#e8c34a" letter-spacing="8">VẠN PHÁT</text>'
             '<text x="720" y="706" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="24" fill="#fff" letter-spacing="4">CHI NHÁNH THÀNH PHÁT</text>')
    # thang máy
    op = st.get('lift', 0.0)
    s.append(R(-330, 560, 480, 630, '#b9bfc6', 9))
    s.append(f'<rect x="-310" y="580" width="440" height="600" fill="#fff6dc"/>')
    wl = 220 * (1 - op)
    s.append(R(-310, 580, round(wl, 1), 600, '#c9ced4', 6) + R(round(130 - wl, 1), 580, round(wl, 1), 600, '#c9ced4', 6))
    s.append(R(-200, 492, 220, 54, '#222', 5, 6) + f'<text x="-90" y="532" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="32" fill="#ff5a4f">{"▼ 1" if op > 0.05 else "▼ 3"}</text>')
    s.append(R(170, 780, 36, 80, '#555', 5, 8) + '<circle cx="188" cy="806" r="8" fill="#ffd34d"/><circle cx="188" cy="836" r="8" fill="#ffd34d"/>')
    s.append(plant(330, 1180, 1.3))
    s.append(plant(1400, 1180, 1.3))
    # sàn đá bóng + phản chiếu
    s.append(f'<rect x="{X0}" y="1180" width="{X1 - X0}" height="{Y1 - 1180}" fill="#d9d4cb"/>')
    for i in range(-8, 18):
        s.append(f'<path d="M{540 + i * 120},1180 L{540 + i * 300},{Y1}" stroke="#bdb6aa" stroke-width="3"/>')
    for yy in (1260, 1380, 1540):
        s.append(f'<path d="M{X0},{yy} L{X1},{yy}" stroke="#bdb6aa" stroke-width="3"/>')
    s.append('<rect x="-310" y="1180" width="440" height="160" fill="#fff6dc" opacity="0.18"/>')
    if st.get('uot'):
        s.append('<ellipse cx="560" cy="1500" rx="200" ry="34" fill="#9fd7ff" opacity="0.35"/>')
    for lx in (0, 450, 900, 1350):
        on = 1 - toi * (0.0 if lx == 900 else 0.85)
        s.append(f'<ellipse cx="{lx}" cy="250" rx="80" ry="16" fill="#fffbe8" opacity="{on:.2f}" stroke="{INK}" stroke-width="4"/>'
                 f'<path d="M{lx - 120},266 L{lx + 120},266 L{lx + 230},1180 L{lx - 230},1180 Z" fill="#fffbe8" opacity="{0.10 * on:.2f}"/>')
    if toi:
        s.append(f'<rect x="{X0}" y="{Y0}" width="{X1 - X0}" height="{Y1 - Y0}" fill="#101830" opacity="{0.42 * toi:.2f}"/>')
        s.append('<circle cx="900" cy="1200" r="420" fill="#ffd98a" opacity="0.08"/>')
    back = ''.join(s)
    # quầy lễ tân (che dưới thắt lưng người đứng sau quầy x 650..1150)
    front = (R(600, 1250, 600, 50, '#e8e2d6', 9, 8) + R(620, 1300, 560, 280, '#20304f', 9)
             + '<text x="900" y="1430" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="40" fill="#e8c34a" letter-spacing="5">LỄ TÂN</text>'
             + '<path d="M660,1470 L1140,1470" stroke="#e8c34a" stroke-width="4"/>'
             + R(1020, 1206, 80, 46, '#2b2f36', 5, 6) + '<path d="M760,1250 l30,-40 l30,40" fill="#7fb069" stroke="#1a1414" stroke-width="4"/>')
    if st.get('cot'):
        front += (R(1330, 200, 170, 1400, '#cfc6b6', 9) + '<rect x="1350" y="200" width="30" height="1400" fill="#fff" opacity="0.35"/>'
                  + f'<rect x="1330" y="200" width="170" height="1400" fill="#101830" opacity="{0.4 * toi:.2f}"/>')
    return back, front


BG4 = {'cafemua': cafemua, 'chutich': chutich, 'sanh': sanh}
