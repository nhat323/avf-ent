# Màn hình / ảnh / vật chứng – phần 3 (tập 2–5)
import math
from nv import character, INK
from dienthoai import PX, PY, PW, PH, esc, wrap
import dienthoai2 as D2


def anh_canh(kind, t, zoom=1.0, zx=0.5, zy=0.5):
    """Ảnh trong điện thoại: 'sukien' (Minh–Thảo ở sự kiện công ty), 'cua' (Minh–Thảo bước vào căn hộ), 'ttm' (Minh mua túi cho Thảo)."""
    x0, y0 = PX - PW / 2, PY - PH / 2
    cx, cy = x0 + PW * zx, y0 + PH * zy
    if kind == 'sukien':
        bg = (f'<rect x="{x0}" y="{y0}" width="{PW}" height="{PH}" fill="#2f3a5a"/>'
              f'<rect x="{x0 + 40}" y="{y0 + 120}" width="{PW - 80}" height="150" fill="#c0392b" stroke="{INK}" stroke-width="6"/>'
              f'<text x="{PX}" y="{y0 + 185}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="40" fill="#FFD400">TẤT NIÊN</text>'
              f'<text x="{PX}" y="{y0 + 240}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="30" fill="#fff">PHÒNG KINH DOANH</text>'
              + ''.join(f'<circle cx="{x0 + 50 + i * 110}" cy="{y0 + 70}" r="10" fill="#ffd98a"/>' for i in range(6))
              + f'<rect x="{x0}" y="{y0 + 720}" width="{PW}" height="{PH - 720}" fill="#3e4a6e"/>')
        ppl = (character('MINH', x0 + 240, y0 + 1060, H=110, expr='happy', tag=False, pose=dict(ra1=70, ra2=60))
               + character('THAO', x0 + 390, y0 + 1060, H=110, facing=-1, expr='happy', tag=False, pose=dict(ra1=60, ra2=150)))
    elif kind == 'cua':
        bg = (f'<rect x="{x0}" y="{y0}" width="{PW}" height="{PH}" fill="#4b4452"/>'
              f'<rect x="{x0 + 300}" y="{y0 + 220}" width="260" height="560" fill="#3e3a3a" stroke="{INK}" stroke-width="8"/>'
              f'<rect x="{x0 + 300}" y="{y0 + 220}" width="140" height="560" fill="#ffe9b8" opacity="0.85"/>'
              f'<rect x="{x0}" y="{y0 + 780}" width="{PW}" height="{PH - 780}" fill="#6e5f53"/>'
              f'<circle cx="{x0 + 420}" cy="{y0 + 150}" r="18" fill="#ffd98a"/><circle cx="{x0 + 420}" cy="{y0 + 150}" r="120" fill="#ffd98a" opacity="0.15"/>')
        ppl = (character('THAO', x0 + 360, y0 + 900, H=105, facing=1, expr='happy', tag=False, bag=True)
               + character('MINH', x0 + 230, y0 + 905, H=110, facing=1, expr='neutral', tag=False, pose=dict(ra1=70, ra2=80)))
    else:
        bg = (f'<rect x="{x0}" y="{y0}" width="{PW}" height="{PH}" fill="#f2efe9"/>'
              f'<rect x="{x0}" y="{y0 + 100}" width="{PW}" height="110" fill="#8e1f33"/>'
              f'<text x="{PX}" y="{y0 + 175}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="54" fill="#fff" letter-spacing="10">BELLA</text>'
              f'<rect x="{x0 + 30}" y="{y0 + 240}" width="{PW - 60}" height="480" fill="#cfe3ef" opacity="0.6"/>'
              f'<rect x="{x0}" y="{y0 + 760}" width="{PW}" height="{PH - 760}" fill="#e4ddd2"/>')
        ppl = (character('MINH', x0 + 220, y0 + 1060, H=110, facing=1, expr='happy', tag=False, pose=dict(ra1=80, ra2=86))
               + character('THAO', x0 + 400, y0 + 1060, H=105, facing=-1, expr='happy', tag=False, pose=dict(ra1=70, ra2=100))
               + f'<path d="M{x0 + 285},{y0 + 820} L{x0 + 345},{y0 + 820} L{x0 + 338},{y0 + 770} L{x0 + 292},{y0 + 770} Z" fill="#b03a2e" stroke="{INK}" stroke-width="5"/>')
    inner = f'<g transform="translate({cx:.1f},{cy:.1f}) scale({zoom:.3f}) translate({-cx:.1f},{-cy:.1f})">{bg}{ppl}</g>'
    return inner + f'<rect x="{x0}" y="{y0}" width="{PW}" height="{PH}" fill="#000" opacity="0.06"/>'


