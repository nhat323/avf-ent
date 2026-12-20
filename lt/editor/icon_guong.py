"""LIÊN THIÊN – guồng nước kéo máy xay (21/12/2026, Vợ nhặt tập 18 «Dòng nước biết làm việc»).
NỀN 'ben' / 'ben_dem': bến sông khúc gốc gạo – bờ bên kia lũy tre, mặt sông rộng (y 330–640), cây gạo bên trái, lán xưởng mái rạ bên phải, bãi cát gần (đứng ở GY 700).
ICON (gốc (0,0) = chân vật; guồng đặt trên nền 'ben' ở x 470, y 640, s 1.0):
  guong_dung (guồng gác trên hai cột, đứng yên) | guong_cham (quay chậm, nước lướt mép cánh) | ke_coc (guồng chậm + hai hàng cọc kè mọc dần)
  guong_nhanh (có kè, máng hẹp, quay nhanh, nước bắn) | guong_ngap (nước lên, guồng chìm quá nửa, đứng, cột xiêu, mưa)
  guong_may (cột khấc + kè + dây mây chạy vào lán, quay đều) | ong_buong (guồng có ống bương múc nước đổ máng tre ra luống rau)
  tha_phao (quả bưởi khô trôi giữa hai cọc, đếm NHỊP 1→7) | guong_lam (đóng guồng trên giá trong xưởng: nan, vành, cánh phên hiện dần)
  ke_so_do (nền 'giay': nhìn từ trên – sông rộng, hai hàng cọc xiên như phễu, máng hẹp, mũi tên nước)
  day_truot (nền 'giay': ròng rọc to + ống nhỏ, dây thừng ướt trượt) | day_so8 (nền 'giay': dây mây quấn số 8 + hòn đá căng dây)
  cot_khac (nền 'giay': cột gỗ 7 khấc, ổ trục gỗ ổi, đòn bẩy nhấc lên một khấc, mực nước dâng) | may_puli (máy xay trong lán chạy bằng dây, không tay quay)
Cỡ: icon trên nền 'giay' đặt y 640–690, s 1.4–1.6."""
import math
from icon_bep import K, f, ez, bong
from icon_xay import _may

GO, GO2, GO3 = '#b88a52', '#8a6236', '#d8b27a'
TRE, TRE2 = '#c8b070', '#9a8448'
NUOC, NUOC2 = '#5a8aa8', '#d8ecf4'
PW, PH, H0 = 1012, 768, 470
TXT = 'font-family="Fira Sans" font-weight="900" text-anchor="middle" stroke="#fff" stroke-width="8" paint-order="stroke"'


