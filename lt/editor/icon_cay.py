"""LIÊN THIÊN – cày có diệp, trâu cày, cuốc ba răng, bừa răng sắt (20/12/2026, Vợ nhặt tập 16 «Chiếc cày mới»). Gọi từ lt_vv.icon sau icon_ren: ve(k, ts) trả SVG quanh gốc (0,0)=chân vật.
  NỀN (vv_chibi.bg gọi nen(base, ts, night)): 'ruong' / 'ruong_dem' (thửa ruộng khô sau gặt cạnh xóm: gốc rạ, bờ ruộng, lũy tre, mái tranh xa; nửa trái đã cày luống nâu)
  ICON: trau (trâu già đứng, vẫy đuôi) | trau_cay (trâu kéo cày có diệp, đất lật cuộn, nền trôi) | trau_cong (đi vài bước, diệp mỏng bị bẻ gập) | trau_dinh (đất sét bám dày mặt diệp, đất bị ủn)
        trau_sau (lưỡi cắm sâu, trâu gồng rồi đứng sững) | cay_moi (cày ráp xong: bắp cày, trụ, lưỡi, diệp chéo) | diep_go (gò tấm sắt nóng trên ụ đất sét lưng tôm, búa nện)
        diep_cong (cận: diệp mỏng oằn gập, cục đất rắn) | diep_gan (chân dày + gân lưng + thanh chống như cái nạng, tán đinh lóe) | mai_cat (mài cát ướt, chỗ bóng lan dần)
        diep_bong (diệp sáng loáng, giọt nước trượt tuột) | nem_cay (rút bớt nêm gỗ, mũi lưỡi ngóc lên, vạch sâu → vừa) | so_luong (cắt ngang: cày cũ rạch nông / cày mới lật úp, cỏ vùi dưới)
        cuoc_ba (cuốc ba răng bổ đất sét, lôi tảng đất) | bua_rang (bừa răng sắt đập tơi đất) | ve_rang (phên vẽ than: hai bánh xe gỗ có răng ăn khớp + tay quay, quay dần)
Cỡ: cảnh s 0.8–1.2, y 700–740 (y ≤ 720 thì phụ đề không đè)."""
import math
from icon_bep import K, f, ez, bong, khoi

PW, PH, H0 = 1012, 768, 470
SAT, SAT2 = '#7a7e84', '#5a5e64'
DAT, DATL, RA = '#8a6440', '#a87a4e', '#d8c070'
TRAU, TRAU2 = '#4e5258', '#3c4046'
GO, GO2 = '#a07a4a', '#7a5632'


# ---------------- NỀN ----------------
def nen(base, ts, night):
    o = []
    o.append(f'<path d="M0 {H0 - 60} H{PW} V{H0 + 4} H0 Z" fill="#8aa860" stroke="{K}" stroke-width="3"/>')   # đồng xa
    for x0, s in ((60, 1.0), (300, .7), (780, .85)):   # mái tranh xóm xa sau lũy tre
        o.append(f'<g transform="translate({x0} {H0 - 56}) scale({s})"><path d="M0 0 V-60 H150 V0 Z" fill="#d8c084" stroke="{K}" stroke-width="5"/>'
                 f'<path d="M-24 -54 L40 -120 H112 L174 -54 Z" fill="#b8954e" stroke="{K}" stroke-width="5" stroke-linejoin="round"/></g>')
    for i, x in enumerate((20, 140, 470, 560, 690, 960)):   # bụi tre
        sw = 5 * math.sin(ts * 1.3 + i)
        o.append(''.join(f'<path d="M{x + j * 12} {H0 - 50} Q{x + j * 14 + sw} {H0 - 150} {f(x + j * 22 - 20 + sw * 2)} {H0 - 230 - (i * 17) % 40}" stroke="#6a8a3a" stroke-width="7" fill="none"/>' for j in range(4))
                 + f'<ellipse cx="{f(x + 10 + sw * 2)}" cy="{H0 - 200 - (i * 17) % 40}" rx="60" ry="44" fill="#6a9a44" stroke="{K}" stroke-width="4" opacity=".95"/>')
    o.append(f'<path d="M0 {H0 - 10} H{PW} V{H0 + 22} H0 Z" fill="#9ab060" stroke="{K}" stroke-width="4"/>')   # bờ ruộng
    o.append(f'<rect x="0" y="{H0 + 20}" width="{PW}" height="{PH - H0 - 20}" fill="#c8ac74" stroke="{K}" stroke-width="3"/>')   # ruộng khô
    o.append(f'<path d="M0 {H0 + 20} H330 L262 {PH - 40} Q130 {PH - 26} 0 {PH - 40} Z" fill="{DAT}" stroke="{K}" stroke-width="3"/>')   # nửa trái đã cày (không chạm mép dưới: mép dưới bị kéo giãn ra cả khung dọc)
    for i in range(6):
        y = H0 + 40 + i * 38
        o.append(f'<path d="M0 {y} Q{f(150 - i * 6)} {y - 14} {f(320 - i * 11)} {y}" stroke="#6e4e30" stroke-width="6" fill="none"/>')
    for i in range(34):   # gốc rạ
        x = 360 + (i * 97) % 640; y = H0 + 40 + (i * 53) % 220
        o.append(f'<path d="M{x} {y} l-6 -18 M{x + 6} {y} l2 -20 M{x + 12} {y} l8 -16" stroke="#a88a40" stroke-width="4" stroke-linecap="round"/>')
    if night: o.append(f'<rect width="{PW}" height="{PH}" fill="#101838" opacity=".45"/>')
    return ''.join(o)


