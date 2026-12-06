# Màn hình / thẻ đồ họa cho TỔNG TÀI GIẢ NGHÈO (lớp phủ 1080x1920, trong vùng an toàn x 80..1000, y 380..1300)
from dienthoai import esc
from nv import character, INK


def _al(tl, a=0.3):
    return min(1.0, tl / a)


def bao_cao(tl, k=None):
    """Máy tính bảng: báo cáo 3 quý chi nhánh Thành Phát – doanh thu tăng, tiền về công ty giảm."""
    al = _al(tl); g = min(1.0, tl / 1.6) if k is None else k
    s = [f'<g opacity="{al:.2f}" transform="translate(54,{(1 - al) * 60 - 20:.0f}) scale(0.9)">',
         f'<rect x="120" y="420" width="840" height="900" rx="40" fill="#1e2230" stroke="{INK}" stroke-width="10"/>',
         '<rect x="150" y="450" width="780" height="840" rx="16" fill="#f4f7fb"/>',
         '<text x="540" y="520" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="38" fill="#20304f">CHI NHÁNH THÀNH PHÁT</text>',
         '<text x="540" y="566" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="28" fill="#6b7380">Báo cáo 3 quý gần nhất</text>',
         '<path d="M200,1150 L900,1150" stroke="#9aa3ad" stroke-width="4"/>']
    dt = (220, 300, 390); tv = (230, 170, 110)
    for i in range(3):
        x = 240 + i * 230
        h1 = dt[i] * g; h2 = tv[i] * g
        s.append(f'<rect x="{x}" y="{1150 - h1:.0f}" width="70" height="{h1:.0f}" fill="#3d7bd6" stroke="{INK}" stroke-width="4"/>')
        s.append(f'<rect x="{x + 84}" y="{1150 - h2:.0f}" width="70" height="{h2:.0f}" fill="#d64545" stroke="{INK}" stroke-width="4"/>')
        s.append(f'<text x="{x + 77}" y="1196" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="30" fill="#20304f">Quý {i + 1}</text>')
    if g > 0.9:
        s.append('<path d="M260,900 L760,700" stroke="#3d7bd6" stroke-width="10" marker-end="none"/><path d="M760,700 l-46,-2 l30,34 Z" fill="#3d7bd6"/>'
                 '<path d="M350,880 L850,1010" stroke="#d64545" stroke-width="10"/><path d="M850,1010 l-30,-34 l-12,44 Z" fill="#d64545"/>')
    s.append('<rect x="200" y="1225" width="30" height="30" fill="#3d7bd6"/><text x="244" y="1250" font-family="Montserrat" font-weight="700" font-size="28" fill="#20304f">Doanh thu</text>'
             '<rect x="540" y="1225" width="30" height="30" fill="#d64545"/><text x="584" y="1250" font-family="Montserrat" font-weight="700" font-size="28" fill="#20304f">Tiền về công ty</text>')
    s.append('</g>')
    return ''.join(s)


def ho_so(tl, ten='PHẠM VĂN HÙNG', chuc='Trưởng phòng kinh doanh', who='HUNG', col='#c0392b'):
    """Thẻ hồ sơ nhân sự trên máy tính bảng."""
    al = _al(tl)
    sc = 0.9 + 0.1 * al
    face = character(who, 330, 1600, H=150, expr='smirk', tag=False)
    return (f'<g opacity="{al:.2f}" transform="translate(540,860) scale({sc:.3f}) translate(-540,-860)">'
            f'<rect x="130" y="560" width="820" height="600" rx="30" fill="#fbfaf6" stroke="{INK}" stroke-width="10"/>'
            f'<rect x="130" y="560" width="820" height="90" rx="30" fill="{col}"/><rect x="130" y="620" width="820" height="30" fill="{col}"/>'
            '<text x="540" y="622" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="36" fill="#fff" letter-spacing="4">HỒ SƠ NHÂN SỰ</text>'
            f'<clipPath id="hsk"><rect x="180" y="690" width="300" height="380" rx="16"/></clipPath><rect x="180" y="690" width="300" height="380" rx="16" fill="#dfe6ee"/>'
            f'<g clip-path="url(#hsk)">{face}</g><rect x="180" y="690" width="300" height="380" rx="16" fill="none" stroke="{INK}" stroke-width="6"/>'
            f'<text x="510" y="790" font-family="Montserrat" font-weight="900" font-size="38" fill="#20304f">{esc(ten.split()[0])} {esc(" ".join(ten.split()[1:-1]))}</text>'
            f'<text x="510" y="846" font-family="Montserrat" font-weight="900" font-size="54" fill="{col}">{esc(ten.split()[-1])}</text>'
            f'<text x="510" y="920" font-family="Montserrat" font-weight="700" font-size="28" fill="#4a5260">{esc(chuc)}</text>'
            '<text x="510" y="970" font-family="Montserrat" font-weight="700" font-size="28" fill="#4a5260">Chi nhánh Thành Phát</text>'
            '</g>')


