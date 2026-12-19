"""LIÊN THIÊN – lò rèn, xưởng cơ khí đầu tiên (19/12/2026, Vợ nhặt tập 15 «Xưởng cơ khí đầu tiên»). Gọi từ lt_vv.icon sau icon_nhom: ve(k, ts) trả SVG quanh gốc (0,0)=chân vật.
  NỀN (vv_chibi.bg gọi nen(base, ts, night)): 'lo_nguoi' (lò rèn bác Thọ làng bên, nguội: tro xám, đe bụi, bễ rách, mạng nhện, chồng rổ đan dở)
       'xuong' / 'xuong_dem' (lán tre bãi bồi cạnh bến – Series Bible mục 4: sông sau lưng, lò đất sét đỏ lửa, bễ ống, đe trên gốc gỗ, giá kìm búa)
  ICON: be_hong (bễ ống cắt dọc: nút gỗ quấn giẻ rách, gió xì ra mép) | be_tot (nút bó lông gà, gió phụt vào lò, tro bay) | long_ga (bó lông gà)
        ham_than (hầm đốt than cắt ngang: củi dựng, phủ rơm + đất, lỗ thở khói xanh) | ham_tro (bới hố: toàn tro xám) | than_hoa (đống than đen nhánh lấp lánh)
        de_bua (đe + lưỡi cuốc nung đỏ + búa nhỏ/búa tạ nện xen kẽ, tia lửa) | toi_nuoc (nhúng cả lưỡi vào chậu nước, hơi xèo) | ram_mau (chỉ nhúng mép, màu vàng rơm loang dần)
        cuoc_vo (lưỡi cuốc chặt gốc tre, mẻ một miếng văng) | cuoc_moi (lưỡi mới ngập gốc tre, lóe sáng) | dai_sat (cần cối gác trục sắt + đai sắt, nhấp đều)
        sat_vun (đống sắt vụn: liềm gãy, đinh rỉ, lưỡi cuốc) | luoi_cay (lưỡi cày cũ mòn vẹt) | ve_cay (phên nứa vẽ than: cày có diệp cong, mũi tên đất lật)
Cỡ: cảnh s 1.0–1.3, y 700–740 (y ≤ 720 thì phụ đề không đè)."""
import math
from icon_bep import K, f, ez, bong, lua, khoi

PW, PH, H0 = 1012, 768, 470
SAT, SAT2, DO_ = '#7a7e84', '#5a5e64', '#ff7a2a'


# ---------------- NỀN ----------------
def _mai(x0, x1, y, ts):
    o = (f'<path d="M{x0 - 40} {y + 70} L{x0 + 30} {y - 20} L{x1 - 30} {y - 20} L{x1 + 40} {y + 70} Z" fill="#c9a25a" stroke="{K}" stroke-width="6" stroke-linejoin="round"/>')
    o += ''.join(f'<path d="M{x0 - 30 + i * 34} {y + 66} l{6 + (i % 3) * 3} 22" stroke="#8a6a30" stroke-width="4" stroke-linecap="round"/>' for i in range(int((x1 - x0 + 60) / 34)))
    o += f'<path d="M{x0} {y + 20} H{x1}" stroke="#a88440" stroke-width="5"/>'
    return o


