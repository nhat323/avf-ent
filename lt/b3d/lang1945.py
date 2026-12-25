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
    GROUPS.clear(); SWAY.clear(); SMOKE.clear(); WHEELS.clear(); BULBS.clear(); KIM.clear(); MAG.clear(); SPIN.clear()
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
    _SKY[:] = [tuple(B.get('sky', (.45, .68, .90)))]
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
    st = b3.get('bep', 'ba_hon')
    if _state.get('bep') != st:
        on = {'ba_hon': ('ba_hon',), 'dap': ('ba_hon', 'dap'), 'xong': ('xong',), 'khoi': ('xong', 'khoi')}.get(st, ())
        for g, objs in GROUPS.items():
            for o in objs: o.hide_render = g not in on
        _state['bep'] = st
    animate_extra(tt, b3)   # 24/12: chạy SAU khối bếp – trước đây khung đầu mỗi tiến trình bị ẩn hết nhóm (dây, chai, máy…)
    many = bool(b3.get('khoi_nhieu')) and st == 'ba_hon'
    show = (st == 'khoi') or many
    bx, by = BEP_XY[0] - (1.6 if st == 'ba_hon' else 0), BEP_XY[1]
    for o, i in SMOKE:
        o.hide_render = not show
        if not show: continue
        q = (tt * .35 + i / len(SMOKE)) % 1.0
        o.location = (bx + .12 * math.sin(i * 1.7 + tt) + q * .5, by + .08 * math.cos(i + tt), .9 + q * (2.6 if many else 1.5))
        sc = (.5 + q * 1.5) * (1.4 if many else 1.0); o.scale = (sc, sc * .9, sc * .8)


GACH = (.66, .34, .24); SAT = (.28, .28, .30); SAT2 = (.20, .19, .20); DONG = (.80, .52, .24); VANG = (1.0, .92, .55)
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
        if B.get('ban_thu'): ban_thu(*B.get('ban_xy', (.6, .9))); phen_ve(*B.get('phen_xy', (-3.3, 1.3)))
        if B.get('den_tre'): den_tre(B)
        if B.get('gop'): gop_lang(B)
        if B.get('pha'): pha_hoai(B)
        if B.get('xom'): xom_dien(B)
        if B.get('cong'): cong_chia(B)
        if B.get('cho'): cho_ngheo(B)
        if B.get('von'): tre_von(B)
        if B.get('ruong'): ruong_thu(B)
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
    animate_dien(tt, b3)
    for hub in WHEELS:
        hub.rotation_euler[1] = tt * .9
    on = bool(b3.get('den'))
    for g, want in (('den_tat', not on), ('den_sang', on)):
        for o in GROUPS.get(g, []): o.hide_render = not want
    for o in BULBS:
        sc = 1 + .05 * math.sin(tt * 9); o.scale = (sc, sc, sc)
    animate_tre(tt, b3)


# ---------- 22/12 (tập 20 «Thử nghiệm ánh sáng»): bàn thử điện ngoài sân xưởng ----------
KEM = (.62, .67, .72); VAI = (.92, .89, .80); MIT = (.62, .42, .20)
KIM, MAG, COILS = [], [], []


def _grp_box(size, loc, rgb, grp, rot=(0, 0, 0)):
    return box(size, loc, rgb, rot=rot, grp=grp)


def ban_thu(x, y):
    """bàn thử 2.0×0.8 m, mặt cao .78. Trên bàn (theo x): pin chồng (x-.7, x-.45), la bàn (x-.05), sợi thử (x+.2, y+.2),
    máy phát quay tay (x+.65), cuộn nam châm điện (x+.25, y-.25). Trạng thái theo b3: pin 0|1|2, kim 0|'lech'|'lech2'|'rung',
    may 0|1, quay 0|1, soi 0|'tat'|'do'|'dut', cuon 0|1."""
    Z = .78
    box((2.0, .8, .07), (x, y, Z - .035), GO, bevel=.01)
    for dx in (-.9, .9):
        for dy in (-.32, .32): box((.07, .07, Z - .07), (x + dx, y + dy, (Z - .07) / 2), GO2)
    # pin chồng: 2 cột, mỗi cột 10 tầng đồng/kẽm/vải, nẹp tre hai bên
    for k, px in enumerate((x - .72, x - .47)):
        g = 'pin%d' % (k + 1)
        for i in range(10):
            for j, c in enumerate((DONG, KEM, VAI)):
                cyl(.055, .011, (px, y + .05, Z + .006 + (i * 3 + j) * .011), c, grp=g, v=14)
        for sx in (-.075, .075): box((.022, .03, .40), (px + sx, y + .05, Z + .2), TRE, grp=g)
        cyl(.004, .5, (px + .2, y - .05, Z + .01), DONG, rot=(0, 1.5708, .3), grp=g, v=4)
    # la bàn gỗ, mặt trắng, kim xoay
    box((.24, .24, .05), (x - .05, y - .1, Z + .025), GO2, bevel=.01)
    cyl(.095, .012, (x - .05, y - .1, Z + .056), (.96, .95, .90), v=24)
    bpy.ops.object.empty_add(location=(x - .05, y - .1, Z + .068)); hub = bpy.context.object
    a = box((.085, .026, .012), (x - .05, y - .1 + .042, Z + .068), (.85, .12, .10), rot=(0, 0, 1.5708))
    b = box((.085, .026, .012), (x - .05, y - .1 - .042, Z + .068), (.30, .30, .34), rot=(0, 0, 1.5708))
    bpy.context.view_layer.update()
    for o in (a, b): o.parent = hub; o.matrix_parent_inverse = hub.matrix_world.inverted()
    KIM.append(hub)
    cyl(.0025, .34, (x - .05, y - .1, Z + .11), DONG, rot=(1.5708, 0, 0), grp='day_kim', v=4)   # dây căng trên lưng kim
    # sợi thử: hai cọc đồng + sợi thép
    for sx in (-.07, .07): cyl(.01, .2, (x + .2 + sx, y + .22, Z + .1), DONG, v=6)
    cyl(.004, .14, (x + .2, y + .22, Z + .19), (.35, .35, .38), rot=(0, 1.5708, 0), grp='soi_tat', v=4)
    cyl(.006, .14, (x + .2, y + .22, Z + .19), (1.0, .55, .12), rot=(0, 1.5708, 0), grp='soi_do', v=6)
    for sx in (-.045, .045): cyl(.004, .05, (x + .2 + sx, y + .22, Z + .185), (.15, .12, .10), rot=(0, 1.5708, 0), grp='soi_dut', v=4)
    # cuộn nam châm điện: thanh thép + vòng dây đồng
    box((.26, .03, .03), (x + .25, y - .27, Z + .015), SAT, grp='cuon')
    for i in range(8): torus_(.026, .008, (x + .16 + i * .025, y - .27, Z + .015), DONG, rot=(0, 1.5708, 0), grp='cuon')
    # máy phát quay tay trên khung gỗ mít
    mx = x + .66
    box((.5, .36, .04), (mx, y, Z + .02), MIT, grp='may')
    for sx in (-.2, .2): box((.04, .06, .3), (mx + sx, y, Z + .17), MIT, grp='may')
    cyl(.012, .62, (mx + .05, y, Z + .24), SAT, rot=(0, 1.5708, 0), grp='may', v=8)
    for sy in (-.12, .12):
        cyl(.07, .09, (mx, y + sy, Z + .24), DONG, rot=(1.5708, 0, 0), grp='may')
        cyl(.03, .1, (mx, y + sy, Z + .24), (.85, .80, .66), rot=(1.5708, 0, 0), grp='may')
    bpy.ops.object.empty_add(location=(mx, y, Z + .24)); mh = bpy.context.object
    m1 = box((.05, .16, .05), (mx, y, Z + .24), (.80, .16, .12), grp='may')
    m2 = box((.052, .04, .052), (mx, y + .06, Z + .24), (.85, .85, .88), grp='may')
    bpy.ops.object.empty_add(location=(mx + .33, y, Z + .24)); wh = bpy.context.object
    w1 = torus_(.11, .012, (mx + .33, y, Z + .24), GO2, rot=(0, 1.5708, 0), grp='may')
    w2 = box((.012, .2, .02), (mx + .33, y, Z + .24), GO2, grp='may')
    w3 = cyl(.012, .1, (mx + .38, y + .1, Z + .24), GO, rot=(0, 1.5708, 0), grp='may', v=6)
    bpy.context.view_layer.update()
    for hub_, kids in ((mh, (m1, m2)), (wh, (w1, w2, w3))):
        for o in kids: o.parent = hub_; o.matrix_parent_inverse = hub_.matrix_world.inverted()
    MAG.extend([mh, wh])


