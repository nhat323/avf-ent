#!/usr/bin/env python3
"""CCK 2D+3D – máy GHÉP: nhân vật rối nước 2D (cck/editor/ve.py, không sửa) đè lên khung bối cảnh 3D (cck/d3/canh3d.py).
Dùng chung spec, giọng, phụ đề, thẻ, nhạc với máy 2D (cck/editor/cck.py – chỉ import, không sửa).
Chế độ:
  TL_OUT=tl.json SPEC_JSON=pN.json python3 ghep.py        -> mốc thời gian cho canh3d (+ 'sent_ks': khung 3D cần cho soát từng câu)
  FRAMES3D=<thư mục khung 3D> SENT_FRAMES=1 ...            -> 1 khung/câu + lưới (soát)
  FRAMES3D=<thư mục> SPEC_JSON=... OUT_DIR=... WORK_DIR=... -> out/out.mp4 + qc.jpg
Cảnh stage dùng khung 3D; insert/board/màn cuối dùng nguyên máy 2D."""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'editor'))
import cairo
import numpy as np
from PIL import Image, ImageDraw
import cck
import ve

W, H = 1080, 1920
FPS3D = 15
F3D = os.environ.get('FRAMES3D', '')
PUP_H = 400.0      # rối nước s=1 cao ~400 px
MAN_H = 2.5        # = 2,5 đơn vị 3D


# ------------------------------------------------------------------ vật chứng 2D mới cho vụ (đăng ký vào ve.INSERTS lúc chạy)
def ins_tien_chay(ctx, t, o):
    """Xấp tiền polymer Việt Nam mép cháy sém trong túi vật chứng."""
    ve.ins_backdrop(ctx, 'desk')
    ctx.save(); ctx.translate(540, 760); ctx.rotate(0.03)
    ve.rr(ctx, -350, -330, 700, 660, 24); ve.fs(ctx, (200, 206, 210), ve.OUT, 5, a=0.28)
    ve.box(ctx, -350, -330, 700, 58, (170, 40, 36), ve.OUT, 4)
    cols = ((214, 120, 150), (120, 170, 200), (150, 190, 120), (200, 150, 90))
    for q in range(9):
        ctx.save(); ctx.translate(-60 + (q % 3) * 30 - 30, -80 + q * 22); ctx.rotate(-0.22 + q * 0.05)
        col = cols[q % 4]
        ve.box(ctx, -210, -78, 420, 156, col, (70, 60, 60), 4)
        ve.box(ctx, -170, -50, 120, 100, tuple(min(255, v + 30) for v in col), None)
        ve.circ(ctx, 110, 0, 40, tuple(max(0, v - 30) for v in col), (90, 80, 80), 3)
        # mép cháy sém
        ctx.move_to(130, -78)
        for j in range(9):
            ctx.line_to(150 + (j % 2) * 26, -78 + j * 19.5)
        ctx.line_to(210, 78); ctx.line_to(210, -78); ctx.close_path()
        ve.fs(ctx, (40, 30, 24), None, 0, a=0.9)
        ctx.restore()
    k = min(1.0, t / 1.5)
    rg = cairo.RadialGradient(200, 160, 20, 200, 160, 260)
    rg.add_color_stop_rgba(0, 0.1, 0.06, 0.03, 0.55 * k); rg.add_color_stop_rgba(1, 0.1, 0.06, 0.03, 0)
    ctx.rectangle(-350, -330, 700, 660); ctx.set_source(rg); ctx.fill()
    ctx.restore()


def _suv_side(ctx, burnt=False):
    ve.rr(ctx, -330, -40, 660, 120, 40); ve.fs(ctx, (60, 64, 70) if burnt else (190, 196, 202), ve.OUT, 5)
    ctx.move_to(-250, -40); ctx.line_to(-200, -140); ctx.line_to(150, -140); ctx.line_to(240, -40); ctx.close_path()
    ve.fs(ctx, (60, 64, 70) if burnt else (190, 196, 202), ve.OUT, 5)
    for x0, x1 in ((-188, -30), (-10, 140)):
        ctx.move_to(x0, -126); ctx.line_to(x1, -126); ctx.line_to(x1 + (60 if x1 > 100 else 0), -50); ctx.line_to(x0 - 30, -50); ctx.close_path()
        ve.fs(ctx, (40, 46, 56), ve.OUT, 3)
    for cx in (-200, 200):
        ve.circ(ctx, cx, 84, 52, (30, 30, 32), ve.OUT, 5); ve.circ(ctx, cx, 84, 22, (150, 150, 150), ve.OUT, 3)


def ins_so_do_xe(ctx, t, o):
    """Sơ đồ mặt cắt chiếc xe 7 chỗ (giấy kẻ ô): mode 'may' = lửa từ khoang máy (sự cố), 'khoang' = nhiệt dồn trong khoang người ngồi,
    'ngoai' = người đứng ngoài xe, luồng nhiệt hắt vào một phía (hình bóng chung, không phải người thật)."""
    mode = o.get('mode', 'may')
    ve.ins_backdrop(ctx, 'desk')
    ctx.save(); ctx.translate(540, 760)
    ve.box(ctx, -400, -330, 800, 660, (226, 232, 228), ve.OUT, 5)
    ctx.set_line_width(1.5)
    for g in range(-380, 400, 40):
        ctx.move_to(g, -320); ctx.line_to(g, 320); ctx.move_to(-390, g * 0.82); ctx.line_to(390, g * 0.82)
    ctx.set_source_rgba(0.45, 0.6, 0.7, 0.35); ctx.stroke()
    ctx.save(); ctx.translate(-30 if mode != 'ngoai' else -90, 60); ctx.scale(0.9, 0.9)
    _suv_side(ctx)
    k = min(1.0, t / 1.6)
    if mode == 'may':
        rg = cairo.RadialGradient(270, 0, 5, 270, 0, 150 * (0.4 + 0.6 * k))
        rg.add_color_stop_rgba(0, 1, 0.55, 0.1, 0.9); rg.add_color_stop_rgba(1, 1, 0.3, 0.05, 0)
        ctx.arc(270, 0, 160, 0, 6.3); ctx.set_source(rg); ctx.fill()
        ctx.set_source_rgb(0.75, 0.15, 0.1); ctx.set_line_width(6); ctx.move_to(270, -60); ctx.line_to(270, -200); ctx.stroke()
    elif mode == 'khoang':
        ctx.move_to(-240, -36); ctx.line_to(-196, -126); ctx.line_to(150, -126); ctx.line_to(230, -36); ctx.line_to(230, 60); ctx.line_to(-240, 60)
        ctx.close_path()
        ctx.set_source_rgba(1.0, 0.42, 0.08, 0.15 + 0.45 * k); ctx.fill()
        for j in range(5):
            ctx.set_source_rgba(1, 0.75, 0.2, 0.5 * k); ctx.set_line_width(5)
            x = -180 + j * 80
            ctx.move_to(x, 40); ctx.curve_to(x + 20, 0, x - 20, -40, x, -100); ctx.stroke()
    else:
        rg = cairo.RadialGradient(0, -20, 10, 0, -20, 260)
        rg.add_color_stop_rgba(0, 1, 0.45, 0.08, 0.55 * k); rg.add_color_stop_rgba(1, 1, 0.3, 0.05, 0)
        ctx.arc(0, -20, 270, 0, 6.3); ctx.set_source(rg); ctx.fill()
        # hình bóng chung đứng ngoài xe, quay lưng về xe
        ctx.save(); ctx.translate(470, 40)
        ve.circ(ctx, 0, -170, 30, (70, 74, 80), ve.OUT, 4)
        ve.rr(ctx, -34, -136, 68, 130, 20); ve.fs(ctx, (70, 74, 80), ve.OUT, 4)
        ve.box(ctx, -28, -10, 22, 110, (60, 64, 70), ve.OUT, 3); ve.box(ctx, 6, -10, 22, 110, (60, 64, 70), ve.OUT, 3)
        ctx.restore()
        for j in range(4):
            ctx.set_source_rgba(1, 0.5, 0.1, 0.8 * k); ctx.set_line_width(6)
            y = -150 + j * 40
            ctx.move_to(250, y); ctx.curve_to(300, y - 15, 360, y + 15, 420, y); ctx.stroke()
        ctx.set_source_rgba(1, 0.35, 0.05, 0.75 * k)
        ve.rr(ctx, 400, -130, 30, 110, 10); ctx.fill()
    ctx.restore()
    ctx.restore()


ve.INSERTS.update({'tien_chay': ins_tien_chay, 'so_do_xe': ins_so_do_xe})


# ------------------------------------------------------------------ 24/12 vụ Sông Trầu
def ins_mu_bh(ctx, t, o):
    """Chiếc mũ bảo hiểm nằm lẫn trong đống lá tràm khô dưới đất trũng (không thấy gì khác), khoanh vàng vật chứng. popts close."""
    import random
    ve.ins_backdrop(ctx, 'desk')
    ve.vgrad(ctx, -400, -400, 1880, 2700, (70, 54, 36), (26, 20, 14))
    rnd = random.Random(5)
    ctx.save(); ctx.translate(540, 800)
    s = 1.25 if o.get('close') else 1.0
    s *= 1.0 + 0.04 * min(1.0, t / 4.0)
    ctx.scale(s, s)
    for q in range(240):  # lá tràm khô
        x = rnd.uniform(-520, 520); y = rnd.uniform(-420, 420)
        ctx.save(); ctx.translate(x, y); ctx.rotate(rnd.uniform(0, 3.14))
        ctx.save(); ctx.scale(1.0, 0.28); ctx.arc(0, 0, rnd.uniform(26, 44), 0, 6.3); ctx.restore()
        c = rnd.choice([(150, 112, 64), (120, 88, 50), (176, 136, 80), (96, 70, 40)])
        ve.fs(ctx, c, (60, 44, 26), 2)
        ctx.restore()
    for q in range(9):  # cành khô
        x = rnd.uniform(-420, 420); y = rnd.uniform(-300, 300); a = rnd.uniform(0, 3.14)
        ve.line(ctx, x, y, x + 260 * math.cos(a), y + 260 * math.sin(a), (70, 50, 30), 9)
    # mũ bảo hiểm (nửa vòm, kính chắn nắng ngắn), nghiêng
    ctx.save(); ctx.translate(-20, 20); ctx.rotate(-0.18)
    ctx.save(); ctx.scale(1.25, 1.0); ctx.arc(0, 0, 150, math.pi, 2 * math.pi); ctx.restore()
    ctx.line_to(190, 10); ctx.line_to(-190, 10); ctx.close_path()
    ve.fs(ctx, (52, 58, 70), ve.OUT, 7)
    ctx.save(); ctx.scale(1.25, 1.0); ctx.arc(-14, -20, 120, math.pi * 1.1, math.pi * 1.45); ctx.restore()
    ctx.set_source_rgba(1, 1, 1, 0.22); ctx.set_line_width(14); ctx.stroke()
    ve.box(ctx, -200, 2, 400, 26, (30, 32, 38), ve.OUT, 5, r=10)
    ve.line(ctx, 120, 28, 170, 120, (40, 40, 44), 7)
    ctx.restore()
    for q in range(26):  # lá phủ lên mép mũ
        x = rnd.uniform(-260, 260); y = rnd.uniform(0, 90)
        ctx.save(); ctx.translate(x, y); ctx.rotate(rnd.uniform(0, 3.14)); ctx.scale(1.0, 0.3)
        ctx.arc(0, 0, rnd.uniform(28, 42), 0, 6.3); ctx.restore()
        ve.fs(ctx, rnd.choice([(150, 112, 64), (120, 88, 50)]), (60, 44, 26), 2)
    k = min(1.0, t / 1.2)
    ctx.save(); ctx.scale(1.0, 0.55); ctx.arc(-20, 40, 300, 0, 6.3 * k); ctx.restore()
    ctx.set_source_rgba(0.98, 0.8, 0.2, 0.95); ctx.set_line_width(9); ctx.stroke()
    ctx.restore()


def ins_rang(ctx, t, o):
    """Sơ đồ nhận dạng răng (phiếu giám định): hai cung răng cách điệu trên giấy, các ô đánh dấu lần lượt."""
    ve.ins_backdrop(ctx, 'desk')
    ctx.save(); ctx.translate(540, 760); ctx.rotate(0.02)
    ve.box(ctx, -340, -380, 680, 760, (236, 232, 220), ve.OUT, 6)
    ve.box(ctx, -340, -380, 680, 80, (60, 80, 110), ve.OUT, 5)
    for arc_y, sgn in ((-60, 1), (150, -1)):
        for q in range(14):
            a = math.pi * (0.08 + 0.84 * q / 13)
            x = -230 * math.cos(a); y = arc_y - sgn * 130 * math.sin(a)
            ctx.save(); ctx.translate(x, y); ctx.rotate(-sgn * (a - math.pi / 2) * 0.6)
            ve.rr(ctx, -16, -24, 32, 48, 10)
            on = (q * 7 + (arc_y > 0) * 3) % 5 == 0 and t > 0.4 + 0.25 * q
            ve.fs(ctx, (250, 246, 236) if not on else (244, 210, 120), ve.OUT, 4)
            ctx.restore()
    for q in range(4):
        ve.line(ctx, -260, 260 + q * 34, 200 - q * 30, 260 + q * 34, (120, 116, 108), 5)
    ctx.restore()


def ins_danh_sach(ctx, t, o):
    """Danh sách rà soát (bảng kẹp giấy, các dòng tên che mờ). popts n: 0 = dài, chưa gạch; 1 = gạch dần; 2 = chỉ còn 1 dòng khoanh đỏ."""
    ve.ins_backdrop(ctx, 'desk')
    n = o.get('n', 0)
    ctx.save(); ctx.translate(540, 760); ctx.rotate(-0.03)
    ve.box(ctx, -330, -420, 660, 840, (120, 88, 56), ve.OUT, 6, r=18)
    ve.box(ctx, -300, -370, 600, 770, (238, 234, 222), ve.OUT, 4)
    ve.box(ctx, -90, -440, 180, 70, (170, 170, 176), ve.OUT, 5, r=10)
    rows = 20
    keep = 13
    for q in range(rows):
        y = -320 + q * 36
        w = 300 + (q * 53) % 170
        ve.box(ctx, -250, y - 9, 26, 18, (150, 146, 136), None)
        ve.box(ctx, -210, y - 7, w, 14, (90, 88, 84), None, r=6)
        struck = False
        if n == 1:
            struck = (q != keep or o.get('all')) and t > 0.3 + q * 0.12
        elif n == 2:
            struck = q != keep
        if struck:
            ve.line(ctx, -260, y, -190 + w, y, (180, 40, 36), 6)
    if n == 2:
        k = min(1.0, t / 1.0)
        y = -320 + keep * 36
        ctx.save(); ctx.translate(-30, y); ctx.scale(1.0, 0.18); ctx.arc(0, 0, 300, 0, 6.3 * k); ctx.restore()
        ctx.set_source_rgba(0.8, 0.12, 0.1, 0.95); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()


ve.INSERTS.update({'mu_bh': ins_mu_bh, 'rang': ins_rang, 'danh_sach': ins_danh_sach})


# ------------------------------------------------------------------ 25/12 vụ Yók Đôn
def _star(ctx, x, y, r, rot=0.0):
    pts = []
    for q in range(10):
        a = rot - math.pi / 2 + q * math.pi / 5
        rr_ = r if q % 2 == 0 else r * 0.42
        pts.append((x + rr_ * math.cos(a), y + rr_ * math.sin(a)))
    return pts