def _lo(x, y, hot, ts, moi=False):
    """lò đất sét: khối đất + lòng lò + chụp khói"""
    o = (f'<path d="M{x - 120} {y + 40} L{x - 110} {y - 120} Q{x} {y - 140} {x + 110} {y - 120} L{x + 120} {y + 40} Z" fill="#a8603a" stroke="{K}" stroke-width="6"/>'
         f'<path d="M{x - 90} {y - 60} h60 M{x + 20} {y - 20} h70 M{x - 70} {y + 10} h50" stroke="#8a4a2a" stroke-width="4"/>'
         f'<ellipse cx="{x}" cy="{y - 124}" rx="86" ry="20" fill="{"#3a2a22" if hot else "#9a9690"}" stroke="{K}" stroke-width="5"/>'
         f'<path d="M{x - 60} {y - 150} L{x - 30} {y - 330} L{x + 30} {y - 330} L{x + 60} {y - 150}" fill="#8a5030" stroke="{K}" stroke-width="6" opacity=".95"/>')
    if hot:
        g = .55 + .25 * math.sin(ts * 9) + .1 * math.sin(ts * 23)
        o += (f'<ellipse cx="{x}" cy="{y - 128}" rx="70" ry="14" fill="#ff5a1a"/><ellipse cx="{x}" cy="{y - 130}" rx="44" ry="8" fill="#ffd84a" opacity="{g:.2f}"/>'
              + lua(x - 10, y - 132, .75, ts) + lua(x + 30, y - 130, .5, ts, 2)
              + ''.join(f'<circle cx="{f(x + 50 * math.sin(i * 2.1 + ts * 3))}" cy="{f(y - 160 - ((ts * 120 + i * 47) % 140))}" r="3" fill="#ffd84a" opacity="{1 - ((ts * 120 + i * 47) % 140) / 140:.2f}"/>' for i in range(7)))
    elif moi:
        o = o.replace('#a8603a', '#b8784a').replace('fill="#9a9690"', 'fill="#5a4030"')
    else:
        o += ''.join(f'<circle cx="{x - 50 + i * 20}" cy="{y - 126 + (i % 2) * 4}" r="7" fill="#c8c4bc"/>' for i in range(6))
    return o


def _be_nen(x, y, ts, chay, rach=False):
    """bễ ống đứng: 2 ống gỗ + cán nút nhấp xen kẽ"""
    o = ''
    for j in range(2):
        dy = (30 * math.sin(ts * 5 + j * math.pi)) if chay else 0
        xx = x + j * 56
        o += (f'<path d="M{xx} {f(y - 250 + dy)} V{f(y - 330 + dy)} M{xx - 20} {f(y - 330 + dy)} h40" stroke="{K}" stroke-width="9" stroke-linecap="round"/>'
              f'<rect x="{xx - 24}" y="{y - 250}" width="48" height="250" rx="10" fill="#8a6038" stroke="{K}" stroke-width="6"/>'
              f'<path d="M{xx - 24} {y - 200} h48 M{xx - 24} {y - 60} h48" stroke="#5a3a20" stroke-width="7"/>')
        if rach: o += f'<path d="M{xx - 22} {y - 236} l18 30 l-6 -34 l14 20" fill="#d8ccb0" stroke="{K}" stroke-width="3"/>'
    o += f'<path d="M{x + 28} {y - 20} H{x - 90}" stroke="#5a3a20" stroke-width="16"/>'
    return o


def _de(x, y, bui=False):
    return (f'<path d="M{x - 50} {y} L{x - 44} {y - 90} H{x + 44} L{x + 50} {y} Z" fill="#8a6a42" stroke="{K}" stroke-width="6"/>'
            f'<ellipse cx="{x}" cy="{y - 90}" rx="44" ry="10" fill="#b89a6a" stroke="{K}" stroke-width="4"/>'
            f'<path d="M{x - 90} {y - 140} H{x + 50} Q{x + 120} {y - 140} {x + 130} {y - 128} Q{x + 80} {y - 118} {x + 40} {y - 116} L{x + 30} {y - 96} H{x - 30} L{x - 40} {y - 116} Q{x - 80} {y - 120} {x - 90} {y - 124} Z" fill="{"#8a8a88" if bui else "#4a4e56"}" stroke="{K}" stroke-width="6"/>'
            + (f'<path d="M{x - 70} {y - 136} h40 M{x + 10} {y - 134} h50" stroke="#b8b4aa" stroke-width="5"/>' if bui else f'<path d="M{x - 80} {y - 134} H{x + 60}" stroke="#8a929c" stroke-width="4"/>'))


