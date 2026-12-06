# Màn hình điện thoại phóng to (lớp màn hình, không theo máy quay)
import math
from nv import character, INK

PX, PY, PW, PH = 540, 905, 620, 960   # tâm và cỡ điện thoại


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def wrap(txt, n):
    out, cur = [], ''
    for w in txt.split():
        if len(cur) + len(w) + 1 > n and cur:
            out.append(cur); cur = w
        else:
            cur = (cur + ' ' + w).strip()
    if cur:
        out.append(cur)
    return out


def khung(inner, appear=1.0, tilt=0.0):
    """Thân máy + nội dung; appear 0..1 trượt từ dưới lên."""
    a = max(0.0, min(1.0, appear)); e = a * a * (3 - 2 * a)
    dy = (1 - e) * 1300
    x0, y0 = PX - PW / 2, PY - PH / 2
    return (f'<g transform="translate(0,{dy:.1f}) rotate({tilt:.1f} {PX} {PY})">'
            f'<rect x="{x0 - 22}" y="{y0 - 22}" width="{PW + 44}" height="{PH + 44}" rx="70" fill="#15151a" stroke="{INK}" stroke-width="8"/>'
            f'<clipPath id="scr"><rect x="{x0}" y="{y0}" width="{PW}" height="{PH}" rx="50"/></clipPath>'
            f'<g clip-path="url(#scr)">{inner}</g>'
            f'<rect x="{PX - 70}" y="{y0 + 14}" width="140" height="34" rx="17" fill="#15151a"/></g>')


def chat(contact, msgs, t, sub='đang hoạt động', unknown=False):
    """msgs: [(phía 'in'|'out', chữ, t_hiện)]"""
    x0, y0 = PX - PW / 2, PY - PH / 2
    s = [f'<rect x="{x0}" y="{y0}" width="{PW}" height="{PH}" fill="#f2f3f7"/>',
         f'<rect x="{x0}" y="{y0}" width="{PW}" height="170" fill="#ffffff"/>',
         f'<path d="M{x0},{y0 + 170} L{x0 + PW},{y0 + 170}" stroke="#d9dbe3" stroke-width="3"/>',
         f'<circle cx="{x0 + 90}" cy="{y0 + 108}" r="40" fill="{"#9aa0ab" if unknown else "#3f8cff"}"/>',
         f'<text x="{x0 + 90}" y="{y0 + 123}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="38" fill="#fff">{"?" if unknown else esc(contact[0])}</text>',
         f'<text x="{x0 + 150}" y="{y0 + 103}" font-family="Montserrat" font-weight="800" font-size="36" fill="#111">{esc(contact)}</text>',
         f'<text x="{x0 + 150}" y="{y0 + 140}" font-family="Montserrat" font-weight="600" font-size="24" fill="#2bb673">{esc(sub)}</text>']
    # bong bóng – xếp từ dưới lên
    shown = [(side, txt, ta) for side, txt, ta in msgs if t >= ta]
    y = y0 + PH - 70
    blocks = []
    for side, txt, ta in reversed(shown):
        lines = wrap(txt, 19)
        h = 34 + 50 * len(lines)
        w = min(PW - 60, max(len(l) for l in lines) * 22 + 60)
        y -= h + 22
        pop = min(1.0, (t - ta) / 0.25)
        sc = 0.6 + 0.4 * pop
        bx = x0 + PW - 30 - w if side == 'out' else x0 + 30
        col = '#3f8cff' if side == 'out' else '#ffffff'
        tc = '#fff' if side == 'out' else '#111'
        cx, cy = bx + w / 2, y + h / 2
        g = [f'<g transform="translate({cx:.1f},{cy:.1f}) scale({sc:.2f}) translate({-cx:.1f},{-cy:.1f})" opacity="{pop:.2f}">',
             f'<rect x="{bx:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h}" rx="28" fill="{col}" stroke="#d0d4de" stroke-width="{0 if side == "out" else 2}"/>']
        for i, l in enumerate(lines):
            g.append(f'<text x="{bx + 26:.1f}" y="{y + 62 + i * 50:.1f}" font-family="Montserrat" font-weight="600" font-size="36" fill="{tc}">{esc(l)}</text>')
        g.append('</g>')
        blocks.append(''.join(g))
    s += blocks
    s.append(f'<rect x="{x0}" y="{y0 + PH - 70}" width="{PW}" height="70" fill="#fff"/><rect x="{x0 + 24}" y="{y0 + PH - 56}" width="{PW - 120}" height="44" rx="22" fill="#eef0f5"/>'
             f'<circle cx="{x0 + PW - 50}" cy="{y0 + PH - 34}" r="24" fill="#3f8cff"/>')
    return ''.join(s)