def ins_day_nit(ctx, t, o):
    """Chiếc dây nịt dù màu xanh, khóa kim loại trắng dập nổi ngôi sao, trong túi niêm phong vật chứng. popts close."""
    ve.ins_backdrop(ctx, 'desk')
    ctx.save(); ctx.translate(540, 780)
    s = (1.3 if o.get('close') else 1.0) * (1.0 + 0.04 * min(1.0, t / 4.0))
    ctx.scale(s, s); ctx.rotate(-0.06)
    ve.rr(ctx, -330, -360, 660, 720, 24); ve.fs(ctx, (200, 206, 210), ve.OUT, 5, a=0.28)
    ve.box(ctx, -330, -360, 660, 58, (170, 40, 36), ve.OUT, 4)
    # dây dù cuộn chữ S
    ctx.move_to(-260, -200); ctx.curve_to(260, -260, 280, -20, 0, 0); ctx.curve_to(-280, 20, -240, 250, 150, 230)
    ctx.set_source_rgb(0.05, 0.06, 0.07); ctx.set_line_width(84); ctx.stroke()
    ctx.move_to(-260, -200); ctx.curve_to(260, -260, 280, -20, 0, 0); ctx.curve_to(-280, 20, -240, 250, 150, 230)
    ctx.set_source_rgb(0.16, 0.4, 0.55); ctx.set_line_width(70); ctx.stroke()
    for q in range(3):
        ctx.move_to(-260, -200 - 18 + q * 18); ctx.curve_to(260, -260 - 18 + q * 18, 280, -20 - 18 + q * 18, 0, -18 + q * 18)
        ctx.set_source_rgba(0.08, 0.26, 0.38, 0.6); ctx.set_line_width(3); ctx.stroke()
    # khóa kim loại trắng
    ctx.save(); ctx.translate(170, 230); ctx.rotate(-0.1)
    ve.rr(ctx, -95, -70, 190, 140, 22); ve.fs(ctx, (222, 224, 226), ve.OUT, 6)
    ve.rr(ctx, -70, -48, 140, 96, 16); ve.fs(ctx, (196, 198, 202), (150, 152, 156), 3)
    ve.poly(ctx, _star(ctx, 0, 2, 36), (236, 238, 240), (120, 122, 126), 3)
    ctx.restore()
    k = min(1.0, t / 1.2)
    ctx.save(); ctx.translate(170, 230); ctx.scale(1.0, 0.75); ctx.arc(0, 0, 150, 0, 6.3 * k); ctx.restore()
    ctx.set_source_rgba(0.98, 0.8, 0.2, 0.95); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()


def ins_ao_thun(ctx, t, o):
    """Áo thun xanh da trời cổ bẻ ngắn tay + quần vải đen trải trên bàn giám định, thước đo dọc bên phải (không người)."""
    ve.ins_backdrop(ctx, 'dark')
    ctx.save(); ctx.translate(540, 760)
    ve.box(ctx, -420, -460, 840, 920, (70, 74, 80), ve.OUT, 5)
    # áo
    ctx.save(); ctx.translate(-120, -170)
    ve.poly(ctx, [(-150, -150), (-60, -175), (60, -175), (150, -150), (250, -60), (190, 10), (140, -30), (140, 210), (-140, 210),
                  (-140, -30), (-190, 10), (-250, -60)], (120, 176, 214), ve.OUT, 6)
    ve.poly(ctx, [(-60, -175), (0, -110), (60, -175), (40, -190), (0, -150), (-40, -190)], (100, 156, 196), ve.OUT, 4)
    ve.line(ctx, 0, -110, 0, -40, ve.OUT, 4)
    for yy in (-90, -60):
        ve.circ(ctx, 0, yy, 6, (230, 230, 226), ve.OUT, 2)
    ctx.restore()
    # quần đen
    ctx.save(); ctx.translate(-120, 230)
    ve.poly(ctx, [(-130, -80), (130, -80), (150, 200), (30, 200), (0, 20), (-30, 200), (-150, 200)], (34, 34, 38), ve.OUT, 6)
    ve.line(ctx, -120, -50, 120, -50, (60, 60, 66), 4)
    ctx.restore()
    # thước dọc
    ve.box(ctx, 250, -420, 70, 840, (226, 200, 110), ve.OUT, 4)
    for q in range(29):
        L = 34 if q % 5 == 0 else 18
        ve.line(ctx, 250, -400 + q * 28.5, 250 + L, -400 + q * 28.5, ve.OUT, 3)
    k = min(1.0, t / 1.5)
    ve.line(ctx, 230, 400, 230, 400 - 760 * k, (240, 90, 70), 6)
    ctx.restore()


def ins_noi_com(ctx, t, o):
    """Chiếc nồi cơm điện gia đình trên mặt bàn gỗ (dây điện cuộn), đèn đỏ nhỏ."""
    ve.ins_backdrop(ctx, 'desk')
    ctx.save(); ctx.translate(540, 800)
    s = 1.0 + 0.04 * min(1.0, t / 4.0); ctx.scale(s, s)
    ctx.save(); ctx.scale(1.0, 0.3); ctx.arc(0, 860, 330, 0, 6.3); ctx.restore(); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.fill()
    ve.rr(ctx, -280, -120, 560, 380, 90); ve.fs(ctx, (232, 230, 224), ve.OUT, 7)
    ve.rr(ctx, -300, -190, 600, 120, 60); ve.fs(ctx, (214, 212, 206), ve.OUT, 6)
    ve.rr(ctx, -80, -250, 160, 70, 24); ve.fs(ctx, (60, 60, 66), ve.OUT, 5)
    ve.rr(ctx, -150, 40, 300, 120, 20); ve.fs(ctx, (200, 80, 70), ve.OUT, 5)
    ve.circ(ctx, 90, 100, 14, (255, 70, 50) if int(t * 2) % 2 == 0 else (150, 40, 30), ve.OUT, 3)
    for q in range(3):
        ve.line(ctx, -120, 70 + q * 26, 40, 70 + q * 26, (240, 210, 200), 5)
    ctx.move_to(280, 200); ctx.curve_to(420, 240, 380, 360, 250, 340); ctx.curve_to(120, 320, 200, 420, 340, 400)
    ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.set_line_width(12); ctx.stroke()
    ctx.restore()


def ins_giay_chay(ctx, t, o):
    """Đống tro giấy trên nền đất đỏ: mảnh giấy cháy dở cong mép, than còn đỏ, khói mỏng bốc lên."""
    import random
    ve.ins_backdrop(ctx, 'desk')
    ve.vgrad(ctx, -400, -400, 1880, 2700, (96, 58, 36), (36, 22, 14))
    rnd = random.Random(11)
    ctx.save(); ctx.translate(540, 820)
    ctx.save(); ctx.scale(1.0, 0.4); ctx.arc(0, 0, 330, 0, 6.3); ctx.restore(); ve.fs(ctx, (40, 38, 36), None)
    for q in range(14):
        x = rnd.uniform(-240, 240); y = rnd.uniform(-90, 90); a = rnd.uniform(0, 3.1)
        ctx.save(); ctx.translate(x, y); ctx.rotate(a)
        w = rnd.uniform(70, 140); h = rnd.uniform(40, 80)
        ve.poly(ctx, [(-w / 2, -h / 2), (w / 2, -h / 2 + 8), (w / 2 - 12, h / 2), (-w / 2 + 6, h / 2 - 6)],
                (226, 216, 190) if q % 3 == 0 else (60, 56, 52), (20, 18, 16), 3)
        if q % 3 == 0:
            ve.line(ctx, -w / 2 + 12, 0, w / 2 - 20, 0, (140, 130, 116), 4)
            ve.line(ctx, -w / 2, h / 2 - 6, w / 2 - 12, h / 2, (230, 120, 40), 4)
        ctx.restore()
    for q in range(16):
        x = rnd.uniform(-200, 200); y = rnd.uniform(-60, 60)
        ve.circ(ctx, x, y, rnd.uniform(4, 9), (255, 120 + int(60 * math.sin(t * 3 + q)), 40), None)
    for q in range(8):
        k = (t * 0.18 + q / 8.0) % 1.0
        ctx.set_source_rgba(0.55, 0.55, 0.58, 0.28 * (1 - k)); ctx.new_sub_path()
        ctx.arc(-60 + 50 * math.sin(q * 2 + t * 0.6), -60 - k * 520, 40 + 90 * k, 0, 6.3); ctx.fill()
    ctx.restore()


ve.INSERTS.update({'day_nit': ins_day_nit, 'ao_thun': ins_ao_thun, 'noi_com': ins_noi_com, 'giay_chay': ins_giay_chay})


# ------------------------------------------------------------------ 26/12 vụ 5 phu trầm (Quảng Trị)
def ins_go_tram(ctx, t, o):
    """Mấy mảnh gỗ trầm sẫm vân nhựa đen trên tấm vải, khói hương mảnh bốc lên."""
    import random
    ve.ins_backdrop(ctx, 'desk')
    rnd = random.Random(5)
    ctx.save(); ctx.translate(540, 800)
    s = 1.0 + 0.05 * min(1.0, t / 4.0); ctx.scale(s, s)
    ve.rr(ctx, -360, -300, 720, 600, 30); ve.fs(ctx, (150, 40, 36), ve.OUT, 5, a=0.85)
    for q, (x, y, w, h, a) in enumerate(((-150, -90, 250, 90, -0.3), (120, -40, 200, 76, 0.25), (-40, 120, 300, 100, 0.1), (190, 150, 150, 60, -0.5))):
        ctx.save(); ctx.translate(x, y); ctx.rotate(a)
        ve.poly(ctx, [(-w / 2, -h / 2 + 10), (-w / 4, -h / 2), (w / 2, -h / 2 + 18), (w / 2 - 14, h / 2), (-w / 3, h / 2 - 6), (-w / 2, h / 4)],
                (118, 84, 50), ve.OUT, 5)
        for k in range(5):
            yy = -h / 2 + 14 + k * (h - 24) / 4.0
            ctx.move_to(-w / 2 + 16, yy); ctx.curve_to(-w / 6, yy - 12, w / 6, yy + 12, w / 2 - 20, yy - 4)
            ctx.set_source_rgba(0.12, 0.07, 0.04, 0.85); ctx.set_line_width(5 + rnd.uniform(0, 5)); ctx.stroke()
        ctx.restore()
    for q in range(4):
        k = (t * 0.15 + q / 4.0) % 1.0
        ctx.set_source_rgba(0.75, 0.75, 0.78, 0.22 * (1 - k)); ctx.new_sub_path()
        ctx.arc(-40 + 40 * math.sin(q * 1.7 + t * 0.5), -180 - k * 420, 20 + 60 * k, 0, 6.3); ctx.fill()
    ctx.restore()


def ins_ban_do2(ctx, t, o):
    """Bản đồ địa hình vùng biên Việt – Lào: núi, sông suối, đường biên chấm gạch đỏ dọc. mode 'dan' (vệt dẫn đi sâu vào rừng sát đường biên),
    'bien' (đường biên nhấp nháy, hai ô VIỆT NAM / LÀO bằng màu), 'lao' (vệt chạy sâu sang phía Lào, ghim đỏ ở xa)."""
    m = o.get('mode', 'dan')
    ve.ins_backdrop(ctx, 'desk')
    ctx.save(); ctx.translate(540, 780)
    ve.box(ctx, -380, -460, 760, 920, (206, 202, 176), ve.OUT, 6)
    ctx.save(); ctx.rectangle(-380, -460, 760, 920); ctx.clip()
    # vùng Lào (trái) tô nhạt khác màu
    ctx.move_to(-380, -460); ctx.line_to(-40, -460)
    for q in range(12):
        ctx.line_to(-40 + 60 * math.sin(q * 1.3), -460 + q * 84)
    ctx.line_to(-380, 460); ctx.close_path(); ctx.set_source_rgba(0.72, 0.68, 0.5, 0.55); ctx.fill()
    for q in range(9):  # đường đồng mức núi
        cx, cy = (-220 + (q * 137) % 480, -330 + (q * 211) % 640)
        for k in range(4):
            ctx.save(); ctx.translate(cx, cy); ctx.scale(1.0, 0.7); ctx.new_sub_path(); ctx.arc(0, 0, 30 + k * 26, 0, 6.3); ctx.restore()
            ctx.set_source_rgba(0.45, 0.38, 0.22, 0.45); ctx.set_line_width(3); ctx.stroke()
    ctx.move_to(380, -200); ctx.curve_to(150, -120, 120, 120, -380, 260)  # suối
    ctx.set_source_rgb(0.36, 0.55, 0.7); ctx.set_line_width(10); ctx.stroke()
    # đường biên chấm gạch
    blink = 1.0 if m != 'bien' else (0.82 + 0.18 * math.sin(t * 4))
    ctx.move_to(-40, -460)
    for q in range(12):
        ctx.line_to(-40 + 60 * math.sin(q * 1.3), -460 + q * 84)
    ctx.set_dash([26, 14]); ctx.set_source_rgba(0.75, 0.12, 0.1, blink); ctx.set_line_width(9); ctx.stroke(); ctx.set_dash([])
    pts = [(300, 300), (180, 160), (90, 40), (40, -60)] if m == 'dan' else [(60, 60), (-80, -20), (-200, -150), (-300, -320)]
    if m in ('dan', 'lao'):
        k = min(1.0, t / 2.2)
        n = len(pts) - 1
        ctx.move_to(*pts[0])
        for i in range(1, n + 1):
            f = min(1.0, max(0.0, k * n - (i - 1)))
            if f <= 0:
                break
            ax, ay = pts[i - 1]; bx, by = pts[i]
            ctx.line_to(ax + (bx - ax) * f, ay + (by - ay) * f)
        ctx.set_source_rgb(0.12, 0.12, 0.14); ctx.set_line_width(8); ctx.set_dash([18, 12]); ctx.stroke(); ctx.set_dash([])
        ve.circ(ctx, pts[0][0], pts[0][1], 18, (230, 200, 90), ve.OUT, 4)
        if k > 0.98:
            ex, ey = pts[-1]
            ve.circ(ctx, ex, ey, 24, (180, 40, 36), ve.OUT, 4)
            ve.line(ctx, ex, ey + 24, ex, ey + 70, ve.OUT, 6)
    ctx.restore()
    ctx.restore()


