"""CCK dang cck3 (chu chot 29/11/2026): GIU con roi nuoc, doi sang anh sang NOIR.
- nen xam xanh lanh, MOT nguon sang (den treo / cua so / den duong), bong do dai, vien toi 4 goc
- khung phu kin 9:16, co khung: toan canh (wide) / trung canh (mid, nhan vat to) / can vat chung (close) / dac ta (insert)
- tieu de to 2-3 s dau -> nhan nho "HO SO VU AN • P1"; nhan vat chung kieu "CHIEC KET SAT"
- phu de: chu trang nga, tu dang doc sang vang, tu khoa (ten, so, vat chung) dam vang
Moi ham ve theo toa do the gioi (world) tru khi ghi 'man hinh'.
"""
import math, random, re

W, H = 1080, 1920
Y0 = 960            # tam man hinh theo chieu doc (camera)
GROUND = 1290       # chan nhan vat (the gioi)
IVORY = '#f3ead6'
YEL = '#ffd21f'
FONT = 'Be Vietnam Pro, Inter'
INK = '#111'
M = None            # module ksc_svg (gan khi install)


def f_(v): return f'{v:.1f}'
def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
def ease(q): q = max(0.0, min(1.0, q)); return q * q * (3 - 2 * q)


# ---------------- nguon sang ----------------
# (x, y, kieu) toa do the gioi. kieu: 'bong' = bong den treo (ve them day + bong), 'cua' = cua so, 'troi' = nang/den duong ngoai troi
LIGHT_BG = {
    'phong_khach': (300, 520, 'bong'), 'phong_khach_dem': (300, 520, 'bong'),
    'cau_thang': (280, 640, 'cua'), 'tang2': (1000, 750, 'cua'),
    'nha_pho': (-160, 300, 'troi'), 'dentist': (540, 380, 'bong'), 'hospital': (540, 360, 'bong'), 'er': (540, 360, 'bong'),
    'market': (600, 620, 'bong'), 'quan_an': (600, 620, 'bong'), 'office': (700, 420, 'bong'), 'lab': (540, 360, 'bong'),
    'prison': (540, 470, 'bong'), 'trai_giam': (540, 470, 'bong'),
    'court': (540, 300, 'bong'), 'toa_an': (540, 300, 'bong'), 'hoi_cung': (540, 640, 'bong'), 'shop_quan_ao': (540, 420, 'bong'), 'pho_ngay': (-160, 300, 'troi'), 'pho_chieu': (-160, 380, 'troi'), 'pho_dem': (900, 560, 'bong'),
    'nha_dem': (705, 528, 'troi'), 'phong_ngu_dem': (1338, 900, 'cua'), 'phong_tro': (330, 1000, 'cua'), 'khoa_san': (600, 320, 'bong'),
    'chung_cu': (560, 600, 'bong'), 'chung_cu_dem': (560, 600, 'bong'), 'can_ho': (700, 330, 'bong'), 'can_ho_dem': (700, 330, 'bong'), 'bai_bien': (-160, 560, 'troi'),
    'tham_my': (700, 330, 'bong'), 'tham_my_dem': (700, 330, 'bong'), 'tmv_ngoai': (-160, 300, 'troi'), 'pho_xe_dem': (615, 528, 'troi'),
    'cau_dem': (624, 478, 'troi'), 'song_tim': (-160, 320, 'troi'), 'bai_song': (-160, 320, 'troi'),
    'kdt_xe': (-160, 300, 'troi'), 'kdt_xe_dem': (838, 566, 'troi'), 'nha_thuoc': (500, 420, 'bong'), 'nha_thuoc_dem': (500, 420, 'bong'),
    'gac_xep': (860, 700, 'troi'), 'bo_song': (540, 300, 'troi'), 'bo_song_dem': (758, 586, 'troi'),
}
LIGHT = [300, 520, 'bong']   # nguon sang cua khung dang ve (ham bong do doc)


def light_of(sh):
    if sh.get('light'): l = sh['light']; return (l[0], l[1], l[2] if len(l) > 2 else 'bong')
    if sh.get('type') == 'insert': return (220, 380, 'troi')
    lx, ly, k = LIGHT_BG.get(sh.get('bg', ''), (300, 520, 'bong'))
    if k == 'bong' and sh.get('cast'):   # den treo ngay tren nhan vat chinh (anh sang roi vao chu the)
        xs = [c.get('x', 540) for c in sh['cast']]; lx = sum(xs) / len(xs) - 60
    return (lx, ly, k)


def lamp_world(lx, ly, t):
    """bong den tran treo day (lac rat nhe) – chi ve khi kieu 'bong'."""
    sw = 6 * math.sin(t * .9)
    return (f'<path d="M{f_(lx)},{f_(ly - 420)} L{f_(lx + sw)},{f_(ly - 30)}" stroke="#1a1a1a" stroke-width="4"/>'
            f'<path d="M{f_(lx + sw - 46)},{f_(ly - 6)} Q{f_(lx + sw)},{f_(ly - 64)} {f_(lx + sw + 46)},{f_(ly - 6)} Z" fill="#2a2e34" stroke="{INK}" stroke-width="4"/>'
            f'<circle cx="{f_(lx + sw)}" cy="{f_(ly + 4)}" r="15" fill="#fff4cf"/>')


# ---------------- loc mau the gioi ----------------
DEFS = ('<defs>'
        '<filter id="noir" color-interpolation-filters="sRGB"><feColorMatrix type="saturate" values=".44"/>'
        '<feComponentTransfer><feFuncR type="linear" slope=".88" intercept="-.005"/><feFuncG type="linear" slope=".95" intercept="0"/>'
        '<feFuncB type="linear" slope="1.04" intercept=".035"/></feComponentTransfer></filter>'
        '<filter id="n3sh" x="-50%" y="-50%" width="200%" height="200%"><feColorMatrix type="matrix" values="0 0 0 0 .02  0 0 0 0 .03  0 0 0 0 .05  0 0 0 .9 0"/>'
        '<feGaussianBlur stdDeviation="3"/></filter>'
        '<filter id="n3glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="38"/></filter>'
        '</defs>')


def grade(world):
    return f'<g filter="url(#noir)">{world}</g>'


def to_screen(x, y, z, cx, cy): return 540 + z * (x - cx), Y0 + z * (y - cy)


def light_overlay(sh, t, z, cx, cy, night=False):
    """man hinh: vung toi bao quanh nguon sang + quang sang am + chop sang (den treo) + vien toi 4 goc."""
    lx, ly, kind = light_of(sh)
    sx, sy = to_screen(lx, ly, z, cx, cy)
    fl = 1 + .03 * math.sin(t * 7.3) + .02 * math.sin(t * 13.1)   # den chap chon rat nhe
    R = (1150 if kind == 'troi' else 980) * fl * max(1.0, .7 * z)
    gy = max(sy, 140.0)   # tam vung sang khong troi qua xa khoi khung khi can canh
    dk = .84 if night else .7
    o = [f'<defs><radialGradient id="n3l" gradientUnits="userSpaceOnUse" cx="{f_(sx)}" cy="{f_(gy)}" r="{f_(R)}">'
         f'<stop offset="0" stop-color="#05080e" stop-opacity="0"/><stop offset=".28" stop-color="#05080e" stop-opacity=".08"/>'
         f'<stop offset=".62" stop-color="#05080e" stop-opacity="{f_(dk * .5)}"/><stop offset="1" stop-color="#05080e" stop-opacity="{f_(dk)}"/></radialGradient>'
         f'<radialGradient id="n3v" cx="50%" cy="50%" r="75%"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".78"/></radialGradient></defs>']
    o.append(f'<rect width="{W}" height="{H}" fill="url(#n3l)"/>')
    warm = '#ffc979' if kind != 'cua' else '#bcd4ff'
    if kind == 'bong': o.append(f'<circle cx="{f_(sx)}" cy="{f_(sy)}" r="{f_(150 * z ** .5)}" fill="{warm}" opacity=".22" filter="url(#n3glow)"/>')
    if kind == 'bong':   # chop sang hinh non tu bong den xuong san
        fy = sy + z * 760; hw = z * 520
        o.append(f'<defs><linearGradient id="n3c" gradientUnits="userSpaceOnUse" x1="0" y1="{f_(sy)}" x2="0" y2="{f_(fy)}">'
                 f'<stop offset="0" stop-color="{warm}" stop-opacity=".20"/><stop offset="1" stop-color="{warm}" stop-opacity="0"/></linearGradient></defs>'
                 f'<path d="M{f_(sx - 24 * z)},{f_(sy)} L{f_(sx - hw)},{f_(fy)} L{f_(sx + hw)},{f_(fy)} L{f_(sx + 24 * z)},{f_(sy)} Z" fill="url(#n3c)"/>')
    elif kind == 'cua':   # vet sang cheo tu cua so
        o.append(f'<path d="M{f_(sx - 110 * z)},{f_(sy - 120 * z)} L{f_(sx - 900 * z)},{f_(sy + 700 * z)} L{f_(sx - 380 * z)},{f_(sy + 760 * z)} L{f_(sx + 110 * z)},{f_(sy + 120 * z)} Z" fill="{warm}" opacity=".07"/>')
    o.append(f'<rect width="{W}" height="{H}" fill="url(#n3v)"/>')
    # hat bui trong luong sang
    r = random.Random(11)
    for k in range(18):
        bx = sx + r.uniform(-260, 260) * z ** .5 + 20 * math.sin(t * .4 + k)
        by = sy + r.uniform(40, 700) - (t * r.uniform(6, 18)) % 120
        o.append(f'<circle cx="{f_(bx)}" cy="{f_(by)}" r="{f_(r.uniform(1.5, 3.5))}" fill="#fff3d6" opacity="{f_(.10 + .10 * (.5 + .5 * math.sin(t * 1.7 + k)))}"/>')
    return ''.join(o)


