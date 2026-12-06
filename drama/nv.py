# Drama 2D – bộ nhân vật người lớn vẽ bằng code (SVG)
import math

INK = '#1a1414'
OL = 5  # nửa độ dày viền ngoài (px ở H=100)


def P(x, y):
    return f'{x:.1f},{y:.1f}'


CAST = {
    'MINH': dict(sex='m', skin='#f2c9a5', skin_d='#dba383', hair='#1c1717', hair_d='#000',
                 top='#f4f1ea', top_d='#d8d2c4', tie='#23344f', bottom='#2b3346', bottom_d='#1d2333',
                 shoe='#1b1b1b', glasses=True, tag='#3f8cff', h=1.0),
    'LAN': dict(sex='f', skin='#f7d2b6', skin_d='#e2aa8c', hair='#5a3420', hair_d='#3b2013',
                top='#f6e6cf', top_d='#dcc6a6', bottom='#1f1f24', bottom_d='#111',
                shoe='#2a1f1f', glasses=True, tag='#ff7aa8', h=0.93, lanyard='#2f4fa8', hairstyle='wavy'),
    'HUONG': dict(sex='f', skin='#f3cbb0', skin_d='#d9a184', hair='#121012', hair_d='#000',
                  top='#8e1f33', top_d='#6a1324', bottom='#8e1f33', bottom_d='#6a1324', dress=True,
                  shoe='#151515', glasses=False, tag='#ff5a4f', h=0.95, hairstyle='straight', bag='#1c1a1a',
                  lips='#b3243c'),
    'THAO': dict(sex='f', skin='#f8d6bd', skin_d='#e3ad90', hair='#2b1a12', hair_d='#140b07',
                 top='#ffd34d', top_d='#e0b02a', bottom='#4a6fa5', bottom_d='#36557f',
                 shoe='#f4f4f4', glasses=False, tag='#ffa62b', h=0.9, hairstyle='bob', lanyard='#2f4fa8'),
    'CON': dict(sex='m', skin='#f7d2b6', skin_d='#e2aa8c', hair='#1c1717', hair_d='#000',
                top='#5bc0eb', top_d='#3f9ec8', tie=None, bottom='#2f4f7f', bottom_d='#213a60',
                shoe='#e74c3c', glasses=False, tag='#7ed957', h=0.52, headk=2.1, kid=True),
    'MAI': dict(sex='f', skin='#f1c7a6', skin_d='#d9a184', hair='#3a2418', hair_d='#1f120b',
                top='#5fbf9f', top_d='#3f9c7e', bottom='#2e2e3a', bottom_d='#1d1d27',
                shoe='#222', glasses=False, tag='#2ec4b6', h=0.92, hairstyle='ponytail', lanyard='#2f4fa8'),
    'TUAN': dict(sex='m', skin='#e9bf9c', skin_d='#cf9d7a', hair='#8e8e8e', hair_d='#5b5b5b',
                 top='#2f3340', top_d='#22252f', tie='#8e1f33', bottom='#2f3340', bottom_d='#22252f',
                 shoe='#141414', glasses=True, tag='#8e7cc3', h=1.02, mustache=True),
    'NV1': dict(sex='m', skin='#eec4a1', skin_d='#d4a07e', hair='#4a3426', hair_d='#2a1c14',
                top='#9cc3e6', top_d='#7aa3c8', tie=None, bottom='#4b4f5c', bottom_d='#363944',
                shoe='#3a2a20', glasses=False, tag='#7f8c8d', h=0.97),
    'NV2': dict(sex='f', skin='#f5cdb0', skin_d='#dfa98b', hair='#2a1a14', hair_d='#140b07',
                top='#f4a6b8', top_d='#d8889c', bottom='#5a5f73', bottom_d='#44485a',
                shoe='#333', glasses=False, tag='#b0a4c8', h=0.9, hairstyle='bun', lanyard='#2f4fa8'),
    'LA': dict(sex='m', skin='#d9a982', skin_d='#bb8a64', hair='#3a3a3a', hair_d='#1e1e1e',
               top='#5a4a3a', top_d='#433628', tie=None, bottom='#2c2c30', bottom_d='#1c1c20',
               shoe='#141414', glasses=True, tag='#555b66', h=1.0, mustache=True),
    'BAN': dict(sex='f', skin='#f2c7a8', skin_d='#d9a586', hair='#6b3e26', hair_d='#46271a',
                top='#7fb069', top_d='#5f8f4b', bottom='#3a3f52', bottom_d='#2a2e3e',
                shoe='#333', glasses=False, tag='#7fb069', h=0.93, hairstyle='bob'),
    # ---- TỔNG TÀI GIẢ NGHÈO
    'KHAI': dict(sex='m', skin='#ecc29e', skin_d='#d29f7b', hair='#1f1a17', hair_d='#000',
                 top='#cbbfa4', top_d='#a99d84', tie=None, collar='#ddd3bc', bottom='#4a4f5a', bottom_d='#383c45',
                 shoe='#6b5a48', glasses=False, tag='#d4a017', h=1.02, hairstyle='messy', patch=True, backpack='#5f6b4c'),
    'NGOC': dict(sex='f', skin='#f6d3b8', skin_d='#e0ad8e', hair='#1d1411', hair_d='#0b0605',
                 top='#a7d3f2', top_d='#7fb4dc', bottom='#a7d3f2', bottom_d='#7fb4dc', dress=True, aodai=True,
                 shoe='#f4f4f4', glasses=False, tag='#2e9bd6', h=0.9, hairstyle='ponytail', ribbon='#e63946', lanyard='#c0392b'),
    'VY': dict(sex='f', skin='#f7d0b5', skin_d='#e0a98a', hair='#5a1e2a', hair_d='#3a0f18',
               top='#d81b60', top_d='#ad1457', bottom='#d81b60', bottom_d='#ad1457', dress=True,
               shoe='#141414', glasses=False, tag='#e0457b', h=0.95, hairstyle='wavy', bag='#efe0c2',
               lips='#c2185b', earrings='#e8c34a'),
    'HUNG': dict(sex='m', skin='#e6b996', skin_d='#c99673', hair='#121212', hair_d='#000',
                 top='#6f737a', top_d='#55595f', tie='#c0392b', bottom='#5d6168', bottom_d='#484b51',
                 shoe='#3b2416', glasses=False, tag='#c0392b', h=1.03, fat=True, hairstyle='slick', jacket=True, watch='#e8c34a'),
    'DAT': dict(sex='m', skin='#efc6a3', skin_d='#d4a27f', hair='#2a211c', hair_d='#120c09',
                top='#26365c', top_d='#1b2744', tie='#8fa8c8', bottom='#26365c', bottom_d='#1b2744',
                shoe='#111', glasses=True, tag='#3d5a99', h=1.0, hairstyle='part', jacket=True),
    'BA': dict(sex='m', skin='#e3b48f', skin_d='#c4926c', hair='#d8d8d8', hair_d='#9a9a9a',
               top='#3b3b3b', top_d='#2a2a2a', tie=None, bottom='#3b3b3b', bottom_d='#2a2a2a',
               shoe='#111', glasses=False, tag='#777', h=1.0, mustache=True, hairstyle='part'),
}


def limb(pts, w, col, o=OL):
    d = 'M' + ' L'.join(P(*p) for p in pts)
    return (f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w + 2 * o:.1f}" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')