def xe_qua(t, tl, u):
    """Ô tô chạy ngang cửa kính quán cà phê (toạ độ thế giới, cửa sổ x -280..360, y 380..1000). Minh lái, Thảo ghế phụ."""
    x = -620 + 1100 * u
    car = (f'<g transform="translate({x:.1f},0)">'
           f'<path d="M0,960 L40,860 Q110,810 250,810 Q360,810 420,870 L470,960 Z" fill="#2c2c34" stroke="{INK}" stroke-width="7"/>'
           f'<path d="M70,870 Q130,830 240,830 L240,880 L60,880 Z" fill="#9fc6dc" stroke="{INK}" stroke-width="5"/>'
           f'<path d="M260,830 Q340,832 390,880 L260,880 Z" fill="#9fc6dc" stroke="{INK}" stroke-width="5"/>'
           f'<circle cx="150" cy="858" r="18" fill="#1c1717"/><path d="M134,876 q16,-14 32,0" fill="#f4f1ea"/>'
           f'<circle cx="320" cy="860" r="17" fill="#2b1a12"/><path d="M304,878 q16,-14 32,0" fill="#ffd34d"/>'
           f'<circle cx="100" cy="965" r="38" fill="#111" stroke="{INK}" stroke-width="5"/><circle cx="380" cy="965" r="38" fill="#111" stroke="{INK}" stroke-width="5"/></g>')
    return (f'<clipPath id="kq"><rect x="-276" y="384" width="632" height="612"/></clipPath><g clip-path="url(#kq)">{car}</g>'
            f'<rect x="-280" y="380" width="640" height="620" fill="#ffffff" opacity="0.12"/>')


def thu_muc(t, n=0):
    """Màn hình máy tính: thư mục BẰNG CHỨNG, ảnh được sao lưu dần (n = số ảnh)."""
    x0, y0 = D2.MX - D2.MW / 2, D2.MY - D2.MH / 2
    s = [f'<rect x="{x0}" y="{y0}" width="{D2.MW}" height="{D2.MH}" fill="#eef1f6"/>',
         f'<rect x="{x0}" y="{y0}" width="{D2.MW}" height="70" fill="#2f4f7f"/>',
         f'<text x="{x0 + 30}" y="{y0 + 47}" font-family="Montserrat" font-weight="800" font-size="30" fill="#fff">📁 BẰNG CHỨNG</text>']
    cols = ('#7fb069', '#d9734a', '#5bc0eb', '#f2c14e', '#b03a2e', '#8e7cc3')
    for i in range(min(6, n)):
        r, c = divmod(i, 3)
        x, y = x0 + 60 + c * 290, y0 + 110 + r * 250
        s.append(f'<rect x="{x}" y="{y}" width="250" height="170" rx="10" fill="{cols[i]}" stroke="#b8bec7" stroke-width="4"/>'
                 f'<circle cx="{x + 90}" cy="{y + 80}" r="26" fill="#fff" opacity="0.7"/><circle cx="{x + 160}" cy="{y + 84}" r="24" fill="#fff" opacity="0.7"/>'
                 f'<text x="{x}" y="{y + 205}" font-family="Montserrat" font-weight="700" font-size="22" fill="#333">IMG_0{41 + i}.jpg</text>')
    return ''.join(s)


