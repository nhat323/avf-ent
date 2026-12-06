# Màn hình điện thoại / máy tính – phần 2 (tập 6–10)
import math
from nv import character, INK
from dienthoai import PX, PY, PW, PH, esc, wrap, khung

MX, MY, MW, MH = 540, 880, 960, 620     # màn hình máy tính


def may_tinh(inner, appear=1.0):
    a = max(0.0, min(1.0, appear)); e = a * a * (3 - 2 * a)
    x0, y0 = MX - MW / 2, MY - MH / 2
    return (f'<g opacity="{e:.2f}" transform="translate(540,{880}) scale({0.85 + 0.15 * e:.3f}) translate(-540,-880)">'
            f'<rect x="{x0 - 26}" y="{y0 - 26}" width="{MW + 52}" height="{MH + 52}" rx="22" fill="#20232a" stroke="{INK}" stroke-width="8"/>'
            f'<clipPath id="mt"><rect x="{x0}" y="{y0}" width="{MW}" height="{MH}"/></clipPath><g clip-path="url(#mt)">{inner}</g>'
            f'<path d="M500,{y0 + MH + 26} L580,{y0 + MH + 26} L600,{y0 + MH + 90} L480,{y0 + MH + 90} Z" fill="#20232a" stroke="{INK}" stroke-width="6"/></g>')


def dang_goi(name, t, side='trên'):
    """Thanh cuộc gọi đang diễn ra (lớp màn hình)."""
    m, s = divmod(int(t), 60)
    pulse = 0.6 + 0.4 * math.sin(t * 6)
    return (f'<g><rect x="250" y="360" width="580" height="96" rx="48" fill="#1e2a22" opacity="0.92" stroke="{INK}" stroke-width="5"/>'
            f'<circle cx="305" cy="408" r="30" fill="#2bb673" opacity="{pulse:.2f}"/><text x="305" y="420" text-anchor="middle" font-size="34" fill="#fff">✆</text>'
            f'<text x="355" y="400" font-family="Montserrat" font-weight="800" font-size="34" fill="#fff">{esc(name)}</text>'
            f'<text x="355" y="438" font-family="Montserrat" font-weight="600" font-size="26" fill="#9fe0b8">Đang gọi · {m:02d}:{s:02d}</text></g>')


def email(subject, body, t, t_open=0.6):
    x0, y0 = MX - MW / 2, MY - MH / 2
    s = [f'<rect x="{x0}" y="{y0}" width="{MW}" height="{MH}" fill="#f6f7fb"/>',
         f'<rect x="{x0}" y="{y0}" width="{MW}" height="70" fill="#c0392b"/>',
         f'<text x="{x0 + 30}" y="{y0 + 47}" font-family="Montserrat" font-weight="800" font-size="32" fill="#fff">✉ Hộp thư</text>']
    if t < t_open:
        s.append(f'<rect x="{x0 + 20}" y="{y0 + 100}" width="{MW - 40}" height="90" rx="10" fill="#fff4d6" stroke="#e0b84d" stroke-width="3"/>'
                 f'<circle cx="{x0 + 60}" cy="{y0 + 145}" r="12" fill="#2e86c1"/>'
                 f'<text x="{x0 + 90}" y="{y0 + 138}" font-family="Montserrat" font-weight="800" font-size="24" fill="#111">(không rõ tên)</text>'
                 f'<text x="{x0 + 90}" y="{y0 + 172}" font-family="Montserrat" font-weight="800" font-size="26" fill="#c0392b">{esc(subject)}</text>')
        for i in range(3):
            s.append(f'<rect x="{x0 + 20}" y="{y0 + 210 + i * 100}" width="{MW - 40}" height="80" rx="10" fill="#fff" stroke="#e1e4ea" stroke-width="3"/>')
        return ''.join(s)
    ls = wrap(subject, 34)
    for i, l in enumerate(ls):
        s.append(f'<text x="{x0 + 40}" y="{y0 + 130 + i * 46}" font-family="Montserrat" font-weight="900" font-size="36" fill="#c0392b">{esc(l)}</text>')
    yb = y0 + 140 + len(ls) * 46
    s.append(f'<text x="{x0 + 40}" y="{yb}" font-family="Montserrat" font-weight="600" font-size="22" fill="#777">Từ: ẩn danh &lt;no-reply&gt;</text>')
    k = max(0.0, min(1.0, (t - t_open) / 1.5))
    bl = wrap(body, 46)
    n = max(1, int(len(bl) * k + 0.999))
    for i, l in enumerate(bl[:n]):
        s.append(f'<text x="{x0 + 40}" y="{yb + 60 + i * 44}" font-family="Montserrat" font-weight="600" font-size="31" fill="#222">{esc(l)}</text>')
    return ''.join(s)


