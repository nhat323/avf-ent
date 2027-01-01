import json, math, subprocess, sys, random
import cairocffi as cairo

W, H, FPS = 1080, 1920, 30
TM = json.load(open('timing.json'))
CH = TM['chunks']
TOTAL = TM['total']
END = TOTAL + 1.6
BG = (0.035, 0.04, 0.05)
TEAL = (0.24, 0.85, 0.75)
PINK = (0.96, 0.36, 0.46)
WHITE = (0.93, 0.95, 0.96)
GREY = (0.45, 0.5, 0.55)
FONT = 'Inter'

def S(i):  # start of sentence i
    return min(c[0] for c in CH if c[3] == i)
def E(i):
    return max(c[1] for c in CH if c[3] == i)

def clamp(x, a=0, b=1): return max(a, min(b, x))
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def lerp(a, b, t): return a + (b - a) * t
def prog(t, a, b): return ease((t - a) / max(1e-6, b - a))

# ---------- candles ----------
random.seed(7)
C = []
def add(o, c, wick=0.6):
    h = max(o, c) + random.uniform(0.2, wick); l = min(o, c) - random.uniform(0.2, wick)
    C.append((o, h, l, c))
# rise to swing high (idx 0-5)
p = 88
for d in [2.0, -1.0, 3.0, 2.5, -1.2, 4.2]:
    add(p, p + d); p += d
SWING_H = max(x[1] for x in C)
# fall (6-12)
for d in [-2.5, -3.0, 1.2, -3.2, -2.0, 1.0, -2.6]:
    add(p, p + d); p += d
# OB candle idx 13
OB_I = len(C); add(p, p - 2.4, 0.4); p -= 2.4
OB_TOP, OB_BOT = C[OB_I][0], C[OB_I][3]
# rally (14-19) breaks swing high
for d in [4.5, 5.2, 3.8, 4.6, 2.2, 3.4]:
    add(p, p + d, 0.5); p += d
RALLY_END = len(C)
# pullback (20-25) into zone
tgt = OB_TOP - 0.6
steps = 6; dd = (tgt - p) / steps
for k in range(steps):
    add(p, p + dd + random.uniform(-0.6, 0.6) if k < steps - 1 else tgt); p = C[-1][3]
TOUCH_I = len(C) - 1
# bounce (26-31)
for d in [3.5, 4.4, -1.2, 5.0, 4.0, 3.2]:
    add(p, p + d, 0.5); p += d
N = len(C)
PMIN = min(x[2] for x in C) - 3; PMAX = max(x[1] for x in C) + 3

CHART = (60, 420, 1020, 1380)  # x0,y0,x1,y1 screen

VIEW_FULL = (-1.0, N + 0.5, PMIN, PMAX)
VIEW_LEFT = (-1.0, N + 0.5, PMIN, PMAX)
VIEW_ZOOM = (OB_I - 2.2, OB_I + 2.2, OB_BOT - 4.5, OB_TOP + 4.5)

def view_at(t):
    z1 = prog(t, S(1) - 0.2, S(1) + 0.9)
    z0 = prog(t, S(3) - 0.1, S(3) + 1.0)
    z = z1 * (1 - z0)
    return tuple(lerp(a, b, z) for a, b in zip(VIEW_FULL, VIEW_ZOOM)), z

def mapper(v):
    x0, x1, p0, p1 = v; X0, Y0, X1, Y1 = CHART
    fx = lambda i: X0 + (i - x0) / (x1 - x0) * (X1 - X0)
    fy = lambda pr: Y1 - (pr - p0) / (p1 - p0) * (Y1 - Y0)
    return fx, fy