def the_nv(tl):
    """Thẻ nhân viên tạp vụ mới của Khải."""
    al = _al(tl, 0.4)
    face = character('KHAI', 330, 1600, H=150, expr='neutral', tag=False, bag=False)
    return (f'<g opacity="{al:.2f}" transform="rotate({-6 + 6 * al:.1f} 540 860)">'
            f'<rect x="250" y="560" width="580" height="620" rx="26" fill="#fff" stroke="{INK}" stroke-width="10"/>'
            '<rect x="250" y="560" width="580" height="110" rx="26" fill="#20304f"/><rect x="250" y="640" width="580" height="30" fill="#20304f"/>'
            '<text x="540" y="630" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="40" fill="#e8c34a" letter-spacing="6">VẠN PHÁT</text>'
            f'<clipPath id="tnk"><rect x="400" y="700" width="280" height="300" rx="14"/></clipPath><rect x="400" y="700" width="280" height="300" rx="14" fill="#dfe6ee"/>'
            f'<g clip-path="url(#tnk)"><g transform="translate(210,-80)">{face}</g></g><rect x="400" y="700" width="280" height="300" rx="14" fill="none" stroke="{INK}" stroke-width="6"/>'
            '<text x="540" y="1060" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="40" fill="#20304f">TRẦN GIA KHẢI</text>'
            '<text x="540" y="1112" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="30" fill="#6b7380">Nhân viên tạp vụ</text>'
            '</g>')


def dem_nguoc(tl, txt='7 NGÀY'):
    """Chữ đóng dấu đỏ đập vào màn hình (overlay, không bị zoom)."""
    if tl < 0:
        return ''
    k = min(1.0, tl / 0.18); sc = 1.35 - 0.35 * k
    return (f'<g opacity="{k:.2f}" transform="translate(540,1120) scale({sc:.3f}) rotate(-8) translate(-540,-760)">'
            '<rect x="250" y="640" width="580" height="220" rx="20" fill="none" stroke="#e02a2a" stroke-width="14"/>'
            f'<text x="540" y="800" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="130" fill="#e02a2a" letter-spacing="6">{esc(txt)}</text>'
            '</g>')


def hook(tl, d, l1, l2):
    """Chữ móc câu đầu cảnh (overlay)."""
    al = min(1.0, tl / 0.3, max(0.0, (d - tl) / 0.3))
    return (f'<g opacity="{al:.2f}"><rect x="90" y="380" width="900" height="150" rx="24" fill="#000" opacity="0.6"/>'
            f'<text x="540" y="444" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="46" fill="#FFD400">{esc(l1)}</text>'
            f'<text x="540" y="502" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="38" fill="#fff">{esc(l2)}</text></g>')


def hook_mo(tl, d):
    """Hook mở video: hiện ngay khung 0 (chữ trên màn hình, không đọc)."""
    k2 = min(1.0, max(0.0, (tl - 1.1) / 0.2))
    sc = 1.0 + 0.12 * max(0.0, 1 - (tl - 1.1) / 0.2) if tl > 1.1 else 1.0
    out = min(1.0, max(0.0, (d - tl) / 0.25))
    return (f'<g opacity="{out:.2f}"><rect x="60" y="370" width="960" height="330" rx="30" fill="#000" opacity="0.72"/>'
            '<text x="540" y="470" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="58" fill="#fff" stroke="#000" stroke-width="3" paint-order="stroke">BỊ HẤT CÀ PHÊ VÀO NGƯỜI</text>'
            f'<g opacity="{k2:.2f}" transform="translate(540,600) scale({sc:.3f}) translate(-540,-600)">'
            '<text x="540" y="565" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="44" fill="#FFD400">…không ai biết anh là</text>'
            '<text x="540" y="650" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="66" fill="#ff3b30" stroke="#000" stroke-width="3" paint-order="stroke">CHỦ TỊCH CẢ TẬP ĐOÀN</text></g></g>')


def toe_ca_phe(t, tl, u, a=0.12, b=0.3, p0=(720, 1150), p1=(975, 1215)):
    """Cà phê văng từ tay Hùng sang áo Khải (toạ độ thế giới)."""
    if not (a <= u <= b + 0.05):
        return ''
    k = (u - a) / (b - a)
    import random
    r = random.Random(3); s = []
    for i in range(14):
        kk = min(1.0, k * (0.8 + 0.4 * r.random()))
        x = p0[0] + (p1[0] - p0[0]) * kk + r.uniform(-30, 30)
        y = p0[1] + (p1[1] - p0[1]) * kk - 120 * kk * (1 - kk) * 4 * r.uniform(0.3, 1) + r.uniform(-20, 20)
        rr = r.uniform(7, 16) * (1.2 - 0.5 * kk)
        s.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rr * 1.4:.0f}" ry="{rr:.0f}" fill="#6b3f22" stroke="#1a1414" stroke-width="2"/>')
    return ''.join(s)