def two(shape_d, fill, o=OL, extra=''):
    return (f'<path d="{shape_d}" fill="{INK}" stroke="{INK}" stroke-width="{2 * o}" stroke-linejoin="round"/>',
            f'<path d="{shape_d}" fill="{fill}" {extra}/>')


def arm_pts(sx, sy, a1, a2, L1, L2):
    ex = sx + L1 * math.sin(math.radians(a1)); ey = sy + L1 * math.cos(math.radians(a1))
    hx = ex + L2 * math.sin(math.radians(a2)); hy = ey + L2 * math.cos(math.radians(a2))
    return (sx, sy), (ex, ey), (hx, hy)


def face(c, H, expr, mouth, blink, look):
    """Mặt nhìn 3/4 sang phải, tâm đầu (0,0)."""
    s = []
    k = H
    # mắt
    eyes = [(0.17, -0.02, 1.0), (-0.11, -0.02, 0.82)]
    for ex, ey, sc in eyes:
        X, Y = ex * k, ey * k
        rx, ry = 0.085 * k * sc, 0.062 * k
        if expr == 'shock':
            ry *= 1.35
        if blink or expr in ('happy',):
            if expr == 'happy':
                s.append(f'<path d="M{P(X - rx, Y + 2)} Q{P(X, Y - ry * 1.2)} {P(X + rx, Y + 2)}" fill="none" stroke="{INK}" stroke-width="{0.022 * k:.1f}" stroke-linecap="round"/>')
            else:
                s.append(f'<path d="M{P(X - rx, Y)} Q{P(X, Y + ry * 0.5)} {P(X + rx, Y)}" fill="none" stroke="{INK}" stroke-width="{0.02 * k:.1f}" stroke-linecap="round"/>')
            continue
        s.append(f'<ellipse cx="{X:.1f}" cy="{Y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="#fff" stroke="{INK}" stroke-width="{0.016 * k:.1f}"/>')
        ir = 0.046 * k * (0.75 if expr == 'shock' else 1)
        ix = X + rx * 0.25 + look * rx * 0.3
        s.append(f'<circle cx="{ix:.1f}" cy="{Y + 1:.1f}" r="{ir:.1f}" fill="#3a2a20"/>')
        s.append(f'<circle cx="{ix:.1f}" cy="{Y + 1:.1f}" r="{ir * 0.5:.1f}" fill="#000"/>')
        s.append(f'<circle cx="{ix + ir * 0.35:.1f}" cy="{Y - ir * 0.35:.1f}" r="{ir * 0.3:.1f}" fill="#fff"/>')
        if c['sex'] == 'f':
            s.append(f'<path d="M{P(X - rx * 1.05, Y - ry * 0.3)} Q{P(X, Y - ry * 1.45)} {P(X + rx * 1.2, Y - ry * 0.6)}" fill="none" stroke="{INK}" stroke-width="{0.026 * k:.1f}" stroke-linecap="round"/>')
        else:
            s.append(f'<path d="M{P(X - rx, Y - ry * 0.55)} Q{P(X, Y - ry * 1.15)} {P(X + rx, Y - ry * 0.55)}" fill="none" stroke="{INK}" stroke-width="{0.018 * k:.1f}"/>')
    # lông mày
    br = {'neutral': (0, 0), 'happy': (-4, 0), 'angry': (14, 6), 'sad': (-14, -4), 'shock': (-8, -10), 'guilty': (-12, -2), 'smirk': (6, 0)}[expr]
    for (ex, ey, sc), side in zip(eyes, (1, -1)):
        X, Y = ex * k, (ey - 0.13) * k + br[1]
        w = 0.1 * k * sc
        ang = br[0] * side
        s.append(f'<path d="M{P(X - w, Y)} L{P(X + w, Y)}" stroke="{c["hair_d"]}" stroke-width="{0.03 * k:.1f}" stroke-linecap="round" transform="rotate({ang} {X:.1f} {Y:.1f})"/>')
    # kính
    if c.get('glasses'):
        for ex, ey, sc in eyes:
            X, Y = ex * k + 2, ey * k + 2
            s.append(f'<rect x="{X - 0.12 * k * sc:.1f}" y="{Y - 0.09 * k:.1f}" width="{0.24 * k * sc:.1f}" height="{0.17 * k:.1f}" rx="{0.05 * k:.1f}" fill="#ffffff22" stroke="{INK}" stroke-width="{0.028 * k:.1f}"/>')
        s.append(f'<path d="M{P(0.05 * k, -0.0 * k)} L{P(-0.015 * k, 0)}" stroke="{INK}" stroke-width="{0.025 * k:.1f}"/>')
        s.append(f'<path d="M{P(-0.22 * k, -0.02 * k)} L{P(-0.36 * k, -0.04 * k)}" stroke="{INK}" stroke-width="{0.025 * k:.1f}"/>')
    # mũi
    s.append(f'<path d="M{P(0.27 * k, 0.05 * k)} Q{P(0.33 * k, 0.15 * k)} {P(0.24 * k, 0.17 * k)}" fill="none" stroke="{c["skin_d"]}" stroke-width="{0.022 * k:.1f}" stroke-linecap="round"/>')
    # má hồng
    if c['sex'] == 'f' or expr in ('happy', 'guilty'):
        s.append(f'<ellipse cx="{0.2 * k:.1f}" cy="{0.13 * k:.1f}" rx="{0.07 * k:.1f}" ry="{0.035 * k:.1f}" fill="#ff8a8a" opacity="0.35"/>')
    if c.get('mustache'):
        s.append(f'<path d="M{P(0.0 * k, 0.27 * k)} Q{P(0.13 * k, 0.17 * k)} {P(0.27 * k, 0.27 * k)} Q{P(0.13 * k, 0.23 * k)} {P(0.0 * k, 0.27 * k)} Z" fill="{c["hair_d"]}" stroke="{INK}" stroke-width="{0.012 * k:.1f}"/>')
    # miệng (mouth 0..1 = độ mở theo giọng)
    mx, my = 0.13 * k, 0.31 * k
    lip = c.get('lips', '#a8463e')
    if mouth > 0.08:
        h = (0.03 + 0.1 * mouth) * k
        w = (0.07 + 0.03 * mouth) * k
        s.append(f'<path d="M{P(mx - w, my)} Q{P(mx, my - 0.025 * k)} {P(mx + w, my)} Q{P(mx, my + h * 1.6)} {P(mx - w, my)} Z" fill="#5a1a1a" stroke="{INK}" stroke-width="{0.016 * k:.1f}"/>')
        s.append(f'<ellipse cx="{mx:.1f}" cy="{my + h * 0.75:.1f}" rx="{w * 0.5:.1f}" ry="{h * 0.35:.1f}" fill="#d0605a"/>')
    else:
        curve = {'happy': 0.06, 'smirk': 0.03, 'sad': -0.04, 'angry': -0.03, 'guilty': -0.02, 'shock': 0, 'neutral': 0.012}[expr]
        w = 0.075 * k
        if expr == 'shock':
            s.append(f'<ellipse cx="{mx:.1f}" cy="{my + 4:.1f}" rx="{0.035 * k:.1f}" ry="{0.05 * k:.1f}" fill="#5a1a1a" stroke="{INK}" stroke-width="{0.014 * k:.1f}"/>')
        else:
            y2 = my - (0.025 * k if expr == 'smirk' else 0)
            s.append(f'<path d="M{P(mx - w, my)} Q{P(mx, my + curve * k)} {P(mx + w, y2)}" fill="none" stroke="{lip if c["sex"] == "f" else INK}" stroke-width="{0.024 * k:.1f}" stroke-linecap="round"/>')
    # ký hiệu cảm xúc
    if expr == 'angry':
        s.append(f'<path d="M{P(0.28 * k, -0.42 * k)} l8,8 m0,-8 l-8,8" stroke="#e02a2a" stroke-width="5" stroke-linecap="round"/>')
    if expr in ('guilty', 'shock'):
        s.append(f'<path d="M{P(-0.36 * k, -0.25 * k)} q-8,16 0,22 q8,-6 0,-22z" fill="#9fd7ff" stroke="{INK}" stroke-width="2.5"/>')
    if expr == 'sad':
        s.append(f'<path d="M{P(0.2 * k, 0.05 * k)} q-6,14 0,20 q6,-6 0,-20z" fill="#9fd7ff" stroke="{INK}" stroke-width="2"/>')
    return s


