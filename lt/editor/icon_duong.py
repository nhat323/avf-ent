"""LIÊN THIÊN – bộ ICON đường xa, trao đổi hàng (17/12/2026, Vợ nhặt tập 11). Gọi từ lt_vv.icon sau icon_cho: ve(k, ts) trả SVG quanh gốc (0,0)=chân vật.
  do_ngang (đò chở Tràng + ông lái chèo; nền 'song' y 640, cho chạy ngang bằng to/mv) | dong_ro (chồng rổ của cả xóm) | muoi_tan (thúng muối chảy nước) | muoi_it (nhúm muối còn lại trên lá)
  ong_muoi (ống tre nhồi muối, bịt lá chuối) | hang_ve (hai thúng đỗ đầy + bao sắn khô) | mang_luoi (vòng 4 điểm nối nhau) | san_kho (mẹt sắn khô + bơ) | thiep_do (thiếp mời đỏ) | bo_thuong (bơ úp, đáy phẳng)
Nền mới trong vv_chibi.bg: 'doi' = XÓM ĐỒI (đồi lúp xúp, nương sắn, nhà tranh vách nứa, đường đất đỏ) – OUTDOOR, có 'doi_dem'; 'doc' = đường dốc lên đồi, không nhà."""
import math
import vv_chibi as V
from icon_bep import K, f, ez, bong, hoi, met
from icon_cho import bao, bo, hat

TRANG = dict(toc='ngan', mat='lun_phun', da='#b8865a', ao='#5a4a3a', quan='#3a3028')
LAI = dict(toc='non', mau_toc='#c8a060', mat='rau', ao='#4a5a52', quan='#3e3a34')


def ro(x, y, s=1.0, r=0):
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({r}) scale({s})"><path d="M-70 -44 Q-60 6 0 10 Q60 6 70 -44 Z" fill="#d0a85c" stroke="{K}" stroke-width="6"/>' + ''.join(f'<path d="M{-52 + i * 21} -36 l{16 - i * 6} 40" stroke="#94702e" stroke-width="4"/>' for i in range(6))
            + f'<path d="M-64 -20 Q0 2 64 -20" stroke="#94702e" stroke-width="4" fill="none"/><ellipse cx="0" cy="-44" rx="71" ry="17" fill="#e8cc90" stroke="{K}" stroke-width="6"/><ellipse cx="0" cy="-44" rx="54" ry="10" fill="#b8904a" opacity=".7"/></g>')


def muoi(x, y, w, h):
    return f'<path d="M{f(x - w)} {f(y)} Q{f(x - w * .5)} {f(y - h * .7)} {f(x)} {f(y - h)} Q{f(x + w * .5)} {f(y - h * .7)} {f(x + w)} {f(y)} Z" fill="#ffffff" stroke="{K}" stroke-width="5"/>' + ''.join(f'<circle cx="{f(x - w * .6 + (i * 37) % int(w * 1.2))}" cy="{f(y - 8 - (i * 23) % max(8, int(h * .45)))}" r="3" fill="#a8c0cc"/>' for i in range(12))