def dot_rect(cr, x, y, w, h, col, a=1.0, sp=9, r=3.0):
    if w < 2 or h < 1:
        cr.set_source_rgba(*col, a); cr.rectangle(x, y, max(w, 2), max(h, 2)); cr.fill(); return
    cr.save(); cr.rectangle(x, y, w, h); cr.clip()
    cr.set_source_rgba(*col, a)
    gx = int(x // sp) * sp; gy = int(y // sp) * sp
    yy = gy
    while yy < y + h + sp:
        xx = gx
        while xx < x + w + sp:
            cr.arc(xx + sp / 2, yy + sp / 2, r, 0, 2 * math.pi); cr.new_sub_path()
            xx += sp
        yy += sp
    cr.fill(); cr.restore()

def text(cr, s, x, y, size, col, a=1.0, weight=cairo.FONT_WEIGHT_BOLD, anchor='l'):
    cr.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, weight); cr.set_font_size(size)
    ext = cr.text_extents(s)
    if anchor == 'c': x -= ext[4] / 2
    elif anchor == 'r': x -= ext[4]
    cr.set_source_rgba(*col, a); cr.move_to(x, y); cr.show_text(s)
    return ext[4]

KEY_T = ['order block', 'SMC', 'dòng tiền lớn', 'đỉnh cũ', 'lực mua', 'gom lệnh mua', 'quay lại']
KEY_P = ['nến đỏ', 'nến giảm', 'phép màu']

def caption(cr, s, a):
    # tokenise with keyword phrases coloured
    low = s
    spans = []; i = 0
    while i < len(s):
        hit = None
        for kw, col in [(k, TEAL) for k in KEY_T] + [(k, PINK) for k in KEY_P]:
            if s.lower().startswith(kw.lower(), i): hit = (kw, col); break
        if hit:
            spans.append((s[i:i + len(hit[0])], hit[1])); i += len(hit[0])
        else:
            j = i
            while j < len(s) and not any(s.lower().startswith(k.lower(), j) for k in KEY_T + KEY_P): j += 1
            spans.append((s[i:j], WHITE)); i = j
    words = []
    for seg, col in spans:
        for k, w in enumerate(seg.split(' ')):
            if not w: continue
            if words and k == 0 and not seg.startswith(' ') and w[0] in '.,:;!?…':
                words[-1] = (words[-1][0] + w, words[-1][1])
            else: words.append((w, col))
    size = 54
    cr.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); cr.set_font_size(size)
    sp = cr.text_extents(' ')[4]
    lines = [[]]; lw = 0; maxw = 900
    for w, col in words:
        ww = cr.text_extents(w)[4]
        if lines[-1] and lw + sp + ww > maxw: lines.append([]); lw = 0
        lines[-1].append((w, col, ww)); lw += (sp if lw else 0) + ww
    y = 1530 - (len(lines) - 1) * 34
    for ln in lines:
        tw = sum(x[2] for x in ln) + sp * (len(ln) - 1); x = W / 2 - tw / 2
        for w, col, ww in ln:
            cr.set_source_rgba(*col, a); cr.move_to(x, y); cr.show_text(w); x += ww + sp
        y += 70

def label_box(cr, s, x, y, col, a, size=30):
    cr.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); cr.set_font_size(size)
    w = cr.text_extents(s)[4]
    cr.set_source_rgba(*col, 0.18 * a); rr(cr, x - 16, y - size - 6, w + 32, size + 24, 10); cr.fill()
    cr.set_source_rgba(*col, 0.9 * a); cr.set_line_width(2); rr(cr, x - 16, y - size - 6, w + 32, size + 24, 10); cr.stroke()
    cr.set_source_rgba(*col, a); cr.move_to(x, y + 2); cr.show_text(s)

def rr(cr, x, y, w, h, r):
    cr.new_sub_path(); cr.arc(x + w - r, y + r, r, -math.pi / 2, 0); cr.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    cr.arc(x + r, y + h - r, r, math.pi / 2, math.pi); cr.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); cr.close_path()