def ins_day_troi(ctx, t, o):
    """Đoạn dây thừng đã tuột nút, nằm lỏng trên nền lá rừng (không người)."""
    import random
    ve.ins_backdrop(ctx, 'desk')
    ve.vgrad(ctx, -400, -400, 1880, 2700, (60, 54, 36), (26, 24, 18))
    rnd = random.Random(9)
    for q in range(60):
        x = rnd.uniform(80, 1000); y = rnd.uniform(380, 1180)
        ctx.save(); ctx.translate(x, y); ctx.rotate(rnd.uniform(0, 3.1)); ctx.scale(1.0, 0.45)
        ctx.new_sub_path(); ctx.arc(0, 0, rnd.uniform(18, 34), 0, 6.3); ctx.restore()
        c = ((96, 76, 44), (70, 60, 36), (84, 96, 52))[q % 3]
        ctx.set_source_rgba(c[0] / 255, c[1] / 255, c[2] / 255, 0.9); ctx.fill()
    k = min(1.0, t / 1.6)
    path = [(180, 900), (380, 760 - 30 * k), (520, 860), (620, 700 + 40 * k), (760, 820), (900, 640)]
    for lw, c in ((26, (20, 16, 10)), (18, (176, 150, 100))):
        ctx.move_to(*path[0])
        for i in range(1, len(path) - 1, 2):
            ctx.curve_to(path[i][0], path[i][1], path[i][0], path[i][1], path[i + 1][0], path[i + 1][1])
        ctx.line_to(*path[-1])
        ctx.set_source_rgb(c[0] / 255, c[1] / 255, c[2] / 255); ctx.set_line_width(lw); ctx.stroke()
    for q in range(16):  # sợi xoắn
        x = 200 + q * 44; y = 860 - q * 12
        ve.line(ctx, x - 8, y - 6, x + 8, y + 6, (130, 108, 70), 4)
    # nút lỏng ở giữa, khoanh vàng
    ctx.save(); ctx.translate(560, 800); ctx.scale(1.0, 0.7); ctx.new_sub_path(); ctx.arc(0, 0, 54, 0, 6.3); ctx.restore()
    ctx.set_source_rgb(0.69, 0.59, 0.39); ctx.set_line_width(14); ctx.stroke()
    ctx.save(); ctx.translate(560, 800); ctx.scale(1.0, 0.75); ctx.new_sub_path(); ctx.arc(0, 0, 150, 0, 6.3 * k); ctx.restore()
    ctx.set_source_rgba(0.98, 0.8, 0.2, 0.95); ctx.set_line_width(8); ctx.stroke()


def ins_danh_sach5(ctx, t, o):
    """Tờ danh sách năm dòng tên (che mờ), mỗi dòng một bông cúc trắng – tưởng niệm, không ảnh người."""
    ve.ins_backdrop(ctx, 'dark')
    ctx.save(); ctx.translate(540, 760)
    ve.box(ctx, -320, -400, 640, 800, (234, 230, 218), ve.OUT, 6)
    ve.box(ctx, -320, -400, 640, 84, (40, 40, 44), ve.OUT, 4)
    for q in range(5):
        y = -240 + q * 130
        a = min(1.0, max(0.0, (t - q * 0.35) / 0.5))
        for k in range(10):
            ang = k * math.pi / 5
            ctx.save(); ctx.translate(-220 + 22 * math.cos(ang), y + 22 * math.sin(ang)); ctx.scale(1.0, 0.55); ctx.rotate(0)
            ctx.new_sub_path(); ctx.arc(0, 0, 16, 0, 6.3); ctx.restore()
            ctx.set_source_rgba(0.96, 0.96, 0.94, a); ctx.fill_preserve(); ctx.set_source_rgba(0.5, 0.5, 0.48, a); ctx.set_line_width(2); ctx.stroke()
        ve.circ(ctx, -220, y, 11, (220, 190, 80), None)
        w = 300 + (q * 61) % 120
        ctx.set_source_rgba(0.3, 0.29, 0.27, a); ve.rr(ctx, -160, y - 14, w, 28, 12); ctx.fill()
        ctx.set_source_rgba(0.55, 0.54, 0.5, a); ve.rr(ctx, -160 + w + 20, y - 12, 70, 24, 10); ctx.fill()
    ctx.restore()


ve.INSERTS.update({'go_tram': ins_go_tram, 'ban_do2': ins_ban_do2, 'day_troi': ins_day_troi, 'danh_sach5': ins_danh_sach5})


# ------------------------------------------------------------------ 27/12 vụ thùng phuy (An Dương, Hải Phòng)
def ins_thung_phuy(ctx, t, o):
    """Cận chiếc thùng phuy sắt sém đen ở góc vườn lúc chạng vạng (nhìn ngang, không thấy gì bên trong), băng vàng phía sau, khói mỏng.
    popts smoke (mặc định True)."""
    ve.ins_backdrop(ctx, 'dark')
    ve.vgrad(ctx, -400, -400, 1880, 2700, (52, 58, 66), (18, 20, 24))
    ctx.save(); ctx.translate(540, 820)
    s = 1.0 + 0.05 * min(1.0, t / 5.0); ctx.scale(s, s)
    ctx.save(); ctx.scale(1.0, 0.25); ctx.arc(0, 1480, 380, 0, 6.3); ctx.restore(); ctx.set_source_rgba(0, 0, 0, 0.5); ctx.fill()
    # lá chuối mờ phía sau
    for q in range(4):
        ctx.save(); ctx.translate(-330 + q * 220, -360 + (q % 2) * 40); ctx.rotate(-0.5 + q * 0.35)
        ve.rr(ctx, -40, -230, 80, 460, 40); ve.fs(ctx, (34, 56, 34), None); ctx.restore()
    # băng vàng
    ve.box(ctx, -470, -80, 940, 34, (230, 190, 40), None)
    for q in range(12):
        ve.box(ctx, -460 + q * 80, -80, 34, 34, (30, 30, 30), None)
    # thân thùng
    ve.box(ctx, -210, -260, 420, 600, (44, 38, 34), ve.OUT, 7)
    for yy in (-120, 160):
        ve.box(ctx, -222, yy, 444, 26, (30, 26, 24), ve.OUT, 4)
    for q in range(7):
        ve.line(ctx, -170 + q * 56, -250, -176 + q * 56, 330, (70, 54, 40), 3, 0.35)
    ctx.save(); ctx.scale(1.0, 0.22); ctx.arc(0, -260 / 0.22, 210, 0, 6.3); ctx.restore(); ve.fs(ctx, (10, 10, 10), ve.OUT, 6)
    ctx.save(); ctx.scale(1.0, 0.22); ctx.arc(0, -260 / 0.22, 180, 0, 6.3); ctx.restore(); ve.fs(ctx, (24, 20, 18), None)
    if o.get('smoke', True):
        for q in range(9):
            k = (t * 0.16 + q / 9.0) % 1.0
            ctx.set_source_rgba(0.6, 0.6, 0.62, 0.3 * (1 - k)); ctx.new_sub_path()
            ctx.arc(40 * math.sin(q * 1.7 + t * 0.5), -300 - k * 560, 40 + 110 * k, 0, 6.3); ctx.fill()
    ctx.restore()


def ins_vi_chay(ctx, t, o):
    """Chiếc ví da sém mép và mảnh giấy tờ tùy thân cháy dở trong túi niêm phong vật chứng (không chữ, không ảnh)."""
    ve.ins_backdrop(ctx, 'desk')
    ctx.save(); ctx.translate(540, 780)
    s = 1.0 + 0.04 * min(1.0, t / 4.0); ctx.scale(s, s); ctx.rotate(-0.05)
    ve.rr(ctx, -340, -380, 680, 760, 24); ve.fs(ctx, (200, 206, 210), ve.OUT, 5, a=0.28)
    ve.box(ctx, -340, -380, 680, 58, (170, 40, 36), ve.OUT, 4)
    ctx.save(); ctx.translate(-40, -60); ctx.rotate(-0.08)
    ve.rr(ctx, -230, -150, 460, 300, 30); ve.fs(ctx, (92, 58, 36), ve.OUT, 6)
    ve.line(ctx, 0, -150, 0, 150, (50, 32, 22), 6)
    ve.poly(ctx, [(-230, 60), (-160, 120), (-200, 150), (-230, 150)], (22, 18, 16), None)
    ve.poly(ctx, [(150, -150), (230, -150), (230, -70), (190, -110)], (22, 18, 16), None)
    ctx.restore()
    ctx.save(); ctx.translate(120, 210); ctx.rotate(0.12)
    ve.poly(ctx, [(-150, -80), (130, -90), (150, 70), (20, 95), (-60, 60), (-150, 80)], (214, 204, 176), ve.OUT, 4)
    ve.poly(ctx, [(20, 95), (150, 70), (150, 100), (10, 120)], (40, 34, 30), None)
    ve.box(ctx, -120, -55, 90, 110, (170, 164, 150), None)
    for q in range(3):
        ve.line(ctx, -10, -40 + q * 34, 100 - q * 20, -40 + q * 34, (140, 132, 116), 6)
    ctx.restore()
    k = min(1.0, t / 1.2)
    ctx.save(); ctx.translate(120, 210); ctx.scale(1.0, 0.7); ctx.arc(0, 0, 210, 0, 6.3 * k); ctx.restore()
    ctx.set_source_rgba(0.98, 0.8, 0.2, 0.95); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()


def ins_cam_quay(ctx, t, o):
    """Màn hình camera an ninh cửa hàng điện thoại nhìn chéo từ trên: quầy kính, tủ máy, một khách đứng trước quầy (bóng tối, không rõ mặt)
    đưa chiếc điện thoại, người bán phía sau quầy."""
    ve.ins_backdrop(ctx, 'dark')
    ctx.save(); ctx.translate(540, 780)
    ve.rr(ctx, -440, -380, 880, 640, 26); ve.fs(ctx, (26, 28, 32), ve.OUT, 7)
    ve.rr(ctx, -410, -350, 820, 520, 10); ve.fs(ctx, (78, 82, 84), None)
    ve.box(ctx, -410, -350, 820, 150, (96, 100, 104), None)  # tường sau + tủ
    for q in range(8):
        ve.box(ctx, -390 + q * 100, -330, 80, 110, (60, 66, 72), (120, 126, 130), 2)
        ve.box(ctx, -370 + q * 100, -300, 40, 60, (30, 34, 38), None)
    ve.poly(ctx, [(-300, -40), (300, -40), (340, 60), (-340, 60)], (150, 160, 166), (200, 206, 210), 3)  # quầy kính
    ve.box(ctx, -340, 60, 680, 50, (66, 70, 74), None)
    ctx.save(); ctx.translate(80, -110)  # người bán sau quầy
    ve.circ(ctx, 0, -40, 26, (60, 62, 66), None); ve.rr(ctx, -40, -14, 80, 90, 18); ve.fs(ctx, (70, 90, 110), None); ctx.restore()
    k = min(1.0, t / 1.6)
    ctx.save(); ctx.translate(-120, 150)  # khách đứng trước quầy (nhìn từ sau lưng)
    ve.circ(ctx, 0, -120, 30, (36, 38, 42), None); ve.rr(ctx, -46, -92, 92, 130, 20); ve.fs(ctx, (30, 32, 36), None)
    ve.line(ctx, 30, -70, 70 + 40 * k, -130 - 40 * k, (30, 32, 36), 18)
    ve.rr(ctx, 70 + 40 * k, -160 - 40 * k, 26, 44, 6); ve.fs(ctx, (180, 200, 220), None)
    ctx.restore()
    yy = -350 + (t * 240) % 520
    ve.line(ctx, -410, yy, 410, yy, (150, 220, 200), 3, 0.25)
    ve.circ(ctx, 380, -324, 10, (220, 40, 34) if int(t * 2) % 2 == 0 else (90, 30, 30), None)
    ve.box(ctx, -410, 186, 820, 54, (16, 18, 22), (70, 74, 80), 3)
    ctx.restore()


def ins_ban_do_hp(ctx, t, o):
    """Bản đồ miền Bắc giản lược (không chữ): bờ biển phía đông, ba điểm Hải Phòng (giữa), Móng Cái (đông bắc), Sơn La (tây).
    popts mode 'hp' (chỉ điểm Hải Phòng nhấp nháy) | 'mc' (đường đỏ từ Hải Phòng vươn về Móng Cái, dấu hỏi) | 'sl' (đường xe chạy từ
    Móng Cái qua Hải Phòng lên Sơn La)."""
    ve.ins_backdrop(ctx, 'desk')
    ctx.save(); ctx.translate(540, 770)
    ve.box(ctx, -400, -440, 800, 880, (206, 202, 184), ve.OUT, 6)
    ctx.move_to(400, -440); ctx.line_to(400, 440); ctx.line_to(60, 440); ctx.curve_to(120, 260, 150, 140, 210, 40)
    ctx.curve_to(270, -60, 300, -200, 400, -300); ctx.close_path(); ve.fs(ctx, (150, 182, 198), None)  # biển
    for q in range(6):
        ve.line(ctx, -400, -380 + q * 140, 120, -400 + q * 150, (186, 182, 162), 3)
    for q in range(5):  # núi phía tây
        ve.poly(ctx, [(-380 + q * 60, -200 + q * 30), (-330 + q * 60, -290 + q * 30), (-280 + q * 60, -200 + q * 30)], (170, 166, 140), None)
    HP, MC, SL = (150, 90), (330, -250), (-300, -60)
    mode = o.get('mode', 'hp')
    red = (176, 40, 36)
    if mode == 'mc':
        k = ve.ease(min(1.0, t / 2.0))
        ve.line(ctx, HP[0], HP[1], HP[0] + (MC[0] - HP[0]) * k, HP[1] + (MC[1] - HP[1]) * k, red, 9)
    elif mode == 'sl':
        ve.line(ctx, MC[0], MC[1], HP[0], HP[1], (120, 110, 100), 7)
        k = ve.ease(min(1.0, t / 2.4))
        ve.line(ctx, HP[0], HP[1], HP[0] + (SL[0] - HP[0]) * k, HP[1] + (SL[1] - HP[1]) * k, red, 10)
        bx, by = HP[0] + (SL[0] - HP[0]) * k, HP[1] + (SL[1] - HP[1]) * k
        ve.rr(ctx, bx - 30, by - 14, 60, 28, 8); ve.fs(ctx, (230, 230, 226), ve.OUT, 3)
    for (x, y), on in ((HP, True), (MC, mode in ('mc', 'sl')), (SL, mode == 'sl')):
        if on:
            pul = 1.0 + 0.25 * abs(math.sin(t * 3)) if (x, y) == (HP if mode == 'hp' else (MC if mode == 'mc' else SL)) else 1.0
            ve.circ(ctx, x, y, 22 * pul, red, ve.OUT, 4)
    ctx.restore()


ve.INSERTS.update({'thung_phuy': ins_thung_phuy, 'vi_chay': ins_vi_chay, 'cam_quay': ins_cam_quay, 'ban_do_hp': ins_ban_do_hp})


