"""Nhan vat LICH SU VIET NAM co chan (chu chot 29/11/2026, theo HISTORY_MASTER_SKILL): phong cach Dong Ho
(mau phang, net muc mem ma dut khoat, ma hong, giay do) + rig khop (co, vai, khuyu, hong, goi, co chan).
Ty le: dau+co 25%, than 35%, chan 40% chieu cao; tay ~37%; vai rong ~1,7 lan dau.
Cung chu ky ham voi ksc_chars.character -> moi canh cu (stage, tran, cung dinh) dung duoc ngay khi install().

Cau hinh nhan vat (CHARS[id]): tag, skin, hair, outfit, outfit2, trim, pant, cut ('robe'|'tunic'|'armor'),
hat ('bun'|'band'|'mien'|'khan'|'tru'|'mu_la'|'tocdai'|'bald'), hat_col, beard ('long'|'ria'|None), build ('vua'|'vo'|'van'|'linh'|'dan'|'gia'|'nu'|'tre'),
face ('tron'|'vuong'|'dai'|'gay'), brow ('ram'|'manh'), cape, tattoo (chu nho tren canh tay), mark ('seo'|'not_ruoi'|'ban'), period.
"""
import math

INK = '#2a211b'
PAPER = '#E8D9B7'
GOLD = '#C5A059'
SON = '#8F3029'
CHEEK = '#d9735f'
EXPRS = ('neutral', 'happy', 'angry', 'worried', 'sad', 'determined', 'surprised', 'thinking', 'tired', 'stern',
         'shout', 'laugh', 'smirk', 'fear', 'cry', 'suspicious', 'pain', 'proud')
ALIAS = {'normal': 'neutral', 'scared': 'worried', 'sleep': 'tired', 'sad2': 'sad'}

# the hinh theo vai (ty le chieu ngang)
BUILD = {'vua': dict(sh=1.0, waist=.74, stoop=0), 'vo': dict(sh=1.14, waist=.72, stoop=0), 'van': dict(sh=.86, waist=.7, stoop=0),
         'linh': dict(sh=.98, waist=.68, stoop=0), 'dan': dict(sh=.9, waist=.7, stoop=0), 'gia': dict(sh=.86, waist=.74, stoop=9),
         'nu': dict(sh=.84, waist=.6, stoop=0), 'tre': dict(sh=.8, waist=.76, stoop=0)}

