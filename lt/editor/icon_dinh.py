"""LIÊN THIÊN – bộ ICON tranh đất bãi bồi, hương ước, biên lai thuế bến, đèn hết dầu (21/12/2026 lượt 10:23, Vợ nhặt tập 19 «Người địa chủ xuất hiện").
Gọi từ lt_vv.icon sau icon_guong: ve(k, ts) trả SVG quanh gốc (0,0) = chân vật. Trên nền 'giay' đặt y 680–700, s 1.3–1.5.
  bac_dong (5 chồng đồng bạc mọc dần, chữ 50 ĐỒNG BẠC) | giay_canh (giấy LĨNH CANH BÃI BỒI, triện đỏ đóng xuống, dải đỏ 3 NGÀY)
  hom_moi (hòm gỗ mở nắp, trang hương ước bị mối xông loang dần, chữ MỐI XÔNG MẤT NỬA TRANG)
  ong_bien_lai (ống tre, tờ biên lai THUẾ BẾN – ĐẤT CÔNG LÀNG rút ra, triện LÀNG) | ghep_trang (trang sổ mối ăn đặt cạnh biên lai, hai chữ ĐẤT CÔNG sáng lên, KHỚP)
  den_tat (đèn dầu lửa lụi dần rồi tắt, khói, chữ HẾT DẦU) | ve_den (phên vẽ than: guồng → dây → cuộn dây đồng + nam châm → bóng đèn, dấu hỏi)"""
import math
from icon_bep import K, f, ez

TXT = 'font-family="Fira Sans" font-weight="900" text-anchor="middle" stroke="#fff" stroke-width="8" paint-order="stroke"'
CH = 'font-family="Fira Sans" font-weight="900" text-anchor="middle"'
DO, XANH, NAU = '#b8281e', '#2e7a3a', '#4a3c2c'


def _xu(x, y):
    return (f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="46" ry="15" fill="#d8dce0" stroke="{K}" stroke-width="4"/>'
            f'<ellipse cx="{f(x)}" cy="{f(y - 3)}" rx="30" ry="8" fill="none" stroke="#a0a8b0" stroke-width="3"/>')


def _bac_dong(ts):
    o = f'<ellipse cx="0" cy="6" rx="330" ry="26" fill="#00000028"/>'
    for j, x in enumerate((-240, -120, 0, 120, 240)):
        n = int(10 * ez((ts - j * .3) / .9))
        for i in range(n): o += _xu(x, -i * 16)
    q = ez((ts - 1.6) / .5)
    o += f'<text x="0" y="-250" font-size="{f(70 * (.6 + .4 * q))}" fill="#6a6a72" opacity="{f(q)}" {TXT}>50 ĐỒNG BẠC</text>'
    return o


def _giay_canh(ts):
    o = (f'<g transform="rotate(-2)"><path d="M-200 -560 H200 V0 H-200 Z" fill="#f4e8c8" stroke="{K}" stroke-width="8"/>'
         f'<text {CH} fill="{NAU}"><tspan x="0" y="-470" font-size="54">GIẤY</tspan><tspan x="0" y="-405" font-size="54">LĨNH CANH</tspan>'
         f'<tspan x="0" y="-325" font-size="36">BÃI BỒI BẾN SÔNG</tspan></text>'
         + ''.join(f'<path d="M-150 {-270 + i * 34} h{(300, 260, 290, 200)[i]}" stroke="#8a7a5a" stroke-width="6" stroke-linecap="round"/>' for i in range(4)) + '</g>')
    q = ez((ts - .9) / .25); s = 1.6 - .6 * q
    o += f'<g transform="translate(90 -90) scale({f(s)}) rotate(-8)" opacity="{f(q)}"><rect x="-56" y="-56" width="112" height="112" rx="8" fill="none" stroke="{DO}" stroke-width="10"/><text {CH} fill="{DO}" font-size="34"><tspan x="0" y="-6">LÝ</tspan><tspan x="0" y="32">TRƯỞNG</tspan></text></g>'
    q2 = ez((ts - 1.8) / .4)
    o += f'<g opacity="{f(q2)}"><rect x="-250" y="30" width="500" height="86" rx="10" fill="{DO}" stroke="{K}" stroke-width="6"/><text x="0" y="92" {CH} font-size="50" fill="#fff">HẠN 3 NGÀY</text></g>'
    return o