def phen_ve(x, y):
    """tấm phên tre dựng ngoài sân, có hình vẽ than: guồng → trục → nam châm trong cuộn dây → dây → bóng đèn"""
    box((1.7, .05, 1.15), (x, y, 1.05), (.80, .70, .48))
    for i in range(9): box((.02, .06, 1.15), (x - .8 + i * .2, y, 1.05), (.70, .58, .36))
    for sx in (-.75, .75): cyl(.035, 1.65, (x + sx, y + .03, .82), GO2, v=6)
    f = y - .04
    torus_(.2, .014, (x - .5, f, 1.15), DEN, rot=(1.5708, 0, 0))
    for k in range(4): box((.012, .01, .4), (x - .5, f, 1.15), DEN, rot=(0, k * .785, 0))
    box((.42, .01, .014), (x - .1, f, 1.15), DEN)
    torus_(.09, .013, (x + .2, f, 1.15), DEN, rot=(1.5708, 0, 0))
    box((.1, .01, .035), (x + .2, f, 1.15), (.75, .15, .12))
    box((.014, .01, .3), (x + .34, f, 1.3), DEN); box((.3, .01, .014), (x + .49, f, 1.45), DEN)
    torus_(.07, .012, (x + .62, f, 1.33), DEN, rot=(1.5708, 0, 0))


def animate_dien(tt, b3):
    pin = int(b3.get('pin', 0) or 0)
    show = {'pin1': pin >= 1, 'pin2': pin >= 2, 'day_kim': bool(b3.get('kim')) or bool(b3.get('day_kim')),
            'may': bool(b3.get('may')), 'cuon': bool(b3.get('cuon')),
            'soi_tat': b3.get('soi') == 'tat', 'soi_do': b3.get('soi') == 'do', 'soi_dut': b3.get('soi') == 'dut'}
    for g, v in show.items():
        for o in GROUPS.get(g, []): o.hide_render = not v
    k = b3.get('kim'); t0 = b3.get('_t0', 0.0)
    ang = 0.0
    if k == 'lech': ang = .8 * min(1.0, max(0.0, (tt - t0 - b3.get('kim_at', 1.0)) / .35))
    if k == 'lech2': ang = -.8 * min(1.0, max(0.0, (tt - t0 - b3.get('kim_at', 1.0)) / .35))
    if k == 'rung': ang = .45 * math.sin(tt * 14)
    for h in KIM: h.rotation_euler[2] = ang
    for h in MAG: h.rotation_euler[0] = tt * (11.0 if b3.get('quay') else 0.0)
    try:   # đêm: hạ sáng + trời tối (Workbench không có đèn thật)
        sc = bpy.context.scene
        if b3.get('dem'):
            sc.view_settings.exposure = b3.get('dem_exp', -1.1); sc.world.color = (.05, .07, .16)
        else:
            sc.view_settings.exposure = .25; sc.world.color = tuple(_SKY[0]) if _SKY else (.45, .68, .90)
    except Exception as e: print('dem', e)


_SKY = []


# ---------- 22/12 (tập 21 «Ngọn đèn không cần dầu»): chai thuỷ tinh sợi tre, ống sắt hầm than, máy phát ở guồng, dây điện vào lán ----------
KINH = (.70, .86, .84); THAN = (.10, .09, .08); CAM = (1.0, .62, .18)
SPIN = []


def line(p, q, r, rgb, grp=None, v=6):
    """thanh tròn nối 2 điểm (dây điện, dây mây)"""
    dx, dy, dz = q[0] - p[0], q[1] - p[1], q[2] - p[2]; L = math.sqrt(dx * dx + dy * dy + dz * dz)
    o = cyl(r, L, ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2, (p[2] + q[2]) / 2), rgb, grp=grp, v=v)
    o.rotation_euler = (0, math.acos(max(-1, min(1, dz / L))), math.atan2(dy, dx))
    return o


def chai(x, y, z, h=.3, r=.075, g='chai', treo=False):
    """chai thuỷ tinh (vẽ bằng viền kính để thấy sợi tre bên trong): vòng đáy/thân/vai, 6 gân dọc, cổ, nút gỗ + sáp;
    sợi tre hình chữ U: nhóm g+'_tat' (đen) / g+'_sang' (cam). treo=True: cổ chúc lên, treo dây từ xà."""
    zb = z
    for k, (hz, rr) in enumerate(((0, r), (h * .45, r), (h * .68, r * .8), (h * .8, r * .42))):
        torus_(rr, .006, (x, y, zb + hz), KINH, grp=g)
    for k in range(6):
        a = k * math.pi / 3
        box((.006, .006, h * .68), (x + r * math.cos(a), y + r * math.sin(a), zb + h * .34), KINH, grp=g)
    cyl(r * .98, .006, (x, y, zb + .003), KINH, grp=g, v=18)
    cyl(r * .4, h * .22, (x, y, zb + h * .9), KINH, grp=g, v=10)
    cyl(r * .44, .05, (x, y, zb + h + .02), (.78, .62, .30), grp=g, v=10)     # nút gỗ trát sáp ong
    cyl(r * .5, .02, (x, y, zb + h - .005), (.60, .44, .26), grp=g, v=10)    # vòng đất sét
    for sx in (-.022, .022):
        cyl(.003, h * .62, (x + sx, y, zb + h * .69), DONG, grp=g, v=4)        # 2 sợi đồng xuyên nút
    for gg, c, rr in ((g + '_tat', THAN, .0035), (g + '_sang', CAM, .006)):
        for sx in (-.022, .022): cyl(rr, h * .2, (x + sx, y, zb + h * .3), c, grp=gg, v=5)
        cyl(rr, .044, (x, y, zb + h * .2), c, rot=(0, 1.5708, 0), grp=gg, v=5)
    if treo: cyl(.006, .6, (x, y, zb + h + .35), DEN, grp=g, v=4)


def may_phat(x, y, z, g):
    """máy phát nhỏ trên giá gỗ: 2 cuộn đồng, nam châm đỏ + puli nhỏ quay quanh trục y"""
    box((.42, .3, .04), (x, y, z), MIT, grp=g)
    for sx in (-.17, .17): box((.04, .05, .26), (x + sx, y, z + .15), MIT, grp=g)
    for sx in (-.1, .1):
        cyl(.065, .08, (x + sx, y, z + .2), DONG, rot=(0, 1.5708, 0), grp=g)
    bpy.ops.object.empty_add(location=(x, y, z + .2)); hub = bpy.context.object
    kids = [box((.14, .05, .05), (x, y, z + .2), (.80, .16, .12), grp=g),
            cyl(.012, .5, (x, y - .1, z + .2), SAT, rot=(1.5708, 0, 0), grp=g, v=8),
            torus_(.1, .014, (x, y - .32, z + .2), GO2, rot=(1.5708, 0, 0), grp=g),
            box((.2, .012, .02), (x, y - .32, z + .2), GO2, grp=g)]
    bpy.context.view_layer.update()
    for o in kids: o.parent = hub; o.matrix_parent_inverse = hub.matrix_world.inverted()
    SPIN.append((hub, 13.0))