def _gia(x, y):
    o = f'<path d="M{x} {y} V{y - 200} M{x + 160} {y} V{y - 200} M{x - 10} {y - 180} H{x + 170} M{x - 10} {y - 100} H{x + 170}" stroke="#9a8040" stroke-width="10" stroke-linecap="round"/>'
    for i in range(4):
        xx = x + 22 + i * 38
        o += (f'<path d="M{xx} {y - 180} V{y - 120}" stroke="{K}" stroke-width="6"/>'
              + (f'<rect x="{xx - 14}" y="{y - 128}" width="28" height="18" rx="4" fill="{SAT2}" stroke="{K}" stroke-width="3"/>' if i % 2 else f'<path d="M{xx - 8} {y - 120} l8 22 l8 -22" stroke="{SAT2}" stroke-width="6" fill="none"/>'))
    return o


def nen(base, ts, night):
    o = []
    if base in ('xuong', 'xuong_moi'):
        o.append(f'<path d="M0 {H0 - 110} H{PW} V{H0 - 30} H0 Z" fill="#7ab0c8" stroke="{K}" stroke-width="3"/>')
        for i in range(6):
            x = (i * 190 + ts * 22) % (PW + 120) - 60
            o.append(f'<path d="M{f(x)} {H0 - 80 + (i % 3) * 12} q16 -6 32 0 q16 6 32 0" stroke="#d8ecf4" stroke-width="3.5" fill="none" opacity=".8"/>')
        o.append(f'<g transform="translate(880 {H0 - 70})"><path d="M-80 0 Q0 26 80 0 L66 -14 H-66 Z" fill="#7a5a32" stroke="{K}" stroke-width="5"/></g>')   # thuyền nan buộc bến
        o.append(f'<rect x="0" y="{H0 - 32}" width="{PW}" height="{PH - H0 + 32}" fill="#c8a878" stroke="{K}" stroke-width="3"/>')
    else:   # lò nguội: vách nứa sau lưng
        o.append(f'<rect x="0" y="{H0 - 300}" width="{PW}" height="300" fill="#c8a868" stroke="{K}" stroke-width="5"/>')
        o.append(''.join(f'<path d="M{x} {H0 - 300} V{H0}" stroke="#a88848" stroke-width="4"/>' for x in range(20, PW, 34)))
        o.append(''.join(f'<path d="M0 {y} H{PW}" stroke="#b09050" stroke-width="3"/>' for y in range(H0 - 280, H0, 40)))
        o.append(f'<path d="M620 {H0 - 230} l60 40 M600 {H0 - 160} l80 -20" stroke="#8a6a30" stroke-width="4"/>')   # vách thủng
        o.append(f'<rect x="0" y="{H0}" width="{PW}" height="{PH - H0}" fill="#b8a080" stroke="{K}" stroke-width="3"/>')
    for x in (60, 500, 950):
        o.append(f'<path d="M{x} {H0 + 30} V150" stroke="{K}" stroke-width="22"/><path d="M{x} {H0 + 30} V150" stroke="#b8a050" stroke-width="14"/>')
    o.append(_mai(30, 980, 110, ts))
    hot = base == 'xuong'; cu = base == 'lo_nguoi'   # xuong_moi: lán mới dựng, lò đất mới đắp chưa nhóm lửa (ngày 26)
    o.append(_lo(200, H0 + 10, hot, ts, moi=base == 'xuong_moi'))
    o.append(_be_nen(340, H0 + 20, ts, False, rach=cu))
    o.append(_gia(600, H0 - 20))
    o.append(_de(800, H0 + 30, bui=cu))
    if cu:
        o.append(''.join(f'<ellipse cx="{900}" cy="{H0 + 20 - i * 22}" rx="56" ry="14" fill="#c8a060" stroke="{K}" stroke-width="4"/>' for i in range(4)))   # chồng rổ đan dở
        o.append(f'<path d="M30 160 q40 30 90 10 M30 160 l60 60 M90 170 l-30 40" stroke="#e8e4dc" stroke-width="2.5" fill="none" opacity=".8"/>')   # mạng nhện
    elif hot:
        o.append(khoi(200, H0 - 330, ts, n=6, r=26, col='#9a948c', sp=.3, w=60, op=.55))
        q = .35 + .1 * math.sin(ts * 8)
        o.append(f'<defs><radialGradient id="qd_lo"><stop offset="0" stop-color="#ffb04a" stop-opacity="{q:.2f}"/><stop offset="1" stop-color="#ff8a2a" stop-opacity="0"/></radialGradient></defs>'
                 f'<circle cx="200" cy="{H0 - 110}" r="{"360" if night else "220"}" fill="url(#qd_lo)"/>')
    return ''.join(o)


