"""Bối cảnh 3D làng Bắc Bộ 1945 cho Liên Thiên (vẽ bằng khối, màu phẳng hợp với chibi 2D).
build(name, B): dựng cảnh. animate(tt, sh): tre đung đưa, khói bếp, trạng thái bếp theo cảnh (sh['b3']).
Sân nhà Tràng (san_tran): nhà tranh ở y≈6, sân đất y 0..4, bếp ở (2.6, 1.6), ao bên phải, đống rơm + bụi tre bên trái.
Chỗ đứng nhân vật: quanh y 0..2, x -3..4.
"""
import math
import random

import bpy

_M = {}
GROUPS = {}
SWAY, SMOKE = [], []
BEP_XY = [2.8, 1.8]


def mat(rgb):
    k = tuple(round(c, 3) for c in rgb)
    if k not in _M:
        m = bpy.data.materials.new('m%d' % len(_M)); m.diffuse_color = (*rgb, 1); m.roughness = .8; _M[k] = m
    return _M[k]


def _fin(o, rgb, grp=None):
    o.data.materials.append(mat(rgb))
    if grp: GROUPS.setdefault(grp, []).append(o)
    return o


def box(size, loc, rgb, rot=(0, 0, 0), grp=None, bevel=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    o = bpy.context.object; o.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if bevel:
        md = o.modifiers.new('b', 'BEVEL'); md.width = bevel; md.segments = 2
    return _fin(o, rgb, grp)


def cyl(r, d, loc, rgb, rot=(0, 0, 0), grp=None, v=16):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=d, location=loc, rotation=rot, vertices=v)
    return _fin(bpy.context.object, rgb, grp)


def cone(r1, r2, d, loc, rgb, rot=(0, 0, 0), grp=None, v=20):
    bpy.ops.mesh.primitive_cone_add(radius1=r1, radius2=r2, depth=d, location=loc, rotation=rot, vertices=v)
    return _fin(bpy.context.object, rgb, grp)


def ball(r, loc, rgb, scale=(1, 1, 1), grp=None, smooth=True):
    bpy.ops.mesh.primitive_ico_sphere_add(radius=r, location=loc, subdivisions=2)
    o = bpy.context.object; o.scale = scale
    if smooth: bpy.ops.object.shade_smooth()
    return _fin(o, rgb, grp)


# ---------- bảng màu (khớp tông vv_chibi) ----------
DAT = (.66, .52, .34); DAT2 = (.58, .44, .28); TUONG = (.78, .66, .47); TRANH = (.80, .64, .30); TRANH2 = (.70, .54, .24)
GO = (.42, .28, .16); GO2 = (.30, .20, .12); TRE = (.52, .62, .28); LA = (.34, .54, .24); LA2 = (.27, .46, .20); LA3 = (.44, .62, .30)
NUOC = (.38, .58, .56); SET = (.62, .36, .22); SET2 = (.50, .28, .17); DEN = (.12, .09, .07); RAM = (.86, .72, .38); DA = (.55, .52, .48)


def nha_tranh(x, y, w=8.0, d=4.2, h=2.1):
    box((w, d, h), (x, y, h / 2), TUONG)
    box((w + .1, d + .1, .25), (x, y, .12), DAT2)                       # chân tường
    box((1.3, .12, 1.75), (x - .8, y - d / 2 - .02, .88), DEN)          # cửa
    box((1.5, .16, 1.9), (x - .8, y - d / 2 - .03, .95), GO, )          # khung cửa (sau cửa tối – viền)
    box((1.3, .14, 1.75), (x - .8, y - d / 2 - .05, .88), DEN)
    for wx in (x + 1.6, x + 3.0):                                     # cửa sổ chấn song tre
        box((.9, .14, .7), (wx, y - d / 2 - .03, 1.35), DEN)
        for k in range(4):
            cyl(.03, .7, (wx - .3 + k * .2, y - d / 2 - .08, 1.35), TRE)
    for px in (x - w / 2 + .3, x - 2.2, x + .6, x + w / 2 - .3):       # cột hiên
        cyl(.09, 2.2, (px, y - d / 2 - 1.0, 1.1), GO)
    # mái tranh 2 mái + hiên
    s = math.atan2(1.7, d / 2 + 1.3)
    L = math.hypot(1.7, d / 2 + 1.3)
    for sg in (-1, 1):
        box((w + 1.4, L + .3, .32), (x, y + sg * (d / 2 + 1.3) / 2, h + .85), TRANH, rot=(-sg * s, 0, 0), bevel=.08)
        box((w + 1.45, .2, .2), (x, y + sg * (d / 2 + 1.35), h + .02), TRANH2, bevel=.05)
    box((w + 1.2, .3, .28), (x, y, h + 1.72), TRANH2, bevel=.08)        # nóc
    for gx in (x - w / 2 - .55, x + w / 2 + .55):                       # đầu hồi
        box((.18, d + 1.0, 1.4), (gx, y, h + .55), TUONG)