def _ngan_ve(x, y, s=1.0):
    """Hình ngăn bàn gỗ kéo hé, trong có tập hồ sơ đỏ ghi HỢP ĐỒNG PHÚ HƯNG (toạ độ tâm x,y)."""
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<rect x="-360" y="-200" width="720" height="400" fill="#4a2f1d" stroke="{INK}" stroke-width="10"/>'
            f'<rect x="-330" y="-150" width="660" height="300" fill="#2a1a10"/>'
            f'<g transform="rotate(-4)"><rect x="-250" y="-120" width="480" height="230" rx="8" fill="#c0392b" stroke="{INK}" stroke-width="7"/>'
            f'<rect x="-200" y="-80" width="380" height="80" fill="#fbf8f0" stroke="{INK}" stroke-width="5"/>'
            '<text x="-10" y="-48" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="30" fill="#c0392b">HỢP ĐỒNG</text>'
            '<text x="-10" y="-12" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="30" fill="#20304f">PHÚ HƯNG</text>'
            '<text x="-10" y="70" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="24" fill="#fff">BẢN GỐC</text></g>'
            f'<rect x="-380" y="200" width="760" height="60" fill="#6b4630" stroke="{INK}" stroke-width="10"/><rect x="-60" y="215" width="120" height="22" rx="8" fill="#d4af37" stroke="{INK}" stroke-width="4"/>'
            '</g>')


def ngan_ban(tl, d=99):
    """Cận ngăn bàn (overlay): trượt vào + phóng dần."""
    al = min(1.0, tl / 0.35); sc = 0.9 + 0.08 * min(1.0, tl / 3)
    return f'<g opacity="{al:.2f}"><rect width="1080" height="1920" fill="#000" opacity="{0.55 * al:.2f}"/>{_ngan_ve(540, 900, sc)}</g>'


def anh_dt(tl, flash=False):
    """Điện thoại hiện ảnh chụp ngăn bàn (overlay)."""
    al = min(1.0, tl / 0.3)
    s = [f'<g opacity="{al:.2f}" transform="translate(0,{(1 - al) * 80:.0f})">',
         f'<rect x="230" y="420" width="620" height="1000" rx="60" fill="#111" stroke="{INK}" stroke-width="10"/>',
         '<rect x="260" y="470" width="560" height="900" rx="30" fill="#1d1d22"/>',
         '<rect x="470" y="440" width="140" height="18" rx="9" fill="#333"/>',
         f'<clipPath id="adk"><rect x="260" y="560" width="560" height="620"/></clipPath><g clip-path="url(#adk)">{_ngan_ve(540, 870, 0.8)}</g>',
         '<text x="290" y="530" font-family="Montserrat" font-weight="800" font-size="28" fill="#fff">Ảnh · 13:05</text>',
         '<circle cx="540" cy="1280" r="44" fill="#fff" stroke="#888" stroke-width="6"/>', '</g>']
    if flash and tl < 0.35:
        s.append(f'<rect width="1080" height="1920" fill="#fff" opacity="{0.9 * (1 - tl / 0.35):.2f}"/>')
    return ''.join(s)


def the_tu(tl):
    """Tin nhắn lịch sử thẻ từ (overlay)."""
    al = min(1.0, tl / 0.3)
    rows = [('09:06', 'Phạm Văn Hùng', 'RA', '#6b7380'), ('09:09', 'Trần Gia Khải', 'RA', '#6b7380'),
            ('09:12', 'Phạm Văn Hùng', 'VÀO', '#c0392b')]
    s = [f'<g opacity="{al:.2f}" transform="translate(0,{(1 - al) * 60:.0f})">',
         f'<rect x="110" y="430" width="860" height="760" rx="30" fill="#f6f7fb" stroke="{INK}" stroke-width="8"/>',
         '<rect x="110" y="430" width="860" height="110" rx="30" fill="#20304f"/><rect x="110" y="510" width="860" height="30" fill="#20304f"/>',
         '<text x="540" y="478" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="34" fill="#e8c34a">LỊCH SỬ THẺ TỪ</text>',
         '<text x="540" y="520" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="26" fill="#fff">Phòng trưởng phòng · sáng nay</text>']
    for i, (h, n, v, c) in enumerate(rows):
        y = 610 + i * 130
        k = min(1.0, max(0.0, (tl - 0.3 - i * 0.35) / 0.25))
        hl = (i == 2 and tl > 1.5)
        s.append(f'<g opacity="{k:.2f}">' + (f'<rect x="140" y="{y - 60}" width="800" height="110" rx="16" fill="#fde2e0" stroke="#c0392b" stroke-width="5"/>' if hl else '')
                 + f'<text x="170" y="{y + 10}" font-family="Montserrat" font-weight="900" font-size="44" fill="{c}">{h}</text>'
                 + f'<text x="370" y="{y + 10}" font-family="Montserrat" font-weight="800" font-size="36" fill="#20304f">{n}</text>'
                 + f'<text x="900" y="{y + 10}" text-anchor="end" font-family="Montserrat" font-weight="800" font-size="30" fill="{c}">{v}</text></g>')
    s.append('</g>')
    return ''.join(s)
