"""CCK 2D+3D – bối cảnh 3D noir (Blender bpy, Workbench) dựng bằng hàm khối của mv3d.core (kho nhu61684-hub/avf-kechuyen).
Đơn vị: người cao ~2,5. Trục: x ngang, y sâu (máy quay nhìn về +y), z cao. Nhân vật 2D đứng trên đường sàn y = stage_y, z = floor_z.
Mỗi hàm dựng tại gốc o, trả dict: stage_y, floor_z, cam (vị trí máy mặc định), look, light (điểm sáng chính, tọa độ thế giới),
kind ('lamp'|'night'|'sun'|'window'), bg (màu nền), var (các nhóm bật/tắt theo opts), dyn (hàm cập nhật theo opts + thời gian cảnh)."""
import math
import random
import bpy
from mv3d.core import box, cyl, sphere, empty, mat, img_plane, keep_parent
from mv3d.sets import tex, font

ASPH = (0.11, 0.115, 0.13); ASPH_D = (0.07, 0.075, 0.085)
CONC = (0.42, 0.43, 0.45); GRASS_N = (0.08, 0.12, 0.09); GRASS_D = (0.2, 0.3, 0.17)
WALL = (0.52, 0.55, 0.56); WALL_D = (0.28, 0.3, 0.33); WOOD = (0.34, 0.22, 0.13); WOOD_D = (0.22, 0.14, 0.08)
IRON = (0.08, 0.08, 0.09); WHITE = (0.85, 0.86, 0.84); YEL = (0.95, 0.75, 0.15); LAMP = (1.0, 0.9, 0.62)
WIN_LIT = (0.98, 0.78, 0.38); WIN_D = (0.06, 0.08, 0.12)


# ------------------------------------------------------------------ nhóm (collection) để bật/tắt theo opts
class Group:
    def __init__(self, name, parent_coll):
        self.coll = bpy.data.collections.new(name)
        parent_coll.children.link(self.coll)
        self.prev = None

    def __enter__(self):
        vl = bpy.context.view_layer
        self.prev = vl.active_layer_collection
        vl.active_layer_collection = _find_lc(vl.layer_collection, self.coll.name)
        return self

    def __exit__(self, *a):
        bpy.context.view_layer.active_layer_collection = self.prev

    def show(self, on):
        self.coll.hide_render = not on


def _find_lc(lc, name):
    if lc.collection.name == name:
        return lc
    for c in lc.children:
        r = _find_lc(c, name)
        if r:
            return r
    return None


def cur_coll():
    return bpy.context.view_layer.active_layer_collection.collection


# ------------------------------------------------------------------ đạo cụ chung
def suv(p, x, y, z=0.0, face=1, state='ok', body=(0.62, 0.64, 0.66), parent=None):
    """ô tô 7 chỗ, dài theo x. state 'ok' (kính tối) | 'burnt' (khung cháy trơ). Trả empty gốc (đặt .location để chạy)."""
    g = empty((p[0] + x, p[1] + y, z))
    gx, gy, gz = p[0] + x, p[1] + y, z
    L, Wd = 6.6, 2.6
    if state == 'ok':
        box((L, Wd, 1.25), (gx, gy, gz + 1.05), body, g, bevel=0.18)
        box((L * 0.62, Wd * 0.94, 1.0), (gx - face * 0.35, gy, gz + 2.1), body, g, bevel=0.2)
        for sy in (-1, 1):
            box((L * 0.58, 0.05, 0.78), (gx - face * 0.35, gy + sy * Wd * 0.48, gz + 2.12), (0.05, 0.06, 0.08), g, bevel=0.05)
        box((0.06, Wd * 0.86, 0.8), (gx + face * (L * 0.31 - 0.3), gy, gz + 2.1), (0.06, 0.07, 0.09), g, bevel=0.05, rot=(0, face * 0.45, 0))
        for sy in (-1, 1):  # đèn pha + đèn hậu
            box((0.1, 0.55, 0.22), (gx + face * L / 2, gy + sy * 0.85, gz + 1.25), (1.0, 0.96, 0.8), g, bevel=0.03)
            box((0.1, 0.45, 0.25), (gx - face * L / 2, gy + sy * 0.9, gz + 1.3), (0.75, 0.08, 0.06), g, bevel=0.03)
        box((0.12, Wd * 0.8, 0.35), (gx + face * L / 2, gy, gz + 0.75), (0.15, 0.15, 0.16), g, bevel=0.05)
    else:
        rust = (0.22, 0.13, 0.08); soot = (0.06, 0.055, 0.05)
        box((L, Wd, 0.95), (gx, gy, gz + 0.85), soot, g, bevel=0.1)
        box((L * 0.96, Wd * 0.9, 0.08), (gx, gy, gz + 1.36), rust, g, bevel=0)
        for kx in (-0.42, -0.05, 0.3):  # cột khung trơ
            for sy in (-1, 1):
                box((0.12, 0.12, 1.0), (gx + face * L * kx, gy + sy * Wd * 0.46, gz + 1.85), soot, g, bevel=0)
        box((L * 0.62, 0.1, 0.1), (gx - face * 0.35, gy - Wd * 0.46, gz + 2.38), rust, g, bevel=0)
        box((L * 0.62, 0.1, 0.1), (gx - face * 0.35, gy + Wd * 0.46, gz + 2.38), rust, g, bevel=0)
        for kx in (-0.25, 0.1):
            box((0.1, Wd * 0.9, 0.1), (gx + face * L * kx, gy, gz + 2.38), rust, g, bevel=0)
        box((L * 0.5, Wd * 0.7, 0.4), (gx - face * 0.6, gy, gz + 1.5), (0.04, 0.04, 0.04), g, bevel=0.1)  # tro trong khoang
    for sx in (-1, 1):
        for sy in (-1, 1):
            cyl(0.55, 0.45, (gx + sx * L * 0.32, gy + sy * Wd * 0.5, gz + 0.55), (0.04, 0.04, 0.045) if state == 'ok' else (0.15, 0.1, 0.07),
                rot=(math.pi / 2, 0, 0), parent=g, verts=16)
    return g


def coconut(p, x, y, h=7.0, lean=0.2, seed=0, night=True):
    """cây dừa: thân cong nhẹ, tàu lá rủ xuống (mỗi tàu 5 đốt cong + lá chét hai bên)."""
    r = random.Random(seed)
    objs = []
    trunk = (0.3, 0.26, 0.21)
    leaf = (0.1, 0.2, 0.12)
    leaf2 = (0.14, 0.26, 0.14)
    n = 7
    for k in range(n):
        z0 = h * k / n
        objs.append(cyl(0.24 - 0.012 * k, h / n + 0.12, (p[0] + x + lean * z0 * (0.6 + 0.4 * k / n), p[1] + y, z0 + h / n / 2), trunk,
            rot=(0, lean * 0.8, 0), verts=10))
    tx, tz = p[0] + x + lean * h, h
    objs.append(sphere(0.5, (tx, p[1] + y, tz - 0.1), (0.2, 0.22, 0.1)))
    for k in range(9):
        a = k * 2 * math.pi / 9 + r.uniform(-0.15, 0.15)
        L = 3.2 + r.uniform(-0.4, 0.6)
        up = r.uniform(0.25, 0.55)
        px, py, pz = tx, p[1] + y, tz
        for j in range(4):
            seg = L / 4
            pitch = up - j * 0.42
            dx = math.cos(a) * math.cos(pitch) * seg; dy = math.sin(a) * math.cos(pitch) * seg; dz = math.sin(pitch) * seg
            cx, cy, cz = px + dx / 2, py + dy / 2, pz + dz / 2
            wdt = 0.9 - j * 0.12
            objs.append(box((seg * 1.05, wdt, 0.04), (cx, cy, cz), leaf if (k + j) % 2 else leaf2, bevel=0, rot=(0.35 * (1 if k % 2 else -1), -pitch, a)))
            px, py, pz = px + dx, py + dy, pz + dz
    join(objs)


def join(objs):
    """gộp nhiều khối thành một (dựng nhanh hơn, ít đối tượng)."""
    if len(objs) < 2:
        return objs[0] if objs else None
    bpy.ops.object.select_all(action='DESELECT')
    for ob in objs:
        ob.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    bpy.ops.object.join()
    return bpy.context.view_layer.objects.active


def pole(p, x, y, h=9.0, night=True, wires_to=None):
    c = (0.3, 0.3, 0.31) if not night else (0.16, 0.16, 0.17)
    cyl(0.16, h, (p[0] + x, p[1] + y, h / 2), c, verts=10)
    box((2.2, 0.15, 0.15), (p[0] + x, p[1] + y, h - 0.6), c, bevel=0)
    if wires_to is not None:
        for k in (-0.9, 0, 0.9):
            dx = wires_to - x
            cyl(0.02, abs(dx), (p[0] + x + dx / 2, p[1] + y + k * 0.0, h - 0.55 + k * 0.05), (0.04, 0.04, 0.05), rot=(0, math.pi / 2, 0), verts=6)


def streetlight(p, x, y, h=8.0, face=1):
    cyl(0.12, h, (p[0] + x, p[1] + y, h / 2), (0.25, 0.26, 0.28), verts=10)
    box((2.2, 0.14, 0.14), (p[0] + x + face * 1.0, p[1] + y, h), (0.25, 0.26, 0.28), bevel=0)
    box((0.9, 0.45, 0.18), (p[0] + x + face * 2.0, p[1] + y, h - 0.12), (0.2, 0.2, 0.22), bevel=0.04)
    box((0.75, 0.35, 0.05), (p[0] + x + face * 2.0, p[1] + y, h - 0.23), LAMP, bevel=0)
    return (p[0] + x + face * 2.0, p[1] + y, h - 0.3)