CHARS = {
    # --- Ly 1077 (pilot Nhu Nguyet) ---
    'lythuongkiet': dict(tag='LÝ THƯỜNG KIỆT', period='LY', skin='#e6b088', hair='#1b1511', outfit='#8F3029', outfit2='#6b2019', trim=GOLD,
                         pant='#3b3028', cut='armor', hat='tru', hat_col='#6a5a3a', beard='long', build='vo', face='vuong', brow='ram', cape='#284A59'),
    'ban_ly': dict(tag='BẠN', period='LY', skin='#e2ae80', hair='#140f0c', outfit='#79553B', outfit2='#5a3e2a', trim='#8F3029',
                   pant='#45594C', cut='tunic', hat='band', hat_col='#c4281f', build='linh', face='tron', mark='ban'),
    'ban_tran': dict(tag='BẠN', period='TRAN', skin='#e2ae80', hair='#140f0c', outfit='#6a5534', outfit2='#4c3c24', trim='#c4281f',
                     pant='#3b3028', cut='tunic', hat='band', hat_col='#c4281f', build='linh', face='tron', mark='ban', tattoo='SÁT THÁT'),
    'ban_1954': dict(tag='BẠN', period='1954', skin='#e2ae80', hair='#140f0c', outfit='#5e6b3c', outfit2='#434d2a', trim='#434d2a',
                     pant='#5e6b3c', cut='tunic', hat='mu_la', hat_col='#7a7a46', build='linh', face='tron', mark='ban'),
    'vua_ly': dict(tag='VUA LÝ', period='LY', skin='#ecbc94', hair='#140f0c', outfit='#d9a52a', outfit2='#a87a18', trim='#8F3029',
                   pant='#6b2019', cut='robe', hat='mien', hat_col='#2a211b', build='vua', face='dai', brow='manh'),
    'vanquan': dict(tag='VĂN QUAN', period='LY', skin='#e8b890', hair='#1b1511', outfit='#284A59', outfit2='#1d3644', trim=GOLD,
                    pant='#1d3644', cut='robe', hat='khan', hat_col='#1b1511', beard='ria', build='van', face='gay', brow='manh'),
    'giatoc': dict(tag='CỤ GIÀ', period='LY', skin='#d8a47c', hair='#e8e4da', outfit='#79553B', outfit2='#5a3e2a', trim='#45594C',
                   pant='#5a3e2a', cut='tunic', hat='khan', hat_col='#5a4a3a', beard='long', beard_col='#eeeae0', build='gia', face='dai'),
    'nutuong': dict(tag='NỮ TƯỚNG', period='LY', skin='#f0c49c', hair='#140f0c', outfit='#45594C', outfit2='#33433a', trim=GOLD,
                    pant='#33433a', cut='armor', hat='tocdai', build='nu', face='tron', brow='manh', cape='#8F3029'),
    'dongdoi_ly': dict(tag='ĐỒNG ĐỘI', period='LY', skin='#d9a070', hair='#140f0c', outfit='#5a6a44', outfit2='#3e4a2e', trim='#8F3029',
                       pant='#5a3e2a', cut='tunic', hat='khan', hat_col='#3a3a2a', build='linh', face='dai', brow='ram'),
    'me_ly': dict(tag='MẸ', period='LY', skin='#e6b28a', hair='#140f0c', outfit='#5a3e2a', outfit2='#45301f', trim='#8F3029',
                  pant='#3b3028', cut='tunic', hat='khan', hat_col='#3a2a1e', build='nu', face='tron'),
    'quachquy': dict(tag='QUÁCH QUỲ', period='TONG', skin='#e6b48c', hair='#140f0c', outfit='#3a3a42', outfit2='#2a2a30', trim='#C5A059',
                     pant='#2a2a30', cut='armor', hat='tru', hat_col='#5a4a2a', beard='long', build='vo', face='dai', brow='ram', cape='#6b2019'),
    'nguyenhue': dict(tag='NGUYỄN HUỆ', period='TAYSON', skin='#dca476', hair='#140f0c', outfit='#7a2a1a', outfit2='#5a1e12', trim=GOLD,
                      pant='#3b3028', cut='armor', hat='khan', hat_col='#c4281f', beard='ria', build='vo', face='vuong', brow='ram', cape='#c4281f'),
    'quangtrung': dict(tag='QUANG TRUNG', period='TAYSON', skin='#dca476', hair='#140f0c', outfit='#c9a227', outfit2='#a8861e', trim='#8F3029',
                       pant='#3b3028', cut='robe', hat='mien', hat_col='#2a2a2a', beard='ria', build='vua', face='vuong', brow='ram'),
    'chieutang': dict(tag='CHIÊU TĂNG', period='XIEM', skin='#d9a070', hair='#140f0c', outfit='#2a3a6a', outfit2='#1e2a4e', trim=GOLD,
                      pant='#1e2a4e', cut='armor', hat='tru', hat_col='#c9a227', build='vo', face='tron', brow='manh', cape='#6b2019'),
    'linhts': dict(tag='LÍNH TÂY SƠN', period='TAYSON', skin='#d9a070', hair='#140f0c', outfit='#3a3a2e', outfit2='#2a2a20', trim='#c4281f',
                   pant='#3a3a2e', cut='tunic', hat='band', hat_col='#c4281f', build='linh', face='dai'),
    'linhxiem': dict(tag='QUÂN XIÊM', period='XIEM', skin='#d9a070', hair='#140f0c', outfit='#2a3a6a', outfit2='#1e2a4e', trim='#c9a227',
                     pant='#1e2a4e', cut='tunic', hat='tru', hat_col='#c9a227', build='linh', face='tron'),
    'nguyenanh': dict(tag='NGUYỄN ÁNH', period='NGUYEN', skin='#e6b48c', hair='#140f0c', outfit='#3a5a7a', outfit2='#2a4258', trim=GOLD,
                      pant='#2a2a30', cut='robe', hat='khan', hat_col='#2a2a2a', build='van', face='tron', brow='manh'),
    'xiem_giap': dict(tag='QUÂN XIÊM', period='XIEM', skin='#d9a070', hair='#140f0c', outfit='#2a3a6a', outfit2='#1e2a4e', trim='#c9a227',
                      pant='#1e2a4e', cut='armor', hat='tru', hat_col='#c9a227', build='vo', face='vuong', brow='ram'),
    'ts_vai': dict(tag='LÍNH TÂY SƠN', period='TAYSON', skin='#c98e5e', hair='#140f0c', outfit='#5a4a34', outfit2='#463826', trim='#c4281f',
                   pant='#5a4a34', cut='tunic', hat='band', hat_col='#c4281f', build='dan', face='dai'),
    'dan_nam': dict(tag='NGƯỜI DÂN', period='TAYSON', skin='#d9a070', hair='#140f0c', outfit='#4a3a2a', outfit2='#3a2c20', trim='#4a3a2a',
                    pant='#3a2c20', cut='tunic', hat='khan', hat_col='#3a2c20', build='dan', face='tron'),
    # --- KSC ky 9 (30/11): Mac Dang Dung, vua Le cuoi, quan Minh. Moi nguoi 1 dau hieu: Mac = may ram + ria + khan/dai do; vua Le khac mat/rau ---
    'mac_tre': dict(tag='MẠC ĐĂNG DUNG', period='LE', skin='#d49a68', hair='#140f0c', outfit='#6a5a3a', outfit2='#4c3f28', trim='#c4281f',
                    pant='#3b3028', cut='tunic', hat='band', hat_col='#c4281f', build='vo', face='vuong', brow='ram', mark='not_ruoi'),
    'mac_linh': dict(tag='MẠC ĐĂNG DUNG', period='LE', skin='#d49a68', hair='#140f0c', outfit='#7a2a1a', outfit2='#5a1e12', trim=GOLD,
                     pant='#3b3028', cut='tunic', hat='band', hat_col='#c4281f', build='vo', face='vuong', brow='ram', beard='ria', mark='not_ruoi'),
    'mac_tuong': dict(tag='MẠC ĐĂNG DUNG', period='LE', skin='#d49a68', hair='#140f0c', outfit='#3e5a3a', outfit2='#2c4229', trim=GOLD,
                      pant='#2c2a22', cut='armor', hat='tru', hat_col='#7a2a1a', build='vo', face='vuong', brow='ram', beard='ria', mark='not_ruoi', cape='#c4281f'),
    'mac_vua': dict(tag='MẠC ĐĂNG DUNG', period='MAC', skin='#d49a68', hair='#140f0c', outfit='#c9a227', outfit2='#a8861e', trim='#c4281f',
                    pant='#6b2019', cut='robe', hat='mien', hat_col='#2a211b', build='vo', face='vuong', brow='ram', beard='ria', mark='not_ruoi'),
    'mac_hang': dict(tag='MẠC ĐĂNG DUNG', period='MAC', skin='#d49a68', hair='#140f0c', outfit='#d8cfb8', outfit2='#b8ae94', trim='#8a7a5a',
                     pant='#b8ae94', cut='robe', hat='bun', build='vo', face='vuong', brow='ram', beard='ria', mark='not_ruoi', rope=True),
    'mac_doanh': dict(tag='MẠC ĐĂNG DOANH', period='MAC', skin='#e2ae80', hair='#140f0c', outfit='#d9b13a', outfit2='#b08a22', trim='#284A59',
                      pant='#284A59', cut='robe', hat='mien', hat_col='#2a211b', build='vua', face='tron', brow='manh'),
    'le_uy_muc': dict(tag='LÊ UY MỤC', period='LE', skin='#ecbc94', hair='#140f0c', outfit='#d9a52a', outfit2='#a87a18', trim='#8F3029',
                      pant='#6b2019', cut='robe', hat='mien', hat_col='#2a211b', build='van', face='gay', brow='manh', mark='seo'),
    'le_tuong_duc': dict(tag='LÊ TƯƠNG DỰC', period='LE', skin='#f0c49c', hair='#140f0c', outfit='#e0b040', outfit2='#b88a20', trim='#45594C',
                         pant='#45594C', cut='robe', hat='mien', hat_col='#2a211b', build='vua', face='tron', beard='ria'),
    'le_chieu_tong': dict(tag='LÊ CHIÊU TÔNG', period='LE', skin='#ecbc94', hair='#140f0c', outfit='#d9a52a', outfit2='#a87a18', trim='#284A59',
                          pant='#284A59', cut='robe', hat='mien', hat_col='#2a211b', build='van', face='dai', brow='manh'),
    'le_cung_hoang': dict(tag='LÊ CUNG HOÀNG', period='LE', skin='#f0c49c', hair='#140f0c', outfit='#e8c050', outfit2='#c09a30', trim='#8F3029',
                          pant='#8F3029', cut='robe', hat='mien', hat_col='#2a211b', build='tre', face='tron'),
    'tuong_minh': dict(tag='TƯỚNG MINH', period='MINH', skin='#e6b48c', hair='#140f0c', outfit='#5a1a1a', outfit2='#3e1212', trim='#C5A059',
                       pant='#2a2a30', cut='armor', hat='tru', hat_col='#2a2a30', beard='long', build='vo', face='dai', brow='ram', cape='#2a2a30'),
    'quan_le': dict(tag='QUAN NHÀ LÊ', period='LE', skin='#e8b890', hair='#1b1511', outfit='#284A59', outfit2='#1d3644', trim=GOLD,
                    pant='#1d3644', cut='robe', hat='khan', hat_col='#1b1511', beard='long', build='van', face='gay', brow='manh'),
    'vua_minh': dict(tag='VUA MINH', period='MINH', skin='#f0c49c', hair='#140f0c', outfit='#e8c030', outfit2='#c09a20', trim='#c4281f',
                     pant='#c4281f', cut='robe', hat='mien', hat_col='#2a211b', beard='long', build='vua', face='dai', brow='manh'),
    'quan_minh': dict(tag='QUAN NHÀ MINH', period='MINH', skin='#e6b48c', hair='#140f0c', outfit='#7a1e1e', outfit2='#5a1414', trim=GOLD,
                      pant='#2a2a30', cut='robe', hat='khan', hat_col='#1b1511', beard='long', build='van', face='gay', brow='manh'),
    # --- KSC ky 9 (doi de tai 30/11): Le Nghi Dan 1459-1460 ---
    'nghidan': dict(tag='LÊ NGHI DÂN', period='LE', skin='#dca476', hair='#140f0c', outfit='#4a2a4a', outfit2='#341e34', trim=GOLD,
                    pant='#2a1e2a', cut='robe', hat='khan', hat_col='#c4281f', build='van', face='dai', brow='ram', mark='seo'),
    'nghidan_vua': dict(tag='LÊ NGHI DÂN', period='LE', skin='#dca476', hair='#140f0c', outfit='#c98a20', outfit2='#a06a14', trim='#4a2a4a',
                        pant='#4a2a4a', cut='robe', hat='mien', hat_col='#2a211b', build='van', face='dai', brow='ram', mark='seo'),
    'nghidan_be': dict(tag='NGHI DÂN', period='LE', skin='#f0c49c', hair='#140f0c', outfit='#e0b040', outfit2='#b88a20', trim='#c4281f',
                       pant='#c4281f', cut='robe', hat='band', hat_col='#C5A059', build='tre', face='tron'),
    'bangco_be': dict(tag='BANG CƠ', period='LE', skin='#f4ccA4', hair='#140f0c', outfit='#e8c050', outfit2='#c09a30', trim='#284A59',
                      pant='#284A59', cut='robe', hat='band', hat_col='#C5A059', build='tre', face='tron'),
    'nhantong': dict(tag='LÊ NHÂN TÔNG', period='LE', skin='#f0c49c', hair='#140f0c', outfit='#e8c050', outfit2='#c09a30', trim='#284A59',
                     pant='#284A59', cut='robe', hat='mien', hat_col='#2a211b', build='tre', face='tron'),
    'thaihau_anh': dict(tag='NGUYỄN THỊ ANH', period='LE', skin='#f0c49c', hair='#140f0c', outfit='#6a3a6a', outfit2='#4e2a4e', trim=GOLD,
                        pant='#4e2a4e', cut='robe', hat='tocdai', build='nu', face='dai', brow='manh'),
    'me_nghidan': dict(tag='MẸ NGHI DÂN', period='LE', skin='#e6b28a', hair='#140f0c', outfit='#7a6a5a', outfit2='#5a4e40', trim='#5a4e40',
                       pant='#5a4e40', cut='robe', hat='khan', hat_col='#3a2a1e', build='nu', face='tron'),
    'nguyenxi': dict(tag='NGUYỄN XÍ', period='LE', skin='#d8a47c', hair='#e8e4da', outfit='#3e5a3a', outfit2='#2c4229', trim=GOLD,
                     pant='#2c2a22', cut='armor', hat='tru', hat_col='#5a4a2a', beard='long', beard_col='#eeeae0', build='vo', face='vuong', brow='ram', cape='#8F3029'),
    'dinhliet': dict(tag='ĐINH LIỆT', period='LE', skin='#d49a68', hair='#140f0c', outfit='#5a3a2a', outfit2='#45301f', trim=GOLD,
                     pant='#2c2a22', cut='armor', hat='tru', hat_col='#3a3a42', beard='ria', build='vo', face='dai', brow='ram', cape='#284A59'),
    'tuthanh': dict(tag='LÊ THÁNH TÔNG', period='LE', skin='#ecbc94', hair='#140f0c', outfit='#d9a52a', outfit2='#a87a18', trim='#8F3029',
                    pant='#6b2019', cut='robe', hat='mien', hat_col='#2a211b', build='vua', face='vuong', brow='manh'),
    'su_minh': dict(tag='SỨ NHÀ MINH', period='MINH', skin='#e6b48c', hair='#140f0c', outfit='#2a4a6a', outfit2='#1e3650', trim=GOLD,
                    pant='#2a2a30', cut='robe', hat='khan', hat_col='#1b1511', beard='ria', build='van', face='tron', brow='manh'),
    'su_viet': dict(tag='SỨ ĐẠI VIỆT', period='LE', skin='#dca476', hair='#140f0c', outfit='#284A59', outfit2='#1d3644', trim=GOLD,
                    pant='#1d3644', cut='robe', hat='khan', hat_col='#1b1511', beard='ria', build='van', face='gay', brow='manh'),
    'linhtong': dict(tag='QUÂN TỐNG', period='TONG', skin='#e0b08a', hair='#140f0c', outfit='#4a4a52', outfit2='#34343a', trim='#7a7a82',
                     pant='#2a2a30', cut='armor', hat='tru', hat_col='#3a3a42', build='linh', face='vuong'),
}


def _f(v): return f'{v:.1f}'


def _pt(x, y, ang, L):
    """diem cuoi doan dai L, goc ang (do) tinh tu phuong thang dung xuong duoi, + quay theo huong nhin."""
    a = math.radians(ang)
    return x + math.sin(a) * L, y + math.cos(a) * L


def _limb(p0, p1, w0, w1, col, ow):
    """doan chi thon (capsule) co vien muc."""
    (x0, y0), (x1, y1) = p0, p1
    dx, dy = x1 - x0, y1 - y0; d = max(1e-3, math.hypot(dx, dy)); nx, ny = -dy / d, dx / d
    pts = [(x0 + nx * w0 / 2, y0 + ny * w0 / 2), (x1 + nx * w1 / 2, y1 + ny * w1 / 2), (x1 - nx * w1 / 2, y1 - ny * w1 / 2), (x0 - nx * w0 / 2, y0 - ny * w0 / 2)]
    d_ = 'M' + ' L'.join(f'{_f(a)},{_f(b)}' for a, b in pts) + 'Z'
    return (f'<path d="{d_}" fill="{col}" stroke="{INK}" stroke-width="{_f(ow)}" stroke-linejoin="round"/>'
            f'<circle cx="{_f(x0)}" cy="{_f(y0)}" r="{_f(w0 / 2)}" fill="{col}"/><circle cx="{_f(x1)}" cy="{_f(y1)}" r="{_f(w1 / 2)}" fill="{col}"/>')