def hop_dong(t, zoom=1.0, zx=0.5, zy=0.5, ngay='14/10', ky_hl=False, ngay_hl=False):
    x0, y0 = MX - MW / 2, MY - MH / 2
    cx, cy = x0 + MW * zx, y0 + MH * zy
    s = [f'<rect x="{x0}" y="{y0}" width="{MW}" height="{MH}" fill="#d6d9de"/>',
         f'<rect x="{x0 + 160}" y="{y0 + 20}" width="{MW - 320}" height="{MH + 200}" fill="#ffffff" stroke="#b8bec7" stroke-width="3"/>',
         f'<text x="540" y="{y0 + 80}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="30" fill="#111">HỢP ĐỒNG DỊCH VỤ</text>',
         f'<text x="540" y="{y0 + 115}" text-anchor="middle" font-family="Montserrat" font-weight="600" font-size="20" fill="#555">Số: HD-KD-0917</text>']
    for i in range(7):
        s.append(f'<rect x="{x0 + 200}" y="{y0 + 150 + i * 34}" width="{MW - 400 - (i * 37) % 120}" height="12" fill="#c9cdd3"/>')
    s.append(f'<text x="{x0 + 200}" y="{y0 + 420}" font-family="Montserrat" font-weight="700" font-size="22" fill="#111">Ngày ký: {ngay}</text>')
    if ngay_hl:
        s.append(f'<rect x="{x0 + 192}" y="{y0 + 396}" width="210" height="34" fill="#ffd400" opacity="0.45"/>')
    s.append(f'<text x="{x0 + 560}" y="{y0 + 470}" font-family="Montserrat" font-weight="700" font-size="20" fill="#111">KẾ TOÁN XÁC NHẬN</text>'
             f'<path d="M{x0 + 560},{y0 + 540} c20,-40 40,30 60,-10 s30,-30 50,10 s25,20 60,-25" fill="none" stroke="#1f3fbf" stroke-width="5" stroke-linecap="round"/>'
             f'<text x="{x0 + 600}" y="{y0 + 575}" font-family="Montserrat" font-weight="700" font-size="20" fill="#111">Nguyễn Thị Lan</text>')
    if ky_hl:
        s.append(f'<ellipse cx="{x0 + 640}" cy="{y0 + 535}" rx="120" ry="60" fill="none" stroke="#e02a2a" stroke-width="6"/>')
    return f'<g transform="translate({cx:.1f},{cy:.1f}) scale({zoom:.3f}) translate({-cx:.1f},{-cy:.1f})">{"".join(s)}</g>'


def sao_ke(t, nhan=0.0):
    """Sao kê tài khoản chung: các dòng chuyển tiền tới tài khoản lạ (tô đỏ dần)."""
    x0, y0 = MX - MW / 2, MY - MH / 2
    s = [f'<rect x="{x0}" y="{y0}" width="{MW}" height="{MH}" fill="#ffffff"/>',
         f'<rect x="{x0}" y="{y0}" width="{MW}" height="70" fill="#1f6f4a"/>',
         f'<text x="{x0 + 30}" y="{y0 + 47}" font-family="Montserrat" font-weight="800" font-size="30" fill="#fff">Sao kê · Tài khoản chung</text>']
    rows = [('02/09', 'CK đến 0451 •••• 772', '-35.000.000', 1), ('05/09', 'Tiền điện', '-1.240.000', 0), ('11/09', 'CK đến 0451 •••• 772', '-50.000.000', 1),
            ('18/09', 'Siêu thị', '-2.315.000', 0), ('03/10', 'CK đến 0451 •••• 772', '-42.000.000', 1), ('14/10', 'CK HD-KD-0917', '-60.000.000', 1)]
    for i, (d, nd, so, la) in enumerate(rows):
        y = y0 + 110 + i * 82
        hl = la and nhan > (i + 1) / len(rows) * 0.9
        if hl:
            s.append(f'<rect x="{x0 + 14}" y="{y - 46}" width="{MW - 28}" height="70" fill="#ffd9d9"/>')
        s.append(f'<text x="{x0 + 30}" y="{y}" font-family="Montserrat" font-weight="600" font-size="28" fill="#555">{d}</text>'
                 f'<text x="{x0 + 170}" y="{y}" font-family="Montserrat" font-weight="700" font-size="28" fill="#111">{esc(nd)}</text>'
                 f'<text x="{x0 + MW - 30}" y="{y}" text-anchor="end" font-family="Montserrat" font-weight="800" font-size="28" fill="{"#c0392b" if la else "#333"}">{so}</text>')
    return ''.join(s)


