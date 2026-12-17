"""LIÊN THIÊN – bộ ICON buôn bán ở chợ (17/12/2026, Vợ nhặt tập 10). Gọi từ lt_vv.icon sau icon_bep: ve(k, ts) trả SVG quanh gốc (0,0)=chân vật; None nếu không có.
  tay_xu (POV: hai bàn tay nâng 12 xu) | giay_hen (giấy hẹn, dấu điểm chỉ hiện dần) | hang_do (3 bao đỗ + bơ) | bao_rong (3 bao rỗng) | bo_gian (bơ cắt đôi, đáy độn gỗ)
  sang_do (nia sàng đỗ, hạt nảy) | noi_khe (nồi sữa cháy, khói đen) | banh_dau (bánh đúc kèm đậu, giá) | hao_bac (3 hào bạc trên vải)
Cỡ: cảnh s 1.0–1.4 y 740–760; nền 'giay' s 1.2–1.5 y 1190–1230."""
import math
from icon_bep import K, f, ez, bong, hoi, khoi, lua, gia, met, noi


def xu(x, y, s=1.0, col='#c98a3a', r=0):
    return f'<g transform="translate({f(x)} {f(y)}) rotate({r}) scale({s})"><ellipse rx="26" ry="17" fill="{col}" stroke="{K}" stroke-width="4"/><ellipse rx="16" ry="9" fill="none" stroke="#7a4e1a" stroke-width="3"/></g>'


def hat(i, n, w, y0, col, ry=26):
    """đống hạt đầy miệng bao"""
    c = ('#e2bc5c', '#eccb74', '#d4a846') if col == 'v' else ('#7aa63c', '#8cb84a', '#678f30')
    a = i * 2.39996; r = math.sqrt((i + .5) / n)
    return f'<ellipse cx="{f(w * r * math.cos(a))}" cy="{f(y0 + ry * r * math.sin(a) - 16 * (1 - r))}" rx="11" ry="8" fill="{c[i % 3]}" stroke="{K}" stroke-width="2.5"/>'


def bao(x, y, s=1.0, col='v', day=True, ts=0.0):
    v = ('<path d="M-74 -150 Q-104 -60 -84 0 Q0 18 84 0 Q104 -60 74 -150 Z" fill="#c8ac78"' if day else '<path d="M-78 -74 Q-104 -30 -88 2 Q0 18 88 2 Q104 -34 74 -66 Q30 -44 -78 -74 Z" fill="#bfa370"') + f' stroke="{K}" stroke-width="6"/>'
    soc = ''.join(f'<path d="M{-56 + i * 28} {-128 if day else -50} q-6 60 0 {118 if day else 42}" stroke="#9a7e4c" stroke-width="3.5" fill="none" opacity=".8"/>' for i in range(5))
    if day: top = f'<ellipse cx="0" cy="-150" rx="80" ry="28" fill="#a88850" stroke="{K}" stroke-width="6"/>' + ''.join(hat(i, 46, 66, -154, col, 20) for i in range(46))
    else: top = f'<path d="M-80 -74 Q-30 -104 20 -78 Q60 -92 78 -66 Q30 -40 -80 -74 Z" fill="#6a5232" stroke="{K}" stroke-width="5"/>'
    return f'<g transform="translate({f(x)} {f(y)}) scale({s})">{v}{soc}{top}</g>'


def bo(x, y, s=1.0):
    return f'<g transform="translate({f(x)} {f(y)}) scale({s})"><path d="M-40 -86 V-4 Q0 12 40 -4 V-86 Z" fill="#a8acac" stroke="{K}" stroke-width="6"/><path d="M-40 -60 Q0 -48 40 -60 M-40 -24 Q0 -12 40 -24" stroke="#7c8080" stroke-width="4" fill="none"/><ellipse cx="0" cy="-86" rx="40" ry="12" fill="#5a5e5e" stroke="{K}" stroke-width="5"/></g>'