# ---------------- NỀN ----------------
def nen(base, ts, night):
    import vv_chibi as V
    o = [f'<path d="M0 250 Q250 220 520 246 Q780 226 {PW} 244 V340 H0 Z" fill="#8ab060" stroke="{K}" stroke-width="3"/>']   # bờ bên kia
    for i, x in enumerate((180, 330, 600, 720, 880)): o.append(V.bamboo(x, 300, .62, ts + i))
    o.append(f'<rect x="0" y="330" width="{PW}" height="320" fill="{NUOC}" stroke="{K}" stroke-width="3"/>')
    for i in range(14):
        x = (i * 151 + ts * 30) % (PW + 140) - 70; y = 352 + (i * 47) % 270
        o.append(f'<path d="M{f(x)} {y} q16 -7 32 0 q16 7 32 0" stroke="{NUOC2}" stroke-width="3.5" fill="none" opacity=".8"/>')
    o.append(f'<path d="M0 640 Q300 618 560 636 Q800 650 {PW} 628 V{PH} H0 Z" fill="#d2b282" stroke="{K}" stroke-width="4"/>')   # bãi cát gần
    for i in range(7): o.append(f'<path d="M{40 + i * 150} {690 + (i % 3) * 22} q30 -8 60 0" stroke="#b89466" stroke-width="5" fill="none"/>')
    # cây gạo bên trái (hoa đỏ)
    sw = 3 * math.sin(ts * 1.1)
    o.append(f'<path d="M70 660 Q58 460 92 250" stroke="#6a4a2a" stroke-width="34" fill="none"/><path d="M90 330 Q170 290 240 316 M84 400 Q24 370 -20 384 M92 270 Q150 220 210 228" stroke="#6a4a2a" stroke-width="12" fill="none"/>')
    for i in range(16):
        o.append(f'<circle cx="{f((i * 67) % 260 - 20 + sw)}" cy="{210 + (i * 41) % 190}" r="13" fill="#d8322a" stroke="{K}" stroke-width="3"/>')
    # lán xưởng mái rạ bên phải (sát bãi)
    o.append(f'<path d="M800 660 V470 M990 660 V470" stroke="{K}" stroke-width="20"/><path d="M800 660 V470 M990 660 V470" stroke="#b8a050" stroke-width="12"/>')
    o.append(f'<path d="M760 486 L860 400 H1012 V486 Z" fill="#b8954e" stroke="{K}" stroke-width="6" stroke-linejoin="round"/>' + ''.join(f'<path d="M{776 + i * 26} 484 l{-4 + (i % 2) * 8} 16" stroke="#8a6a30" stroke-width="3"/>' for i in range(9)))
    o.append(f'<rect x="830" y="560" width="140" height="80" fill="#5a3e24" stroke="{K}" stroke-width="4" opacity=".55"/>')
    if not night: o.append(V._smoke(930, 400, ts, 120))
    return ''.join(o)


# ---------------- GUỒNG ----------------
def _phen(w, h):
    o = f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" fill="{TRE}" stroke="{K}" stroke-width="4"/>'
    o += ''.join(f'<path d="M{f(-w / 2 + 6 + j * 10)} {-h / 2 + 3} V{h / 2 - 3}" stroke="{TRE2}" stroke-width="2"/>' for j in range(int((w - 6) / 10)))
    return o


def _banh(rot, r=170, n=12, cs=1.0, ong=False, gay=()):
    """bánh guồng nhìn thẳng mặt, tâm (0,0): vành đôi tre, nan, cánh phên ở vành (cs = độ hiện cánh 0–1), ống bương nghiêng (ong)."""
    o = f'<g transform="rotate({f(rot)})">'
    for i in range(n):
        if i in gay: continue
        a = 2 * math.pi * i / n
        o += f'<path d="M{f(28 * math.cos(a))} {f(28 * math.sin(a))} L{f(r * math.cos(a))} {f(r * math.sin(a))}" stroke="{TRE2}" stroke-width="10" stroke-linecap="round"/>'
    o += f'<circle r="{r}" fill="none" stroke="{K}" stroke-width="14"/><circle r="{r}" fill="none" stroke="{TRE}" stroke-width="8"/>'
    o += f'<circle r="{r - 22}" fill="none" stroke="{K}" stroke-width="9"/><circle r="{r - 22}" fill="none" stroke="{TRE}" stroke-width="4"/>'
    for i in range(int(round(n * cs))):
        a = 2 * math.pi * i / n + math.pi / n
        o += f'<g transform="translate({f((r + 8) * math.cos(a))} {f((r + 8) * math.sin(a))}) rotate({f(math.degrees(a))})">{_phen(66, 40)}</g>'
        if ong:
            o += f'<g transform="translate({f((r - 6) * math.cos(a - .26))} {f((r - 6) * math.sin(a - .26))}) rotate({f(math.degrees(a) + 120)})"><rect x="-12" y="-36" width="24" height="72" rx="8" fill="#8aa84a" stroke="{K}" stroke-width="4"/><path d="M-12 -16 H12 M-12 14 H12" stroke="#5a7a2a" stroke-width="3"/></g>'
    o += f'</g><circle r="30" fill="{GO2}" stroke="{K}" stroke-width="7"/><circle r="9" fill="{K}"/>'
    return o