# ---------------- bong do dai (nhan vat) ----------------
def shadow(svg, x, y, D):
    """bong nguoi do dai tren san, nguoc phia nguon sang."""
    lx, ly, kind = LIGHT
    dy = max(220.0, y - ly)
    k = max(-2.8, min(2.8, (x - lx) / dy * 2.4))
    if kind == 'troi': k = max(-2.6, min(2.6, k * 1.25))
    c = -k   # X' = X + c*Y, Y' = -.3*Y  (Y am = phia tren chan)
    return (f'<g opacity=".9" filter="url(#n3sh)" transform="translate({f_(x)} {f_(y)}) matrix(1 0 {f_(c)} -.30 0 0) translate({f_(-x)} {f_(-y)})">{svg}</g>')


def wrap_ch(orig):
    def ch(name, x, y, D, *a, **kw):
        g = orig(name, x, y, D, *a, **kw)
        return shadow(re.sub(r'<text[^>]*>.*?</text>', '', g), x, y, D) + g
    return ch


# ---------------- may quay theo co khung ----------------
def _sent_idx(sh, t):
    se = sh.get('_sent') or [0.0]; j = 0
    for i, a in enumerate(se):
        if t >= a - .05: j = i
    return j, (se[j] if j < len(se) else 0.0), (se[j + 1] if j + 1 < len(se) else None)


def cam(sh, t, d, base):
    """sh['cams'] = moi cau 1 co khung: 'wide' | 'mid:<nhan vat>' | 'close:<x>,<y>' | 'two'. Khong ghi: dung may dao dien nhung giu khung phu kin."""
    z0, cx0, cy0 = base
    cams = sh.get('cams')
    if sh.get('type') in ('insert', 'board'):
        q = ease(t / max(1.0, d)); return (1.0 + .08 * q, 540, (960 if sh.get('type') == 'insert' else 940) - 14 * q)
    if not cams:
        z = max(z0, 1.32)
        return (z, min(max(cx0, 540 / z - 20), 1080 - 540 / z + 20), cy0 if z0 > 1.5 else GROUND - (1235 - Y0) / z)
    j, a, b = _sent_idx(sh, t)
    spec = cams[min(j, len(cams) - 1)]
    dur = (b if b is not None else d) - a; q = ease((t - a) / max(.8, dur))
    dirn = 1 if j % 2 == 0 else -1
    if spec == 'wide' or spec.startswith('wide'):
        xs = [c.get('x', 540) for c in sh.get('cast', [])] or [540]
        cx = (540 + sum(xs) / len(xs)) / 2; z = 1.34 * (1 + .05 * q)
        return (z, cx + dirn * 18 * (q - .5), GROUND - (1235 - Y0) / z - 10 * q)   # mat dat o y~1235 man hinh, phu de nam duoi
    if spec.startswith('mid'):   # trung canh: mat + nguoi chiem ~ nua khung
        who = spec.split(':', 1)[1] if ':' in spec else ''
        c = next((c for c in sh.get('cast', []) if c.get('c') == who), (sh.get('cast') or [dict(x=540)])[0])
        D = c.get('D', 160) * .8 * .86; x = c.get('x', 540); y = c.get('y', 1290)
        if c.get('to') and t >= 0: x = c['to'][0] if q >= 1 else x
        z = 2.25 * (1 + .05 * q)
        return (z, x + dirn * 10 * (q - .5) + 40 * (1 if c.get('face', 1) > 0 else -1), y - 1.15 * D - 6 * q)
    if spec.startswith('two'):   # 2 nguoi doi dien
        xs = [c.get('x', 540) for c in sh.get('cast', [])][:2] or [540]
        z = 1.75 * (1 + .04 * q); D = (sh.get('cast') or [dict(D=160)])[0].get('D', 160) * .69
        return (z, sum(xs) / len(xs) + dirn * 12 * (q - .5), 1290 - 1.0 * D)
    if spec.startswith('close'):
        x, y = [float(v) for v in spec.split(':', 1)[1].split(',')]
        z = 2.7 * (1 + .07 * q)
        return (z, x, y - 8 * q)
    return base


# ---------------- dac ta vat chung (canh 'insert', ve full khung) ----------------
def _wall(t, tone='#3a4450'):
    o = [f'<rect x="-900" y="-500" width="2880" height="2900" fill="{tone}"/>']
    for k in range(-6, 20):   # van tuong mo
        o.append(f'<path d="M{k * 110},-200 L{k * 110 + 40},2200" stroke="#2e3640" stroke-width="3" opacity=".5"/>')
    o.append(f'<rect x="-900" y="1120" width="2880" height="1400" fill="#262a2e"/><path d="M-900,1120 L1980,1120" stroke="#151719" stroke-width="8"/>')
    for k in range(-10, 24): o.append(f'<path d="M{k * 140},1120 L{k * 140 - 380},2200" stroke="#1d2023" stroke-width="4"/>')
    return ''.join(o)