def goi_den(name, t):
    x0, y0 = PX - PW / 2, PY - PH / 2
    s = [f'<rect x="{x0}" y="{y0}" width="{PW}" height="{PH}" fill="#20283a"/>']
    for k in range(3):
        r = 90 + ((t * 120 + k * 60) % 180)
        s.append(f'<circle cx="{PX}" cy="{y0 + 360}" r="{r:.0f}" fill="none" stroke="#ffffff" stroke-width="4" opacity="{max(0, 1 - (r - 90) / 180) * 0.5:.2f}"/>')
    s.append(f'<circle cx="{PX}" cy="{y0 + 360}" r="90" fill="#ff7aa8"/><text x="{PX}" y="{y0 + 395}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="90" fill="#fff">♥</text>')
    s.append(f'<text x="{PX}" y="{y0 + 170}" text-anchor="middle" font-family="Montserrat" font-weight="600" font-size="30" fill="#c8d0e0">Cuộc gọi đến…</text>')
    s.append(f'<text x="{PX}" y="{y0 + 560}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="76" fill="#fff">{esc(name)}</text>')
    s.append(f'<circle cx="{PX - 160}" cy="{y0 + PH - 170}" r="62" fill="#ff4d4f"/><circle cx="{PX + 160}" cy="{y0 + PH - 170 + math.sin(t * 14) * 6:.1f}" r="62" fill="#2bb673"/>'
             f'<text x="{PX - 160}" y="{y0 + PH - 150}" text-anchor="middle" font-size="56" fill="#fff">✕</text><text x="{PX + 160}" y="{y0 + PH - 150}" text-anchor="middle" font-size="52" fill="#fff">✆</text>')
    return ''.join(s)


def khoa(sender, txt, t, t_show=0.3):
    """Màn hình khóa có thông báo tin nhắn."""
    x0, y0 = PX - PW / 2, PY - PH / 2
    s = [f'<defs><linearGradient id="lk" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3b2d5e"/><stop offset="1" stop-color="#c0587a"/></linearGradient></defs>',
         f'<rect x="{x0}" y="{y0}" width="{PW}" height="{PH}" fill="url(#lk)"/>',
         f'<text x="{PX}" y="{y0 + 230}" text-anchor="middle" font-family="Montserrat" font-weight="300" font-size="130" fill="#fff">21:47</text>',
         f'<text x="{PX}" y="{y0 + 285}" text-anchor="middle" font-family="Montserrat" font-weight="600" font-size="30" fill="#fff" opacity="0.85">Thứ Năm</text>']
    if t >= t_show:
        u = min(1.0, (t - t_show) / 0.3)
        lines = wrap(txt, 26)
        h = 110 + 44 * len(lines)
        yy = y0 + 380 - (1 - u) * 60
        s.append(f'<g opacity="{u:.2f}"><rect x="{x0 + 28}" y="{yy:.1f}" width="{PW - 56}" height="{h}" rx="30" fill="#ffffff" opacity="0.92"/>'
                 f'<circle cx="{x0 + 80}" cy="{yy + 52:.1f}" r="24" fill="#2bb673"/><text x="{x0 + 80}" y="{yy + 62:.1f}" text-anchor="middle" font-size="24" fill="#fff">✉</text>'
                 f'<text x="{x0 + 120}" y="{yy + 62:.1f}" font-family="Montserrat" font-weight="800" font-size="30" fill="#111">{esc(sender)}</text>'
                 f'<text x="{x0 + PW - 50}" y="{yy + 62:.1f}" text-anchor="end" font-family="Montserrat" font-weight="600" font-size="22" fill="#777">bây giờ</text>')
        for i, l in enumerate(lines):
            s.append(f'<text x="{x0 + 60}" y="{yy + 118 + i * 44:.1f}" font-family="Montserrat" font-weight="600" font-size="32" fill="#222">{esc(l)}</text>')
        s.append('</g>')
    return ''.join(s)


