"""CCK noir – vẽ bằng cairo: bối cảnh, rối nước, vật chứng (viết lại 06/12/2026, repo nhat323/avf-ent).

Toạ độ "thế giới" 1080 x 1920: tường 0..WALL, sàn WALL..1920, chân nhân vật mặc định FEET.
Mọi hàm nhận ctx cairo đã đặt phép biến đổi camera.
"""
import math, random
import cairo

WALL = 960
FEET = 1120
OUT = (0.10, 0.10, 0.11)


def rgb(c):
    return tuple(v / 255.0 for v in c) if max(c) > 1 else c


def setc(ctx, c, a=1.0):
    c = rgb(c)
    ctx.set_source_rgba(c[0], c[1], c[2], a)


def rr(ctx, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    ctx.close_path()


def fs(ctx, fill, stroke=OUT, lw=4, a=1.0):
    if fill is not None:
        setc(ctx, fill, a)
        if stroke is not None:
            ctx.fill_preserve()
        else:
            ctx.fill()
    if stroke is not None:
        setc(ctx, stroke)
        ctx.set_line_width(lw)
        ctx.stroke()


def box(ctx, x, y, w, h, fill, stroke=OUT, lw=4, r=0):
    if r:
        rr(ctx, x, y, w, h, r)
    else:
        ctx.rectangle(x, y, w, h)
    fs(ctx, fill, stroke, lw)


def circ(ctx, x, y, r, fill, stroke=OUT, lw=4):
    ctx.new_sub_path()
    ctx.arc(x, y, r, 0, 2 * math.pi)
    fs(ctx, fill, stroke, lw)


def poly(ctx, pts, fill, stroke=OUT, lw=4, close=True):
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    if close:
        ctx.close_path()
    fs(ctx, fill, stroke, lw)


def line(ctx, x1, y1, x2, y2, c=OUT, lw=4, a=1.0):
    setc(ctx, c, a)
    ctx.set_line_width(lw)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x1, y1)
    ctx.line_to(x2, y2)
    ctx.stroke()


def vgrad(ctx, x, y, w, h, c1, c2, a1=1.0, a2=1.0):
    g = cairo.LinearGradient(0, y, 0, y + h)
    c1, c2 = rgb(c1), rgb(c2)
    g.add_color_stop_rgba(0, c1[0], c1[1], c1[2], a1)
    g.add_color_stop_rgba(1, c2[0], c2[1], c2[2], a2)
    ctx.rectangle(x, y, w, h)
    ctx.set_source(g)
    ctx.fill()


# ------------------------------------------------------------------ nền chung
def wall_floor(ctx, wall=(112, 118, 122), floor=(64, 68, 72), tiles=True, base=True):
    vgrad(ctx, -400, -400, 1880, WALL + 400, tuple(v * 0.8 for v in wall), wall)
    vgrad(ctx, -400, WALL, 1880, 1920 - WALL + 400, floor, (22, 24, 27))
    if tiles:
        setc(ctx, (40, 43, 47), 0.7)
        ctx.set_line_width(2)
        for i in range(-12, 13):
            ctx.move_to(540 + i * 60, WALL)
            ctx.line_to(540 + i * 260, 1920)
        y, step = WALL, 26
        while y < 1920:
            ctx.move_to(-400, y)
            ctx.line_to(1480, y)
            y += step
            step *= 1.32
        ctx.stroke()
    if base:
        box(ctx, -400, WALL - 22, 1880, 22, tuple(v * 0.55 for v in wall), OUT, 3)


def window(ctx, x, y, w, h, night=True, blinds=True):
    box(ctx, x - 10, y - 10, w + 20, h + 20, (70, 62, 55))
    sky = (34, 44, 60) if night else (170, 190, 200)
    vgrad(ctx, x, y, w, h, sky, tuple(min(255, v + 25) for v in sky))
    ctx.rectangle(x, y, w, h)
    fs(ctx, None, OUT, 4)
    line(ctx, x + w / 2, y, x + w / 2, y + h, OUT, 5)
    line(ctx, x, y + h / 2, x + w, y + h / 2, OUT, 5)
    if blinds:
        for k in range(int(h / 22)):
            line(ctx, x + 4, y + 12 + k * 22, x + w - 4, y + 12 + k * 22, (20, 22, 26), 5, 0.35)


def hang_lamp(ctx, x, y=0, cord=170):
    line(ctx, x, y - 400, x, y + cord, OUT, 3)
    poly(ctx, [(x - 60, y + cord + 50), (x - 22, y + cord), (x + 22, y + cord), (x + 60, y + cord + 50)], (48, 50, 50))
    circ(ctx, x, y + cord + 52, 14, (255, 226, 160), None)


def plant(ctx, x, y, s=1.0):
    box(ctx, x - 30 * s, y - 60 * s, 60 * s, 60 * s, (92, 70, 52), OUT, 3)
    for a, l in ((-0.6, 90), (-0.2, 120), (0.25, 110), (0.65, 80)):
        ctx.save(); ctx.translate(x, y - 60 * s); ctx.rotate(a)
        ctx.new_sub_path(); ctx.save(); ctx.scale(0.35, 1); ctx.arc(0, -l * s / 2, l * s / 2, 0, 2 * math.pi); ctx.restore()
        fs(ctx, (58, 92, 70), OUT, 3)
        ctx.restore()


def papers_board(ctx, x, y, w, h):
    box(ctx, x - 12, y - 12, w + 24, h + 24, (74, 60, 46))
    box(ctx, x, y, w, h, (140, 116, 84), OUT, 3)
    rnd = random.Random(int(x * 7 + y))
    for i in range(3):
        for j in range(2):
            px, py = x + 20 + i * (w - 40) / 3, y + 20 + j * (h - 40) / 2
            pw, ph = (w - 40) / 3 - 20, (h - 40) / 2 - 20
            ctx.save(); ctx.translate(px + pw / 2, py + ph / 2); ctx.rotate(rnd.uniform(-0.05, 0.05))
            box(ctx, -pw / 2, -ph / 2, pw, ph, (214, 216, 212), OUT, 3)
            for k in range(3):
                line(ctx, -pw / 2 + 18, -ph / 2 + 30 + k * 18, pw / 2 - 18 - (k == 2) * 30, -ph / 2 + 30 + k * 18, (90, 94, 100), 3)
            circ(ctx, 0, -ph / 2 + 8, 6, (150, 40, 34), OUT, 2)
            ctx.restore()


def map_wall(ctx, x, y, w, h):
    box(ctx, x, y, w, h, (176, 182, 168), OUT, 4)
    ctx.move_to(x + w * 0.15, y + h * 0.1)
    ctx.curve_to(x + w * 0.6, y + h * 0.2, x + w * 0.9, y + h * 0.55, x + w * 0.62, y + h * 0.9)
    ctx.curve_to(x + w * 0.35, y + h * 0.8, x + w * 0.05, y + h * 0.6, x + w * 0.15, y + h * 0.1)
    fs(ctx, (150, 168, 150), (60, 66, 60), 3)
    pts = [(x + w * 0.3, y + h * 0.3), (x + w * 0.55, y + h * 0.45), (x + w * 0.4, y + h * 0.7)]
    for i in range(3):
        line(ctx, *pts[i], *pts[(i + 1) % 3], (150, 40, 34), 3)
    for p in pts:
        circ(ctx, p[0], p[1], 10, (130, 30, 28), OUT, 3)


def desk(ctx, x, y, w=420, files=True, typewriter=True):
    box(ctx, x, y, w, 26, (92, 74, 58))
    box(ctx, x + 20, y + 26, w - 40, 150, (70, 56, 46))
    if files:
        cols = [(196, 176, 120), (210, 210, 200), (186, 196, 186), (200, 200, 196), (190, 170, 116)]
        for k, c in enumerate(cols):
            box(ctx, x + 40 + k % 2 * 4, y - 22 - k * 20, 170, 20, c, OUT, 3)
    if typewriter:
        box(ctx, x + w - 170, y - 70, 150, 70, (40, 42, 46), OUT, 3, r=10)
        box(ctx, x + w - 150, y - 108, 110, 50, (220, 220, 214), OUT, 3)
        for k in range(5):
            circ(ctx, x + w - 150 + k * 25, y - 30, 7, (200, 200, 196), None)


def tree(ctx, x, y, s=1.0, col=(54, 88, 70)):
    box(ctx, x - 12 * s, y - 220 * s, 24 * s, 220 * s, (70, 56, 46))
    for dx, dy, r in ((-60, -260, 80), (60, -260, 80), (0, -330, 90)):
        circ(ctx, x + dx * s, y + dy * s, r * s, col)


def bamboo(ctx, x, y, h=700, s=1.0, col=(70, 98, 66)):
    for k in range(3):
        bx = x + k * 26 * s
        box(ctx, bx, y - h + k * 40, 16 * s, h - k * 40, col, OUT, 3)
        yy = y - 80
        while yy > y - h + k * 40 + 40:
            line(ctx, bx, yy, bx + 16 * s, yy, OUT, 3)
            yy -= 90
    for k in range(7):
        a = -0.9 + k * 0.3
        ctx.save(); ctx.translate(x + 20 * s, y - h + 40); ctx.rotate(a)
        ctx.new_sub_path(); ctx.save(); ctx.scale(1, 0.25); ctx.arc(60 * s, 0, 60 * s, 0, 2 * math.pi); ctx.restore()
        fs(ctx, (60, 90, 60), OUT, 3)
        ctx.restore()


def grass(ctx, y0, y1, seed=3, col=(70, 86, 58)):
    rnd = random.Random(seed)
    for _ in range(140):
        x = rnd.uniform(-300, 1380)
        y = rnd.uniform(y0, y1)
        h = rnd.uniform(18, 46) * (0.6 + (y - y0) / max(1, y1 - y0))
        setc(ctx, col)
        ctx.move_to(x - 8, y); ctx.line_to(x, y - h); ctx.line_to(x + 8, y); ctx.close_path(); ctx.fill()


def motorbike(ctx, x, y, s=1.0, col=(150, 40, 46), face=1, rider=False):
    """Xe tay ga nhìn ngang, hướng phải (face=1)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s * face, s)
    dark = tuple(v * 0.6 for v in col)
    for wx in (-120, 122):
        circ(ctx, wx, -44, 44, (28, 28, 30)); circ(ctx, wx, -44, 20, (130, 130, 134))
    poly(ctx, [(-185, -52), (-178, -118), (-150, -132), (-20, -130), (8, -84), (64, -76), (64, -52)], col)
    poly(ctx, [(-150, -92), (-40, -92), (-30, -70), (-160, -70)], dark, OUT, 3)
    rr(ctx, -165, -162, 170, 36, 14); fs(ctx, (30, 30, 34))
    poly(ctx, [(52, -56), (92, -212), (128, -212), (118, -56)], col)
    line(ctx, 112, -60, 124, -44, OUT, 10)
    line(ctx, 92, -222, 152, -240, OUT, 9)
    circ(ctx, 124, -186, 15, (246, 228, 160))
    box(ctx, -190, -112, 22, 14, (200, 60, 50), OUT, 2)
    ctx.restore()


def car(ctx, x, y, s=1.0, col=(110, 36, 46)):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    poly(ctx, [(-260, -40), (-250, -120), (-140, -130), (-80, -210), (120, -210), (190, -130), (260, -110), (260, -40)], col)
    poly(ctx, [(-60, -195), (10, -195), (10, -135), (-115, -135)], (150, 160, 170))
    poly(ctx, [(30, -195), (110, -195), (165, -135), (30, -135)], (150, 160, 170))
    circ(ctx, -160, -40, 48, (30, 30, 32)); circ(ctx, 160, -40, 48, (30, 30, 32))
    circ(ctx, -160, -40, 18, (120, 120, 120)); circ(ctx, 160, -40, 18, (120, 120, 120))
    ctx.restore()


def cow(ctx, x, y, s=1.0, face=1):
    ctx.save(); ctx.translate(x, y); ctx.scale(s * face, s)
    for lx in (-70, -40, 50, 80):
        box(ctx, lx, -70, 18, 70, (120, 92, 66), OUT, 3)
    rr(ctx, -100, -170, 210, 110, 40); fs(ctx, (150, 116, 84))
    rr(ctx, 90, -200, 70, 60, 20); fs(ctx, (150, 116, 84))
    circ(ctx, 135, -180, 5, OUT, None)
    poly(ctx, [(100, -200), (90, -225), (112, -205)], (220, 210, 190), OUT, 2)
    ctx.restore()


def people_bg(ctx, n, y, seed, s=0.55, xs=None):
    """Người nền: bóng người tối, đơn giản."""
    rnd = random.Random(seed)
    for k in range(n):
        x = xs[k] if xs else rnd.uniform(60, 1020)
        hh = 300 * s
        col = rnd.choice([(52, 58, 66), (60, 56, 60), (48, 56, 52)])
        circ(ctx, x, y - hh, 34 * s, (70, 70, 74), (20, 20, 22), 3)
        rr(ctx, x - 40 * s, y - hh + 30 * s, 80 * s, 150 * s, 18 * s); fs(ctx, col, (20, 20, 22), 3)
        box(ctx, x - 46 * s, y - hh + 170 * s, 92 * s, 120 * s, (60, 30, 30), (20, 20, 22), 3, r=8)


# ------------------------------------------------------------------ bối cảnh
def bg_office(ctx, t, o):
    wall_floor(ctx, (118, 124, 126), (66, 70, 72))
    map_wall(ctx, -80, 60, 520, 560)
    papers_board(ctx, 600, 40, 480, 420)
    hang_lamp(ctx, 520, 0, 120)
    desk(ctx, 330, 780, 520)
    box(ctx, 860, 700, 220, 300, (82, 86, 90), OUT, 4)
    for k in range(3):
        box(ctx, 880, 720 + k * 92, 180, 76, (96, 100, 104), OUT, 3)
        line(ctx, 950, 756 + k * 92, 990, 756 + k * 92, OUT, 6)
    plant(ctx, 80, WALL)


def bg_phong_tro(ctx, t, o):
    night = o.get('night', True)
    wall_floor(ctx, (104, 110, 104) if night else (150, 148, 132), (70, 66, 60))
    window(ctx, 640, 240, 300, 330, night=night)
    # vết ố trên tường
    for k in range(5):
        setc(ctx, (60, 64, 58), 0.18)
        ctx.new_sub_path(); ctx.arc(120 + k * 190, 160 + (k % 2) * 70, 50 + k * 6, 0, 2 * math.pi); ctx.fill()
    box(ctx, 60, 300, 260, 640, (88, 72, 58))  # cửa gỗ
    box(ctx, 80, 320, 220, 280, (96, 80, 64), OUT, 3)
    box(ctx, 80, 620, 220, 300, (96, 80, 64), OUT, 3)
    circ(ctx, 280, 640, 10, (200, 170, 90))
    if not o.get('empty'):
        box(ctx, 560, 820, 460, 70, (90, 84, 90))  # giường/chiếu
        box(ctx, 560, 890, 460, 60, (70, 62, 58))
        box(ctx, 600, 780, 140, 50, (170, 170, 176), OUT, 3, r=16)
    box(ctx, 380, 860, 120, 90, (70, 92, 110), OUT, 3, r=10)  # quạt
    circ(ctx, 440, 790, 66, (80, 100, 118))
    for a in range(3):
        line(ctx, 440, 790, 440 + 55 * math.cos(a * 2.1 + t * 6), 790 + 55 * math.sin(a * 2.1 + t * 6), OUT, 8)
    line(ctx, 540, -400, 540, 110, OUT, 3)
    circ(ctx, 540, 128, 18, (255, 230, 160), OUT, 3)


def bg_pho(ctx, t, o):
    tod = o.get('tod', 'dem')
    sky = {'dem': (24, 30, 44), 'ngay': (150, 170, 180), 'chieu': (176, 140, 110), 'sang': (120, 130, 150)}[tod]
    vgrad(ctx, -400, -400, 1880, 1000, tuple(v * 0.6 for v in sky), sky)
    rnd = random.Random(11)
    x = -300
    while x < 1400:
        w = rnd.choice([200, 230, 260])
        h = rnd.choice([560, 640, 720, 800])
        col = rnd.choice([(84, 88, 96), (96, 92, 88), (78, 86, 90)])
        if tod == 'dem':
            col = tuple(v * 0.6 for v in col)
        box(ctx, x, WALL - h, w, h, col)
        for fy in range(WALL - h + 40, WALL - 200, 120):
            lit = rnd.random() < (0.45 if tod == 'dem' else 0.1)
            box(ctx, x + 30, fy, w - 60, 70, (230, 196, 120) if lit else (60, 70, 80), OUT, 3)
        box(ctx, x + 20, WALL - 170, w - 40, 170, (50, 52, 56), OUT, 3)
        for k in range(6):
            line(ctx, x + 24, WALL - 150 + k * 26, x + w - 24, WALL - 150 + k * 26, (30, 30, 32), 3)
        box(ctx, x + 10, WALL - 220, w - 20, 40, rnd.choice([(150, 50, 46), (60, 110, 120), (180, 150, 70)]), OUT, 3)
        x += w
    vgrad(ctx, -400, WALL, 1880, 960, (70, 72, 76), (20, 22, 24))
    box(ctx, -400, WALL, 1880, 40, (110, 110, 108), OUT, 3)
    for k in range(-4, 12):
        box(ctx, k * 180 - (t * 0) % 180, 1300, 90, 12, (190, 190, 180), None)
    if tod == 'dem':
        for lx in (180, 820):
            line(ctx, lx, WALL + 10, lx, 380, (40, 40, 44), 10)
            line(ctx, lx, 380, lx + 70, 360, (40, 40, 44), 8)
            circ(ctx, lx + 76, 368, 14, (255, 220, 150), None)
    if o.get('bikes', True):
        motorbike(ctx, 120, WALL + 120, 0.55, (60, 70, 90))
        motorbike(ctx, 960, WALL + 130, 0.55, (90, 60, 60), -1)


def bg_hem(ctx, t, o):
    night = o.get('night', True)
    wall_floor(ctx, (92, 96, 100) if night else (150, 146, 136), (60, 62, 64), tiles=False)
    for x0, col in ((-200, (96, 100, 104)), (720, (100, 96, 92))):
        box(ctx, x0, -400, 560, WALL + 400, tuple(v * (0.7 if night else 1) for v in col))
        for k in range(4):
            box(ctx, x0 + 120, 80 + k * 210, 140, 120, (40, 46, 56) if night else (110, 130, 140), OUT, 3)
            line(ctx, x0 + 110, 210 + k * 210, x0 + 270, 210 + k * 210, OUT, 6)
    box(ctx, 360, 200, 360, WALL - 200, (40, 44, 52) if night else (130, 140, 150), None)
    for k in range(5):
        line(ctx, 300, 120 + k * 30, 780, 160 + k * 24, (20, 20, 22), 3)
    box(ctx, 420, 640, 120, 300, (84, 70, 56), OUT, 3)
    box(ctx, 560, 680, 110, 260, (70, 84, 96), OUT, 3)
    vgrad(ctx, -400, WALL, 1880, 960, (66, 68, 70), (20, 22, 24))
    if night:
        circ(ctx, 380, 300, 16, (255, 220, 150), None)


def bg_tiem_cam_do(ctx, t, o):
    wall_floor(ctx, (120, 112, 98), (70, 64, 58))
    box(ctx, 120, 60, 840, 120, (120, 34, 34))
    for k in range(6):
        box(ctx, 160 + k * 130, 92, 100, 56, (210, 180, 90), None)
    for k in range(3):  # tủ kính
        box(ctx, 80 + k * 320, 240, 280, 360, (60, 60, 64))
        for r in range(3):
            box(ctx, 96 + k * 320, 256 + r * 115, 248, 100, (120, 140, 150), OUT, 3)
            for q in range(3):
                circ(ctx, 140 + k * 320 + q * 70, 306 + r * 115, 14, (220, 190, 90), OUT, 2)
    box(ctx, 100, 760, 880, 50, (92, 74, 58))
    box(ctx, 130, 810, 820, 150, (70, 56, 46))
    box(ctx, 130, 640, 820, 120, (150, 170, 180), OUT, 4)
    setc(ctx, (255, 255, 255), 0.15)
    ctx.move_to(200, 640); ctx.line_to(300, 640); ctx.line_to(220, 760); ctx.line_to(120, 760); ctx.fill()
    box(ctx, 640, 700, 180, 60, (210, 210, 200), OUT, 3)
    if o.get('bike'):
        motorbike(ctx, 820, WALL + 160, 0.8, (40, 40, 44), -1)


def bg_lang_tre(ctx, t, o):
    tod = o.get('tod', 'ngay')
    sky = {'ngay': (150, 168, 172), 'sang': (176, 150, 130), 'dem': (26, 32, 44)}[tod]
    vgrad(ctx, -400, -400, 1880, 1300, tuple(v * 0.7 for v in sky), sky)
    if tod == 'sang':
        circ(ctx, 820, 600, 70, (240, 200, 150), None)
    # đồi xa
    ctx.move_to(-400, 760)
    for x in range(-400, 1500, 120):
        ctx.line_to(x, 700 + 40 * math.sin(x / 170.0))
    ctx.line_to(1480, WALL); ctx.line_to(-400, WALL); ctx.close_path()
    setc(ctx, tuple(v * 0.55 for v in (90, 110, 90))); ctx.fill()
    # cổng khu du lịch bỏ hoang
    if o.get('gate', True):
        box(ctx, 40, 420, 34, 540, (110, 96, 76)); box(ctx, 420, 420, 34, 540, (110, 96, 76))
        ctx.save(); ctx.translate(250, 450); ctx.rotate(-0.08)
        box(ctx, -230, -50, 460, 90, (130, 112, 84), OUT, 4, r=8)
        for k in range(4):
            line(ctx, -190 + k * 110, -20, -120 + k * 110, 10, (80, 66, 50), 6)
        ctx.restore()
        poly(ctx, [(470, 960), (520, 760), (640, 740), (690, 960)], (98, 88, 70))  # chòi đổ
        line(ctx, 470, 760, 700, 700, (70, 56, 40), 8)
    bamboo(ctx, 720, WALL, 820)
    bamboo(ctx, 960, WALL, 720)
    bamboo(ctx, -60, WALL, 900)
    vgrad(ctx, -400, WALL, 1880, 960, (92, 98, 70), (24, 28, 20))
    grass(ctx, WALL, 1500, seed=5)
    if o.get('hole'):
        ctx.save(); ctx.translate(540, 1210); ctx.scale(1, 0.32)
        ctx.new_sub_path(); ctx.arc(0, 0, 200, 0, 2 * math.pi); ctx.restore()
        fs(ctx, (44, 40, 32), OUT, 4)
    if o.get('cows'):
        cow(ctx, 880, 1060, 0.9, -1)
        cow(ctx, 160, 1010, 0.7, 1)
    if o.get('tape'):
        for k in range(3):
            line(ctx, -100, 1080 + k * 6, 1180, 1130 + k * 6, (220, 190, 40), 10)
            line(ctx, -100, 1080 + k * 6, 1180, 1130 + k * 6, OUT, 2, 0.5)


def bg_duong(ctx, t, o):
    tod = o.get('tod', 'sang')
    sky = {'sang': (150, 130, 124), 'dem': (24, 30, 44), 'ngay': (150, 170, 180)}[tod]
    vgrad(ctx, -400, -400, 1880, 1360, tuple(v * 0.55 for v in sky), sky)
    if tod == 'sang':
        circ(ctx, 200, 820, 60, (240, 196, 140), None)
    ctx.move_to(-400, 900)
    for x in range(-400, 1500, 100):
        ctx.line_to(x, 860 + 30 * math.sin(x / 120.0 + 1))
    ctx.line_to(1480, WALL); ctx.line_to(-400, WALL); ctx.close_path(); setc(ctx, (56, 66, 60)); ctx.fill()
    for k in range(9):
        x = -200 + k * 170
        line(ctx, x, WALL, x, 760, (40, 40, 44), 6)
        line(ctx, x, 770, x + 170, 790, (40, 40, 44), 2)
    vgrad(ctx, -400, WALL, 1880, 960, (66, 68, 72), (18, 20, 22))
    off = (t * 220) % 240
    for k in range(-2, 9):
        box(ctx, k * 240 - off, 1160, 120, 12, (200, 196, 170), None)
    grass(ctx, WALL, WALL + 40, seed=9, col=(50, 60, 46))


def bg_lab(ctx, t, o):
    wall_floor(ctx, (150, 160, 162), (80, 86, 88))
    for k in range(4):
        box(ctx, 60 + k * 250, 120, 200, 260, (190, 200, 200), OUT, 3)
        for q in range(4):
            box(ctx, 80 + k * 250, 150 + q * 56, 160, 40, (120, 150, 160), OUT, 2)
    box(ctx, 40, 760, 1000, 40, (180, 186, 186))
    box(ctx, 60, 800, 960, 160, (120, 126, 128))
    for k in range(6):
        x = 120 + k * 60
        box(ctx, x, 640, 22, 120, (200, 220, 230), OUT, 3, r=10)
        box(ctx, x + 2, 700, 18, 58, [(150, 60, 70), (70, 120, 150), (90, 150, 90)][k % 3], None, r=8)
    box(ctx, 600, 560, 240, 200, (60, 64, 70), OUT, 4, r=12)  # máy
    box(ctx, 630, 590, 180, 110, (40, 80, 90), OUT, 3)
    for k in range(8):
        box(ctx, 645 + k * 20, 680 - (k * 37 % 70), 12, 10 + (k * 37 % 70), (120, 220, 200), None)
    circ(ctx, 900, 700, 40, (220, 224, 226))


def bg_nha_que(ctx, t, o):
    tod = o.get('tod', 'sang')
    sky = {'sang': (160, 150, 140), 'ngay': (150, 170, 180), 'dem': (24, 30, 44)}[tod]
    vgrad(ctx, -400, -400, 1880, 1360, tuple(v * 0.6 for v in sky), sky)
    tree(ctx, 100, WALL, 1.5)
    poly(ctx, [(240, 420), (560, 240), (880, 420)], (120, 66, 50))
    for k in range(8):
        line(ctx, 280 + k * 76, 400 - k * 0, 560, 250, (90, 46, 36), 3)
    box(ctx, 280, 420, 560, 540, (176, 160, 130))
    box(ctx, 460, 600, 200, 360, (92, 70, 52))
    box(ctx, 320, 560, 100, 110, (60, 66, 70), OUT, 3)
    box(ctx, 700, 560, 100, 110, (60, 66, 70), OUT, 3)
    for k in range(5):
        line(ctx, 320 + k * 25, 560, 320 + k * 25, 670, OUT, 3)
        line(ctx, 700 + k * 25, 560, 700 + k * 25, 670, OUT, 3)
    vgrad(ctx, -400, WALL, 1880, 960, (110, 100, 84), (26, 24, 20))
    box(ctx, -400, WALL, 1880, 20, (90, 84, 72), OUT, 3)


def bg_phong_khach(ctx, t, o):
    night = o.get('night', False)
    wall_floor(ctx, (130, 120, 104) if not night else (90, 88, 84), (80, 70, 60))
    window(ctx, 120, 220, 280, 320, night=night)
    box(ctx, 600, 160, 300, 200, (80, 64, 50))  # khung ảnh
    box(ctx, 620, 180, 260, 160, (160, 150, 130), OUT, 3)
    box(ctx, 520, 360, 420, 40, (100, 60, 40))  # bàn thờ/kệ
    box(ctx, 540, 720, 480, 70, (92, 64, 46))  # bộ ghế
    box(ctx, 540, 640, 60, 220, (92, 64, 46)); box(ctx, 960, 640, 60, 220, (92, 64, 46))
    box(ctx, 600, 800, 360, 140, (110, 76, 54))
    box(ctx, 300, 830, 200, 30, (120, 84, 60))
    circ(ctx, 340, 810, 20, (210, 210, 200))
    plant(ctx, 60, WALL)


def bg_court(ctx, t, o):
    wall_floor(ctx, (120, 100, 84), (70, 58, 50))
    box(ctx, 0, 0, 1080, 520, (110, 40, 36), None)
    circ(ctx, 540, 230, 110, (200, 160, 60))
    circ(ctx, 540, 230, 80, (170, 40, 36))
    poly(ctx, [(540, 180), (556, 214), (594, 216), (564, 238), (574, 276), (540, 254), (506, 276), (516, 238), (486, 216), (524, 214)], (230, 200, 80), OUT, 2)
    box(ctx, 80, 560, 920, 80, (100, 64, 44))
    box(ctx, 100, 640, 880, 320, (84, 54, 38))
    for k in range(5):
        box(ctx, 160 + k * 170, 680, 120, 220, (96, 62, 44), OUT, 3)
    box(ctx, 420, 980, 240, 140, (96, 64, 46))  # vành móng ngựa
    box(ctx, 400, 960, 280, 30, (110, 74, 52))


def bg_hoi_cung(ctx, t, o):
    wall_floor(ctx, (96, 104, 108), (56, 60, 64))
    box(ctx, 60, 220, 360, 230, (30, 34, 40), OUT, 6)  # gương một chiều
    setc(ctx, (255, 255, 255), 0.06); ctx.move_to(100, 230); ctx.line_to(180, 230); ctx.line_to(120, 440); ctx.line_to(70, 440); ctx.fill()
    box(ctx, 300, 820, 480, 30, (90, 90, 92))
    box(ctx, 330, 850, 30, 120, (60, 60, 62)); box(ctx, 720, 850, 30, 120, (60, 60, 62))
    box(ctx, 480, 780, 120, 40, (200, 196, 180), OUT, 3)
    line(ctx, 540, -400, 540, 300, OUT, 3)
    poly(ctx, [(470, 360), (510, 300), (570, 300), (610, 360)], (40, 42, 44))
    circ(ctx, 540, 362, 16, (255, 230, 160), None)


def bg_trong(ctx, t, o):
    """Phòng tối trống – cảnh giằng co (không vẽ người)."""
    wall_floor(ctx, (70, 74, 76), (40, 42, 44))
    line(ctx, 540, -400, 540, 140, OUT, 3)
    circ(ctx, 540, 158, 18, (255, 230, 160), OUT, 3)
    box(ctx, 120, 300, 240, 640, (60, 52, 44))
    if o.get('chair', True):
        ctx.save(); ctx.translate(740, 1080); ctx.rotate(1.2 if o.get('fallen', True) else 0)
        box(ctx, -60, -150, 120, 20, (90, 70, 52)); box(ctx, -60, -150, 16, 150, (90, 70, 52)); box(ctx, 44, -150, 16, 150, (90, 70, 52))
        box(ctx, -60, -300, 16, 150, (90, 70, 52))
        ctx.restore()


def taxi(ctx, x, y, s=1.0, face=1, door=False, lit=True):
    """Taxi 4 chỗ nhìn ngang (face=1 đầu xe bên phải), mào TAXI trên nóc; kính tối – không thấy người trong xe."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s * face, s)
    body = (214, 214, 206)
    poly(ctx, [(-270, -40), (-262, -118), (-150, -132), (-92, -214), (118, -214), (186, -134), (268, -116), (272, -40)], body)
    box(ctx, -268, -84, 540, 18, (40, 120, 70), None)  # vạch màu hãng
    poly(ctx, [(-74, -198), (6, -198), (6, -138), (-128, -138)], (28, 34, 44))
    poly(ctx, [(26, -198), (110, -198), (166, -138), (26, -138)], (28, 34, 44))
    setc(ctx, (255, 255, 255), 0.12); ctx.move_to(-60, -196); ctx.line_to(-30, -196); ctx.line_to(-70, -140); ctx.line_to(-100, -140); ctx.fill()
    rr(ctx, -40, -244, 90, 30, 8); fs(ctx, (240, 200, 60) if lit else (150, 140, 110), OUT, 3)
    line(ctx, 16, -134, 16, -46, OUT, 3)
    if door:
        poly(ctx, [(26, -136), (150, -134), (210, -40), (60, -30)], (200, 200, 192), OUT, 4)
    for wx in (-165, 165):
        circ(ctx, wx, -40, 48, (26, 26, 28)); circ(ctx, wx, -40, 18, (130, 130, 134))
    circ(ctx, 258, -100, 12, (255, 236, 170), None)
    box(ctx, -272, -104, 14, 20, (200, 50, 40), None)
    ctx.restore()