# ---------------- ICON ----------------
def _be(ts, tot):
    """bễ ống cắt dọc phóng to: một ống, nút gỗ lên xuống; giẻ rách (gió xì mép) hoặc lông gà (gió phụt vào lò)"""
    dy = 70 * math.sin(ts * 4)
    o = bong(220, 6) + (f'<rect x="-90" y="-470" width="180" height="470" rx="16" fill="#8a6038" stroke="{K}" stroke-width="8"/>'
                        f'<rect x="-66" y="-450" width="132" height="430" fill="#3a2a1c" stroke="{K}" stroke-width="5"/>'
                        f'<path d="M-66 -40 H-200 V-10 H-66" fill="#5a3a20" stroke="{K}" stroke-width="6"/>')
    ny = -300 + dy
    o += f'<path d="M0 {f(ny)} V{f(ny - 260)} M-40 {f(ny - 260)} h80" stroke="{K}" stroke-width="14" stroke-linecap="round"/><path d="M0 {f(ny)} V{f(ny - 250)}" stroke="#a0703e" stroke-width="7"/>'
    o += f'<rect x="-56" y="{f(ny - 10)}" width="112" height="40" rx="8" fill="#a0703e" stroke="{K}" stroke-width="5"/>'
    if tot:
        o += ''.join(f'<path d="M{-62 + i * 13} {f(ny + 30)} q{4 - i % 3 * 3} -24 {-4 + i % 2 * 8} -44" stroke="{["#f4ecd6", "#c8a060", "#8a5a3a"][i % 3]}" stroke-width="9" fill="none" stroke-linecap="round"/>' for i in range(10))
        if dy > 0:
            for i in range(5):
                q = (ts * 2.4 + i * .2) % 1
                o += f'<path d="M{f(-200 - q * 120)} {f(-26 + 6 * math.sin(i * 3))} h-40" stroke="#e8f4f8" stroke-width="7" stroke-linecap="round" opacity="{1 - q:.2f}"/>'
            o += ''.join(f'<circle cx="{f(-260 - ((ts * 140 + i * 37) % 120))}" cy="{f(-60 - ((ts * 90 + i * 53) % 160))}" r="7" fill="#a8a49c" opacity=".7"/>' for i in range(6))
    else:
        o += ''.join(f'<path d="M{-58 + i * 22} {f(ny + 30)} l{(i % 2) * 10 - 5} 26" stroke="#d8ccb0" stroke-width="8" stroke-linecap="round"/>' for i in range(6))
        for i in range(4):
            q = (ts * 2 + i * .25) % 1; sx = -1 if i % 2 else 1
            o += f'<path d="M{sx * (62 + q * 60)} {f(ny + 10 - q * 30)} q{sx * 14} -10 {sx * 30} -4" stroke="#e8f4f8" stroke-width="6" fill="none" opacity="{1 - q:.2f}"/>'
        o += f'<path d="M-200 -26 h-30" stroke="#e8f4f8" stroke-width="4" opacity=".3"/>'
    return o


def _long(ts):
    o = bong(140, 6)
    for i in range(9):
        a = -40 + i * 10 + 3 * math.sin(ts * 3 + i)
        c = ['#f4ecd6', '#c86a2a', '#2a2a2a', '#d8a050'][i % 4]
        o += (f'<g transform="translate(0 -40) rotate({f(a)})"><path d="M0 0 Q-34 -150 0 -280 Q34 -150 0 0 Z" fill="{c}" stroke="{K}" stroke-width="4"/>'
              f'<path d="M0 0 V-270" stroke="{K}" stroke-width="3" opacity=".6"/></g>')
    return o + f'<rect x="-30" y="-70" width="60" height="40" rx="10" fill="#b8a050" stroke="{K}" stroke-width="5"/>'