def _cot(x, top, tilt=0.0, khac=False, h=None):
    h = h or -top
    o = f'<g transform="rotate({f(tilt)} {x} 0)"><rect x="{x - 16}" y="{top}" width="32" height="{h + 40}" fill="{GO2}" stroke="{K}" stroke-width="6"/>'
    if khac: o += ''.join(f'<path d="M{x - 16} {top + 20 + j * 28} l14 10 l-14 10" fill="#5a3a1e" stroke="{K}" stroke-width="3"/>' for j in range(7))
    return o + '</g>'


def guong(ts, w=0.0, lv=0.0, ke=0.0, day=False, khac=False, ong=False, tilt=0.0, mua=False, cs=1.0, nuoc=True, splash=None, nhanh=False):
    """w = độ/giây (quay ngược kim đồng hồ: nước đẩy cánh dưới sang phải → quay thuận chiều kim, dùng dấu +); lv = mực nước dâng (đơn vị); ke = độ hiện kè."""
    cy, r = -230, 170
    rot = ts * w
    o = bong(260, 4)
    # cột sau
    o += _cot(-60, cy - 30, tilt, khac) if khac else f'<g transform="rotate({f(tilt)} 0 0)"><path d="M0 {cy} L-70 20 M0 {cy} L70 20" stroke="{GO2}" stroke-width="24" stroke-linecap="round"/><path d="M0 {cy} L-70 20 M0 {cy} L70 20" stroke="{K}" stroke-width="3" opacity=".4"/></g>'
    if day:   # ròng rọc to đồng trục + dây chạy vào lán (sang phải)
        o += f'<path d="M0 {cy - 96} L560 {cy + 40} M0 {cy + 96} L560 {cy + 70}" stroke="#7a5a2a" stroke-width="9"/>'
        o += ''.join(f'<circle cx="{f(560 * q)}" cy="{f(cy - 96 + 136 * q)}" r="5" fill="#4a3018" opacity=".8"/>' for q in [((ts * .9 + j / 8) % 1) for j in range(8)])
    o += f'<g transform="translate(0 {cy}) rotate({f(tilt)})">' + _banh(rot, r, cs=cs, ong=ong) + '</g>'
    if day: o += f'<g transform="translate(0 {cy}) rotate({f(rot)})"><circle r="96" fill="none" stroke="{GO}" stroke-width="16"/><circle r="96" fill="none" stroke="{K}" stroke-width="3"/><path d="M-96 0 H96 M0 -96 V96" stroke="{GO2}" stroke-width="10"/></g>'
    if khac: o += _cot(60, cy - 30, tilt, True) + f'<rect x="-80" y="{cy - 14}" width="160" height="28" fill="#6a4424" stroke="{K}" stroke-width="5" transform="rotate({f(tilt)} 0 0)"/>'
    if ong:   # máng tre hứng nước ở đỉnh trái + dòng nước chảy ra
        o += f'<path d="M-40 {cy - r - 40} L-330 {cy - r + 20} L-334 {cy - r + 4} L-44 {cy - r - 56} Z" fill="{TRE}" stroke="{K}" stroke-width="5"/>'
        for j in range(8):
            q = (ts * 1.5 + j / 8) % 1
            o += f'<circle cx="{f(-50 - 280 * q)}" cy="{f(cy - r - 50 + 62 * q)}" r="7" fill="#9fd0e8" stroke="#2e5a8a" stroke-width="2"/>'
            q2 = (ts * 2 + j / 8) % 1
            o += f'<circle cx="{f(-20 + 14 * math.sin(j))}" cy="{f(cy - r - 30 + 10 * q2)}" r="5" fill="#9fd0e8" opacity="{f(1 - q2)}"/>'
    if nuoc:
        top = -150 - lv
        c = '#7a8a7a' if lv > 50 else NUOC
        o += f'<rect x="-900" y="{f(top)}" width="1800" height="{f(-top + 4)}" fill="{c}" opacity=".8"/>'
        o += ''.join(f'<path d="M{f((j * 97 + ts * (90 if nhanh else 30)) % 1200 - 600)} {f(top + 18 + (j * 23) % max(20, -top - 30))} q14 -6 28 0 q14 6 28 0" stroke="{NUOC2}" stroke-width="3.5" fill="none" opacity=".85"/>' for j in range(16))
        if nhanh:
            o += ''.join(f'<path d="M{f(-300 + ((ts * 260 + j * 80) % 260))} {f(top + 30 + j * 14)} h46 l-10 -8 M{f(-254 + ((ts * 260 + j * 80) % 260))} {f(top + 30 + j * 14)} l-10 8" stroke="#ffffff" stroke-width="4" fill="none" opacity=".9"/>' for j in range(4))
        sp = (1.0 if nhanh else .25) if splash is None else splash
        if sp > 0 and w:
            for j in range(10):
                q = (ts * 1.6 + j / 10) % 1
                o += f'<circle cx="{f(70 + 120 * q + 10 * math.sin(j))}" cy="{f(top - 60 * sp * math.sin(math.pi * q))}" r="{f(4 + 5 * sp)}" fill="#ffffff" opacity="{f(.9 * (1 - q))}"/>'
    if ke > 0:   # hai hàng cọc tre kè + phên chắn, trước guồng
        for side in (-1, 1):
            n = int(5 * ez(ke * 1.2))
            for j in range(n):
                x = side * (210 + j * 30); y = -150 - lv + 30 + j * 14
                o += f'<path d="M{x} {f(y - 120)} V{f(y + 40)}" stroke="#8a7438" stroke-width="13" stroke-linecap="round"/><path d="M{x - 5} {f(y - 120)} h10" stroke="{K}" stroke-width="4"/>'
            if n > 1:
                x0, x1 = side * 210, side * (210 + (n - 1) * 30)
                o += f'<path d="M{x0} {f(-150 - lv - 40)} L{x1} {f(-150 - lv - 40 + (n - 1) * 14)} L{x1} {f(-150 - lv + 40 + (n - 1) * 14)} L{x0} {f(-150 - lv + 40)} Z" fill="{TRE}" stroke="{K}" stroke-width="4" opacity=".9"/>'
    if mua:
        o += ''.join(f'<path d="M{f((j * 71 + ts * 300) % 900 - 450)} {f(-620 + ((j * 131 + ts * 900) % 640))} l-10 34" stroke="#cfe0f0" stroke-width="4" opacity=".8"/>' for j in range(40))
    return o