def bicycle(ctx, x, y, s=1.0, face=1, t=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s * face, s)
    for wx in (-110, 110):
        circ(ctx, wx, -70, 70, None, (30, 30, 32), 10)
        for q in range(6):
            a = q * math.pi / 3 + t * 4
            line(ctx, wx, -70, wx + 64 * math.cos(a), -70 + 64 * math.sin(a), (120, 120, 124), 2)
    pts = [(-110, -70), (-20, -70), (60, -170), (-50, -170), (-110, -70)]
    for i in range(4):
        line(ctx, *pts[i], *pts[i + 1], (60, 96, 120), 10)
    line(ctx, -20, -70, -60, -190, (60, 96, 120), 10)
    line(ctx, 60, -170, 110, -70, (60, 96, 120), 10)
    line(ctx, 60, -170, 70, -215, OUT, 8); line(ctx, 50, -220, 100, -222, OUT, 8)
    rr(ctx, -90, -204, 60, 16, 6); fs(ctx, (30, 30, 32))
    ctx.restore()


def lamp_post(ctx, x, top=300, bottom=WALL + 10, face=1):
    line(ctx, x, bottom, x, top, (40, 40, 44), 10)
    line(ctx, x, top, x + 70 * face, top - 20, (40, 40, 44), 8)
    circ(ctx, x + 76 * face, top - 12, 14, (255, 220, 150), None)
    g = cairo.RadialGradient(x + 76 * face, top - 12, 4, x + 76 * face, top - 12, 160)
    g.add_color_stop_rgba(0, 1, 0.86, 0.6, 0.35); g.add_color_stop_rgba(1, 1, 0.86, 0.6, 0)
    ctx.set_source(g); ctx.arc(x + 76 * face, top - 12, 160, 0, 2 * math.pi); ctx.fill()


def bg_svd(ctx, t, o):
    """Trước cổng một sân vận động lớn lúc chiều tối (vòm khán đài, cổng, cột đèn, vỉa hè rộng)."""
    vgrad(ctx, -400, -400, 1880, 1400, (16, 20, 32), (44, 48, 66))
    # khối khán đài cong + mái vòm
    ctx.move_to(-400, 760); ctx.curve_to(100, 380, 980, 380, 1480, 760); ctx.line_to(1480, WALL); ctx.line_to(-400, WALL); ctx.close_path()
    fs(ctx, (70, 74, 84), OUT, 5)
    ctx.move_to(-400, 700); ctx.curve_to(100, 300, 980, 300, 1480, 700)
    setc(ctx, (150, 156, 166)); ctx.set_line_width(26); ctx.stroke()
    for k in range(-6, 16):
        x = k * 90
        line(ctx, x, 560 + abs(540 - x) * 0.22, x + 10, WALL - 40, (52, 56, 64), 6)
    for k in range(7):  # cửa vòm có đèn
        x = 60 + k * 150
        rr(ctx, x, 760, 90, 160, 40); fs(ctx, (230, 196, 120) if k % 3 else (90, 96, 104), OUT, 4)
    # cổng sắt
    box(ctx, 330, 650, 30, 310, (60, 62, 66)); box(ctx, 720, 650, 30, 310, (60, 62, 66))
    box(ctx, 320, 620, 440, 46, (120, 34, 32), OUT, 4)
    for k in range(9):
        line(ctx, 370 + k * 40, 680, 370 + k * 40, 955, (40, 42, 46), 5)
    vgrad(ctx, -400, WALL, 1880, 960, (74, 76, 80), (20, 22, 24))
    box(ctx, -400, WALL, 1880, 30, (120, 120, 116), OUT, 3)
    for k in range(-4, 12):
        box(ctx, k * 180, 1330, 90, 12, (190, 190, 180), None)
    lamp_post(ctx, 120, 330, WALL + 20, 1); lamp_post(ctx, 960, 330, WALL + 20, -1)
    if o.get('crowd', True):
        people_bg(ctx, 6, WALL + 10, 21, 0.42, xs=[40, 180, 260, 820, 900, 1040])
    if o.get('taxi'):
        taxi(ctx, o.get('tx', 560), o.get('ty', 1250), o.get('ts', 1.05), o.get('tface', 1), door=o.get('door', False))


def bg_ben_xe(ctx, t, o):
    """Bến xe khách chiều tối giáp Tết: mái che, xe khách, biển hiệu, người qua lại, taxi chờ khách."""
    vgrad(ctx, -400, -400, 1880, 1400, (22, 26, 38), (60, 56, 70))
    box(ctx, -400, 200, 1880, 70, (60, 64, 72), OUT, 5)  # mái che
    for k in range(-2, 12):
        box(ctx, k * 130, 270, 16, WALL - 270, (70, 72, 78), OUT, 3)
    box(ctx, 150, 290, 780, 90, (40, 70, 110), OUT, 4)  # biển hiệu (chữ vẽ ở lớp chữ nếu cần)
    for k in range(8):
        box(ctx, 190 + k * 92, 318, 60, 34, (220, 224, 230), None)
    for bx, col in ((-120, (170, 150, 90)), (560, (120, 140, 150))):  # xe khách
        rr(ctx, bx, 540, 620, 360, 30); fs(ctx, col, OUT, 5)
        for q in range(5):
            box(ctx, bx + 30 + q * 115, 580, 95, 120, (40, 50, 64), OUT, 3)
        circ(ctx, bx + 130, 900, 50, (26, 26, 28)); circ(ctx, bx + 490, 900, 50, (26, 26, 28))
    # đèn lồng đỏ ngày Tết
    for k in range(6):
        x = 60 + k * 190
        line(ctx, x, 270, x, 330, OUT, 2)
        rr(ctx, x - 22, 330, 44, 56, 18); fs(ctx, (200, 40, 34), OUT, 3)
    vgrad(ctx, -400, WALL, 1880, 960, (78, 78, 80), (22, 22, 24))
    people_bg(ctx, 7, WALL + 20, 33, 0.45, xs=[20, 120, 330, 450, 700, 860, 1040])
    if o.get('taxi', True):
        taxi(ctx, o.get('tx', 760), o.get('ty', 1240), 0.95, -1)


def bg_quan_net(ctx, t, o):
    """Quán internet: dãy máy tính màn hình sáng xanh, người ngồi chơi (nhìn từ phía sau), biển số máy."""
    wall_floor(ctx, (52, 56, 66), (40, 42, 46), tiles=False)
    for k in range(5):  # đèn ống trần
        box(ctx, 40 + k * 220, 70, 160, 14, (200, 230, 240), None)
    box(ctx, 60, 140, 380, 160, (30, 32, 40), OUT, 4)  # bảng giá giờ chơi
    for q in range(3):
        line(ctx, 90, 190 + q * 36, 400 - q * 40, 190 + q * 36, (120, 200, 220), 6)
    rnd = random.Random(5)
    for row, (y, sc) in enumerate(((560, 0.8), (800, 1.0))):
        box(ctx, -200, y + 120 * sc, 1480, 30 * sc, (70, 58, 50))  # bàn dài
        for k in range(6):
            x = -60 + k * 230 + row * 60
            box(ctx, x, y - 20 * sc, 170 * sc, 120 * sc, (24, 26, 30), OUT, 4)
            ph = t * 2 + k
            vgrad(ctx, x + 8 * sc, y - 12 * sc, 154 * sc, 104 * sc, (40, 110 + 30 * math.sin(ph), 170), (20, 50, 90))
            box(ctx, x + 75 * sc, y + 100 * sc, 20 * sc, 22 * sc, (24, 26, 30), None)
            if rnd.random() < 0.8:  # người ngồi chơi – nhìn từ sau
                circ(ctx, x + 85 * sc, y + 150 * sc, 34 * sc, (26, 24, 26), (14, 14, 16), 3)
                rr(ctx, x + 40 * sc, y + 180 * sc, 90 * sc, 120 * sc, 26 * sc); fs(ctx, rnd.choice([(52, 58, 66), (70, 50, 50), (50, 66, 56)]), (14, 14, 16), 3)
                box(ctx, x + 28 * sc, y + 300 * sc, 114 * sc, 22 * sc, (60, 34, 34), (14, 14, 16), 2)
    if o.get('so'):
        rr(ctx, 700, 520, 110, 70, 10); fs(ctx, (230, 200, 70), OUT, 4)


def bg_phong_kham(ctx, t, o):
    """Phòng khám đa khoa trực đêm: tường trắng xanh, chữ thập đỏ, giường bệnh, cột truyền dịch, tủ thuốc kính,
    bàn trực có sổ, công tắc điện cạnh cửa (opts sw=True làm nổi), cửa sổ đêm. empty=True: giường trống, không chai dịch."""
    night = o.get('night', True)
    wall_floor(ctx, (126, 140, 140) if night else (178, 190, 188), (78, 84, 86))
    box(ctx, -400, 560, 1880, 30, (96, 150, 150), None)  # dải sơn xanh ngang tường
    window(ctx, 60, 170, 260, 300, night=night)
    # chữ thập đỏ trên tường
    box(ctx, 470, 90, 140, 140, (236, 236, 230), OUT, 4, r=14)
    box(ctx, 520, 110, 40, 100, (190, 40, 36), None); box(ctx, 490, 140, 100, 40, (190, 40, 36), None)
    # tủ thuốc kính
    box(ctx, 720, 170, 300, 520, (206, 210, 208), OUT, 5)
    for r in range(4):
        box(ctx, 736, 186 + r * 124, 268, 110, (150, 176, 184), OUT, 3)
        for q in range(5):
            col = [(230, 230, 226), (180, 120, 70), (120, 160, 200), (220, 200, 120)][(q + r) % 4]
            box(ctx, 752 + q * 50, 226 + r * 124, 30, 60, col, OUT, 2, r=6)
    # cửa ra vào + công tắc điện
    box(ctx, 360, 330, 220, 630, (150, 160, 158), OUT, 4)
    box(ctx, 380, 350, 180, 300, (120, 150, 160), OUT, 3)
    circ(ctx, 545, 690, 10, (200, 190, 150))
    sw = o.get('sw', False)
    box(ctx, 610, 600, 60, 90, (236, 234, 226), OUT, 4, r=8)
    box(ctx, 626, 618, 28, 54, (210, 206, 196), OUT, 3, r=4)
    if sw:
        ctx.new_sub_path(); ctx.arc(640, 645, 70 + 6 * math.sin(t * 4), 0, 2 * math.pi)
        setc(ctx, (246, 196, 64)); ctx.set_line_width(6); ctx.stroke()
    # bàn trực
    box(ctx, 60, 760, 330, 34, (150, 132, 108)); box(ctx, 80, 794, 290, 166, (120, 104, 86), OUT, 3)
    box(ctx, 110, 728, 150, 34, (230, 226, 210), OUT, 3)
    box(ctx, 290, 700, 60, 62, (60, 66, 70), OUT, 3, r=6)  # điện thoại bàn
    # giường bệnh
    if not o.get('nobed'):
        box(ctx, 600, 800, 440, 46, (230, 232, 230), OUT, 4, r=10)
        box(ctx, 600, 846, 440, 30, (170, 176, 180), OUT, 3)
        line(ctx, 620, 876, 620, 960, (120, 124, 128), 8); line(ctx, 1020, 876, 1020, 960, (120, 124, 128), 8)
        box(ctx, 610, 770, 120, 40, (240, 240, 236), OUT, 3, r=14)
        box(ctx, 1010, 700, 20, 150, (150, 154, 158), OUT, 3)
    # cột truyền dịch
    px = o.get('pole_x', 580)
    line(ctx, px, 960, px, 520, (150, 154, 158), 8)
    line(ctx, px - 50, 960, px + 50, 960, (120, 124, 128), 8)
    line(ctx, px - 40, 520, px + 40, 520, (150, 154, 158), 6)
    if not o.get('empty'):
        lvl = max(0.15, 1.0 - o.get('drain', 0) * t)
        rr(ctx, px + 10, 530, 56, 110, 14); fs(ctx, (220, 236, 240), OUT, 3, a=0.85)
        box(ctx, px + 14, 530 + 106 * (1 - lvl), 48, 106 * lvl, (180, 220, 230), None)
        line(ctx, px + 38, 640, px + 38, 700, OUT, 2)
        ctx.move_to(px + 38, 700); ctx.curve_to(px + 40, 760, px + 90, 760, px + 120, 800)
        setc(ctx, (200, 210, 214)); ctx.set_line_width(3); ctx.stroke()
    # đèn huỳnh quang trần
    box(ctx, 380, 40, 320, 18, (226, 240, 236), OUT, 3)


def bg_khu_do_thi(ctx, t, o):
    """Khu đô thị mới buổi chiều: dãy biệt thự/nhà liền kề có ban công, cây xanh, vỉa hè, đường nội khu."""
    vgrad(ctx, -400, -400, 1880, 1400, (130, 112, 104), (186, 150, 120))
    circ(ctx, 860, 300, 60, (240, 206, 150), None)
    for k, x in enumerate((-260, 100, 460, 820)):
        col = [(196, 190, 178), (184, 180, 172), (200, 192, 176), (178, 182, 180)][k]
        box(ctx, x, 260, 340, WALL - 260, col)
        poly(ctx, [(x - 20, 270), (x + 170, 180), (x + 360, 270)], (120, 70, 56))
        for fy in (320, 560):
            box(ctx, x + 40, fy, 110, 140, (70, 84, 96), OUT, 3)
            box(ctx, x + 190, fy, 110, 140, (70, 84, 96), OUT, 3)
            box(ctx, x + 20, fy + 150, 300, 16, (150, 146, 140), OUT, 3)  # ban công
            for q in range(9):
                line(ctx, x + 30 + q * 34, fy + 150, x + 30 + q * 34, fy + 110, (90, 88, 86), 3)
        box(ctx, x + 110, 760, 120, 200, (96, 78, 60), OUT, 3)
        line(ctx, x + 330, 250, x + 330, WALL, (60, 60, 62), 3)  # dây chống sét/ống thoát
    tree(ctx, 280, WALL, 1.1); tree(ctx, 960, WALL, 1.0)
    vgrad(ctx, -400, WALL, 1880, 960, (110, 106, 100), (30, 28, 26))
    box(ctx, -400, WALL, 1880, 36, (150, 146, 136), OUT, 3)
    if o.get('bike', True):
        motorbike(ctx, o.get('bx', 860), WALL + 140, 0.7, (30, 30, 34), -1)



