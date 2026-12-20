"""LIÊN THIÊN – máy xay thóc quay tay: bánh răng chốt + bánh lồng đèn, bánh đà, nêm thớt, vấu nhấc chày (20/12/2026, Vợ nhặt tập 17 «Cỗ máy xay thóc»).
Gọi từ lt_vv.icon sau icon_cay: ve(k, ts) trả SVG quanh gốc (0,0)=chân vật.
  ICON: coi_xay_cu (cối xay tre trát đất kiểu cũ, tay cối đẩy kéo qua lại, trấu rơi) | chia_rang (đĩa gỗ, sợi dây quay chia 32 vạch, khoan lỗ cắm chốt)
        lap_banh (bánh to cắm chốt dần + lồng đèn nhỏ 8 song) | may_ket (thử lần 1: quay vài vòng, chốt lệch kẹt, một răng tre gãy bắn ra)
        rang_gay (cận: răng tre nứt toác / răng gỗ ổi già nguyên) | may_nang (thử lần 2: lồng nhỏ quay nhanh nhưng tay quay ì ạch, giọt mồ hôi)
        banh_da (lăn thớt cối đá cũ lắp vào trục tay quay, quay giữ đà) | may_xay (máy chạy đều: tay quay, bánh đà, bánh to, lồng đèn 16 song, cối xay quay, gạo chảy, trấu bay)
        nem_coi (mặt cắt hai thớt cối: khe hẹp hạt vỡ → gõ nêm, khe vừa hạt, gạo nguyên) | gao_lut (cận máng: gạo lứt chảy vào thúng, trấu bay)
        may_dung (máy đứng yên, lồng đèn 8 song) | vau_chay (trục bánh to có vấu gỗ, mỗi vòng đè đuôi cần, chày cối giã nhấc lên rồi nện) | ve_guong (phên vẽ than: guồng nước có cánh, mũi tên dòng nước, guồng quay dần)
Cỡ: cảnh s 0.75–1.0, y 700–740 (y ≤ 720 thì phụ đề không đè). Máy cao ~640 đơn vị: s ≤ 0.85."""
import math
from icon_bep import K, f, ez, bong
from icon_com import thung, gao, hat

GO, GO2, GO3 = '#b88a52', '#8a6236', '#d8b27a'
DA, DA2 = '#8e8a84', '#6a6660'
TRE, DAT = '#c8b070', '#9a7a52'


def _peg_wheel(cx, cy, r, n, rot, peg=14, gay=-1, op=1.0, hl=False):
    """bánh gỗ nhìn thẳng mặt: vành, nan hoa chữ thập, chốt răng nhô ra ở vành (vuông nhỏ)."""
    o = f'<g transform="translate({f(cx)} {f(cy)})" opacity="{f(op)}"><g transform="rotate({f(rot)})">'
    o += f'<circle r="{r}" fill="{GO}" stroke="{K}" stroke-width="8"/><circle r="{r - 26}" fill="{GO3}" stroke="{GO2}" stroke-width="5"/>'
    o += f'<path d="M{-r + 20} 0 H{r - 20} M0 {-r + 20} V{r - 20}" stroke="{GO2}" stroke-width="22" stroke-linecap="round"/>'
    o += f'<path d="M{-r + 20} 0 H{r - 20} M0 {-r + 20} V{r - 20}" stroke="{K}" stroke-width="4" fill="none" opacity=".5"/>'
    for i in range(n):
        if i == gay: continue
        a = 2 * math.pi * i / n; x, y = (r - 12) * math.cos(a), (r - 12) * math.sin(a)
        o += f'<rect x="{f(x - peg / 2)}" y="{f(y - peg / 2)}" width="{peg}" height="{peg}" rx="3" fill="{"#e8c890" if hl else "#6a4424"}" stroke="{K}" stroke-width="3" transform="rotate({f(math.degrees(a))} {f(x)} {f(y)})"/>'
    o += f'</g><circle r="22" fill="{GO2}" stroke="{K}" stroke-width="6"/></g>'
    return o


