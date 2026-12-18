"""LIÊN THIÊN – bộ ICON cơm độn, thóc xóm đồi, cối giã (18/12/2026, Vợ nhặt tập 13 «Nhà Tràng có cơm»). Gọi từ lt_vv.icon sau icon_chanh: ve(k, ts) trả SVG quanh gốc (0,0)=chân vật.
  kiem_ke (chiếu bày nửa bao sắn, 2 bơ đỗ, thúng khoai, bó rau) | rau_muong (luống rau muống bờ ao, ngọn non lay) | noi_song (nồi cơm độn hỏng: gạo nát, sắn cứng)
  ngam_san (chậu ngâm sắn, gáo đổ nước, nước đục trong dần) | noi_com (nồi cơm độn chín: trắng xen sắn vàng, hơi bốc) | thung_thoc (hai thúng thóc ướt nhỏ nước)
  thoc_phoi (nia thóc phơi, cào tre kéo vệt, nắng) | coi_gia (cối gỗ, chày giã tay lên xuống) | gao_tam (nia gạo vỡ vụn, vài hạt nguyên) | coi_dap (cối giã đạp chân: cần gỗ trên trụ, chày nhấp)
  mam_com (mâm cơm giữa sân: nồi cơm, rau muống, đậu phụ, đĩa muối, đũa)
Cỡ: cảnh s 1.1–1.4, y 700–760 (y ≤ 720 thì phụ đề không đè)."""
import math
from icon_bep import K, f, ez, bong, met, hoi
from icon_cho import bo
from icon_chanh import bao_kin


def hat(x, y, r=0, c='#f0c850', s=1.0, sc='#a8801e'):
    return f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(9 * s)}" ry="{f(5 * s)}" fill="{c}" stroke="{sc}" stroke-width="2" transform="rotate({f(r)} {f(x)} {f(y)})"/>'


def gao(x, y, r=0, s=1.0): return hat(x, y, r, '#fffdf4', s, '#8a8470')


def lat_san(x, y, r=0, s=1.0, c='#f6e8b8'):
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(r)}) scale({f(s)})"><ellipse rx="24" ry="13" fill="{c}" stroke="{K}" stroke-width="4"/><ellipse rx="7" ry="3.5" fill="#d8c492"/></g>'


def thung(x, y, s=1.0, ruot=''):
    return (f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})"><path d="M-110 -110 Q-104 -10 0 0 Q104 -10 110 -110 Z" fill="#c8a060" stroke="{K}" stroke-width="7"/>'
            + ''.join(f'<path d="M{-96 + i * 24} -104 L{-84 + i * 22} -12" stroke="#9a7a3a" stroke-width="4"/>' for i in range(9))
            + f'{ruot}<ellipse cx="0" cy="-110" rx="112" ry="26" fill="none" stroke="#8a6a2a" stroke-width="9"/></g>')


def noi_dat(ruot, s=1.0):
    return (f'<g transform="scale({f(s)})"><path d="M-170 -150 Q-200 -40 -110 0 H110 Q200 -40 170 -150 Z" fill="#6a4a32" stroke="{K}" stroke-width="8"/>'
            f'<path d="M-180 -110 Q0 -84 180 -110" stroke="#54381f" stroke-width="7" fill="none"/>'
            f'<ellipse cx="0" cy="-150" rx="174" ry="44" fill="#4a3020" stroke="{K}" stroke-width="7"/>{ruot}</g>')