def safe_insert(t, sh):
    """ket sat dac ta: than, canh, mat so, tay nam, ban le, vet cay quanh o khoa, vet mau nho (vat chung), the danh so vat chung."""
    x, y = 540, 790; Wd, Hd = 560, 660
    o = [_wall(t)]
    # bong do cua ket len tuong (nguon sang trai tren)
    o.append(f'<path d="M{x + Wd / 2},{y - Hd / 2 + 30} L{x + Wd / 2 + 170},{y - Hd / 2 + 120} L{x + Wd / 2 + 170},{y + Hd / 2 + 30} L{x + Wd / 2},{y + Hd / 2} Z" fill="#0c0f12" opacity=".7"/>')
    o.append('<defs><linearGradient id="sfb" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6b7882"/><stop offset=".55" stop-color="#46525c"/><stop offset="1" stop-color="#2a323a"/></linearGradient>'
             '<linearGradient id="sfd" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7a8892"/><stop offset="1" stop-color="#3c4650"/></linearGradient>'
             '<radialGradient id="sfdl" cx="40%" cy="35%" r="70%"><stop offset="0" stop-color="#e9e3d2"/><stop offset="1" stop-color="#8f897a"/></radialGradient></defs>')
    L, T = x - Wd / 2, y - Hd / 2
    o.append(f'<rect x="{L}" y="{T}" width="{Wd}" height="{Hd}" rx="22" fill="url(#sfb)" stroke="{INK}" stroke-width="7"/>')
    o.append(f'<rect x="{L + 8}" y="{T + Hd - 34}" width="{Wd - 16}" height="26" fill="#20262c"/>')   # chan de
    # canh ket (he mo rat nhe sau khi bi cay)
    o.append(f'<rect x="{L + 46}" y="{T + 46}" width="{Wd - 92}" height="{Hd - 120}" rx="12" fill="url(#sfd)" stroke="{INK}" stroke-width="6"/>')
    o.append(f'<path d="M{L + 46 + Wd - 92},{T + 60} L{L + 46 + Wd - 92},{T + Hd - 88}" stroke="#0c0f12" stroke-width="6"/>')
    for yy in (T + 120, T + Hd - 170):   # ban le
        o.append(f'<rect x="{L + 28}" y="{yy}" width="30" height="70" rx="6" fill="#2c343c" stroke="{INK}" stroke-width="4"/>')
    # mat so
    dx, dy = x - 40, y - 60; tick = []
    for k in range(40):
        a = k * math.pi * 2 / 40; r1, r2 = 92, (78 if k % 5 == 0 else 85)
        tick.append(f'M{f_(dx + r1 * math.cos(a))},{f_(dy + r1 * math.sin(a))} L{f_(dx + r2 * math.cos(a))},{f_(dy + r2 * math.sin(a))}')
    rot = 18 + 6 * math.sin(t * .5)
    o.append(f'<circle cx="{dx}" cy="{dy}" r="112" fill="#2a3038" stroke="{INK}" stroke-width="6"/><circle cx="{dx}" cy="{dy}" r="98" fill="url(#sfdl)" stroke="{INK}" stroke-width="4"/>'
             f'<path d="{" ".join(tick)}" stroke="#2a2a2a" stroke-width="3"/>'
             f'<g transform="rotate({f_(rot)} {dx} {dy})"><circle cx="{dx}" cy="{dy}" r="44" fill="#4a5058" stroke="{INK}" stroke-width="4"/><rect x="{dx - 7}" y="{dy - 70}" width="14" height="40" rx="5" fill="#c4281f"/></g>')
    # tay nam
    hx, hy = x + 150, y - 40
    o.append(f'<circle cx="{hx}" cy="{hy}" r="30" fill="#b8b0a0" stroke="{INK}" stroke-width="5"/>'
             f'<rect x="{hx - 12}" y="{hy}" width="24" height="130" rx="10" fill="#c8c0ae" stroke="{INK}" stroke-width="5"/>')
    # o khoa + VET CAY (mo nut chai) quanh o khoa
    kx, ky = x + 150, y + 160
    o.append(f'<rect x="{kx - 26}" y="{ky - 36}" width="52" height="72" rx="8" fill="#1a1e22" stroke="{INK}" stroke-width="4"/><path d="M{kx},{ky - 14} L{kx},{ky + 16}" stroke="#c8c0ae" stroke-width="7" stroke-linecap="round"/>')
    rr = random.Random(5)
    for k in range(9):
        a = rr.uniform(0, 6.28); r0 = rr.uniform(40, 70); r1 = r0 + rr.uniform(18, 46)
        o.append(f'<path d="M{f_(kx + r0 * math.cos(a))},{f_(ky + r0 * math.sin(a))} L{f_(kx + r1 * math.cos(a + .15))},{f_(ky + r1 * math.sin(a + .15))}" stroke="#cfd6da" stroke-width="3" opacity=".75"/>')
    # VET MAU nho (vat chung) – mau sam, khong loang lo
    q = ease((t - float(sh.get('blood_at', .6))) / .8)
    if q > 0:
        bx, by = x + 196, y + 30
        o.append(f'<g opacity="{f_(q)}"><path d="M{bx},{by} q14,-6 22,6 q4,16 -6,30 q-4,12 -2,26 q-10,-4 -12,-18 q-12,-12 -2,-44 Z" fill="#5a0d0b" stroke="#2a0504" stroke-width="2"/>'
                 f'<circle cx="{bx + 30}" cy="{by + 62}" r="4" fill="#5a0d0b"/></g>')
        # vong danh dau cua giam dinh
        rq = ease((t - float(sh.get('blood_at', .6)) - .5) / .6)
        if rq > 0: o.append(f'<circle cx="{bx + 8}" cy="{by + 26}" r="{f_(52 + 6 * (1 - rq))}" fill="none" stroke="{YEL}" stroke-width="5" stroke-dasharray="14 9" opacity="{f_(rq)}"/>')
    # the danh so vat chung (lieu vang) tren san
    for k, (ex, lab) in enumerate(((x - 330, '1'), (x + 340, '2'))):
        ta = float(sh.get('tags_at', 1.2)) + k * .4
        if t < ta: continue
        o.append(f'<g><path d="M{ex - 40},1150 L{ex},1076 L{ex + 40},1150 Z" fill="{YEL}" stroke="{INK}" stroke-width="5"/>'
                 f'<text x="{ex}" y="1140" font-family="{FONT}" font-weight="900" font-size="38" fill="{INK}" text-anchor="middle">{lab}</text></g>')
    # thuoc do pháp y duoi chan ket
    o.append(f'<g transform="translate({x - 200} 1135)"><rect width="400" height="34" fill="#e8dcb4" stroke="{INK}" stroke-width="3"/>'
             + ''.join(f'<path d="M{k * 20},0 l0,{14 if k % 5 else 24}" stroke="{INK}" stroke-width="2"/>' for k in range(21)) + '</g>')
    return ''.join(o)


def _desk(t):
    """mat ban go toi (nen dac ta giay to, vat chung)"""
    o = ['<rect x="-900" y="-500" width="2880" height="2900" fill="#3a2c22"/>']
    for k in range(-12, 30): o.append(f'<path d="M-900,{k * 90 + 20 * math.sin(k)} C0,{k * 90 + 40} 900,{k * 90 - 30} 1980,{k * 90 + 10}" stroke="#2e231b" stroke-width="5" fill="none" opacity=".7"/>')
    return ''.join(o)


def _scribble(x, y, w, seed, col='#2a3a5a', n=1, gap=46):
    r = random.Random(seed); o = []
    for j in range(n):
        yy = y + j * gap; d = f'M{x},{yy}'; xx = x
        while xx < x + w * r.uniform(.7, 1.0):
            xx += r.uniform(14, 26); d += f' Q{f_(xx - 8)},{f_(yy - r.uniform(6, 14))} {f_(xx)},{f_(yy + r.uniform(-3, 3))}'
        o.append(f'<path d="{d}" stroke="{col}" stroke-width="3.5" fill="none" stroke-linecap="round"/>')
    return ''.join(o)


def stamp(x, y, txt, q, rot=-12, col='#b3241c', fs=70):
    if q <= 0: return ''
    sc = 1.0 + .5 * (1 - ease(min(1, q / .25))); op = min(1, q / .15)
    w = fs * .74 * len(txt) + 50
    return (f'<g opacity="{f_(op * .9)}" transform="translate({x} {y}) rotate({rot}) scale({f_(sc)})">'
            f'<rect x="{f_(-w / 2)}" y="{-fs * .85}" width="{f_(w)}" height="{fs * 1.4}" rx="10" fill="none" stroke="{col}" stroke-width="8"/>'
            f'<text x="0" y="{fs * .36}" font-family="{FONT}" font-weight="900" font-size="{fs}" fill="{col}" text-anchor="middle" letter-spacing="3">{esc(txt)}</text></g>')


def packet_insert(t, sh):
    """goi hoa chat mau vang trong tui vat chung niem phong + the ghi + can tieu ly (chi ve vo goi, khong ve chat ben trong)."""
    o = [_desk(t)]
    x, y = 540, 800
    o.append(f'<rect x="{x - 300}" y="{y - 360}" width="600" height="720" rx="18" fill="#dfe6ea" fill-opacity=".22" stroke="#c8d2d8" stroke-width="5"/>'
             f'<rect x="{x - 300}" y="{y - 360}" width="600" height="60" fill="#c4281f" fill-opacity=".85"/>'
             f'<text x="{x}" y="{y - 318}" font-family="{FONT}" font-weight="900" font-size="34" fill="#fff" text-anchor="middle" letter-spacing="4">VẬT CHỨNG · NIÊM PHONG</text>')
    o.append(f'<path d="M{x - 170},{y - 190} L{x + 170},{y - 210} L{x + 190},{y + 170} L{x - 160},{y + 200} Z" fill="#e8c23a" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
             f'<path d="M{x - 170},{y - 190} L{x + 170},{y - 210} L{x + 172},{y - 150} L{x - 166},{y - 128} Z" fill="#cfa82a" stroke="{INK}" stroke-width="5"/>'
             f'<path d="M{x - 120},{y - 40} q120,-30 240,-10" stroke="#b08a1a" stroke-width="5" fill="none"/>')
    # the ghi tren tui
    o.append(f'<g transform="rotate(-4 {x} {y + 270})"><rect x="{x - 220}" y="{y + 230}" width="440" height="110" fill="#f4ecd6" stroke="{INK}" stroke-width="4"/>'
             f'<text x="{x - 196}" y="{y + 276}" font-family="DejaVu Sans Mono, monospace" font-weight="700" font-size="30" fill="#1a1a1a">{esc(sh.get("tag1", "NGÀY THU: 7/7/2000"))}</text>'
             f'<text x="{x - 196}" y="{y + 318}" font-family="DejaVu Sans Mono, monospace" font-weight="700" font-size="30" fill="#1a1a1a">{esc(sh.get("tag2", "KHỐI LƯỢNG: >2,8 G"))}</text></g>')
    q = ease((t - float(sh.get('stamp_at', 2.0))) / .3)
    if sh.get('stamp'): o.append(stamp(x + 60, y - 20, sh['stamp'], (t - float(sh.get('stamp_at', 2.0)))))
    return ''.join(o)


