"""LIÊN THIÊN – bộ ICON bếp đất, giá đỗ, đậu phụ (17/12/2026, Vợ nhặt tập 8–9). Gọi từ lt_vv.icon: hàm ve(k, ts) trả SVG quanh gốc (0,0)=chân vật; None nếu không có.
  Tập 8: bep_dap (đang đắp, thành cao dần) | bep_dat (xong, nguội) | bep_nut (nứt, khói mù) | bep_chay (cháy đều, nồi sôi) | bep_lua_nho (nung lửa nhỏ, không nồi)
         bep_che (dưới mái lá chuối) | bep_cat (cắt ngang) | nhao_dat | o_rom (ủ nồi) | o_rom_mo (mở ra bốc hơi) | gac_bep | met_khoai | do_xanh | ngam_do | gia_do | om_cui | bep_ba_hon
  Tập 9: hu_gia (giá mọc dài dần) | gia_thoi | coi_da | vai_loc | noi_sua (kết tủa) | khuon_dau | dau_phu | sap_gia
Cỡ: cảnh s 1.0–1.3 y 740–760; nền 'giay' s 1.2–1.5 y 1190–1230."""
import math

K = '#2b1d16'
DAT, DAT2, DAT3 = '#b98552', '#a06f40', '#8a5c34'


def f(v): return f'{v:.1f}'
def ez(q): q = max(0.0, min(1.0, q)); return q * q * (3 - 2 * q)
def bong(rx, y=8): return f'<ellipse cx="0" cy="{y}" rx="{rx}" ry="16" fill="#00000030"/>'


def lua(x, y, s, ts, ph=0.0):
    a = 9 * math.sin(ts * 11 + ph); b = 7 * math.sin(ts * 14 + ph + 1)
    return (f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})"><path d="M-44 0 Q-52 -40 {f(-24 + a)} -70 Q-18 -44 -8 -40 Q{f(-4 + b)} -84 {f(8 + a)} -104 Q16 -66 26 -50 Q34 -60 {f(34 + b)} -76 Q56 -34 44 0 Z" fill="#ff8a1e" stroke="#c8500e" stroke-width="4" stroke-linejoin="round"/>'
            f'<path d="M-24 0 Q-28 -28 {f(-8 + b)} -46 Q0 -30 {f(8 + a * .6)} -62 Q28 -26 22 0 Z" fill="#ffe04a"/></g>')


def hoi(xs, y, ts, op=.75, col='#ffffff', w=6):
    o = ''
    for i, x in enumerate(xs):
        q = (ts * .45 + i * .37) % 1
        o += f'<path d="M{f(x)} {f(y - q * 70)} q14 -16 0 -32 q-14 -16 0 -32" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round" opacity="{op * math.sin(math.pi * q):.2f}"/>'
    return o


def khoi(x, y, ts, n=8, r=34, col='#8f8a84', sp=.4, w=90, op=.8):
    o = ''
    for i in range(n):
        q = (ts * sp + i / n) % 1
        o += f'<circle cx="{f(x + w * math.sin(i * 2.4) * q + 26 * math.sin(ts + i))}" cy="{f(y - q * 240)}" r="{f(r * (.5 + q * 1.4))}" fill="{col}" opacity="{op * (1 - q):.2f}"/>'
    return o


def noi(y=-190, s=1.0):
    return (f'<g transform="translate(0 {y}) scale({s})"><path d="M-92 -78 Q-118 -20 -64 10 H64 Q118 -20 92 -78 Z" fill="#6a4a32" stroke="{K}" stroke-width="6"/><path d="M-96 -56 Q0 -40 96 -56" stroke="#54381f" stroke-width="5" fill="none"/>'
            f'<ellipse cx="0" cy="-80" rx="94" ry="19" fill="#3a2a1c" stroke="{K}" stroke-width="5"/><ellipse cx="0" cy="-78" rx="78" ry="12" fill="#efe4c8"/></g>')


def bep(h=1.0, cua='#2a1a10', rom=True):
    """Lò đất tròn, miệng thu, cửa gió tròn ở chân. h = độ cao đã đắp 0..1."""
    H = 190 * h; w = 150 - 34 * h
    o = f'<path d="M-150 0 Q-164 {f(-H * .5)} {f(-w)} {f(-H)} H{f(w)} Q164 {f(-H * .5)} 150 0 Q0 22 -150 0 Z" fill="{DAT}" stroke="{K}" stroke-width="7" stroke-linejoin="round"/>'
    o += f'<path d="M96 {f(-H * .9)} Q140 {f(-H * .45)} 124 -4 L150 0 Q164 {f(-H * .5)} {f(w)} {f(-H)} Z" fill="{DAT2}" opacity=".75"/>'
    o += f'<ellipse cx="0" cy="{f(-H)}" rx="{f(w)}" ry="22" fill="{DAT2}" stroke="{K}" stroke-width="6"/><ellipse cx="0" cy="{f(-H)}" rx="{f(w - 26)}" ry="13" fill="#2a1a10"/>'
    if rom: o += ''.join(f'<path d="M{-112 + (i * 53) % 220} {f(-12 - (i * 31) % max(20, int(H - 30)))} l{10 + i % 3 * 5} {-6 + i % 4 * 4}" stroke="#e0c07a" stroke-width="4" stroke-linecap="round"/>' for i in range(11))
    if h > .55: o += f'<path d="M-44 4 Q-46 -58 0 -60 Q46 -58 44 4 Z" fill="{cua}" stroke="{K}" stroke-width="6"/>'
    return o