# ---------------- TRÂU ----------------
def trau(ts, walk=0.0, strain=False, cui=0.0):
    """trâu quay phải, gốc chân ở (0,0); walk = tốc độ bước (0 = đứng)"""
    o = bong(260, 6)
    ph = ts * 5 * walk
    legs = ((-150, 0), (-100, math.pi), (110, math.pi), (160, 0))
    for j, (lx, p) in enumerate(legs):
        a = 16 * math.sin(ph + p) if walk else (-14 if strain and j < 2 else 0)
        col = TRAU2 if j in (1, 2) else TRAU
        o += (f'<g transform="translate({lx} -170) rotate({f(a)})"><path d="M-22 0 L-18 150 Q-18 170 0 170 Q18 170 18 150 L22 0 Z" fill="{col}" stroke="{K}" stroke-width="6"/>'
              f'<path d="M-20 150 H20" stroke="#2a2a2e" stroke-width="10"/></g>')
    by = -4 * abs(math.sin(ph)) if walk else 0
    o += f'<g transform="translate(0 {f(by)})">'
    o += (f'<path d="M-210 -260 Q-250 -200 -205 -150 Q-120 -120 0 -126 Q140 -120 205 -160 Q240 -220 200 -275 Q90 -310 -60 -300 Q-160 -296 -210 -260 Z" fill="{TRAU}" stroke="{K}" stroke-width="7"/>'
          f'<path d="M-150 -150 Q0 -136 150 -154" stroke="#6a6e74" stroke-width="6" fill="none"/><path d="M-120 -282 Q0 -300 120 -286" stroke="#6a6e74" stroke-width="5" fill="none"/>')
    tw = 14 * math.sin(ts * 3)   # đuôi
    o += f'<path d="M-212 -250 Q{f(-262 + tw)} -200 {f(-250 + tw * 1.6)} -130" stroke="{K}" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M{f(-250 + tw * 1.6)} -130 l-8 26 l16 0 Z" fill="{K}"/>'
    hy = cui * 40 + (5 * math.sin(ts * 2) if not walk else 0)
    o += f'<g transform="translate(220 {f(-250 + hy)}) rotate({f(12 + cui * 20)})">'
    o += (f'<path d="M-40 -20 Q10 -60 70 -30 Q110 0 96 46 Q80 74 40 70 Q-10 60 -40 30 Z" fill="{TRAU}" stroke="{K}" stroke-width="7"/>'
          f'<ellipse cx="84" cy="50" rx="26" ry="20" fill="#8a7a74" stroke="{K}" stroke-width="5"/><circle cx="78" cy="48" r="4" fill="{K}"/><circle cx="92" cy="54" r="4" fill="{K}"/>'
          f'<circle cx="38" cy="0" r="9" fill="#fff" stroke="{K}" stroke-width="3"/><circle cx="40" cy="2" r="5" fill="{K}"/>'
          f'<path d="M-20 -30 Q-110 -60 -100 -120 Q-80 -80 -30 -50 Z M10 -40 Q-40 -110 10 -150 Q0 -100 30 -52 Z" fill="#d8cdb4" stroke="{K}" stroke-width="5"/>'
          f'<path d="M-30 -6 q-40 -6 -50 16 q30 6 50 -4 Z" fill="{TRAU2}" stroke="{K}" stroke-width="4"/></g>')
    if strain:
        o += ''.join(f'<path d="M{f(260 + 30 * i)} {f(-300 - ((ts * 60 + i * 30) % 50))} q6 10 0 16 q-6 -6 0 -16 Z" fill="#bfe0f0" stroke="{K}" stroke-width="2"/>' for i in range(3))
        o += khoi(330, -190, ts, n=3, r=14, col='#e8eef2', sp=.9, w=40, op=.7)
    o += f'<path d="M150 -300 Q190 -330 230 -296" stroke="#8a6238" stroke-width="16" fill="none" stroke-linecap="round"/><path d="M150 -300 Q190 -330 230 -296" stroke="{K}" stroke-width="3" fill="none"/>'   # ách
    return o + '</g>'