def _tha_phao(ts):
    o = ''
    for x in (-320, 320):
        o += f'<path d="M{x} -230 V10" stroke="#8a7438" stroke-width="14" stroke-linecap="round"/><path d="M{x - 6} -230 h12" stroke="{K}" stroke-width="5"/>'
    q = min(1.0, ts / 4.6); x = -340 + 680 * q; y = -150 + 6 * math.sin(ts * 4)
    o += f'<path d="M{f(x - 60)} {f(y + 22)} q20 -8 40 0" stroke="{NUOC2}" stroke-width="4" fill="none"/>'
    o += f'<circle cx="{f(x)}" cy="{f(y)}" r="32" fill="#c8c050" stroke="{K}" stroke-width="5"/><path d="M{f(x)} {f(y - 32)} v-12" stroke="#5a7a2a" stroke-width="5"/>'
    n = min(7, 1 + int(ts / .66))
    o += f'<text x="0" y="-300" font-size="72" fill="#2e5a8a" {TXT}>NHỊP {n}</text>'
    return o


def _guong_lam(ts):
    o = f'<path d="M-300 0 L-240 -150 L-180 0 M180 0 L240 -150 L300 0" stroke="{GO2}" stroke-width="18" stroke-linecap="round"/>'   # hai giá chữ A
    o += f'<path d="M-300 -150 H300" stroke="#6a4424" stroke-width="26" stroke-linecap="round"/>'   # trục gỗ xoan
    n = int(12 * ez(ts / 1.8)); cs = ez((ts - 1.6) / 2.0)
    o += f'<g transform="translate(0 -310)">'
    for i in range(n):
        a = 2 * math.pi * i / 12
        o += f'<path d="M0 0 L{f(170 * math.cos(a))} {f(170 * math.sin(a))}" stroke="{TRE2}" stroke-width="10" stroke-linecap="round"/>'
    o += f'<circle r="170" fill="none" stroke="{K}" stroke-width="14" opacity="{f(ez(ts / .8))}"/><circle r="170" fill="none" stroke="{TRE}" stroke-width="8" opacity="{f(ez(ts / .8))}"/>'
    for i in range(int(round(12 * cs))):
        a = 2 * math.pi * i / 12 + math.pi / 12
        o += f'<g transform="translate({f(178 * math.cos(a))} {f(178 * math.sin(a))}) rotate({f(math.degrees(a))})">{_phen(66, 40)}</g>'
    o += f'<circle r="30" fill="{GO2}" stroke="{K}" stroke-width="7"/></g>'
    o += f'<text x="0" y="-530" font-size="44" fill="#6a3a1a" {TXT}>{int(round(12 * cs))} CÁNH PHÊN</text>'
    return o