def _ik(sx, sy, tx, ty, L1, L2, bend):
    """khop giua (khuyu/goi) cho 2 doan; bend = +1/-1 chieu gap."""
    dx, dy = tx - sx, ty - sy; d = max(1e-3, min(math.hypot(dx, dy), (L1 + L2) * .999))
    a = math.atan2(dy, dx); c = (L1 * L1 + d * d - L2 * L2) / (2 * L1 * d); c = max(-1, min(1, c))
    b = math.acos(c) * bend
    ex, ey = sx + math.cos(a + b) * L1, sy + math.sin(a + b) * L1
    ux, uy = (tx - sx), (ty - sy); ud = math.hypot(ux, uy) or 1
    hx, hy = sx + ux / ud * d, sy + uy / ud * d
    return (ex, ey), (hx, hy)


def pose_params(pose, ph, t):
    """tra ve goc chan (dui trai/phai, goi), do nghieng than, nhun. pose: stand|walk|run|march|kneel|command|draw|talk|sit"""
    s = math.sin(ph * 2 * math.pi)
    if pose in ('walk', 'march'):
        amp = 24 if pose == 'walk' else 30
        return dict(hipA=amp * s, hipB=-amp * s, kneeA=max(0, 38 * math.sin(ph * 2 * math.pi + 1.4)), kneeB=max(0, 38 * math.sin(ph * 2 * math.pi + 1.4 + math.pi)),
                    lean=3 if pose == 'walk' else 1, bob=abs(s) * .012, arm=amp * .9 * s)
    if pose == 'run':
        return dict(hipA=42 * s, hipB=-42 * s, kneeA=20 + max(0, 70 * math.sin(ph * 2 * math.pi + 1.2)), kneeB=20 + max(0, 70 * math.sin(ph * 2 * math.pi + 1.2 + math.pi)),
                    lean=12, bob=abs(s) * .025, arm=50 * s)
    if pose == 'kneel':
        return dict(hipA=80, hipB=-10, kneeA=82, kneeB=95, lean=4, bob=0, arm=0, kneel=True)
    if pose == 'sit':
        return dict(hipA=88, hipB=88, kneeA=88, kneeB=88, lean=0, bob=0, arm=0, sit=True)
    br = math.sin(t * 2 * math.pi / 3.0) * .004   # tho 3 giay
    return dict(hipA=4, hipB=-5, kneeA=2, kneeB=3, lean=0, bob=br, arm=0)