def headline(t):
    # (text, start, end) top-of-screen titles per sentence
    H = [(0, 'ORDER BLOCK LÀ GÌ?'), (1, 'NHÌN BỀ NGOÀI'), (2, 'BÊN TRONG CÂY NẾN'), (3, 'LỆNH CHỜ CÒN LẠI'),
         (4, 'GIÁ QUAY LẠI'), (5, 'CÁCH VẼ'), (6, 'ĐIỀU KIỆN'), (7, 'DẤU CHÂN DÒNG TIỀN')]
    cur = None
    for i, s in H:
        if t >= S(i) - 0.3: cur = (i, s)
    return cur

random.seed(3)
PARTS = [(random.random(), random.random(), random.uniform(0, 1)) for _ in range(160)]

def frame(t):
    sf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); cr = cairo.Context(sf)
    cr.set_source_rgb(*BG); cr.paint()
    # vignette glow
    g = cairo.RadialGradient(W / 2, 880, 50, W / 2, 880, 900)
    g.add_color_stop_rgba(0, 0.07, 0.14, 0.15, 1); g.add_color_stop_rgba(1, 0.035, 0.04, 0.05, 0)
    cr.set_source(g); cr.paint()
    text(cr, 'SMC + LIQUIDITY', 60, 110, 26, TEAL, 0.8)

    if t >= TOTAL:  # end card
        a = prog(t, TOTAL, TOTAL + 0.5)
        text(cr, 'ORDER BLOCK', W / 2, 820, 96, TEAL, a, anchor='c')
        text(cr, 'dấu chân dòng tiền lớn', W / 2, 910, 52, WHITE, a, weight=cairo.FONT_WEIGHT_NORMAL, anchor='c')
        text(cr, 'Theo dõi kênh để học tiếp SMC', W / 2, 1100, 40, GREY, a, anchor='c')
        text(cr, 'Thông tin tham khảo, không phải lời khuyên đầu tư.', W / 2, 1760, 30, GREY, a, weight=cairo.FONT_WEIGHT_NORMAL, anchor='c')
        return sf

    hl = headline(t)
    if hl:
        a = prog(t, S(hl[0]) - 0.3, S(hl[0]) + 0.2)
        text(cr, hl[1], 60, 300, 64, WHITE, a)
        cr.set_source_rgba(*TEAL, a); cr.rectangle(60, 325, 120 * a, 6); cr.fill()

    v, z = view_at(t); fx, fy = mapper(v)
    X0, Y0, X1, Y1 = CHART
    cr.save(); cr.rectangle(X0 - 20, Y0 - 40, X1 - X0 + 40, Y1 - Y0 + 80); cr.clip()
    # grid
    cr.set_line_width(1)
    for k in range(6):
        y = Y0 + k * (Y1 - Y0) / 5; cr.set_source_rgba(1, 1, 1, 0.05); cr.move_to(X0, y); cr.line_to(X1, y); cr.stroke()

    # how many candles visible
    n1 = lerp(0, RALLY_END, prog(t, 0.2, 3.6))
    n2 = lerp(RALLY_END, N, prog(t, S(4) - 0.2, E(4) - 0.2))
    nv = n2 if t >= S(4) - 0.2 else n1
    bw = (fx(1) - fx(0)) * 0.62

    # OB zone box (from s3 onward)
    zone_a = prog(t, S(3) + 0.4, S(3) + 1.2)
    zx1 = fx(OB_I) - bw / 2
    ext = prog(t, S(3) + 0.6, E(3))
    if t >= S(5) - 0.2:  # redraw for "cách vẽ"
        zone_a = 1 - prog(t, S(5) - 0.2, S(5) + 0.2) + prog(t, S(5) + 1.3, S(5) + 1.8)
        ext = prog(t, CH[12][0], CH[12][1])
    zx2 = lerp(zx1 + bw, fx(N), ext)
    if zone_a > 0:
        cr.set_source_rgba(*TEAL, 0.13 * zone_a); cr.rectangle(zx1, fy(OB_TOP), zx2 - zx1, fy(OB_BOT) - fy(OB_TOP)); cr.fill()
        cr.set_source_rgba(*TEAL, 0.7 * zone_a); cr.set_line_width(2)
        cr.set_dash([10, 8]); cr.move_to(zx1, fy(OB_TOP)); cr.line_to(zx2, fy(OB_TOP)); cr.move_to(zx1, fy(OB_BOT)); cr.line_to(zx2, fy(OB_BOT)); cr.stroke(); cr.set_dash([])
        # leftover order dots inside zone (s3)
        la = zone_a * (1 - prog(t, S(5) - 0.3, S(5)))
        if la > 0:
            for (px, py, ph) in PARTS[:60]:
                xx = lerp(zx1 + bw, zx2, px); yy = lerp(fy(OB_TOP) + 6, fy(OB_BOT) - 6, py)
                if xx < zx2:
                    cr.set_source_rgba(*TEAL, la * (0.5 + 0.5 * math.sin(t * 3 + ph * 6))); cr.arc(xx, yy, 3, 0, 2 * math.pi); cr.fill()

    # BOS line (s6)
    ba = prog(t, CH[14][0], CH[14][0] + 0.8) * (1 - prog(t, S(7) + 0.5, S(7) + 1.0))
    if ba > 0:
        hi_i = max(range(OB_I), key=lambda k: C[k][1])
        cr.set_source_rgba(*WHITE, 0.8 * ba); cr.set_line_width(3); cr.set_dash([14, 10])
        xa = fx(hi_i); xb = lerp(xa, fx(RALLY_END), prog(t, CH[14][0], CH[14][0] + 1.2))
        cr.move_to(xa, fy(SWING_H)); cr.line_to(xb, fy(SWING_H)); cr.stroke(); cr.set_dash([])
        label_box(cr, 'PHÁ ĐỈNH CŨ (BOS)', fx(hi_i) + 10, fy(SWING_H) - 24, WHITE, prog(t, CH[14][0] + 0.8, CH[14][0] + 1.3))

    for i in range(N):
        if i >= nv: break
        a = clamp(nv - i)
        o, h, l, c = C[i]; up = c >= o; col = TEAL if up else PINK
        x = fx(i); dim = 1.0
        if t >= S(0) + 2.4 and t < S(5) - 0.2 and i != OB_I and z < 0.99:
            dim = lerp(1.0, 0.35, prog(t, S(0) + 2.4, S(0) + 3.0)) if t < S(3) else 0.55
        if S(4) - 0.2 <= t < S(5) - 0.2 and i > OB_I: dim = 1.0
        cr.set_source_rgba(*col, a * dim); cr.set_line_width(max(2, bw * 0.12)); cr.move_to(x, fy(h)); cr.line_to(x, fy(l)); cr.stroke()
        top, bot = fy(max(o, c)), fy(min(o, c))
        dot_rect(cr, x - bw / 2, top, bw, max(bot - top, 3), col, a * dim, sp=max(6, min(12, bw / 4)), r=max(1.6, min(3.6, bw / 11)))
        if i == OB_I and t >= S(0) + 2.2:
            ga = prog(t, S(0) + 2.2, S(0) + 2.8)
            cr.set_source_rgba(*PINK, 0.9 * ga); cr.set_line_width(3); rr(cr, x - bw / 2 - 10, top - 10, bw + 20, bot - top + 20, 8); cr.stroke()

    # inside the candle (s2): buy dots flowing into the zoomed body
    if S(2) - 0.2 <= t < S(3) + 1.0:
        a = prog(t, S(2) - 0.2, S(2) + 0.4) * (1 - prog(t, S(3) + 0.2, S(3) + 1.0))
        x = fx(OB_I); top, bot = fy(OB_TOP), fy(OB_BOT)
        fill = prog(t, S(2) + 0.3, E(2))
        for k, (px, py, ph) in enumerate(PARTS):
            if k / len(PARTS) > fill: break
            tx = x - bw / 2 + 12 + px * (bw - 24); ty = top + 12 + py * (bot - top - 24)
            k2 = clamp((t - S(2) - 0.3 - ph * 2.2) / 0.7)
            sx = lerp(tx + (px - 0.5) * 500, tx, ease(k2)); sy = lerp(Y1 + 120, ty, ease(k2))
            cr.set_source_rgba(*TEAL, a * k2); cr.arc(sx, sy, 4.2, 0, 2 * math.pi); cr.fill()
    cr.restore()

    # touch flash (s4)
    if S(4) - 0.2 <= t < S(5) - 0.3:
        tt = lerp(RALLY_END, N, prog(t, S(4) - 0.2, E(4) - 0.2))
        if tt >= TOUCH_I + 1:
            fa = 1 - prog(t, S(4) + (TOUCH_I + 1 - RALLY_END) / (N - RALLY_END) * (E(4) - S(4)), E(4) + 0.6)
            xx, yy = fx(TOUCH_I), fy(OB_TOP)
            for rad, al in [(46, 0.25), (26, 0.5)]:
                cr.set_source_rgba(*TEAL, al * fa); cr.arc(xx, yy, rad, 0, 2 * math.pi); cr.fill()
            label_box(cr, 'LỰC MUA QUAY LẠI', xx - 330, yy + 160, TEAL, fa)

    # labels per scene
    if S(0) + 2.4 <= t < S(1) - 0.2:
        a = prog(t, S(0) + 2.4, S(0) + 2.9); x = fx(OB_I)
        label_box(cr, 'ORDER BLOCK', x - 120, fy(OB_BOT) + 110, PINK, a)
    if S(1) + 0.6 <= t < S(2) - 0.1:
        a = prog(t, S(1) + 0.6, S(1) + 1.1)
        label_box(cr, 'Một cây nến giảm…', 120, 1290, WHITE, a, 34)
    if S(2) + 0.4 <= t < S(3) - 0.1:
        a = prog(t, S(2) + 0.4, S(2) + 0.9)
        label_box(cr, 'LỆNH MUA LỚN ĐANG GOM', 120, 1290, TEAL, a, 34)
    if S(3) + 1.0 <= t < S(4) - 0.3:
        a = prog(t, S(3) + 1.0, S(3) + 1.5)
        label_box(cr, 'VÙNG LỆNH CHỜ', zx1 + 30, fy(OB_BOT) + 70, TEAL, a)
    if S(5) <= t < S(6) - 0.2:
        steps = ['1. Tìm cú tăng mạnh', '2. Lấy thân nến đỏ cuối', '3. Kéo vùng sang phải']
        st = [S(5) + 0.1, CH[11][0], CH[12][0]]
        for k, s in enumerate(steps):
            aa = prog(t, st[k], st[k] + 0.4)
            text(cr, s, 90, 500 + k * 58, 38, TEAL if k == 2 else WHITE, aa)
    # caption
    cur = None
    for c0, c1, s, si in CH:
        if c0 - 0.05 <= t: cur = (c0, c1, s)
    if cur and t < cur[1] + 0.6:
        caption(cr, cur[2], prog(t, cur[0] - 0.05, cur[0] + 0.12))
    if t > TOTAL - 4:
        text(cr, 'Thông tin tham khảo, không phải lời khuyên đầu tư.', W / 2, 1780, 28, GREY, prog(t, TOTAL - 4, TOTAL - 3.5), weight=cairo.FONT_WEIGHT_NORMAL, anchor='c')
    return sf

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'video'
    if mode == 'stills':
        ts = [float(x) for x in sys.argv[2].split(',')]
        for t in ts:
            frame(t).write_to_png(f'st_{t:05.2f}.png')
    else:
        nf = int(END * FPS)
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-i', 'voice.wav', '-filter_complex', '[1:a]apad[a]', '-map', '0:v', '-map', '[a]', '-shortest',
                              '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', 'ob01.mp4'], stdin=subprocess.PIPE)
        for k in range(nf):
            p.stdin.write(bytes(frame(k / FPS).get_data()))
        p.stdin.close(); p.wait()