def lich_su(t, n_show=6, hl=None):
    """Lịch sử chỉnh sửa tài liệu."""
    x0, y0 = MX - MW / 2, MY - MH / 2
    s = [f'<rect x="{x0}" y="{y0}" width="{MW}" height="{MH}" fill="#f4f6fa"/>',
         f'<rect x="{x0}" y="{y0}" width="{MW}" height="70" fill="#2f4f7f"/>',
         f'<text x="{x0 + 30}" y="{y0 + 47}" font-family="Montserrat" font-weight="800" font-size="30" fill="#fff">Lịch sử phiên bản · HD-KD-0917</text>']
    rows = [('14/10 08:12', 'Tạo tài liệu', 'ketoan.lan'), ('16/10 21:40', 'Sửa số tiền', 'minh.kd'), ('17/10 22:05', 'Chèn chữ ký', 'minh.kd'),
            ('18/10 09:30', 'Sửa ngày ký', 'minh.kd'), ('19/10 23:11', 'Người chỉnh sửa cuối cùng: Minh.', 'minh.kd'), ('20/10 07:02', 'Chuyển tiếp từ', 'admin.capcao')]
    for i, (d, nd, ai) in enumerate(rows[:n_show]):
        y = y0 + 115 + i * 84
        if hl is not None and i == hl:
            s.append(f'<rect x="{x0 + 10}" y="{y - 48}" width="{MW - 20}" height="72" fill="#ffd400" opacity="0.45"/>')
        s.append(f'<text x="{x0 + 30}" y="{y}" font-family="Montserrat" font-weight="600" font-size="25" fill="#666">{d}</text>'
                 f'<text x="{x0 + 250}" y="{y}" font-family="Montserrat" font-weight="800" font-size="28" fill="#111">{esc(nd)}</text>'
                 f'<text x="{x0 + MW - 30}" y="{y}" text-anchor="end" font-family="Montserrat" font-weight="700" font-size="25" fill="#2f4f7f">{ai}</text>')
    return ''.join(s)


def anh_om(t, zoom=1.0, zx=0.5, zy=0.5):
    """Ảnh chụp lén: Minh ôm Lan ở quán cà phê; bóng Thảo phản chiếu trong cửa kính phía sau."""
    x0, y0 = PX - PW / 2, PY - PH / 2
    cx, cy = x0 + PW * zx, y0 + PH * zy
    bg = (f'<rect x="{x0}" y="{y0}" width="{PW}" height="{PH}" fill="#7a4a35"/>'
          f'<rect x="{x0 + 330}" y="{y0 + 60}" width="270" height="520" fill="#a9c7d6" stroke="{INK}" stroke-width="8"/>'
          f'<rect x="{x0 + 330}" y="{y0 + 60}" width="270" height="520" fill="#ffffff" opacity="0.15"/>')
    refl = (f'<g opacity="0.42"><clipPath id="kinh"><rect x="{x0 + 334}" y="{y0 + 64}" width="262" height="512"/></clipPath><g clip-path="url(#kinh)">'
            + character('THAO', x0 + 470, y0 + 640, H=60, facing=-1, expr='smirk', tag=False, prop='phone', pose=dict(ra1=60, ra2=150)) + '</g></g>')
    ppl = (character('LAN', x0 + 230, y0 + 1060, H=110, facing=1, expr='happy', tag=False, pose=dict(ra1=60, ra2=120))
           + character('MINH', x0 + 330, y0 + 1060, H=110, facing=-1, expr='happy', tag=False, pose=dict(ra1=70, ra2=110)))
    inner = f'<g transform="translate({cx:.1f},{cy:.1f}) scale({zoom:.3f}) translate({-cx:.1f},{-cy:.1f})">{bg}{refl}{ppl}</g>'
    return inner + f'<rect x="{x0}" y="{y0}" width="{PW}" height="{PH}" fill="#000" opacity="0.06"/>'


def anh_canho(t):
    x0, y0 = PX - PW / 2, PY - PH / 2
    return (f'<rect x="{x0}" y="{y0}" width="{PW}" height="{PH}" fill="#5b5068"/>'
            f'<rect x="{x0 + 110}" y="{y0 + 260}" width="400" height="760" fill="#5a3d2e" stroke="{INK}" stroke-width="10"/>'
            f'<rect x="{x0 + 210}" y="{y0 + 140}" width="200" height="90" rx="10" fill="#d4af37" stroke="{INK}" stroke-width="6"/>'
            f'<text x="{PX}" y="{y0 + 205}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="60" fill="{INK}">1208</text>'
            f'<circle cx="{x0 + 460}" cy="{y0 + 640}" r="20" fill="#d4af37" stroke="{INK}" stroke-width="5"/>')


def ho_so(t, k=1.0):
    """Cận cảnh tập hồ sơ trên bàn (lớp màn hình)."""
    sc = 0.9 + 0.1 * k
    return (f'<g transform="translate(540,900) scale({sc:.3f}) rotate(-3) translate(-540,-900)">'
            f'<rect x="150" y="520" width="780" height="760" rx="14" fill="#c0392b" stroke="{INK}" stroke-width="10"/>'
            f'<rect x="200" y="580" width="680" height="640" fill="#fbf8f0" stroke="{INK}" stroke-width="6"/>'
            f'<text x="540" y="680" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="46" fill="#c0392b">CÁC KHOẢN CHI</text>'
            f'<text x="540" y="740" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="46" fill="#c0392b">BẤT THƯỜNG –</text>'
            f'<text x="540" y="800" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="46" fill="#c0392b">PHÒNG KINH DOANH</text>'
            + ''.join(f'<rect x="250" y="{870 + i * 50}" width="{580 - (i * 53) % 170}" height="16" fill="#c9cdd3"/>' for i in range(6))
            + '<rect x="620" y="1150" width="220" height="60" fill="none" stroke="#c0392b" stroke-width="6" transform="rotate(-8 730 1180)"/>'
            + '<text x="730" y="1192" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="34" fill="#c0392b" transform="rotate(-8 730 1180)">MẬT</text></g>')