def bui_tre(x, y, n=9, hmax=7.5, seed=1):
    rnd = random.Random(seed)
    for i in range(n):
        a = rnd.uniform(0, 6.28); rr = rnd.uniform(0, .9)
        hx, hy = x + rr * math.cos(a), y + rr * math.sin(a)
        hh = rnd.uniform(.6, 1.0) * hmax; tilt = rnd.uniform(-.2, .2)
        cyl(.07, hh, (hx + math.sin(tilt) * hh / 2, hy, hh / 2), TRE, rot=(0, tilt, 0), v=8)
    for i in range(7):
        a = rnd.uniform(0, 6.28); rr = rnd.uniform(.3, 1.6)
        o = ball(rnd.uniform(.9, 1.5), (x + rr * math.cos(a), y + rr * math.sin(a), rnd.uniform(.55, .95) * hmax),
                 rnd.choice((LA, LA2, LA3)), scale=(1.2, 1.0, .8))
        SWAY.append((o, o.location.copy(), rnd.uniform(0, 6.28)))


def cay(x, y, h=4.5, r=1.8, seed=2):
    rnd = random.Random(seed)
    cyl(.18, h, (x, y, h / 2), GO2, v=10)
    for i in range(4):
        o = ball(r * rnd.uniform(.7, 1.0), (x + rnd.uniform(-.8, .8), y + rnd.uniform(-.5, .5), h + rnd.uniform(-.3, .8)), rnd.choice((LA, LA2)), scale=(1.1, 1.1, .85))
        SWAY.append((o, o.location.copy(), rnd.uniform(0, 6.28)))


def dong_rom(x, y):
    cyl(.9, 1.2, (x, y, .6), RAM, v=20)
    cone(.95, .05, 1.5, (x, y, 1.95), RAM)
    cyl(.05, 3.6, (x, y, 1.8), GO2, v=6)


def ao(x, y, r=3.0):
    cyl(r + .35, .08, (x, y, .03), DAT2, v=40)
    cyl(r, .1, (x, y, .05), NUOC, v=40)
    for i in range(6):
        a = i * 1.05; cyl(.03, .9, (x + (r + .1) * math.cos(a), y + (r + .1) * math.sin(a), .45), LA3, v=6)


def bep(x, y):
    BEP_XY[:] = [x, y]
    """4 trạng thái: ba_hon (3 hòn đá, nồi), dap (đất sét đang đắp dở), xong (bếp đất kín, cửa gió dưới), khoi (bếp xong + khói ít)"""
    for k, (dx, dy) in enumerate(((-.28, -.15), (.28, -.15), (0, .25))):
        ball(.17, (x + dx - 1.6, y + dy, .14), DA, scale=(1, 1, .8), grp='ba_hon', smooth=False)
    cyl(.34, .38, (x - 1.6, y, .48), DEN, grp='ba_hon')
    for k in range(5): cyl(.04, .7, (x - 1.6 - .1 + k * .05, y - .45, .06), GO, rot=(1.45, 0, .2 * k), grp='ba_hon', v=6)
    # đắp dở: khối thấp + vòng đất, đống đất sét bên cạnh
    box((1.0, .8, .32), (x, y, .16), SET2, grp='dap', bevel=.1)
    cyl(.38, .28, (x, y, .45), SET, grp='dap')
    ball(.35, (x + .9, y - .3, .1), SET2, scale=(1.3, 1, .5), grp='dap')
    ball(.22, (x + 1.25, y + .1, .06), RAM, scale=(1.4, 1, .4), grp='dap')
    # xong: thân bếp kín, lòng nồi khít, cửa gió dưới, cửa củi trước
    for g in ('xong', 'khoi'):
        box((1.05, .85, .62), (x, y, .31), SET, grp=g, bevel=.12)
        box((.42, .1, .26), (x, y - .43, .26), DEN, grp=g)
        box((.26, .1, .1), (x + .32, y - .43, .07), DEN, grp=g)
        cyl(.36, .3, (x, y, .74), DEN, grp=g)
        cyl(.4, .06, (x, y, .63), SET2, grp=g)
    for i in range(10):
        o = ball(.08, (x, y, 1.0), (.95, .95, .93), grp='khoi')
        SMOKE.append((o, i))


