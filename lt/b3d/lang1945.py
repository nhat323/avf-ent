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
    GROUPS.clear(); SWAY.clear(); SMOKE.clear(); WHEELS.clear(); BULBS.clear(); KIM.clear(); MAG.clear(); SPIN.clear(); TUOI_W.clear(); FOAM.clear(); DET_W.clear(); VAN_HUB.clear(); PM_SPIN.clear()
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
        box((w + 1.2, L + .2, .28), (x, y + sg * (d / 2 + .6) / 2, h + .6), TRANH, rot=(-sg * s, 0, 0), bevel=.06, grp='lan_mai')
    box((w + 1.0, .26, .24), (x, y, h + 1.2), TRANH2, bevel=.06, grp='lan_mai')
    box((w, .15, h), (x, y + d / 2, h / 2), TUONG, grp='lan_mai')           # vách sau (28/12: nhóm lan_mai – ẩn khi b3.chay_xong)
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
    box((2.6, .9, .08), (x + 1.6, y + 1.6, .9), GO, bevel=.02, grp='lan_mai')
    for dx in (-1.2, 1.2):
        for dy in (-.35, .35): box((.08, .08, .9), (x + 1.6 + dx, y + 1.6 + dy, .45), GO2, grp='lan_mai')
    for k in range(3):
        torus_(.16, .05, (x + .8 + k * .45, y + 1.5, 1.0), DONG, grp='lan_mai')
    box((.3, .14, .12), (x + 2.3, y + 1.5, 1.0), (.75, .15, .12), grp='lan_mai')           # nam châm đỏ
    box((.5, .35, .3), (x + 2.8, y + 1.6, 1.09), (.22, .22, .24), bevel=.02, grp='lan_mai') # hộp pin
    # bóng đèn treo giữa xưởng (tắt: xám; sáng: vàng + quầng)
    cyl(.01, 1.0, (x + .4, y + .4, h - .5), DEN, v=4, grp='lan_mai')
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
        if B.get('tuoi'): tuoi_nuoc(B)
        if B.get('det'): det_vai(B)
        if B.get('van'): van_chuyen(B)
        if B.get('chay'): chay_lan(B)
        if B.get('dung'): dung_lai(B)
        if B.get('kho'): kho_chung(B)
        if B.get('nuoc'): lang_chai(B)
        if B.get('may'): phong_may(B)
        if B.get('may') or B.get('cho') or B.get('kho'): the_luc(B)
        if B.get('van') or B.get('cho') or B.get('kho'): cach_mang(B)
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
    if TUOI_W or GROUPS.get('con'): animate_tuoi(tt, b3)
    if GROUPS.get('det_lan') or GROUPS.get('kc_lanh'): show.update(_det_show(b3)); animate_det(tt, b3)
    if VAN_HUB:
        for g in VAN_G: show[g] = bool(b3.get(g))
        animate_van(tt, b3)
    if GROUPS.get('chay_xong'):
        for g in CHAY_G: show[g] = bool(b3.get(g))
    if GROUPS.get('lan_cot'):
        for g in DUNG_G: show[g] = bool(b3.get(g))
    if GROUPS.get('leu_om'):
        for g in NUOC_G: show[g] = bool(b3.get(g))
    if GROUPS.get('pm_cot'):
        for g in PM_G: show[g] = bool(b3.get(g))
        animate_pm(tt, b3)
    if any(GROUPS.get(g) for g in TL_G):
        for g in TL_G: show[g] = bool(b3.get(g))
    if any(GROUPS.get(g) for g in CM_G):
        for g in CM_G: show[g] = bool(b3.get(g))
    if GROUPS.get('kho_cot') or GROUPS.get('kho_thap'):
        for g in KHO_G: show[g] = bool(b3.get(g))
        show['cua_dong'] = bool(b3.get('kho_vach')) and not b3.get('cua_mo')
        show['khoa3'] = bool(b3.get('khoa3')) and not b3.get('cua_mo')
    show['lan_mai'] = not (b3.get('chay_xong') or b3.get('lan_cot'))
    show['chai_tat'] = show['chai'] and not (on and b3.get('den_o') == 'ban')
    show['chai_sang'] = show['chai'] and on and b3.get('den_o') == 'ban'
    show['chai_treo_tat'] = show['chai_treo'] and not (on and b3.get('den_o') != 'ban')
    show['chai_treo_sang'] = show['chai_treo'] and on and b3.get('den_o') != 'ban'
    for g, v in show.items():
        for o in GROUPS.get(g, []): o.hide_render = not v
    if b3.get('chay_xong') or b3.get('lan_cot'):
        for g in ('den_tat', 'den_sang'):
            for o in GROUPS.get(g, []): o.hide_render = True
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


# ---------- 26/12 lượt 10:23 (tập 29 «Nước không còn là vấn đề»): bến tưới (guồng tưới ống bương, máng, kè, gầu dai, guồng đạp) ở góc riêng x≈190 ----------
TUOI_G = ('con', 'ong_thang', 'ong_nghieng', 'nuoc_do', 'nuoc_vao', 'mang', 'nuoc_mang', 'mang_ro', 'mang_sua', 'ke', 'gau', 'ranh',
          'dap', 'mang_r', 'khung_cui')
NUOC_S = (.30, .50, .52); BOT = (.92, .95, .95); SET_SET = (.56, .42, .26)
TUOI_W, FOAM = [], []


def _con_tuoi(x, y, zc, r, grp='con'):
    """guồng tưới (cọn) – vành tre bán kính r, trục theo y tại (x, y, zc); 12 ống bương buộc ở mép trước (y-.55): ong_thang | ong_nghieng"""
    bpy.ops.object.empty_add(location=(x, y, zc)); hub = bpy.context.object
    kids = [cyl(.13, 1.3, (x, y, zc), GO2, rot=(1.5708, 0, 0), grp=grp, v=10)]
    for sy in (-.5, .5):
        kids.append(torus_(r, .05, (x, y + sy, zc), TRE, rot=(1.5708, 0, 0), grp=grp))
        for k in range(12):
            a = k * math.pi / 6
            kids.append(box((.05, .05, r * 2), (x, y + sy, zc), TRE, rot=(0, a, 0), grp=grp))
    for k in range(12):
        a = k * math.pi / 6 + math.pi / 12
        px, pz = x + r * math.sin(a), zc + r * math.cos(a)
        kids.append(box((.4, 1.1, .05), (px, y, pz), TRE, rot=(0, a, 0), grp=grp))                 # cánh hứng dòng
        for g, tilt in (('ong_thang', 0.0), ('ong_nghieng', .55)):
            # ống bương: nằm tiếp tuyến với vành; ong_nghieng chúc miệng lệch thêm
            kids.append(cyl(.075, .62, (x + (r + .08) * math.sin(a), y - .62, zc + (r + .08) * math.cos(a)), (.58, .64, .30),
                            rot=(0, a + 1.5708 + tilt, 0), grp=g, v=10))
    bpy.context.view_layer.update()
    for o in kids:
        o.parent = hub; o.matrix_parent_inverse = hub.matrix_world.inverted()
    TUOI_W.append(hub)
    for sy in (-.95, .95):                                                                           # 2 giá chữ A đỡ trục
        for dx in (-.7, .7):
            line((x + dx, y + sy, -.85), (x, y + sy, zc + .1), .07, GO, grp=grp)
    return hub


def _mang(pts, r=.11, grp='mang'):
    """máng bương bổ đôi nối nhiều đoạn qua pts [(x,y,z)…]; khớp nối ở mỗi điểm giữa; cọc chéo đỡ"""
    J = []
    for a, b in zip(pts, pts[1:]):
        n = max(1, int(math.dist(a, b) / 2.4))
        for k in range(n):
            p = tuple(a[i] + (b[i] - a[i]) * k / n for i in range(3)); q = tuple(a[i] + (b[i] - a[i]) * (k + 1) / n for i in range(3))
            line(p, q, r, TRE, grp=grp)
            line((p[0], p[1], p[2] + .07), (q[0], q[1], q[2] + .07), r * .62, NUOC_R, grp='nuoc_mang')
            J.append(q)
            if p[2] > .3:
                for s in (-1, 1): line((p[0] + s * .35, p[1] - .02, 0), (p[0] - s * .1, p[1], p[2] - .05), .03, GO, grp=grp)
    for q in J[:-1]:
        cyl(r * 1.25, .12, q, (.45, .52, .24), rot=(1.5708, 0, math.atan2(1, 0)), grp=grp, v=10)
        ball(r * 1.35, q, (.48, .36, .24), scale=(1.1, 1, .9), grp='mang_sua', smooth=False)          # đất sét trát khớp
        if q[2] > .25:
            line((q[0], q[1] - .06, q[2] - .1), (q[0], q[1] - .06, .02), .012, NUOC_S, grp='mang_ro')     # nước rỉ
            cyl(.22, .01, (q[0], q[1] - .06, .015), (.40, .30, .20), grp='mang_ro', v=12)                # vệt ướt dưới đất
    return J


def tuoi_nuoc(B):
    """B.tuoi=1 (set 'xuong'): BẾN TƯỚI ở góc riêng X0 = B.tuoi_x (mặc định 190) – máy quay cộng X0 vào x (như ruộng +125).
    Toạ độ địa phương: bờ bãi bồi (chỗ đứng) y -0.8..2.5 (đất cao, mép bờ y 3.0); sông chảy ngang theo x (trái → phải), mặt nước THẤP hơn bờ
    (z -.75) y 3.0..7.8; bờ bên kia y ≥ 7.8 có luỹ tre. GUỒNG TƯỚI (cọn) trục theo y tại (0, 5.4), tâm z 1.15, bán kính 2.0 (đỉnh z≈3.2);
    MÁNG bương từ đỉnh guồng (-.5, 4.35, 2.95) qua (-5.5, 3.4, 1.5) xuống (-11, 2.6, .35) rồi chạy trên bờ tới x -20 (về ruộng thử);
    KÈ cọc phễu ở x -6..-1.3 dồn dòng vào chân guồng; GẦU DAI (gầu + 4 dây) ở (5.5, 3.25) – 2 người tát đứng (4.4, 2.2) và (6.6, 2.2);
    RÃNH đất ướt từ gầu chạy sang trái y 2.7; GUỒNG ĐẠP chân (máng gỗ dốc từ sông lên bờ + chuỗi bàn gỗ + trục bàn đạp + tay vịn) ở x 9..12.5,
    người đạp đứng (8.7, 1.9) và (10.1, 1.9).
    Khóa b3: con 1 (guồng + giá), con_quay <rad/s> (.25 chậm rì, .9 đều), ong 'thang'|'nghieng' (cách buộc ống), nuoc_do 1 (nước đổ ra sau
    rơi xuống sông), nuoc_vao 1 (nước đổ trúng máng), mang 1, nuoc_mang 1 (nước trong máng), mang_ro 1 (rò ở khớp), mang_sua 1 (đất sét trát khớp),
    ke 1, gau 1, ranh 1, dap 1, dap_quay 1, dong 'cham'|'manh' (bọt nước trôi chậm/nhanh).
    Ở RUỘNG (cộng ruong_x): mang_r 1 (máng bương dẫn nước đổ vào góc thửa B (4.6, 5.5)). Ở XÓM (cộng xom_x): khung_cui 1 (khung cửi cũ gãy chân (-1.4, 2.4)).
    Đặc tả: guồng dac_ta(X0, 5.4, 1.4, 6.5, 1.0, 26); đỉnh guồng + máng dac_ta(X0-.3, 4.5, 2.9, 3.2, .4, 34); kè dac_ta(X0-3.6, 5.2, -.6, 4.2, 2.6, 30);
    gầu dac_ta(X0+5.5, 3.6, -.3, 2.8, 2.0, 34); rãnh dac_ta(X0+2.0, 2.7, .02, 2.6, 1.6, 32); khớp máng dac_ta(X0-8.2, 3.0, .9, 2.4, .6, 36);
    guồng đạp dac_ta(X0+10.6, 3.6, .2, 4.0, 1.8, 30)."""
    X = B.get('tuoi_x', 190); XO = B.get('xom_x', 60); RX = B.get('ruong_x', 125)
    box((60, 17, .2), (X, 3.0 - 8.5, -.1), DAT)                                                     # bờ bãi bồi (đất cao)
    box((60, 40, .2), (X, 7.8 + 20, -.1), DAT)                                                      # bờ bên kia
    box((60, 4.8, .2), (X, 5.4, -.95), BUN_R)                                                       # lòng sông
    box((60, 4.8, .02), (X, 5.4, -.75), NUOC_S)                                                     # mặt nước
    box((60, .1, .8), (X, 3.02, -.4), DAT2); box((60, .1, .8), (X, 7.78, -.4), DAT2)                # vách bờ
    box((60, 2.4, .02), (X, .6, .012), (.74, .60, .40))                                             # lối đi trên bãi
    rnd = random.Random(29)
    for i in range(130):
        gx, gy = rnd.uniform(X - 26, X + 26), rnd.uniform(-12, 2.9)
        if -.6 < gy < 1.9: continue
        cone(rnd.uniform(.08, .16), .01, rnd.uniform(.15, .35), (gx, gy, .1), rnd.choice((LA3, (.50, .66, .30), LA)), v=5)
    for i in range(13): bui_tre(X - 26 + i * 4.3, 10 + (i % 3) * 1.2, n=5, hmax=8, seed=290 + i)
    cay_gao(X - 17, 9.6); cay(X + 18, 11, seed=299); dong_rom(X + 15.5, 1.8)
    for i in range(16):                                                                             # bọt nước trôi
        o = box((rnd.uniform(.3, .7), .08, .015), (X, rnd.uniform(3.5, 7.4), -.735), BOT)
        FOAM.append((o, rnd.uniform(0, 50), X))
    # guồng tưới + máng
    _con_tuoi(X, 5.4, 1.15, 2.0)
    line((X + .1, 4.6, 3.05), (X - .45, 4.38, 2.98), .14, NUOC_R, grp='nuoc_vao')
    box((.28, .3, .22), (X - .05, 4.55, 3.05), NUOC_R, grp='nuoc_vao')
    line((X + .55, 6.05, 3.05), (X + .7, 6.15, -.72), .13, (.70, .85, .90), grp='nuoc_do')
    line((X + .9, 5.9, 2.9), (X + 1.2, 6.0, -.72), .1, (.70, .85, .90), grp='nuoc_do')
    cyl(.35, .02, (X + .8, 6.1, -.72), BOT, grp='nuoc_do', v=12)
    _mang([(X - .45, 4.35, 2.95), (X - 5.5, 3.4, 1.5), (X - 11, 2.6, .3), (X - 22, 2.6, .25)])
    # kè cọc phễu
    for (x0, y0), (x1, y1) in (((-6.2, 3.5), (-1.3, 4.6)), ((-6.2, 7.5), (-1.3, 6.2))):
        for k in range(11):
            t = k / 10; px, py = X + x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
            cyl(.06, 1.2, (px, py, -.35), GO, grp='ke', v=8)
            if k % 2: ball(.16, (px + .1, py, -.68), DA, scale=(1.3, 1, .6), grp='ke', smooth=False)
    # gầu dai
    gx_, gy_ = X + 5.5, 3.75
    cone(.34, .2, .32, (gx_, gy_, -.45), (.70, .56, .32), rot=(.35, 0, 0), grp='gau', v=12)
    for hx in (-1.0, 1.0):
        for dz in (0, .08):
            line((gx_ + hx * .3, gy_, -.3 + dz), (gx_ + hx * 1.05, 2.25, .95 + dz), .012, (.55, .45, .30), grp='gau')
    # rãnh đất ướt
    box((7.4, .8, .012), (X + 1.9, 2.6, .02), (.40, .30, .20), grp='ranh')
    box((7.2, .45, .012), (X + 1.9, 2.6, .03), (.34, .55, .62), grp='ranh')
    for k in range(5): cyl(.35 - k * .05, .012, (X - 1.9 - k * .4, 2.6 + (k % 2) * .15, .025), (.44, .34, .22), grp='ranh', v=10)
    # guồng đạp chân
    a, b = (X + 12.4, 5.3, -.75), (X + 9.6, 2.75, .55)
    line(a, b, .22, GO, grp='dap'); line((a[0], a[1], a[2] + .2), (b[0], b[1], b[2] + .2), .16, NUOC_R, grp='dap')
    for k in range(9):
        t = (k + .5) / 9
        box((.06, .4, .26), (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t + .32), GO2,
            rot=(0, 0, math.atan2(b[1] - a[1], b[0] - a[0])), grp='dap')
    for px in (8.6, 10.2):
        cyl(.06, 1.7, (X + px, 2.75, .85), GO, grp='dap', v=8)
    box((1.9, .07, .07), (X + 9.4, 2.55, 1.5), GO2, grp='dap')                                       # tay vịn
    bpy.ops.object.empty_add(location=(X + 9.4, 2.75, .65)); dh = bpy.context.object
    dk = [cyl(.09, 1.7, (X + 9.4, 2.75, .65), GO2, rot=(0, 1.5708, 0), grp='dap', v=10)]
    for px in (8.8, 10.0):
        for k in range(4):
            dk.append(box((.06, .5, .06), (X + px, 2.75, .65), GO, rot=(k * .785, 0, 0), grp='dap'))
    bpy.context.view_layer.update()
    for o in dk: o.parent = dh; o.matrix_parent_inverse = dh.matrix_world.inverted()
    TUOI_W.append(('dap', dh))
    line((X + 9.3, 2.8, .5), (X + 6.8, 2.8, .1), .12, GO, grp='dap')
    # --- ruộng thử: máng bương dẫn nước vào góc thửa B ---
    pts = [(RX + 14.5, 6.6, .9), (RX + 9.0, 6.0, .6), (RX + 5.0, 5.45, .42)]
    for p, q in zip(pts, pts[1:]):
        line(p, q, .11, TRE, grp='mang_r'); line((p[0], p[1], p[2] + .07), (q[0], q[1], q[2] + .07), .07, NUOC_R, grp='mang_r')
        for s in (-1, 1): line((q[0] + s * .3, q[1], 0), (q[0], q[1], q[2] - .05), .03, GO, grp='mang_r')
    line((RX + 5.0, 5.45, .45), (RX + 4.7, 5.3, .06), .08, NUOC_R, grp='mang_r')
    cyl(.35, .01, (RX + 4.6, 5.25, .06), BOT, grp='mang_r', v=12)
    # --- xóm: khung cửi cũ, gãy một chân ---
    kx, ky = XO - 1.4, 2.4
    for dx, dy, h in ((-.55, -.35, .95), (.55, -.35, .95), (-.55, .35, 1.25), (.55, .35, .7)):
        box((.07, .07, h), (kx + dx, ky + dy, h / 2), GO, grp='khung_cui', rot=(0, .25 if h < .8 else 0, 0))
    box((1.25, .07, .07), (kx, ky - .35, .9), GO2, grp='khung_cui'); box((1.25, .08, .08), (kx, ky + .35, 1.2), GO2, grp='khung_cui')
    for k in range(9): line((kx - .4 + k * .1, ky - .35, .9), (kx - .4 + k * .1, ky + .35, 1.2), .006, (.90, .86, .74), grp='khung_cui')
    box((.9, .5, .02), (kx, ky, .92), (.88, .82, .66), rot=(.4, 0, 0), grp='khung_cui')