def _ham(ts, tro=False):
    o = (f'<path d="M-420 0 H420 V-120 H-420 Z" fill="#8a6a42" stroke="{K}" stroke-width="5"/>'
         f'<path d="M-300 -120 Q0 -360 300 -120 Z" fill="#a88454" stroke="{K}" stroke-width="7"/>')
    if not tro:
        o += f'<path d="M-260 -120 Q0 -300 260 -120 Z" fill="#d8b868" stroke="{K}" stroke-width="4"/>'   # lớp rơm
        for i in range(9):
            x = -200 + i * 50; g = .5 + .5 * math.sin(ts * 5 + i)
            o += (f'<rect x="{x - 14}" y="{-120 - 150 + abs(x) * .35}" width="28" height="{150 - abs(x) * .35}" rx="10" fill="#6a4020" stroke="{K}" stroke-width="4"/>'
                  f'<rect x="{x - 8}" y="{-112 - 120 + abs(x) * .35}" width="16" height="{f(60 * g)}" rx="6" fill="#ff7a2a" opacity=".8"/>')
        for x in (-140, 0, 140):
            o += f'<circle cx="{x}" cy="{f(-120 - 220 + abs(x) * .7)}" r="12" fill="{K}"/>' + khoi(x, -120 - 220 + abs(x) * .7, ts, n=4, r=18, col='#9ab0b8', sp=.35, w=30, op=.7)
    else:
        o += f'<path d="M-300 -120 Q0 -200 300 -120 Z" fill="#b8b4ac" stroke="{K}" stroke-width="5"/>'
        o += ''.join(f'<circle cx="{-220 + (i * 61) % 440}" cy="{-130 - (i * 23) % 50}" r="{8 + i % 4}" fill="#d8d4cc" opacity=".9"/>' for i in range(18))
        o += ''.join(f'<path d="M{-80 + i * 60} -150 q-10 -30 0 -60" stroke="#c8c4bc" stroke-width="5" fill="none" opacity="{.4 + .3 * math.sin(ts * 3 + i):.2f}"/>' for i in range(4))
    return o


def _than(ts):
    o = bong(300, 6)
    for r in range(4):
        for i in range(7 - r * 2 + 1):
            x = -230 + r * 60 + i * 66; y = -30 - r * 54
            o += f'<path d="M{x - 30} {y} L{x - 22} {y - 46} L{x + 26} {y - 50} L{x + 32} {y - 4} Z" fill="#1e1e22" stroke="#4a4a52" stroke-width="4"/>'
            if (i + r) % 3 == 0:
                g = .5 + .5 * math.sin(ts * 6 + i + r)
                o += f'<path d="M{x - 8} {y - 30} l10 -6" stroke="#c8d0e0" stroke-width="4" opacity="{g:.2f}"/>'
    return o


def _luoi(x, y, rot, mau=SAT, s=1.0):
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({f(rot)}) scale({s})"><path d="M-120 -40 H100 Q130 -40 130 -10 L120 40 Q100 60 -100 50 Q-130 44 -126 14 Z" fill="{mau}" stroke="{K}" stroke-width="7"/>'
            f'<rect x="-40" y="-90" width="80" height="54" rx="10" fill="{SAT2}" stroke="{K}" stroke-width="6"/></g>')


def _bua(x, yh, w, h, cx, cy, col):
    """búa: đầu ở (x, yh), cán chéo tới tay (cx, cy)"""
    return (f'<path d="M{f(x)} {f(yh)} L{f(cx)} {f(cy)}" stroke="{K}" stroke-width="18" stroke-linecap="round"/><path d="M{f(x)} {f(yh)} L{f(cx)} {f(cy)}" stroke="#b89a5a" stroke-width="9" stroke-linecap="round"/>'
            f'<rect x="{f(x - w / 2)}" y="{f(yh - h / 2)}" width="{w}" height="{h}" rx="8" fill="{col}" stroke="{K}" stroke-width="6"/>')