def anh(kind, t, zoom=1.0, zx=0.5, zy=0.5):
    """Ảnh trong điện thoại: 'giadinh' (Minh–Hương–Bi) hoặc 'nhahang' (Minh và Thảo)."""
    x0, y0 = PX - PW / 2, PY - PH / 2
    cx, cy = x0 + PW * zx, y0 + PH * zy
    if kind == 'giadinh':
        bg = (f'<rect x="{x0}" y="{y0}" width="{PW}" height="{PH}" fill="#bfe6ff"/>'
              f'<circle cx="{x0 + 520}" cy="{y0 + 170}" r="70" fill="#ffe27a"/>'
              f'<rect x="{x0}" y="{y0 + 700}" width="{PW}" height="{PH - 700}" fill="#8fd07a"/>'
              f'<ellipse cx="{x0 + 120}" cy="{y0 + 700}" rx="160" ry="70" fill="#6fb35d"/>')
        ppl = (character('MINH', x0 + 330, y0 + 960, H=78, expr='happy', tag=False, pose=dict(ra1=60, ra2=70, la1=-60, la2=-70))
               + character('HUONG', x0 + 170, y0 + 960, H=78, expr='happy', tag=False, bag=False)
               + character('CON', x0 + 490, y0 + 960, H=78, facing=-1, expr='happy', tag=False))
    else:
        bg = (f'<rect x="{x0}" y="{y0}" width="{PW}" height="{PH}" fill="#3a2430"/>'
              + ''.join(f'<circle cx="{x0 + 60 + i * 130}" cy="{y0 + 160}" r="16" fill="#ffd98a"/><circle cx="{x0 + 60 + i * 130}" cy="{y0 + 160}" r="60" fill="#ffd98a" opacity="0.15"/>' for i in range(5))
              + f'<rect x="{x0}" y="{y0 + 520}" width="{PW}" height="{PH - 520}" fill="#4a2c38"/>')
        ppl = (character('MINH', x0 + 110, y0 + 1130, H=150, sit=True, expr='happy', tag=False, pose=dict(ra1=75, ra2=88))
               + character('THAO', x0 + 510, y0 + 1130, H=150, sit=True, facing=-1, expr='happy', tag=False, pose=dict(ra1=60, ra2=150))
               + f'<rect x="{x0 + 150}" y="{y0 + 800}" width="{PW - 300}" height="40" fill="#f1e4d0" stroke="{INK}" stroke-width="6"/>'
               + f'<path d="M{x0 + 260},{y0 + 800} l18,-80 l18,80 Z" fill="#a8243c" stroke="{INK}" stroke-width="5"/><circle cx="{x0 + 360}" cy="{y0 + 790}" r="20" fill="#fff" stroke="{INK}" stroke-width="5"/>'
               + f'<rect x="{x0 + 170}" y="{y0 + 840}" width="{PW - 340}" height="200" fill="#e6d5bd" stroke="{INK}" stroke-width="6"/>')
    inner = f'<g transform="translate({cx:.1f},{cy:.1f}) scale({zoom:.3f}) translate({-cx:.1f},{-cy:.1f})">{bg}{ppl}</g>'
    if kind != 'giadinh':
        inner += f'<rect x="{x0}" y="{y0}" width="{PW}" height="{PH}" fill="#000" opacity="0.08"/>'
    return inner