def _long_den(cx, y0, y1, r, n, ph, op=1.0):
    """bánh lồng đèn trục đứng nhìn ngang: hai đĩa tròn (elip) + n song gỗ; song trước đậm, song sau mờ; ph = góc quay (độ)."""
    o = f'<g opacity="{f(op)}">'
    back, front = '', ''
    for i in range(n):
        a = math.radians(ph) + 2 * math.pi * i / n; x = cx + r * math.sin(a); z = math.cos(a)
        s = f'<path d="M{f(x)} {f(y0 + 8)} V{f(y1 - 8)}" stroke="{"#6a4424" if z > 0 else "#a07a52"}" stroke-width="{12 if z > 0 else 8}" stroke-linecap="round"/>'
        if z > 0: front += s
        else: back += s
    o += f'<path d="M{cx} {y0 - 120} V{y1 + 30}" stroke="{GO2}" stroke-width="20"/><path d="M{cx} {y0 - 120} V{y1 + 30}" stroke="{K}" stroke-width="3" opacity=".4"/>'
    o += f'<ellipse cx="{cx}" cy="{y1}" rx="{r + 8}" ry="{f(r * .3)}" fill="{GO}" stroke="{K}" stroke-width="5"/>' + back
    o += front + f'<ellipse cx="{cx}" cy="{y0}" rx="{r + 8}" ry="{f(r * .3)}" fill="{GO3}" stroke="{K}" stroke-width="5"/></g>'
    return o


def _coi(cx, y, ph, w=230, h=80, thoc=True):
    """cối xay tre trát đất: thớt dưới đứng yên, thớt trên quay (vằn tre trôi theo ph), phễu thóc trên đỉnh. y = chân thớt dưới."""
    o = f'<path d="M{cx - w / 2} {y} V{y - h} H{cx + w / 2} V{y} Z" fill="{DAT}" stroke="{K}" stroke-width="6"/>'
    o += ''.join(f'<path d="M{cx - w / 2 + 10 + j * 24} {y - h + 6} V{y - 6}" stroke="#7a5a38" stroke-width="3"/>' for j in range(int(w / 24)))
    y2 = y - h - 6
    o += f'<path d="M{cx - w / 2 - 6} {y2} V{y2 - h} H{cx + w / 2 + 6} V{y2} Z" fill="{TRE}" stroke="{K}" stroke-width="6"/>'
    sh = (ph * 1.3) % 30
    o += f'<clipPath id="cl{int(cx)}{int(y)}"><rect x="{cx - w / 2 - 6}" y="{y2 - h}" width="{w + 12}" height="{h}"/></clipPath><g clip-path="url(#cl{int(cx)}{int(y)})">'
    o += ''.join(f'<path d="M{f(cx - w / 2 - 30 + j * 30 + sh)} {y2 - h} l20 {h}" stroke="#9a8448" stroke-width="5"/>' for j in range(int(w / 30) + 3)) + '</g>'
    o += f'<path d="M{cx - w / 2 - 6} {y2 - h / 2} H{cx + w / 2 + 6}" stroke="#8a6a2a" stroke-width="6"/>'
    o += f'<path d="M{cx - 70} {y2 - h} L{cx - 40} {y2 - h - 60} H{cx + 40} L{cx + 70} {y2 - h} Z" fill="{TRE}" stroke="{K}" stroke-width="5"/>'   # phễu
    if thoc: o += ''.join(hat(cx - 30 + (i * 19) % 60, y2 - h - 50 + (i % 3) * 6, i * 40) for i in range(7))
    o += f'<path d="M{cx + w / 2} {y - h + 30} L{cx + w / 2 + 70} {y - h + 54} L{cx + w / 2 + 66} {y - h + 70} L{cx + w / 2} {y - h + 52} Z" fill="{GO2}" stroke="{K}" stroke-width="4"/>'   # máng ra
    return o