def animate_tuoi(tt, b3):
    show = {g: bool(b3.get(g)) for g in TUOI_G}
    show['ong_thang'] = show['con'] and b3.get('ong', 'nghieng') == 'thang'
    show['ong_nghieng'] = show['con'] and b3.get('ong', 'nghieng') != 'thang'
    for g, v in show.items():
        for o in GROUPS.get(g, []): o.hide_render = not v
    w = float(b3.get('con_quay', 0) or 0)
    for h in TUOI_W:
        if isinstance(h, tuple): h[1].rotation_euler[0] = tt * (2.2 if b3.get('dap_quay') else 0.0)
        else: h.rotation_euler[1] = tt * w
    sp = {'cham': .25, 'manh': 1.5}.get(b3.get('dong'), .6)
    for o, ph, X in FOAM:
        o.location.x = X - 25 + ((ph + tt * sp) % 50)


# ---------- 27/12 lượt 00:23 (tập 30 «Xưởng dệt của người phụ nữ»): LÁN DỆT ở góc riêng x≈250 + khung cửi ở xóm + vải ở chợ ----------
DET_G = ('det_lan', 'k1', 'k2', 'k3', 'vai_cuon', 'thoi_bay', 'thoi_roi', 'xa1', 'xa2', 'xa_tay', 'bong', 'cung', 'ngam_gai', 'gai_bo',
         'phoi_soi', 'phoi_vai', 'nhuom', 'vai_chong', 'det_den', 'kc_gay', 'kc_lanh', 'cho_vai')
DET_W = []
SOI = (.94, .92, .84); GAI_X = (.36, .56, .24); VAI_MOC = (.88, .82, .66); VAI_NAU = (.46, .28, .16); BONG = (.97, .97, .95)


def _khung_cui(x, y, grp, gay=False, vai=None, thoi=None):
    """khung cửi gỗ (rộng 1.3 theo x, sâu 1.0 theo y): người dệt ngồi phía TRƯỚC (y - .9). Trục cuộn vải trước (y-.45, z .7),
    trục sợi sau (y+.45, z .95), go (y), lược (y-.2), dải sợi dọc giữa hai trục; ghế ngồi (y-.85). gay=True: một chân gãy, khung nghiêng."""
    for dx, dy, h in ((-.62, -.45, .95), (.62, -.45, .95), (-.62, .45, 1.6), (.62, .45, 1.6 if not gay else .7)):
        box((.07, .07, h), (x + dx, y + dy, h / 2), GO, grp=grp, rot=(0, .25 if gay and h < .8 else 0, 0))
    for dy in (-.45, .45): box((.07, 1.0, .07), (x - .62, y, .9 if dy < 0 else .9), GO2, grp=grp) if dy < 0 else None
    box((.07, 1.0, .07), (x + .62, y, .9), GO2, grp=grp)
    cyl(.05, 1.3, (x, y - .45, .72), GO2, rot=(0, 1.5708, 0), grp=grp, v=10)                    # trục cuộn vải
    cyl(.06, 1.3, (x, y + .45, .95), GO2, rot=(0, 1.5708, 0), grp=grp, v=10)                    # trục sợi
    box((1.3, .07, .07), (x, y + .45, 1.58 if not gay else 1.2), GO2, grp=grp)                  # xà trên
    if not gay:
        box((1.05, .9, .004), (x, y, .86), SOI, rot=(-.26, 0, 0), grp=grp)                      # lớp sợi dọc
        for k in range(10): line((x - .45 + k * .1, y - .45, .76), (x - .45 + k * .1, y + .45, .99), .004, (.80, .76, .66), grp=grp, v=4)
        box((1.1, .05, .3), (x, y, 1.15), (.70, .56, .36), grp=grp)                             # go (khung nhấc sợi)
        line((x - .55, y, 1.32), (x - .55, y + .45, 1.58), .008, (.55, .45, .30), grp=grp)
        line((x + .55, y, 1.32), (x + .55, y + .45, 1.58), .008, (.55, .45, .30), grp=grp)
        box((1.15, .06, .12), (x, y - .2, .9), GO, grp=grp)                                      # lược (khổ)
        box((.08, .5, .05), (x - .3, y + .25, .08), GO2, grp=grp); box((.08, .5, .05), (x + .3, y + .25, .08), GO2, grp=grp)   # bàn đạp go
        box((1.0, .3, .06), (x, y - .9, .42), GO, grp=grp)                                       # ghế ngồi dệt
        for dx in (-.4, .4): box((.06, .25, .42), (x + dx, y - .9, .21), GO2, grp=grp)
        if vai: cyl(.09, 1.05, (x, y - .45, .72), VAI_MOC, rot=(0, 1.5708, 0), grp=vai, v=14)  # vải đã dệt cuộn ở trục trước
        if thoi:
            box((2.4, .14, .05), (x, y - .25, .84), GO, grp=thoi)                               # ray thoi rộng ra hai bên
            for sx in (-1, 1):
                box((.42, .18, .16), (x + sx * 1.0, y - .25, .92), GO2, grp=thoi)               # hộp thoi hai đầu
                line((x + sx * .95, y - .25, 1.0), (x, y - .5, 1.5), .006, (.55, .45, .30), grp=thoi, v=4)   # dây giật
            cyl(.03, .14, (x, y - .5, 1.43), GO2, grp=thoi, v=8)                                # tay giật
            box((.2, .05, .045), (x + .95, y - .25, 1.02), (.62, .40, .20), grp=thoi)           # con thoi gỗ ổi bịt sắt
    else:
        box((1.0, .5, .02), (x, y, .92), (.88, .82, .66), rot=(.4, 0, 0), grp=grp)
        for k in range(9): line((x - .4 + k * .1, y - .35, .9), (x - .4 + k * .1, y + .35, 1.15), .006, (.90, .86, .74), grp=grp)


def _xa_quay(x, y, grp, tay=False):
    """guồng xe sợi: bánh tre to r .42 (mặt phẳng xz) trên giá, dây truyền sang con suốt nhỏ ở x+.85 (bánh to – suốt nhỏ quay nhanh).
    tay=True: chỉ có con suốt tay + nắm bông (xe tay kiểu cũ)."""
    if tay:
        cyl(.012, .3, (x, y, .5), GO, rot=(0, .5, 0), grp=grp, v=6); ball(.12, (x - .15, y, .62), BONG, grp=grp)
        return
    box((1.3, .12, .08), (x + .35, y, .1), GO2, grp=grp)
    for dx in (-.08, .08): box((.05, .05, .7), (x + dx * 0, y + dx, .45), GO, grp=grp)
    bpy.ops.object.empty_add(location=(x, y, .62)); hub = bpy.context.object
    kids = [torus_(.42, .025, (x, y, .62), TRE, rot=(1.5708, 0, 0), grp=grp), cyl(.05, .14, (x, y, .62), GO2, rot=(1.5708, 0, 0), grp=grp, v=8)]
    for k in range(8): kids.append(box((.02, .02, .84), (x, y, .62), TRE, rot=(0, k * .3927, 0), grp=grp))
    kids.append(box((.03, .03, .2), (x + .2, y - .1, .78), GO2, grp=grp))                    # tay quay
    bpy.context.view_layer.update()
    for o in kids: o.parent = hub; o.matrix_parent_inverse = hub.matrix_world.inverted()
    DET_W.append((grp, hub))
    box((.05, .05, .45), (x + .85, y, .3), GO, grp=grp)
    cyl(.018, .32, (x + .85, y, .55), GO2, rot=(0, 1.5708, 0), grp=grp, v=6)                # con suốt
    cyl(.035, .1, (x + .9, y, .55), SOI, rot=(0, 1.5708, 0), grp=grp, v=10)                 # sợi quấn suốt
    line((x, y, 1.04), (x + .85, y, .58), .005, (.55, .45, .30), grp=grp, v=4)
    line((x, y, .2), (x + .85, y, .52), .005, (.55, .45, .30), grp=grp, v=4)
    ball(.12, (x + 1.15, y, .5), BONG, grp=grp)