def hair_back(c, k):
    st = c.get('hairstyle')
    if st == 'wavy':
        return (f'M{P(-0.5 * k, -0.2 * k)} C{P(-0.75 * k, 0.5 * k)} {P(-0.55 * k, 1.1 * k)} {P(-0.7 * k, 1.55 * k)} '
                f'C{P(-0.3 * k, 1.75 * k)} {P(0.0 * k, 1.5 * k)} {P(0.15 * k, 1.6 * k)} C{P(0.45 * k, 1.5 * k)} {P(0.55 * k, 1.0 * k)} {P(0.42 * k, 0.6 * k)} '
                f'C{P(0.55 * k, 0.2 * k)} {P(0.55 * k, -0.6 * k)} {P(0, -0.66 * k)} C{P(-0.45 * k, -0.66 * k)} {P(-0.55 * k, -0.45 * k)} {P(-0.5 * k, -0.2 * k)} Z')
    if st == 'ponytail':
        return (f'M{P(-0.46 * k, -0.3 * k)} C{P(-0.75 * k, -0.2 * k)} {P(-0.85 * k, 0.5 * k)} {P(-0.62 * k, 1.0 * k)} '
                f'C{P(-0.5 * k, 0.6 * k)} {P(-0.55 * k, 0.2 * k)} {P(-0.4 * k, 0.05 * k)} '
                f'C{P(-0.2 * k, -0.62 * k)} {P(0.3 * k, -0.7 * k)} {P(0.45 * k, -0.3 * k)} C{P(0.3 * k, -0.68 * k)} {P(-0.3 * k, -0.68 * k)} {P(-0.46 * k, -0.3 * k)} Z')
    if st == 'bun':
        return (f'M{P(-0.42 * k, -0.62 * k)} C{P(-0.62 * k, -0.95 * k)} {P(-0.12 * k, -1.08 * k)} {P(-0.06 * k, -0.78 * k)} '
                f'C{P(-0.1 * k, -0.6 * k)} {P(-0.3 * k, -0.5 * k)} {P(-0.42 * k, -0.62 * k)} Z')
    if st == 'bob':
        return (f'M{P(-0.5 * k, -0.25 * k)} C{P(-0.58 * k, 0.3 * k)} {P(-0.55 * k, 0.55 * k)} {P(-0.4 * k, 0.62 * k)} L{P(0.25 * k, 0.6 * k)} L{P(0.46 * k, 0.3 * k)} '
                f'C{P(0.55 * k, -0.2 * k)} {P(0.5 * k, -0.65 * k)} {P(0, -0.66 * k)} C{P(-0.42 * k, -0.66 * k)} {P(-0.52 * k, -0.5 * k)} {P(-0.5 * k, -0.25 * k)} Z')
    if st == 'straight':
        return (f'M{P(-0.48 * k, -0.25 * k)} C{P(-0.56 * k, 0.6 * k)} {P(-0.6 * k, 1.1 * k)} {P(-0.45 * k, 1.35 * k)} Q{P(-0.2 * k, 1.45 * k)} {P(0.05 * k, 1.3 * k)} L{P(0.44 * k, 0.4 * k)} '
                f'C{P(0.55 * k, -0.2 * k)} {P(0.5 * k, -0.65 * k)} {P(0, -0.66 * k)} C{P(-0.42 * k, -0.66 * k)} {P(-0.5 * k, -0.5 * k)} {P(-0.48 * k, -0.25 * k)} Z')
    return None


def hair_front(c, k):
    st = c.get('hairstyle')
    if st == 'wavy':
        return (f'M{P(-0.47 * k, 0.05 * k)} C{P(-0.55 * k, -0.6 * k)} {P(0.3 * k, -0.78 * k)} {P(0.48 * k, -0.18 * k)} '
                f'C{P(0.3 * k, -0.42 * k)} {P(0.05 * k, -0.38 * k)} {P(-0.05 * k, -0.28 * k)} C{P(-0.2 * k, -0.35 * k)} {P(-0.3 * k, -0.15 * k)} {P(-0.47 * k, 0.05 * k)} Z')
    if st in ('ponytail', 'bun'):
        return (f'M{P(-0.45 * k, 0.0)} C{P(-0.52 * k, -0.6 * k)} {P(0.3 * k, -0.78 * k)} {P(0.47 * k, -0.15 * k)} '
                f'C{P(0.3 * k, -0.4 * k)} {P(0.05 * k, -0.44 * k)} {P(-0.08 * k, -0.36 * k)} C{P(-0.22 * k, -0.32 * k)} {P(-0.35 * k, -0.15 * k)} {P(-0.45 * k, 0.0)} Z')
    if st == 'bob':
        return (f'M{P(-0.48 * k, 0.12 * k)} C{P(-0.52 * k, -0.62 * k)} {P(0.35 * k, -0.78 * k)} {P(0.48 * k, -0.05 * k)} '
                f'L{P(0.4 * k, -0.2 * k)} L{P(0.3 * k, -0.1 * k)} L{P(0.22 * k, -0.28 * k)} L{P(0.1 * k, -0.16 * k)} L{P(0.0, -0.32 * k)} C{P(-0.2 * k, -0.35 * k)} {P(-0.35 * k, -0.2 * k)} {P(-0.48 * k, 0.12 * k)} Z')
    if st == 'straight':
        return (f'M{P(-0.47 * k, 0.1 * k)} C{P(-0.52 * k, -0.62 * k)} {P(0.35 * k, -0.78 * k)} {P(0.47 * k, -0.1 * k)} '
                f'C{P(0.35 * k, -0.45 * k)} {P(0.1 * k, -0.5 * k)} {P(-0.02 * k, -0.47 * k)} C{P(-0.2 * k, -0.4 * k)} {P(-0.35 * k, -0.2 * k)} {P(-0.47 * k, 0.1 * k)} Z')
    if st == 'slick':   # vuốt keo ra sau, cao, bóng
        return (f'M{P(-0.44 * k, 0.0)} C{P(-0.52 * k, -0.62 * k)} {P(-0.05 * k, -0.9 * k)} {P(0.4 * k, -0.72 * k)} '
                f'C{P(0.52 * k, -0.62 * k)} {P(0.5 * k, -0.45 * k)} {P(0.44 * k, -0.36 * k)} C{P(0.2 * k, -0.5 * k)} {P(-0.1 * k, -0.5 * k)} {P(-0.25 * k, -0.4 * k)} '
                f'C{P(-0.32 * k, -0.25 * k)} {P(-0.34 * k, -0.1 * k)} {P(-0.44 * k, 0.0)} Z')
    if st == 'part':    # rẽ ngôi lệch gọn gàng
        return (f'M{P(-0.44 * k, 0.04 * k)} C{P(-0.55 * k, -0.6 * k)} {P(-0.05 * k, -0.82 * k)} {P(0.34 * k, -0.66 * k)} '
                f'C{P(0.5 * k, -0.58 * k)} {P(0.5 * k, -0.4 * k)} {P(0.46 * k, -0.3 * k)} L{P(0.05 * k, -0.42 * k)} L{P(-0.12 * k, -0.56 * k)} '
                f'C{P(-0.2 * k, -0.4 * k)} {P(-0.3 * k, -0.1 * k)} {P(-0.44 * k, 0.04 * k)} Z')
    if st == 'messy':   # tóc rối, lởm chởm
        return (f'M{P(-0.45 * k, 0.05 * k)} C{P(-0.58 * k, -0.5 * k)} {P(-0.25 * k, -0.86 * k)} {P(0.2 * k, -0.76 * k)} '
                f'L{P(0.36 * k, -0.84 * k)} L{P(0.34 * k, -0.66 * k)} L{P(0.55 * k, -0.62 * k)} L{P(0.44 * k, -0.48 * k)} L{P(0.52 * k, -0.24 * k)} '
                f'L{P(0.3 * k, -0.38 * k)} L{P(0.22 * k, -0.22 * k)} L{P(0.1 * k, -0.4 * k)} L{P(-0.04 * k, -0.24 * k)} L{P(-0.14 * k, -0.4 * k)} '
                f'C{P(-0.26 * k, -0.24 * k)} {P(-0.32 * k, -0.06 * k)} {P(-0.45 * k, 0.05 * k)} Z')
    # nam: tóc ngắn rẽ ngôi, mái hất
    return (f'M{P(-0.44 * k, 0.02 * k)} C{P(-0.55 * k, -0.55 * k)} {P(-0.1 * k, -0.85 * k)} {P(0.32 * k, -0.68 * k)} '
            f'C{P(0.55 * k, -0.6 * k)} {P(0.52 * k, -0.35 * k)} {P(0.45 * k, -0.22 * k)} C{P(0.3 * k, -0.4 * k)} {P(0.0, -0.42 * k)} {P(-0.15 * k, -0.33 * k)} '
            f'C{P(-0.25 * k, -0.2 * k)} {P(-0.3 * k, -0.05 * k)} {P(-0.44 * k, 0.02 * k)} Z')