def records_insert(t, sh):
    """nhieu to benh an tu cac benh vien khac nhau trai tren ban; o HO TEN bi khoanh '?'. Chu tren giay lay tu sh['recs']."""
    o = [_desk(t)]
    recs = sh.get('recs') or [('BỆNH VIỆN LONG KHÁNH', '1998'), ('BV TRƯNG VƯƠNG', '1998'), ('BỆNH VIỆN ...', '1999'), ('BỆNH VIỆN ...', '2000')]
    pos = [(330, 640, -8), (760, 600, 6), (320, 1010, 5), (760, 1040, -6)]
    for k, ((hd, yr), (x, y, rot)) in enumerate(zip(recs, pos)):
        ta = .2 + k * float(sh.get('step', .55))
        if t < ta: continue
        dy = 30 * (1 - ease((t - ta) / .3))
        g = [f'<rect x="-190" y="-170" width="380" height="340" fill="#efe8d6" stroke="{INK}" stroke-width="5"/>',
             f'<rect x="-190" y="-170" width="380" height="54" fill="#d9cfb6"/>',
             f'<text x="0" y="-132" font-family="{FONT}" font-weight="900" font-size="26" fill="#2a2a2a" text-anchor="middle">{esc(hd)}</text>',
             f'<text x="-166" y="-74" font-family="{FONT}" font-weight="800" font-size="24" fill="#2a2a2a">HỌ TÊN:</text>',
             _scribble(-56, -82, 200, k * 7 + 1),
             f'<text x="-166" y="-20" font-family="{FONT}" font-weight="800" font-size="24" fill="#2a2a2a">NĂM: {esc(yr)}</text>',
             f'<text x="-166" y="34" font-family="{FONT}" font-weight="800" font-size="24" fill="#2a2a2a">CHẨN ĐOÁN:</text>', _scribble(-166, 76, 330, k * 13 + 5, n=2, gap=40)]
        hq = ease((t - float(sh.get('ring_at', 3.0)) - k * .15) / .4)
        if hq > 0: g.append(f'<ellipse cx="44" cy="-84" rx="{f_(130 + 10 * (1 - hq))}" ry="34" fill="none" stroke="#c4281f" stroke-width="6" opacity="{f_(hq)}"/>'
                            f'<text x="190" y="-60" font-family="{FONT}" font-weight="900" font-size="64" fill="#c4281f" opacity="{f_(hq)}">?</text>')
        o.append(f'<g transform="translate({x} {f_(y + dy)}) rotate({rot})">' + ''.join(g) + '</g>')
    return ''.join(o)


def note_insert(t, sh):
    """to giay no / giay ban viet tay + chu ky; giam dinh dong dau 'GIA MAO' (chi khi sh['stamp'])."""
    o = [_desk(t)]
    x, y = 540, 820
    o.append(f'<g transform="rotate(-3 {x} {y})"><rect x="{x - 300}" y="{y - 400}" width="600" height="800" fill="#f1ead8" stroke="{INK}" stroke-width="5"/>'
             f'<text x="{x}" y="{y - 310}" font-family="Georgia, serif" font-weight="700" font-size="56" fill="#1f2a44" text-anchor="middle">{esc(sh.get("title", "GIẤY NỢ"))}</text>'
             + _scribble(x - 250, y - 200, 500, 3, n=7, gap=58) +
             f'<text x="{x + 60}" y="{y + 250}" font-family="{FONT}" font-weight="700" font-size="26" fill="#2a2a2a">Người viết</text>' + _scribble(x + 40, y + 310, 200, 9, col='#1f2a44') + '</g>')
    if sh.get('stamp'): o.append(stamp(x, y + 40, sh['stamp'], t - float(sh.get('stamp_at', 2.5)), rot=-14, fs=86))
    return ''.join(o)


INSERTS = {'ket_sat': safe_insert, 'goi_vang': packet_insert, 'benh_an': records_insert, 'giay_no': note_insert}


def _tag(x, y, l1, l2='', rot=-4):
    return (f'<g transform="rotate({rot} {x} {y})"><rect x="{x - 230}" y="{y - 50}" width="460" height="{110 if l2 else 70}" fill="#f4ecd6" stroke="{INK}" stroke-width="4"/>'
            f'<text x="{x - 206}" y="{y - 4}" font-family="DejaVu Sans Mono, monospace" font-weight="700" font-size="30" fill="#1a1a1a">{esc(l1)}</text>'
            + (f'<text x="{x - 206}" y="{y + 38}" font-family="DejaVu Sans Mono, monospace" font-weight="700" font-size="30" fill="#1a1a1a">{esc(l2)}</text>' if l2 else '') + '</g>')


def phone_insert(t, sh):
    """dien thoai dang sac tren mat ban dau giuong, man hinh sang trong phong toi (30/11 CCK Hung Yen)."""
    o = [_desk(t), '<rect x="-900" y="-500" width="2880" height="2900" fill="#05080e" opacity=".45"/>']
    x, y = 540, 760; gl = .75 + .25 * math.sin(t * 1.2)
    o.append(f'<circle cx="{x}" cy="{y}" r="420" fill="#9ad0ff" opacity="{f_(.10 * gl)}" filter="url(#n3glow)"/>')
    o.append(f'<path d="M{x},{y + 290} C{x + 10},{y + 420} {x + 260},{y + 380} {x + 300},{y + 560} L{x + 320},1400" stroke="#e8e8e2" stroke-width="12" fill="none" stroke-linecap="round"/>')
    o.append(f'<rect x="{x - 170}" y="{y - 300}" width="340" height="600" rx="40" fill="#15171a" stroke="{INK}" stroke-width="7"/>'
             f'<rect x="{x - 148}" y="{y - 262}" width="296" height="524" rx="18" fill="#2a4a6a" opacity="{f_(gl)}"/>'
             f'<text x="{x}" y="{y - 120}" font-family="{FONT}" font-weight="300" font-size="96" fill="#eaf4ff" text-anchor="middle">00:1{int(t) % 10}</text>'
             f'<rect x="{x - 40}" y="{y + 20}" width="80" height="40" rx="6" fill="none" stroke="#eaf4ff" stroke-width="5"/><rect x="{x + 40}" y="{y + 32}" width="8" height="16" fill="#eaf4ff"/>'
             f'<rect x="{x - 34}" y="{y + 26}" width="{f_(20 + 46 * ((t * .15) % 1))}" height="28" fill="#7ad27a"/>'
             f'<path d="M{x + 2},{y + 26} l-12,16 l14,0 l-10,16" stroke="#fff" stroke-width="4" fill="none"/>')
    return ''.join(o)


def fingerprint_insert(t, sh):
    """the lay dau van tay: van rat mo, kinh lup quet, dau 'KHONG DU DE XAC DINH'."""
    o = [_desk(t)]
    x, y = 540, 780
    o.append(f'<g transform="rotate(-3 {x} {y})"><rect x="{x - 300}" y="{y - 380}" width="600" height="760" fill="#efe8d6" stroke="{INK}" stroke-width="5"/>'
             f'<rect x="{x - 300}" y="{y - 380}" width="600" height="70" fill="#2a3a5a"/>'
             f'<text x="{x}" y="{y - 332}" font-family="{FONT}" font-weight="900" font-size="34" fill="#fff" text-anchor="middle" letter-spacing="3">DẤU VẾT HIỆN TRƯỜNG</text>')
    r = random.Random(4); cx, cy = x, y - 20
    for k in range(16):   # van tay mo: vong elip dut quang
        rx, ry = 30 + k * 11, 44 + k * 13
        d = []
        a = r.uniform(0, 1)
        while a < 6.2:
            b = a + r.uniform(.25, .7); d.append(f'M{f_(cx + rx * math.cos(a))},{f_(cy + ry * math.sin(a))} A{rx},{ry} 0 0 1 {f_(cx + rx * math.cos(b))},{f_(cy + ry * math.sin(b))}'); a = b + r.uniform(.2, .6)
        o.append(f'<path d="{" ".join(d)}" stroke="#6a6a72" stroke-width="5" fill="none" opacity="{f_(.16 + .05 * r.random())}"/>')
    o.append(f'<text x="{x - 250}" y="{y + 300}" font-family="DejaVu Sans Mono, monospace" font-weight="700" font-size="30" fill="#1a1a1a">MẪU SỐ 01 · RẤT MỜ</text></g>')
    q = ease((t - .6) / 2.5); mx = x - 160 + 300 * q; my = y - 140 + 160 * math.sin(q * 3.1)
    o.append(f'<circle cx="{f_(mx)}" cy="{f_(my)}" r="120" fill="#dff0ff" fill-opacity=".12" stroke="#2a2a2a" stroke-width="16"/>'
             f'<path d="M{f_(mx + 86)},{f_(my + 86)} l120,120" stroke="#3a2a1a" stroke-width="34" stroke-linecap="round"/>')
    if sh.get('stamp'): o.append(stamp(x, y + 170, sh['stamp'], t - float(sh.get('stamp_at', 3.0)), rot=-10, fs=44))
    return ''.join(o)