# ---------------- CÀY ----------------
def diep(col='#3a3e44', bend=0.0, bong_=0.0, gan=False, dinh=0.0):
    """tấm diệp cong lưng tôm, gốc ở mũi lưỡi (0,0), vươn lên trái-sau"""
    b = bend * 70
    o = f'<path d="M0 0 Q-70 -10 -150 {f(-60 + b * .4)} Q-200 {f(-110 + b)} -190 {f(-170 + b * 1.4)} Q-120 {f(-120 + b)} -50 -60 Q-20 -30 0 0 Z" fill="{col}" stroke="{K}" stroke-width="6" stroke-linejoin="round"/>'
    if gan:
        o += f'<path d="M-20 -6 Q-80 -14 -140 -62" stroke="#24272c" stroke-width="16" fill="none"/><path d="M-60 -40 Q-120 -80 -170 -150" stroke="#6a6e74" stroke-width="7" fill="none"/>'
    if bong_ > 0:
        o += f'<path d="M-40 -30 Q-110 -60 -160 -130" stroke="#f4f8fc" stroke-width="{f(5 + 6 * bong_)}" fill="none" opacity="{f(.9 * bong_)}" stroke-linecap="round"/>'
    if dinh > 0:
        o += f'<path d="M-10 -4 Q-90 {f(-30 - 30 * dinh)} -170 {f(-110 - 40 * dinh)} Q-110 {f(-60 - 10 * dinh)} -30 -10 Z" fill="#7a5a38" stroke="{K}" stroke-width="5"/>'
        o += ''.join(f'<circle cx="{-30 - i * 30}" cy="{f(-14 - i * 14 - 26 * dinh)}" r="{f(8 + 10 * dinh)}" fill="#8a6440" stroke="{K}" stroke-width="3"/>' for i in range(5))
    return o


def cay(x, y, s=1.0, bend=0.0, bong_=0.0, gan=False, dinh=0.0, goc=0.0, chong=False):
    """cày nhìn ngang, quay phải: bắp cày gỗ cong ra sau-trên, trụ, lưỡi gang nhọn, diệp chéo"""
    o = f'<g transform="translate({f(x)} {f(y)}) scale({s}) rotate({f(goc)})">'
    o += f'<path d="M-40 -150 Q-160 -260 -330 -300" stroke="{K}" stroke-width="28" fill="none" stroke-linecap="round"/><path d="M-40 -150 Q-160 -260 -330 -300" stroke="{GO}" stroke-width="16" fill="none" stroke-linecap="round"/>'   # bắp cày (tay cầm)
    o += f'<path d="M-330 -300 l-40 -30" stroke="{K}" stroke-width="22" stroke-linecap="round"/><path d="M-330 -300 l-40 -30" stroke="{GO}" stroke-width="12" stroke-linecap="round"/>'
    o += f'<path d="M-40 -150 Q120 -230 330 -210" stroke="{K}" stroke-width="24" fill="none" stroke-linecap="round"/><path d="M-40 -150 Q120 -230 330 -210" stroke="{GO2}" stroke-width="13" fill="none" stroke-linecap="round"/>'   # bắp/thân nối trâu
    o += f'<path d="M-40 -170 V-20" stroke="{K}" stroke-width="26"/><path d="M-40 -170 V-20" stroke="{GO}" stroke-width="15"/>'   # trụ
    o += f'<path d="M-30 -152 l26 -6 l-4 30 l-26 4 Z" fill="#c8a060" stroke="{K}" stroke-width="4"/>'   # nêm
    o += f'<g transform="translate(60 -6)">' + diep(bend=bend, bong_=bong_, gan=gan, dinh=dinh) + '</g>'
    o += f'<path d="M-60 -10 L120 -2 L-50 18 Z" fill="{SAT}" stroke="{K}" stroke-width="6" stroke-linejoin="round"/>'   # lưỡi
    if chong: o += f'<path d="M-36 -110 L-110 -120" stroke="{K}" stroke-width="14"/><path d="M-36 -110 L-110 -120" stroke="#6a6e74" stroke-width="7"/>'
    return o + '</g>'


