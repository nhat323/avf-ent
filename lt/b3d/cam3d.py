"""Liên Thiên 2.5D (21/12/2026): máy quay 3D dùng CHUNG cho Blender (dựng nền) và máy ghép 2D (đặt chibi).
Không import bpy. Toạ độ thế giới: x ngang, y sâu vào cảnh, z lên trời (mét). Mặt đất z=0.
Mỗi cảnh (shot) có c3 = dict(p0, t0, p1, t1, l0, l1): vị trí máy, điểm nhìn, ống kính (mm) đầu/cuối cảnh, nội suy mượt.
"""
import math

FPS3D = 15
SENSOR = 36.0   # mm, khớp theo CHIỀU NGANG ảnh (Blender sensor_fit='HORIZONTAL')


def ease(q):
    q = max(0.0, min(1.0, q)); return q * q * (3 - 2 * q)


def lerp(a, b, q):
    return [a[i] + (b[i] - a[i]) * q for i in range(len(a))]


def shot_at(sp, tl, tt):
    """tt = giây tính từ đầu video -> (k, ts, dk) giống lt_vv.frame_svg"""
    st, ends, LEAD = tl['st'], tl['ends'], tl['LEAD']
    tv = tt - LEAD; n = len(sp['shots'])
    k = max(i for i in range(n) if st[i] <= max(0.0, tv))
    return k, max(0.0, tv - st[k]), ends[k] - st[k]


def cam_of(sp, tl, tt):
    """máy quay tại thời điểm tt (đã lượng tử theo FPS3D) -> (pos, tgt, lens)"""
    k, ts, dk = shot_at(sp, tl, tt)
    c = sp['shots'][k].get('c3') or sp['b3d'].get('c3_mac_dinh')
    q = ease(ts / max(dk, .1)) if c.get('ease', True) else max(0.0, min(1.0, ts / max(dk, .1)))
    p = lerp(c['p0'], c.get('p1', c['p0']), q)
    t = lerp(c['t0'], c.get('t1', c['t0']), q)
    l = c.get('l0', 30) + (c.get('l1', c.get('l0', 30)) - c.get('l0', 30)) * q
    return p, t, l * sp['b3d'].get('lens_mul', 1.0)


def tq(tt):
    return math.floor(tt * FPS3D + 1e-6) / FPS3D


def basis(p, t):
    """trục máy: phải (r), lên (u), lùi (b) – máy nhìn theo -b (giống camera Blender nhìn -Z)"""
    f = [t[i] - p[i] for i in range(3)]; n = math.sqrt(sum(x * x for x in f)) or 1; f = [x / n for x in f]
    up = [0, 0, 1]
    r = [f[1] * up[2] - f[2] * up[1], f[2] * up[0] - f[0] * up[2], f[0] * up[1] - f[1] * up[0]]
    n = math.sqrt(sum(x * x for x in r)) or 1; r = [x / n for x in r]
    u = [r[1] * f[2] - r[2] * f[1], r[2] * f[0] - r[0] * f[2], r[0] * f[1] - r[1] * f[0]]
    b = [-x for x in f]
    return r, u, b


def project(cam, pt, W, H):
    """điểm thế giới -> (sx, sy, sâu) trên ảnh W×H; sâu <= 0 là sau máy"""
    p, t, l = cam
    r, u, b = basis(p, t)
    d = [pt[i] - p[i] for i in range(3)]
    xc = sum(d[i] * r[i] for i in range(3)); yc = sum(d[i] * u[i] for i in range(3)); zc = -sum(d[i] * b[i] for i in range(3))
    if zc <= 1e-3: return None
    f = l / SENSOR * W
    return W / 2 + f * xc / zc, H / 2 - f * yc / zc, zc