# ---- 09/12/2026: vụ "Cuộc gọi từ Campuchia" – xe 16 chỗ, bờ sông đêm, quán cà phê vỉa hè, quán bi-a
def van16(ctx, x, y, s=1.0, face=1, curtain=True, door=False):
    """Xe khách 16 chỗ nhìn ngang, kính tối kéo rèm – không thấy người trong xe."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s * face, s)
    body = (188, 190, 186)
    poly(ctx, [(-330, -40), (-330, -250), (-300, -270), (190, -270), (250, -200), (330, -150), (330, -40)], body)
    box(ctx, -330, -120, 660, 16, (60, 90, 130), None)
    for q in range(4):
        x0 = -300 + q * 120
        box(ctx, x0, -246, 100, 80, (26, 32, 42), OUT, 3)
        if curtain:
            for k in range(5):
                line(ctx, x0 + 10 + k * 20, -244, x0 + 10 + k * 20, -168, (150, 120, 90), 5, 0.75)
    poly(ctx, [(186, -246), (236, -196), (236, -166), (186, -166)], (26, 32, 42))
    line(ctx, 170, -264, 170, -46, OUT, 3)
    if door:
        poly(ctx, [(60, -250), (160, -250), (200, -40), (90, -36)], (176, 178, 174), OUT, 4)
    for wx in (-220, 220):
        circ(ctx, wx, -40, 50, (26, 26, 28)); circ(ctx, wx, -40, 19, (130, 130, 134))
    circ(ctx, 318, -110, 12, (255, 236, 170), None)
    box(ctx, -334, -110, 14, 22, (200, 50, 40), None)
    ctx.restore()


def bg_song(ctx, t, o):
    """Bờ sông miền Tây lúc rạng sáng/đêm: mặt nước phản chiếu, dừa nước, xuồng, cột điện bờ bên kia.
    opts tod 'dem'|'sang'; sack=True: một bao tải nhỏ trôi xa giữa sông (không chi tiết); boat; bank (bờ đất gần)."""
    tod = o.get('tod', 'dem')
    sky = {'dem': (22, 28, 42), 'sang': (120, 112, 120), 'ngay': (150, 168, 176)}[tod]
    vgrad(ctx, -400, -400, 1880, 1060, tuple(v * 0.55 for v in sky), sky)
    if tod == 'sang':
        circ(ctx, 820, 560, 54, (236, 190, 140), None)
    # bờ bên kia
    ctx.move_to(-400, 640)
    for x in range(-400, 1500, 80):
        ctx.line_to(x, 610 + 22 * math.sin(x / 90.0))
    ctx.line_to(1480, 680); ctx.line_to(-400, 680); ctx.close_path(); setc(ctx, (38, 52, 44) if tod != 'ngay' else (70, 96, 74)); ctx.fill()
    rnd = random.Random(21)
    for k in range(16):  # dừa nước bờ xa
        x = -300 + k * 110 + rnd.uniform(-20, 20)
        for a in (-0.8, -0.4, 0.0, 0.4, 0.8):
            line(ctx, x, 660, x + 70 * math.sin(a), 660 - 90 * math.cos(a), (30, 46, 36), 6)
    for x in (120, 700):  # cột điện bên kia
        line(ctx, x, 660, x, 420, (30, 30, 34), 6); line(ctx, x - 40, 440, x + 40, 440, (30, 30, 34), 5)
    line(ctx, -400, 450, 1480, 470, (30, 30, 34), 2)
    # mặt nước
    wc = (30, 40, 52) if tod == 'dem' else (90, 98, 106)
    vgrad(ctx, -400, 680, 1880, 700, wc, tuple(v * 0.6 for v in wc))
    for k in range(26):
        y = 700 + k * 26
        off = (t * 30 + k * 37) % 200
        for q in range(-2, 9):
            line(ctx, q * 200 - off, y, q * 200 - off + 90, y, (150, 170, 190) if tod == 'dem' else (190, 196, 200), 2, 0.25)
    if tod == 'sang':
        for k in range(10):
            line(ctx, 780 - k * 6, 700 + k * 40, 860 + k * 6, 700 + k * 40, (240, 200, 150), 4, 0.35)
    if o.get('boat', True):
        bx = 260 + 20 * math.sin(t * 0.6)
        poly(ctx, [(bx - 150, 900), (bx + 150, 900), (bx + 110, 940), (bx - 110, 940)], (70, 50, 36))
        line(ctx, bx + 60, 900, bx + 160, 820, (60, 44, 30), 5)
    if o.get('sack'):
        sx = o.get('sx', 760) + 8 * math.sin(t * 0.8)
        sy = 1000 + 6 * math.sin(t * 1.3)
        ctx.save(); ctx.translate(sx, sy); ctx.scale(1, 0.4)
        ctx.new_sub_path(); ctx.arc(0, 0, 70, 0, 2 * math.pi); ctx.restore(); fs(ctx, (96, 90, 70), OUT, 3)
        for q in range(3):
            ctx.new_sub_path(); ctx.save(); ctx.translate(sx, sy + 10); ctx.scale(1, 0.25)
            ctx.arc(0, 0, 100 + q * 40 + (t * 30) % 40, 0, 2 * math.pi); ctx.restore()
            setc(ctx, (160, 170, 180), 0.25); ctx.set_line_width(2); ctx.stroke()
    if o.get('bank', True):  # bờ đất gần + cỏ
        ctx.move_to(-400, 1500)
        for x in range(-400, 1500, 60):
            ctx.line_to(x, 1360 + 30 * math.sin(x / 70.0))
        ctx.line_to(1480, 1920 + 400); ctx.line_to(-400, 1920 + 400); ctx.close_path(); setc(ctx, (52, 46, 36)); ctx.fill()
        grass(ctx, 1340, 1420, seed=17, col=(48, 62, 42))
    if tod == 'dem':
        circ(ctx, 120, 420, 10, (255, 220, 150), None)


def bg_quan_cafe(ctx, t, o):
    """Quán cà phê vỉa hè buổi sáng ở khu cư xá: mái hiên bạt, bàn ghế nhựa thấp, xe máy gửi, cây, người ngồi uống."""
    tod = o.get('tod', 'sang')
    sky = (150, 160, 166) if tod != 'dem' else (24, 30, 44)
    vgrad(ctx, -400, -400, 1880, 1000, tuple(v * 0.7 for v in sky), sky)
    for k, x in enumerate((-260, 140, 520, 900)):  # dãy nhà cư xá 4 tầng
        col = [(170, 160, 140), (150, 156, 150), (176, 166, 150), (156, 150, 140)][k]
        box(ctx, x, 120, 380, WALL - 120, col)
        for fy in range(170, WALL - 280, 150):
            for fx in (40, 210):
                box(ctx, x + fx, fy, 120, 90, (70, 84, 96), OUT, 3)
            box(ctx, x + 20, fy + 96, 340, 12, (110, 104, 96), OUT, 2)
    box(ctx, -400, WALL - 290, 1880, 40, (150, 46, 42), OUT, 4)  # mái bạt
    for k in range(-4, 16):
        poly(ctx, [(k * 110, WALL - 250), (k * 110 + 55, WALL - 220), (k * 110 + 110, WALL - 250)], (170, 60, 52), OUT, 2)
    box(ctx, 60, WALL - 430, 300, 110, (40, 36, 34), OUT, 4)  # bảng hiệu cà phê (không chữ)
    for q in range(3):
        line(ctx, 90, WALL - 400 + q * 28, 330 - q * 50, WALL - 400 + q * 28, (220, 190, 120), 6)
    vgrad(ctx, -400, WALL, 1880, 960, (120, 116, 108), (40, 38, 36))
    box(ctx, -400, WALL, 1880, 30, (160, 156, 146), OUT, 3)
    tree(ctx, 980, WALL + 10, 1.1)
    for k, x in enumerate((120, 420, 760)):  # bàn ghế nhựa thấp
        box(ctx, x - 70, WALL + 170, 140, 16, (60, 110, 150), OUT, 3)
        line(ctx, x - 50, WALL + 186, x - 60, WALL + 260, OUT, 5); line(ctx, x + 50, WALL + 186, x + 60, WALL + 260, OUT, 5)
        box(ctx, x - 16, WALL + 140, 32, 30, (120, 80, 50), OUT, 2)
        for sx in (-120, 120):
            box(ctx, x + sx - 30, WALL + 200, 60, 12, (190, 60, 50), OUT, 2)
            line(ctx, x + sx - 24, WALL + 212, x + sx - 26, WALL + 260, OUT, 4); line(ctx, x + sx + 24, WALL + 212, x + sx + 26, WALL + 260, OUT, 4)
    if o.get('bikes', True):
        motorbike(ctx, 60, WALL + 80, 0.5, (60, 70, 90)); motorbike(ctx, 260, WALL + 84, 0.5, (90, 60, 60))
    if o.get('people', True):
        people_bg(ctx, 3, WALL + 250, 41, 0.5, xs=[300, 540, 880])


def bg_quan_bida(ctx, t, o):
    """Quán bi-a: bàn nỉ xanh dưới đèn chụp thấp, giá cơ trên tường, khói, người chơi nền."""
    wall_floor(ctx, (64, 60, 58), (44, 40, 38), tiles=False)
    for x in (300, 780):
        line(ctx, x, -400, x, 420, OUT, 3)
        poly(ctx, [(x - 150, 500), (x - 110, 420), (x + 110, 420), (x + 150, 500)], (40, 70, 50))
        box(ctx, x - 140, 496, 280, 12, (255, 226, 160), None)
    box(ctx, 840, 160, 200, 300, (90, 66, 46), OUT, 4)  # giá cơ
    for q in range(6):
        line(ctx, 860 + q * 30, 180, 866 + q * 30, 440, (200, 170, 120), 6)
    box(ctx, 60, 180, 260, 140, (40, 40, 44), OUT, 4)  # bảng điểm
    for q in range(3):
        line(ctx, 90, 220 + q * 30, 290, 220 + q * 30, (200, 200, 190), 4)
    for x in (300, 780):  # bàn bi-a
        box(ctx, x - 220, 820, 440, 120, (90, 60, 40), OUT, 5)
        box(ctx, x - 196, 826, 392, 80, (40, 110, 70), None)
        for q, c in enumerate([(230, 200, 60), (200, 40, 40), (240, 240, 236), (40, 60, 160)]):
            circ(ctx, x - 100 + q * 60, 860 + (q % 2) * 18, 12, c, OUT, 2)
        line(ctx, x - 180, 940, x - 170, 1040, OUT, 10); line(ctx, x + 180, 940, x + 170, 1040, OUT, 10)
    setc(ctx, (220, 220, 220), 0.05)
    for k in range(4):
        ctx.new_sub_path(); ctx.arc(300 + k * 160, 380 + 20 * math.sin(t + k), 90, 0, 2 * math.pi); ctx.fill()


BGS = {
    'office': bg_office, 'phong_tro': bg_phong_tro, 'pho': bg_pho, 'hem': bg_hem,
    'tiem_cam_do': bg_tiem_cam_do, 'lang_tre': bg_lang_tre, 'duong': bg_duong, 'lab': bg_lab,
    'nha_que': bg_nha_que, 'phong_khach': bg_phong_khach, 'court': bg_court, 'hoi_cung': bg_hoi_cung,
    'trong': bg_trong, 'svd': bg_svd, 'ben_xe': bg_ben_xe, 'quan_net': bg_quan_net,
    'phong_kham': bg_phong_kham, 'khu_do_thi': bg_khu_do_thi,
    'song': bg_song, 'quan_cafe': bg_quan_cafe, 'quan_bida': bg_quan_bida,
}
ALIAS = {
    'phong_tro_dem': ('phong_tro', {'night': True}), 'phong_tro_ngay': ('phong_tro', {'night': False}),
    'pho_dem': ('pho', {'tod': 'dem'}), 'pho_ngay': ('pho', {'tod': 'ngay'}), 'pho_chieu': ('pho', {'tod': 'chieu'}),
    'pho_sang': ('pho', {'tod': 'sang'}), 'hem_dem': ('hem', {'night': True}), 'hem_ngay': ('hem', {'night': False}),
    'lang_tre_sang': ('lang_tre', {'tod': 'sang'}), 'lang_tre_ngay': ('lang_tre', {'tod': 'ngay'}),
    'lang_tre_dem': ('lang_tre', {'tod': 'dem'}), 'duong_sang': ('duong', {'tod': 'sang'}), 'duong_dem': ('duong', {'tod': 'dem'}),
    'phong_khach_dem': ('phong_khach', {'night': True}), 'phong_trong': ('trong', {}),
    'svd_taxi': ('svd', {'taxi': True}), 'duong_ngay': ('duong', {'tod': 'ngay'}),
    'phong_kham_trong': ('phong_kham', {'empty': True, 'nobed': False}),
    'song_dem': ('song', {'tod': 'dem'}), 'song_sang': ('song', {'tod': 'sang'}), 'song_ngay': ('song', {'tod': 'ngay'}),
}
# nguồn sáng theo bối cảnh: (x, y, kiểu) – kiểu 'lamp' nón sáng ấm, 'window' vệt chéo, 'sun', 'night'
LIGHT_BG = {
    'office': (520, 300, 'lamp'), 'phong_tro': (540, 130, 'lamp'), 'pho': (900, 370, 'night'), 'hem': (380, 300, 'night'),
    'tiem_cam_do': (540, 0, 'lamp'), 'lang_tre': (800, 0, 'sun'), 'duong': (200, 820, 'sun'), 'lab': (540, 0, 'lamp'),
    'nha_que': (900, 0, 'sun'), 'phong_khach': (260, 380, 'window'), 'court': (540, 0, 'lamp'), 'hoi_cung': (540, 362, 'lamp'),
    'trong': (540, 158, 'lamp'), 'svd': (196, 318, 'night'), 'ben_xe': (540, 240, 'lamp'), 'quan_net': (540, 70, 'lamp'),
    'phong_kham': (540, 50, 'lamp'), 'khu_do_thi': (860, 300, 'sun'),
    'song': (120, 420, 'night'), 'quan_cafe': (860, 200, 'sun'), 'quan_bida': (540, 500, 'lamp'),
}


def draw_bg(ctx, name, t, opts=None):
    o = dict(opts or {})
    if name in ALIAS:
        base, extra = ALIAS[name]
        extra = dict(extra); extra.update(o); o = extra; name = base
    BGS.get(name, bg_office)(ctx, t, o)
    return name


# ------------------------------------------------------------------ rối nước
ROLES = {
    # thân, viền thân, có mũ, kiểu tóc, kính
    'canbo': dict(body=(64, 98, 76), hat='police', hair='short'),
    'trinhsat': dict(body=(64, 98, 76), hat='police', hair='short', glasses=True),
    'dieutra': dict(body=(64, 98, 76), hat='police', hair='short'),
    'giamdinh': dict(body=(214, 216, 210), hat=None, hair='short', glasses=True),
    'phapy': dict(body=(214, 216, 210), hat=None, hair='short'),
    'thamphan': dict(body=(118, 34, 36), hat=None, hair='short', glasses=True),
    'hungthu': dict(body=(58, 60, 66), hat=None, hair='short'),
    'dan_ong': dict(body=(98, 104, 112), hat=None, hair='short'),
    'phu_nu': dict(body=(120, 84, 110), hat=None, hair='long'),
    'em_gai': dict(body=(96, 110, 140), hat=None, hair='long'),
    'nguoi_chan_bo': dict(body=(120, 110, 86), hat='non_la', hair='short'),
    'ong_lao': dict(body=(110, 112, 116), hat=None, hair='white'),
    'chu_tiem': dict(body=(140, 116, 70), hat=None, hair='short', glasses=True),
    'luatsu': dict(body=(40, 44, 54), hat=None, hair='short'),
}
SKIN = (222, 196, 170)


def ease(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


def act_pose(act, lt, dur, face):
    """Trả về dict tư thế theo hành động và thời gian cục bộ lt (giây)."""
    p = dict(dx=0.0, dy=0.0, bob=0.0, tilt=0.0, lean=0.0, la=(-0.15, 0.25), ra=(0.15, 0.25),
             mouth=0.0, eyes='open', item_l=None, item_r=None, crouch=0.0, shake=0.0, brow=0.0, look_up=0.0)
    w = 2 * math.pi
    a = act
    if a in ('walk', 'run', 'sneak', 'flee', 'exit', 'ride'):
        sp = {'walk': 2.0, 'run': 3.6, 'sneak': 1.2, 'flee': 3.6, 'exit': 2.0, 'ride': 0}[a]
        if sp:
            p['bob'] = abs(math.sin(lt * w * sp / 2)) * (14 if a in ('run', 'flee') else 8)
            sw = math.sin(lt * w * sp / 2) * (0.5 if a in ('run', 'flee') else 0.3)
            p['la'] = (-sw, 0.3); p['ra'] = (sw, 0.3)
            p['lean'] = 0.08 if a in ('run', 'flee') else (0.05 if a == 'sneak' else 0.0)
            if a == 'sneak':
                p['crouch'] = 0.12
        else:
            p['la'] = (0.9, 0.3); p['ra'] = (0.9, 0.3)
    elif a == 'talk':
        p['mouth'] = 0.5 + 0.5 * math.sin(lt * 14)
        p['ra'] = (0.9 + 0.35 * math.sin(lt * 3.2), -0.6 - 0.3 * math.sin(lt * 3.2))
        p['tilt'] = 0.05 * math.sin(lt * 2)
    elif a == 'argue':
        p['mouth'] = 0.6 + 0.4 * math.sin(lt * 18)
        p['ra'] = (1.1 + 0.5 * math.sin(lt * 7), -0.9)
        p['la'] = (-1.1 - 0.4 * math.sin(lt * 7 + 1), -0.8)
        p['brow'] = 1.0
        p['bob'] = abs(math.sin(lt * 7)) * 6
    elif a == 'point':
        k = ease(lt / 0.5)
        p['ra'] = (0.15 + k * 1.35, 0.25 - k * 0.25)
        p['mouth'] = 0.3 + 0.3 * math.sin(lt * 10) if lt > 0.5 else 0.0
    elif a == 'nod':
        p['tilt'] = 0.0; p['dy_head'] = 8 * abs(math.sin(lt * 5))
    elif a == 'shake_head':
        p['tilt'] = 0.14 * math.sin(lt * 9)
    elif a == 'look':
        p['ra'] = (1.6, -2.3)
        p['tilt'] = 0.08 * math.sin(lt * 1.5)
        p['look_up'] = 1.0
    elif a == 'search':
        p['ra'] = (1.2, -0.3); p['item_r'] = 'kinh_lup'
        p['crouch'] = 0.18; p['lean'] = 0.12
        p['dx'] = 30 * math.sin(lt * 1.3)
    elif a == 'read':
        p['la'] = (0.9, -1.2); p['ra'] = (-0.9, 1.2); p['item_r'] = 'giay'
        p['tilt'] = 0.06
    elif a == 'write':
        p['la'] = (0.8, -1.0); p['item_l'] = 'so'
        p['ra'] = (0.7 + 0.08 * math.sin(lt * 12), -0.9); p['item_r'] = 'but'
        p['tilt'] = 0.1
    elif a == 'phone':
        p['ra'] = (1.9, -2.6); p['item_r'] = 'dt'
        p['mouth'] = 0.4 + 0.4 * math.sin(lt * 11)
    elif a == 'phone_read':
        p['ra'] = (0.9, -1.3); p['item_r'] = 'dt'; p['tilt'] = 0.12
    elif a == 'knock':
        p['ra'] = (1.4, -1.2 + 0.35 * max(0, math.sin(lt * 12)))
    elif a == 'give':
        k = ease(lt / 0.7)
        p['ra'] = (0.2 + k * 1.2, 0.2 - k * 0.2); p['item_r'] = 'giay'
    elif a == 'crouch':
        p['crouch'] = 0.3 * ease(lt / 0.5); p['ra'] = (0.8, 0.4); p['lean'] = 0.1
    elif a == 'turn':
        p['face_flip'] = lt > 0.35
    elif a == 'shock':
        k = ease(lt / 0.25)
        p['la'] = (-2.2 * k, -0.6 * k); p['ra'] = (2.2 * k, -0.6 * k)
        p['bob'] = 18 * math.exp(-lt * 6) * k; p['eyes'] = 'wide'; p['mouth'] = 0.9
    elif a == 'tremble':
        p['shake'] = 3.0; p['la'] = (0.7, -1.0); p['ra'] = (-0.7, 1.0); p['eyes'] = 'wide'
    elif a == 'sad':
        p['tilt'] = 0.18; p['look_down'] = 1; p['la'] = (0.05, 0.1); p['ra'] = (-0.05, 0.1); p['eyes'] = 'down'
    elif a == 'wait':
        p['bob'] = 2 * math.sin(lt * 2); p['la'] = (0.4, 0.6); p['ra'] = (-0.4, 0.6)
    elif a == 'carry':
        p['la'] = (0.6, -0.6); p['ra'] = (0.6, -0.6); p['item_r'] = 'bao'
        p['bob'] = abs(math.sin(lt * 5)) * 6
    elif a == 'stamp':
        p['ra'] = (1.0, -0.6 + 0.5 * max(0, math.sin(lt * 4))); p['item_r'] = 'dau'
    elif a == 'cuff':  # bị dẫn giải: hai tay trước bụng
        p['la'] = (0.5, -0.9); p['ra'] = (-0.5, 0.9); p['item_r'] = 'cong'; p['tilt'] = 0.12; p['eyes'] = 'down'
    elif a == 'type':
        p['la'] = (0.7, -0.4 + 0.2 * math.sin(lt * 16)); p['ra'] = (-0.7, 0.4 + 0.2 * math.sin(lt * 16 + 1))
    # nhịp thở – không ai đứng yên tuyệt đối
    p['bob'] += 2.5 * math.sin(lt * 2.4)
    return p


def _arm(ctx, sx, sy, ang1, ang2, L, col, k):
    ex = sx + math.sin(ang1) * L
    ey = sy + math.cos(ang1) * L
    hx = ex + math.sin(ang1 + ang2) * L
    hy = ey + math.cos(ang1 + ang2) * L
    for (x1, y1, x2, y2) in ((sx, sy, ex, ey), (ex, ey, hx, hy)):
        line(ctx, x1, y1, x2, y2, OUT, 26 * k)
        line(ctx, x1, y1, x2, y2, col, 18 * k)
    circ(ctx, ex, ey, 8 * k, (200, 160, 70), OUT, 2.5 * k)
    circ(ctx, sx, sy, 7 * k, (200, 160, 70), OUT, 2.5 * k)
    circ(ctx, hx, hy, 12 * k, SKIN, OUT, 3 * k)
    return hx, hy


def _item(ctx, kind, x, y, k, face):
    if kind == 'giay':
        ctx.save(); ctx.translate(x, y - 30 * k); ctx.rotate(0.15 * face)
        box(ctx, -26 * k, -36 * k, 52 * k, 70 * k, (236, 236, 228), OUT, 3 * k)
        for q in range(3):
            line(ctx, -16 * k, (-18 + q * 14) * k, 16 * k, (-18 + q * 14) * k, (110, 110, 116), 3 * k)
        ctx.restore()
    elif kind == 'so':
        box(ctx, x - 30 * k, y - 50 * k, 60 * k, 76 * k, (150, 60, 50), OUT, 3 * k)
    elif kind == 'but':
        line(ctx, x, y, x + 10 * k * face, y - 40 * k, (40, 40, 60), 6 * k)
    elif kind == 'dt':
        box(ctx, x - 12 * k, y - 34 * k, 24 * k, 46 * k, (30, 32, 36), OUT, 3 * k, r=5 * k)
        box(ctx, x - 8 * k, y - 29 * k, 16 * k, 32 * k, (110, 170, 200), None, r=3 * k)
    elif kind == 'kinh_lup':
        line(ctx, x, y, x + 34 * k * face, y - 34 * k, (60, 44, 30), 9 * k)
        circ(ctx, x + 52 * k * face, y - 52 * k, 26 * k, (190, 220, 230), OUT, 6 * k)
    elif kind == 'bao':
        rr(ctx, x - 40 * k, y - 60 * k, 80 * k, 70 * k, 14 * k); fs(ctx, (200, 196, 176), OUT, 3 * k)
    elif kind == 'dau':
        box(ctx, x - 14 * k, y - 10 * k, 28 * k, 30 * k, (140, 40, 36), OUT, 3 * k)
    elif kind == 'cong':
        circ(ctx, x, y, 12 * k, None, (170, 170, 176), 5 * k)


def puppet(ctx, x, y, role='canbo', act='wait', lt=0.0, dur=3.0, face=1, s=1.0, expr='neutral', dim=1.0):
    R = ROLES.get(role, ROLES['dan_ong'])
    acts = act.split('>')
    if len(acts) > 1:
        seg = dur / len(acts)
        i = min(len(acts) - 1, int(lt / max(0.01, seg)))
        act, lt = acts[i], lt - i * seg
    p = act_pose(act, lt, dur, face)
    if p.get('face_flip'):
        face = -face
    k = s
    sh = p['shake'] * math.sin(lt * 60) if p['shake'] else 0
    bx = x + p['dx'] * k + sh
    cy = p['crouch'] * 120 * k
    by = y - p['bob'] * k + cy
    # bóng đổ
    ctx.save(); ctx.translate(bx + 40 * k, y + 6 * k); ctx.scale(1, 0.18)
    ctx.new_sub_path(); ctx.arc(0, 0, 110 * k, 0, 2 * math.pi); ctx.restore()
    setc(ctx, (0, 0, 0), 0.35); ctx.fill()
    ctx.save(); ctx.translate(bx, by); ctx.rotate(p['lean'] * face)
    # đế váy rối (khối gỗ sơn son)
    poly(ctx, [(-70 * k, 0), (70 * k, 0), (58 * k, -96 * k), (-58 * k, -96 * k)], (110, 32, 30), OUT, 4 * k)
    box(ctx, -64 * k, -22 * k, 128 * k, 10 * k, (196, 150, 60), OUT, 2 * k)
    box(ctx, -60 * k, -96 * k, 120 * k, 10 * k, (196, 150, 60), OUT, 2 * k)
    for q in (-36, 0, 36):
        ctx.new_sub_path(); ctx.arc((q) * k, -56 * k, 10 * k, math.pi * 0.9, math.pi * 2.2)
        setc(ctx, (220, 180, 90)); ctx.set_line_width(4 * k); ctx.stroke()
    # thân
    body = R['body']
    poly(ctx, [(-50 * k, -96 * k), (50 * k, -96 * k), (42 * k, -230 * k), (-42 * k, -230 * k)], body, OUT, 4 * k)
    line(ctx, -16 * k, -220 * k, -22 * k, -110 * k, (255, 255, 255), 5 * k, 0.25)  # vệt sơn bóng
    if R.get('hat') == 'police':
        box(ctx, -46 * k, -120 * k, 92 * k, 10 * k, (180, 150, 70), None)
        circ(ctx, -20 * k, -200 * k, 4 * k, (200, 170, 70), None); circ(ctx, 20 * k, -200 * k, 4 * k, (200, 170, 70), None)
    if role == 'giamdinh' or role == 'phapy':
        line(ctx, 0, -228 * k, 0, -100 * k, (150, 150, 150), 3 * k)
    # tay
    sxl, sxr, sy = -40 * k, 40 * k, -212 * k
    L = 62 * k
    la1, la2 = p['la']; ra1, ra2 = p['ra']
    # tay xa (sau) vẽ trước
    hand_l = _arm(ctx, sxl * face, sy, -la1 * face - 0.12 * face, -la2 * face, L, tuple(v * 0.85 for v in body), k)
    # cổ + đầu
    hy = -300 * k + p.get('dy_head', 0) * k
    ctx.save(); ctx.translate(0, hy); ctx.rotate(p['tilt'] * face)
    box(ctx, -12 * k, 30 * k, 24 * k, 50 * k, SKIN, OUT, 3 * k)
    hair = R.get('hair')
    hc = (34, 30, 30) if hair != 'white' else (220, 220, 214)
    if hair == 'long':
        rr(ctx, -64 * k, -58 * k, 128 * k, 140 * k, 50 * k); fs(ctx, hc, OUT, 4 * k)
    circ(ctx, 0, 0, 56 * k, SKIN, OUT, 4 * k)
    # tóc
    ctx.new_sub_path(); ctx.arc(0, 0, 56 * k, math.pi * 1.0, math.pi * 2.0)
    ctx.line_to(56 * k, -6 * k)
    ctx.curve_to(30 * k, -30 * k, -30 * k, -30 * k, -56 * k, -6 * k)
    ctx.close_path(); fs(ctx, hc, OUT, 4 * k)
    # mặt
    ex = 20 * k
    eyes = p['eyes']
    for sgn in (-1, 1):
        exx = sgn * ex + 6 * k * face
        if eyes == 'wide':
            circ(ctx, exx, 2 * k, 9 * k, (250, 250, 250), OUT, 2.5 * k)
            circ(ctx, exx, 2 * k, 4 * k, OUT, None)
        elif eyes == 'down':
            line(ctx, exx - 8 * k, 6 * k, exx + 8 * k, 6 * k, OUT, 4 * k)
        else:
            blink = (lt % 3.7) < 0.12
            if blink:
                line(ctx, exx - 8 * k, 2 * k, exx + 8 * k, 2 * k, OUT, 4 * k)
            else:
                ctx.save(); ctx.translate(exx, 2 * k); ctx.scale(1, 0.62)
                ctx.new_sub_path(); ctx.arc(0, 0, 10 * k, 0, 2 * math.pi); ctx.restore()
                fs(ctx, (250, 250, 246), OUT, 2.5 * k)
                circ(ctx, exx + 2 * k * face, 2 * k - p['look_up'] * 3 * k, 4.5 * k, OUT, None)
                line(ctx, exx - 10 * k, -4 * k, exx + 10 * k, -4 * k, OUT, 3 * k)
        bro = -14 * k
        line(ctx, exx - 10 * k, bro + sgn * p['brow'] * 4 * k, exx + 10 * k, bro - sgn * p['brow'] * 4 * k, OUT, 3 * k)
    if R.get('glasses'):
        for sgn in (-1, 1):
            circ(ctx, sgn * ex + 6 * k * face, 2 * k, 15 * k, None, OUT, 3 * k)
        line(ctx, -5 * k + 6 * k * face, 2 * k, 5 * k + 6 * k * face, 2 * k, OUT, 3 * k)
    setc(ctx, (220, 120, 110), 0.55)
    for sgn in (-1, 1):
        ctx.new_sub_path(); ctx.arc(sgn * 30 * k + 4 * k * face, 22 * k, 10 * k, 0, 2 * math.pi); ctx.fill()
    mo = p['mouth']
    if mo > 0.15:
        ctx.save(); ctx.translate(6 * k * face, 32 * k); ctx.scale(1, 0.4 + mo * 0.8)
        ctx.new_sub_path(); ctx.arc(0, 0, 7 * k, 0, 2 * math.pi); ctx.restore(); fs(ctx, (90, 30, 30), OUT, 2 * k)
    else:
        line(ctx, 0 + 6 * k * face, 32 * k, 12 * k + 6 * k * face, 31 * k, OUT, 3 * k)
    # mũ
    hat = R.get('hat')
    if hat == 'police':
        poly(ctx, [(-58 * k, -40 * k), (58 * k, -48 * k), (66 * k, -92 * k), (-50 * k, -84 * k)], (60, 96, 74), OUT, 4 * k)
        poly(ctx, [(-62 * k, -38 * k), (66 * k, -48 * k), (70 * k, -36 * k), (-60 * k, -28 * k)], (30, 34, 32), OUT, 3 * k)
        circ(ctx, 4 * k, -64 * k, 9 * k, (220, 190, 80), OUT, 2.5 * k)
    elif hat == 'non_la':
        poly(ctx, [(-96 * k, -20 * k), (96 * k, -20 * k), (0, -110 * k)], (210, 190, 140), OUT, 4 * k)
    ctx.restore()
    # thân tay gần
    hand_r = _arm(ctx, sxr * face, sy, ra1 * face, ra2 * face, L, body, k)
    if p['item_r']:
        _item(ctx, p['item_r'], hand_r[0], hand_r[1], k, face)
    if p['item_l']:
        _item(ctx, p['item_l'], hand_l[0], hand_l[1], k, face)
    ctx.restore()
    return (bx, by - 400 * k)  # đỉnh đầu (để treo bảng tên)


# ------------------------------------------------------------------ vật chứng (cận cảnh)
def ins_backdrop(ctx, kind='desk'):
    if kind == 'desk':
        vgrad(ctx, -400, -400, 1880, 2700, (52, 46, 40), (20, 18, 16))
        for k in range(14):
            line(ctx, -400, 200 + k * 110, 1480, 230 + k * 110, (70, 60, 50), 3, 0.5)
    else:
        vgrad(ctx, -400, -400, 1880, 2700, (30, 34, 42), (12, 14, 18))


def ins_dien_thoai(ctx, t, o):
    ins_backdrop(ctx, 'dark')
    ctx.save(); ctx.translate(540, 760)
    rr(ctx, -270, -470, 540, 920, 50); fs(ctx, (24, 26, 30), OUT, 6)
    rr(ctx, -244, -430, 488, 840, 22); fs(ctx, (226, 228, 224), None)
    box(ctx, -244, -430, 488, 84, (60, 80, 110), None)
    circ(ctx, 0, -450, 7, (60, 60, 64), None)
    ctx.restore()


def ins_sim(ctx, t, o):
    ins_backdrop(ctx, 'desk')
    ctx.save(); ctx.translate(540, 760); ctx.rotate(-0.12)
    poly(ctx, [(-200, -260), (140, -260), (200, -200), (200, 260), (-200, 260)], (230, 230, 226), OUT, 6)
    rr(ctx, -110, -90, 220, 180, 20); fs(ctx, (210, 176, 90), OUT, 5)
    for q in (-1, 1):
        line(ctx, -110, q * 30, 110, q * 30, OUT, 4); line(ctx, q * 40, -90, q * 40, 90, OUT, 4)
    ctx.restore()


def ins_nut_ao(ctx, t, o):
    ins_backdrop(ctx, 'desk')
    # túi niêm phong vật chứng
    ctx.save(); ctx.translate(540, 760); ctx.rotate(0.06)
    rr(ctx, -300, -340, 600, 680, 20); fs(ctx, (200, 206, 210), OUT, 5, a=0.35)
    box(ctx, -300, -340, 600, 60, (170, 40, 36), OUT, 4)
    circ(ctx, 0, 40, 120, (120, 70, 150), OUT, 8)
    circ(ctx, 0, 40, 92, None, (90, 50, 120), 6)
    for dx, dy in ((-30, 10), (30, 10), (-30, 70), (30, 70)):
        circ(ctx, dx, dy, 14, (40, 24, 56), OUT, 3)
    ctx.restore()


def ins_giay_cam_do(ctx, t, o):
    ins_backdrop(ctx, 'desk')
    ctx.save(); ctx.translate(540, 760); ctx.rotate(-0.05)
    box(ctx, -300, -380, 600, 760, (232, 222, 196), OUT, 6)
    box(ctx, -300, -380, 600, 90, (150, 40, 36), OUT, 5)
    for q in range(8):
        line(ctx, -250, -220 + q * 70, 250 - (q % 3) * 60, -220 + q * 70, (120, 110, 96), 5)
    motorbike(ctx, 0, 300, 0.75, (60, 60, 64))
    ctx.restore()


def ins_adn(ctx, t, o):
    ins_backdrop(ctx, 'dark')
    ctx.save(); ctx.translate(540, 760)
    for q in range(26):
        y = -380 + q * 30
        ph = q * 0.5 + t * 1.5
        x1, x2 = 160 * math.sin(ph), 160 * math.sin(ph + math.pi)
        line(ctx, x1, y, x2, y, (90, 140, 160), 6)
        circ(ctx, x1, y, 12, (110, 220, 210), None)
        circ(ctx, x2, y, 12, (230, 180, 90), None)
    ctx.restore()


def ins_ho_so(ctx, t, o):
    ins_backdrop(ctx, 'desk')
    ctx.save(); ctx.translate(540, 760); ctx.rotate(0.04)
    box(ctx, -320, -400, 640, 800, (196, 170, 116), OUT, 6)
    box(ctx, -300, -380, 600, 760, (236, 232, 218), OUT, 4)
    box(ctx, -260, -330, 160, 200, (150, 150, 146), OUT, 4)
    for q in range(9):
        line(ctx, -60 if q < 3 else -260, -320 + q * 70, 260 - (q % 3) * 40, -320 + q * 70, (120, 116, 108), 6)
    ctx.restore()


def ins_thong_bao(ctx, t, o):
    ins_backdrop(ctx, 'dark')
    ctx.save(); ctx.translate(540, 760); ctx.rotate(-0.03)
    box(ctx, -320, -420, 640, 840, (236, 232, 220), OUT, 6)
    box(ctx, -320, -420, 640, 110, (150, 40, 36), OUT, 5)
    box(ctx, -200, -260, 400, 300, (190, 190, 186), OUT, 4)
    circ(ctx, 0, -110, 120, (205, 205, 200), (150, 150, 146), 4)
    for q in range(5):
        line(ctx, -260, 120 + q * 60, 260 - (q % 2) * 80, 120 + q * 60, (120, 116, 108), 6)
    ctx.restore()


def ins_xe_may(ctx, t, o):
    ins_backdrop(ctx, 'dark')
    motorbike(ctx, 540, 960, 1.9, (230, 230, 228))


def ins_lich(ctx, t, o):
    ins_backdrop(ctx, 'desk')
    ctx.save(); ctx.translate(540, 760)
    box(ctx, -300, -360, 600, 720, (236, 232, 222), OUT, 6)
    box(ctx, -300, -360, 600, 150, (150, 40, 36), OUT, 5)
    for i in range(5):
        for j in range(7):
            box(ctx, -270 + j * 78, -180 + i * 100, 70, 90, (220, 216, 206), (160, 156, 146), 2)
    n = int(o.get('cross', 0) + t * o.get('cross_rate', 0))
    for q in range(min(35, n)):
        i, j = divmod(q, 7)
        cx, cy = -235 + j * 78, -135 + i * 100
        line(ctx, cx - 25, cy - 30, cx + 25, cy + 30, (170, 40, 36), 6)
        line(ctx, cx + 25, cy - 30, cx - 25, cy + 30, (170, 40, 36), 6)
    ctx.restore()


def ins_nu_trang(ctx, t, o):
    ins_backdrop(ctx, 'dark')
    ctx.save(); ctx.translate(540, 760)
    rr(ctx, -300, -300, 600, 600, 30); fs(ctx, (200, 206, 210), OUT, 5, a=0.3)
    box(ctx, -300, -300, 600, 56, (170, 40, 36), OUT, 4)
    for sx in (-110, 110):
        circ(ctx, sx, -20, 50, None, (220, 190, 90), 12)
        circ(ctx, sx, 60, 22, (240, 240, 236), OUT, 4)
        line(ctx, sx, 30, sx, 40, (220, 190, 90), 6)
    ctx.restore()


def ins_ban_do(ctx, t, o):
    ins_backdrop(ctx, 'desk')
    ctx.save(); ctx.translate(540, 760)
    box(ctx, -360, -440, 720, 880, (210, 206, 186), OUT, 6)
    ctx.move_to(-360, 200); ctx.curve_to(-100, 120, 120, 320, 360, 160); ctx.line_to(360, 440); ctx.line_to(-360, 440); ctx.close_path()
    fs(ctx, (150, 180, 196), None)
    for q in range(6):
        line(ctx, -360, -380 + q * 120, 360, -400 + q * 130, (186, 182, 162), 4)
    A, B = (-220, -260), (200, 140)
    k = ease(t / max(0.1, o.get('draw', 2.0)))
    line(ctx, A[0], A[1], A[0] + (B[0] - A[0]) * k, A[1] + (B[1] - A[1]) * k, (170, 40, 36), 10)
    circ(ctx, A[0], A[1], 22, (170, 40, 36), OUT, 4)
    if k > 0.98:
        circ(ctx, B[0], B[1], 22, (170, 40, 36), OUT, 4)
    ctx.restore()


def ins_van_tay(ctx, t, o):
    ins_backdrop(ctx, 'dark')
    ctx.save(); ctx.translate(540, 760)
    for q in range(14):
        ctx.new_sub_path(); ctx.save(); ctx.scale(0.75, 1)
        ctx.arc(0, 0, 30 + q * 22, math.pi * 1.05, math.pi * 1.95 + q * 0.02); ctx.restore()
        setc(ctx, (200, 206, 210)); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()


def ins_bao_tai(ctx, t, o):
    """Bao/khối bọc ở xa trên nền đất – không chi tiết."""
    ins_backdrop(ctx, 'dark')
    vgrad(ctx, -400, 700, 1880, 1300, (70, 66, 50), (20, 20, 16))
    grass(ctx, 700, 1300, seed=2, col=(60, 74, 50))
    ctx.save(); ctx.translate(540, 980); ctx.scale(1, 0.35)
    ctx.new_sub_path(); ctx.arc(0, 0, 260, 0, 2 * math.pi); ctx.restore(); fs(ctx, (40, 36, 28), OUT, 4)
    rr(ctx, 400, 890, 280, 110, 50); fs(ctx, (150, 150, 140), OUT, 4)
    for q in range(4):
        line(ctx, 430 + q * 60, 900, 450 + q * 60, 990, (110, 110, 100), 4)


def ins_camera(ctx, t, o):
    """Camera hành trình gắn kính lái: màn hình tối (đường đêm), sóng âm thanh nhảy – chỉ có tiếng, không thấy mặt."""
    ins_backdrop(ctx, 'dark')
    ctx.save(); ctx.translate(540, 760)
    vgrad(ctx, -460, -560, 920, 300, (30, 36, 50), (14, 16, 22))  # kính lái mờ
    line(ctx, 0, -560, 0, -380, (40, 40, 44), 16)
    rr(ctx, -320, -380, 640, 440, 40); fs(ctx, (30, 32, 36), OUT, 7)
    rr(ctx, -290, -350, 580, 330, 14); fs(ctx, (12, 16, 22), None)
    # cảnh đường đêm trên màn
    vgrad(ctx, -290, -350, 580, 160, (18, 22, 34), (34, 38, 50))
    poly(ctx, [(-290, -20), (-40, -190), (40, -190), (290, -20)], (44, 46, 50), None)
    for q in range(4):
        yy = -180 + q * 45 + (t * 60) % 45
        line(ctx, 0, yy, 0, yy + 18, (200, 196, 170), 4 + q)
    circ(ctx, 250, -322, 9, (220, 40, 34) if int(t * 2) % 2 == 0 else (90, 30, 30), None)
    # sóng âm
    rr(ctx, -300, 110, 600, 170, 20); fs(ctx, (20, 22, 26), (90, 96, 104), 4)
    for q in range(40):
        x = -270 + q * 14
        amp = (0.25 + 0.75 * abs(math.sin(q * 0.7 + t * 9) * math.sin(q * 0.23 + t * 3))) * 66 * o.get('amp', 1.0)
        line(ctx, x, 195 - amp, x, 195 + amp, (110, 220, 200), 7)
    ctx.restore()


def ins_dep(ctx, t, o):
    """Đôi dép lê bỏ lại – trong túi niêm phong vật chứng."""
    ins_backdrop(ctx, 'desk')
    ctx.save(); ctx.translate(540, 760); ctx.rotate(-0.05)
    rr(ctx, -320, -360, 640, 720, 24); fs(ctx, (200, 206, 210), OUT, 5, a=0.3)
    box(ctx, -320, -360, 640, 60, (170, 40, 36), OUT, 4)
    col = tuple(o.get('col', (70, 130, 80)))
    for sx, rot in ((-120, -0.12), (120, 0.1)):
        ctx.save(); ctx.translate(sx, 40); ctx.rotate(rot)
        ctx.new_sub_path(); ctx.save(); ctx.scale(0.42, 1); ctx.arc(0, 0, 230, 0, 2 * math.pi); ctx.restore()
        fs(ctx, col, OUT, 5)
        ctx.new_sub_path(); ctx.save(); ctx.scale(0.34, 0.9); ctx.arc(0, 0, 230, 0, 2 * math.pi); ctx.restore()
        fs(ctx, tuple(v * 0.8 for v in col), None)
        poly(ctx, [(-86, -120), (86, -120), (70, -40), (-70, -40)], tuple(v * 0.6 for v in col), OUT, 4)
        ctx.restore()
    ctx.restore()


def ins_xe_dap(ctx, t, o):
    ins_backdrop(ctx, 'dark')
    vgrad(ctx, -400, 1000, 1880, 900, (50, 52, 56), (16, 16, 18))
    for k in range(-2, 9):
        box(ctx, k * 240 - (t * 260) % 240, 1180, 120, 12, (200, 196, 170), None)
    bicycle(ctx, 540, 1080, 1.9, 1, t)


def ins_man_hinh(ctx, t, o):
    """Màn hình máy tính quán net nhìn cận – game (khối màu trừu tượng), góc có số máy."""
    ins_backdrop(ctx, 'dark')
    ctx.save(); ctx.translate(540, 760)
    rr(ctx, -380, -300, 760, 500, 20); fs(ctx, (24, 26, 30), OUT, 7)
    vgrad(ctx, -350, -270, 700, 440, (30, 70, 120), (16, 30, 60))
    rnd = random.Random(3)
    for q in range(14):
        x = rnd.uniform(-330, 280); y = rnd.uniform(-250, 120)
        box(ctx, x, y + 6 * math.sin(t * 3 + q), rnd.uniform(30, 70), rnd.uniform(20, 50), rnd.choice([(80, 170, 220), (220, 170, 70), (120, 200, 120)]), None, r=6)
    box(ctx, -40, 200, 80, 110, (24, 26, 30), None)
    box(ctx, -200, 300, 400, 30, (24, 26, 30), OUT, 4)
    ctx.restore()


def _print(ctx, x, y, s=1.0, col=(200, 206, 210), lw=6, a=1.0, seed=0):
    """Một dấu vân tay cách điệu (các vòng cung lồng nhau)."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(0.15 * math.sin(seed))
    for q in range(11):
        ctx.new_sub_path(); ctx.save(); ctx.scale(0.72, 1)
        ctx.arc(0, 0, (14 + q * 13) * s, math.pi * (1.02 + 0.03 * math.sin(q + seed)), math.pi * (1.98 - 0.02 * q))
        ctx.restore()
        setc(ctx, col, a); ctx.set_line_width(lw * s); ctx.stroke()
    ctx.restore()


def ins_cong_tac(ctx, t, o):
    """Công tắc điện trên tường phòng khám, bột rắc lộ dấu vân tay, đèn soi của kỹ thuật hình sự."""
    ins_backdrop(ctx, 'dark')
    vgrad(ctx, -400, -400, 1880, 2700, (120, 134, 134), (60, 68, 70))
    ctx.save(); ctx.translate(540, 760)
    rr(ctx, -200, -300, 400, 600, 30); fs(ctx, (236, 234, 226), OUT, 7)
    rr(ctx, -90, -190, 180, 380, 18); fs(ctx, (214, 210, 200), OUT, 5)
    line(ctx, -60, 0, 60, 0, (170, 166, 156), 4)
    k = ease(t / 1.6) if o.get('reveal', True) else 1.0
    _print(ctx, 30, -60, 0.9, (60, 64, 70), 5, 0.25 + 0.7 * k, seed=1)
    ctx.restore()
    # quầng đèn soi
    g = cairo.RadialGradient(560, 700, 30, 560, 700, 420)
    g.add_color_stop_rgba(0, 1, 0.95, 0.8, 0.22); g.add_color_stop_rgba(1, 1, 0.95, 0.8, 0)
    ctx.set_source(g); ctx.rectangle(-400, -400, 1880, 2700); ctx.fill()


def ins_bao_gang(ctx, t, o):
    """Vỏ giấy bao găng tay y tế (đã xé) trong túi vật chứng, dấu vân tay hiện lên trên giấy."""
    ins_backdrop(ctx, 'desk')
    ctx.save(); ctx.translate(540, 760); ctx.rotate(-0.06)
    rr(ctx, -320, -380, 640, 760, 24); fs(ctx, (200, 206, 210), OUT, 5, a=0.3)
    box(ctx, -320, -380, 640, 60, (170, 40, 36), OUT, 4)
    poly(ctx, [(-220, -230), (220, -230), (220, 250), (60, 250), (40, 220), (10, 255), (-20, 222), (-50, 250), (-220, 250)],
         (236, 232, 220), OUT, 5)
    box(ctx, -180, -190, 360, 70, (120, 170, 190), OUT, 3)
    for q in range(3):
        line(ctx, -170, -80 + q * 40, 170 - q * 60, -80 + q * 40, (150, 146, 136), 5)
    # găng tay bên trong (mờ)
    for dx in (-60, 60):
        rr(ctx, dx - 40, 20, 80, 150, 30); fs(ctx, (210, 220, 226), (150, 160, 170), 3, a=0.8)
    k = ease(t / 1.6) if o.get('reveal', True) else 1.0
    _print(ctx, 120, 120, 0.8, (60, 64, 70), 5, 0.2 + 0.7 * k, seed=2)
    ctx.restore()