def shoe_insert(t, sh):
    """doi giay the thao toi mau 3 soc trang tren nen san + thuoc do + the co giay."""
    o = [_wall(t, '#30363e')]
    for k, (x, rot) in enumerate(((380, -8), (720, 6))):
        o.append(f'<g transform="translate({x} 940) rotate({rot})">'
                 f'<path d="M-170,40 C-170,-40 -120,-90 -40,-100 L40,-150 C90,-160 130,-120 140,-70 C160,-20 190,0 200,40 Z" fill="#2a2f4a" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
                 f'<path d="M-176,40 L206,40 L200,70 L-170,70 Z" fill="#e8e4da" stroke="{INK}" stroke-width="5"/>'
                 + ''.join(f'<path d="M{-60 + j * 34},-80 L{-10 + j * 34},30" stroke="#f4f2ea" stroke-width="14" stroke-linecap="round"/>' for j in range(3)) +
                 f'<path d="M40,-150 L70,-60" stroke="#141826" stroke-width="10"/></g>')
    o.append(f'<g transform="translate(340 1150)"><rect width="400" height="34" fill="#e8dcb4" stroke="{INK}" stroke-width="3"/>'
             + ''.join(f'<path d="M{k * 20},0 l0,{14 if k % 5 else 24}" stroke="{INK}" stroke-width="2"/>' for k in range(21)) + '</g>')
    if t > .8: o.append(_tag(540, 640, sh.get('tag1', 'CỠ: 40–41'), sh.get('tag2', 'MÀU: TÍM THAN')))
    return ''.join(o)


def envelope_insert(t, sh):
    """phong bi vat chung niem phong (khong ve hung khi), the ghi + dau."""
    o = [_desk(t)]
    x, y = 540, 800
    o.append(f'<g transform="rotate(-5 {x} {y})"><rect x="{x - 200}" y="{y - 420}" width="400" height="840" rx="10" fill="#b8925a" stroke="{INK}" stroke-width="6"/>'
             f'<path d="M{x - 200},{y - 420} L{x},{y - 300} L{x + 200},{y - 420}" fill="#a8824a" stroke="{INK}" stroke-width="5"/>'
             f'<rect x="{x - 200}" y="{y - 40}" width="400" height="60" fill="#c4281f" opacity=".85"/>'
             f'<text x="{x}" y="{y + 2}" font-family="{FONT}" font-weight="900" font-size="30" fill="#fff" text-anchor="middle" letter-spacing="3">NIÊM PHONG</text></g>')
    if t > .6: o.append(_tag(x, y + 180, sh.get('tag1', 'VẬT CHỨNG SỐ 01'), sh.get('tag2', '')))
    if sh.get('stamp'): o.append(stamp(x, y - 160, sh['stamp'], t - float(sh.get('stamp_at', 2.5)), rot=-12, fs=56))
    return ''.join(o)


def dna_insert(t, sh):
    """ban ket luan giam dinh: 2 cot vach ADN (mau tren vat chung / mau doi chieu) khop nhau, dau xac nhan."""
    o = [_desk(t)]
    x, y = 540, 840
    o.append(f'<g transform="rotate(2 {x} {y})"><rect x="{x - 320}" y="{y - 350}" width="640" height="700" fill="#f1ead8" stroke="{INK}" stroke-width="5"/>'
             f'<text x="{x}" y="{y - 290}" font-family="{FONT}" font-weight="900" font-size="38" fill="#1f2a44" text-anchor="middle">KẾT LUẬN GIÁM ĐỊNH</text>'
             + _scribble(x - 270, y - 245, 540, 21, n=1, gap=40))
    r = random.Random(8); bands = [r.uniform(0, 1) for _ in range(11)]
    for c, (lx, lab) in enumerate(((x - 150, sh.get('l1', 'MẪU TRÊN VẬT CHỨNG')), (x + 150, sh.get('l2', 'MẪU ĐỐI CHIẾU')))):
        o.append(f'<rect x="{lx - 90}" y="{y - 200}" width="180" height="420" fill="#1a2028" stroke="{INK}" stroke-width="4"/>'
                 f'<text x="{lx}" y="{y + 262}" font-family="{FONT}" font-weight="800" font-size="24" fill="#2a2a2a" text-anchor="middle">{esc(lab)}</text>')
        for k, b in enumerate(bands):
            ta = .3 + k * .12 + c * .06
            if t < ta: continue
            o.append(f'<rect x="{lx - 70}" y="{f_(y - 180 + b * 370)}" width="140" height="{8 + (k % 3) * 3}" rx="3" fill="#7ae0ff" opacity="{f_(.55 + .35 * ease((t - ta) / .3))}"/>')
    o.append('</g>')
    q = ease((t - float(sh.get('link_at', 2.4))) / .6)
    if q > 0:
        for b in bands[:6]:
            yy = y - 180 + b * 370 + 4
            o.append(f'<path d="M{x - 60},{f_(yy)} L{f_(x - 60 + 120 * q)},{f_(yy)}" stroke="{YEL}" stroke-width="4" stroke-dasharray="10 6"/>')
    if sh.get('stamp'): o.append(stamp(x, y + 10, sh['stamp'], t - float(sh.get('stamp_at', 3.2)), rot=-8, fs=64))
    return ''.join(o)


INSERTS.update({'dien_thoai': phone_insert, 'van_tay': fingerprint_insert, 'giay': shoe_insert, 'phong_bi': envelope_insert, 'adn': dna_insert})


def _tagw(x, y, l1, l2='', rot=-4, w=600, fs=28):
    """the vat chung rong hon (nhan dai)."""
    return (f'<g transform="rotate({rot} {x} {y})"><rect x="{x - w / 2}" y="{y - 50}" width="{w}" height="{110 if l2 else 70}" fill="#f4ecd6" stroke="{INK}" stroke-width="4"/>'
            f'<text x="{x - w / 2 + 22}" y="{y - 4}" font-family="DejaVu Sans Mono, monospace" font-weight="700" font-size="{fs}" fill="#1a1a1a">{esc(l1)}</text>'
            + (f'<text x="{x - w / 2 + 22}" y="{y + 38}" font-family="DejaVu Sans Mono, monospace" font-weight="700" font-size="{fs}" fill="#1a1a1a">{esc(l2)}</text>' if l2 else '') + '</g>')


def _glove(x, y, rot, col, cut=False, sc=1.0, edge='#d8d2c0'):
    """bao tay 5 ngon (nhin tu tren xuong). cut=True: mat mot manh o co tay (mep cat rang cua)."""
    g = [f'<g transform="translate({x} {y}) rotate({rot}) scale({sc})">']
    palm = 'M-110,40 C-120,-40 -100,-90 -80,-110 L80,-110 C100,-90 120,-40 110,40 L100,170 L-100,170 Z'
    g.append(f'<path d="{palm}" fill="{col}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>')
    for k, (fx, fl, a) in enumerate(((-82, 150, -10), (-30, 190, -3), (22, 200, 2), (72, 170, 8))):
        g.append(f'<rect x="{fx - 22}" y="{-110 - fl}" width="44" height="{fl + 20}" rx="22" fill="{col}" stroke="{INK}" stroke-width="6" transform="rotate({a} {fx} -110)"/>')
    g.append(f'<rect x="-190" y="-40" width="44" height="150" rx="22" fill="{col}" stroke="{INK}" stroke-width="6" transform="rotate(-38 -120 40)"/>')   # ngon cai
    for k in range(-4, 5): g.append(f'<path d="M{k * 24},-100 L{k * 24 + 6},160" stroke="{edge}" stroke-width="2" opacity=".5"/>')   # vet det vai
    if cut:   # vung co tay bi cat: phu mau ban + mep rang cua
        zz = ' '.join(f'L{-100 + k * 20},{90 + (12 if k % 2 else 0)}' for k in range(11))
        g.append(f'<path d="M-104,90 {zz} L104,180 L-104,180 Z" fill="#3a2c22"/>'
                 f'<path d="M-104,90 {zz}" stroke="{INK}" stroke-width="4" fill="none"/>')
    else:
        g.append(f'<path d="M-100,150 L100,150" stroke="{INK}" stroke-width="4" opacity=".6"/>')
    g.append('</g>')
    return ''.join(g)