def _ke_so_do(ts):
    o = f'<rect x="-420" y="-520" width="840" height="400" fill="#a8cce0" stroke="{K}" stroke-width="6"/>'
    o += f'<rect x="-420" y="-560" width="840" height="40" fill="#8ab060" stroke="{K}" stroke-width="4"/><rect x="-420" y="-120" width="840" height="40" fill="#d2b282" stroke="{K}" stroke-width="4"/>'
    q = ez(ts / 2.0)
    for j in range(6):   # hai hàng cọc xiên như phễu
        if j / 6 > q: break
        for s in (-1, 1):
            x = -360 + j * 50; y = -320 + s * (180 - j * 26)
            o += f'<circle cx="{x}" cy="{y}" r="11" fill="#8a7438" stroke="{K}" stroke-width="3"/>'
    if q > .5:
        o += f'<path d="M-360 -500 L-110 -370 M-360 -140 L-110 -270" stroke="{TRE2}" stroke-width="10" opacity="{f((q - .5) * 2)}"/>'
    o += f'<rect x="-100" y="-370" width="60" height="100" fill="{GO}" stroke="{K}" stroke-width="5"/>'   # guồng trong máng
    for j in range(5):   # mũi tên nước
        p = (ts * .6 + j / 5) % 1
        x = -400 + 300 * p; y = -320 + (j - 2) * 60 * (1 - p)
        o += f'<path d="M{f(x)} {f(y)} h40 l-12 -10 M{f(x + 40)} {f(y)} l-12 10" stroke="#2e5a8a" stroke-width="5" fill="none"/>'
    for j in range(3):
        p = (ts * 1.4 + j / 3) % 1
        o += f'<path d="M{f(-40 + 380 * p)} -320 h70 l-18 -14 M{f(30 + 380 * p)} -320 l-18 14" stroke="#c8302a" stroke-width="8" fill="none"/>'
    o += f'<text x="-260" y="-580" font-size="40" fill="#2e5a8a" {TXT}>SÔNG RỘNG</text><text x="190" y="-580" font-size="40" fill="#c8302a" {TXT}>MÁNG HẸP: NƯỚC XIẾT</text>'
    return o