def _de_bua(ts):
    o = bong(300, 6) + (f'<path d="M-90 0 L-80 -170 H80 L90 0 Z" fill="#8a6a42" stroke="{K}" stroke-width="7"/>'
                        f'<path d="M-200 -250 H100 Q230 -250 250 -226 Q160 -208 90 -204 L70 -170 H-70 L-90 -204 Q-170 -210 -200 -226 Z" fill="#4a4e56" stroke="{K}" stroke-width="7"/>')
    o += _luoi(-20, -296, 0, '#ff6a1a', .8) + f'<path d="M-90 -318 H70" stroke="#ffe04a" stroke-width="8" opacity=".8"/>'
    o += f'<path d="M-110 -300 L-380 -330 M-110 -286 L-380 -296" stroke="{K}" stroke-width="12" stroke-linecap="round"/>'   # kìm
    p = ts * 2.2 % 1
    l1 = abs(math.sin(p * math.pi)); l2 = abs(math.cos(p * math.pi))   # búa nhỏ và búa tạ nện xen kẽ
    o += _bua(60, -350 - 150 * l1, 60, 44, 260, -420 - 150 * l1, SAT2)
    o += _bua(-40, -360 - 230 * l2, 110, 70, -300, -520 - 230 * l2, '#3a3e44')
    if l1 < .2 or l2 < .2:
        xx = 60 if l1 < .2 else -40
        for i in range(12):
            a = i * .52 + ts * 3; r = 50 + (i * 37 + int(ts * 40)) % 110
            o += f'<path d="M{f(xx + r * math.cos(a))} {f(-330 - abs(r * math.sin(a)))} l{f(12 * math.cos(a))} {f(-12 * abs(math.sin(a)))}" stroke="#ffd84a" stroke-width="5" stroke-linecap="round"/>'
    return o


def _chau(): return (f'<path d="M-260 0 L-240 -130 H240 L260 0 Z" fill="#8a6038" stroke="{K}" stroke-width="7"/>'
                     f'<ellipse cx="0" cy="-130" rx="240" ry="26" fill="#6aa8c8" stroke="{K}" stroke-width="5"/>')


def _toi(ts, ram=False):
    o = bong(280, 6) + _chau()
    if not ram:
        d = ez((ts - .3) / .5)
        o += _luoi(0, -420 + 280 * d, 0, '#ff6a1a' if d < .9 else '#5a5e64', .95)
        o += f'<path d="M40 {f(-480 + 280 * d)} L260 {f(-620 + 280 * d)}" stroke="{K}" stroke-width="12"/>'
        if d > .85:
            o += khoi(0, -150, ts, n=8, r=40, col='#f0f4f8', sp=.7, w=160, op=.9)
    else:
        d = ez((ts - .3) / .4) * .35
        o += _luoi(0, -420 + 280 * d, 0, '#ff6a1a', .95)
        o += f'<path d="M40 {f(-480 + 280 * d)} L260 {f(-620 + 280 * d)}" stroke="{K}" stroke-width="12"/>'
        q = ez((ts - 1.0) / 1.6)
        cols = ['#8a8e94', '#e8d070', '#c89040', '#8a5aa0']
        for j, c in enumerate(cols):
            if q * 4 > j:
                o += f'<path d="M-105 {f(-420 + 280 * d + 34 - j * 16)} H100" stroke="{c}" stroke-width="13" opacity=".9"/>'
        o += khoi(0, -150, ts, n=3, r=24, col='#f0f4f8', sp=.6, w=60, op=.6)
    return o


def _goc_tre():
    return (bong(160, 6) + f'<path d="M-120 0 L-100 -150 H100 L120 0 Z" fill="#b8a050" stroke="{K}" stroke-width="7"/>'
            f'<ellipse cx="0" cy="-150" rx="100" ry="24" fill="#e0cc80" stroke="{K}" stroke-width="5"/>'
            + ''.join(f'<path d="M{-90 + i * 45} -10 V-140" stroke="#9a8040" stroke-width="4"/>' for i in range(5)))