# ------------------------------------------------------------------ 28/12: vụ đốt lán đêm giao thừa (Sóc Sơn)
def ins_duong_tho(ctx, t, o):
    """Sơ đồ pháp y giản lược (không chữ, không cơ thể người thật): khí quản + hai phế quản như cây ống trên nền giấy.
    popts mode 'so' (hai sơ đồ cạnh nhau: trái có muội, phải sạch) | 'khoi' (một sơ đồ, muội đen bám dần + giọt máu đỏ hồng) |
    'sach' (một sơ đồ sạch, giọt máu đỏ sẫm bình thường, khoanh vàng)."""
    ve.ins_backdrop(ctx, 'desk')
    mode = o.get('mode', 'so')
    ctx.save(); ctx.translate(540, 780)
    ve.box(ctx, -400, -430, 800, 860, (226, 222, 206), ve.OUT, 6)
    for q in range(10):
        ve.line(ctx, -380, -400 + q * 86, 380, -400 + q * 86, (204, 200, 184), 2)

    def tree(cx, cy, sc, soot):
        ctx.save(); ctx.translate(cx, cy); ctx.scale(sc, sc)
        wall, inner = (196, 120, 116), (238, 196, 190)
        ve.rr(ctx, -42, -300, 84, 300, 30); ve.fs(ctx, wall, ve.OUT, 5)
        for q in range(7):
            ve.line(ctx, -40, -280 + q * 40, 40, -280 + q * 40, (170, 96, 92), 4)
        for sgn in (-1, 1):
            ctx.save(); ctx.rotate(sgn * 0.6)
            ve.rr(ctx, -34, -20, 68, 230, 26); ve.fs(ctx, wall, ve.OUT, 5)
            ctx.restore()
        ve.rr(ctx, -18, -296, 36, 296, 16); ve.fs(ctx, inner, None)
        if soot > 0:
            import random
            r = random.Random(7)
            for q in range(int(40 * soot)):
                yy = -290 + r.uniform(0, 1) ** 0.7 * 300
                ctx.set_source_rgba(0.06, 0.05, 0.05, 0.75); ctx.new_sub_path()
                ctx.arc(r.uniform(-16, 16), yy, r.uniform(3, 9), 0, 6.3); ctx.fill()
        ctx.restore()

    def drop(cx, cy, col, ring=False):
        ctx.move_to(cx, cy - 70); ctx.curve_to(cx + 50, cy - 10, cx + 46, cy + 46, cx, cy + 50)
        ctx.curve_to(cx - 46, cy + 46, cx - 50, cy - 10, cx, cy - 70); ve.fs(ctx, col, ve.OUT, 5)
        if ring:
            k = min(1.0, t / 1.2)
            ctx.new_sub_path(); ctx.arc(cx, cy, 90, 0, 6.3 * k)
            ctx.set_source_rgba(0.98, 0.8, 0.2, 0.95); ctx.set_line_width(8); ctx.stroke()

    if mode == 'so':
        tree(-190, 80, 0.85, 1.0); tree(190, 80, 0.85, 0.0)
        drop(-190, 300, (232, 70, 96)); drop(190, 300, (120, 20, 24))
        k = min(1.0, t / 1.0)
        ve.line(ctx, 0, -360, 0, -360 + 720 * k, (120, 110, 96), 4)
    elif mode == 'khoi':
        tree(-60, 60, 1.05, min(1.0, 0.2 + t / 2.5))
        drop(250, 200, (232, 70, 96))
        for q in range(6):  # khói bay vào miệng ống
            k = (t * 0.35 + q / 6.0) % 1.0
            ctx.set_source_rgba(0.3, 0.3, 0.32, 0.45 * (1 - k)); ctx.new_sub_path()
            ctx.arc(-60 + 30 * math.sin(q * 2.1), -420 + k * 120, 30 + 20 * k, 0, 6.3); ctx.fill()
    else:
        tree(-60, 60, 1.05, 0.0)
        drop(250, 200, (120, 20, 24), ring=True)
        k = min(1.0, t / 1.2)
        ctx.new_sub_path(); ctx.arc(-60, -120, 170, 0, 6.3 * k)
        ctx.set_source_rgba(0.98, 0.8, 0.2, 0.95); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()


def ins_cam_lang(ctx, t, o):
    """Màn hình camera an ninh của một nhà dân nhìn ra đường bê tông làng ban đêm (ảnh hồng ngoại xám xanh): cột điện, bờ ruộng,
    xa xa đốm đèn của một chiếc lán giữa đồng; một bóng người (không rõ mặt) dắt xe đạp đi qua khung hình."""
    ve.ins_backdrop(ctx, 'dark')
    ctx.save(); ctx.translate(540, 780)
    ve.rr(ctx, -440, -380, 880, 640, 26); ve.fs(ctx, (26, 28, 32), ve.OUT, 7)
    ve.rr(ctx, -410, -350, 820, 520, 10); ve.fs(ctx, (52, 64, 66), None)
    ve.box(ctx, -410, -350, 820, 210, (34, 42, 46), None)               # trời đêm
    ve.poly(ctx, [(-410, -140), (410, -150), (410, 170), (-410, 170)], (60, 74, 70), None)  # ruộng
    for q in range(7):
        ve.line(ctx, -410, -120 + q * 40, 410, -128 + q * 42, (70, 86, 80), 3)
    for q in range(9):  # lũy tre xa
        ve.circ(ctx, -380 + q * 95, -150, 46, (40, 50, 48), None)
    ve.circ(ctx, 230, -128, 9, (250, 236, 180), None)                  # đèn lán xa
    rg = cairo.RadialGradient(230, -128, 2, 230, -128, 60)
    rg.add_color_stop_rgba(0, 1, 0.95, 0.7, 0.5); rg.add_color_stop_rgba(1, 1, 0.9, 0.6, 0)
    ctx.arc(230, -128, 60, 0, 6.3); ctx.set_source(rg); ctx.fill()
    ve.poly(ctx, [(-410, 60), (410, 20), (410, 110), (-410, 170)], (96, 104, 100), None)   # đường bê tông
    ve.line(ctx, -300, -350, -280, 120, (24, 28, 30), 12)               # cột điện
    k = (t * 0.12) % 1.0
    px = -330 + 640 * k
    py = 90 - 40 * k
    ctx.save(); ctx.translate(px, py)                                    # bóng người dắt xe đạp
    for wx in (-40, 50):
        ctx.new_sub_path(); ctx.arc(wx, 0, 26, 0, 6.3); ctx.set_source_rgb(0.1, 0.11, 0.12); ctx.set_line_width(5); ctx.stroke()
    ve.line(ctx, -40, 0, 10, -36, (20, 22, 24), 6); ve.line(ctx, 10, -36, 50, 0, (20, 22, 24), 6)
    ve.circ(ctx, -10, -118, 18, (22, 24, 26), None)
    ve.rr(ctx, -34, -100, 48, 80, 14); ve.fs(ctx, (22, 24, 26), None)
    ve.line(ctx, -18, -20, -30, 20, (22, 24, 26), 12); ve.line(ctx, 2, -20, 10, 22, (22, 24, 26), 12)
    ctx.restore()
    yy = -350 + (t * 240) % 520
    ve.line(ctx, -410, yy, 410, yy, (150, 220, 200), 3, 0.25)
    ve.circ(ctx, 380, -324, 10, (220, 40, 34) if int(t * 2) % 2 == 0 else (90, 30, 30), None)
    ve.box(ctx, -410, 186, 820, 54, (16, 18, 22), (70, 74, 80), 3)
    for q in range(6):
        ve.box(ctx, -390 + q * 40, 200, 26, 26, (60, 64, 70), None)
    ctx.restore()


ve.INSERTS.update({'duong_tho': ins_duong_tho, 'cam_lang': ins_cam_lang})


# ------------------------------------------------------------------ khung 3D
_CACHE = {}


def load3d(k):
    if k in _CACHE:
        return _CACHE[k]
    fp = os.path.join(F3D, f'f_{k:05d}.jpg'); mp = os.path.join(F3D, f'm_{k:05d}.json')
    if not (os.path.exists(fp) and os.path.exists(mp)):
        return None
    im = Image.open(fp).convert('RGB').resize((W, H), Image.BICUBIC)
    meta = json.load(open(mp))
    if len(_CACHE) > 6:
        _CACHE.pop(next(iter(_CACHE)))
    _CACHE[k] = (np.asarray(im, np.float32), meta)
    return _CACHE[k]


def project(meta, p):
    M = meta['M']
    x = M[0][0] * p[0] + M[0][1] * p[1] + M[0][2] * p[2] + M[0][3]
    y = M[1][0] * p[0] + M[1][1] * p[1] + M[1][2] * p[2] + M[1][3]
    z = M[2][0] * p[0] + M[2][1] * p[1] + M[2][2] * p[2] + M[2][3]
    if z > -0.05:
        return None
    f = meta['fpx']
    return (540 + f * x / -z, 960 - f * y / -z, -z)


def stand(meta, x2d, y2d):
    """điểm chân nhân vật 2D (x, y theo hệ 1080x1920 của máy 2D) -> (sx, sy, tỉ lệ) trên khung 3D."""
    o = meta['o']
    dy = (ve.FEET - y2d) / 70.0 * 1.2
    P = (o[0] + (x2d - 540) / meta['xs'], o[1] + meta['stage_y'] + dy, meta['floor_z'])
    a = project(meta, P)
    b = project(meta, (P[0], P[1], P[2] + MAN_H))
    if not a or not b:
        return None
    return a[0], a[1], (a[1] - b[1]) / PUP_H


def frame3d(t, sc):
    """ảnh nền 3D (numpy) + meta nội suy giữa 2 khung 15 fps."""
    kf = t * FPS3D
    k = int(kf); fr = kf - k
    want = sc.get('i') if isinstance(sc, dict) else None
    ok = lambda X: X is not None and (want is None or X[1].get('scene') == want)
    A = load3d(k)
    if not ok(A):  # 25/12: khung đầu cảnh mới có thể còn thuộc cảnh trước -> tìm khung cùng cảnh gần nhất
        A0, A = A, None
        for d in range(1, 8):
            for kk in (k + d, k - d):
                X = load3d(kk)
                if ok(X):
                    A = X
                    break
            if A:
                break
        if A is None:
            A = A0
    if A is None:
        return None, None
    B = load3d(k + 1)
    if B is not None and B[1]['scene'] == A[1]['scene'] and fr > 0.02:
        img = A[0] * (1 - fr) + B[0] * fr
        return img, (A[1], B[1], fr)
    return A[0], (A[1], None, 0.0)


def stand_i(metas, x2d, y2d):
    a, b, fr = metas
    p = stand(a, x2d, y2d)
    if b is None or p is None:
        return p
    q = stand(b, x2d, y2d)
    if q is None:
        return p
    return tuple(p[i] * (1 - fr) + q[i] * fr for i in range(3))


def soft_shadow(ctx, x, y, s, lx):
    dx = -24 * s if lx > x else 24 * s
    rg = cairo.RadialGradient(x + dx, y + 6 * s, 4, x + dx, y + 6 * s, 120 * s)
    rg.add_color_stop_rgba(0, 0, 0, 0, 0.5); rg.add_color_stop_rgba(0.6, 0, 0, 0, 0.22); rg.add_color_stop_rgba(1, 0, 0, 0, 0)
    ctx.save(); ctx.translate(x + dx, y + 6 * s); ctx.scale(1.0, 0.2); ctx.translate(-(x + dx), -(y + 6 * s))
    ctx.arc(x + dx, y + 6 * s, 120 * s, 0, 6.3); ctx.set_source(rg); ctx.fill()
    ctx.restore()


def smoke(ctx, x, y, s, t):
    import random
    rnd = random.Random(3)
    for i in range(14):
        ph = (t * 0.18 + i / 14.0) % 1.0
        px = x + (rnd.uniform(-40, 40) + ph * 120) * s
        py = y - ph * 900 * s
        r = (50 + ph * 220) * s
        rg = cairo.RadialGradient(px, py, 2, px, py, r)
        a = 0.5 * (1 - ph) * min(1.0, ph * 5)
        rg.add_color_stop_rgba(0, 0.62, 0.62, 0.64, a); rg.add_color_stop_rgba(1, 0.55, 0.55, 0.58, 0)
        ctx.arc(px, py, r, 0, 6.3); ctx.set_source(rg); ctx.fill()


def glow(ctx, x, y, s, t):
    fl = 0.85 + 0.15 * math.sin(t * 13) * math.sin(t * 7.3)
    rg = cairo.RadialGradient(x, y, 10, x, y, 520 * s)
    rg.add_color_stop_rgba(0, 1, 0.62, 0.2, 0.55 * fl); rg.add_color_stop_rgba(0.4, 1, 0.4, 0.1, 0.22 * fl); rg.add_color_stop_rgba(1, 1, 0.3, 0.05, 0)
    ctx.arc(x, y, 520 * s, 0, 6.3); ctx.set_source(rg); ctx.fill()


def draw_people(ctx, sc, metas, lt, dur, lx):
    items = []
    for ex in sc.get('extras') or []:
        items.append((ex, True))
    for c in sc.get('cast') or []:
        items.append((c, False))
    placed = []
    for c, is_ex in items:
        act = c.get('act', 'wait')
        x = c.get('x', 540)
        first = act.split('>')[0]
        if first in ('walk', 'run', 'sneak', 'flee', 'ride') and c.get('from') is not None:
            nseg = len(act.split('>'))
            k = ve.ease(lt / max(0.4, (dur / nseg) * 0.9))
            x = c['from'] + (x - c['from']) * k
        if first == 'exit' and c.get('to_x') is not None:
            k = ve.ease(lt / max(0.4, dur * 0.85))
            x = x + (c['to_x'] - x) * k
        y = c.get('y', ve.FEET - 70 if is_ex else ve.FEET)
        if c.get('fix'):  # 30/12: người dẫn trên sa bàn/sơ đồ – vẽ thẳng lên màn hình, tỉ lệ cố định
            placed.append((9999, (x, c.get('fy', 1180), float(c['fix'])), c, act, 1.0, is_ex))
            continue
        p = stand_i(metas, x, y)
        if p is None:
            continue
        srel = c.get('s', 0.72 if is_ex else 1.0) / (0.72 if is_ex else 1.0)
        placed.append((p[1], p, c, act, srel, is_ex))
    names = []
    for _, (sx, sy, sc_), c, act, srel, is_ex in sorted(placed, key=lambda q: q[0]):
        s = sc_ * srel
        if s <= 0.05 or sx < -300 or sx > W + 300:
            continue
        soft_shadow(ctx, sx, sy, s, lx)
        face = c.get('face', 1)
        yy = sy
        if c.get('ride') == 'dap':
            ve.bicycle(ctx, sx, sy, s * 0.95, face, lt)
            yy = sy - 120 * s
        elif c.get('ride'):
            ve.motorbike(ctx, sx, sy, s * 0.9, tuple(c.get('bike', (60, 60, 66))), face)
            yy = sy - 150 * s
        top = ve.puppet(ctx, sx, yy, c.get('who', 'canbo'), 'ride' if c.get('ride') else act,
                        lt + (c.get('x', 0) / 300.0 if is_ex else 0), dur, face, s)
        if c.get('name') and not is_ex:
            names.append((top[0], top[1], c['name']))
    return names