def _face(c, hx, hy, r, facing, expr, t, D):
    """mat Dong Ho: mat hanh nhan, mi tren dam, ma hong, mieng nho; 10 bieu cam."""
    expr = ALIAS.get(expr, expr)
    if expr not in EXPRS: expr = 'neutral'
    o = []; ow = r * .09
    ex1, ex2 = hx + facing * r * .08, hx + facing * r * .55
    ey = hy - r * .02
    blink = (t % 3.7) < .18 and expr not in ('surprised',)
    # ma hong (dau an Dong Ho)
    o.append(f'<ellipse cx="{_f(hx + facing * r * .5)}" cy="{_f(hy + r * .32)}" rx="{_f(r * .2)}" ry="{_f(r * .12)}" fill="{CHEEK}" opacity=".55"/>')
    # long may
    by_ = ey - r * .27
    tilt = {'angry': (.16, -.1), 'determined': (.1, -.04), 'stern': (.06, -.02), 'worried': (-.07, .05), 'sad': (-.06, .06),
            'surprised': (-.05, -.06), 'thinking': (.08, .06), 'tired': (0, .06),
            'shout': (.18, -.12), 'fear': (-.12, .08), 'cry': (-.1, .08), 'pain': (.12, .08), 'suspicious': (.12, .02), 'smirk': (-.04, -.06), 'proud': (-.02, -.05), 'laugh': (-.03, -.04)}.get(expr, (0, 0))
    bw = r * (.34 if c.get('brow') != 'ram' else .38); bt = ow * (1.5 if c.get('brow') == 'ram' else 1.0)
    for i, ex in enumerate((ex1, ex2)):
        k = 1 if i == 0 else 1
        inner_up = tilt[0] * r; outer = tilt[1] * r
        x0, x1 = ex - bw / 2, ex + bw / 2
        yi = by_ + (inner_up if i == 0 else 0) * (1 if facing > 0 else 1)
        if i == 1: o.append(f'<path d="M{_f(x0)},{_f(by_ + inner_up)} Q{_f(ex)},{_f(by_ - r * .1 + outer)} {_f(x1)},{_f(by_ + outer * 2)}" stroke="{INK}" stroke-width="{_f(bt)}" fill="none" stroke-linecap="round"/>')
        else: o.append(f'<path d="M{_f(x0)},{_f(by_ + outer * 2)} Q{_f(ex)},{_f(by_ - r * .1 + outer)} {_f(x1)},{_f(by_ + inner_up)}" stroke="{INK}" stroke-width="{_f(bt)}" fill="none" stroke-linecap="round"/>')
    # mat
    for ex in (ex1, ex2):
        if expr in ('laugh', 'proud'):
            o.append(f'<path d="M{_f(ex - r * .13)},{_f(ey + r * .03)} Q{_f(ex)},{_f(ey - r * .1)} {_f(ex + r * .13)},{_f(ey + r * .03)}" stroke="{INK}" stroke-width="{_f(ow * 1.2)}" fill="none" stroke-linecap="round"/>')
        elif expr in ('cry', 'pain'):
            if expr == 'pain':
                d_ = r * .12; o.append(f'<path d="M{_f(ex - d_)},{_f(ey - d_ * .6)} L{_f(ex + d_ * .4)},{_f(ey)} L{_f(ex - d_)},{_f(ey + d_ * .6)}" stroke="{INK}" stroke-width="{_f(ow * 1.1)}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
            else:
                o.append(f'<path d="M{_f(ex - r * .13)},{_f(ey)} Q{_f(ex)},{_f(ey + r * .08)} {_f(ex + r * .13)},{_f(ey)}" stroke="{INK}" stroke-width="{_f(ow * 1.1)}" fill="none" stroke-linecap="round"/>')
                tl = (t * .8) % 1
                o.append(f'<path d="M{_f(ex)},{_f(ey + r * .06)} q{_f(-r * .05)},{_f(r * .25)} 0,{_f(r * (.3 + .2 * tl))} q{_f(r * .05)},{_f(-r * .05)} 0,{_f(-r * (.3 + .2 * tl))}" fill="#9ec9e2" stroke="{INK}" stroke-width="{_f(ow * .6)}"/>')
        elif expr == 'suspicious':
            o.append(f'<path d="M{_f(ex - r * .15)},{_f(ey)} Q{_f(ex)},{_f(ey + r * .06)} {_f(ex + r * .15)},{_f(ey)}" fill="#fbf4e4" stroke="{INK}" stroke-width="{_f(ow)}"/>')
            o.append(f'<circle cx="{_f(ex + facing * r * .06)}" cy="{_f(ey + r * .015)}" r="{_f(r * .045)}" fill="{INK}"/>')
            o.append(f'<path d="M{_f(ex - r * .17)},{_f(ey - r * .005)} L{_f(ex + r * .17)},{_f(ey - r * .005)}" stroke="{INK}" stroke-width="{_f(ow * 1.4)}" stroke-linecap="round"/>')
        elif blink or expr == 'tired':
            o.append(f'<path d="M{_f(ex - r * .13)},{_f(ey)} Q{_f(ex)},{_f(ey + r * .07)} {_f(ex + r * .13)},{_f(ey)}" stroke="{INK}" stroke-width="{_f(ow * 1.1)}" fill="none" stroke-linecap="round"/>')
        elif expr == 'happy':
            o.append(f'<path d="M{_f(ex - r * .13)},{_f(ey + r * .03)} Q{_f(ex)},{_f(ey - r * .1)} {_f(ex + r * .13)},{_f(ey + r * .03)}" stroke="{INK}" stroke-width="{_f(ow * 1.2)}" fill="none" stroke-linecap="round"/>')
        else:
            big = 1.4 if expr in ('surprised', 'fear', 'shout') else 1.0
            o.append(f'<path d="M{_f(ex - r * .15 * big)},{_f(ey)} Q{_f(ex)},{_f(ey - r * .12 * big)} {_f(ex + r * .15 * big)},{_f(ey)} Q{_f(ex)},{_f(ey + r * .08 * big)} {_f(ex - r * .15 * big)},{_f(ey)}Z" fill="#fbf4e4" stroke="{INK}" stroke-width="{_f(ow)}"/>')
            look = facing * r * .04 + (r * .03 * facing if expr == 'thinking' else 0)
            o.append(f'<circle cx="{_f(ex + look)}" cy="{_f(ey - r * .015 - (r * .03 if expr == "thinking" else 0))}" r="{_f(r * .055 * (0.8 if expr == "surprised" else .6 if expr == "fear" else 1))}" fill="{INK}"/>')
            o.append(f'<path d="M{_f(ex - r * .16)},{_f(ey - r * .01)} Q{_f(ex)},{_f(ey - r * .14 * big)} {_f(ex + r * .17)},{_f(ey - r * .02)}" stroke="{INK}" stroke-width="{_f(ow * 1.0)}" fill="none" stroke-linecap="round"/>')
    if expr == 'tired':
        for ex in (ex1, ex2): o.append(f'<path d="M{_f(ex - r * .1)},{_f(ey + r * .1)} q{_f(r * .1)},{_f(r * .05)} {_f(r * .2)},0" stroke="#8a6a5a" stroke-width="{_f(ow * .8)}" fill="none"/>')
    # mui (net nghieng ve phia nhin)
    nx = hx + facing * r * .36
    o.append(f'<path d="M{_f(nx)},{_f(ey + r * .05)} q{_f(facing * r * .12)},{_f(r * .16)} {_f(-facing * r * .02)},{_f(r * .22)}" stroke="{INK}" stroke-width="{_f(ow)}" fill="none" stroke-linecap="round"/>')
    # mieng
    mx, my = hx + facing * r * .3, hy + r * .5
    talk = expr == 'neutral' and False
    shapes = {
        'neutral': f'M{_f(mx - r * .1)},{_f(my)} q{_f(r * .1)},{_f(r * .03)} {_f(r * .2)},0',
        'happy': f'M{_f(mx - r * .14)},{_f(my - r * .02)} q{_f(r * .14)},{_f(r * .16)} {_f(r * .28)},0',
        'angry': f'M{_f(mx - r * .13)},{_f(my + r * .04)} q{_f(r * .13)},{_f(-r * .1)} {_f(r * .26)},0',
        'worried': f'M{_f(mx - r * .1)},{_f(my + r * .03)} q{_f(r * .05)},{_f(-r * .05)} {_f(r * .1)},0 q{_f(r * .05)},{_f(r * .05)} {_f(r * .1)},0',
        'sad': f'M{_f(mx - r * .12)},{_f(my + r * .05)} q{_f(r * .12)},{_f(-r * .1)} {_f(r * .24)},0',
        'determined': f'M{_f(mx - r * .13)},{_f(my)} L{_f(mx + r * .13)},{_f(my - r * .01)}',
        'stern': f'M{_f(mx - r * .12)},{_f(my)} L{_f(mx + r * .12)},{_f(my)}',
        'thinking': f'M{_f(mx - r * .06)},{_f(my + r * .01)} q{_f(r * .08)},{_f(-r * .04)} {_f(r * .16)},{_f(r * .02)}',
        'tired': f'M{_f(mx - r * .08)},{_f(my + r * .02)} q{_f(r * .08)},{_f(-r * .02)} {_f(r * .16)},0',
        'smirk': f'M{_f(mx - r * .12)},{_f(my + r * .02)} L{_f(mx + r * .02)},{_f(my + r * .02)} q{_f(r * .08)},{_f(-r * .01)} {_f(r * .12)},{_f(-r * .08)}',
        'suspicious': f'M{_f(mx - r * .1)},{_f(my + r * .01)} L{_f(mx + r * .12)},{_f(my - r * .02)}',
        'proud': f'M{_f(mx - r * .12)},{_f(my)} q{_f(r * .12)},{_f(r * .08)} {_f(r * .24)},0',
    }
    if expr in ('shout', 'laugh'):
        w_ = r * (.17 if expr == 'shout' else .2); h_ = r * (.2 if expr == 'shout' else .14)
        o.append(f'<path d="M{_f(mx - w_)},{_f(my - h_ * .3)} Q{_f(mx)},{_f(my - h_ * .45)} {_f(mx + w_)},{_f(my - h_ * .3)} Q{_f(mx + w_ * .6)},{_f(my + h_ * 1.3)} {_f(mx)},{_f(my + h_ * 1.3)} Q{_f(mx - w_ * .6)},{_f(my + h_ * 1.3)} {_f(mx - w_)},{_f(my - h_ * .3)}Z" fill="#5a1e16" stroke="{INK}" stroke-width="{_f(ow)}"/>')
        o.append(f'<path d="M{_f(mx - w_ * .8)},{_f(my - h_ * .2)} L{_f(mx + w_ * .8)},{_f(my - h_ * .2)}" stroke="#f6f0e0" stroke-width="{_f(ow * 1.6)}"/>')
        if expr == 'shout':
            for k in range(3): o.append(f'<path d="M{_f(hx + facing * r * (1.15 + k * .02))},{_f(hy + r * (.1 + k * .2 - .2))} l{_f(facing * r * .22)},{_f(r * (k - 1) * .08)}" stroke="{INK}" stroke-width="{_f(ow)}" stroke-linecap="round"/>')
    elif expr in ('fear', 'cry'):
        o.append(f'<path d="M{_f(mx - r * .13)},{_f(my + r * .06)} q{_f(r * .065)},{_f(-r * .08)} {_f(r * .13)},0 q{_f(r * .065)},{_f(r * .08)} {_f(r * .13)},0 q{_f(-r * .065)},{_f(r * .08)} {_f(-r * .13)},0 q{_f(-r * .065)},{_f(-r * .08)} {_f(-r * .13)},0Z" fill="#5a1e16" stroke="{INK}" stroke-width="{_f(ow)}"/>')
        if expr == 'fear':
            o.append(f'<path d="M{_f(hx - facing * r * .6)},{_f(hy - r * .45)} q{_f(-r * .06)},{_f(r * .14)} 0,{_f(r * .19)} q{_f(r * .06)},{_f(-r * .05)} 0,{_f(-r * .19)}Z" fill="#9ec9e2" stroke="{INK}" stroke-width="{_f(ow * .7)}"/>')
            for k in range(3): o.append(f'<path d="M{_f(hx - r * .5 + k * r * .25)},{_f(hy - r * .78)} l0,{_f(r * .16)}" stroke="#6a4aa0" stroke-width="{_f(ow)}" stroke-linecap="round"/>')
    elif expr == 'pain':
        o.append(f'<rect x="{_f(mx - r * .13)}" y="{_f(my - r * .05)}" width="{_f(r * .26)}" height="{_f(r * .11)}" rx="{_f(r * .03)}" fill="#f6f0e0" stroke="{INK}" stroke-width="{_f(ow)}"/><path d="M{_f(mx - r * .13)},{_f(my + r * .005)} L{_f(mx + r * .13)},{_f(my + r * .005)}" stroke="{INK}" stroke-width="{_f(ow * .7)}"/>')
    elif expr == 'surprised':
        o.append(f'<ellipse cx="{_f(mx)}" cy="{_f(my + r * .02)}" rx="{_f(r * .07)}" ry="{_f(r * .1)}" fill="#5a1e16" stroke="{INK}" stroke-width="{_f(ow)}"/>')
    else:
        o.append(f'<path d="{shapes[expr]}" stroke="{SON}" stroke-width="{_f(ow * 1.6)}" fill="none" stroke-linecap="round"/>')
    if expr == 'angry':   # gan tran
        o.append(f'<path d="M{_f(hx + facing * r * .3)},{_f(hy - r * .62)} l{_f(r * .06)},{_f(r * .06)} m{_f(-r * .12)},0 l{_f(r * .06)},{_f(-r * .06)}" stroke="#c4281f" stroke-width="{_f(ow)}"/>')
    if expr == 'worried':
        o.append(f'<path d="M{_f(hx - facing * r * .55)},{_f(hy - r * .4)} q{_f(-r * .05)},{_f(r * .12)} 0,{_f(r * .16)} q{_f(r * .05)},{_f(-r * .04)} 0,{_f(-r * .16)}Z" fill="#9ec9e2" stroke="{INK}" stroke-width="{_f(ow * .7)}"/>')
    m = c.get('mark')
    if m == 'seo': o.append(f'<path d="M{_f(hx + facing * r * .55)},{_f(hy - r * .25)} l{_f(facing * r * .12)},{_f(r * .32)}" stroke="#8a3a2a" stroke-width="{_f(ow)}"/>')
    if m == 'not_ruoi': o.append(f'<circle cx="{_f(hx + facing * r * .2)}" cy="{_f(hy + r * .42)}" r="{_f(r * .04)}" fill="{INK}"/>')
    if m == 'ban': o.append(f'<path d="M{_f(hx - facing * r * .05)},{_f(hy + r * .38)} q{_f(-facing * r * .12)},{_f(r * .06)} {_f(-facing * r * .2)},0" stroke="#7a5a40" stroke-width="{_f(ow * 1.8)}" stroke-opacity=".6" fill="none" stroke-linecap="round"/>')
    return ''.join(o)


def _head(c, hx, hy, r, facing, expr, t, D, ow):
    """dau + tai + toc/mu + rau. Tra ve (back, front) svg."""
    hat = c.get('hat', 'bun'); hc = c.get('hat_col', c.get('hair', INK)); hair = c.get('hair', INK)
    shape = c.get('face', 'tron')
    rx, ry = {'tron': (r, r * 1.05), 'vuong': (r * 1.04, r * 1.04), 'dai': (r * .92, r * 1.14), 'gay': (r * .88, r * 1.1)}[shape]
    back, front = [], []
    if hat == 'tocdai':
        back.append(f'<path d="M{_f(hx - facing * rx * .2)},{_f(hy - ry * .6)} q{_f(-facing * rx * 1.2)},{_f(ry * .4)} {_f(-facing * rx * .9)},{_f(ry * 2.4)} l{_f(facing * rx * .5)},0 q{_f(-facing * rx * .1)},{_f(-ry)} {_f(facing * rx * .6)},{_f(-ry * 1.8)}Z" fill="{hair}" stroke="{INK}" stroke-width="{_f(ow)}"/>')
    # tai
    back.append(f'<ellipse cx="{_f(hx - facing * rx * .88)}" cy="{_f(hy + ry * .08)}" rx="{_f(rx * .16)}" ry="{_f(ry * .22)}" fill="{c["skin"]}" stroke="{INK}" stroke-width="{_f(ow)}"/>')
    front_ear = f'<path d="M{_f(hx - facing * rx * .98)},{_f(hy - ry * .02)} q{_f(-facing * rx * .08)},{_f(ry * .1)} 0,{_f(ry * .2)}" stroke="#a06a4a" stroke-width="{_f(ow * .8)}" fill="none"/>'
    if shape == 'vuong':
        face = f'M{_f(hx - rx)},{_f(hy - ry * .3)} Q{_f(hx - rx)},{_f(hy - ry)} {_f(hx)},{_f(hy - ry)} Q{_f(hx + rx)},{_f(hy - ry)} {_f(hx + rx)},{_f(hy - ry * .3)} L{_f(hx + rx * .9)},{_f(hy + ry * .5)} Q{_f(hx + rx * .5)},{_f(hy + ry)} {_f(hx)},{_f(hy + ry)} Q{_f(hx - rx * .5)},{_f(hy + ry)} {_f(hx - rx * .9)},{_f(hy + ry * .5)}Z'
        front.append(f'<path d="{face}" fill="{c["skin"]}" stroke="{INK}" stroke-width="{_f(ow)}" stroke-linejoin="round"/>')
    else:
        front.append(f'<ellipse cx="{_f(hx)}" cy="{_f(hy)}" rx="{_f(rx)}" ry="{_f(ry)}" fill="{c["skin"]}" stroke="{INK}" stroke-width="{_f(ow)}"/>')
    front.append(_face(c, hx, hy, rx, facing, expr, t, D))
    # rau
    b = c.get('beard'); bc = c.get('beard_col', hair)
    if b == 'long':
        front.append(f'<path d="M{_f(hx + facing * rx * .05)},{_f(hy + ry * .7)} q{_f(facing * rx * .3)},{_f(ry * .1)} {_f(facing * rx * .55)},{_f(-ry * .02)} q{_f(-facing * rx * .02)},{_f(ry * .9)} {_f(-facing * rx * .3)},{_f(ry * 1.2)} q{_f(-facing * rx * .1)},{_f(-ry * .5)} {_f(-facing * rx * .25)},{_f(-ry * 1.18)}Z" fill="{bc}" stroke="{INK}" stroke-width="{_f(ow)}"/>')
        front.append(f'<path d="M{_f(hx + facing * rx * .1)},{_f(hy + ry * .44)} q{_f(facing * rx * .2)},{_f(-ry * .08)} {_f(facing * rx * .4)},{_f(-ry * .02)} q{_f(facing * rx * .08)},{_f(ry * .1)} {_f(facing * rx * .05)},{_f(ry * .2)}" stroke="{bc}" stroke-width="{_f(ow * 1.3)}" fill="none" stroke-linecap="round"/>')
    elif b == 'ria':
        front.append(f'<path d="M{_f(hx + facing * rx * .1)},{_f(hy + ry * .44)} q{_f(facing * rx * .2)},{_f(-ry * .08)} {_f(facing * rx * .4)},{_f(-ry * .02)} q{_f(facing * rx * .08)},{_f(ry * .1)} {_f(facing * rx * .05)},{_f(ry * .2)}" stroke="{bc}" stroke-width="{_f(ow * 1.3)}" fill="none" stroke-linecap="round"/>')
        front.append(f'<path d="M{_f(hx + facing * rx * .28)},{_f(hy + ry * .78)} q{_f(facing * rx * .04)},{_f(ry * .15)} {_f(-facing * rx * .02)},{_f(ry * .3)}" stroke="{bc}" stroke-width="{_f(ow * 1.2)}" fill="none" stroke-linecap="round"/>')
    # toc / mu
    top = hy - ry
    if hat in ('bun', 'band', 'tocdai', 'mien', 'khan', 'ngan'):   # 'ngan' = toc ngan hien dai (TMDV 01/12)
        front.append(f'<path d="M{_f(hx - rx * 1.02)},{_f(hy - ry * .05)} Q{_f(hx - rx)},{_f(top - ry * .1)} {_f(hx)},{_f(top - ry * .08)} Q{_f(hx + rx)},{_f(top - ry * .1)} {_f(hx + rx * 1.02)},{_f(hy - ry * .25)} Q{_f(hx + facing * rx * .2)},{_f(hy - ry * .68)} {_f(hx - facing * rx * .5)},{_f(hy - ry * .45)}Z" fill="{hair}" stroke="{INK}" stroke-width="{_f(ow)}" stroke-linejoin="round"/>')
    if hat in ('bun', 'band', 'tocdai'):
        for k in range(4):
            q_ = -.6 + k * .35
            front.append(f'<path d="M{_f(hx + q_ * rx)},{_f(top - ry * .02)} q{_f(rx * .12)},{_f(ry * .18)} {_f(rx * .1)},{_f(ry * .4)}" stroke="#4a3a30" stroke-opacity=".6" stroke-width="{_f(ow * .6)}" fill="none"/>')
        front.append(f'<path d="M{_f(hx - facing * rx * .82)},{_f(hy - ry * .35)} l{_f(facing * rx * .05)},{_f(ry * .45)}" stroke="{hair}" stroke-width="{_f(ow * 2.2)}" stroke-linecap="round"/>')
        front.append(front_ear)
    if hat in ('bun', 'band'):
        front.append(f'<ellipse cx="{_f(hx - facing * rx * .15)}" cy="{_f(top - ry * .22)}" rx="{_f(rx * .32)}" ry="{_f(ry * .24)}" fill="{hair}" stroke="{INK}" stroke-width="{_f(ow)}"/>')
    if hat == 'band':
        front.append(f'<path d="M{_f(hx - rx * .98)},{_f(hy - ry * .58)} Q{_f(hx)},{_f(hy - ry * .8)} {_f(hx + rx * .98)},{_f(hy - ry * .6)} L{_f(hx + rx * 1.0)},{_f(hy - ry * .44)} Q{_f(hx)},{_f(hy - ry * .64)} {_f(hx - rx * 1.0)},{_f(hy - ry * .42)}Z" fill="{hc}" stroke="{INK}" stroke-width="{_f(ow)}"/>')
        sway = math.sin(t * 5) * rx * .12
        front.append(f'<path d="M{_f(hx - facing * rx)},{_f(hy - ry * .3)} l{_f(-facing * rx * .5 + sway)},{_f(ry * .4)} l{_f(facing * rx * .18)},{_f(ry * .06)}Z" fill="{hc}" stroke="{INK}" stroke-width="{_f(ow * .8)}"/>')
    if hat == 'khan':
        front.append(f'<path d="M{_f(hx - rx * 1.05)},{_f(hy - ry * .2)} Q{_f(hx - rx * 1.05)},{_f(top - ry * .25)} {_f(hx)},{_f(top - ry * .25)} Q{_f(hx + rx * 1.05)},{_f(top - ry * .25)} {_f(hx + rx * 1.05)},{_f(hy - ry * .2)} Q{_f(hx)},{_f(hy - ry * .48)} {_f(hx - rx * 1.05)},{_f(hy - ry * .2)}Z" fill="{hc}" stroke="{INK}" stroke-width="{_f(ow)}"/>')
        for k in range(3): front.append(f'<path d="M{_f(hx - rx * .9)},{_f(hy - ry * (.5 + k * .18))} Q{_f(hx)},{_f(hy - ry * (.75 + k * .18))} {_f(hx + rx * .9)},{_f(hy - ry * (.5 + k * .18))}" stroke="#000" stroke-opacity=".35" stroke-width="{_f(ow * .7)}" fill="none"/>')
    if hat == 'mien':   # mien vua: mu tron + tam ngang + chuoi hat
        front.append(f'<path d="M{_f(hx - rx * .78)},{_f(hy - ry * .5)} L{_f(hx - rx * .7)},{_f(top - ry * .4)} L{_f(hx + rx * .7)},{_f(top - ry * .4)} L{_f(hx + rx * .78)},{_f(hy - ry * .5)}Z" fill="{hc}" stroke="{INK}" stroke-width="{_f(ow)}"/>')
        front.append(front_ear)
        front.append(f'<rect x="{_f(hx - rx * 1.25)}" y="{_f(top - ry * .55)}" width="{_f(rx * 2.5)}" height="{_f(ry * .16)}" rx="{_f(ry * .04)}" fill="{GOLD}" stroke="{INK}" stroke-width="{_f(ow)}"/>')
        for k in range(-3, 4):
            xx = hx + k * rx * .34; sw = math.sin(t * 2.5 + k) * rx * .03
            front.append(f'<path d="M{_f(xx)},{_f(top - ry * .39)} l{_f(sw)},{_f(ry * .3)}" stroke="{INK}" stroke-width="{_f(ow * .6)}"/><circle cx="{_f(xx + sw)}" cy="{_f(top - ry * .09)}" r="{_f(rx * .055)}" fill="{SON}" stroke="{INK}" stroke-width="{_f(ow * .5)}"/>')
    if hat == 'tru':   # mu tru tron, vanh, chom long do
        front.append(f'<path d="M{_f(hx - rx * 1.08)},{_f(hy - ry * .5)} Q{_f(hx - rx * 1.1)},{_f(top - ry * .35)} {_f(hx)},{_f(top - ry * .38)} Q{_f(hx + rx * 1.1)},{_f(top - ry * .35)} {_f(hx + rx * 1.08)},{_f(hy - ry * .5)}Z" fill="{hc}" stroke="{INK}" stroke-width="{_f(ow)}"/>')
        front.append(f'<path d="M{_f(hx - rx * 1.12)},{_f(hy - ry * .2)} L{_f(hx - rx * 1.08)},{_f(hy + ry * .35)} L{_f(hx - rx * .7)},{_f(hy + ry * .3)} L{_f(hx - rx * .78)},{_f(hy - ry * .3)}Z" fill="{hc}" stroke="{INK}" stroke-width="{_f(ow * .8)}"/>' if facing > 0 else f'<path d="M{_f(hx + rx * 1.12)},{_f(hy - ry * .2)} L{_f(hx + rx * 1.08)},{_f(hy + ry * .35)} L{_f(hx + rx * .7)},{_f(hy + ry * .3)} L{_f(hx + rx * .78)},{_f(hy - ry * .3)}Z" fill="{hc}" stroke="{INK}" stroke-width="{_f(ow * .8)}"/>')
        front.append(f'<path d="M{_f(hx - rx * 1.2)},{_f(hy - ry * .5)} L{_f(hx + rx * 1.2)},{_f(hy - ry * .5)}" stroke="{GOLD}" stroke-width="{_f(ow * 2.4)}" stroke-linecap="round"/>')
        front.append(f'<path d="M{_f(hx)},{_f(top - ry * .38)} l0,{_f(-ry * .25)}" stroke="{GOLD}" stroke-width="{_f(ow * 1.5)}"/>')
        sw = math.sin(t * 4) * rx * .15
        front.append(f'<path d="M{_f(hx)},{_f(top - ry * .6)} q{_f(-facing * rx * .5 + sw)},{_f(-ry * .2)} {_f(-facing * rx * .8 + sw)},{_f(ry * .2)} q{_f(facing * rx * .3)},{_f(-ry * .05)} {_f(facing * rx * .8 - sw)},{_f(-ry * .2)}Z" fill="#c4281f" stroke="{INK}" stroke-width="{_f(ow * .8)}"/>')
    if hat == 'mu_la':
        front.append(f'<path d="M{_f(hx - rx * 1.35)},{_f(hy - ry * .3)} Q{_f(hx - rx * 1.1)},{_f(top - ry * .5)} {_f(hx)},{_f(top - ry * .5)} Q{_f(hx + rx * 1.1)},{_f(top - ry * .5)} {_f(hx + rx * 1.35)},{_f(hy - ry * .3)}Z" fill="{hc}" stroke="{INK}" stroke-width="{_f(ow)}"/>')
        for k in range(-2, 3): front.append(f'<path d="M{_f(hx + k * rx * .45)},{_f(hy - ry * .32)} L{_f(hx + k * rx * .2)},{_f(top - ry * .4)}" stroke="#5a5a30" stroke-width="{_f(ow * .7)}"/>')
        front.append(f'<polygon points="{_f(hx)},{_f(top - ry * .25)} {_f(hx + rx * .08)},{_f(top - ry * .05)} {_f(hx - rx * .1)},{_f(top - ry * .17)} {_f(hx + rx * .1)},{_f(top - ry * .17)} {_f(hx - rx * .08)},{_f(top - ry * .05)}" fill="#e8c22a"/>')
    if hat == 'bald':
        front.append(f'<path d="M{_f(hx - rx * .6)},{_f(top + ry * .3)} q{_f(rx * .4)},{_f(-ry * .2)} {_f(rx * .9)},0" stroke="#fff" stroke-opacity=".4" stroke-width="{_f(ow * 2)}" fill="none"/>')
    return ''.join(back), ''.join(front)


def figure(c, x, y, Ht, facing=1, expr='neutral', pose='stand', ph=0.0, t=0.0, hands=None, head_rot=0.0, lean=0.0, prop=None):
    """ve 1 nhan vat cao Ht (px), cham dat tai (x, y). hands: [(dx, dy, prop, ang)] don vi Ht*.4 tinh tu nguc (dx theo huong nhin)."""
    B = BUILD.get(c.get('build', 'dan'), BUILD['dan'])
    P = pose_params(pose, ph, t)
    ow = max(2.2, Ht * .011)
    legL = Ht * .40; thigh = legL * .5; shin = legL * .5
    torsoL = Ht * .35; neck = Ht * .04; headR = Ht * .105
    headW = headR * 2; shW = headW * 1.45 * B['sh']; waistW = shW * B['waist']
    bob = P['bob'] * Ht
    kneel = P.get('kneel'); sit = P.get('sit')
    hipY = y - legL * (1 if not (kneel or sit) else .55) - bob + (0 if not kneel else 0)
    hipX = x
    lean_ = P['lean'] + lean + B['stoop']
    la = math.radians(lean_ * facing)
    shX, shY = hipX + math.sin(la) * torsoL, hipY - math.cos(la) * torsoL
    neckX, neckY = shX + math.sin(la) * neck, shY - math.cos(la) * neck
    hx, hy = neckX + facing * headR * .1 + math.sin(la) * headR, neckY - headR * 1.0
    o = []
    cut = c.get('cut', 'tunic'); out = c['outfit']; out2 = c.get('outfit2', out); pant = c.get('pant', out2)
    # ---- chan ----
    def leg(hipA, kneeA, col, back):
        hipA = hipA * facing; kx, ky = _pt(hipX + (-1 if back else 1) * facing * waistW * .18, hipY, hipA, thigh)
        fx_, fy_ = _pt(kx, ky, hipA - kneeA * facing, shin)
        if not (kneel or sit): fy_ = min(fy_, y)
        hx0 = hipX + (-1 if back else 1) * facing * waistW * .18
        s = _limb((hx0, hipY), (kx, ky), Ht * .095, Ht * .07, col, ow) + _limb((kx, ky), (fx_, fy_), Ht * .07, Ht * .05, col, ow)
        if cut != 'robe' and c.get('build') == 'linh':   # xa cap
            for k in range(3):
                q = .35 + k * .2; px, py = kx + (fx_ - kx) * q, ky + (fy_ - ky) * q
                s += f'<path d="M{_f(px - Ht * .035)},{_f(py)} l{_f(Ht * .07)},{_f(Ht * .012)}" stroke="#e8dcc0" stroke-width="{_f(ow * 1.2)}"/>'
        s += f'<path d="M{_f(fx_ - facing * Ht * .03)},{_f(fy_ + Ht * .005)} Q{_f(fx_ - facing * Ht * .03)},{_f(fy_ - Ht * .035)} {_f(fx_ + facing * Ht * .015)},{_f(fy_ - Ht * .03)} Q{_f(fx_ + facing * Ht * .07)},{_f(fy_ - Ht * .02)} {_f(fx_ + facing * Ht * .075)},{_f(fy_ + Ht * .005)}Z" fill="#2a211b" stroke="{INK}" stroke-width="{_f(ow * .8)}"/>'
        return s
    backleg = leg(P['hipB'], P['kneeB'], pant if cut != 'robe' else out2, True)
    frontleg = leg(P['hipA'], P['kneeA'], pant if cut != 'robe' else out2, False)
    # ---- tay ----
    upper, fore = Ht * .19, Ht * .17
    def arm(side, target, col):
        sx = shX + side * facing * shW * .4; sy = shY + Ht * .035
        if target is None:
            sw = P['arm'] * (1 if side > 0 else -1)
            tx, ty = _pt(sx, sy, (sw + 8 * side) * facing, (upper + fore) * .93)
        else:
            tx, ty = target
        (ex, ey), (wx, wy) = _ik(sx, sy, tx, ty, upper, fore, -facing * (1 if side > 0 else 1))
        slv = 1.35 if cut == 'robe' else 1.0
        return _limb((sx, sy), (ex, ey), Ht * .085, Ht * .07, col, ow) + _limb((ex, ey), (wx, wy), Ht * .07, Ht * .06 * slv, col, ow), (wx, wy)
    targets = []
    for h in (hands or []):
        dx, dy = h[0], h[1]
        targets.append(((shX + facing * dx * Ht * .4, shY + Ht * .12 + dy * Ht * .4), h[2] if len(h) > 2 else None, h[3] if len(h) > 3 else 0))
    tf = targets[0] if len(targets) > 0 else None; tb = targets[1] if len(targets) > 1 else None
    backarm, bw_ = arm(-1, tb[0] if tb else None, out2)
    # ---- than / ao ----
    hemY = {'robe': y - Ht * .07, 'tunic': hipY + legL * .38, 'armor': hipY + legL * .42}[cut]
    hemW = {'robe': waistW * 1.6, 'tunic': waistW * 1.32, 'armor': waistW * 1.38}[cut]
    sway = math.sin(ph * 2 * math.pi) * Ht * .02 if pose in ('walk', 'march', 'run') else 0
    lx = lambda q: hipX + (shX - hipX) * q
    sw2 = shW / 2; sl = Ht * .035
    torso = (f'M{_f(shX - sw2 * .55)},{_f(shY - Ht * .012)} Q{_f(shX)},{_f(shY - Ht * .03)} {_f(shX + sw2 * .55)},{_f(shY - Ht * .012)} '
             f'Q{_f(shX + sw2 * 1.02)},{_f(shY)} {_f(shX + sw2)},{_f(shY + sl * 1.6)} '
             f'Q{_f(shX + sw2 * .9)},{_f(shY + torsoL * .45)} {_f(hipX + waistW / 2)},{_f(hipY)} L{_f(hipX + hemW / 2 + sway)},{_f(hemY)} Q{_f(hipX)},{_f(hemY + Ht * .015)} {_f(hipX - hemW / 2 + sway)},{_f(hemY)} '
             f'L{_f(hipX - waistW / 2)},{_f(hipY)} Q{_f(shX - sw2 * .9)},{_f(shY + torsoL * .45)} {_f(shX - sw2)},{_f(shY + sl * 1.6)} Q{_f(shX - sw2 * 1.02)},{_f(shY)} {_f(shX - sw2 * .55)},{_f(shY - Ht * .012)}Z')
    if c.get('cape'):
        cs = math.sin(t * 2 * math.pi / 3) * Ht * .02 - facing * sway
        o.append(f'<path d="M{_f(shX - facing * shW * .4)},{_f(shY)} Q{_f(shX - facing * shW * .9 + cs)},{_f(hipY)} {_f(shX - facing * shW * .75 + cs * 2)},{_f(y - Ht * .1)} L{_f(hipX + facing * waistW * .1)},{_f(y - Ht * .16)}Z" fill="{c["cape"]}" stroke="{INK}" stroke-width="{_f(ow)}" stroke-linejoin="round"/>')
    o.append(backleg); o.append(backarm)
    o.append(frontleg if cut != 'robe' else '')
    if cut == 'robe': o.append(frontleg)
    o.append(f'<path d="{torso}" fill="{out}" stroke="{INK}" stroke-width="{_f(ow)}" stroke-linejoin="round"/>')
    # mang toi phang phia sau (khoi), vien gau ao, lot co trang, hoa van may
    bk = -facing
    o.append(f'<path d="M{_f(shX + bk * sw2 * .98)},{_f(shY + sl * 1.6)} Q{_f(shX + bk * sw2 * .86)},{_f(shY + torsoL * .45)} {_f(hipX + bk * waistW / 2)},{_f(hipY)} L{_f(hipX + bk * hemW / 2 + sway)},{_f(hemY)} L{_f(hipX + bk * hemW * .3 + sway)},{_f(hemY)} L{_f(hipX + bk * waistW * .3)},{_f(hipY)} Q{_f(shX + bk * sw2 * .6)},{_f(shY + torsoL * .45)} {_f(shX + bk * sw2 * .7)},{_f(shY + sl * 1.6)}Z" fill="{INK}" opacity=".13"/>')
    o.append(f'<path d="M{_f(hipX - hemW * .49 + sway)},{_f(hemY - Ht * .018)} Q{_f(hipX)},{_f(hemY - Ht * .004)} {_f(hipX + hemW * .49 + sway)},{_f(hemY - Ht * .018)}" stroke="{c.get("trim", GOLD)}" stroke-width="{_f(Ht * .016)}" fill="none"/>')
    o.append(f'<path d="M{_f(neckX - Ht * .03)},{_f(shY - Ht * .006)} L{_f(neckX + facing * Ht * .012)},{_f(shY + Ht * .05)} L{_f(neckX + Ht * .03)},{_f(shY - Ht * .006)}Z" fill="#f3ead2" stroke="{INK}" stroke-width="{_f(ow * .7)}"/>')
    if cut == 'robe' or c.get('build') in ('vua', 'van'):
        mc = c.get('trim', GOLD)
        for (qx, qy) in ((-.25, .55), (.22, .78), (-.1, 1.1), (.28, 1.35)):
            mx_, my_ = hipX + qx * hemW * .8, shY + torsoL * qy
            if my_ < hemY - Ht * .04:
                o.append(f'<path d="M{_f(mx_)},{_f(my_)} q{_f(Ht * .018)},{_f(-Ht * .02)} {_f(Ht * .036)},0 q{_f(-Ht * .006)},{_f(Ht * .012)} {_f(-Ht * .016)},{_f(Ht * .006)}" stroke="{mc}" stroke-width="{_f(ow * .8)}" fill="none" stroke-linecap="round"/>')
    # co ao giao linh (vat cheo) + nep
    o.append(f'<path d="M{_f(shX - facing * shW * .18)},{_f(shY + Ht * .005)} L{_f(lx(.45) + facing * waistW * .25)},{_f(hipY - torsoL * .45)}" stroke="{out2}" stroke-width="{_f(ow * 2.6)}" stroke-linecap="round"/>')
    o.append(f'<path d="M{_f(shX - facing * shW * .18)},{_f(shY + Ht * .005)} L{_f(lx(.45) + facing * waistW * .25)},{_f(hipY - torsoL * .45)}" stroke="{c.get("trim", GOLD)}" stroke-width="{_f(ow * .9)}" stroke-linecap="round"/>')
    if cut == 'robe':
        o.append(f'<path d="M{_f(hipX - hemW * .42 + sway)},{_f(hemY - Ht * .02)} Q{_f(hipX)},{_f(hemY)} {_f(hipX + hemW * .42 + sway)},{_f(hemY - Ht * .02)}" stroke="{c.get("trim", GOLD)}" stroke-width="{_f(ow * 1.4)}" fill="none"/>')
        o.append(f'<path d="M{_f(hipX + facing * waistW * .1)},{_f(hipY)} L{_f(hipX + facing * hemW * .12 + sway)},{_f(hemY)}" stroke="{out2}" stroke-width="{_f(ow)}"/>')
    if cut == 'armor':   # giap vay ca + giap vai
        for k in range(4):
            yy = shY + torsoL * (.25 + k * .17); ww = shW * (.86 - k * .05)
            o.append(f'<path d="M{_f(lx(1 - (yy - shY) / torsoL) - ww / 2)},{_f(yy)} ' + ' '.join(f'q{_f(ww / 10)},{_f(Ht * .02)} {_f(ww / 5)},0' for _ in range(5)) + f'" stroke="{out2}" stroke-width="{_f(ow * .9)}" fill="none"/>')
        for sd in (-1, 1):
            px_ = shX + sd * shW * .45
            o.append(f'<path d="M{_f(px_ - Ht * .045)},{_f(shY - Ht * .005)} Q{_f(px_)},{_f(shY - Ht * .04)} {_f(px_ + Ht * .045)},{_f(shY - Ht * .005)} L{_f(px_ + Ht * .04)},{_f(shY + Ht * .05)} Q{_f(px_)},{_f(shY + Ht * .065)} {_f(px_ - Ht * .04)},{_f(shY + Ht * .05)}Z" fill="{GOLD}" stroke="{INK}" stroke-width="{_f(ow)}"/>')
        o.append(f'<circle cx="{_f(lx(.62))}" cy="{_f(hipY - torsoL * .62)}" r="{_f(Ht * .03)}" fill="{GOLD}" stroke="{INK}" stroke-width="{_f(ow)}"/>')
        o.append(f'<circle cx="{_f(lx(.62))}" cy="{_f(hipY - torsoL * .62)}" r="{_f(Ht * .012)}" fill="{SON}"/>')
        for k in range(3):   # vay giap duoi that lung
            px_ = hipX + (k - 1) * waistW * .38
            o.append(f'<path d="M{_f(px_ - waistW * .17)},{_f(hipY + Ht * .005)} L{_f(px_ + waistW * .17)},{_f(hipY + Ht * .005)} L{_f(px_ + waistW * .15 + sway * .5)},{_f(hipY + Ht * .085)} L{_f(px_ - waistW * .15 + sway * .5)},{_f(hipY + Ht * .085)}Z" fill="{out2}" stroke="{INK}" stroke-width="{_f(ow * .8)}"/>')
            o.append(f'<circle cx="{_f(px_)}" cy="{_f(hipY + Ht * .045)}" r="{_f(Ht * .007)}" fill="{GOLD}"/>')
    # that lung
    o.append(f'<path d="M{_f(hipX - waistW * .52)},{_f(hipY - Ht * .01)} L{_f(hipX + waistW * .52)},{_f(hipY - Ht * .01)}" stroke="{c.get("trim", GOLD)}" stroke-width="{_f(Ht * .03)}"/>')
    o.append(f'<rect x="{_f(hipX - Ht * .018)}" y="{_f(hipY - Ht * .024)}" width="{_f(Ht * .036)}" height="{_f(Ht * .028)}" rx="{_f(Ht * .006)}" fill="{GOLD}" stroke="{INK}" stroke-width="{_f(ow * .7)}"/>')
    o.append(f'<path d="M{_f(hipX + facing * waistW * .2)},{_f(hipY - Ht * .01)} l{_f(facing * Ht * .01 + sway * .5)},{_f(Ht * .08)}" stroke="{c.get("trim", GOLD)}" stroke-width="{_f(ow * 1.6)}" stroke-linecap="round"/>')
    if c.get('tattoo') and cut != 'robe':
        pass
    # co + dau
    o.append(_limb((shX, shY + Ht * .01), (neckX, neckY + Ht * .01), Ht * .055, Ht * .05, c['skin'], ow))
    back, front = _head(c, hx, hy, headR, facing, expr, t, Ht, ow)
    hr = head_rot
    o.append(f'<g transform="rotate({_f(hr * facing)} {_f(neckX)} {_f(neckY)})">{back}{front}</g>')
    # tay truoc + do cam
    frontarm, fw_ = arm(1, tf[0] if tf else None, out)
    o.append(frontarm)
    props, tips = [], []
    for tg, (wx, wy) in ((tf, fw_), (tb, bw_)):
        if tg and tg[1]:
            try:
                import ksc_chars as CH
                ps, tip = CH.prop_svg(tg[1], wx, wy, tg[2] if facing > 0 else 180 - tg[2], Ht * .42)
                props.append(ps); tips.append(tip)
            except Exception:
                pass
    o.append(''.join(props))
    if not tips: tips = [fw_]   # khong cam do: tra vi tri co tay truoc (vd giu cay)
    for (wx, wy) in (fw_, bw_):
        o.append(f'<circle cx="{_f(wx)}" cy="{_f(wy)}" r="{_f(Ht * .036)}" fill="none" stroke="{c.get("trim", GOLD)}" stroke-width="{_f(Ht * .012)}"/>')
        o.append(f'<circle cx="{_f(wx)}" cy="{_f(wy)}" r="{_f(Ht * .03)}" fill="{c["skin"]}" stroke="{INK}" stroke-width="{_f(ow)}"/>')
    if c.get('tattoo') and cut != 'robe':   # chu xam tren canh tay truoc (vd SAT THAT – Tran 1285)
        sx = shX + facing * shW * .42
        o.append(f'<text x="{_f(sx + facing * Ht * .015)}" y="{_f(shY + Ht * .16)}" font-family="Be Vietnam Pro, Inter" font-weight="800" font-size="{_f(Ht * .022)}" fill="#1f3e6a" text-anchor="middle">{c["tattoo"]}</text>')
    if c.get('rope'):   # 30/11 (KSC ky 9): day thung buoc co (ra hang), dau day buong truoc nguc
        rc = c.get('rope_col', '#c9a86a'); rw = max(3.0, Ht * .012)
        o.append(f'<ellipse cx="{_f(neckX)}" cy="{_f(neckY + Ht * .01)}" rx="{_f(headR * .62)}" ry="{_f(headR * .22)}" fill="none" stroke="{INK}" stroke-width="{_f(rw * 1.9)}"/>'
                 f'<ellipse cx="{_f(neckX)}" cy="{_f(neckY + Ht * .01)}" rx="{_f(headR * .62)}" ry="{_f(headR * .22)}" fill="none" stroke="{rc}" stroke-width="{_f(rw)}"/>')
        sw_ = math.sin(t * 1.7) * Ht * .015
        d = f'M{_f(neckX + facing * headR * .3)},{_f(neckY + Ht * .03)} Q{_f(neckX + facing * headR * .9 + sw_)},{_f(neckY + Ht * .2)} {_f(neckX + facing * headR * .5 + sw_ * 2)},{_f(neckY + Ht * .36)}'
        o.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{_f(rw * 1.9)}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{rc}" stroke-width="{_f(rw)}" stroke-linecap="round"/>')
    return ''.join(o), (hx, hy - headR * 1.6), tips

# --- 01/12 CSK 'XUYEN KHONG LAM LINH' (pilot Chi Lang 1427): TOI = nguoi hien dai trong ao linh Lam Son ---
CHARS.update({
    'toi_xk': dict(tag='TÔI', period='LE', skin='#e2ae80', hair='#140f0c', outfit='#6a5534', outfit2='#4c3c24', trim='#c4281f',
                   pant='#2a3a4a', cut='tunic', hat='band', hat_col='#c4281f', build='linh', face='tron', brow='manh'),
    'toi_hd': dict(tag='TÔI', period='LE', skin='#ecbf94', hair='#140f0c', outfit='#3a5a8a', outfit2='#2a4268', trim='#e8e4da',
                   pant='#2a2a30', cut='tunic', hat='ngan', hat_col='#140f0c', build='linh', face='tron', brow='manh'),
    # --- 01/12 phim dai tap THIEN MENH DAI VIET (Ly 1075): Khai + dan lang ---
    'khai': dict(tag='KHẢI', period='LY', skin='#ecbf94', hair='#140f0c', outfit='#3a5a8a', outfit2='#2a4268', trim='#e8e4da',
                 pant='#2a2a30', cut='tunic', hat='ngan', hat_col='#140f0c', build='linh', face='tron', brow='manh'),
    'khai_troi': dict(tag='KHẢI', period='LY', skin='#ecbf94', hair='#140f0c', outfit='#3a5a8a', outfit2='#2a4268', trim='#e8e4da',
                      pant='#2a2a30', cut='tunic', hat='ngan', hat_col='#140f0c', build='linh', face='tron', brow='manh', rope=True, rope_col='#a8884a'),
    'nguoi_vot': dict(tag='NGƯỜI VỚT', period='LY', skin='#c98e5e', hair='#140f0c', outfit='#c98e5e', outfit2='#b07a4e', trim='#5a3e2a',
                      pant='#5a3e2a', cut='tunic', hat='bun', hat_col='#140f0c', build='dan', face='vuong', brow='ram'),
    'danlang': dict(tag='DÂN LÀNG', period='LY', skin='#d09a68', hair='#140f0c', outfit='#7a6a4a', outfit2='#5a4e36', trim='#5a4e36',
                    pant='#4a3a2a', cut='tunic', hat='khan', hat_col='#3a2e22', build='dan', face='dai', brow='manh'),
    'danlang_nu': dict(tag='DÂN LÀNG', period='LY', skin='#d8a474', hair='#140f0c', outfit='#5a3e2a', outfit2='#45301f', trim='#8F3029',
                       pant='#3a2e22', cut='robe', hat='khan', hat_col='#2a211b', build='nu', face='tron', brow='manh'),
    'haotruong': dict(tag='HÀO TRƯỞNG', period='LY', skin='#d8a47c', hair='#e8e4da', outfit='#4a3a5a', outfit2='#342a42', trim=GOLD,
                      pant='#2a2230', cut='robe', hat='khan', hat_col='#1b1511', beard='long', build='gia', face='gay', brow='ram'),
    'tre_lang': dict(tag='', period='LY', skin='#d8a474', hair='#140f0c', outfit='#8a7a5a', outfit2='#6a5e44', trim='#6a5e44',
                     pant='#6a5e44', cut='tunic', hat='bun', hat_col='#140f0c', build='tre', face='tron', brow='manh'),
    'luunhanchu': dict(tag='LƯU NHÂN CHÚ', period='LE', skin='#d8a47c', hair='#140f0c', outfit='#3e5a3a', outfit2='#2c4229', trim=GOLD,
                       pant='#2a2a20', cut='armor', hat='tru', hat_col='#4a3a2a', beard='long', build='vo', face='vuong', brow='ram', cape='#8F3029'),
    'tranluu': dict(tag='TRẦN LỰU', period='LE', skin='#d49a68', hair='#140f0c', outfit='#7a4a2a', outfit2='#5a361e', trim=GOLD,
                    pant='#2a2a20', cut='armor', hat='tru', hat_col='#5a3a2a', beard='ria', build='vo', face='dai', brow='ram'),
    'lieuthang': dict(tag='LIỄU THĂNG', period='MINH', skin='#e6b48c', hair='#140f0c', outfit='#7a1e1e', outfit2='#5a1414', trim='#C5A059',
                      pant='#2a2a30', cut='armor', hat='tru', hat_col='#2a2a30', beard='long', build='vo', face='dai', brow='ram', cape='#c4281f'),
    'linhminh': dict(tag='QUÂN MINH', period='MINH', skin='#e0b08a', hair='#140f0c', outfit='#8a2a22', outfit2='#5a1a16', trim='#7a7a82',
                     pant='#2a2a30', cut='armor', hat='tru', hat_col='#3a3a42', build='linh', face='vuong'),
    'linhls': dict(tag='LÍNH LAM SƠN', period='LE', skin='#d9a070', hair='#140f0c', outfit='#5a6a44', outfit2='#3e4a2e', trim='#8F3029',
                   pant='#3b3028', cut='tunic', hat='khan', hat_col='#2a211b', build='linh', face='vuong'),
})


# ---------- giao dien giong ksc_chars.character (de cam vao may dung co san) ----------
POSE = {}   # POSE[name] = (pose, ph_speed) dat tu canh/spec; mac dinh 'stand'


def character(name, x, y, D, facing=1, expr='normal', hands=None, head_rot=0.0, lean=0.0, tag=True, t=0.0, hidden_below=None):
    import ksc_chars as CH
    c = dict(CH.CHARS.get(name) or CHARS.get(name) or CHARS['ban_ly'])
    c.setdefault('cut', 'tunic'); c.setdefault('build', 'dan'); c.setdefault('hat', 'bun')
    pose, spd = POSE.get(name, ('stand', 1.0))
    Ht = D * 2.3 * .8
    hs = [(h[0] * .6, h[1] * .6 - .1) + tuple(h[2:]) for h in (hands or [])]
    svg, top, tips = figure(c, x, y, Ht, facing, expr, pose, (t * spd) % 1.0, t, hs, head_rot, lean)
    if hidden_below is not None:
        cid = f'ls{abs(hash((name, round(x), round(y)))) % 99999}'
        svg = f'<clipPath id="{cid}"><rect x="{_f(x - D * 3)}" y="{_f(hidden_below - D * 5)}" width="{_f(D * 6)}" height="{_f(D * 5)}"/></clipPath><g clip-path="url(#{cid})">{svg}</g>'
    if tag and c.get('tag'):
        if CH.TAGS is not None: CH.TAGS.append(dict(x=top[0], y=top[1], D=D, text=c['tag'], tilt=abs(lean)))
    return svg, tips


def install(M, cast=None):
    """M = ksc_svg. spec {"chars": "lichsu"} -> nhan vat co chan, bang ten go."""
    import ksc_chars as CH
    for k, v in CHARS.items(): CH.CHARS.setdefault(k, v)
    for k, v in (cast or {}).items(): CH.CHARS[k] = v
    CH.character = character
    M.TAG_STYLE = 'go'


# --- 01/12 TMDV tap 2-3: su tru tri, anh Luc (nguoi vot co ten), co gai la (Ngoc Anh chua lo ten), tre om, me be ---
CHARS.update({
    'su_tru_tri': dict(tag='SƯ TRỤ TRÌ', period='LY', skin='#dcae86', hair='#140f0c', outfit='#7a4a2a', outfit2='#5a361e', trim='#C5A059',
                       pant='#5a361e', cut='robe', hat='bald', hat_col='#dcae86', build='gia', face='gay', brow='ram', beard='ria', beard_col='#eeeae0'),
    'anh_luc': dict(tag='ANH LỤC', period='LY', skin='#c98e5e', hair='#140f0c', outfit='#c98e5e', outfit2='#b07a4e', trim='#5a3e2a',
                    pant='#5a3e2a', cut='tunic', hat='bun', hat_col='#140f0c', build='dan', face='vuong', brow='ram'),
    'co_gai_la': dict(tag='CÔ GÁI LẠ', period='LY', skin='#e2b48a', hair='#140f0c', outfit='#5a6a7a', outfit2='#44525e', trim='#e8e4da',
                      pant='#3a4450', cut='robe', hat='tocdai', build='nu', face='dai', brow='manh'),
    'me_be': dict(tag='MẸ ĐỨA TRẺ', period='LY', skin='#d8a474', hair='#140f0c', outfit='#5a3e2a', outfit2='#45301f', trim='#8F3029',
                  pant='#3a2e22', cut='robe', hat='khan', hat_col='#2a211b', build='nu', face='tron', brow='manh'),
    'tre_om': dict(tag='', period='LY', skin='#d0a070', hair='#140f0c', outfit='#9a8a6a', outfit2='#7a6e54', trim='#6a5e44',
                   pant='#6a5e44', cut='tunic', hat='bun', hat_col='#140f0c', build='tre', face='tron', brow='manh'),
    'khai_nau': dict(tag='KHẢI', period='LY', skin='#ecbf94', hair='#140f0c', outfit='#7a5a3a', outfit2='#5a4028', trim='#C5A059',
                     pant='#4a3a2a', cut='tunic', hat='ngan', hat_col='#140f0c', build='linh', face='tron', brow='manh'),
})
CHARS.update({'bo_khai': dict(tag='BỐ', period='LY', skin='#e2b088', hair='#8a8a8a', outfit='#e8e4da', outfit2='#c8c4ba', trim='#8a8a8a',
                              pant='#3a3a42', cut='tunic', hat='ngan', hat_col='#8a8a8a', build='gia', face='vuong', brow='ram', beard='ria', beard_col='#8a8a8a')})

# --- 02/12 TMDV tap 4-5: Tran Ngoc Anh (lo ten), Dinh Van Ho (linh tap tenh, seo mat), linh chau ---
CHARS.update({
    'ngoc_anh': dict(tag='NGỌC ANH', period='LY', skin='#e2b48a', hair='#140f0c', outfit='#5a6a7a', outfit2='#44525e', trim='#e8e4da',
                     pant='#3a4450', cut='robe', hat='tocdai', build='nu', face='dai', brow='manh'),
    'dinh_van_ho': dict(tag='ĐINH VĂN HỔ', period='LY', skin='#c98e5e', hair='#140f0c', outfit='#45594C', outfit2='#33433a', trim='#8F3029',
                        pant='#2c2a22', cut='tunic', hat='khan', hat_col='#2a211b', build='vo', face='vuong', brow='ram', beard='ria', mark='seo'),
    'linh_chau': dict(tag='LÍNH CHÂU', period='LY', skin='#d09a68', hair='#140f0c', outfit='#5a6a44', outfit2='#3e4a2e', trim='#8F3029',
                      pant='#3b3028', cut='tunic', hat='khan', hat_col='#2a211b', build='linh', face='dai', brow='manh'),
})
CHARS.update({'linh_thue': dict(CHARS['dinh_van_ho'], tag='LÍNH THU THUẾ')})   # Ho truoc khi lo ten (tap 5)
# 04/12 TMDV tap 8: quan coi nguc (ao tham xanh den, khan den, ria, not ruoi, mat gay), linh nguc (ao nau sam, khan do), tho ren (Thiet – chua lo ten: tag THO REN, coi tran, tay sam), cam quan (giap, mu tru vang), tu nhan
CHARS.update({
    'quan_nguc': dict(tag='QUAN COI NGỤC', period='LY', skin='#d8a87c', hair='#140f0c', outfit='#2a3a4a', outfit2='#1e2a36', trim='#C5A059',
                      pant='#2a2a30', cut='robe', hat='khan', hat_col='#1b1511', beard='ria', build='van', face='gay', brow='manh', mark='not_ruoi'),
    'linh_nguc': dict(tag='LÍNH NGỤC', period='LY', skin='#c99a6a', hair='#140f0c', outfit='#5a3a2a', outfit2='#422a1e', trim='#2a211b',
                      pant='#2c2a22', cut='tunic', hat='khan', hat_col='#8F3029', build='linh', face='tron', brow='ram'),
    'tho_ren': dict(tag='THỢ RÈN', period='LY', skin='#b87a4a', hair='#140f0c', outfit='#5a4a3a', outfit2='#3e3226', trim='#2a211b',
                    pant='#3a2c20', cut='tunic', hat='khan', hat_col='#3a2c20', build='vo', face='vuong', brow='ram', mark='seo'),
    'cam_quan': dict(tag='CẤM QUÂN', period='LY', skin='#d09a68', hair='#140f0c', outfit='#8F3029', outfit2='#6b2019', trim='#C5A059',
                     pant='#2a2a30', cut='armor', hat='tru', hat_col='#C5A059', build='linh', face='vuong', brow='ram'),
    'tu_nhan': dict(tag='TÙ NHÂN', period='LY', skin='#c9a07a', hair='#2a2420', outfit='#8a7a62', outfit2='#6a5c48', trim='#5a4a3a',
                    pant='#6a5c48', cut='tunic', hat='bun', build='gia', face='gay'),
})