def character(name, x, y, H=100, facing=1, expr='neutral', mouth=0.0, blink=False,
              pose=None, head_rot=0.0, lean=0.0, look=0.0, walk=None, bob=0.0, tag=True, label=None,
              sit=False, prop=None, tears=0.0, pale=0.0, alpha=1.0, bag=True, wet=0.0, stain=0.0):
    """Vẽ nhân vật đứng, chân ở (x,y). pose: dict góc tay {ra1,ra2,la1,la2} (độ, 0 = thẳng xuống, + = ra phía trước).
    walk: pha 0..1 khi đi; bob: nhún thân (px)."""
    c = CAST[name]
    k = H * c['h']
    pose = dict(dict(ra1=8, ra2=4, la1=-6, la2=-2), **(pose or {}))
    back, front = [], []
    out = []
    # khung xương (hướng phải)
    hk = k * c.get('headk', 1.45)  # đầu to kiểu webtoon
    hip_y = (-1.45 * k if sit else -2.75 * k) + bob
    sh_y = hip_y - 1.5 * k
    hw = 0.92 * k if c['sex'] == 'm' else 0.68 * k
    waist = 0.62 * k if c['sex'] == 'm' else 0.44 * k
    if c.get('fat'):
        hw *= 1.1; waist *= 1.5
    hipw = 0.66 * k if c['sex'] == 'm' else 0.72 * k
    # chân
    if walk is not None:
        ph = walk * 2 * math.pi
        legs = [(math.sin(ph) * 22, max(0, -math.sin(ph)) * 28), (-math.sin(ph) * 22, max(0, math.sin(ph)) * 28)]
    else:
        legs = [(4, 0), (-6, 0)]
    leg_w = 0.36 * k if c['sex'] == 'm' else 0.26 * k
    for i, (ang, knee) in enumerate(legs):
        hx = (0.28 if i == 0 else -0.22) * k
        hip = (hx, hip_y)
        kx = hx + 1.4 * k * math.sin(math.radians(ang)); ky = hip_y + 1.4 * k * math.cos(math.radians(ang))
        fx = kx + 1.35 * k * math.sin(math.radians(ang - knee)); fy = min(0, ky + 1.35 * k * math.cos(math.radians(ang - knee)))
        if sit:
            kx, ky = hx + 1.25 * k + (0.08 * k if i == 0 else 0), hip_y - 0.05 * k
            fx, fy = kx + 0.05 * k, 0
        col = c['bottom'] if (c['sex'] == 'm') else c['skin']
        if c['sex'] == 'm' and i == 1:
            col = c['bottom_d']
        L = limb([hip, (kx, ky), (fx, fy - 0.1 * k)], leg_w, col)
        shoe = (f'M{P(fx - 0.18 * k, fy - 0.16 * k)} Q{P(fx + 0.1 * k, fy - 0.26 * k)} {P(fx + 0.42 * k, fy - 0.06 * k)} '
                f'L{P(fx + 0.42 * k, fy)} L{P(fx - 0.2 * k, fy)} Z')
        S = two(shoe, c['shoe'])
        tgt = back if i == 1 else front
        tgt.append((L, S))
    for L, S in back + front:
        out += [L[0], S[0]]
    for L, S in back + front:
        out += [L[1], S[1]]
    # váy / quần phần trên
    if c['sex'] == 'f' and sit:
        sk = (f'M{P(-hipw * 0.9, hip_y - 0.55 * k)} L{P(hipw * 0.8, hip_y - 0.55 * k)} L{P(1.35 * k, hip_y - 0.32 * k)} '
              f'L{P(1.38 * k, hip_y + 0.28 * k)} L{P(-hipw * 0.9, hip_y + 0.3 * k)} Z')
        out += list(two(sk, c['bottom']))
    elif c['sex'] == 'f':
        hem = hip_y + (1.35 if c.get('dress') else 1.25) * k
        sk = (f'M{P(-hipw * 0.85, hip_y - 0.55 * k)} L{P(hipw * 0.9, hip_y - 0.55 * k)} L{P(hipw * 1.0, hem)} '
              f'Q{P(0, hem + 0.08 * k)} {P(-hipw * 1.0, hem)} Z')
        out += list(two(sk, c['bottom']))
        out.append(f'<path d="M{P(-hipw * 0.2, hip_y - 0.2 * k)} L{P(-hipw * 0.5, hem - 4)}" stroke="{c["bottom_d"]}" stroke-width="6" opacity="0.7"/>')
    elif sit:
        pt = (f'M{P(-hipw, hip_y - 0.45 * k)} L{P(hipw, hip_y - 0.45 * k)} L{P(1.4 * k, hip_y - 0.25 * k)} L{P(1.4 * k, hip_y + 0.3 * k)} L{P(-hipw * 1.05, hip_y + 0.35 * k)} Z')
        out += list(two(pt, c['bottom']))
    else:
        pt = (f'M{P(-hipw, hip_y - 0.45 * k)} L{P(hipw, hip_y - 0.45 * k)} L{P(hipw * 1.05, hip_y + 0.35 * k)} L{P(-hipw * 1.05, hip_y + 0.35 * k)} Z')
        out += list(two(pt, c['bottom']))
    # tay sau
    def arm(a1, a2, side):
        sx = (0.72 if side > 0 else -0.6) * hw
        pts = arm_pts(sx, sh_y + 0.22 * k, a1, a2, 1.05 * k, 1.0 * k)
        w = 0.3 * k if c['sex'] == 'm' else 0.24 * k
        sleeve = c['top'] if side > 0 else c['top_d']
        if c.get('dress'):
            up = limb(pts[:2], w, sleeve)
            lo = limb(pts[1:], w * 0.8, c['skin'])
        elif c['sex'] == 'f':
            up = limb(pts[:2], w, sleeve)
            lo = limb([pts[1], (pts[1][0] * 0.6 + pts[2][0] * 0.4, pts[1][1] * 0.6 + pts[2][1] * 0.4)], w, sleeve)
            lo2 = limb([pts[1], pts[2]], w * 0.75, c['skin'])
            lo = (lo2[0] + lo[0], lo2[1] + lo[1])
        else:
            up = limb(pts, w, sleeve)
            lo = ('', '')
        hx, hy = pts[2]
        hand = f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="{0.15 * k:.1f}" fill="{c["skin"] if side > 0 else c["skin_d"]}" stroke="{INK}" stroke-width="{OL * 1.4}"/>'
        return up[0] + lo[0] + up[1] + lo[1] + hand, (hx, hy)
    back_arm, lh = arm(pose['la1'], pose['la2'], -1)
    out.append(back_arm)
    hcx, hcy = 0.04 * k, sh_y - 0.3 * k - 0.5 * hk
    hb = hair_back(c, hk)
    if hb:
        out.append(f'<g transform="translate({hcx:.1f},{hcy:.1f}) rotate({head_rot:.1f})">' + ''.join(two(hb, c['hair'])) + '</g>')
    # túi xách
    if c.get('bag') and bag:
        bx, by = lh
        out.append(f'<path d="M{P(bx - 10, by)} Q{P(bx + 10, by - 60)} {P(bx + 30, by)}" fill="none" stroke="{INK}" stroke-width="7"/>')
        out += list(two(f'M{P(bx - 40, by)} L{P(bx + 60, by)} L{P(bx + 70, by + 90)} L{P(bx - 50, by + 90)} Z', c['bag']))
        out.append(f'<rect x="{bx + 2:.1f}" y="{by + 20:.1f}" width="18" height="10" rx="3" fill="#d4af37"/>')
    if c.get('backpack') and bag:
        bpx = -hw * 1.05
        out += list(two(f'M{P(bpx - 0.42 * k, sh_y + 0.05 * k)} Q{P(bpx - 0.1 * k, sh_y - 0.2 * k)} {P(bpx + 0.35 * k, sh_y + 0.05 * k)} '
                        f'L{P(bpx + 0.38 * k, hip_y - 0.55 * k)} Q{P(bpx - 0.05 * k, hip_y - 0.4 * k)} {P(bpx - 0.46 * k, hip_y - 0.6 * k)} Z', c['backpack']))
        out.append(f'<path d="M{P(bpx - 0.36 * k, sh_y + 0.75 * k)} L{P(bpx + 0.3 * k, sh_y + 0.75 * k)}" stroke="{INK}" stroke-width="4" stroke-dasharray="8 6"/>')
        out.append(f'<rect x="{bpx - 0.3 * k:.1f}" y="{sh_y + 0.85 * k:.1f}" width="{0.5 * k:.1f}" height="{0.4 * k:.1f}" rx="8" fill="#4d583c" stroke="{INK}" stroke-width="4"/>')
    # thân áo
    torso = (f'M{P(-hw * 0.8, sh_y - 0.12 * k)} Q{P(0, sh_y - 0.22 * k)} {P(hw * 0.8, sh_y - 0.12 * k)} Q{P(hw * 1.02, sh_y - 0.08 * k)} {P(hw, sh_y + 0.12 * k)} '
             f'C{P(hw * 1.05, sh_y + 0.6 * k)} {P(waist * 1.1, hip_y - 0.9 * k)} {P(waist, hip_y - 0.45 * k)} '
             f'L{P(-waist, hip_y - 0.45 * k)} C{P(-waist * 1.1, hip_y - 0.9 * k)} {P(-hw * 1.05, sh_y + 0.6 * k)} {P(-hw, sh_y + 0.12 * k)} Q{P(-hw * 1.02, sh_y - 0.08 * k)} {P(-hw * 0.8, sh_y - 0.12 * k)} Z')
    if c['sex'] == 'm':
        torso = torso.replace(f'L{P(-waist, hip_y - 0.45 * k)}', f'L{P(-waist, hip_y - 0.45 * k)}')
    out += list(two(torso, c['top']))
    # bóng thân phía sau
    out.append(f'<path d="M{P(-hw * 0.95, sh_y + 0.05 * k)} C{P(-hw * 1.0, sh_y + 0.6 * k)} {P(-waist * 1.05, hip_y - 0.9 * k)} {P(-waist * 0.98, hip_y - 0.47 * k)} L{P(-waist * 0.55, hip_y - 0.47 * k)} C{P(-hw * 0.6, sh_y + 0.9 * k)} {P(-hw * 0.7, sh_y + 0.3 * k)} {P(-hw * 0.6, sh_y + 0.02 * k)} Z" fill="{c["top_d"]}"/>')
    # cổ áo / cà vạt / dây thẻ
    if c['sex'] == 'm' and c.get('jacket'):
        vy = sh_y + 1.05 * k
        out.append(f'<path d="M{P(-0.3 * k, sh_y - 0.08 * k)} L{P(0.06 * k, vy)} L{P(0.4 * k, sh_y - 0.08 * k)} Z" fill="#fbfbf8" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>')
        out.append(f'<path d="M{P(-0.22 * k, sh_y - 0.05 * k)} L{P(0.05 * k, sh_y + 0.25 * k)} L{P(0.3 * k, sh_y - 0.05 * k)}" fill="#fff" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>')
    if c['sex'] == 'm' and not c.get('jacket'):
        out.append(f'<path d="M{P(-0.22 * k, sh_y - 0.05 * k)} L{P(0.05 * k, sh_y + 0.3 * k)} L{P(0.3 * k, sh_y - 0.05 * k)}" fill="{c.get("collar", "#fff")}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>')
    if c['sex'] == 'm':
        if c.get('tie'): out += list(two(f'M{P(0.0, sh_y + 0.22 * k)} L{P(0.12 * k, sh_y + 0.22 * k)} L{P(0.18 * k, sh_y + 1.35 * k)} L{P(0.06 * k, sh_y + 1.5 * k)} L{P(-0.05 * k, sh_y + 1.35 * k)} Z', c['tie'], o=2.5))
        if c.get('tie'): out.append(f'<path d="M{P(-waist, hip_y - 0.45 * k)} L{P(waist, hip_y - 0.45 * k)}" stroke="#111" stroke-width="{0.12 * k:.1f}"/>')
        if c.get('jacket'):
            vy = sh_y + 1.05 * k
            out += list(two(f'M{P(-0.32 * k, sh_y - 0.1 * k)} L{P(-0.1 * k, sh_y + 0.45 * k)} L{P(-0.26 * k, sh_y + 0.5 * k)} L{P(0.04 * k, vy)} L{P(-0.4 * k, sh_y + 0.2 * k)} Z', c['top_d'], o=2.5))
            out += list(two(f'M{P(0.42 * k, sh_y - 0.1 * k)} L{P(0.22 * k, sh_y + 0.45 * k)} L{P(0.4 * k, sh_y + 0.5 * k)} L{P(0.08 * k, vy)} L{P(0.52 * k, sh_y + 0.2 * k)} Z', c['top_d'], o=2.5))
            for by in (vy + 0.18 * k, vy + 0.5 * k):
                out.append(f'<circle cx="{0.07 * k:.1f}" cy="{by:.1f}" r="{0.05 * k:.1f}" fill="{INK}"/>')
            out.append(f'<path d="M{P(0.5 * k, sh_y + 0.55 * k)} l{0.22 * k:.1f},0" stroke="#fff" stroke-width="5" stroke-linecap="round"/>')
        if c.get('patch'):
            px_, py_ = -0.55 * k, sh_y + 0.55 * k
            out.append(f'<rect x="{px_:.1f}" y="{py_:.1f}" width="{0.34 * k:.1f}" height="{0.3 * k:.1f}" fill="#b6a789" stroke="{INK}" stroke-width="3" transform="rotate(-6 {px_:.1f} {py_:.1f})"/>'
                       f'<rect x="{px_ + 4:.1f}" y="{py_ + 4:.1f}" width="{0.34 * k - 8:.1f}" height="{0.3 * k - 8:.1f}" fill="none" stroke="#6b5f48" stroke-width="2.5" stroke-dasharray="5 4" transform="rotate(-6 {px_:.1f} {py_:.1f})"/>')
            out.append(f'<rect x="{0.2 * k:.1f}" y="{sh_y + 0.4 * k:.1f}" width="{0.3 * k:.1f}" height="{0.3 * k:.1f}" fill="none" stroke="{c["top_d"]}" stroke-width="5"/>')
            for yy in (0.5, 1.0, 1.4):
                out.append(f'<circle cx="{0.05 * k:.1f}" cy="{sh_y + yy * k:.1f}" r="{0.035 * k:.1f}" fill="#8f846d"/>')
            out.append(f'<path d="M{P(-0.1 * k, sh_y + 1.7 * k)} q{0.1 * k:.1f},{-0.08 * k:.1f} {0.2 * k:.1f},0 M{P(0.25 * k, sh_y + 1.2 * k)} q{0.08 * k:.1f},{0.06 * k:.1f} {0.16 * k:.1f},0" stroke="{c["top_d"]}" stroke-width="4" fill="none"/>')
        if c.get('backpack') and bag:
            out.append(f'<path d="M{P(-0.45 * k, sh_y - 0.1 * k)} Q{P(-0.62 * k, sh_y + 0.7 * k)} {P(-0.5 * k, sh_y + 1.35 * k)}" stroke="{INK}" stroke-width="{0.16 * k:.1f}" fill="none" stroke-linecap="round"/>'
                       f'<path d="M{P(-0.45 * k, sh_y - 0.1 * k)} Q{P(-0.62 * k, sh_y + 0.7 * k)} {P(-0.5 * k, sh_y + 1.35 * k)}" stroke="{c["backpack"]}" stroke-width="{0.1 * k:.1f}" fill="none" stroke-linecap="round"/>'
                       f'<path d="M{P(0.55 * k, sh_y - 0.05 * k)} Q{P(0.72 * k, sh_y + 0.6 * k)} {P(0.66 * k, sh_y + 1.2 * k)}" stroke="{INK}" stroke-width="{0.16 * k:.1f}" fill="none" stroke-linecap="round"/>'
                       f'<path d="M{P(0.55 * k, sh_y - 0.05 * k)} Q{P(0.72 * k, sh_y + 0.6 * k)} {P(0.66 * k, sh_y + 1.2 * k)}" stroke="{c["backpack"]}" stroke-width="{0.1 * k:.1f}" fill="none" stroke-linecap="round"/>')
    elif c.get('aodai'):
        out += list(two(f'M{P(-0.2 * k, sh_y - 0.32 * k)} L{P(0.26 * k, sh_y - 0.32 * k)} L{P(0.28 * k, sh_y + 0.02 * k)} L{P(-0.22 * k, sh_y + 0.02 * k)} Z', c['top'], o=3))
        out.append(f'<path d="M{P(0.04 * k, sh_y + 0.02 * k)} Q{P(0.35 * k, sh_y + 0.1 * k)} {P(0.5 * k, sh_y + 0.45 * k)}" fill="none" stroke="{c["top_d"]}" stroke-width="5"/>')
        for bx_, by_ in ((0.2, 0.12), (0.36, 0.24), (0.46, 0.38)):
            out.append(f'<circle cx="{bx_ * k:.1f}" cy="{sh_y + by_ * k:.1f}" r="4" fill="#fff" stroke="{INK}" stroke-width="2"/>')
        if c.get('lanyard'):
            out.append(f'<path d="M{P(-0.25 * k, sh_y)} L{P(0.0, sh_y + 1.1 * k)} L{P(0.32 * k, sh_y)}" fill="none" stroke="{c["lanyard"]}" stroke-width="7"/>')
            out.append(f'<rect x="{-0.14 * k:.1f}" y="{sh_y + 1.1 * k:.1f}" width="{0.3 * k:.1f}" height="{0.4 * k:.1f}" rx="5" fill="#fff" stroke="{INK}" stroke-width="4"/>'
                       f'<rect x="{-0.1 * k:.1f}" y="{sh_y + 1.16 * k:.1f}" width="{0.22 * k:.1f}" height="{0.08 * k:.1f}" fill="#2e9bd6"/>')
    elif c.get('dress'):
        out.append(f'<path d="M{P(-0.3 * k, sh_y - 0.04 * k)} L{P(0.12 * k, sh_y + 0.75 * k)} L{P(0.42 * k, sh_y - 0.04 * k)}" fill="{c["skin"]}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>')
        if c.get('earrings'):
            out.append(f'<path d="M{P(-0.15 * k, sh_y + 0.35 * k)} Q{P(0.1 * k, sh_y + 0.7 * k)} {P(0.32 * k, sh_y + 0.3 * k)}" fill="none" stroke="{c["earrings"]}" stroke-width="4"/><circle cx="{0.1 * k:.1f}" cy="{sh_y + 0.6 * k:.1f}" r="7" fill="{c["earrings"]}" stroke="{INK}" stroke-width="2"/>')
        out.append(f'<path d="M{P(-waist, hip_y - 0.6 * k)} Q{P(0, hip_y - 0.45 * k)} {P(waist, hip_y - 0.62 * k)}" stroke="{c["top_d"]}" stroke-width="10" fill="none"/>')
    else:
        out.append(f'<path d="M{P(-0.2 * k, sh_y - 0.05 * k)} L{P(0.08 * k, sh_y + 0.35 * k)} L{P(0.34 * k, sh_y - 0.05 * k)}" fill="{c["skin"]}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>')
        if c.get('lanyard'):
            out.append(f'<path d="M{P(-0.25 * k, sh_y)} L{P(0.0, sh_y + 1.1 * k)} L{P(0.32 * k, sh_y)}" fill="none" stroke="{c["lanyard"]}" stroke-width="7"/>')
            out.append(f'<rect x="{-0.14 * k:.1f}" y="{sh_y + 1.1 * k:.1f}" width="{0.3 * k:.1f}" height="{0.4 * k:.1f}" rx="5" fill="#fff" stroke="{INK}" stroke-width="4"/>')
    if wet > 0:
        for (ex_, ey_, rr_) in ((-0.3, 0.3, 0.32), (0.25, 0.9, 0.28), (-0.1, 1.3, 0.22), (0.45, 0.2, 0.18)):
            out.append(f'<ellipse cx="{ex_ * k:.1f}" cy="{sh_y + ey_ * k:.1f}" rx="{rr_ * k:.1f}" ry="{rr_ * 0.7 * k:.1f}" fill="#4a5a70" opacity="{0.22 * wet:.2f}"/>')
    if stain > 0:
        out.append(f'<g opacity="{min(1, stain):.2f}"><path d="M{P(-0.1 * k, sh_y + 0.3 * k)} C{P(0.3 * k, sh_y + 0.2 * k)} {P(0.5 * k, sh_y + 0.5 * k)} {P(0.38 * k, sh_y + 0.8 * k)} '
                   f'C{P(0.5 * k, sh_y + 1.0 * k)} {P(0.3 * k, sh_y + 1.25 * k)} {P(0.15 * k, sh_y + 1.05 * k)} C{P(0.05 * k, sh_y + 1.4 * k)} {P(-0.25 * k, sh_y + 1.2 * k)} {P(-0.2 * k, sh_y + 0.85 * k)} '
                   f'C{P(-0.5 * k, sh_y + 0.7 * k)} {P(-0.35 * k, sh_y + 0.35 * k)} {P(-0.1 * k, sh_y + 0.3 * k)} Z" fill="#6b3f22" opacity="0.8"/>'
                   f'<path d="M{P(0.2 * k, sh_y + 1.25 * k)} q-4,30 2,50" stroke="#6b3f22" stroke-width="8" stroke-linecap="round" opacity="0.8"/></g>')
    # cổ
    neck_y = sh_y - 0.05 * k
    out += list(two(f'M{P(-0.12 * k, neck_y - 0.4 * k)} L{P(0.16 * k, neck_y - 0.4 * k)} L{P(0.19 * k, neck_y + 0.05 * k)} L{P(-0.15 * k, neck_y + 0.05 * k)} Z', c['skin_d'], o=3))
    # đầu
    head = []
    fd = (f'M{P(-0.4 * hk, -0.12 * hk)} C{P(-0.43 * hk, -0.62 * hk)} {P(0.43 * hk, -0.64 * hk)} {P(0.43 * hk, -0.1 * hk)} '
          f'C{P(0.44 * hk, 0.22 * hk)} {P(0.3 * hk, 0.46 * hk)} {P(0.1 * hk, 0.53 * hk)} C{P(-0.12 * hk, 0.53 * hk)} {P(-0.38 * hk, 0.32 * hk)} {P(-0.4 * hk, -0.12 * hk)} Z')
    head += list(two(fd, c['skin']))
    head.append(f'<ellipse cx="{-0.34 * hk:.1f}" cy="{0.03 * hk:.1f}" rx="{0.07 * hk:.1f}" ry="{0.1 * hk:.1f}" fill="{c["skin_d"]}" stroke="{INK}" stroke-width="4"/>')
    head += face(c, hk, expr, mouth, blink, look)
    if pale > 0:
        head.append(f'<path d="{fd}" fill="#9fb8c9" opacity="{0.22 * pale:.2f}"/>')
    if tears > 0:
        for tx in (0.17, -0.11):
            L_ = 0.35 * tears * hk
            head.append(f'<path d="M{P(tx * hk, 0.04 * hk)} q{-0.02 * hk:.1f},{L_ * 0.5:.1f} 0,{L_:.1f}" stroke="#8fd0ff" stroke-width="{0.035 * hk:.1f}" fill="none" stroke-linecap="round" opacity="0.9"/>')
    if c.get('earrings'):
        head.append(f'<circle cx="{-0.33 * hk:.1f}" cy="{0.16 * hk:.1f}" r="{0.04 * hk:.1f}" fill="{c["earrings"]}" stroke="{INK}" stroke-width="3"/>')
    hf = hair_front(c, hk)
    head += list(two(hf, c['hair']))
    if c.get('hairstyle') == 'slick':
        for dy in (-0.13, -0.07, -0.01):
            head.append(f'<path d="M{P(-0.25 * hk, (-0.42 + dy) * hk)} Q{P(0.05 * hk, (-0.62 + dy) * hk)} {P(0.32 * hk, (-0.5 + dy) * hk)}" fill="none" stroke="#fff" stroke-opacity="0.35" stroke-width="4"/>')
    if c.get('hairstyle') == 'part':
        head.append(f'<path d="M{P(-0.12 * hk, -0.56 * hk)} Q{P(0.0, -0.5 * hk)} {P(0.05 * hk, -0.42 * hk)}" fill="none" stroke="{c["hair_d"]}" stroke-width="4"/>')
    if c.get('ribbon'):
        rx_, ry_ = -0.42 * hk, -0.28 * hk
        head.append(f'<path d="M{P(rx_, ry_)} l-22,-16 l0,32 Z M{P(rx_, ry_)} l22,-16 l0,32 Z" fill="{c["ribbon"]}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
                    f'<circle cx="{rx_:.1f}" cy="{ry_:.1f}" r="7" fill="{c["ribbon"]}" stroke="{INK}" stroke-width="3"/>')
    if wet > 0:
        for dx, dy in ((0.38, -0.2), (-0.36, 0.05), (0.2, -0.35), (0.46, 0.08)):
            head.append(f'<path d="M{P(dx * hk, dy * hk)} q-5,12 0,17 q5,-5 0,-17z" fill="#9fd7ff" stroke="{INK}" stroke-width="2" opacity="{min(1, wet):.2f}"/>')
        head.append(f'<path d="{hf}" fill="#5b7a99" opacity="{0.18 * wet:.2f}"/>')
    head.append(f'<path d="M{P(-0.1 * hk, -0.55 * hk)} Q{P(0.15 * hk, -0.62 * hk)} {P(0.3 * hk, -0.5 * hk)}" fill="none" stroke="#ffffff" stroke-opacity="0.25" stroke-width="6" stroke-linecap="round"/>')
    out.append(f'<g transform="translate({hcx:.1f},{hcy:.1f}) rotate({head_rot:.1f})">' + ''.join(head) + '</g>')
    # tay trước
    fa, rh = arm(pose['ra1'], pose['ra2'], 1)
    out.append(fa)
    if c.get('watch'):
        out.append(f'<circle cx="{rh[0] - 0.12 * k:.1f}" cy="{rh[1] - 0.18 * k:.1f}" r="{0.08 * k:.1f}" fill="{c["watch"]}" stroke="{INK}" stroke-width="3"/>')
    hand_ = lambda px, py: f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{0.15 * k:.1f}" fill="{c["skin"]}" stroke="{INK}" stroke-width="{OL * 1.4}"/>'
    if prop == 'banhmi':
        px, py = rh
        out.append(f'<g transform="translate({px:.1f},{py:.1f}) rotate(-20)"><path d="M-70,-14 Q-80,-34 -50,-34 L60,-34 Q86,-30 76,-10 Q70,6 50,6 L-50,6 Q-72,6 -70,-14 Z" fill="#e3a857" stroke="{INK}" stroke-width="5"/>'
                   f'<path d="M-40,-30 l14,10 M-10,-32 l14,10 M20,-32 l14,10 M48,-30 l12,10" stroke="#b97a2e" stroke-width="5" stroke-linecap="round"/>'
                   f'<path d="M-56,2 L60,2" stroke="#7fb069" stroke-width="8"/></g>' + hand_(px, py))
    elif prop == 'khan':
        px, py = rh
        out.append(f'<g transform="translate({px:.1f},{py:.1f})"><path d="M-30,-10 L40,-24 L52,70 Q30,84 6,76 L-20,80 Z" fill="#fdfdfb" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
                   f'<path d="M-14,60 L44,50 M-16,46 L42,36" stroke="#9fc6dc" stroke-width="5"/></g>' + hand_(px, py))
    elif prop == 'tablet':
        px, py = rh
        out.append(f'<g transform="translate({px:.1f},{py - 0.2 * k:.1f}) rotate(-8)"><rect x="-70" y="-100" width="140" height="190" rx="12" fill="#1e2230" stroke="{INK}" stroke-width="6"/>'
                   f'<rect x="-58" y="-88" width="116" height="166" rx="4" fill="#dfeaf7"/><path d="M-48,40 L-20,10 L5,24 L44,-40" stroke="#c0392b" stroke-width="7" fill="none" stroke-linejoin="round"/>'
                   + ''.join(f'<rect x="{-48 + i * 24}" y="{60 - h}" width="16" height="{h}" fill="#3d5a99"/>' for i, h in enumerate((30, 44, 22, 52))) + '</g>' + hand_(px, py))
    elif prop == 'tien':
        px, py = rh
        out.append(f'<g transform="translate({px:.1f},{py:.1f}) rotate(-14)"><rect x="-10" y="-60" width="150" height="70" rx="4" fill="#7ed0d6" stroke="{INK}" stroke-width="5"/>'
                   f'<text x="65" y="-16" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="24" fill="#16525a">500.000</text></g>' + hand_(px, py))
    elif prop == 'gie':
        px, py = rh
        out.append(f'<path d="M{px - 40:.1f},{py + 10:.1f} Q{px:.1f},{py - 20:.1f} {px + 46:.1f},{py + 6:.1f} L{px + 30:.1f},{py + 56:.1f} Q{px - 4:.1f},{py + 40:.1f} {px - 34:.1f},{py + 54:.1f} Z" fill="#9aa3ad" stroke="{INK}" stroke-width="5"/>' + hand_(px, py))
    elif prop == 'hoso':
        px, py = rh
        out.append(f'<g transform="translate({px:.1f},{py:.1f}) rotate(-10)"><rect x="-20" y="-70" width="120" height="150" rx="6" fill="#c0392b" stroke="{INK}" stroke-width="5"/>'
                   f'<rect x="0" y="-50" width="80" height="26" fill="#fbf8f0" stroke="{INK}" stroke-width="3"/><path d="M8,-38 L72,-38" stroke="#c0392b" stroke-width="4"/></g>' + hand_(px, py))
    elif prop == 'tra':
        px, py = rh
        out.append(f'<g transform="translate({px:.1f},{py - 0.15 * k:.1f})"><ellipse cx="0" cy="26" rx="44" ry="9" fill="#fff" stroke="{INK}" stroke-width="5"/>'
                   f'<path d="M-28,-6 Q-28,24 0,24 Q28,24 28,-6 Z" fill="#fff" stroke="{INK}" stroke-width="5"/><ellipse cx="0" cy="-6" rx="28" ry="6" fill="#b8a14a" stroke="{INK}" stroke-width="4"/>'
                   f'<path d="M-8,-16 q-6,-12 0,-22 M8,-16 q6,-12 0,-22" stroke="#fff" stroke-width="4" fill="none" opacity="0.7"/></g>' + hand_(px, py))
    elif prop == 'coffee':
        px, py = rh
        out.append(f'<g transform="translate({px:.1f},{py - 0.2 * k:.1f})"><ellipse cx="0" cy="34" rx="46" ry="10" fill="#fff" stroke="{INK}" stroke-width="5"/>'
                   f'<path d="M-30,-14 L30,-14 L24,30 L-24,30 Z" fill="#fff" stroke="{INK}" stroke-width="5"/><ellipse cx="0" cy="-14" rx="30" ry="7" fill="#6b3f22" stroke="{INK}" stroke-width="4"/>'
                   f'<path d="M28,-4 q20,6 0,24" fill="none" stroke="{INK}" stroke-width="5"/></g>' + hand_(px, py))
    if prop == 'phone':
        px, py = rh
        out.append(f'<g transform="translate({px:.1f},{py:.1f}) rotate(-12)"><rect x="-6" y="{-0.62 * k:.1f}" width="{0.36 * k:.1f}" height="{0.62 * k:.1f}" rx="8" fill="#222" stroke="{INK}" stroke-width="5"/>'
                   f'<rect x="0" y="{-0.56 * k:.1f}" width="{0.24 * k:.1f}" height="{0.48 * k:.1f}" rx="4" fill="#7fc8ff"/></g>'
                   f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{0.15 * k:.1f}" fill="{c["skin"]}" stroke="{INK}" stroke-width="{OL * 1.4}"/>')
    elif prop == 'cup':
        px, py = rh
        out.append(f'<g transform="translate({px:.1f},{py - 0.3 * k:.1f})"><path d="M-22,-30 L22,-30 L17,30 L-17,30 Z" fill="#dff3ff" stroke="{INK}" stroke-width="5" opacity="0.95"/><rect x="-18" y="-6" width="36" height="32" fill="#9fd7ff"/></g>'
                   f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{0.15 * k:.1f}" fill="{c["skin"]}" stroke="{INK}" stroke-width="{OL * 1.4}"/>')
    elif prop == 'pen':
        px, py = rh
        out.append(f'<path d="M{px - 30:.1f},{py + 18:.1f} L{px + 34:.1f},{py - 22:.1f}" stroke="{INK}" stroke-width="11" stroke-linecap="round"/><path d="M{px - 30:.1f},{py + 18:.1f} L{px + 34:.1f},{py - 22:.1f}" stroke="#2f5fd0" stroke-width="6" stroke-linecap="round"/>'
                   f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{0.15 * k:.1f}" fill="{c["skin"]}" stroke="{INK}" stroke-width="{OL * 1.4}"/>')
    body = ''.join(out)
    g = f'<g opacity="{alpha:.2f}" transform="translate({x:.1f},{y:.1f}) scale({facing},1) rotate({lean:.1f} 0 {-3 * k:.1f})">{body}</g>'
    if tag:
        lab = label or {'MINH': 'MINH', 'LAN': 'LAN', 'HUONG': 'HƯƠNG', 'THAO': 'THẢO', 'CON': 'BI', 'MAI': 'MAI', 'TUAN': 'GĐ TUẤN', 'NV1': 'NHÂN VIÊN', 'NV2': 'NHÂN VIÊN', 'LA': 'NGƯỜI LẠ', 'BAN': 'BẠN HƯƠNG', 'KHAI': 'KHẢI', 'NGOC': 'NGỌC', 'VY': 'VY', 'HUNG': 'TP. HÙNG', 'DAT': 'TRỢ LÝ ĐẠT', 'BA': ''}.get(name, name)
        ty = y + (sh_y - 0.3 * k - 1.25 * hk)
        w = 22 * len(lab) + 34
        g += (f'<g opacity="{alpha:.2f}"><rect x="{x - w / 2:.1f}" y="{ty - 40:.1f}" width="{w}" height="46" rx="23" fill="{c["tag"]}" stroke="{INK}" stroke-width="4"/>'
              f'<text x="{x:.1f}" y="{ty - 8:.1f}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="28" fill="#fff">{lab}</text></g>')
    return g