def cui(x, y, r=0, n=3):
    return f'<g transform="translate({f(x)} {f(y)}) rotate({r})">' + ''.join(f'<path d="M{i * 8} {-i * 15} h130" stroke="{K}" stroke-width="19" stroke-linecap="round"/><path d="M{i * 8} {-i * 15} h130" stroke="{("#8a5a30", "#a0703e", "#7a4c26")[i % 3]}" stroke-width="11" stroke-linecap="round"/><circle cx="{i * 8 + 130}" cy="{-i * 15}" r="6" fill="#e0c08a"/>' for i in range(n)) + '</g>'


def tay(x, y, r=0):
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(r)})"><path d="M0 0 L0 120" stroke="{K}" stroke-width="44" stroke-linecap="round"/><path d="M0 14 L0 120" stroke="#5a4a3a" stroke-width="32"/><circle r="30" fill="#c8956a" stroke="{K}" stroke-width="6"/></g>'


def met(rx=190):
    return (f'<ellipse cx="0" cy="0" rx="{rx}" ry="{int(rx * .27)}" fill="#c8a060" stroke="{K}" stroke-width="6"/><ellipse cx="0" cy="-4" rx="{rx - 20}" ry="{int(rx * .27) - 9}" fill="#e6cc94" stroke="#9a7a3a" stroke-width="4"/>'
            + ''.join(f'<path d="M{-rx + 50 + i * 40} {-18 + (i % 2) * 4} l30 34" stroke="#cfae6e" stroke-width="4"/>' for i in range(int(rx * 2 / 40) - 2)))


def gia(x, y, L, i, ts):
    """1 cọng giá: thân trắng cong, đầu vàng nhạt, rễ nhỏ."""
    sw = 3 * math.sin(ts * 1.6 + i); d = -8 + (i * 7) % 17
    return (f'<path d="M{f(x)} {f(y)} q{f(d)} {f(-L * .5)} {f(d * .4 + sw)} {f(-L)}" stroke="{K}" stroke-width="13" fill="none" stroke-linecap="round"/><path d="M{f(x)} {f(y)} q{f(d)} {f(-L * .5)} {f(d * .4 + sw)} {f(-L)}" stroke="#fffdf2" stroke-width="8" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="{f(x + d * .4 + sw)}" cy="{f(y - L - 4)}" rx="12" ry="9" fill="#e6dc7a" stroke="{K}" stroke-width="3"/>')


def chau(fill='#7a5236', w=170, h=110):
    return f'<path d="M{-w} {-h} Q{-w + 8} 0 {-w + 60} 6 H{w - 60} Q{w - 8} 0 {w} {-h} Z" fill="{fill}" stroke="{K}" stroke-width="6"/>'