def _dat_nen(ts, v, sau=False):
    """dải đất dưới trâu: bên phải gốc rạ trôi trái, bên trái luống đã lật"""
    o = f'<path d="M-640 0 H520 V60 H-640 Z" fill="#c8ac74" stroke="{K}" stroke-width="4"/>'
    o += f'<path d="M-640 -4 H-330 L-300 60 H-640 Z" fill="{DAT}" stroke="{K}" stroke-width="4"/>'
    for i in range(12):
        x = 520 - ((ts * 80 * v + i * 90) % 860)
        o += f'<path d="M{f(x)} 28 l-6 -18 M{f(x + 6)} 28 l2 -20 M{f(x + 12)} 28 l8 -16" stroke="#a88a40" stroke-width="4" stroke-linecap="round"/>'
    for i in range(5):
        x = -330 - ((ts * 80 * v + i * 70) % 320)
        o += f'<path d="M{f(x)} 20 q30 -26 60 0" fill="#6e4e30" stroke="{K}" stroke-width="4"/>'
    return o


def _cuon(x, y, ts, n=4, v=1.0):
    """lát đất cuộn lên từ đầu diệp rồi lật úp xuống trái"""
    o = ''
    for i in range(n):
        q = (ts * .9 * v + i / n) % 1
        a = q * math.pi
        cx = x - 80 * q - 60 * math.sin(a) * .2; cy = y - 160 * math.sin(a) * .8 + 40 * q
        o += f'<g transform="translate({f(cx)} {f(cy)}) rotate({f(-180 * q)})"><path d="M-30 -12 Q0 -26 30 -12 L26 12 Q0 20 -26 12 Z" fill="{DATL}" stroke="{K}" stroke-width="4"/><path d="M-20 -14 l-4 -12 M0 -18 l2 -14 M18 -14 l6 -12" stroke="#7a9a3a" stroke-width="4"/></g>'
    return o


def _trau_cay(ts, mode):
    v = {'tot': 1.0, 'dau': 1.0, 'cong': 1.0, 'dinh': .45, 'sau': 0.0}[mode]
    if mode == 'cong' and ts > 1.4: v = 0.0
    if mode == 'sau' and ts < 1.0: v = .4
    o = _dat_nen(ts, v)
    bend = ez((ts - 1.2) / .4) if mode == 'cong' else 0.0
    dinh = min(1.0, ts / 2.2) if mode == 'dinh' else 0.0
    ycay, goc = (0, 0)
    if mode == 'sau': ycay, goc = 46, 6
    o += cay(-330, 10 + ycay, .9, bend=bend, dinh=dinh, goc=goc)
    o += f'<path d="M-30 -190 Q120 -240 390 -270" stroke="#c8a060" stroke-width="6" fill="none"/>'   # dây thừng
    if mode in ('tot', 'dau'): o += _cuon(-290, -40, ts, v=v)
    if mode == 'dinh':
        o += f'<path d="M-200 20 Q-160 {f(-40 - 40 * dinh)} -60 20 Z" fill="#7a5a38" stroke="{K}" stroke-width="5"/>'   # đất bị ủn thành đống trước diệp
    if mode == 'cong' and bend > .5:
        o += f'<path d="M-150 20 Q-140 -40 -80 -50 Q-30 -40 -40 20 Z" fill="#9a7048" stroke="{K}" stroke-width="5"/><path d="M-120 -20 l20 -10 M-90 -30 l10 6" stroke="{K}" stroke-width="4"/>'   # cục đất sét rắn
        o += f'<path d="M-300 -230 l20 -20 M-290 -200 l26 -6" stroke="#fff" stroke-width="6" opacity="{f(1 - ez((ts - 1.5) / .6))}"/>'
    if mode == 'sau':
        o += f'<path d="M-450 40 H-180" stroke="#2e7a3a" stroke-width="0"/>'
    o += f'<g transform="translate(400 0)">' + trau(ts, walk=v, strain=mode == 'sau' or mode == 'dinh', cui=.4 if mode == 'sau' else 0) + '</g>'
    return o


