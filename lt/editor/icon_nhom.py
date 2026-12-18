"""LIÊN THIÊN – bộ ICON nhóm lao động đầu tiên (19/12/2026, Vợ nhặt tập 14 «Người đầu tiên muốn theo anh»). Gọi từ lt_vv.icon sau icon_com: ve(k, ts) trả SVG quanh gốc (0,0)=chân vật.
  the_tre (thẻ tre chẻ đôi ghi công: hai nửa ghép sát, con dao khắc chung một vạch, vạch hiện dần) | the_tre_tach (hai nửa thẻ tách ra, vạch khớp nhau, có nối gạch đứt)
  can_gay (cần tre cối đạp chân nứt toác ngay chỗ gác lên cọc chữ Y, mảnh tre văng) | cuoc_me (lưỡi cuốc sắt mẻ, cán tre dựng nghiêng, vết mẻ lóe)
  bang_viec (vách đất kẻ than: 4 ô việc, mỗi ô một hình người que + đồ nghề)
Cỡ: cảnh s 1.1–1.3, y 700–740 (y ≤ 720 thì phụ đề không đè)."""
import math
from icon_bep import K, f, ez, bong


def _nua(y, n, ts, t0=.3, dt=.35, w=520):
    """một nửa thẻ tre nằm ngang, n vạch khắc hiện dần"""
    o = (f'<rect x="{-w / 2}" y="{y}" width="{w}" height="40" rx="14" fill="#d8c27a" stroke="{K}" stroke-width="6"/>'
         f'<path d="M{-w / 2 + 16} {y + 10} H{w / 2 - 16}" stroke="#efe2a8" stroke-width="5"/><path d="M{-w / 2 + 120} {y} v40 M{w / 2 - 140} {y} v40" stroke="#a8904a" stroke-width="5"/>')
    for i in range(n):
        q = ez((ts - t0 - i * dt) / .15)
        if q > 0:
            x = -w / 2 + 60 + i * 44
            o += f'<path d="M{x} {f(y + 40 - 40 * q)} V{y + 40}" stroke="#5a3a1a" stroke-width="7" stroke-linecap="round"/>'
    return o