def _day(ts, so8=False):
    o = ''
    ra, rb = 170, 60; ax, bx, y = -230, 260, -300
    wa = 50; ra_ = ts * wa
    if so8:
        rb_ = -ts * wa * ra / rb
        o += f'<path d="M{ax} {y - ra} L{bx} {y + rb} M{ax} {y + ra} L{bx} {y - rb}" stroke="#7a5a2a" stroke-width="12"/>'   # chéo số 8
        o += f'<path d="M{(ax + bx) / 2 + 60} {y + 50} V{y + 170}" stroke="#5a4a2a" stroke-width="5"/><path d="M{(ax + bx) / 2 + 20} {y + 170} q40 -30 80 0 q10 40 -40 50 q-50 -10 -40 -50 Z" fill="#8e8a84" stroke="{K}" stroke-width="6"/>'
        lab, col = 'DÂY MÂY QUẤN SỐ 8', '#2e7a3a'
    else:
        slip = 0.35 + 0.35 * math.sin(ts * 3)
        rb_ = ts * wa * ra / rb * slip
        o += f'<path d="M{ax} {y - ra} L{bx} {y - rb} M{ax} {y + ra} L{bx} {y + rb}" stroke="#a89060" stroke-width="12"/>'
        for j in range(5):
            q = (ts * 1.3 + j / 5) % 1
            o += f'<path d="M{f(bx - 30 + 20 * j)} {f(y + rb + 40 * q)} q-8 12 0 18 q8 -6 0 -18 Z" fill="#9fd0e8" stroke="{K}" stroke-width="2" opacity="{f(1 - q)}"/>'
        o += f'<path d="M{bx + 80} {y - 40} l30 -20 M{bx + 84} {y} l36 0 M{bx + 80} {y + 40} l30 20" stroke="#c8302a" stroke-width="7"/>'
        lab, col = 'DÂY THỪNG ƯỚT: TRƯỢT', '#a83a2a'
    o += f'<g transform="translate({ax} {y}) rotate({f(ra_)})"><circle r="{ra}" fill="{GO3}" stroke="{K}" stroke-width="8"/><circle r="{ra - 18}" fill="none" stroke="{GO2}" stroke-width="5"/><path d="M-{ra - 20} 0 H{ra - 20} M0 -{ra - 20} V{ra - 20}" stroke="{GO2}" stroke-width="16"/></g><circle cx="{ax}" cy="{y}" r="20" fill="{K}"/>'
    o += f'<g transform="translate({bx} {y}) rotate({f(rb_)})"><circle r="{rb}" fill="#8a5a32" stroke="{K}" stroke-width="7"/><path d="M-{rb - 8} 0 H{rb - 8}" stroke="#5a3418" stroke-width="10"/></g><circle cx="{bx}" cy="{y}" r="12" fill="{K}"/>'
    o += f'<text x="{ax}" y="{y + ra + 70}" font-size="34" fill="#6a3a1a" {TXT}>TRỤC GUỒNG</text><text x="{bx}" y="{y + ra + 70}" font-size="34" fill="#6a3a1a" {TXT}>TRỤC MÁY</text>'
    o += f'<text x="0" y="{y - ra - 50}" font-size="46" fill="{col}" {TXT}>{lab}</text>'
    return o


def _cot_khac(ts):
    o = f'<rect x="-420" y="-160" width="840" height="160" fill="{NUOC}" opacity=".85"/>'
    q = ez((ts - .8) / 1.6); lvl = -160 - 56 * q
    o += f'<rect x="-420" y="{f(lvl)}" width="840" height="{f(-lvl - 160)}" fill="{NUOC}" opacity=".7"/><path d="M-420 {f(lvl)} H420" stroke="#2e5a8a" stroke-width="6"/>'
    o += f'<rect x="-60" y="-600" width="120" height="620" fill="{GO2}" stroke="{K}" stroke-width="7"/>'
    for j in range(7):
        yy = -560 + j * 64
        o += f'<path d="M60 {yy} l40 14 v30 h-40" fill="#5a3a1e" stroke="{K}" stroke-width="4"/>'
    yb = -560 + 4 * 64 - 64 * q
    o += f'<rect x="60" y="{f(yb - 46)}" width="130" height="50" fill="#7a4a2a" stroke="{K}" stroke-width="6"/><circle cx="160" cy="{f(yb - 70)}" r="40" fill="#6a4424" stroke="{K}" stroke-width="7"/>'
    o += f'<path d="M190 {f(yb - 20)} L380 {f(yb + 50 + 30 * (1 - q))}" stroke="#7a5632" stroke-width="18" stroke-linecap="round"/>'   # đòn bẩy
    o += f'<path d="M260 {f(yb + 30)} l-22 40 h44 Z" fill="#8e8a84" stroke="{K}" stroke-width="5"/>'
    o += f'<text x="-250" y="{f(lvl - 20)}" font-size="34" fill="#2e5a8a" {TXT}>NƯỚC LÊN</text>'
    o += f'<text x="0" y="-650" font-size="46" fill="#2e7a3a" {TXT}>NHẤC LÊN MỘT KHẤC</text>'
    return o