def _chay_gao(x, y, ts, n=10, vo=False):
    o = ''
    for i in range(n):
        q = (ts * 1.4 + i / n) % 1
        xx = x + 10 * q + (i % 3) * 5; yy = y + 150 * q * q
        o += gao(xx, yy, i * 37, .8) if not vo else f'<path d="M{f(xx)} {f(yy)} l7 -3 l2 6 Z" fill="#fffdf4" stroke="#8a8470" stroke-width="2"/>'
    return o


def _trau(x, y, ts, n=9, sp=1.0):
    o = ''
    for i in range(n):
        q = (ts * .7 * sp + i / n) % 1
        xx = x + 90 * q * math.cos(i * 1.9) + 30 * math.sin(ts * 3 + i); yy = y - 120 * q + 20 * math.sin(i)
        o += f'<path d="M{f(xx)} {f(yy)} q8 -6 16 0 q-8 5 -16 0 Z" fill="#d8b86a" stroke="#8a6a2a" stroke-width="2" opacity="{f(1 - q)}" transform="rotate({f(i * 40 + ts * 90)} {f(xx)} {f(yy)})"/>'
    return o


def _khung(w_cx=-130, w_cy=-250, r=200):
    """giá gỗ: hai cột, xà ngang trên đỡ sàn cối, chân đế."""
    o = f'<path d="M-380 0 H300" stroke="{GO2}" stroke-width="22" stroke-linecap="round"/>'
    o += f'<path d="M{w_cx} {w_cy} L{w_cx - 120} 0 M{w_cx} {w_cy} L{w_cx + 120} 0" stroke="{GO2}" stroke-width="20" stroke-linecap="round"/>'
    o += f'<path d="M{w_cx - 200} -500 H{w_cx + 220} M{w_cx - 190} -500 V-10 M{w_cx + 210} -500 V-10" stroke="{GO2}" stroke-width="20" stroke-linecap="round"/>'
    o += f'<path d="M{w_cx - 200} -500 H{w_cx + 220}" stroke="{K}" stroke-width="3" opacity=".5"/>'
    return o


def _may(ts, rot, n_long=8, r_long=46, banh_da=0.0, tay=True, gay=-1, coi_ph=None, gao_=0.0, trau_=0.0, rung=0.0, mo_hoi=0.0, vo=False):
    """máy hoàn chỉnh. rot = góc bánh to (độ). Bánh to (24 chốt vẽ) mặt đứng, lồng đèn trục đứng ăn ở đỉnh bánh, trục lên cối xay trên sàn."""
    cx, cy, r = -130, -250, 200
    dx = rung * math.sin(ts * 60)
    o = bong(320, 6) + f'<g transform="translate({f(dx)} 0)">' + _khung(cx, cy, r)
    ph_long = rot * 24 / n_long
    o += _peg_wheel(cx, cy, r, 24, rot, gay=gay)
    if banh_da > 0:   # thớt cối đá cũ gắn trục tay quay (trước bánh to)
        o += f'<g transform="translate({cx} {cy}) rotate({f(rot)})" opacity="{f(banh_da)}"><circle r="108" fill="{DA}" stroke="{K}" stroke-width="8"/><circle r="80" fill="none" stroke="{DA2}" stroke-width="4" stroke-dasharray="14 10"/>'
        o += ''.join(f'<path d="M{f(30 * math.cos(a))} {f(30 * math.sin(a))} L{f(100 * math.cos(a))} {f(100 * math.sin(a))}" stroke="{DA2}" stroke-width="5"/>' for a in [i * math.pi / 4 for i in range(8)]) + '<circle r="26" fill="#4a4640"/></g>'
    if tay:   # tay quay
        a = math.radians(rot); hx, hy = cx + 150 * math.cos(a), cy + 150 * math.sin(a)
        o += f'<path d="M{cx} {cy} L{f(hx)} {f(hy)}" stroke="#5a3a1e" stroke-width="18" stroke-linecap="round"/><circle cx="{f(hx)}" cy="{f(hy)}" r="20" fill="{GO3}" stroke="{K}" stroke-width="6"/>'
        if mo_hoi > 0:
            for i in range(3):
                q = (ts * 1.2 + i / 3) % 1
                o += f'<path d="M{f(hx + 30 + i * 14)} {f(hy - 30 + 50 * q)} q-9 14 0 20 q9 -6 0 -20 Z" fill="#9fd0e8" stroke="{K}" stroke-width="3" opacity="{f(mo_hoi * (1 - q))}"/>'
    o += _long_den(cx, cy - r - 70, cy - r + 30, r_long, n_long, ph_long)
    o += f'<rect x="{cx - 200}" y="-524" width="420" height="24" fill="{GO}" stroke="{K}" stroke-width="5"/>'   # sàn đỡ cối
    o += _coi(cx, -524, coi_ph if coi_ph is not None else ph_long)
    if gao_ > 0:
        o += f'<g opacity="{f(gao_)}">' + _chay_gao(cx + 186, -470, ts, vo=vo) + '</g>' + f'<path d="M{cx + 140} -300 H{cx + 360}" stroke="{GO2}" stroke-width="16" stroke-linecap="round"/>' + thung(cx + 245, -306, .62)
    if trau_ > 0: o += f'<g opacity="{f(trau_)}">' + _trau(cx + 120, -640, ts) + '</g>'
    return o + '</g>'