def det_vai(B):
    """B.det=1 (set 'xuong'): LÁN DỆT ở góc riêng X0 = B.det_x (mặc định 250) – máy quay cộng X0 vào x.
    Toạ độ địa phương: lối đất (chỗ đứng) y -0.8..1.6; LÁN tre mở mặt trước: cột trước y 1.9 ở x ±5.2, mái tranh y 1.6..5.6, phên sau y 5.2;
    3 KHUNG CỬI trong lán tại (-3, 3.2), (0, 3.2), (3, 3.2) – người dệt ngồi (x, 2.3) pose 'ngoi' (không có vật nào trước người);
    ngoài lán bên trái: guồng xe sợi xa1 (-7.8, 2.4) (người xe ngồi (-6.6, 1.7) face -1), xa2 (-9.8, 2.4) (người (-8.6, 1.7)); cán bông + cung bật
    bông (-12.6, 2.6); hố ngâm gai (-16.5, 2.9); bãi gai dại x -27..-19 y 1.9..6 (luôn có); bên phải: chõng vải (6.7, 2.2), sào phơi sợi trắng
    x 8.3..11.7 y 2.5 (z 1.8), sào phơi vải nâu y 3.6, nồi nhuộm nâu trên bếp ba hòn (13.6, 2.4); đèn chai treo giữa lán (0, 2.2, z sợi 2.0).
    Khóa b3: det_lan 1 (lán), det_k [1,2,3] (khung nào có), vai_cuon 1 (vải cuộn ở trục trước các khung), thoi_bay 1 (ray + hộp thoi ở khung 2),
    thoi_roi 1 (con thoi văng xuống đất (1.5, 1.9)), xa 1|2 (số guồng xe sợi), xa_quay 1 (bánh xe quay), xa_tay 1 (con suốt tay kiểu cũ tại (-7.8, 2.4)),
    bong 1 (cán bông 2 trục + đống bông), cung 1 (cung bật bông treo), ngam_gai 1, gai_bo 1 (bó thân gai vừa cắt (-14.5, 2.5)), phoi_soi 1,
    phoi_vai 1, nhuom 1, vai_chong 1 (chồng vải trên chõng), det_den 1 (đèn chai treo – quầng dùng b3.dens [[X0, 2.2, 2.0, r]]).
    Ở XÓM (cộng xom_x): kc_gay 1 (khung cửi cũ gãy chân (-1.4, 2.4)), kc_lanh 1 (đã sửa, cùng chỗ). Ở CHỢ (cộng cho_x): cho_vai 1 (vải + áo trên chõng lều 2 (-1.5))."""
    X = B.get('det_x', 250); XO = B.get('xom_x', 60); CX = B.get('cho_x', -60)
    box((70, 90, .2), (X, 10, -.1), DAT)
    box((40, 2.6, .025), (X, .4, .012), (.74, .60, .40))
    box((70, 30, .02), (X, 34, .01), (.55, .62, .32))
    for i in range(14): bui_tre(X - 30 + i * 4.4, 13 + (i % 3) * 1.2, n=5, hmax=8, seed=300 + i)
    cay(X + 18, 9, seed=301); cay(X - 30, 9, seed=302); dong_rom(X + 17, 2.6); nha_nho(X + 22, 6.0, seed=303)
    rnd = random.Random(30)
    for i in range(130):
        gx, gy = rnd.uniform(X - 32, X + 26), rnd.uniform(-12, 8)
        if -1.0 < gy < 1.9 or (X - 18 < gx < X + 15 and 1.9 <= gy < 6.5): continue
        cone(rnd.uniform(.08, .16), .01, rnd.uniform(.15, .35), (gx, gy, .1), rnd.choice((LA3, (.50, .66, .30), LA)), v=5)
    for i in range(70):                                                                          # bãi gai dại: bụi thân thẳng, nhiều lá nhỏ
        gx, gy = X + rnd.uniform(-27, -19), rnd.uniform(2.0, 6.0); h = rnd.uniform(.9, 1.5)
        cyl(.018, h, (gx, gy, h / 2), (.40, .52, .26), v=5)
        for k in range(4):
            a = k * 2.1 + i
            ball(rnd.uniform(.14, .19), (gx + .07 * math.cos(a), gy + .05 * math.sin(a), h * (.5 + k * .16)), GAI_X if k % 2 else LA, scale=(1.25, 1.0, .95), smooth=False)
    # lán dệt
    for px, py, h in ((-5.2, 1.9, 2.3), (5.2, 1.9, 2.3), (-5.2, 5.2, 3.0), (5.2, 5.2, 3.0), (0, 5.2, 3.0)):
        cyl(.07, h, (X + px, py, h / 2), TRE, grp='det_lan', v=8)
    box((10.4, .08, .08), (X, 1.9, 2.3), TRE, grp='det_lan')
    box((11.4, 4.6, .32), (X, 3.5, 2.72), TRANH, rot=(.2, 0, 0), grp='det_lan', bevel=.1)
    box((11.6, .5, .4), (X, 1.25, 2.3), TRANH2, rot=(.2, 0, 0), grp='det_lan', bevel=.12)               # diềm mái tranh trước
    box((10.4, .06, 2.6), (X, 5.25, 1.3), (.76, .64, .40), grp='det_lan')                      # phên sau
    for k in range(14): box((.02, .07, 2.6), (X - 5 + k * .77, 5.2, 1.3), (.64, .52, .30), grp='det_lan')
    box((10.4, 3.5, .02), (X, 3.5, .015), (.62, .50, .34), grp='det_lan')                      # nền lán nện
    for i, kx in enumerate((-3.0, 0.0, 3.0)):
        _khung_cui(X + kx, 3.2, 'k%d' % (i + 1), vai='vai_cuon', thoi='thoi_bay' if i == 1 else None)
    box((.34, .09, .07), (X + 1.5, 1.9, .04), (.62, .40, .20), rot=(0, 0, .5), grp='thoi_roi')
    chai(X, 2.2, 1.85, h=.3, r=.075, g='det_den', treo=True)
    line((X, 2.2, 2.5), (X, 1.9, 2.3), .006, DEN, grp='det_den')
    # xe sợi, bông, gai
    _xa_quay(X - 7.8, 2.4, 'xa1'); _xa_quay(X - 9.8, 2.4, 'xa2'); _xa_quay(X - 7.8, 2.4, 'xa_tay', tay=True)
    bx = X - 12.6
    box((.9, .4, .06), (bx, 2.6, .75), GO, grp='bong')
    for dx in (-.4, .4): box((.06, .35, .75), (bx + dx, 2.6, .37), GO2, grp='bong')
    for dz in (.85, .95): cyl(.035, .8, (bx, 2.55, dz), GO2, rot=(0, 1.5708, 0), grp='bong', v=8)     # hai trục cán
    box((.04, .04, .25), (bx + .45, 2.45, .95), GO2, grp='bong')
    for k in range(9): ball(rnd.uniform(.12, .2), (bx + 1.0 + rnd.uniform(-.3, .3), 2.4 + rnd.uniform(-.2, .3), .1), BONG, grp='bong')
    cyl(.32, .3, (bx - 1.0, 2.5, .15), (.74, .62, .36), grp='bong', v=14)                              # rổ bông hạt
    for k in range(5): ball(.1, (bx - 1.0 + rnd.uniform(-.15, .15), 2.5 + rnd.uniform(-.15, .15), .33), BONG, grp='bong')
    cx_, cz_ = bx + 1.0, 1.25                                                                          # cung bật bông: cần tre cong + dây
    pts = [(cx_ + .9 * math.sin(a), 2.6, cz_ + .9 * math.cos(a) - .9 + .35) for a in [(-.75 + k * .1875) for k in range(9)]]
    for p_, q_ in zip(pts, pts[1:]): line(p_, q_, .025, TRE, grp='cung', v=6)
    line(pts[0], pts[-1], .005, (.55, .45, .30), grp='cung', v=4)
    for px_ in (cx_ - .9, cx_ + .9): cyl(.035, 2.3, (px_, 2.95, 1.15), TRE, grp='cung', v=6)
    box((1.9, .05, .05), (cx_, 2.95, 2.3), TRE, grp='cung')
    line((cx_, 2.95, 2.3), (cx_, 2.6, pts[4][2]), .006, (.55, .45, .30), grp='cung', v=4)
    gx = X - 16.5
    box((2.6, 1.2, .02), (gx, 2.9, .02), (.26, .30, .24), grp='ngam_gai')
    box((2.8, .12, .14), (gx, 2.25, .07), DAT2, grp='ngam_gai'); box((2.8, .12, .14), (gx, 3.55, .07), DAT2, grp='ngam_gai')
    for k in range(7): cyl(.02, 2.3, (gx, 2.5 + k * .12, .05), (.42, .50, .26), rot=(0, 1.5708, 0), grp='ngam_gai', v=5)
    for k in range(3):
        for j in range(6): cyl(.022, 1.7, (X - 14.5 + k * .35, 2.4 + j * .05, .05 + (j % 2) * .04), GAI_X, rot=(0, 1.5708, .1 * k), grp='gai_bo', v=5)
    # phơi + nhuộm
    for px in (8.2, 11.8):
        cyl(.04, 2.0, (X + px, 2.5, 1.0), TRE, grp='phoi_soi', v=6); cyl(.04, 2.0, (X + px, 3.6, 1.0), TRE, grp='phoi_vai', v=6)
    cyl(.025, 3.8, (X + 10, 2.5, 1.9), TRE, rot=(0, 1.5708, 0), grp='phoi_soi', v=6)
    for k in range(16): line((X + 8.5 + k * .2, 2.5, 1.88), (X + 8.5 + k * .2 + .03, 2.5, 1.0 + (k % 3) * .12), .028, SOI, grp='phoi_soi', v=6)
    cyl(.025, 3.8, (X + 10, 3.6, 1.9), TRE, rot=(0, 1.5708, 0), grp='phoi_vai', v=6)
    for k in range(3): box((.95, .02, 1.3), (X + 8.7 + k * 1.15, 3.6, 1.24), VAI_NAU if k != 1 else (.54, .34, .20), grp='phoi_vai')
    for a in range(3): ball(.12, (X + 13.6 + .3 * math.cos(a * 2.1), 2.4 + .3 * math.sin(a * 2.1), .08), DA, smooth=False, grp='nhuom')
    cyl(.38, .45, (X + 13.6, 2.4, .42), (.30, .24, .20), grp='nhuom', v=16)
    cyl(.34, .02, (X + 13.6, 2.4, .65), (.34, .16, .08), grp='nhuom', v=16)
    for k in range(4): ball(.09, (X + 14.4 + k * .16, 2.0, .06), (.50, .30, .18), scale=(1.2, 1, .8), grp='nhuom')   # củ nâu
    box((1.6, .7, .06), (X + 6.7, 2.2, .5), (.70, .60, .38), grp='vai_chong')
    for dx in (-.7, .7):
        for dy in (-.3, .3): cyl(.03, .5, (X + 6.7 + dx, 2.2 + dy, .25), TRE, grp='vai_chong', v=6)
    for k in range(6): box((.55, .4, .07), (X + 6.4 + (k // 3) * .65, 2.2, .57 + (k % 3) * .075), VAI_MOC if k % 2 else VAI_NAU, grp='vai_chong')
    # xóm: khung cửi cũ (gãy) / đã sửa
    _khung_cui(XO - 1.4, 2.4, 'kc_gay', gay=True)
    _khung_cui(XO - 1.4, 2.4, 'kc_lanh')
    box((.08, .08, .7), (XO - 1.4 + .62, 2.4 + .45, 1.15), (.56, .34, .18), grp='kc_lanh')             # chân mới gỗ lim nối
    # chợ: vải + áo trên chõng lều 2
    vx = CX - 1.5
    for k in range(6): box((.5, .38, .07), (vx - .5 + (k // 3) * .6, 2.75, .62 + (k % 3) * .075), VAI_NAU if k % 2 else VAI_MOC, grp='cho_vai')
    box((.6, .03, .7), (vx + .55, 3.75, 1.45), VAI_NAU, grp='cho_vai')                                 # áo treo cột lều
    box((.95, .03, .25), (vx + .55, 3.75, 1.75), VAI_NAU, grp='cho_vai')


def _det_show(b3):
    k = b3.get('det_k') or []
    d = {g: bool(b3.get(g)) for g in DET_G}
    for i in (1, 2, 3): d['k%d' % i] = bool(b3.get('det_lan')) and i in k
    d['vai_cuon'] = d['vai_cuon'] and bool(k)
    d['thoi_bay'] = d['thoi_bay'] and 2 in k
    n = int(b3.get('xa', 0) or 0); d['xa1'] = n >= 1; d['xa2'] = n >= 2
    d['det_den_sang'] = d['det_den'] and bool(b3.get('dem')); d['det_den_tat'] = d['det_den'] and not b3.get('dem')
    return d


def animate_det(tt, b3):
    w = 3.0 if b3.get('xa_quay') else 0.0
    for g, hub in DET_W: hub.rotation_euler[1] = tt * w


# ---------- 27/12 lượt 10:23 (tập 31 «Con đường vận chuyển»): ĐƯỜNG ĐI TỈNH ở góc riêng x≈360 + đai sắt bánh xe ở xưởng ----------
VAN_G = ('van_cut', 'van_cut_hang', 'van_kien', 'van_dap', 'van_dap_hang', 'xe_gay', 'bun', 'lat', 'be_chim', 'be_noi', 'tram', 'cut_di', 'dap_di',
         'banh_go', 'dai_sat', 've_xe', 'thuyen_muoi', 'muoi_thuyen', 'muoi_bo', 'do_bien')
VAN_HUB = {}
LA_CHUOI = (.36, .56, .26); AO_TOI = (.50, .40, .22); NGOI = (.70, .30, .20); VOI = (.92, .84, .58); BUN2 = (.30, .24, .17)


def _hub(x, y, z, kids):
    bpy.ops.object.empty_add(location=(x, y, z)); h = bpy.context.object
    bpy.context.view_layer.update()
    for o in kids: o.parent = h; o.matrix_parent_inverse = h.matrix_world.inverted()
    return h


def _kien(x, y, z, grp, n=3, wet=False, w=.55):
    """kiện vải nâu gói lá chuối buộc lạt (mỗi kiện .55×.4×.18)"""
    out = []
    for k in range(n):
        out.append(box((w, .4, .17), (x, y, z + .09 + k * .18), (.24, .36, .18) if wet else (LA_CHUOI if k % 2 else (.42, .60, .30)), grp=grp))
        out.append(box((.04, .42, .19), (x - w * .25, y, z + .09 + k * .18), (.70, .60, .36), grp=grp))
        out.append(box((.04, .42, .19), (x + w * .25, y, z + .09 + k * .18), (.70, .60, .36), grp=grp))
    return out


def _xe_cut(x, y, grp, hang=None, gay=False):
    """xe cút kít một bánh theo trục x: bánh gỗ r .32 ở đầu (x+.6), thùng tre trên bánh, 2 càng dài ra sau tới tay cầm (x-1.0, z .7), 2 chân (x-.45).
    gay=True: bánh nứt nằm đất, thùng chúi xuống bùn. Trả về list vật (để gắn hub khi cần chạy)."""
    o = []
    if gay:
        o.append(torus_(.3, .045, (x + 1.1, y - .5, .05), GO, rot=(0, 0, 0), grp=grp))
        o.append(box((.05, .5, .04), (x + 1.1, y - .5, .07), GO2, rot=(0, 0, .6), grp=grp))
        for dy in (-.25, .25): o.append(box((1.7, .06, .06), (x, y + dy, .3), GO, rot=(0, .32, 0), grp=grp))
        o.append(box((.8, .62, .28), (x + .45, y, .2), (.66, .54, .30), rot=(0, .32, 0), grp=grp))
        if hang:
            for k in range(3): o.append(box((.55, .4, .17), (x + .2 + k * .35, y + .55, .09 + (k % 2) * .06), LA_CHUOI, rot=(0, 0, .3 * k), grp=hang))
        return o
    o.append(torus_(.3, .05, (x + .6, y, .32), GO, rot=(1.5708, 0, 0), grp=grp))
    o.append(cyl(.05, .14, (x + .6, y, .32), GO2, rot=(1.5708, 0, 0), grp=grp, v=8))
    for k in range(4): o.append(box((.03, .03, .6), (x + .6, y, .32), GO2, rot=(0, k * .785, 0), grp=grp))
    for dy in (-.27, .27):
        o.append(box((1.75, .06, .06), (x - .2, y + dy, .5), GO, rot=(0, .12, 0), grp=grp))         # càng
        o.append(box((.05, .05, .4), (x - .45, y + dy, .22), GO2, grp=grp))                         # chân
    o.append(box((.9, .64, .05), (x + .25, y, .58), (.70, .58, .34), grp=grp))                      # sàn thùng
    for dy in (-.33, .33): o.append(box((.9, .03, .22), (x + .25, y + dy, .7), TRE, grp=grp))
    if hang: o += _kien(x + .1, y, .6, hang, n=3) + _kien(x + .52, y, .6, hang, n=2, w=.34)
    return o


def _xe_dap(x, y, grp, hang=None):
    """xe đạp cũ làm XE THỒ theo trục x (đầu xe ở x+): 2 bánh r .34, khung chéo, ghi đông nối cây tre dài 1.4 m chĩa ra sau-trái
    (người đi bộ bên cạnh cầm lái), cọc tre đứng ở yên sau; kiện vải treo hai bên khung."""
    o = []
    for dx in (-.55, .55):
        o.append(torus_(.33, .025, (x + dx, y, .35), (.16, .15, .14), rot=(1.5708, 0, 0), grp=grp))
        for k in range(6): o.append(box((.008, .008, .64), (x + dx, y, .35), (.55, .55, .55), rot=(0, k * .52, 0), grp=grp))
    F = (.22, .30, .30)
    for p, q in (((x - .55, y, .35), (x - .1, y, .85)), ((x - .1, y, .85), (x + .45, y, .9)), ((x - .2, y, .4), (x + .45, y, .9)),
                 ((x - .55, y, .35), (x - .2, y, .4)), ((x - .2, y, .4), (x - .1, y, .85)), ((x + .45, y, .9), (x + .55, y, .35))):
        o.append(line(p, q, .022, F, grp=grp))
    o.append(line((x + .45, y, .9), (x + .42, y, 1.05), .02, F, grp=grp))
    o.append(box((.04, .55, .03), (x + .42, y, 1.06), F, grp=grp))                                 # ghi đông
    o.append(box((.22, .1, .05), (x - .12, y, .9), DEN, grp=grp))                                   # yên
    o.append(line((x + .42, y - .26, 1.06), (x - .9, y - .55, 1.18), .025, TRE, grp=grp))           # cây tre lái
    o.append(line((x - .3, y, .85), (x - .38, y, 1.55), .025, TRE, grp=grp))                        # cọc tre yên sau
    if hang:
        for sy in (-.3, .3):
            for k in range(3): o.append(box((.42, .2, .26), (x - .25 + k * .35, y + sy, .62 + (k == 1) * .05), LA_CHUOI if k % 2 else (.42, .60, .30), grp=hang))
            o.append(box((.9, .2, .22), (x + .05, y + sy, 1.0), LA_CHUOI, grp=hang))
        o += _kien(x - .05, y, .9, hang, n=2, w=.6)
    return o


def _nha_ngoi(x, y, w=5.0, d=3.6, h=2.6, tang=1, seed=0):
    """nhà phố tỉnh: tường vôi vàng, mái ngói đỏ, cửa bức bàn gỗ, mặt trước y - d/2"""
    H = h * tang
    box((w, d, H), (x, y, H / 2), VOI)
    box((w + .1, d + .1, .3), (x, y, .15), (.62, .58, .52))
    for k in range(3): box((.9, .1, 1.9), (x - 1.4 + k * 1.4, y - d / 2 - .02, .95), GO2 if k != 1 else GO)
    if tang > 1:
        for k in range(3): box((.7, .1, .9), (x - 1.4 + k * 1.4, y - d / 2 - .02, h + 1.2), (.40, .56, .52))
        box((w + .3, .5, .12), (x, y - d / 2 - .2, h), (.62, .58, .52))
    s = .45
    for sg in (-1, 1):
        box((w + .6, d / 2 / math.cos(s) + .4, .16), (x, y + sg * d / 4, H + d / 4 * math.tan(s)), NGOI, rot=(-sg * s, 0, 0), bevel=.03)
    box((w + .6, .2, .2), (x, y, H + d / 2 * math.tan(s) + .05), (.58, .24, .16))


def van_chuyen(B):
    """B.van=1 (set 'xuong'): ĐƯỜNG ĐI TỈNH ở góc riêng X0 = B.van_x (mặc định 360) – máy quay cộng X0 vào x.
    Toạ độ địa phương: ĐƯỜNG ĐẤT chạy theo x, chỗ đứng y -0.8..1.6 (dài x -40..50).
    TRÁI – bến sông: sông y ≥ 6.2 (người đứng bờ y 3..5), cọc + sàn bến (-12, 6.8), đò ông lái đò (-10.2, 8.4), bè tre buộc sát (-7.6, 8.4).
    GIỮA – bãi tập kết: xe cút kít A (-3, 2.4), B (-.6, 2.4) (càng chĩa -x), đống kiện vải (1.7, 2.4), xe đạp thồ (4.0, 2.4) đầu xe +x.
    PHẢI – khúc trũng x 7..14 (bùn y .2..2.6), xe gãy (10.5, 2.0); quán nước ven đường (20.5, 3.4) + cột cây số (17.2, 1.95) + cây đa (24, 5.2).
    XA – phố tỉnh x 28..48: 4 nhà ngói mặt trước y≈2.6 (x 30, 35.5, 41 – hiệu buôn 2 tầng, 46.5), đường lát đá.
    Khóa b3: van_cut 1 (2 xe cút kít trống), van_cut_hang 1 (kiện vải trên xe), van_kien 1 (đống kiện), van_dap 1 (xe thồ trống), van_dap_hang 1 (kiện vải treo hai bên), xe_gay 1,
    bun 1 (vũng bùn), lat 1 (đường đắp: đá ong + tre bổ đôi + đất nện phủ khúc trũng – dùng THAY bun), be_chim 1 (bè chìm, kiện ướt sẫm), be_noi 1 (bè có phao ống bương, kiện bọc áo tơi),
    tram 1 (quán nước + chõng + ấm), cut_di [x0, y, v] (xe cút kít có hàng chạy theo x, v m/s từ đầu cảnh), dap_di [x0, y, v] (xe thồ chạy).
    Ở XƯỞNG (toạ độ xưởng gốc): banh_go 1 (bánh gỗ mít dựng cạnh đe (-1.3, 4.3)), dai_sat 1 (đai sắt nung đỏ trên đe (-1.9, 4.4)), ve_xe 1 (hình xe một bánh vẽ than trên sân trước lán, x .25..1.8 y -.2...4 – người đứng y ≥ .9).
    28/12 (tập 32): thuyen_muoi 1 (thuyền buồm nâu chở muối, thân 7 m theo x tại (-17.5, 8.9), buồm (-19.1, 8.9, z 1.4..4.6), mui ở x+2.1), muoi_thuyen 1 (5 thúng muối trên thuyền),
    muoi_bo 1 (7 thúng muối trên bờ x -6.4..-2.9, y 5.1..5.5), do_bien 1 (2 cuộn vải buồm (-1.6, 5.0/5.45) + mẹt dao 5 con + 6 lưỡi câu (-.3, 5.2))."""
    X = B.get('van_x', 360)
    box((100, 90, .2), (X + 5, 10, -.1), DAT)
    box((92, 2.6, .025), (X + 5, .4, .012), (.74, .60, .40))                                       # đường đất
    box((22, 2.8, .03), (X + 38, .4, .02), (.66, .64, .60))                                       # đường lát đá phố tỉnh
    box((34, 30, .05), (X - 18, 6.2 + 15, .0), NUOC)                                              # sông (trái)
    box((34, .7, .06), (X - 18, 5.9, .01), (.62, .56, .42))
    box((60, 30, .02), (X + 20, 38, .01), (.55, .62, .32))
    for i in range(9): bui_tre(X - 34 + i * 4.5, 26 + (i % 3), n=5, hmax=8, seed=310 + i)
    for i in range(5): bui_tre(X + 5 + i * 4.4, 10 + (i % 2) * 1.5, n=5, hmax=7, seed=320 + i)
    rnd = random.Random(31)
    for i in range(110):
        gx, gy = rnd.uniform(X - 30, X + 26), rnd.uniform(-12, 5.6)
        if -1.0 < gy < 3.2: continue
        if X - 6 < gx < X + 6 and gy < 4: continue
        cone(rnd.uniform(.08, .16), .01, rnd.uniform(.15, .35), (gx, gy, .1), rnd.choice((LA3, (.50, .66, .30), LA)), v=5)
    # bến + đò + bè
    for k in range(6): cyl(.08, 1.4, (X - 12.4 + (k % 2) * .9, 6.4 + (k // 2) * 1.1, .4), GO2, v=8)
    box((1.1, 3.0, .08), (X - 11.95, 7.4, .75), GO)
    box((4.2, 1.1, .32), (X - 10.2, 8.4, .16), GO2, bevel=.12)                                    # đò (theo x)
    box((1.5, .9, .55), (X - 10.6, 8.4, .5), TRANH, bevel=.18)                                    # mui
    cyl(.03, 2.6, (X - 12.0, 8.4, 1.3), GO, v=6)                                                  # sào
    for nm, z, wet in (('be_chim', .0, True), ('be_noi', .14, False)):
        for k in range(9): cyl(.085, 3.6, (X - 7.6, 7.85 + k * .14, z), TRE if not wet else (.40, .48, .26), rot=(0, 1.5708, 0), grp=nm, v=8)
        for dx in (-1.4, 0, 1.4): box((.06, 1.35, .05), (X - 7.6 + dx, 8.4, z + .1), (.70, .60, .36), grp=nm)
        if wet:
            for k in range(4): _kien(X - 8.7 + k * .7, 8.4, .02, nm, n=1 + k % 2, wet=True)
        else:
            for sy in (-.72, .72): cyl(.14, 3.8, (X - 7.6, 8.4 + sy, .1), (.62, .66, .34), rot=(0, 1.5708, 0), grp=nm, v=12)   # phao ống bương
            box((2.6, 1.0, .06), (X - 7.6, 8.4, .3), (.70, .60, .36), grp=nm)                     # sàn cao
            for k in range(4):
                for q in _kien(X - 8.6 + k * .66, 8.4, .33, nm, n=2): pass
                box((.6, .44, .06), (X - 8.6 + k * .66, 8.4, .72), AO_TOI, grp=nm)                # áo tơi phủ
        line((X - 9.4, 8.4, .3 + z), (X - 8.1, 8.4, .25 + z), .02, (.70, .60, .36), grp=nm)       # dây buộc vào đò
    # bãi tập kết
    _xe_cut(X - 3.0, 2.4, 'van_cut', hang='van_cut_hang'); _xe_cut(X - .6, 2.4, 'van_cut', hang='van_cut_hang')
    for k in range(4): _kien(X + 1.2 + (k % 2) * .62, 2.3 + (k // 2) * .5, 0, 'van_kien', n=4 - k // 2)
    _xe_dap(X + 4.0, 2.4, 'van_dap', hang='van_dap_hang')
    # khúc trũng
    for k in range(9):
        box((rnd.uniform(.9, 1.6), rnd.uniform(.6, 1.1), .02), (X + 7.6 + k * .75, rnd.uniform(.4, 2.2), .03), BUN2 if k % 2 else (.36, .30, .22), rot=(0, 0, rnd.uniform(-.3, .3)), grp='bun')
    box((7.6, 2.4, .03), (X + 10.6, 1.3, .025), (.40, .33, .24), grp='bun')
    _xe_cut(X + 10.5, 2.0, 'xe_gay', hang='xe_gay', gay=True)
    box((7.6, 3.0, .06), (X + 10.6, 1.1, .04), (.70, .58, .40), grp='lat')                       # đất nện mới
    for k in range(22): box((.12, 2.9, .05), (X + 7.0 + k * .34, 1.1, .08), TRE_VANG if k % 2 else (.74, .66, .40), grp='lat')
    for k in range(30): ball(rnd.uniform(.06, .12), (X + rnd.uniform(7, 14.2), rnd.uniform(-.3, 2.5), .1), (.66, .36, .22), scale=(1.3, 1, .5), smooth=False, grp='lat')
    for sy in (-.45, 2.65): box((7.6, .2, .14), (X + 10.6, sy, .07), DAT2, grp='lat')            # bờ đất ven đường
    # quán nước + cột cây số + cây đa
    qx, qy = X + 20.5, 3.4
    for dx in (-1.2, 1.2):
        for dy in (-.8, .8): cyl(.05, 2.2 + (.2 if dy > 0 else 0), (qx + dx, qy + dy, 1.1), TRE, grp='tram', v=8)
    box((2.9, 2.1, .12), (qx, qy, 2.4), TRANH, rot=(-.12, 0, 0), grp='tram', bevel=.05)
    box((2.0, .8, .07), (qx, qy - .3, .5), (.70, .60, .38), grp='tram')
    for dx in (-.9, .9): cyl(.03, .5, (qx + dx, qy - .3, .25), TRE, grp='tram', v=6)
    cyl(.12, .2, (qx - .3, qy - .3, .64), (.40, .30, .22), grp='tram', v=12)                      # ấm
    for k in range(3): cyl(.06, .06, (qx + .1 + k * .2, qy - .4, .57), (.88, .86, .80), grp='tram', v=10)   # bát
    box((.3, .22, .6), (X + 17.2, 1.95, .3), (.95, .95, .92))
    cyl(.15, .22, (X + 17.2, 1.95, .62), (.82, .18, .14), rot=(1.5708, 0, 0), v=16)               # cột cây số đầu đỏ
    cay(X + 24.0, 5.2, h=5.5, r=2.4, seed=330)
    # phố tỉnh
    _nha_ngoi(X + 30.0, 4.4, seed=1); _nha_ngoi(X + 35.5, 4.4, seed=2); _nha_ngoi(X + 41.0, 4.6, w=5.4, d=4.0, tang=2, seed=3); _nha_ngoi(X + 46.5, 4.4, seed=4)
    box((2.6, .08, .5), (X + 41.0, 2.5, 2.25), (.80, .14, .10))                                    # biển hiệu (không chữ)
    for k in range(4): cyl(.06, 2.6, (X + 39.0 + k * .66 * (1 if k < 2 else 1) + (k > 1) * 1.6, 2.4, 1.3), GO2, v=8)
    # 28/12 (tập 32): THUYỀN MUỐI miền biển + thúng muối + đồ đổi cho dân biển (dao, lưỡi câu, vải buồm)
    tx, ty = X - 17.5, 8.9
    box((7.0, 1.9, .5), (tx, ty, .25), GO2, bevel=.2, grp='thuyen_muoi')                           # thân thuyền
    box((7.2, .12, .14), (tx, ty - .95, .52), GO, grp='thuyen_muoi')                               # mạn
    box((2.4, 1.6, .95), (tx + 2.1, ty, .9), TRANH, bevel=.3, grp='thuyen_muoi')                   # mui
    cyl(.06, 5.2, (tx - .4, ty, 2.85), GO, v=8, grp='thuyen_muoi')                                 # cột buồm
    box((2.3, .04, 3.2), (tx - 1.6, ty + .05, 3.0), (.55, .38, .24), grp='thuyen_muoi')            # buồm nâu
    for k in range(5): box((2.4, .06, .04), (tx - 1.6, ty, 1.5 + k * .75), GO2, grp='thuyen_muoi')   # nẹp buồm
    def _thung(x, y, z, grp):
        cyl(.27, .32, (x, y, z + .16), (.70, .58, .34), v=14, grp=grp)
        cone(.26, .04, .2, (x, y, z + .42), (.97, .97, .95), v=14, grp=grp)
    for k in range(5): _thung(tx - 3.0 + k * .62, ty - .3 + (k % 2) * .5, .5, 'muoi_thuyen')
    for k in range(7): _thung(X - 6.4 + k * .58, 5.1 + (k % 2) * .42, 0, 'muoi_bo')
    dx_, dy_ = X - 1.6, 5.0
    cyl(.2, 1.1, (dx_, dy_, .2), (.55, .38, .24), rot=(0, 1.5708, 0), v=14, grp='do_bien')         # cuộn vải buồm
    cyl(.2, 1.1, (dx_, dy_ + .45, .2), (.62, .46, .30), rot=(0, 1.5708, 0), v=14, grp='do_bien')
    cyl(.42, .05, (dx_ + 1.3, dy_ + .2, .03), (.70, .58, .34), v=18, grp='do_bien')                # mẹt
    for k in range(5): box((.34, .06, .015), (dx_ + 1.3 - .1, dy_ + .02 + k * .09, .07), (.72, .74, .78), rot=(0, 0, .2), grp='do_bien')   # dao
    for k in range(6): torus_(.035, .008, (dx_ + 1.5 + (k % 3) * .08, dy_ + .3 + (k // 3) * .08, .07), (.80, .82, .86), grp='do_bien')     # lưỡi câu
    # xe chạy
    VAN_HUB['_x'] = X
    VAN_HUB['cut_di'] = _hub(X, 2.0, 0, _xe_cut(X, 2.0, 'cut_di', hang='cut_di'))
    VAN_HUB['dap_di'] = _hub(X, 2.0, 0, _xe_dap(X, 2.0, 'dap_di', hang='dap_di'))
    # xưởng (toạ độ gốc)
    torus_(.34, .05, (-1.3, 4.0, .38), GO, rot=(1.5708, 0, .3), grp='banh_go')
    cyl(.06, .16, (-1.3, 4.0, .38), GO2, rot=(1.5708, 0, .3), grp='banh_go', v=8)
    for k in range(4): box((.03, .03, .64), (-1.3, 4.0, .38), GO2, rot=(0, k * .785, .3), grp='banh_go')
    torus_(.3, .03, (-1.9, 4.4, .95), (1.0, .42, .12), rot=(0, 0, 0), grp='dai_sat')
    # hình xe một bánh vẽ than trên sân trước lán: bánh tròn (1.4, .1) r .32, thùng, hai càng ra sau tới x .2
    pts = [(1.4 + .32 * math.cos(a / 12 * 6.283), .1 + .32 * math.sin(a / 12 * 6.283), .025) for a in range(13)]
    for p_, q_ in zip(pts, pts[1:]): line(p_, q_, .03, THAN, grp='ve_xe', v=4)
    for dy in (-.14, .14): line((1.5, .1 + dy, .025), (.25, .1 + dy * 1.8, .025), .03, THAN, grp='ve_xe', v=4)
    for a, b in (((1.0, -.2), (1.8, -.2)), ((1.8, -.2), (1.8, .4)), ((1.8, .4), (1.0, .4)), ((1.0, .4), (1.0, -.2))):
        line((a[0], a[1], .025), (b[0], b[1], .025), .03, THAN, grp='ve_xe', v=4)


def animate_van(tt, b3):
    for k in ('cut_di', 'dap_di'):
        h = VAN_HUB.get(k)
        v = b3.get(k)
        if h is None: continue
        if v:
            x0, y, sp = v; X = VAN_HUB.get('_x', 360)
            h.location = (X + x0 + sp * (tt - b3.get('_t0', tt)), y, 0)


# ---------- 28/12 (tập 33 «Một đêm cháy lớn»): phòng lửa, lán xưởng cháy, tro tàn ----------
CHAY_G = ('chum', 'cat', 'mai_sem', 'chay_xong', 'kho_vai', 'kho_chay', 'can_dau', 'sat_tro', 'ranh_lua')
CHAR = (.10, .08, .07); CHAR2 = (.20, .17, .15); TRO = (.42, .40, .38); CHUM = (.46, .30, .20); CAN = (.52, .20, .14)


def chay_lan(B):
    """B.chay=1 (set 'xuong'): lán xưởng gốc xuong_ren(-.5, 4.2) (x -5..4, y 1.7..6.7, mái tranh z 2.6..3.8).
    Khóa b3: chum 1 (4 chum nước sành quanh lán (-5.6,1.3) (-2.6,1.25) (3.5,1.3) (4.9,3.2) + gáo), cat 1 (đống cát + 2 thúng cát (5.4,1.2)),
    mai_sem 1 (mảng mái sém đen phía sau – lúc đang cháy), chay_xong 1 (lán cháy rụi: ẩn mái + vách (nhóm lan_mai), cột cháy đen,
    nền tro, xà đổ, đống đổ nát), kho_vai 1 (góc kho trong lán: 3 chồng kiện vải + 3 thúng thóc tại (2.9, 3.1)),
    kho_chay 1 (đống kiện cháy đen cùng chỗ – dùng THAY kho_vai), can_dau 1 (2 can dầu tây lăn ở bụi tre (-7.3, 2.9) và (-6.8, 3.4)),
    sat_tro 1 (bánh răng, đai sắt, lưỡi cuốc, búa còn nguyên trên tro (0.6, 2.6)), ranh_lua 1 (rãnh đất cuốc vòng trái lán x -6.4, y .8..6).
    Lửa + khói là quầng 2D: b3.lua=[[x,y,z,rong,cao],...], b3.khoi_den=[[x,y,z,co],...] (lt_3d)."""
    x, y, w, d, h = -.5, 4.2, 9.0, 5.0, 2.6
    for k, (cx, cy) in enumerate(((-5.6, 1.3), (-2.6, 1.25), (3.5, 1.3), (4.9, 3.2))):
        ball(.32, (cx, cy, .34), CHUM, scale=(1, 1, 1.15), grp='chum')
        cyl(.22, .08, (cx, cy, .72), CHUM, v=14, grp='chum')
        cyl(.2, .02, (cx, cy, .77), NUOC, v=14, grp='chum')
    cone(.7, .1, .45, (6.2, 1.6, .22), (.86, .78, .56), v=18, grp='cat')
    for dx in (-.55, .1): cyl(.25, .3, (5.4 + dx, 1.05, .15), (.66, .52, .28), v=14, grp='cat'); cyl(.23, .03, (5.4 + dx, 1.05, .3), (.86, .78, .56), v=14, grp='cat')
    s = math.atan2(1.2, d / 2 + .6); L = math.hypot(1.2, d / 2 + .6)
    for cx_, ww in ((-2.6, 3.2), (1.4, 2.4)):     # mảng sém mái sau (dày hơn mái để lộ ra ngoài)
        box((ww, L * .75, .36), (cx_, y + (d / 2 + .6) / 2 + .15, h + .55), CHAR, rot=(-s, 0, 0), grp='mai_sem')
    box((2.2, L * .6, .36), (-1.0, y - (d / 2 + .6) / 2 + .3, h + .72), CHAR2, rot=(s, 0, 0), grp='mai_sem')
    # cháy rụi
    for px in (x - w / 2, x - w / 6, x + w / 6, x + w / 2):
        for py in (y - d / 2, y + d / 2):
            hh = h * (.55 + .4 * ((px * 7 + py * 3) % 1))
            cyl(.14, hh, (px, py, hh / 2), CHAR, v=10, grp='chay_xong')
    box((w + .6, d + .4, .08), (x, y, .05), TRO, grp='chay_xong')
    rnd = random.Random(33)
    for k in range(7):     # xà cháy đổ
        a = rnd.uniform(-.6, .6)
        box((rnd.uniform(2.2, 4.0), .14, .14), (x + rnd.uniform(-3.5, 3.5), y + rnd.uniform(-1.6, 1.8), .14 + .05 * k), CHAR, rot=(rnd.uniform(-.15, .15), rnd.uniform(-.1, .1), a), grp='chay_xong')
    for k in range(14):     # đống tranh cháy thành tro + mảnh vách
        ball(rnd.uniform(.25, .5), (x + rnd.uniform(-4, 4), y + rnd.uniform(-2, 2.2), .05), CHAR2 if k % 2 else TRO, scale=(1.4, 1, .35), grp='chay_xong', smooth=False)
    box((w * .45, .12, .5), (x - 1.5, y + d / 2, .25), CHAR, rot=(.0, .0, .03), grp='chay_xong')       # chân vách sau còn sót
    box((1.38, 1.18, 1.06), (x - 3.0, y + 1.4, .53), CHAR2, grp='chay_xong')                              # lò rèn sém (phủ cả than đỏ)
    cyl(.24, 2.0, (x - 3.0, y + 1.75, 1.0), CHAR, v=12, grp='chay_xong')
    # kho trong lán
    kx, ky = 2.9, 3.1
    for k, (dx, dy) in enumerate(((-.5, 0), (.15, .35), (.75, -.05))):
        _kien(kx + dx, ky + dy, .02, 'kho_vai', n=3)
        ball(.4, (kx + dx, ky + dy, .25), CHAR, scale=(1.3, 1, .45), grp='kho_chay', smooth=False)
    for k in range(3):
        cyl(.27, .35, (kx - .4 + k * .6, ky - .75, .18), (.70, .58, .34), v=14, grp='kho_vai')
        cone(.26, .05, .18, (kx - .4 + k * .6, ky - .75, .44), (.86, .72, .36), v=14, grp='kho_vai')
        cyl(.25, .2, (kx - .4 + k * .6, ky - .75, .1), CHAR, v=14, grp='kho_chay')
    # can dầu bỏ lại ở bụi tre
    box((.26, .26, .36), (-7.3, 2.9, .18), CAN, rot=(0, 0, .4), grp='can_dau')
    box((.26, .36, .26), (-6.8, 3.4, .13), CAN, rot=(0, 0, -.7), grp='can_dau')
    cyl(.035, .06, (-7.3, 2.9, .39), SAT, v=8, grp='can_dau')
    # sắt còn lại trên tro
    sx, sy = .6, 2.6
    torus_(.32, .05, (sx, sy, .1), SAT2, rot=(0, 0, 0), grp='sat_tro')
    for k in range(10): box((.08, .1, .06), (sx + .37 * math.cos(k * .628), sy + .37 * math.sin(k * .628), .1), SAT2, rot=(0, 0, k * .628), grp='sat_tro')
    torus_(.22, .03, (sx + .9, sy + .2, .06), (.36, .30, .26), grp='sat_tro')
    box((.32, .22, .03), (sx - .7, sy + .1, .05), SAT, rot=(0, 0, .5), grp='sat_tro')
    box((.08, .55, .05), (sx - .35, sy - .35, .06), GO2, rot=(0, 0, -.6), grp='sat_tro'); box((.22, .12, .1), (sx - .55, sy - .55, .08), SAT, rot=(0, 0, -.6), grp='sat_tro')
    box((.5, 5.4, .05), (-6.4, 3.4, .025), DAT2, grp='ranh_lua')


# ---------- 29/12 (tập 34 «Người dân đứng về phía ai?»): dựng lại lán xưởng ----------
DUNG_G = ('lan_cot', 'lan_keo', 'keo_doi', 'keo_gay', 'lan_lop', 'vach_dat', 'tre_moi', 'tranh_bo', 'ho_bun', 'don_tro', 'lo_sem')
BUN_S = (.36, .29, .22); BUN_S2 = (.46, .37, .27); TRE_MOI = (.60, .70, .32)


def dung_lai(B):
    """B.dung=1 (set 'xuong', dùng cùng chay=1): lán xưởng dựng lại trên nền cũ xuong_ren(-.5, 4.2) (x -5..4, y 1.7..6.7).
    Khóa b3: lan_cot 1 (8 cột tre mới xanh – ẩn mái cũ, như chay_xong), lan_keo 1 (vì kèo: xà ngang đầu cột, kèo tre, nóc, đòn tay),
    keo_doi 1 (kèo đôi – thêm kèo xen giữa sau khi sửa), keo_gay 1 (1 kèo tre oằn gãy ở x≈1 + tảng tranh trát bùn rơi (1.0, 2.6)),
    lan_lop 1 (mái trước lợp nửa trái + mái sau, tranh trát bùn màu nâu xám), vach_dat 1 (vách sau trát đất sét rơm),
    tre_moi 1 (đống tre mới bên phải (7.6, .6)), tranh_bo 1 (6 bó tranh dựng ở (-8.6, 1.7)), ho_bun 1 (hố bùn đất sét trộn rơm (-8.6, .1)),
    don_tro 1 (đống tro, than vun góc trái sau (-6.0, 5.6)), lo_sem 1 (lò rèn sém đen như chay_xong).
    Chỗ đứng y -.8..1.2; trong lán (sau cột y 1.7) chibi vẽ đè lên cột – tránh đứng ngay sau cột."""
    x, y, w, d, h = -.5, 4.2, 9.0, 5.0, 2.6
    xs = (x - w / 2, x - w / 6, x + w / 6, x + w / 2)
    y0, y1 = y - d / 2, y + d / 2
    for px in xs:
        for py in (y0, y1):
            cyl(.13, h, (px, py, h / 2), TRE_MOI, v=10, grp='lan_cot')
            box((.3, .3, .04), (px, py, .02), (.30, .26, .22), grp='lan_cot')
    box((w + .3, d + .2, .07), (x, y, .04), (.58, .48, .34), grp='lan_cot')           # nền mới đầm
    ye0, ye1, zr = y - d / 2 - .6, y + d / 2 + .6, h + 1.2
    for py in (y0, y1): line((xs[0] - .3, py, h), (xs[3] + .3, py, h), .07, TRE, grp='lan_keo')     # xà ngang đầu cột
    line((xs[0] - .6, y, zr), (xs[3] + .6, y, zr), .08, TRE, grp='lan_keo')                         # nóc
    for px in xs:
        line((px, ye0, h - .25), (px, y, zr), .06, TRE, grp='lan_keo'); line((px, ye1, h - .25), (px, y, zr), .06, TRE, grp='lan_keo')
    for q in (.25, .55, .85):                                                                       # đòn tay
        for (ya, yb) in ((ye0, y), (ye1, y)):
            yy = ya + (yb - ya) * q; zz = h - .25 + (zr - h + .25) * q + .07
            line((xs[0] - .5, yy, zz), (xs[3] + .5, yy, zz), .035, TRE_VANG, grp='lan_keo')
    for k in range(3):
        px = (xs[k] + xs[k + 1]) / 2
        line((px, ye0, h - .25), (px, y, zr), .05, TRE_MOI, grp='keo_doi'); line((px, ye1, h - .25), (px, y, zr), .05, TRE_MOI, grp='keo_doi')
    # kèo oằn gãy giữa (x≈1.0) + tảng tranh trát bùn rơi
    gx = xs[2] - .05; mid = (gx, (ye0 + y) / 2 + .2, (h - .25 + zr) / 2 - .55)
    line((gx, ye0, h - .25), mid, .065, GO2, grp='keo_gay'); line(mid, (gx, y, zr), .065, GO2, grp='keo_gay')
    box((1.4, 1.0, .22), (1.0, 2.6, .12), BUN_S, rot=(.1, .05, .3), grp='keo_gay')
    box((1.0, .8, .18), (1.5, 2.2, .3), BUN_S2, rot=(-.2, .1, -.2), grp='keo_gay')
    # lợp mái: tranh trát bùn
    s = math.atan2(1.2, d / 2 + .6); L = math.hypot(1.2, d / 2 + .6)
    box((w / 2 + .6, L + .2, .26), (x - w / 4 - .3, y - (d / 2 + .6) / 2, h + .62), BUN_S2, rot=(s, 0, 0), bevel=.05, grp='lan_lop')
    box((w + 1.2, L + .2, .26), (x, y + (d / 2 + .6) / 2, h + .62), BUN_S2, rot=(-s, 0, 0), bevel=.05, grp='lan_lop')
    box((w, .18, h), (x, y1 + .05, h / 2), (.62, .50, .36), grp='vach_dat')
    for k in range(12):
        box((.5, .02, .04), (x - 4 + k * .72, y1 - .05, .4 + (k * .37) % 1.8), (.80, .68, .40), rot=(0, (k % 3 - 1) * .4, 0), grp='vach_dat')
    _dong_tre(7.6, .6, 4.4, 'tre_moi', 341, rows=(7, 6, 4), r=.06)
    for k in range(6):
        bx, by = -9.6 + k * .4, 1.7 + (k % 2) * .25
        cone(.22, .12, 1.1, (bx, by, .55), TRANH if k % 2 else TRANH2, v=10, grp='tranh_bo')
        box((.46, .05, .05), (bx, by, .6), (.62, .50, .28), grp='tranh_bo')
    box((2.2, 1.5, .06), (-8.6, .1, .02), BUN_S, grp='ho_bun')
    for sy in (-.8, .8): box((2.4, .2, .2), (-8.6, .1 + sy, .1), DAT2, grp='ho_bun')
    for sx in (-1.2, 1.2): box((.2, 1.5, .2), (-8.6 + sx, .1, .1), DAT2, grp='ho_bun')
    for k in range(9): box((.4, .03, .02), (-9.3 + (k % 3) * .6, -.3 + (k // 3) * .4, .07), RAM, rot=(0, 0, k * .7), grp='ho_bun')
    rnd = random.Random(34)
    for k in range(6):
        ball(rnd.uniform(.35, .6), (-6.0 + rnd.uniform(-.8, .8), 5.6 + rnd.uniform(-.5, .5), .05), CHAR2 if k % 2 else TRO, scale=(1.4, 1, .5), grp='don_tro', smooth=False)
    box((1.38, 1.18, 1.06), (x - 3.0, y + 1.4, .53), CHAR2, grp='lo_sem')


# ---------- 30/12 (tập 37 «Kho lương thực chung»): kho thóc chung của năm làng ----------
KHO_G = ('kho_thap', 'kho_am', 'chuot', 'kho_cot', 'kho_chuot', 'kho_vach', 'kho_mai', 'khoa3', 'kho_the', 'bo_giong', 'phoi', 'thung_gui', 'tro_xoan', 'cua_mo')
THOC = (.86, .70, .34); THOC2 = (.74, .58, .26); PHEN = (.72, .60, .38); TRAT = (.60, .48, .34); AM = (.24, .22, .18); MAM = (.46, .70, .26); CHUOT = (.36, .33, .32)


def _bo(x, y, z, r, h, grp, rgb=PHEN, day=THOC):
    """bồ thóc: thân tre đan trát đất (trụ) + vành + ngọn thóc"""
    cyl(r, h, (x, y, z + h / 2), rgb, v=16, grp=grp)
    for q in (.2, .55, .9): cyl(r + .015, .04, (x, y, z + h * q), (.52, .40, .24), v=16, grp=grp)
    cone(r * .95, r * .2, .22, (x, y, z + h + .1), day, v=16, grp=grp)


def kho_chung(B):
    """B.kho=1 (set 'xuong'): KHO THÓC CHUNG ở góc riêng X0 = B.kho_x (mặc định 470) – máy quay cộng X0 vào x.
    Toạ độ địa phương: sân đất (chỗ đứng) y -0.8..1.5. KHO CAO (kho mới) tâm (0, 4.0), 4.6×3.2 m, sàn z .95 trên 9 cột,
    mặt trước y 2.4, cửa giữa (0, 2.38) cao 1.5, thang tre dựa cửa. KHO THẤP (kho đầu tiên, nền đất, mở mặt trước) tâm (-7.5, 3.6) có 3 bồ thóc.
    Sân phơi thóc (6.8, 1.0) 5×3.2 m. Bảng thẻ kho (3.4, 2.0). Bồ thóc giống trên chân chống chuột (-3.0, 2.2).
    Khóa b3: kho_thap 1, kho_am 1 (vệt ẩm sẫm + mầm xanh + vũng nước ở kho thấp), chuot 1 (lỗ chuột ở bồ + 2 con chuột + vệt thóc vãi),
    kho_cot 1 (9 cột + sàn nan thưa), kho_chuot 1 (chậu sành úp đầu cột – chống chuột), kho_vach 1 (vách phên trát đất + cửa + thang + khe thoáng),
    kho_mai 1 (mái tranh dốc, chìa rộng), khoa3 1 (3 ổ khoá trên then cửa), kho_the 1 (bảng thẻ tre gửi thóc), bo_giong 1 (bồ giống buộc vải đỏ),
    phoi 1 (lớp thóc phơi + vệt cào + cào gỗ + thúng), thung_gui 1 (8 thúng thóc xếp hàng trước kho x -2..2, y 1.85), tro_xoan 1 (rổ tro + bó lá xoan cạnh hàng thúng),
    cua_mo 1 (cửa mở – thấy bồ trong kho)."""
    X = B.get('kho_x', 470)
    box((70, 90, .2), (X, 10, -.1), DAT)
    box((24, 2.8, .025), (X, .35, .012), (.74, .60, .40))                                   # sân đất nện
    box((60, 30, .02), (X, 34, .01), (.55, .62, .32))                                       # ruộng xa
    for i in range(10): bui_tre(X - 22 + i * 4.8, 22 + (i % 3), n=5, hmax=8, seed=470 + i)
    bui_tre(X - 12.5, 6.5, seed=481); bui_tre(X + 12.0, 7.0, seed=482); cay(X + 10.5, 11, seed=483); cay(X - 3, 12, seed=484)
    nha_nho(X - 15.5, 4.5, seed=485)
    dong_rom(X + 11.2, 3.0)
    rnd = random.Random(37)
    for i in range(110):
        gx, gy = rnd.uniform(X - 22, X + 22), rnd.uniform(-12, 10)
        if -1.2 < gy < 6.2 and X - 10 < gx < X + 10: continue
        cone(rnd.uniform(.08, .16), .01, rnd.uniform(.15, .35), (gx, gy, .1), rnd.choice((LA3, (.50, .66, .30), LA)), v=5)
    # ---- kho thấp (lần đầu): nền đất, mở mặt trước
    tx, ty, tw, td = X - 7.5, 3.6, 3.6, 2.6
    box((tw, .1, 1.6), (tx, ty + td / 2, .8), PHEN, grp='kho_thap')
    for sx in (-1, 1): box((.1, td, 1.6), (tx + sx * tw / 2, ty, .8), PHEN, grp='kho_thap')
    for sx in (-1, 1):
        for sy in (-1, 1): cyl(.07, 1.75, (tx + sx * tw / 2, ty + sy * td / 2, .87), GO2, v=8, grp='kho_thap')
    s = math.atan2(.9, td / 2 + .4)
    for sy in (-1, 1): box((tw + .7, (td / 2 + .4) / math.cos(s), .2), (tx, ty + sy * (td / 2 + .4) / 2, 2.05), TRANH, rot=(-sy * s, 0, 0), grp='kho_thap', bevel=.04)
    box((tw - .1, td - .1, .03), (tx, ty, .02), DAT2, grp='kho_thap')
    for k, dx in enumerate((-1.0, 0, 1.0)): _bo(tx + dx, ty + .4, .03, .42, 1.0, 'kho_thap')
    box((tw - .3, 1.4, .02), (tx, ty + .2, .035), AM, grp='kho_am')                                # nền ẩm sẫm
    for dx in (-1.0, 0, 1.0): cyl(.44, .32, (tx + dx, ty + .4, .19), (.40, .34, .24), v=16, grp='kho_am')   # chân bồ thấm nước
    rnd = random.Random(371)
    for k in range(26):
        a = rnd.uniform(0, 6.28); rr = rnd.uniform(.44, .62); dx = (-1.0, 0, 1.0)[k % 3]
        cone(.035, .004, rnd.uniform(.14, .26), (tx + dx + rr * math.cos(a), ty + .4 + rr * math.sin(a), .12), MAM, v=4, grp='kho_am')
    for dx in (-1.0, 0, 1.0):
        cone(.36, .1, .1, (tx + dx, ty + .4, 1.09), (.30, .36, .22), v=16, grp='kho_am')            # mặt bồ mốc xanh xám
        for k in range(10): cone(.025, .003, .14, (tx + dx + .2 * math.cos(k * .63), ty + .4 + .2 * math.sin(k * .63), 1.18), MAM, v=4, grp='kho_am')
    box((2.4, .9, .02), (tx + .3, ty - 1.9, .03), (.34, .48, .50), grp='kho_am')                    # vũng nước trước kho
    ball(.1, (tx + 1.0, ty - .02, .14), DEN, scale=(1.3, .5, 1), grp='chuot', smooth=False)          # lỗ chuột khoét chân bồ
    for k, (cx, cy, a) in enumerate(((tx + 1.4, ty - .5, .6), (tx + .3, ty - .9, -2.4))):
        ball(.09, (cx, cy, .08), CHUOT, scale=(1.7, 1, .9), grp='chuot')
        ball(.05, (cx + .14 * math.cos(a), cy + .14 * math.sin(a), .1), CHUOT, grp='chuot')
        line((cx - .14 * math.cos(a), cy - .14 * math.sin(a), .06), (cx - .36 * math.cos(a), cy - .3 * math.sin(a), .02), .012, (.55, .42, .40), grp='chuot')
    for k in range(18): ball(.03, (tx + 1.05 + k * .05, ty - .1 - k * .06, .02), THOC, grp='chuot', smooth=False)
    # ---- kho cao (kho mới)
    kx, ky, kw, kd, zf = X, 4.0, 4.6, 3.2, .95
    for ix in (-1, 0, 1):
        for iy in (-1, 0, 1):
            px, py = kx + ix * (kw / 2 - .15), ky + iy * (kd / 2 - .15)
            cyl(.1, zf, (px, py, zf / 2), GO, v=10, grp='kho_cot')
            box((.26, .26, .05), (px, py, .025), DA, grp='kho_cot')                                      # đá kê chân
            cone(.3, .1, .22, (px, py, .62), CHUM, v=14, grp='kho_chuot')                                # chậu sành úp
    for iy in (-1, 1): box((kw + .2, .12, .12), (kx, ky + iy * (kd / 2 - .15), zf - .06), GO2, grp='kho_cot')
    for k in range(15): box((kw + .1, .14, .04), (kx, ky - kd / 2 + .12 + k * .212, zf + .02), PHEN if k % 2 else (.66, .54, .32), grp='kho_cot')   # sàn nan thưa
    for sx in (-1, 1): box((.1, kd, 1.7), (kx + sx * kw / 2, ky, zf + .87), TRAT, grp='kho_vach')
    box((kw, .1, 1.7), (kx, ky + kd / 2, zf + .87), TRAT, grp='kho_vach')
    for sx in (-1, 1): box((kw / 2 - .55, .1, 1.7), (kx + sx * (kw / 4 + .275), ky - kd / 2, zf + .87), TRAT, grp='kho_vach')
    box((1.1, .1, .25), (kx, ky - kd / 2, zf + 1.6), TRAT, grp='kho_vach')
    for k in range(5): box((.55, .12, .05), (kx - 1.8 + k * .9, ky - kd / 2 - .01, zf + 1.66), DEN, grp='kho_vach')   # khe thoáng dưới mái
    for k in range(6): box((.04, .11, 1.62), (kx + (-2.2, -1.6, -1.0, 1.0, 1.6, 2.2)[k], ky - kd / 2 - .005, zf + .85), (.52, .40, .26), grp='kho_vach')   # nẹp tre
    box((1.0, .08, 1.45), (kx, ky - kd / 2 - .02, zf + .74), GO, grp='cua_dong')                       # cánh cửa (đóng)
    for k in range(3): box((.95, .1, .04), (kx, ky - kd / 2 - .05, zf + .25 + k * .5), GO2, grp='cua_dong')
    for sx in (-1, 1): line((kx + sx * .32, ky - kd / 2 - 1.1, 0), (kx + sx * .32, ky - kd / 2 - .08, zf + .05), .03, TRE, grp='kho_vach')   # thang
    for k in range(4): line((kx - .32, ky - kd / 2 - 1.1 + k * .26, k * .24 + .15), (kx + .32, ky - kd / 2 - 1.1 + k * .26, k * .24 + .15), .022, TRE, grp='kho_vach')
    s = math.atan2(1.4, kd / 2 + .7); L = (kd / 2 + .7) / math.cos(s)
    for sy in (-1, 1): box((kw + 1.0, L, .3), (kx, ky + sy * (kd / 2 + .7) / 2, zf + 2.45), TRANH2 if sy > 0 else TRANH, rot=(-sy * s, 0, 0), bevel=.05, grp='kho_mai')
    line((kx - kw / 2 - .5, ky, zf + 3.15), (kx + kw / 2 + .5, ky, zf + 3.15), .09, TRE, grp='kho_mai')
    # then + 3 ổ khoá
    box((1.2, .06, .08), (kx, ky - kd / 2 - .1, zf + .95), SAT2, grp='khoa3')
    for k in range(3): box((.11, .07, .14), (kx - .3 + k * .3, ky - kd / 2 - .14, zf + .87), (.40, .36, .30), grp='khoa3'); torus_(.04, .012, (kx - .3 + k * .3, ky - kd / 2 - .14, zf + .97), SAT, rot=(1.5708, 0, 0), grp='khoa3')
    # cửa mở: cánh cửa xoay ra, lộ bồ trong kho
    box((1.0, .08, 1.45), (kx - .9, ky - kd / 2 - .5, zf + .74), GO, rot=(0, 0, 1.2), grp='cua_mo')
    box((kw - .3, .02, 1.6), (kx, ky + kd / 2 - .1, zf + .8), (.30, .24, .18), grp='cua_mo')
    for dx in (-.25, .3): _bo(kx + dx, ky - kd / 2 + .55, zf + .04, .3, 1.0, 'cua_mo')
    # bảng thẻ kho
    bx, by = X + 3.4, 2.0
    for sx in (-.75, .75): cyl(.05, 1.9, (bx + sx, by, .95), GO, v=8, grp='kho_the')
    box((1.4, .06, .9), (bx, by, 1.35), PHEN, grp='kho_the')
    for r_ in range(5):
        box((.12, .07, .1), (bx - .58, by - .02, 1.68 - r_ * .16), (.86, .76, .50), grp='kho_the')
        for c_ in range(3 + (r_ * 2) % 5): box((.02, .07, .1), (bx - .4 + c_ * .09, by - .02, 1.68 - r_ * .16), DEN, grp='kho_the')
    # bồ thóc giống trên chân chống chuột
    gx_, gy_ = X - 3.0, 2.2
    for sx in (-1, 1):
        for sy in (-1, 1):
            cyl(.05, .55, (gx_ + sx * .3, gy_ + sy * .3, .27), GO, v=8, grp='bo_giong'); cone(.13, .05, .1, (gx_ + sx * .3, gy_ + sy * .3, .38), CHUM, v=10, grp='bo_giong')
    box((.8, .8, .05), (gx_, gy_, .56), GO2, grp='bo_giong')
    _bo(gx_, gy_, .58, .32, .75, 'bo_giong')
    cyl(.345, .1, (gx_, gy_, 1.0), (.78, .16, .12), v=16, grp='bo_giong')
    # sân phơi
    sx0, sy0 = X + 6.8, 1.0
    box((5.0, 3.2, .03), (sx0, sy0, .02), (.80, .70, .52))
    box((4.4, 2.6, .04), (sx0, sy0, .045), (.92, .72, .22), grp='phoi')
    for k in range(7): cyl(.035, 4.1, (sx0, sy0 - 1.05 + k * .35, .07), (.82, .62, .18), rot=(0, 1.5708, 0), v=6, grp='phoi')   # luống cào
    rnd = random.Random(372)
    for k in range(40): ball(rnd.uniform(.06, .12), (sx0 + rnd.uniform(-2, 2), sy0 + rnd.uniform(-1.2, 1.2), .06), (.95, .78, .30), scale=(1.6, 1, .35), grp='phoi', smooth=False)
    line((sx0 + 1.6, sy0 - .2, .06), (sx0 + 2.6, sy0 - 1.6, 1.3), .025, GO, grp='phoi'); box((.6, .06, .1), (sx0 + 1.6, sy0 - .2, .1), GO2, grp='phoi')
    for k in range(2): cyl(.27, .35, (sx0 - 2.9, sy0 + .6 - k * .7, .18), (.70, .58, .34), v=14, grp='phoi')
    # hàng thúng gửi kho
    for k in range(8):
        cx = X - 2.0 + k * .57
        cyl(.24, .32, (cx, 1.85, .16), (.70, .58, .34), v=14, grp='thung_gui'); cone(.23, .05, .16, (cx, 1.85, .4), THOC, v=14, grp='thung_gui')
    cyl(.28, .14, (X + 2.75, 1.4, .07), (.66, .54, .32), v=14, grp='tro_xoan'); cyl(.26, .03, (X + 2.75, 1.4, .14), TRO, v=14, grp='tro_xoan')
    for k in range(7): box((.5, .06, .02), (X + 2.0 + k * .03, 1.35 + k * .05, .06 + k * .01), LA, rot=(0, 0, .3 + k * .25), grp='tro_xoan')


# ---------- 31/12 (tập 38 «Người chết vì bệnh»): làng chài ven sông, nước bẩn → lọc, đun, rửa tay tro, nhà tiêu hai ngăn ----------
NUOC_G = ('ban', 'chum_song', 'loc', 'loc_chay', 'loc_mat', 'nuoc_trong', 'dun', 'chum_nap', 'trau', 'xi', 'leu_om', 'tro_rua', 'voi', 'coc_do', 'may_no')
DUC = (.50, .44, .28); DUC2 = (.42, .36, .22); TRONG = (.62, .82, .86); CAT = (.90, .80, .56); SOI = (.62, .60, .56); VOI_B = (.97, .97, .94)
TRAU = (.86, .70, .40); GI = (.52, .30, .18); RAC = (.30, .26, .18)


def _nha_san(x, y, w=4.0, d=2.6, zf=.9, seed=0):
    """nhà sàn tre làng chài: sàn trên cột, vách phên, mái tranh, cầu thang trước"""
    for ix in (-1, 0, 1):
        for iy in (-1, 1): cyl(.07, zf, (x + ix * (w / 2 - .1), y + iy * (d / 2 - .1), zf / 2), GO2, v=8)
    box((w + .2, d + .2, .08), (x, y, zf), GO)
    box((w, d, 1.5), (x, y + .05, zf + .79), PHEN)
    box((.9, .06, 1.25), (x - .6, y - d / 2 - .02, zf + .66), DEN)
    s = math.atan2(1.1, d / 2 + .5)
    for sy in (-1, 1): box((w + .8, (d / 2 + .5) / math.cos(s), .22), (x, y + sy * (d / 2 + .5) / 2, zf + 2.05), TRANH if sy < 0 else TRANH2, rot=(-sy * s, 0, 0), bevel=.05)
    for sx in (-1, 1): line((x - .6 + sx * .3, y - d / 2 - .9, 0), (x - .6 + sx * .3, y - d / 2 - .05, zf), .03, TRE)
    for k in range(3): line((x - .9, y - d / 2 - .65 + k * .22, .22 + k * .25), (x - .3, y - d / 2 - .65 + k * .22, .22 + k * .25), .02, TRE)


def _thuyen_nan(x, y, z=-.32, L=3.2):
    """thuyền nan nhỏ (thúng chai dài) trên sông"""
    ball(.5, (x, y, z), (.30, .24, .16), scale=(L / 1.0, .7, .45), smooth=True)
    box((L * .8, .7, .04), (x, y, z + .2), (.40, .32, .20))
    line((x - L * .3, y, z + .25), (x + L * .45, y + .4, z + 1.4), .025, TRE)


def _chum(x, y, r=.32, h=.62, top=DUC, nap=False, grp=None, z=0.0):
    cyl(r * .78, h * .2, (x, y, z + h * .1), CHUM, v=16, grp=grp)
    ball(r, (x, y, z + h * .55), CHUM, scale=(1, 1, h / (2 * r) * 1.05), grp=grp)
    cyl(r * .7, .08, (x, y, z + h + .02), CHUM, v=16, grp=grp)
    cyl(r * .62, .02, (x, y, z + h + .05), top, v=16, grp=grp)
    if nap: cone(r * .78, r * .2, .12, (x, y, z + h + .13), (.66, .54, .32), v=16, grp=grp)


def lang_chai(B):
    """B.nuoc=1 (set 'xuong'): LÀNG CHÀI ven sông ở góc riêng X0 = B.nuoc_x (mặc định 580) – máy quay cộng X0 vào x.
    Toạ độ địa phương: bãi đất (chỗ đứng) y -0.8..1.6, x -14..14; mép sông y 4.6, mặt nước đục z -.35 (y ≥ 4.6).
    Nhà sàn A (-8.0, 3.4), nhà sàn B (6.8, 3.5); cầu tre múc nước (bến) x -2.6 từ y 4.0 ra y 7; 2 thuyền nan trên sông.
    Khóa b3: ban 1 (rác, cá ươn, phân, nước đọng sẫm dọc mép sông quanh bến (-4.5..0, 4.0) và (9..12, 4.0)),
      chum_song 1 (3 chum nước sông vàng đục cạnh nhà A (-6.0..-4.8, 2.2)), coc_do 1 (cọc tre buộc vải đỏ ở đầu bến (-1.8, 4.2)),
      loc_mat 1 (mô hình lọc cắt dọc trên ghế (3.4, 1.9): sỏi to – sỏi nhỏ – than – cát), loc 1 (giá tre 4 cột (1.6, 2.4): chum lọc trên z 1.15 + chum hứng dưới),
      loc_chay 1 (dòng nhỏ giọt), nuoc_trong 1 (mặt nước trong ở chum hứng + bát), dun 1 (bếp đất tiết kiệm củi + nồi đồng to (-2.8, 1.9)),
      chum_nap 1 (2 chum nước sôi để nguội có nắp + gáo (-1.6, 2.3)), trau 1 (đống trấu + 2 bao (-4.2, 2.3)), tro_rua 1 (chậu tro + chum rửa tay (.5, 2.0)),
      voi 1 (vệt vôi trắng ở chỗ bẩn cũ – dùng THAY ban), xi 1 (nhà tiêu hai ngăn (-12.6, 1.6) + rổ tro), leu_om 1 (lều cách ly (10.6, 1.9): 2 chiếu + nồi cháo),
      may_no 1 (Ở XƯỞNG, toạ độ gốc: máy nổ ô tô cũ gỉ sét trên sân trước lán (2.4, .2))."""
    X = B.get('nuoc_x', 580)
    box((70, 46, .2), (X, 4.6 - 23, -.1), DAT)
    box((70, .8, .6), (X, 4.6, -.3), DAT2)                                                    # mép bờ
    box((30, 2.4, .025), (X, .4, .012), (.74, .60, .40))                                        # bãi đất nện
    box((90, 40, .1), (X, 4.6 + 20, -.4), (.40, .50, .40))                                                  # sông đục
    for k in range(14): box((1.0 + (k % 4) * .5, .12, .02), (X - 30 + k * 4.6, 6 + (k * 7 % 11), -.34), (.56, .62, .50))
    box((90, 10, .1), (X, 45, -.1), (.55, .62, .32))                                            # bờ bên kia
    for i in range(12): bui_tre(X - 28 + i * 5, 46 + (i % 3), n=5, hmax=8, seed=580 + i)
    bui_tre(X - 16.5, 2.5, seed=593); cay(X + 15.5, 2.0, seed=594); cay(X - 5, -9, seed=595); cay(X + 6, -10, seed=596)
    rnd = random.Random(38)
    for i in range(110):
        gx, gy = rnd.uniform(X - 24, X + 24), rnd.uniform(-14, 4.2)
        if -1.4 < gy < 4.3 and X - 14.5 < gx < X + 14.5: continue
        cone(rnd.uniform(.08, .16), .01, rnd.uniform(.15, .35), (gx, gy, .1), rnd.choice((LA3, (.50, .66, .30), LA)), v=5)
    _nha_san(X - 8.0, 3.4, seed=1); _nha_san(X + 6.8, 3.5, w=3.6, seed=2)
    # bến múc nước: cầu tre ra sông
    bx = X - 2.6
    for k in range(4):
        for sx in (-.35, .35): cyl(.05, 1.0, (bx + sx, 4.4 + k * .85, -.25), GO2, v=8)
    for k in range(9): box((1.0, .26, .05), (bx, 4.2 + k * .34, .1), TRE if k % 2 else (.60, .66, .34))
    _thuyen_nan(X - 6.5, 8.2); _thuyen_nan(X + 3.5, 9.8, L=2.8)
    for k in range(3): line((X + 11.0 + k * 1.4, 3.3, 0), (X + 11.0 + k * 1.4, 3.3, 1.8), .04, TRE)        # sào phơi lưới
    line((X + 10.8, 3.3, 1.7), (X + 14.0, 3.3, 1.7), .025, TRE)
    for k in range(10): line((X + 11.0 + k * .3, 3.3, 1.7), (X + 11.05 + k * .3, 3.25, .5), .01, (.30, .28, .24))
    # ---- bãi bẩn
    for cx_, cy_, w_ in ((X - 4.4, 4.0, 2.6), (X - .8, 4.05, 1.8), (X + 10.6, 4.0, 2.4), (X - 6.2, 2.2, .9)):
        box((w_, .9 if cy_ > 3 else .7, .02), (cx_, cy_, .03), RAC, grp='ban')
        box((w_ * .5, .5, .02), (cx_ + .3, cy_ + .1, .045), (.24, .30, .22), grp='ban')           # nước đọng xanh sẫm
        box((w_ * 1.05, 1.0 if cy_ > 3 else .8, .015), (cx_, cy_, .028), VOI_B, grp='voi')
    for k in range(16):
        ax, ay = (X - 5.4 + (k % 8) * .45, 3.8 + (k // 8) * .3) if k < 12 else (X + 9.8 + (k - 12) * .5, 4.0)
        if k % 3 == 0: ball(.12, (ax, ay, .06), GI if k % 2 else (.36, .28, .18), scale=(1.3, 1, .45), grp='ban', smooth=False)   # phân
        elif k % 3 == 1: ball(.07, (ax, ay, .05), (.70, .72, .68), scale=(2.4, .8, .5), grp='ban')                              # cá ươn
        else: box((.25, .18, .04), (ax, ay, .05), (.46, .40, .26), rot=(0, 0, k), grp='ban')                                     # rác
    # ---- chum nước sông
    for k, cx_ in enumerate((-6.0, -5.35, -4.7)): _chum(X + cx_, 2.25 - (k % 2) * .1, top=DUC, grp='chum_song')
    cyl(.13, .05, (X - 4.4, 1.85, .03), (.62, .46, .26), grp='chum_song'); line((X - 4.3, 1.85, .05), (X - 3.9, 1.7, .08), .02, GO, grp='chum_song')  # gáo
    # ---- cọc đỏ
    cyl(.05, 1.8, (X - 1.8, 4.2, .9), TRE, v=8, grp='coc_do'); box((.55, .04, .38), (X - 1.5, 4.18, 1.58), (.86, .14, .10), grp='coc_do')
    # ---- mô hình lọc cắt dọc
    mx, my = X + 3.4, 1.9
    for sx in (-1, 1):
        for sy in (-1, 1): cyl(.03, .45, (mx + sx * .3, my + sy * .2, .22), GO, v=6, grp='loc_mat')
    box((.75, .5, .04), (mx, my, .46), GO2, grp='loc_mat')
    box((.6, .04, .8), (mx, my + .2, .88), GO, grp='loc_mat')                                                        # vách sau
    for sx in (-1, 1): box((.04, .4, .8), (mx + sx * .3, my, .88), GO, grp='loc_mat')
    for k, (h_, c_) in enumerate(((.12, SOI), (.1, (.74, .72, .66)), (.12, THAN), (.16, CAT), (.12, (.54, .48, .32)))):
        z_ = .48 + sum((.12, .1, .12, .16, .12)[:k]) + h_ / 2
        box((.56, .36, h_), (mx, my, z_), c_, grp='loc_mat')
    for k in range(10): ball(.045, (mx - .24 + (k % 5) * .12, my - .17, .54 + (k // 5) * .03), SOI, grp='loc_mat', smooth=False)
    # ---- giá lọc lớn
    lx, ly = X + 1.6, 2.4
    for sx in (-1, 1):
        for sy in (-1, 1): cyl(.05, 1.75, (lx + sx * .45, ly + sy * .4, .87), TRE, v=8, grp='loc')
    for z_ in (.85, 1.0):
        for sy in (-1, 1): line((lx - .5, ly + sy * .4, z_), (lx + .5, ly + sy * .4, z_), .03, TRE, grp='loc')
    box((1.0, .9, .05), (lx, ly, 1.02), (.60, .66, .34), grp='loc')
    _chum(lx, ly, r=.4, h=.75, top=DUC, grp='loc', z=1.05)
    _chum(lx, ly - .05, r=.32, h=.55, top=(.40, .34, .26), grp='loc')
    cyl(.31, .025, (lx, ly - .05, .61), TRONG, v=16, grp='nuoc_trong')
    cyl(.012, .5, (lx, ly - .02, .82), TRONG, v=6, grp='loc_chay')
    for k in range(3): ball(.025, (lx, ly - .02, .62 + k * .16), TRONG, grp='loc_chay')
    cyl(.11, .06, (lx + .7, ly - .45, .45), (.92, .90, .84), grp='nuoc_trong'); cyl(.09, .02, (lx + .7, ly - .45, .48), TRONG, grp='nuoc_trong')
    cyl(.18, .4, (lx + .7, ly - .45, .2), GO2, grp='nuoc_trong')                                                     # ghế kê bát
    # ---- bếp đun nước chung
    ex, ey = X - 2.8, 1.9
    box((1.1, .9, .5), (ex, ey, .25), (.62, .44, .30), grp='dun', bevel=.08)
    box((.4, .1, .25), (ex, ey - .46, .15), DEN, grp='dun')                                                         # cửa bếp
    cyl(.42, .5, (ex, ey + .05, .75), DONG, v=20, grp='dun'); cyl(.44, .05, (ex, ey + .05, 1.0), (.66, .40, .18), v=20, grp='dun')
    cyl(.4, .02, (ex, ey + .05, 1.01), TRONG, v=20, grp='dun')
    cyl(.08, .9, (ex + .4, ey + .35, .95), (.46, .32, .24), v=10, grp='dun')                                       # ống khói đất
    for k, cx_ in enumerate((-1.75, -1.15)): _chum(X + cx_, 2.35, r=.3, h=.6, top=TRONG, nap=True, grp='chum_nap')
    cyl(.12, .04, (X - 1.45, 1.95, .02), (.62, .46, .26), grp='chum_nap'); line((X - 1.35, 1.95, .04), (X - 1.0, 1.8, .06), .02, GO, grp='chum_nap')
    # ---- trấu
    cone(.9, .1, .7, (X - 4.4, 2.5, .35), TRAU, v=18, grp='trau')
    for k in range(2): ball(.3, (X - 3.6 + k * .1, 2.1 + k * .45, .3), (.80, .74, .58), scale=(.9, .8, 1.1), grp='trau')
    # ---- rửa tay bằng tro
    tx_, ty_ = X + .5, 2.0
    cyl(.25, .45, (tx_ + .15, ty_ - .05, .22), GO2, v=12, grp='tro_rua')
    cyl(.28, .12, (tx_ + .15, ty_ - .05, .5), (.66, .54, .32), v=14, grp='tro_rua'); cyl(.25, .03, (tx_ + .15, ty_ - .05, .57), TRO, v=14, grp='tro_rua')
    _chum(tx_ + .8, ty_ + .1, r=.26, h=.5, top=TRONG, grp='tro_rua')
    cyl(.1, .04, (tx_ + .8, ty_ - .25, .03), (.62, .46, .26), grp='tro_rua')
    # ---- nhà tiêu hai ngăn
    hx, hy = X - 12.6, 1.6
    box((2.2, 1.3, .55), (hx, hy + .1, .27), (.62, .50, .36), grp='xi')                                            # bể chứa (2 ngăn) nổi trên đất
    box((.06, 1.3, .55), (hx, hy + .1, .28), (.40, .32, .24), grp='xi')                                             # vách chia ngăn
    for sx in (-1, 1): box((.5, .06, .3), (hx + sx * .55, hy - .56, .3), (.48, .38, .28), grp='xi')                 # cửa lấy phân 2 ngăn
    box((2.2, 1.3, 1.5), (hx, hy + .1, 1.3), PHEN, grp='xi')
    for sx in (-1, 1): box((.75, .06, 1.25), (hx + sx * .55, hy - .56, 1.2), GO if sx < 0 else (.36, .26, .16), grp='xi')
    box((2.7, 1.9, .2), (hx, hy + .1, 2.15), TRANH, bevel=.05, grp='xi')
    box((1.4, .5, .25), (hx, hy - .85, .12), DA, grp='xi')                                                          # bậc
    cyl(.24, .16, (hx + 1.45, hy - .6, .08), (.66, .54, .32), v=14, grp='xi'); cyl(.22, .03, (hx + 1.45, hy - .6, .17), TRO, v=14, grp='xi')
    # ---- lều cách ly người ốm
    ux, uy = X + 10.6, 1.9
    for sx in (-1, 1):
        for sy in (-1, 1): cyl(.05, 1.9, (ux + sx * 1.3, uy + sy * .9, .95), TRE, v=8, grp='leu_om')
    s = math.atan2(.6, 1.1)
    for sy in (-1, 1): box((3.0, 1.2 / math.cos(s), .12), (ux, uy + sy * .55, 2.2), (.66, .58, .32), rot=(-sy * s, 0, 0), grp='leu_om')
    for k in range(2): box((.9, 1.6, .03), (ux - .55 + k * 1.1, uy + .1, .03), (.86, .74, .48), grp='leu_om')     # chiếu
    for k in range(3): ball(.12, (ux - .9 + k * .9, uy + .75, .1), (.62, .56, .50), grp='leu_om')                  # hòn kê
    cyl(.18, .2, (ux + 1.0, uy - .6, .1), (.36, .30, .26), grp='leu_om'); cyl(.16, .02, (ux + 1.0, uy - .6, .21), (.94, .92, .84), grp='leu_om')  # nồi cháo
    # ---- máy nổ cũ ở XƯỞNG (toạ độ gốc)
    gx_, gy_ = 2.4, .2
    box((.9, .55, .5), (gx_, gy_, .3), GI, grp='may_no', bevel=.03)
    for k in range(4): cyl(.09, .28, (gx_ - .3 + k * .2, gy_, .68), (.44, .26, .16), v=10, grp='may_no')
    box((.95, .35, .08), (gx_, gy_, .8), (.40, .24, .14), grp='may_no')
    cyl(.28, .1, (gx_ - .52, gy_, .35), SAT2, rot=(0, 1.5708, 0), v=20, grp='may_no')                              # bánh đà
    line((gx_ + .45, gy_ - .2, .2), (gx_ + .75, gy_ - .35, .05), .03, (.36, .22, .12), grp='may_no')
    box((1.4, 1.0, .06), (gx_, gy_, .03), (.40, .32, .22), grp='may_no')                                            # tấm gỗ kê


# ---------- 31/12 lượt 10:23 (tập 39 «Căn phòng chế tạo máy»): GIAN CHẾ TẠO + máy nổ + lò khí than + máy phát ----------
PM_G = ('pm_cot', 'pm_tuong', 'pm_mai', 'pm_ban', 'pm_ke', 'pm_may', 'pm_thao', 'pm_gi', 'pm_chieu', 'lo_khi', 'loc_khi', 'ong_khi',
        'hac_in', 'pm_phat', 'pm_den', 'pm_tu', 'than_bao', 'pm_xich')
PM_SPIN = []
GACH2 = (.60, .36, .26); TUONG2 = (.74, .62, .46); SAT_S = (.46, .48, .52); SAT_G = (.58, .34, .20); DAU_D = (.08, .07, .06)


def _pm_dongco(x, y, z, grp, gi=False, thao=False):
    """khối máy nổ 4 xi lanh trên giá gỗ (tâm x, y, đáy khối z). gi: gỉ nâu; thao: tháo nắp máy, lộ 4 lỗ xi lanh."""
    c1 = SAT_G if gi else SAT_S; c2 = (.40, .24, .14) if gi else SAT2
    box((1.0, .6, .55), (x, y, z + .27), c1, grp=grp, bevel=.03)
    box((1.05, .34, .18), (x, y - .05, z - .02), c2, grp=grp)                                   # các-te dầu
    if thao:
        for k in range(4): cyl(.1, .03, (x - .33 + k * .22, y, z + .56), DAU_D, v=14, grp=grp)   # miệng xi lanh
    else:
        box((1.0, .4, .14), (x, y, z + .62), c2, grp=grp, bevel=.02)                            # nắp máy
        for k in range(4): cyl(.025, .12, (x - .33 + k * .22, y - .12, z + .74), (.92, .90, .84), v=8, grp=grp)   # 4 bugi
    hub = cyl(.32, .1, (x - .6, y, z + .3), (.24, .22, .22), rot=(0, 1.5708, 0), v=24, grp=grp)   # bánh đà
    nan = box((.1, .02, .5), (x - .66, y, z + .3), (.70, .66, .58), grp=grp)                    # vạch trắng để thấy bánh đà quay
    nan.parent = hub; nan.matrix_parent_inverse = hub.matrix_world.inverted()
    PM_SPIN.append(hub)
    line((x + .5, y - .18, z + .2), (x + .85, y - .55, z + .2), .025, c2, grp=grp)               # tay quay khởi động
    line((x + .85, y - .55, z + .2), (x + .85, y - .55, z + .02), .025, c2, grp=grp)
    return hub


def phong_may(B):
    """B.may=1 (set 'xuong'): GIAN CHẾ TẠO MÁY ở góc riêng X0 = B.may_x (mặc định 690) – máy quay cộng X0 vào x.
    Toạ độ địa phương: sân đất (chỗ đứng) y -0.8..1.6, x -8..12. Gian chế tạo mở mặt trước (như sân khấu): nền đất nện y 2.0..6.0,
    x -4.6..4.6; tường đất trát hai bên x ±4.8 và tường sau y 6.1, cửa sổ tường phải; cột trước (±4.8, 2.0); mái ngói ta z ≈ 3.1.
    Bên trong: bàn thợ dài dọc tường sau (y 5.5, x -3.6..3.6, mặt z .85) + ê-tô (2.6, 5.5) + giá đồ trên tường sau; giá dụng cụ tường trái;
    MÁY NỔ trên giá gỗ ở giữa (0, 3.6, đáy khối z .7) – bánh đà phía trái (x -.6); chiếu bày chi tiết tháo rời (-2.6, 2.8);
    máy phát (2.0, 3.7) nối dây cu-roa từ bánh đà; bóng đèn treo xà (1.2, 3.2, 2.45).
    NGOÀI phải: LÒ KHÍ THAN (6.4, 3.0) cao 1.9 trên bệ gạch; ống làm nguội uốn khúc → THÙNG LỌC gỗ (8.2, 3.0); ống khí chạy vào tường phải tới máy;
    bao than (9.8, 2.2).
    Khóa b3 (PM_G): pm_cot (cột + khung xà – gian đang dựng), pm_tuong (tường đất + cửa sổ), pm_mai (mái), pm_ban (bàn thợ + ê-tô + giá đồ + giá dụng cụ),
      pm_ke (giá gỗ kê máy), pm_may (máy lắp đủ, sạch), pm_thao (máy tháo nắp, lộ xi lanh – THAY pm_may), pm_gi (máy gỉ nguyên khối – THAY pm_may),
      pm_chieu (chiếu bày chi tiết: nắp máy, 4 pít-tông, bugi, thẻ tre đánh số), lo_khi (lò khí than + bệ gạch), loc_khi (ống làm nguội + thùng lọc),
      ong_khi (ống khí từ thùng lọc vào máy), hac_in (vũng hắc ín đen + giẻ dính đen cạnh lò), pm_phat (máy phát + dây cu-roa), pm_den (bóng đèn treo),
      pm_tu (bàn từ hoá: cuộn nam châm điện + pin chồng + máy đánh lửa trên bàn thợ x -1.2), than_bao (bao than + đống than), pm_xich (palăng tre + xích treo trên máy).
      pm_chay 1: bánh đà + máy phát quay (khói xả dùng b3.khoi_den 2D ở ống xả (0.7, 3.4, 1.0))."""
    X = B.get('may_x', 690)
    box((60, 40, .2), (X + 2, 10, -.1), DAT)
    box((24, 2.6, .02), (X + 2, .4, .006), (.74, .60, .40))                                     # sân nện
    rnd = random.Random(390)
    for i in range(70):
        gx, gy = rnd.uniform(-20, 24), rnd.uniform(-8, 22)
        if -6 < gx < 12 and -1.5 < gy < 7: continue
        cone(.12, 0, rnd.uniform(.15, .35), (X + gx, gy, .1), LA3, v=5)
    bui_tre(X - 10, 6, seed=391); bui_tre(X + 15, 8, seed=392); cay(X - 7, 12, seed=393); cay(X + 11, 14, seed=394)
    # ---- gian chế tạo
    box((9.6, 4.2, .06), (X, 4.05, .03), (.64, .52, .38))                                        # nền đất nện
    for sx in (-4.8, 4.8):
        for yy in (2.0, 6.1): cyl(.1, 2.9, (X + sx, yy, 1.45), GO, v=10, grp='pm_cot')
        box((.12, 4.2, .14), (X + sx, 4.05, 2.9), GO2, grp='pm_cot')
    for yy in (2.0, 6.1): box((9.8, .14, .16), (X, yy, 2.92), GO2, grp='pm_cot')
    box((.14, .14, 1.0), (X, 6.1, 3.4), GO2, grp='pm_cot')
    for sx in (-1, 1):                                                                           # tường hai bên (tường phải có cửa sổ)
        if sx < 0: box((.25, 4.0, 2.8), (X - 4.8, 4.05, 1.4), TUONG2, grp='pm_tuong')
        else:
            box((.25, 4.0, 1.1), (X + 4.8, 4.05, .55), TUONG2, grp='pm_tuong')
            box((.25, 4.0, .7), (X + 4.8, 4.05, 2.45), TUONG2, grp='pm_tuong')
            box((.25, 1.6, 1.0), (X + 4.8, 2.8, 1.6), TUONG2, grp='pm_tuong'); box((.25, 1.3, 1.0), (X + 4.8, 5.4, 1.6), TUONG2, grp='pm_tuong')
            for k in range(4): cyl(.03, 1.0, (X + 4.8, 3.75 + k * .3, 1.6), TRE, v=6, grp='pm_tuong')   # chấn song
    box((9.8, .25, 2.8), (X, 6.2, 1.4), TUONG2, grp='pm_tuong')
    box((9.8, .1, .3), (X, 6.06, .15), (.52, .40, .28), grp='pm_tuong')                          # chân tường
    s = math.atan2(1.0, 2.4)
    for sy in (-1, 1):
        box((10.6, 2.6 / math.cos(s), .14), (X, 4.05 + sy * 1.2, 3.35), GACH2, rot=(-sy * s, 0, 0), grp='pm_mai')
        for k in range(7):
            box((10.6, .05, .04), (X, 4.05 + sy * (.3 + k * .33), 3.44 + .1 - (.3 + k * .33) * math.tan(s)), (.48, .26, .18), rot=(-sy * s, 0, 0), grp='pm_mai')
    box((10.8, .3, .2), (X, 4.05, 3.9), (.50, .28, .20), grp='pm_mai')
    # bàn thợ + ê-tô + giá
    box((7.4, .8, .1), (X, 5.5, .85), GO, grp='pm_ban')
    for sx in (-3.5, -1.2, 1.2, 3.5): box((.1, .7, .8), (X + sx, 5.5, .4), GO2, grp='pm_ban')
    box((.35, .25, .18), (X + 2.6, 5.25, 1.0), SAT, grp='pm_ban'); box((.08, .3, .08), (X + 2.6, 5.05, 1.0), SAT2, grp='pm_ban')
    for zz in (1.55, 2.05):
        box((6.0, .35, .05), (X - .4, 5.9, zz), GO, grp='pm_ban')
        for k in range(8):
            c = [(.70, .56, .36), (.46, .30, .20), (.60, .62, .62), (.82, .74, .50)][k % 4]
            if k % 3 == 0: cyl(.09, .22, (X - 3.0 + k * .72, 5.9, zz + .13), c, v=10, grp='pm_ban')
            else: box((.32, .26, .2), (X - 3.0 + k * .72, 5.9, zz + .12), c, grp='pm_ban')
    box((.06, 1.6, 1.0), (X - 4.6, 4.2, 1.5), (.56, .44, .28), grp='pm_ban')                     # bảng dụng cụ tường trái
    for k in range(5):
        line((X - 4.55, 3.6 + k * .3, 1.85), (X - 4.55, 3.6 + k * .3, 1.25), .02 + .01 * (k % 2), SAT, grp='pm_ban')
    for k in range(3): box((.3, .2, .05), (X - .6 + k * .5, 5.5, .93), (.36, .34, .34), grp='pm_ban')   # dũa, cờ lê
    # giá kê + máy
    for sx in (-.45, .45):
        for sy in (-.25, .25): box((.1, .1, .7), (X + sx, 3.6 + sy, .35), GO2, grp='pm_ke')
    box((1.1, .7, .06), (X, 3.6, .7), GO, grp='pm_ke')
    _pm_dongco(X, 3.6, .73, 'pm_may')
    _pm_dongco(X, 3.6, .73, 'pm_thao', thao=True)
    _pm_dongco(X, 3.6, .73, 'pm_gi', gi=True)
    cyl(.05, .5, (X + .7, 3.45, .95), SAT2, rot=(0, 1.2, 0), v=8, grp='pm_may')                   # ống xả
    # chiếu chi tiết
    box((2.0, 1.2, .02), (X - 2.6, 2.8, .07), (.86, .76, .50), grp='pm_chieu')
    box((.9, .36, .12), (X - 3.0, 3.05, .14), SAT_S, grp='pm_chieu')                              # nắp máy
    for k in range(4):
        cyl(.09, .16, (X - 3.2 + k * .3, 2.6, .16), (.70, .70, .72), v=12, grp='pm_chieu')        # pít-tông
        box((.1, .02, .14), (X - 3.2 + k * .3, 2.45, .12), (.86, .76, .46), grp='pm_chieu')       # thẻ tre đánh số
        cyl(.02, .1, (X - 2.1 + k * .12, 3.15, .09), (.92, .90, .84), rot=(1.5708, 0, 0), v=8, grp='pm_chieu')   # bugi
    for k in range(6): cyl(.025, .03, (X - 1.9 + (k % 3) * .12, 2.5 + (k // 3) * .12, .09), SAT, v=8, grp='pm_chieu')   # bu-lông
    # máy phát + cu-roa
    cyl(.22, .45, (X + 2.0, 3.7, .95), (.30, .42, .36), rot=(0, 1.5708, 0), v=18, grp='pm_phat')
    box((.6, .5, .1), (X + 2.0, 3.7, .7), GO, grp='pm_phat')
    for sx in (-.2, .2): box((.08, .4, .7), (X + 2.0 + sx, 3.7, .35), GO2, grp='pm_phat')
    hub2 = cyl(.12, .06, (X + 1.72, 3.7, .95), (.24, .22, .22), rot=(0, 1.5708, 0), v=14, grp='pm_phat')
    n2 = box((.07, .02, .2), (X + 1.7, 3.7, .95), (.80, .76, .66), grp='pm_phat'); n2.parent = hub2; n2.matrix_parent_inverse = hub2.matrix_world.inverted()
    PM_SPIN.append(hub2)
    for dz in (-.3, .3): line((X - .66, 3.6, 1.03 + dz), (X + 1.68, 3.7, .95 + dz * .4), .022, (.20, .16, .12), grp='pm_phat')
    line((X + 2.2, 3.85, 1.1), (X + 1.2, 3.3, 2.6), .012, (.30, .20, .12), grp='pm_den')
    line((X + 1.2, 3.2, 2.9), (X + 1.2, 3.2, 2.55), .01, (.30, .20, .12), grp='pm_den')
    ball(.08, (X + 1.2, 3.2, 2.47), (.98, .94, .70), grp='pm_den')
    # bàn từ hoá
    for k in range(2):
        for j in range(8): cyl(.06, .02, (X - 1.6 + k * .16, 5.4, .91 + j * .022), (.80, .52, .24) if j % 2 else (.66, .66, .68), v=12, grp='pm_tu')
    cyl(.07, .28, (X - 1.1, 5.4, .97), DONG, rot=(0, 1.5708, 0), v=14, grp='pm_tu')
    box((.24, .18, .16), (X - .7, 5.35, .98), (.18, .18, .20), grp='pm_tu')                        # máy đánh lửa
    box((.18, .04, .04), (X - .7, 5.24, 1.08), (.70, .20, .16), grp='pm_tu')                       # nam châm hình móng
    line((X - 1.6, 5.3, 1.06), (X - 1.25, 5.3, .97), .01, DONG, grp='pm_tu')
    # palăng tre
    for sx in (-1.3, 1.3): line((X + sx, 3.2, 0), (X, 3.6, 2.8), .05, TRE, grp='pm_xich')
    line((X, 3.6, 2.8), (X, 3.6, 1.6), .015, SAT, grp='pm_xich')
    # ---- lò khí than ngoài phải
    lx, ly = X + 6.4, 3.0
    box((1.0, 1.0, .4), (lx, ly, .2), GACH, grp='lo_khi')
    cyl(.38, 1.6, (lx, ly, 1.2), SAT2, v=20, grp='lo_khi')
    cyl(.4, .06, (lx, ly, 2.02), SAT, v=20, grp='lo_khi'); cyl(.12, .1, (lx, ly, 2.1), SAT, v=12, grp='lo_khi')   # nắp nạp than
    box((.26, .04, .22), (lx, ly - .38, .62), (.20, .12, .08), grp='lo_khi')                       # cửa gió
    box((.18, .02, .1), (lx, ly - .405, .62), CAM, grp='lo_khi')                                   # than hồng
    pts = [(lx + .38, ly, 1.7), (lx + .9, ly, 1.7), (lx + .9, ly, 1.0), (lx + 1.2, ly, 1.0), (lx + 1.2, ly, 1.6), (lx + 1.5, ly, 1.6)]
    for a, b in zip(pts, pts[1:]): line(a, b, .06, SAT, grp='loc_khi')
    cyl(.34, 1.0, (X + 8.2, ly, .5), GO, v=18, grp='loc_khi')
    for zz in (.15, .5, .85): cyl(.355, .05, (X + 8.2, ly, zz), SAT2, v=18, grp='loc_khi')
    cyl(.36, .04, (X + 8.2, ly, 1.02), GO2, v=18, grp='loc_khi')
    line((X + 1.5 + 6.4 - .0, ly, 1.6), (X + 7.86, ly, 1.0), .06, SAT, grp='loc_khi')
    for a, b in (((X + 8.2, ly, 1.04), (X + 8.2, ly, 1.5)), ((X + 8.2, ly, 1.5), (X + 4.9, 3.6, 1.5)), ((X + 4.7, 3.6, 1.5), (X + .5, 3.6, 1.5)), ((X + .5, 3.6, 1.5), (X + .3, 3.6, 1.1))):
        line(a, b, .045, (.34, .32, .30), grp='ong_khi')
    box((.9, .6, .01), (X + 7.4, 2.2, .012), DAU_D, grp='hac_in')
    box((.3, .2, .05), (X + 7.6, 2.4, .04), (.22, .18, .14), grp='hac_in')
    # bao than
    for k in range(3): box((.5, .4, .55), (X + 9.6 + k * .55, 2.4 + (k % 2) * .2, .28), (.56, .50, .40), rot=(0, 0, .2 * k), bevel=.06, grp='than_bao')
    for k in range(10): ball(.12, (X + 9.9 + rnd.uniform(-.5, .5), 1.7 + rnd.uniform(-.25, .25), .06), THAN, scale=(1, 1, .6), grp='than_bao')


def animate_pm(tt, b3):
    on = bool(b3.get('pm_chay'))
    for i, h in enumerate(PM_SPIN):
        h.rotation_mode = 'ZYX'; h.rotation_euler = (0, 1.5708, (tt * (11 if i % 3 == 1 else 6)) if on else 0.0)


# ---------- 1/1/2027 lượt 00:23 (tập 40 «Một thế lực không muốn anh tồn tại»): ô tô đen, cáo thị, cân thóc ----------
TL_G = ('oto', 'cao_thi', 'cao_kho', 'can_thoc', 'bo_may')
OTO = (.07, .07, .08); OTO2 = (.16, .16, .18); GIAY_T = (.95, .93, .86); DO_DAU = (.78, .12, .10)


def _cao_thi(x, y, z, grp, w=.55, h=.75):
    """tờ cáo thị dán phẳng, mặt về −y: giấy trắng, dòng chữ đen, dấu son đỏ góc dưới phải."""
    box((w, .012, h), (x, y, z), GIAY_T, grp=grp)
    box((w * .6, .014, .05), (x, y - .004, z + h / 2 - .1), (.10, .08, .08), grp=grp)                # dòng tiêu đề đậm
    for k in range(6):
        box((w * (.78 if k % 3 else .62), .014, .018), (x - (.02 if k % 3 else .07), y - .004, z + h / 2 - .2 - k * .075), (.22, .20, .20), grp=grp)
    box((.13, .016, .13), (x + w / 2 - .12, y - .006, z - h / 2 + .11), DO_DAU, grp=grp)              # dấu son


def the_luc(B):
    """B.may / B.cho / B.kho (set 'xuong'). Khóa b3 (TL_G):
    bo_may 1 – bồ thóc giống buộc vải đỏ cất trong gian máy (X_may−3.3, 4.7). Đặc tả dac_ta(PX−3.3, 4.7, .7, 2.2, .7, 36).
    oto 1 – Ô TÔ ĐEN kiểu 1940 ở sân gian chế tạo, tâm (X_may−9.6, 0.9), thân theo trục x, đầu xe hướng +x (về phía gian); dài ~4.2 m.
       Đặc tả dac_ta(PX−9.6, .9, .8, 4.2, .9, 32). Người đứng cạnh xe: (PX−7.0, .4), (PX−8.6, −.4) – không đứng sau xe so với máy (y > 1.6).
    cao_thi 1 – tấm bảng gỗ trên 2 cọc dán CÁO THỊ ở chợ bãi bồi, tâm (X_cho+1.3, 2.0), giấy z 1.15..1.85. Đặc tả dac_ta(CX+1.3, 2.0, 1.5, 1.6, .1, 40).
    cao_kho 1 – cáo thị dán vách kho cao, cạnh cửa (X_kho−1.25, 2.33, z 1.75) – cần kho_vach. Đặc tả dac_ta(KX−1.25, 2.33, 1.75, 1.4, .1, 42).
    can_thoc 1 – cân bàn sắt (cân thóc) ở sân kho (X_kho+2.6, .9) + 2 đòn khiêng."""
    if B.get('may'):
        X = B.get('may_x', 690) - 9.6; Y = .9
        box((4.0, 1.45, .55), (X, Y, .62), OTO, grp='oto', bevel=.12)                                  # thân dưới
        box((1.5, 1.2, .4), (X + 1.35, Y, .98), OTO, grp='oto', bevel=.1)                              # nắp máy dài
        box((1.9, 1.38, .62), (X - .55, Y, 1.18), OTO, grp='oto', bevel=.14)                           # buồng lái
        for sy in (-1, 1):
            box((.7, .02, .38), (X - .1, Y + sy * .70, 1.22), (.36, .44, .50), grp='oto')              # kính cửa
            box((.7, .02, .38), (X - 1.0, Y + sy * .70, 1.22), (.36, .44, .50), grp='oto')
            box((3.9, .06, .05), (X, Y + sy * .74, .6), (.62, .62, .60), grp='oto')                    # nẹp crôm
            for sx in (1.3, -1.25):
                cyl(.36, .26, (X + sx, Y + sy * .66, .36), (.06, .06, .06), rot=(1.5708, 0, 0), v=20, grp='oto')   # bánh
                cyl(.17, .28, (X + sx, Y + sy * .66, .36), (.80, .80, .78), rot=(1.5708, 0, 0), v=14, grp='oto')   # mâm crôm
                box((.95, .24, .12), (X + sx, Y + sy * .64, .74), OTO2, grp='oto', bevel=.05)         # chắn bùn
            ball(.12, (X + 2.05, Y + sy * .45, .95), (.96, .94, .80), grp='oto')                       # đèn pha
        box((.62, .02, 1.0), (X + .42, Y, 1.22), (.36, .44, .50), rot=(0, -.35, 0), grp='oto')        # kính chắn gió
        box((.08, 1.0, .4), (X + 2.12, Y, .8), (.70, .70, .68), grp='oto')                             # ca-lăng crôm
        box((.08, 1.5, .1), (X + 2.18, Y, .42), (.62, .62, .60), grp='oto')                            # cản trước
        box((.6, .02, .2), (X + .2, Y - .74, .75), (.62, .62, .60), grp='oto')                         # tay nắm/bậc
        box((1.8, .3, .06), (X - .3, Y - .82, .3), OTO2, grp='oto')                                    # bậc lên xuống
        bx, by = B.get('may_x', 690) - 3.3, 4.7                                                        # bo_may: bồ thóc giống buộc vải đỏ cất trong gian máy
        cyl(.42, .95, (bx, by, .5), (.74, .62, .38), v=16, grp='bo_may')
        cone(.44, .1, .32, (bx, by, 1.12), (.86, .74, .40), v=16, grp='bo_may')
        torus_(.43, .035, (bx, by, .75), (.80, .10, .10), grp='bo_may')
        box((.18, .03, .34), (bx + .1, by - .43, .62), (.80, .10, .10), grp='bo_may')
        for k in range(3): torus_(.425, .012, (bx, by, .2 + k * .28), (.50, .38, .20), grp='bo_may')
    if B.get('cho'):
        X = B.get('cho_x', -60) + 1.3; Y = 2.0
        for sx in (-.42, .42): cyl(.045, 2.0, (X + sx, Y + .03, 1.0), GO, v=8, grp='cao_thi')
        box((.95, .05, .9), (X, Y + .03, 1.5), GO, grp='cao_thi')
        _cao_thi(X, Y - .01, 1.5, 'cao_thi', w=.7, h=.72)
    if B.get('kho'):
        X = B.get('kho_x', 470)
        _cao_thi(X - 1.25, 2.33, 1.75, 'cao_kho', w=.5, h=.62)
        cx, cy = X + 2.6, .9
        box((.9, .7, .14), (cx, cy, .07), (.30, .30, .32), grp='can_thoc')
        box((.08, .08, 1.3), (cx - .38, cy + .3, .72), (.30, .30, .32), grp='can_thoc')
        box((.9, .05, .05), (cx + .05, cy + .3, 1.36), (.40, .40, .42), grp='can_thoc')
        cyl(.05, .1, (cx + .45, cy + .3, 1.3), (.62, .62, .60), v=10, grp='can_thoc')                 # quả cân
        for sy in (-.5, .5): cyl(.04, 2.0, (cx - .2, cy + sy, .5), TRE, rot=(0, 1.5708, 0), v=6, grp='can_thoc')


# ---------- 2/1/2027 lượt 10:23 (tập 43 «Cuộc cách mạng ngoài sức tưởng tượng»): cờ đỏ sao vàng, kho Tham Kỳ mở ----------
CM_G = ('co_pho', 'co_nha', 'co_cho', 'co_kho', 'kho_tk', 'bao_tk', 'thoc_vai')
CO_DO = (.80, .08, .06); CO_VANG = (1.0, .86, .0); BAO = (.78, .70, .52)


def _sao(cx, y, cz, R, grp):
    """ngôi sao 5 cánh phẳng (mặt đứng, song song mặt x–z) tâm (cx, y, cz), bán kính ngoài R"""
    vs = [(0, 0, 0)]                     # đỉnh theo toạ độ địa phương, đặt object tại tâm (r3d ẩn vật xa theo location.x)
    for k in range(10):
        a = math.pi / 2 + k * math.pi / 5; rr = R if k % 2 == 0 else R * .382
        vs.append((rr * math.cos(a), 0, rr * math.sin(a)))
    fs = [(0, 1 + k, 1 + (k + 1) % 10) for k in range(10)]
    me = bpy.data.meshes.new('sao'); me.from_pydata(vs, [], fs); me.update()
    o = bpy.data.objects.new('sao', me); o.location = (cx, y, cz); bpy.context.collection.objects.link(o)
    return _fin(o, CO_VANG, grp)


def _co(x, y, top, w, h, grp, r=.04):
    """cột tre + lá cờ đỏ sao vàng mặt về −y, mép trái lá cờ sát cột, đỉnh lá cờ ở z top"""
    cyl(r, top + .15, (x, y, (top + .15) / 2), TRE, v=8, grp=grp)
    ball(r * 1.6, (x, y, top + .18), (.86, .74, .40), grp=grp)
    box((w, .02, h), (x + r + w / 2, y, top - h / 2), CO_DO, grp=grp)
    _sao(x + r + w / 2, y - .02, top - h / 2, h * .3, grp)


def cach_mang(B):
    """B.van / B.cho / B.kho (set 'xuong'). Khóa b3 (CM_G):
    co_pho 1 – PHỐ TỈNH (VX = B.van_x 360): cột cờ tre cao 6 m trước hiệu buôn tại (VX+38.2, 2.2), lá cờ 1.8×1.2 (z 4.8..6.0); đặc tả dac_ta(VX+39.1, 2.2, 5.0, 4.4, .2, 30) nhìn hất lên thì thấp hơn.
    co_nha 1 – cờ nhỏ (.7×.46, đỉnh z 3.0) cắm trước cửa các nhà phố x VX+30, 35.5, 46.5 (y 2.45) + ban công hiệu buôn (VX+41, 2.3, đỉnh 4.2).
    kho_tk 1 – KHO THAM KỲ = nhà phố VX+46.5: 3 cửa bức bàn mở toang (ô tối) – dùng cùng bao_tk. Người đứng trước kho: y −.6..1.2, x VX+44..49.
    bao_tk 1 – đống bao tải thóc + thúng trước cửa kho (VX+44.9..48.1, y 1.85..2.35, 2 tầng); thoc_vai 1 – vệt thóc vãi trên đường lát đá (VX+46.2, 1.2).
    co_cho 1 – CHỢ BÃI BỒI (CX = B.cho_x −60): cột cờ giữa lều 3 và lều 4 tại (CX+3.0, 1.95), đỉnh z 4.2, lá cờ 1.2×.8.
    co_kho 1 – KHO CHUNG (KX = B.kho_x 470): cột cờ giữa bồ giống và kho thấp tại (KX−4.5, 2.4), đỉnh z 4.2."""
    if B.get('van'):
        X = B.get('van_x', 360)
        _co(X + 38.2, 2.2, 6.0, 1.8, 1.2, 'co_pho', r=.06)
        for x in (30.0, 35.5, 46.5): _co(X + x + 1.9, 2.45, 3.0, .7, .46, 'co_nha', r=.025)
        _co(X + 41.0 + 2.0, 2.3, 4.2, .7, .46, 'co_nha', r=.025)
        for k in range(3): box((.86, .03, 1.86), (X + 46.5 - 1.4 + k * 1.4, 2.56, .95), (.10, .08, .06), grp='kho_tk')
        rnd = random.Random(43)
        for i in range(7):
            box((.62, .42, .3), (X + 45.0 + i * .5, 2.05 + (i % 2) * .22, .16), BAO, rot=(0, 0, rnd.uniform(-.2, .2)), grp='bao_tk', bevel=.08)
        for i in range(5):
            box((.62, .42, .3), (X + 45.3 + i * .55, 2.15, .45), BAO, rot=(0, 0, rnd.uniform(-.2, .2)), grp='bao_tk', bevel=.08)
        for dx in (-1.9, 2.0):
            cyl(.26, .3, (X + 46.5 + dx, 1.75, .15), (.62, .48, .26), v=14, grp='bao_tk'); cyl(.24, .04, (X + 46.5 + dx, 1.75, .3), (.86, .74, .40), v=14, grp='bao_tk')
        box((1.7, .9, .02), (X + 46.2, 1.2, .035), (.86, .74, .40), rot=(0, 0, .15), grp='thoc_vai')
        for i in range(14):
            box((.12, .06, .02), (X + 45.2 + rnd.uniform(0, 2.2), rnd.uniform(.5, 1.9), .04), (.86, .74, .40), grp='thoc_vai')
    if B.get('cho'):
        _co(B.get('cho_x', -60) + 3.0, 1.95, 4.2, 1.2, .8, 'co_cho')
    if B.get('kho'):
        _co(B.get('kho_x', 470) - 4.5, 2.4, 4.2, 1.2, .8, 'co_kho')