def _cay_moi(ts):
    o = bong(360, 6) + f'<path d="M-420 0 H420" stroke="#6e4e30" stroke-width="10"/>'
    o += cay(40, -10, 1.15)
    lo = .5 + .5 * math.sin(ts * 3)
    o += f'<circle cx="-40" cy="-130" r="{f(26 * lo)}" fill="#fff6c8" opacity="{f(.5 * lo)}"/>'
    return o


def _diep_go(ts):
    o = bong(320, 6) + f'<path d="M-300 0 Q-260 -200 0 -240 Q260 -200 300 0 Z" fill="#b87a4a" stroke="{K}" stroke-width="7"/>'   # ụ đất sét lưng tôm
    o += f'<path d="M-200 -120 Q0 -200 200 -120" stroke="#9a5e34" stroke-width="5" fill="none"/>'
    g = .7 + .3 * math.sin(ts * 9)
    o += f'<path d="M-230 -150 Q-200 -250 0 -276 Q200 -250 230 -150 L210 -134 Q190 -230 0 -252 Q-190 -230 -210 -134 Z" fill="#ff6a1a" stroke="{K}" stroke-width="6"/>'
    o += f'<path d="M-150 -220 Q0 -262 150 -220" stroke="#ffe04a" stroke-width="8" fill="none" opacity="{f(g)}"/>'
    p = ts * 2.4 % 1; l = abs(math.sin(p * math.pi)); hx = 120 * math.sin(ts * .8)
    o += f'<path d="M{f(hx)} {f(-300 - 180 * l)} L{f(hx + 220)} {f(-420 - 180 * l)}" stroke="{K}" stroke-width="18" stroke-linecap="round"/><path d="M{f(hx)} {f(-300 - 180 * l)} L{f(hx + 220)} {f(-420 - 180 * l)}" stroke="#b89a5a" stroke-width="9"/>'
    o += f'<rect x="{f(hx - 36)}" y="{f(-322 - 180 * l)}" width="72" height="46" rx="8" fill="{SAT2}" stroke="{K}" stroke-width="6"/>'
    if l < .2:
        for i in range(10):
            a = i * .6 + ts * 3; r = 40 + (i * 37 + int(ts * 40)) % 90
            o += f'<path d="M{f(hx + r * math.cos(a))} {f(-280 - abs(r * math.sin(a)))} l{f(12 * math.cos(a))} {f(-12 * abs(math.sin(a)))}" stroke="#ffd84a" stroke-width="5" stroke-linecap="round"/>'
    return o


def _can(ts, **kw):
    """cận tấm diệp gắn sau lưỡi, nhìn ngang"""
    o = bong(300, 6) + f'<path d="M-380 0 H380" stroke="#6e4e30" stroke-width="10"/>'
    o += f'<g transform="translate(60 -40) scale(1.9)">' + diep(**kw) + '</g>'
    o += f'<g transform="translate(40 -40) scale(1.9)"><path d="M-60 -10 L120 -2 L-50 18 Z" fill="{SAT}" stroke="{K}" stroke-width="4" stroke-linejoin="round"/></g>'
    return o


def _diep_cong(ts):
    b = ez((ts - .3) / .8)
    o = _can(ts, bend=b)
    o += f'<path d="M-260 0 Q-250 -90 -160 -110 Q-80 -100 -90 0 Z" fill="#9a7048" stroke="{K}" stroke-width="6"/>'
    if .2 < b < .9: o += f'<path d="M-200 -260 l30 -30 M-150 -280 l10 -40 M-240 -220 l-30 -10" stroke="#fff" stroke-width="7"/>'
    return o