def ve(k, ts):
    if k == 'bep_ba_hon':   # bếp ba hòn đầu rau: lửa phả ra HAI BÊN, khói dày
        hon = ''.join(f'<path d="M{a - 28} 6 L{a - 18} -56 L{a + 18} -56 L{a + 28} 6 Z" fill="#8a7a6a" stroke="{K}" stroke-width="6"/>' for a in (-96, 0, 96))
        return bong(220) + khoi(110, -150, ts, 7, 26, '#9a948c', .35, 70, .6) + lua(-150, 4, 1.15, ts) + lua(150, 4, 1.15, ts, 2) + lua(-48, 4, .8, ts, 3) + lua(48, 4, .8, ts, 4) + hon + noi(-66)
    if k == 'om_cui':   # ôm củi cuối cùng: 5 que buộc lạt trên đất, lá khô lăn
        x = -200 + (ts * 60) % 420
        return bong(170) + cui(-80, -8, 0, 3) + cui(-56, -52, -3, 2) + f'<path d="M-14 8 Q-26 -40 -6 -78" stroke="#d8c070" stroke-width="9" fill="none"/><g transform="translate({f(x)} 18) rotate({f(ts * 200)})"><ellipse rx="15" ry="8" fill="#c8a23a" stroke="{K}" stroke-width="3"/></g>'
    if k == 'bep_dap':   # đắp dần từ đế lên, tay miết quanh miệng
        h = .25 + .75 * ez(ts / 3.2); a = ts * 3.0; H = 190 * h
        cuc = ''.join(f'<ellipse cx="{210 + i * 34}" cy="{-8 - (i % 2) * 22}" rx="28" ry="18" fill="{DAT2}" stroke="{K}" stroke-width="5"/>' for i in range(3))
        return bong(190) + cuc + bep(h) + f'<circle cx="{f(96 * math.cos(a))}" cy="{f(-H - 6 + 14 * math.sin(a))}" r="21" fill="#c8956a" stroke="{K}" stroke-width="6"/><circle cx="{f(-96 * math.cos(a))}" cy="{f(-H - 6 - 14 * math.sin(a))}" r="21" fill="#c8956a" stroke="{K}" stroke-width="6"/>'
    if k == 'bep_dat': return bong(190) + bep() + '<path d="M-96 -150 q-14 50 -10 96" stroke="#d8a870" stroke-width="9" fill="none" stroke-linecap="round" opacity=".7"/>'
    if k == 'bep_noi': return bong(190) + bep() + noi(-196)
    if k == 'bep_nut':   # vết nứt chạy dài trong 0,7 s, khói phụt ra
        q = ez(ts / .7); sh = 5 * math.sin(ts * 50) if ts < .7 else 0
        pts = [(58, -186), (44, -150), (70, -122), (48, -92), (78, -58), (62, -22)]; n = max(2, int(2 + q * 4))
        d = 'M' + ' L'.join(f'{a} {b}' for a, b in pts[:n])
        return (bong(190) + f'<g transform="translate({f(sh)} 0)">' + bep(1, '#e8641a') + lua(0, 6, .5, ts) + noi(-196) + f'<path d="{d}" stroke="{K}" stroke-width="17" fill="none" stroke-linejoin="round"/><path d="{d}" stroke="#ff9a3a" stroke-width="6" fill="none"/>'
                f'<path d="M70 -122 L104 -134 M48 -92 L18 -78" stroke="{K}" stroke-width="8"/></g>' + khoi(70, -90, ts, 9, 42, '#8c8680', .5, 130) + khoi(-30, -210, ts + .4, 7, 38, '#a09a92', .45, 110))
    if k == 'bep_chay':   # cháy đều: cửa gió đỏ, nồi sôi, ít khói
        q = .6 + .4 * math.sin(ts * 9)
        return bong(190) + bep(1, '#f07a1e') + f'<ellipse cx="0" cy="-20" rx="62" ry="50" fill="#ffb040" opacity="{.25 + .15 * q:.2f}"/>' + lua(0, 4, .58, ts) + cui(34, 4, -4, 2) + noi(-196) + ''.join(f'<circle cx="{-44 + i * 30}" cy="{f(-276 - 4 * abs(math.sin(ts * 5 + i)))}" r="{f(5 + 4 * abs(math.sin(ts * 4 + i)))}" fill="#fff8e4" stroke="#c8b890" stroke-width="2"/>' for i in range(4)) + hoi((-40, 4, 46), -292, ts)
    if k in ('bep_lua_nho', 'bep_lua_moi'):   # '_moi' = bếp đắp mới không có vết trát
        return bong(190) + f'<radialGradient id="qlb"><stop offset="0" stop-color="#ffa040" stop-opacity=".75"/><stop offset="1" stop-color="#ffa040" stop-opacity="0"/></radialGradient><ellipse cx="0" cy="-60" rx="320" ry="230" fill="url(#qlb)" opacity="{.8 + .2 * math.sin(ts * 7):.2f}"/>' + bep(1, '#c8501a') + lua(0, 4, .42, ts) + ('' if k == 'bep_lua_moi' else '<path d="M58 -184 L46 -150 L70 -122 L50 -92 L76 -60" stroke="#8a5c34" stroke-width="11" fill="none" opacity=".7"/>')
    if k in ('bep_che', 'bep_che_moi'):   # mái lá chuối che râm
        a = 2.5 * math.sin(ts * 1.8)
        la = ''.join(f'<path d="M{-240 + i * 80} {-292 + (i % 2) * 12} q40 -38 160 -14 q-20 46 -160 14 Z" fill="{("#6aa84a", "#5c9a3e")[i % 2]}" stroke="{K}" stroke-width="5"/><path d="M{-236 + i * 80} {-292 + (i % 2) * 12} q70 -14 150 -12" stroke="#3e7a32" stroke-width="4" fill="none"/>' for i in range(5))
        return bong(230) + bep() + ('' if k == 'bep_che_moi' else f'<path d="M58 -184 L46 -150 L70 -122 L50 -92 L76 -60" stroke="{DAT3}" stroke-width="15" fill="none" opacity=".75"/>') + f'<path d="M-150 0 Q-164 -95 -116 -190 H116 Q164 -95 150 0 Z" fill="#1a3020" opacity=".22"/><path d="M-210 6 V-290 M210 6 V-290" stroke="{K}" stroke-width="18"/><path d="M-210 6 V-290 M210 6 V-290" stroke="#b8c060" stroke-width="10"/><g transform="rotate({f(a)} 0 -290)">{la}</g>'
    if k == 'bep_cat':   # hình cắt ngang: gió vào dưới, lửa bám đáy nồi
        g = (ts * 70) % 40
        return (f'<path d="M-190 10 Q-200 -130 -130 -250 L-96 -250 Q-120 -130 -110 -70 L-110 -36 H-190 Z" fill="{DAT}" stroke="{K}" stroke-width="6"/><path d="M190 10 Q200 -130 130 -250 L96 -250 Q140 -120 120 -30 H-60 V10 Z" fill="{DAT}" stroke="{K}" stroke-width="6"/><path d="M-190 10 H190 V34 H-190 Z" fill="{DAT3}" stroke="{K}" stroke-width="6"/>'
                + lua(6, -34, 1.95, ts) + lua(-48, -34, 1.5, ts, 2) + lua(62, -34, 1.5, ts, 4) + cui(-40, -34, 0, 2) + noi(-236, 1.12)
                + f'<g transform="translate({f(-300 + g)} -14)"><path d="M0 0 H70 M48 -20 L74 0 L48 20" stroke="#2a78b8" stroke-width="13" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>' + hoi((-44, 0, 44), -330, ts, .9, '#8aa0a8'))
    if k == 'nhao_dat':   # tay nhào đất trộn rơm, đổi màu dần
        q = ez(ts / 3.5); c0, c1 = (0xd8, 0xa4, 0x4e), (0x9a, 0x6e, 0x48); col = '#%02x%02x%02x' % tuple(int(a + (b - a) * q) for a, b in zip(c0, c1))
        a = math.sin(ts * 4.5); p = 16 * a
        r = ''.join(f'<path d="M{-150 + (i * 47) % 290} {-30 - (i * 29) % 76} l{16 + i % 3 * 6} {-9 + i % 4 * 6}" stroke="{("#f0d890", "#5a5650")[i % 2]}" stroke-width="5" stroke-linecap="round" opacity="{1 - .55 * q:.2f}"/>' for i in range(20))
        roi = ''.join(f'<path d="M{-110 + i * 44} {f(-290 + ((ts * 190 + i * 57) % 170))} l16 5" stroke="#e8c870" stroke-width="5" stroke-linecap="round" opacity="{max(0, 1 - ts / 2.6):.2f}"/>' for i in range(6))
        return bong(230) + f'<path d="M-200 4 Q{f(-214 - p)} -96 -110 {f(-118 + p)} Q0 {f(-140 - p)} 110 {f(-118 + p)} Q{f(214 + p)} -96 200 4 Q0 26 -200 4 Z" fill="{col}" stroke="{K}" stroke-width="7"/>{r}{roi}' + f'<g transform="translate(-92 {f(-136 + p * 1.3)}) rotate(168)">{tay(0, 0)}</g><g transform="translate(92 {f(-136 - p * 1.3)}) rotate(192)">{tay(0, 0)}</g>'
    if k in ('o_rom', 'o_rom_mo', 'o_rom_trong'):
        mo = k == 'o_rom_mo'; q = 1 if mo else ez((ts - .6) / 1.6)
        th = f'<path d="M-200 -120 Q-180 10 0 14 Q180 10 200 -120 Z" fill="#c8a060" stroke="{K}" stroke-width="6"/>' + ''.join(f'<path d="M{-160 + i * 36} -108 l{22 - i * 5} 104" stroke="#9a7a3a" stroke-width="5"/>' for i in range(10))
        rom = ''.join(f'<path d="M{-196 + i * 20} {-120 + (i % 3) * 10} q{-16 + (i * 13) % 34} {-24 - (i * 7) % 24} {-6 + (i * 11) % 26} {-46 - (i * 5) % 20}" stroke="{("#e8c860", "#d0a840", "#f0d880")[i % 3]}" stroke-width="9" fill="none" stroke-linecap="round"/>' for i in range(21))
        o = bong(220) + f'<ellipse cx="0" cy="-120" rx="200" ry="46" fill="#d8b450" stroke="{K}" stroke-width="6"/>' + (noi(-110, 1.0) if k != 'o_rom_trong' else '<ellipse cx="0" cy="-118" rx="112" ry="24" fill="#a88430"/>')
        if k == 'o_rom_trong': return o + th + rom
        if not mo:
            y = -150 * (1 - q)
            o += f'<g transform="translate(0 {f(y)})" opacity="{q:.2f}"><path d="M-150 -120 Q-130 -230 0 -236 Q130 -230 150 -120 Z" fill="#e0bc54" stroke="{K}" stroke-width="6"/>' + ''.join(f'<path d="M{-120 + i * 22} {-140 - (i * 29) % 70} l{26 - (i % 4) * 14} -20" stroke="{("#f4de8c", "#c09a38")[i % 2]}" stroke-width="7" stroke-linecap="round"/>' for i in range(12)) + '</g>'
        return o + th + rom + (hoi((-56, -18, 20, 58), -206, ts, .95) if mo else hoi((-20, 30), -240, ts, .3))
    if k == 'met_khoai':   # thái khoai: lát mỏng xếp dần trên mẹt
        n = int(3 + min(1, ts / 2.6) * 14)
        return bong(220, 40) + met(210) + ''.join(f'<g transform="translate({-140 + (i % 7) * 47} {-22 + (i // 7) * 22}) rotate({i * 31 % 40 - 20})"><ellipse rx="25" ry="12" fill="#f4d08a" stroke="#a03a5c" stroke-width="5"/></g>' for i in range(n))
    if k == 'gac_bep':   # bếp + giàn tre phía trên có mẹt khoai khô, hơi ấm gợn lên
        return (bong(240) + bep(1, '#c8501a') + f'<ellipse cx="0" cy="-18" rx="34" ry="20" fill="#ff8a30" opacity="{.6 + .3 * math.sin(ts * 5):.2f}"/>' + hoi((-60, 0, 60), -214, ts, .7, '#ffd890')
                + f'<path d="M-220 8 V-400 M220 8 V-400 M-240 -372 H240" stroke="{K}" stroke-width="20" stroke-linecap="round"/><path d="M-220 8 V-400 M220 8 V-400 M-240 -372 H240" stroke="#b8b458" stroke-width="12" stroke-linecap="round"/><g transform="translate(0 {f(-404 - 60 * (1 - ez(ts / 1.2)))})">{met(200)}'
                + ''.join(f'<g transform="translate({-138 + (i % 7) * 46} {-20 + (i // 7) * 18}) rotate({i * 31 % 50 - 25})"><ellipse rx="21" ry="9" fill="#d8a458" stroke="#7a3a3a" stroke-width="4"/></g>' for i in range(13)) + '</g>')
    if k == 'do_xanh':   # bơ đỗ xanh trong gói vải nâu, hạt lóe nắng
        hat = ''.join(f'<ellipse cx="{f(-66 + (i % 8) * 19 + (i // 8) * 6)}" cy="{f(-168 - (i // 8) * 13 + (i % 3) * 3)}" rx="12" ry="9" fill="{("#6f9a34", "#86b044", "#5c842a")[i % 3]}" stroke="{K}" stroke-width="3"/>' for i in range(22))
        roi = ''.join(f'<ellipse cx="{x}" cy="{y}" rx="12" ry="9" fill="#7aa63c" stroke="{K}" stroke-width="3"/>' for x, y in ((-150, -10), (-120, 10), (128, 8), (156, -12), (104, -14)))
        g = abs(math.sin(ts * 2.4))
        return bong(220, 22) + f'<path d="M-210 -14 L-120 -56 L-20 -30 L96 -60 L208 -12 L130 26 L10 34 L-130 28 Z" fill="#8a6a50" stroke="{K}" stroke-width="6" stroke-linejoin="round"/>{roi}<path d="M-84 -160 V-10 Q0 16 84 -10 V-160 Z" fill="#a8acac" stroke="{K}" stroke-width="6"/><path d="M-84 -118 Q0 -96 84 -118 M-84 -60 Q0 -38 84 -60" stroke="#7c8282" stroke-width="5" fill="none"/><ellipse cx="0" cy="-160" rx="84" ry="22" fill="#5c842a" stroke="{K}" stroke-width="6"/>{hat}<path d="M52 -236 v-34 M35 -253 h34" stroke="#fff6c0" stroke-width="8" stroke-linecap="round" opacity="{g:.2f}"/>'
    if k == 'ngam_do':   # chậu nước ngâm rá đỗ, tàu lá chuối đậy dần
        q = ez((ts - 1.2) / 1.6); w = 4 * math.sin(ts * 2.5)
        hat = ''.join(f'<ellipse cx="{-104 + (i % 9) * 26}" cy="{-124 + (i // 9) * 13}" rx="11" ry="8" fill="{("#7aa63c", "#8cb84a")[i % 2]}" stroke="{K}" stroke-width="3"/>' for i in range(18))
        return bong(200) + chau() + f'<ellipse cx="0" cy="-112" rx="170" ry="36" fill="#7ab4d0" stroke="{K}" stroke-width="6"/><ellipse cx="0" cy="-114" rx="134" ry="25" fill="#c8a868" stroke="#8a6a2a" stroke-width="5"/>{hat}<path d="M-150 {f(-104 + w)} q20 -7 40 0 M112 {f(-104 - w)} q18 -7 36 0" stroke="#e0f4ff" stroke-width="4" fill="none"/>' + (f'<g opacity="{q:.2f}" transform="translate({f(230 * (1 - q))} {f(-70 * (1 - q))})"><path d="M-196 -120 Q-60 -186 190 -134 Q60 -70 -196 -120 Z" fill="#62a044" stroke="{K}" stroke-width="6"/><path d="M-190 -120 Q0 -146 180 -134" stroke="#3e7a32" stroke-width="5" fill="none"/></g>' if q else '') + hoi((-60, 50), -160, ts, .5)
    if k == 'gia_do':   # rá đỗ nứt nanh: vỏ xanh nứt, mầm trắng NGẮN nhú dần
        q = ez(ts / 2.2); o = ''
        for i in range(19):
            r, c = divmod(i, 7); x = -138 + c * 46 + (r % 2) * 20; y = -66 + r * 30
            o += f'<path d="M{x + 12} {y} q{f(12 * q)} {f(2 * q)} {f(20 * q)} {f(-15 * q)}" stroke="{K}" stroke-width="{f(13 * q + .1)}" fill="none" stroke-linecap="round"/><path d="M{x + 12} {y} q{f(12 * q)} {f(2 * q)} {f(20 * q)} {f(-15 * q)}" stroke="#fffef4" stroke-width="{f(8 * q + .1)}" fill="none" stroke-linecap="round"/><ellipse cx="{x}" cy="{y}" rx="17" ry="13" fill="{("#7aa63c", "#8cb84a", "#6a9432")[i % 3]}" stroke="{K}" stroke-width="4"/><path d="M{x - 6} {y - 9} q12 8 10 20" stroke="#f0f4d0" stroke-width="3" fill="none" opacity="{q:.2f}"/>'
        g = abs(math.sin(ts * 3))
        return bong(230, 34) + f'<path d="M-214 -50 Q-190 44 0 50 Q190 44 214 -50 Z" fill="#b89050" stroke="{K}" stroke-width="6"/>' + ''.join(f'<path d="M{-176 + i * 39} -20 l{20 - i * 4} 60" stroke="#8a6a30" stroke-width="5"/>' for i in range(10)) + f'<ellipse cx="0" cy="-50" rx="214" ry="64" fill="#e0c488" stroke="{K}" stroke-width="6"/>{o}<circle cx="-92" cy="-76" r="{f(4 + 3 * g)}" fill="#d8f2ff"/><circle cx="66" cy="-52" r="{f(7 - 3 * g)}" fill="#d8f2ff"/>'
    if k == 'hu_gia':   # chum ủ giá: giá trắng mọc trồi dần lên miệng, lá tre gác trên
        q = ez(ts / 2.8)
        return bong(190) + f'<clipPath id="hg"><rect x="-200" y="-420" width="400" height="250"/></clipPath><g clip-path="url(#hg)">' + ''.join(gia(-104 + i * 16, -168 + (i % 2) * 6, 24 + q * (62 + (i * 23) % 40), i, ts) for i in range(14)) + f'</g><path d="M-120 -176 Q-176 -90 -110 0 Q0 22 110 0 Q176 -90 120 -176 Q0 -152 -120 -176 Z" fill="#8a5a3a" stroke="{K}" stroke-width="7"/><path d="M-138 -110 Q0 -86 138 -110" stroke="#6a4028" stroke-width="6" fill="none"/><path d="M-96 -140 Q-116 -90 -96 -40" stroke="#b88058" stroke-width="10" fill="none" stroke-linecap="round" opacity=".7"/>'
    if k in ('hu_dong', 'hu_gan_bep'):   # chum ủ đậy kín lớp lá tre; '_gan_bep' = đặt sát bếp than hồng (mẻ đầu hỏng)
        la = ''.join(f'<path d="M{-128 + i * 26} {-182 + (i % 3) * 7} q30 -34 70 -12 q-30 26 -70 12 Z" fill="{("#7aa84a", "#62963c", "#8cb85a")[i % 3]}" stroke="{K}" stroke-width="4"/>' for i in range(8))
        hu = bong(170) + f'<path d="M-120 -176 Q-176 -90 -110 0 Q0 22 110 0 Q176 -90 120 -176 Q0 -152 -120 -176 Z" fill="#8a5a3a" stroke="{K}" stroke-width="7"/><path d="M-138 -110 Q0 -86 138 -110" stroke="#6a4028" stroke-width="6" fill="none"/><path d="M-96 -140 Q-116 -90 -96 -40" stroke="#b88058" stroke-width="10" fill="none" stroke-linecap="round" opacity=".7"/><ellipse cx="0" cy="-176" rx="120" ry="22" fill="#4a7a30" stroke="{K}" stroke-width="5"/>{la}'
        if k == 'hu_dong': return hu
        return f'<g transform="translate(150 0)">{ve("bep_lua_moi", ts)}</g><g transform="translate(-150 0) scale(.85)">{hu}</g>' + hoi((-20, 10), -90, ts, .8, '#ffb060', 7)
    if k == 'tien_xu':   # xu đồng đổ từ ống tre ra chiếu, lăn rồi nằm yên
        o = ''.join(f'<path d="M-260 {-30 + i * 16} H260" stroke="#c8a860" stroke-width="4"/>' for i in range(5))
        for i in range(12):
            q = ez((ts - i * .08) / .6); x = -110 + q * (40 + (i * 67) % 270); y = -70 + q * (34 + (i * 29) % 62)
            o += f'<g transform="translate({f(x)} {f(y)})"><ellipse rx="24" ry="15" fill="#c98a3a" stroke="{K}" stroke-width="4"/><ellipse rx="15" ry="8" fill="none" stroke="#8a5a1e" stroke-width="3"/></g>'
        return bong(270, 26) + f'<path d="M-280 -44 H260 L286 44 H-262 Z" fill="#e4cc8a" stroke="{K}" stroke-width="5"/>{o}<g transform="translate(-190 -64) rotate(16)"><rect x="-100" y="-30" width="180" height="58" rx="10" fill="#9ab04a" stroke="{K}" stroke-width="6"/><path d="M-40 -30 v58 M24 -30 v58" stroke="#5e7a2a" stroke-width="6"/><ellipse cx="80" cy="-1" rx="13" ry="28" fill="#3a2a1a" stroke="{K}" stroke-width="5"/></g>'
    if k == 'phen_trong':   # phên hàng đã bán sạch: rổ không, lá chuối, vài củ khoai, ôm củi đổi được
        kh = ''.join(f'<path d="M{96 + (i % 4) * 34} {-18 - (i // 4) * 24} q16 -22 42 -10 q4 22 -14 26 q-24 4 -28 -16 Z" fill="#b0506c" stroke="{K}" stroke-width="4"/>' for i in range(7))
        return bong(270, 22) + f'<path d="M-270 12 L-230 -26 H240 L276 12 Z" fill="#d8c48a" stroke="{K}" stroke-width="5"/><ellipse cx="-120" cy="-64" rx="102" ry="24" fill="#8a6a30" stroke="{K}" stroke-width="6"/><path d="M-222 -64 Q-206 8 -118 10 Q-34 8 -18 -64 Q-120 -24 -222 -64 Z" fill="#c8a060" stroke="{K}" stroke-width="6"/><path d="M10 -2 Q60 -20 120 -4 Q70 14 10 -2 Z" fill="#62a044" stroke="{K}" stroke-width="4"/>{kh}<g transform="translate(-60 34) scale(.8)">{cui(0, 0, 0, 3)}</g>'
    if k == 'gia_thoi':   # giá úng: nâu nhũn, hơi chua
        o = ''.join(f'<path d="M{-100 + i * 18} -172 q{-12 + (i * 11) % 26} -{16 + (i * 7) % 18} {10 - (i * 13) % 30} -{20 + (i * 5) % 16}" stroke="{K}" stroke-width="13" fill="none" stroke-linecap="round"/><path d="M{-100 + i * 18} -172 q{-12 + (i * 11) % 26} -{16 + (i * 7) % 18} {10 - (i * 13) % 30} -{20 + (i * 5) % 16}" stroke="{("#9a7a48", "#86683a", "#a89058")[i % 3]}" stroke-width="8" fill="none" stroke-linecap="round"/>' for i in range(12))
        return bong(190) + o + f'<path d="M-120 -176 Q-176 -90 -110 0 Q0 22 110 0 Q176 -90 120 -176 Q0 -152 -120 -176 Z" fill="#8a5a3a" stroke="{K}" stroke-width="7"/><path d="M-138 -110 Q0 -86 138 -110" stroke="#6a4028" stroke-width="6" fill="none"/><path d="M60 -166 q12 40 2 70 q-6 12 -14 0 q-4 -30 -10 -64 Z" fill="#8a8a4a" stroke="{K}" stroke-width="3"/>' + hoi((-70, 0, 70), -220, ts, .9, '#98a83e', 8)
    if k == 'coi_da':   # cối đá xay tay: thớt trên quay, tay cối, sữa đậu trắng chảy vào chậu
        a = ts * 2.6; hx = 104 * math.cos(a); hy = 22 * math.sin(a); d = (ts * 2) % 1
        return (bong(230) + f'<path d="M-172 -96 V-30 Q0 22 172 -30 V-96 Z" fill="#8c8c86" stroke="{K}" stroke-width="7"/><path d="M-186 -100 Q-186 -60 0 -54 Q186 -60 186 -100 L186 -112 H-186 Z" fill="#a4a49c" stroke="{K}" stroke-width="6"/><path d="M170 -74 L226 -62 L226 -44 L164 -54 Z" fill="#a4a49c" stroke="{K}" stroke-width="5"/><ellipse cx="0" cy="-112" rx="186" ry="40" fill="#f6f2e0" stroke="{K}" stroke-width="6"/>'
                f'<path d="M-130 -190 V-118 Q0 -78 130 -118 V-190 Z" fill="#9a9a92" stroke="{K}" stroke-width="7"/>' + ''.join(f'<path d="M{f(130 * math.cos(a + i * .785))} {f(-158 + 18 * math.sin(a + i * .785))} v28" stroke="#74746e" stroke-width="5"/>' for i in range(8) if math.sin(a + i * .785) > 0)
                + f'<ellipse cx="0" cy="-190" rx="130" ry="31" fill="#b4b4ac" stroke="{K}" stroke-width="7"/><ellipse cx="0" cy="-191" rx="30" ry="10" fill="#e0c878" stroke="{K}" stroke-width="4"/><path d="M{f(hx)} {f(-190 + hy)} v-74" stroke="{K}" stroke-width="24" stroke-linecap="round"/><path d="M{f(hx)} {f(-190 + hy)} v-74" stroke="#a0703e" stroke-width="14" stroke-linecap="round"/>'
                f'<path d="M222 -54 q12 24 10 70" stroke="#fffdf0" stroke-width="15" fill="none" stroke-linecap="round"/><path d="M176 10 Q184 60 234 62 Q284 60 292 10 Z" fill="#7a5236" stroke="{K}" stroke-width="5"/><ellipse cx="234" cy="10" rx="58" ry="14" fill="#fffdf0" stroke="{K}" stroke-width="5"/><circle cx="232" cy="{f(-30 + 34 * d)}" r="7" fill="#fff"/>')
    if k == 'vai_loc':   # túi vải vắt sữa đậu xuống nồi
        q = 5 * math.sin(ts * 3); d = [(ts * 1.6 + i * .33) % 1 for i in range(3)]
        return bong(200) + chau('#6a4a32', 160, 100) + f'<ellipse cx="0" cy="-100" rx="160" ry="34" fill="#fffbe8" stroke="{K}" stroke-width="6"/>' + ''.join(f'<path d="M{-30 + i * 30} {f(-200 + 88 * d[i])} q-8 18 0 24 q8 -6 0 -24 Z" fill="#fffdf2" stroke="#b8b090" stroke-width="3"/>' for i in range(3)) + f'<path d="M-26 -370 Q{f(-110 - q)} -290 -72 -226 Q0 -184 72 -226 Q{f(110 + q)} -290 26 -370 Z" fill="#efe6cc" stroke="{K}" stroke-width="6"/><path d="M-60 -300 q20 40 16 84 M50 -300 q-16 40 -12 84 M0 -330 v110" stroke="#cbbd94" stroke-width="5" fill="none"/><path d="M-40 -374 h80" stroke="{K}" stroke-width="20" stroke-linecap="round"/><circle cx="-34" cy="-380" r="24" fill="#f6d3b3" stroke="{K}" stroke-width="6"/><circle cx="34" cy="-380" r="24" fill="#f6d3b3" stroke="{K}" stroke-width="6"/>'
    if k == 'noi_sua':   # sữa đậu kết: váng hoa nổi dần khi rưới nước chua
        q = ez((ts - .5) / 2.4)
        hoa = ''.join(f'<path d="M{-128 + (i % 7) * 42} {-172 + (i // 7) * 17} q8 -14 20 -6 q14 -4 12 8 q-4 12 -18 8 q-14 2 -14 -10 Z" fill="#ffffff" stroke="#c8c098" stroke-width="3" opacity="{max(0.0, min(1.0, q * 2 - (i * 7 % 10) / 10)):.2f}"/>' for i in range(18))
        gao = f'<g transform="translate(70 -310) rotate({f(-30 + 24 * ez(ts / .6))})"><path d="M0 0 L120 -60" stroke="#8a6a3a" stroke-width="11" stroke-linecap="round"/><path d="M-50 -4 a36 26 0 0 0 64 0 Z" fill="#7a5030" stroke="{K}" stroke-width="5"/></g><path d="M36 -300 q-8 50 -4 112" stroke="#e8e0a0" stroke-width="9" fill="none" opacity="{1 if ts < 2.6 else 0}"/>'
        return bong(200) + f'<path d="M-168 -160 Q-190 -40 -100 2 H100 Q190 -40 168 -160 Z" fill="#6a4a32" stroke="{K}" stroke-width="7"/><ellipse cx="0" cy="-160" rx="170" ry="40" fill="{"#fffbe6" if q < .5 else "#f4efc0"}" stroke="{K}" stroke-width="7"/>{hoa}{gao}' + hoi((-90, -30), -206, ts, .8)
    if k == 'khuon_dau':   # khuôn gỗ lót vải, nắp gỗ + hòn đá đè, nước chảy ra khe
        q = ez(ts / 1.6); y = 26 * q
        return (bong(220) + f'<path d="M-176 -110 H176 V-6 H-176 Z" fill="#b07c46" stroke="{K}" stroke-width="7"/><path d="M-176 -72 H176 M-176 -38 H176" stroke="#8a5c30" stroke-width="5"/>' + ''.join(f'<path d="M{-120 + i * 80} -54 q-4 30 {f(2 * math.sin(ts * 6 + i))} 62" stroke="#e8f0c8" stroke-width="7" fill="none" opacity=".9"/>' for i in range(4))
                + f'<path d="M-186 -122 Q-90 -100 0 -120 Q90 -100 186 -122 L180 -96 H-180 Z" fill="#f4ecd4" stroke="{K}" stroke-width="5"/><g transform="translate(0 {f(y - 26)})"><rect x="-150" y="-146" width="300" height="28" rx="6" fill="#c8945a" stroke="{K}" stroke-width="6"/><path d="M-84 -146 Q-104 -214 -30 -232 Q60 -244 88 -196 Q100 -160 82 -146 Z" fill="#8e8e88" stroke="{K}" stroke-width="7"/><path d="M-50 -200 q30 -18 64 -12" stroke="#b8b8b0" stroke-width="8" fill="none" stroke-linecap="round"/></g>')
    if k == 'dau_phu':   # bìa đậu trắng trên lá chuối, hơi nóng
        bia = ''.join(f'<g transform="translate({x} {y})"><path d="M-54 -44 L-34 -64 H70 L54 -44 Z" fill="#fffef6" stroke="{K}" stroke-width="5" stroke-linejoin="round"/><path d="M54 -44 L70 -64 V-14 L54 8 Z" fill="#ddd6bc" stroke="{K}" stroke-width="5" stroke-linejoin="round"/><rect x="-54" y="-44" width="108" height="52" fill="#f8f3e0" stroke="{K}" stroke-width="5"/><path d="M-40 -28 h22 M6 -14 h26" stroke="#ddd6bc" stroke-width="4"/></g>' for x, y in ((-72, -30), (62, -30), (-118, 4), (6, 8), (128, 4), (0, -92)))
        return bong(240, 24) + f'<path d="M-250 4 Q-120 -56 60 -40 Q200 -40 256 6 Q120 44 -60 36 Q-190 36 -250 4 Z" fill="#62a044" stroke="{K}" stroke-width="6"/>{bia}' + hoi((-60, 10, 76), -170, ts, .85)
    if k == 'sap_gia':   # mẹt hàng: rổ giá trắng + bìa đậu + bơ đong
        g = ''.join(gia(-196 + i * 13, -66 + (i % 3) * 8, 34 + (i * 17) % 26, i, ts) for i in range(13))
        bia = ''.join(f'<g transform="translate({x} {y}) scale(.72)"><path d="M-54 -44 L-34 -64 H70 L54 -44 Z" fill="#fffef6" stroke="{K}" stroke-width="6"/><path d="M54 -44 L70 -64 V-14 L54 8 Z" fill="#ddd6bc" stroke="{K}" stroke-width="6"/><rect x="-54" y="-44" width="108" height="52" fill="#f8f3e0" stroke="{K}" stroke-width="6"/></g>' for x, y in ((78, -18), (164, -18), (118, -60)))
        return bong(270, 22) + f'<path d="M-270 12 L-230 -26 H240 L276 12 Z" fill="#d8c48a" stroke="{K}" stroke-width="5"/>{g}<path d="M-222 -70 Q-206 8 -118 10 Q-34 8 -18 -70 Q-120 -42 -222 -70 Z" fill="#c8a060" stroke="{K}" stroke-width="6"/>' + ''.join(f'<path d="M{-196 + i * 26} {-50 + (3 - abs(3 - i)) * 3} l{12 - i * 3} 44" stroke="#9a7a3a" stroke-width="4"/>' for i in range(7)) + f'<path d="M34 -4 Q120 -26 226 -4 Q130 22 34 -4 Z" fill="#62a044" stroke="{K}" stroke-width="5"/>{bia}'
    return None