def ve(k, ts):
    if k == 'do_ngang':
        r = 2.2 * math.sin(ts * 1.7); c = 16 * math.sin(ts * 2.2)
        ng = f'<g transform="translate(-40 -26) scale(.52)">{V.figure(TRANG, "normal", False, False, 0, "ngoi", ts)}</g><g transform="translate(170 -30) scale(-.56 .56)">{V.figure(LAI, "normal", False, False, 0, "dung", ts, 6 * abs(math.sin(ts * 2.2)))}</g>'
        song = ''.join(f'<path d="M{f(-300 + i * 110 + 20 * math.sin(ts * 2 + i))} {26 + (i % 2) * 12} q20 -10 40 0 q20 10 40 0" stroke="#e4f2f8" stroke-width="6" fill="none"/>' for i in range(6))
        return (f'<g transform="translate(0 {f(4 * math.sin(ts * 2))}) rotate({f(r)})">{ng}{ro(-130, -22, .7)}{ro(-128, -50, .66)}<path d="M{f(196 + c)} -190 L{f(236 - c)} 40" stroke="{K}" stroke-width="14" stroke-linecap="round"/><path d="M{f(196 + c)} -190 L{f(236 - c)} 40" stroke="#a88a4a" stroke-width="7" stroke-linecap="round"/>'
                f'<path d="M-270 -62 Q-200 -20 0 -18 Q200 -20 280 -66 Q240 26 150 30 H-140 Q-230 26 -270 -62 Z" fill="#8a5c34" stroke="{K}" stroke-width="7" stroke-linejoin="round"/><path d="M-236 -22 Q0 14 246 -24" stroke="#5e3c1e" stroke-width="5" fill="none"/></g>{song}')
    if k == 'dong_ro':   # rổ các nhà gửi, chồng cao dần
        o = ''; P = [(-170, 0), (0, 14), (170, 0), (-90, -34), (84, -32), (-170, -50), (174, -50), (0, -62), (-90, -86), (86, -84), (0, -116)]
        for i, (x, y) in enumerate(P):
            q = ez((ts - i * .16) / .3)
            if q > 0: o += ro(x, y - 130 * (1 - q), 1.0, (i * 17) % 9 - 4)
        return bong(260, 22) + o
    if k == 'muoi_tan':   # thúng muối dính mưa: đống muối lún dần, nước nhỏ tong tong
        q = ez(ts / 3.0); d = [(ts * 1.5 + i * .25) % 1 for i in range(4)]
        return (bong(230) + f'<ellipse cx="0" cy="16" rx="{f(120 + 120 * q)}" ry="{f(14 + 14 * q)}" fill="#9cc4d8" stroke="{K}" stroke-width="4"/>' + muoi(0, -118, 150 - 40 * q, 120 - 86 * q)
                + f'<path d="M-190 -120 Q-170 -6 0 0 Q170 -6 190 -120 Q0 -78 -190 -120 Z" fill="#c8a060" stroke="{K}" stroke-width="7"/>' + ''.join(f'<path d="M{-150 + i * 33} -98 l{26 - i * 6} 86" stroke="#94702e" stroke-width="5"/>' for i in range(10))
                + ''.join(f'<path d="M{-90 + i * 60} {f(-6 + 34 * d[i])} q-8 16 0 22 q8 -6 0 -22 Z" fill="#b8dcec" stroke="#5a8aa8" stroke-width="3"/>' for i in range(4)))
    if k == 'muoi_it':   # chỗ muối còn lại trên tàu lá, tay chia từng nhúm
        g = abs(math.sin(ts * 3))
        return bong(240, 24) + f'<path d="M-250 4 Q-120 -56 60 -40 Q200 -40 256 6 Q120 44 -60 36 Q-190 36 -250 4 Z" fill="#62a044" stroke="{K}" stroke-width="6"/>' + muoi(0, 6, 96, 84) + muoi(-158, 10, 34, 26) + muoi(156, 10, 34, 26) + f'<path d="M40 -100 l7 -18 l7 18 l18 7 l-18 7 l-7 18 l-7 -18 l-18 -7 Z" fill="#fff2a8" opacity="{g:.2f}"/>'
    if k == 'ong_muoi':   # ống tre nhồi muối, nút lá chuối buộc lạt; mưa rơi vào trượt đi
        o = ''.join(f'<path d="M{-190 + (i * 71) % 380} {f(-380 + (ts * 420 + i * 67) % 250)} l-8 34" stroke="#8ab4cc" stroke-width="5" stroke-linecap="round"/>' for i in range(8))
        ong = lambda x, s: (f'<g transform="translate({x} 0) scale({s})"><rect x="-46" y="-230" width="92" height="230" rx="14" fill="#a8bc54" stroke="{K}" stroke-width="7"/><path d="M-46 -78 H46 M-46 -154 H46" stroke="#66822c" stroke-width="8"/><path d="M-26 -214 V-14" stroke="#ccdc84" stroke-width="9" opacity=".8"/>'
                            f'<path d="M-54 -216 Q-70 -276 -30 -282 Q0 -312 30 -282 Q70 -276 54 -216 Z" fill="#5c9a3e" stroke="{K}" stroke-width="6"/><path d="M-54 -226 Q0 -212 54 -226" stroke="#e4d08a" stroke-width="9" fill="none"/></g>')
        return bong(210) + ong(-112, .86) + ong(112, .86) + ong(0, 1.05) + o
    if k == 'hang_ve':   # hai thúng đỗ có ngọn + bao sắn khô
        th = lambda x, c: (f'<g transform="translate({x} 0)">' + ''.join(hat(i, 60, 104, -108, c, 30) for i in range(60)) + f'<path d="M-122 -108 Q-110 0 0 4 Q110 0 122 -108 Q0 -62 -122 -108 Z" fill="#c8a060" stroke="{K}" stroke-width="7"/>' + ''.join(f'<path d="M{-92 + i * 30} -84 l{20 - i * 6} 70" stroke="#94702e" stroke-width="5"/>' for i in range(7)) + '</g>')
        san = ''.join(f'<rect x="{-58 + (i * 37) % 96}" y="{-196 + (i * 17) % 34}" width="40" height="15" rx="6" fill="#fff6e0" stroke="{K}" stroke-width="4" transform="rotate({(i * 47) % 70 - 35} {-38 + (i * 37) % 96} {-188 + (i * 17) % 34})"/>' for i in range(9))
        return bong(290, 18) + f'<g transform="translate(0 -14)">{bao(0, 0, 1.15, "v", True)}{san}</g>' + th(-172, 'v') + th(172, 'x')
    if k == 'mang_luoi':   # vòng trao đổi: 4 điểm, mũi tên chạy vòng
        N = [(-190, -230), (190, -230), (190, 0), (-190, 0)]; n = ez(ts / 2.2) * 4; o = ''
        for i in range(4):
            q = max(0.0, min(1.0, n - i)); (a, b), (c, d) = N[i], N[(i + 1) % 4]
            if q > 0: o += f'<path d="M{a} {b} L{f(a + (c - a) * q)} {f(b + (d - b) * q)}" stroke="#a83a2a" stroke-width="12" stroke-dasharray="26 14" stroke-dashoffset="{f(-ts * 40)}"/>'
        nha = f'<path d="M-44 20 V-18 H44 V20 Z" fill="#e8d2a0" stroke="{K}" stroke-width="5"/><path d="M-60 -14 L0 -62 L60 -14 Z" fill="#c9a25a" stroke="{K}" stroke-width="5"/>'
        thuyen = f'<path d="M-62 -16 Q0 4 62 -16 Q50 22 0 22 Q-50 22 -62 -16 Z" fill="#8a5c34" stroke="{K}" stroke-width="5"/><path d="M0 -6 V-58" stroke="{K}" stroke-width="7"/>'
        doi = f'<path d="M-70 22 Q-30 -56 6 -14 Q40 -66 72 22 Z" fill="#78a84e" stroke="{K}" stroke-width="5"/>'
        cho = f'<path d="M-50 -24 L0 -56 L50 -24 Z" fill="#a8503a" stroke="{K}" stroke-width="5"/><path d="M-42 -24 V20 M42 -24 V20 M-50 0 H50" stroke="{K}" stroke-width="7"/>'
        for (x, y), g, t in zip(N, (nha, thuyen, doi, cho), ('xóm tôi', 'bến đò', 'xóm đồi', 'chợ tỉnh')):
            o += f'<circle cx="{x}" cy="{y}" r="88" fill="#fff8e4" stroke="{K}" stroke-width="6"/><g transform="translate({x} {y - 14})">{g}</g><text x="{x}" y="{y + 48}" text-anchor="middle" font-family="Fira Sans" font-weight="800" font-size="33" fill="#3a2410">{t}</text>'
        return o
    if k == 'san_kho':   # mẹt sắn lát khô + cái bơ
        o = ''.join(f'<rect x="{f(-146 + (i * 59) % 270)}" y="{-40 + (i * 19) % 44 - (i % 5) * 9}" width="50" height="17" rx="7" fill="{("#fff8e6", "#f4e8c8")[i % 2]}" stroke="{K}" stroke-width="4" transform="rotate({(i * 47) % 80 - 40} {f(-121 + (i * 59) % 270)} {-32 + (i * 19) % 44 - (i % 5) * 9})"/>' for i in range(24))
        return bong(240, 44) + met(220) + o + bo(196, 20, 1.0)
    if k == 'bo_thuong':   # cái bơ lật úp, đáy phẳng lóe nắng
        g = abs(math.sin(ts * 3))
        return bong(120) + f'<g transform="rotate({f(6 * math.sin(ts * 2))})"><path d="M-84 0 V-170 Q0 -196 84 -170 V0 Q0 26 -84 0 Z" fill="#a8acac" stroke="{K}" stroke-width="8"/><ellipse cx="0" cy="-172" rx="84" ry="25" fill="#d8dcdc" stroke="{K}" stroke-width="7"/><path d="M-84 -50 Q0 -24 84 -50 M-84 -116 Q0 -90 84 -116" stroke="#7c8080" stroke-width="6" fill="none"/><path d="M30 -190 l9 -24 l9 24 l24 9 l-24 9 l-9 24 l-9 -24 l-24 -9 Z" fill="#fff6c0" stroke="#d8b040" stroke-width="2" opacity="{g:.2f}"/></g>'
    if k == 'thiep_do':   # tấm thiếp đỏ viền vàng mở ra
        q = ez(ts / .5)
        return bong(190) + f'<g transform="translate(0 {f(-170 - 40 * (1 - q))}) rotate(-4) scale({f(.6 + .4 * q)})"><rect x="-170" y="-130" width="340" height="260" rx="8" fill="#b8281e" stroke="{K}" stroke-width="8"/><rect x="-148" y="-108" width="296" height="216" fill="none" stroke="#f0c040" stroke-width="7"/><text x="0" y="-14" text-anchor="middle" font-family="Fira Sans" font-weight="900" font-size="72" fill="#ffd84a">MỜI</text><text x="0" y="58" text-anchor="middle" font-family="Fira Sans" font-weight="800" font-size="42" fill="#ffe9a0">Chánh Hợi</text></g>'
    return None