def _diep_gan(ts):
    o = _can(ts, gan=True)
    q = ez((ts - .4) / .6)
    o += f'<path d="M-20 -60 L{f(-20 - 260 * q)} {f(-60 - 120 * q)}" stroke="{K}" stroke-width="24" stroke-linecap="round"/><path d="M-20 -60 L{f(-20 - 260 * q)} {f(-60 - 120 * q)}" stroke="#6a6e74" stroke-width="12" stroke-linecap="round"/>'   # thanh chống (cái nạng)
    o += f'<path d="M-290 -170 V-420" stroke="{K}" stroke-width="40"/><path d="M-290 -170 V-420" stroke="{GO}" stroke-width="26"/>'   # trụ cày
    if q >= 1:
        for i, (x, y) in enumerate(((-30, -64), (-270, -176), (-150, -100))):
            lo = max(0, math.sin(ts * 4 - i * 1.2))
            o += f'<circle cx="{x}" cy="{y}" r="10" fill="#2a2a2e"/><circle cx="{x}" cy="{y}" r="{f(26 * lo)}" fill="#fff6c8" opacity="{f(.8 * lo)}"/>'
    return o


def _dat_dinh(ts):
    d = min(1.0, ts / 2.4)
    o = _can(ts, dinh=d)
    o += f'<path d="M100 0 Q160 {f(-60 - 90 * d)} 300 0 Z" fill="#7a5a38" stroke="{K}" stroke-width="6"/>'   # đất bị ủn đi
    o += ''.join(f'<path d="M{f(120 + i * 40)} {f(-20 - 30 * d)} l14 -10" stroke="{K}" stroke-width="4"/>' for i in range(4))
    return o


def _mai_cat(ts, xong=False):
    o = bong(360, 6) + f'<path d="M-380 0 L-360 -90 H360 L380 0 Z" fill="#8a8a86" stroke="{K}" stroke-width="7"/>'   # phiến đá
    o += f'<path d="M-280 -96 Q0 -150 280 -96 Q0 -180 -280 -96 Z" fill="#3a3e44" stroke="{K}" stroke-width="6"/>'   # tấm diệp nằm
    q = 1.0 if xong else ez(ts / 3.0)
    o += f'<path d="M{f(-220 * q)} -112 Q0 {f(-150 + 10 * (1 - q))} {f(220 * q)} -112" stroke="#e8f0f8" stroke-width="{f(4 + 12 * q)}" fill="none" opacity="{f(.3 + .6 * q)}" stroke-linecap="round"/>'
    o += ''.join(f'<circle cx="{-240 + (i * 61) % 480}" cy="{-104 - (i * 13) % 30}" r="4" fill="#d8c890" opacity="{f(1 - q * .8)}"/>' for i in range(18))   # cát
    if not xong:
        dx = 140 * math.sin(ts * 5)
        o += f'<g transform="translate({f(dx)} -150)"><rect x="-70" y="-50" width="140" height="56" rx="12" fill="#b84a32" stroke="{K}" stroke-width="6"/><path d="M-50 -30 h100" stroke="#8a3424" stroke-width="5"/></g>'   # viên gạch mài
        o += f'<path d="M-330 -100 q-30 -40 -10 -80" stroke="#9ad0e8" stroke-width="10" fill="none" opacity=".8"/>'
    else:
        p = (ts * .5) % 1
        o += f'<path d="M{f(-120 + 220 * p)} {f(-150 + 30 * p)} q-12 20 0 28 q12 -8 0 -28 Z" fill="#9ad0e8" stroke="{K}" stroke-width="3"/>'
        g = .5 + .5 * math.sin(ts * 4)
        o += f'<path d="M-60 -170 l14 -30 l14 30 l30 14 l-30 14 l-14 30 l-14 -30 l-30 -14 Z" fill="#fffbe0" opacity="{f(g)}"/>'
    return o