def _trang(w=300, h=380, an=0.0, ts=0.0, sang=0.0):
    """trang hương ước chữ Hán (nét giả), an = mức mối ăn 0–1 (nửa dưới loang lỗ), sang = độ sáng chữ ĐẤT CÔNG."""
    o = f'<rect x="{-w / 2}" y="{-h}" width="{w}" height="{h}" fill="#ecdcae" stroke="{K}" stroke-width="6"/>'
    for c in range(5):
        for r in range(7):
            x = w / 2 - 40 - c * (w - 60) / 4.5; y = -h + 40 + r * (h - 70) / 6.5
            o += f'<path d="M{f(x - 12)} {f(y)} h24 M{f(x)} {f(y - 12)} v24 M{f(x - 10)} {f(y + 10)} l20 -6" stroke="#3a2e22" stroke-width="4"/>'
    if sang > 0:
        o += (f'<rect x="{f(w / 2 - 72)}" y="{-h + 20}" width="62" height="130" rx="8" fill="#ffd21f" opacity="{f(.55 * sang)}"/>'
              f'<text x="{f(w / 2 - 41)}" y="{-h + 70}" {CH} font-size="26" fill="{XANH}" opacity="{f(sang)}"><tspan x="{f(w / 2 - 41)}">ĐẤT</tspan><tspan x="{f(w / 2 - 41)}" dy="34">CÔNG</tspan></text>')
    if an > 0:
        for i in range(int(22 * an)):
            x = -w / 2 + 10 + (i * 97) % (w - 20); y = -h * .48 + (i * 53) % int(h * .46)
            r = 16 + (i * 7) % 26
            o += f'<path d="M{f(x - r)} {f(y)} q{f(r * .4)} {f(-r * 1.1)} {f(r)} {f(-r * .7)} q{f(r * 1.1)} {f(r * .2)} {f(r * .8)} {f(r)} q{f(-r * .5)} {f(r * .9)} {f(-r * 1.2)} {f(r * .5)} Z" fill="#7a5a36" stroke="#4a3420" stroke-width="3"/>'
    return o


def _hom_moi(ts):
    o = (f'<path d="M-330 0 V-170 H330 V0 Z" fill="#6a3e24" stroke="{K}" stroke-width="8"/><path d="M-330 -170 L-290 -420 H290 L330 -170" fill="#4a2a18" stroke="{K}" stroke-width="8"/>'
         f'<rect x="-40" y="-120" width="80" height="50" rx="6" fill="#c89a40" stroke="{K}" stroke-width="5"/>')
    q = ez((ts - .3) / .6)
    o += f'<g transform="translate(0 {f(-150 - 60 * q)})">{_trang(320, 400, an=ez((ts - 1.0) / 1.6), ts=ts)}</g>'
    q2 = ez((ts - 2.2) / .4)
    o += f'<text x="0" y="-660" font-size="52" fill="{DO}" opacity="{f(q2)}" {TXT}>MỐI XÔNG MẤT NỬA TRANG</text>'
    return o


def _bien_lai(sang=0.0):
    return (f'<rect x="-150" y="-300" width="300" height="300" fill="#f0e2b4" stroke="{K}" stroke-width="6"/>'
            f'<text {CH} fill="{NAU}"><tspan x="0" y="-238" font-size="40">BIÊN LAI</tspan><tspan x="0" y="-190" font-size="40">THUẾ BẾN</tspan></text>'
            f'<rect x="-120" y="-160" width="240" height="56" rx="8" fill="#ffd21f" opacity="{f(.55 * sang)}"/>'
            f'<text x="0" y="-118" {CH} font-size="34" fill="{XANH}">ĐẤT CÔNG LÀNG</text>'
            + ''.join(f'<path d="M-110 {-80 + i * 26} h{(200, 150)[i]}" stroke="#8a7a5a" stroke-width="5" stroke-linecap="round"/>' for i in range(2))
            + f'<circle cx="80" cy="-40" r="34" fill="none" stroke="{DO}" stroke-width="7"/><text x="80" y="-30" {CH} font-size="26" fill="{DO}">LÀNG</text>')


def _ong_bien_lai(ts):
    o = f'<g transform="translate(-200 0) rotate(-70)"><rect x="0" y="-60" width="420" height="120" rx="20" fill="#c8b070" stroke="{K}" stroke-width="7"/><path d="M140 -60 v120 M290 -60 v120" stroke="#9a8448" stroke-width="8"/></g>'
    q = ez((ts - .4) / 1.0)
    o += f'<g transform="translate({f(-120 + 260 * q)} {f(-40 - 40 * q)}) rotate({f(-30 + 32 * q)}) scale({f(.4 + .6 * q)})">{_bien_lai(ez((ts - 1.6) / .5))}</g>'
    return o


def _ghep_trang(ts):
    sang = ez((ts - 1.0) / .6)
    o = f'<g transform="translate(-190 0)">{_trang(300, 420, an=1.0, sang=sang)}</g><g transform="translate(200 -40)">{_bien_lai(sang)}</g>'
    q = ez((ts - 1.8) / .4)
    o += f'<path d="M-60 -360 Q10 -420 80 -360" stroke="{XANH}" stroke-width="10" fill="none" opacity="{f(q)}"/><path d="M66 -380 L84 -356 L56 -350" stroke="{XANH}" stroke-width="10" fill="none" opacity="{f(q)}"/>'
    o += f'<text x="0" y="-480" font-size="70" fill="{XANH}" opacity="{f(q)}" {TXT}>KHỚP</text>'
    return o