def email2(subject, sender, t, t_open=0.6, body=''):
    """Email có người gửi rõ (vd. Ban giám đốc). Chưa mở: dòng thư mới; mở: tiêu đề lớn."""
    x0, y0 = D2.MX - D2.MW / 2, D2.MY - D2.MH / 2
    s = [f'<rect x="{x0}" y="{y0}" width="{D2.MW}" height="{D2.MH}" fill="#f6f7fb"/>',
         f'<rect x="{x0}" y="{y0}" width="{D2.MW}" height="70" fill="#c0392b"/>',
         f'<text x="{x0 + 30}" y="{y0 + 47}" font-family="Montserrat" font-weight="800" font-size="32" fill="#fff">✉ Hộp thư</text>']
    ls = wrap(subject, 34)
    if t < t_open:
        s.append(f'<rect x="{x0 + 20}" y="{y0 + 100}" width="{D2.MW - 40}" height="{60 + 40 * len(ls)}" rx="10" fill="#fff4d6" stroke="#e0b84d" stroke-width="3"/>'
                 f'<circle cx="{x0 + 60}" cy="{y0 + 140}" r="12" fill="#2e86c1"/>'
                 f'<text x="{x0 + 90}" y="{y0 + 140}" font-family="Montserrat" font-weight="800" font-size="24" fill="#111">{esc(sender)}</text>')
        for i, l in enumerate(ls):
            s.append(f'<text x="{x0 + 90}" y="{y0 + 182 + i * 40}" font-family="Montserrat" font-weight="800" font-size="26" fill="#c0392b">{esc(l)}</text>')
        return ''.join(s)
    for i, l in enumerate(ls):
        s.append(f'<text x="{x0 + 40}" y="{y0 + 130 + i * 46}" font-family="Montserrat" font-weight="900" font-size="36" fill="#c0392b">{esc(l)}</text>')
    yb = y0 + 140 + len(ls) * 46
    s.append(f'<text x="{x0 + 40}" y="{yb}" font-family="Montserrat" font-weight="600" font-size="22" fill="#777">Từ: {esc(sender)}</text>')
    for i, l in enumerate(wrap(body, 46)[:6]):
        s.append(f'<text x="{x0 + 40}" y="{yb + 60 + i * 44}" font-family="Montserrat" font-weight="600" font-size="31" fill="#222">{esc(l)}</text>')
    if not body:
        for i in range(5):
            s.append(f'<rect x="{x0 + 40}" y="{yb + 40 + i * 50}" width="{D2.MW - 80 - (i * 67) % 200}" height="16" fill="#d3d7de"/>')
    return ''.join(s)


def usb(t, k=1.0):
    """Cận chiếc USB trên bàn (lớp màn hình)."""
    sc = 0.85 + 0.15 * k
    return (f'<g transform="translate(540,960) scale({sc:.3f}) rotate(-12)">'
            f'<rect x="-160" y="-60" width="260" height="120" rx="22" fill="#2c2c34" stroke="{INK}" stroke-width="10"/>'
            f'<rect x="100" y="-38" width="90" height="76" fill="#c9cdd3" stroke="{INK}" stroke-width="8"/>'
            f'<rect x="125" y="-20" width="18" height="14" fill="#2c2c34"/><rect x="125" y="6" width="18" height="14" fill="#2c2c34"/>'
            f'<circle cx="-110" cy="0" r="14" fill="#e74c3c" opacity="{0.5 + 0.5 * math.sin(t * 6):.2f}"/></g>'
            f'<circle cx="540" cy="960" r="{300 * k:.0f}" fill="#ffd98a" opacity="0.06"/>')


def quote_card(txt, tl, d):
    """Màn hình tối + dòng chữ kết tập (lớp phủ)."""
    al = min(1.0, tl / 0.6, max(0.0, (d - tl) / 0.4))
    s = [f'<rect width="1080" height="1920" fill="#000" opacity="{min(1.0, tl / 0.4):.2f}"/>']
    for i, l in enumerate(wrap(txt, 24)):
        s.append(f'<text x="540" y="{860 + i * 74}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="52" '
                 f'fill="#FFD400" opacity="{al:.2f}">{esc(l)}</text>')
    return ''.join(s)
