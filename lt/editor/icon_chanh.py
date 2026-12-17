"""LIÊN THIÊN – bộ ICON nhà Chánh Hợi, xóm bán hàng trước ngõ (18/12/2026, Vợ nhặt tập 12). Gọi từ lt_vv.icon sau icon_duong: ve(k, ts) trả SVG quanh gốc (0,0)=chân vật.
  bao_gao (bao gạo trắng mở miệng, giấy đỏ) | giay_no (giấy vay, dòng chữ nhỏ được soi to) | no_lon (1 bao đẻ ra 11 bao) | cho_xich (chó đen chồm, xích căng) | hang_lat (hai thúng lật xuống bùn)
  lat_12 (12 lát sắn bày trên chiếu) | day_met (dãy nhà, mỗi ngõ một mẹt hàng) | muoi_kho (ống tre đổ muối khô) | do_ngang2 (đò chở mẹ bé Tí) | khoa_kho (cửa kho sập, ổ khóa) | chum_gao (đáy chum còn 1 bơ gạo)
Nền mới trong vv_chibi.bg: 'cong_chanh' (cổng nhà Chánh Hợi – OUTDOOR, có _dem), 'nha_chanh' (trong nhà: sập gụ mặt y 610, hoành phi, tủ chè). Cast: beo=1 (thân to), nhan=1 (nhẫn vàng), mat 'rau_den'."""
import math
import icon_duong as ID
from icon_bep import K, f, ez, bong, met
from icon_cho import bo

ME_TI = dict(toc='khan', mau_toc='#4a4238', ao='#6a6068', quan='#4a443c', dai=True, va=1)


def bao_kin(x, y, s=1.0):
    return (f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})"><path d="M-62 -96 Q-86 -40 -70 0 Q0 14 70 0 Q86 -40 62 -96 Q30 -84 14 -100 L24 -126 H-24 L-14 -100 Q-34 -84 -62 -96 Z" fill="#e2d2a4" stroke="{K}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M-18 -102 H18" stroke="#a83a2a" stroke-width="9"/><path d="M-40 -70 q-5 34 0 60 M0 -72 v64 M40 -70 q5 34 0 60" stroke="#b8a06c" stroke-width="4" fill="none"/></g>')


def san(x, y, r=0, s=1.0, c='#fff8e6'):
    return f'<rect x="-26" y="-9" width="52" height="18" rx="7" fill="{c}" stroke="{K}" stroke-width="4" transform="translate({f(x)} {f(y)}) rotate({f(r)}) scale({s})"/>'