def build(name, B):
    GROUPS.clear(); SWAY.clear(); SMOKE.clear(); WHEELS.clear(); BULBS.clear()
    box((90, 90, .2), (0, 10, -.1), DAT)
    box((14, 6, .02), (0, 1.6, .005), (.74, .60, .40))                  # sân nện (sáng hơn đất)
    rnd = random.Random(7)
    for i in range(260):                                                # cỏ lún phún ngoài sân
        gx, gy = rnd.uniform(-22, 22), rnd.uniform(-14, 20)
        if -7.2 < gx < 7.2 and -1.5 < gy < 4.7: continue
        cone(rnd.uniform(.08, .16), .01, rnd.uniform(.15, .35), (gx, gy, .1), rnd.choice((LA3, (.50, .66, .30), LA)), v=5)
    for i in range(40):                                                 # đá sỏi
        ball(rnd.uniform(.05, .12), (rnd.uniform(-8, 8), rnd.uniform(-3, 5), .02), DA, scale=(1.3, 1, .5), smooth=False)

    # nền xa: ruộng + luỹ tre làng + núi mờ
    box((90, 30, .02), (0, 34, .01), (.55, .62, .32))
    for i in range(14):
        bui_tre(-26 + i * 4.2, 22 + (i % 3), n=5, hmax=8, seed=10 + i)
    for i in range(5):
        ball(12, (-40 + i * 20, 80, -2), (.56, .66, .70), scale=(1.6, 1, .5), smooth=True)
    if build_extra(name, B): return
    if name == 'san_tran':
        nha_tranh(-.5, 6.4)
        bui_tre(-8.5, 3.5, seed=3); bui_tre(-10.5, 8, seed=4); cay(7.5, 9.0, seed=5); cay(-12, 12, seed=6)
        dong_rom(-5.2, 3.2)
        ao(8.6, 2.6, 2.6)
        bep(*B.get('bep_xy', (2.8, 1.8)))
        for i in range(8):                                              # hàng rào tre góc trái trước sân (không che chỗ đứng)
            cyl(.04, 1.0, (-11.5 + i * .9, -3.8, .5), TRE, v=6)
        box((6.4, .05, .05), (-8.3, -3.8, .8), TRE); box((6.4, .05, .05), (-8.3, -3.8, .35), TRE)
        for i in range(6):                                              # cây phía ngoài (cảnh quay ngược)
            cay(-16 + i * 7, -16 - (i % 2) * 3, h=4 + i % 3, seed=20 + i)
        bui_tre(-12, -9, seed=30); bui_tre(12, -10, seed=31)
        # chum nước, chổi, rổ treo hiên
        cyl(.35, .7, (-4.2, 3.6, .35), SET2, v=18); cyl(.3, .05, (-4.2, 3.6, .72), DEN, v=18)
        cyl(.33, .12, (1.4, 3.7, 1.5), (.72, .58, .30), v=18)


_state = {}