def _coi_xay_cu(ts):
    sw = math.sin(ts * 2.6)
    o = bong(240, 6) + _coi(80, 0, 40 * sw, w=240, h=90)
    o += f'<path d="M-40 -300 H-380" stroke="#6a4a2a" stroke-width="10"/><path d="M-330 -300 V-250" stroke="#6a5a3a" stroke-width="5" stroke-dasharray="8 6"/>'   # xà treo + dây
    px = 80 - 130 + 26 * sw
    o += f'<path d="M{f(px)} -170 L{f(-340 + 40 * sw)} -250" stroke="#7a5632" stroke-width="16" stroke-linecap="round"/>'   # tay cối
    o += f'<path d="M{f(-340 + 40 * sw)} -280 V-220" stroke="#7a5632" stroke-width="14" stroke-linecap="round"/>'   # chỗ cầm
    o += f'<g transform="translate(250 0)">{thung(0, 0, .7)}</g>' + _chay_gao(196, -100, ts, n=5) + _trau(200, -110, ts, n=5, sp=.6)
    return o


def _chia_rang(ts):
    o = f'<circle cx="0" cy="-280" r="240" fill="{GO3}" stroke="{K}" stroke-width="8"/>' + ''.join(f'<path d="M{-220 + i * 40} {-280 - math.sqrt(max(0, 240 ** 2 - (-220 + i * 40) ** 2)) + 10} V{-280 + math.sqrt(max(0, 240 ** 2 - (-220 + i * 40) ** 2)) - 10}" stroke="#c8a06a" stroke-width="3"/>' for i in range(12))
    q = ez(ts / 2.6); n = int(32 * q)
    a = -math.pi / 2 + 2 * math.pi * q
    o += f'<path d="M0 -280 L{f(226 * math.cos(a))} {f(-280 + 226 * math.sin(a))}" stroke="#f4ecd6" stroke-width="5"/><path d="M0 -280 L{f(226 * math.cos(a))} {f(-280 + 226 * math.sin(a))}" stroke="#6a5a3a" stroke-width="2"/>'   # sợi dây
    o += f'<circle cx="{f(226 * math.cos(a))}" cy="{f(-280 + 226 * math.sin(a))}" r="9" fill="#2b2b2b"/><circle cx="0" cy="-280" r="10" fill="{K}"/>'
    for i in range(n):
        b = -math.pi / 2 + 2 * math.pi * i / 32
        o += f'<path d="M{f(212 * math.cos(b))} {f(-280 + 212 * math.sin(b))} L{f(236 * math.cos(b))} {f(-280 + 236 * math.sin(b))}" stroke="{K}" stroke-width="5"/>'
        if ts > 2.8: o += f'<circle cx="{f(200 * math.cos(b))}" cy="{f(-280 + 200 * math.sin(b))}" r="7" fill="#4a2e18" opacity="{f(ez((ts - 2.8 - i * .02) / .3))}"/>'
    o += f'<text x="0" y="-560" text-anchor="middle" font-family="Fira Sans" font-weight="900" font-size="46" fill="#2e7a3a" stroke="#fff" stroke-width="8" paint-order="stroke">{n} RĂNG</text>'
    return o