def _cuoc(ts, vo):
    d = ez((ts - .3) / .3)
    o = _goc_tre()
    o += f'<g transform="translate(0 {f(-160 - 160 * (1 - d))}) rotate(-70)">' + _luoi(0, 0, 0, SAT if vo else '#a8b0b8', .8) + f'<path d="M0 -60 L0 -360" stroke="{K}" stroke-width="26" stroke-linecap="round"/><path d="M0 -60 L0 -360" stroke="#b89a5a" stroke-width="14"/></g>'
    if d >= 1:
        q = ez((ts - .6) / .5)
        if vo:
            o += f'<path d="M{f(60 + 200 * q)} {f(-170 - 160 * q + 220 * q * q)} l30 -10 l10 26 l-30 10 Z" fill="{SAT}" stroke="{K}" stroke-width="5"/>'
            o += f'<path d="M-30 -230 l20 10 l-10 20" stroke="#fff" stroke-width="6" fill="none" opacity="{1 - q:.2f}"/>'
        else:
            lo = .5 + .5 * math.sin(ts * 6)
            o += f'<circle cx="-60" cy="-230" r="{f(30 * lo)}" fill="#fff6c8" opacity="{.8 * lo:.2f}"/>'
            o += ''.join(f'<path d="M{-40 + i * 30} -150 l{-10 + i * 10} -30" stroke="#e0cc80" stroke-width="7"/>' for i in range(4))
    return o


def _dai(ts):
    r = 10 * math.sin(ts * 3.4)
    o = bong(340, 8) + (f'<path d="M-30 0 L-14 -235 M40 0 L24 -235" stroke="#6a4a2a" stroke-width="20" stroke-linecap="round"/>'
                        f'<path d="M-30 0 L-14 -235 M40 0 L24 -235" stroke="#a0703e" stroke-width="10" stroke-linecap="round"/>')
    o += (f'<g transform="translate(5 -240) rotate({f(r)})"><rect x="-330" y="-17" width="600" height="34" rx="14" fill="#b8a050" stroke="{K}" stroke-width="7"/>'
          f'<path d="M-320 -6 H250" stroke="#d8c478" stroke-width="5"/><rect x="-332" y="-6" width="44" height="150" rx="18" fill="#a06a38" stroke="{K}" stroke-width="7"/>'
          f'<rect x="-44" y="-26" width="88" height="52" rx="8" fill="{SAT2}" stroke="{K}" stroke-width="6"/><path d="M-30 -26 V26 M30 -26 V26" stroke="#8a929c" stroke-width="4"/></g>')
    o += f'<circle cx="5" cy="-240" r="14" fill="#3a3e44" stroke="{K}" stroke-width="5"/><path d="M-40 -240 H50" stroke="#3a3e44" stroke-width="8"/>'
    lo = .5 + .5 * math.sin(ts * 5)
    o += f'<circle cx="5" cy="-240" r="{f(40 * lo)}" fill="#fff6c8" opacity="{.5 * lo:.2f}"/>'
    return o


def _vun():
    o = bong(300, 6) + f'<path d="M-280 0 Q-200 -120 -20 -150 Q180 -130 280 0 Z" fill="#8a6a52" stroke="{K}" stroke-width="6"/>'
    o += f'<path d="M-200 -80 Q-120 -190 -10 -150" stroke="{K}" stroke-width="16" fill="none"/><path d="M-200 -80 Q-120 -190 -10 -150" stroke="#9a6a4a" stroke-width="9" fill="none"/>'   # liềm gãy
    o += _luoi(110, -100, 20, '#8a6a52', .6)
    o += ''.join(f'<path d="M{-160 + i * 40} {-60 - (i * 17) % 50} l{(i % 3 - 1) * 14} -36" stroke="#7a4a32" stroke-width="7" stroke-linecap="round"/>' for i in range(9))
    return o