def glove_insert(t, sh):
    """gang tay tai hien truong: doi gang cao su vang + doi gang vai bi cat mot phan (khong ve hung khi).
    sh['match']=True: manh gang vai thu o noi o hai chi em truot vao vung bi cat, khung vang 'KHOP'."""
    o = [_desk(t)]
    if not sh.get('match'):
        o.append(_glove(330, 820, -12, '#e0a83a', sc=.95, edge='#c8902a'))
        o.append(_glove(760, 860, 10, '#ece6d6', cut=True, sc=1.0))
        for k, (ex, lab) in enumerate(((330, '1'), (760, '2'))):
            if t > .4 + k * .4: o.append(f'<path d="M{ex - 34},1190 L{ex},1130 L{ex + 34},1190 Z" fill="{YEL}" stroke="{INK}" stroke-width="5"/><text x="{ex}" y="1180" font-family="{FONT}" font-weight="900" font-size="32" fill="{INK}" text-anchor="middle">{lab}</text>')
    else:
        o.append(_glove(540, 800, 0, '#ece6d6', cut=True, sc=1.15))
        q = ease((t - 1.2) / 1.6)
        fx, fy = 540, 800 + 1.15 * 135 + 260 * (1 - q)
        zz = ' '.join(f'L{-100 + k * 20},{90 + (12 if k % 2 else 0)}' for k in range(11))
        o.append(f'<g transform="translate(540 {f_(fy - 1.15 * 135 + (1.15 * 0))}) scale(1.15)" opacity="{f_(.55 + .45 * q)}"><path d="M-104,90 {zz} L104,180 L-104,180 Z" fill="#d8d0bc" stroke="{INK}" stroke-width="5"/>'
                 f'<path d="M-100,150 L100,150" stroke="{INK}" stroke-width="4" opacity=".6"/></g>')
        if q >= 1:
            o.append(f'<rect x="{540 - 135}" y="{800 + 1.15 * 80}" width="270" height="{1.15 * 110}" fill="none" stroke="{YEL}" stroke-width="6" stroke-dasharray="14 8"/>')
    if t > .8: o.append(_tagw(540, 560, sh.get('tag1', 'GĂNG CAO SU'), sh.get('tag2', 'GĂNG VẢI · BỊ CẮT')))
    if sh.get('stamp'): o.append(stamp(540, 1120, sh['stamp'], t - float(sh.get('stamp_at', 3.0)), rot=-10, fs=70))
    return ''.join(o)


def hair_insert(t, sh):
    """dac ta khung cua phong tam: vai soi toc dai, manh dinh trong vet nau sam (da kho, khong loang, khong ghe ron);
    kinh lup quet toi, nhip gap + phong bi vat chung trong suot."""
    o = ['<rect x="-900" y="-500" width="2880" height="2900" fill="#c8c4b4"/>']
    for k in range(-8, 20): o.append(f'<path d="M{k * 120},-200 L{k * 120},2400" stroke="#b2ae9e" stroke-width="4"/>')   # gach men tuong
    for j in range(-2, 22): o.append(f'<path d="M-900,{j * 120} L1980,{j * 120}" stroke="#b2ae9e" stroke-width="4"/>')
    # khung cua go (chieu doc ben trai)
    o.append(f'<rect x="80" y="-200" width="150" height="2600" fill="#6a4a2e" stroke="{INK}" stroke-width="7"/><path d="M200,-200 L200,2400" stroke="#4a321e" stroke-width="5"/>')
    o.append('<rect x="-900" y="-500" width="980" height="2900" fill="#20262a"/>')   # trong cua toi
    # vet nau sam da kho (nho, gon)
    o.append(f'<path d="M260,840 C340,800 470,820 540,880 C600,930 560,1010 470,1000 C400,995 360,960 300,980 C250,990 230,900 260,840 Z" fill="#4a2218" opacity=".7"/>')
    # soi toc: duong cong manh, dai, xuat hien dan
    r = random.Random(12)
    for k in range(4):
        q = ease((t - .5 - k * .35) / 1.0)
        if q <= 0: continue
        x0 = 200 + k * 30; y0 = 700 + k * 40; d = f'M{x0},{y0}'
        pts = [(x0 + 90 * j, y0 + 60 * j + 40 * math.sin(j * 1.3 + k)) for j in range(1, 9)]
        n = max(1, int(len(pts) * q))
        for (px, py) in pts[:n]: d += f' T{f_(px)},{f_(py)}'
        o.append(f'<path d="{d}" stroke="#f4e6c0" stroke-width="9" fill="none" stroke-linecap="round" opacity=".35"/><path d="{d}" stroke="#0e0a08" stroke-width="5" fill="none" stroke-linecap="round"/>')
    # kinh lup quet
    q = ease((t - 1.4) / 2.2); mx = 300 + 260 * q; my = 760 + 140 * math.sin(q * 3.0)
    o.append(f'<circle cx="{f_(mx)}" cy="{f_(my)}" r="150" fill="#fff8e0" fill-opacity=".10" stroke="#2a2a2a" stroke-width="18"/>'
             f'<path d="M{f_(mx + 106)},{f_(my + 106)} l150,150" stroke="#3a2a1a" stroke-width="40" stroke-linecap="round"/>')
    # bien danh dau so 3 + thuoc do
    o.append(f'<path d="M760,1250 L800,1180 L840,1250 Z" fill="{YEL}" stroke="{INK}" stroke-width="5"/><text x="800" y="1240" font-family="{FONT}" font-weight="900" font-size="38" fill="{INK}" text-anchor="middle">3</text>')
    o.append(f'<g transform="translate(260 1150)"><rect width="400" height="34" fill="#e8dcb4" stroke="{INK}" stroke-width="3"/>'
             + ''.join(f'<path d="M{k * 20},0 l0,{14 if k % 5 else 24}" stroke="{INK}" stroke-width="2"/>' for k in range(21)) + '</g>')
    if t > 1.0: o.append(_tagw(560, 560, sh.get('tag1', 'TÓC DÀI · MỀM · MẢNH'), sh.get('tag2', 'DÍNH TRONG VỆT MÁU'), rot=-3))
    if sh.get('stamp'): o.append(stamp(560, 1080, sh['stamp'], t - float(sh.get('stamp_at', 3.0)), rot=-10, fs=60))
    return ''.join(o)


def cv_insert(t, sh):
    """bo ho so xin viec: bia ho so + so yeu ly lich (o anh 3x4 trong) + don xin viec; dau 'CAI CO'."""
    o = [_desk(t)]
    # bia ho so (giay bia vang)
    o.append(f'<g transform="rotate(6 640 820)"><rect x="380" y="420" width="520" height="760" rx="8" fill="#d8b86a" stroke="{INK}" stroke-width="6"/>'
             f'<rect x="440" y="500" width="400" height="90" fill="#f2e8c8" stroke="{INK}" stroke-width="4"/>'
             f'<text x="640" y="560" font-family="{FONT}" font-weight="900" font-size="44" fill="#7a1f1a" text-anchor="middle">HỒ SƠ XIN VIỆC</text>'
             + _scribble(450, 660, 380, 31, n=3, gap=50) + '</g>')
    # so yeu ly lich truot ra
    q = ease((t - .5) / .8); dx = -160 * q
    o.append(f'<g transform="translate({f_(dx)} {f_(40 * q)}) rotate(-5 420 860)"><rect x="160" y="480" width="520" height="720" fill="#f1ead8" stroke="{INK}" stroke-width="5"/>'
             f'<text x="420" y="560" font-family="{FONT}" font-weight="900" font-size="38" fill="#1f2a44" text-anchor="middle">SƠ YẾU LÝ LỊCH</text>'
             f'<rect x="200" y="600" width="120" height="160" fill="#e2dccb" stroke="{INK}" stroke-width="4"/><text x="260" y="690" font-family="{FONT}" font-weight="800" font-size="26" fill="#8a8478" text-anchor="middle">3x4</text>'
             f'<text x="350" y="630" font-family="{FONT}" font-weight="800" font-size="24" fill="#2a2a2a">Họ tên:</text>' + _scribble(440, 622, 200, 41) +
             f'<text x="350" y="690" font-family="{FONT}" font-weight="800" font-size="24" fill="#2a2a2a">Năm sinh:</text>' + _scribble(470, 682, 160, 43) +
             _scribble(200, 820, 440, 47, n=6, gap=52) + '</g>')
    if sh.get('stamp'): o.append(stamp(500, 980, sh['stamp'], t - float(sh.get('stamp_at', 3.0)), rot=-12, fs=90))
    return ''.join(o)


INSERTS.update({'gang_tay': glove_insert, 'soi_toc': hair_insert, 'ho_so': cv_insert})


def bike_insert(t, sh):
    """03/12 CCK Cat Tuong: can chiec xe tay ga bo tren via he dem – o khoa con cam chia (lap lanh), tui xach treo moc, the tag1/tag2."""
    import canh_cck as K
    o = ['<rect x="-900" y="-500" width="2880" height="2900" fill="#22252c"/>']
    for k in range(-12, 30): o.append(f'<path d="M-900,{k * 70} L1980,{k * 70 + 40}" stroke="#2c3038" stroke-width="4"/>')
    o.append('<circle cx="560" cy="600" r="520" fill="#ffd98a" opacity=".07" filter="url(#n3glow)"/>')
    o.append(K.lead(380, 1080, 2.3))
    gl = .5 + .5 * math.sin(t * 3.2)
    o.append(f'<circle cx="{f_(380 + 2.3 * 114)}" cy="{f_(1080 - 2.3 * 170)}" r="{f_(10 + 8 * gl)}" fill="#fff6c8" opacity="{f_(.5 + .4 * gl)}"/>')
    if sh.get('tag1'): o.append(_tagw(560, 600, sh['tag1'], sh.get('tag2', ''), rot=-3))
    if sh.get('stamp'): o.append(stamp(560, 1180, sh['stamp'], t - float(sh.get('stamp_at', 2.5)), rot=-10, fs=76))
    return ''.join(o)