def _lap_banh(ts):
    o = _peg_wheel(-120, -270, 220, 0, 0)
    n = int(24 * ez(ts / 2.4))
    for i in range(n):
        a = 2 * math.pi * i / 24; x, y = -120 + 208 * math.cos(a), -270 + 208 * math.sin(a)
        o += f'<rect x="{f(x - 8)}" y="{f(y - 8)}" width="16" height="16" rx="3" fill="#6a4424" stroke="{K}" stroke-width="3" transform="rotate({f(math.degrees(a))} {f(x)} {f(y)})"/>'
    o += _long_den(250, -330, -200, 52, 8, ts * 20, op=ez((ts - .5) / .8))
    o += f'<text x="250" y="-480" text-anchor="middle" font-family="Fira Sans" font-weight="900" font-size="36" fill="#6a3a1a" stroke="#fff" stroke-width="7" paint-order="stroke" opacity="{f(ez((ts - .5) / .8))}">LỒNG ĐÈN</text>'
    return o


def _rang_gay(ts):
    o = ''
    for side, x0 in ((0, -200), (1, 200)):
        o += f'<rect x="{x0 - 150}" y="-460" width="300" height="440" rx="14" fill="#f4ecd6" stroke="{K}" stroke-width="7"/>'
        if side == 0:
            q = ez((ts - .5) / .6)
            o += f'<path d="M{x0 - 30} -80 V-330 H{x0 + 30} V-80 Z" fill="{TRE}" stroke="{K}" stroke-width="6"/>'
            o += f'<path d="M{x0} -330 L{f(x0 - 6 + 10 * q)} -260 L{x0 + 6} -200 L{f(x0 - 4 - 8 * q)} -130" stroke="{K}" stroke-width="{f(3 + 5 * q)}" fill="none"/>'
            o += f'<g transform="translate({f(x0 + 20 + 70 * q)} {f(-320 + 40 * q)}) rotate({f(80 * q)})" opacity="{f(q)}"><path d="M0 0 L20 -40 L36 -6 Z" fill="{TRE}" stroke="{K}" stroke-width="4"/></g>'
        else:
            o += f'<path d="M{x0 - 30} -80 V-330 H{x0 + 30} V-80 Z" fill="#7a4a2a" stroke="{K}" stroke-width="6"/>' + ''.join(f'<path d="M{x0 - 20} {-300 + i * 40} q20 -10 40 0" stroke="#5a3418" stroke-width="3" fill="none"/>' for i in range(6))
        o += f'<path d="M{x0 - 110} -80 H{x0 + 110} V-40 H{x0 - 110} Z" fill="{GO}" stroke="{K}" stroke-width="5"/>'
        o += f'<text x="{x0}" y="-390" text-anchor="middle" font-family="Fira Sans" font-weight="900" font-size="44" fill="{"#a83a2a" if side == 0 else "#2e7a3a"}">{"RĂNG TRE" if side == 0 else "GỖ ỔI GIÀ"}</text>'
    return o