def animate(tt, sh):
    for o, base, ph in SWAY:
        o.location.x = base.x + .05 * math.sin(tt * 1.3 + ph); o.location.y = base.y + .03 * math.cos(tt * 1.1 + ph)
    b3 = (sh or {}).get('b3', {})
    animate_extra(tt, b3)
    st = b3.get('bep', 'ba_hon')
    if _state.get('bep') != st:
        on = {'ba_hon': ('ba_hon',), 'dap': ('ba_hon', 'dap'), 'xong': ('xong',), 'khoi': ('xong', 'khoi')}.get(st, ())
        for g, objs in GROUPS.items():
            for o in objs: o.hide_render = g not in on
        _state['bep'] = st
    many = bool(b3.get('khoi_nhieu')) and st == 'ba_hon'
    show = (st == 'khoi') or many
    bx, by = BEP_XY[0] - (1.6 if st == 'ba_hon' else 0), BEP_XY[1]
    for o, i in SMOKE:
        o.hide_render = not show
        if not show: continue
        q = (tt * .35 + i / len(SMOKE)) % 1.0
        o.location = (bx + .12 * math.sin(i * 1.7 + tt) + q * .5, by + .08 * math.cos(i + tt), .9 + q * (2.6 if many else 1.5))
        sc = (.5 + q * 1.5) * (1.4 if many else 1.0); o.scale = (sc, sc * .9, sc * .8)


GACH = (.66, .34, .24); SAT = (.28, .28, .30); DONG = (.80, .52, .24); VANG = (1.0, .92, .55)
WHEELS, BULBS = [], []


def xuong_ren(x, y, w=9.0, d=5.0, h=2.6):
    """xưởng mái tranh hở mặt trước: cột tre, lò rèn, đe, bàn thợ, cuộn dây đồng, bóng đèn treo (b3 den=1 thì sáng)"""
    for px in (x - w / 2, x - w / 6, x + w / 6, x + w / 2):
        for py in (y - d / 2, y + d / 2):
            cyl(.11, h, (px, py, h / 2), GO, v=10)
    s = math.atan2(1.2, d / 2 + .6); L = math.hypot(1.2, d / 2 + .6)
    for sg in (-1, 1):
        box((w + 1.2, L + .2, .28), (x, y + sg * (d / 2 + .6) / 2, h + .6), TRANH, rot=(-sg * s, 0, 0), bevel=.06)
    box((w + 1.0, .26, .24), (x, y, h + 1.2), TRANH2, bevel=.06)
    box((w, .15, h), (x, y + d / 2, h / 2), TUONG)                          # vách sau
    box((w, d, .06), (x, y, .03), (.55, .45, .32))                         # nền xưởng
    # lò rèn gạch + ống khói + than đỏ
    box((1.3, 1.1, .9), (x - 3.0, y + 1.4, .45), GACH, bevel=.05)
    box((.9, .7, .12), (x - 3.0, y + 1.3, .92), (.95, .36, .12))
    cyl(.22, 3.2, (x - 3.0, y + 1.75, 2.4), GACH, v=12)
    # đe sắt trên gốc gỗ
    cyl(.28, .55, (x - 1.4, y + .2, .28), GO2, v=12)
    box((.7, .26, .22), (x - 1.4, y + .2, .66), SAT, bevel=.03)
    cone(.12, .02, .3, (x - .95, y + .2, .66), SAT, rot=(0, 1.57, 0), v=8)
    # bàn thợ + dụng cụ + cuộn dây đồng + nam châm
    box((2.6, .9, .08), (x + 1.6, y + 1.6, .9), GO, bevel=.02)
    for dx in (-1.2, 1.2):
        for dy in (-.35, .35): box((.08, .08, .9), (x + 1.6 + dx, y + 1.6 + dy, .45), GO2)
    for k in range(3):
        torus_(.16, .05, (x + .8 + k * .45, y + 1.5, 1.0), DONG)
    box((.3, .14, .12), (x + 2.3, y + 1.5, 1.0), (.75, .15, .12))           # nam châm đỏ
    box((.5, .35, .3), (x + 2.8, y + 1.6, 1.09), (.22, .22, .24), bevel=.02) # hộp pin
    # bóng đèn treo giữa xưởng (tắt: xám; sáng: vàng + quầng)
    cyl(.01, 1.0, (x + .4, y + .4, h - .5), DEN, v=4)
    off = ball(.13, (x + .4, y + .4, h - 1.05), (.75, .75, .72), grp='den_tat')
    on = ball(.13, (x + .4, y + .4, h - 1.05), VANG, grp='den_sang')
    BULBS.append(on)