def _nem(ts):
    o = bong(300, 6) + f'<path d="M-380 0 H380" stroke="#6e4e30" stroke-width="8"/>'
    q = ez((ts - .6) / .8)
    o += f'<path d="M-360 {f(20 + 50 * (1 - q))} H360" stroke="#a83a2a" stroke-width="6" stroke-dasharray="20 12" opacity="{f(1 - q)}"/>'
    o += f'<path d="M-360 26 H360" stroke="#2e7a3a" stroke-width="6" stroke-dasharray="20 12" opacity="{f(q)}"/>'
    o += cay(-20, 30 + 40 * (1 - q), 1.3, goc=6 * (1 - q))
    o += f'<g transform="translate({f(-40 - 60 * q)} {f(-190 - 20 * q)})"><path d="M0 0 l40 -8 l-6 44 l-38 6 Z" fill="#c8a060" stroke="{K}" stroke-width="5"/></g>'
    p = ts * 2.6 % 1; l = abs(math.sin(p * math.pi))
    if ts < 1.4:
        o += f'<rect x="{f(40 - 10 * l)}" y="{f(-260 - 70 * l)}" width="60" height="40" rx="8" fill="{SAT2}" stroke="{K}" stroke-width="5"/><path d="M{f(70 - 10 * l)} {f(-260 - 70 * l)} l120 -120" stroke="#b89a5a" stroke-width="12" stroke-linecap="round"/>'
    return o


def _so_luong(ts):
    o = ''
    for side, x0 in ((0, -400), (1, 20)):
        o += f'<rect x="{x0}" y="-300" width="380" height="300" rx="10" fill="#c8ac74" stroke="{K}" stroke-width="7"/>'
        o += f'<rect x="{x0}" y="-300" width="380" height="60" fill="#9ab060" stroke="{K}" stroke-width="5"/>'
        if side == 0:
            o += f'<path d="M{x0 + 120} -240 L{x0 + 190} -190 L{x0 + 260} -240 Z" fill="#8a6440" stroke="{K}" stroke-width="5"/>'   # rạch nông chữ V
            o += ''.join(f'<path d="M{x0 + 30 + i * 60} -250 l-4 -26 M{x0 + 40 + i * 60} -250 l6 -24" stroke="#5a8a2a" stroke-width="5"/>' for i in range(6))
        else:
            q = ez((ts - .4) / 1.2)
            for i in range(3):
                xx = x0 + 70 + i * 120
                o += f'<g transform="translate({xx} -150) rotate({f(-150 * q)})"><path d="M-50 -60 H50 V60 H-50 Z" fill="{DAT}" stroke="{K}" stroke-width="5"/>' + ''.join(f'<path d="M{-40 + j * 20} -60 l-4 -22" stroke="#5a8a2a" stroke-width="5"/>' for j in range(5)) + '</g>'
        o += f'<text x="{x0 + 190}" y="-320" text-anchor="middle" font-family="Fira Sans" font-weight="900" font-size="44" fill="{"#a83a2a" if side == 0 else "#2e7a3a"}" stroke="#fff" stroke-width="8" paint-order="stroke">{"CÀY CŨ" if side == 0 else "CÀY MỚI"}</text>'
    return o


def _cuoc_ba(ts):
    d = ez((ts - .3) / .3)
    o = bong(300, 6) + f'<path d="M-340 0 Q-200 -150 0 -160 Q200 -150 340 0 Z" fill="#9a7048" stroke="{K}" stroke-width="7"/>'
    lift = ez((ts - 1.0) / .7) * 160
    o += f'<g transform="translate(40 {f(-150 - 170 * (1 - d) - lift)}) rotate({f(-60 + 20 * ez((ts - 1.0) / .7))})">'
    for i in range(3): o += f'<path d="M{-40 + i * 40} -10 L{-36 + i * 40} 110" stroke="{K}" stroke-width="20" stroke-linecap="round"/><path d="M{-40 + i * 40} -10 L{-36 + i * 40} 110" stroke="#9aa0a8" stroke-width="10" stroke-linecap="round"/>'
    o += f'<rect x="-66" y="-36" width="132" height="34" rx="8" fill="{SAT2}" stroke="{K}" stroke-width="6"/><path d="M0 -30 L0 -390" stroke="{K}" stroke-width="26" stroke-linecap="round"/><path d="M0 -30 L0 -390" stroke="#b89a5a" stroke-width="14"/>'
    if lift > 10: o += f'<path d="M-90 60 Q-80 140 0 150 Q90 140 90 60 Q0 30 -90 60 Z" fill="#7a5a38" stroke="{K}" stroke-width="6"/>'
    return o + '</g>'