def ve(k, ts):
    if k == 'kiem_ke':
        chieu = f'<path d="M-300 -150 L300 -150 L340 30 L-340 30 Z" fill="#dcc27c" stroke="{K}" stroke-width="7"/>' + ''.join(f'<path d="M{-290 + i * 44} -146 L{-332 + i * 50} 26" stroke="#b89a52" stroke-width="4"/>' for i in range(14))
        vat = [lambda: bao_kin(-190, -10, 1.15) + ''.join(lat_san(-190 + (i * 29) % 70 - 35, -150 - (i % 3) * 12, i * 40, .8) for i in range(5)),
               lambda: bo(-40, -4, 1.0) + bo(50, -4, 1.0) + ''.join(hat(-40 + (i * 17) % 50 - 25, -92 - (i % 2) * 6, i * 30, '#e8d070') + hat(50 + (i * 13) % 50 - 25, -92 - (i % 2) * 6, i * 50, '#e8d070') for i in range(6)),
               lambda: thung(210, 6, .8, ''.join(f'<ellipse cx="{-60 + i * 30}" cy="{-120 - (i % 2) * 16}" rx="34" ry="18" fill="#b8506a" stroke="{K}" stroke-width="4" transform="rotate({i * 20 - 30} {-60 + i * 30} {-120 - (i % 2) * 16})"/>' for i in range(5)))]
        o = bong(330, 30) + chieu
        for i, v in enumerate(vat):
            q = ez((ts - .2 - i * .5) / .3)
            if q > 0: o += f'<g transform="translate(0 {f(-50 * (1 - q))})" opacity="{q:.2f}">{v()}</g>'
        return o
    if k == 'rau_muong':
        o = f'<path d="M-340 0 Q0 -40 340 0 V60 H-340 Z" fill="#6a8aa0" stroke="{K}" stroke-width="6"/><path d="M-300 30 q30 -8 60 0 M60 36 q40 -8 80 0" stroke="#a8c8d8" stroke-width="5" fill="none"/>'
        o += f'<path d="M-340 4 Q-100 -70 0 -60 Q140 -74 340 4 Z" fill="#7a5a3a" stroke="{K}" stroke-width="6"/>'
        for i in range(13):
            x = -280 + i * 46; a = 7 * math.sin(ts * 2.2 + i * .9); h = 150 + (i * 37) % 70
            o += f'<path d="M{x} -30 Q{f(x + a * .5)} {f(-h * .5)} {f(x + a)} {-h}" stroke="#4a8a2e" stroke-width="9" fill="none" stroke-linecap="round"/>'
            for j in range(3):
                yy = -h * (.45 + j * .25); xx = x + a * (.4 + j * .25); d = 1 if (i + j) % 2 else -1
                o += f'<path d="M{f(xx)} {f(yy)} q{d * 26} -6 {d * 52} -30 q{-d * 34} 4 {-d * 52} 30 Z" fill="#6ab840" stroke="{K}" stroke-width="3"/>'
        return o
    if k in ('noi_song', 'noi_com'):
        ok = k == 'noi_com'; v = ez((ts - .3) / .6)
        g = ''.join(gao(-140 + (i * 47) % 280, -166 + (i * 13) % 34, (i * 41) % 90, 1.15) for i in range(46))
        if not ok: g = f'<ellipse cx="0" cy="-160" rx="150" ry="32" fill="#e8e4d4"/>' + ''.join(f'<ellipse cx="{-120 + (i * 53) % 240}" cy="{-168 + (i * 17) % 26}" rx="22" ry="9" fill="#f6f2e8" opacity=".9"/>' for i in range(12))
        s_ = ''.join(lat_san(-110 + (i * 61) % 220, -168 + (i * 19) % 30, (i * 37) % 80 - 40, .95, '#f2c95a' if ok else '#c8bc9a') for i in range(9))
        if not ok: s_ += ''.join(f'<path d="M{-110 + (i * 61) % 220 - 14} {-172 + (i * 19) % 30} l10 6 l8 -8" stroke="{K}" stroke-width="3" fill="none"/>' for i in range(9))
        vung = f'<g transform="translate({f(150 * v)} {f(-170 - 120 * v)}) rotate({f(20 * v)})"><ellipse rx="176" ry="40" fill="#5a3c26" stroke="{K}" stroke-width="7"/><path d="M-20 -40 h40 v-22 h-40 Z" fill="#5a3c26" stroke="{K}" stroke-width="6"/></g>'
        hh = hoi((-80, -20, 40, 100), -210, ts, .8 if ok else .35, w=9)
        dua = f'<path d="M60 -150 L230 -330" stroke="#c8a060" stroke-width="16" stroke-linecap="round"/><path d="M60 -150 L230 -330" stroke="{K}" stroke-width="3" fill="none"/>' if ok else ''
        return bong(210, 6) + noi_dat(g + s_ + hh + dua) + vung
    if k == 'ngam_san':
        q = ez((ts - .6) / 2.0); c = f'rgb({int(200 - 50 * q)},{int(180 - 20 * q)},{int(140 + 50 * q)})'
        o = bong(230, 6) + f'<path d="M-220 -200 Q-240 -60 -150 0 H150 Q240 -60 220 -200 Z" fill="#8a5a3a" stroke="{K}" stroke-width="8"/>'
        o += f'<ellipse cx="0" cy="-200" rx="222" ry="56" fill="#a8764e" stroke="{K}" stroke-width="7"/><ellipse cx="0" cy="-194" rx="196" ry="44" fill="{c}" stroke="{K}" stroke-width="4"/>'
        o += ''.join(lat_san(-130 + (i * 53) % 260, -200 + (i * 23) % 44 - 18, i * 33, .9) for i in range(10))
        o += f'<ellipse cx="0" cy="-194" rx="196" ry="44" fill="{c}" opacity=".45"/>'
        r = 40 * math.sin(min(ts, 2.6) * 1.2)
        o += f'<g transform="translate(150 -330) rotate({f(-30 - r)})"><path d="M-70 0 Q-70 60 0 60 Q70 60 70 0 Z" fill="#7a5a3a" stroke="{K}" stroke-width="6"/><path d="M60 -4 L200 -40" stroke="#8a6a3a" stroke-width="14" stroke-linecap="round"/></g>'
        if ts < 2.8: o += ''.join(f'<path d="M{f(100 + i * 10)} {f(-290 + ((ts * 2 + i * .2) % 1) * 80)} q-6 14 0 22" stroke="#bcd8e8" stroke-width="7" fill="none" stroke-linecap="round"/>' for i in range(4))
        return o
    if k == 'thung_thoc':
        ruot = '<ellipse cx="0" cy="-114" rx="104" ry="22" fill="#e0b440"/>' + ''.join(hat(-80 + (i * 37) % 160, -124 + (i * 11) % 22, i * 29) for i in range(26))
        o = bong(320, 8) + thung(-160, 0, 1.0, ruot) + thung(160, 0, 1.0, ruot)
        for j in range(8):
            x = -230 + (j * 67) % 460 + (0 if j % 2 else 60); p = (ts * 1.4 + j * .23) % 1
            o += f'<path d="M{f(x)} {f(-20 + p * 60)} q-8 14 0 20 q8 -6 0 -20 Z" fill="#9fd0e8" stroke="{K}" stroke-width="2.5" opacity="{1 - p:.2f}"/>'
        o += ''.join(f'<ellipse cx="{x}" cy="16" rx="60" ry="9" fill="#7aa8c8" opacity=".45"/>' for x in (-160, 160))
        return o
    if k == 'thoc_phoi':
        o = bong(330, 10) + f'<ellipse cx="0" cy="-30" rx="320" ry="92" fill="#c8a060" stroke="{K}" stroke-width="7"/><ellipse cx="0" cy="-34" rx="296" ry="78" fill="#e0b440" stroke="#9a7a3a" stroke-width="4"/>'
        o += ''.join(hat(-260 + (i * 71) % 520, -80 + (i * 23) % 96, (i * 37) % 180) for i in range(70))
        x = -200 + 380 * ((ts * .35) % 1)
        o += ''.join(f'<path d="M{f(x - 300 + j * 14)} {-60 + j * 22} H{f(x - 20)}" stroke="#c89a30" stroke-width="6" opacity=".7"/>' for j in range(3))
        o += f'<g transform="translate({f(x)} -40)"><path d="M0 -40 V40" stroke="#8a6a3a" stroke-width="12" stroke-linecap="round"/>' + ''.join(f'<path d="M0 {-30 + i * 15} h-26" stroke="#8a6a3a" stroke-width="6"/>' for i in range(5)) + f'<path d="M0 0 L150 -230" stroke="#a0703e" stroke-width="13" stroke-linecap="round"/></g>'
        o += f'<g opacity="{.5 + .3 * math.sin(ts * 3):.2f}"><circle cx="260" cy="-300" r="44" fill="#ffe27a"/>' + ''.join(f'<path d="M{f(260 + 62 * math.cos(i * .785))} {f(-300 + 62 * math.sin(i * .785))} l{f(24 * math.cos(i * .785))} {f(24 * math.sin(i * .785))}" stroke="#ffd040" stroke-width="7" stroke-linecap="round"/>' for i in range(8)) + '</g>'
        return o
    if k == 'coi_gia':
        u = abs(math.sin(ts * 3.0)); y = -380 - 170 * u
        o = bong(170, 6) + f'<path d="M-130 -250 L-110 0 H110 L130 -250 Z" fill="#8a5a32" stroke="{K}" stroke-width="8"/><path d="M-118 -170 H118 M-114 -80 H114" stroke="#6a4224" stroke-width="6"/>'
        o += f'<ellipse cx="0" cy="-250" rx="132" ry="32" fill="#a8764e" stroke="{K}" stroke-width="7"/><ellipse cx="0" cy="-246" rx="100" ry="22" fill="#e0b440" stroke="#9a7a3a" stroke-width="4"/>'
        o += ''.join(hat(-70 + (i * 29) % 140, -250 + (i * 7) % 14, i * 40) for i in range(14))
        if u < .25: o += ''.join(hat(f_ * 60, -280 - 50 * (1 - u * 4) * (1 + i % 2), i * 50) for i, f_ in enumerate((-1.6, -1, -.4, .5, 1.1, 1.7)))
        o += f'<rect x="-26" y="{f(y)}" width="52" height="250" rx="22" fill="#b07a44" stroke="{K}" stroke-width="7"/><path d="M-12 {f(y + 20)} V{f(y + 230)}" stroke="#d0a06a" stroke-width="6" opacity=".7"/>'
        return o
    if k == 'gao_tam':
        o = bong(300, 10) + met(290)
        o += ''.join(f'<path d="M{-230 + (i * 47) % 460} {-30 + (i * 19) % 50} l{6 + i % 3 * 3} -4 l2 6 Z" fill="#fffdf4" stroke="#8a8470" stroke-width="2"/>' for i in range(90))
        o += ''.join(gao(-200 + (i * 83) % 400, -24 + (i * 29) % 40, i * 47, 1.3) for i in range(9))
        q = ez((ts - .5) / .5)
        if q > 0: o += f'<g opacity="{q:.2f}" transform="translate(40 -170)"><circle r="70" fill="#fff8e6" stroke="{K}" stroke-width="5"/>' + ''.join(f'<path d="M{-40 + (i * 23) % 80} {-30 + (i * 17) % 60} l12 -6 l3 9 Z" fill="#fffdf4" stroke="#6a6450" stroke-width="2.5"/>' for i in range(11)) + f'<path d="M50 50 L100 100" stroke="{K}" stroke-width="12" stroke-linecap="round"/></g>'
        return o
    if k == 'coi_dap':   # cối giã đạp chân: cần gỗ dài gối trên trụ chữ Y, đầu trái gắn chày, đầu phải là chỗ đạp
        a = 9 * max(0.0, math.sin(ts * 3.4))   # đạp xuống -> đầu chày nhấc lên
        coi = f'<path d="M-330 -170 L-312 0 H-148 L-130 -170 Z" fill="#8a5a32" stroke="{K}" stroke-width="7"/><path d="M-326 -110 H-134 M-320 -50 H-140" stroke="#6a4224" stroke-width="5"/><ellipse cx="-230" cy="-170" rx="102" ry="26" fill="#a8764e" stroke="{K}" stroke-width="6"/>'
        o = bong(360, 8) + f'<path d="M40 0 L56 -235 M110 0 L94 -235" stroke="#6a4a2a" stroke-width="20" stroke-linecap="round"/><path d="M40 0 L56 -235 M110 0 L94 -235" stroke="#a0703e" stroke-width="10" stroke-linecap="round"/>'
        o += f'<g transform="translate(75 -240) rotate({f(a)})"><rect x="-332" y="-6" width="44" height="160" rx="18" fill="#a06a38" stroke="{K}" stroke-width="7"/><rect x="-330" y="-18" width="570" height="36" rx="14" fill="#b07a44" stroke="{K}" stroke-width="7"/><rect x="200" y="-24" width="64" height="48" rx="10" fill="#8a5a32" stroke="{K}" stroke-width="6"/></g>'
        o += coi + f'<ellipse cx="-230" cy="-166" rx="76" ry="16" fill="#e0b440"/><circle cx="75" cy="-240" r="14" fill="#4a4a50" stroke="{K}" stroke-width="5"/>'
        if a < 2: o += ''.join(hat(-230 + i * 26 - 60, -200 - 30 * (1 - a / 2) * (1 + i % 2), i * 45) for i in range(6))
        return o
    if k == 'mam_com':
        o = bong(320, 14) + f'<ellipse cx="0" cy="-20" rx="320" ry="90" fill="#a8743a" stroke="{K}" stroke-width="8"/><ellipse cx="0" cy="-30" rx="290" ry="74" fill="#c8945a" stroke="#7a5a2a" stroke-width="4"/>'
        com = '<ellipse cx="0" cy="-150" rx="150" ry="34" fill="#fffdf4"/>' + ''.join(lat_san(-100 + (i * 61) % 200, -156 + (i * 19) % 24, i * 30, .8, '#f2c95a') for i in range(6)) + hoi((-60, 0, 60), -190, ts, .8, w=8)
        o += f'<g transform="translate(-120 -40) scale(.55)">{noi_dat(com)}</g>'
        o += f'<g transform="translate(110 -70)"><path d="M-80 -20 Q-74 40 0 44 Q74 40 80 -20 Z" fill="#f1ece0" stroke="{K}" stroke-width="5"/><ellipse cx="0" cy="-20" rx="80" ry="20" fill="#4a8a2e" stroke="{K}" stroke-width="4"/>' + ''.join(f'<path d="M{-56 + i * 16} -22 q8 -18 16 0" stroke="#6ab840" stroke-width="6" fill="none"/>' for i in range(7)) + '</g>'
        o += f'<g transform="translate(150 10)"><ellipse rx="70" ry="18" fill="#f1ece0" stroke="{K}" stroke-width="4"/>' + ''.join(f'<rect x="{-50 + i * 34}" y="-26" width="30" height="22" rx="3" fill="#fbf6e8" stroke="{K}" stroke-width="3"/>' for i in range(3)) + '</g>'
        o += f'<g transform="translate(-10 20)"><ellipse rx="44" ry="12" fill="#f1ece0" stroke="{K}" stroke-width="4"/><ellipse cx="0" cy="-3" rx="24" ry="6" fill="#ffffff" stroke="#9ab0bc" stroke-width="2"/></g>'
        o += f'<path d="M-260 10 L-120 -30 M-256 24 L-116 -16" stroke="#c8a060" stroke-width="8" stroke-linecap="round"/>'
        return o
    return None