INSERTS.update({'xe_may': bike_insert})

def car_interior_insert(t, sh):
    """04/12 CCK Hai Duong: can noi that o to bo lau – kinh lai phu bui + la kho, vo lang, taplo; GIA camera hanh trinh tren kinh TRONG,
    day sac lung lang; vet lau chui loang tren taplo (khan). tag1/tag2, stamp. Khong ve mau."""
    o = ['<rect x="-900" y="-500" width="2880" height="2900" fill="#1a1c20"/>']
    # kinh chan gio: canh ngoai (cay, toa nha mo) + bui + la
    o.append('<path d="M-200,140 L1280,140 L1180,760 L-100,760 Z" fill="#7e8c92"/>')
    o.append('<rect x="-200" y="140" width="1480" height="260" fill="#a8b4b6" opacity=".7"/>')
    for k, x in enumerate((60, 520, 900)): o.append(f'<rect x="{x}" y="{250 - k * 20}" width="200" height="520" fill="#8a9296" opacity=".6"/>')
    o.append('<circle cx="300" cy="470" r="150" fill="#5a7a4a" opacity=".6"/><circle cx="820" cy="430" r="120" fill="#5a7a4a" opacity=".55"/>')
    o.append('<path d="M-200,140 L1280,140 L1180,760 L-100,760 Z" fill="#c8b890" opacity=".42"/>')
    r = random.Random(12)
    for k in range(22):
        lx, ly = r.uniform(-80, 1160), r.uniform(160, 740)
        o.append(f'<ellipse cx="{f_(lx)}" cy="{f_(ly)}" rx="{f_(r.uniform(12, 22))}" ry="8" fill="{r.choice(("#8a6a3a", "#a8803e", "#6e5a32"))}" transform="rotate({f_(r.uniform(-50, 50))} {f_(lx)} {f_(ly)})" opacity=".85"/>')
    o.append('<path d="M-200,140 L1280,140" stroke="#0e0f12" stroke-width="60"/><path d="M-100,760 L1180,760" stroke="#0e0f12" stroke-width="30"/>'
             '<path d="M-200,140 L-100,760 M1280,140 L1180,760" stroke="#0e0f12" stroke-width="50"/>')
    # guong chieu hau + GIA camera trong
    o.append('<rect x="500" y="170" width="16" height="70" fill="#2a2a2e"/><rect x="400" y="232" width="220" height="64" rx="16" fill="#2a2c30" stroke="#0a0a0a" stroke-width="5"/>')
    o.append('<rect x="660" y="176" width="110" height="40" rx="8" fill="#3a3c40" stroke="#0a0a0a" stroke-width="4"/><rect x="690" y="214" width="50" height="22" fill="#2a2c30"/>')
    sw = 10 * math.sin(t * 1.1)
    o.append(f'<path d="M715,236 Q{f_(730 + sw)},330 {f_(700 + sw)},430" stroke="#111" stroke-width="7" fill="none"/><rect x="{f_(688 + sw)}" y="426" width="24" height="34" rx="4" fill="#444"/>')
    gl = .5 + .5 * math.sin(t * 2.4)
    o.append(f'<circle cx="715" cy="196" r="{f_(70 + 10 * gl)}" fill="none" stroke="#f0c95a" stroke-width="6" opacity="{f_(.45 + .4 * gl)}" stroke-dasharray="14 10"/>')
    # taplo + vet lau
    o.append('<path d="M-900,760 Q540,700 1980,760 L1980,2400 L-900,2400 Z" fill="#26282c" stroke="#0a0a0a" stroke-width="6"/>')
    for k in range(6):
        o.append(f'<path d="M{100 + k * 140},{820 + (k % 2) * 30} q60,-30 130,0 q60,30 120,0" stroke="#4a4c52" stroke-width="18" fill="none" opacity=".45" stroke-linecap="round"/>')
    # vo lang
    o.append('<circle cx="250" cy="1250" r="330" fill="none" stroke="#151618" stroke-width="56"/><circle cx="250" cy="1250" r="90" fill="#1c1d20" stroke="#0a0a0a" stroke-width="6"/>'
             '<path d="M160,1250 L-60,1250 M340,1250 L560,1250 M250,1340 L250,1560" stroke="#151618" stroke-width="44"/>')
    o.append('<rect x="760" y="900" width="300" height="180" rx="16" fill="#101114" stroke="#0a0a0a" stroke-width="6"/><rect x="782" y="920" width="256" height="140" rx="8" fill="#1a2430"/>')
    if sh.get('tag1'): o.append(_tagw(560, 600 if sh.get('tag_hi') else 1060, sh['tag1'], sh.get('tag2', ''), rot=-3))
    if sh.get('stamp'): o.append(stamp(560, 1240, sh['stamp'], t - float(sh.get('stamp_at', 2.5)), rot=-10, fs=70))
    return ''.join(o)


def forum_insert(t, sh):
    """04/12: dien thoai cam tay hien bai dang dien dan o to: anh xe SUV do phu bui + dong chu (sh['post'] toi da 3 dong), so binh luan tang dan."""
    import canh_cck as K
    o = [_desk(t), '<rect x="-900" y="-500" width="2880" height="2900" fill="#05080e" opacity=".35"/>']
    x, y = 540, 820
    o.append(f'<circle cx="{x}" cy="{y}" r="460" fill="#9ad0ff" opacity=".08" filter="url(#n3glow)"/>')
    o.append(f'<rect x="{x - 260}" y="{y - 470}" width="520" height="940" rx="50" fill="#15171a" stroke="{INK}" stroke-width="8"/>'
             f'<rect x="{x - 236}" y="{y - 430}" width="472" height="860" rx="20" fill="#f2f2ee"/>'
             f'<rect x="{x - 236}" y="{y - 430}" width="472" height="70" rx="20" fill="#2e5a8a"/>'
             f'<text x="{x - 210}" y="{y - 382}" font-family="{FONT}" font-weight="900" font-size="30" fill="#fff">DIỄN ĐÀN Ô TÔ</text>'
             f'<circle cx="{x - 196}" cy="{y - 310}" r="24" fill="#8a9aa8"/><rect x="{x - 160}" y="{y - 326}" width="170" height="14" rx="6" fill="#4a4a4a"/><rect x="{x - 160}" y="{y - 302}" width="110" height="10" rx="5" fill="#9a9a9a"/>')
    lines = sh.get('post', ['CỤ CHỦ XE CX5 Ở ĐÂU?', 'XE ĐỖ RẤT LÂU RỒI', 'KHÔNG THẤY DI CHUYỂN'])
    for k, ln in enumerate(lines):
        ta = .3 + k * .45
        if t < ta: continue
        q = min(1, (t - ta) / .4); n = int(len(ln) * q)
        o.append(f'<text x="{x - 210}" y="{y - 230 + k * 46}" font-family="{FONT}" font-weight="800" font-size="30" fill="#1a1a1a">{esc(ln[:n])}</text>')
    # anh xe trong bai
    o.append(f'<rect x="{x - 214}" y="{y - 80}" width="428" height="300" fill="#b8b4a8" stroke="#888" stroke-width="2"/>'
             f'<rect x="{x - 214}" y="{y - 80}" width="428" height="150" fill="#c8ccc8"/>')
    o.append(f'<g transform="translate({x} {y + 150}) scale(.6)">' + K.suv(0, 0, 1.0, dust=1.0) + '</g>')
    nb = int(min(99, 3 + t * 9))
    o.append(f'<path d="M{x - 210},{y + 290} l40,0 l0,26 l-30,0 l-10,10 Z" fill="#6a7a8a"/><text x="{x - 156}" y="{y + 314}" font-family="{FONT}" font-weight="700" font-size="28" fill="#4a4a4a">{nb} bình luận</text>')
    if sh.get('tag1'): o.append(_tagw(560, 1320, sh['tag1'], sh.get('tag2', ''), rot=-3))
    return ''.join(o)


INSERTS.update({'o_to': car_interior_insert, 'dien_dan': forum_insert})




def insert_beat(sh, t, d):
    fn = INSERTS.get(sh.get('prop', 'ket_sat'), safe_insert)
    return fn(t, sh), (1.0, 540, 960), 0.0, 0.0