def _may_puli(ts):
    rot = ts * 110
    o = _may(ts, rot, n_long=12, r_long=62, banh_da=1.0, tay=False, gao_=1.0, trau_=1.0)
    cx, cy = -130, -250
    o += f'<path d="M{cx} {cy - 70} L-620 {cy - 180} M{cx} {cy + 70} L-620 {cy - 120}" stroke="#7a5a2a" stroke-width="9"/>'
    o += f'<g transform="translate({cx} {cy}) rotate({f(-rot * 2)})"><circle r="70" fill="#8a5a32" stroke="{K}" stroke-width="7"/><path d="M-60 0 H60 M0 -60 V60" stroke="#5a3418" stroke-width="10"/></g>'
    return o


def _vong(ts):
    """võng điều: đòn tre dài + võng vải điều đỏ trũng giữa, tua vàng, mui che; gốc = chân người khiêng trước (bên phải), đòn ở tầm vai."""
    b = 6 * math.sin(ts * 5)
    o = f'<path d="M-560 {f(-300 + b)} L60 {f(-300 - b)}" stroke="#7a5a2a" stroke-width="16" stroke-linecap="round"/>'
    o += f'<path d="M-470 {f(-296 + b)} Q-250 {f(-150)} -40 {f(-296 - b)}" fill="#c8302a" stroke="{K}" stroke-width="6"/>'
    o += ''.join(f'<path d="M{-440 + j * 40} {f(-250 + 60 * math.sin(math.pi * (j + 1) / 12))} v18" stroke="#e8c040" stroke-width="5"/>' for j in range(11))
    o += f'<path d="M-420 {f(-300 + b)} Q-255 {f(-420)} -90 {f(-300 - b)}" fill="none" stroke="#3a2a1a" stroke-width="10"/>'
    return o


def ve(k, ts):
    if k == 'guong_dung': return guong(ts, 0, splash=0)
    if k == 'guong_cham': return guong(ts, 22, splash=.2)
    if k == 'ke_coc': return guong(ts, 22, ke=ez(ts / 3.5), splash=.2)
    if k == 'guong_nhanh': return guong(ts, 75, ke=1.0, nhanh=True)
    if k == 'guong_ngap': return guong(ts, 3 * math.sin(ts * 3), lv=120, ke=1.0, tilt=5, mua=True, splash=0)
    if k == 'guong_may': return guong(ts, 60, ke=1.0, day=True, khac=True, nhanh=True)
    if k == 'ong_buong': return guong(ts, 50, ke=1.0, khac=True, ong=True, nhanh=True)
    if k == 'tha_phao': return _tha_phao(ts)
    if k == 'guong_lam': return _guong_lam(ts)
    if k == 'ke_so_do': return _ke_so_do(ts)
    if k == 'day_truot': return _day(ts)
    if k == 'day_so8': return _day(ts, True)
    if k == 'cot_khac': return _cot_khac(ts)
    if k == 'may_puli': return _may_puli(ts)
    if k == 'mua': return ''.join(f'<path d="M{f((j * 71 + ts * 300) % 1400 - 700)} {f(-760 + ((j * 131 + ts * 900) % 800))} l-10 34" stroke="#cfe0f0" stroke-width="4" opacity=".8"/>' for j in range(70))
    if k == 'vong_dieu': return _vong(ts)
    return None