def ve(k, ts):
    if k == 'the_tre':
        n = 9; o = bong(300, 20)
        o += f'<g transform="translate(0 -120)">{_nua(-44, n, ts)}{_nua(4, n, ts)}</g>'
        i = min(n - 1, max(0, int((ts - .3) / .35))); x = -260 + 60 + i * 44
        dv = 10 * math.sin(ts * 18)
        o += (f'<g transform="translate({f(x)} {f(-170 + dv)}) rotate(-28)"><path d="M0 0 L-20 -120 Q-4 -134 10 -120 Z" fill="#c8ccd0" stroke="{K}" stroke-width="5"/>'
              f'<rect x="-22" y="-210" width="34" height="92" rx="10" fill="#6a4a2a" stroke="{K}" stroke-width="5"/></g>')
        return o
    if k == 'the_tre_tach':
        n = 9; g = ez((ts - .2) / .8) * 70
        o = bong(300, 20) + f'<g transform="translate(0 {f(-150 - g)})">{_nua(-20, n, 99)}</g><g transform="translate(0 {f(-110 + g)})">{_nua(-20, n, 99)}</g>'
        o += ''.join(f'<path d="M{-200 + i * 44} {f(-130 - g)} V{f(-130 + g)}" stroke="#2e7a3a" stroke-width="4" stroke-dasharray="8 8" opacity="{ez((ts - 1) / .4):.2f}"/>' for i in range(n))
        return o
    if k == 'can_gay':
        r = ez((ts - .3) / .25)
        coc = (f'<path d="M-30 0 L-14 -235 M40 0 L24 -235" stroke="#6a4a2a" stroke-width="20" stroke-linecap="round"/>'
               f'<path d="M-30 0 L-14 -235 M40 0 L24 -235" stroke="#a0703e" stroke-width="10" stroke-linecap="round"/>')
        trai = f'<g transform="translate(5 -240) rotate({f(-4 - 14 * r)})"><rect x="-330" y="-17" width="320" height="34" rx="14" fill="#b8a050" stroke="{K}" stroke-width="7"/><path d="M-320 -6 H-30" stroke="#d8c478" stroke-width="5"/><rect x="-332" y="-6" width="44" height="150" rx="18" fill="#a06a38" stroke="{K}" stroke-width="7"/></g>'
        phai = f'<g transform="translate(15 -240) rotate({f(6 + 16 * r)})"><rect x="10" y="-17" width="260" height="34" rx="14" fill="#b8a050" stroke="{K}" stroke-width="7"/><path d="M20 -6 H250" stroke="#d8c478" stroke-width="5"/></g>'
        dam = ''.join(f'<path d="M{f(10 + 6 * i)} {f(-246 + 4 * i)} l{f(18 * math.cos(i * 1.3) * (1 + r))} {f(-30 - 12 * i * r)}" stroke="#d8c478" stroke-width="6" stroke-linecap="round"/>' for i in range(5))
        vang = ''.join(f'<path d="M{f(-20 + 60 * math.cos(i * 2.1) * r * 2)} {f(-280 - 80 * r + 60 * r * r * (i % 3))} l18 -6" stroke="#c8b060" stroke-width="7" stroke-linecap="round" opacity="{1 - r * .5:.2f}"/>' for i in range(6))
        return bong(340, 8) + coc + trai + phai + dam + (vang if r > 0 else '')
    if k == 'cuoc_me':
        lo = .5 + .5 * math.sin(ts * 5)
        o = bong(200, 8) + f'<path d="M140 0 L-120 -470" stroke="{K}" stroke-width="30" stroke-linecap="round"/><path d="M140 0 L-120 -470" stroke="#b89a5a" stroke-width="18" stroke-linecap="round"/>'
        o += (f'<g transform="translate(-110 -450) rotate(20)"><path d="M-20 -30 H60 Q80 -30 80 -10 L60 160 Q40 186 0 170 L-40 150 Q-60 140 -52 120 L-20 -10 Z" fill="#7a7e84" stroke="{K}" stroke-width="7"/>'
              f'<path d="M-46 136 l18 -10 l8 22 l16 -14 l10 24 l14 -12" fill="#e8e0d0" stroke="{K}" stroke-width="5"/>'
              f'<circle cx="-14" cy="140" r="{f(26 * lo)}" fill="#fff6c8" opacity="{.7 * lo:.2f}"/></g>')
        return o
    if k == 'bang_viec':
        o = f'<rect x="-330" y="-470" width="660" height="460" rx="18" fill="#a8845a" stroke="{K}" stroke-width="8"/>'
        o += ''.join(f'<path d="M{-300 + (i * 97) % 600} {-450 + (i * 61) % 420} q20 6 34 -4" stroke="#8a6840" stroke-width="5" fill="none"/>' for i in range(9))
        do = ['<path d="M30 -10 V-80 M10 -80 H50" stroke="#1e1a16" stroke-width="7"/>', '<ellipse cx="30" cy="-30" rx="34" ry="16" fill="none" stroke="#1e1a16" stroke-width="6"/>',
              '<path d="M0 -30 Q30 -60 60 -30" stroke="#1e1a16" stroke-width="6" fill="none"/>', '<path d="M10 -60 H60 M10 -60 V-10 M60 -60 V-10" stroke="#1e1a16" stroke-width="6"/>']
        for j in range(4):
            q = ez((ts - .2 - j * .45) / .3)
            if q <= 0: continue
            cx, cy = -160 + (j % 2) * 320, -330 + (j // 2) * 210
            o += (f'<g transform="translate({cx} {cy})" opacity="{q:.2f}"><rect x="-140" y="-90" width="280" height="180" rx="10" fill="none" stroke="#1e1a16" stroke-width="5" stroke-dasharray="14 8"/>'
                  f'<circle cx="-60" cy="-30" r="20" fill="none" stroke="#1e1a16" stroke-width="7"/><path d="M-60 -10 V40 M-60 40 l-20 34 M-60 40 l20 34 M-90 10 H-30" stroke="#1e1a16" stroke-width="7" stroke-linecap="round"/>'
                  f'<g transform="translate(10 40)">{do[j]}</g></g>')
        return o
    return None