def ev_label(txt, q, y=1262):
    """man hinh: nhan vat chung 'CHIEC KET SAT' (nen den, chu vang)."""
    if not txt or q <= 0: return ''
    t = esc(txt.upper()); fs = 50; bw = fs * .70 * len(t) + 70
    op = min(1.0, q / .25)
    return (f'<g opacity="{f_(op)}"><rect x="{f_(540 - bw / 2)}" y="{f_(y - fs - 26)}" width="{f_(bw)}" height="{fs + 44}" rx="10" fill="#0d0f12" stroke="#3a3a3a" stroke-width="2"/>'
            f'<text x="540" y="{f_(y - 4)}" font-family="{FONT}" font-weight="900" font-size="{fs}" fill="#f0c95a" text-anchor="middle" letter-spacing="2">{t}</text></g>')


CARD_TOP = 430    # the chu nam o vung tren khung (duoi nhan ho so), xa phu de


def cards_overlay(sh, t, top_y, at_fn):
    """the chu cua canh (cards) ve o lop MAN HINH, vung tren khung, xep tu tren xuong (khong bi may quay cat). Toi da 2 the moi nhat."""
    cds = []
    for k, cd in enumerate(sh.get('cards', [])):
        ta = at_fn(sh, int(cd.get('at', k)))
        if t >= ta: cds.append((ta, cd))
    cds = cds[-2:]; o = []; y = top_y + 44 + 40
    for ta, cd in cds:
        txt = esc(cd['t'].upper()); fs = 44; bw = fs * .70 * len(txt) + 60; q = ease((t - ta) / .25)
        red = cd.get('col', '').lower() in ('#c4281f', '#b3241c')
        bg = '#a8231b' if red else '#0d0f12'; fg = '#fff' if red else '#f0c95a'
        sc = 1.12 - .12 * q
        o.append(f'<g opacity="{f_(q)}" transform="translate(540 {f_(y - 34)}) scale({f_(sc)}) translate(-540 {f_(-(y - 34))})">'
                 f'<rect x="{f_(540 - bw / 2)}" y="{f_(y - fs - 30)}" width="{f_(bw)}" height="{fs + 40}" rx="10" fill="{bg}" opacity=".92"/>'
                 f'<text x="540" y="{f_(y - 12)}" font-family="{FONT}" font-weight="900" font-size="{fs}" fill="{fg}" text-anchor="middle" letter-spacing="1">{txt}</text></g>')
        y += fs + 56
    return ''.join(o)


# ---------------- chu tren man hinh ----------------
def header(sp, tt, big_until=2.6):
    """tieu de to 2-3 s dau, sau do thu thanh nhan nho goc tren 'HO SO VU AN • P1'."""
    part = sp.get('part_tag') or sp.get('badge', '').replace('PHẦN ', 'P')
    small = esc(f'HỒ SƠ VỤ ÁN  •  {part}')
    if tt >= big_until:
        q = min(1.0, (tt - big_until) / .35)
        return (f'<g opacity="{f_(q)}"><rect x="84" y="286" width="6" height="40" fill="#c4281f"/>'
                f'<text x="104" y="318" font-family="{FONT}" font-weight="700" font-size="32" fill="{IVORY}" letter-spacing="3" opacity=".9">{small}</text></g>')
    ser = esc(sp.get('series', '')); fs = 60 if len(ser) <= 22 else max(42, int(60 * 22 / len(ser)))
    op = 1.0 if tt < big_until - .3 else max(0.0, (big_until - tt) / .3)
    return (f'<g opacity="{f_(op)}"><rect x="0" y="300" width="{W}" height="170" fill="#0b0d10" opacity=".72"/><rect x="0" y="466" width="{W}" height="4" fill="#c4281f"/>'
            f'<text x="540" y="{f_(318 + fs)}" font-family="{FONT}" font-weight="900" font-size="{fs}" fill="{IVORY}" text-anchor="middle" letter-spacing="2">{ser}</text>'
            f'<text x="540" y="448" font-family="{FONT}" font-weight="700" font-size="30" fill="#f0c95a" text-anchor="middle" letter-spacing="4">{small}</text></g>')


def scene_label(txt, q):
    """nhan canh (gio, dia diem) kieu dau may danh chu, goc trai duoi nhan ho so."""
    if not txt or q <= 0: return ''
    op = min(1.0, q / .25) * (1.0 if q < 2.0 else max(0.0, (2.4 - q) / .4))
    if op <= 0: return ''
    return (f'<g opacity="{f_(op)}"><text x="104" y="372" font-family="DejaVu Sans Mono, monospace" font-weight="700" font-size="34" fill="#f0c95a" letter-spacing="1">'
            f'{esc(txt.upper())}</text></g>')


SUB_BOT = 1438      # day phu de (tren vung app che 1460)


def _keys(sp):
    ks = [k.lower() for k in sp.get('keys', [])]
    return sorted(ks, key=lambda s: -len(s))


def sub(txt, cur, tv, sp, split_lines, word_times, JN):
    """phu de: trang nga, tu dang doc VANG, tu khoa dam vang. Toi da 2 dong, 5-8 chu/dong."""
    fs = 56; maxc = 26
    lines = split_lines(txt, maxc)
    while max(len(l) for l in lines) * fs * .56 > 860 and fs > 44: fs -= 2
    lh = fs * 1.24; y0 = SUB_BOT - lh * len(lines)
    allw = txt.split()
    # danh dau tu khoa: so, ten rieng (chu hoa khong dau cau), cum tu khoa cua spec (vat chung)
    key = set(); start = True
    for i, w in enumerate(allw):
        core = w.replace(JN, ' ').strip('.,!?…:;"“”()')
        if re.search(r'\d', core) or (core[:1].isupper() and not start): key.add(i)
        start = w.endswith(('.', '!', '?', ':', '"', '“'))
    low = [w.replace(JN, ' ').strip('.,!?…:;"“”()').lower() for w in allw]
    for k in _keys(sp):
        kw = k.split(); n = len(kw)
        for i in range(len(low) - n + 1):
            if low[i:i + n] == kw: key.update(range(i, i + n))
    ci = -1
    if cur is not None and tv is not None:
        wt = word_times(allw, cur[0], cur[1]); ci = max([i for i, t0 in enumerate(wt) if t0 <= tv] or [-1])
    out = []; wi = 0
    for j, ln in enumerate(lines):
        spans = []
        for w in ln.split(' '):
            i_ = wi; wi += 1; ww = esc(w.replace(JN, ' '))
            if i_ == ci: spans.append(f'<tspan fill="{YEL}" font-weight="900">{ww}</tspan>')
            elif i_ in key: spans.append(f'<tspan fill="{YEL}" font-weight="900">{ww}</tspan>')
            else: spans.append(f'<tspan fill="{IVORY}">{ww}</tspan>')
        out.append(f'<text xml:space="preserve" x="540" y="{f_(y0 + fs + j * lh)}" font-family="{FONT}" font-weight="700" font-size="{fs}" text-anchor="middle" '
                   f'stroke="#050608" stroke-width="{f_(fs * .14)}" stroke-linejoin="round" paint-order="stroke">{" ".join(spans)}</text>')
    return ''.join(out)


def sub_top(txt, split_lines):
    if not txt: return H
    lines = split_lines(txt, 26); return SUB_BOT - 56 * 1.24 * len(lines) - 16


def end_screen(q, txt='CÒN TIẾP'):
    """man cuoi: chi chu CON TIEP (khong doc). Phan cuoi series: txt='HẾT'."""
    if q <= 0: return ''
    o = [f'<rect width="{W}" height="{H}" fill="#050608" opacity="{f_(min(1, .92 * q))}"/>']
    if q > .35:
        a = min(1.0, (q - .35) / .4)
        o.append(f'<text x="540" y="990" font-family="{FONT}" font-weight="900" font-size="120" fill="{IVORY}" text-anchor="middle" letter-spacing="10" opacity="{f_(a)}">{esc(txt)}</text>'
                 f'<rect x="{f_(540 - 160 * a)}" y="1040" width="{f_(320 * a)}" height="6" fill="#c4281f"/>')
    return ''.join(o)


def install(Mod):
    """Mod = ksc_svg. Goi sau rn_chars.install + canh_vn.install."""
    global M
    M = Mod
    import vh_svg, bian_svg
    if not getattr(vh_svg.ch, '_n3', False):
        f = wrap_ch(vh_svg.ch); f._n3 = True; vh_svg.ch = f; bian_svg.ch = f
    ob = Mod.beat
    if not getattr(ob, '_n3', False):
        def beat(sh, t, d):
            LIGHT[:] = list(light_of(sh))
            if sh.get('type') == 'insert': return insert_beat(sh, t, d)
            w, c, s, fl = ob({k: v for k, v in sh.items() if k != 'cards'} if sh.get('type') == 'stage' else sh, t, d)   # the chu (stage) ve o lop man hinh
            lx, ly, kind = light_of(sh)
            if kind == 'bong' and not sh.get('no_lamp'): w = w + lamp_world(lx, ly, t)
            return w, c, s, fl
        beat._n3 = True; Mod.beat = beat