def ins_chai_dich(ctx, t, o):
    """Chai dịch truyền treo trên cột, giọt nhỏ đều."""
    ins_backdrop(ctx, 'dark')
    vgrad(ctx, -400, -400, 1880, 2700, (100, 116, 118), (40, 46, 48))
    line(ctx, 540, -400, 540, 1500, (150, 154, 158), 14)
    line(ctx, 400, 220, 680, 220, (150, 154, 158), 10)
    ctx.save(); ctx.translate(420, 260)
    rr(ctx, -130, 0, 260, 460, 40); fs(ctx, (220, 236, 240), OUT, 6, a=0.85)
    lvl = max(0.1, o.get('lvl', 0.8) - o.get('drain', 0.0) * t)
    box(ctx, -120, 10 + 440 * (1 - lvl), 240, 440 * lvl, (170, 214, 226), None)
    box(ctx, -80, 120, 160, 140, (236, 236, 230), OUT, 3)
    box(ctx, -60, 150, 120, 20, (190, 40, 36), None)
    box(ctx, -30, 460, 60, 60, (220, 230, 232), OUT, 4)
    rr(ctx, -24, 540, 48, 120, 16); fs(ctx, (220, 236, 240), OUT, 4, a=0.8)
    dy = (t * 160) % 90
    circ(ctx, 0, 560 + dy, 8, (170, 214, 226), None)
    line(ctx, 0, 660, 0, 1200, (200, 210, 214), 5)
    ctx.restore()


def ins_so_van_tay(ctx, t, o):
    """Hai dấu vân tay đặt cạnh nhau: HIỆN TRƯỜNG – DANH CHỈ BẢN; các điểm đặc trưng nối dần (match=True thì khớp)."""
    ins_backdrop(ctx, 'dark')
    match = o.get('match', True)
    for cx, seed in ((300, 1), (780, 1 if match else 4)):
        box(ctx, cx - 210, 380, 420, 560, (226, 222, 210), OUT, 6)
        _print(ctx, cx, 720, 1.25, (40, 42, 46), 5, 1.0, seed=seed)
    pts = [(-60, -110), (40, -60), (-20, 20), (70, 60), (-80, 90), (20, 140)]
    n = int(min(len(pts), (t / max(0.2, o.get('rate', 0.45)))))
    for q in range(n):
        x, y = pts[q]
        ok = match or q % 2 == 0
        c = (110, 220, 140) if ok else (220, 60, 50)
        circ(ctx, 300 + x, 720 + y, 14, None, c, 5)
        circ(ctx, 780 + x, 720 + y, 14, None, c, 5)
        line(ctx, 300 + x + 14, 720 + y, 780 + x - 14, 720 + y, c, 3, 0.55)


def ins_danh_chi_ban(ctx, t, o):
    """Tờ danh chỉ bản: 10 ô vân tay, lăn dần từng ngón."""
    ins_backdrop(ctx, 'desk')
    ctx.save(); ctx.translate(540, 760); ctx.rotate(0.03)
    box(ctx, -340, -420, 680, 840, (236, 232, 220), OUT, 6)
    box(ctx, -340, -420, 680, 90, (60, 80, 110), OUT, 5)
    n = int(t * o.get('rate', 3.0)) + 1
    for i in range(2):
        for j in range(5):
            x, y = -300 + j * 120, -250 + i * 320
            box(ctx, x, y, 110, 260, (226, 222, 210), (120, 116, 108), 3)
            if i * 5 + j < n:
                _print(ctx, x + 55, y + 140, 0.55, (40, 42, 46), 5, 0.9, seed=i * 5 + j)
    ctx.restore()


INSERTS = {
    'dien_thoai': ins_dien_thoai, 'sim': ins_sim, 'nut_ao': ins_nut_ao, 'giay_cam_do': ins_giay_cam_do,
    'adn': ins_adn, 'ho_so': ins_ho_so, 'thong_bao': ins_thong_bao, 'xe_may': ins_xe_may, 'lich': ins_lich,
    'nu_trang': ins_nu_trang, 'ban_do': ins_ban_do, 'van_tay': ins_van_tay, 'bao_tai': ins_bao_tai,
    'camera': ins_camera, 'dep': ins_dep, 'xe_dap': ins_xe_dap, 'man_hinh': ins_man_hinh,
    'cong_tac': ins_cong_tac, 'bao_gang': ins_bao_gang, 'chai_dich': ins_chai_dich, 'so_van_tay': ins_so_van_tay,
    'danh_chi_ban': ins_danh_chi_ban,
}


def draw_board(ctx, t, o):
    vgrad(ctx, -400, -400, 1880, 2700, (34, 32, 30), (12, 12, 12))
    line(ctx, 540, -400, 540, 250, OUT, 3)
    poly(ctx, [(470, 310), (510, 250), (570, 250), (610, 310)], (40, 42, 44))
    circ(ctx, 540, 312, 16, (255, 230, 160), None)
    box(ctx, 110, 470, 860, 640, (176, 150, 112), (70, 56, 40), 10)
    rnd = random.Random(7)
    for _ in range(60):
        setc(ctx, (150, 124, 90), 0.5)
        ctx.new_sub_path(); ctx.arc(rnd.uniform(130, 950), rnd.uniform(490, 1090), rnd.uniform(2, 5), 0, 6.3); ctx.fill()


# ---- 10/12/2026: vụ "Tấm biển dưới đáy giếng" (Lộc Thắng, Bảo Lâm, Lâm Đồng) – đồi thông, vườn chè + giếng, ô tô 7 chỗ
def pine(ctx, x, y, h=520, s=1.0, col=(40, 66, 54)):
    """Cây thông ba lá Lâm Đồng: thân mảnh cao, tán tầng thưa."""
    box(ctx, x - 9 * s, y - h * s, 18 * s, h * s, (76, 58, 46), OUT, 3)
    for q in range(5):
        yy = y - h * s + q * 70 * s
        w = (70 + q * 26) * s
        poly(ctx, [(x - w, yy + 70 * s), (x, yy - 30 * s), (x + w, yy + 70 * s)], tuple(min(255, c + q * 4) for c in col), OUT, 3)


def suv(ctx, x, y, s=1.0, col=(208, 208, 204), face=1, plate=True, door=False):
    """Ô tô 7 chỗ (kiểu MPV) nhìn ngang, kính tối – không thấy người."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s * face, s)
    poly(ctx, [(-300, -40), (-300, -150), (-270, -175), (-200, -250), (150, -250), (230, -170), (300, -150), (300, -40)], col)
    for x0, x1 in ((-190, -90), (-80, 30), (40, 140)):
        poly(ctx, [(x0, -236), (x1, -236), (x1 + (20 if x1 == 140 else 0), -170), (x0 - (30 if x0 == -190 else 0), -170)], (30, 36, 46), OUT, 3)
    line(ctx, -300, -120, 300, -120, (150, 150, 150), 3)
    if door:
        poly(ctx, [(-80, -236), (30, -236), (40, -44), (-90, -44)], tuple(c * 0.92 for c in col), OUT, 4)
    for wx in (-190, 190):
        circ(ctx, wx, -40, 48, (26, 26, 28)); circ(ctx, wx, -40, 18, (140, 140, 144))
    circ(ctx, 288, -130, 12, (255, 236, 170), None)
    box(ctx, -306, -118, 14, 26, (200, 50, 40), None)
    if plate:
        box(ctx, -296, -96, 70, 30, (236, 236, 230), OUT, 2)
    ctx.restore()


def excavator(ctx, x, y, s=1.0, face=1, t=0.0):
    """Máy xúc vàng nhìn ngang, gầu hạ xuống."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s * face, s)
    rr(ctx, -200, -70, 380, 70, 34); fs(ctx, (44, 44, 46))
    for q in range(6):
        circ(ctx, -160 + q * 64, -35, 18, (90, 90, 92), OUT, 2)
    box(ctx, -170, -210, 300, 140, (210, 168, 40))
    box(ctx, 40, -320, 110, 120, (210, 168, 40)); box(ctx, 56, -304, 80, 70, (40, 50, 60), OUT, 3)
    a = 0.15 * math.sin(t * 1.2)
    ctx.save(); ctx.translate(140, -230); ctx.rotate(-0.5 + a)
    box(ctx, 0, -16, 260, 32, (200, 158, 36)); ctx.translate(260, 0); ctx.rotate(1.6)
    box(ctx, 0, -12, 200, 24, (200, 158, 36))
    poly(ctx, [(190, -30), (250, -10), (240, 50), (180, 30)], (80, 80, 82))
    ctx.restore()
    ctx.restore()


def bg_doi_thong(ctx, t, o):
    """Đồi thông cạnh tỉnh lộ ở vùng cao Lâm Đồng: dốc đất đỏ, thông ba lá, cột km, đường nhựa phía trước.
    opts tod ngay|sang|chieu|dem; tape (dây phong tỏa); mound (ụ đất mới – không chi tiết); car (ô tô 7 chỗ dừng bên đường); cx; fog."""
    tod = o.get('tod', 'chieu')
    sky = {'ngay': (150, 166, 170), 'sang': (168, 150, 140), 'chieu': (170, 132, 110), 'dem': (22, 28, 40)}[tod]
    vgrad(ctx, -400, -400, 1880, 1300, tuple(v * 0.62 for v in sky), sky)
    if tod in ('sang', 'chieu'):
        circ(ctx, 860, 520, 58, (244, 200, 150), None)
    # dãy đồi xa
    for layer, (base, amp, col) in enumerate(((620, 50, (70, 84, 80)), (720, 40, (56, 70, 62)))):
        ctx.move_to(-400, 1000)
        for x in range(-400, 1500, 60):
            ctx.line_to(x, base + amp * math.sin(x / (150.0 + layer * 60) + layer))
        ctx.line_to(1480, 1000); ctx.close_path()
        setc(ctx, col if tod != 'dem' else tuple(c * 0.45 for c in col)); ctx.fill()
    for k in range(12):
        pine(ctx, -300 + k * 130, 700 + 20 * math.sin(k), 200, 0.55, (34, 56, 46))
    # dốc đất đỏ gần
    ctx.move_to(-400, 1000); ctx.curve_to(100, 820, 600, 840, 1480, 900); ctx.line_to(1480, 1300); ctx.line_to(-400, 1300); ctx.close_path()
    fs(ctx, (122, 78, 58) if tod != 'dem' else (52, 36, 30), None)
    grass(ctx, 880, 1050, seed=31, col=(76, 90, 60))
    for (px, ph) in ((60, 760), (300, 640), (880, 700), (1040, 820)):
        pine(ctx, px, 980, ph, 1.0)
    # rác vụn khu đất trống (không chi tiết)
    rnd = random.Random(5)
    for _ in range(14):
        box(ctx, rnd.uniform(380, 760), rnd.uniform(1010, 1080), rnd.uniform(14, 30), rnd.uniform(8, 16),
            rnd.choice([(150, 140, 120), (90, 100, 110), (170, 160, 140)]), OUT, 2)
    if o.get('mound'):
        ctx.save(); ctx.translate(o.get('mx', 560), 1060); ctx.scale(1, 0.3)
        ctx.new_sub_path(); ctx.arc(0, 0, 190, math.pi, 2 * math.pi); ctx.restore(); fs(ctx, (96, 62, 46), OUT, 4)
    # đường nhựa tỉnh lộ
    vgrad(ctx, -400, 1100, 1880, 900, (70, 70, 74), (20, 20, 22))
    off = (t * 120) % 240 if o.get('move') else 0
    for k in range(-2, 9):
        box(ctx, k * 240 - off, 1300, 120, 12, (210, 200, 160), None)
    box(ctx, 960, 1040, 40, 70, (236, 236, 230), OUT, 3); box(ctx, 960, 1040, 40, 26, (190, 50, 40), None)  # cột km
    if o.get('car'):
        suv(ctx, o.get('cx', 300), 1185, 0.9, (210, 210, 206), o.get('cface', 1), door=o.get('door', False))
    if o.get('tape'):
        for k in range(3):
            line(ctx, -100, 1000 + k * 6, 1180, 1050 + k * 6, (220, 190, 40), 10)
            line(ctx, -100, 1000 + k * 6, 1180, 1050 + k * 6, OUT, 2, 0.5)
    if tod == 'dem':
        setc(ctx, (10, 14, 24), 0.35); ctx.rectangle(-400, -400, 1880, 2700); ctx.fill()


def well(ctx, x, y, s=1.0, state='sealed'):
    """Giếng đất khơi nhìn ngang: thành gạch thấp. state sealed (bạt + đất đá lấp kín), open (miệng tối), dug (hố đào rộng)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if state == 'dug':
        ctx.save(); ctx.scale(1, 0.34); ctx.new_sub_path(); ctx.arc(0, 0, 300, 0, 2 * math.pi); ctx.restore(); fs(ctx, (110, 72, 52), OUT, 4)
        ctx.save(); ctx.scale(1, 0.26); ctx.new_sub_path(); ctx.arc(0, 0, 180, 0, 2 * math.pi); ctx.restore(); fs(ctx, (24, 20, 18), OUT, 3)
        ctx.restore(); return
    box(ctx, -150, -110, 300, 110, (150, 120, 96), OUT, 4)
    for q in range(3):
        line(ctx, -150, -80 + q * 30, 150, -80 + q * 30, (110, 86, 70), 3)
    ctx.save(); ctx.translate(0, -110); ctx.scale(1, 0.3); ctx.new_sub_path(); ctx.arc(0, 0, 150, 0, 2 * math.pi); ctx.restore()
    if state == 'open':
        fs(ctx, (16, 16, 18), OUT, 4)
    else:
        fs(ctx, (60, 90, 120), OUT, 4)  # bạt xanh
        rnd = random.Random(3)
        for _ in range(9):
            circ(ctx, rnd.uniform(-110, 110), -110 + rnd.uniform(-26, 22), rnd.uniform(10, 20), (120, 110, 100), OUT, 2)
    ctx.restore()


def bg_vuon_che(ctx, t, o):
    """Vườn chè trên đồi ở Lộc Thắng: những luống chè tròn, căn nhà mái tôn nhỏ, hố/giếng tưới phía sau nhà.
    opts tod; well sealed|open|dug|None; wx; house; tape; digger (máy xúc); pump (máy bơm + ống); fog."""
    tod = o.get('tod', 'sang')
    sky = {'ngay': (156, 170, 172), 'sang': (176, 160, 146), 'chieu': (170, 132, 110), 'dem': (22, 28, 40)}[tod]
    vgrad(ctx, -400, -400, 1880, 1300, tuple(v * 0.62 for v in sky), sky)
    if tod == 'sang':
        circ(ctx, 180, 470, 56, (246, 212, 160), None)
    ctx.move_to(-400, 700)
    for x in range(-400, 1500, 60):
        ctx.line_to(x, 640 + 40 * math.sin(x / 200.0 + 2))
    ctx.line_to(1480, 1000); ctx.line_to(-400, 1000); ctx.close_path(); setc(ctx, (64, 82, 70)); ctx.fill()
    for k in range(9):
        pine(ctx, -300 + k * 190, 700, 240, 0.6, (36, 58, 48))
    if o.get('house', True):
        hx = o.get('hx', 640)
        box(ctx, hx - 200, 560, 400, 260, (168, 160, 146))
        poly(ctx, [(hx - 240, 570), (hx - 170, 470), (hx + 170, 470), (hx + 240, 570)], (126, 132, 138))
        for q in range(12):
            line(ctx, hx - 220 + q * 38, 565, hx - 160 + q * 30, 475, (96, 100, 106), 3)
        box(ctx, hx - 40, 660, 90, 160, (86, 66, 50))
        box(ctx, hx - 160, 640, 80, 70, (52, 58, 64), OUT, 3); box(ctx, hx + 90, 640, 80, 70, (52, 58, 64), OUT, 3)
    # luống chè
    vgrad(ctx, -400, 820, 1880, 1100, (90, 110, 70), (30, 40, 28))
    for row in range(6):
        y = 860 + row * 70
        for k in range(9):
            x = -340 + k * 180 + (row % 2) * 90
            ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.45)
            ctx.new_sub_path(); ctx.arc(0, 0, 80 + row * 6, math.pi, 2 * math.pi); ctx.restore()
            fs(ctx, (60 + row * 4, 96 + row * 4, 56), OUT, 3)
    if o.get('well'):
        well(ctx, o.get('wx', 300), 1110, 1.0, o['well'])
    if o.get('digger'):
        excavator(ctx, o.get('dx', 760), 1220, 0.9, -1, t)
    if o.get('pump'):
        box(ctx, 520, 1170, 90, 60, (170, 50, 40), OUT, 3)
        ctx.move_to(520, 1200); ctx.curve_to(440, 1230, 380, 1160, 320, 1130)
        setc(ctx, (40, 40, 44)); ctx.set_line_width(10); ctx.stroke()
    if o.get('tape'):
        for k in range(3):
            line(ctx, -100, 1080 + k * 6, 1180, 1120 + k * 6, (220, 190, 40), 10)
            line(ctx, -100, 1080 + k * 6, 1180, 1120 + k * 6, OUT, 2, 0.5)
    if tod == 'dem':
        setc(ctx, (10, 14, 24), 0.35); ctx.rectangle(-400, -400, 1880, 2700); ctx.fill()


def bg_nha_tro_ngoai(ctx, t, o):
    """Dãy nhà trọ thị xã nhìn từ đường: cửa cuốn, số phòng, dây điện, một ô tô 7 chỗ đỗ ngay trước cửa.
    opts car (mặc định True), cx, tod ngay|chieu|dem."""
    tod = o.get('tod', 'chieu')
    sky = {'ngay': (150, 166, 170), 'chieu': (168, 132, 112), 'dem': (24, 30, 44)}[tod]
    vgrad(ctx, -400, -400, 1880, 1300, tuple(v * 0.6 for v in sky), sky)
    pine(ctx, 1000, 520, 380, 0.8)
    box(ctx, -300, 380, 1500, 580, (176, 168, 150))
    box(ctx, -300, 360, 1500, 30, (120, 110, 96))
    for k in range(5):
        x = -240 + k * 300
        box(ctx, x, 560, 220, 400, (120, 124, 128), OUT, 4)
        for q in range(14):
            line(ctx, x, 580 + q * 26, x + 220, 580 + q * 26, (96, 100, 104), 2)
        box(ctx, x + 70, 450, 80, 60, (236, 232, 220), OUT, 3)
        box(ctx, x + 230, 460, 50, 70, (60, 70, 80), OUT, 3)
    line(ctx, -400, 300, 1480, 340, (30, 30, 34), 3); line(ctx, -400, 320, 1480, 300, (30, 30, 34), 2)
    vgrad(ctx, -400, WALL, 1880, 960, (90, 90, 92), (24, 24, 26))
    box(ctx, -400, WALL, 1880, 30, (140, 136, 128), OUT, 3)
    if o.get('car', True):
        suv(ctx, o.get('cx', 560), 1150, 1.0, (210, 210, 206), -1)
    if tod == 'dem':
        setc(ctx, (10, 14, 24), 0.35); ctx.rectangle(-400, -400, 1880, 2700); ctx.fill()


def ins_so_do(ctx, t, o):
    """Xấp bản photo giấy chứng nhận quyền sử dụng đất (bìa hồng nhạt in mờ) trên bàn khám xét."""
    ins_backdrop(ctx, 'desk')
    n = o.get('n', 4)
    for i in range(n):
        ctx.save(); ctx.translate(540 + (i - n / 2) * 26, 780 - i * 14); ctx.rotate(-0.10 + i * 0.06)
        box(ctx, -270, -360, 540, 720, (232, 226, 214) if i < n - 1 else (226, 196, 196), OUT, 4)
        if i == n - 1:
            box(ctx, -230, -310, 460, 110, (200, 150, 150), (150, 90, 90), 3)
            circ(ctx, 0, -40, 70, (214, 170, 160), (170, 100, 100), 4)
            for q in range(6):
                line(ctx, -220, 80 + q * 46, 220 - (q % 2) * 60, 80 + q * 46, (150, 120, 120), 5)
            for q in range(30):  # hạt mực photo
                r2 = random.Random(q)
                circ(ctx, r2.uniform(-250, 250), r2.uniform(-340, 340), 2, (120, 110, 110), None)
        ctx.restore()


def ins_bien_ban(ctx, t, o):
    """Tấm biển gỗ cũ phủ đất ẩm, nằm nghiêng – chữ do lớp chữ vẽ (draw_insert_text)."""
    ins_backdrop(ctx, 'dark')
    vgrad(ctx, -400, 600, 1880, 1400, (70, 52, 40), (22, 18, 14))
    rnd = random.Random(8)
    for _ in range(40):
        circ(ctx, rnd.uniform(-200, 1280), rnd.uniform(620, 1300), rnd.uniform(6, 22), (90, 66, 50), None)
    ctx.save(); ctx.translate(540, 800); ctx.rotate(-0.08 + 0.01 * math.sin(t))
    box(ctx, -320, -150, 640, 300, (168, 140, 104), OUT, 6, r=6)
    for q in range(4):
        line(ctx, -320, -100 + q * 70, 320, -96 + q * 70, (130, 104, 76), 3)
    for q in range(16):
        r2 = random.Random(40 + q)
        circ(ctx, r2.uniform(-300, 300), r2.uniform(-140, 140), r2.uniform(8, 26), (100, 74, 54), None)
    box(ctx, -18, 150, 36, 220, (120, 96, 70), OUT, 4)
    ctx.restore()


def ins_o_to(ctx, t, o):
    """Cận ô tô 7 chỗ đỗ trước cửa nhà trọ, còn nguyên biển số."""
    ins_backdrop(ctx, 'dark')
    vgrad(ctx, -400, 1000, 1880, 600, (80, 80, 84), (24, 24, 26))
    suv(ctx, 560, 1010, 1.45, (210, 210, 206), -1)


def ins_gieng(ctx, t, o):
    """Giếng nhìn từ trên xuống: thành đất, lớp bạt và đá lấp – state sealed|open."""
    ins_backdrop(ctx, 'dark')
    vgrad(ctx, -400, 300, 1880, 1000, (96, 70, 52), (30, 24, 18))
    ctx.save(); ctx.translate(540, 760)
    circ(ctx, 0, 0, 330, (120, 96, 76), OUT, 6)
    if o.get('state', 'sealed') == 'open':
        circ(ctx, 0, 0, 260, (14, 14, 16), OUT, 4)
        for q in range(4):
            ctx.new_sub_path(); ctx.arc(0, 0, 60 + q * 50, 0, 2 * math.pi); setc(ctx, (60, 60, 64), 0.4); ctx.set_line_width(3); ctx.stroke()
    else:
        circ(ctx, 0, 0, 260, (60, 90, 120), OUT, 4)
        rnd = random.Random(4)
        for _ in range(26):
            a = rnd.uniform(0, 6.28); r = rnd.uniform(0, 220)
            circ(ctx, r * math.cos(a), r * math.sin(a), rnd.uniform(16, 34), (126, 114, 100), OUT, 3)
    ctx.restore()


BGS.update({'doi_thong': bg_doi_thong, 'vuon_che': bg_vuon_che, 'nha_tro_ngoai': bg_nha_tro_ngoai})
ALIAS.update({'doi_thong_dem': ('doi_thong', {'tod': 'dem'}), 'vuon_che_dem': ('vuon_che', {'tod': 'dem'})})
LIGHT_BG.update({'doi_thong': (860, 520, 'sun'), 'vuon_che': (180, 470, 'sun'), 'nha_tro_ngoai': (900, 200, 'sun')})
INSERTS.update({'so_do': ins_so_do, 'bien_ban': ins_bien_ban, 'o_to': ins_o_to, 'gieng': ins_gieng})


# ---- 12/12/2026: vụ "Hai thùng xốp trước nghĩa trang" (Lái Thiêu, Bình Dương 12/2008) – nghĩa trang người Hoa, xe tải nhỏ,
#      thùng xốp dán băng keo, camera trạm thu phí, giấy vay nợ
def thung_xop(ctx, x, y, s=1.0, tilt=0.0):
    """Thùng xốp trắng lớn, nắp dán kín băng keo nâu – không thấy bên trong."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(tilt); ctx.scale(s, s)
    poly(ctx, [(-120, 0), (-120, -150), (-90, -180), (130, -180), (130, -30), (100, 0)], (236, 236, 230), OUT, 4)
    poly(ctx, [(-120, -150), (-90, -180), (130, -180), (100, -150)], (246, 246, 242), OUT, 3)
    poly(ctx, [(100, -150), (130, -180), (130, -30), (100, 0)], (206, 206, 200), OUT, 3)
    rnd = random.Random(int(x) + 3)
    for _ in range(26):
        circ(ctx, rnd.uniform(-110, 90), rnd.uniform(-140, -10), 2.2, (214, 214, 206), None)
    for xx in (-20,):
        box(ctx, xx - 16, -182, 32, 184, (176, 132, 70), None)
    box(ctx, -122, -158, 224, 20, (176, 132, 70), None)
    ctx.restore()