def _den_tat(ts):
    o = (f'<path d="M-90 0 Q-100 -40 -60 -60 H60 Q100 -40 90 0 Z" fill="#8a6a3a" stroke="{K}" stroke-width="6"/>'
         f'<path d="M-40 -60 Q-70 -150 -40 -250 H40 Q70 -150 40 -60 Z" fill="#dfe8ec" fill-opacity=".55" stroke="{K}" stroke-width="6"/>'
         f'<rect x="-50" y="-272" width="100" height="24" rx="6" fill="#6a5a3a" stroke="{K}" stroke-width="5"/><path d="M0 -60 V-110" stroke="#3a2e22" stroke-width="8"/>')
    q = max(0.0, 1 - ts / 2.2); fl = q * (1 + .12 * math.sin(ts * 23))
    if q > 0:
        o += f'<path d="M0 -110 q{f(-22 * fl)} {f(-36 * fl)} 0 {f(-80 * fl)} q{f(22 * fl)} {f(44 * fl)} 0 {f(80 * fl)} Z" fill="#ffb02a" stroke="#d86a1a" stroke-width="4"/>'
        o += f'<circle cx="0" cy="-150" r="{f(170 * q)}" fill="#ffd21f" opacity="{f(.25 * q)}"/>'
    else:
        k = ts - 2.2
        o += ''.join(f'<path d="M{f(6 * math.sin(k * 3 + j))} {f(-120 - j * 40 - k * 40)} q-14 -16 0 -32" stroke="#8f8a84" stroke-width="6" fill="none" opacity="{f(max(0, .8 - k * .4))}"/>' for j in range(3))
    q2 = ez((ts - 2.3) / .4)
    o += f'<text x="0" y="-360" font-size="64" fill="{DO}" opacity="{f(q2)}" {TXT}>HẾT DẦU</text>'
    return o


def _ve_den(ts):
    c = '#1e1a16'
    o = f'<rect x="-420" y="-560" width="840" height="540" rx="10" fill="#d8bc78" stroke="{K}" stroke-width="8"/>'
    o += ''.join(f'<path d="M{x} -556 V-24" stroke="#b89a58" stroke-width="4"/>' for x in range(-400, 420, 40))
    q = [ez((ts - i * .7) / .6) for i in range(5)]
    rot = ts * 40
    o += f'<g transform="translate(-300 -300) rotate({f(rot)})" opacity="{f(q[0])}"><circle r="90" fill="none" stroke="{c}" stroke-width="10"/>' + ''.join(f'<path d="M0 0 L{f(90 * math.cos(b))} {f(90 * math.sin(b))}" stroke="{c}" stroke-width="7"/>' for b in [i * math.pi / 4 for i in range(8)]) + '</g>'
    o += f'<path d="M-200 -300 H-110 M-130 -318 L-110 -300 L-130 -282" stroke="{c}" stroke-width="9" fill="none" opacity="{f(q[1])}"/>'
    o += f'<g opacity="{f(q[2])}"><rect x="-90" y="-350" width="60" height="100" fill="#8a8a90" stroke="{c}" stroke-width="7"/><path d="M-30 -300 ' + ' '.join(f'q15 -36 30 0' for _ in range(4)) + f'" stroke="#c87a3a" stroke-width="9" fill="none"/></g>'
    o += f'<path d="M110 -300 H170 M150 -318 L170 -300 L150 -282" stroke="{c}" stroke-width="9" fill="none" opacity="{f(q[3])}"/>'
    gl = .5 + .5 * math.sin(ts * 6) if ts > 3.2 else 0
    o += f'<g transform="translate(270 -300)" opacity="{f(q[4])}"><circle r="{f(80 + 30 * gl)}" fill="#ffd21f" opacity="{f(.35 * gl)}"/><circle cy="-10" r="56" fill="none" stroke="{c}" stroke-width="9"/><path d="M-26 40 h52 v30 h-52 Z" fill="none" stroke="{c}" stroke-width="8"/><path d="M-14 -4 l14 -18 l14 18" stroke="{c}" stroke-width="6" fill="none"/></g>'
    o += f'<text x="270" y="-150" font-size="90" fill="{DO}" opacity="{f(ez((ts - 3.4) / .4))}" {CH}>?</text>'
    return o


def ve(k, ts):
    if k == 'bac_dong': return _bac_dong(ts)
    if k == 'giay_canh': return _giay_canh(ts)
    if k == 'hom_moi': return _hom_moi(ts)
    if k == 'ong_bien_lai': return _ong_bien_lai(ts)
    if k == 'ghep_trang': return _ghep_trang(ts)
    if k == 'den_tat': return _den_tat(ts)
    if k == 've_den': return _ve_den(ts)
    return None