def ve(k, ts):
    if k == 'bao_gao':
        h = ''.join(f'<ellipse cx="{f(98 * math.sqrt((i + .5) / 90) * math.cos(i * 2.4))}" cy="{f(-236 + 30 * math.sqrt((i + .5) / 90) * math.sin(i * 2.4) - 30 * (1 - math.sqrt((i + .5) / 90)))}" rx="10" ry="5" fill="{("#ffffff", "#f6f2e4", "#fffdf4")[i % 3]}" stroke="#8a8470" stroke-width="2" transform="rotate({(i * 53) % 60 - 30} {f(98 * math.sqrt((i + .5) / 90) * math.cos(i * 2.4))} -240)"/>' for i in range(90))
        g = [abs(math.sin(ts * 2.6 + i * 1.3)) for i in range(3)]
        sao = ''.join(f'<path transform="translate({x} {y})" d="M0 -24 L6 -6 L24 0 L6 6 L0 24 L-6 6 L-24 0 L-6 -6 Z" fill="#fff6c0" stroke="#d8b040" stroke-width="2" opacity="{a:.2f}"/>' for (x, y), a in zip(((-70, -286), (20, -310), (92, -270)), g))
        return (bong(170, 8) + f'<path d="M-112 -226 Q-152 -90 -124 0 Q0 24 124 0 Q152 -90 112 -226 Z" fill="#e6d8ae" stroke="{K}" stroke-width="8"/>' + ''.join(f'<path d="M{-84 + i * 42} -196 q-8 90 0 190" stroke="#bda874" stroke-width="4" fill="none"/>' for i in range(5))
                + f'<ellipse cx="0" cy="-228" rx="116" ry="38" fill="#cdbb86" stroke="{K}" stroke-width="8"/>{h}<g transform="translate(0 -104) rotate(45)"><rect x="-52" y="-52" width="104" height="104" fill="#c0281e" stroke="{K}" stroke-width="6"/></g><text x="0" y="-88" text-anchor="middle" font-family="Fira Sans" font-weight="900" font-size="46" fill="#ffd84a">GẠO</text>{sao}')
    if k == 'giay_no':
        q = ez((ts - .5) / .7)
        dong = ''.join(f'<path d="M-140 {-330 + i * 40} h{(270, 240, 280, 210)[i]}" stroke="#4a3c2c" stroke-width="11" stroke-linecap="round"/>' for i in range(4))
        nho = ''.join(f'<path d="M-140 {-122 + i * 13} h{(200, 170)[i]}" stroke="#7a6a52" stroke-width="3" stroke-dasharray="9 5"/>' for i in range(2))
        lens = (f'<g transform="translate(60 -140) scale({f(max(.01, q))})"><circle r="136" fill="#fffdf2" stroke="{K}" stroke-width="16"/><circle r="136" fill="none" stroke="#c89a40" stroke-width="7"/><text text-anchor="middle" font-family="Fira Sans" font-weight="900" fill="#b8281e"><tspan x="0" y="-30" font-size="50">CHO VAY</tspan>'
                f'<tspan x="0" y="22" font-size="38">lãi mỗi tháng</tspan><tspan x="0" y="70" font-size="46">nửa bao</tspan></text></g>')
        return f'<g transform="rotate(-2)"><path d="M-190 -400 H190 V20 H-190 Z" fill="#f4e8c8" stroke="{K}" stroke-width="8"/>{dong}{nho}</g>{lens}'
    if k == 'no_lon':
        P = [(-210, 0), (-105, 0), (0, 0), (105, 0), (210, 0), (-157, -92), (-52, -92), (52, -92), (157, -92), (-52, -184), (52, -184)]
        o = ''
        for i, (x, y) in enumerate(P):
            q = ez((ts - i * .26) / .25)
            if q > 0: o += bao_kin(x, y - 90 * (1 - q), .82)
        return bong(290, 12) + o
    if k == 'cho_xich':
        b = abs(math.sin(ts * 7)); m = 16 * b
        return (bong(190, 10) + f'<path d="M-330 -150 Q-230 {f(-110 - 30 * b)} -92 {f(-178 - 10 * b)}" stroke="{K}" stroke-width="17" fill="none"/><path d="M-330 -150 Q-230 {f(-110 - 30 * b)} -92 {f(-178 - 10 * b)}" stroke="#a8acb0" stroke-width="9" stroke-dasharray="16 7" fill="none"/>'
                f'<g transform="rotate({f(-6 * b)}) translate(0 {f(-12 * b)})"><path d="M-128 -96 q-64 -50 -44 -104" stroke="{K}" stroke-width="24" fill="none" stroke-linecap="round"/><path d="M-110 -60 L-120 0 M-70 -60 L-64 0 M56 -70 L{f(96 + m)} -26 M84 -84 L{f(130 + m)} -56" stroke="{K}" stroke-width="32" stroke-linecap="round"/>'
                f'<path d="M-136 -60 Q-150 -150 -60 -152 Q20 -190 84 -184 Q116 -110 76 -62 Q-20 -30 -136 -60 Z" fill="#34302e" stroke="{K}" stroke-width="7"/><path d="M36 -196 L96 -152" stroke="#b8281e" stroke-width="17"/>'
                f'<path d="M44 -206 Q40 -270 100 -272 Q150 -270 168 -236 L212 -226 Q216 -204 196 -198 L150 -190 Q90 -170 44 -206 Z" fill="#3e3936" stroke="{K}" stroke-width="7" stroke-linejoin="round"/><path d="M144 -190 L{f(200 - m * .4)} {f(-184 + m)} Q170 {f(-158 + m)} 126 -176 Z" fill="#c8453a" stroke="{K}" stroke-width="6"/><path d="M158 -192 l6 17 l8 -17 M180 -194 l6 15 l7 -16" fill="#fff" stroke="{K}" stroke-width="3"/>'
                f'<path d="M62 -262 L52 -316 L98 -272 Z" fill="#282422" stroke="{K}" stroke-width="6"/><circle cx="130" cy="-238" r="11" fill="#ffd84a" stroke="{K}" stroke-width="4"/><circle cx="132" cy="-237" r="4" fill="{K}"/><circle cx="209" cy="-222" r="9" fill="{K}"/></g>'
                + ''.join(f'<path d="M{238 + i * 26} {-250 + i * 6} q16 26 0 56" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round" opacity="{b:.2f}"/>' for i in range(3)))
    if k == 'hang_lat':
        q = ez(ts / .55)
        thung = lambda x, m: (f'<g transform="translate({x} -30) rotate({f(m * 104 * q)})"><path d="M-104 -92 Q-94 20 0 26 Q94 20 104 -92 Z" fill="#c8a060" stroke="{K}" stroke-width="7"/>' + ''.join(f'<path d="M{-78 + i * 26} -74 l{16 - i * 5} 84" stroke="#94702e" stroke-width="5"/>' for i in range(7)) + f'<ellipse cx="0" cy="-92" rx="105" ry="24" fill="#a07c40" stroke="{K}" stroke-width="7"/></g>')
        o = ''
        for i in range(22):
            a = (i * 61) % 200 - 180; o += san(-110 + (a + 60) * q, -90 + (100 + (i * 23) % 56) * q, (i * 47) % 180 * q, .95, ('#fff8e6', '#e4d4aa', '#b89c70')[i % 3])
        for i in range(8):
            o += f'<path d="M-20 -14 L14 -18 L24 8 L4 18 L-24 12 Z" fill="#fffdf6" stroke="{K}" stroke-width="4" transform="translate({f(100 + (-20 + (i * 53) % 170 - 60) * q)} {f(-80 + (86 + (i * 29) % 54) * q)}) rotate({(i * 67) % 180})"/>'
        n = ''.join(f'<circle cx="{f(-220 + i * 48)}" cy="{f(10 - 90 * math.sin(math.pi * min(1, ts / .9)) * (.5 + (i * 37) % 10 / 14))}" r="{7 + i % 4}" fill="#6a4a2c" stroke="{K}" stroke-width="3"/>' for i in range(10)) if ts < .9 else ''
        return f'<path d="M-310 30 Q-280 -22 -120 -10 Q0 -34 130 -10 Q300 -24 316 32 Q250 84 60 72 Q-160 92 -310 30 Z" fill="#7a5634" stroke="{K}" stroke-width="5"/><path d="M-200 34 q60 -16 120 0 M60 44 q70 -16 130 -2" stroke="#a8805a" stroke-width="7" fill="none"/>' + thung(-150, -1) + thung(160, 1) + o + n
    if k == 'lat_12':
        o = f'<path d="M-250 -190 L250 -190 L300 40 L-300 40 Z" fill="#dcc27c" stroke="{K}" stroke-width="7"/>' + ''.join(f'<path d="M{-240 + i * 40} -186 L{-286 + i * 48} 36" stroke="#b89a52" stroke-width="4"/>' for i in range(13))
        for i in range(12):
            q = ez((ts - .2 - i * .15) / .2)
            if q > 0: o += f'<g transform="translate({f((-180 + (i % 4) * 120) * (1 + .1 * (i // 4)))} {f(-146 + (i // 4) * 70 - 60 * (1 - q))}) scale(1.5)"><ellipse rx="28" ry="15" fill="#fff8e6" stroke="{K}" stroke-width="4"/><ellipse rx="8" ry="4" fill="#d8c492"/></g>'
        return o
    if k == 'day_met':
        o = ''
        for i, (x, y, s) in enumerate(((-200, -190, .62), (40, -205, .6), (262, -190, .62), (-240, 20, .95), (60, 34, 1.0), (330, 20, .95))):
            q = ez((ts - i * .2) / .3)
            nha = (f'<path d="M-96 0 V-104 H96 V0 Z" fill="#d9c49a" stroke="{K}" stroke-width="6"/><rect x="-30" y="-84" width="56" height="84" fill="#3a2a1a" stroke="{K}" stroke-width="5"/><path d="M-128 -94 L0 -190 L128 -94 Z" fill="#b8954e" stroke="{K}" stroke-width="7" stroke-linejoin="round"/>' + ''.join(f'<path d="M{-108 + j * 24} -95 l{-4 + j % 2 * 8} 18" stroke="#8a6a30" stroke-width="4"/>' for j in range(10)))
            hang = f'<g transform="translate(70 {f(30 - 60 * (1 - q))}) scale({f(.55 * max(.01, q))})">{met(150)}' + ''.join(san(-90 + (j * 43) % 180, -22 + (j * 17) % 34, (j * 47) % 70 - 35, 1.2) for j in range(11)) + f'{bo(104, 2, .8)}</g>'
            o += f'<g transform="translate({x} {y}) scale({s})">{bong(130, 6)}{nha}{hang}</g>'
        return o
    if k == 'muoi_kho':
        q = ez((ts - .4) / .5); h = ez((ts - .8) / 1.8)
        roi = ''.join(f'<circle cx="{f(-18 + (i * 13) % 34)}" cy="{f(-214 + ((ts * 2.2 + i * .13) % 1) * 190)}" r="6" fill="#fff" stroke="#9ab0bc" stroke-width="2"/>' for i in range(16)) if .8 < ts < 3.4 else ''
        ong = (f'<g transform="translate(16 -236) rotate({f(-118 * q)})"><rect x="-46" y="0" width="92" height="230" rx="14" fill="#a8bc54" stroke="{K}" stroke-width="7"/><path d="M-46 80 H46 M-46 154 H46" stroke="#66822c" stroke-width="8"/><path d="M-26 14 V214" stroke="#ccdc84" stroke-width="9" opacity=".8"/><ellipse cx="0" cy="4" rx="46" ry="14" fill="#f8fcff" stroke="{K}" stroke-width="6"/></g>')
        return bong(230, 24) + f'<path d="M-250 4 Q-120 -56 60 -40 Q200 -40 256 6 Q120 44 -60 36 Q-190 36 -250 4 Z" fill="#62a044" stroke="{K}" stroke-width="6"/>' + ID.muoi(0, 10, 50 + 90 * h, 20 + 96 * h) + roi + f'<g transform="translate(0 -20)">{ong}</g>'
    if k == 'do_ngang2':
        cu = ID.TRANG; ID.TRANG = ME_TI
        try: return ID.ve('do_ngang', ts)
        finally: ID.TRANG = cu
    if k == 'khoa_kho':
        q = ez(ts / .7); r = ez((ts - .9) / .22); g = 5 * math.sin(ts * 30) * max(0, 1 - abs(ts - 1.2) * 3)
        canh = lambda m: f'<g transform="scale({m} 1) translate({f(150 * (1 - q))} 0)"><rect x="0" y="-390" width="200" height="390" fill="#7a5232" stroke="{K}" stroke-width="8"/><path d="M50 -386 V-4 M100 -386 V-4 M150 -386 V-4" stroke="#573820" stroke-width="5"/><path d="M0 -310 H196 M0 -80 H196" stroke="#4c4c50" stroke-width="20"/><circle cx="34" cy="-196" r="18" fill="none" stroke="#c89a40" stroke-width="9"/></g>'
        khoa = f'<g transform="translate({f(g)} {f(-190 - 170 * (1 - r))})" opacity="{r:.2f}"><path d="M-40 0 V-40 Q-40 -86 0 -86 Q40 -86 40 -40 V0" stroke="{K}" stroke-width="30" fill="none"/><path d="M-40 0 V-40 Q-40 -86 0 -86 Q40 -86 40 -40 V0" stroke="#b8bcc0" stroke-width="17" fill="none"/><rect x="-74" y="-8" width="148" height="116" rx="14" fill="#d8a838" stroke="{K}" stroke-width="8"/><circle cx="0" cy="42" r="15" fill="{K}"/><path d="M0 46 V78" stroke="{K}" stroke-width="13"/></g>'
        return bong(220, 8) + f'<rect x="-214" y="-410" width="428" height="412" fill="#1e1610" stroke="{K}" stroke-width="10"/>' + ''.join(bao_kin(x, -4, .9) for x in (-90, 0, 90)) + '<clipPath id="ckk"><rect x="-205" y="-400" width="410" height="404"/></clipPath><g clip-path="url(#ckk)">' + canh(1) + canh(-1) + '</g>' + khoa
    if k == 'chum_gao':
        h = ''.join(f'<ellipse cx="{f(-30 + 74 * math.sqrt((i + .5) / 40) * math.cos(i * 2.4))}" cy="{f(-150 + 26 * math.sqrt((i + .5) / 40) * math.sin(i * 2.4))}" rx="9" ry="5" fill="#fffdf4" stroke="#8a8470" stroke-width="2"/>' for i in range(40))
        return (bong(200) + f'<path d="M-190 -190 Q-230 -70 -130 4 Q0 26 130 4 Q230 -70 190 -190 Z" fill="#8a5a3a" stroke="{K}" stroke-width="8"/><path d="M-196 -90 Q0 -40 196 -90" stroke="#a8764e" stroke-width="9" fill="none"/>'
                f'<ellipse cx="0" cy="-190" rx="194" ry="84" fill="#a8764e" stroke="{K}" stroke-width="8"/><ellipse cx="0" cy="-180" rx="160" ry="64" fill="#3a2618" stroke="{K}" stroke-width="6"/><ellipse cx="0" cy="-156" rx="122" ry="38" fill="#5a3c26"/>{h}<g transform="translate(64 -142) rotate(-14) scale(.8)">{bo(0, 0, 1.0)}</g>')
    return None