def _nem_coi(ts):
    q = ez((ts - 1.0) / 1.0); gap = 8 + 16 * q
    o = f'<rect x="-360" y="-200" width="720" height="140" fill="{DAT}" stroke="{K}" stroke-width="7"/>'
    o += ''.join(f'<path d="M{-340 + i * 40} -200 l20 -16 l20 16" stroke="#6a4a2a" stroke-width="5" fill="#8a6a42"/>' for i in range(17))   # răng thớt dưới
    yt = -216 - gap
    o += f'<rect x="-360" y="{f(yt - 140)}" width="720" height="140" fill="{TRE}" stroke="{K}" stroke-width="7"/>'
    o += ''.join(f'<path d="M{-340 + i * 40} {f(yt)} l20 14 l20 -14" stroke="#8a7438" stroke-width="5" fill="#b09a58"/>' for i in range(17))
    for i in range(6):   # hạt giữa khe
        x = -280 + i * 110
        if q < .5: o += f'<path d="M{x} -210 l10 -6 l4 8 Z M{x + 16} -212 l8 4 l-6 6 Z" fill="#fffdf4" stroke="#8a8470" stroke-width="2"/>'
        else: o += gao(x, -216 - gap / 2 + 2, 0, 1.0)
    o += f'<g transform="translate({f(400 - 40 * q)} {f(yt + 6)})"><path d="M0 0 L70 -14 V14 Z" fill="#c89a5a" stroke="{K}" stroke-width="5"/></g>'
    o += f'<text x="0" y="-420" text-anchor="middle" font-family="Fira Sans" font-weight="900" font-size="46" fill="{"#a83a2a" if q < .5 else "#2e7a3a"}" stroke="#fff" stroke-width="8" paint-order="stroke">{"KHE HẸP: GẠO VỠ" if q < .5 else "KHE VỪA: GẠO NGUYÊN"}</text>'
    return o


def _gao_lut(ts):
    o = f'<path d="M-260 -420 L60 -330 L50 -296 L-270 -380 Z" fill="{GO2}" stroke="{K}" stroke-width="6"/>'
    o += thung(150, 0, 1.3, ''.join(gao(-80 + (i * 37) % 160, -112 - (i % 4) * 6, i * 47, 1.0) for i in range(14)))
    for i in range(16):
        q = (ts * 1.2 + i / 16) % 1
        o += gao(60 + 50 * q + (i % 4) * 8, -320 + 180 * q * q, i * 41, 1.3)
    o += _trau(0, -360, ts, n=12, sp=1.2)
    return o


def _vau_chay(ts):
    rot = ts * 140; a = math.radians(rot)
    lift = max(0.0, math.sin(a)) ** 2   # vấu đè đuôi cần → chày nhấc
    o = f'<path d="M-380 -150 L-360 0 H-200 L-180 -150 Z" fill="#8a5a32" stroke="{K}" stroke-width="7"/><ellipse cx="-280" cy="-150" rx="100" ry="24" fill="#a8764e" stroke="{K}" stroke-width="6"/>'
    o += f'<path d="M-20 0 L0 -170 L20 0 Z" fill="{GO2}" stroke="{K}" stroke-width="6"/>'   # trụ gối cần
    ang = -9 * lift
    o += f'<g transform="translate(0 -170) rotate({f(-ang)})"><path d="M-300 0 H330" stroke="#7a5632" stroke-width="24" stroke-linecap="round"/><path d="M-280 0 V110" stroke="#6a4424" stroke-width="30" stroke-linecap="round"/></g>'
    o += f'<g transform="translate(300 -260)"><circle r="56" fill="{GO}" stroke="{K}" stroke-width="7"/><g transform="rotate({f(rot)})"><path d="M0 -20 L96 0 L0 20 Z" fill="#6a4424" stroke="{K}" stroke-width="5"/></g><circle r="14" fill="{K}"/></g>'
    o += f'<path d="M300 -260 H470" stroke="{GO2}" stroke-width="18"/><text x="300" y="-360" text-anchor="middle" font-family="Fira Sans" font-weight="900" font-size="40" fill="#6a3a1a" stroke="#fff" stroke-width="7" paint-order="stroke">VẤU GỖ</text>'
    if lift < .1: o += f'<path d="M-330 -160 l-20 -14 M-230 -160 l20 -14 M-280 -170 v-18" stroke="#e8c070" stroke-width="5"/>'
    return o