def house(p, x, y, w=6, d=4, h=4, wall=(0.45, 0.42, 0.38), roof=(0.3, 0.16, 0.12), lit=True, seed=0):
    box((w, d, h), (p[0] + x, p[1] + y, h / 2), wall, bevel=0.04)
    box((w + 0.8, d + 0.8, 0.3), (p[0] + x, p[1] + y, h + 0.15), roof, bevel=0.02)
    r = random.Random(seed)
    for k in range(max(1, int(w // 2.2))):
        on = lit and r.random() < 0.6
        box((1.0, 0.08, 1.1), (p[0] + x - w / 2 + 1.2 + k * 2.2, p[1] + y - d / 2 - 0.02, h * 0.55), WIN_LIT if on else WIN_D, bevel=0)


def tape(p, x0, x1, y, z=1.1):
    for xx in (x0, x1):
        cyl(0.06, z, (p[0] + xx, p[1] + y, z / 2), (0.85, 0.4, 0.1), verts=8)
    box((x1 - x0, 0.03, 0.14), (p[0] + (x0 + x1) / 2, p[1] + y, z), YEL, bevel=0)
    for k in range(int((x1 - x0) / 0.8)):
        box((0.3, 0.035, 0.145), (p[0] + x0 + 0.4 + k * 0.8, p[1] + y, z), (0.08, 0.08, 0.08), bevel=0)


def marker(p, x, y):
    box((0.35, 0.25, 0.32), (p[0] + x, p[1] + y, 0.16), YEL, bevel=0.03, rot=(0, 0, 0.3))


def chair(p, x, y, face=1, col=WOOD):
    box((0.9, 0.9, 0.1), (p[0] + x, p[1] + y, 0.95), col, bevel=0.02)
    for sx in (-1, 1):
        for sy in (-1, 1):
            box((0.08, 0.08, 0.95), (p[0] + x + sx * 0.38, p[1] + y + sy * 0.38, 0.47), col, bevel=0)
    box((0.9, 0.08, 1.0), (p[0] + x, p[1] + y + face * 0.42, 1.45), col, bevel=0.02)


def desk(p, x, y, w=3.4, d=1.5, col=WOOD, h=1.3):
    box((w, d, 0.1), (p[0] + x, p[1] + y, h), col, bevel=0.02)
    for sx in (-1, 1):
        box((0.1, d * 0.95, h), (p[0] + x + sx * (w / 2 - 0.1), p[1] + y, h / 2), WOOD_D, bevel=0)


def papers(p, x, y, z, n=4, seed=1):
    r = random.Random(seed)
    for k in range(n):
        box((0.6, 0.8, 0.02), (p[0] + x + r.uniform(-0.3, 0.3), p[1] + y + r.uniform(-0.2, 0.2), z + 0.01 * k), (0.9, 0.88, 0.8), bevel=0,
            rot=(0, 0, r.uniform(-0.3, 0.3)))


def sign(name, txt, size=(900, 220), fg=(240, 236, 220), bg=(30, 60, 40), fs=110):
    return tex(name, size, lambda im, d: (d.rectangle([0, 0, size[0], size[1]], fill=bg),
                                          d.text((size[0] // 2, size[1] // 2), txt, font=font(fs), fill=fg, anchor='mm')))


# ------------------------------------------------------------------ BỐI CẢNH
def ql61c(o, coll):
    """quốc lộ 61C ban đêm/sáng: mặt đường chạy ngang, lề đất, mương, ruộng, hàng dừa, cột điện, 1 đèn đường, nhà dân xa.
    opts: tod dem|sang, car chay|dung|khung|none, tape, marks."""
    sy = 0.0
    box((140, 4.5, 0.2), (o[0], o[1] + sy - 1.5, -0.1), (0.28, 0.22, 0.16), bevel=0)  # lề đất trước
    box((140, 8.6, 0.2), (o[0], o[1] + sy + 4.8, -0.08), ASPH, bevel=0)  # mặt đường
    for k in range(-20, 21):
        box((2.2, 0.18, 0.02), (o[0] + k * 4.0, o[1] + sy + 4.8, 0.03), (0.75, 0.74, 0.66), bevel=0)  # vạch giữa
    for yy in (0.65, 8.95):
        box((140, 0.14, 0.02), (o[0], o[1] + sy + yy, 0.03), (0.8, 0.8, 0.75), bevel=0)
    box((140, 3.0, 0.2), (o[0], o[1] + sy + 10.6, -0.12), (0.24, 0.2, 0.14), bevel=0)  # lề sau
    box((140, 2.5, 0.2), (o[0], o[1] + sy + 13.2, -0.9), (0.05, 0.07, 0.09), bevel=0)  # mương nước
    box((160, 40, 0.2), (o[0], o[1] + sy + 34, -0.3), GRASS_N, bevel=0)  # ruộng
    box((140, 10, 0.2), (o[0], o[1] + sy - 8.5, -0.35), GRASS_N, bevel=0)  # ruộng trước
    r = random.Random(3)
    for k in range(18):
        coconut(o, -44 + k * 5.2 + r.uniform(-1, 1), 16 + r.uniform(0, 6), h=6 + r.uniform(0, 3), lean=r.uniform(-0.25, 0.25), seed=k)
    for k in range(-5, 6):
        pole(o, k * 12.0, 11.4, 9.0, wires_to=k * 12.0 + 12)
    for k in range(7):
        house(o, -40 + k * 13 + r.uniform(-2, 2), 26 + r.uniform(0, 4), w=5 + r.uniform(0, 3), d=4, h=3.5, lit=True, seed=k)
    lamp_pt = streetlight(o, -6.0, 10.2, 8.5, face=1)
    pool = cyl(4.6, 0.02, (lamp_pt[0], o[1] + 6.4, 0.04), (0.34, 0.31, 0.24), verts=40)
    pool.scale = (1.0, 0.75, 1.0)
    box((8, 0.4, 0.3), (o[0] - 14, o[1] - 0.3, 0.15), (0.5, 0.48, 0.45), bevel=0.02)  # cột mốc/ bờ bê tông
    box((0.5, 0.3, 1.1), (o[0] - 3.5, o[1] - 0.2, 0.55), WHITE, bevel=0.05)  # cột km
    box((0.52, 0.32, 0.35), (o[0] - 3.5, o[1] - 0.2, 1.2), (0.75, 0.15, 0.12), bevel=0.05)
    col = cur_coll()
    var = {}
    for nm in ('chay', 'dung', 'khung', 'tape', 'marks'):
        var[nm] = Group('ql_' + nm, col)
    with var['chay']:
        car_run = suv(o, 0, 3.0, 0, face=1, state='ok')
    with var['dung']:
        suv(o, 1.5, 3.0, 0, face=1, state='ok')
        for k in range(3):
            box((0.9, 0.06, 0.02), (o[0] - 4 - k * 1.6, o[1] + 2.1, 0.03), (0.04, 0.04, 0.04), bevel=0)  # vệt phanh
    with var['khung']:
        suv(o, 1.5, 3.0, 0, face=1, state='burnt')
        box((9, 4.2, 0.02), (o[0] + 1.5, o[1] + 3.0, 0.025), (0.03, 0.03, 0.03), bevel=0)  # vệt cháy trên mặt đường
    with var['tape']:
        tape(o, -4.5, 7.5, 0.7, 1.1)
        tape(o, -4.5, 7.5, 7.2, 1.1)
        for xx in (-5.5, 8.5):
            cyl(0.35, 0.9, (o[0] + xx, o[1] + 1.2, 0.45), (0.9, 0.38, 0.08), verts=10)  # cọc tiêu
    with var['marks']:
        for k, (xx, yy) in enumerate(((-1.0, 1.4), (0.8, 1.6), (3.0, 1.5), (4.6, 2.0))):
            marker(o, xx, yy)

    def dyn(opts, lt, dur):
        car = opts.get('car', 'none')
        night = opts.get('tod', 'dem') != 'sang'
        for nm in ('chay', 'dung', 'khung'):
            var[nm].show(car == nm)
        var['tape'].show(bool(opts.get('tape')))
        var['marks'].show(bool(opts.get('marks')))
        if car == 'chay':
            k = min(1.0, lt / max(1.0, dur))
            car_run.location.x = o[0] - 14 + 28 * k
        return dict(kind='lamp' if night else 'sun', bg=(0.025, 0.035, 0.06) if night else (0.55, 0.6, 0.66),
                    light=lamp_pt if night else (o[0] + 25, o[1] + 40, 20), dark=night,
                    hot=[(o[0] + 1.5, o[1] + 3.0, 1.8)] if car in ('khung', 'dung') else [])
    return dict(stage_y=-0.6, floor_z=0.0, cam=(o[0], o[1] - 8.6, 2.2), look=(o[0], o[1] + 2.0, 1.5), dyn=dyn)


def cau_ct(o, coll):
    """cầu dây văng lớn ban đêm/chiều: mặt cầu chạy ngang, lan can, cột đèn, trụ tháp chữ A phía sau, dây văng, sông bên dưới."""
    box((160, 9.0, 0.6), (o[0], o[1] + 4.5, -0.3), ASPH, bevel=0)
    for k in range(-22, 23):
        box((2.0, 0.16, 0.02), (o[0] + k * 3.6, o[1] + 4.5, 0.02), (0.75, 0.74, 0.66), bevel=0)
    for yy in (-0.4, 9.4):  # lan can
        box((160, 0.25, 1.0), (o[0], o[1] + yy, 0.5), (0.5, 0.52, 0.55), bevel=0.02)
        box((160, 0.15, 0.12), (o[0], o[1] + yy, 1.4), (0.62, 0.64, 0.66), bevel=0)
    box((160, 3.0, 0.2), (o[0], o[1] - 2.0, -0.1), CONC, bevel=0)  # lề bộ hành trước
    box((400, 300, 0.2), (o[0], o[1] + 150, -14), (0.04, 0.06, 0.09), bevel=0)  # mặt sông
    lights = []
    for k in range(-6, 7):
        lp = streetlight(o, k * 10.0, -1.0, 7.0, face=1)
        lights.append(lp)
    tx = o[0] + 6
    for sx in (-1, 1):  # tháp chữ A
        for k in range(8):
            z0 = k * 4.6
            box((1.2, 1.2, 4.8), (tx + sx * (2.6 - 0.3 * k), o[1] + 14, z0 + 2.4), (0.55, 0.56, 0.58), bevel=0.05, rot=(0, -sx * 0.065, 0))
    box((2.2, 1.4, 6), (tx, o[1] + 14, 39), (0.55, 0.56, 0.58), bevel=0.05)
    for sx in (-1, 1):
        for k in range(1, 9):
            dx = sx * k * 5.5
            L = math.hypot(dx, 30 - 1.0)
            cyl(0.05, L, (tx + dx / 2, o[1] + 9.5, 1.0 + (30 - 1) / 2 + 8), (0.7, 0.72, 0.75), rot=(0, math.atan2(dx, 30 - 1.0), 0), verts=6)
    for k in range(-8, 9):  # đèn thành phố xa
        box((1.5, 0.3, 0.6 + (k % 3) * 0.6), (o[0] + k * 9, o[1] + 120, -10 + (k % 4)), WIN_LIT, bevel=0)
    col = cur_coll()
    var = {'chay': Group('cau_chay', col)}
    with var['chay']:
        car_run = suv(o, 0, 3.0, 0, face=1, state='ok')

    def dyn(opts, lt, dur):
        tod = opts.get('tod', 'dem')
        var['chay'].show(opts.get('car') == 'chay')
        k = min(1.0, lt / max(1.0, dur))
        car_run.location.x = o[0] - 10 + 22 * k
        night = tod in ('dem', 'dusk')
        return dict(kind='night' if night else 'sun', bg={'dem': (0.02, 0.03, 0.06), 'dusk': (0.32, 0.22, 0.2)}.get(tod, (0.55, 0.62, 0.7)),
                    light=lights[6] if night else (o[0] + 30, o[1] + 60, 25), dark=tod == 'dem', hot=[])
    return dict(stage_y=-1.6, floor_z=0.0, cam=(o[0], o[1] - 10.2, 2.4), look=(o[0], o[1] + 4.0, 1.8), dyn=dyn)


def benh_vien3(o, coll):
    """hành lang bệnh viện đêm: sàn đá xanh xám, tường hai màu, cửa phòng có ô kính, băng ghế chờ, đèn trần, biển CẤP CỨU, xe đẩy trống."""
    box((30, 16, 0.2), (o[0], o[1] + 2, -0.1), (0.36, 0.4, 0.4), bevel=0)
    for k in range(-7, 8):
        box((0.03, 16, 0.01), (o[0] + k * 2.0, o[1] + 2, 0.005), (0.3, 0.33, 0.33), bevel=0)
    box((30, 0.3, 6.5), (o[0], o[1] + 6.2, 3.25), (0.62, 0.66, 0.62), bevel=0)
    box((30, 0.32, 2.2), (o[0], o[1] + 6.04, 1.1), (0.32, 0.45, 0.42), bevel=0)  # chân tường xanh
    for k, xx in enumerate((-8.5, -2.5, 5.5)):
        box((2.4, 0.2, 4.4), (o[0] + xx, o[1] + 5.95, 2.2), (0.7, 0.72, 0.68), bevel=0.03)
        box((0.9, 0.1, 0.9), (o[0] + xx, o[1] + 5.82, 3.3), (0.2, 0.28, 0.34), bevel=0)
        box((0.15, 0.12, 0.5), (o[0] + xx + 0.9, o[1] + 5.8, 2.0), (0.3, 0.3, 0.3), bevel=0)
    pth = sign('bv_capcuu', 'CẤP CỨU', bg=(160, 30, 30))
    img_plane(pth, 3.4, 0.85, (o[0] + 1.5, o[1] + 6.0, 5.3), rot=(math.pi / 2, 0, 0))
    for xx in (-6, 2.5):  # băng ghế chờ
        for k in range(4):
            box((0.9, 0.9, 0.12), (o[0] + xx + k * 1.0, o[1] + 4.9, 1.0), (0.2, 0.35, 0.55), bevel=0.04)
            box((0.9, 0.12, 0.9), (o[0] + xx + k * 1.0, o[1] + 5.35, 1.5), (0.2, 0.35, 0.55), bevel=0.04)
        box((4.0, 0.12, 0.95), (o[0] + xx + 1.5, o[1] + 4.9, 0.48), IRON, bevel=0)
    # xe đẩy trống
    box((4.2, 1.6, 0.25), (o[0] + 9.5, o[1] + 3.8, 1.6), (0.88, 0.9, 0.9), bevel=0.06)
    box((4.2, 1.4, 0.05), (o[0] + 9.5, o[1] + 3.8, 1.25), (0.5, 0.52, 0.55), bevel=0)
    for sx in (-1, 1):
        for sy2 in (-1, 1):
            cyl(0.05, 1.5, (o[0] + 9.5 + sx * 1.9, o[1] + 3.8 + sy2 * 0.65, 0.8), (0.6, 0.6, 0.62), verts=8)
    cyl(0.04, 3.6, (o[0] + 11.8, o[1] + 4.4, 1.8), (0.6, 0.6, 0.62), verts=8)  # cột truyền dịch
    box((0.35, 0.2, 0.55), (o[0] + 11.8, o[1] + 4.4, 3.4), (0.85, 0.9, 0.92), bevel=0.04)
    box((30, 16, 0.3), (o[0], o[1] + 2, 6.6), (0.5, 0.52, 0.5), bevel=0)  # trần
    for k in range(-3, 4):
        box((2.4, 0.7, 0.08), (o[0] + k * 4.5, o[1] + 2.5, 6.42), (1.0, 1.0, 0.95), bevel=0)
    box((0.3, 16, 6.5), (o[0] - 13, o[1] + 2, 3.25), (0.55, 0.58, 0.55), bevel=0)

    def dyn(opts, lt, dur):
        return dict(kind='lamp', bg=(0.05, 0.06, 0.07), light=(o[0], o[1] + 2.5, 6.4), dark=False, hot=[])
    return dict(stage_y=1.6, floor_z=0.0, cam=(o[0], o[1] - 7.0, 2.3), look=(o[0], o[1] + 4.0, 1.9), dyn=dyn)


def nha_may3(o, coll):
    """sân nhà máy thức ăn thủy sản chiều tối: nhà kho tôn sóng, cửa cuốn mở thấy chồng bao, khối văn phòng 2 tầng, pallet bao, ô tô 7 chỗ."""
    box((60, 30, 0.2), (o[0], o[1] + 8, -0.1), (0.36, 0.36, 0.37), bevel=0)
    for k in range(-10, 11):
        box((0.04, 30, 0.01), (o[0] + k * 3.0, o[1] + 8, 0.005), (0.3, 0.3, 0.31), bevel=0)
    wx = o[0] - 5
    box((18, 10, 7), (wx, o[1] + 14, 3.5), (0.4, 0.44, 0.48), bevel=0)  # kho
    for k in range(36):
        box((0.12, 0.1, 7), (wx - 9 + k * 0.5, o[1] + 8.95, 3.5), (0.3, 0.34, 0.38), bevel=0)
    box((19, 11, 0.4), (wx, o[1] + 14, 7.3), (0.3, 0.2, 0.15), bevel=0, rot=(0.08, 0, 0))
    box((6, 0.2, 5), (wx, o[1] + 8.9, 2.5), (0.08, 0.08, 0.09), bevel=0)  # cửa mở
    box((6.2, 0.4, 0.5), (wx, o[1] + 8.8, 5.2), (0.25, 0.27, 0.3), bevel=0)
    for row in range(4):
        for k in range(5):
            box((1.1, 0.7, 0.55), (wx - 2.4 + k * 1.2, o[1] + 10.2, 0.3 + row * 0.6), (0.62, 0.52, 0.34) if (row + k) % 2 else (0.56, 0.46, 0.3), bevel=0.06)
    box((1.4, 0.9, 0.1), (wx, o[1] + 9.2, 5.5), LAMP, bevel=0)
    pth = sign('nm_bien', 'THỨC ĂN THỦY SẢN', size=(1200, 220), bg=(25, 50, 70), fs=96)
    img_plane(pth, 8.0, 1.4, (wx, o[1] + 8.85, 6.2), rot=(math.pi / 2, 0, 0))
    ox = o[0] + 10
    box((10, 6, 7.4), (ox, o[1] + 12, 3.7), (0.7, 0.68, 0.6), bevel=0.04)  # văn phòng
    for fl in range(2):
        for k in range(4):
            box((1.4, 0.1, 1.4), (ox - 3.6 + k * 2.4, o[1] + 8.96, 1.9 + fl * 3.4), WIN_LIT if (fl + k) % 3 == 0 else (0.15, 0.2, 0.26), bevel=0)
    box((10.5, 1.4, 0.2), (ox, o[1] + 8.4, 3.6), (0.5, 0.48, 0.42), bevel=0)
    for k in range(3):  # pallet bao ngoài sân
        for j in range(2):
            box((1.1, 0.7, 0.55), (o[0] - 12 + k * 1.2, o[1] + 4.5, 0.4 + j * 0.6), (0.6, 0.5, 0.33), bevel=0.06)
    box((3.8, 1.0, 0.2), (o[0] - 10.8, o[1] + 4.5, 0.1), WOOD, bevel=0)
    streetlight(o, -15, 6, 7.5, face=1)
    col = cur_coll()
    var = {'dung': Group('nm_xe', col)}
    with var['dung']:
        suv(o, 5.5, 4.6, 0, face=-1, state='ok', body=(0.82, 0.83, 0.84))

    def dyn(opts, lt, dur):
        var['dung'].show(opts.get('car') == 'dung')
        return dict(kind='sun', bg=(0.42, 0.42, 0.46), light=(o[0] + 30, o[1] + 40, 14), dark=False, hot=[])
    return dict(stage_y=1.0, floor_z=0.0, cam=(o[0], o[1] - 8.0, 2.4), look=(o[0], o[1] + 5, 2.0), dyn=dyn)


def phong_dt3(o, coll):
    """phòng điều tra ban đêm: bảng bần ghim ảnh + chỉ đỏ, tủ hồ sơ, rèm sáo, bàn chất hồ sơ, đèn bàn, đồng hồ treo."""
    box((24, 14, 0.2), (o[0], o[1] + 2, -0.1), (0.26, 0.22, 0.2), bevel=0)
    box((24, 0.3, 6.5), (o[0], o[1] + 5.5, 3.25), (0.3, 0.33, 0.36), bevel=0)
    box((0.3, 14, 6.5), (o[0] - 10, o[1] + 2, 3.25), (0.27, 0.3, 0.33), bevel=0)
    box((6.0, 0.12, 3.4), (o[0] - 1.0, o[1] + 5.3, 3.3), (0.55, 0.4, 0.26), bevel=0.02)  # bảng bần
    box((6.3, 0.16, 3.7), (o[0] - 1.0, o[1] + 5.36, 3.3), WOOD_D, bevel=0)
    r = random.Random(7)
    pins = []
    for k in range(9):
        px, pz = o[0] - 3.4 + (k % 3) * 2.3 + r.uniform(-0.3, 0.3), 2.2 + (k // 3) * 1.05 + r.uniform(-0.1, 0.1)
        box((0.8, 0.05, 0.6), (px, o[1] + 5.2, pz), (0.92, 0.9, 0.84) if k % 3 else (0.75, 0.75, 0.72), bevel=0, rot=(0, r.uniform(-0.1, 0.1), 0))
        sphere(0.06, (px, o[1] + 5.15, pz + 0.26), (0.8, 0.1, 0.08))
        pins.append((px, pz + 0.26))
    for a, b in ((0, 4), (4, 8), (2, 4), (4, 6), (1, 5)):
        (x0, z0), (x1, z1) = pins[a], pins[b]
        L = math.hypot(x1 - x0, z1 - z0)
        cyl(0.012, L, ((x0 + x1) / 2, o[1] + 5.12, (z0 + z1) / 2), (0.8, 0.08, 0.06), rot=(0, math.atan2(x1 - x0, z1 - z0), 0), verts=6)
    box((3.2, 0.15, 3.4), (o[0] + 6.5, o[1] + 5.3, 3.4), (0.12, 0.15, 0.22), bevel=0)  # cửa sổ đêm
    for k in range(14):
        box((3.2, 0.06, 0.1), (o[0] + 6.5, o[1] + 5.15, 1.8 + k * 0.23), (0.55, 0.52, 0.45), bevel=0)  # rèm sáo
    for k in range(3):  # tủ hồ sơ
        box((1.4, 1.2, 3.0), (o[0] - 8.5 + k * 1.5, o[1] + 4.6, 1.5), (0.4, 0.42, 0.44), bevel=0.03)
        for j in range(3):
            box((1.0, 0.05, 0.15), (o[0] - 8.5 + k * 1.5, o[1] + 3.98, 0.7 + j * 0.9), (0.7, 0.7, 0.68), bevel=0)
    desk(o, -1.5, 3.0, w=4.6, d=1.7)
    papers(o, -2.6, 3.0, 1.36, 5)
    for k in range(5):
        box((0.9, 1.1, 0.14), (o[0] - 0.4, o[1] + 3.1, 1.43 + k * 0.15), ((0.75, 0.6, 0.3), (0.5, 0.25, 0.18), (0.8, 0.75, 0.6))[k % 3], bevel=0.01)
    cyl(0.25, 0.05, (o[0] + 0.5, o[1] + 3.4, 1.38), IRON)
    cyl(0.03, 0.9, (o[0] + 0.5, o[1] + 3.4, 1.8), IRON)
    cyl(0.28, 0.32, (o[0] + 0.3, o[1] + 3.2, 2.2), (0.15, 0.3, 0.2), rot=(0.7, 0, 0))
    chair(o, -1.5, 4.3, face=1)
    desk(o, 6.5, 3.4, w=3.0, d=1.4)
    papers(o, 6.4, 3.4, 1.36, 3, seed=4)
    cyl(0.5, 0.08, (o[0] + 3.6, o[1] + 5.3, 5.4), WHITE, rot=(math.pi / 2, 0, 0))
    box((24, 14, 0.3), (o[0], o[1] + 2, 6.6), (0.2, 0.2, 0.22), bevel=0)
    cyl(0.012, 1.8, (o[0] - 1.0, o[1] + 2.4, 5.6), IRON)
    cyl(0.45, 0.35, (o[0] - 1.0, o[1] + 2.4, 4.6), (0.25, 0.3, 0.28))
    cyl(0.18, 0.08, (o[0] - 1.0, o[1] + 2.4, 4.4), LAMP)

    def dyn(opts, lt, dur):
        return dict(kind='lamp', bg=(0.03, 0.035, 0.05), light=(o[0] - 1.0, o[1] + 2.4, 4.4), dark=False, hot=[])
    return dict(stage_y=1.2, floor_z=0.0, cam=(o[0], o[1] - 7.2, 2.3), look=(o[0], o[1] + 3.5, 2.0), dyn=dyn)


def hoi_cung3(o, coll):
    """phòng hỏi cung: tường xám, bàn kim loại giữa, hai ghế, đèn treo một bóng, kính một chiều tối, cửa sắt, camera góc."""
    box((20, 14, 0.2), (o[0], o[1] + 2, -0.1), (0.22, 0.22, 0.23), bevel=0)
    box((20, 0.3, 6.5), (o[0], o[1] + 5.0, 3.25), (0.36, 0.37, 0.38), bevel=0)
    for k in range(-9, 10):
        box((0.03, 0.05, 6.5), (o[0] + k * 1.0, o[1] + 4.84, 3.25), (0.3, 0.31, 0.32), bevel=0)
    box((6.0, 0.15, 2.4), (o[0] + 3.5, o[1] + 4.82, 3.3), (0.04, 0.05, 0.07), bevel=0.02)  # kính một chiều
    box((6.3, 0.2, 2.7), (o[0] + 3.5, o[1] + 4.88, 3.3), (0.18, 0.18, 0.2), bevel=0)
    box((2.4, 0.2, 4.6), (o[0] - 6.0, o[1] + 4.82, 2.3), (0.25, 0.27, 0.3), bevel=0.02)  # cửa sắt
    box((0.6, 0.1, 0.4), (o[0] - 6.0, o[1] + 4.7, 3.8), (0.1, 0.1, 0.12), bevel=0)
    box((4.2, 2.0, 0.12), (o[0], o[1] + 2.6, 1.35), (0.5, 0.52, 0.55), bevel=0.02)
    for sx in (-1, 1):
        box((0.1, 1.8, 1.35), (o[0] + sx * 1.95, o[1] + 2.6, 0.67), IRON, bevel=0)
    papers(o, -0.7, 2.6, 1.42, 2)
    chair(o, 0, 4.0, face=1, col=(0.18, 0.18, 0.2))
    box((0.35, 0.25, 0.25), (o[0] + 9.2, o[1] + 4.6, 6.0), (0.1, 0.1, 0.11), bevel=0.04)  # camera góc
    box((20, 14, 0.3), (o[0], o[1] + 2, 6.6), (0.18, 0.18, 0.19), bevel=0)
    cyl(0.012, 2.2, (o[0], o[1] + 2.6, 5.5), IRON)
    cyl(0.6, 0.4, (o[0], o[1] + 2.6, 4.3), (0.15, 0.16, 0.17))
    cyl(0.2, 0.08, (o[0], o[1] + 2.6, 4.08), LAMP)

    def dyn(opts, lt, dur):
        return dict(kind='lamp', bg=(0.02, 0.02, 0.03), light=(o[0], o[1] + 2.6, 4.1), dark=False, hot=[])
    return dict(stage_y=1.0, floor_z=0.0, cam=(o[0], o[1] - 7.0, 2.3), look=(o[0], o[1] + 3.0, 1.9), dyn=dyn)


def cafe3(o, coll):
    """quán cà phê vỉa hè chạng vạng: dãy nhà ống phía sau, mái bạt, ghế nhựa thấp, bàn nhỏ, dây đèn, xe máy dựng."""
    box((60, 4, 0.25), (o[0], o[1] + 2.5, 0.0), (0.45, 0.42, 0.4), bevel=0)  # vỉa hè
    for k in range(-15, 16):
        box((0.04, 4, 0.01), (o[0] + k * 1.6, o[1] + 2.5, 0.13), (0.38, 0.36, 0.34), bevel=0)
    box((60, 6, 0.2), (o[0], o[1] - 2.5, -0.1), ASPH, bevel=0)  # lòng đường trước
    r = random.Random(11)
    for k in range(-4, 5):  # nhà ống
        w = 4.4
        h = 9 + r.uniform(0, 5)
        c = ((0.62, 0.55, 0.42), (0.5, 0.55, 0.58), (0.6, 0.45, 0.4), (0.55, 0.58, 0.5))[(k + 4) % 4]
        box((w - 0.1, 6, h), (o[0] + k * w, o[1] + 8, h / 2), c, bevel=0.02)
        box((w - 0.6, 0.1, 3.0), (o[0] + k * w, o[1] + 4.95, 1.6), (0.12, 0.1, 0.08) if k % 2 else (0.25, 0.18, 0.1), bevel=0)
        for fl in range(1, int(h // 3.2)):
            box((1.4, 0.1, 1.5), (o[0] + k * w - 0.6, o[1] + 4.95, 1.8 + fl * 3.2), WIN_LIT if r.random() < 0.45 else WIN_D, bevel=0)
            box((w - 0.4, 0.9, 0.12), (o[0] + k * w, o[1] + 4.5, 1.0 + fl * 3.2), (0.4, 0.4, 0.42), bevel=0)
    box((11, 3.2, 0.08), (o[0] - 1, o[1] + 3.2, 3.6), (0.62, 0.14, 0.1), bevel=0, rot=(-0.15, 0, 0))  # mái bạt
    for k in range(12):
        sphere(0.08, (o[0] - 6 + k * 1.0, o[1] + 1.7, 3.4 - 0.15 * math.sin(k * 0.9)), LAMP)
    for (tx, ty) in ((-4.0, 2.8), (2.5, 3.2), (6.5, 2.6)):
        box((0.9, 0.9, 0.08), (o[0] + tx, o[1] + ty, 0.9), (0.2, 0.32, 0.55), bevel=0.02)
        cyl(0.06, 0.8, (o[0] + tx, o[1] + ty, 0.5), (0.2, 0.32, 0.55), verts=8)
        for sx in (-1, 1):
            box((0.55, 0.55, 0.06), (o[0] + tx + sx * 0.9, o[1] + ty, 0.6), (0.75, 0.2, 0.18), bevel=0.02)
            for dx in (-0.22, 0.22):
                box((0.05, 0.45, 0.45), (o[0] + tx + sx * 0.9 + dx, o[1] + ty, 0.35), (0.75, 0.2, 0.18), bevel=0)
        cyl(0.08, 0.2, (o[0] + tx, o[1] + ty, 1.04), (0.9, 0.9, 0.88), verts=8)
    for k in range(4):  # xe máy dựng
        bx = o[0] - 10 + k * 1.3
        for dx in (-0.65, 0.65):
            cyl(0.32, 0.1, (bx, o[1] + 3.0 + dx, 0.45), (0.05, 0.05, 0.05), rot=(0, math.pi / 2, 0), verts=14)
        box((0.3, 1.4, 0.45), (bx, o[1] + 3.0, 0.85), ((0.6, 0.1, 0.1), (0.15, 0.15, 0.16), (0.2, 0.3, 0.5))[k % 3], bevel=0.08)
    streetlight(o, 9, -0.6, 7.5, face=-1)

    def dyn(opts, lt, dur):
        return dict(kind='night', bg=(0.08, 0.07, 0.1), light=(o[0] - 1, o[1] + 1.7, 3.4), dark=True, hot=[])
    return dict(stage_y=0.9, floor_z=0.13, cam=(o[0], o[1] - 7.6, 2.4), look=(o[0], o[1] + 3.0, 2.0), dyn=dyn)


def toa3(o, coll):
    """phòng xử án: bục hội đồng xét xử bọc đỏ, ghế tựa cao, huy hiệu tròn vàng (đơn giản), vành móng ngựa, ghế dự khán phía trước."""
    box((30, 18, 0.2), (o[0], o[1] + 3, -0.1), (0.36, 0.26, 0.18), bevel=0)
    box((30, 0.3, 9), (o[0], o[1] + 8.5, 4.5), (0.62, 0.55, 0.45), bevel=0)
    box((10, 0.2, 7.5), (o[0], o[1] + 8.3, 3.75), (0.55, 0.12, 0.1), bevel=0)  # phông đỏ
    cyl(1.1, 0.2, (o[0], o[1] + 8.1, 6.2), (0.85, 0.66, 0.2), rot=(math.pi / 2, 0, 0), verts=32)
    cyl(0.85, 0.22, (o[0], o[1] + 8.05, 6.2), (0.7, 0.14, 0.1), rot=(math.pi / 2, 0, 0), verts=32)
    box((12, 2.6, 0.6), (o[0], o[1] + 6.4, 0.3), (0.42, 0.3, 0.2), bevel=0.02)  # bục
    box((11, 1.2, 1.6), (o[0], o[1] + 5.4, 1.4), (0.6, 0.14, 0.1), bevel=0.03)  # bàn HĐXX
    box((11.2, 1.4, 0.12), (o[0], o[1] + 5.4, 2.25), WOOD, bevel=0.02)
    for k in (-3, 0, 3):
        box((1.2, 1.0, 3.0), (o[0] + k, o[1] + 7.0, 2.1), (0.3, 0.18, 0.1), bevel=0.08)
    box((3.4, 0.25, 1.4), (o[0] - 7.0, o[1] + 3.0, 0.7), WOOD, bevel=0.03)  # vành móng ngựa
    for sx in (-1, 1):
        box((0.25, 1.6, 1.4), (o[0] - 7.0 + sx * 1.6, o[1] + 2.3, 0.7), WOOD, bevel=0.03)
    for side in (-1, 1):  # bàn luật sư / kiểm sát
        box((3.6, 1.3, 1.25), (o[0] + side * 9.5, o[1] + 4.2, 0.62), WOOD_D, bevel=0.03)
    for row in range(2):  # ghế dự khán (tiền cảnh)
        box((7.0, 0.9, 0.9), (o[0] - 7 + 0 * row, o[1] - 2.8 - row * 1.6, 0.45), WOOD_D, bevel=0.03)
        box((7.0, 0.15, 1.2), (o[0] - 7, o[1] - 2.35 - row * 1.6, 1.1), WOOD_D, bevel=0.02)
        box((7.0, 0.9, 0.9), (o[0] + 7, o[1] - 2.8 - row * 1.6, 0.45), WOOD_D, bevel=0.03)
        box((7.0, 0.15, 1.2), (o[0] + 7, o[1] - 2.35 - row * 1.6, 1.1), WOOD_D, bevel=0.02)
    for k in range(-2, 3):
        box((1.6, 1.6, 0.1), (o[0] + k * 5, o[1] + 3, 8.4), (1.0, 0.95, 0.85), bevel=0)
    box((30, 18, 0.3), (o[0], o[1] + 3, 8.6), (0.5, 0.45, 0.38), bevel=0)

    def dyn(opts, lt, dur):
        return dict(kind='lamp', bg=(0.08, 0.06, 0.05), light=(o[0], o[1] + 3, 8.3), dark=False, hot=[])
    return dict(stage_y=1.2, floor_z=0.0, cam=(o[0], o[1] - 8.2, 2.5), look=(o[0], o[1] + 4.0, 2.2), dyn=dyn)


def que3(o, coll):
    """nhà vườn quê Bến Tre ban đêm: nhà mái tôn, hiên có bóng đèn, cửa sáng, sân đất, hàng dừa, lu nước, xe máy, đèn pin xa."""
    box((60, 30, 0.2), (o[0], o[1] + 8, -0.1), (0.2, 0.17, 0.13), bevel=0)
    box((12, 6, 4.2), (o[0] + 1, o[1] + 9, 2.1), (0.5, 0.47, 0.4), bevel=0.04)
    box((13.5, 8.5, 0.2), (o[0] + 1, o[1] + 8.0, 4.6), (0.42, 0.44, 0.46), bevel=0, rot=(0.12, 0, 0))
    box((2.2, 0.12, 3.2), (o[0] + 1, o[1] + 5.95, 1.6), WIN_LIT, bevel=0)
    box((1.6, 0.12, 1.3), (o[0] - 3, o[1] + 5.95, 2.2), WIN_LIT, bevel=0)
    box((1.6, 0.12, 1.3), (o[0] + 5, o[1] + 5.95, 2.2), WIN_D, bevel=0)
    for xx in (-4.5, 6.5):
        cyl(0.12, 3.6, (o[0] + xx, o[1] + 4.4, 1.8), WOOD_D, verts=8)
    box((12, 2.4, 0.12), (o[0] + 1, o[1] + 4.9, 3.7), (0.38, 0.4, 0.42), bevel=0)
    sphere(0.18, (o[0] + 1, o[1] + 4.6, 3.4), LAMP)
    for k in range(2):
        cyl(0.6, 1.3, (o[0] - 6.5 + k * 1.4, o[1] + 6.3, 0.65), (0.35, 0.25, 0.18), verts=14)
    r = random.Random(5)
    for k in range(12):
        coconut(o, -22 + k * 4.2 + r.uniform(-1, 1), 14 + r.uniform(0, 6), h=7 + r.uniform(0, 3), lean=r.uniform(-0.3, 0.3), seed=60 + k)
    for dx in (-0.65, 0.65):
        cyl(0.32, 0.1, (o[0] + 8.5 + dx, o[1] + 4.0, 0.45), (0.05, 0.05, 0.05), rot=(math.pi / 2, 0, 0), verts=14)
    box((1.4, 0.3, 0.45), (o[0] + 8.5, o[1] + 4.0, 0.85), (0.15, 0.15, 0.16), bevel=0.08)

    def dyn(opts, lt, dur):
        return dict(kind='night', bg=(0.02, 0.03, 0.05), light=(o[0] + 1, o[1] + 4.6, 3.4), dark=True, hot=[])
    return dict(stage_y=1.0, floor_z=0.0, cam=(o[0], o[1] - 8.0, 2.3), look=(o[0], o[1] + 4.0, 1.9), dyn=dyn)


BUILDERS = dict(ql61c=ql61c, cau_ct=cau_ct, benh_vien3=benh_vien3, nha_may3=nha_may3, phong_dt3=phong_dt3, hoi_cung3=hoi_cung3,
                cafe3=cafe3, toa3=toa3, que3=que3)


# ================================================================== 24/12: vụ Sông Trầu (bối cảnh mới)
LEAF_D = (0.4, 0.3, 0.19); LEAF_L = (0.44, 0.33, 0.19); BARK = (0.62, 0.58, 0.5); TRAM_G = (0.16, 0.26, 0.14); TRAM_G2 = (0.2, 0.31, 0.16)


def moto(p, x, y, z=0.0, face=1, col=(0.55, 0.08, 0.08)):
    """xe tay ga (kiểu Air Blade) dựng chân chống, dài theo x, không người."""
    g = empty((p[0] + x, p[1] + y, z))
    gx, gy = p[0] + x, p[1] + y
    for sx in (-1, 1):
        cyl(0.36, 0.16, (gx + sx * 0.75, gy, z + 0.36), (0.04, 0.04, 0.045), rot=(math.pi / 2, 0, 0), parent=g, verts=16)
        cyl(0.16, 0.18, (gx + sx * 0.75, gy, z + 0.36), (0.55, 0.55, 0.56), rot=(math.pi / 2, 0, 0), parent=g, verts=10)
    box((1.3, 0.42, 0.42), (gx - face * 0.15, gy, z + 0.72), col, g, bevel=0.12)
    box((0.7, 0.36, 0.14), (gx - face * 0.3, gy, z + 1.0), (0.06, 0.06, 0.07), g, bevel=0.05)  # yên
    box((0.22, 0.4, 0.9), (gx + face * 0.62, gy, z + 0.95), col, g, bevel=0.08, rot=(0, -face * 0.3, 0))
    cyl(0.03, 0.9, (gx + face * 0.72, gy, z + 1.45), IRON, rot=(math.pi / 2, 0, 0), parent=g, verts=6)  # tay lái
    box((0.12, 0.3, 0.16), (gx + face * 0.78, gy, z + 1.28), (1.0, 0.95, 0.8), g, bevel=0.03)
    box((0.04, 0.04, 0.45), (gx - face * 0.1, gy + 0.22, z + 0.2), IRON, g, bevel=0, rot=(0.5, 0, 0))  # chân chống
    return g


def tram(p, x, y, h=8.0, seed=0, lean=0.0):
    """cây tràm: thân mảnh vỏ trắng xám, tán thưa thon dài ở ngọn."""
    r = random.Random(seed)
    objs = [cyl(0.09 + r.uniform(0, 0.04), h, (p[0] + x + lean * h / 2, p[1] + y, h / 2), BARK, rot=(0, lean, 0), verts=8)]
    for k in range(4):
        zz = h * (0.62 + 0.11 * k) + r.uniform(-0.3, 0.3)
        objs.append(sphere(0.55 + r.uniform(0, 0.35), (p[0] + x + lean * zz + r.uniform(-0.5, 0.5), p[1] + y + r.uniform(-0.4, 0.4), zz),
                           TRAM_G if k % 2 else TRAM_G2, scale=(1.0, 1.0, 1.6)))
    join(objs)


def rung_tram3(o, coll):
    """đồi tràm Sông Trầu: nền lá tràm khô, lối mòn đất chạy ngang, rừng tràm thân trắng xám nhiều lớp, vài cây xà cừ lớn phía sau,
    chỗ đất trũng (khe) phía sau-phải. opts: tod trua|chieu|sang|dusk, mu (mũ bảo hiểm trên đống lá ở khe), pile (đống cành lá ở khe),
    tape, marks, bike 'dung' (xe tay ga dựng trên lối mòn)."""
    box((160, 80, 0.2), (o[0], o[1] + 30, -0.1), LEAF_D, bevel=0)
    r = random.Random(21)
    for k in range(420):  # lá khô rải (cả tiền cảnh dưới chân)
        box((0.45, 0.22, 0.01), (o[0] + r.uniform(-14, 14), o[1] + r.uniform(-7, 16), 0.005 + r.uniform(0, 0.01)),
            LEAF_L if k % 3 else (0.24, 0.17, 0.1), bevel=0, rot=(0, 0, r.uniform(0, 3.1)))
    box((160, 2.6, 0.04), (o[0], o[1] + 1.4, 0.01), (0.46, 0.37, 0.26), bevel=0)  # lối mòn
    for k in range(-20, 21):
        box((1.4, 0.14, 0.02), (o[0] + k * 3.6, o[1] + 1.0 + 0.3 * (k % 2), 0.035), (0.36, 0.29, 0.2), bevel=0)  # vệt bánh xe
    kx, ky = o[0] + 4.2, o[1] + 5.0  # khe trũng
    box((5.8, 3.2, 0.05), (kx, ky, -0.02), (0.13, 0.1, 0.07), bevel=0)
    for sy, ang in ((-1.7, -0.5), (1.7, 0.5)):
        box((6.2, 1.0, 0.08), (kx, ky + sy, 0.12), (0.2, 0.15, 0.1), bevel=0, rot=(ang, 0, 0))
    for sx in (-3.1, 3.1):
        box((1.0, 3.6, 0.08), (kx + sx, ky, 0.12), (0.2, 0.15, 0.1), bevel=0, rot=(0, -0.5 if sx > 0 else 0.5, 0))
    for k in range(9):  # bụi thấp quanh khe
        sphere(0.5 + r.uniform(0, 0.4), (kx + r.uniform(-4, 4), ky + 2.6 + r.uniform(0, 1.5), 0.35), (0.12, 0.2, 0.1), scale=(1.4, 1.0, 0.7))
    for k in range(70):  # rừng tràm nhiều lớp, không cây nào trước đường sàn
        x = r.uniform(-26, 26)
        y = r.uniform(3.0, 34)
        if abs(x - 4.2) < 3.4 and y < 7.2:
            continue
        tram(o, x, y, h=7 + r.uniform(0, 4), seed=100 + k, lean=r.uniform(-0.06, 0.06))
    for k in range(8):  # tràm hai bên rìa (ngoài khung chính)
        tram(o, (-1) ** k * r.uniform(9, 14), r.uniform(-1.5, 2.5) - 0.5, h=8 + r.uniform(0, 3), seed=300 + k)
    for (xx, yy) in ((-9, 22), (8, 26), (17, 18), (-18, 30)):  # xà cừ
        cyl(0.45, 9, (o[0] + xx, o[1] + yy, 4.5), (0.3, 0.24, 0.18), verts=10)
        sphere(4.2, (o[0] + xx, o[1] + yy, 10.5), (0.1, 0.18, 0.1), scale=(1.3, 1.1, 0.8))
    for k in range(14):  # cỏ bụi tiền cảnh thấp (dưới khung chân)
        sphere(0.35 + r.uniform(0, 0.3), (o[0] + r.uniform(-12, 12), o[1] - 2.2 + r.uniform(-0.5, 0.5), 0.15), (0.14, 0.22, 0.11), scale=(1.5, 1, 0.5))
    col = cur_coll()
    var = {nm: Group('rt_' + nm, col) for nm in ('mu', 'pile', 'tape', 'marks', 'bike')}
    with var['pile']:
        for k in range(16):
            sphere(0.45 + r.uniform(0, 0.25), (kx - 1.2 + r.uniform(-1.0, 1.4), ky + r.uniform(-0.6, 0.6), 0.1), LEAF_L if k % 2 else LEAF_D,
                   scale=(1.6, 1.0, 0.45))
        for k in range(7):
            cyl(0.03, 1.8, (kx - 1.0 + r.uniform(-1, 1), ky + r.uniform(-0.6, 0.6), 0.35), (0.25, 0.18, 0.1), rot=(r.uniform(1.2, 1.9), 0, r.uniform(0, 3)), verts=5)
    with var['mu']:
        hm = sphere(0.34, (kx - 0.3, ky - 0.1, 0.42), (0.16, 0.18, 0.22), scale=(1.15, 1.0, 0.8))
        box((0.5, 0.06, 0.18), (kx - 0.1, ky - 0.38, 0.36), (0.06, 0.06, 0.07), bevel=0.02)
        cyl(0.62, 0.02, (kx - 0.3, ky - 0.1, 0.06), YEL, verts=32)  # khoanh vàng quanh vật chứng
    with var['tape']:
        tape(o, kx - o[0] - 3.8, kx - o[0] + 3.8, 2.9, 1.0)
        for xx in (kx - o[0] - 3.8, kx - o[0] + 3.8):
            cyl(0.06, 1.0, (o[0] + xx, ky + 3.0, 0.5), (0.85, 0.4, 0.1), verts=8)
        box((7.6, 0.03, 0.14), (kx, ky + 3.0, 1.0), YEL, bevel=0)
    with var['marks']:
        for (xx, yy) in ((-1.8, -0.9), (0.6, -1.1), (1.9, 0.4)):
            marker((kx, ky, 0), xx, yy)
    with var['bike']:
        moto(o, 1.2, 1.6, 0.0, face=1)

    def dyn(opts, lt, dur):
        tod = opts.get('tod', 'trua')
        var['mu'].show(bool(opts.get('mu')))
        var['pile'].show(bool(opts.get('mu') or opts.get('pile')))
        var['tape'].show(bool(opts.get('tape')))
        var['marks'].show(bool(opts.get('marks')))
        var['bike'].show(opts.get('bike') in ('dung', 'chay'))
        bg = {'trua': (0.5, 0.56, 0.58), 'sang': (0.55, 0.6, 0.64), 'chieu': (0.46, 0.44, 0.42), 'dusk': (0.24, 0.2, 0.22)}.get(tod, (0.5, 0.56, 0.58))
        light = {'chieu': (o[0] + 40, o[1] + 30, 12), 'dusk': (o[0] + 45, o[1] + 35, 6)}.get(tod, (o[0] + 18, o[1] + 30, 30))
        return dict(kind='sun', bg=bg, light=light, dark=tod == 'dusk', hot=[])
    return dict(stage_y=0.0, floor_z=0.0, cam=(o[0], o[1] - 8.6, 2.3), look=(o[0], o[1] + 3.0, 1.7), dyn=dyn)


def day_tro3(o, coll):
    """dãy nhà trọ công nhân (Đồng Nai): 7 phòng một tầng mái tôn, cửa sắt, ô cửa sổ, số phòng, hành lang xi măng, dây phơi quần áo,
    xe máy dựng, thùng nước, bóng đèn mỗi cửa. opts: tod ngay|sang|chieu|dem, empty (phòng giữa mở cửa, bên trong trống)."""
    box((80, 30, 0.2), (o[0], o[1] + 6, -0.1), (0.34, 0.33, 0.32), bevel=0)  # sân xi măng
    box((80, 2.4, 0.16), (o[0], o[1] + 4.6, 0.08), (0.42, 0.41, 0.4), bevel=0)  # hiên
    W_ = 4.0
    r = random.Random(8)
    lamps = []
    col = cur_coll()
    var = {'empty': Group('tro_empty', col), 'closed': Group('tro_closed', col), 'lit': Group('tro_lit', col)}
    for k in range(-4, 5):
        cx = o[0] + k * W_
        wallc = ((0.62, 0.6, 0.5), (0.55, 0.6, 0.58), (0.64, 0.56, 0.48))[(k + 4) % 3]
        box((W_ - 0.06, 5, 4.2), (cx, o[1] + 8.3, 2.1), wallc, bevel=0.02)
        box((0.18, 5.2, 4.4), (cx + W_ / 2, o[1] + 8.3, 2.2), (0.46, 0.45, 0.42), bevel=0)
        if k == 0:
            with var['closed']:
                box((1.6, 0.1, 2.8), (cx - 0.5, o[1] + 5.77, 1.4), (0.22, 0.3, 0.36), bevel=0.02)
            with var['empty']:
                box((1.6, 0.1, 2.8), (cx - 0.5, o[1] + 6.2, 1.4), (0.03, 0.03, 0.035), bevel=0)  # lòng phòng tối
                box((0.1, 1.6, 2.8), (cx + 0.3, o[1] + 5.0, 1.4), (0.22, 0.3, 0.36), bevel=0.02, rot=(0, 0, 0.0))  # cánh cửa mở
        else:
            box((1.6, 0.1, 2.8), (cx - 0.5, o[1] + 5.77, 1.4), ((0.22, 0.3, 0.36), (0.4, 0.22, 0.16), (0.3, 0.32, 0.3))[(k + 4) % 3], bevel=0.02)
        box((1.0, 0.1, 0.9), (cx + 1.1, o[1] + 5.77, 2.3), (0.1, 0.12, 0.15), bevel=0)
        for j in range(4):
            box((1.0, 0.12, 0.05), (cx + 1.1, o[1] + 5.72, 1.9 + j * 0.25), IRON, bevel=0)
        with var['lit']:
            box((1.0, 0.08, 0.9), (cx + 1.1, o[1] + 5.74, 2.3), WIN_LIT if r.random() < 0.6 else WIN_D, bevel=0)
        sphere(0.12, (cx - 0.5, o[1] + 5.6, 3.3), LAMP)
        lamps.append((cx - 0.5, o[1] + 5.4, 3.3))
        box((0.5, 0.06, 0.3), (cx - 0.5, o[1] + 5.74, 3.0), (0.85, 0.85, 0.82), bevel=0)  # biển số phòng
    box((40, 7.0, 0.12), (o[0], o[1] + 7.2, 4.5), (0.48, 0.5, 0.52), bevel=0, rot=(0.12, 0, 0))  # mái tôn
    for k in range(40):
        box((0.06, 7.0, 0.08), (o[0] - 20 + k, o[1] + 7.2, 4.58), (0.4, 0.42, 0.44), bevel=0, rot=(0.12, 0, 0))
    cyl(0.02, 30, (o[0], o[1] + 4.0, 3.0), IRON, rot=(0, math.pi / 2, 0), verts=5)  # dây phơi
    for k in range(10):
        c = ((0.6, 0.2, 0.2), (0.2, 0.3, 0.55), (0.8, 0.8, 0.75), (0.25, 0.45, 0.3))[k % 4]
        box((0.6, 0.04, 0.8), (o[0] - 12 + k * 2.6 + r.uniform(-0.4, 0.4), o[1] + 4.0, 2.55), c, bevel=0)
    for k, xx in enumerate((-9.5, -7.8, 6.5, 11.0)):
        moto(o, xx, 4.2 + (k % 2) * 0.3, 0.16, face=1 if k % 2 else -1, col=((0.15, 0.15, 0.16), (0.6, 0.6, 0.62), (0.2, 0.3, 0.55), (0.55, 0.08, 0.08))[k])
    for xx in (-3.2, 9.0):
        cyl(0.45, 1.0, (o[0] + xx, o[1] + 5.0, 0.6), (0.2, 0.35, 0.6), verts=14)
    for k in range(-3, 4):  # tường rào + cổng phía xa hai bên không che
        pass
    box((80, 0.3, 2.2), (o[0], o[1] + 12.0, 1.1), (0.45, 0.44, 0.42), bevel=0)
    for k in range(9):
        tram(o, -30 + k * 7.5 + r.uniform(-1, 1), 15 + r.uniform(0, 4), h=7 + r.uniform(0, 3), seed=400 + k)
    pole(o, -13.5, 3.2, 8.0, wires_to=13.5)

    def dyn(opts, lt, dur):
        tod = opts.get('tod', 'ngay')
        e = bool(opts.get('empty'))
        var['empty'].show(e); var['closed'].show(not e)
        night = tod == 'dem'
        var['lit'].show(night or tod == 'sang')
        bg = {'dem': (0.02, 0.03, 0.05), 'sang': (0.32, 0.36, 0.42), 'chieu': (0.4, 0.37, 0.36)}.get(tod, (0.42, 0.46, 0.5))
        return dict(kind='lamp' if night else 'sun', bg=bg, light=lamps[4] if night else (o[0] + 25, o[1] - 20, 22), dark=night, hot=[])
    return dict(stage_y=1.2, floor_z=0.0, cam=(o[0], o[1] - 7.6, 2.3), look=(o[0], o[1] + 4.5, 1.9), dyn=dyn)


def quan_net3(o, coll):
    """tiệm game ban đêm: hai dãy bàn máy tính, màn hình sáng xanh, ghế xoay, quầy thu ngân bên trái, quạt trần, đèn tuýp."""
    box((40, 20, 0.2), (o[0], o[1] + 3, -0.1), (0.24, 0.22, 0.22), bevel=0)
    for k in range(-10, 11):
        box((0.03, 20, 0.01), (o[0] + k * 1.6, o[1] + 3, 0.005), (0.2, 0.19, 0.19), bevel=0)
    box((40, 0.3, 6), (o[0], o[1] + 8.5, 3), (0.2, 0.24, 0.3), bevel=0)
    box((0.3, 20, 6), (o[0] - 14, o[1] + 3, 3), (0.22, 0.25, 0.3), bevel=0)
    r = random.Random(4)
    scr = []
    for row, yy in enumerate((7.3, 4.4)):
        box((22, 1.1, 0.08), (o[0] + 1, o[1] + yy, 1.3), (0.28, 0.2, 0.14), bevel=0.01)
        box((22, 0.08, 1.3), (o[0] + 1, o[1] + yy + 0.5, 0.65), (0.15, 0.12, 0.1), bevel=0)
        for k in range(10):
            mx = o[0] - 9 + k * 2.2
            if row == 0:
                c = ((0.3, 0.7, 0.95), (0.4, 0.85, 0.6), (0.95, 0.65, 0.3))[r.randrange(3)]
                box((1.3, 0.08, 0.85), (mx, o[1] + yy + 0.2, 2.0), c, bevel=0)
                box((1.42, 0.12, 0.97), (mx, o[1] + yy + 0.26, 2.0), (0.05, 0.05, 0.06), bevel=0.02)
                scr.append((mx, o[1] + yy, 2.0))
            else:
                box((1.42, 0.25, 0.97), (mx, o[1] + yy, 2.0), (0.06, 0.06, 0.07), bevel=0.04)  # lưng màn hình
            box((0.9, 0.3, 0.04), (mx, o[1] + yy - 0.25, 1.36), (0.1, 0.1, 0.11), bevel=0)
            cyl(0.32, 0.12, (mx, o[1] + yy - (0.9 if row == 0 else -0.9), 0.95), (0.12, 0.12, 0.14), verts=12)
            box((0.6, 0.12, 0.8), (mx, o[1] + yy - (1.2 if row == 0 else -1.2), 1.45), (0.12, 0.12, 0.14), bevel=0.05)
    box((3.5, 1.4, 1.5), (o[0] - 11.5, o[1] + 3.0, 0.75), (0.3, 0.22, 0.16), bevel=0.03)  # quầy
    box((1.0, 0.1, 0.7), (o[0] - 11.5, o[1] + 2.7, 1.9), (0.3, 0.7, 0.95), bevel=0)
    for k in range(-2, 3):
        box((3.2, 0.25, 0.08), (o[0] + k * 6, o[1] + 4.5, 5.9), (0.95, 0.98, 1.0), bevel=0)
    for k in range(3):  # áp phích game trên tường
        box((1.6, 0.06, 2.2), (o[0] - 6 + k * 6, o[1] + 8.33, 4.0), ((0.5, 0.2, 0.5), (0.2, 0.3, 0.6), (0.6, 0.3, 0.15))[k], bevel=0)
    box((40, 20, 0.3), (o[0], o[1] + 3, 6.1), (0.14, 0.14, 0.16), bevel=0)

    def dyn(opts, lt, dur):
        return dict(kind='lamp', bg=(0.02, 0.03, 0.05), light=(o[0], o[1] + 4.5, 5.8), dark=True, hot=[])
    return dict(stage_y=1.4, floor_z=0.0, cam=(o[0], o[1] - 7.4, 2.3), look=(o[0], o[1] + 4.5, 1.9), dyn=dyn)


def nghia_dia3(o, coll):
    """nghĩa địa ven khu trọ ban đêm: nền cỏ đất, nhiều hàng mộ xây (bia đứng, bậc), vài cây, đèn đường xa, dãy nhà trọ sáng đèn phía sau."""
    box((120, 60, 0.2), (o[0], o[1] + 25, -0.1), (0.14, 0.16, 0.12), bevel=0)
    box((120, 2.4, 0.04), (o[0], o[1] + 0.6, 0.01), (0.3, 0.27, 0.22), bevel=0)  # lối đi
    r = random.Random(13)
    for row in range(6):
        yy = 3.2 + row * 2.8
        for k in range(14):
            xx = -18 + k * 2.8 + (row % 2) * 1.4 + r.uniform(-0.3, 0.3)
            c = ((0.5, 0.5, 0.48), (0.42, 0.44, 0.45), (0.56, 0.52, 0.46))[r.randrange(3)]
            box((1.5, 2.1, 0.35), (o[0] + xx, o[1] + yy, 0.17), c, bevel=0.03)
            box((1.1, 1.6, 0.25), (o[0] + xx, o[1] + yy, 0.45), c, bevel=0.03)
            box((1.0, 0.22, 1.1 + r.uniform(0, 0.4)), (o[0] + xx, o[1] + yy + 1.0, 0.9), (0.36, 0.36, 0.36), bevel=0.04)
    for (xx, yy) in ((-12, 9), (10, 14), (-3, 20), (16, 6)):
        cyl(0.3, 6, (o[0] + xx, o[1] + yy, 3), (0.22, 0.18, 0.14), verts=8)
        sphere(2.6, (o[0] + xx, o[1] + yy, 6.8), (0.08, 0.13, 0.08), scale=(1.2, 1.1, 0.9))
    for k in range(8):
        house(o, -32 + k * 9, 30 + r.uniform(0, 3), w=7, d=4, h=3.6, lit=True, seed=20 + k)
    lp = streetlight(o, -9.0, 22.0, 8.0, face=1)

    def dyn(opts, lt, dur):
        return dict(kind='night', bg=(0.02, 0.03, 0.05), light=lp, dark=True, hot=[])
    return dict(stage_y=0.4, floor_z=0.0, cam=(o[0], o[1] - 8.2, 2.3), look=(o[0], o[1] + 4.0, 1.7), dyn=dyn)


BUILDERS.update(rung_tram3=rung_tram3, day_tro3=day_tro3, quan_net3=quan_net3, nghia_dia3=nghia_dia3)


# ================================================================== 25/12: vụ Yók Đôn (bối cảnh mới)
LAT = (0.42, 0.26, 0.16); LAT_L = (0.52, 0.34, 0.21); KHOP_L = (0.46, 0.36, 0.18); KHOP_G = (0.3, 0.34, 0.14); DIEU_G = (0.1, 0.2, 0.09)


def dieu(p, x, y, seed=0, s=1.0):
    """cây điều: gốc thấp phân nhánh, tán rộng sẫm sát đất."""
    r = random.Random(seed)
    objs = [cyl(0.16 * s, 1.5 * s, (p[0] + x, p[1] + y, 0.75 * s), (0.28, 0.2, 0.13), verts=7)]
    for k in range(5):
        a = k * 1.25 + r.uniform(-0.3, 0.3)
        objs.append(sphere((1.0 + r.uniform(0, 0.5)) * s, (p[0] + x + math.cos(a) * 1.1 * s, p[1] + y + math.sin(a) * 0.9 * s,
                    (2.0 + r.uniform(0, 0.8)) * s), DIEU_G if k % 2 else (0.13, 0.24, 0.1), scale=(1.3, 1.2, 0.75)))
    join(objs)


def khop(p, x, y, h=9.0, seed=0, z0=0.0):
    """cây rừng khộp mùa khô: thân thẳng sẫm, tán thưa lá to vàng nâu."""
    r = random.Random(seed)
    objs = [cyl(0.2 + r.uniform(0, 0.08), h, (p[0] + x, p[1] + y, z0 + h / 2), (0.2, 0.16, 0.12), verts=8)]
    for k in range(4):
        objs.append(sphere(1.2 + r.uniform(0, 0.8), (p[0] + x + r.uniform(-1.4, 1.4), p[1] + y + r.uniform(-1, 1), z0 + h * (0.7 + 0.1 * k)),
                    KHOP_L if r.random() < 0.55 else KHOP_G, scale=(1.4, 1.2, 0.6)))
    join(objs)


def ray_dieu3(o, coll):
    """đồi rừng khộp cạnh rẫy điều (VQG Yók Đôn, mùa khô): đất đỏ sỏi, lá khô to, lối mòn xe máy chạy ngang, hàng điều tán sẫm bên trái,
    rừng khộp thân thẳng tán vàng nâu phủ sườn đồi phía sau-phải, một cây lớn ở giữa-phải có cành ngang thấp.
    opts: tod sang|trua|chieu|dusk, tree (khoanh vàng quanh gốc cây lớn), tape, marks, bike 'dung'."""
    box((160, 90, 0.2), (o[0], o[1] + 35, -0.1), LAT, bevel=0)
    r = random.Random(33)
    for k in range(380):  # lá khộp khô + sỏi
        box((0.6, 0.4, 0.01), (o[0] + r.uniform(-15, 15), o[1] + r.uniform(-7, 16), 0.005 + r.uniform(0, 0.01)),
            (0.5, 0.38, 0.2) if k % 3 else (0.34, 0.22, 0.12), bevel=0, rot=(0, 0, r.uniform(0, 3.1)))
    box((160, 2.6, 0.04), (o[0], o[1] + 1.4, 0.01), LAT_L, bevel=0)  # lối mòn
    for k in range(-20, 21):
        box((1.6, 0.12, 0.02), (o[0] + k * 3.4, o[1] + 1.1 + 0.3 * (k % 2), 0.035), (0.4, 0.25, 0.15), bevel=0)
    # sườn đồi phía sau-phải
    sphere(1.0, (o[0] + 16, o[1] + 34, -3), (0.36, 0.27, 0.15), scale=(34, 18, 9))
    sphere(1.0, (o[0] - 20, o[1] + 44, -4), (0.33, 0.26, 0.15), scale=(30, 14, 8))
    for k in range(40):  # điều bên trái, nhiều hàng
        x = -20 + (k % 8) * 3.2 + r.uniform(-0.4, 0.4)
        y = 4.0 + (k // 8) * 3.0 + r.uniform(-0.3, 0.3)
        if x > -1.5:
            continue
        dieu(o, x, y, seed=500 + k, s=0.9 + r.uniform(0, 0.2))
    for k in range(55):  # rừng khộp sau-phải + xa
        x = r.uniform(-6, 30); y = r.uniform(7.5, 36)
        if abs(x - 3.0) < 2.5 and y < 9:
            continue
        zz = max(0.0, (y - 14) * 0.25) if x > 4 else 0.0
        khop(o, x, y, h=8 + r.uniform(0, 4), seed=600 + k, z0=zz)
    for k in range(6):  # cây rìa hai bên (ngoài khung chính)
        khop(o, (-1) ** k * r.uniform(10, 14), r.uniform(-1.0, 2.5), h=9 + r.uniform(0, 3), seed=700 + k)
    # cây lớn có cành ngang thấp (nơi phát hiện) – không vẽ gì treo trên cây
    kx, ky = o[0] + 3.0, o[1] + 5.5
    cyl(0.34, 10, (kx, ky, 5), (0.22, 0.17, 0.12), verts=10)
    cyl(0.12, 3.4, (kx - 1.4, ky, 2.9), (0.22, 0.17, 0.12), rot=(0, math.pi / 2 - 0.25, 0), verts=7)
    for k in range(5):
        sphere(1.6 + r.uniform(0, 0.6), (kx + r.uniform(-1.6, 1.6), ky + r.uniform(-1, 1), 8.6 + r.uniform(0, 1.6)), KHOP_L if k % 2 else KHOP_G,
               scale=(1.4, 1.2, 0.6))
    for k in range(16):  # cỏ tranh khô
        sphere(0.3 + r.uniform(0, 0.25), (o[0] + r.uniform(-12, 12), o[1] + r.uniform(2.6, 8), 0.2), (0.6, 0.5, 0.26), scale=(1.4, 1, 0.8))
    for k in range(12):
        sphere(0.3 + r.uniform(0, 0.3), (o[0] + r.uniform(-12, 12), o[1] - 2.2 + r.uniform(-0.5, 0.5), 0.15), (0.5, 0.42, 0.22), scale=(1.5, 1, 0.5))
    col = cur_coll()
    var = {nm: Group('rd_' + nm, col) for nm in ('tree', 'tape', 'marks', 'bike')}
    with var['tree']:
        cyl(1.1, 0.02, (kx, ky, 0.03), YEL, verts=32)
    with var['tape']:
        tape(o, kx - o[0] - 3.6, kx - o[0] + 3.6, 2.6, 1.0)
        for xx in (kx - o[0] - 3.6, kx - o[0] + 3.6):
            cyl(0.06, 1.0, (o[0] + xx, o[1] + 2.7, 0.5), (0.85, 0.4, 0.1), verts=8)
        box((7.2, 0.03, 0.14), (kx, o[1] + 2.7, 1.0), YEL, bevel=0)
    with var['marks']:
        for (xx, yy) in ((-1.6, -1.0), (1.2, -1.2), (2.0, 0.6)):
            marker((kx, ky, 0), xx, yy)
    with var['bike']:
        moto(o, -1.8, 1.6, 0.0, face=1, col=(0.12, 0.12, 0.14))

    def dyn(opts, lt, dur):
        tod = opts.get('tod', 'trua')
        var['tree'].show(bool(opts.get('tree')))
        var['tape'].show(bool(opts.get('tape')))
        var['marks'].show(bool(opts.get('marks')))
        var['bike'].show(opts.get('bike') in ('dung', 'chay'))
        bg = {'trua': (0.52, 0.55, 0.56), 'sang': (0.5, 0.52, 0.58), 'chieu': (0.5, 0.44, 0.38), 'dusk': (0.24, 0.19, 0.2)}.get(tod, (0.52, 0.55, 0.56))
        light = {'chieu': (o[0] + 40, o[1] + 30, 12), 'dusk': (o[0] + 45, o[1] + 35, 6), 'sang': (o[0] - 40, o[1] + 30, 10)}.get(tod, (o[0] + 18, o[1] + 30, 30))
        return dict(kind='sun', bg=bg, light=light, dark=tod == 'dusk', hot=[])
    return dict(stage_y=0.0, floor_z=0.0, cam=(o[0], o[1] - 8.6, 2.3), look=(o[0], o[1] + 3.0, 1.7), dyn=dyn)


def lang_tn3(o, coll):
    """nhà rẫy Tây Nguyên (Ea Súp): nhà xây tường vàng nhạt, mái tôn, hiên cột, cửa gỗ, sân đất đỏ, hàng cà phê hai bên, trụ tiêu phía sau,
    hàng rào thấp, xe máy dựng. opts: tod ngay|sang|chieu|dem."""
    box((90, 50, 0.2), (o[0], o[1] + 18, -0.1), LAT, bevel=0)
    box((90, 2.6, 0.04), (o[0], o[1] + 1.2, 0.01), LAT_L, bevel=0)  # đường đất trước nhà
    hx, hy = o[0] + 1.0, o[1] + 12.5
    box((12, 6, 4.0), (hx, hy, 2.0), (0.7, 0.62, 0.44), bevel=0.04)
    box((13.6, 8.6, 0.2), (hx, hy - 1.0, 4.4), (0.4, 0.44, 0.5), bevel=0, rot=(0.12, 0, 0))
    box((12, 2.6, 0.14), (hx, hy - 3.9, 3.5), (0.36, 0.4, 0.46), bevel=0)  # mái hiên
    for xx in (-5.4, -1.8, 3.8, 5.6):
        cyl(0.12, 3.4, (hx + xx, hy - 5.0, 1.7), (0.6, 0.58, 0.54), verts=8)
    box((12, 2.4, 0.16), (hx, hy - 4.0, 0.08), (0.5, 0.48, 0.44), bevel=0)  # nền hiên
    box((2.0, 0.12, 2.9), (hx, hy - 2.95, 1.55), WOOD, bevel=0.02)
    col = cur_coll()
    var = {'lit': Group('tn_lit', col), 'dark': Group('tn_dark', col)}
    for xx in (-3.8, 3.8):
        box((1.6, 0.1, 1.3), (hx + xx, hy - 2.95, 2.1), (0.25, 0.2, 0.15), bevel=0)
        with var['lit']:
            box((1.3, 0.08, 1.0), (hx + xx, hy - 2.92, 2.1), WIN_LIT, bevel=0)
        with var['dark']:
            box((1.3, 0.08, 1.0), (hx + xx, hy - 2.92, 2.1), WIN_D, bevel=0)
    sphere(0.16, (hx, hy - 4.6, 3.3), LAMP)
    r = random.Random(17)
    for side in (-1, 1):  # cà phê hai bên
        for row in range(3):
            for k in range(6):
                x = side * (9 + k * 2.2) + r.uniform(-0.3, 0.3); y = 3.5 + row * 2.6 + r.uniform(-0.3, 0.3)
                sphere(1.0 + r.uniform(0, 0.25), (o[0] + x, o[1] + y, 1.0), (0.1, 0.22, 0.1) if (k + row) % 2 else (0.12, 0.26, 0.12), scale=(1, 1, 1.15))
    for k in range(14):  # trụ tiêu phía sau
        x = -18 + k * 2.8; y = 16 + (k % 2) * 1.5
        cyl(0.25, 5.5, (o[0] + x, o[1] + y, 2.75), (0.1, 0.24, 0.1), verts=8)
    for k in range(8):
        khop(o, -26 + k * 7.5 + r.uniform(-1, 1), 24 + r.uniform(0, 5), h=8 + r.uniform(0, 3), seed=800 + k)
    for k in range(-12, 13):  # rào thấp
        cyl(0.05, 1.1, (o[0] + k * 1.5, o[1] + 2.9, 0.55), WOOD_D, verts=5)
    box((38, 0.05, 0.06), (o[0], o[1] + 2.9, 0.9), WOOD_D, bevel=0)
    moto(o, 7.0, 5.0, 0.0, face=-1, col=(0.2, 0.25, 0.5))
    cyl(0.5, 1.1, (hx - 7.5, hy - 4.2, 0.55), (0.25, 0.32, 0.5), verts=14)

    def dyn(opts, lt, dur):
        tod = opts.get('tod', 'ngay')
        night = tod == 'dem'
        var['lit'].show(night or tod == 'sang'); var['dark'].show(not (night or tod == 'sang'))
        bg = {'dem': (0.02, 0.03, 0.05), 'sang': (0.4, 0.42, 0.5), 'chieu': (0.5, 0.44, 0.38)}.get(tod, (0.5, 0.54, 0.57))
        return dict(kind='night' if night else 'sun', bg=bg, light=(hx, hy - 4.6, 3.3) if night else (o[0] + 25, o[1] - 10, 22), dark=night, hot=[])
    return dict(stage_y=0.6, floor_z=0.0, cam=(o[0], o[1] - 8.0, 2.3), look=(o[0], o[1] + 4.0, 1.8), dyn=dyn)


BUILDERS.update(ray_dieu3=ray_dieu3, lang_tn3=lang_tn3)


# ================================================================== 26/12: vụ 5 phu trầm Quảng Trị (bối cảnh mới)
JUN_G = (0.1, 0.2, 0.11); JUN_G2 = (0.14, 0.26, 0.13); JUN_G3 = (0.08, 0.15, 0.1); MUD = (0.24, 0.2, 0.14); ROCK = (0.4, 0.41, 0.42)


def cay_rung(p, x, y, h=11.0, seed=0, z0=0.0):
    """cây rừng già nhiệt đới: thân cao sẫm có bạnh gốc, tán nhiều tầng xanh đậm."""
    r = random.Random(seed)
    objs = [cyl(0.32 + r.uniform(0, 0.15), h, (p[0] + x, p[1] + y, z0 + h / 2), (0.22, 0.18, 0.14), verts=9)]
    for k in range(3):  # bạnh gốc
        a = k * 2.1 + r.uniform(0, 0.6)
        objs.append(box((1.1, 0.12, 0.9), (p[0] + x + math.cos(a) * 0.45, p[1] + y + math.sin(a) * 0.45, z0 + 0.4), (0.2, 0.16, 0.12),
                        bevel=0, rot=(0, 0, a)))
    for k in range(6):
        zz = z0 + h * (0.55 + 0.09 * k)
        objs.append(sphere(1.5 + r.uniform(0, 1.1), (p[0] + x + r.uniform(-1.8, 1.8), p[1] + y + r.uniform(-1.2, 1.2), zz),
                           (JUN_G, JUN_G2, JUN_G3)[k % 3], scale=(1.4, 1.2, 0.7)))
    join(objs)


def bui(p, x, y, s=1.0, seed=0, col=None):
    r = random.Random(seed)
    objs = []
    for k in range(4):
        objs.append(sphere((0.55 + r.uniform(0, 0.35)) * s, (p[0] + x + r.uniform(-0.6, 0.6) * s, p[1] + y + r.uniform(-0.3, 0.3), (0.45 + r.uniform(0, 0.3)) * s),
                           col or (JUN_G2 if k % 2 else JUN_G), scale=(1.3, 1.0, 0.9)))
    join(objs)


def cho(p, x, y, face=1):
    """chó nghiệp vụ (khối đơn giản), mõm hướng face."""
    c = (0.26, 0.18, 0.1); d = (0.1, 0.08, 0.06)
    objs = [box((0.9, 0.32, 0.34), (p[0] + x, p[1] + y, 0.62), c, bevel=0.06)]
    objs.append(box((0.34, 0.26, 0.3), (p[0] + x + face * 0.58, p[1] + y, 0.88), c, bevel=0.06))
    objs.append(box((0.22, 0.16, 0.14), (p[0] + x + face * 0.82, p[1] + y, 0.82), d, bevel=0.03))
    for dx in (-0.32, 0.32):
        for dy in (-0.1, 0.1):
            objs.append(box((0.08, 0.08, 0.5), (p[0] + x + dx, p[1] + y + dy, 0.25), c, bevel=0))
    objs.append(box((0.08, 0.08, 0.36), (p[0] + x - face * 0.5, p[1] + y, 0.86), c, bevel=0, rot=(0, face * 0.6, 0)))
    for dy in (-0.08, 0.08):
        objs.append(box((0.08, 0.04, 0.14), (p[0] + x + face * 0.52, p[1] + y + dy, 1.08), d, bevel=0))
    join(objs)


def rung_bien3(o, coll):
    """rừng già biên giới Việt – Lào (Hướng Hóa): nền đất ẩm lá mục, lối mòn, rừng nhiệt đới nhiều tầng, dãy núi xa lam xám, khe suối đá.
    opts: tod sang|trua|chieu|dusk|dem, lan (lán tạm cột tre mái bạt xanh, nồi, can nước, bếp tro – không người), suoi (khe suối đá ngang
    trung cảnh), hang (khối đá vôi có miệng hang tối bên phải), tape, marks, dog (chó nghiệp vụ trên lối mòn)."""
    box((160, 120, 0.2), (o[0], o[1] + 50, -0.1), MUD, bevel=0)
    r = random.Random(61)
    for k in range(420):  # lá mục
        box((0.5, 0.3, 0.01), (o[0] + r.uniform(-15, 15), o[1] + r.uniform(-7, 18), 0.005 + r.uniform(0, 0.01)),
            ((0.3, 0.24, 0.14), (0.2, 0.17, 0.1), (0.26, 0.3, 0.16))[k % 3], bevel=0, rot=(0, 0, r.uniform(0, 3.1)))
    box((160, 2.4, 0.04), (o[0], o[1] + 1.3, 0.01), (0.34, 0.28, 0.19), bevel=0)  # lối mòn
    # núi xa nhiều lớp
    for k, (xx, yy, sx, sz, c) in enumerate(((-30, 95, 40, 22, (0.36, 0.42, 0.48)), (22, 105, 46, 28, (0.4, 0.46, 0.52)),
                                             (-4, 80, 30, 16, (0.3, 0.36, 0.4)), (40, 85, 26, 18, (0.33, 0.39, 0.43)),
                                             (-48, 75, 22, 14, (0.31, 0.37, 0.41)))):
        sphere(1.0, (o[0] + xx, o[1] + yy, -2), c, scale=(sx, 10, sz))
    for k in range(60):  # rừng nhiều tầng, không cây nào trước đường sàn
        x = r.uniform(-28, 28); y = r.uniform(8.5, 46)
        zz = max(0.0, (y - 22) * 0.18)
        cay_rung(o, x, y, h=10 + r.uniform(0, 6), seed=900 + k, z0=zz)
    for k in range(22):  # bụi tầng thấp trung cảnh
        bui(o, r.uniform(-16, 16), r.uniform(4.8, 10), s=0.9 + r.uniform(0, 0.6), seed=950 + k)
    for k in range(6):  # cây rìa hai bên (ngoài khung chính)
        cay_rung(o, (-1) ** k * r.uniform(10, 14), r.uniform(-1.0, 3.0), h=12 + r.uniform(0, 3), seed=980 + k)
    for k in range(12):  # dương xỉ / cỏ tiền cảnh thấp
        sphere(0.3 + r.uniform(0, 0.25), (o[0] + r.uniform(-12, 12), o[1] - 2.2 + r.uniform(-0.5, 0.5), 0.12), (0.12, 0.22, 0.1), scale=(1.6, 1, 0.45))
    col = cur_coll()
    var = {nm: Group('rb_' + nm, col) for nm in ('lan', 'suoi', 'hang', 'tape', 'marks', 'dog', 'lamp')}
    lx, ly = o[0] - 4.0, o[1] + 6.0
    with var['lan']:
        for dx in (-1.6, 1.6):
            for dy in (-1.1, 1.1):
                cyl(0.07, 2.4 if dy < 0 else 2.0, (lx + dx, ly + dy, 1.2 if dy < 0 else 1.0), (0.55, 0.5, 0.3), verts=6)
        box((3.8, 2.8, 0.05), (lx, ly, 2.25), (0.16, 0.36, 0.6), bevel=0, rot=(0.16, 0, 0))  # mái bạt xanh
        box((3.8, 0.05, 0.5), (lx, ly - 1.4, 2.25), (0.13, 0.3, 0.52), bevel=0)
        box((3.0, 1.8, 0.1), (lx, ly + 0.2, 0.5), (0.4, 0.32, 0.18), bevel=0)  # sạp tre
        for k in range(8):
            cyl(0.03, 3.0, (lx, ly - 0.6 + k * 0.23, 0.57), (0.5, 0.44, 0.24), rot=(0, math.pi / 2, 0), verts=5)
        cyl(0.28, 0.3, (lx + 1.9, ly - 0.9, 0.35), (0.1, 0.1, 0.1), verts=14)  # nồi
        for k in range(3):
            cyl(0.04, 0.8, (lx + 1.9 + 0.25 * math.cos(k * 2.1), ly - 0.9 + 0.25 * math.sin(k * 2.1), 0.2), (0.15, 0.12, 0.1), rot=(0.5 * math.cos(k * 2.1), 0.5 * math.sin(k * 2.1), 0), verts=5)
        box((0.36, 0.26, 0.5), (lx - 2.0, ly - 0.9, 0.25), (0.8, 0.82, 0.78), bevel=0.04)  # can nước
        box((0.6, 0.4, 0.3), (lx - 1.0, ly + 0.4, 0.7), (0.3, 0.42, 0.22), bevel=0.05)  # ba lô
        cyl(0.5, 0.04, (lx + 1.9, ly - 0.9, 0.02), (0.18, 0.17, 0.16), verts=16)  # tro bếp
    with var['lamp']:
        sphere(0.14, (lx + 0.8, ly - 1.0, 1.9), LAMP)
    sx_, sy_ = o[0], o[1] + 3.1
    with var['suoi']:
        box((40, 2.2, 0.05), (sx_, sy_, 0.02), (0.18, 0.26, 0.32), bevel=0)
        for k in range(26):
            sphere(0.25 + r.uniform(0, 0.4), (sx_ + r.uniform(-16, 16), sy_ + (-1.2 if k % 2 else 1.2) + r.uniform(-0.3, 0.3), 0.12),
                   (ROCK, (0.33, 0.34, 0.33), (0.47, 0.47, 0.45))[k % 3], scale=(1.4, 1.0, 0.6))
        for k in range(10):
            box((0.9, 0.05, 0.01), (sx_ + r.uniform(-14, 14), sy_ + r.uniform(-0.6, 0.6), 0.05), (0.42, 0.5, 0.56), bevel=0)
    hx, hy = o[0] + 5.8, o[1] + 8.0
    with var['hang']:
        rk = random.Random(77)
        for k in range(14):  # khối đá vôi lởm chởm, màu sẫm
            dx = rk.uniform(-4.2, 4.2); dz = rk.uniform(0.6, 5.5) * (1 - abs(dx) / 6.0)
            box((rk.uniform(1.4, 2.8), rk.uniform(1.4, 2.4), rk.uniform(1.4, 2.6)), (hx + dx, hy + rk.uniform(0, 1.6), dz),
                ((0.3, 0.31, 0.32), (0.25, 0.26, 0.27), (0.35, 0.35, 0.34))[k % 3], bevel=0.25,
                rot=(rk.uniform(-0.3, 0.3), rk.uniform(-0.3, 0.3), rk.uniform(0, 1.5)))
        sphere(1.0, (hx - 0.3, hy - 0.9, 1.0), (0.015, 0.015, 0.02), scale=(1.0, 0.5, 1.15))  # miệng hang tối
        for k in range(7):
            bui(o, hx - o[0] + rk.uniform(-4.5, 4.5), hy - o[1] - 1.8 + rk.uniform(-0.3, 0.3), s=0.7, seed=1000 + k)
        for k in range(5):  # dây leo rủ
            cyl(0.03, 2.4, (hx + rk.uniform(-2.5, 2.5), hy - 1.0, 4.2), (0.16, 0.26, 0.12), verts=4)
    with var['tape']:
        tape(o, -3.4, 3.4, 3.0, 1.0)
        for xx in (-3.4, 3.4):
            cyl(0.06, 1.0, (o[0] + xx, o[1] + 3.0, 0.5), (0.85, 0.4, 0.1), verts=8)
    with var['marks']:
        for (xx, yy) in ((-1.4, 3.8), (0.6, 4.2), (2.0, 3.6)):
            marker(o, xx, yy)
    with var['dog']:
        cho(o, 1.6, 0.9, face=1)

    def dyn(opts, lt, dur):
        tod = opts.get('tod', 'trua')
        night = tod == 'dem'
        var['lan'].show(bool(opts.get('lan')))
        var['lamp'].show(bool(opts.get('lan')) and tod in ('dem', 'dusk'))
        var['suoi'].show(bool(opts.get('suoi')))
        var['hang'].show(bool(opts.get('hang')))
        var['tape'].show(bool(opts.get('tape')))
        var['marks'].show(bool(opts.get('marks')))
        var['dog'].show(bool(opts.get('dog')))
        bg = {'trua': (0.5, 0.56, 0.6), 'sang': (0.52, 0.58, 0.64), 'chieu': (0.5, 0.46, 0.42), 'dusk': (0.22, 0.19, 0.22),
              'dem': (0.02, 0.03, 0.05)}.get(tod, (0.5, 0.56, 0.6))
        if night:
            return dict(kind='night', bg=bg, light=(lx + 0.8, ly - 1.0, 1.9), dark=True, hot=[])
        light = {'chieu': (o[0] + 40, o[1] + 30, 12), 'dusk': (o[0] + 45, o[1] + 35, 6), 'sang': (o[0] - 40, o[1] + 30, 10)}.get(tod, (o[0] + 18, o[1] + 30, 30))
        return dict(kind='sun', bg=bg, light=light, dark=tod == 'dusk', hot=[])
    return dict(stage_y=0.0, floor_z=0.0, cam=(o[0], o[1] - 8.6, 2.3), look=(o[0], o[1] + 3.0, 1.7), dyn=dyn)


def tre(p, x, y, seed=0, n=9):
    """bụi tre: nhiều thân mảnh cong, ngọn lá xanh."""
    r = random.Random(seed)
    objs = []
    for k in range(n):
        h = 7 + r.uniform(0, 3); a = r.uniform(-0.18, 0.18); b = r.uniform(-0.12, 0.12)
        objs.append(cyl(0.07, h, (p[0] + x + r.uniform(-0.6, 0.6) + a * h / 2, p[1] + y + r.uniform(-0.4, 0.4), h / 2), (0.36, 0.44, 0.22), rot=(b, a, 0), verts=6))
        objs.append(sphere(0.9 + r.uniform(0, 0.5), (p[0] + x + a * h, p[1] + y + b * h * -1, h * 0.92), (0.2, 0.32, 0.14), scale=(1.4, 1.0, 1.1)))
    join(objs)


def lang_qb3(o, coll):
    """làng quê miền Trung (Quảng Trạch) ven núi: nhà cấp bốn tường vôi vàng, mái ngói đỏ nâu, hiên cột, sân gạch, bụi tre, rặng núi đá vôi xa,
    rào thấp. opts: tod ngay|sang|chieu|dem, lao (thay bằng nhà sàn gỗ bản vùng cao bên kia biên giới, đồi rừng phía sau)."""
    box((80, 60, 0.2), (o[0], o[1] + 20, -0.1), (0.3, 0.27, 0.2), bevel=0)
    r = random.Random(71)
    col = cur_coll()
    var = {nm: Group('lq_' + nm, col) for nm in ('qb', 'lao', 'lit', 'dark')}
    hx, hy = o[0] + 0.5, o[1] + 8.5
    for k, (xx, yy, sx, sz, c) in enumerate(((-26, 70, 18, 24, (0.42, 0.45, 0.48)), (-8, 78, 16, 30, (0.46, 0.49, 0.52)),
                                             (14, 72, 20, 26, (0.4, 0.43, 0.47)), (34, 80, 18, 22, (0.44, 0.47, 0.5)))):
        sphere(1.0, (o[0] + xx, o[1] + yy, 0), c, scale=(sx, 9, sz))
    with var['qb']:
        box((16, 7, 0.12), (o[0], o[1] + 5.5, 0.06), (0.52, 0.32, 0.24), bevel=0)  # sân gạch
        box((11, 5, 3.8), (hx, hy, 1.9), (0.76, 0.66, 0.42), bevel=0.04)
        box((12.4, 3.4, 0.2), (hx, hy - 1.4, 4.4), (0.46, 0.2, 0.14), bevel=0, rot=(0.42, 0, 0))
        box((12.4, 3.4, 0.2), (hx, hy + 1.4, 4.4), (0.4, 0.17, 0.12), bevel=0, rot=(-0.42, 0, 0))
        for k in range(18):
            box((0.05, 3.4, 0.06), (hx - 6 + k * 0.7, hy - 1.4, 4.52), (0.36, 0.15, 0.1), bevel=0, rot=(0.42, 0, 0))
        box((11, 2.2, 0.12), (hx, hy - 3.4, 3.3), (0.42, 0.2, 0.14), bevel=0, rot=(0.15, 0, 0))  # hiên
        for xx in (-5, -1.7, 1.7, 5):
            cyl(0.13, 3.2, (hx + xx, hy - 4.3, 1.6), (0.7, 0.68, 0.62), verts=10)
        box((1.6, 0.1, 2.6), (hx, hy - 2.52, 1.3), (0.34, 0.2, 0.12), bevel=0.02)
        for xx in (-3.2, 3.2):
            box((1.2, 0.1, 1.1), (hx + xx, hy - 2.52, 2.0), WIN_D, bevel=0)
        for xx in (-14, -11, 11.5, 14.5):
            tre(o, xx, 7 + r.uniform(0, 3), seed=1100 + int(xx * 3))
        for k in range(-10, 11):
            cyl(0.05, 1.0, (o[0] + k * 1.6, o[1] + 2.6, 0.5), WOOD_D, verts=5)
        box((34, 0.05, 0.06), (o[0], o[1] + 2.6, 0.85), WOOD_D, bevel=0)
        cyl(0.7, 0.9, (hx + 7, hy - 4.5, 0.45), (0.45, 0.32, 0.22), verts=14)  # lu nước
        moto(o, -6.5, 4.6, 0.12, face=1, col=(0.2, 0.22, 0.26))
    with var['lit']:
        box((1.6, 0.08, 2.6), (hx, hy - 2.48, 1.3), WIN_LIT, bevel=0)
        sphere(0.16, (hx, hy - 3.6, 3.0), LAMP)
    with var['lao']:
        lx, ly = o[0] + 1.0, o[1] + 8.0
        for dx in (-4, -1.3, 1.3, 4):
            for dy in (-1.6, 1.6):
                cyl(0.14, 2.2, (lx + dx, ly + dy, 1.1), WOOD_D, verts=8)
        box((9, 4, 0.2), (lx, ly, 2.25), WOOD, bevel=0)
        box((8.6, 3.6, 2.4), (lx, ly, 3.5), (0.42, 0.3, 0.18), bevel=0.02)
        box((10, 3.2, 0.15), (lx, ly - 1.3, 5.4), (0.32, 0.26, 0.16), bevel=0, rot=(0.6, 0, 0))
        box((10, 3.2, 0.15), (lx, ly + 1.3, 5.4), (0.28, 0.22, 0.14), bevel=0, rot=(-0.6, 0, 0))
        box((1.2, 0.1, 1.9), (lx - 1.0, ly - 1.82, 3.3), (0.06, 0.05, 0.04), bevel=0)
        for k in range(6):  # cầu thang
            box((1.2, 0.3, 0.06), (lx + 2.6, ly - 2.0 - k * 0.32, 2.1 - k * 0.36), WOOD, bevel=0)
        for k in range(14):
            cay_rung(o, r.uniform(-22, 22), r.uniform(14, 34), h=9 + r.uniform(0, 5), seed=1200 + k, z0=max(0.0, r.uniform(0, 3)))
        for k in range(8):
            bui(o, r.uniform(-14, 14), r.uniform(3.6, 6), s=0.8, seed=1250 + k)

    def dyn(opts, lt, dur):
        tod = opts.get('tod', 'ngay')
        night = tod == 'dem'
        lao = bool(opts.get('lao'))
        var['qb'].show(not lao); var['lao'].show(lao)
        var['lit'].show(night and not lao); var['dark'].show(False)
        bg = {'dem': (0.02, 0.03, 0.05), 'sang': (0.46, 0.5, 0.56), 'chieu': (0.5, 0.44, 0.38)}.get(tod, (0.5, 0.55, 0.58))
        if night:
            return dict(kind='night', bg=bg, light=(hx, hy - 3.6, 3.0), dark=True, hot=[])
        return dict(kind='sun', bg=bg, light=(o[0] + 25, o[1] - 10, 22) if tod != 'chieu' else (o[0] + 40, o[1] + 30, 12), dark=False, hot=[])
    return dict(stage_y=0.6, floor_z=0.0, cam=(o[0], o[1] - 8.0, 2.3), look=(o[0], o[1] + 4.0, 1.8), dyn=dyn)


BUILDERS.update(rung_bien3=rung_bien3, lang_qb3=lang_qb3)


# ================================================================== 27/12: vụ thùng phuy An Dương (Hải Phòng)
def chuoi(p, x, y, h=3.2, seed=0):
    """cây chuối: thân xanh xám, 6 tàu lá dài rủ."""
    r = random.Random(seed)
    objs = [cyl(0.18, h, (p[0] + x, p[1] + y, h / 2), (0.36, 0.42, 0.26), verts=8)]
    for k in range(6):
        a = k * 1.05 + r.uniform(-0.2, 0.2)
        objs.append(box((2.4, 0.55, 0.05), (p[0] + x + math.cos(a) * 1.0, p[1] + y + math.sin(a) * 1.0, h + 0.1),
                        (0.22, 0.38, 0.16) if k % 2 else (0.28, 0.44, 0.2), bevel=0, rot=(0, 0.45, a)))
    join(objs)


def phuy(p, x, y, burnt=True):
    """thùng phuy sắt 200 lít, miệng hở, thành sém đen (không thấy gì bên trong)."""
    c = (0.12, 0.1, 0.09) if burnt else (0.18, 0.28, 0.36)
    objs = [cyl(0.46, 1.3, (p[0] + x, p[1] + y, 0.65), c, verts=24)]
    for zz in (0.35, 0.95):
        objs.append(cyl(0.475, 0.06, (p[0] + x, p[1] + y, zz), (0.08, 0.07, 0.06), verts=24))
    objs.append(cyl(0.42, 0.02, (p[0] + x, p[1] + y, 1.29), (0.02, 0.02, 0.02), verts=24))  # miệng tối
    join(objs)


def vuon_hp3(o, coll):
    """nhà quê ngoại thành Hải Phòng: nhà hai tầng mái bằng tường vàng nhạt, bậc thềm, cửa sắt, sân gạch đỏ, tường rào gạch, cổng sắt;
    góc vườn bên phải: chuối, bụi tre, luống rau, thùng phuy sắt. opts: tod sang|chieu|dusk|dem, phuy, smoke (điểm khói ở miệng thùng),
    tape (băng vàng quanh góc vườn), marks, bike (xe số màu xanh dựng ở sân, không biển), lamps (đèn khám nghiệm ban đêm)."""
    box((90, 60, 0.2), (o[0], o[1] + 20, -0.1), (0.24, 0.22, 0.17), bevel=0)  # đất
    box((12, 7.5, 0.1), (o[0] - 3.5, o[1] + 4.2, 0.05), (0.5, 0.28, 0.22), bevel=0)  # sân gạch
    for k in range(13):
        box((0.04, 7.5, 0.02), (o[0] - 9.5 + k, o[1] + 4.2, 0.11), (0.38, 0.2, 0.16), bevel=0)
    hx, hy = o[0] - 3.5, o[1] + 10.5
    box((9, 5, 6.6), (hx, hy, 3.3), (0.74, 0.68, 0.5), bevel=0.04)  # nhà 2 tầng
    box((9.6, 5.6, 0.3), (hx, hy, 6.75), (0.6, 0.56, 0.44), bevel=0.02)
    box((9.4, 1.4, 0.18), (hx, hy - 3.1, 3.45), (0.62, 0.58, 0.46), bevel=0)  # ban công tầng 2
    for k in range(10):
        cyl(0.04, 0.9, (hx - 4.4 + k * 0.98, hy - 3.7, 3.95), IRON, verts=5)
    box((9.4, 0.06, 0.08), (hx, hy - 3.75, 4.4), IRON, bevel=0)
    for k in range(3):  # bậc thềm
        box((5, 0.45, 0.2), (hx, hy - 2.7 - k * 0.45, 0.5 - k * 0.2), (0.55, 0.53, 0.5), bevel=0)
    box((2.4, 0.1, 2.6), (hx, hy - 2.52, 1.9), (0.3, 0.35, 0.4), bevel=0.02)  # cửa sắt
    for xx in (-3.0, 3.0):
        box((1.3, 0.1, 1.3), (hx + xx, hy - 2.52, 2.0), WIN_D, bevel=0)
        box((1.3, 0.1, 1.3), (hx + xx, hy - 2.52, 5.0), WIN_D, bevel=0)
    box((60, 0.35, 1.8), (o[0], o[1] + 15.5, 0.9), (0.5, 0.34, 0.26), bevel=0)  # tường rào sau
    r = random.Random(27)
    for k in range(6):
        house(o, -30 + k * 11 + r.uniform(-2, 2), 24 + r.uniform(0, 4), w=7, d=5, h=5 + r.uniform(0, 3), lit=True, seed=900 + k)
    for xx, yy in ((5.5, 9.5), (8.5, 11), (11.5, 8.5), (3.2, 12.5)):
        chuoi(o, xx, yy, h=3.0 + r.uniform(0, 0.8), seed=int(xx * 10))
    for xx in (14.5, -14.0, -17.0):
        tre(o, xx, 10 + r.uniform(0, 3), seed=1300 + int(xx * 3))
    for k in range(4):  # luống rau
        box((5.5, 0.7, 0.18), (o[0] + 8.5, o[1] + 4.6 + k * 1.1, 0.09), (0.2, 0.32, 0.15), bevel=0.05)
    pole(o, -12.0, 13.5, 8.5, wires_to=12.0)
    col = cur_coll()
    var = {nm: Group('vh_' + nm, col) for nm in ('phuy', 'tape', 'marks', 'bike', 'lamps', 'lit')}
    px, py = o[0] + 4.6, o[1] + 3.2
    with var['phuy']:
        phuy(o, 4.6, 3.2)
        box((1.6, 1.6, 0.02), (px, py, 0.02), (0.06, 0.06, 0.06), bevel=0)  # vệt cháy dưới thùng
    with var['tape']:
        tape(o, 2.4, 7.2, 1.6, 1.1)
        tape(o, 2.4, 7.2, 5.4, 1.1)
    with var['marks']:
        for xx, yy in ((3.6, 2.6), (5.6, 2.4), (1.2, 3.0)):
            marker(o, xx, yy)
    with var['bike']:
        moto(o, -2.0, 2.4, 0.1, face=1, col=(0.12, 0.3, 0.6))
    lamp_pts = [(o[0] + 1.0, o[1] + 1.8, 2.6), (o[0] + 8.0, o[1] + 2.2, 2.6)]
    with var['lamps']:
        for lx, ly, lz in lamp_pts:
            for a in range(3):
                cyl(0.03, 2.6, (lx + 0.3 * math.cos(a * 2.1), ly + 0.3 * math.sin(a * 2.1), 1.25), IRON, rot=(0.12 * math.sin(a * 2.1), -0.12 * math.cos(a * 2.1), 0), verts=5)
            box((0.6, 0.3, 0.4), (lx, ly, lz), (0.1, 0.1, 0.1), bevel=0.04)
            box((0.5, 0.05, 0.3), (lx, ly + 0.17, lz), LAMP, bevel=0)
    with var['lit']:
        box((2.4, 0.08, 2.6), (hx, hy - 2.48, 1.9), WIN_LIT, bevel=0)
        box((1.3, 0.08, 1.3), (hx - 3.0, hy - 2.48, 5.0), WIN_LIT, bevel=0)
        sphere(0.15, (hx, hy - 3.2, 3.0), LAMP)

    def dyn(opts, lt, dur):
        tod = opts.get('tod', 'chieu')
        night = tod == 'dem'
        var['phuy'].show(opts.get('phuy', True) is not False)
        var['tape'].show(bool(opts.get('tape'))); var['marks'].show(bool(opts.get('marks')))
        var['bike'].show(bool(opts.get('bike'))); var['lamps'].show(bool(opts.get('lamps')) and night)
        var['lit'].show(night or tod == 'dusk')
        hot = [(px, py, 1.5)] if opts.get('smoke') else []
        bg = {'dem': (0.02, 0.03, 0.05), 'sang': (0.46, 0.5, 0.56), 'dusk': (0.26, 0.24, 0.3), 'chieu': (0.48, 0.44, 0.4)}.get(tod, (0.5, 0.52, 0.55))
        if night:
            lp = lamp_pts[1] if opts.get('lamps') else (hx, hy - 3.2, 3.0)
            return dict(kind='lamp', bg=bg, light=lp, dark=True, hot=hot)
        if tod == 'dusk':
            return dict(kind='sun', bg=bg, light=(o[0] - 40, o[1] + 30, 6), dark=True, hot=hot)
        return dict(kind='sun', bg=bg, light=(o[0] + 30, o[1] - 10, 22) if tod == 'sang' else (o[0] + 40, o[1] + 25, 12), dark=False, hot=hot)
    return dict(stage_y=0.6, floor_z=0.0, cam=(o[0], o[1] - 8.0, 2.3), look=(o[0], o[1] + 4.0, 1.8), dyn=dyn)


def shophouse(p, x, y, w=4.2, h=10.0, wall=(0.6, 0.55, 0.45), seed=0, lit=True):
    r = random.Random(seed)
    box((w - 0.08, 6, h), (p[0] + x, p[1] + y + 3, h / 2), wall, bevel=0.02)
    box((w - 0.6, 0.1, 2.8), (p[0] + x, p[1] + y - 0.02, 1.4), (0.18, 0.2, 0.22), bevel=0)  # cửa cuốn / lòng nhà
    for fl in range(1, int(h // 3.3)):
        on = lit and r.random() < 0.55
        box((w * 0.55, 0.08, 1.3), (p[0] + x, p[1] + y - 0.02, fl * 3.3 + 1.6), WIN_LIT if on else WIN_D, bevel=0)
        box((w - 0.3, 0.9, 0.12), (p[0] + x, p[1] + y - 0.45, fl * 3.3 + 0.6), (0.42, 0.42, 0.42), bevel=0)


def pho_ad3(o, coll):
    """phố thị trấn ngoại thành Hải Phòng: dãy nhà ống 3–4 tầng, mái hiên, biển hiệu, vỉa hè, dây điện, cột điện; một cửa hàng điện thoại
    sáng đèn (tủ kính, quầy), camera trên tường. opts: tod chieu|dem|sang, shop (cửa hàng sáng, có quầy), taxi (taxi trắng đỗ bên vỉa hè)."""
    box((90, 40, 0.2), (o[0], o[1] + 16, -0.1), (0.36, 0.36, 0.37), bevel=0)  # vỉa hè
    box((90, 6, 0.2), (o[0], o[1] - 3.6, -0.14), ASPH, bevel=0)  # mặt đường trước
    r = random.Random(41)
    cols = ((0.66, 0.6, 0.46), (0.58, 0.62, 0.6), (0.7, 0.56, 0.5), (0.55, 0.55, 0.6), (0.68, 0.64, 0.52))
    for k in range(-6, 7):
        if k == 0:
            continue
        shophouse(o, k * 4.3, 6.0, h=9 + r.uniform(0, 4), wall=cols[(k + 6) % 5], seed=700 + k)
    # cửa hàng điện thoại ở giữa
    sx, sy = o[0], o[1] + 6.0
    box((4.2, 6, 10), (sx, sy + 3, 5), (0.5, 0.55, 0.62), bevel=0.02)
    pth = sign('ad_dienthoai', 'ĐIỆN THOẠI', size=(900, 220), bg=(20, 60, 120), fs=120)
    img_plane(pth, 3.9, 0.95, (sx, sy - 0.1, 3.4), rot=(math.pi / 2, 0, 0))
    box((0.4, 0.3, 0.3), (sx + 1.7, sy - 0.2, 2.9), (0.85, 0.85, 0.85), bevel=0.04)  # camera
    box((0.2, 0.32, 0.18), (sx + 1.7, sy - 0.42, 2.85), (0.1, 0.1, 0.1), bevel=0.02)
    for k in range(-6, 7):
        cyl(0.03, 1.2, (o[0] + k * 4.3, o[1] + 5.0, 2.6), IRON, rot=(0.6, 0, 0), verts=4)
        box((4.2, 1.6, 0.06), (o[0] + k * 4.3, o[1] + 5.0, 3.0), ((0.5, 0.18, 0.15), (0.2, 0.35, 0.5), (0.45, 0.45, 0.4))[k % 3], bevel=0, rot=(0.25, 0, 0))
    for k in (-3, 0, 3):
        pole(o, k * 9.0 + 4.5, 2.6, 8.5, wires_to=k * 9.0 + 13.5)
    col = cur_coll()
    var = {nm: Group('pa_' + nm, col) for nm in ('shop', 'dark', 'taxi', 'lit')}
    with var['shop']:
        box((3.6, 0.08, 2.6), (sx, sy - 0.04, 1.3), (0.95, 0.92, 0.82), bevel=0)  # tủ kính sáng
        box((3.0, 0.9, 1.0), (sx, sy + 0.8, 0.5), (0.3, 0.3, 0.34), bevel=0.03)  # quầy
        for k in range(6):
            box((0.25, 0.04, 0.45), (sx - 1.3 + k * 0.5, sy - 0.1, 1.7), (0.08, 0.08, 0.1), bevel=0.02)
    with var['dark']:
        box((3.6, 0.08, 2.6), (sx, sy - 0.04, 1.3), (0.2, 0.22, 0.24), bevel=0)
    with var['taxi']:
        suv(o, -6.5, 3.4, 0, face=1, state='ok', body=(0.86, 0.87, 0.85))
        box((0.9, 0.4, 0.3), (o[0] - 6.5, o[1] + 3.4, 2.75), (0.95, 0.8, 0.2), bevel=0.05)  # mào taxi
    with var['lit']:
        for k in range(-6, 7, 2):
            sphere(0.14, (o[0] + k * 4.3, o[1] + 5.3, 2.7), LAMP)

    def dyn(opts, lt, dur):
        tod = opts.get('tod', 'chieu')
        night = tod == 'dem'
        sh = bool(opts.get('shop', True))
        var['shop'].show(sh); var['dark'].show(not sh); var['taxi'].show(bool(opts.get('taxi'))); var['lit'].show(night)
        bg = {'dem': (0.02, 0.03, 0.05), 'sang': (0.46, 0.5, 0.56)}.get(tod, (0.5, 0.46, 0.42))
        if night:
            return dict(kind='lamp', bg=bg, light=(sx, sy - 1.2, 2.6), dark=True, hot=[])
        return dict(kind='sun', bg=bg, light=(o[0] + 40, o[1] - 20, 14), dark=False, hot=[])
    return dict(stage_y=1.2, floor_z=0.0, cam=(o[0], o[1] - 7.6, 2.3), look=(o[0], o[1] + 4.5, 2.0), dyn=dyn)


def bus(p, x, y, face=1, parent=None):
    """xe khách giường nằm: thân dài trắng xám sọc xanh, dải kính tối, đèn trong xe vàng mờ. Trả empty gốc."""
    g = empty((p[0] + x, p[1] + y, 0))
    gx, gy = p[0] + x, p[1] + y
    box((12, 2.6, 3.0), (gx, gy, 1.9), (0.82, 0.83, 0.82), g, bevel=0.2)
    box((12.04, 2.64, 0.35), (gx, gy, 1.2), (0.15, 0.3, 0.55), g, bevel=0.05)
    box((11.2, 2.66, 0.75), (gx - face * 0.3, gy, 2.55), (0.06, 0.07, 0.09), g, bevel=0.05)
    for k in range(7):
        box((1.2, 2.67, 0.5), (gx - 5.0 + k * 1.55, gy, 2.55), (0.55, 0.45, 0.25), g, bevel=0)
    box((0.1, 2.3, 1.6), (gx + face * 6.0, gy, 2.4), (0.08, 0.09, 0.11), g, bevel=0)  # kính lái
    for sx in (-4.0, -2.6, 4.0):
        for sy in (-1.3, 1.3):
            cyl(0.55, 0.3, (gx + sx, gy + sy, 0.55), (0.04, 0.04, 0.045), rot=(math.pi / 2, 0, 0), parent=g, verts=16)
    for sy in (-0.9, 0.9):
        box((0.1, 0.4, 0.25), (gx + face * 6.02, gy + sy, 1.0), (1.0, 0.95, 0.8), g, bevel=0.02)
    return g


def ql10_3(o, coll):
    """quốc lộ ban chiều/đêm. opts: mode dong (đồng bằng Bắc Bộ: ruộng, cột điện, nhà ống ven đường, hàng cây) | nui (đèo núi Tây Bắc:
    núi tối, rừng, ngã ba có quán và biển chỉ đường); tod chieu|dusk|dem|sang; bus chay|dung|None; police (xe công an, đèn xanh đỏ)."""
    box((140, 4.5, 0.2), (o[0], o[1] - 1.5, -0.1), (0.3, 0.26, 0.2), bevel=0)
    box((140, 8.6, 0.2), (o[0], o[1] + 4.8, -0.08), ASPH, bevel=0)
    for k in range(-20, 21):
        box((2.2, 0.18, 0.02), (o[0] + k * 4.0, o[1] + 4.8, 0.03), (0.75, 0.74, 0.66), bevel=0)
    for yy in (0.65, 8.95):
        box((140, 0.14, 0.02), (o[0], o[1] + yy, 0.03), (0.8, 0.8, 0.75), bevel=0)
    box((140, 3.0, 0.2), (o[0], o[1] + 10.6, -0.12), (0.26, 0.22, 0.16), bevel=0)
    col = cur_coll()
    var = {nm: Group('q10_' + nm, col) for nm in ('dong', 'nui', 'chay', 'dung', 'police', 'pr', 'pb')}
    r = random.Random(10)
    with var['dong']:
        box((160, 40, 0.2), (o[0], o[1] + 32, -0.3), (0.16, 0.22, 0.12), bevel=0)
        for k in range(-5, 6):
            pole(o, k * 12.0, 11.4, 9.0, wires_to=k * 12.0 + 12)
        for k in range(9):
            house(o, -44 + k * 11 + r.uniform(-2, 2), 15 + r.uniform(0, 3), w=4.5, d=6, h=7 + r.uniform(0, 4), lit=True, seed=500 + k)
        for k in range(10):
            cay_rung(o, -46 + k * 10 + r.uniform(-2, 2), 24 + r.uniform(0, 6), h=7 + r.uniform(0, 3), seed=600 + k)
    with var['nui']:
        box((160, 40, 0.2), (o[0], o[1] + 32, -0.3), (0.1, 0.14, 0.1), bevel=0)
        for k, (xx, yy, sx, sz) in enumerate(((-40, 60, 26, 28), (-12, 70, 22, 36), (16, 62, 28, 30), (42, 72, 22, 26))):
            sphere(1.0, (o[0] + xx, o[1] + yy, 0), (0.12, 0.16, 0.14), scale=(sx, 10, sz))
        for k in range(16):
            cay_rung(o, -40 + k * 5.2 + r.uniform(-1.5, 1.5), 15 + r.uniform(0, 10), h=8 + r.uniform(0, 4), seed=650 + k)
        box((6, 4, 3.2), (o[0] - 11, o[1] + 14, 1.6), (0.45, 0.42, 0.36), bevel=0.03)  # quán ngã ba
        box((7, 4.6, 0.2), (o[0] - 11, o[1] + 13.6, 3.4), (0.3, 0.3, 0.32), bevel=0, rot=(0.12, 0, 0))
        box((2.4, 0.1, 1.6), (o[0] - 11, o[1] + 11.95, 1.2), WIN_LIT, bevel=0)
        box((10, 3.6, 0.2), (o[0] + 6, o[1] + 15.0, -0.07), ASPH, bevel=0, rot=(0, 0, 0.35))  # nhánh rẽ ngã ba
        pth = sign('q10_conoi', 'NGÃ BA CÒ NÒI', size=(900, 220), bg=(20, 70, 120), fs=100)
        cyl(0.07, 3.2, (o[0] + 9.5, o[1] + 11.0, 1.6), (0.6, 0.6, 0.6), verts=6)
        img_plane(pth, 2.6, 0.64, (o[0] + 9.5, o[1] + 10.9, 3.0), rot=(math.pi / 2, 0, 0))
    lamp_pt = streetlight(o, -6.0, 10.2, 8.5, face=1)
    with var['chay']:
        bus_run = bus(o, 0, 5.8, face=-1)
    with var['dung']:
        bus(o, 2.0, 3.2, face=1)
    with var['police']:
        suv(o, -7.5, 3.0, 0, face=1, state='ok', body=(0.82, 0.84, 0.88))
        box((6.62, 2.62, 0.25), (o[0] - 7.5, o[1] + 3.0, 1.3), (0.15, 0.3, 0.6), bevel=0.02)
    with var['pr']:
        sphere(0.22, (o[0] - 7.8, o[1] + 3.0, 2.95), (1.0, 0.15, 0.1))
    with var['pb']:
        sphere(0.22, (o[0] - 7.2, o[1] + 3.0, 2.95), (0.2, 0.45, 1.0))

    def dyn(opts, lt, dur):
        mode = opts.get('mode', 'dong')
        var['dong'].show(mode != 'nui'); var['nui'].show(mode == 'nui')
        b = opts.get('bus')
        var['chay'].show(b == 'chay'); var['dung'].show(b == 'dung')
        pol = bool(opts.get('police'))
        var['police'].show(pol)
        ph = int(lt * 3) % 2
        var['pr'].show(pol and ph == 0); var['pb'].show(pol and ph == 1)
        if b == 'chay':
            k = min(1.0, lt / max(1.0, dur))
            bus_run.location.x = o[0] + 18 - 36 * k
        tod = opts.get('tod', 'dem')
        night = tod == 'dem'
        bg = {'dem': (0.02, 0.03, 0.055), 'dusk': (0.24, 0.22, 0.28), 'sang': (0.5, 0.55, 0.6)}.get(tod, (0.5, 0.47, 0.44))
        if night:
            return dict(kind='lamp', bg=bg, light=lamp_pt, dark=True, hot=[])
        return dict(kind='sun', bg=bg, light=(o[0] - 40, o[1] + 30, 8) if tod == 'dusk' else (o[0] + 40, o[1] + 20, 14), dark=tod == 'dusk', hot=[])
    return dict(stage_y=-0.6, floor_z=0.0, cam=(o[0], o[1] - 8.6, 2.2), look=(o[0], o[1] + 2.0, 1.5), dyn=dyn)


BUILDERS.update(vuon_hp3=vuon_hp3, pho_ad3=pho_ad3, ql10_3=ql10_3)


# ================================================================== 28/12: vụ đốt lán đêm giao thừa (Kim Lũ, Sóc Sơn, Hà Nội)
def xe_dap(p, x, y, face=1):
    """xe đạp cũ dựng bên bờ ruộng (không người)."""
    objs = []
    for dx in (-0.55, 0.55):
        objs.append(cyl(0.36, 0.05, (p[0] + x + dx, p[1] + y, 0.36), (0.06, 0.06, 0.07), rot=(math.pi / 2, 0, 0), verts=20))
    objs.append(box((1.1, 0.05, 0.05), (p[0] + x, p[1] + y, 0.62), (0.3, 0.12, 0.1), bevel=0, rot=(0, -0.25, 0)))
    objs.append(box((0.05, 0.05, 0.5), (p[0] + x - 0.2, p[1] + y, 0.6), (0.3, 0.12, 0.1), bevel=0))
    objs.append(box((0.5, 0.05, 0.05), (p[0] + x + 0.5 * face, p[1] + y, 0.95), IRON, bevel=0))
    join(objs)


def lan_kl3(o, coll):
    """cánh đồng làng Bắc Bộ đêm giao thừa: bờ ruộng đất, ruộng lúa đông sẫm, chiếc lán chăn nuôi tranh tre nứa lá (cột tre, mái rạ dốc,
    vách nứa đan, quây lưới gà phía sau), cái ao bên trái, lũy tre và mái nhà làng có đèn phía sau, cột điện.
    opts: tod dem|dusk|sang|chieu; lan 'den' (lán nguyên, đèn trong lán sáng) | 'chay' (lán đang cháy – khối màu lửa + điểm nóng cho máy ghép
    vẽ quầng/khói; KHÔNG có gì bên trong) | 'tro' (khung cột cháy đen, nền tro) | None; ao 'day' | 'can' (tát cạn: bùn, vũng nước, bờ lộ);
    fw (pháo hoa giao thừa trên trời làng, nổ lần lượt theo giờ cảnh); tape; marks; lamps (đèn khám nghiệm); bike (xe đạp ở bờ ruộng)."""
    box((120, 80, 0.2), (o[0], o[1] + 25, -0.1), (0.22, 0.24, 0.17), bevel=0)        # ruộng
    r = random.Random(281)
    for k in range(26):                                                               # luống ruộng
        box((60, 0.08, 0.05), (o[0], o[1] + 3 + k * 1.6, 0.02), (0.28, 0.3, 0.2), bevel=0)
    box((60, 1.6, 0.25), (o[0], o[1] + 0.3, 0.08), (0.3, 0.25, 0.18), bevel=0.05)    # bờ ruộng (đường sàn)
    lx, ly = o[0] + 2.4, o[1] + 6.0
    col = cur_coll()
    var = {nm: Group('lk_' + nm, col) for nm in ('den', 'chay', 'tro', 'nguyen', 'day', 'can', 'tape', 'marks', 'lamps', 'bike', 'lit')}
    fw = [[Group(f'lk_fw{i}_{j}', col) for j in range(3)] for i in range(4)]
    # lán nguyên (dùng cho den + chay)
    with var['nguyen']:
        for dx in (-2.2, 2.2):
            for dy in (-1.6, 1.6):
                cyl(0.09, 2.6, (lx + dx, ly + dy, 1.3), (0.5, 0.46, 0.3), verts=8)
        box((4.6, 0.08, 1.7), (lx, ly + 1.6, 0.85), (0.5, 0.44, 0.3), bevel=0)      # vách nứa sau
        box((0.08, 3.2, 1.7), (lx - 2.2, ly, 0.85), (0.46, 0.4, 0.27), bevel=0)
        box((0.08, 3.2, 1.7), (lx + 2.2, ly, 0.85), (0.46, 0.4, 0.27), bevel=0)
        for k in range(9):
            box((0.03, 0.1, 1.7), (lx - 2.0 + k * 0.5, ly + 1.55, 0.85), (0.38, 0.33, 0.22), bevel=0)
        box((1.6, 0.08, 1.1), (lx - 1.3, ly - 1.6, 0.55), (0.46, 0.4, 0.27), bevel=0)  # vách trước thấp, cửa mở
        box((5.4, 2.2, 0.16), (lx, ly - 0.95, 3.05), (0.5, 0.42, 0.24), bevel=0, rot=(0.55, 0, 0))   # mái rạ
        box((5.4, 2.2, 0.16), (lx, ly + 0.95, 3.05), (0.44, 0.36, 0.2), bevel=0, rot=(-0.55, 0, 0))
        cyl(0.07, 5.6, (lx, ly, 3.6), (0.5, 0.46, 0.3), rot=(0, math.pi / 2, 0), verts=8)
        for k in range(8):                                                           # quây lưới gà sau lán
            cyl(0.04, 1.1, (lx - 2.8 + k * 0.8, ly + 3.0, 0.55), (0.45, 0.42, 0.3), verts=5)
        box((5.6, 0.02, 0.9), (lx, ly + 3.0, 0.6), (0.3, 0.3, 0.28), bevel=0)
    with var['den']:
        sphere(0.14, (lx, ly, 2.4), LAMP)
        box((3.6, 0.05, 1.3), (lx + 0.4, ly + 1.52, 0.9), (0.62, 0.5, 0.3), bevel=0)   # vách sáng hắt
    with var['chay']:
        for k in range(14):                                                          # lưỡi lửa dựng đứng trên mái và vách
            fx = lx - 2.3 + k * 0.36 + r.uniform(-0.15, 0.15)
            hgt = 0.9 + r.uniform(0, 1.3)
            c = (1.0, 0.35 + r.uniform(0, 0.15), 0.06) if k % 3 else (1.0, 0.7 + r.uniform(0, 0.2), 0.2)
            sphere(0.28 + r.uniform(0, 0.12), (fx, ly + r.uniform(-1.2, 0.6), 2.6 + r.uniform(0, 0.8) + hgt * 0.5), c, scale=(1, 1, 1.8 + hgt))
        for k in range(6):
            sphere(0.2, (lx - 1.6 + k * 0.65, ly - 1.4, 1.1 + r.uniform(0, 0.5)), (1.0, 0.82, 0.35), scale=(1, 1, 2.4))
    with var['tro']:
        box((5.4, 4.0, 0.03), (lx, ly, 0.02), (0.05, 0.05, 0.05), bevel=0)
        for dx, dy, a in ((-2.2, -1.6, 0.15), (2.2, -1.6, -0.25), (-2.2, 1.6, 0.0), (2.2, 1.6, 0.3)):
            cyl(0.08, 1.4 + r.uniform(0, 0.8), (lx + dx, ly + dy, 0.8), (0.06, 0.05, 0.05), rot=(0, a, 0), verts=6)
        for k in range(6):
            box((r.uniform(0.6, 1.6), 0.08, 0.08), (lx + r.uniform(-2, 2), ly + r.uniform(-1.4, 1.4), 0.06), (0.08, 0.07, 0.06), bevel=0, rot=(0, 0, r.uniform(0, 3)))
    ax, ay = o[0] - 2.9, o[1] + 3.6                                                    # cái ao
    box((5.2, 3.6, 0.14), (ax, ay, 0.03), (0.44, 0.37, 0.26), bevel=0.2)
    with var['day']:
        box((4.6, 3.0, 0.05), (ax, ay, 0.11), (0.12, 0.2, 0.26), bevel=0.2)
    with var['can']:
        box((4.6, 3.0, 0.05), (ax, ay, 0.06), (0.36, 0.25, 0.13), bevel=0.2)
        for k in range(5):
            box((r.uniform(0.6, 1.4), r.uniform(0.4, 0.9), 0.03), (ax + r.uniform(-1.8, 1.8), ay + r.uniform(-1.1, 1.1), 0.09), (0.34, 0.44, 0.5), bevel=0.1)
        cyl(0.1, 2.2, (ax - 3.4, ay - 1.2, 0.3), (0.12, 0.25, 0.4), rot=(0, 1.3, 0.4), verts=10)   # ống bơm nước
        box((0.7, 0.5, 0.5), (ax - 4.4, ay - 1.6, 0.25), (0.25, 0.3, 0.2), bevel=0.05)              # máy bơm
    for xx in (-18, -13, -1, 9, 15, 21):                                              # lũy tre làng
        tre(o, xx + r.uniform(-1, 1), 17 + r.uniform(0, 3), seed=2800 + xx, n=7)
    for k in range(7):
        house(o, -28 + k * 9 + r.uniform(-2, 2), 26 + r.uniform(0, 3), w=6, d=4, h=4 + r.uniform(0, 2.5), lit=True, seed=2810 + k)
    pole(o, -9.5, 9.0, 8.0, wires_to=9.0)
    with var['lit']:
        for k in range(7):
            sphere(0.25, (o[0] - 28 + k * 9.2, o[1] + 23.5, 2.2), WIN_LIT)
    with var['tape']:
        tape(o, -0.4, 5.2, 3.2, 1.0)
    with var['marks']:
        for xx, yy in ((1.0, 3.6), (3.6, 3.4), (-0.6, 4.4)):
            marker(o, xx, yy)
    lamp_pts = [(o[0] - 0.8, o[1] + 2.6, 2.5), (o[0] + 5.6, o[1] + 3.0, 2.5)]
    with var['lamps']:
        for qx, qy, qz in lamp_pts:
            for a in range(3):
                cyl(0.03, 2.5, (qx + 0.3 * math.cos(a * 2.1), qy + 0.3 * math.sin(a * 2.1), 1.2), IRON, rot=(0.12 * math.sin(a * 2.1), -0.12 * math.cos(a * 2.1), 0), verts=5)
            box((0.6, 0.3, 0.4), (qx, qy, qz), (0.1, 0.1, 0.1), bevel=0.04)
            box((0.5, 0.05, 0.3), (qx, qy + 0.17, qz), LAMP, bevel=0)
    with var['bike']:
        xe_dap(o, -3.2, 1.3)
    FWC = [(1.0, 0.3, 0.25), (1.0, 0.85, 0.3), (0.4, 0.8, 1.0), (1.0, 0.5, 0.9)]
    FWP = [(-11, 34, 12), (7, 36, 14), (-2, 35, 10.5), (14, 37, 12.5)]
    for i in range(4):
        cx, cy, cz = FWP[i]
        for j in range(3):
            with fw[i][j]:
                rad = (1.4, 3.0, 4.4)[j]
                n = 10 + j * 4
                for q in range(n):
                    a = q / n * 2 * math.pi
                    sphere(0.32 + 0.1 * (2 - j), (o[0] + cx + math.cos(a) * rad, o[1] + cy, cz + math.sin(a) * rad),
                           tuple(min(1.0, c * (1.0 - 0.18 * j)) for c in FWC[i]))

    def dyn(opts, lt, dur):
        tod = opts.get('tod', 'dem')
        night = tod in ('dem', 'dusk')
        lan = opts.get('lan', 'den')
        var['nguyen'].show(lan in ('den', 'chay')); var['den'].show(lan == 'den' and night)
        var['chay'].show(lan == 'chay'); var['tro'].show(lan == 'tro')
        can = opts.get('ao') == 'can'
        var['day'].show(not can); var['can'].show(can)
        var['tape'].show(bool(opts.get('tape'))); var['marks'].show(bool(opts.get('marks')))
        var['lamps'].show(bool(opts.get('lamps')) and night); var['bike'].show(bool(opts.get('bike')))
        var['lit'].show(night)
        on = bool(opts.get('fw')) and night
        for i in range(4):
            ph = (lt * 0.8 + i * 0.83) % 3.3
            for j in range(3):
                fw[i][j].show(on and j * 0.35 <= ph < (j + 1) * 0.35)
        hot = [(lx, ly, 2.2)] if lan == 'chay' else ([(lx, ly, 0.5)] if lan == 'tro' else [])
        bg = {'dem': (0.02, 0.025, 0.05), 'dusk': (0.2, 0.18, 0.26), 'sang': (0.46, 0.5, 0.56), 'chieu': (0.5, 0.45, 0.4)}.get(tod, (0.5, 0.52, 0.55))
        if night:
            if lan == 'chay':
                lp = (lx, ly, 2.4)
            elif opts.get('lamps'):
                lp = lamp_pts[1]
            elif lan == 'den':
                lp = (lx, ly, 2.4)
            else:
                lp = (o[0] - 9.5, o[1] + 9.0, 8.0)
            return dict(kind='lamp', bg=bg, light=lp, dark=True, hot=hot)
        return dict(kind='sun', bg=bg, light=(o[0] + 30, o[1] - 10, 22) if tod == 'sang' else (o[0] + 40, o[1] + 25, 12), dark=False, hot=hot)
    return dict(stage_y=0.6, floor_z=0.0, cam=(o[0], o[1] - 8.0, 2.3), look=(o[0], o[1] + 4.0, 1.8), dyn=dyn)


def lang_ss3(o, coll):
    """nhà dân trong thôn (dựng từ vuon_hp3, không thùng phuy) + camera an ninh gắn dưới ban công, opts cctv (khoanh vàng quanh camera)."""
    S = vuon_hp3(o, coll)
    hx, hy = o[0] - 3.5, o[1] + 10.5
    col = cur_coll()
    g = Group('ls_cctv', col)
    box((0.5, 0.35, 0.3), (hx + 3.9, hy - 2.75, 3.05), (0.88, 0.88, 0.86), bevel=0.04)
    cyl(0.1, 0.06, (hx + 3.9, hy - 2.95, 3.0), (0.05, 0.05, 0.08), rot=(math.pi / 2, 0, 0), verts=14)
    with g:
        for q in range(16):
            a = q / 16 * 2 * math.pi
            sphere(0.1, (hx + 3.9 + math.cos(a) * 0.65, hy - 3.0, 3.05 + math.sin(a) * 0.65), YEL)
    base = S['dyn']

    def dyn(opts, lt, dur):
        g.show(bool(opts.get('cctv')))
        return base(dict(opts, phuy=opts.get('phuy', False)), lt, dur)
    S['dyn'] = dyn
    return S


BUILDERS.update(lan_kl3=lan_kl3, lang_ss3=lang_ss3)


# ================================================================== 29/12: tập thử kiểu An Phá Án – vụ Quỳnh Thiện, Hoàng Mai (Nghệ An)
TILE = (0.82, 0.3, 0.18); TILE_D = (0.55, 0.2, 0.12); RED = (0.85, 0.08, 0.06); MAPG = (0.2, 0.22, 0.24); SEA = (0.05, 0.08, 0.12)


def roof2(p, x, y, w, d, z, col=TILE, s=0.5):
    """mái ngói hai mái dốc (dọc theo x), đỉnh ở giữa chiều sâu d."""
    a = math.atan2(s * d, d / 2)
    L = math.hypot(d / 2, s * d / 2) + 0.35
    for sy in (-1, 1):
        box((w + 0.8, L, 0.16), (p[0] + x, p[1] + y + sy * d / 4, z + s * d / 4), col, bevel=0.02, rot=(sy * a, 0, 0))
    box((w + 0.8, 0.25, 0.22), (p[0] + x, p[1] + y, z + s * d / 2 + 0.05), TILE_D, bevel=0.02)


def dashes(pts, z=0.06, step=0.62, L=0.36, Wd=0.13, col=RED, parent=None):
    """đường đỏ nét đứt theo danh sách điểm (x, y thế giới). Trả list đối tượng theo thứ tự (để hiện dần)."""
    out = []
    acc = 0.0
    for (x0, y0), (x1, y1) in zip(pts[:-1], pts[1:]):
        seg = math.hypot(x1 - x0, y1 - y0)
        if seg < 1e-6:
            continue
        ang = math.atan2(y1 - y0, x1 - x0)
        d = (step - acc) % step if out else 0.0
        while d < seg:
            f = (d + L / 2) / seg
            out.append(box((L, Wd, 0.05), (x0 + (x1 - x0) * min(1, f), y0 + (y1 - y0) * min(1, f), z), col, bevel=0, rot=(0, 0, ang)))
            d += step
        acc = (acc + seg) % step
    return out


def reveal(objs, k, head=None):
    n = len(objs)
    m = int(round(n * max(0.0, min(1.0, k))))
    for i, ob in enumerate(objs):
        ob.hide_render = i >= m
    if head is not None:
        head.hide_render = m == 0
        if m:
            last = objs[m - 1]
            head.location = last.location
            head.rotation_euler = last.rotation_euler


def nha_na3(o, coll):
    """nhà cấp 4 mái ngói đỏ ở phường ven biển Nghệ An: hiên cột, sân gạch, cổng sắt hai trụ, tường rào thấp, bể nước + vườn chuối phía sau.
    opts: tod sang|chieu|dusk|dem, tape (băng vàng ở cổng), gate (cổng mở)."""
    box((90, 60, 0.2), (o[0], o[1] + 20, -0.1), (0.3, 0.27, 0.2), bevel=0)
    box((14, 6.2, 0.1), (o[0], o[1] + 4.6, 0.05), (0.56, 0.36, 0.28), bevel=0)  # sân gạch
    for k in range(15):
        box((0.04, 6.2, 0.02), (o[0] - 7 + k, o[1] + 4.6, 0.11), (0.42, 0.26, 0.2), bevel=0)
    hx, hy = o[0] + 0.5, o[1] + 10.2
    box((11, 4.6, 3.6), (hx, hy, 1.8), (0.78, 0.74, 0.62), bevel=0.04)  # thân nhà
    box((11.4, 2.0, 0.25), (hx, hy - 3.2, 0.12), (0.5, 0.48, 0.45), bevel=0)  # nền hiên
    for xx in (-5.0, -1.7, 1.7, 5.0):
        cyl(0.16, 3.4, (hx + xx, hy - 3.9, 1.8), (0.82, 0.8, 0.72), verts=10)
    box((11.6, 2.4, 0.18), (hx, hy - 3.4, 3.55), (0.6, 0.25, 0.15), bevel=0, rot=(0.12, 0, 0))  # mái hiên
    roof2(o, 0.5, 10.2, 11, 4.6, 3.6)
    box((1.8, 0.1, 2.6), (hx - 1.6, hy - 2.32, 1.35), WOOD_D, bevel=0.02)  # cửa chính gỗ
    box((1.8, 0.1, 2.6), (hx + 0.3, hy - 2.32, 1.35), WOOD_D, bevel=0.02)
    for xx in (-4.2, 3.6):
        box((1.3, 0.1, 1.3), (hx + xx, hy - 2.32, 1.9), WIN_D, bevel=0)
        for q in range(4):
            box((0.05, 0.12, 1.3), (hx + xx - 0.5 + q * 0.33, hy - 2.38, 1.9), IRON, bevel=0)
    # tường rào + cổng
    for xx0, xx1 in ((-14, -4.2), (-1.0, 14)):
        box((xx1 - xx0, 0.3, 1.3), (o[0] + (xx0 + xx1) / 2, o[1] + 1.3, 0.65), (0.62, 0.6, 0.55), bevel=0)
    for xx in (-4.2, -1.0):
        box((0.6, 0.6, 2.2), (o[0] + xx, o[1] + 1.3, 1.1), (0.66, 0.63, 0.58), bevel=0.03)
    col = cur_coll()
    var = {nm: Group('na_' + nm, col) for nm in ('shut', 'open', 'tape', 'lit')}
    with var['shut']:
        box((2.6, 0.08, 1.8), (o[0] - 2.6, o[1] + 1.3, 0.95), (0.2, 0.3, 0.35), bevel=0)
        for q in range(9):
            box((0.05, 0.1, 1.8), (o[0] - 3.8 + q * 0.3, o[1] + 1.25, 0.95), IRON, bevel=0)
    with var['open']:
        box((1.3, 0.08, 1.8), (o[0] - 3.9, o[1] + 1.95, 0.95), (0.2, 0.3, 0.35), bevel=0, rot=(0, 0, 1.3))
    with var['tape']:
        tape(o, -4.6, -0.6, 0.6, 1.05)
    with var['lit']:
        sphere(0.16, (hx, hy - 3.9, 3.1), LAMP)
        box((1.8, 0.06, 2.6), (hx - 1.6, hy - 2.26, 1.35), WIN_LIT, bevel=0)
    # bể nước + vườn sau (thấy ở bên phải)
    box((2.2, 1.6, 1.3), (o[0] + 8.6, o[1] + 13.6, 0.65), (0.56, 0.58, 0.58), bevel=0.04)
    box((1.9, 1.3, 0.05), (o[0] + 8.6, o[1] + 13.6, 1.31), (0.12, 0.2, 0.25), bevel=0)
    r = random.Random(52)
    for xx, yy in ((10.5, 11.5), (12.0, 14.5), (7.5, 16.0), (-8.5, 13.5), (-10.5, 11.0)):
        chuoi(o, xx, yy, h=3.0 + r.uniform(0, 0.8), seed=int(abs(xx) * 10 + yy))
    for xx in (-15.0, 15.5, 4.0):
        tre(o, xx, 17 + r.uniform(0, 3), seed=1500 + int(abs(xx) * 3))
    for k in range(5):
        house(o, -30 + k * 14 + r.uniform(-2, 2), 26 + r.uniform(0, 4), w=7, d=5, h=4 + r.uniform(0, 2), lit=True, seed=1600 + k)
    pole(o, 11.0, 2.0, 8.5, wires_to=-11.0)

    def dyn(opts, lt, dur):
        tod = opts.get('tod', 'sang')
        night = tod == 'dem'
        g = bool(opts.get('gate'))
        var['shut'].show(not g); var['open'].show(g)
        var['tape'].show(bool(opts.get('tape'))); var['lit'].show(night or tod == 'dusk')
        bg = {'dem': (0.02, 0.03, 0.05), 'sang': (0.5, 0.54, 0.6), 'dusk': (0.27, 0.24, 0.3), 'chieu': (0.5, 0.46, 0.42)}.get(tod, (0.5, 0.52, 0.55))
        if night:
            return dict(kind='lamp', bg=bg, light=(hx, hy - 3.9, 3.1), dark=True, hot=[])
        if tod == 'dusk':
            return dict(kind='sun', bg=bg, light=(o[0] - 40, o[1] + 30, 6), dark=True, hot=[])
        return dict(kind='sun', bg=bg, light=(o[0] + 30, o[1] - 10, 22) if tod == 'sang' else (o[0] + 40, o[1] + 25, 12), dark=False, hot=[])
    return dict(stage_y=0.4, floor_z=0.0, cam=(o[0], o[1] - 8.0, 2.4), look=(o[0], o[1] + 4.5, 1.8), dyn=dyn)


def buong3(o, coll):
    """buồng ngủ nhà quê, ánh sáng một bóng đèn treo: giường gỗ trống (không người), két sắt sẫm có tay nắm cong gãy, tủ gỗ cao một cánh mở,
    bàn nhỏ, cửa sổ chấn song, khung cửa buồng bên trái. opts: tod den|sang, mess (đồ đạc vương vãi, ngăn kéo rơi), tape, marks."""
    box((22, 14, 0.2), (o[0], o[1] + 2, -0.1), (0.42, 0.4, 0.36), bevel=0)
    for k in range(-11, 12):
        box((0.03, 14, 0.01), (o[0] + k * 1.0, o[1] + 2, 0.01), (0.34, 0.32, 0.3), bevel=0)
    box((22, 0.3, 6.0), (o[0], o[1] + 6.2, 3.0), (0.6, 0.6, 0.52), bevel=0)
    box((0.3, 14, 6.0), (o[0] - 8.5, o[1] + 2, 3.0), (0.55, 0.55, 0.48), bevel=0)
    box((22, 14, 0.3), (o[0], o[1] + 2, 6.1), (0.4, 0.38, 0.34), bevel=0)
    box((0.35, 2.4, 4.4), (o[0] - 8.4, o[1] + 1.0, 2.2), (0.08, 0.08, 0.09), bevel=0)  # khung cửa buồng (tối)
    box((0.12, 1.2, 4.4), (o[0] - 8.0, o[1] - 0.6, 2.2), WOOD_D, bevel=0.02, rot=(0, 0, 0.8))  # cánh cửa hé
    wx = o[0] + 2.0
    box((2.6, 0.12, 2.0), (wx, o[1] + 6.02, 3.2), (0.1, 0.12, 0.16), bevel=0)  # cửa sổ
    for q in range(7):
        box((0.06, 0.14, 2.0), (wx - 1.1 + q * 0.37, o[1] + 5.95, 3.2), IRON, bevel=0)
    # giường gỗ trống
    bx, by = o[0] + 4.6, o[1] + 4.0
    box((3.4, 4.2, 0.6), (bx, by, 0.6), WOOD, bevel=0.04)
    box((3.2, 4.0, 0.2), (bx, by, 1.0), (0.62, 0.6, 0.55), bevel=0.05)
    box((3.4, 0.2, 1.4), (bx, by + 2.1, 1.0), WOOD_D, bevel=0.03)
    for sx in (-1, 1):
        for sy in (-1, 1):
            box((0.16, 0.16, 0.6), (bx + sx * 1.6, by + sy * 2.0, 0.3), WOOD_D, bevel=0)
    box((2.6, 1.6, 0.25), (bx + 0.2, by + 0.6, 1.2), (0.45, 0.5, 0.56), bevel=0.1, rot=(0, 0, 0.25))  # chăn xô lệch
    # két sắt
    kx, ky = o[0] - 1.2, o[1] + 5.1
    box((1.5, 1.3, 1.8), (kx, ky, 0.9), (0.22, 0.26, 0.24), bevel=0.06)
    box((1.3, 0.05, 1.6), (kx, ky - 0.66, 0.92), (0.18, 0.22, 0.2), bevel=0.02)
    cyl(0.16, 0.08, (kx + 0.3, ky - 0.72, 1.15), (0.55, 0.55, 0.52), rot=(math.pi / 2, 0, 0), verts=16)
    box((0.08, 0.06, 0.4), (kx + 0.3, ky - 0.78, 0.82), (0.55, 0.55, 0.52), bevel=0, rot=(0, 0.9, 0))  # tay nắm cong gãy
    # tủ gỗ cao
    tx, ty = o[0] - 5.0, o[1] + 4.9
    box((2.6, 1.5, 4.2), (tx, ty, 2.1), WOOD, bevel=0.04)
    box((1.25, 0.08, 3.9), (tx + 0.62, ty - 0.78, 2.1), WOOD_D, bevel=0.02)
    box((1.25, 0.08, 3.9), (tx - 1.85, ty - 1.25, 2.1), WOOD_D, bevel=0.02, rot=(0, 0, -0.9))  # cánh mở
    box((1.1, 0.04, 3.7), (tx - 0.6, ty - 0.76, 2.1), (0.08, 0.06, 0.05), bevel=0)  # lòng tủ tối
    desk(o, 1.8, 4.6, w=1.8, d=1.0, h=1.2)
    col = cur_coll()
    var = {nm: Group('bu_' + nm, col) for nm in ('mess', 'tape', 'marks', 'day')}
    r = random.Random(77)
    with var['mess']:
        for k in range(14):
            c = ((0.7, 0.68, 0.6), (0.45, 0.3, 0.32), (0.3, 0.35, 0.5), (0.85, 0.82, 0.74))[k % 4]
            box((r.uniform(0.4, 0.9), r.uniform(0.3, 0.7), 0.06), (o[0] + r.uniform(-6.5, 2.0), o[1] + r.uniform(1.6, 4.2), 0.05), c, bevel=0.02, rot=(0, 0, r.uniform(0, 3)))
        box((1.0, 0.8, 0.35), (tx + 1.2, ty - 2.0, 0.2), WOOD_D, bevel=0.03, rot=(0.2, 0.1, 0.5))  # ngăn kéo rơi
        box((0.9, 0.6, 0.5), (o[0] + 0.8, o[1] + 2.8, 0.25), (0.55, 0.42, 0.3), bevel=0.04, rot=(0, 0, 0.6))  # hộp giấy đổ
    with var['tape']:
        tape(o, -8.0, -6.0, 0.2, 1.1)
    with var['marks']:
        for xx, yy in ((-1.2, 3.9), (-4.3, 3.4), (2.6, 2.6)):
            marker(o, xx, yy)
    lamp = (o[0] + 0.5, o[1] + 3.0, 4.6)
    cyl(0.012, 1.4, (lamp[0], lamp[1], 5.3), IRON)
    cyl(0.2, 0.3, (lamp[0], lamp[1], 4.75), (0.3, 0.3, 0.28))
    sphere(0.14, lamp, LAMP)
    with var['day']:
        box((2.4, 0.08, 1.8), (wx, o[1] + 6.06, 3.2), (0.85, 0.86, 0.8), bevel=0)

    def dyn(opts, lt, dur):
        tod = opts.get('tod', 'den')
        var['mess'].show(bool(opts.get('mess'))); var['tape'].show(bool(opts.get('tape'))); var['marks'].show(bool(opts.get('marks')))
        var['day'].show(tod == 'sang')
        if tod == 'sang':
            return dict(kind='window', bg=(0.3, 0.32, 0.34), light=(wx, o[1] + 5.9, 3.2), dark=False, hot=[])
        return dict(kind='lamp', bg=(0.03, 0.03, 0.04), light=lamp, dark=True, hot=[])
    return dict(stage_y=1.2, floor_z=0.0, cam=(o[0], o[1] - 7.4, 2.4), look=(o[0], o[1] + 3.6, 1.8), dyn=dyn)


def sodo3(o, coll):
    """SƠ ĐỒ NHÀ CẮT LỚP 3D tối giản (mô hình xám trên nền phòng tối, người đứng phía trước chỉ vào): tường thấp, cổng – sân – cửa chính –
    gian ngoài – cửa giữa – hành lang – cửa buồng – buồng ngủ (giường, két, tủ) – cửa sau – bể nước – vườn. Đường đỏ nét đứt hiện dần.
    opts: path vao|ra|sau|none, doors (4 khung cửa đỏ nhấp nháy)."""
    box((40, 30, 0.2), (o[0], o[1] + 8, -0.1), (0.06, 0.065, 0.075), bevel=0)  # nền phòng tối
    box((13.4, 11.4, 0.3), (o[0], o[1] + 7.0, 0.15), (0.16, 0.17, 0.19), bevel=0.05)  # đế mô hình
    G1, G2, WL = (0.5, 0.52, 0.55), (0.38, 0.4, 0.43), (0.62, 0.64, 0.66)
    z0 = 0.3
    box((12.6, 2.6, 0.04), (o[0], o[1] + 2.8, z0 + 0.02), G2, bevel=0)  # sân
    box((10.6, 5.2, 0.04), (o[0] + 0.3, o[1] + 7.0, z0 + 0.02), G1, bevel=0)  # sàn nhà
    box((5.0, 2.0, 0.04), (o[0] - 2.0, o[1] + 10.9, z0 + 0.02), (0.22, 0.32, 0.24), bevel=0)  # vườn
    h = 1.0

    def wall(x0, y0, x1, y1, hh=h):
        L = math.hypot(x1 - x0, y1 - y0)
        box((L, 0.14, hh), (o[0] + (x0 + x1) / 2, o[1] + (y0 + y1) / 2, z0 + hh / 2), WL, bevel=0, rot=(0, 0, math.atan2(y1 - y0, x1 - x0)))
    # tường rào trước + cổng (khe ở x -3.2..-1.8)
    wall(-6.3, 1.5, -3.2, 1.5, 0.5); wall(-1.8, 1.5, 6.3, 1.5, 0.5)
    wall(-6.3, 1.5, -6.3, 4.4, 0.5); wall(6.3, 1.5, 6.3, 4.4, 0.5)
    # nhà: x -5..5.6, y 4.4..9.6
    wall(-5.0, 4.4, -2.9, 4.4); wall(-1.5, 4.4, 5.6, 4.4)          # mặt trước, cửa chính x -2.9..-1.5
    wall(-5.0, 4.4, -5.0, 9.6); wall(5.6, 4.4, 5.6, 9.6)
    wall(-5.0, 9.6, -2.8, 9.6); wall(-1.6, 9.6, 5.6, 9.6)          # mặt sau, cửa sau x -2.8..-1.6
    wall(0.6, 4.4, 0.6, 5.6); wall(0.6, 6.8, 0.6, 9.6)             # vách gian ngoài | trong, cửa giữa y 5.6..6.8
    wall(0.6, 7.2, 2.4, 7.2); wall(3.6, 7.2, 5.6, 7.2)             # vách buồng, cửa buồng x 2.4..3.6
    # đồ trong buồng (x 0.6..5.6, y 7.2..9.6)
    box((1.6, 1.4, 0.35), (o[0] + 4.6, o[1] + 8.6, z0 + 0.2), (0.45, 0.35, 0.25), bevel=0.02)  # giường
    box((0.5, 0.45, 0.6), (o[0] + 1.2, o[1] + 9.1, z0 + 0.3), (0.2, 0.24, 0.22), bevel=0.02)   # két
    box((0.9, 0.45, 1.1), (o[0] + 2.4, o[1] + 9.25, z0 + 0.55), (0.35, 0.25, 0.18), bevel=0.02)  # tủ
    box((1.8, 1.0, 0.5), (o[0] - 2.8, o[1] + 6.8, z0 + 0.25), (0.35, 0.27, 0.2), bevel=0.02)   # bàn ghế gian ngoài
    # bể nước sau nhà
    box((1.0, 0.8, 0.55), (o[0] - 3.6, o[1] + 10.6, z0 + 0.28), (0.55, 0.57, 0.58), bevel=0.03)
    box((0.8, 0.6, 0.02), (o[0] - 3.6, o[1] + 10.6, z0 + 0.56), (0.12, 0.2, 0.26), bevel=0)
    for k, (xx, yy) in enumerate(((-0.5, 11.2), (1.0, 10.8), (2.4, 11.3))):
        cyl(0.05, 0.9, (o[0] + xx, o[1] + yy, z0 + 0.45), (0.3, 0.25, 0.18), verts=6)
        sphere(0.35, (o[0] + xx, o[1] + yy, z0 + 1.0), (0.18, 0.3, 0.18), scale=(1, 1, 0.6))
    col = cur_coll()
    doors = [(-2.5, 1.5), (-2.2, 4.4), (0.6, 6.2), (3.0, 7.2)]
    gd = [Group(f'sd_door{i}', col) for i in range(4)]
    for i, (dx, dy) in enumerate(doors):
        with gd[i]:
            vert = i == 2
            for s in (-1, 1):
                if vert:
                    box((0.1, 0.1, 1.2), (o[0] + dx, o[1] + dy + s * 0.65, z0 + 0.6), RED, bevel=0)
                else:
                    box((0.1, 0.1, 1.2), (o[0] + dx + s * 0.65, o[1] + dy, z0 + 0.6), RED, bevel=0)
            if vert:
                box((0.1, 1.4, 0.1), (o[0] + dx, o[1] + dy, z0 + 1.2), RED, bevel=0)
            else:
                box((1.4, 0.1, 0.1), (o[0] + dx, o[1] + dy, z0 + 1.2), RED, bevel=0)
    P = lambda L: [(o[0] + x, o[1] + y) for x, y in L]
    routes = {}
    gr = {}
    for nm, pts in (('vao', [(-2.5, 0.2), (-2.5, 3.0), (-2.2, 4.4), (-2.0, 6.2), (0.6, 6.2), (3.0, 6.4), (3.0, 7.2), (3.0, 8.2), (2.0, 8.7)]),
                    ('ra', [(2.0, 8.7), (3.0, 8.0), (3.0, 6.4), (0.6, 6.2), (-2.0, 6.0), (-2.2, 4.4), (-2.5, 3.0), (-2.5, 0.2)]),
                    ('sau', [(2.0, 8.7), (3.0, 8.0), (3.0, 6.6), (-0.5, 6.4), (-2.2, 8.4), (-2.2, 9.6), (-2.6, 10.2), (-3.3, 10.5)])):
        gr[nm] = Group('sd_r_' + nm, col)
        with gr[nm]:
            routes[nm] = dashes(P(pts), z=z0 + 0.08)
            hd = cyl(0.22, 0.06, (0, 0, z0 + 0.09), RED, verts=3)
            routes[nm + '_h'] = hd
    lamp = (o[0], o[1] + 5.0, 9.0)
    cyl(0.012, 3.0, (o[0], o[1] + 6.0, 9.5), IRON)
    cyl(0.9, 0.5, (o[0], o[1] + 6.0, 8.0), (0.12, 0.12, 0.13))
    cyl(0.4, 0.08, (o[0], o[1] + 6.0, 7.74), LAMP)

    def dyn(opts, lt, dur):
        pth = opts.get('path', 'vao')
        for nm in gr:
            gr[nm].show(nm == pth)
        if pth in routes:
            reveal(routes[pth], lt / max(0.8, 0.75 * dur), routes[pth + '_h'])
        on = bool(opts.get('doors'))
        for i in range(4):
            gd[i].show(on and lt > 0.25 + i * 0.45 and (int(lt * 2.5) % 3 != 0 or lt > 0.25 + 4 * 0.45))
        return dict(kind='lamp', bg=(0.02, 0.022, 0.03), light=(o[0], o[1] + 6.0, 7.7), dark=True, hot=[])
    return dict(stage_y=2.3, floor_z=0.0, cam=(o[0], o[1] - 2.2, 12.0), look=(o[0], o[1] + 6.4, 1.6), dyn=dyn)


# đường viền gần đúng miền Bắc + Bắc Trung Bộ (kinh độ, vĩ độ) – dạng sa bàn, không phải bản đồ chính xác
VN_N = [(108.0, 21.55), (107.4, 21.3), (106.8, 20.85), (106.6, 20.35), (106.2, 19.95), (105.95, 19.6), (105.8, 19.25), (105.75, 18.85),
        (105.95, 18.4), (106.4, 17.9), (106.7, 17.4), (106.9, 17.0), (106.5, 17.0), (106.0, 17.5), (105.6, 18.1), (105.1, 18.7),
        (104.4, 19.3), (104.0, 19.6), (104.4, 20.2), (103.6, 20.7), (103.0, 21.0), (102.6, 21.5), (102.2, 22.4), (102.9, 22.6),
        (103.6, 22.75), (104.5, 22.8), (105.3, 23.3), (106.1, 22.95), (106.7, 22.85), (107.4, 21.95)]
PLACES = {'hm': (105.73, 19.25), 'bg': (106.19, 21.27), 'hn': (105.85, 21.03), 'th': (105.78, 19.8), 'nb': (105.97, 20.25), 'vinh': (105.68, 18.68)}


def bando3(o, coll):
    """BẢN ĐỒ 3D TỐI (sa bàn miền Bắc – Bắc Trung Bộ trên nền phòng tối): đất xám nổi, biển xanh đen, lưới mờ, hai cọc ghim Hoàng Mai /
    Bắc Giang có biển tên, đường đỏ nét đứt hiện dần theo quốc lộ. opts: route di (Hoàng Mai -> Bắc Giang) | ve (ngược lại) | nam (mũi tên
    từ Hoàng Mai về phía nam) | none (chỉ ghim)."""
    import bmesh
    box((40, 30, 0.2), (o[0], o[1] + 8, -0.1), (0.05, 0.055, 0.065), bevel=0)
    box((13.0, 12.6, 0.24), (o[0], o[1] + 7.0, 0.12), SEA, bevel=0.04)
    sx, sy = 1.62, 1.62
    lon0, lat0 = 105.2, 20.15

    def W(lon, lat):
        return (o[0] + (lon - lon0) * sx, o[1] + 7.0 + (lat - lat0) * sy)
    for k in range(-6, 7):
        box((0.02, 12.6, 0.01), (o[0] + k * 1.0, o[1] + 7.0, 0.245), (0.12, 0.16, 0.2), bevel=0)
    for k in range(-6, 7):
        box((13.0, 0.02, 0.01), (o[0], o[1] + 7.0 + k * 1.0, 0.245), (0.12, 0.16, 0.2), bevel=0)
    me = bpy.data.meshes.new('vn_n')
    bm = bmesh.new()
    vs = [bm.verts.new((*W(lon, lat), 0.25)) for lon, lat in VN_N]
    f = bm.faces.new(vs)
    r = bmesh.ops.extrude_face_region(bm, geom=[f])
    for v in [e for e in r['geom'] if isinstance(e, bmesh.types.BMVert)]:
        v.co.z += 0.22
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new('vn_n', me)
    cur_coll().objects.link(ob)
    ob.data.materials.append(mat(MAPG))
    ztop = 0.48
    # vài khối núi thấp phía tây bắc
    rr = random.Random(9)
    for k in range(14):
        lon, lat = rr.uniform(103.0, 105.0), rr.uniform(20.5, 22.4)
        x, y = W(lon, lat)
        sphere(0.5, (x, y, ztop), (0.17, 0.19, 0.2), scale=(1.2, 1.0, 0.35 + rr.uniform(0, 0.25)))
    pins = {}
    for key, nm in (('hm', 'HOÀNG MAI'), ('bg', 'BẮC GIANG')):
        x, y = W(*PLACES[key])
        cyl(0.05, 0.9, (x, y, ztop + 0.45), (0.8, 0.8, 0.78), verts=8)
        sphere(0.2, (x, y, ztop + 0.95), RED)
        cyl(0.32, 0.03, (x, y, ztop + 0.01), RED, verts=20)
        pins[key] = (x, y)
    road = [PLACES[k] for k in ('hm', 'th', 'nb', 'hn', 'bg')]
    col = cur_coll()
    gr = {nm: Group('bd_' + nm, col) for nm in ('di', 've', 'nam')}
    routes = {}
    with gr['di']:
        routes['di'] = dashes([W(*p) for p in road], z=ztop + 0.04, step=0.42, L=0.24, Wd=0.12)
        routes['di_h'] = cyl(0.2, 0.05, (0, 0, ztop + 0.05), RED, verts=3)
    with gr['ve']:
        routes['ve'] = dashes([W(*p) for p in road[::-1]], z=ztop + 0.04, step=0.42, L=0.24, Wd=0.12)
        routes['ve_h'] = cyl(0.2, 0.05, (0, 0, ztop + 0.05), RED, verts=3)
    with gr['nam']:
        pts = [W(*PLACES['hm']), W(*PLACES['vinh']), W(106.3, 17.9), W(106.75, 17.2)]
        routes['nam'] = dashes(pts, z=ztop + 0.04, step=0.42, L=0.24, Wd=0.12)
        routes['nam_h'] = cyl(0.2, 0.05, (0, 0, ztop + 0.05), RED, verts=3)
    cyl(0.012, 3.0, (o[0], o[1] + 6.0, 9.5), IRON)
    cyl(0.9, 0.5, (o[0], o[1] + 6.0, 8.0), (0.12, 0.12, 0.13))
    cyl(0.4, 0.08, (o[0], o[1] + 6.0, 7.74), LAMP)

    def dyn(opts, lt, dur):
        rt = opts.get('route', 'di')
        for nm in gr:
            gr[nm].show(nm == rt)
        if rt in routes:
            reveal(routes[rt], lt / max(0.8, 0.75 * dur), routes[rt + '_h'])
        return dict(kind='lamp', bg=(0.02, 0.022, 0.03), light=(o[0], o[1] + 6.0, 7.7), dark=True, hot=[])
    return dict(stage_y=2.3, floor_z=0.0, cam=(o[0], o[1] - 1.6, 12.6), look=(o[0], o[1] + 6.9, 1.6), dyn=dyn)


def tiem_toc3(o, coll):
    """phố thị xã (dựng từ pho_ad3) – cửa hàng giữa đổi thành tiệm làm tóc: biển 'LÀM TÓC', gương + ghế cắt tóc trong tủ kính."""
    S = pho_ad3(o, coll)
    sx, sy = o[0], o[1] + 6.0
    box((3.95, 0.12, 0.97), (sx, sy - 0.16, 3.4), (0.55, 0.12, 0.28), bevel=0.02)  # biển hiệu (chữ ở thẻ 2D)
    for k in range(5):
        cyl(0.11, 0.05, (sx - 1.2 + k * 0.6, sy - 0.25, 3.4), (0.95, 0.85, 0.7), rot=(math.pi / 2, 0, 0), verts=12)
    col = cur_coll()
    g = Group('tt_toc', col)
    with g:
        for k in (-1, 1):
            box((1.0, 0.06, 1.4), (sx + k * 0.9, sy + 1.4, 1.6), (0.8, 0.85, 0.88), bevel=0.02)  # gương
            box((0.8, 0.8, 0.12), (sx + k * 0.9, sy + 0.9, 0.75), (0.12, 0.12, 0.13), bevel=0.03)  # ghế
            box((0.8, 0.12, 0.8), (sx + k * 0.9, sy + 1.25, 1.15), (0.12, 0.12, 0.13), bevel=0.03)
            cyl(0.08, 0.7, (sx + k * 0.9, sy + 0.9, 0.35), (0.5, 0.5, 0.52), verts=8)
    base = S['dyn']

    def dyn(opts, lt, dur):
        g.show(bool(opts.get('shop', True)))
        return base(opts, lt, dur)
    S['dyn'] = dyn
    return S


BUILDERS.update(nha_na3=nha_na3, buong3=buong3, sodo3=sodo3, bando3=bando3, tiem_toc3=tiem_toc3)


# ================================================================== 30/12: vụ hồ điều hòa Văn Miếu, TP Bắc Ninh (kiểu An Phá Án)
WATER = (0.06, 0.1, 0.13); WATER_L = (0.12, 0.17, 0.2); STONE = (0.5, 0.5, 0.48)


def cone(r1, r2, d, loc, rgb, verts=6, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=r1, radius2=r2, depth=d, location=loc, rotation=rot)
    ob = bpy.context.object
    ob.data.materials.append(mat(rgb))
    return ob


def cay_tron(p, x, y, h=5.0, seed=0, col=(0.12, 0.2, 0.13)):
    r = random.Random(seed)
    objs = [cyl(0.16, h * 0.6, (p[0] + x, p[1] + y, h * 0.3), WOOD_D, verts=8)]
    for k in range(3):
        objs.append(sphere(1.1 + r.uniform(0, 0.5), (p[0] + x + r.uniform(-0.6, 0.6), p[1] + y + r.uniform(-0.4, 0.4), h * 0.62 + k * 0.6), col,
                           scale=(1.0, 1.0, 0.85)))
    join(objs)


def choi_lg(p, x, y, s=1.0, roof=TILE):
    """chòi lục giác: nền đá 6 cạnh, 6 cột, mái ngói 6 mái (nón cụt + chóp)."""
    cx, cy = p[0] + x, p[1] + y
    cyl(2.2 * s, 0.35, (cx, cy, 0.18), STONE, verts=6)
    for k in range(6):
        a = k * math.pi / 3 + math.pi / 6
        cyl(0.1 * s, 2.7 * s, (cx + 1.85 * s * math.cos(a), cy + 1.85 * s * math.sin(a), 0.35 + 1.35 * s), (0.55, 0.2, 0.14), verts=8)
    cone(2.9 * s, 1.2 * s, 0.7 * s, (cx, cy, 0.35 + 2.95 * s), roof, rot=(0, 0, math.pi / 6))
    cone(1.25 * s, 0.05, 0.95 * s, (cx, cy, 0.35 + 3.75 * s), roof, rot=(0, 0, math.pi / 6))
    box((1.6 * s, 0.4 * s, 0.4 * s), (cx - 0.7 * s, cy + 0.6 * s, 0.6), STONE, bevel=0.03)  # ghế đá trong chòi


def ho_dh3(o, coll):
    """HỒ ĐIỀU HÒA giữa thành phố: dải cỏ ven bờ (đường sàn nhân vật), lối đi bờ hồ lát gạch, chòi lục giác mái ngói đỏ bên phải,
    ghế đá, đèn công viên, cây tán tròn; mặt hồ rộng phía sau, bên kia hồ là đường cao tốc trên cao (dầm + trụ + đèn) và dãy nhà phố;
    biệt thự bỏ hoang hai tầng tối bên trái. opts: tod dem|dusk|sang|ngay, bike 'dung'|'none' (xe tay ga dựng sát hiên chòi),
    helmet (mũ bảo hiểm trên cỏ + khoanh), tape, marks, lamps (đèn khám nghiệm), villa (đèn pin le lói ở biệt thự hoang). Mưa vẽ ở máy ghép (opts rain)."""
    box((120, 80, 0.2), (o[0], o[1] + 30, -0.3), WATER, bevel=0)  # mặt hồ (thấp)
    box((60, 7.0, 0.3), (o[0], o[1] + 0.6, -0.1), GRASS_N, bevel=0)  # dải cỏ
    box((60, 1.8, 0.12), (o[0], o[1] + 4.6, 0.02), (0.4, 0.38, 0.36), bevel=0)  # lối đi lát gạch
    box((60, 0.25, 0.35), (o[0], o[1] + 5.6, 0.05), STONE, bevel=0)  # bờ kè
    r = random.Random(81)
    for k in range(10):  # vệt sáng trên mặt hồ
        box((r.uniform(3, 9), 0.12, 0.02), (o[0] + r.uniform(-25, 25), o[1] + r.uniform(9, 30), -0.19), WATER_L, bevel=0)
    choi_lg(o, 4.6, 7.2)
    box((3.0, 3.2, 0.28), (o[0] + 4.6, o[1] + 4.9, 0.14), STONE, bevel=0)  # bậc ra chòi
    for xx in (-4.5, -9.5, 13.0):  # ghế đá ven lối đi
        box((1.8, 0.5, 0.15), (o[0] + xx, o[1] + 3.6, 0.5), STONE, bevel=0.03)
        for sx in (-0.7, 0.7):
            box((0.25, 0.45, 0.45), (o[0] + xx + sx, o[1] + 3.6, 0.22), STONE, bevel=0)
    lamps = [(-6.5, 4.0), (11.5, 4.0), (-20, 4.0)]
    for xx, yy in lamps:
        cyl(0.07, 4.2, (o[0] + xx, o[1] + yy, 2.1), IRON, verts=8)
        sphere(0.26, (o[0] + xx, o[1] + yy, 4.3), (0.9, 0.86, 0.7))
    for k, (xx, yy) in enumerate(((-12, 6.5), (-7.5, 7.4), (10.5, 6.6), (17, 6.2), (-17, 6.0), (24, 6.5))):
        cay_tron(o, xx, yy, h=5.5 + r.uniform(0, 1.5), seed=900 + k)
    # bên kia hồ: cao tốc trên cao + nhà phố
    yy = o[1] + 34
    box((160, 3.2, 0.7), (o[0], yy, 6.5), (0.4, 0.41, 0.43), bevel=0)
    box((160, 0.3, 0.8), (o[0], yy - 1.5, 7.2), (0.5, 0.5, 0.5), bevel=0)
    for k in range(-8, 9):
        box((1.2, 1.6, 6.3), (o[0] + k * 10, yy, 3.0), (0.35, 0.36, 0.38), bevel=0)
    for k in range(-10, 11):
        house(o, k * 7 + r.uniform(-1, 1), 44 + r.uniform(0, 4), w=6, d=5, h=6 + r.uniform(0, 6), lit=True, seed=950 + k)
    # biệt thự bỏ hoang bên trái
    vx, vy = o[0] - 15.0, o[1] + 12.0
    box((8, 6, 3.4), (vx, vy, 1.7), (0.34, 0.35, 0.34), bevel=0.04)
    box((7, 5.4, 3.0), (vx + 0.4, vy, 4.9), (0.3, 0.31, 0.3), bevel=0.04)
    box((8.6, 6.6, 0.3), (vx, vy, 3.45), (0.26, 0.26, 0.26), bevel=0)
    for fl in (1.6, 4.9):
        for q in range(3):
            box((1.0, 0.08, 1.3), (vx - 2.4 + q * 2.4, vy - 3.04, fl), WIN_D, bevel=0)
    col = cur_coll()
    var = {nm: Group('hd_' + nm, col) for nm in ('bike', 'helmet', 'tape', 'marks', 'lamps', 'villa', 'lit')}
    with var['bike']:
        moto(o, 2.2, 4.3, 0.12, face=1, col=(0.12, 0.13, 0.16))
    with var['helmet']:
        sphere(0.3, (o[0] + 1.0, o[1] + 2.2, 0.12), (0.18, 0.22, 0.32), scale=(1.15, 1.0, 0.75))
    with var['tape']:
        tape(o, -1.5, 9.5, 2.0, 1.0)
    with var['marks']:
        for xx, yy2 in ((1.0, 1.6), (2.8, 3.3), (4.6, 5.6)):
            marker(o, xx, yy2)
    with var['lamps']:
        for xx in (-2.0, 8.0):
            cyl(0.04, 2.4, (o[0] + xx, o[1] + 1.2, 1.2), IRON, verts=6)
            box((0.7, 0.3, 0.5), (o[0] + xx, o[1] + 1.2, 2.5), (1.0, 0.97, 0.86), bevel=0.04)
    with var['villa']:
        sphere(0.12, (vx + 1.0, vy - 3.1, 1.5), (0.95, 0.85, 0.5))
    with var['lit']:
        for xx, yy2 in lamps:
            sphere(0.34, (o[0] + xx, o[1] + yy2, 4.3), LAMP)
        for k in range(-8, 9):
            sphere(0.22, (o[0] + k * 10 + 5, yy - 1.5, 7.9), LAMP)

    def dyn(opts, lt, dur):
        tod = opts.get('tod', 'dem')
        night = tod == 'dem'
        var['bike'].show(opts.get('bike', 'dung') == 'dung')
        var['helmet'].show(bool(opts.get('helmet'))); var['tape'].show(bool(opts.get('tape'))); var['marks'].show(bool(opts.get('marks')))
        var['lamps'].show(bool(opts.get('lamps'))); var['villa'].show(bool(opts.get('villa')) and night); var['lit'].show(night or tod == 'dusk')
        bg = {'dem': (0.02, 0.03, 0.05), 'dusk': (0.24, 0.22, 0.28), 'sang': (0.44, 0.48, 0.52), 'ngay': (0.52, 0.56, 0.6)}.get(tod, (0.4, 0.42, 0.45))
        if night:
            lp = (o[0] + 8.0, o[1] + 1.2, 2.5) if opts.get('lamps') else (o[0] - 6.5, o[1] + 4.0, 4.3)
            return dict(kind='lamp', bg=bg, light=lp, dark=True, hot=[])
        if tod == 'dusk':
            return dict(kind='sun', bg=bg, light=(o[0] - 40, o[1] + 35, 6), dark=True, hot=[])
        return dict(kind='sun', bg=bg, light=(o[0] + 30, o[1] - 10, 22), dark=tod == 'sang', hot=[])
    return dict(stage_y=0.6, floor_z=0.2, cam=(o[0], o[1] - 8.0, 2.4), look=(o[0], o[1] + 4.5, 1.9), dyn=dyn)


def sodo_ho3(o, coll):
    """SƠ ĐỒ KHU HỒ (mô hình xám trên nền phòng tối): mặt hồ xanh đen, lối đi vòng, chòi số 1 (đỏ), dải cỏ, đường cao tốc trên cao chạy
    ngang phía sau có cầu chui bên trái, đường phố bên trái, khối biệt thự bỏ hoang. Đường đỏ nét đứt hiện dần.
    opts: path chay (chòi -> dải cỏ) | ra (chòi -> cầu chui) | bt (chòi -> biệt thự hoang) | none."""
    box((40, 30, 0.2), (o[0], o[1] + 8, -0.1), (0.06, 0.065, 0.075), bevel=0)
    box((13.4, 11.4, 0.3), (o[0], o[1] + 7.0, 0.15), (0.16, 0.17, 0.19), bevel=0.05)
    z0 = 0.3
    G1, G2 = (0.42, 0.44, 0.47), (0.3, 0.32, 0.35)
    box((12.6, 10.6, 0.04), (o[0], o[1] + 7.0, z0 + 0.02), G2, bevel=0)
    box((7.6, 5.0, 0.06), (o[0] + 1.6, o[1] + 6.6, z0 + 0.04), (0.08, 0.13, 0.18), bevel=0.3)  # hồ
    for (x0, y0, x1, y1) in ((-2.4, 3.8, 5.6, 3.8), (-2.4, 9.4, 5.6, 9.4), (-2.6, 3.8, -2.6, 9.4), (5.8, 3.8, 5.8, 9.4)):
        L = math.hypot(x1 - x0, y1 - y0)
        box((L + 0.2, 0.3, 0.06), (o[0] + (x0 + x1) / 2, o[1] + (y0 + y1) / 2, z0 + 0.05), G1, bevel=0, rot=(0, 0, math.atan2(y1 - y0, x1 - x0)))
    box((2.2, 0.8, 0.05), (o[0] + 0.4, o[1] + 3.2, z0 + 0.05), (0.18, 0.3, 0.2), bevel=0)  # dải cỏ
    cyl(0.45, 0.25, (o[0] + 0.4, o[1] + 4.1, z0 + 0.15), (0.75, 0.2, 0.15), verts=6)  # chòi số 1
    cone(0.6, 0.05, 0.5, (o[0] + 0.4, o[1] + 4.1, z0 + 0.55), (0.75, 0.2, 0.15), rot=(0, 0, math.pi / 6))
    box((13.0, 0.7, 0.12), (o[0], o[1] + 11.2, z0 + 0.9), (0.55, 0.56, 0.58), bevel=0)  # cao tốc
    for k in range(-6, 7):
        if k in (-5, -4):
            continue
        box((0.2, 0.3, 0.9), (o[0] + k, o[1] + 11.2, z0 + 0.45), (0.4, 0.4, 0.42), bevel=0)
    box((0.9, 10.5, 0.04), (o[0] - 4.6, o[1] + 6.8, z0 + 0.05), (0.5, 0.5, 0.5), bevel=0)  # đường phố trái, chui dưới cao tốc
    box((1.6, 1.2, 0.8), (o[0] - 3.4, o[1] + 1.9, z0 + 0.4), (0.36, 0.37, 0.36), bevel=0.03)  # biệt thự hoang
    col = cur_coll()
    P = lambda L: [(o[0] + x, o[1] + y) for x, y in L]
    routes, gr = {}, {}
    for nm, pts in (('chay', [(0.4, 4.1), (0.6, 3.6), (0.9, 3.1)]),
                    ('ra', [(0.4, 4.1), (-1.2, 4.0), (-2.6, 5.0), (-4.6, 6.5), (-4.6, 9.5), (-4.6, 11.6)]),
                    ('bt', [(0.4, 4.1), (-0.8, 3.4), (-2.2, 2.4), (-3.0, 2.0)])):
        gr[nm] = Group('sh_r_' + nm, col)
        with gr[nm]:
            routes[nm] = dashes(P(pts), z=z0 + 0.12, step=0.42, L=0.24, Wd=0.12)
            routes[nm + '_h'] = cyl(0.2, 0.05, (0, 0, z0 + 0.13), RED, verts=3)
    sphere(0.18, (o[0] + 0.4, o[1] + 4.1, z0 + 1.2), RED)
    cyl(0.04, 0.9, (o[0] + 0.4, o[1] + 4.1, z0 + 0.75), (0.8, 0.8, 0.78), verts=8)
    cyl(0.012, 3.0, (o[0], o[1] + 6.0, 9.5), IRON)
    cyl(0.9, 0.5, (o[0], o[1] + 6.0, 8.0), (0.12, 0.12, 0.13))
    cyl(0.4, 0.08, (o[0], o[1] + 6.0, 7.74), LAMP)

    def dyn(opts, lt, dur):
        pth = opts.get('path', 'none')
        for nm in gr:
            gr[nm].show(nm == pth)
        if pth in routes:
            reveal(routes[pth], lt / max(0.8, 0.75 * dur), routes[pth + '_h'])
        return dict(kind='lamp', bg=(0.02, 0.022, 0.03), light=(o[0], o[1] + 6.0, 7.7), dark=True, hot=[])
    return dict(stage_y=2.3, floor_z=0.0, cam=(o[0], o[1] - 2.2, 12.0), look=(o[0], o[1] + 6.4, 1.6), dyn=dyn)


# sa bàn vùng Bắc Ninh – Bắc Giang (gần đúng, không phải bản đồ chính xác)
BN_PL = {'bn': (106.07, 21.18), 'cho': (105.95, 21.205), 'lg': (106.25, 21.37), 'td': (106.03, 21.12)}
BN_OUT = [(105.88, 21.03), (106.05, 21.0), (106.25, 21.02), (106.3, 21.1), (106.28, 21.2), (106.15, 21.25), (105.98, 21.26), (105.88, 21.2)]
BG_OUT = [(105.98, 21.26), (106.15, 21.25), (106.28, 21.2), (106.38, 21.3), (106.36, 21.48), (106.15, 21.5), (105.98, 21.42)]


def bando_bn3(o, coll):
    """BẢN ĐỒ 3D TỐI vùng Bắc Ninh – Bắc Giang: hai khối tỉnh xám nổi (Bắc Giang sẫm hơn), sông Cầu, sông Đuống xanh, lưới mờ, ghim
    TP Bắc Ninh / thị trấn Chờ / Lạng Giang / Tiên Du, đường đỏ nét đứt hiện dần. opts: route cho | bg | td | none. Chữ ở thẻ 2D."""
    import bmesh
    box((40, 30, 0.2), (o[0], o[1] + 8, -0.1), (0.05, 0.055, 0.065), bevel=0)
    box((13.0, 11.6, 0.24), (o[0], o[1] + 7.0, 0.12), (0.07, 0.08, 0.09), bevel=0.04)
    sx = sy = 22.0
    lon0, lat0 = 106.12, 21.24

    def Wp(lon, lat):
        return (o[0] + (lon - lon0) * sx, o[1] + 7.0 + (lat - lat0) * sy)
    for k in range(-6, 7):
        box((0.02, 11.6, 0.01), (o[0] + k * 1.0, o[1] + 7.0, 0.245), (0.12, 0.16, 0.2), bevel=0)
    for k in range(-5, 6):
        box((13.0, 0.02, 0.01), (o[0], o[1] + 7.0 + k * 1.0, 0.245), (0.12, 0.16, 0.2), bevel=0)

    def slab(nm, pts, colr, h):
        me = bpy.data.meshes.new(nm)
        bm = bmesh.new()
        vs = [bm.verts.new((*Wp(lon, lat), 0.25)) for lon, lat in pts]
        f = bm.faces.new(vs)
        rr = bmesh.ops.extrude_face_region(bm, geom=[f])
        for v in [e for e in rr['geom'] if isinstance(e, bmesh.types.BMVert)]:
            v.co.z += h
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bm.to_mesh(me); bm.free()
        ob = bpy.data.objects.new(nm, me)
        cur_coll().objects.link(ob)
        ob.data.materials.append(mat(colr))
    slab('bn_tinh', BN_OUT, MAPG, 0.22)
    slab('bg_tinh', BG_OUT, (0.15, 0.16, 0.18), 0.2)
    ztop = 0.48
    for nm, pts in (('cau', [(105.9, 21.29), (106.0, 21.265), (106.1, 21.25), (106.2, 21.23), (106.3, 21.2)]),
                    ('duong', [(105.9, 21.06), (106.0, 21.05), (106.12, 21.06), (106.25, 21.08)])):
        P2 = [Wp(*q) for q in pts]
        for (x0, y0), (x1, y1) in zip(P2[:-1], P2[1:]):
            L = math.hypot(x1 - x0, y1 - y0)
            box((L + 0.1, 0.22, 0.04), ((x0 + x1) / 2, (y0 + y1) / 2, ztop + 0.01), (0.12, 0.3, 0.45), bevel=0, rot=(0, 0, math.atan2(y1 - y0, x1 - x0)))
    for key in BN_PL:
        x, y = Wp(*BN_PL[key])
        cyl(0.05, 0.9, (x, y, ztop + 0.45), (0.8, 0.8, 0.78), verts=8)
        sphere(0.2, (x, y, ztop + 0.95), RED if key in ('bn', 'cho') else (0.9, 0.7, 0.2))
        cyl(0.32, 0.03, (x, y, ztop + 0.01), RED, verts=20)
    col = cur_coll()
    gr = {nm: Group('bb_' + nm, col) for nm in ('cho', 'bg', 'td')}
    routes = {}
    for nm, a, b in (('cho', 'bn', 'cho'), ('bg', 'cho', 'lg'), ('td', 'bn', 'td')):
        with gr[nm]:
            A, Bp = Wp(*BN_PL[a]), Wp(*BN_PL[b])
            mid = ((A[0] + Bp[0]) / 2, (A[1] + Bp[1]) / 2 + 0.5)
            routes[nm] = dashes([A, mid, Bp], z=ztop + 0.04, step=0.42, L=0.24, Wd=0.12)
            routes[nm + '_h'] = cyl(0.2, 0.05, (0, 0, ztop + 0.05), RED, verts=3)
    cyl(0.012, 3.0, (o[0], o[1] + 6.0, 9.5), IRON)
    cyl(0.9, 0.5, (o[0], o[1] + 6.0, 8.0), (0.12, 0.12, 0.13))
    cyl(0.4, 0.08, (o[0], o[1] + 6.0, 7.74), LAMP)

    def dyn(opts, lt, dur):
        rt = opts.get('route', 'none')
        for nm in gr:
            gr[nm].show(nm == rt)
        if rt in routes:
            reveal(routes[rt], lt / max(0.8, 0.75 * dur), routes[rt + '_h'])
        return dict(kind='lamp', bg=(0.02, 0.022, 0.03), light=(o[0], o[1] + 6.0, 7.7), dark=True, hot=[])
    return dict(stage_y=2.3, floor_z=0.0, cam=(o[0], o[1] - 1.6, 12.6), look=(o[0], o[1] + 6.9, 1.6), dyn=dyn)


def nha_nghi3(o, coll):
    """phố khu đô thị mới thị trấn (dựng từ pho_ad3, cửa hàng giữa tắt): thêm tòa NHÀ NGHỈ 5 tầng ở giữa – cửa kính sảnh sáng, cửa sổ
    phòng, biển dọc phát sáng đỏ hồng (chữ ở thẻ 2D), xe máy xe ôm đỗ trước. opts: tod dem|ngay|sang, moto (xe ôm đỗ trước, mặc định có)."""
    S = pho_ad3(o, coll)
    sx, sy = o[0], o[1] + 6.0
    box((4.6, 6.2, 16.5), (sx, sy + 3.1, 8.25), (0.62, 0.6, 0.64), bevel=0.02)
    r = random.Random(33)
    for fl in range(1, 5):
        for q in (-1, 1):
            box((1.3, 0.1, 1.5), (sx + q * 1.1, sy - 0.03, fl * 3.3 + 1.6), WIN_LIT if r.random() < 0.6 else WIN_D, bevel=0)
    box((0.7, 0.4, 7.0), (sx + 2.6, sy - 0.3, 9.5), (0.9, 0.25, 0.45), bevel=0.05)  # biển dọc
    col = cur_coll()
    g = Group('nn_lobby', col)
    with g:
        box((3.8, 0.1, 2.6), (sx, sy - 0.08, 1.3), (0.98, 0.85, 0.6), bevel=0)
    gm = Group('nn_moto', col)
    with gm:
        moto(o, -2.6, 3.2, 0.0, face=1, col=(0.2, 0.22, 0.26))
    base = S['dyn']

    def dyn(opts, lt, dur):
        opts = dict(opts); opts['shop'] = False
        gm.show(opts.get('moto', True) is not False)
        g.show(True)
        return base(opts, lt, dur)
    S['dyn'] = dyn
    return S


BUILDERS.update(ho_dh3=ho_dh3, sodo_ho3=sodo_ho3, bando_bn3=bando_bn3, nha_nghi3=nha_nghi3)


# ================================================================== 31/12: vụ Tam Xuân 1, Núi Thành, Quảng Nam 2012 (kiểu An Phá Án)
def nha_tb3(o, coll):
    """nhà cấp 4 mái ngói ở thôn ven quốc lộ miền Trung (dựng từ nha_na3) + chiếc xe tay ga đỏ đen dựng trước sân.
    opts: như nha_na3 (tod, tape, gate) + bike 'dung' (xe đỏ đen dựng giữa sân, không người)."""
    S = nha_na3(o, coll)
    col = cur_coll()
    g = Group('tb_bike', col)
    with g:
        moto(o, 1.8, 3.4, face=-1, col=(0.62, 0.07, 0.07))
        box((0.9, 0.44, 0.2), (o[0] + 1.85, o[1] + 3.4, 0.62), (0.05, 0.05, 0.06), bevel=0.06)  # ốp đen
    base = S['dyn']

    def dyn(opts, lt, dur):
        g.show(opts.get('bike') == 'dung')
        return base(opts, lt, dur)
    S['dyn'] = dyn
    return S


def dien_tb3(o, coll):
    """gian xem bói – bốc thuốc nam trong nhà quê: bàn thờ cao phủ khăn đỏ, tượng thờ (khối), bát hương, hai ngọn đèn nhỏ, chiếu trải sàn, bàn thấp
    với bộ ấm chén, tủ thuốc nam nhiều hũ, kệ gác lửng phía sau có thang gỗ, cửa ra hiên sáng bên trái, một bóng đèn treo.
    opts: tod den|sang, fruit (mâm hoa quả trên bàn thờ), tape, marks, empty (bỏ ấm chén – cảnh vắng)."""
    box((22, 14, 0.2), (o[0], o[1] + 2, -0.1), (0.4, 0.36, 0.3), bevel=0)
    for k in range(-11, 12):
        box((0.03, 14, 0.01), (o[0] + k * 1.0, o[1] + 2, 0.01), (0.33, 0.3, 0.26), bevel=0)
    box((22, 0.3, 6.4), (o[0], o[1] + 6.2, 3.2), (0.62, 0.56, 0.44), bevel=0)
    box((0.3, 14, 6.4), (o[0] - 9.0, o[1] + 2, 3.2), (0.56, 0.5, 0.4), bevel=0)
    box((22, 14, 0.3), (o[0], o[1] + 2, 6.5), (0.36, 0.3, 0.24), bevel=0)
    # cửa ra hiên (bên trái, trên vách sau)
    dx = o[0] - 6.4
    box((2.2, 0.1, 3.6), (dx, o[1] + 6.04, 1.8), (0.12, 0.13, 0.15), bevel=0)
    col = cur_coll()
    var = {nm: Group('dt_' + nm, col) for nm in ('day', 'fruit', 'tape', 'marks', 'tea')}
    with var['day']:
        box((2.0, 0.08, 3.4), (dx, o[1] + 6.08, 1.8), (0.9, 0.88, 0.8), bevel=0)
    # bàn thờ
    ax, ay = o[0] + 1.0, o[1] + 5.2
    box((4.4, 1.4, 2.0), (ax, ay, 1.0), WOOD_D, bevel=0.04)
    box((4.6, 1.5, 0.08), (ax, ay, 2.04), (0.62, 0.08, 0.06), bevel=0.01)
    box((4.6, 0.06, 1.3), (ax, ay - 0.76, 1.4), (0.62, 0.08, 0.06), bevel=0)  # diềm khăn đỏ
    box((4.0, 0.9, 0.9), (ax, ay + 0.2, 2.5), WOOD, bevel=0.03)  # bậc trên
    for k, xx in enumerate((-1.2, 0.0, 1.2)):
        hh = 1.1 if k == 1 else 0.8
        cyl(0.22, hh, (ax + xx, ay + 0.3, 2.95 + hh / 2), (0.75, 0.6, 0.3), verts=12)  # tượng (khối trụ vàng đồng)
        sphere(0.2, (ax + xx, ay + 0.3, 3.0 + hh + 0.12), (0.75, 0.6, 0.3))
    cyl(0.3, 0.32, (ax, ay - 0.35, 2.24), (0.7, 0.62, 0.45), verts=16)  # bát hương
    for q in (-0.08, 0.0, 0.08):
        cyl(0.012, 0.5, (ax + q, ay - 0.35, 2.65), (0.55, 0.15, 0.1), verts=4)
    for sx in (-1.7, 1.7):
        cyl(0.07, 0.35, (ax + sx, ay - 0.4, 2.26), (0.85, 0.8, 0.6), verts=8)
        sphere(0.07, (ax + sx, ay - 0.4, 2.5), LAMP)
    box((5.4, 0.1, 2.0), (ax, o[1] + 6.02, 4.4), (0.55, 0.1, 0.08), bevel=0)  # liễn đỏ trên tường
    with var['fruit']:
        cyl(0.42, 0.06, (ax - 1.0, ay - 0.3, 2.1), (0.7, 0.62, 0.45), verts=16)
        for k, (xx, yy, c) in enumerate(((-1.1, -0.3, (0.9, 0.55, 0.1)), (-0.9, -0.2, (0.8, 0.2, 0.1)), (-1.0, -0.45, (0.4, 0.6, 0.2)))):
            sphere(0.14, (ax + xx, ay + yy, 2.25), c)
        for k in range(4):
            cyl(0.02, 0.6, (ax + 1.0 + k * 0.08, ay - 0.3, 2.4), (0.2, 0.4, 0.2), verts=4)
            sphere(0.09, (ax + 1.0 + k * 0.08, ay - 0.3, 2.72), (0.95, 0.85, 0.3))
    # gác lửng + thang
    box((7.0, 3.0, 0.25), (o[0] + 5.5, o[1] + 4.6, 4.6), WOOD, bevel=0.02)
    for q in range(5):
        box((0.06, 0.06, 1.0), (o[0] + 2.2 + q * 1.6, o[1] + 3.15, 5.2), WOOD_D, bevel=0)
    box((7.0, 0.06, 0.08), (o[0] + 5.5, o[1] + 3.15, 5.7), WOOD_D, bevel=0)
    for sx in (-0.35, 0.35):
        box((0.08, 0.08, 4.8), (o[0] + 7.6 + sx, o[1] + 2.9, 2.3), WOOD_D, bevel=0, rot=(0.18, 0, 0))
    for q in range(8):
        box((0.75, 0.06, 0.06), (o[0] + 7.6, o[1] + 2.55 + q * 0.09, 0.4 + q * 0.55), WOOD_D, bevel=0)
    # tủ thuốc nam
    tx = o[0] - 3.6
    box((2.8, 1.0, 3.2), (tx, o[1] + 5.4, 1.6), WOOD, bevel=0.03)
    for row in range(3):
        for k in range(4):
            cyl(0.22, 0.45, (tx - 1.0 + k * 0.66, o[1] + 4.85, 0.9 + row * 0.95), ((0.5, 0.42, 0.3), (0.35, 0.3, 0.22), (0.6, 0.5, 0.35))[(row + k) % 3], verts=10)
    # chiếu + bàn thấp
    box((4.6, 3.2, 0.03), (o[0] + 0.8, o[1] + 2.2, 0.03), (0.72, 0.62, 0.4), bevel=0)
    for k in range(10):
        box((0.02, 3.2, 0.01), (o[0] - 1.4 + k * 0.48, o[1] + 2.2, 0.05), (0.55, 0.42, 0.26), bevel=0)
    box((1.6, 1.0, 0.08), (o[0] + 0.8, o[1] + 2.2, 0.55), WOOD, bevel=0.02)
    for sx in (-0.7, 0.7):
        for sy in (-0.4, 0.4):
            box((0.08, 0.08, 0.5), (o[0] + 0.8 + sx, o[1] + 2.2 + sy, 0.27), WOOD_D, bevel=0)
    with var['tea']:
        cyl(0.14, 0.2, (o[0] + 0.6, o[1] + 2.2, 0.7), (0.85, 0.85, 0.8), verts=12)
        for k in range(3):
            cyl(0.07, 0.08, (o[0] + 0.95 + k * 0.2, o[1] + 2.0, 0.63), (0.85, 0.85, 0.8), verts=10)
    with var['tape']:
        tape(o, -7.4, -5.4, 4.0, 1.1)
    with var['marks']:
        for xx, yy in ((0.0, 1.6), (2.4, 2.6), (-2.0, 3.2)):
            marker(o, xx, yy)
    lamp = (o[0] - 0.5, o[1] + 2.6, 4.6)
    cyl(0.012, 1.6, (lamp[0], lamp[1], 5.5), IRON)
    cyl(0.2, 0.3, (lamp[0], lamp[1], 4.75), (0.3, 0.3, 0.28))
    sphere(0.14, lamp, LAMP)

    def dyn(opts, lt, dur):
        tod = opts.get('tod', 'den')
        var['day'].show(tod == 'sang'); var['fruit'].show(bool(opts.get('fruit')))
        var['tape'].show(bool(opts.get('tape'))); var['marks'].show(bool(opts.get('marks'))); var['tea'].show(not opts.get('empty'))
        if tod == 'sang':
            return dict(kind='window', bg=(0.3, 0.3, 0.3), light=(dx, o[1] + 5.9, 2.4), dark=False, hot=[])
        return dict(kind='lamp', bg=(0.03, 0.03, 0.04), light=lamp, dark=True, hot=[])
    return dict(stage_y=0.4, floor_z=0.0, cam=(o[0], o[1] - 7.6, 2.4), look=(o[0], o[1] + 3.6, 1.9), dyn=dyn)


# đường viền gần đúng vùng Đà Nẵng – Quảng Nam (sa bàn, không phải bản đồ chính xác)
QN = [(107.75, 16.25), (108.15, 16.2), (108.25, 16.08), (108.35, 15.95), (108.45, 15.78), (108.55, 15.62), (108.66, 15.48), (108.78, 15.36),
      (108.85, 15.2), (108.7, 15.05), (108.2, 14.95), (107.6, 15.05), (107.2, 15.35), (107.15, 15.8), (107.4, 16.1)]
QN_P = {'tk': (108.47, 15.57), 'tx': (108.6, 15.47), 'dn': (108.2, 16.05)}


def bando_qn3(o, coll):
    """SA BÀN TỐI vùng Đà Nẵng – Quảng Nam: đất xám nổi, biển xanh đen, lưới mờ, quốc lộ 1 (vệt sáng mờ dọc bờ biển), ghim Tam Kỳ / Núi Thành
    (Tam Xuân 1) / Đà Nẵng. Đường đỏ nét đứt hiện dần. opts: route di (Tam Kỳ -> Tam Xuân 1) | ve (ngược lại) | dn (Tam Kỳ -> Đà Nẵng) | none."""
    import bmesh
    box((40, 30, 0.2), (o[0], o[1] + 8, -0.1), (0.05, 0.055, 0.065), bevel=0)
    box((13.0, 12.6, 0.24), (o[0], o[1] + 7.0, 0.12), SEA, bevel=0.04)
    sx = sy = 7.2
    lon0, lat0 = 108.25, 15.6

    def W(lon, lat):
        return (o[0] + (lon - lon0) * sx, o[1] + 7.0 + (lat - lat0) * sy)
    for k in range(-6, 7):
        box((0.02, 12.6, 0.01), (o[0] + k * 1.0, o[1] + 7.0, 0.245), (0.12, 0.16, 0.2), bevel=0)
        box((13.0, 0.02, 0.01), (o[0], o[1] + 7.0 + k * 1.0, 0.245), (0.12, 0.16, 0.2), bevel=0)
    me = bpy.data.meshes.new('qn')
    bm = bmesh.new()
    pts = []
    for lon, lat in QN:
        x, y = W(lon, lat)
        pts.append((max(o[0] - 6.4, min(o[0] + 6.4, x)), max(o[1] + 0.8, min(o[1] + 13.2, y))))
    vs = [bm.verts.new((x, y, 0.25)) for x, y in pts]
    f = bm.faces.new(vs)
    r = bmesh.ops.extrude_face_region(bm, geom=[f])
    for v in [e for e in r['geom'] if isinstance(e, bmesh.types.BMVert)]:
        v.co.z += 0.22
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new('qn', me)
    cur_coll().objects.link(ob)
    ob.data.materials.append(mat(MAPG))
    ztop = 0.48
    rr = random.Random(15)
    for k in range(12):
        x, y = W(rr.uniform(107.3, 107.95), rr.uniform(15.1, 16.0))
        sphere(0.55, (x, y, ztop), (0.17, 0.19, 0.2), scale=(1.2, 1.0, 0.35 + rr.uniform(0, 0.3)))
    road = [W(108.2, 16.05), W(108.33, 15.85), W(108.47, 15.57), W(108.6, 15.47), W(108.7, 15.3)]
    for (x0, y0), (x1, y1) in zip(road[:-1], road[1:]):
        L = math.hypot(x1 - x0, y1 - y0)
        box((L, 0.1, 0.02), ((x0 + x1) / 2, (y0 + y1) / 2, ztop + 0.01), (0.42, 0.42, 0.4), bevel=0, rot=(0, 0, math.atan2(y1 - y0, x1 - x0)))
    for key in ('tk', 'tx', 'dn'):
        x, y = W(*QN_P[key])
        cyl(0.05, 0.9, (x, y, ztop + 0.45), (0.8, 0.8, 0.78), verts=8)
        sphere(0.2, (x, y, ztop + 0.95), RED if key != 'dn' else (0.75, 0.7, 0.6))
        cyl(0.32, 0.03, (x, y, ztop + 0.01), RED if key != 'dn' else (0.5, 0.5, 0.48), verts=20)
    col = cur_coll()
    gr = {nm: Group('bq_' + nm, col) for nm in ('di', 've', 'dn')}
    routes = {}
    for nm, P in (('di', [QN_P['tk'], (108.54, 15.52), QN_P['tx']]), ('ve', [QN_P['tx'], (108.54, 15.52), QN_P['tk']]),
                  ('dn', [QN_P['tk'], (108.33, 15.85), QN_P['dn']])):
        with gr[nm]:
            routes[nm] = dashes([W(*p) for p in P], z=ztop + 0.04, step=0.36, L=0.2, Wd=0.12)
            routes[nm + '_h'] = cyl(0.2, 0.05, (0, 0, ztop + 0.05), RED, verts=3)
    cyl(0.012, 3.0, (o[0], o[1] + 6.0, 9.5), IRON)
    cyl(0.9, 0.5, (o[0], o[1] + 6.0, 8.0), (0.12, 0.12, 0.13))
    cyl(0.4, 0.08, (o[0], o[1] + 6.0, 7.74), LAMP)

    def dyn(opts, lt, dur):
        rt = opts.get('route', 'di')
        for nm in gr:
            gr[nm].show(nm == rt)
        if rt in routes:
            reveal(routes[rt], lt / max(0.8, 0.75 * dur), routes[rt + '_h'])
        return dict(kind='lamp', bg=(0.02, 0.022, 0.03), light=(o[0], o[1] + 6.0, 7.7), dark=True, hot=[])
    return dict(stage_y=2.3, floor_z=0.0, cam=(o[0], o[1] - 1.6, 12.6), look=(o[0], o[1] + 6.9, 1.6), dyn=dyn)


def tiem_toc_qn3(o, coll):
    """tiệm hớt tóc ở phố thị (dựng từ tiem_toc3) + xe tay ga đỏ đen dựng trước hiên. opts: như pho_ad3 + bike 'dung'."""
    S = tiem_toc3(o, coll)
    col = cur_coll()
    g = Group('tq_bike', col)
    with g:
        moto(o, 1.6, 2.6, face=-1, col=(0.62, 0.07, 0.07))
        box((0.9, 0.44, 0.2), (o[0] + 1.65, o[1] + 2.6, 0.62), (0.05, 0.05, 0.06), bevel=0.06)
    base = S['dyn']

    def dyn(opts, lt, dur):
        g.show(opts.get('bike') == 'dung')
        return base(opts, lt, dur)
    S['dyn'] = dyn
    return S


BUILDERS.update(nha_tb3=nha_tb3, dien_tb3=dien_tb3, bando_qn3=bando_qn3, tiem_toc_qn3=tiem_toc_qn3)


# ================================================================== 01/01/2027: vụ cống nước thải TP Ninh Bình (kiểu An Phá Án)
KARST = (0.4, 0.43, 0.46)


def karst(p, x, y, seed=0, n=3, h=18.0):
    """cụm núi đá vôi Ninh Bình: vài khối cao dốc đứng, đỉnh tròn."""
    r = random.Random(seed)
    for k in range(n):
        hh = h * (0.45 + r.uniform(0, 0.4))
        sphere(1.0, (p[0] + x + r.uniform(-6, 6), p[1] + y + r.uniform(-3, 3), 0), tuple(c + r.uniform(-0.04, 0.03) for c in KARST),
               scale=(5.5 + r.uniform(0, 4), 4.5 + r.uniform(0, 3), hh))


def cong_nb3(o, coll):
    """kênh nước thải bê tông chạy ngang giữa phố TP Ninh Bình: lan can bê tông thấp phía trước (người đứng trước lan can), lòng kênh nước đen,
    vách đối diện có MIỆNG CỐNG hộp tối (cống xả của phố), bên kia là đường + dãy nhà ống, xa xa núi đá vôi.
    opts: tod sang|chieu|dusk|dem, bag 'noi' (một bao tải sẫm dập dềnh ở miệng cống – không chi tiết), tape, marks, lamps (đèn khám nghiệm)."""
    box((90, 4.6, 0.2), (o[0], o[1] + 0.2, -0.1), CONC, bevel=0)                       # vỉa hè trước
    box((90, 5.0, 0.05), (o[0], o[1] + 5.1, -0.38), (0.07, 0.09, 0.085), bevel=0)      # mặt nước đen
    for k in range(22):
        rr_ = random.Random(k)
        box((rr_.uniform(1, 3), 0.06, 0.01), (o[0] - 20 + k * 1.9, o[1] + 3.2 + (k % 5) * 0.8, -0.35), (0.15, 0.18, 0.17), bevel=0)
    box((90, 0.3, 0.8), (o[0], o[1] + 2.45, -0.2), (0.46, 0.47, 0.46), bevel=0)        # vách gần
    for k in range(-30, 31):
        cyl(0.03, 0.55, (o[0] + k * 1.2, o[1] + 2.4, 0.47), (0.35, 0.36, 0.36), verts=5)  # lan can sắt thấp
    box((90, 0.05, 0.05), (o[0], o[1] + 2.4, 0.75), (0.35, 0.36, 0.36), bevel=0)
    box((90, 4.6, 2.0), (o[0], o[1] + 9.9, 0.6), (0.44, 0.45, 0.44), bevel=0)          # bờ kè xa (vách cao)
    for k in range(-20, 21):
        box((0.04, 0.05, 1.9), (o[0] + k * 2.2, o[1] + 7.58, 0.6), (0.36, 0.37, 0.36), bevel=0)  # vạch ghép kè
    cx = o[0] + 0.4
    box((3.0, 0.4, 1.9), (cx, o[1] + 7.5, 0.55), (0.52, 0.52, 0.5), bevel=0.03)       # khung miệng cống
    box((2.4, 0.2, 1.35), (cx, o[1] + 7.36, 0.3), (0.012, 0.012, 0.016), bevel=0)     # lòng cống tối
    for q in range(5):
        box((0.04, 0.06, 1.25), (cx - 0.9 + q * 0.45, o[1] + 7.28, 0.32), (0.2, 0.17, 0.14), bevel=0)  # song chắn rác hoen gỉ
    for q in range(4):
        box((0.6, 0.02, 0.5), (cx - 0.6 + q * 0.4, o[1] + 7.3, -0.15), (0.14, 0.16, 0.12), bevel=0, rot=(0, 0.3 * (q - 1.5), 0))  # vệt rêu
    box((90, 6, 0.06), (o[0], o[1] + 14.0, 1.62), ASPH, bevel=0)                       # đường bên kia kênh
    r = random.Random(91)
    cols = ((0.66, 0.6, 0.46), (0.58, 0.62, 0.6), (0.7, 0.56, 0.5), (0.55, 0.55, 0.6), (0.68, 0.64, 0.52))
    for k in range(-7, 8):
        shophouse(o, k * 4.3, 17.0, h=10 + r.uniform(0, 5), wall=cols[(k + 7) % 5], seed=900 + k)
    for xx in (-24, -4, 18, 36):
        karst(o, xx, 70, seed=int(abs(xx) + 7), n=2, h=26)
    sl = streetlight(o, -6.5, 1.0, 7.0, face=1)
    cay_tron(o, 9.0, 1.2, h=5.5, seed=93)
    col = cur_coll()
    var = {nm: Group('cn_' + nm, col) for nm in ('bag', 'tape', 'marks', 'lamps', 'lit')}
    with var['bag']:
        sphere(1.0, (cx + 0.3, o[1] + 6.6, -0.3), (0.06, 0.06, 0.055), scale=(0.95, 0.6, 0.3))
        sphere(1.0, (cx - 0.45, o[1] + 6.4, -0.33), (0.09, 0.09, 0.08), scale=(0.5, 0.38, 0.18))
    with var['tape']:
        tape(o, -5.5, 6.0, 1.6, 1.05)
        for xx in (-5.5, 6.0):
            cyl(0.05, 1.1, (o[0] + xx, o[1] + 1.6, 0.55), (0.9, 0.9, 0.88), verts=6)
    with var['marks']:
        for xx in (-0.8, 1.9):
            marker(o, xx, 1.9)
    with var['lamps']:
        for xx in (-3.6, 4.4):
            cyl(0.04, 2.4, (o[0] + xx, o[1] + 1.9, 1.2), IRON, verts=6)
            box((0.7, 0.3, 0.45), (o[0] + xx, o[1] + 1.9, 2.5), (0.95, 0.95, 0.88), bevel=0.04, rot=(0.6, 0, 0))
    with var['lit']:
        for k in range(-7, 8, 2):
            sphere(0.13, (o[0] + k * 4.3, o[1] + 16.6, 4.2), LAMP)

    def dyn(opts, lt, dur):
        tod = opts.get('tod', 'chieu')
        night = tod == 'dem'
        var['bag'].show(opts.get('bag') == 'noi'); var['tape'].show(bool(opts.get('tape'))); var['marks'].show(bool(opts.get('marks')))
        var['lamps'].show(bool(opts.get('lamps'))); var['lit'].show(night or tod == 'dusk')
        bg = {'dem': (0.02, 0.03, 0.05), 'sang': (0.48, 0.52, 0.58), 'dusk': (0.26, 0.24, 0.3), 'chieu': (0.48, 0.45, 0.42)}.get(tod, (0.48, 0.5, 0.52))
        if night:
            return dict(kind='lamp', bg=bg, light=(o[0] + 4.4, o[1] + 1.9, 2.5) if opts.get('lamps') else sl, dark=True, hot=[])
        if tod == 'dusk':
            return dict(kind='sun', bg=bg, light=(o[0] - 40, o[1] + 30, 6), dark=True, hot=[])
        return dict(kind='sun', bg=bg, light=(o[0] + 35, o[1] - 15, 18), dark=False, hot=[])
    return dict(stage_y=0.6, floor_z=0.0, cam=(o[0], o[1] - 8.0, 3.9), look=(o[0], o[1] + 5.0, 1.4), dyn=dyn)


def song_nb3(o, coll):
    """bờ sông Đáy (Ninh Bình): bờ đất cỏ phía trước (người đứng), mặt sông rộng phẳng, bờ bên kia có lũy tre + nhà, núi đá vôi xa.
    opts: tod sang|chieu|dusk, boat (thuyền gỗ neo giữa sông, dây thả xuống nước + phao – cảnh thợ lặn tìm kiếm, bọt nước), bubbles."""
    box((90, 6, 0.3), (o[0], o[1] - 1.0, -0.15), (0.3, 0.27, 0.2), bevel=0)         # bờ đất gần
    box((90, 1.2, 0.3), (o[0], o[1] + 2.0, -0.32), (0.26, 0.3, 0.2), bevel=0, rot=(0.35, 0, 0))  # mép bờ dốc
    box((120, 60, 0.05), (o[0], o[1] + 32, -0.4), WATER, bevel=0)                    # mặt sông
    r = random.Random(17)
    for k in range(30):
        box((r.uniform(1.5, 5), 0.06, 0.01), (o[0] + r.uniform(-30, 30), o[1] + r.uniform(3, 40), -0.37), WATER_L, bevel=0)
    for k in range(14):
        sphere(0.25, (o[0] + r.uniform(-12, 12), o[1] + r.uniform(-2.8, 1.5), 0.05), GRASS_D, scale=(1.4, 1, 0.5))
    box((120, 8, 0.6), (o[0], o[1] + 50, 0), (0.26, 0.3, 0.2), bevel=0)               # bờ bên kia
    for xx in range(-40, 44, 9):
        tre(o, xx + r.uniform(-2, 2), 50 + r.uniform(0, 3), seed=1700 + xx + 40, n=7)
    for k in range(5):
        house(o, -28 + k * 13 + r.uniform(-2, 2), 56 + r.uniform(0, 3), w=6, d=4, h=4, lit=False, seed=1720 + k)
    for xx in (-30, -8, 12, 34):
        karst(o, xx, 85, seed=int(abs(xx) + 3), n=3, h=34)
    col = cur_coll()
    var = {nm: Group('sn_' + nm, col) for nm in ('boat', 'bub')}
    bx, by = o[0] + 1.5, o[1] + 9.0
    with var['boat']:
        box((5.2, 1.3, 0.5), (bx, by, -0.2), WOOD_D, bevel=0.15)
        box((4.6, 1.0, 0.1), (bx, by, 0.06), WOOD, bevel=0.02)
        box((1.6, 1.2, 0.9), (bx - 1.2, by, 0.5), (0.3, 0.32, 0.3), bevel=0.1)       # mui thuyền
        cyl(0.03, 2.2, (bx + 1.9, by - 0.4, 0.4), (0.8, 0.75, 0.6), rot=(0.5, 0.3, 0), verts=5)  # dây thả xuống nước
        sphere(0.22, (bx + 2.6, by - 1.3, -0.3), (0.95, 0.45, 0.1))                  # phao cam
    with var['bub']:
        for k in range(9):
            a = k * 0.7
            sphere(0.08 + 0.04 * (k % 3), (bx + 2.4 + 0.6 * math.cos(a), by - 2.0 + 0.45 * math.sin(a), -0.36), (0.8, 0.84, 0.86), scale=(1, 1, 0.4))

    def dyn(opts, lt, dur):
        tod = opts.get('tod', 'sang')
        var['boat'].show(bool(opts.get('boat'))); var['bub'].show(bool(opts.get('bubbles')))
        bg = {'sang': (0.52, 0.56, 0.62), 'dusk': (0.28, 0.25, 0.3), 'chieu': (0.5, 0.46, 0.42)}.get(tod, (0.5, 0.53, 0.58))
        if tod == 'dusk':
            return dict(kind='sun', bg=bg, light=(o[0] - 40, o[1] + 40, 6), dark=True, hot=[])
        return dict(kind='sun', bg=bg, light=(o[0] + 30, o[1] - 10, 20), dark=False, hot=[])
    return dict(stage_y=0.0, floor_z=0.0, cam=(o[0], o[1] - 8.0, 2.5), look=(o[0], o[1] + 5.0, 1.5), dyn=dyn)


def tro_nb3(o, coll):
    """phòng trọ tầng trệt ở TP Ninh Bình, một bóng đèn: nền gạch hoa, tường vôi bong, bàn nước thấp + ấm chén + 2 ghế gỗ, quạt cây,
    khung cửa buồng tối bên phải, cửa sổ chấn song, cửa ra vào bên trái. opts: tod den|sang, empty (phòng đã trả: chỉ còn bàn trống, không ấm chén,
    không quạt), tape, marks."""
    box((22, 14, 0.2), (o[0], o[1] + 2, -0.1), (0.5, 0.46, 0.4), bevel=0)
    for i in range(-11, 12):
        for j in range(-4, 9):
            if (i + j) % 2 == 0:
                box((0.98, 0.98, 0.01), (o[0] + i, o[1] + j, 0.005), (0.56, 0.44, 0.36), bevel=0)
    box((22, 0.3, 6.0), (o[0], o[1] + 6.2, 3.0), (0.64, 0.66, 0.6), bevel=0)
    for k in range(6):
        box((random.Random(k).uniform(0.6, 1.6), 0.05, random.Random(k + 9).uniform(0.3, 0.9)),
            (o[0] - 7 + k * 2.6, o[1] + 6.02, 1.0 + (k % 3) * 1.4), (0.5, 0.5, 0.45), bevel=0)  # vôi bong
    box((0.3, 14, 6.0), (o[0] - 8.5, o[1] + 2, 3.0), (0.58, 0.6, 0.55), bevel=0)
    box((22, 14, 0.3), (o[0], o[1] + 2, 6.1), (0.42, 0.4, 0.36), bevel=0)
    box((0.35, 2.2, 4.4), (o[0] - 8.4, o[1] + 0.6, 2.2), (0.1, 0.1, 0.11), bevel=0)   # cửa ra vào
    box((2.0, 0.35, 4.2), (o[0] + 4.6, o[1] + 6.1, 2.1), (0.03, 0.03, 0.035), bevel=0)  # khung cửa buồng tối
    box((0.15, 0.4, 4.3), (o[0] + 3.55, o[1] + 6.0, 2.15), WOOD_D, bevel=0)
    box((0.15, 0.4, 4.3), (o[0] + 5.65, o[1] + 6.0, 2.15), WOOD_D, bevel=0)
    wx = o[0] - 2.6
    box((2.4, 0.12, 1.8), (wx, o[1] + 6.02, 3.3), (0.1, 0.12, 0.16), bevel=0)
    for q in range(6):
        box((0.06, 0.14, 1.8), (wx - 1.0 + q * 0.4, o[1] + 5.95, 3.3), IRON, bevel=0)
    col = cur_coll()
    var = {nm: Group('tr_' + nm, col) for nm in ('full', 'tape', 'marks', 'day')}
    tx, ty = o[0] - 0.4, o[1] + 3.6
    box((2.6, 1.4, 0.12), (tx, ty, 0.85), WOOD, bevel=0.03)                          # bàn nước
    for sx in (-1, 1):
        for sy in (-1, 1):
            box((0.1, 0.1, 0.8), (tx + sx * 1.15, ty + sy * 0.55, 0.42), WOOD_D, bevel=0)
    with var['full']:
        cyl(0.22, 0.32, (tx - 0.4, ty, 1.08), (0.85, 0.84, 0.8), verts=14)             # ấm
        for q in range(4):
            cyl(0.08, 0.12, (tx + 0.2 + (q % 2) * 0.3, ty - 0.2 + (q // 2) * 0.35, 0.97), (0.85, 0.84, 0.8), verts=10)
        for sx in (-1, 1):
            chair(o, -0.4 + sx * 2.0, 3.6, face=-sx)
        cyl(0.05, 2.4, (o[0] - 5.6, o[1] + 4.6, 1.2), (0.2, 0.2, 0.22), verts=6)      # quạt cây
        cyl(0.55, 0.15, (o[0] - 5.6, o[1] + 4.5, 2.5), (0.25, 0.3, 0.4), rot=(math.pi / 2, 0, 0), verts=16)
        cyl(0.4, 0.06, (o[0] - 5.6, o[1] + 4.6, 0.03), (0.2, 0.2, 0.22), verts=12)
        box((1.6, 0.6, 1.8), (o[0] + 7.4, o[1] + 5.6, 0.9), (0.42, 0.3, 0.2), bevel=0.04)  # tủ thấp
    with var['tape']:
        tape(o, -8.2, -6.2, 0.4, 1.1)
    with var['marks']:
        for xx, yy in ((0.8, 2.6), (4.6, 4.8), (-2.0, 2.2)):
            marker(o, xx, yy)
    lamp = (o[0] - 0.4, o[1] + 3.4, 4.7)
    cyl(0.012, 1.3, (lamp[0], lamp[1], 5.35), IRON)
    cyl(0.2, 0.3, (lamp[0], lamp[1], 4.85), (0.3, 0.3, 0.28))
    sphere(0.14, lamp, LAMP)
    with var['day']:
        box((2.2, 0.08, 1.6), (wx, o[1] + 6.06, 3.3), (0.85, 0.86, 0.8), bevel=0)

    def dyn(opts, lt, dur):
        tod = opts.get('tod', 'den')
        var['full'].show(not opts.get('empty')); var['tape'].show(bool(opts.get('tape'))); var['marks'].show(bool(opts.get('marks')))
        var['day'].show(tod == 'sang')
        if tod == 'sang':
            return dict(kind='window', bg=(0.3, 0.32, 0.34), light=(wx, o[1] + 5.9, 3.3), dark=False, hot=[])
        return dict(kind='lamp', bg=(0.03, 0.03, 0.04), light=lamp, dark=True, hot=[])
    return dict(stage_y=1.2, floor_z=0.0, cam=(o[0], o[1] - 7.4, 2.4), look=(o[0], o[1] + 3.6, 1.8), dyn=dyn)


def chua3(o, coll):
    """sân chùa làng: cổng tam quan ba gian mái ngói cong, sân gạch, cây đa lớn bên trái, đỉnh hương đá giữa sân, chính điện mái chồng phía sau,
    núi đá vôi xa. opts: tod sang|chieu|dusk."""
    box((90, 60, 0.2), (o[0], o[1] + 20, -0.1), (0.32, 0.29, 0.22), bevel=0)
    box((16, 10, 0.1), (o[0], o[1] + 6, 0.05), (0.56, 0.38, 0.3), bevel=0)
    # chính điện
    hx, hy = o[0] + 0.5, o[1] + 13.0
    box((12, 5, 3.8), (hx, hy, 1.9), (0.8, 0.7, 0.5), bevel=0.04)
    for xx in (-4.5, -1.5, 1.5, 4.5):
        cyl(0.18, 3.6, (hx + xx, hy - 2.9, 1.8), (0.5, 0.16, 0.1), verts=10)
        box((1.6, 0.1, 2.6), (hx + xx * 0.66, hy - 2.52, 1.4), (0.45, 0.14, 0.08), bevel=0)
    roof2(o, 0.5, 13.0, 12, 5, 3.8)
    roof2(o, 0.5, 13.0, 7, 3, 5.6)
    box((7, 3, 1.8), (hx, hy, 4.7), (0.7, 0.62, 0.45), bevel=0.02)
    for sx in (-1, 1):
        cone(0.35, 0.05, 1.0, (hx + sx * 6.6, hy - 2.6, 4.6), TILE_D, rot=(0, -sx * 0.9, 0))  # đầu đao
    # đỉnh hương giữa sân
    cyl(0.5, 0.9, (o[0] + 0.5, o[1] + 7.0, 0.45), STONE, verts=12)
    cyl(0.75, 0.5, (o[0] + 0.5, o[1] + 7.0, 1.15), (0.3, 0.3, 0.28), verts=12)
    for q in range(3):
        cyl(0.02, 0.5, (o[0] + 0.3 + q * 0.2, o[1] + 7.0, 1.6), (0.75, 0.3, 0.2), verts=4)
    # cây đa
    cyl(0.9, 6.0, (o[0] - 7.5, o[1] + 8.0, 3.0), WOOD_D, verts=10)
    for k in range(5):
        sphere(2.6, (o[0] - 7.5 + random.Random(k).uniform(-2.5, 2.5), o[1] + 8.0 + random.Random(k + 5).uniform(-1.5, 1.5), 6.5 + (k % 2) * 1.4),
               (0.12, 0.2, 0.13), scale=(1.3, 1.0, 0.8))
    tre(o, 11.0, 12.0, seed=1801)
    for xx in (-26, -4, 20):
        karst(o, xx, 75, seed=int(abs(xx) + 11), n=2, h=30)

    def dyn(opts, lt, dur):
        tod = opts.get('tod', 'sang')
        bg = {'sang': (0.52, 0.55, 0.6), 'dusk': (0.27, 0.24, 0.3), 'chieu': (0.5, 0.46, 0.42)}.get(tod, (0.5, 0.52, 0.56))
        if tod == 'dusk':
            return dict(kind='sun', bg=bg, light=(o[0] - 40, o[1] + 30, 6), dark=True, hot=[])
        return dict(kind='sun', bg=bg, light=(o[0] + 30, o[1] - 10, 20), dark=False, hot=[])
    return dict(stage_y=0.6, floor_z=0.0, cam=(o[0], o[1] - 8.0, 2.4), look=(o[0], o[1] + 5.0, 2.0), dyn=dyn)


NB_SEA = [(106.04, 19.96), (106.25, 20.12), (106.7, 20.25), (106.7, 19.4), (105.7, 19.4), (105.85, 19.85)]
NB_DAY = [(105.82, 20.62), (105.88, 20.45), (105.94, 20.33), (105.975, 20.262), (106.0, 20.18), (106.04, 20.07), (106.1, 19.98)]
NB_P = {'nb': (105.975, 20.252), 'hl': (105.905, 20.283)}


def bando_nb3(o, coll):
    """SA BÀN TỐI vùng Ninh Bình: đất xám nổi, biển xanh đen góc dưới phải, lưới mờ, sông Đáy (dải xanh), cụm núi đá vôi Tràng An – Hoa Lư,
    ghim TP Ninh Bình / Hoa Lư. Đường đỏ nét đứt hiện dần. opts: route ve (TP Ninh Bình -> Hoa Lư) | song (dọc sông Đáy – tìm kiếm) | none."""
    import bmesh
    box((40, 30, 0.2), (o[0], o[1] + 8, -0.1), (0.05, 0.055, 0.065), bevel=0)
    box((13.0, 12.6, 0.46), (o[0], o[1] + 7.0, 0.23), MAPG, bevel=0.04)
    sx = sy = 9.0
    lon0, lat0 = 105.95, 20.22

    def W(lon, lat):
        return (o[0] + (lon - lon0) * sx, o[1] + 7.0 + (lat - lat0) * sy)

    def clamp(x, y):
        return (max(o[0] - 6.45, min(o[0] + 6.45, x)), max(o[1] + 0.75, min(o[1] + 13.25, y)))
    me = bpy.data.meshes.new('nb_sea')
    bm = bmesh.new()
    vs = [bm.verts.new((*clamp(*W(lon, lat)), 0.47)) for lon, lat in NB_SEA]
    bm.faces.new(vs)
    bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new('nb_sea', me)
    cur_coll().objects.link(ob)
    ob.data.materials.append(mat(SEA))
    ztop = 0.48
    for k in range(-6, 7):
        box((0.02, 12.6, 0.01), (o[0] + k * 1.0, o[1] + 7.0, ztop), (0.26, 0.28, 0.3), bevel=0)
        box((13.0, 0.02, 0.01), (o[0], o[1] + 7.0 + k * 1.0, ztop), (0.26, 0.28, 0.3), bevel=0)
    pts = [clamp(*W(*p)) for p in NB_DAY]
    for (x0, y0), (x1, y1) in zip(pts[:-1], pts[1:]):
        L = math.hypot(x1 - x0, y1 - y0)
        box((L + 0.12, 0.34, 0.03), ((x0 + x1) / 2, (y0 + y1) / 2, ztop + 0.01), (0.16, 0.36, 0.55), bevel=0, rot=(0, 0, math.atan2(y1 - y0, x1 - x0)))
    rr = random.Random(23)
    for k in range(22):
        x, y = W(rr.uniform(105.8, 105.94), rr.uniform(20.17, 20.33))
        sphere(0.2, (x, y, ztop), (0.4, 0.42, 0.44), scale=(1.0, 0.9, 1.2 + rr.uniform(0, 0.8)))
    for key in ('nb', 'hl'):
        x, y = W(*NB_P[key])
        cyl(0.05, 0.9, (x, y, ztop + 0.45), (0.8, 0.8, 0.78), verts=8)
        sphere(0.2, (x, y, ztop + 0.95), RED)
        cyl(0.32, 0.03, (x, y, ztop + 0.01), RED, verts=20)
    col = cur_coll()
    gr = {nm: Group('bn_' + nm, col) for nm in ('ve', 'song')}
    routes = {}
    for nm, P in (('ve', [NB_P['nb'], (105.94, 20.27), NB_P['hl']]), ('song', NB_DAY[1:6])):
        with gr[nm]:
            routes[nm] = dashes([clamp(*W(*p)) for p in P], z=ztop + 0.05, step=0.36, L=0.2, Wd=0.12)
            routes[nm + '_h'] = cyl(0.2, 0.05, (0, 0, ztop + 0.06), RED, verts=3)
    cyl(0.012, 3.0, (o[0], o[1] + 6.0, 9.5), IRON)
    cyl(0.9, 0.5, (o[0], o[1] + 6.0, 8.0), (0.12, 0.12, 0.13))
    cyl(0.4, 0.08, (o[0], o[1] + 6.0, 7.74), LAMP)

    def dyn(opts, lt, dur):
        rt = opts.get('route', 've')
        for nm in gr:
            gr[nm].show(nm == rt)
        if rt in routes:
            reveal(routes[rt], lt / max(0.8, 0.75 * dur), routes[rt + '_h'])
        return dict(kind='lamp', bg=(0.02, 0.022, 0.03), light=(o[0], o[1] + 6.0, 7.7), dark=True, hot=[])
    return dict(stage_y=2.3, floor_z=0.0, cam=(o[0], o[1] - 1.6, 12.6), look=(o[0], o[1] + 6.9, 1.6), dyn=dyn)


BUILDERS.update(cong_nb3=cong_nb3, song_nb3=song_nb3, tro_nb3=tro_nb3, chua3=chua3, bando_nb3=bando_nb3)


# ------------------------------------------------------------------ 02/01/2027 vụ ngõ chùa Liên Phái (tronha)
FIRE = (1.0, 0.55, 0.12); FIRE2 = (1.0, 0.82, 0.3); CHAR = (0.06, 0.055, 0.05); ASH = (0.3, 0.29, 0.28)


def ngo_hn3(o, coll):
    """ngõ nhỏ Hà Nội: dãy nhà ống 3–4 tầng hẹp sát nhau, ban công sắt, dây điện chằng chịt, cột điện, xe máy dựng; căn giữa 3 tầng là nhà
    nạn nhân (cửa sắt xếp tầng trệt, tầng 2 có ô cửa sổ lớn). opts: tod dem|dusk|sang; fire 'chay' (tầng 2 rực lửa + lưỡi lửa ở cửa sổ,
    điểm nóng cho máy ghép – đặt kèm opts glow/smoke) | 'khoi' (vừa dập: cửa sổ tối, điểm nóng khói) | 'tro' (mặt tiền tầng 2 ám đen) | None;
    truck (xe cứu hỏa đỏ đầu ngõ), tape, lamps (đèn khám nghiệm)."""
    box((70, 44, 0.2), (o[0], o[1] + 8, -0.1), (0.3, 0.3, 0.31), bevel=0)
    box((70, 4.2, 0.05), (o[0], o[1] + 1.6, 0.0), (0.24, 0.24, 0.26), bevel=0)
    for k in range(-12, 13):
        box((0.04, 9.0, 0.02), (o[0] + k * 2.6, o[1] - 2.0, 0.01), (0.26, 0.26, 0.27), bevel=0)  # vệt gạch lát ngõ
    r = random.Random(61)
    cols = ((0.62, 0.58, 0.5), (0.55, 0.6, 0.6), (0.66, 0.55, 0.48), (0.5, 0.52, 0.58), (0.64, 0.62, 0.52), (0.58, 0.5, 0.46))
    xs = []
    x = -20.0
    while x < 21:
        w = r.uniform(3.2, 4.2)
        if abs(x + w / 2) < 2.4:
            x = 2.2
            continue
        xs.append((x + w / 2, w))
        x += w
    for k, (cx, w) in enumerate(xs):
        shophouse(o, cx, 5.0, w=w, h=r.uniform(9.5, 14), wall=cols[k % 6], seed=900 + k)
        if r.random() < 0.6:
            for fl in (1, 2):
                box((w - 0.5, 0.06, 0.9), (o[0] + cx, o[1] + 4.1, fl * 3.3 + 1.05), IRON, bevel=0)  # lan can sắt
    # nhà nạn nhân (x -2.2..2.2)
    hx, hy = o[0], o[1] + 5.0
    box((4.36, 6, 10.2), (hx, hy + 3, 5.1), (0.6, 0.58, 0.52), bevel=0.02)
    box((3.6, 0.1, 2.9), (hx, hy - 0.03, 1.45), (0.16, 0.17, 0.19), bevel=0)  # cửa sắt xếp
    for q in range(12):
        box((0.04, 0.12, 2.8), (hx - 1.7 + q * 0.31, hy - 0.08, 1.45), (0.3, 0.3, 0.32), bevel=0)
    box((4.0, 1.0, 0.14), (hx, hy - 0.5, 3.3), (0.42, 0.42, 0.42), bevel=0)  # ban công tầng 2
    box((4.0, 0.06, 0.9), (hx, hy - 0.98, 3.8), IRON, bevel=0)
    box((4.0, 1.0, 0.14), (hx, hy - 0.5, 6.6), (0.42, 0.42, 0.42), bevel=0)
    box((2.6, 0.08, 1.6), (hx, hy - 0.02, 8.2), WIN_D, bevel=0)  # cửa sổ tầng 3
    for k in range(-4, 5):
        pole(o, k * 8.0 + 4.0, 2.9, 8.5, wires_to=k * 8.0 + 12.0)
    for k in range(5):
        cyl(0.02, 20, (o[0] + r.uniform(-6, 6), o[1] + 3.4 + k * 0.15, 6.8 + k * 0.25), (0.05, 0.05, 0.05), rot=(0, math.pi / 2 + r.uniform(-0.08, 0.08), 0.2), verts=4)
    moto(o, -5.6, 3.6, face=1, col=(0.2, 0.25, 0.45))
    moto(o, 5.2, 3.7, face=-1, col=(0.5, 0.5, 0.52))
    col = cur_coll()
    var = {nm: Group('ng_' + nm, col) for nm in ('win', 'chay', 'khoi', 'tro', 'truck', 'tape', 'lamps', 'lit')}
    with var['win']:
        box((3.0, 0.08, 1.9), (hx, hy - 0.02, 4.9), (0.9, 0.72, 0.4), bevel=0)
    with var['chay']:
        box((3.0, 0.08, 1.9), (hx, hy - 0.02, 4.9), FIRE2, bevel=0)
        box((3.0, 0.08, 1.4), (hx, hy - 0.02, 8.2), FIRE, bevel=0)
        for q in range(30):
            sphere(0.1 + r.uniform(0, 0.08), (hx - 1.4 + r.uniform(0, 2.8), hy - 0.15, 5.7 + r.uniform(0, 1.0)), FIRE if q % 2 else FIRE2, scale=(0.8, 0.5, 1.5))
    with var['khoi']:
        box((3.0, 0.08, 1.9), (hx, hy - 0.02, 4.9), (0.03, 0.03, 0.03), bevel=0)
        box((3.6, 0.04, 3.0), (hx, hy - 0.05, 5.3), (0.16, 0.15, 0.14), bevel=0)
    with var['tro']:
        box((3.0, 0.08, 1.9), (hx, hy - 0.02, 4.9), (0.02, 0.02, 0.02), bevel=0)
        box((4.2, 0.04, 3.4), (hx, hy - 0.05, 5.4), (0.12, 0.11, 0.1), bevel=0)
        box((3.0, 0.04, 1.6), (hx, hy - 0.06, 8.2), (0.14, 0.13, 0.12), bevel=0)
    with var['truck']:
        box((5.5, 2.3, 2.4), (o[0] - 7.8, o[1] + 1.9, 1.5), (0.75, 0.08, 0.06), bevel=0.1)
        box((1.8, 2.3, 1.6), (o[0] - 4.4, o[1] + 1.9, 1.2), (0.78, 0.1, 0.08), bevel=0.1)
        box((0.1, 2.0, 0.9), (o[0] - 3.5, o[1] + 1.9, 1.6), (0.15, 0.2, 0.25), bevel=0)
        for wx in (-9.6, -6.6, -4.4):
            cyl(0.5, 0.35, (o[0] + wx, o[1] + 0.75, 0.5), (0.05, 0.05, 0.05), rot=(math.pi / 2, 0, 0), verts=14)
        sphere(0.2, (o[0] - 4.6, o[1] + 1.9, 2.1), (0.2, 0.45, 1.0))
        cyl(0.06, 5.0, (o[0] - 7.8, o[1] + 1.9, 2.9), (0.7, 0.7, 0.7), rot=(0, math.pi / 2, 0), verts=6)  # thang
    with var['tape']:
        tape(o, -2.6, 2.6, 2.4, 1.0)
    lamp_pts = [(o[0] - 2.8, o[1] + 2.4, 2.4), (o[0] + 2.9, o[1] + 2.6, 2.4)]
    with var['lamps']:
        for qx, qy, qz in lamp_pts:
            for a in range(3):
                cyl(0.03, 2.4, (qx + 0.3 * math.cos(a * 2.1), qy + 0.3 * math.sin(a * 2.1), 1.15), IRON, rot=(0.12 * math.sin(a * 2.1), -0.12 * math.cos(a * 2.1), 0), verts=5)
            box((0.6, 0.3, 0.4), (qx, qy, qz), (0.1, 0.1, 0.1), bevel=0.04)
            box((0.5, 0.05, 0.3), (qx, qy + 0.17, qz), LAMP, bevel=0)
    with var['lit']:
        for k in range(-4, 5, 2):
            sphere(0.14, (o[0] + k * 4.0 + 1.0, o[1] + 4.2, 3.0), LAMP)

    def dyn(opts, lt, dur):
        tod = opts.get('tod', 'dem')
        night = tod in ('dem', 'dusk')
        f = opts.get('fire')
        var['win'].show(f is None and night); var['chay'].show(f == 'chay'); var['khoi'].show(f == 'khoi'); var['tro'].show(f == 'tro')
        var['truck'].show(bool(opts.get('truck'))); var['tape'].show(bool(opts.get('tape'))); var['lamps'].show(bool(opts.get('lamps')))
        var['lit'].show(night)
        hot = [(hx, hy - 0.4, 5.4)] if f in ('chay', 'khoi') else []
        bg = {'dem': (0.02, 0.025, 0.05), 'dusk': (0.2, 0.18, 0.26), 'sang': (0.46, 0.5, 0.56)}.get(tod, (0.5, 0.46, 0.42))
        if night:
            if f == 'chay':
                lp = (hx, hy - 0.6, 5.0)
            elif opts.get('lamps'):
                lp = lamp_pts[1]
            else:
                lp = (o[0] + 5.0, o[1] + 4.2, 3.0)
            return dict(kind='lamp', bg=bg, light=lp, dark=True, hot=hot)
        return dict(kind='sun', bg=bg, light=(o[0] + 30, o[1] - 10, 22), dark=False, hot=hot)
    return dict(stage_y=1.2, floor_z=0.0, cam=(o[0], o[1] - 7.6, 2.3), look=(o[0], o[1] + 4.5, 2.6), dyn=dyn)


def tang2_3(o, coll):
    """tầng 2 nhà ống sau đám cháy: tường ám muội đen loang, trần đen, khung giường sắt cháy trơ (không đệm, không người), tủ kính phòng
    khách (khung gỗ cháy, ô kính mờ), đống tro xám trên nền, cửa sổ ra ngõ. opts: tod den|sang, clean (phòng nguyên vẹn trước khi cháy:
    tường vàng nhạt, giường có đệm chăn, tủ kính sáng – cho cảnh tái hiện), tape, marks, lamps (đèn khám nghiệm), sieve (cái sàng + khay tro)."""
    box((22, 14, 0.2), (o[0], o[1] + 2, -0.1), (0.4, 0.37, 0.33), bevel=0)
    col = cur_coll()
    var = {nm: Group('t2_' + nm, col) for nm in ('burn', 'clean', 'tape', 'marks', 'lamps', 'sieve', 'day')}
    bx, by = o[0] + 4.4, o[1] + 4.0
    kx, ky = o[0] - 3.6, o[1] + 5.3
    wx = o[0] + 0.4
    r = random.Random(71)
    with var['burn']:
        box((22, 0.3, 6.0), (o[0], o[1] + 6.2, 3.0), (0.2, 0.19, 0.18), bevel=0)
        box((0.3, 14, 6.0), (o[0] - 8.5, o[1] + 2, 3.0), (0.17, 0.16, 0.15), bevel=0)
        box((22, 14, 0.3), (o[0], o[1] + 2, 6.1), CHAR, bevel=0)
        for k in range(9):
            box((r.uniform(1.0, 3.5), 0.04, r.uniform(1.0, 3.0)), (o[0] + r.uniform(-7, 8), o[1] + 6.03, r.uniform(2.5, 5.0)), CHAR, bevel=0)  # vệt muội
        for sx in (-1, 1):  # khung giường sắt trơ
            box((0.1, 4.2, 0.1), (bx + sx * 1.6, by, 0.7), (0.12, 0.1, 0.09), bevel=0)
        for sy in (-1, 1):
            box((3.3, 0.1, 0.1), (bx, by + sy * 2.05, 0.7), (0.12, 0.1, 0.09), bevel=0)
        for sx in (-1, 1):
            for sy in (-1, 1):
                box((0.1, 0.1, 0.7), (bx + sx * 1.6, by + sy * 2.05, 0.35), (0.12, 0.1, 0.09), bevel=0)
        box((3.3, 0.1, 1.2), (bx, by + 2.1, 1.0), (0.1, 0.09, 0.08), bevel=0)
        for k in range(12):
            sphere(r.uniform(0.3, 0.7), (o[0] + r.uniform(-6, 6.5), o[1] + r.uniform(1.8, 5.2), 0.02), ASH if k % 3 else CHAR, scale=(1.4, 1.0, 0.18))
        box((2.2, 1.0, 3.6), (kx, ky, 1.8), (0.14, 0.11, 0.09), bevel=0.03)  # tủ kính cháy
        for q in range(3):
            box((2.0, 0.05, 0.95), (kx, ky - 0.52, 0.7 + q * 1.15), (0.34, 0.38, 0.4), bevel=0)
        box((2.6, 0.12, 2.0), (wx, o[1] + 6.02, 3.3), (0.03, 0.03, 0.04), bevel=0)
    with var['clean']:
        box((22, 0.3, 6.0), (o[0], o[1] + 6.2, 3.0), (0.7, 0.64, 0.5), bevel=0)
        box((0.3, 14, 6.0), (o[0] - 8.5, o[1] + 2, 3.0), (0.64, 0.58, 0.46), bevel=0)
        box((22, 14, 0.3), (o[0], o[1] + 2, 6.1), (0.55, 0.52, 0.46), bevel=0)
        box((3.4, 4.2, 0.6), (bx, by, 0.6), WOOD, bevel=0.04)
        box((3.2, 4.0, 0.25), (bx, by, 1.0), (0.82, 0.78, 0.72), bevel=0.05)
        box((2.6, 1.6, 0.25), (bx + 0.2, by + 0.6, 1.2), (0.55, 0.42, 0.5), bevel=0.1, rot=(0, 0, 0.2))
        box((3.4, 0.2, 1.4), (bx, by + 2.1, 1.0), WOOD_D, bevel=0.03)
        box((2.2, 1.0, 3.6), (kx, ky, 1.8), WOOD, bevel=0.03)
        for q in range(3):
            box((2.0, 0.05, 0.95), (kx, ky - 0.52, 0.7 + q * 1.15), (0.7, 0.8, 0.84), bevel=0)
            for j in range(3):
                box((0.35, 0.3, 0.3), (kx - 0.6 + j * 0.6, ky - 0.2, 0.55 + q * 1.15), ((0.8, 0.7, 0.3), (0.5, 0.2, 0.2), (0.3, 0.4, 0.6))[j], bevel=0.02)
        box((2.6, 0.12, 2.0), (wx, o[1] + 6.02, 3.3), (0.1, 0.12, 0.16), bevel=0)
        box((1.8, 1.0, 0.8), (o[0] + 0.2, o[1] + 4.6, 0.4), WOOD_D, bevel=0.03)
    for q in range(7):
        box((0.06, 0.14, 2.0), (wx - 1.1 + q * 0.37, o[1] + 5.95, 3.3), IRON, bevel=0)
    with var['tape']:
        tape(o, -8.0, -5.6, 0.4, 1.1)
    with var['marks']:
        for xx, yy in ((-3.6, 4.2), (3.0, 2.6), (0.4, 3.4)):
            marker(o, xx, yy)
    lamp_pts = [(o[0] - 1.5, o[1] + 1.2, 2.4), (o[0] + 6.5, o[1] + 1.6, 2.4)]
    with var['lamps']:
        for qx, qy, qz in lamp_pts:
            for a in range(3):
                cyl(0.03, 2.4, (qx + 0.3 * math.cos(a * 2.1), qy + 0.3 * math.sin(a * 2.1), 1.15), IRON, rot=(0.12 * math.sin(a * 2.1), -0.12 * math.cos(a * 2.1), 0), verts=5)
            box((0.6, 0.3, 0.4), (qx, qy, qz), (0.1, 0.1, 0.1), bevel=0.04)
            box((0.5, 0.05, 0.3), (qx, qy + 0.17, qz), LAMP, bevel=0)
    with var['sieve']:
        cyl(0.75, 0.2, (o[0] - 0.6, o[1] + 2.2, 0.15), (0.5, 0.42, 0.28), verts=20)
        cyl(0.66, 0.05, (o[0] - 0.6, o[1] + 2.2, 0.26), (0.2, 0.19, 0.18), verts=20)
        box((1.2, 0.8, 0.2), (o[0] + 1.2, o[1] + 2.0, 0.1), (0.55, 0.56, 0.58), bevel=0.02)
        sphere(0.4, (o[0] + 1.2, o[1] + 2.0, 0.2), ASH, scale=(1.2, 0.8, 0.3))
    bulb = (o[0] + 0.5, o[1] + 3.0, 4.6)
    with var['day']:
        box((2.4, 0.08, 1.8), (wx, o[1] + 6.06, 3.3), (0.85, 0.86, 0.8), bevel=0)

    def dyn(opts, lt, dur):
        tod = opts.get('tod', 'den')
        cl = bool(opts.get('clean'))
        var['burn'].show(not cl); var['clean'].show(cl)
        var['tape'].show(bool(opts.get('tape'))); var['marks'].show(bool(opts.get('marks')))
        var['lamps'].show(bool(opts.get('lamps'))); var['sieve'].show(bool(opts.get('sieve'))); var['day'].show(tod == 'sang')
        if tod == 'sang':
            return dict(kind='window', bg=(0.3, 0.32, 0.34), light=(wx, o[1] + 5.9, 3.3), dark=False, hot=[])
        lp = lamp_pts[1] if opts.get('lamps') else bulb
        return dict(kind='lamp', bg=(0.03, 0.03, 0.04), light=lp, dark=True, hot=[])
    return dict(stage_y=1.2, floor_z=0.0, cam=(o[0], o[1] - 7.4, 2.4), look=(o[0], o[1] + 3.6, 1.8), dyn=dyn)


def khach_san3(o, coll):
    """sảnh khách sạn ban ngày: sàn đá ô cờ, tường ốp gỗ, quầy lễ tân dài, ba đồng hồ tròn trên tường, cột tròn, sofa, chậu cây, cửa thang máy,
    đèn chùm. opts: tod ngay."""
    box((26, 16, 0.2), (o[0], o[1] + 3, -0.1), (0.5, 0.48, 0.45), bevel=0)
    for i in range(-13, 14):
        for j in range(-4, 11):
            if (i + j) % 2 == 0:
                box((0.98, 0.98, 0.01), (o[0] + i, o[1] + j, 0.005), (0.62, 0.6, 0.56), bevel=0)
    box((26, 0.3, 7.0), (o[0], o[1] + 7.2, 3.5), (0.5, 0.36, 0.24), bevel=0)
    for k in range(-6, 7):
        box((0.06, 0.05, 7.0), (o[0] + k * 2.0, o[1] + 7.04, 3.5), (0.38, 0.26, 0.16), bevel=0)
    box((26, 16, 0.3), (o[0], o[1] + 3, 7.1), (0.62, 0.6, 0.56), bevel=0)
    box((7.0, 1.4, 1.4), (o[0] - 2.5, o[1] + 5.6, 0.7), (0.42, 0.28, 0.18), bevel=0.05)  # quầy
    box((7.2, 1.6, 0.1), (o[0] - 2.5, o[1] + 5.6, 1.45), (0.78, 0.74, 0.68), bevel=0.02)
    for q in range(3):
        cyl(0.42, 0.08, (o[0] - 4.5 + q * 2.0, o[1] + 7.0, 4.3), (0.85, 0.84, 0.8), rot=(math.pi / 2, 0, 0), verts=20)
        cyl(0.36, 0.09, (o[0] - 4.5 + q * 2.0, o[1] + 6.98, 4.3), (0.96, 0.95, 0.9), rot=(math.pi / 2, 0, 0), verts=20)
    for xx in (-7.5, 6.0):
        cyl(0.45, 7.0, (o[0] + xx, o[1] + 4.0, 3.5), (0.72, 0.7, 0.65), verts=16)
    box((3.4, 1.2, 0.7), (o[0] + 4.2, o[1] + 4.6, 0.45), (0.25, 0.3, 0.36), bevel=0.15)  # sofa
    box((3.4, 0.4, 1.3), (o[0] + 4.2, o[1] + 5.2, 0.8), (0.25, 0.3, 0.36), bevel=0.15)
    for xx in (-9.0, 8.4):
        cyl(0.4, 0.8, (o[0] + xx, o[1] + 5.6, 0.4), (0.5, 0.3, 0.2), verts=12)
        sphere(0.9, (o[0] + xx, o[1] + 5.6, 1.6), (0.14, 0.28, 0.16), scale=(1, 1, 1.4))
    for xx in (1.6, 3.6):
        box((1.6, 0.1, 4.0), (o[0] + xx + 6.5, o[1] + 7.0, 2.0), (0.6, 0.62, 0.64), bevel=0)
    box((0.08, 0.1, 4.0), (o[0] + 9.1, o[1] + 6.96, 2.0), (0.3, 0.3, 0.3), bevel=0)
    lamp = (o[0], o[1] + 3.5, 6.2)
    for q in range(8):
        a = q / 8 * 6.283
        sphere(0.16, (lamp[0] + 0.9 * math.cos(a), lamp[1] + 0.9 * math.sin(a), 6.2), LAMP)
    cyl(0.5, 0.2, (lamp[0], lamp[1], 6.6), (0.75, 0.62, 0.3), verts=16)

    def dyn(opts, lt, dur):
        return dict(kind='lamp', bg=(0.2, 0.18, 0.16), light=lamp, dark=False, hot=[])
    return dict(stage_y=1.2, floor_z=0.0, cam=(o[0], o[1] - 7.4, 2.4), look=(o[0], o[1] + 4.0, 2.0), dyn=dyn)


def sodo_hn3(o, coll):
    """SƠ ĐỒ NHÀ ỐNG 3 TẦNG CẮT LỚP: ba mặt bằng xám đặt cạnh nhau trên bàn tối (trái tầng 1, giữa tầng 2, phải tầng 3), mỗi tầng có cầu thang
    bậc ở cùng một góc; tầng 1 cửa sắt ra ngõ; tầng 2 phòng khách (bàn nước, tủ kính) phía trước + phòng ngủ (giường) phía sau; tầng 3 phòng
    trống + đống quần áo. opts: path vao (cửa – cầu thang – phòng khách tầng 2) | ra (phòng ngủ – cầu thang – cửa, kèm lửa đỏ quanh giường) | none;
    fire (hiện lửa dù path khác)."""
    box((40, 30, 0.2), (o[0], o[1] + 8, -0.1), (0.06, 0.065, 0.075), bevel=0)
    box((14.2, 11.0, 0.3), (o[0], o[1] + 7.0, 0.15), (0.16, 0.17, 0.19), bevel=0.05)
    G1, WL = (0.5, 0.52, 0.55), (0.66, 0.68, 0.7)
    z0 = 0.3
    fx = (-4.6, 0.0, 4.6)

    def wall(x0, y0, x1, y1, hh=0.9):
        L = math.hypot(x1 - x0, y1 - y0)
        box((L, 0.12, hh), (o[0] + (x0 + x1) / 2, o[1] + (y0 + y1) / 2, z0 + hh / 2), WL, bevel=0, rot=(0, 0, math.atan2(y1 - y0, x1 - x0)))
    for i, cx in enumerate(fx):
        box((3.8, 8.6, 0.04), (o[0] + cx, o[1] + 7.0, z0 + 0.02), G1, bevel=0)
        wall(cx - 1.9, 2.7, cx - 1.9, 11.3); wall(cx + 1.9, 2.7, cx + 1.9, 11.3); wall(cx - 1.9, 11.3, cx + 1.9, 11.3)
        if i == 0:
            wall(cx - 1.9, 2.7, cx - 0.9, 2.7); wall(cx + 0.9, 2.7, cx + 1.9, 2.7)  # cửa trước
        else:
            wall(cx - 1.9, 2.7, cx + 1.9, 2.7)
        for q in range(6):  # cầu thang góc trái sau
            box((1.0, 0.42, 0.1 + q * 0.12), (o[0] + cx - 1.3, o[1] + 8.2 + q * 0.42, z0 + 0.05 + q * 0.06), (0.36, 0.38, 0.41), bevel=0)
    # tầng 2: vách giữa khách | ngủ
    wall(fx[1] - 0.6, 7.2, fx[1] + 1.9, 7.2)
    box((1.4, 0.8, 0.35), (o[0] + 0.5, o[1] + 4.6, z0 + 0.2), (0.35, 0.27, 0.2), bevel=0.02)       # bàn nước
    box((0.8, 0.35, 1.0), (o[0] - 1.3, o[1] + 5.6, z0 + 0.5), (0.3, 0.4, 0.45), bevel=0.02)        # tủ kính
    box((1.5, 2.0, 0.35), (o[0] + 0.9, o[1] + 9.4, z0 + 0.2), (0.45, 0.35, 0.25), bevel=0.02)       # giường
    box((1.6, 1.2, 0.25), (o[0] + 4.9, o[1] + 6.0, z0 + 0.13), (0.42, 0.4, 0.5), bevel=0.05)        # quần áo tầng 3
    col = cur_coll()
    gf = Group('sh_fire', col)
    with gf:
        rr = random.Random(5)
        for k in range(16):
            a = k / 16 * 6.283
            cone(0.16, 0.0, 0.7 + rr.uniform(0, 0.5), (o[0] + 0.9 + 1.2 * math.cos(a), o[1] + 9.4 + 1.5 * math.sin(a), z0 + 0.5), FIRE if k % 2 else RED)
        for k in range(6):
            cone(0.14, 0.0, 0.6, (o[0] + 4.9 + rr.uniform(-0.7, 0.7), o[1] + 6.0 + rr.uniform(-0.5, 0.5), z0 + 0.5), FIRE)
    P = lambda L: [(o[0] + x, o[1] + y) for x, y in L]
    routes, gr = {}, {}
    for nm, pts in (('vao', [(-4.6, 1.2), (-4.6, 3.6), (-3.6, 6.0), (-3.9, 8.2), (-3.9, 10.2), (-1.3, 10.2), (-1.3, 8.2), (-0.6, 6.4), (0.4, 5.4)]),
                    ('ra', [(0.9, 8.4), (-0.6, 7.6), (-1.3, 9.0), (-1.3, 10.4), (-3.9, 10.4), (-3.9, 8.2), (-4.2, 5.2), (-4.6, 3.0), (-4.6, 1.2)])):
        gr[nm] = Group('sh_r_' + nm, col)
        with gr[nm]:
            routes[nm] = dashes(P(pts), z=z0 + 0.1)
            routes[nm + '_h'] = cyl(0.22, 0.06, (0, 0, z0 + 0.11), RED, verts=3)
    cyl(0.012, 3.0, (o[0], o[1] + 6.0, 9.5), IRON)
    cyl(0.9, 0.5, (o[0], o[1] + 6.0, 8.0), (0.12, 0.12, 0.13))
    cyl(0.4, 0.08, (o[0], o[1] + 6.0, 7.74), LAMP)

    def dyn(opts, lt, dur):
        pth = opts.get('path', 'vao')
        for nm in gr:
            gr[nm].show(nm == pth)
        if pth in routes:
            reveal(routes[pth], lt / max(0.8, 0.75 * dur), routes[pth + '_h'])
        gf.show(pth == 'ra' or bool(opts.get('fire')))
        return dict(kind='lamp', bg=(0.02, 0.022, 0.03), light=(o[0], o[1] + 6.0, 7.7), dark=True, hot=[])
    return dict(stage_y=2.3, floor_z=0.0, cam=(o[0], o[1] - 2.2, 12.0), look=(o[0], o[1] + 6.4, 1.6), dyn=dyn)


def bando_hn3(o, coll):
    """SA BÀN TỐI một góc nội thành Hà Nội (giản lược, không phải bản đồ chính xác): đế xám, lưới phố sáng mờ, một hồ nước, đường tàu,
    ghim ngõ chùa Liên Phái (giữa), đầu phố Trương Định, khu Đền Lừ, khách sạn. Đường đỏ nét đứt hiện dần.
    opts: route den (từ xa – đầu phố Trương Định – ngõ) | dl (ngõ – khu Đền Lừ) | ks (khách sạn) | none."""
    box((40, 30, 0.2), (o[0], o[1] + 8, -0.1), (0.05, 0.055, 0.065), bevel=0)
    box((13.0, 12.6, 0.46), (o[0], o[1] + 7.0, 0.23), MAPG, bevel=0.04)
    zt = 0.48
    r = random.Random(12)
    for k in range(-6, 7):
        box((0.06 if k % 3 else 0.16, 12.6, 0.01), (o[0] + k * 1.0 + r.uniform(-0.2, 0.2), o[1] + 7.0, zt), (0.34, 0.36, 0.38), bevel=0, rot=(0, 0, r.uniform(-0.05, 0.05)))
        box((13.0, 0.06 if k % 3 else 0.16, 0.01), (o[0], o[1] + 7.0 + k * 1.0 + r.uniform(-0.2, 0.2), zt), (0.34, 0.36, 0.38), bevel=0, rot=(0, 0, r.uniform(-0.05, 0.05)))
    sphere(1.3, (o[0] - 3.2, o[1] + 10.0, zt - 0.05), SEA, scale=(1.4, 1.0, 0.05))   # hồ
    box((0.14, 12.6, 0.02), (o[0] - 1.0, o[1] + 7.0, zt + 0.01), (0.5, 0.42, 0.3), bevel=0, rot=(0, 0, 0.18))  # đường tàu
    for k in range(40):  # khối nhà thấp
        sphere(0.18, (o[0] + r.uniform(-6.2, 6.2), o[1] + r.uniform(1.0, 13.0), zt), (0.3, 0.31, 0.33), scale=(1.2, 1.0, 1.0 + r.uniform(0, 1.5)))
    PIN = {'ngo': (0.2, 7.2), 'td': (0.9, 5.2), 'dl': (3.6, 4.0), 'ks': (-3.8, 8.6)}
    for key, (x, y) in PIN.items():
        cyl(0.05, 0.9, (o[0] + x, o[1] + y, zt + 0.45), (0.8, 0.8, 0.78), verts=8)
        sphere(0.2, (o[0] + x, o[1] + y, zt + 0.95), RED if key == 'ngo' else (0.9, 0.75, 0.2))
        cyl(0.32, 0.03, (o[0] + x, o[1] + y, zt + 0.01), RED, verts=20)
    col = cur_coll()
    gr, routes = {}, {}
    for nm, pts in (('den', [(-5.5, 2.0), (-2.5, 3.4), (0.9, 5.2), (0.6, 6.4), (0.2, 7.2)]), ('dl', [(0.2, 7.2), (1.6, 6.0), (2.8, 4.6), (3.6, 4.0)]),
                    ('ks', [(-5.8, 11.5), (-4.6, 9.6), (-3.8, 8.6)])):
        gr[nm] = Group('bh_' + nm, col)
        with gr[nm]:
            routes[nm] = dashes([(o[0] + x, o[1] + y) for x, y in pts], z=zt + 0.05, step=0.36, L=0.2, Wd=0.12)
            routes[nm + '_h'] = cyl(0.2, 0.05, (0, 0, zt + 0.06), RED, verts=3)
    cyl(0.012, 3.0, (o[0], o[1] + 6.0, 9.5), IRON)
    cyl(0.9, 0.5, (o[0], o[1] + 6.0, 8.0), (0.12, 0.12, 0.13))
    cyl(0.4, 0.08, (o[0], o[1] + 6.0, 7.74), LAMP)

    def dyn(opts, lt, dur):
        rt = opts.get('route', 'den')
        for nm in gr:
            gr[nm].show(nm == rt)
        if rt in routes:
            reveal(routes[rt], lt / max(0.8, 0.75 * dur), routes[rt + '_h'])
        return dict(kind='lamp', bg=(0.02, 0.022, 0.03), light=(o[0], o[1] + 6.0, 7.7), dark=True, hot=[])
    return dict(stage_y=2.3, floor_z=0.0, cam=(o[0], o[1] - 1.6, 12.6), look=(o[0], o[1] + 6.9, 1.6), dyn=dyn)


BUILDERS.update(ngo_hn3=ngo_hn3, tang2_3=tang2_3, khach_san3=khach_san3, sodo_hn3=sodo_hn3, bando_hn3=bando_hn3)