def xe_tai(ctx, x, y, s=1.0, face=1, col=(226, 228, 226), load=0):
    """Xe tải nhỏ (nửa tấn) màu trắng, cabin kính tối – không thấy người; thùng lửng, load = số thùng xốp trên thùng."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s * face, s)
    # thùng hàng lửng
    box(ctx, -330, -150, 400, 110, (180, 184, 186))
    for q in range(5):
        line(ctx, -330 + q * 80, -150, -330 + q * 80, -40, (140, 144, 148), 3)
    for i in range(load):
        thung_xop(ctx, -250 + i * 170, -150, 0.62)
    # cabin
    poly(ctx, [(80, -40), (80, -250), (200, -250), (280, -150), (300, -150), (300, -40)], col)
    poly(ctx, [(104, -228), (190, -228), (256, -152), (104, -152)], (30, 36, 46), OUT, 3)
    line(ctx, 80, -120, 300, -120, (170, 170, 170), 3)
    box(ctx, 286, -120, 18, 24, (255, 236, 170), None)
    box(ctx, -340, -100, 14, 30, (200, 50, 40), None)
    box(ctx, -60, -40, 140, 14, (60, 60, 64), None)
    for wx in (-230, 200):
        circ(ctx, wx, -36, 42, (26, 26, 28)); circ(ctx, wx, -36, 16, (140, 140, 144))
    ctx.restore()


def bg_nghia_trang(ctx, t, o):
    """Lề đường tỉnh lộ trước cổng nghĩa trang người Hoa ở Lái Thiêu: cổng tam quan mái ngói xanh, mộ đá tròn bậc thang,
    cây dầu/me tây, quán nước nhỏ mái bạt bên lề. opts tod chieu|dusk|dem|sang; boxes (2 thùng xốp bên lề), bx;
    truck (xe tải nhỏ), tx, tface; tape (dây phong tỏa); stall (quán nước, mặc định True)."""
    tod = o.get('tod', 'chieu')
    sky = {'chieu': (172, 136, 112), 'dusk': (120, 92, 96), 'dem': (22, 28, 40), 'sang': (160, 162, 156)}[tod]
    vgrad(ctx, -400, -400, 1880, 1400, tuple(v * 0.6 for v in sky), sky)
    if tod in ('chieu', 'dusk'):
        circ(ctx, 880, 470, 60, (244, 190, 140) if tod == 'chieu' else (210, 120, 100), None)
    dim = 0.5 if tod == 'dem' else 1.0
    # đồi mộ phía sau: các ngôi mộ đá hình móng ngựa xếp bậc
    ctx.move_to(-400, 760); ctx.curve_to(200, 640, 700, 660, 1480, 720); ctx.line_to(1480, 980); ctx.line_to(-400, 980); ctx.close_path()
    setc(ctx, tuple(c * dim for c in (92, 104, 84))); ctx.fill()
    rnd = random.Random(21)
    for row in range(3):
        for k in range(8):
            mx = -320 + k * 210 + (row % 2) * 100 + rnd.uniform(-20, 20)
            my = 740 + row * 70
            sc = 0.55 + row * 0.12
            ctx.save(); ctx.translate(mx, my); ctx.scale(sc, sc)
            ctx.new_sub_path(); ctx.arc(0, 0, 90, math.pi, 2 * math.pi); ctx.close_path()
            fs(ctx, tuple(c * dim for c in (170, 168, 158)), OUT, 3)
            box(ctx, -26, -70, 52, 70, tuple(c * dim for c in (120, 120, 116)), OUT, 2)
            ctx.restore()
    for (px, ph) in ((-120, 560), (1060, 620)):
        box(ctx, px - 14, 980 - ph, 28, ph, (70, 56, 44))
        for q in range(4):
            circ(ctx, px + (q - 1.5) * 70, 980 - ph + 30 - (q % 2) * 50, 110, tuple(c * dim for c in (50, 76, 58)), OUT, 3)
    # cổng tam quan
    gx = o.get('gx', 560)
    for cx_, w_, h_ in ((gx - 230, 110, 230), (gx + 230, 110, 230)):
        box(ctx, cx_ - w_ / 2, 960 - h_, w_, h_, tuple(c * dim for c in (196, 186, 160)))
        poly(ctx, [(cx_ - 80, 960 - h_), (cx_, 960 - h_ - 50), (cx_ + 80, 960 - h_)], tuple(c * dim for c in (52, 110, 100)))
    for px in (gx - 150, gx + 150):
        box(ctx, px - 20, 600, 40, 360, tuple(c * dim for c in (168, 46, 40)), OUT, 4)
    box(ctx, gx - 200, 570, 400, 70, tuple(c * dim for c in (196, 186, 160)))
    box(ctx, gx - 120, 584, 240, 42, tuple(c * dim for c in (150, 36, 34)), OUT, 3)
    for q in range(3):
        circ(ctx, gx - 70 + q * 70, 605, 9, tuple(c * dim for c in (226, 190, 90)), None)
    poly(ctx, [(gx - 270, 575), (gx - 200, 500), (gx + 200, 500), (gx + 270, 575)], tuple(c * dim for c in (52, 110, 100)))
    for q in range(10):
        line(ctx, gx - 250 + q * 50, 570, gx - 190 + q * 42, 505, tuple(c * dim for c in (36, 84, 76)), 3)
    poly(ctx, [(gx - 290, 520), (gx - 250, 500), (gx - 250, 515)], tuple(c * dim for c in (52, 110, 100)))
    poly(ctx, [(gx + 290, 520), (gx + 250, 500), (gx + 250, 515)], tuple(c * dim for c in (52, 110, 100)))
    # quán nước nhỏ bên lề
    if o.get('stall', True):
        sx = o.get('sx', -60)
        poly(ctx, [(sx - 150, 780), (sx + 170, 760), (sx + 190, 820), (sx - 160, 840)], (176, 60, 50))
        for q in range(2):
            line(ctx, sx - 130 + q * 290, 830, sx - 130 + q * 290, 1000, (60, 60, 64), 6)
        box(ctx, sx - 110, 900, 230, 90, (130, 100, 70))
        for q in range(5):
            box(ctx, sx - 96 + q * 42, 860, 26, 40, ((220, 190, 90), (90, 150, 90), (200, 80, 60))[q % 3], OUT, 2)
    # đường nhựa
    vgrad(ctx, -400, 980, 1880, 960, tuple(c * dim for c in (88, 86, 84)), (22, 22, 24))
    box(ctx, -400, 980, 1880, 26, tuple(c * dim for c in (150, 140, 120)), OUT, 3)
    for k in range(-2, 9):
        box(ctx, k * 240, 1320, 120, 12, (210, 200, 160), None)
    if o.get('boxes'):
        bx = o.get('bx', 820)
        thung_xop(ctx, bx - 110, 1110, 0.9, -0.03)
        thung_xop(ctx, bx + 110, 1116, 0.9, 0.04)
    if o.get('truck'):
        xe_tai(ctx, o.get('tx', 300), 1250, 0.95, o.get('tface', 1), load=o.get('load', 0))
    if o.get('tape'):
        for k in range(3):
            line(ctx, -100, 1020 + k * 6, 1180, 1060 + k * 6, (220, 190, 40), 10)
            line(ctx, -100, 1020 + k * 6, 1180, 1060 + k * 6, OUT, 2, 0.5)
    if tod == 'dem':
        circ(ctx, 980, 380, 16, (255, 220, 150), None)
        setc(ctx, (10, 14, 24), 0.32); ctx.rectangle(-400, -400, 1880, 2700); ctx.fill()


def bg_tram_thu_phi(ctx, t, o):
    """Trạm thu phí trên quốc lộ lúc chiều tối: mái trạm dài, các cabin thu phí, barie sọc, cột camera, biển số làn.
    opts truck (xe tải nhỏ đi qua làn), tx, move (xe chạy), tod chieu|dem."""
    tod = o.get('tod', 'chieu')
    sky = {'chieu': (160, 126, 108), 'dem': (24, 30, 44)}[tod]
    vgrad(ctx, -400, -400, 1880, 1400, tuple(v * 0.6 for v in sky), sky)
    for k in range(10):
        tree(ctx, -300 + k * 190, 880, 0.7, (46, 70, 56))
    # mái trạm
    box(ctx, -300, 420, 1680, 120, (210, 206, 196))
    box(ctx, -300, 420, 1680, 34, (30, 90, 150), None)
    for q in range(4):
        box(ctx, -120 + q * 380, 480, 220, 46, (30, 30, 34), OUT, 3)
        box(ctx, -40 + q * 380, 490, 60, 26, (90, 220, 120) if q != 1 else (230, 60, 50), None)
    for q in range(5):
        box(ctx, -210 + q * 380, 540, 40, 420, (150, 150, 148), OUT, 3)
    for q in range(4):
        cx_ = -100 + q * 380
        box(ctx, cx_, 720, 150, 240, (196, 200, 204), OUT, 4)
        box(ctx, cx_ + 20, 750, 110, 90, (40, 50, 60), OUT, 3)
        box(ctx, cx_ + 150, 860, 200, 18, (240, 240, 236), OUT, 2)
        for z in range(4):
            box(ctx, cx_ + 160 + z * 48, 860, 24, 18, (210, 40, 36), None)
    # cột camera
    line(ctx, 1000, 960, 1000, 600, (50, 50, 54), 10)
    line(ctx, 1000, 610, 900, 600, (50, 50, 54), 8)
    box(ctx, 840, 584, 80, 40, (40, 40, 44), OUT, 3)
    circ(ctx, 845, 604, 10, (220, 40, 34) if int(t * 2) % 2 == 0 else (90, 30, 30), None)
    vgrad(ctx, -400, 960, 1880, 960, (88, 88, 90), (22, 22, 24))
    for k in range(-2, 9):
        box(ctx, k * 240, 1320, 120, 12, (210, 200, 160), None)
    if o.get('truck'):
        tx = o.get('tx', 560)
        if o.get('move'):
            tx = 1300 - (1300 - tx) * ease(min(1.0, t / 2.5))
        xe_tai(ctx, tx, 1240, 0.95, -1, load=o.get('load', 2))
    if tod == 'dem':
        setc(ctx, (10, 14, 24), 0.3); ctx.rectangle(-400, -400, 1880, 2700); ctx.fill()


def ins_thung_xop(ctx, t, o):
    """Cận hai thùng xốp trắng dán kín băng keo đặt sát lề đường (không thấy bên trong)."""
    ins_backdrop(ctx, 'dark')
    vgrad(ctx, -400, 900, 1880, 700, (80, 78, 74), (26, 26, 28))
    box(ctx, -400, 900, 1880, 22, (150, 140, 120), OUT, 3)
    n = o.get('n', 2)
    if n == 1:
        thung_xop(ctx, 540, 1040, 1.9, 0.0)
    else:
        thung_xop(ctx, 330, 1040, 1.5, -0.04)
        thung_xop(ctx, 760, 1050, 1.5, 0.05)


def ins_cam_thu_phi(ctx, t, o):
    """Màn hình camera trạm thu phí: khung hình xám, đuôi xe tải nhỏ trong làn, khung nhận dạng biển số."""
    ins_backdrop(ctx, 'dark')
    ctx.save(); ctx.translate(540, 780)
    rr(ctx, -440, -380, 880, 640, 26); fs(ctx, (26, 28, 32), OUT, 7)
    rr(ctx, -410, -350, 820, 520, 10); fs(ctx, (52, 56, 58), None)
    vgrad(ctx, -410, -350, 820, 240, (70, 74, 76), (52, 56, 58))
    poly(ctx, [(-410, 170), (-120, -110), (120, -110), (410, 170)], (82, 84, 86), None)
    for q in range(3):
        line(ctx, 0, -100 + q * 80, 0, -60 + q * 80, (200, 200, 190), 6)
    # đuôi xe tải nhìn từ sau
    box(ctx, -150, -150, 300, 230, (190, 192, 190), OUT, 5)
    for q in range(4):
        line(ctx, -150, -110 + q * 48, 150, -110 + q * 48, (150, 152, 152), 3)
    box(ctx, -150, 80, 300, 40, (60, 60, 64), OUT, 3)
    box(ctx, -170, 60, 30, 24, (200, 50, 40), None); box(ctx, 140, 60, 30, 24, (200, 50, 40), None)
    box(ctx, -70, 36, 140, 42, (236, 236, 228), OUT, 3)
    if o.get('frame', True) and t > 0.5:
        k = min(1.0, (t - 0.5) / 0.4)
        setc(ctx, (90, 230, 120), k); ctx.set_line_width(5); ctx.rectangle(-90, 22, 180, 70); ctx.stroke()
    # scanline
    yy = -350 + (t * 260) % 520
    line(ctx, -410, yy, 410, yy, (150, 220, 200), 3, 0.3)
    circ(ctx, 380, -324, 10, (220, 40, 34) if int(t * 2) % 2 == 0 else (90, 30, 30), None)
    ctx.restore()


def ins_giay_no(ctx, t, o):
    """Tờ giấy nhận nợ viết tay trên bàn, có chữ ký và con dấu công chứng mờ – chữ do lớp chữ vẽ."""
    ins_backdrop(ctx, 'desk')
    ctx.save(); ctx.translate(540, 790); ctx.rotate(-0.05)
    box(ctx, -300, -400, 600, 800, (236, 230, 214), OUT, 4)
    for q in range(9):
        line(ctx, -240, -170 + q * 52, 240 - (q % 3) * 50, -170 + q * 52, (110, 110, 140), 4)
    ctx.move_to(60, 300); ctx.curve_to(100, 250, 140, 330, 200, 280); setc(ctx, (30, 40, 120)); ctx.set_line_width(4); ctx.stroke()
    ctx.new_sub_path(); ctx.arc(-160, 300, 66, 0, 6.3); setc(ctx, (190, 50, 50), 0.6); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()


BGS.update({'nghia_trang': bg_nghia_trang, 'tram_thu_phi': bg_tram_thu_phi})
ALIAS.update({'nghia_trang_dem': ('nghia_trang', {'tod': 'dem'})})
LIGHT_BG.update({'nghia_trang': (880, 470, 'sun'), 'tram_thu_phi': (845, 604, 'lamp')})
INSERTS.update({'thung_xop': ins_thung_xop, 'cam_thu_phi': ins_cam_thu_phi, 'giay_no': ins_giay_no})


# ---- 13/12/2026: vụ "Lái đò sông Phó Đáy" (Vĩnh Phúc 2007–2010) – sông miền Bắc, bến đò làng, đò gỗ, tàu hút cát, bãi cát,
#      đầu ống hút, bát hương ở bến
def do_go(ctx, x, y, s=1.0, face=1, pole=True, t=0.0, bike=False):
    """Đò gỗ dài chở người + xe máy qua sông (người do cast vẽ); sàn đò ở y."""
    ctx.save(); ctx.translate(x, y + 4 * math.sin(t * 1.3)); ctx.scale(s * face, s)
    poly(ctx, [(-340, 0), (340, 0), (400, -40), (310, 60), (-310, 60), (-400, -40)], (92, 66, 46))
    poly(ctx, [(-340, 0), (340, 0), (318, 22), (-318, 22)], (128, 96, 64), OUT, 3)
    for q in range(7):
        line(ctx, -300 + q * 100, 2, -300 + q * 100, 20, (84, 60, 40), 3)
    line(ctx, -330, 40, 330, 40, (70, 50, 34), 3)
    if bike:
        motorbike(ctx, -120, 0, 0.8, (170, 40, 46))
    if pole:
        line(ctx, 300, 0, 470, -360, (126, 100, 62), 7)
    ctx.restore()
    for q in range(3):  # gợn nước quanh mạn
        ctx.new_sub_path(); ctx.save(); ctx.translate(x, y + 66); ctx.scale(1, 0.12)
        ctx.arc(0, 0, 420 * s + q * 50 + (t * 40) % 50, 0, 2 * math.pi); ctx.restore()
        setc(ctx, (170, 180, 186), 0.22); ctx.set_line_width(3); ctx.stroke()


def tau_hut_cat(ctx, x, y, s=1.0, t=0.0, clog=False):
    """Tàu hút cát vỏ sắt: thân sà lan, cabin, cần cẩu, ống hút đen thả xuống nước; clog=True: máy dừng, ống nhấc lên."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    poly(ctx, [(-360, -60), (360, -60), (330, 30), (-330, 30)], (70, 74, 78))
    box(ctx, -360, -80, 720, 22, (150, 60, 40), OUT, 3)
    box(ctx, 120, -240, 190, 160, (186, 186, 178))
    box(ctx, 146, -214, 60, 50, (40, 50, 60), OUT, 3); box(ctx, 226, -214, 60, 50, (40, 50, 60), OUT, 3)
    poly(ctx, [(100, -240), (330, -240), (310, -270), (120, -270)], (60, 90, 120))
    box(ctx, -200, -170, 120, 90, (90, 96, 100))  # máy bơm
    if not clog:
        for q in range(3):
            circ(ctx, -150 + 18 * q, -200 - ((t * 60 + q * 30) % 90), 14 + q * 3, (120, 120, 124), None)
    line(ctx, -140, -170, -330, -400, (60, 60, 64), 10)  # cần
    end = (-430, 40) if not clog else (-470, -120)
    ctx.move_to(-330, -400); ctx.curve_to(-420, -360, -440, -200, end[0], end[1])
    setc(ctx, (24, 24, 26)); ctx.set_line_width(22); ctx.stroke()
    ctx.move_to(-80, -110); ctx.curve_to(-60, -40, 40, -30, 80, -70)
    setc(ctx, (24, 24, 26)); ctx.set_line_width(18); ctx.stroke()
    ctx.restore()


def bg_song_bac(ctx, t, o):
    """Sông Phó Đáy (trung du miền Bắc): núi xa, lũy tre và mái ngói làng bên kia, mặt sông rộng, bờ đất gần.
    opts tod ngay|chieu|dusk|dem; ben (bến đò: dốc đất, cọc buộc, quán lá, bụi tre – bên trái); ferry (đò gỗ), fx, ffrom, fbike,
    fpole; sandbar (bãi cát vàng ven sông bên phải), dredger (tàu hút cát), dx, clog; tape (dây phong tỏa trên bãi cát);
    incense (bát hương nhỏ ở bến, khói); village (mặc định True)."""
    tod = o.get('tod', 'ngay')
    sky = {'ngay': (150, 164, 170), 'chieu': (172, 140, 116), 'dusk': (112, 88, 98), 'dem': (22, 28, 42)}[tod]
    dim = 0.45 if tod == 'dem' else (0.8 if tod == 'dusk' else 1.0)
    vgrad(ctx, -400, -400, 1880, 1100, tuple(v * 0.6 for v in sky), sky)
    if tod in ('chieu', 'dusk'):
        circ(ctx, 820, 520, 56, (240, 186, 136) if tod == 'chieu' else (206, 118, 100), None)
    # dãy núi xa
    ctx.move_to(-400, 640)
    for x in range(-400, 1520, 40):
        ctx.line_to(x, 560 - 70 * math.sin(x / 260.0) - 30 * math.sin(x / 90.0))
    ctx.line_to(1480, 700); ctx.line_to(-400, 700); ctx.close_path()
    setc(ctx, tuple(c * dim for c in (88, 100, 108))); ctx.fill()
    # bờ bên kia: lũy tre + mái ngói
    ctx.move_to(-400, 700); ctx.line_to(1480, 690); ctx.line_to(1480, 740); ctx.line_to(-400, 745); ctx.close_path()
    setc(ctx, tuple(c * dim for c in (70, 84, 60))); ctx.fill()
    rnd = random.Random(31)
    if o.get('village', True):
        for k in range(7):
            hx = -300 + k * 240 + rnd.uniform(-30, 30)
            box(ctx, hx - 50, 668, 100, 50, tuple(c * dim for c in (186, 176, 150)), OUT, 2)
            poly(ctx, [(hx - 66, 670), (hx, 636), (hx + 66, 670)], tuple(c * dim for c in (150, 70, 52)), OUT, 2)
    for k in range(22):
        bx = -380 + k * 90 + rnd.uniform(-20, 20)
        for a in (-0.35, -0.1, 0.15, 0.4):
            ctx.move_to(bx, 720); ctx.curve_to(bx + 60 * a, 660, bx + 120 * a, 620, bx + 180 * a, 600 + rnd.uniform(-20, 20))
            setc(ctx, tuple(c * dim for c in (52, 74, 50))); ctx.set_line_width(7); ctx.stroke()
    # mặt sông
    wc = tuple(c * dim for c in (104, 112, 106)) if tod != 'dem' else (30, 40, 52)
    vgrad(ctx, -400, 740, 1880, 700, wc, tuple(v * 0.62 for v in wc))
    for k in range(24):
        yy = 760 + k * 26
        off = (t * 26 + k * 41) % 220
        for q in range(-2, 9):
            line(ctx, q * 220 - off, yy, q * 220 - off + 80 + k * 2, yy, (190, 196, 196) if tod != 'dem' else (140, 160, 180), 2, 0.22)
    if tod in ('chieu', 'dusk'):
        for k in range(9):
            line(ctx, 780 - k * 6, 760 + k * 40, 860 + k * 6, 760 + k * 40, (240, 190, 140), 4, 0.3)
    # bãi cát bên phải
    if o.get('sandbar'):
        ctx.move_to(360, 1460); ctx.curve_to(560, 1140, 860, 1040, 1480, 1010); ctx.line_to(1480, 1500); ctx.close_path()
        setc(ctx, tuple(c * dim for c in (196, 178, 136))); ctx.fill()
        for q in range(8):
            line(ctx, 640 + q * 90, 1120 + (q % 3) * 60, 700 + q * 90, 1116 + (q % 3) * 60, tuple(c * dim for c in (170, 150, 110)), 3)
    if o.get('dredger'):
        tau_hut_cat(ctx, o.get('dx', 760), 900, 0.8, t, clog=o.get('clog', False))
    # bến đò bên trái
    if o.get('ben'):
        poly(ctx, [(-400, 1030), (180, 1040), (360, 1180), (470, 1500), (-400, 1500)], tuple(c * dim for c in (112, 90, 62)))
        for q in range(6):
            line(ctx, 170 + q * 30, 1060 + q * 26, 270 + q * 30, 1060 + q * 26, tuple(c * dim for c in (80, 64, 46)), 5)
        line(ctx, 400, 1150, 400, 1330, (80, 62, 40), 10)
        circ(ctx, 400, 1150, 8, (80, 62, 40), None)
        poly(ctx, [(-60, 860), (240, 840), (270, 900), (-80, 920)], tuple(c * dim for c in (156, 134, 82)))
        for q in range(2):
            line(ctx, -30 + q * 260, 905, -30 + q * 260, 1040, (70, 56, 40), 6)
        box(ctx, 10, 960, 180, 70, tuple(c * dim for c in (120, 96, 66)))
        bamboo(ctx, 40, 1040, 680, 1.0, tuple(c * dim for c in (64, 92, 60)))
        bamboo(ctx, 120, 1044, 600, 0.9, tuple(c * dim for c in (60, 86, 56)))
        if o.get('incense'):
            ix = 300
            box(ctx, ix, 1120, 50, 34, (150, 120, 70), OUT, 3)
            for q in range(3):
                line(ctx, ix + 14 + q * 12, 1120, ix + 14 + q * 12, 1070, (170, 60, 40), 3)
                ctx.move_to(ix + 14 + q * 12, 1070)
                ctx.curve_to(ix + q * 12 + 10 * math.sin(t * 2 + q), 1020, ix + 30 + q * 12, 980, ix + 10 + q * 14, 930 - (t * 20) % 40)
                setc(ctx, (220, 220, 220), 0.35); ctx.set_line_width(4); ctx.stroke()
    if o.get('ferry'):
        fx = o.get('fx', 540)
        if o.get('ffrom') is not None:
            fx = o['ffrom'] + (fx - o['ffrom']) * ease(min(1.0, t / 3.0))
        do_go(ctx, fx, FEET + 6, 0.9, o.get('fface', 1), o.get('fpole', True), t, bike=o.get('fbike', False))
    # bờ gần
    if o.get('bank', True):
        ctx.move_to(-400, 1520)
        for x in range(-400, 1500, 60):
            ctx.line_to(x, 1440 + 24 * math.sin(x / 80.0))
        ctx.line_to(1480, 2400); ctx.line_to(-400, 2400); ctx.close_path(); setc(ctx, tuple(c * dim for c in (64, 56, 42))); ctx.fill()
        grass(ctx, 1420, 1500, seed=23, col=tuple(c * dim for c in (60, 78, 50)))
    if o.get('tape'):
        for k in range(3):
            line(ctx, 520, 1140 + k * 6, 1480, 1060 + k * 6, (220, 190, 40), 10)
            line(ctx, 520, 1140 + k * 6, 1480, 1060 + k * 6, OUT, 2, 0.5)
    if tod == 'dem':
        circ(ctx, 160, 880, 9, (255, 220, 150), None)
        setc(ctx, (10, 14, 24), 0.3); ctx.rectangle(-400, -400, 1880, 2700); ctx.fill()


def ins_ong_hut(ctx, t, o):
    """Cận đầu ống hút cát đen nhấc khỏi mặt nước đục; mắc ở miệng ống là một chiếc quần vải sẫm màu (không thấy gì khác)."""
    ins_backdrop(ctx, 'dark')
    vgrad(ctx, -400, 980, 1880, 900, (110, 106, 90), (40, 38, 34))
    for k in range(10):
        line(ctx, -400, 1000 + k * 30, 1480, 1000 + k * 30 + 4, (150, 146, 126), 3, 0.3)
    ctx.move_to(-200, 300); ctx.curve_to(100, 380, 300, 560, 470, 760)
    setc(ctx, (24, 24, 26)); ctx.set_line_width(120); ctx.stroke()
    ctx.save(); ctx.translate(500, 800); ctx.rotate(0.75)
    ctx.new_sub_path(); ctx.save(); ctx.scale(0.45, 1); ctx.arc(0, 0, 80, 0, 2 * math.pi); ctx.restore()
    fs(ctx, (60, 60, 64), OUT, 5)
    ctx.restore()
    sw = 6 * math.sin(t * 1.5)
    poly(ctx, [(500, 820), (600, 830), (640 + sw, 1050), (590 + sw, 1060), (560, 920), (540, 1070), (490 + sw, 1066), (470, 860)],
         (56, 54, 74), OUT, 4)
    for q in range(4):
        circ(ctx, 560 + q * 18, 1110 + ((t * 50 + q * 20) % 60), 5, (150, 146, 126), None)


def ins_bat_huong(ctx, t, o):
    """Bát hương sứ nhỏ cắm ba nén nhang trên bến đất ven sông, đĩa hoa quả, khói bay – lúc chạng vạng."""
    ins_backdrop(ctx, 'dark')
    vgrad(ctx, -400, -400, 1880, 1200, (60, 52, 60), (26, 26, 34))
    vgrad(ctx, -400, 760, 1880, 400, (70, 80, 86), (34, 40, 46))
    for k in range(8):
        line(ctx, -400, 780 + k * 40, 1480, 784 + k * 40, (150, 160, 170), 2, 0.25)
    vgrad(ctx, -400, 1060, 1880, 900, (92, 74, 54), (36, 30, 24))
    ctx.save(); ctx.translate(540, 1080)
    poly(ctx, [(-110, -150), (110, -150), (90, 0), (-90, 0)], (214, 206, 186), OUT, 5)
    box(ctx, -120, -170, 240, 26, (196, 186, 160), OUT, 4)
    for q in range(3):
        xq = -40 + q * 40
        line(ctx, xq, -170, xq + (q - 1) * 8, -420, (170, 60, 40), 6)
        circ(ctx, xq + (q - 1) * 8, -422, 6, (255, 140, 60), None)
        ctx.move_to(xq + (q - 1) * 8, -430)
        ctx.curve_to(xq - 30 + 20 * math.sin(t * 1.6 + q), -540, xq + 40, -620, xq - 10 + q * 10, -720 - (t * 25) % 60)
        setc(ctx, (220, 220, 222), 0.4); ctx.set_line_width(6); ctx.stroke()
    ctx.new_sub_path(); ctx.save(); ctx.translate(280, -20); ctx.scale(1, 0.3); ctx.arc(0, 0, 120, 0, 2 * math.pi); ctx.restore()
    fs(ctx, (200, 196, 186), OUT, 4)
    for q, c in enumerate(((220, 170, 60), (90, 140, 70), (200, 80, 60))):
        circ(ctx, 230 + q * 50, -50, 34, c, OUT, 3)
    ctx.restore()


BGS.update({'song_bac': bg_song_bac})
ALIAS.update({'song_bac_dem': ('song_bac', {'tod': 'dem'}), 'ben_do': ('song_bac', {'ben': True})})
LIGHT_BG.update({'song_bac': (820, 520, 'sun')})
INSERTS.update({'ong_hut': ins_ong_hut, 'bat_huong': ins_bat_huong})