def torus_(R, r, loc, rgb, rot=(0, 0, 0), grp=None):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, location=loc, rotation=rot, major_segments=20, minor_segments=6)
    return _fin(bpy.context.object, rgb, grp)


def guong_nuoc(x, y, r=1.6):
    """con lạch chảy NGANG (theo trục x) sau xưởng + guồng nước tre quay mặt về máy (trục quay theo y)"""
    box((34, 2.4, .04), (x + 15, y, .02), NUOC)
    for sy in (-1.35, 1.35): box((34, .3, .2), (x + 15, y + sy, .06), DAT2)
    bpy.ops.object.empty_add(location=(x, y, r + .1)); hub = bpy.context.object
    kids = [cyl(.12, 1.1, (x, y, r + .1), GO2, rot=(1.5708, 0, 0), v=10)]
    for k in range(12):
        a = k * math.pi / 6
        kids.append(box((.06, .06, r * 2), (x, y, r + .1), TRE, rot=(0, a, 0)))
        kids.append(box((.35, .9, .06), (x + r * math.sin(a), y, r + .1 + r * math.cos(a)), TRE, rot=(0, a, 0)))
    kids.append(torus_(r, .05, (x, y, r + .1), TRE, rot=(1.5708, 0, 0)))
    bpy.context.view_layer.update()
    for o in kids:
        o.parent = hub; o.matrix_parent_inverse = hub.matrix_world.inverted()
    for sy in (-.6, .6):
        cyl(.1, r + .4, (x, y + sy, (r + .4) / 2), GO, v=8)
    box((.12, .12, .12), (x, y - .75, r + .1), GO2)
    box((x - 4.5 if x > 4.5 else 1.0, .12, .12), ((x + 4.5) / 2, y - .75, r + .1), GO2)   # trục truyền lực sang xưởng
    WHEELS.append(hub)


def nha_nho(x, y, rot=0.0, seed=0):
    """nhà tranh nhỏ hai bên đường làng"""
    w, d, h = 4.2, 3.0, 1.9
    box((w, d, h), (x, y, h / 2), TUONG, rot=(0, 0, rot))
    box((1.0, .1, 1.5), (x - .6 * math.cos(rot), y - d / 2 - .02, .75), DEN, rot=(0, 0, rot))
    box((w + .9, d + 1.4, .3), (x, y, h + .5), TRANH, rot=(0, 0, rot), bevel=.12)
    box((w + .4, d + .8, .5), (x, y, h + .85), TRANH2, rot=(0, 0, rot), bevel=.15)


def build_extra(name, B):
    if name == 'xuong':
        xuong_ren(-.5, 4.2)
        guong_nuoc(7.6, 5.4)
        bui_tre(-8.5, 4, seed=41); bui_tre(-10, 9, seed=42); cay(-6, 11, seed=43); cay(5, 12, seed=44)
        dong_rom(-6.2, 1.2)
        for i in range(5): cyl(.04, .9, (-4.5 + i * .25, -1.8, .45), TRE, rot=(.3, 0, 0), v=6)   # bó tre dựa
        return True
    if name == 'duong_lang':
        box((3.4, 70, .03), (0, 15, .02), (.74, .60, .40))                     # đường đất giữa làng
        for i in range(5):
            nha_nho(-6.5, 2 + i * 8, seed=i); nha_nho(6.5, 6 + i * 8, seed=10 + i)
            bui_tre(-11, 6 + i * 8, seed=50 + i); bui_tre(11, 2 + i * 8, seed=60 + i)
        cay(-3.2, -2, seed=70); dong_rom(3.6, 1.5)
        return True
    return False


def animate_extra(tt, b3):
    for hub in WHEELS:
        hub.rotation_euler[1] = tt * .9
    on = bool(b3.get('den'))
    for g, want in (('den_tat', not on), ('den_sang', on)):
        for o in GROUPS.get(g, []): o.hide_render = not want
    for o in BULBS:
        sc = 1 + .05 * math.sin(tt * 9); o.scale = (sc, sc, sc)