def ve(k, ts):
    if k == 'tay_xu':   # POV Tràng: hai ống tay từ mép dưới, lòng bàn tay chụm, 12 xu rơi vào
        y = 5 * math.sin(ts * 2)
        tay = ''.join(f'<g transform="scale({m} 1)"><path d="M470 900 L96 10" stroke="{K}" stroke-width="104"/><path d="M470 900 L96 10" stroke="#5a4a3a" stroke-width="90"/>'
                      f'<path d="M4 -8 Q10 -66 84 -78 Q150 -70 146 -10 Q134 48 60 52 Q6 48 4 -8 Z" fill="#b8865a" stroke="{K}" stroke-width="7"/><path d="M22 6 q50 18 100 -6" stroke="#8a5e38" stroke-width="5" fill="none"/>'
                      f'<path d="M128 -60 q34 -22 22 -52 q-26 -10 -44 34" fill="#b8865a" stroke="{K}" stroke-width="7" stroke-linejoin="round"/></g>' for m in (1, -1))
        o = ''
        for i in range(12):
            q = ez((ts - i * .07) / .35); o += xu(-92 + (i % 6) * 37, (-42 + (i // 6) * 26) - 130 * (1 - q), 1.0, r=(i * 37) % 30 - 15) if q > 0 else ''
        return f'<g transform="translate(0 {f(y)})">{tay}{o}</g>'
    if k == 'giay_hen':   # giấy hẹn trải trên chiếu, dòng mực và dấu vân tay đỏ hiện dần
        q = ez((ts - .3) / 1.4); d = ez((ts - 1.5) / .3)
        dong = ''.join(f'<path d="M-130 {-190 + i * 34} h{f((230 if i % 2 else 260) * max(0, min(1, q * 5 - i)))}" stroke="#3a3024" stroke-width="7" stroke-linecap="round"/>' for i in range(5))
        van = ''.join(f'<ellipse rx="{6 + i * 7}" ry="{9 + i * 9}" fill="none" stroke="#f0b8a8" stroke-width="3"/>' for i in range(3))
        return (bong(220, 20) + f'<g transform="rotate(-3)"><path d="M-176 -234 H176 V24 L150 12 L120 26 L84 12 L40 26 L0 14 L-44 26 L-90 12 L-130 26 L-176 14 Z" fill="#f4ecd6" stroke="{K}" stroke-width="7" stroke-linejoin="round"/>{dong}'
                f'<g transform="translate(106 -28) scale({f(1.6 - .6 * d)})" opacity="{d:.2f}"><ellipse rx="28" ry="36" fill="#c83a2a"/>{van}</g></g>')
    if k in ('hang_do', 'bao_rong'):   # sạp đỗ: 3 bao mở miệng + cái bơ / 3 bao xẹp, vài hạt rơi
        d = k == 'hang_do'; b = 5 * math.sin(ts * 2)
        roi = '' if d else ''.join(f'<ellipse cx="{-230 + (i * 83) % 460}" cy="{16 + (i * 17) % 26}" rx="10" ry="7" fill="#e2bc5c" stroke="{K}" stroke-width="2.5"/>' for i in range(9))
        la = '' if d else f'<g transform="translate({f(-260 + (ts * 80) % 520)} 34) rotate({f(ts * 220)})"><ellipse rx="16" ry="7" fill="#c8a23a" stroke="{K}" stroke-width="3"/></g>'
        return bong(270, 16) + bao(-172, 0, 1.0, 'v', d) + bao(172, 0, 1.0, 'x', d) + bao(0, 18, 1.12, 'v', d) + (bo(52, -150 + b, .8) if d else '') + roi + la
    if k == 'bo_gian':   # bơ đong cắt dọc: đáy độn gỗ, mũi tên đỏ chỉ vào
        q = ez(ts / .8); n = int(34 * ez((ts - .4) / 1.4)); g = 8 * math.sin(ts * 5)
        h = ''.join(f'<ellipse cx="{-72 + (i % 7) * 24 + (i // 7 % 2) * 6}" cy="{-92 - (i // 7) * 22}" rx="13" ry="10" fill="{("#e2bc5c", "#eccb74", "#d4a846")[i % 3]}" stroke="{K}" stroke-width="3"/>' for i in range(n))
        return (bong(150) + f'<path d="M-104 -230 V4 Q0 22 104 4 V-230" fill="#d4d8d8" stroke="{K}" stroke-width="13" stroke-linejoin="round"/>{h}'
                f'<g transform="translate(0 {f(-40 * (1 - q))})"><rect x="-94" y="-74" width="188" height="66" rx="5" fill="#b0703a" stroke="{K}" stroke-width="6"/><path d="M-80 -54 q60 -10 160 0 M-80 -32 q70 12 160 -2" stroke="#7a4620" stroke-width="4" fill="none"/></g>'
                f'<g transform="translate({f(150 + g)} -42)"><path d="M100 0 H14 M44 -28 L10 0 L44 28" stroke="#d0342c" stroke-width="17" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>')
    if k == 'sang_do':   # hai tay lắc nia, hạt nảy lên, vỏ lép bay sang bên
        a = 16 * math.sin(ts * 7); o = ''
        for i in range(34):
            p = abs(math.sin(ts * 7 + i)) * 34; o += f'<ellipse cx="{f(-140 + (i * 61) % 280 + a)}" cy="{f(-70 + (i * 13) % 34 - p)}" rx="11" ry="8" fill="{("#e2bc5c", "#eccb74", "#d4a846")[i % 3]}" stroke="{K}" stroke-width="2.5"/>'
        vo = ''.join(f'<ellipse cx="{f(180 + 160 * ((ts * .7 + i * .2) % 1))}" cy="{f(-110 - 60 * math.sin(math.pi * ((ts * .7 + i * .2) % 1)))}" rx="9" ry="4" fill="#b8a070" opacity="{f(1 - (ts * .7 + i * .2) % 1)}"/>' for i in range(5))
        tay = ''.join(f'<path d="M{s * 330} 900 L{f(s * 200 + a)} -44" stroke="{K}" stroke-width="54"/><path d="M{s * 330} 900 L{f(s * 200 + a)} -44" stroke="#7a6a62" stroke-width="41"/><circle cx="{f(s * 196 + a)}" cy="-52" r="25" fill="#f2c9a0" stroke="{K}" stroke-width="6"/>' for s in (1, -1))
        return bong(220, 40) + f'<g transform="translate({f(a)} -56)">{met(205)}</g>{o}{vo}{tay}'
    if k == 'noi_khe':   # nồi sữa cháy đáy: lửa to, khói đen cuộn, sữa trào nâu
        return (bong(210) + khoi(0, -190, ts, 10, 46, '#3a342e', .5, 130, .85) + lua(-70, 4, 1.0, ts) + lua(0, 4, 1.15, ts, 2) + lua(70, 4, 1.0, ts, 4)
                + f'<g transform="translate({f(2 * math.sin(ts * 40))} -50)"><path d="M-168 -150 Q-190 -40 -100 2 H100 Q190 -40 168 -150 Z" fill="#4e3424" stroke="{K}" stroke-width="7"/><path d="M-118 -30 Q0 40 118 -30 Q100 2 92 2 H-92 Q-104 0 -118 -30 Z" fill="#1a1210"/>'
                f'<ellipse cx="0" cy="-150" rx="170" ry="38" fill="#b08a54" stroke="{K}" stroke-width="7"/>' + ''.join(f'<ellipse cx="{-110 + (i * 53) % 220}" cy="{-160 + (i * 11) % 22}" rx="{14 + i % 3 * 5}" ry="7" fill="#5a3a20"/>' for i in range(8))
                + f'<path d="M-150 -134 q-14 50 2 84 q16 -20 14 -74 Z" fill="#c8a468" stroke="{K}" stroke-width="4"/></g>')
    if k == 'banh_dau':   # bát bánh đúc xếp đậu trắng + nhúm giá, hơi nóng, đôi đũa
        g = ''.join(gia(34 + i * 14, -186 + (i % 2) * 8, 34 + (i * 11) % 20, i, ts) for i in range(6))
        dau = ''.join(f'<g transform="translate({x} {y}) rotate({r})"><rect x="-36" y="-22" width="72" height="38" rx="5" fill="#fffef6" stroke="{K}" stroke-width="5"/></g>' for x, y, r in ((-84, -186, -8), (-34, -206, 6), (-30, -176, -3)))
        return (bong(200) + f'<path d="M-168 -170 Q-150 -20 -70 -6 H70 Q150 -20 168 -170 Z" fill="#e8e0cc" stroke="{K}" stroke-width="7"/><path d="M-150 -110 Q0 -76 150 -110" stroke="#4a78a8" stroke-width="8" fill="none"/><ellipse cx="0" cy="-170" rx="168" ry="40" fill="#e4d8b4" stroke="{K}" stroke-width="7"/>{dau}{g}'
                f'<path d="M96 -150 L250 -290 M120 -146 L270 -272" stroke="{K}" stroke-width="13" stroke-linecap="round"/><path d="M96 -150 L250 -290 M120 -146 L270 -272" stroke="#b0703a" stroke-width="7" stroke-linecap="round"/>' + hoi((-60, 0), -240, ts, .9))
    if k == 'hao_bac':   # ba hào bạc sáng trên mảnh vải nâu
        g = abs(math.sin(ts * 2.4)); o = ''
        for i in range(3):
            q = ez((ts - .2 - i * .3) / .3)
            if q > 0: o += f'<g transform="translate({-104 + i * 104} {f(-34 - 150 * (1 - q) - (i % 2) * 14)})"><ellipse rx="50" ry="33" fill="#d8dce0" stroke="{K}" stroke-width="6"/><ellipse rx="36" ry="21" fill="none" stroke="#8a9098" stroke-width="4"/><path d="M-12 -2 h24 M0 -11 v20" stroke="#8a9098" stroke-width="5"/></g>'
        return bong(230, 22) + f'<path d="M-220 -14 L-120 -70 L10 -48 L120 -74 L222 -12 L130 30 L0 40 L-134 30 Z" fill="#8a6a50" stroke="{K}" stroke-width="6" stroke-linejoin="round"/>{o}<path d="M128 -86 l8 -20 l8 20 l20 8 l-20 8 l-8 20 l-8 -20 l-20 -8 Z" fill="#fff6c0" opacity="{g:.2f}"/>'
    return None