# ---- 15/12/2026: vụ "Chiếc vòng tay ở hồ nước thải" (KCN Khai Quang, Vĩnh Yên) – hồ xử lý nước thải, cổng nhà máy, lán cửu vạn vùng biên
def factory_row(ctx, y, dim=1.0, seed=5, smoke_t=0.0):
    """Dãy nhà xưởng mái răng cưa phía xa + ống khói."""
    rnd = random.Random(seed)
    x = -380
    while x < 1480:
        w = rnd.uniform(220, 360); h = rnd.uniform(110, 170)
        col = tuple(c * dim for c in rnd.choice([(150, 156, 160), (134, 146, 152), (168, 164, 154)]))
        box(ctx, x, y - h, w, h, col, OUT, 2)
        n = int(w // 60)
        for q in range(n):
            poly(ctx, [(x + q * 60, y - h), (x + q * 60 + 40, y - h - 34), (x + q * 60 + 60, y - h)],
                 tuple(c * dim for c in (90, 120, 150)), OUT, 2)
        for q in range(int(w // 50)):
            box(ctx, x + 14 + q * 50, y - h + 30, 26, 18, tuple(c * dim for c in (70, 84, 96)), None)
        x += w + rnd.uniform(10, 40)
    for cx in (260, 940):
        box(ctx, cx - 18, y - 360, 36, 360, tuple(c * dim for c in (170, 160, 150)), OUT, 2)
        for q in range(2):
            box(ctx, cx - 18, y - 340 + q * 40, 36, 12, tuple(c * dim for c in (180, 60, 50)), None)
        for q in range(4):
            r = 30 + q * 16
            setc(ctx, (210, 210, 212), 0.22 - q * 0.04)
            ctx.new_sub_path(); ctx.arc(cx + q * 40 + 10 * math.sin(smoke_t + q), y - 400 - q * 60, r, 0, 6.3); ctx.fill()


def bg_ho_kcn(ctx, t, o):
    """Hồ xử lý nước thải của khu công nghiệp: nhà xưởng mái răng cưa phía xa, hàng rào lưới, bờ đất cỏ dại, mặt nước đục xanh rêu
    có bèo, ống xả bê tông. opts tod ngay|chieu|dusk|dem; tape (dây phong tỏa); reeds (mặc định True); pipe (mặc định True)."""
    tod = o.get('tod', 'ngay')
    sky = {'ngay': (150, 162, 168), 'chieu': (176, 146, 120), 'dusk': (108, 86, 96), 'dem': (20, 26, 40)}[tod]
    dim = 0.42 if tod == 'dem' else (0.78 if tod == 'dusk' else 1.0)
    vgrad(ctx, -400, -400, 1880, 1100, tuple(v * 0.6 for v in sky), sky)
    if tod in ('chieu', 'dusk'):
        circ(ctx, 830, 470, 52, (240, 190, 140) if tod == 'chieu' else (210, 120, 100), None)
    factory_row(ctx, 700, dim, 5, t)
    # hàng rào lưới B40 + cột điện
    box(ctx, -400, 700, 1880, 40, tuple(c * dim for c in (92, 104, 76)), None)
    for q in range(-6, 26):
        line(ctx, q * 60, 640, q * 60, 730, tuple(c * dim for c in (70, 74, 78)), 3)
    for q in range(-30, 60):
        line(ctx, q * 30, 640, q * 30 + 90, 730, tuple(c * dim for c in (110, 116, 120)), 1, 0.5)
        line(ctx, q * 30 + 90, 640, q * 30, 730, tuple(c * dim for c in (110, 116, 120)), 1, 0.5)
    line(ctx, -400, 640, 1480, 640, tuple(c * dim for c in (70, 74, 78)), 3)
    for px in (120, 760):
        line(ctx, px, 360, px, 740, (60, 58, 56), 9)
        line(ctx, px - 60, 390, px + 60, 390, (60, 58, 56), 6)
    ctx.move_to(-400, 395); ctx.curve_to(200, 430, 500, 430, 1480, 395); setc(ctx, (30, 30, 30), 0.7); ctx.set_line_width(2); ctx.stroke()
    # bờ hồ phía xa
    box(ctx, -400, 740, 1880, 40, tuple(c * dim for c in (110, 98, 72)), None)
    # mặt nước
    wc = tuple(c * dim for c in (92, 108, 80)) if tod != 'dem' else (26, 36, 34)
    vgrad(ctx, -400, 780, 1880, 560, wc, tuple(v * 0.6 for v in wc))
    for k in range(18):
        yy = 800 + k * 28
        off = (t * 18 + k * 37) % 200
        for q in range(-2, 10):
            line(ctx, q * 200 - off, yy, q * 200 - off + 70, yy, (170, 180, 150) if tod != 'dem' else (100, 120, 120), 2, 0.2)
    rnd = random.Random(17)
    for _ in range(46):  # bèo
        bx = rnd.uniform(-200, 1300); by = rnd.uniform(800, 1180)
        ctx.save(); ctx.translate(bx + 6 * math.sin(t * 0.6 + bx), by); ctx.scale(1, 0.4)
        ctx.new_sub_path(); ctx.arc(0, 0, rnd.uniform(14, 34), 0, 6.3); ctx.restore()
        setc(ctx, tuple(c * dim for c in (74, 120, 60)), 0.9); ctx.fill()
    if tod in ('chieu', 'dusk'):
        for k in range(8):
            line(ctx, 790 - k * 6, 800 + k * 40, 870 + k * 6, 800 + k * 40, (240, 190, 140), 4, 0.25)
    if o.get('pipe', True):
        box(ctx, 870, 1040, 260, 90, tuple(c * dim for c in (150, 148, 140)), OUT, 4)
        ctx.save(); ctx.translate(870, 1085); ctx.scale(0.4, 1); ctx.new_sub_path(); ctx.arc(0, 0, 45, 0, 6.3); ctx.restore()
        fs(ctx, (30, 32, 30), OUT, 3)
    # bờ gần: đất + cỏ dại + lau sậy
    ctx.move_to(-400, 1180)
    for x in range(-400, 1500, 50):
        ctx.line_to(x, 1160 + 18 * math.sin(x / 70.0))
    ctx.line_to(1480, 2400); ctx.line_to(-400, 2400); ctx.close_path(); setc(ctx, tuple(c * dim for c in (88, 76, 56))); ctx.fill()
    grass(ctx, 1150, 1220, seed=29, col=tuple(c * dim for c in (70, 92, 56)))
    if o.get('reeds', True):
        for k in range(16):
            rx = -60 + k * 75 + rnd.uniform(-20, 20)
            if 300 < rx < 780:
                continue
            for a in (-0.3, 0.0, 0.25):
                sw = 8 * math.sin(t * 1.2 + k)
                ctx.move_to(rx, 1190); ctx.curve_to(rx + 30 * a, 1100, rx + 60 * a + sw, 1040, rx + 80 * a + sw, 990 + rnd.uniform(-30, 20))
                setc(ctx, tuple(c * dim for c in (110, 120, 74))); ctx.set_line_width(5); ctx.stroke()
    if o.get('tape'):
        for k in range(3):
            line(ctx, -400, 1130 + k * 6, 1480, 1100 + k * 6, (220, 190, 40), 10)
            line(ctx, -400, 1130 + k * 6, 1480, 1100 + k * 6, OUT, 2, 0.5)
        for px in (80, 1000):
            line(ctx, px, 1100, px, 1200, (200, 200, 196), 8)
    if tod == 'dem':
        for lx in (300, 700, 1000):
            circ(ctx, lx, 600, 7, (255, 220, 150), None)
        setc(ctx, (10, 14, 24), 0.3); ctx.rectangle(-400, -400, 1880, 2700); ctx.fill()


def bg_kcn(ctx, t, o):
    """Cổng nhà máy trong khu công nghiệp lúc đổi ca: tường rào, cổng sắt trượt, chòi bảo vệ, biển công ty (không chữ), nhà xưởng,
    hàng xe máy của công nhân, công nhân áo đồng phục đi bộ phía xa. opts tod ngay|chieu|dem; crowd (mặc định True)."""
    tod = o.get('tod', 'chieu')
    sky = {'ngay': (150, 162, 168), 'chieu': (176, 146, 120), 'dem': (20, 26, 40)}[tod]
    dim = 0.45 if tod == 'dem' else 1.0
    vgrad(ctx, -400, -400, 1880, 1400, tuple(v * 0.6 for v in sky), sky)
    box(ctx, -200, 380, 1480, 400, tuple(c * dim for c in (176, 180, 182)), OUT, 3)
    for q in range(12):
        poly(ctx, [(-200 + q * 124, 380), (-200 + q * 124 + 80, 320), (-200 + q * 124 + 124, 380)], tuple(c * dim for c in (86, 120, 160)), OUT, 2)
    for q in range(10):
        box(ctx, -150 + q * 140, 460, 90, 60, tuple(c * dim for c in (70, 90, 110)), OUT, 2)
    box(ctx, 280, 560, 520, 90, tuple(c * dim for c in (40, 70, 120)), OUT, 3)  # biển công ty (trống)
    for q in range(3):
        line(ctx, 320, 586 + q * 22, 760 - q * 80, 586 + q * 22, tuple(c * dim for c in (200, 210, 220)), 6, 0.6)
    # tường rào + cổng
    box(ctx, -400, 780, 1880, WALL - 780, tuple(c * dim for c in (196, 190, 176)), OUT, 3)
    box(ctx, 240, 760, 600, WALL - 760, tuple(c * dim for c in (60, 62, 66)), OUT, 3)
    for q in range(16):
        line(ctx, 260 + q * 37, 780, 260 + q * 37, WALL, tuple(c * dim for c in (150, 154, 158)), 5)
    box(ctx, 880, 700, 180, 260, tuple(c * dim for c in (210, 206, 196)), OUT, 3)  # chòi bảo vệ
    box(ctx, 910, 760, 120, 80, (255, 230, 170) if tod == 'dem' else tuple(c * dim for c in (90, 110, 120)), OUT, 3)
    vgrad(ctx, -400, WALL, 1880, 960, tuple(c * dim for c in (110, 108, 102)), tuple(c * dim for c in (40, 38, 36)))
    box(ctx, -400, WALL, 1880, 30, tuple(c * dim for c in (150, 146, 136)), OUT, 3)
    for q in range(4):
        motorbike(ctx, -120 + q * 110, WALL + 120, 0.6, rnd_col(q), 1)
    if o.get('crowd', True):
        rnd = random.Random(9)
        for k in range(9):
            x = 280 + k * 60 + 20 * math.sin(t * 0.8 + k) + (t * 30 * (1 if k % 2 else -1)) % 40
            s = 0.42
            circ(ctx, x, WALL + 10 - 300 * s, 34 * s, (210, 186, 160), (20, 20, 22), 2)
            rr(ctx, x - 40 * s, WALL + 10 - 300 * s + 30 * s, 80 * s, 150 * s, 18 * s)
            fs(ctx, tuple(c * dim for c in (70, 110, 150)), (20, 20, 22), 2)
            box(ctx, x - 46 * s, WALL + 10 - 300 * s + 170 * s, 92 * s, 120 * s, tuple(c * dim for c in (40, 44, 60)), (20, 20, 22), 2)
    if tod == 'dem':
        setc(ctx, (10, 14, 24), 0.28); ctx.rectangle(-400, -400, 1880, 2700); ctx.fill()


def rnd_col(q):
    return [(150, 40, 46), (40, 60, 120), (30, 30, 34), (200, 200, 196)][q % 4]


def bg_bien_gioi(ctx, t, o):
    """Vùng núi biên giới phía Bắc: nhiều lớp núi xanh, sương, rừng; bãi đất có căn lán cột tre mái bạt xanh, bao hàng chồng,
    đường đất đỏ. opts tod sang|ngay|chieu|dem; lan (mặc định True), lx; sacks (mặc định True)."""
    tod = o.get('tod', 'sang')
    sky = {'sang': (176, 170, 160), 'ngay': (150, 166, 172), 'chieu': (172, 138, 114), 'dem': (20, 26, 38)}[tod]
    dim = 0.42 if tod == 'dem' else 1.0
    vgrad(ctx, -400, -400, 1880, 1200, tuple(v * 0.6 for v in sky), sky)
    for li, (yb, col, amp) in enumerate(((520, (110, 130, 130), 90), (620, (84, 108, 96), 110), (720, (62, 88, 70), 80))):
        ctx.move_to(-400, yb + 200)
        for x in range(-400, 1520, 40):
            ctx.line_to(x, yb - amp * abs(math.sin(x / (230.0 + li * 60) + li)) - 30 * math.sin(x / 70.0 + li))
        ctx.line_to(1480, 1100); ctx.line_to(-400, 1100); ctx.close_path(); setc(ctx, tuple(c * dim for c in col)); ctx.fill()
        if tod != 'dem':
            vgrad(ctx, -400, yb - 40, 1880, 80, (220, 220, 214), (220, 220, 214), 0.0, 0.25)
    for k in range(14):
        tree(ctx, -360 + k * 130, 860, 0.8, tuple(c * dim for c in (44, 72, 54)))
    # bãi đất đỏ
    vgrad(ctx, -400, 860, 1880, 1100, tuple(c * dim for c in (150, 96, 66)), tuple(c * dim for c in (70, 46, 34)))
    ctx.move_to(-400, 1500); ctx.curve_to(200, 1100, 600, 980, 1480, 940); ctx.line_to(1480, 1000); ctx.curve_to(700, 1040, 300, 1160, -100, 1500)
    ctx.close_path(); setc(ctx, tuple(c * dim for c in (176, 120, 80))); ctx.fill()
    if o.get('lan', True):
        lx = o.get('lx', 300)
        for px in (lx - 300, lx - 100, lx + 100, lx + 300):
            line(ctx, px, 760, px, 1000, tuple(c * dim for c in (130, 110, 70)), 10)
        poly(ctx, [(lx - 360, 780), (lx, 680), (lx + 360, 780), (lx + 340, 800), (lx - 340, 800)], tuple(c * dim for c in (50, 100, 150)), OUT, 4)
        for q in range(6):
            line(ctx, lx - 300 + q * 120, 790, lx - 300 + q * 120 + 40, 700 + abs(q - 2.5) * 20, tuple(c * dim for c in (40, 80, 120)), 3)
        box(ctx, lx - 300, 880, 600, 120, tuple(c * dim for c in (40, 36, 32)), None)  # gầm lán tối
        for q in range(5):
            box(ctx, lx - 280 + q * 110, 940, 90, 26, tuple(c * dim for c in (120, 110, 90)), OUT, 2)  # chiếu/ván ngủ
    if o.get('sacks', True):
        for row in range(3):
            for q in range(4 - row):
                sx = 760 + q * 90 + row * 45
                sy = 1000 - row * 52
                rr(ctx, sx - 44, sy - 50, 88, 54, 18); fs(ctx, tuple(c * dim for c in (200, 196, 170)), OUT, 3)
    if tod == 'dem':
        circ(ctx, o.get('lx', 300), 840, 10, (255, 210, 140), None)
        setc(ctx, (10, 14, 24), 0.28); ctx.rectangle(-400, -400, 1880, 2700); ctx.fill()


def ins_vong_tay(ctx, t, o):
    """Chiếc vòng tay hạt tròn trong túi niêm phong vật chứng, đèn bàn rọi."""
    ins_backdrop(ctx, 'desk')
    ctx.save(); ctx.translate(540, 780); ctx.rotate(-0.04)
    rr(ctx, -320, -340, 640, 680, 24); fs(ctx, (200, 206, 210), OUT, 5, a=0.28)
    box(ctx, -320, -340, 640, 60, (170, 40, 36), OUT, 4)
    for q in range(4):
        line(ctx, -280, 250 + q * 18, -60, 250 + q * 18, (90, 90, 96), 3, 0.6)
    n = 18
    for q in range(n):
        a = q / n * 2 * math.pi + 0.1 * math.sin(t * 0.5)
        x = 190 * math.cos(a); y = 150 * math.sin(a)
        circ(ctx, x, y, 30, (196, 170, 120) if q % 3 else (150, 160, 170), OUT, 3)
        circ(ctx, x - 9, y - 9, 8, (240, 230, 210), None)
    ctx.restore()
    k = 0.5 + 0.5 * math.sin(t * 2)
    setc(ctx, (255, 240, 200), 0.08 + 0.06 * k); ctx.new_sub_path(); ctx.arc(540, 780, 360, 0, 6.3); ctx.fill()


def ins_atm(ctx, t, o):
    """Cây ATM nhìn chính diện: màn hình xanh, bàn phím, khe thẻ có chiếc thẻ đang rút ra, mắt camera tròn có đèn đỏ."""
    ins_backdrop(ctx, 'dark')
    ctx.save(); ctx.translate(540, 780)
    rr(ctx, -330, -480, 660, 1000, 30); fs(ctx, (150, 156, 160), OUT, 6)
    box(ctx, -330, -480, 660, 110, (40, 70, 130), OUT, 5)
    circ(ctx, 0, -330, 26, (20, 22, 26), OUT, 4)
    circ(ctx, 0, -330, 9, (220, 40, 34) if int(t * 2) % 2 == 0 else (90, 30, 30), None)
    rr(ctx, -250, -280, 500, 330, 16); fs(ctx, (30, 34, 40), OUT, 5)
    rr(ctx, -226, -256, 452, 282, 8); fs(ctx, (40, 110, 180), None)
    for q in range(3):
        box(ctx, -170, -150 + q * 56, 340, 34, (220, 236, 250), None)
    box(ctx, -220, 100, 200, 24, (30, 30, 34), OUT, 3)  # khe thẻ
    pull = min(1.0, t / 1.2) * 70
    box(ctx, -190, 30 - pull * 0.2, 140, 80 + pull * 0.2, (200, 160, 60), OUT, 3)
    for r in range(4):
        for c in range(3):
            rr(ctx, 40 + c * 70, 90 + r * 62, 56, 46, 8); fs(ctx, (210, 212, 214), OUT, 3)
    box(ctx, -200, 380, 400, 30, (30, 30, 34), OUT, 3)  # khe tiền
    ctx.restore()


BGS.update({'ho_kcn': bg_ho_kcn, 'kcn': bg_kcn, 'bien_gioi': bg_bien_gioi})
ALIAS.update({'ho_kcn_dem': ('ho_kcn', {'tod': 'dem'})})
LIGHT_BG.update({'ho_kcn': (830, 470, 'sun'), 'kcn': (860, 300, 'sun'), 'bien_gioi': (200, 300, 'sun')})
INSERTS.update({'vong_tay': ins_vong_tay, 'atm': ins_atm})


# ------------------------------------------------------------------ 16/12: vụ đèo Thung Khe
def _nui_da(ctx, pts, col, dim=1.0, seed=3):
    """Vách núi đá vôi: khối sáng + vệt nứt + bụi cây."""
    c = tuple(v * dim for v in col)
    poly(ctx, pts, c, tuple(v * 0.4 for v in c), 4)
    rnd = random.Random(seed)
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    ctx.save(); ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.close_path(); ctx.clip()
    for _ in range(46):
        x = rnd.uniform(min(xs), max(xs)); y = rnd.uniform(min(ys), max(ys)); h = rnd.uniform(40, 150)
        line(ctx, x, y, x + rnd.uniform(-26, 26), y + h, tuple(v * rnd.uniform(0.6, 0.85) for v in c), rnd.uniform(3, 8), 0.7)
    for _ in range(18):
        x = rnd.uniform(min(xs), max(xs)); y = rnd.uniform(min(ys), max(ys))
        ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.6); ctx.new_sub_path(); ctx.arc(0, 0, rnd.uniform(20, 48), 0, 6.3); ctx.restore()
        setc(ctx, tuple(v * dim for v in (62, 88, 62)), 0.9); ctx.fill()
    ctx.restore()


def _lop_nui(ctx, sky, dim, tod):
    for li, (yb, col, amp) in enumerate(((560, (120, 134, 140), 120), (680, (92, 110, 108), 130), (790, (66, 88, 76), 90))):
        ctx.move_to(-400, yb + 300)
        for x in range(-400, 1520, 30):
            ctx.line_to(x, yb - amp * abs(math.sin(x / (170.0 + li * 70) + li * 1.7)) - 22 * math.sin(x / 47.0 + li))
        ctx.line_to(1480, 1300); ctx.line_to(-400, 1300); ctx.close_path(); setc(ctx, tuple(c * dim for c in col)); ctx.fill()
        if tod != 'dem':
            vgrad(ctx, -400, yb - 20, 1880, 110, (226, 226, 222), (226, 226, 222), 0.0, 0.28)


SKY_DEO = {'ngay': (158, 170, 176), 'sang': (186, 178, 168), 'chieu': (184, 146, 118), 'dusk': (104, 84, 96), 'dem': (20, 26, 40)}


def bg_deo(ctx, t, o):
    """Đèo Thung Khe (quốc lộ 6): vách đá vôi bên phải, vực + lớp núi mù sương bên trái, đường nhựa cong, cọc tiêu trắng đỏ.
    opts tod sang|ngay|chieu|dusk|dem; car (ô tô 7 chỗ), cx, cface, push (xe trượt dần về mép vực), tape, lights."""
    tod = o.get('tod', 'ngay'); sky = SKY_DEO[tod]
    dim = 0.4 if tod == 'dem' else (0.72 if tod == 'dusk' else 1.0)
    vgrad(ctx, -400, -400, 1880, 1300, tuple(v * 0.62 for v in sky), sky)
    if tod in ('chieu', 'dusk'):
        circ(ctx, 220, 480, 54, (244, 196, 146) if tod == 'chieu' else (214, 124, 104), None)
    if tod == 'dem':
        circ(ctx, 230, 420, 38, (226, 226, 210), None)
        for k in range(30):
            circ(ctx, (k * 197) % 1080, (k * 83) % 420 + 90, 2.2, (220, 224, 230), None)
    _lop_nui(ctx, sky, dim, tod)
    _nui_da(ctx, [(640, 960), (690, 700), (740, 560), (800, 420), (880, 300), (960, 130), (1100, 0), (1500, -200), (1500, 980)],
            (190, 188, 178), dim, 7)
    # mép vực bên trái: dốc cỏ rơi xuống
    poly(ctx, [(-400, 1010), (120, 960), (640, 950), (1480, 960), (1480, 1060), (-400, 1110)], tuple(c * dim for c in (92, 96, 66)), None)
    grass(ctx, 950, 1010, seed=41, col=tuple(c * dim for c in (78, 98, 58)))
    # đường nhựa
    poly(ctx, [(-400, 1080), (200, 1030), (700, 1010), (1480, 1010), (1480, 2400), (-400, 2400)], tuple(c * dim for c in (82, 82, 86)), None)
    for k in range(-2, 9):
        poly(ctx, [(k * 240, 1262), (k * 240 + 130, 1258), (k * 240 + 130, 1270), (k * 240, 1274)], tuple(c * dim for c in (214, 206, 170)), None)
    # cọc tiêu
    for k in range(-1, 7):
        px = 20 + k * 118; py = 1052 - k * 8
        if o.get('push') and 180 < px < 480:
            continue
        box(ctx, px, py - 74, 24, 78, tuple(c * dim for c in (232, 232, 226)), OUT, 3)
        box(ctx, px, py - 74, 24, 24, tuple(c * dim for c in (196, 54, 44)), None)
    # biển cảnh báo đường cong
    line(ctx, 900, 1010, 900, 800, tuple(c * dim for c in (170, 170, 168)), 10)
    poly(ctx, [(900, 690), (966, 806), (834, 806)], tuple(c * dim for c in (236, 200, 60)), (170, 40, 36), 9)
    ctx.move_to(884, 792); ctx.curve_to(884, 750, 924, 760, 910, 728); setc(ctx, (30, 30, 30)); ctx.set_line_width(8); ctx.stroke()
    if o.get('car'):
        cx = o.get('cx', 420); cy = 1160
        if o.get('push'):
            k = ease(o.get('_lt', t) / 2.6)
            ctx.save(); ctx.translate(cx - 190 * k, cy - 60 * k); ctx.rotate(-0.16 * k)
            suv(ctx, 0, 0, 0.92 - 0.06 * k, tuple(c * (0.75 if tod == 'dem' else 1) for c in (176, 180, 182)), -1); ctx.restore()
        else:
            if o.get('from') is not None:
                cx = o['from'] + (cx - o['from']) * ease(o.get('_lt', t) / 2.6)
            suv(ctx, cx, cy, 0.92, tuple(c * (0.75 if tod == 'dem' else 1) for c in (176, 180, 182)), o.get('cface', -1))
            if tod == 'dem':
                fx = o.get('cface', -1)
                g = cairo.LinearGradient(cx + fx * 268, 0, cx + fx * 800, 0)
                g.add_color_stop_rgba(0, 1, 0.92, 0.66, 0.42); g.add_color_stop_rgba(1, 1, 0.92, 0.66, 0.0)
                ctx.move_to(cx + fx * 268, cy - 126); ctx.line_to(cx + fx * 800, cy - 230); ctx.line_to(cx + fx * 800, cy + 70); ctx.close_path()
                ctx.set_source(g); ctx.fill()
    if o.get('tape'):
        for k in range(3):
            line(ctx, -100, 1006 + k * 6, 800, 976 + k * 6, (220, 190, 40), 10)
        line(ctx, -100, 1014, 800, 984, OUT, 2, 0.5)
    for k in range(3):  # sương trôi
        mx = (k * 520 + t * 22) % 1700 - 400
        vgrad(ctx, mx, 820 + k * 34, 560, 60, (230, 230, 228), (230, 230, 228), 0.0, 0.14 if tod != 'dem' else 0.05)


def bg_vuc(ctx, t, o):
    """Đáy vực dưới đèo: sườn dốc đá + cỏ, con đường nhỏ xíu phía trên cao, chiếc xe 7 chỗ móp nằm nghiêng (không người).
    opts tod ngay|chieu|dem; car (mặc định True), cx; tape; lamps (đèn khám nghiệm ban đêm); track (vệt trượt trên sườn); marks (cọc số vật chứng)."""
    tod = o.get('tod', 'ngay'); sky = SKY_DEO[tod]; dim = 0.42 if tod == 'dem' else 1.0
    vgrad(ctx, -400, -400, 1880, 900, tuple(v * 0.62 for v in sky), sky)
    # sườn núi
    _nui_da(ctx, [(-400, 1000), (-400, 60), (60, 140), (300, 250), (520, 270), (760, 190), (1000, 120), (1480, 20), (1480, 1000)],
            (150, 156, 138), dim, 11)
    # đường đèo trên cao + cọc tiêu
    line(ctx, 60, 152, 320, 262, tuple(c * dim for c in (70, 70, 74)), 16); line(ctx, 320, 262, 760, 202, tuple(c * dim for c in (70, 70, 74)), 16)
    for k in range(10):
        line(ctx, 330 + k * 42, 252 - k * 6, 330 + k * 42, 232 - k * 6, (232, 232, 226) if tod != 'dem' else (110, 110, 112), 6)
    # sườn cỏ
    ctx.move_to(-400, 900); ctx.curve_to(0, 560, 300, 470, 560, 520); ctx.curve_to(760, 560, 1000, 700, 1480, 820); ctx.line_to(1480, 1300); ctx.line_to(-400, 1300); ctx.close_path()
    setc(ctx, tuple(c * dim for c in (96, 110, 70))); ctx.fill()
    rnd = random.Random(23)
    for _ in range(26):
        x = rnd.uniform(-100, 1180); y = rnd.uniform(640, 930); r = rnd.uniform(16, 46)
        poly(ctx, [(x - r, y), (x - r * 0.5, y - r * 0.8), (x + r * 0.4, y - r * 0.9), (x + r, y)], tuple(c * dim for c in (170, 170, 160)), OUT, 3)
    if o.get('track'):
        for dx in (0, 34):
            ctx.move_to(540 + dx, 250); ctx.curve_to(560 + dx, 480, 640 + dx, 640, 690 + dx, 900)
            setc(ctx, tuple(c * dim for c in (86, 62, 44)), 0.9); ctx.set_line_width(13); ctx.stroke()
    for (px, s) in ((40, 0.8), (1010, 0.9), (200, 0.6)):
        tree(ctx, px, 930, s, tuple(c * dim for c in (48, 78, 54)))
    # đáy
    vgrad(ctx, -400, 940, 1880, 1100, tuple(c * dim for c in (104, 112, 70)), tuple(c * dim for c in (50, 56, 38)))
    grass(ctx, 930, 1010, seed=51, col=tuple(c * dim for c in (84, 110, 60)))
    if o.get('car', True):
        cx = o.get('cx', 740)
        ctx.save(); ctx.translate(cx, 1040); ctx.rotate(0.2)
        suv(ctx, 0, 0, 0.86, tuple(c * (0.7 if tod == 'dem' else 1) for c in (172, 176, 178)), 1)
        for (a, b, c_, d) in ((-250, -150, -160, -120), (60, -120, 190, -90), (190, -140, 280, -170)):  # vết móp
            line(ctx, a * 0.86, b * 0.86, c_ * 0.86, d * 0.86, (70, 74, 78), 7, 0.8)
        for q in range(5):  # kính rạn
            line(ctx, -20, -172, -70 + q * 34, -200 + (q % 2) * 46, (210, 216, 220), 3, 0.9)
        ctx.restore()
        for q in range(9):
            poly(ctx, [(cx - 300 + q * 74, 1090 + (q * 29) % 40), (cx - 286 + q * 74, 1080 + (q * 29) % 40), (cx - 276 + q * 74, 1096 + (q * 29) % 40)],
                 tuple(c * dim for c in (200, 206, 210)), OUT, 2)
    grass(ctx, 1060, 1130, seed=61, col=tuple(c * dim for c in (74, 100, 54)))
    if o.get('marks'):
        for q, mx in enumerate((110, 330, 560)):
            poly(ctx, [(mx, 1130), (mx + 22, 1076), (mx + 44, 1130)], (236, 200, 60), OUT, 3)
    if o.get('tape'):
        for k in range(3):
            line(ctx, -100, 1010 + k * 6, 1180, 986 + k * 6, (220, 190, 40), 10)
        line(ctx, -100, 1018, 1180, 994, OUT, 2, 0.5)
    if o.get('lamps'):
        for lx in (90, 1000):
            line(ctx, lx, 1120, lx, 740, (60, 62, 66), 9)
            box(ctx, lx - 44, 690, 88, 56, (236, 236, 226), OUT, 4)
            g = cairo.RadialGradient(lx, 720, 20, lx, 720, 620)
            g.add_color_stop_rgba(0, 1, 0.96, 0.8, 0.55); g.add_color_stop_rgba(1, 1, 0.96, 0.8, 0.0)
            ctx.set_source(g); ctx.new_sub_path(); ctx.arc(lx, 720, 620, 0, 6.3); ctx.fill()


def bg_bai_rac(ctx, t, o):
    """Khu bãi rác ven đường ở vùng núi lúc chạng vạng: đống rác, khói, hàng rào tre, biển trống, núi tối phía sau.
    opts tod dusk|dem|chieu; car (ô tô 7 chỗ), cx; moto."""
    tod = o.get('tod', 'dusk'); sky = SKY_DEO[tod]; dim = {'dem': 0.42, 'dusk': 0.7}.get(tod, 1.0)
    vgrad(ctx, -400, -400, 1880, 1250, tuple(v * 0.6 for v in sky), sky)
    if tod != 'dem':
        circ(ctx, 800, 560, 50, (216, 126, 104), None)
    else:
        circ(ctx, 820, 420, 36, (226, 226, 210), None)
    _lop_nui(ctx, sky, dim, tod)
    for k in range(13):
        tree(ctx, -320 + k * 140, 900, 0.75, tuple(c * dim for c in (44, 66, 50)))
    vgrad(ctx, -400, 900, 1880, 1200, tuple(c * dim for c in (122, 100, 74)), tuple(c * dim for c in (56, 46, 36)))
    rnd = random.Random(77)
    for (cx0, w, h) in ((120, 330, 190), (520, 260, 130), (930, 360, 220)):  # đống rác
        ctx.move_to(cx0 - w / 2 - 40, 1010)
        ctx.curve_to(cx0 - w / 3, 1010 - h * 1.1, cx0 + w / 4, 1010 - h * 1.2, cx0 + w / 2 + 40, 1010); ctx.close_path()
        fs(ctx, tuple(c * dim for c in (92, 82, 70)), OUT, 4)
        for _ in range(34):
            x = cx0 + rnd.uniform(-w / 2, w / 2); k = 1 - abs(x - cx0) / (w / 2 + 40)
            y = 1004 - rnd.uniform(0, h * 0.75) * k
            col = rnd.choice([(170, 60, 56), (70, 110, 150), (210, 206, 190), (60, 120, 90), (150, 140, 120), (40, 42, 46)])
            ctx.save(); ctx.translate(x, y); ctx.rotate(rnd.uniform(-0.8, 0.8))
            rr(ctx, -20, -13, rnd.uniform(24, 46), rnd.uniform(16, 28), 6); fs(ctx, tuple(c * dim for c in col), OUT, 2); ctx.restore()
    for k in range(5):  # khói âm ỉ
        y = 820 - k * 80; ctx.new_sub_path(); ctx.arc(930 + 26 * math.sin(t * 0.8 + k), y, 30 + k * 13, 0, 6.3); setc(ctx, (170, 170, 170), 0.15 - k * 0.02); ctx.fill()
    for q in range(-3, 14):  # hàng rào tre
        line(ctx, q * 92, 1000, q * 92 + 6, 900, tuple(c * dim for c in (130, 112, 70)), 8)
    line(ctx, -400, 936, 1480, 930, tuple(c * dim for c in (130, 112, 70)), 6)
    # đường đất
    poly(ctx, [(-400, 1060), (1480, 1030), (1480, 2400), (-400, 2400)], tuple(c * dim for c in (136, 108, 78)), None)
    for k in (1150, 1210):
        line(ctx, -400, k + 20, 1480, k - 10, tuple(c * dim for c in (100, 78, 56)), 12, 0.7)
    if o.get('car'):
        cx = o.get('cx', 760)
        if o.get('from') is not None:
            cx = o['from'] + (cx - o['from']) * ease(o.get('_lt', t) / 2.6)
        if o.get('to') is not None:
            cx = cx + (o['to'] - cx) * ease(o.get('_lt', t) / 3.4)
        suv(ctx, cx, 1150, 0.92, tuple(c * (0.7 if tod == 'dem' else 0.9) for c in (176, 180, 182)), o.get('cface', -1))
    if o.get('moto'):
        motorbike(ctx, o.get('mx', 180), 1120, 0.9, (60, 60, 66))


def bg_ngan_hang(ctx, t, o):
    """Phòng giao dịch ngân hàng cấp huyện: quầy kính dài, màn hình, biển hiệu trống chữ, ghế chờ, chậu cây, người chờ."""
    wall_floor(ctx, (126, 134, 128), (92, 92, 88))
    box(ctx, 120, 190, 840, 110, (36, 96, 70), OUT, 5)
    for q in range(9):
        rr(ctx, 190 + q * 80, 228, 56, 34, 6); fs(ctx, (226, 226, 206), None)
    window(ctx, 40, 400, 170, 260, night=False)
    plant(ctx, 60, 1010, 1.0)
    for q in range(3):  # đồng hồ + bảng lãi suất trống
        box(ctx, 290 + q * 230, 360, 180, 120, (34, 40, 46), OUT, 4)
        for r in range(3):
            line(ctx, 306 + q * 230, 390 + r * 30, 306 + q * 230 + 70 + 40 * ((q + r) % 2), 390 + r * 30, (200, 170, 80), 6)
    for q in range(3):
        rr(ctx, 250 + q * 260, 560, 240, 240, 8); fs(ctx, (190, 210, 216), OUT, 4, a=0.35)
        box(ctx, 320 + q * 260, 690, 100, 70, (30, 34, 40), OUT, 3)
        line(ctx, 270 + q * 260, 580, 330 + q * 260, 680, (255, 255, 255), 5, 0.3)
    box(ctx, 220, 800, 900, 50, (150, 112, 74))
    box(ctx, 230, 850, 880, 170, (108, 78, 54))
    for q in range(6):
        box(ctx, 260 + q * 145, 876, 116, 116, (122, 90, 62), OUT, 3)
    for q in range(2):
        rr(ctx, 520 + q * 190, 776, 110, 26, 4); fs(ctx, (236, 232, 214), OUT, 3)  # hồ sơ trên quầy


def bg_toa_luu_dong(ctx, t, o):
    """Phiên tòa lưu động ở sân vận động huyện: sân khấu phông đỏ, quốc huy cách điệu, bàn xét xử, núi phía sau, đông người dự (nhìn lưng)."""
    sky = SKY_DEO['ngay']
    vgrad(ctx, -400, -400, 1880, 1200, tuple(v * 0.62 for v in sky), sky)
    _lop_nui(ctx, sky, 0.95, 'ngay')
    for px in (40, 1040):
        line(ctx, px, 900, px, 240, (90, 92, 96), 12); box(ctx, px - 50, 190, 100, 60, (210, 212, 206), OUT, 4)
    box(ctx, 140, 380, 800, 420, (128, 34, 34), OUT, 6)
    for q in range(9):
        line(ctx, 190 + q * 88, 384, 186 + q * 88, 796, (98, 24, 26), 8, 0.7)
    circ(ctx, 540, 500, 70, (200, 160, 60)); circ(ctx, 540, 500, 50, (170, 40, 36))
    poly(ctx, [(540, 466), (550, 490), (576, 491), (556, 506), (563, 531), (540, 517), (517, 531), (524, 506), (504, 491), (530, 490)], (230, 200, 80), None)
    poly(ctx, [(110, 350), (970, 350), (940, 384), (140, 384)], (150, 152, 150), OUT, 5)
    box(ctx, 230, 720, 620, 90, (100, 64, 44)); box(ctx, 100, 800, 880, 70, (120, 112, 100))
    vgrad(ctx, -400, 870, 1880, 1200, (112, 124, 78), (56, 64, 44))
    box(ctx, 440, 1000, 200, 120, (96, 64, 46)); box(ctx, 424, 984, 232, 26, (110, 74, 52))
    for row in range(2):  # người dự phiên tòa, nhìn từ sau lưng
        for q in range(13):
            hx = -20 + q * 92 + (row % 2) * 44; hy = 1226 + row * 70 + 3 * math.sin(t * 1.6 + q)
            rr(ctx, hx - 40, hy + 22, 80, 120, 28); fs(ctx, [(70, 78, 92), (96, 70, 74), (64, 84, 70), (104, 98, 84)][(q + row) % 4], OUT, 3)
            circ(ctx, hx, hy, 29, (38, 34, 32), OUT, 3)


def ins_gang_tay(ctx, t, o):
    """Đôi găng tay đen trong túi niêm phong vật chứng (không chi tiết máu), dấu vân tay/ADN hiện dần khi reveal."""
    ins_backdrop(ctx, 'desk')
    ctx.save(); ctx.translate(540, 780); ctx.rotate(-0.04)
    rr(ctx, -340, -350, 680, 700, 24); fs(ctx, (206, 212, 216), OUT, 5, a=0.5)
    box(ctx, -340, -350, 680, 60, (170, 40, 36), OUT, 4)
    for side in (-1, 1):
        ctx.save(); ctx.translate(side * 140, 40); ctx.rotate(side * 0.16); ctx.scale(side, 1)
        col = (44, 46, 52)
        for (fx, fh, r) in ((-62, 150, -0.1), (-20, 176, -0.03), (22, 168, 0.04), (62, 136, 0.12)):
            ctx.save(); ctx.translate(fx, -40); ctx.rotate(r); rr(ctx, -20, -fh, 40, fh + 40, 20); fs(ctx, col, (12, 12, 14), 4); ctx.restore()
        ctx.save(); ctx.translate(-84, 40); ctx.rotate(-0.8); rr(ctx, -20, -110, 40, 130, 20); fs(ctx, col, (12, 12, 14), 4); ctx.restore()
        rr(ctx, -86, -60, 172, 200, 30); fs(ctx, col, (12, 12, 14), 4)
        box(ctx, -80, 130, 160, 60, (64, 66, 72), (12, 12, 14), 4)
        for q in range(6):
            line(ctx, -66 + q * 26, 138, -66 + q * 26, 184, (34, 36, 40), 4)
        for q in range(4):
            line(ctx, -60, -30 + q * 36, 56, -36 + q * 36, (62, 64, 70), 3, 0.7)
        ctx.restore()
    if o.get('reveal'):
        k = ease(t / 1.8)
        _print(ctx, 150, 60, 0.9, (236, 196, 90), 6, 0.2 + 0.8 * k, seed=4)
    ctx.restore()
    k = 0.5 + 0.5 * math.sin(t * 2)
    setc(ctx, (255, 240, 200), 0.06 + 0.05 * k); ctx.new_sub_path(); ctx.arc(540, 780, 380, 0, 6.3); ctx.fill()


def ins_vi_nhan(ctx, t, o):
    """Chiếc ví da mở, vài tờ tiền và chiếc nhẫn vàng mặt đá – tài sản còn nguyên."""
    ins_backdrop(ctx, 'desk')
    ctx.save(); ctx.translate(520, 760); ctx.rotate(-0.07)
    for q in range(4):
        ctx.save(); ctx.translate(-20 + q * 26, -190 - q * 10); ctx.rotate(-0.05 + q * 0.04)
        box(ctx, -210, -60, 420, 190, [(120, 160, 190), (190, 140, 150), (120, 160, 190), (110, 160, 130)][q], OUT, 4)
        circ(ctx, 0, 30, 46, (230, 226, 214), OUT, 3); box(ctx, -190, -44, 90, 22, (230, 226, 214), None); ctx.restore()
    rr(ctx, -310, -130, 620, 340, 26); fs(ctx, (98, 62, 40), OUT, 6)
    rr(ctx, -290, -108, 280, 296, 18); fs(ctx, (120, 78, 50), OUT, 4)
    rr(ctx, 10, -108, 280, 296, 18); fs(ctx, (120, 78, 50), OUT, 4)
    line(ctx, 0, -126, 0, 206, (60, 38, 26), 8)
    for q in range(3):
        box(ctx, 36, -70 + q * 66, 226, 50, [(200, 204, 210), (206, 186, 120), (150, 180, 160)][q], OUT, 3)
    ctx.restore()
    ctx.save(); ctx.translate(760, 1000)
    ctx.save(); ctx.scale(1, 0.62); ctx.new_sub_path(); ctx.arc(0, 0, 78, 0, 6.3); ctx.restore(); setc(ctx, OUT); ctx.set_line_width(34); ctx.stroke()
    ctx.save(); ctx.scale(1, 0.62); ctx.new_sub_path(); ctx.arc(0, 0, 78, 0, 6.3); ctx.restore(); setc(ctx, (226, 182, 70)); ctx.set_line_width(24); ctx.stroke()
    poly(ctx, [(-34, -54), (0, -92), (34, -54), (0, -24)], (170, 60, 70), OUT, 4)
    k = abs(math.sin(t * 2.2)); line(ctx, 10, -80, 34 + 16 * k, -112 - 14 * k, (255, 250, 230), 5, 0.4 + 0.6 * k)
    ctx.restore()


def ins_so_do_vuc(ctx, t, o):
    """Sơ đồ mặt cắt đèo – vực trên giấy kẻ ô: đường, dốc, quỹ đạo xe (nét đứt chạy dần), vị trí xe và vị trí người (dấu X).
    popts mode 'tai_nan' | 'bi_day' | 'khoang_cach'."""
    ins_backdrop(ctx, 'desk')
    m = o.get('mode', 'khoang_cach')
    ctx.save(); ctx.translate(540, 770)
    box(ctx, -430, -400, 860, 800, (222, 222, 208), OUT, 6)
    for q in range(1, 18):
        line(ctx, -430 + q * 48, -398, -430 + q * 48, 398, (190, 198, 198), 2, 0.7)
    for q in range(1, 17):
        line(ctx, -428, -400 + q * 48, 428, -400 + q * 48, (190, 198, 198), 2, 0.7)
    prof = [(-430, -190), (-170, -190), (-120, -90), (-40, 60), (40, 190), (140, 250), (430, 262)]
    poly(ctx, prof + [(430, 398), (-430, 398)], (170, 160, 130), OUT, 6)
    box(ctx, -430, -204, 250, 16, (70, 70, 74), None)
    for q in range(3):
        box(ctx, -206 - q * 80, -240, 12, 38, (200, 60, 50), OUT, 2)
    path = [(-170, -210), (-110, -120), (-30, 30), (50, 160), (150, 220)] if m != 'tai_nan' else [(-170, -230), (-60, -200), (40, -80), (110, 90), (170, 210)]
    k = ease(t / 2.0); L = []
    for i in range(len(path) - 1):
        for s in range(8):
            a = s / 8.0; L.append((path[i][0] + (path[i + 1][0] - path[i][0]) * a, path[i][1] + (path[i + 1][1] - path[i][1]) * a))
    for i in range(int(len(L) * k) - 1):
        if i % 2 == 0:
            line(ctx, L[i][0], L[i][1], L[i + 1][0], L[i + 1][1], (170, 40, 36), 10)
    suv(ctx, -320, -196, 0.26, (176, 180, 182), 1, plate=False)
    if k > 0.95:
        ctx.save(); ctx.translate(190, 240); ctx.rotate(0.25); suv(ctx, 0, 0, 0.3, (176, 180, 182), 1, plate=False); ctx.restore()
        if m == 'khoang_cach':
            for s in (1, -1):
                line(ctx, 370 - 20, 236 - 20 * s, 370 + 20, 236 + 20 * s, (170, 40, 36), 10)
            line(ctx, 236, 306, 366, 306, (40, 60, 120), 7); line(ctx, 236, 292, 236, 320, (40, 60, 120), 7); line(ctx, 366, 292, 366, 320, (40, 60, 120), 7)
    ctx.restore()


BGS.update({'deo': bg_deo, 'vuc': bg_vuc, 'bai_rac': bg_bai_rac, 'ngan_hang': bg_ngan_hang, 'toa_luu_dong': bg_toa_luu_dong})
LIGHT_BG.update({'deo': (220, 460, 'sun'), 'vuc': (540, 300, 'sun'), 'bai_rac': (800, 560, 'sun'), 'ngan_hang': (540, 120, 'lamp'),
                 'toa_luu_dong': (300, 200, 'sun')})
INSERTS.update({'gang_tay': ins_gang_tay, 'vi_nhan': ins_vi_nhan, 'so_do_vuc': ins_so_do_vuc})


# ================================================================== 18/12: vụ "Sợi dây ngoài ban công" (nhà phố ba tầng ở Tân An)
def _day_thung(ctx, x0, y0, x1, y1, n=6, col=(92, 124, 84), lw=7, sway=0.0, r=11):
    """Sợi dây dù gập đôi, n nút thắt cách đều, từ (x0,y0) xuống (x1,y1)."""
    for off in (-5, 5):
        ctx.move_to(x0 + off, y0)
        ctx.curve_to(x0 + off + sway, y0 + (y1 - y0) * 0.35, x1 + off + sway, y0 + (y1 - y0) * 0.7, x1 + off, y1)
        setc(ctx, OUT); ctx.set_line_width(lw + 4); ctx.stroke_preserve(); setc(ctx, col); ctx.set_line_width(lw); ctx.stroke()
    for q in range(n):
        k = (q + 0.7) / n
        a = 1 - k
        sx = a ** 3 * x0 + 3 * a * a * k * (x0 + sway) + 3 * a * k * k * (x1 + sway) + k ** 3 * x1
        sy = a ** 3 * y0 + 3 * a * a * k * (y0 + (y1 - y0) * 0.35) + 3 * a * k * k * (y0 + (y1 - y0) * 0.7) + k ** 3 * y1
        rr(ctx, sx - r - 3, sy - r, 2 * r + 6, 2 * r, r * 0.8); fs(ctx, tuple(min(255, v + 26) for v in col), OUT, 4)
        line(ctx, sx - r, sy - r * 0.4, sx + r, sy + r * 0.4, tuple(v * 0.6 for v in col), 3)


def _tape(ctx, y, x0=-400, x1=1480):
    poly(ctx, [(x0, y), (x1, y + 24), (x1, y + 52), (x0, y + 28)], (214, 176, 50), OUT, 3)
    x = x0
    while x < x1:
        yy = y + (x - x0) / (x1 - x0) * 24
        poly(ctx, [(x, yy + 2), (x + 26, yy + 2), (x + 12, yy + 27), (x - 14, yy + 27)], (40, 38, 34), None); x += 62


def bg_nha_pho(ctx, t, o):
    """Mặt tiền nhà ba tầng liền vách nhà bên, lan can lầu một cùng độ cao. opts tod, rope, glow (ánh lửa sau cửa – không chi tiết), smoke, tape, lit."""
    tod = o.get('tod', 'dem'); lt = o.get('_lt', t)
    sky = {'dem': (22, 28, 44), 'sang': (150, 140, 140), 'ngay': (150, 170, 180), 'chieu': (178, 140, 110)}[tod]
    d = {'dem': 0.52, 'sang': 0.85, 'ngay': 1.0, 'chieu': 0.9}[tod]
    vgrad(ctx, -400, -400, 1880, 1400, tuple(v * 0.6 for v in sky), sky)
    c = lambda q: tuple(v * d for v in q)
    if tod == 'dem':
        circ(ctx, 150, 90, 34, (220, 220, 200), None)
        for q in range(12):
            circ(ctx, (q * 137) % 1080, (q * 71) % 200, 2.4, (220, 220, 210), None)
    tree(ctx, 60, WALL, 1.5, c((54, 88, 70)))
    for hx, wall, mine in ((760, (170, 150, 120), False), (250, (196, 190, 170), True)):
        w = 510
        box(ctx, hx, 150, w, WALL - 150, c(wall), OUT, 5)
        for ly in (150, 400, 660):
            box(ctx, hx - 14, ly - 14, w + 28, 26, c((220, 214, 196)), OUT, 4)
        # lầu 2
        for q in range(2):
            lit = o.get('lit') and mine
            box(ctx, hx + 60 + q * 230, 200, 160, 130, (236, 200, 120) if lit else c((70, 86, 100)), OUT, 4)
            line(ctx, hx + 140 + q * 230, 200, hx + 140 + q * 230, 330, OUT, 4)
        # cửa đi + cửa sổ lầu 1
        glow = o.get('glow') and mine
        g = 0.5 + 0.5 * math.sin(t * 9) * math.sin(t * 5.3)
        col = (255, 150 + 40 * g, 60) if glow else ((236, 200, 120) if o.get('lit') and mine else c((58, 66, 76)))
        box(ctx, hx + 60, 440, 150, 206, col, OUT, 4); line(ctx, hx + 135, 440, hx + 135, 646, OUT, 4)
        box(ctx, hx + 270, 450, 180, 130, col, OUT, 4); line(ctx, hx + 360, 450, hx + 360, 580, OUT, 4)
        if glow:
            rg = cairo.RadialGradient(hx + 200, 540, 20, hx + 200, 540, 420)
            rg.add_color_stop_rgba(0, 1, 0.6, 0.2, 0.42 + 0.14 * g); rg.add_color_stop_rgba(1, 1, 0.5, 0.2, 0)
            ctx.rectangle(hx - 260, 120, 1000, 900); ctx.set_source(rg); ctx.fill()
        if o.get('smoke') and mine:
            for q in range(9):
                k = ((t * 0.16 + q / 9.0) % 1.0)
                setc(ctx, (90, 90, 94), 0.30 * (1 - k)); ctx.new_sub_path()
                ctx.arc(hx + 170 + 60 * math.sin(q * 2 + t * 0.6) + k * 90, 450 - k * 420, 40 + 90 * k, 0, 6.3); ctx.fill()
        # ban công lầu 1 nhô ra
        box(ctx, hx - 4, 646, w + 8, 34, c((206, 200, 182)), OUT, 4)
        line(ctx, hx + 4, 566, hx + w - 4, 566, c((150, 152, 156)), 12)
        for q in range(16):
            line(ctx, hx + 10 + q * 32.5, 568, hx + 10 + q * 32.5, 646, c((120, 124, 130)), 6)
        if mine:
            plant(ctx, hx + 470, 646, 0.6)
        # tầng trệt
        box(ctx, hx + 50, 720, 250, WALL - 720, c((96, 104, 110)), OUT, 5)
        for q in range(8):
            line(ctx, hx + 60, 746 + q * 27, hx + 290, 746 + q * 27, c((60, 64, 70)), 4)
        box(ctx, hx + 350, 740, 110, WALL - 740, c((112, 76, 52)), OUT, 5)
        circ(ctx, hx + 440, 860, 7, c((220, 190, 100)), OUT, 2)
        circ(ctx, hx + 325, 712, 9, (255, 226, 160) if tod == 'dem' else (200, 200, 190), OUT, 2)
    vgrad(ctx, -400, WALL, 1880, 960, c((104, 104, 104)), (20, 22, 24))
    box(ctx, -400, WALL, 1880, 34, c((150, 148, 140)), OUT, 3)
    if o.get('rope', True):
        rx = o.get('rx', 470); drop = ease(lt / 1.4) if o.get('drop') else 1.0
        rr(ctx, rx - 16, 556, 32, 24, 8); fs(ctx, (92, 124, 84), OUT, 4)
        _day_thung(ctx, rx, 572, rx + 6, 572 + (WALL + 6 - 572) * drop, 6, sway=10 * math.sin(t * 1.3))
        if o.get('mark'):
            k = 0.5 + 0.5 * math.sin(t * 3)
            setc(ctx, (246, 196, 64), 0.5 + 0.4 * k); ctx.set_line_width(7)
            ctx.save(); ctx.translate(rx, 765); ctx.scale(0.36, 1); ctx.new_sub_path(); ctx.arc(0, 0, 235, 0, 6.3); ctx.restore(); ctx.stroke()
    if o.get('tape'):
        _tape(ctx, 985)


def bg_ban_cong(ctx, t, o):
    """Đứng trên ban công lầu một nhìn ra phố. opts tod, rope: 'tied' (thả xuống) | 'coil' (cuộn để sẵn) | None, tape."""
    tod = o.get('tod', 'dem'); d = {'dem': 0.5, 'ngay': 1.0, 'sang': 0.85, 'chieu': 0.9}[tod]
    sky = {'dem': (22, 28, 44), 'sang': (150, 140, 140), 'ngay': (150, 170, 180), 'chieu': (178, 140, 110)}[tod]
    vgrad(ctx, -400, -400, 1880, 1300, tuple(v * 0.6 for v in sky), sky)
    c = lambda q: tuple(v * d for v in q)
    rnd = random.Random(21); x = -120
    while x < 1300:  # dãy nhà bên kia đường
        w = rnd.choice([190, 220, 250]); h = rnd.choice([330, 410, 480])
        box(ctx, x, 760 - h, w, h + 60, c(rnd.choice([(150, 140, 120), (130, 138, 146), (160, 130, 110)])), OUT, 4)
        for fy in range(int(800 - h), 720, 110):
            for q in range(2):
                box(ctx, x + 26 + q * (w / 2 - 6), fy, w / 2 - 46, 62, (230, 196, 120) if (tod == 'dem' and rnd.random() < 0.28) else c((70, 84, 98)), OUT, 3)
        x += w
    lamp_post(ctx, 880, 330, 820, -1)
    # tường nhà + cửa phòng bên trái
    box(ctx, -400, -400, 640, 1360, c((196, 190, 170)), OUT, 5)
    box(ctx, 10, 250, 190, 710, c((112, 76, 52)), OUT, 6)
    box(ctx, 30, 270, 150, 690, (226, 180, 100) if o.get('lit') else (26, 28, 34), OUT, 4)
    box(ctx, 240, -400, 1300, 560, c((176, 170, 152)), OUT, 5)  # trần ban công trên
    circ(ctx, 600, 180, 22, (255, 230, 160) if tod == 'dem' else (210, 208, 196), OUT, 3)
    vgrad(ctx, -400, 940, 1880, 980, c((150, 130, 110)), (26, 24, 22))
    for q in range(-6, 12):
        line(ctx, 540 + q * 110, 940, 540 + q * 230, 1500, c((100, 86, 74)), 3, 0.8)
    for yy in (990, 1070, 1180, 1320):
        line(ctx, -400, yy, 1480, yy, c((100, 86, 74)), 3, 0.8)
    # lan can sắt
    line(ctx, 240, 690, 1480, 690, c((176, 178, 182)), 18); line(ctx, 240, 920, 1480, 920, c((150, 152, 156)), 12)
    for q in range(22):
        line(ctx, 262 + q * 46, 696, 262 + q * 46, 920, c((136, 140, 146)), 9)
    plant(ctx, 1010, 990, 1.0)
    r = o.get('rope')
    if r:
        rr(ctx, 596, 668, 66, 46, 14); fs(ctx, (112, 146, 100), OUT, 5)
        line(ctx, 604, 684, 654, 700, (70, 96, 64), 5)
        if r == 'tied':
            _day_thung(ctx, 628, 712, 640, 936, 3, sway=6 * math.sin(t), r=13)
        else:
            _day_thung(ctx, 628, 712, 560, 1010, 1, r=13)
            for q in range(4):
                ctx.save(); ctx.translate(540, 1016 - q * 12); ctx.scale(1, 0.34); ctx.new_sub_path(); ctx.arc(0, 0, 78 - q * 6, 0, 6.3); ctx.restore()
                setc(ctx, OUT); ctx.set_line_width(17); ctx.stroke_preserve(); setc(ctx, (112, 146, 100)); ctx.set_line_width(11); ctx.stroke()
    if o.get('tape'):
        _tape(ctx, 820, 240)


def bg_phong_lau(ctx, t, o):
    """Phòng ngủ phía trước lầu một. opts burnt (tường ám khói, nệm cháy – trống), net (mùng thực nghiệm), tape, marks, night, glow."""
    night = o.get('night', True); b = o.get('burnt')
    wall_floor(ctx, (116, 116, 108) if night else (170, 166, 150), (96, 80, 66))
    box(ctx, 40, 260, 210, 700, (112, 76, 52), OUT, 6); box(ctx, 62, 282, 166, 678, (24, 30, 44) if night else (150, 170, 180), OUT, 4)
    line(ctx, 62, 700, 228, 700, (150, 152, 156), 9)
    for q in range(5):
        line(ctx, 76 + q * 34, 704, 76 + q * 34, 950, (130, 134, 140), 6)
    window(ctx, 330, 300, 230, 260, night=night, blinds=False)
    box(ctx, 820, 330, 230, 630, (104, 74, 54), OUT, 5); line(ctx, 935, 340, 935, 950, OUT, 4)  # tủ quần áo
    circ(ctx, 918, 660, 8, (210, 180, 90), OUT, 2); circ(ctx, 952, 660, 8, (210, 180, 90), OUT, 2)
    # giường trống
    box(ctx, 330, 720, 40, 270, (92, 64, 46)); box(ctx, 760, 760, 34, 230, (92, 64, 46))
    box(ctx, 350, 880, 430, 60, (100, 70, 50))
    rr(ctx, 360, 824, 410, 66, 16); fs(ctx, (54, 50, 48) if b else (200, 204, 206), OUT, 5)
    if b:
        rnd = random.Random(3)
        for q in range(16):
            setc(ctx, (22, 20, 20), 0.75); ctx.new_sub_path(); ctx.arc(380 + q * 25, 836 + rnd.uniform(-6, 30), rnd.uniform(12, 26), 0, 6.3); ctx.fill()
        rg = cairo.RadialGradient(560, 520, 60, 560, 420, 620)
        rg.add_color_stop_rgba(0, 0.04, 0.04, 0.04, 0.78); rg.add_color_stop_rgba(1, 0.04, 0.04, 0.04, 0.0)
        ctx.rectangle(-100, -400, 1300, 1220); ctx.set_source(rg); ctx.fill()
    else:
        rr(ctx, 376, 796, 110, 40, 16); fs(ctx, (226, 228, 226), OUT, 4)
        rr(ctx, 520, 818, 250, 62, 18); fs(ctx, (120, 140, 160), OUT, 4)
    if o.get('net'):
        for q in range(12):
            line(ctx, 356 + q * 38, 540, 340 + q * 41, 960, (230, 234, 236), 3, 0.45)
        for q in range(9):
            line(ctx, 350 - q, 560 + q * 48, 784 + q, 560 + q * 48, (230, 234, 236), 3, 0.35)
        line(ctx, 350, 540, 784, 540, (230, 234, 236), 8)
    if o.get('marks'):
        for q, mx in enumerate((300, 600, 800)):
            poly(ctx, [(mx - 24, 1040), (mx, 984), (mx + 24, 1040)], (236, 190, 60), OUT, 4)
    if o.get('tape'):
        _tape(ctx, 1000)


def bg_hanh_lang(ctx, t, o):
    """Lối đi giữa hai phòng lầu một, cầu thang ở giữa. opts night, measure (thước đo chạy dần), lit."""
    night = o.get('night', True)
    wall_floor(ctx, (112, 112, 106) if night else (172, 168, 152), (92, 78, 66))
    for dx, lit in ((20, False), (850, o.get('lit', True))):
        box(ctx, dx, 320, 210, 640, (112, 76, 52), OUT, 6)
        box(ctx, dx + 22, 342, 166, 618, (226, 184, 110) if lit else (28, 30, 36), OUT, 4)
    for q in range(7):  # cầu thang lên
        box(ctx, 360 + q * 52, 900 - q * 58, 60, 60 + q * 58, (134 - q * 7, 112 - q * 6, 92 - q * 5), OUT, 4)
    line(ctx, 366, 770, 730, 360, (150, 100, 66), 16)
    for q in range(7):
        line(ctx, 388 + q * 52, 898 - q * 58, 388 + q * 52, 742 - q * 58, (150, 152, 156), 7)
    box(ctx, 300, 360, 130, 160, (80, 64, 50), OUT, 4); box(ctx, 314, 374, 102, 132, (150, 156, 150), OUT, 3)
    circ(ctx, 540, 120, 24, (255, 230, 160), OUT, 3)
    if o.get('measure'):
        k = ease(o.get('_lt', t) / 2.0)
        line(ctx, 900, 1046, 900 - 750 * k, 1046, (236, 190, 60), 20)
        for q in range(int(26 * k)):
            line(ctx, 900 - q * 29, 1038, 900 - q * 29, 1054, OUT, 3)
        for mx in (900, 150):
            line(ctx, mx, 1012, mx, 1080, (200, 50, 44), 8)


def bg_benh_vien(ctx, t, o):
    """Hành lang bệnh viện: cửa phòng bệnh khép, ghế chờ, biển trống chữ, cột truyền dịch."""
    wall_floor(ctx, (150, 166, 166), (104, 112, 112))
    box(ctx, -400, 640, 1880, 320, (116, 146, 144), None); line(ctx, -400, 640, 1480, 640, (84, 110, 108), 10)
    for q in range(2):
        x = 90 + q * 620
        box(ctx, x, 320, 270, 640, (196, 204, 202), OUT, 6); line(ctx, x + 135, 326, x + 135, 956, OUT, 5)
        for s in (0, 1):
            box(ctx, x + 34 + s * 132, 400, 70, 160, (110, 136, 146), OUT, 4)
        box(ctx, x + 20, 230, 230, 60, (44, 96, 120), OUT, 4)
        for s in range(4):
            rr(ctx, x + 44 + s * 48, 252, 36, 16, 5); fs(ctx, (220, 230, 230), None)
    for q in range(3):
        rr(ctx, 400 + q * 92, 790, 82, 20, 6); fs(ctx, (60, 110, 140), OUT, 4); rr(ctx, 404 + q * 92, 690, 74, 90, 10); fs(ctx, (70, 124, 154), OUT, 4)
        line(ctx, 414 + q * 92, 812, 414 + q * 92, 940, (70, 74, 78), 8); line(ctx, 468 + q * 92, 812, 468 + q * 92, 940, (70, 74, 78), 8)
    for q in range(3):
        box(ctx, 180 + q * 300, 60, 160, 26, (240, 246, 240), OUT, 3)
    line(ctx, 1010, 560, 1010, 950, (170, 174, 178), 9); rr(ctx, 984, 566, 46, 80, 12); fs(ctx, (214, 228, 232), OUT, 4)


def bg_tap_hoa(ctx, t, o):
    """Tiệm tạp hóa ven quốc lộ: kệ hàng, cuộn dây dù treo, bàn tủ kính, bạt che."""
    wall_floor(ctx, (150, 136, 108), (96, 88, 78))
    poly(ctx, [(-100, 130), (1180, 130), (1220, 250), (-140, 250)], (60, 110, 130), OUT, 5)
    for q in range(8):
        poly(ctx, [(-100 + q * 160, 130), (-20 + q * 160, 130), (-30 + q * 164, 250), (-114 + q * 164, 250)], (214, 208, 190), OUT, 3)
    cols = [(170, 60, 50), (70, 120, 90), (200, 160, 60), (70, 90, 140), (190, 190, 180)]
    for r in range(4):
        box(ctx, 60, 390 + r * 130, 560, 16, (100, 72, 50), OUT, 3)
        for q in range(9):
            h = 60 + (q * 31 + r * 17) % 40
            rr(ctx, 76 + q * 60, 390 + r * 130 - h, 46, h, 8); fs(ctx, cols[(q + r * 2) % 5], OUT, 3)
    for q in range(4):  # cuộn dây treo
        x = 700 + q * 92; sw = 4 * math.sin(t * 1.2 + q)
        line(ctx, x, 250, x + sw, 360, OUT, 4)
        for k in range(3):
            ctx.save(); ctx.translate(x + sw, 430 + k * 5); ctx.scale(0.56, 1); ctx.new_sub_path(); ctx.arc(0, 0, 66 - k * 9, 0, 6.3); ctx.restore()
            setc(ctx, OUT); ctx.set_line_width(15); ctx.stroke_preserve(); setc(ctx, [(112, 146, 100), (60, 110, 160), (200, 120, 50), (190, 60, 60)][q]); ctx.set_line_width(9); ctx.stroke()
    box(ctx, 560, 790, 480, 170, (128, 92, 62)); box(ctx, 560, 770, 480, 28, (156, 116, 80))
    rr(ctx, 590, 640, 200, 130, 6); fs(ctx, (180, 204, 210), OUT, 4, a=0.5)
    for q in range(4):
        circ(ctx, 620 + q * 46, 738, 18, cols[q], OUT, 3)


def bg_song_bai(ctx, t, o):
    """Sòng bạc bên kia biên giới: bàn nỉ, đèn chùm, phỉnh, người chơi quay lưng, thảm đỏ."""
    wall_floor(ctx, (96, 50, 44), (110, 40, 38), tiles=False)
    for q in range(5):
        box(ctx, -20 + q * 240, 120, 34, 840, (160, 120, 60), OUT, 4)
    for q in range(4):
        box(ctx, 50 + q * 240, 260, 120, 240, (60, 30, 34), OUT, 4); circ(ctx, 110 + q * 240, 380, 30, (190, 150, 70), OUT, 3)
    for lx in (250, 800):
        line(ctx, lx, -400, lx, 90, OUT, 4)
        for q in range(7):
            circ(ctx, lx - 90 + q * 30, 120 + 26 * math.sin(q / 6 * math.pi), 11, (255, 226 + 10 * math.sin(t * 4 + q), 150), OUT, 2)
    people_bg(ctx, 6, 830, 9, 1.0, xs=[90, 250, 430, 640, 820, 980])
    ctx.save(); ctx.translate(540, 880); ctx.scale(1, 0.26); ctx.new_sub_path(); ctx.arc(0, 0, 470, 0, 6.3); ctx.restore(); fs(ctx, (90, 56, 36), OUT, 6)
    ctx.save(); ctx.translate(540, 866); ctx.scale(1, 0.26); ctx.new_sub_path(); ctx.arc(0, 0, 430, 0, 6.3); ctx.restore(); fs(ctx, (30, 100, 70), OUT, 5)
    for q in range(6):
        for k in range(2 + (q * 5) % 4):
            ctx.save(); ctx.translate(250 + q * 112, 874 - k * 11); ctx.scale(1, 0.45); ctx.new_sub_path(); ctx.arc(0, 0, 24, 0, 6.3); ctx.restore()
            fs(ctx, [(190, 50, 46), (230, 200, 90), (60, 90, 160)][q % 3], OUT, 3)
    for q in range(4):
        ctx.save(); ctx.translate(380 + q * 100, 820); ctx.rotate(-0.2 + q * 0.14); box(ctx, -18, -13, 36, 26, (238, 236, 226), OUT, 2); ctx.restore()


def ins_day_du(ctx, t, o):
    """Sợi dây dù xanh rêu. mode 'treo' (buộc vào thanh sắt, 6 nút), 'cuon' (cuộn 12 m), 'do' (gập đôi 6 nút + thước; popts measure), 'sosanh' (2 sợi đo cạnh nhau)."""
    m = o.get('mode', 'treo')
    if m == 'treo':
        ins_backdrop(ctx, 'dark')
        line(ctx, 130, 500, 950, 500, (150, 154, 160), 34)
        for q in range(8):
            line(ctx, 170 + q * 106, 500, 170 + q * 106, 720, (104, 108, 116), 14)
        sw = 14 * math.sin(t * 1.1)
        rr(ctx, 496, 468, 90, 64, 18); fs(ctx, (112, 146, 100), OUT, 6); line(ctx, 506, 488, 578, 512, (70, 96, 64), 7)
        _day_thung(ctx, 540, 530, 548 + sw, 1080, 6, lw=13, sway=sw, r=20)
    elif m == 'cuon':
        ins_backdrop(ctx, 'desk')
        for q in range(9):
            ctx.save(); ctx.translate(540, 780); ctx.rotate(0.05 * q); ctx.scale(1, 0.72); ctx.new_sub_path(); ctx.arc(0, 0, 270 - q * 17, 0, 6.3); ctx.restore()
            setc(ctx, OUT); ctx.set_line_width(19); ctx.stroke_preserve(); setc(ctx, (112 - q * 3, 146 - q * 4, 100)); ctx.set_line_width(12); ctx.stroke()
        rr(ctx, 490, 560, 100, 60, 12); fs(ctx, (226, 222, 206), OUT, 4)
    else:
        ins_backdrop(ctx, 'desk')
        rows = [(760, 0.952)] if m == 'gap' else [(760, 0.78)] if m == 'ngan' else [(760, 1.0)] if m == 'do' else [(640, 1.0), (900, 0.971)]
        k = ease(t / 1.4)
        for (yy, r) in rows:
            x0, x1 = 150, 150 + 780 * r
            for off in (-9, 9):
                line(ctx, x0, yy + off, x1, yy + off, OUT, 17); line(ctx, x0, yy + off, x1, yy + off, (112, 146, 100), 11)
            for q in range(0 if m == 'gap' else 6):
                x = x0 + (x1 - x0) * (q + 0.5) / 6.0
                rr(ctx, x - 26, yy - 24, 52, 48, 18); fs(ctx, (138, 172, 124), OUT, 5); line(ctx, x - 18, yy - 8, x + 18, yy + 10, (70, 96, 64), 6)
            box(ctx, x0, yy + 56, (x1 - x0) * k, 34, (232, 200, 90), OUT, 4)
            for q in range(int(26 * k)):
                line(ctx, x0 + q * 30, yy + 58, x0 + q * 30, yy + (76 if q % 5 else 86), OUT, 3)


def ins_dong_ho(ctx, t, o):
    """Đồng hồ bấm giờ thực nghiệm, kim chạy tới popts to (giây)."""
    ins_backdrop(ctx, 'desk')
    v = min(1.0, t / max(0.5, o.get('run', 3.0))) * o.get('to', 8.94)
    box(ctx, 512, 420, 56, 60, (170, 174, 178), OUT, 5); rr(ctx, 490, 390, 100, 40, 12); fs(ctx, (190, 60, 50), OUT, 5)
    circ(ctx, 540, 770, 310, (176, 180, 184), OUT, 8); circ(ctx, 540, 770, 270, (236, 234, 224), OUT, 5)
    for q in range(60):
        a = q * math.pi / 30; r0 = 222 if q % 5 == 0 else 244
        line(ctx, 540 + r0 * math.sin(a), 770 - r0 * math.cos(a), 540 + 260 * math.sin(a), 770 - 260 * math.cos(a), OUT, 8 if q % 5 == 0 else 3)
    a1 = v / 60 * 2 * math.pi
    ctx.move_to(540, 770); ctx.arc(540, 770, 216, -math.pi / 2, -math.pi / 2 + a1); ctx.close_path(); setc(ctx, (200, 50, 44), 0.35); ctx.fill()
    line(ctx, 540, 770, 540 + 226 * math.sin(a1), 770 - 226 * math.cos(a1), (190, 40, 36), 10); circ(ctx, 540, 770, 17, (40, 40, 44), OUT, 3)
    rr(ctx, 420, 850, 240, 84, 12); fs(ctx, (34, 40, 44), OUT, 5)


def ins_so_do_nha(ctx, t, o):
    """Mặt cắt căn nhà ba tầng trên giấy kẻ ô. mode 'leo' (mũi tên leo từ đất lên, gạch chéo), 'buoc' (chấm đỏ ở ban công), 'trong' (đường đi trong nhà từ phòng sau ra phòng trước)."""
    ins_backdrop(ctx, 'desk'); m = o.get('mode', 'leo'); k = ease(t / 1.6)
    ctx.save(); ctx.translate(540, 770)
    box(ctx, -430, -400, 860, 800, (222, 222, 208), OUT, 6)
    for q in range(1, 18):
        line(ctx, -430 + q * 48, -398, -430 + q * 48, 398, (190, 198, 198), 2, 0.7)
        if q < 17:
            line(ctx, -428, -400 + q * 48, 428, -400 + q * 48, (190, 198, 198), 2, 0.7)
    for q in range(3):
        box(ctx, -150, 60 - q * 200 + 40, 480, 200, [(206, 200, 180), (232, 220, 180), (206, 200, 180)][q], (40, 60, 120), 7)
    line(ctx, -430, 300, 430, 300, (40, 60, 120), 9)
    line(ctx, 90, -100, 90, 100, (40, 60, 120), 7)
    line(ctx, -250, 100, -150, 100, (40, 60, 120), 9); line(ctx, -246, 100, -246, 40, (40, 60, 120), 8)
    for bx in (-110, 150):  # giường hai phòng
        box(ctx, bx, 50, 120, 34, (150, 170, 190), (40, 60, 120), 5)
    _day_thung(ctx, -246, 46, -244, 298, 6, lw=5, r=9)
    red = (180, 40, 36)
    if m == 'leo':
        y = 290 - 230 * k
        line(ctx, -310, 290, -310, y, red, 11); poly(ctx, [(-334, y + 6), (-310, y - 34), (-286, y + 6)], red, None)
        if k > 0.95:
            line(ctx, -390, 80, -180, 270, red, 16); line(ctx, -180, 80, -390, 270, red, 16)
    elif m == 'buoc':
        r = 26 + 10 * math.sin(t * 4); setc(ctx, red); ctx.set_line_width(10); ctx.new_sub_path(); ctx.arc(-246, 44, r + 20, 0, 6.3); ctx.stroke(); circ(ctx, -246, 44, 12, red, None)
    elif m in ('tret', 'sau'):
        mx, my = (130, 232) if m == 'tret' else (210, 20)
        box(ctx, mx - 60, my + 14, 120, 30, (150, 170, 190), (40, 60, 120), 5)
        for q in range(3):
            circ(ctx, mx - 36 + q * 36, my + 4, 13, (170, 90, 130), (40, 60, 120), 4)
        setc(ctx, red); ctx.set_line_width(9); ctx.save(); ctx.translate(mx, my + 12); ctx.scale(1, 0.5); ctx.new_sub_path(); ctx.arc(0, 0, 104 + 6 * math.sin(t * 4), 0, 6.3); ctx.restore(); ctx.stroke()
    else:
        pts = [(210, 20), (90, -10), (-60, 10), (-220, 20)]
        n = int(30 * k)
        for q in range(n):
            a = q / 30 * 3; i = min(2, int(a)); f = a - i
            if q % 2 == 0:
                circ(ctx, pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f, 9, red, None)
        if k > 0.95:
            poly(ctx, [(-196, 0), (-236, 22), (-196, 44)], red, None)
    ctx.restore()


BGS.update({'nha_pho': bg_nha_pho, 'ban_cong': bg_ban_cong, 'phong_lau': bg_phong_lau, 'hanh_lang': bg_hanh_lang, 'benh_vien': bg_benh_vien,
            'tap_hoa': bg_tap_hoa, 'song_bai': bg_song_bai})
LIGHT_BG.update({'nha_pho': (575, 712, 'night'), 'ban_cong': (600, 200, 'night'), 'phong_lau': (560, 60, 'lamp'), 'hanh_lang': (540, 130, 'lamp'),
                 'benh_vien': (540, 70, 'lamp'), 'tap_hoa': (860, 200, 'sun'), 'song_bai': (540, 80, 'lamp')})
INSERTS.update({'day_du': ins_day_du, 'dong_ho': ins_dong_ho, 'so_do_nha': ins_so_do_nha})


# ---- 20/12/2026: vụ "Đôi dép ở đầu đường mòn" (Lộc Đức, Bảo Lâm, Lâm Đồng) – rẫy cà phê, chòi canh rẫy, hố nông, hai bao tải
SKY_RC = {'sang': (178, 164, 150), 'ngay': (160, 176, 182), 'chieu': (176, 136, 108), 'dusk': (120, 84, 86), 'dem': (22, 28, 42)}


def coffee_bush(ctx, x, y, s=1.0, seed=0, dim=1.0, berries=True):
    """Bụi cà phê: tán xanh đậm nhiều lớp, chùm quả đỏ/xanh dọc cành."""
    rnd = random.Random(seed)
    c = lambda q: tuple(v * dim for v in q)
    line(ctx, x, y, x, y - 60 * s, c((70, 52, 40)), 10 * s)
    for k in range(7):
        bx = x + rnd.uniform(-70, 70) * s; by = y - (60 + rnd.uniform(0, 150)) * s
        r = rnd.uniform(46, 70) * s
        circ(ctx, bx, by, r, c((44 + k * 3, 78 + k * 4, 50)), OUT, 3)
    if berries:
        for k in range(14):
            bx = x + rnd.uniform(-75, 75) * s; by = y - rnd.uniform(70, 200) * s
            col = (178, 44, 40) if rnd.random() < 0.6 else (120, 150, 60)
            circ(ctx, bx, by, 6 * s, c(col), None)


def choi_hut(ctx, x, y, s=1.0, dim=1.0, lit=False):
    """Chòi canh rẫy: cột gỗ, vách ván, mái tôn dốc, cửa mở tối."""
    c = lambda q: tuple(v * dim for v in q)
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    box(ctx, -190, -250, 380, 250, c((128, 92, 62)))
    for q in range(9):
        line(ctx, -190 + q * 47, -250, -190 + q * 47, 0, c((96, 66, 44)), 4)
    poly(ctx, [(-240, -240), (-150, -360), (210, -360), (250, -240)], c((120, 126, 132)))
    for q in range(10):
        line(ctx, -220 + q * 48, -244, -140 + q * 37, -356, c((90, 96, 104)), 3)
    box(ctx, -60, -190, 110, 190, (255, 210, 130) if lit else c((30, 26, 24)))
    box(ctx, 90, -190, 70, 60, c((40, 36, 34)), OUT, 3)
    for px in (-200, 200):
        line(ctx, px, -250, px, 10, c((80, 56, 40)), 14)
    ctx.restore()


def bg_ray_cafe(ctx, t, o):
    """Rẫy cà phê Bảo Lâm: đồi xa, hàng cà phê, lối mòn đất đỏ, chòi canh rẫy.
    opts tod sang|ngay|chieu|dusk|dem; choi, cx; tarp (bạt phơi cà phê); trail; dep (đôi dép ở đầu lối mòn), dx; hole (hố nông cạnh chòi);
    bike (xe máy dựng cạnh chòi), bx; sack (bao tải buộc sau xe – không chi tiết); tape."""
    tod = o.get('tod', 'sang'); sky = SKY_RC[tod]
    dim = {'sang': 0.92, 'ngay': 1.0, 'chieu': 0.88, 'dusk': 0.7, 'dem': 0.45}[tod]
    c = lambda q: tuple(v * dim for v in q)
    vgrad(ctx, -400, -400, 1880, 1300, tuple(v * 0.6 for v in sky), sky)
    if tod == 'dem':
        circ(ctx, 860, 180, 40, (226, 226, 210), None)
        for q in range(14):
            circ(ctx, (q * 151) % 1080, 40 + (q * 67) % 260, 2.4, (220, 220, 210), None)
    elif tod in ('sang', 'chieu', 'dusk'):
        circ(ctx, 160 if tod == 'sang' else 900, 520, 60, (248, 210, 150) if tod != 'dusk' else (230, 140, 100), None)
    for k, (yb, col) in enumerate(((610, (90, 104, 110)), (680, (70, 90, 80)))):
        ctx.move_to(-400, yb + 40)
        for x in range(-400, 1500, 50):
            ctx.line_to(x, yb + 34 * math.sin(x / (170.0 + k * 60) + k * 2))
        ctx.line_to(1480, 1000); ctx.line_to(-400, 1000); ctx.close_path(); setc(ctx, c(col)); ctx.fill()
    vgrad(ctx, -400, 760, 1880, 900, c((96, 88, 56)), c((60, 48, 34)))
    # đất đỏ giữa các hàng
    rnd = random.Random(11)
    for q in range(40):
        setc(ctx, c((140, 76, 50)), 0.35); ctx.new_sub_path()
        ctx.arc(rnd.uniform(-100, 1180), rnd.uniform(800, 1500), rnd.uniform(20, 60), 0, 6.3); ctx.fill()
    if o.get('trail'):
        poly(ctx, [(330, 1600), (760, 1600), (600, 1180), (560, 980), (548, 790), (534, 790), (500, 980), (430, 1180)], c((156, 84, 52)), None)
        for q in range(12):
            line(ctx, 470 + q * 12, 1000 + q * 40, 480 + q * 12, 1030 + q * 40, c((120, 64, 40)), 3, 0.6)
    # hàng cà phê xa → gần
    for row, (y, s) in enumerate(((800, 0.34), (860, 0.48), (940, 0.66))):
        for k in range(12):
            x = -60 + k * 105 + (row % 2) * 50
            if o.get('trail') and abs(x - 540) < 70 + row * 30:
                continue
            coffee_bush(ctx, x, y, s, seed=row * 20 + k, dim=dim * (0.8 + 0.1 * row), berries=row > 0)
    if o.get('choi'):
        choi_hut(ctx, o.get('cx', 760), 1000, 0.95, dim, lit=(tod in ('dem', 'dusk')))
    if o.get('tarp'):
        poly(ctx, [(120, 1060), (560, 1040), (600, 1140), (80, 1160)], c((60, 96, 150)), OUT, 4)
        for q in range(60):
            circ(ctx, rnd.uniform(130, 560), rnd.uniform(1060, 1140), 7, c((110, 66, 40)), None)
    if o.get('hole'):
        hx = o.get('hx', 360)
        ctx.save(); ctx.translate(hx, 1085); ctx.scale(1, 0.32)
        ctx.new_sub_path(); ctx.arc(0, 0, 150, 0, 6.3); ctx.restore(); fs(ctx, c((54, 32, 22)), OUT, 3)
        for q in range(9):
            circ(ctx, hx - 150 + q * 36, 1128 + (q % 3) * 8, 22, c((136, 74, 48)), OUT, 2)
        for q in range(6):
            ctx.save(); ctx.translate(hx - 120 + q * 50, 1060 + (q % 2) * 40); ctx.rotate(q); ctx.scale(1, 0.45)
            ctx.new_sub_path(); ctx.arc(0, 0, 20, 0, 6.3); ctx.restore(); fs(ctx, c((70, 110, 60)), OUT, 2)
    if o.get('bike'):
        bx = o.get('bx', 300)
        motorbike(ctx, bx, 1150, 0.7, c((60, 60, 70)), -1)
        if o.get('sack'):
            rr(ctx, bx + 40, 1012, 120, 70, 26); fs(ctx, c((92, 90, 84)), OUT, 3)
    if o.get('dep'):
        dx = o.get('dx', 560)
        for q, rot in ((0, -0.2), (1, 0.15)):
            ctx.save(); ctx.translate(dx - 24 + q * 50, 1092 + q * 6); ctx.rotate(rot); ctx.scale(0.45, 1)
            ctx.new_sub_path(); ctx.arc(0, 0, 32, 0, 6.3); ctx.restore(); fs(ctx, c((70, 130, 80)), OUT, 3)
        if tod != 'dem':
            setc(ctx, (240, 210, 90), 0.85); ctx.set_line_width(5)
            ctx.new_sub_path(); ctx.save(); ctx.translate(dx, 1098); ctx.scale(1, 0.5); ctx.arc(0, 0, 90, 0, 6.3); ctx.restore(); ctx.stroke()
    if o.get('tape'):
        _tape(ctx, 1060)
    if tod == 'dem':
        setc(ctx, (8, 12, 24), 0.25); ctx.rectangle(-400, -400, 1880, 2700); ctx.fill()


def bg_choi(ctx, t, o):
    """Bên trong chòi canh rẫy: vách ván, nền đất, tấm phản gỗ lớn, cửa sổ nhìn ra rẫy, bóng đèn treo.
    opts night; sacks (hai bao tải treo trên đầu phản); net (mùng giăng – trống); marks (cọc vật chứng); tape."""
    night = o.get('night', True)
    vgrad(ctx, -400, -400, 1880, 1400, (98, 72, 52) if not night else (58, 44, 34), (70, 52, 38) if not night else (40, 30, 24))
    for q in range(-8, 30):
        line(ctx, q * 46, -400, q * 46, WALL, (60, 42, 30), 4, 0.8)
    vgrad(ctx, -400, WALL, 1880, 1000, (110, 76, 54), (60, 42, 30))
    line(ctx, -400, 300, 1480, 300, (70, 50, 36), 22)  # xà ngang
    # cửa sổ
    box(ctx, 720, 400, 260, 220, (24, 30, 44) if night else (150, 176, 160), OUT, 6)
    if not night:
        for k in range(3):
            coffee_bush(ctx, 760 + k * 90, 620, 0.4, seed=k, dim=0.9)
    line(ctx, 850, 400, 850, 620, OUT, 5)
    # bóng đèn treo
    line(ctx, 540, 300, 540, 430, OUT, 3); circ(ctx, 540, 444, 18, (255, 226, 150) if night else (210, 210, 200), OUT, 3)
    # tấm phản
    box(ctx, 160, 880, 760, 46, (132, 92, 58), OUT, 5)
    for q in range(8):
        line(ctx, 160 + q * 95, 882, 160 + q * 95, 924, (100, 70, 44), 3)
    for lx in (190, 880):
        box(ctx, lx - 12, 926, 26, 110, (100, 70, 44), OUT, 3)
    rr(ctx, 200, 850, 220, 34, 12); fs(ctx, (120, 110, 100), OUT, 3)  # gối/chăn gấp
    if o.get('net'):
        for q in range(14):
            line(ctx, 190 + q * 52, 560, 176 + q * 54, 880, (230, 234, 236), 3, 0.35)
        line(ctx, 180, 560, 900, 560, (230, 234, 236), 7, 0.6)
    if o.get('sacks'):
        for q, sx in enumerate((250, 380)):
            sw = 6 * math.sin(t * 1.3 + q)
            line(ctx, sx, 300, sx + sw, 470, (150, 140, 110), 5)
            rr(ctx, sx - 60 + sw, 470, 120, 190, 40); fs(ctx, (150, 140, 112), OUT, 4)
            for k in range(4):
                line(ctx, sx - 50 + sw, 500 + k * 40, sx + 50 + sw, 506 + k * 40, (120, 110, 86), 3)
    if o.get('marks'):
        for mx in (300, 560, 760):
            poly(ctx, [(mx - 24, 1060), (mx, 1004), (mx + 24, 1060)], (236, 190, 60), OUT, 4)
    if o.get('tape'):
        _tape(ctx, 1010)


def ins_hai_bao(ctx, t, o):
    """Hai bao tải treo trên xà – cận, không chi tiết bên trong."""
    ins_backdrop(ctx, 'dark')
    ctx.save(); ctx.translate(540, 760)
    box(ctx, -460, -400, 920, 50, (90, 64, 44), OUT, 5)
    for q, sx in enumerate((-150, 150)):
        sw = 8 * math.sin(t * 1.2 + q)
        line(ctx, sx, -350, sx + sw, -220, (170, 160, 130), 7)
        rr(ctx, sx - 130 + sw, -230, 260, 420, 80); fs(ctx, (164, 154, 124), OUT, 6)
        for k in range(8):
            line(ctx, sx - 110 + sw, -180 + k * 48, sx + 110 + sw, -172 + k * 48, (130, 120, 94), 4)
        poly(ctx, [(sx - 30 + sw, -230), (sx + sw, -262), (sx + 30 + sw, -230)], (140, 130, 104), OUT, 3)
    box(ctx, -420, 260, 840, 60, (132, 92, 58), OUT, 5)  # mép tấm phản
    ctx.restore()


def ins_ho_nong(ctx, t, o):
    """Hố đất nông có dấu đào bới, lá cà phê phủ, một chiếc dép nữ bên cạnh."""
    vgrad(ctx, -400, -400, 1880, 2700, (120, 70, 46), (60, 34, 22))
    rnd = random.Random(5)
    for q in range(80):
        setc(ctx, (90, 50, 32), 0.5); ctx.new_sub_path(); ctx.arc(rnd.uniform(-100, 1180), rnd.uniform(300, 1300), rnd.uniform(4, 14), 0, 6.3); ctx.fill()
    ctx.save(); ctx.translate(540, 780); ctx.scale(1, 0.5)
    ctx.new_sub_path()
    for k in range(25):
        a = k / 24 * 2 * math.pi; r = 300 + 26 * math.sin(k * 2.3)
        (ctx.move_to if k == 0 else ctx.line_to)(r * math.cos(a), r * math.sin(a))
    ctx.close_path(); ctx.restore(); fs(ctx, (50, 28, 18), OUT, 4)
    for q in range(16):
        a = q / 16 * 2 * math.pi
        circ(ctx, 540 + 330 * math.cos(a), 780 + 170 * math.sin(a), rnd.uniform(26, 40), (140, 82, 54), OUT, 3)
    for q in range(12):
        ctx.save(); ctx.translate(rnd.uniform(240, 840), rnd.uniform(620, 960)); ctx.rotate(rnd.uniform(0, 3)); ctx.scale(1, 0.42)
        ctx.new_sub_path(); ctx.arc(0, 0, 44, 0, 6.3); ctx.restore(); fs(ctx, (66, 104, 56), OUT, 3)
    ctx.save(); ctx.translate(890, 1010); ctx.rotate(0.5); ctx.scale(0.42, 1)
    ctx.new_sub_path(); ctx.arc(0, 0, 90, 0, 6.3); ctx.restore(); fs(ctx, (196, 90, 120), OUT, 4)
    line(ctx, 862, 960, 920, 990, (150, 60, 90), 8)


def ins_tuong_trinh(ctx, t, o):
    """Bản tường trình viết tay – các dòng chữ hiện dần."""
    ins_backdrop(ctx, 'desk')
    ctx.save(); ctx.translate(540, 760); ctx.rotate(-0.03)
    box(ctx, -300, -380, 600, 760, (236, 232, 218), OUT, 6)
    box(ctx, -300, -380, 600, 96, (60, 64, 74), OUT, 4)
    n = 2 + int(t * 3)
    for q in range(min(11, n)):
        y = -230 + q * 52
        ctx.move_to(-250, y)
        for k in range(1, 26):
            ctx.line_to(-250 + k * 19, y + 6 * math.sin(k * 1.7 + q))
        setc(ctx, (40, 60, 130)); ctx.set_line_width(4); ctx.stroke()
    if n > 11:
        ctx.move_to(120, 330); ctx.curve_to(160, 290, 190, 360, 240, 310); setc(ctx, (40, 60, 130)); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()


BGS.update({'ray_cafe': bg_ray_cafe, 'choi': bg_choi})
ALIAS.update({'ray_cafe_dem': ('ray_cafe', {'tod': 'dem'})})
LIGHT_BG.update({'ray_cafe': (900, 300, 'sun'), 'choi': (540, 444, 'lamp')})
INSERTS.update({'hai_bao': ins_hai_bao, 'ho_nong': ins_ho_nong, 'tuong_trinh': ins_tuong_trinh})


# ---- 21/12/2026: vụ "Đám cháy giữa buổi chiều" (Phú Nhuận, TP.HCM 2020) – camera trong nhà, màn hình camera hẻm, ngoại tệ, hẻm phố
def ins_cam_nha(ctx, t, o):
    """Camera an ninh gắn ở góc tường cầu thang. popts state 'on' (đèn đỏ nhấp nháy) | 'off' (bị giật xuống: giá trống, dây lủng lẳng)."""
    vgrad(ctx, -400, -400, 1880, 2700, (120, 116, 104), (54, 50, 46))
    # góc tường + tay vịn cầu thang
    poly(ctx, [(540, -400), (540, 1500), (1480, 1700), (1480, -400)], (98, 94, 84), None)
    line(ctx, 540, -400, 540, 1500, (60, 56, 50), 6)
    for q in range(6):
        line(ctx, -400, 1020 + q * 70, 1480, 760 + q * 70, (90, 78, 64), 5, 0.6)
    line(ctx, -400, 1180, 1480, 860, (150, 100, 66), 22)
    ctx.save(); ctx.translate(540, 560)
    box(ctx, -40, -260, 80, 70, (220, 220, 214), OUT, 5)  # đế bắt tường
    st = o.get('state', 'on')
    if st == 'on':
        line(ctx, 0, -190, 0, -120, (200, 200, 196), 22)
        ctx.save(); ctx.rotate(0.35)
        rr(ctx, -150, -150, 300, 130, 40); fs(ctx, (236, 236, 232), OUT, 6)
        circ(ctx, 130, -85, 46, (30, 32, 38), OUT, 5); circ(ctx, 130, -85, 22, (70, 90, 130), None)
        circ(ctx, -100, -110, 10, (230, 40, 34) if int(t * 2) % 2 == 0 else (90, 30, 30), None)
        ctx.restore()
    else:
        line(ctx, -8, -190, -8, -170, (200, 200, 196), 16)  # chân giá gãy
        sw = 14 * math.sin(t * 1.6)
        for dx, col in ((-14, (40, 40, 44)), (10, (180, 40, 36))):
            ctx.move_to(dx, -190); ctx.curve_to(dx + 10, -60, dx + sw - 30, 40, dx + sw - 10, 160)
            setc(ctx, col); ctx.set_line_width(9); ctx.stroke()
        for k in range(3):
            line(ctx, -40 + k * 30, 210 + k * 6, -20 + k * 34, 226, (60, 60, 64), 4)
        if o.get('mark', True):
            g = 0.5 + 0.5 * math.sin(t * 3)
            setc(ctx, (246, 196, 64), 0.5 + 0.4 * g); ctx.set_line_width(8); ctx.new_sub_path(); ctx.arc(0, -190, 120, 0, 6.3); ctx.stroke()
    ctx.restore()


def ins_man_cam(ctx, t, o):
    """Màn hình camera an ninh nhìn xuống con hẻm: cổng một căn nhà, bóng một người (không rõ mặt).
    popts mode 'vao' (đi bộ vào cổng) | 'ra' (dắt/chạy xe tay ga ra khỏi cổng) | 'trong' (hẻm trống)."""
    ins_backdrop(ctx, 'dark')
    ctx.save(); ctx.translate(540, 780)
    rr(ctx, -440, -380, 880, 640, 26); fs(ctx, (26, 28, 32), OUT, 7)
    rr(ctx, -410, -350, 820, 520, 10); fs(ctx, (70, 74, 74), None)
    # hẻm nhìn chéo từ trên
    poly(ctx, [(-410, 170), (-410, -350), (-60, -350), (-150, 170)], (92, 94, 92), None)   # dãy nhà trái
    poly(ctx, [(410, 170), (410, -350), (80, -350), (170, 170)], (86, 88, 90), None)        # dãy nhà phải
    poly(ctx, [(-150, 170), (-60, -350), (80, -350), (170, 170)], (110, 112, 110), None)  # mặt hẻm
    for q in range(4):
        box(ctx, -400, -320 + q * 120, 120, 80, (60, 64, 66), (50, 52, 54), 2)
    # cổng căn nhà (bên phải)
    box(ctx, 190, -170, 150, 280, (54, 56, 60), (200, 200, 190), 4)
    for q in range(5):
        line(ctx, 206 + q * 30, -160, 206 + q * 30, 100, (120, 122, 124), 4)
    m = o.get('mode', 'vao')
    if m == 'vao':
        k = ease(t / 2.6)
        px, py, s = -10 + 200 * k, 120 - 160 * k, 1.0 - 0.25 * k
        ctx.save(); ctx.translate(px, py); ctx.scale(s, s)
        circ(ctx, 0, -120, 22, (40, 42, 46), None)
        rr(ctx, -26, -98, 52, 80, 14); fs(ctx, (34, 36, 40), None)
        ph = math.sin(t * 7) * 10
        line(ctx, -10, -20, -12 + ph, 30, (60, 70, 96), 14); line(ctx, 10, -20, 12 - ph, 30, (60, 70, 96), 14)
        ctx.restore()
    elif m == 'ra':
        k = ease(t / 2.8)
        px = 230 - 330 * k; py = 110 + 30 * k
        motorbike(ctx, px, py, 0.42, (232, 232, 228), -1)
        ctx.save(); ctx.translate(px - 10, py - 70)
        circ(ctx, 0, -70, 18, (40, 42, 46), None); rr(ctx, -22, -54, 44, 60, 12); fs(ctx, (34, 36, 40), None)
        ctx.restore()
    yy = -350 + (t * 240) % 520
    line(ctx, -410, yy, 410, yy, (150, 220, 200), 3, 0.25)
    circ(ctx, 380, -324, 10, (220, 40, 34) if int(t * 2) % 2 == 0 else (90, 30, 30), None)
    # dải mốc giờ (chữ do lớp ev/thẻ)
    box(ctx, -410, 186, 820, 54, (16, 18, 22), (70, 74, 80), 3)
    ctx.restore()


def ins_ngoai_te(ctx, t, o):
    """Xấp ngoại tệ (đô Mỹ xanh, đô Úc nhiều màu) + đồng hồ đeo tay trong túi vật chứng."""
    ins_backdrop(ctx, 'desk')
    ctx.save(); ctx.translate(540, 760); ctx.rotate(-0.04)
    rr(ctx, -340, -340, 680, 680, 24); fs(ctx, (200, 206, 210), OUT, 5, a=0.28)
    box(ctx, -340, -340, 680, 58, (170, 40, 36), OUT, 4)
    for q in range(6):
        ctx.save(); ctx.translate(-120 + q * 6, -110 + q * 10); ctx.rotate(-0.15 + q * 0.05)
        box(ctx, -150, -64, 300, 128, (150, 176, 140), (60, 80, 60), 4)
        box(ctx, -120, -44, 240, 88, None, (80, 110, 80), 3); circ(ctx, 0, 0, 30, (120, 150, 112), (70, 100, 70), 3)
        ctx.restore()
    for q, col in enumerate(((214, 150, 70), (90, 150, 200), (200, 90, 110))):
        ctx.save(); ctx.translate(140 + q * 14, 110 + q * 16); ctx.rotate(0.2 - q * 0.1)
        box(ctx, -130, -56, 260, 112, col, OUT, 4); box(ctx, 40, -36, 60, 72, tuple(min(255, v + 40) for v in col), None)
        ctx.restore()
    # đồng hồ
    ctx.save(); ctx.translate(-150, 190)
    box(ctx, -26, -120, 52, 240, (60, 54, 48), OUT, 4)
    circ(ctx, 0, 0, 62, (214, 190, 110), OUT, 5); circ(ctx, 0, 0, 46, (236, 234, 226), OUT, 3)
    line(ctx, 0, 0, 0, -32, OUT, 5); line(ctx, 0, 0, 24, 8, OUT, 4)
    ctx.restore()
    ctx.restore()


def bg_hem_pho(ctx, t, o):
    """Hẻm nhỏ khu phố Sài Gòn ban ngày/chiều: nhà ống nhiều tầng hai bên, dây điện, cửa sắt kéo, chậu cây, xe máy đỗ.
    opts tod ngay/chieu/dem, smoke (khói từ một căn trong hẻm – không thấy lửa), bike (xe tay ga trắng đỗ một mình), bx, people."""
    tod = o.get('tod', 'ngay'); d = {'ngay': 1.0, 'chieu': 0.88, 'dem': 0.5}[tod]
    c = lambda q: tuple(v * d for v in q)
    sky = {'ngay': (170, 186, 196), 'chieu': (186, 150, 118), 'dem': (24, 30, 44)}[tod]
    vgrad(ctx, -400, -400, 1880, 1000, tuple(v * 0.7 for v in sky), sky)
    rnd = random.Random(8)
    for side, x0, x1 in ((0, -200, 400), (1, 680, 1300)):
        x = x0
        while x < x1:
            w = rnd.choice([150, 170, 190]); top = rnd.choice([80, 140, 200, 260])
            col = rnd.choice([(196, 186, 160), (170, 176, 170), (200, 170, 140), (160, 170, 186)])
            box(ctx, x, top, w, WALL - top, c(col), OUT, 4)
            for fy in range(top + 40, WALL - 240, 150):
                box(ctx, x + 26, fy, w - 52, 80, (230, 196, 120) if (tod == 'dem' and rnd.random() < 0.4) else c((80, 96, 110)), OUT, 3)
                line(ctx, x + 16, fy + 96, x + w - 16, fy + 96, c((150, 152, 156)), 6)
            box(ctx, x + 18, WALL - 210, w - 36, 210, c((86, 90, 96)), OUT, 4)
            for k in range(7):
                line(ctx, x + 22, WALL - 196 + k * 27, x + w - 22, WALL - 196 + k * 27, c((56, 60, 66)), 3)
            x += w
    # mặt hẻm thu xa
    poly(ctx, [(400, WALL), (520, 420), (560, 420), (680, WALL)], c((150, 146, 136)), None)
    for q in range(5):  # dây điện
        ctx.move_to(-200, 120 + q * 22); ctx.curve_to(300, 220 + q * 20, 700, 200 + q * 16, 1300, 110 + q * 24)
        setc(ctx, (30, 30, 32)); ctx.set_line_width(3); ctx.stroke()
    if o.get('smoke'):
        for q in range(10):
            k = ((t * 0.14 + q / 10.0) % 1.0)
            setc(ctx, (70, 70, 74), 0.34 * (1 - k)); ctx.new_sub_path()
            ctx.arc(860 + 50 * math.sin(q * 2 + t * 0.5) - k * 120, 300 - k * 380, 50 + 110 * k, 0, 6.3); ctx.fill()
    vgrad(ctx, -400, WALL, 1880, 960, c((120, 118, 112)), (26, 26, 26))
    box(ctx, -400, WALL, 1880, 26, c((160, 156, 148)), OUT, 3)
    for px in (90, 1000):
        plant(ctx, px, WALL + 20, 0.7)
    if o.get('bike'):
        motorbike(ctx, o.get('bx', 700), WALL + 150, 0.78, (232, 232, 228), -1)
    elif o.get('bikes', True):
        motorbike(ctx, 120, WALL + 150, 0.6, (60, 70, 90)); motorbike(ctx, 980, WALL + 160, 0.6, (90, 60, 60), -1)
    if o.get('tape'):
        _tape(ctx, 1000)


BGS.update({'hem_pho': bg_hem_pho})
LIGHT_BG.update({'hem_pho': (860, 100, 'sun')})
INSERTS.update({'cam_nha': ins_cam_nha, 'man_cam': ins_man_cam, 'ngoai_te': ins_ngoai_te})