def _bua_rang(ts):
    o = _dat_nen(ts, .8)
    o += f'<g transform="translate(-120 -30)"><rect x="-260" y="-40" width="520" height="40" rx="8" fill="{GO}" stroke="{K}" stroke-width="7"/>'
    o += ''.join(f'<path d="M{-230 + i * 58} 0 l-10 50" stroke="{K}" stroke-width="14" stroke-linecap="round"/><path d="M{-230 + i * 58} 0 l-10 50" stroke="#9aa0a8" stroke-width="7" stroke-linecap="round"/>' for i in range(9))
    o += f'<path d="M260 -20 L520 -180" stroke="#c8a060" stroke-width="7"/></g>'
    for i in range(8):
        q = (ts * 1.2 + i / 8) % 1
        o += f'<circle cx="{f(-380 - 200 * q + (i * 31) % 60)}" cy="{f(30 - 40 * math.sin(q * math.pi))}" r="{f(14 * (1 - q) + 4)}" fill="{DATL}" stroke="{K}" stroke-width="3"/>'
    return o


def _banh(cx, cy, r, n, rot, w=12, op=1.0):
    o = f'<g transform="translate({cx} {cy}) rotate({f(rot)})" opacity="{f(op)}"><circle r="{r}" fill="none" stroke="#1e1a16" stroke-width="{w}"/>'
    o += ''.join(f'<path d="M{f(r * math.cos(a))} {f(r * math.sin(a))} L{f((r + 26) * math.cos(a))} {f((r + 26) * math.sin(a))}" stroke="#1e1a16" stroke-width="{w + 4}" stroke-linecap="round"/>' for a in [2 * math.pi * i / n for i in range(n)])
    o += f'<path d="M{-r} 0 H{r} M0 {-r} V{r}" stroke="#1e1a16" stroke-width="{w - 2}"/><circle r="12" fill="#1e1a16"/></g>'
    return o


def _ve_rang(ts):
    o = f'<rect x="-380" y="-560" width="760" height="540" rx="10" fill="#d8bc78" stroke="{K}" stroke-width="8"/>'
    o += ''.join(f'<path d="M{x} -556 V-24" stroke="#b89a58" stroke-width="4"/>' for x in range(-360, 380, 40))
    q = ez(ts / 1.2); rot = max(0.0, ts - 1.3) * 40
    o += _banh(-110, -300, 130, 16, rot, op=q)
    o += _banh(150, -260, 66, 8, -rot * 2 + 22, op=ez((ts - .4) / 1.0))
    o += f'<g opacity="{f(ez((ts - .8) / .6))}"><path d="M-110 -300 L{f(-110 + 150 * math.cos(math.radians(rot)))} {f(-300 + 150 * math.sin(math.radians(rot)))}" stroke="#1e1a16" stroke-width="12" stroke-linecap="round"/>'
    o += f'<path d="M150 -260 V-110 M90 -110 H210 L190 -60 H110 Z" stroke="#1e1a16" stroke-width="10" fill="none"/></g>'   # trục xuống cối
    return o


def ve(k, ts):
    if k == 'trau': return trau(ts)
    if k == 'trau_cay': return _trau_cay(ts, 'tot')
    if k == 'trau_cong': return _trau_cay(ts, 'cong')
    if k == 'trau_dinh': return _trau_cay(ts, 'dinh')
    if k == 'trau_sau': return _trau_cay(ts, 'sau')
    if k == 'cay_moi': return _cay_moi(ts)
    if k == 'diep_go': return _diep_go(ts)
    if k == 'diep_cong': return _diep_cong(ts)
    if k == 'diep_gan': return _diep_gan(ts)
    if k == 'dat_dinh': return _dat_dinh(ts)
    if k == 'mai_cat': return _mai_cat(ts)
    if k == 'diep_bong': return _mai_cat(ts, True)
    if k == 'nem_cay': return _nem(ts)
    if k == 'so_luong': return _so_luong(ts)
    if k == 'cuoc_ba': return _cuoc_ba(ts)
    if k == 'bua_rang': return _bua_rang(ts)
    if k == 've_rang': return _ve_rang(ts)
    return None