def _cay():
    """lưỡi cày ta cũ: bắp cày gỗ cong, lưỡi gang nhọn hình tam giác mòn vẹt một bên"""
    return (bong(280, 6) + f'<path d="M-60 -60 Q-120 -260 -260 -360" stroke="{K}" stroke-width="30" fill="none" stroke-linecap="round"/><path d="M-60 -60 Q-120 -260 -260 -360" stroke="#a07a4a" stroke-width="18" fill="none" stroke-linecap="round"/>'
            f'<path d="M-200 -10 L-120 -150 L60 -110 L250 -30 L60 10 Z" fill="#6e6a66" stroke="{K}" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="M-150 -40 L-100 -120 L60 -90 L190 -32" fill="none" stroke="#9a948e" stroke-width="6"/>'
            f'<path d="M170 -40 l30 8 l-24 12 M120 -60 l20 6" stroke="#c8b8a0" stroke-width="5"/>'
            f'<path d="M-210 -14 l20 -8 l6 18 l14 -10" stroke="{K}" stroke-width="4" fill="none"/>')


def _ve_cay(ts):
    o = f'<rect x="-380" y="-560" width="760" height="540" rx="10" fill="#d8bc78" stroke="{K}" stroke-width="8"/>'
    o += ''.join(f'<path d="M{x} -556 V-24" stroke="#b89a58" stroke-width="4"/>' for x in range(-360, 380, 40))
    o += ''.join(f'<path d="M-376 {y} H376" stroke="#c4a660" stroke-width="3"/>' for y in range(-540, -20, 44))
    q = ez(ts / 1.4); ln = 900
    ve_ = lambda d, w=12: f'<path d="{d}" stroke="#1e1a16" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="{ln}" stroke-dashoffset="{f(ln * (1 - q))}"/>'
    o += f'<path d="M-340 -110 H340" stroke="#6a4a2a" stroke-width="6" stroke-dasharray="16 10"/>'   # mặt ruộng
    o += ve_('M-330 -470 L-90 -230')                                   # bắp cày (cán)
    o += ve_('M-90 -230 V-130')                                        # trụ
    o += ve_('M-120 -130 L90 -116 L-80 -100 Z', 10)                    # lưỡi cày nhọn
    o += f'<path d="M40 -124 Q170 -150 230 -330 Q150 -240 40 -180 Z" fill="#1e1a16" opacity="{.75 * ez((ts - 1.0) / .5):.2f}"/>'   # diệp cong
    o += ve_('M40 -124 Q170 -150 230 -330 Q150 -240 40 -180 Z', 9)
    if ts > 1.6:
        p = ((ts - 1.6) * .6) % 1
        o += f'<path d="M60 -96 Q200 -96 250 -230 Q280 -290 {f(300 + 20 * p)} -250" stroke="#2e7a3a" stroke-width="10" fill="none" stroke-dasharray="20 14" stroke-dashoffset="{f(-p * 68)}"/>'
        o += f'<path d="M{f(292 + 20 * p)} -272 l22 24 l-32 6" fill="#2e7a3a"/>'
        o += ''.join(f'<ellipse cx="{f(250 + 30 * math.sin(i * 2 + p * 6))}" cy="{f(-80 + i * 8)}" rx="22" ry="10" fill="#8a6a42" opacity=".8"/>' for i in range(3))
    return o


def ve(k, ts):
    if k == 'be_hong': return _be(ts, False)
    if k == 'be_tot': return _be(ts, True)
    if k == 'long_ga': return _long(ts)
    if k == 'ham_than': return _ham(ts)
    if k == 'ham_tro': return _ham(ts, True)
    if k == 'than_hoa': return _than(ts)
    if k == 'de_bua': return _de_bua(ts)
    if k == 'toi_nuoc': return _toi(ts)
    if k == 'ram_mau': return _toi(ts, True)
    if k == 'cuoc_vo': return _cuoc(ts, True)
    if k == 'cuoc_moi': return _cuoc(ts, False)
    if k == 'dai_sat': return _dai(ts)
    if k == 'sat_vun': return _vun()
    if k == 'luoi_cay': return _cay()
    if k == 've_cay': return _ve_cay(ts)
    return None