def _ve_guong(ts):
    o = f'<rect x="-380" y="-560" width="760" height="540" rx="10" fill="#d8bc78" stroke="{K}" stroke-width="8"/>'
    o += ''.join(f'<path d="M{x} -556 V-24" stroke="#b89a58" stroke-width="4"/>' for x in range(-360, 380, 40))
    q = ez(ts / 1.4); rot = max(0.0, ts - 1.4) * 30; c = '#1e1a16'
    o += f'<g transform="translate(-40 -300) rotate({f(rot)})" opacity="{f(q)}"><circle r="170" fill="none" stroke="{c}" stroke-width="12"/><circle r="40" fill="none" stroke="{c}" stroke-width="10"/>'
    o += ''.join(f'<path d="M{f(40 * math.cos(b))} {f(40 * math.sin(b))} L{f(170 * math.cos(b))} {f(170 * math.sin(b))} M{f(170 * math.cos(b))} {f(170 * math.sin(b))} l{f(40 * math.cos(b + .5))} {f(40 * math.sin(b + .5))}" stroke="{c}" stroke-width="10" stroke-linecap="round"/>' for b in [i * math.pi / 5 for i in range(10)]) + '</g>'
    q2 = ez((ts - .8) / .8)
    o += f'<g opacity="{f(q2)}"><path d="M-360 -110 Q-200 -140 -40 -110 T320 -110" stroke="#2e5a8a" stroke-width="10" fill="none"/><path d="M-360 -80 Q-200 -110 -40 -80 T320 -80" stroke="#2e5a8a" stroke-width="7" fill="none"/>'
    o += f'<path d="M180 -150 H320 M290 -170 L320 -150 L290 -130" stroke="#2e5a8a" stroke-width="10" fill="none" stroke-linecap="round"/></g>'
    o += f'<path d="M-40 -300 H300" stroke="{c}" stroke-width="10" opacity="{f(ez((ts - 1.2) / .6))}" stroke-dasharray="20 12"/>'
    return o


def ve(k, ts):
    if k == 'coi_xay_cu': return _coi_xay_cu(ts)
    if k == 'chia_rang': return _chia_rang(ts)
    if k == 'lap_banh': return _lap_banh(ts)
    if k == 'may_dung': return _may(ts, 0)
    if k == 'may_ket':
        rot = 60 * min(ts, 1.3); bad = ts > 1.3
        o = _may(ts, rot, gay=5 if bad else -1, rung=3 if bad and ts < 1.9 else 0)
        if bad:
            q = ez((ts - 1.3) / .7)
            o += f'<g transform="translate({f(-20 + 220 * q)} {f(-470 - 120 * q + 220 * q * q)}) rotate({f(400 * q)})"><rect x="-10" y="-22" width="20" height="44" fill="{TRE}" stroke="{K}" stroke-width="4"/></g>'
            o += f'<g transform="translate(-130 -430)" opacity="{f(q)}"><path d="M-40 -40 L40 40 M40 -40 L-40 40" stroke="#c8302a" stroke-width="16" stroke-linecap="round"/></g>'
        return o
    if k == 'rang_gay': return _rang_gay(ts)
    if k == 'may_nang':
        rot = 14 * ts + 5 * math.sin(ts * 5)
        return _may(ts, rot, mo_hoi=1.0, gao_=.6)
    if k == 'banh_da':
        q = ez(ts / 1.4); rot = max(0.0, ts - 1.4) * 70
        o = _may(ts, rot, banh_da=0.0)
        o += f'<g transform="translate({f(-130 + 420 * (1 - q))} {f(-250 + 250 * (1 - q))}) rotate({f(-360 * (1 - q) + rot)})"><circle r="108" fill="{DA}" stroke="{K}" stroke-width="8"/><circle r="80" fill="none" stroke="{DA2}" stroke-width="4" stroke-dasharray="14 10"/><circle r="26" fill="#4a4640"/><path d="M30 0 H100" stroke="{DA2}" stroke-width="5"/></g>'
        return o
    if k == 'may_xay': return _may(ts, ts * 110, n_long=12, r_long=62, banh_da=1.0, gao_=1.0, trau_=1.0)
    if k == 'may_vo': return _may(ts, ts * 110, n_long=12, r_long=62, banh_da=1.0, gao_=1.0, trau_=1.0, vo=True)
    if k == 'nem_coi': return _nem_coi(ts)
    if k == 'gao_lut': return _gao_lut(ts)
    if k == 'vau_chay': return _vau_chay(ts)
    if k == 've_guong': return _ve_guong(ts)
    return None