def den_tre(B):
    """B.den_tre=1 (set 'xuong'): chai treo giữa lán (thay bóng đèn cũ), chai thử trên bàn, ống sắt hầm than trên lò,
    máy phát ở guồng + puli to trên trục guồng + dây mây, dây điện từ máy phát vào lán. Khóa b3: chai_treo 1, chai 1 (bàn),
    ong 1, may_guong 1, day_dien 1, quay_guong 1 (máy phát quay), den (bật quầng + sợi cam), den_nhay 1 (chập chờn – lt_3d)."""
    bx, by = B.get('ban_xy', (.6, .9))
    chai(bx + .35, by + .02, .78, g='chai')
    cx, cy, cz = B.get('chai_treo_xyz', (-.1, 4.6, 1.75))
    chai(cx, cy, cz, h=.3, r=.075, g='chai_treo', treo=True)
    cyl(.05, .55, (-3.5, 5.5, 1.0), SAT2, rot=(0, 1.5708, .2), grp='ong', v=10)      # ống sắt trên than lò
    cyl(.055, .06, (-3.24, 5.55, 1.0), (.60, .44, .26), rot=(0, 1.5708, .2), grp='ong', v=10)
    gx, gy, r = 7.6, 5.4, 1.6
    py, pz, pr = 4.55, r + .1, .5
    cyl(.07, .5, (gx, py + .2, pz), GO2, rot=(1.5708, 0, 0), grp='may_guong', v=10)   # trục guồng nối dài
    bpy.ops.object.empty_add(location=(gx, py, pz)); hub = bpy.context.object
    kids = [torus_(pr, .035, (gx, py, pz), GO, rot=(1.5708, 0, 0), grp='may_guong')]
    for k in range(4): kids.append(box((.04, .04, pr * 2), (gx, py, pz), GO2, rot=(0, k * .785, 0), grp='may_guong'))
    bpy.context.view_layer.update()
    for o in kids: o.parent = hub; o.matrix_parent_inverse = hub.matrix_world.inverted()
    SPIN.append((hub, .9))
    mx, mz = 6.0, .78
    box((.5, .5, mz - .02), (mx, py + .1, (mz - .02) / 2), GO2, grp='may_guong')       # giá gỗ
    may_phat(mx, py + .1, mz, 'may_guong')
    pz2 = mz + .2
    line((gx, py, pz + pr), (mx, py - .22, pz2 + .1), .012, (.55, .40, .22), grp='may_guong')   # dây mây
    line((gx, py, pz - pr), (mx, py - .22, pz2 - .1), .012, (.55, .40, .22), grp='may_guong')
    pts = [(mx, py + .1, mz + .3), (5.0, 3.6, 2.2), (4.0, 3.8, 2.3), (cx, cy, cz + .95)]
    cyl(.05, 2.3, (5.0, 3.6, 1.15), TRE, grp='day_dien', v=8)                            # cọc tre đỡ dây
    for a, b in zip(pts, pts[1:]): line(a, b, .008, (.35, .25, .15), grp='day_dien')


def animate_tre(tt, b3):
    on = bool(b3.get('den'))
    show = {'chai': bool(b3.get('chai')), 'chai_treo': bool(b3.get('chai_treo')), 'ong': bool(b3.get('ong')),
            'may_guong': bool(b3.get('may_guong')), 'day_dien': bool(b3.get('day_dien'))}
    show['gop'] = bool(b3.get('gop')); show['phen_rach'] = bool(b3.get('phen_rach'))
    for g in PHA_G: show[g] = bool(b3.get(g))
    show.update(_xom_show(b3))
    for g in CONG_G: show[g] = bool(b3.get(g))
    for g in CHO_G: show[g] = bool(b3.get(g))
    for g in TREV_G: show[g] = bool(b3.get(g))
    show.update(_ruong_show(b3))
    show['chai_tat'] = show['chai'] and not (on and b3.get('den_o') == 'ban')
    show['chai_sang'] = show['chai'] and on and b3.get('den_o') == 'ban'
    show['chai_treo_tat'] = show['chai_treo'] and not (on and b3.get('den_o') != 'ban')
    show['chai_treo_sang'] = show['chai_treo'] and on and b3.get('den_o') != 'ban'
    for g, v in show.items():
        for o in GROUPS.get(g, []): o.hide_render = not v
    if show['chai_treo']:
        for g in ('den_tat', 'den_sang'):
            for o in GROUPS.get(g, []): o.hide_render = True
    for hub, w in SPIN:
        hub.rotation_euler[1] = tt * (w if (b3.get('quay_guong') or w < 1.5) else 0.0)