def make_frame(spec, scenes, t, end_at, total):
    if t >= end_at:
        return cck.make_frame(spec, scenes, t, end_at, total)
    i = 0
    for j, sc in enumerate(scenes):
        if sc['t0'] <= t:
            i = j
    sc = scenes[i]
    if sc.get('type', 'stage') != 'stage':
        return cck.make_frame(spec, scenes, t, end_at, total)
    img3, metas = frame3d(t, dict(sc, i=i))
    if img3 is None:
        print(f'  thieu khung 3D t={t:.2f} -> may 2D', flush=True)
        return cck.make_frame(spec, scenes, t, end_at, total)
    sc['_idx'] = i
    c0 = scenes[sc['chain']]['t0']
    lt = t - c0
    chain_end = sc['t1']
    for j in range(i + 1, len(scenes)):
        if scenes[j]['chain'] == sc['chain']:
            chain_end = scenes[j]['t1']
        else:
            break
    dur = max(0.8, chain_end - c0)
    ox = oy = 0
    if sc.get('shake'):
        bt = t - sc['t0']
        if bt < 0.9:
            amp = float(sc['shake']) * 9 * (1 - bt / 0.9)
            ox, oy = amp * math.sin(bt * 70), amp * math.cos(bt * 53)
    a = np.clip(img3, 0, 255).astype(np.uint8)
    bgra = np.dstack([a[:, :, 2], a[:, :, 1], a[:, :, 0], np.full(a.shape[:2], 255, np.uint8)]).copy()
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(surf)
    ctx.set_source_rgb(0.03, 0.03, 0.04); ctx.paint()
    src = cairo.ImageSurface.create_for_data(memoryview(bgra), cairo.FORMAT_RGB24, W, H, W * 4)
    ctx.save(); ctx.translate(ox, oy)
    ctx.set_source_surface(src, 0, 0); ctx.paint()
    m = metas[0]
    o = m['o']
    lp = project(m, m['light'])
    if lp is None or not (-600 < lp[0] < W + 600 and -900 < lp[1] < H):
        lp = (540 if m['kind'] != 'sun' else 900, 0 if m['kind'] != 'sun' else 300, 1)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    names = draw_people(ctx, sc, metas, lt, dur, lp[0])
    ctx.restore()
    sc2 = dict(sc); sc2['light'] = (lp[0], lp[1], m['kind'])
    xf = cck.Xf(540, 960, 1.0, 0, 0)
    cck.light_overlay(ctx, sc2, xf, m['bg'], t)
    if m.get('dark'):
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.02, 0.04, 0.1, 0.12); ctx.fill()
    opts = sc.get('opts') or {}
    for h in m.get('hot') or []:
        hp = project(m, h)
        if hp:
            hs = stand(m, 540, ve.FEET)
            ss = hs[2] if hs else 0.8
            if opts.get('glow'):
                glow(ctx, hp[0] + ox, hp[1] + oy, ss, t)
            if opts.get('smoke'):
                smoke(ctx, hp[0] + ox, hp[1] - 40 * ss + oy, ss, t)
    if opts.get('rain'):
        rain(ctx, t)
    cck.dust(ctx, t)
    cck.post(ctx)
    surf.flush()
    img = Image.frombuffer('RGBA', (W, H), bytes(surf.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB')
    first_shot_end = max(s_['t1'] for s_ in scenes if s_['shot'] == 0)
    title_on = t < min(9.0, first_shot_end)
    sc['_sub_on'] = True
    return cck.overlay(img, sc, t, lt, spec, xf, names, title_on, None)


def sample_t(sc):
    return min(sc['t0'] + 1.7, (sc['t0'] + sc['t1']) / 2 if sc['t1'] - sc['t0'] < 2.2 else sc['t0'] + 1.7)



# ------------------------------------------------------------------ 29/12: két sắt bị cạy (tập thử Hoàng Mai)
def ins_ket_sat(ctx, t, o):
    """Cận chiếc két sắt sẫm màu dưới ánh đèn bàn: cửa két đóng, núm số, tay nắm cong gãy, vết cạy trầy ở mép cửa, khoanh đỏ vết cạy hiện dần.
    popts mode 'cay' (mặc định) – không vẽ gì khác."""
    ve.ins_backdrop(ctx, 'dark')
    ve.vgrad(ctx, -400, -400, 1880, 2700, (46, 48, 52), (14, 15, 18))
    ctx.save(); ctx.translate(540, 800)
    s = 1.0 + 0.06 * min(1.0, t / 6.0); ctx.scale(s, s)
    ctx.save(); ctx.scale(1.0, 0.22); ctx.arc(0, 2050, 420, 0, 6.3); ctx.restore(); ctx.set_source_rgba(0, 0, 0, 0.55); ctx.fill()
    ve.rr(ctx, -330, -400, 660, 820, 26); ve.fs(ctx, (52, 64, 58), ve.OUT, 8)
    ve.rr(ctx, -290, -360, 580, 740, 16); ve.fs(ctx, (60, 74, 66), ve.OUT, 5)
    for q in range(6):
        ve.line(ctx, -280, -340 + q * 130, 280, -330 + q * 130, (74, 88, 80), 3, 0.35)
    # núm số
    ve.circ(ctx, -40, -120, 92, (140, 142, 136), ve.OUT, 6)
    ve.circ(ctx, -40, -120, 62, (176, 178, 170), ve.OUT, 4)
    for q in range(24):
        a = q / 24 * 6.283
        ve.line(ctx, -40 + 70 * math.cos(a), -120 + 70 * math.sin(a), -40 + 84 * math.cos(a), -120 + 84 * math.sin(a), (40, 40, 40), 3)
    # tay nắm cong gãy
    ctx.save(); ctx.translate(140, 60); ctx.rotate(0.9)
    ve.rr(ctx, -16, -10, 32, 160, 12); ve.fs(ctx, (150, 150, 144), ve.OUT, 5)
    ctx.restore()
    ve.circ(ctx, 140, 60, 28, (120, 120, 116), ve.OUT, 5)
    # vết cạy ở mép cửa
    for q in range(7):
        y = 120 + q * 26
        ve.line(ctx, 260, y, 300 - (q % 3) * 14, y + 14, (196, 190, 170), 4, 0.8)
    ve.line(ctx, 286, 100, 296, 330, (18, 18, 18), 5)
    k = ve.ease((t - 0.6) / 1.2)
    if k > 0:
        ctx.save(); ve.setc(ctx, (200, 40, 34)); ctx.set_line_width(9)
        ctx.new_sub_path(); ctx.arc(240, 170, 120, -1.6, -1.6 + 6.283 * k); ctx.stroke(); ctx.restore()
    ctx.restore()


ve.INSERTS.update({'ket_sat': ins_ket_sat})

# ------------------------------------------------------------------ 29/12 (2): insert cho vụ ketsathm phần 2
def _bag(ctx):
    ve.rr(ctx, -340, -400, 680, 800, 24); ve.fs(ctx, (200, 206, 210), ve.OUT, 5, a=0.28)
    ve.box(ctx, -340, -400, 680, 58, (170, 40, 36), ve.OUT, 4)
    for q in range(3):
        ve.line(ctx, -300, -320 + q * 18, 300, -320 + q * 18, (230, 234, 236), 2, 0.3)


def ins_dau_loc(ctx, t, o):
    """Một đầu lọc thuốc lá trong túi niêm phong vật chứng, thẻ số vật chứng, khoanh vàng hiện dần (không chữ)."""
    ve.ins_backdrop(ctx, 'desk')
    ctx.save(); ctx.translate(540, 780)
    s = 1.0 + 0.05 * min(1.0, t / 5.0); ctx.scale(s, s); ctx.rotate(0.04)
    _bag(ctx)
    ctx.save(); ctx.translate(0, 40); ctx.rotate(-0.35)
    ve.rr(ctx, -150, -34, 190, 68, 30); ve.fs(ctx, (214, 150, 72), ve.OUT, 5)
    for q in range(9):
        ve.circ(ctx, -130 + q * 20, -12 + (q % 3) * 12, 4, (176, 110, 50), None)
    ve.rr(ctx, 40, -34, 70, 68, 14); ve.fs(ctx, (236, 232, 222), ve.OUT, 5)
    ve.poly(ctx, [(110, -34), (150, -40), (160, 0), (150, 40), (110, 34)], (70, 62, 56), ve.OUT, 4)
    ctx.restore()
    ve.box(ctx, 150, 220, 140, 110, (236, 220, 120), ve.OUT, 4)
    ve.line(ctx, 175, 255, 265, 255, (90, 80, 40), 6); ve.line(ctx, 175, 290, 240, 290, (90, 80, 40), 6)
    k = min(1.0, t / 1.2)
    ctx.save(); ctx.translate(-10, 40); ctx.scale(1.0, 0.62); ctx.arc(0, 0, 230, 0, 6.3 * k); ctx.restore()
    ctx.set_source_rgba(0.98, 0.8, 0.2, 0.95); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()


def ins_xa_beng(ctx, t, o):
    """Thanh xà beng sắt nằm chéo trong túi vật chứng dài, hai que tăm bông lấy mẫu + ống nghiệm cạnh bên; popts swab (mặc định True)."""
    ve.ins_backdrop(ctx, 'desk')
    ctx.save(); ctx.translate(540, 780)
    s = 1.0 + 0.04 * min(1.0, t / 5.0); ctx.scale(s, s)
    _bag(ctx)
    ctx.save(); ctx.rotate(-0.62)
    ve.rr(ctx, -360, -16, 640, 32, 14); ve.fs(ctx, (70, 74, 78), ve.OUT, 5)
    ve.line(ctx, -340, -6, 260, -6, (130, 136, 140), 4, 0.6)
    ve.poly(ctx, [(280, -16), (330, -50), (372, -30), (330, 0), (300, 16)], (66, 70, 74), ve.OUT, 5)
    ve.poly(ctx, [(-360, -16), (-404, -6), (-404, 6), (-360, 16)], (66, 70, 74), ve.OUT, 4)
    ctx.restore()
    if o.get('swab', True):
        for q, (x, y) in enumerate(((180, 190), (230, 220))):
            ctx.save(); ctx.translate(x, y); ctx.rotate(0.3 + q * 0.12)
            ve.line(ctx, 0, -110, 0, 90, (236, 230, 214), 7)
            ve.rr(ctx, -12, -150, 24, 46, 12); ve.fs(ctx, (250, 250, 246), ve.OUT, 3)
            ctx.restore()
        ve.rr(ctx, -270, 170, 70, 190, 20); ve.fs(ctx, (190, 214, 230), ve.OUT, 4, a=0.6)
        ve.box(ctx, -270, 170, 70, 40, (60, 120, 170), ve.OUT, 3)
    k = min(1.0, t / 1.2)
    ctx.save(); ctx.translate(150, -120); ctx.scale(1.0, 0.8); ctx.arc(0, 0, 120, 0, 6.3 * k); ctx.restore()
    ctx.set_source_rgba(0.98, 0.8, 0.2, 0.95); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()


def ins_moc_tg(ctx, t, o):
    """Dòng thời gian dọc trên giấy hồ sơ: n mốc (popts n, mặc định 5), mốc k (popts k) đỏ phát sáng, các mốc trước đã đi qua (vàng). Không chữ."""
    ve.ins_backdrop(ctx, 'desk')
    n = int(o.get('n', 5)); k = int(o.get('k', 0))
    ctx.save(); ctx.translate(540, 780); ctx.rotate(-0.02)
    ve.box(ctx, -300, -420, 600, 840, (236, 232, 218), ve.OUT, 5)
    y0, y1 = -330, 330
    ve.line(ctx, -120, y0, -120, y1, (120, 116, 108), 8)
    for i in range(n):
        y = y0 + (y1 - y0) * i / max(1, n - 1)
        if i < k:
            col = (210, 170, 60)
        elif i == k:
            col = (200, 40, 34)
        else:
            col = (190, 186, 176)
        if i == k:
            g = 0.5 + 0.5 * math.sin(t * 4)
            ve.circ(ctx, -120, y, 46 + 8 * g, (240, 120, 100), None)
        ve.circ(ctx, -120, y, 32, col, ve.OUT, 5)
        for q in range(2):
            ve.line(ctx, -50, y - 14 + q * 30, 220 - q * 70, y - 14 + q * 30, (150, 146, 136) if i != k else (110, 60, 50), 7)
    if k > 0:
        kk = min(1.0, t / 1.0)
        yk = y0 + (y1 - y0) * (k - 1 + kk) / max(1, n - 1)
        ve.line(ctx, -120, y0, -120, yk, (200, 40, 34), 8)
    ctx.restore()


ve.INSERTS.update({'dau_loc': ins_dau_loc, 'xa_beng': ins_xa_beng, 'moc_tg': ins_moc_tg})




# ------------------------------------------------------------------ 30/12: vật chứng 2D vụ hồ điều hòa (tiengho)
def ins_khoa_xe(ctx, t, o):
    """Cận ổ khóa xe tay ga trên thân xe ướt nước mưa: lỗ chìa TRỐNG (không có chìa), vòng khoanh vàng; giọt nước lăn."""
    import random
    ve.ins_backdrop(ctx, 'dark')
    ctx.save(); ctx.translate(540, 780)
    ve.vgrad(ctx, -460, -420, 920, 840, (40, 44, 52), (16, 18, 22))
    ve.box(ctx, -420, -380, 840, 760, (30, 33, 40), ve.OUT, 6, r=60)
    ctx.arc(0, 0, 210, 0, 6.3); ve.fs(ctx, (70, 74, 82), ve.OUT, 7)
    ctx.arc(0, 0, 150, 0, 6.3); ve.fs(ctx, (120, 124, 130), ve.OUT, 6)
    ve.box(ctx, -22, -80, 44, 160, (14, 14, 16), ve.OUT, 4, r=10)  # lỗ chìa trống
    for a, lab in ((-2.3, 0), (-1.6, 1), (-0.9, 2)):
        ve.circ(ctx, 185 * math.cos(a), 185 * math.sin(a), 12, (200, 200, 196), ve.OUT, 3)
    rnd = random.Random(4)
    for q in range(18):
        x = rnd.uniform(-400, 400); y = (rnd.uniform(-380, 380) + t * 90 * rnd.uniform(0.5, 1.5)) % 760 - 380
        ctx.save(); ctx.translate(x, y); ctx.scale(0.6, 1.0); ctx.arc(0, 0, rnd.uniform(6, 12), 0, 6.3); ctx.restore()
        ctx.set_source_rgba(0.75, 0.82, 0.9, 0.5); ctx.fill()
    k = min(1.0, t / 1.2)
    ctx.arc(0, 0, 250, -1.57, -1.57 + 6.3 * k); ctx.set_source_rgba(0.98, 0.8, 0.2, 0.95); ctx.set_line_width(10); ctx.stroke()
    ctx.restore()


def ins_mu_vo(ctx, t, o):
    """Mũ bảo hiểm nứt vỡ nằm trên cỏ ướt, khoanh vàng vật chứng, vết nứt vẽ dần. Không thấy gì khác."""
    import random
    ve.ins_backdrop(ctx, 'desk')
    ve.vgrad(ctx, -400, -400, 1880, 2700, (34, 52, 36), (12, 20, 14))
    rnd = random.Random(8)
    ctx.save(); ctx.translate(540, 800)
    s = 1.0 + 0.04 * min(1.0, t / 4.0); ctx.scale(s, s)
    for q in range(320):
        x = rnd.uniform(-520, 520); y = rnd.uniform(-420, 420)
        ve.line(ctx, x, y, x + rnd.uniform(-10, 10), y - rnd.uniform(26, 60), rnd.choice([(50, 84, 52), (36, 66, 40), (64, 98, 60)]), 4)
    ctx.save(); ctx.translate(-10, 20); ctx.rotate(0.12)
    ctx.save(); ctx.scale(1.25, 1.0); ctx.arc(0, 0, 160, math.pi, 2 * math.pi); ctx.restore()
    ctx.line_to(200, 10); ctx.line_to(-200, 10); ctx.close_path()
    ve.fs(ctx, (44, 54, 80), ve.OUT, 7)
    ve.box(ctx, -210, 2, 420, 28, (26, 28, 34), ve.OUT, 5, r=10)
    k = min(1.0, t / 1.4)
    pts = [(-60, -150), (-40, -110), (-70, -70), (-30, -30), (-55, 5)]
    n = max(2, int(len(pts) * k + 0.999))
    ctx.move_to(*pts[0])
    for p in pts[1:n]:
        ctx.line_to(*p)
    ctx.set_source_rgb(0.92, 0.92, 0.9); ctx.set_line_width(6); ctx.stroke()
    ctx.move_to(-40, -110); ctx.line_to(20, -90 + 0 * k); ctx.line_to(60, -60)
    ctx.set_source_rgba(0.92, 0.92, 0.9, k); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()
    for q in range(20):
        x = rnd.uniform(-300, 300); y = rnd.uniform(0, 80)
        ve.line(ctx, x, y + 40, x + rnd.uniform(-8, 8), y - 10, (56, 92, 56), 5)
    kk = min(1.0, t / 1.2)
    ctx.save(); ctx.scale(1.0, 0.55); ctx.arc(-10, 40, 320, 0, 6.3 * kk); ctx.restore()
    ctx.set_source_rgba(0.98, 0.8, 0.2, 0.95); ctx.set_line_width(9); ctx.stroke()
    ctx.restore()


def ins_mua_xoa(ctx, t, o):
    """Mặt cỏ/lối đi ướt dưới mưa: các vòng gợn nước, một vệt dấu giày mờ dần đi (rửa trôi)."""
    import random
    ve.ins_backdrop(ctx, 'dark')
    ve.vgrad(ctx, 0, 0, 1080, 1920, (34, 40, 48), (10, 12, 16))
    rnd = random.Random(12)
    ctx.save(); ctx.translate(540, 800)
    ve.box(ctx, -460, -420, 920, 840, (46, 50, 56), None, 0)
    for q in range(10):  # gạch lát
        ve.line(ctx, -460, -420 + q * 84, 460, -420 + q * 84, (36, 40, 46), 3)
    fade = max(0.0, 1.0 - t / 3.5)
    for i in range(4):  # dấu giày mờ dần
        x = -200 + i * 130; y = 200 - i * 120 + (i % 2) * 40
        ctx.save(); ctx.translate(x, y); ctx.rotate(-0.6); ctx.scale(0.45, 1.0)
        ctx.arc(0, 0, 70, 0, 6.3); ctx.restore()
        ctx.set_source_rgba(0.12, 0.1, 0.09, 0.75 * fade); ctx.fill()
    for q in range(40):
        ph = (t * 0.9 + rnd.random()) % 1.0
        x = rnd.uniform(-440, 440); y = rnd.uniform(-400, 400)
        ctx.save(); ctx.translate(x, y); ctx.scale(1.0, 0.4); ctx.arc(0, 0, 10 + ph * 70, 0, 6.3); ctx.restore()
        ctx.set_source_rgba(0.7, 0.78, 0.86, 0.5 * (1 - ph)); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()
    for q in range(90):  # vệt mưa
        x = (rnd.uniform(0, 1200) + t * 160) % 1200 - 60; y = (rnd.uniform(0, 1920) + t * 1700 * rnd.uniform(0.8, 1.2)) % 1920
        ve.line(ctx, x, y, x - 10, y + 60, (190, 200, 214), 2)


def ins_tieng_ho(ctx, t, o):
    """Màn sóng âm tối: đồng hồ số 03:00, dải sóng âm bùng lên 3 lần (ba tiếng hô), mưa mờ. Chữ trên thẻ 2D."""
    import random
    ve.ins_backdrop(ctx, 'dark')
    ctx.save(); ctx.translate(540, 780)
    ve.box(ctx, -440, -420, 880, 840, (14, 18, 24), ve.OUT, 6, r=26)
    ctx.select_font_face('IBM Plex Mono', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(130)
    ctx.set_source_rgb(0.9, 0.3, 0.25); ctx.move_to(-190, -200); ctx.show_text('03:00')
    rnd = random.Random(2)
    ctx.move_to(-400, 120)
    for i in range(161):
        x = -400 + i * 5
        tt = (i / 160.0) * 3.0
        burst = sum(math.exp(-((tt - c) ** 2) / 0.02) for c in (0.6, 1.4, 2.2)) * min(1.0, t / 1.0)
        a = 12 + 190 * burst * (0.6 + 0.4 * math.sin(i * 1.7 + t * 9))
        ctx.line_to(x, 120 + a * (1 if i % 2 else -1) * rnd.uniform(0.5, 1.0))
    ctx.set_source_rgb(0.95, 0.78, 0.3); ctx.set_line_width(4); ctx.stroke()
    px = -400 + 800 * min(1.0, (t % 3.0) / 3.0)
    ve.line(ctx, px, -60, px, 300, (230, 90, 70), 3)
    ctx.restore()
    for q in range(60):
        x = (rnd.uniform(0, 1200) + t * 120) % 1200 - 60; y = (rnd.uniform(0, 1920) + t * 1500) % 1920
        ctx.move_to(x, y); ctx.line_to(x - 8, y + 50); ctx.set_source_rgba(0.75, 0.8, 0.88, 0.25); ctx.set_line_width(2); ctx.stroke()


def ins_dt_tin(ctx, t, o):
    """Lòng bàn tay người xe ôm cầm một chiếc điện thoại cũ màn tắt (vật làm tin), chìa khóa xe máy + tờ tiền lẻ bên cạnh trên yên xe."""
    ve.ins_backdrop(ctx, 'desk')
    ctx.save(); ctx.translate(540, 800)
    ve.box(ctx, -460, -360, 920, 720, (36, 30, 28), ve.OUT, 6, r=120)  # yên xe
    ve.box(ctx, -440, -340, 880, 680, (44, 38, 34), None, 0, r=110)
    ve.poly(ctx, [(-260, 300), (-300, 60), (-250, -120), (180, -140), (260, -40), (250, 220), (120, 320)], (222, 176, 140), ve.OUT, 7)  # bàn tay
    for q in range(4):
        ve.box(ctx, -250 + q * 110, -230, 90, 150, (222, 176, 140), ve.OUT, 6, r=40)
    ctx.save(); ctx.rotate(-0.12 + 0.02 * math.sin(t * 1.5))
    ve.box(ctx, -110, -200, 220, 400, (30, 30, 34), ve.OUT, 7, r=28)
    ve.box(ctx, -88, -170, 176, 250, (12, 16, 22), None, 0, r=8)
    for r_ in range(3):
        for c in range(3):
            ve.circ(ctx, -55 + c * 55, 125 + r_ * 22, 8, (70, 72, 78), None)
    g = 0.5 + 0.5 * math.sin(t * 3)
    ctx.arc(0, 0, 250, 0, 6.3); ctx.set_source_rgba(0.98, 0.8, 0.2, 0.5 + 0.4 * g); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()
    ve.box(ctx, 230, 150, 170, 80, (120, 160, 120), ve.OUT, 4, r=6)  # tờ tiền lẻ
    ctx.restore()


def ins_so_luu(ctx, t, o):
    """Sổ đăng ký lưu trú nhà nghỉ mở trên quầy: các dòng kẻ chữ mờ, một dòng khoanh đỏ (popts hl) – không đọc được tên."""
    ve.ins_backdrop(ctx, 'desk')
    ctx.save(); ctx.translate(540, 790); ctx.rotate(-0.03)
    for sgn in (-1, 1):
        ve.box(ctx, (0 if sgn > 0 else -400), -440, 400, 880, (236, 230, 212), ve.OUT, 5)
    ve.line(ctx, 0, -440, 0, 440, (150, 140, 120), 6)
    for i in range(14):
        y = -380 + i * 56
        for sgn in (-1, 1):
            x0 = 30 if sgn > 0 else -370
            ve.line(ctx, x0, y, x0 + 340, y, (190, 184, 168), 2)
            if i < 12:
                L = 90 + (i * 37 % 120)
                ve.line(ctx, x0 + 10, y - 18, x0 + 10 + L, y - 18, (110, 116, 140), 6)
                ve.line(ctx, x0 + 150, y - 18, x0 + 150 + L * 0.8, y - 18, (110, 116, 140), 6)
    k = min(1.0, t / 1.2) if o.get('hl') else min(1.0, max(0.0, t - 0.6) / 1.2)
    y = -380 + 9 * 56 - 18
    ctx.save(); ctx.translate(200, y); ctx.scale(1.0, 0.28); ctx.arc(0, 0, 200, 0, 6.3 * k); ctx.restore()
    ctx.set_source_rgba(0.85, 0.12, 0.1, 0.95); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()


def ins_quan_tui(ctx, t, o):
    """Chiếc quần tối màu gấp trong túi vật chứng nilon, tem niêm phong vàng, một vùng vải được khoanh tròn (không vẽ máu)."""
    ve.ins_backdrop(ctx, 'dark')
    ctx.save(); ctx.translate(540, 790)
    ve.box(ctx, -360, -440, 720, 880, (200, 206, 212), ve.OUT, 6, r=24)
    ve.box(ctx, -340, -420, 680, 840, (180, 188, 196), None, 0, r=20)
    ve.box(ctx, -360, -440, 720, 70, (210, 60, 50), ve.OUT, 4, r=10)  # mép niêm phong
    ve.poly(ctx, [(-220, -300), (220, -300), (250, 330), (40, 330), (0, -40), (-40, 330), (-250, 330)], (38, 40, 46), ve.OUT, 6)
    ve.line(ctx, -200, -250, 200, -250, (60, 62, 70), 4)
    ve.box(ctx, 120, 240, 180, 110, (230, 190, 70), ve.OUT, 4, r=6)  # tem
    for q in range(3):
        ve.line(ctx, 140, 270 + q * 25, 280, 270 + q * 25, (120, 90, 30), 4)
    k = min(1.0, t / 1.2)
    ctx.arc(-120, 60, 90, -1.57, -1.57 + 6.3 * k); ctx.set_source_rgba(0.98, 0.8, 0.2, 0.95); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()


ve.INSERTS.update({'khoa_xe': ins_khoa_xe, 'mu_vo': ins_mu_vo, 'mua_xoa': ins_mua_xoa, 'tieng_ho': ins_tieng_ho, 'dt_tin': ins_dt_tin,
                   'so_luu': ins_so_luu, 'quan_tui': ins_quan_tui})


def rain(ctx, t, amt=1.0):
    """30/12: mưa đêm (opts rain) – vệt mưa xiên + màn hơi nước."""
    import random
    rnd = random.Random(21)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for q in range(int(170 * amt)):
        sp = rnd.uniform(0.8, 1.3)
        x = (rnd.uniform(0, 1300) + t * 220 * sp) % 1300 - 110
        y = (rnd.uniform(0, 2100) + t * 1900 * sp) % 2100 - 90
        L = 40 + 30 * sp
        ctx.move_to(x, y); ctx.line_to(x - L * 0.18, y + L)
        ctx.set_source_rgba(0.78, 0.84, 0.92, 0.22 + 0.12 * (sp - 0.8)); ctx.set_line_width(1.6 + sp); ctx.stroke()
    ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.5, 0.56, 0.64, 0.06); ctx.fill()

# ------------------------------------------------------------------ 29/12: nhịp đọc kiểu An Phá Án (spec pace='apa')
APA = dict(comma=float(os.environ.get('APA_COMMA', 0.2)), end=float(os.environ.get('APA_END', 0.33)),
           turn=float(os.environ.get('APA_TURN', 0.9)), open=float(os.environ.get('APA_OPEN', 1.05)), mark=float(os.environ.get('APA_MARK', 0.68)))


def apa_timeline(spec, scenes, dry):
    """Như cck.timeline nhưng gom cụm: cắt im lặng đầu/cuối sát hơn, nghỉ dấu phẩy ~0,1 s, cuối câu ~0,3 s, chuyển ý (hết shot hoặc
    [nghỉ ≥0,75] của W87) ~0,72 s, hết đoạn mở ~0,95 s (cộng phần đuôi/đầu đoạn giọng ≈ +0,08 s khi đo)."""
    if dry or not (spec.get('voice') or {}).get('voice_urls'):
        return cck.timeline(spec, scenes, dry)
    SR = cck.SR
    tempo = float(spec.get('tempo', 0.9))
    APA.update(spec.get('apa') or {})
    full = ' '.join(sc['text'] for sc in scenes)
    letters = cck.norm_letters(full)
    sent_pos, acc = [], 0
    for sc in scenes:
        sent_pos.append(acc)
        acc += len(cck.norm_letters(sc['text']))
    shot_end, acc = {}, 0
    for i, sc in enumerate(scenes):
        acc += len(cck.norm_letters(sc['text']))
        if i + 1 == len(scenes) or scenes[i + 1]['shot'] != sc['shot']:
            shot_end[acc] = sc['shot']
    v = spec['voice']
    urls = v['voice_urls']; texts = v.get('texts') or []; pauses = v.get('pauses') or []
    os.makedirs(cck.WORK, exist_ok=True)
    raw = []
    for i, u in enumerate(urls):
        a = cck.decode(cck.fetch(u, os.path.join(cck.WORK, f'v{i:03d}.mp3')), tempo)
        nz = np.where(np.abs(a) > 0.012)[0]
        if len(nz):
            a = a[max(0, nz[0] - int(0.02 * SR)): nz[-1] + int(0.05 * SR)]
        raw.append(((texts[i] if i < len(texts) else ''), a, float(pauses[i]) if i < len(pauses) and pauses[i] is not None else 0.45))
    total_letters = len(letters)
    pos, sp = 0, []
    for txt, a, p in raw:
        nt = cck.norm_letters(txt)
        j = letters.find(nt, max(0, pos - 3)) if nt else -1
        s0 = j if (j >= 0 and j - pos < 40) else pos
        s1 = min(total_letters, s0 + len(nt))
        sp.append((s0, s1)); pos = s1
    chunks, spans, t = [], [], 0.6
    APA_TURNS.clear()
    for i, ((txt, a, p0), (s0, s1)) in enumerate(zip(raw, sp)):
        d = len(a) / SR
        tx = txt.strip()
        end_shot = None
        for e, shi in shot_end.items():
            if abs(s1 - e) <= 2:
                end_shot = shi
        if end_shot == 0:
            p = APA['open']
        elif end_shot is not None:
            p = APA['turn']
        elif p0 >= 0.75:
            p = APA['mark']
        elif tx[-1:] in '.!?…':
            p = APA['end']
        else:
            p = APA['comma']
        chunks.append((txt, a, p, d))
        spans.append((s0, s1, t, t + d))
        t += d + p
        if p0 >= 0.75 and end_shot is None:
            APA_TURNS.append(t)
    if spans:
        last = list(spans[-1]); last[1] = max(last[1], total_letters); spans[-1] = tuple(last)
    voice_end = t

    def t_at(li):
        for (s0, s1, t0, t1) in spans:
            if li < s1 or (s0, s1, t0, t1) == spans[-1]:
                if s1 <= s0:
                    return t0
                k = min(1.0, max(0.0, (li - s0) / (s1 - s0)))
                return t0 + k * (t1 - t0)
        return voice_end
    starts = [t_at(p) for p in sent_pos]
    starts[0] = 0.0
    ends = starts[1:] + [voice_end + 0.3]
    for i, sc in enumerate(scenes):
        sc['t0'] = starts[i]; sc['t1'] = ends[i]; sc['lpos'] = sent_pos[i]
    print(f'pace apa: {len(chunks)} doan, giong {voice_end:.1f}s', flush=True)
    return chunks, spans, voice_end, t_at


APA_MUSIC = float(os.environ.get("APA_MUSIC", 0.12))  # 02/01/2027: hạ từ 0,45 (nhạc quá to) – nhạc dưới giọng >= 20 dB
APA_TURNS = []      # mốc (giây) bắt đầu câu sau một [nghỉ] dài của W87 = cú lật -> hit/riser nhẹ
SPEC_G = {}         # spec đang dựng (main gán) – để đọc music_segs
# 02/01/2027 (chủ: "nhạc nền quá to"): nền nhạc -16 dB dưới giọng, duck thêm 6 dB khi có giọng -> -22 dB (>= 20 dB dưới giọng);
# nghỉ dài (>= 0,6 s) chỉ nhích lên tối đa +4 dB so với mức đang duck. Bản cũ 29/12: -10 dB (quá to).
MUSIC_DB = float(os.environ.get('MUSIC_DB', -16.0))   # mức nền (không giọng) so với RMS giọng
MUSIC_DUCK_DB = float(os.environ.get('MUSIC_DUCK_DB', 6.0))  # sidechain: hạ thêm khi có giọng
MUSIC_LIFT_DB = float(os.environ.get('MUSIC_LIFT_DB', 4.0))  # nhích lên trong khoảng nghỉ dài (≥ 0,6 s), tính từ mức đang duck
FX_GAIN = float(os.environ.get('FX_GAIN', 0.35))  # 02/01/2027: hit/riser cú lật + cliff nhỏ lại (~ -9 dB) – mục tiêu <= -24 LUFS ngắn hạn
XFADE = float(os.environ.get('MUSIC_XFADE', 2.5))


def _rms(x):
    x = x[np.abs(x) > 1e-4]
    return float(np.sqrt(np.mean(x ** 2))) if len(x) else 0.0


def _smooth(x, sec):
    k = max(1, int(sec * cck.SR))
    c = np.cumsum(np.concatenate([[0.0], x.astype(np.float64)]))
    y = (c[k:] - c[:-k]) / k
    pad = len(x) - len(y)
    return np.concatenate([np.full(pad // 2, y[0]), y, np.full(pad - pad // 2, y[-1])]).astype(np.float32)


def music_bed(N, voice_rms, end_at):
    """29/12 (2): đổi bản theo đoạn tình tiết (spec.music_segs = [{t0, url, name, off}]), crossfade XFADE s, mỗi bản tự chuẩn mức."""
    segs = sorted(SPEC_G.get('music_segs') or [], key=lambda d: d['t0'])
    bed = np.zeros(N, np.float32)
    if not segs:
        return bed, []
    used = []
    for i, sg in enumerate(segs):
        t0 = max(0.0, sg['t0'] - (XFADE / 2 if i else 0))
        t1 = (segs[i + 1]['t0'] + XFADE / 2) if i + 1 < len(segs) else end_at + 0.4
        try:
            m = cck.decode(cck.fetch(sg['url'], os.path.join(cck.WORK, 'm_' + sg['name'] + '.mp3')))
        except Exception as e:
            print('nhac loi', sg['name'], e); continue
        off = int(float(sg.get('off', 0)) * cck.SR)
        L = int((t1 - t0) * cck.SR)
        m = m[off:]
        if len(m) < L:  # không đủ dài -> nối lại có crossfade (tránh, nhưng không để hụt)
            print('canh bao: ban', sg['name'], 'ngan hon doan', round(len(m) / cck.SR, 1), round(L / cck.SR, 1))
            m = np.tile(m, L // len(m) + 1)
        m = m[:L].copy()
        r = _rms(m)
        if r > 0:
            m *= (voice_rms * 10 ** (MUSIC_DB / 20)) / r
        f = int(XFADE * cck.SR)
        env = np.ones(L, np.float32)
        fi = f if i else int(1.0 * cck.SR)
        env[:fi] = np.linspace(0, 1, fi) ** 0.8
        if i + 1 < len(segs):
            env[-f:] = np.linspace(1, 0, f) ** 0.8
        i0 = int(t0 * cck.SR)
        seg = (m * env)[: N - i0]
        bed[i0:i0 + len(seg)] += seg
        used.append(dict(name=sg['name'], t0=round(sg['t0'], 1), t1=round(min(t1, end_at), 1)))
    return bed, used


def fx_turns(N):
    """Hit trầm + riser nhẹ ở mỗi cú lật (APA_TURNS)."""
    fx = np.zeros(N, np.float32)
    rs = np.random.RandomState(7)
    for t in APA_TURNS:
        # riser 0,9 s kết thúc đúng lúc câu lật bắt đầu
        L = int(0.9 * cck.SR); i1 = int(t * cck.SR); i0 = i1 - L
        if i0 > 0 and i1 < N:
            n = rs.randn(L).astype(np.float32)
            n = np.convolve(n, np.ones(6) / 6, mode='same')
            tt = np.linspace(0, 1, L)
            fx[i0:i1] += 0.05 * n * tt ** 2.2
        # hit trầm
        L2 = int(1.4 * cck.SR)
        if i1 + L2 < N:
            t2 = np.arange(L2) / cck.SR
            fx[i1:i1 + L2] += (0.22 * np.sin(2 * np.pi * (46 + 30 * np.exp(-t2 * 9)) * t2) * np.exp(-t2 * 3.2)).astype(np.float32)
    return fx


def apa_build_audio(chunks, spans, total, end_at, music_path, cliff, path):
    N = int(total * cck.SR) + cck.SR
    voice = np.zeros(N, np.float32)
    act = np.zeros(N, np.float32)
    for (txt, a, p, d), (s0, s1, t0, t1) in zip(chunks, spans):
        if a is None:
            continue
        i0 = int(t0 * cck.SR)
        seg = a[: N - i0]
        voice[i0:i0 + len(seg)] += seg
        act[i0:i0 + len(seg)] = 1.0
    vr = _rms(voice[act > 0])
    used = []
    if SPEC_G.get('music_segs'):
        music, used = music_bed(N, vr, end_at)
        # ducking (02/01/2027): có giọng (giữ qua nghỉ ngắn) -> nền - MUSIC_DUCK_DB; nghỉ ≥ 0,6 s -> nhích tối đa +MUSIC_LIFT_DB
        quiet = (_smooth(act, 0.6) < 0.02).astype(np.float32)
        lift = _smooth(quiet, 0.35)
        lift_db = min(MUSIC_LIFT_DB, MUSIC_DUCK_DB)
        gain = 10 ** ((-MUSIC_DUCK_DB + lift_db * lift) / 20)
        music = music * gain
    else:
        music = np.zeros(N, np.float32)
        if music_path:
            try:
                m = cck.decode(music_path)
                if len(m):
                    music = np.tile(m, int(N / len(m)) + 1)[:N] * APA_MUSIC
            except Exception as e:
                print('nhac loi', e)
        sm = np.convolve(act, np.ones(int(0.3 * cck.SR), np.float32) / int(0.3 * cck.SR), mode='same')
        music = music * (1.0 - 0.55 * np.clip(sm, 0, 1)) * np.clip(np.arange(N) / cck.SR / 1.0, 0, 1)
    music[int(end_at * cck.SR):] *= np.exp(-np.arange(N - int(end_at * cck.SR)) / (0.25 * cck.SR)).astype(np.float32)
    fx = fx_turns(N) * max(vr, 1e-3) / 0.1 * FX_GAIN
    if cliff:
        fx += cck.synth_cliff(N, end_at) * max(vr, 1e-3) / 0.1 * 0.6 * FX_GAIN
    i0 = int(end_at * cck.SR)
    L = min(int(1.6 * cck.SR), N - i0)
    if L > 0:
        t2 = np.arange(L) / cck.SR
        fx[i0:i0 + L] += (0.8 * np.sin(2 * np.pi * (40 + 40 * np.exp(-t2 * 8)) * t2) * np.exp(-t2 * 2.5)).astype(np.float32) * max(vr, 1e-3) / 0.1 * 0.6 * FX_GAIN
    mix = voice + music + fx
    mix = mix[: int(total * cck.SR)]
    pk = float(np.max(np.abs(mix))) or 1.0
    mix = mix / pk * 0.9
    pcm = (np.clip(np.stack([mix, mix], 1), -1, 1) * 32767).astype('<i2').tobytes()
    with __import__("wave").open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(cck.SR); w.writeframes(pcm)
    vo = voice[: int(total * cck.SR)] / pk * 0.9
    with __import__("wave").open(path.replace('.wav', '_voice.wav'), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(cck.SR); w.writeframes((np.clip(vo, -1, 1) * 32767).astype('<i2').tobytes())
    if used:
        json.dump(used, open(path.replace('.wav', '_nhac.json'), 'w'), ensure_ascii=False)
        print('nhac theo doan:', ' | '.join(f"{u['name']} {u['t0']}-{u['t1']}s" for u in used), flush=True)



# ------------------------------------------------------------------ 31/12: vật chứng 2D vụ Tam Xuân 1, Núi Thành (thaybo)
def ins_danh_ba(ctx, t, o):
    """Màn hình danh bạ điện thoại cũ: các dòng liên lạc (ô tròn + vạch chữ mờ, không đọc được tên), một dòng (popts hl) sáng vàng.
    popts mode: 'list' (cuộn chậm) | 'edit' (bút chì + vạch chữ nhấp nháy đổi độ dài = tên bị sửa) | 'call' (vòng gọi xanh lan ra)."""
    ve.ins_backdrop(ctx, 'dark')
    mode = o.get('mode', 'list'); hl = int(o.get('hl', 4))
    ctx.save(); ctx.translate(540, 780)
    ve.rr(ctx, -280, -470, 560, 940, 50); ve.fs(ctx, (24, 26, 30), ve.OUT, 6)
    ve.rr(ctx, -250, -430, 500, 860, 20); ve.fs(ctx, (18, 22, 30), None)
    ve.box(ctx, -250, -430, 500, 80, (40, 70, 110), None)
    ve.line(ctx, -210, -390, -60, -390, (200, 210, 225), 8)
    off = -12 * min(1.0, t / 6.0) if mode == 'list' else 0
    for i in range(9):
        y = -300 + i * 82 + off
        on = i == hl
        if on:
            ve.box(ctx, -246, y - 36, 492, 74, (90, 76, 20), None)
        ve.circ(ctx, -190, y, 26, (230, 190, 60) if on else (70, 80, 96), None)
        L = 120 + (i * 53 % 150)
        if on and mode == 'edit':
            L = 60 + 180 * abs(math.sin(t * 1.8))
        ve.line(ctx, -140, y - 8, -140 + L, y - 8, (250, 230, 150) if on else (150, 160, 175), 9)
        ve.line(ctx, -140, y + 16, -140 + 90, y + 16, (120, 128, 140), 5)
    y = -300 + hl * 82 + off
    if mode == 'edit':
        ctx.save(); ctx.translate(160, y - 10); ctx.rotate(0.7 + 0.1 * math.sin(t * 4))
        ve.box(ctx, -12, -90, 24, 150, (230, 190, 60), ve.OUT, 4, r=4)
        ve.poly(ctx, [(-12, 60), (12, 60), (0, 92)], (240, 220, 180), ve.OUT, 4)
        ctx.restore()
    if mode == 'call':
        for q in range(3):
            r = 40 + ((t * 120 + q * 60) % 180)
            ctx.arc(190, y, r, 0, 6.3); ctx.set_source_rgba(0.3, 0.85, 0.4, max(0.0, 0.9 - r / 220)); ctx.set_line_width(6); ctx.stroke()
        ve.circ(ctx, 190, y, 30, (60, 190, 90), ve.OUT, 4)
    if hl >= 0:
        k = min(1.0, t / 1.2)
        ctx.save(); ctx.translate(0, y); ctx.scale(1.0, 0.22); ctx.arc(0, 0, 270, -1.57, -1.57 + 6.3 * k); ctx.restore()
        ctx.set_source_rgba(0.98, 0.8, 0.2, 0.95); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()


def ins_phac_hoa(ctx, t, o):
    """Tờ giấy phác họa bút chì ghim trên bảng: dáng người đội mũ bảo hiểm, đeo khẩu trang (không có nét mặt), bên cạnh phác chiếc xe tay ga;
    nét chì hiện dần. popts bike (chỉ phác chiếc xe, tô đỏ đen)."""
    ve.ins_backdrop(ctx, 'desk')
    ctx.save(); ctx.translate(540, 790); ctx.rotate(0.02)
    ve.box(ctx, -380, -460, 760, 920, (236, 232, 220), ve.OUT, 5)
    ve.circ(ctx, 0, -430, 14, (200, 40, 40), ve.OUT, 3)
    k = min(1.0, t / 2.0)
    P = (70, 70, 76)
    if not o.get('bike'):
        ctx.save(); ctx.translate(-60, -80)
        if k > 0.0:
            ctx.save(); ctx.scale(1.0, 1.1); ctx.arc(0, -120, 120, math.pi, 2 * math.pi); ctx.restore()
            ctx.set_source_rgba(0.27, 0.27, 0.3, 0.9); ctx.set_line_width(7); ctx.stroke()  # mũ
        if k > 0.25:
            ve.line(ctx, -125, -120, 125, -120, P, 6)
            ctx.save(); ctx.scale(1.0, 1.2); ctx.arc(0, -40, 95, 0, math.pi); ctx.restore()
            ctx.set_source_rgba(0.27, 0.27, 0.3, 0.9); ctx.set_line_width(6); ctx.stroke()  # cằm
        if k > 0.45:
            ve.box(ctx, -80, -50, 160, 90, (205, 205, 200), P, 5, r=30)  # khẩu trang
            for q in range(3):
                ve.line(ctx, -60, -25 + q * 25, 60, -25 + q * 25, (160, 160, 158), 3)
        if k > 0.65:
            ve.poly(ctx, [(-60, 70), (60, 70), (220, 160), (260, 420), (-260, 420), (-220, 160)], None, P, 6, close=True)  # áo khoác
            ve.line(ctx, 0, 80, 0, 420, P, 4)
        ctx.restore()
        for q in range(14):
            a = q * 0.45
            ve.line(ctx, -300 + q * 40, 360, -270 + q * 40, 330, (150, 150, 150), 2)
    sx = 220 if not o.get('bike') else 0
    sc = 0.45 if not o.get('bike') else 1.0
    if o.get('bike') or k > 0.8:
        ctx.save(); ctx.translate(sx, 300 if not o.get('bike') else 60); ctx.scale(sc, sc)
        for x in (-200, 200):
            ve.circ(ctx, x, 120, 70, None, P, 7)
        ve.poly(ctx, [(-260, 20), (40, 20), (120, -60), (200, -60), (230, 60), (-230, 70)], (170, 40, 40) if o.get('bike') else None, P, 7)
        ve.poly(ctx, [(-220, 20), (-40, 20), (-40, -40), (-200, -40)], (40, 40, 44) if o.get('bike') else None, P, 6)
        ve.line(ctx, 170, -60, 150, -200, P, 7); ve.line(ctx, 100, -200, 210, -200, P, 7)
        ctx.restore()
    ctx.restore()


def ins_soi_toc(ctx, t, o):
    """Một sợi tóc dài trong túi vật chứng nilon trên nền tối, kính lúp soi dần tới chân tóc (popts root: chân tóc có bầu – kiến thức ADN)."""
    ve.ins_backdrop(ctx, 'dark')
    ctx.save(); ctx.translate(540, 790)
    ve.box(ctx, -330, -420, 660, 840, (196, 202, 210), ve.OUT, 6, r=24)
    ve.box(ctx, -310, -400, 620, 800, (176, 184, 192), None, 0, r=20)
    ve.box(ctx, -330, -420, 660, 64, (210, 60, 50), ve.OUT, 4, r=10)
    ctx.move_to(-220, 260)
    ctx.curve_to(-120, 60, 140, 140, 60, -60); ctx.curve_to(0, -200, 160, -260, 200, -300)
    ctx.set_source_rgb(0.08, 0.07, 0.07); ctx.set_line_width(4); ctx.stroke()
    if o.get('root'):
        ve.circ(ctx, -220, 262, 9, (230, 220, 200), (40, 30, 30), 3)
    k = min(1.0, t / 2.0)
    mx, my = 120 - 340 * k, -120 + 380 * k
    ctx.arc(mx, my, 110, 0, 6.3); ctx.set_source_rgba(0.9, 0.95, 1.0, 0.18); ctx.fill()
    ctx.arc(mx, my, 110, 0, 6.3); ctx.set_source_rgb(0.08, 0.08, 0.09); ctx.set_line_width(14); ctx.stroke()
    ve.line(ctx, mx + 78, my + 78, mx + 180, my + 180, (60, 40, 30), 26)
    ve.box(ctx, 120, 280, 170, 90, (230, 190, 70), ve.OUT, 4, r=6)
    ctx.restore()


ve.INSERTS.update({'danh_ba': ins_danh_ba, 'phac_hoa': ins_phac_hoa, 'soi_toc': ins_soi_toc})



# ------------------------------------------------------------------ 01/01/2027: vụ cống nước thải Ninh Bình
def ins_so_no(ctx, t, o):
    """Cuốn sổ ghi nợ bìa xanh mở trên bàn dưới đèn: hai trang kẻ dòng, mỗi dòng một vạch chữ viết tay mờ (không đọc được tên) + cột số mờ;
    popts hl = dòng khoanh đỏ (−1 = không), n = số dòng (mặc định 7), mode 'dong' (sổ gập, chỉ thấy bìa xanh)."""
    ve.ins_backdrop(ctx, 'desk')
    ctx.save(); ctx.translate(540, 800); ctx.rotate(-0.03)
    s = 1.0 + 0.05 * min(1.0, t / 6.0); ctx.scale(s, s)
    ctx.save(); ctx.scale(1.0, 0.2); ctx.arc(0, 2300, 470, 0, 6.3); ctx.restore(); ctx.set_source_rgba(0, 0, 0, 0.45); ctx.fill()
    if o.get('mode') == 'dong':
        ve.rr(ctx, -260, -380, 520, 760, 18); ve.fs(ctx, (40, 90, 120), ve.OUT, 7)
        ve.box(ctx, -260, -380, 60, 760, (30, 70, 96), None)
        ve.box(ctx, -120, -120, 300, 80, (220, 220, 210), ve.OUT, 4, r=6)
        ve.line(ctx, -90, -80, 140, -80, (150, 150, 140), 6)
        ctx.restore(); return
    ve.rr(ctx, -440, -420, 880, 840, 16); ve.fs(ctx, (40, 90, 120), ve.OUT, 7)
    for sx in (-1, 1):
        ve.box(ctx, -420 if sx < 0 else 6, -400, 414, 800, (236, 232, 214), None)
    ve.line(ctx, 0, -400, 0, 400, (150, 140, 120), 6)
    n = int(o.get('n', 7)); hl = int(o.get('hl', -1))
    for side in (0, 1):
        x0 = -400 if side == 0 else 26
        for i in range(n):
            y = -330 + i * 100
            ve.line(ctx, x0, y + 34, x0 + 374, y + 34, (170, 190, 205), 2)
            if side == 0:
                L = 150 + (i * 47 % 120)
                ve.line(ctx, x0 + 20, y, x0 + 20 + L, y - 6, (40, 50, 90), 6)
                ve.line(ctx, x0 + 230, y, x0 + 340, y, (60, 60, 80), 6)
            else:
                for q in range(3):
                    ve.line(ctx, x0 + 20 + q * 120, y, x0 + 90 + q * 120, y - 4, (60, 60, 80), 5)
    if hl >= 0:
        y = -330 + hl * 100
        k = min(1.0, t / 1.2)
        ctx.save(); ctx.translate(-200, y); ctx.scale(1.0, 0.25); ctx.arc(0, 0, 230, -1.57, -1.57 + 6.3 * k); ctx.restore()
        ctx.set_source_rgba(0.85, 0.12, 0.1, 0.95); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()


def ins_tin_nhan(ctx, t, o):
    """Hai chiếc điện thoại cũ đặt cạnh nhau: máy bên trái (máy của nạn nhân) gửi đi một tin nhắn (bong bóng vạch mờ, không chữ) bay sang máy
    bên phải; dưới mỗi máy một vạch sóng trạm phát. popts mode 'gui' (mặc định) | 'tram' (hiện cột trạm phát sóng giữa hai máy, vòng sóng)."""
    ve.ins_backdrop(ctx, 'dark')
    for sx in (-1, 1):
        ctx.save(); ctx.translate(540 + sx * 230, 820)
        ve.rr(ctx, -150, -300, 300, 600, 34); ve.fs(ctx, (26, 28, 32), ve.OUT, 6)
        ve.rr(ctx, -128, -270, 256, 480, 12); ve.fs(ctx, (190, 214, 196) if sx < 0 else (200, 206, 214), None)
        for q in range(12):
            ve.circ(ctx, -70 + (q % 3) * 70, 250 + 0 * q, 0, None, None)
        for q in range(4):
            ve.box(ctx, -96 + (q % 3) * 70, 236 + (q // 3) * 0, 50, 26, (60, 64, 70), None, r=6)
        ctx.restore()
    k = min(1.0, (t % 3.0) / 1.6)
    bx = 540 - 230 + 460 * k
    by = 700 - 120 * math.sin(math.pi * k)
    ve.rr(ctx, bx - 70, by - 36, 140, 72, 24); ve.fs(ctx, (90, 160, 230), ve.OUT, 4)
    ve.line(ctx, bx - 44, by - 6, bx + 40, by - 6, (230, 240, 250), 6)
    ve.line(ctx, bx - 44, by + 14, bx + 10, by + 14, (230, 240, 250), 5)
    for sx in (-1, 1):
        for q in range(2):
            yy = 660 + q * 60
            L = 120 + q * 50 if (sx < 0) == (q == 0) else 90
            ve.line(ctx, 540 + sx * 230 - 90, yy, 540 + sx * 230 - 90 + L, yy, (70, 80, 90), 7)
    if o.get('mode') == 'tram':
        ve.line(ctx, 540, 1150, 540, 560, (150, 150, 155), 8)
        for a in (-1, 1):
            ve.line(ctx, 540, 600, 540 + a * 60, 1150, (120, 120, 125), 5)
        for q in range(3):
            r = 30 + ((t * 90 + q * 50) % 150)
            ctx.arc(540, 580, r, 0, 6.3); ctx.set_source_rgba(0.95, 0.75, 0.2, max(0.0, 0.85 - r / 180)); ctx.set_line_width(5); ctx.stroke()


ve.INSERTS.update({'so_no': ins_so_no, 'tin_nhan': ins_tin_nhan})



def _phone(ctx, x, y, s=1.0, body=(30, 30, 34), slide=False, dash=False, t=0.0):
    """điện thoại phổ thông thân dài có bàn phím (không hãng, không chữ)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if dash:
        ctx.set_dash([18, 14]); ve.rr(ctx, -110, -230, 220, 460, 30)
        ctx.set_source_rgba(0.95, 0.78, 0.2, 0.9); ctx.set_line_width(8); ctx.stroke(); ctx.set_dash([])
        ctx.set_source_rgba(0.95, 0.78, 0.2, 0.55 + 0.35 * math.sin(t * 3)); ctx.select_font_face('sans', 0, 1); ctx.set_font_size(170)
        ctx.move_to(-48, 60); ctx.show_text('?')
    else:
        ve.box(ctx, -110, -230, 220, 460, body, ve.OUT, 7, r=30)
        ve.box(ctx, -88, -200, 176, 190, (14, 20, 28), None, 0, r=8)
        for r_ in range(4):
            for c in range(3):
                ve.box(ctx, -70 + c * 50, 20 + r_ * 44, 40, 30, (70, 72, 78), None, 0, r=6)
    ctx.restore()


def ins_hai_dt(ctx, t, o):
    """Hai chiếc điện thoại (không hãng, không chữ). popts mode 'mat' (hai khung nét đứt + dấu hỏi: đã bị lấy đi) | 'mot' (một chiếc máy
    trong túi vật chứng, vòng khoanh vàng nhấp nháy) | 'so' (thân máy có tem mã vạch + chiếc sim tách riêng bị gạch chéo)."""
    ve.ins_backdrop(ctx, 'desk' if o.get('mode') != 'mat' else 'dark')
    mode = o.get('mode', 'mat')
    if mode == 'mat':
        _phone(ctx, 330, 780, 1.0, dash=True, t=t)
        _phone(ctx, 750, 800, 1.0, dash=True, t=t + 1)
    elif mode == 'mot':
        ctx.save(); ctx.translate(540, 790); ctx.rotate(-0.06)
        ve.box(ctx, -250, -380, 500, 760, (205, 214, 222), ve.OUT, 5, r=18)
        ctx.set_source_rgba(1, 1, 1, 0.25); ve.rr(ctx, -240, -370, 480, 740, 16); ctx.fill()
        ve.box(ctx, -250, -380, 500, 70, (170, 40, 36), ve.OUT, 4, r=0)
        ctx.restore()
        _phone(ctx, 540, 810, 1.05, body=(40, 44, 52))
        g = 0.5 + 0.5 * math.sin(t * 3)
        ctx.arc(540, 800, 300, 0, 6.3); ctx.set_source_rgba(0.98, 0.8, 0.2, 0.45 + 0.4 * g); ctx.set_line_width(8); ctx.stroke()
    else:
        ctx.save(); ctx.translate(430, 790); ctx.rotate(0.05)
        ve.box(ctx, -150, -300, 300, 600, (36, 38, 44), ve.OUT, 7, r=34)
        ve.box(ctx, -115, -200, 230, 250, (230, 228, 220), ve.OUT, 4, r=6)
        for q in range(22):
            w = 4 if q % 3 else 8
            ve.box(ctx, -95 + q * 8.5, -170, w, 120, (20, 20, 22), None, 0)
        for q in range(3):
            ve.line(ctx, -95, -20 + q * 22, 60 + (q * 30 % 40), -20 + q * 22, (120, 120, 118), 6)
        k = min(1.0, t / 1.0)
        ctx.rectangle(-125, -210, 250, 270); ctx.set_source_rgba(0.98, 0.8, 0.2, 0.9 * k); ctx.set_line_width(7); ctx.stroke()
        ctx.restore()
        ctx.save(); ctx.translate(790, 900); ctx.rotate(-0.2)
        ve.poly(ctx, [(-80, -110), (50, -110), (80, -80), (80, 110), (-80, 110)], (210, 170, 60), ve.OUT, 6)
        ve.box(ctx, -45, -40, 90, 80, (190, 150, 50), ve.OUT, 4, r=8)
        k2 = min(1.0, max(0.0, t - 0.6) / 0.6)
        ctx.set_source_rgba(0.85, 0.12, 0.1, 0.95); ctx.set_line_width(12)
        ctx.move_to(-110, -140); ctx.line_to(-110 + 220 * k2, -140 + 280 * k2); ctx.stroke()
        if k2 >= 1:
            ctx.move_to(110, -140); ctx.line_to(-110, 140); ctx.stroke()
        ctx.restore()


ve.INSERTS.update({'hai_dt': ins_hai_dt})




def main():
    dry = os.environ.get('DRY') == '1'
    OUT = cck.OUT; WORK = cck.WORK
    os.makedirs(OUT, exist_ok=True); os.makedirs(WORK, exist_ok=True)
    spec = cck.load_spec()
    SPEC_G.clear(); SPEC_G.update(spec)
    scenes = cck.expand(spec)
    tl_fn = apa_timeline if spec.get('pace') == 'apa' else cck.timeline
    chunks, spans, voice_end, t_at = tl_fn(spec, scenes, dry)
    for i, sc in enumerate(scenes):
        nxt = scenes[i + 1]['lpos'] if i + 1 < len(scenes) else None
        sc['t_voice_end'] = t_at(nxt) if nxt is not None else voice_end
    end_at = voice_end + 0.5
    total = end_at + 2.6
    print(f'{len(scenes)} cau, giong {voice_end:.1f}s, tong {total:.1f}s', flush=True)
    if os.environ.get('TL_OUT'):
        rows, ci, last_chain = [], -1, None
        for i, sc in enumerate(scenes):
            if sc['chain'] != last_chain:
                ci += 1; last_chain = sc['chain']
            c0 = scenes[sc['chain']]['t0']
            c1 = sc['t1']
            for j in range(i + 1, len(scenes)):
                if scenes[j]['chain'] == sc['chain']:
                    c1 = scenes[j]['t1']
                else:
                    break
            rows.append(dict(i=i, t0=sc['t0'], t1=sc['t1'], c0=c0, c1=c1, ci=ci, type=sc.get('type', 'stage'), bg=sc.get('bg'),
                             opts=sc.get('opts') or {}, cam=sc.get('cam', 'wide')))
        sent_ks = sorted({int(sample_t(sc) * FPS3D) + d for sc in scenes if sc.get('type', 'stage') == 'stage' for d in (0, 1)})
        json.dump(dict(fps3d=FPS3D, end_at=end_at, total=total, scenes=rows, sent_ks=sent_ks, turns=list(APA_TURNS), shot_t0={str(sc['shot']): scenes[[x['shot'] for x in scenes].index(sc['shot'])]['t0'] for sc in scenes}), open(os.environ['TL_OUT'], 'w'), ensure_ascii=False)
        print('tl ->', os.environ['TL_OUT'], len(sent_ks), 'khung soat')
        return
    if os.environ.get('SENT_FRAMES') == '1':
        paths = []
        for i, sc in enumerate(scenes):
            p = os.path.join(OUT, f's_{i:02d}.png')
            make_frame(spec, scenes, sample_t(sc), end_at, total).save(p)
            paths.append(p)
        for g in range(0, len(paths), 12):
            cck.grid(paths[g:g + 12], os.path.join(OUT, f'luoi_{g // 12}.jpg'))
        make_frame(spec, scenes, 0.5, end_at, total).save(os.path.join(OUT, 'bia.png'))
        return
    import subprocess
    wav = os.path.join(WORK, 'mix.wav')
    (apa_build_audio if spec.get('pace') == 'apa' else cck.build_audio)(chunks, spans, total, end_at, cck.pick_music(spec), spec.get('cliff', True), wav)
    nf = int(total * cck.FPS)
    tmp = os.path.join(WORK, 'v.mp4')
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(cck.FPS), '-i', '-',
           '-c:v', 'libx264', '-preset', os.environ.get('X264_PRESET', 'veryfast'), '-crf', '20', '-pix_fmt', 'yuv420p', tmp]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    qc = []
    for fi in range(nf):
        t = fi / cck.FPS
        im = make_frame(spec, scenes, t, end_at, total)
        pr.stdin.write(im.tobytes())
        if fi % (cck.FPS * 6) == 0:
            qc.append(im.resize((270, 480)))
        if fi % (cck.FPS * 20) == 0:
            print(f'  khung {fi}/{nf}', flush=True)
    pr.stdin.close()
    if pr.wait() != 0:
        sys.exit('ffmpeg video loi')
    final = os.path.join(OUT, 'out.mp4')
    r = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                        '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '44100', '-c:a', 'aac', '-b:a', '192k',
                        '-shortest', '-movflags', '+faststart', final])
    if r.returncode != 0:
        sys.exit('ffmpeg ghep loi')
    cols = 6
    rows = (len(qc) + cols - 1) // cols
    G = Image.new('RGB', (270 * cols, 480 * rows))
    for i, im in enumerate(qc):
        G.paste(im, ((i % cols) * 270, (i // cols) * 480))
    G.save(os.path.join(OUT, 'qc.jpg'), quality=80)
    print(f'ok {total:.1f} {nf} frames')


if __name__ == '__main__':
    main()