# ---------- 23/12 (tập 22 «Cả làng kéo đến»): đồ làng góp + phên bị rạch ----------
def gop_lang(B):
    """B.gop=1 (set 'xuong'): chõng tre thấp cạnh bàn thử (mặc định (ban_x+1.5, ban_y+.35)) bày 10 chai làng góp (2 hàng)
    + rổ đồng vụn dưới đất bên phải + nồi đồng thủng – nhóm 'gop' (b3.gop=1 mới hiện).
    Phên vẽ bị rạch góc trên phải (nhóm 'phen_rach', b3.phen_rach=1) đặt theo b3d.phen_xy."""
    bx, by = B.get('ban_xy', (.6, .9))
    x, y = B.get('gop_xy', (bx + 1.5, by + .35))
    box((1.1, .5, .04), (x, y, .45), TRE, grp='gop')
    for sx in (-.5, .5):
        for sy in (-.2, .2): cyl(.025, .45, (x + sx, y + sy, .225), TRE, grp='gop', v=6)
    for k in range(10):
        cx_, cy_ = x - .4 + (k % 5) * .2, y - .1 + (k // 5) * .2
        rr = .045 + .01 * (k % 3); h = .2 + .04 * (k % 4)
        col = ((.30, .45, .30), (.45, .32, .18), (.62, .70, .66))[k % 3]
        cyl(rr, h * .7, (cx_, cy_, .47 + h * .35), col, grp='gop', v=12)
        cone(rr, rr * .4, h * .15, (cx_, cy_, .47 + h * .775), col, grp='gop', v=12)
        cyl(rr * .4, h * .18, (cx_, cy_, .47 + h * .94), col, grp='gop', v=8)
    rx, ry = x + .85, y + .05
    cone(.2, .28, .16, (rx, ry, .08), (.66, .52, .28), grp='gop', v=16)                  # rổ tre
    rnd = random.Random(22)
    for k in range(9):
        box((rnd.uniform(.05, .12), .03, .02), (rx + rnd.uniform(-.14, .14), ry + rnd.uniform(-.14, .14), .17), DONG, rot=(0, 0, rnd.uniform(0, 3)), grp='gop')
    cyl(.16, .14, (rx + .1, ry - .38, .07), DONG, grp='gop', v=16)                       # nồi đồng thủng
    px, py = B.get('phen_xy', (-3.3, 1.3))
    box((.55, .07, .45), (px + .55, py, 1.4), DEN, grp='phen_rach')
    for k in range(3): box((.03, .08, .12), (px + .28 + k * .2, py, 1.15), (.80, .70, .48), rot=(0, .6, 0), grp='phen_rach')


# ---------- 23/12 lượt 10:23 (tập 23 «Cỗ máy bị phá hoại»): máy phát bị phá, dây bị cắt, dấu chân, chuông ống tre, hộp khoá ----------
PHA_G = ('may_vo', 'day_cat', 'dau_chan', 'dep', 'chuong', 'hop_may', 'phen_xoa', 'mo_nam')
GAI = (.70, .62, .44)


def pha_hoai(B):
    """B.pha=1 (set 'xuong', cùng den_tre=1). Khóa b3 (mỗi khóa hiện 1 nhóm):
    may_vo 1  – máy phát bị phá: giá gỗ đổ, máy lật dưới đất, cuộn dây bung, dây mây đứt rủ; bánh gỗ to + trục guồng vẫn còn
                (dùng THAY may_guong – đừng bật cả hai);
    day_cat 1 – dây điện bị cắt ở cọc tre, đoạn dây rủ xuống đất (dùng THAY day_dien);
    dau_chan 1 – dấu chân lạ từ bụi tre (9.2, 2.4) tới giá máy (6.0, 4.3);  dep 1 – chiếc dép quai rơi tại (7.0, 2.2);
    chuong 1  – dây gai căng thấp (z .25) quanh guồng qua 4 cọc (4.6,3.2)(6.6,3.0)(8.6,3.1)(9.6,4.0) + chùm ống tre báo động ở cọc (6.6,3.0);
    hop_may 1 – hộp gỗ có khoá bao máy phát trên giá + 5 cọc tre vót nhọn quanh giá (bật cùng may_guong);
    phen_xoa 1 – phên vẽ đã lau, chỉ còn hình guồng xay thóc;  mo_nam 1 – lưỡi cuốc buộc dây có thỏi nam châm đỏ hút dính, trên bờ lạch (5.3, 3.85)."""
    gx, py, mx, mz = 7.6, 4.55, 6.0, .78
    g = 'may_vo'
    cyl(.07, .5, (gx, py + .2, 1.7), GO2, rot=(1.5708, 0, 0), grp=g, v=10)
    torus_(.5, .035, (gx, py, 1.7), GO, rot=(1.5708, 0, 0), grp=g)
    for k in range(4): box((.04, .04, 1.0), (gx, py, 1.7), GO2, rot=(0, k * .785, 0), grp=g)
    box((.5, .5, .76), (mx + .1, py + .3, .3), GO2, rot=(0, 1.2, .3), grp=g)              # giá gỗ đổ nghiêng
    box((.42, .3, .04), (mx - .55, py - .3, .05), MIT, rot=(.4, .2, .6), grp=g)            # đế máy lật
    for sx in (-.17, .17): box((.04, .05, .26), (mx - .55 + sx, py - .38, .12), MIT, rot=(1.1, 0, .6), grp=g)
    cyl(.065, .08, (mx - .7, py - .5, .07), DONG, rot=(0, 1.5708, .4), grp=g)
    rnd = random.Random(23)
    for k in range(6):                                                                     # dây đồng bung
        torus_(rnd.uniform(.08, .2), .006, (mx - .3 + rnd.uniform(-.5, .5), py - .5 + rnd.uniform(-.3, .3), .02), DONG,
               rot=(rnd.uniform(-.3, .3), rnd.uniform(-.3, .3), 0), grp=g)
    line((gx, py, 2.2), (gx - .4, py - .2, .05), .012, (.55, .40, .22), grp=g)             # dây mây đứt rủ
    line((gx, py, 1.2), (gx - .9, py - .4, .04), .012, (.55, .40, .22), grp=g)
    g = 'day_cat'
    cx, cy, cz = B.get('chai_treo_xyz', (-.1, 4.6, 1.75))
    cyl(.05, 2.3, (5.0, 3.6, 1.15), TRE, grp=g, v=8)
    line((5.0, 3.6, 2.2), (4.0, 3.8, 2.3), .008, (.35, .25, .15), grp=g)
    line((4.0, 3.8, 2.3), (cx, cy, cz + .95), .008, (.35, .25, .15), grp=g)
    line((5.0, 3.6, 2.2), (5.3, 3.4, .03), .008, (.35, .25, .15), grp=g)                   # đầu dây bị cắt rủ
    line((mx, py + .1, mz + .3), (mx - .3, py - .4, .03), .008, (.35, .25, .15), grp=g)
    g = 'dau_chan'
    pts = [(9.2, 2.4), (8.7, 2.7), (8.2, 3.0), (7.7, 3.3), (7.2, 3.6), (6.7, 3.9), (6.3, 4.1), (5.6, 3.9), (5.4, 3.5)]
    for k, (fx, fy) in enumerate(pts):
        side = .09 if k % 2 else -.09
        ball(.12, (fx + side * .5, fy + side, .02), (.28, .20, .12), scale=(1.5, .7, .08), grp=g, smooth=False)
    g = 'dep'
    box((.27, .1, .025), (7.0, 2.2, .02), (.22, .16, .10), rot=(0, 0, .5), grp=g)
    torus_(.05, .012, (6.98, 2.19, .05), (.55, .12, .10), rot=(1.2, 0, .5), grp=g)
    g = 'chuong'
    cc = [(4.6, 3.2), (6.6, 3.0), (8.6, 3.1), (9.6, 4.0)]
    for x_, y_ in cc: cyl(.035, 1.0, (x_, y_, .5), TRE, grp=g, v=6)
    for a, b in zip(cc, cc[1:]): line((a[0], a[1], .25), (b[0], b[1], .25), .006, GAI, grp=g)
    x_, y_ = cc[1]
    box((.5, .04, .04), (x_, y_, 1.0), TRE, grp=g)
    for k in range(4): cyl(.03, .3, (x_ - .2 + k * .13, y_, .78), (.62, .70, .34), grp=g, v=8)
    g = 'hop_may'
    hz = mz + .25
    for sx in (-.3, .3): box((.03, .48, .5), (mx + sx, py + .1, hz), GO, grp=g)
    box((.6, .03, .5), (mx, py + .34, hz), GO, grp=g)
    for k in range(5): box((.08, .03, .5), (mx - .24 + k * .12, py - .14, hz), GO, grp=g)  # nan chắn trước
    box((.66, .54, .04), (mx, py + .1, hz + .27), GO2, grp=g)
    box((.08, .03, .1), (mx, py - .17, hz + .12), SAT, grp=g)                               # ổ khoá
    for k in range(5):
        a = -.4 + k * .55
        x_, y_ = mx + .75 * math.cos(a + 3.6), py + .1 + .75 * math.sin(a + 3.6)
        cyl(.035, .9, (x_, y_, .45), TRE, grp=g, v=6); cone(.035, .002, .15, (x_, y_, .97), TRE, grp=g, v=6)
    g = 'phen_xoa'
    px, py2 = B.get('phen_xy', (-3.3, 1.3))
    box((1.66, .02, 1.1), (px, py2 - .045, 1.05), (.84, .76, .56), grp=g)
    f = py2 - .06
    torus_(.2, .014, (px - .1, f, 1.15), DEN, rot=(1.5708, 0, 0), grp=g)
    for k in range(4): box((.012, .01, .4), (px - .1, f, 1.15), DEN, rot=(0, k * .785, 0), grp=g)
    box((.3, .01, .014), (px + .25, f, 1.15), DEN, grp=g); box((.16, .01, .2), (px + .45, f, 1.0), DEN, grp=g)
    g = 'mo_nam'
    box((.22, .14, .02), (5.3, 3.85, .03), SAT, rot=(0, 0, .3), grp=g)
    box((.14, .05, .05), (5.32, 3.84, .07), (.80, .16, .12), rot=(0, 0, .3), grp=g)
    line((5.2, 3.8, .03), (4.6, 3.3, .02), .006, GAI, grp=g)


# ---------- 24/12 lượt 00:23 (tập 24 «Đêm đầu tiên có điện»): xóm có đèn – dựng ở góc riêng x≈60 cùng cảnh 'xuong' ----------
XOM_HOUSES = []


def xom_dien(B):
    """B.xom=1 (set 'xuong'): xóm ngụ cư dựng riêng quanh X0 = B.xom_x (mặc định 60) – máy quay chỉ cần cộng X0 vào x.
    Toạ độ địa phương (cộng X0): đường đất ngang y -0.6..1.6 (chỗ đứng y 0..1.4); 3 nhà tranh nhỏ mặt trước y≈2.7–3.1 tại x -6, 0, +6
    (nhà 1 = nhà Tràng ở xóm, 2 = mẹ bé Tí, 3 = bà hàng nước); nhà tối không đèn ở x -12, +12.
    Đèn chai treo hiên: XOM_DEN[i] = (x, y, z) sợi tre (xem xom_den_xyz). Cọc tre đỡ dây ở x -11, -3, +3, +9 (y 1.9, cao 2.6).
    Khóa b3: xom_day 1 (dây + cọc + chai treo), xd=[1,2,3] (chai nào sáng – sợi cam), su 1 (cổ chai làm sứ cách điện đầu cọc),
    xom_ro 1 (đoạn dây chạm cọc tre ướt ở cọc x+3 – chỗ rò điện)."""
    X = B.get('xom_x', 60)
    box((50, 90, .2), (X + 5, 10, -.1), DAT)
    box((24, 2.2, .025), (X, .5, .012), (.74, .60, .40))                                 # đường đất
    box((50, 30, .02), (X + 5, 34, .01), (.55, .62, .32))
    for i in range(12): bui_tre(X - 22 + i * 4.2, 22 + (i % 3), n=5, hmax=8, seed=80 + i)
    rnd = random.Random(24)
    for i in range(160):
        gx, gy = rnd.uniform(X - 20, X + 20), rnd.uniform(-12, 18)
        if -.8 < gy < 1.9 or (abs(gx - X) < 15 and 2.0 < gy < 7.5): continue
        cone(rnd.uniform(.08, .16), .01, rnd.uniform(.15, .35), (gx, gy, .1), rnd.choice((LA3, (.50, .66, .30), LA)), v=5)
    for k, (hx, hy) in enumerate(((-6, 4.3), (0, 4.6), (6, 4.3))):
        nha_nho(X + hx, hy, seed=90 + k)
        fy = hy - 1.5
        for wx in (hx + 1.0,):                                                            # ô cửa sổ tối
            box((.7, .1, .55), (X + wx, fy - .03, 1.2), DEN)
        XOM_HOUSES.append((X + hx + .9, fy - .3))
        chai(X + hx + .9, fy - .3, 1.45, h=.3, r=.075, g='xc%d' % (k + 1), treo=True)
    for hx, hy in ((-12.5, 5.2), (12.5, 5.0)): nha_nho(X + hx, hy, seed=99)
    bui_tre(X - 3, 8.5, seed=95); bui_tre(X + 3.2, 8.8, seed=96); cay(X - 9, 8, seed=97); cay(X + 9.5, 8.5, seed=98)
    dong_rom(X - 9.2, 2.6); dong_rom(X + 9.3, 2.8)
    cyl(.32, .62, (X - 4.1, 2.6, .31), SET2, v=18); cyl(.27, .05, (X - 4.1, 2.6, .63), DEN, v=18)   # chum nước
    poles = [(-11, 1.9), (-3, 1.9), (3, 1.9), (9, 1.9)]
    for px, py in poles:
        cyl(.05, 2.6, (X + px, py, 1.3), TRE, grp='xom_day', v=8)
        box((.5, .05, .05), (X + px, py, 2.45), TRE, grp='xom_day')
        cyl(.045, .12, (X + px, py, 2.53), (.86, .88, .84), grp='su', v=10)              # cổ chai úp làm sứ
        cyl(.06, .02, (X + px, py, 2.47), (.86, .88, .84), grp='su', v=10)
    W_ = (.35, .25, .15)
    pts = [(X - 16, 1.9, 2.55)] + [(X + px, py, 2.58) for px, py in poles]
    for a, b in zip(pts, pts[1:]): line(a, b, .008, W_, grp='xom_day')
    for (lx, ly), (px, py) in zip(XOM_HOUSES, ((-3, 1.9), (-3, 1.9), (3, 1.9))):
        line((X + px, py, 2.58), (lx, ly, 2.2), .007, W_, grp='xom_day')
    line((X + 3.05, 1.84, 2.58), (X + 3.0, 1.84, 1.6), .014, W_, grp='xom_ro')           # dây rủ chạm thân cọc ướt
    cyl(.062, 1.7, (X + 3.0, 1.9, .85), (.22, .30, .26), grp='xom_ro', v=10)             # thân cọc ướt sẫm màu
    ball(.07, (X + 3.0, 1.84, 1.6), (.20, .30, .45), scale=(1, 1, 1.6), grp='xom_ro')    # vệt ướt chỗ dây chạm


def xom_den_xyz(B, i):
    """toạ độ quầng đèn chai treo nhà i (1..3) trong xóm, cho b3.dens"""
    X = B.get('xom_x', 60)
    hx, hy = ((-6, 4.3), (0, 4.6), (6, 4.3))[i - 1]
    return [X + hx + .9, hy - 1.8, 1.55]


def _xom_show(b3):
    on = b3.get('xom_day'); xd = b3.get('xd') or []
    d = {'xom_day': bool(on), 'su': bool(b3.get('su')), 'xom_ro': bool(b3.get('xom_ro'))}
    for i in (1, 2, 3):
        d['xc%d' % i] = bool(on)
        d['xc%d_sang' % i] = bool(on) and i in xd
        d['xc%d_tat' % i] = bool(on) and i not in xd
    return d


# ---------- 24/12 lượt 10:23 (tập 25 «Không còn làm thuê»): bảng công trước lán + thúng thóc chia ở xóm + lưỡi cuốc nứt ----------
CONG_G = ('cong', 'cong_them', 'chia', 'cuoc_nut', 'gao_vo')
THAN = (.16, .13, .11); THUNG = (.66, .52, .28); THOC = (.86, .72, .36)


def cong_chia(B):
    """B.cong=1 (set 'xuong'). Khóa b3 (mỗi khóa hiện 1 nhóm):
    cong 1      – BẢNG CÔNG: phên tre 1.6×1.0 m trên 2 cột, mái tranh nhỏ, tại b3d.cong_xy (mặc định (4.7, 1.3)), mặt quay về -y;
                  6 hàng (mỗi hàng 1 thẻ tre tên treo đầu hàng) vạch than đếm sản phẩm; đặc tả: dac_ta(x, y, 1.25, 1.7, .1, 36);
    cong_them 1 – thêm vạch than ở cả 6 hàng (bảng đầy hơn, dùng cùng cong);
    chia 1      – 6 thúng thóc xếp hàng ở xóm (cộng X0 = xom_x): x -2.5..2.5, y 2.05 (trước hiên nhà 2) + 1 thúng chung có nắp
                  (kho phòng đói) tại (-3.6, 2.2); người đứng y ≤ 1.2;
    cuoc_nut 1  – lưỡi cuốc có vết nứt trên đe (-1.9, 4.4) + 1 lưỡi lành bên cạnh; đặc tả dac_ta(-1.9, 4.4, .8, 1.3, .5, 40);
    gao_vo 1    – nong gạo đặt dưới đất tại b3d.gao_xy (mặc định (3.2, 0.0)): gạo vỡ vụn trắng đục xen thóc; đặc tả dac_ta(3.2, 0, .05, 1.2, .9, 40)."""
    x, y = B.get('cong_xy', (4.7, 1.3))
    for dx in (-.85, .85): cyl(.05, 1.95, (x + dx, y, .975), TRE, grp='cong', v=8)
    box((1.6, .05, 1.0), (x, y, 1.3), (.80, .70, .48), grp='cong')
    for k in range(9): box((.012, .052, 1.0), (x - .72 + k * .18, y - .005, 1.3), (.70, .60, .40), grp='cong')     # nan tre dọc
    box((2.0, .55, .08), (x, y - .05, 1.98), TRANH, rot=(.25, 0, 0), grp='cong')
    rows = (7, 5, 9, 4, 6, 8); more = (4, 5, 3, 6, 4, 3)
    for r_, (n, m) in enumerate(zip(rows, more)):
        z = 1.7 - r_ * .155
        box((.11, .02, .1), (x - .68, y - .04, z), (.92, .85, .62), grp='cong')                # thẻ tên
        cyl(.004, .05, (x - .68, y - .04, z + .07), DEN, grp='cong', v=4)
        for k in range(n + m):
            g = 'cong' if k < n else 'cong_them'
            cx = x - .54 + k * .07 + (k // 5) * .05
            if cx > x + .76: break
            box((.014, .012, .1), (cx, y - .035, z), THAN, grp=g)
            if k % 5 == 4: box((.32, .012, .012), (cx - .14, y - .036, z), THAN, rot=(0, .45, 0), grp=g)
    X = B.get('xom_x', 60)
    for k in range(6):
        tx = X - 2.5 + k * 1.0
        cone(.24, .3, .32, (tx, 2.05, .16), THUNG, grp='chia', v=16)
        cone(.29, .05, .12 + .02 * (k % 3), (tx, 2.05, .38), THOC, grp='chia', v=16)
    cone(.32, .38, .46, (X - 3.6, 2.2, .23), THUNG, grp='chia', v=16)
    cone(.42, .1, .16, (X - 3.6, 2.2, .53), TRANH, grp='chia', v=16)
    bx, by = -1.9, 4.4
    box((.22, .16, .02), (bx + .05, by - .02, .79), SAT, rot=(0, 0, .2), grp='cuoc_nut')
    for k in range(4): box((.04, .02, .025), (bx + .0 + k * .03, by - .03 - k * .025, .80), THAN, rot=(0, 0, 1.1 - .3 * k), grp='cuoc_nut')
    box((.22, .16, .02), (bx - .25, by + .02, .79), (.55, .56, .58), rot=(0, 0, -.15), grp='cuoc_nut')
    gx, gy = B.get('gao_xy', (3.2, 0.0))
    cyl(.34, .04, (gx, gy, .02), THUNG, grp='gao_vo', v=20)
    rnd = random.Random(25)
    for k in range(40):
        a, rr = rnd.uniform(0, 6.28), rnd.uniform(0, .28)
        col = (.95, .94, .88) if k % 3 else THOC
        ball(rnd.uniform(.012, .025), (gx + rr * math.cos(a), gy + rr * math.sin(a), .05), col, scale=(1.4, 1, .6), grp='gao_vo', smooth=False)


# ---------- 25/12 lượt 00:23 (tập 26 «Chợ của người nghèo»): chợ bãi bồi bên bến gốc gạo – dựng ở góc riêng x≈-60 cùng cảnh 'xuong' ----------
CHO_G = ('cho_leu', 'cho_hang', 'cho_dau', 'cho_ro', 'cho_vang')
MET = (.78, .64, .40); GAO = (.95, .94, .88); KHOAI = (.62, .36, .40); MUOI = (.97, .97, .95); DAUPHU = (.96, .90, .68); HOA_GAO = (.86, .18, .12)


def cay_gao(x, y, h=7.0):
    """cây gạo già: thân to xám, cành ngang, chùm hoa đỏ"""
    cyl(.42, h, (x, y, h / 2), (.48, .44, .40), v=14)
    cone(.9, .42, .7, (x, y, .35), (.44, .40, .36), v=14)
    rnd = random.Random(260)
    for k in range(5):
        a = k * 1.256 + .3; z = h * (.55 + .09 * k); L = 2.4 - .25 * k
        line((x, y, z), (x + L * math.cos(a), y + L * .6 * math.sin(a), z + .7), .09, (.46, .42, .38))
        for j in range(5):
            o = ball(rnd.uniform(.22, .36), (x + L * math.cos(a) + rnd.uniform(-.5, .5), y + L * .6 * math.sin(a) + rnd.uniform(-.4, .4), z + .8 + rnd.uniform(-.2, .4)),
                     HOA_GAO if j % 2 == 0 else (.40, .52, .24), scale=(1, 1, .8))
            SWAY.append((o, o.location.copy(), rnd.uniform(0, 6.28)))


def cho_ngheo(B):
    """B.cho=1 (set 'xuong'): CHỢ BÃI BỒI ở góc riêng X0 = B.cho_x (mặc định -60) – máy quay chỉ cần cộng X0 vào x (như xóm x≈60).
    Toạ độ địa phương (cộng X0): lối chợ (chỗ đứng) y -0.8..1.5; 4 lều tre mặt trước y≈2.3 tại x -4.5, -1.5, 1.5, 4.5 (rộng 2.4, sâu 1.6);
    cây gạo già (-7.5, 4.6); sông y ≥ 7 (nước), bến gỗ x 4..5 y 6..9, đò (6.4, 9.0); cột ĐẤU CHUNG tại (0.0, 1.95) cao 2.2.
    Khóa b3 (mỗi khóa hiện 1 nhóm, không bật thì là bãi đất trống + cây gạo + bến):
    cho_leu 1 – 4 lều tre mái lá + chõng tre dưới lều;
    cho_hang 1 – mẹt hàng đầy trên chõng (rổ, gạo, khoai, rau, muối, đậu phụ) + quang gánh dưới đất;
    cho_vang 1 – hàng thưa (phiên vắng: chỉ 2 mẹt + 1 gánh; dùng THAY cho_hang);
    cho_dau 1 – cột đấu chung: ống bương đấu khắc vạch treo ở cột + phên giá nhỏ (thẻ tre) bên cạnh; đặc tả dac_ta(0, 1.95, 1.3, 1.6, .2, 40);
    cho_ro 1 – chồng rổ đan cao trước lều 4 (x 4.5, y 1.75) – hàng mẹ bé Tí; đặc tả dac_ta(4.5, 1.75, .5, 1.6, .6, 38)."""
    X = B.get('cho_x', -60)
    box((50, 90, .2), (X - 5, 10, -.1), DAT)
    box((26, 2.6, .025), (X, .35, .012), (.74, .60, .40))                                  # lối chợ nện
    box((60, 30, .05), (X - 5, 7.0 + 15, .0), NUOC)                                        # sông
    box((60, .8, .06), (X - 5, 6.6, .01), (.62, .56, .42))                                 # mép bãi cát
    for i in range(10): bui_tre(X - 24 + i * 5.0, 28 + (i % 3), n=5, hmax=8, seed=260 + i)
    rnd = random.Random(26)
    for i in range(120):
        gx, gy = rnd.uniform(X - 20, X + 20), rnd.uniform(-12, 6)
        if -1.2 < gy < 1.9 or (abs(gx - X) < 7 and 1.9 <= gy < 4.4): continue
        cone(rnd.uniform(.08, .16), .01, rnd.uniform(.15, .35), (gx, gy, .1), rnd.choice((LA3, (.50, .66, .30), LA)), v=5)
    cay_gao(X - 7.5, 4.6)
    for k in range(6): cyl(.08, 1.4, (X + 4.1 + (k % 2) * .9, 6.2 + (k // 2) * 1.3, .4), GO2, v=8)   # cọc bến
    box((1.1, 3.4, .08), (X + 4.55, 7.5, .75), GO)                                         # sàn bến
    box((1.0, 4.2, .3), (X + 6.4, 9.0, .15), GO2, bevel=.1)                                 # đò
    box((.8, 1.4, .5), (X + 6.4, 9.3, .45), TRANH, rot=(0, 0, 0), bevel=.15)                # mui đò
    nha_nho(X - 13, 4.6, seed=261); nha_nho(X + 12.5, 4.4, seed=262)
    dong_rom(X + 9.5, 2.6)
    H = 2.25
    for k, lx in enumerate((-4.5, -1.5, 1.5, 4.5)):
        cx, cy = X + lx, 3.1
        for dx in (-1.1, 1.1):
            for dy in (-.75, .75):
                cyl(.045, H + (.15 if dy > 0 else 0), (cx + dx, cy + dy, (H + (.15 if dy > 0 else 0)) / 2), TRE, grp='cho_leu', v=8)
        box((2.7, 2.0, .1), (cx, cy, H + .12), LA2 if k % 2 else TRANH, rot=(-.12, 0, 0), grp='cho_leu', bevel=.04)
        box((2.2, .9, .08), (cx, cy - .35, .55), (.70, .60, .38), grp='cho_leu')            # mặt chõng
        for dx in (-1.0, 1.0):
            for dy in (-.75, .05): cyl(.03, .55, (cx + dx, cy + dy, .27), TRE, grp='cho_leu', v=6)
        goods = ((GAO, KHOAI, LA3), (MUOI, DAUPHU, GAO), (LA3, KHOAI, MUOI), (MET, GAO, LA3))[k]
        for j, col in enumerate(goods):
            mx = cx - .7 + j * .7
            cyl(.3, .03, (mx, cy - .35, .61), MET, grp='cho_hang', v=18)
            if col == DAUPHU:
                for q in range(4): box((.12, .12, .06), (mx - .08 + (q % 2) * .16, cy - .43 + (q // 2) * .16, .66), DAUPHU, grp='cho_hang')
            else:
                cone(.26, .04, .1, (mx, cy - .35, .67), col, grp='cho_hang', v=14)
            if j == 1: cyl(.3, .03, (mx, cy - .35, .61), MET, grp='cho_vang', v=18); cone(.2, .03, .07, (mx, cy - .35, .66), col, grp='cho_vang', v=14)
    for k, gx in enumerate((-6.4, -3.0, 3.0, 6.6)):                                         # quang gánh dưới đất
        for dx in (-.35, .35):
            cone(.2, .24, .22, (X + gx + dx, 2.0, .11), THUNG, grp='cho_hang' if k else 'cho_vang', v=12)
        cyl(.025, 1.3, (X + gx, 2.0, .34), TRE, rot=(0, 1.5708, 0), grp='cho_hang' if k else 'cho_vang', v=6)
    ox, oy = X + 0.0, 1.95                                                                  # cột đấu chung
    cyl(.07, 2.2, (ox, oy, 1.1), GO, grp='cho_dau', v=10)
    box((.6, .06, .06), (ox, oy, 2.05), GO, grp='cho_dau')
    cyl(.09, .36, (ox + .22, oy - .05, 1.55), TRE, grp='cho_dau', v=12)                    # ống bương đấu
    for q in range(4): torus_(.093, .006, (ox + .22, oy - .05, 1.42 + q * .08), (.18, .16, .12), grp='cho_dau')
    line((ox + .22, oy - .05, 1.73), (ox + .22, oy, 2.02), .006, DEN, grp='cho_dau')
    box((.5, .03, .6), (ox - .32, oy - .08, 1.25), (.80, .70, .48), grp='cho_dau')         # phên giá nhỏ
    for q in range(4):
        box((.12, .02, .08), (ox - .44, oy - .1, 1.45 - q * .13), (.92, .85, .62), grp='cho_dau')
        for w_ in range(1 + q % 3): box((.012, .012, .08), (ox - .3 + w_ * .05, oy - .1, 1.45 - q * .13), THAN, grp='cho_dau')
    for q in range(7):                                                                      # chồng rổ đan
        for c_ in range(2):
            cone(.24, .17, .14, (X + 4.3 + c_ * .5, 1.75, .07 + q * .1), (.74, .62, .36) if q % 2 else (.68, .56, .32), grp='cho_ro', v=14)


# ---------- 25/12 lượt 10:23 (tập 27 «Một đồng vốn, mười người làm»): tre mua bằng vốn góp – đống tre ở bến chợ, tre/nan/rổ ở xóm, hố bùn ngâm tre ----------
TREV_G = ('tre_ben', 'tre_xom', 'nan', 'ro_xep', 'ngam')
TRE_XANH = (.50, .62, .30); TRE_VANG = (.80, .72, .42); BUN = (.28, .22, .16); NAN = (.86, .76, .50)


def _dong_tre(cx, cy, L, grp, seed, rows=(6, 5, 3), r=.055):
    rnd = random.Random(seed)
    for row, n in enumerate(rows):
        for i in range(n):
            y = cy + (i - (n - 1) / 2) * 2 * r
            z = r + row * 2 * r * .87
            l = L * rnd.uniform(.9, 1.05)
            cyl(r * rnd.uniform(.85, 1.1), l, (cx + rnd.uniform(-.15, .15), y, z), TRE_XANH if (i + row) % 3 else TRE_VANG, rot=(0, 1.5708, 0), grp=grp, v=8)
    for dx in (-L * .3, L * .3):                                                            # 2 vòng lạt buộc
        box((.04, len(rows) and rows[0] * 2 * r + .04, .04), (cx + dx, cy, 2 * r * len(rows) * .87 + .01), (.62, .50, .28), grp=grp)


def tre_von(B):
    """B.von=1 (set 'xuong'; dùng cùng cho=1 và xom=1). Khóa b3 (mỗi khóa hiện 1 nhóm):
    tre_ben 1 – đống tre (14 cây nằm dọc x, buộc lạt) sau lều 4 ở chợ bãi bồi gần bến: tâm (CX+7.6, 5.2), x 5.8..9.4, cao ~.3;
                đặc tả dac_ta(CX+7.6, 5.2, .2, 2.6, .8, 34);
    tre_xom 1 – đống tre trong xóm trước nhà 2: tâm (X0-.5, 2.3), x -2.2..1.2 + 3 cây chẻ đôi bên cạnh (X0+1.6..);
    nan 1     – bó nan, nong nan phơi, rổ đang đan dưới đất ở xóm (X0+2.2, 2.25);
    ro_xep 1  – 6 chồng rổ thành phẩm ở xóm x X0+3.7..5.3, y 2.2/2.55 (cao dần khi kèm ro_nhieu – chưa dùng);
    ngam 1    – hố bùn ngâm tre trước nhà 1 trong xóm: tâm (X0-8.6, -1.7) 3.2×1.3, đầu tre nhô lên; đặc tả dac_ta(X0-8.6, -1.7, .1, 2.4, 1.0, 34).
    Chỗ đứng: xóm y 0..1.4 (hố ngâm thì người đứng y ≥ -.6 phía sau hố hoặc x ngoài -10.4..-6.8)."""
    CX = B.get('cho_x', -60); X = B.get('xom_x', 60)
    _dong_tre(CX + 7.6, 5.2, 3.6, 'tre_ben', 271)
    _dong_tre(X - .5, 2.3, 3.4, 'tre_xom', 272, rows=(5, 4, 2))
    for k in range(3):                                                                      # tre chẻ đôi (nửa ống)
        box((2.2, .09, .03), (X + 1.6 + k * .02, 1.95 + k * .14, .02), TRE_VANG, rot=(0, 0, .04 * k), grp='tre_xom')
    for k in range(4):                                                                      # bó nan
        for j in range(9):
            box((.95, .012, .01), (X + 2.0, 2.05 + k * .12 + j * .009, .01 + (j % 3) * .01), NAN, grp='nan')
    cyl(.5, .03, (X + 2.6, 2.45, .02), MET, grp='nan', v=20)                                # nong phơi nan
    for j in range(8): box((.9, .02, .012), (X + 2.6, 2.1 + j * .1, .04), NAN, grp='nan')
    cone(.24, .17, .12, (X + 1.7, 1.75, .06), (.74, .62, .36), grp='nan', v=14)            # rổ đang đan
    for j in range(6): line((X + 1.7, 1.75, .02), (X + 1.7 + .3 * math.cos(j), 1.75 + .3 * math.sin(j), .22), .006, NAN, grp='nan')
    for c_ in range(3):
        for r_ in range(2):
            for q in range(5 + (c_ + r_) % 3):
                cone(.24, .17, .14, (X + 3.7 + c_ * .55, 2.2 + r_ * .35, .07 + q * .1), (.74, .62, .36) if q % 2 else (.68, .56, .32), grp='ro_xep', v=14)
    hx, hy = X - 8.6, -1.7
    box((3.2, 1.3, .04), (hx, hy, .02), BUN, grp='ngam')
    for dx, dy, w_, h_ in ((0, .72, 3.4, .14), (0, -.72, 3.4, .14), (1.68, 0, .14, 1.3), (-1.68, 0, .14, 1.3)):
        box((w_, h_, .12), (hx + dx, hy + dy, .06), (.56, .44, .30), grp='ngam')            # bờ đất đắp
    for k in range(6):
        cyl(.05, 1.8, (hx - 1.2 + k * .45, hy + (.25 if k % 2 else -.2), .08), TRE_XANH if k % 2 else TRE_VANG, rot=(0, 1.35, .25), grp='ngam', v=8)


# ---------- 26/12 lượt 00:23 (tập 28 «Cánh đồng thử nghiệm»): ruộng thử ở góc riêng x≈125 + đồ chọn/ngâm giống ở xóm ----------
RUONG_G = ('luong', 'luong_ma', 'ma_cu', 'ma_moi', 'day_cang', 'bien', 'do_luong', 'bo_chan',
           'chau', 'hat_noi', 'trung', 'noi', 'u_mam', 'nong_giong')
BUN_R = (.46, .38, .25); NUOC_R = (.42, .58, .52); BO = (.60, .50, .31); MA = (.40, .66, .26); MA2 = (.62, .66, .30); MA3 = (.26, .52, .18)
KHO = (.86, .74, .50); LUA = (.98, .52, .14)


def _ruong_show(b3):
    d = {g: bool(b3.get(g)) for g in RUONG_G}
    lon = bool(b3.get('lon')); kho = bool(b3.get('kho'))
    d['ma_cu'] = bool(b3.get('ma_cu')) and not lon; d['ma_cu_lon'] = bool(b3.get('ma_cu')) and lon
    d['ma_moi'] = bool(b3.get('ma_moi')) and not lon; d['ma_moi_lon'] = bool(b3.get('ma_moi')) and lon
    d['luong'] = bool(b3.get('luong')) or bool(b3.get('luong_ma'))
    d['r_nuoc'] = not kho; d['r_kho'] = kho
    return d


def ruong_thu(B):
    """B.ruong=1 (set 'xuong'): RUỘNG THỬ NGHIỆM ở góc riêng X0 = B.ruong_x (mặc định 125) – máy quay cộng X0 vào x (như xóm +60, chợ -60).
    Toạ độ địa phương (cộng X0): bờ đường lớn (chỗ đứng) y -0.8..1.5; bờ ruộng trước y 1.75; THỬA A (cách cũ) x -4.8..-0.2, THỬA B (cách mới)
    x 0.2..4.8, y 1.9..5.6 (người lội ruộng đứng trong thửa được – mặt nước phẳng); luống mạ x -12.6..-6.6 y 2.3..5.1; bãi cạn trồng đỗ x 5.6..12.6;
    mương ngang y 6.2..6.9 (đầu mương x -16 có bờ chặn khi bo_chan); ruộng xa y 7..26.
    Khóa b3: luong 1 (luống đất mạ), luong_ma 1 (mạ xanh trên luống), ma_cu 1 (A cấy dày lộn xộn), ma_moi 1 (B cấy thưa thẳng hàng),
    lon 1 (mạ đã lớn: A vàng gầy, B xanh đậm to), day_cang 1 (dây căng + 2 cọc cấy thẳng hàng ở B, y 2.6), bien 1 (2 thẻ tre đầu thửa x ±1.0 y 1.72: A 1 vạch, B 2 vạch),
    do_luong 1 (hàng đỗ ở bãi cạn), kho 1 (ruộng + mương cạn nứt nẻ), bo_chan 1 (bờ đất chặn đầu mương).
    Ở XÓM (cộng xom_x): chau 1 (chậu gỗ nước muối (4.0, 2.0) + thúng thóc + hũ muối), hat_noi 1 (lớp hạt lép nổi), trung 1 (quả trứng nổi),
    noi 1 (bếp ba hòn + nồi nước + lửa (-4.6, 2.15) trước nhà 1), u_mam 1 (rổ lót lá chuối ủ mầm (-5.8, 2.3)), nong_giong 1 (nong thóc giống (-1.4, 2.3)).
    Đặc tả: chậu dac_ta(X0+4.0, 2.0, .3, 1.3, .7, 40); thửa A/B dac_ta(R±2.5, 3.2, .1, 3.2, 1.6, 30); luống mạ dac_ta(R-9.6, 3.6, .1, 3.0, 1.4, 32)."""
    X = B.get('ruong_x', 125); XO = B.get('xom_x', 60)
    box((50, 90, .2), (X, 10, -.1), DAT)
    box((30, 2.4, .06), (X, .35, .03), (.74, .60, .40))                                   # bờ đường lớn
    box((50, 25, .04), (X, 1.7 + 12.5, .02), BUN_R)                                        # lòng ruộng
    for i in range(12): bui_tre(X - 24 + i * 4.4, 29 + (i % 3), n=5, hmax=8, seed=280 + i)
    nha_nho(X - 16, 31, seed=281); nha_nho(X + 15, 30, seed=282); cay(X + 21, 27, seed=283); cay(X - 22, 26, seed=284)
    rnd = random.Random(28)
    for i in range(110):                                                                   # cỏ ven đường
        gx, gy = rnd.uniform(X - 22, X + 22), rnd.uniform(-12, -1.1)
        cone(rnd.uniform(.08, .16), .01, rnd.uniform(.15, .35), (gx, gy, .1), rnd.choice((LA3, (.50, .66, .30), LA)), v=5)
    # mặt nước các thửa (r_nuoc) + mặt khô nứt (r_kho)
    pads = [(-21, -14.2, 1.9, 5.6), (-14, -5.2, 1.9, 5.6), (-4.8, -.2, 1.9, 5.6), (.2, 4.8, 1.9, 5.6), (13.2, 21, 1.9, 5.6)]
    for yy in (7.1, 12.2, 17.3, 22.4):
        for xx in (-21, -14, -7, 0, 7, 14):
            pads.append((xx + .15, xx + 6.85, yy, yy + 4.8))
    for x0, x1, y0, y1 in pads:
        box((x1 - x0, y1 - y0, .012), (X + (x0 + x1) / 2, (y0 + y1) / 2, .046), NUOC_R, grp='r_nuoc')
        box((x1 - x0, y1 - y0, .012), (X + (x0 + x1) / 2, (y0 + y1) / 2, .046), KHO, grp='r_kho')
        if y0 < 6:
            for k in range(int((x1 - x0) * 2.2)):                                          # vết nứt
                cx_, cy_ = rnd.uniform(x0 + .2, x1 - .2), rnd.uniform(y0 + .2, y1 - .2)
                box((rnd.uniform(.4, .9), .07, .012), (X + cx_, cy_, .056), (.30, .21, .13), rot=(0, 0, rnd.uniform(0, 3.14)), grp='r_kho')
    # bờ ruộng
    for y in (1.75, 5.8, 6.95, 12.05, 17.15, 22.25):
        box((44, .32, .2), (X, y, .1), BO, bevel=.04)
    for x, y0, y1 in ((-14.1, 1.8, 5.8), (-5.0, 1.8, 5.8), (0, 1.8, 5.8), (5.0, 1.8, 5.8), (13.1, 1.8, 5.8)):
        box((.3, y1 - y0, .18), (X + x, (y0 + y1) / 2, .09), BO, bevel=.04)
    for yy in (7.1, 12.2, 17.3):
        for xx in (-14, -7, 0, 7, 14):
            box((.26, 4.9, .16), (X + xx, yy + 2.45, .08), BO)
    # mương ngang
    box((44, .7, .012), (X, 6.37, .05), NUOC_R, grp='r_nuoc'); box((44, .7, .012), (X, 6.37, .05), KHO, grp='r_kho')
    box((.9, 1.0, .35), (X - 16, 6.37, .17), (.52, .40, .26), grp='bo_chan', bevel=.12)
    # bãi cạn trồng đỗ
    box((7.8, 3.7, .05), (X + 9.1, 3.75, .05), DAT2)
    for r_ in range(11):
        for k in range(9):
            ball(.1, (X + 5.8 + r_ * .65, 2.15 + k * .4, .13), LA if k % 2 else LA3, scale=(1, 1, .8), grp='do_luong', smooth=False)
    # luống mạ
    for k, ly in enumerate((2.6, 3.7, 4.8)):
        box((6.0, .65, .12), (X - 9.6, ly, .07), (.50, .40, .26), grp='luong', bevel=.05)
        box((5.9, .58, .06), (X - 9.6, ly, .15), MA, grp='luong_ma')
        for q in range(14): cone(.05, .01, .16, (X - 12.4 + q * .43, ly + rnd.uniform(-.2, .2), .22), MA3, grp='luong_ma', v=5)
    # mạ cấy
    for i in range(9):
        for j in range(8):
            px, py = X - 4.5 + i * .5 + rnd.uniform(-.13, .13), 2.15 + j * .46 + rnd.uniform(-.13, .13)
            cone(.045, .008, .2, (px, py, .14), MA, grp='ma_cu', v=5)
            cone(.05, .008, .3, (px, py, .19), MA2, grp='ma_cu_lon', v=5)
    for i in range(6):
        for j in range(6):
            px, py = X + .6 + i * .76, 2.25 + j * .6
            cone(.055, .008, .22, (px, py, .15), MA, grp='ma_moi', v=5)
            cone(.12, .01, .5, (px, py, .29), MA3, grp='ma_moi_lon', v=6)
            for a in (-.35, .35): cone(.07, .008, .36, (px + a * .25, py, .22), MA3, rot=(0, a, 0), grp='ma_moi_lon', v=5)
    for x in (.35, 4.65): cyl(.025, .7, (X + x, 2.6, .35), TRE, grp='day_cang', v=6)
    line((X + .35, 2.6, .3), (X + 4.65, 2.6, .3), .006, (.92, .88, .76), grp='day_cang')
    for k, x in enumerate((-1.0, 1.0)):
        cyl(.03, 1.0, (X + x, 1.72, .5), TRE, grp='bien', v=6)
        box((.32, .03, .22), (X + x, 1.69, .9), (.92, .85, .62), grp='bien')
        for w_ in range(k + 1): box((.03, .012, .15), (X + x - .05 + w_ * .1, 1.67, .9), THAN, grp='bien')
    # ---- đồ chọn / ngâm giống ở xóm ----
    cx_, cy_ = XO + 4.0, 2.0
    cyl(.4, .32, (cx_, cy_, .16), GO2, grp='chau', v=24)
    cyl(.36, .02, (cx_, cy_, .3), NUOC_R, grp='chau', v=24)
    cone(.26, .3, .32, (cx_ + .8, cy_ + .1, .16), THUNG, grp='chau', v=14); cyl(.27, .02, (cx_ + .8, cy_ + .1, .32), THOC, grp='chau', v=14)
    cyl(.12, .26, (cx_ - .65, cy_ + .2, .13), SET2, grp='chau', v=12); cyl(.1, .02, (cx_ - .65, cy_ + .2, .27), MUOI, grp='chau', v=12)
    cyl(.33, .012, (cx_, cy_, .315), (.82, .72, .44), grp='hat_noi', v=24)
    for k in range(30):
        a = rnd.uniform(0, 6.28); rr = rnd.uniform(0, .3)
        ball(.018, (cx_ + rr * math.cos(a), cy_ + rr * math.sin(a), .325), (.70, .60, .34), scale=(1.6, 1, .6), grp='hat_noi', smooth=False)
    ball(.05, (cx_ + .08, cy_ - .1, .32), (.97, .95, .90), scale=(1, 1, 1.3), grp='trung')
    nx, ny = XO - 4.6, 2.15
    for a in (0, 2.1, 4.2): ball(.1, (nx + .2 * math.cos(a), ny + .2 * math.sin(a), .08), DA, scale=(1, 1, 1.2), grp='noi', smooth=False)
    ball(.24, (nx, ny, .34), SET2, scale=(1, 1, .8), grp='noi'); cyl(.17, .03, (nx, ny, .52), DEN, grp='noi', v=16)
    for a in (0, 1.6, 3.2, 4.7): cone(.06, .0, .22, (nx + .07 * math.cos(a), ny + .07 * math.sin(a), .12), LUA, grp='noi', v=6)
    ux, uy = XO - 5.8, 2.3
    cone(.3, .2, .16, (ux, uy, .08), (.74, .62, .36), grp='u_mam', v=14)
    for a in range(5): box((.5, .16, .01), (ux + .05 * math.cos(a), uy, .17 + a * .005), LA, rot=(0, 0, a * .6), grp='u_mam')
    cyl(.5, .03, (XO - 1.4, 2.3, .03), MET, grp='nong_giong', v=22); cyl(.45, .02, (XO - 1.4, 2.3, .05), THOC, grp='nong_giong', v=22)
