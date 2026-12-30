# Chồng phụ đề + biển chữ + vòng fx lên khung Blender rồi xuất mp4 đoạn.
# python3 ui.py spec.json frames_dir font.ttf out.mp4 f0 f1 [step]   |   python3 ui.py spec.json frames_dir font.ttf --stills
import sys, os, json, math, glob, subprocess, re
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SPEC = json.load(open(sys.argv[1], encoding='utf-8')); FD = sys.argv[2]; FONT = sys.argv[3]
W, H = 1080, 1920; FPS = 30
TL = SPEC['timeline']; END = SPEC.get('end', TL['total'])
KEYW = re.compile(SPEC.get('keyw', 'bin'), re.I)
clamp = lambda x, a, b: max(a, min(b, x))
def back(k): k = clamp(k, 0, 1); c = 1.9; return 1 + (c + 1) * (k - 1) ** 3 + c * (k - 1) ** 2
SEGS = []
for g in TL['segs']:
    if g['t0'] >= END: continue
    w = [x for x in re.sub(r'[,.]+$', '', g['text']).split() if x]; tot = sum(len(x) + 2 for x in w); acc = 0; wt = []
    for x in w: wt.append(g['t0'] + (g['t1'] - g['t0']) * acc / tot); acc += len(x) + 2
    SEGS.append(dict(t0=g['t0'], t1=g['t1'], w=w, wt=wt))
for i in range(len(SEGS) - 1):
    if SEGS[i + 1]['t0'] - SEGS[i]['t1'] < .7: SEGS[i]['t1'] = SEGS[i + 1]['t0']
FC = {}
def font(sz):
    sz = max(8, int(sz))
    if sz not in FC: FC[sz] = ImageFont.truetype(FONT, sz)
    return FC[sz]
def text_img(txt, size, fill, sw, scale=1.0, rot=0.0):
    f = font(size * scale); s_ = int(sw * scale); asc, desc = f.getmetrics(); b = f.getbbox(txt, stroke_width=s_); pad = s_ + 12
    w, h = b[2] - b[0] + 2 * pad, asc + desc + 2 * pad
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((pad - b[0], pad), txt, font=f, fill=fill, stroke_width=s_, stroke_fill=(17, 17, 17, 255))
    if rot: im = im.rotate(math.degrees(rot), expand=True, resample=Image.BICUBIC)
    return im
def paste_c(base, im, cx, cy): base.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))
def draw_sub(base, t):
    g = next((s for s in SEGS if s['t0'] <= t < s['t1']), None)
    if not g: return
    f84 = font(84); size = 70 if f84.getlength(' '.join(g['w'])) > 1700 else 84; f = font(size); sp = f.getlength(' ')
    tot = sum(f.getlength(x) + sp for x in g['w']); lim = min(900, tot / 2 + 60) if tot > 900 else 900
    lines = [[]]; lw = 0
    for i, x in enumerate(g['w']):
        ww = f.getlength(x)
        if lw + ww > lim and lines[-1]: lines.append([]); lw = 0
        lines[-1].append(i); lw += ww + sp
    if len(lines) > 1 and len(lines[-1]) == 1 and len(lines[-2]) >= 3: lines[-1].insert(0, lines[-2].pop())
    pk = .75 + .25 * back((t - g['t0']) / .16); y0 = 1300 - (len(lines) - 1) * 50
    for li, ln in enumerate(lines):
        tw = sum(f.getlength(g['w'][i]) for i in ln) + sp * (len(ln) - 1); x = W / 2 - tw / 2
        for i in ln:
            ww = f.getlength(g['w'][i]); cur = t >= g['wt'][i]; kw = bool(KEYW.search(g['w'][i]))
            nxt = g['wt'][i + 1] if i + 1 < len(g['wt']) else g['t1']
            col = ((255, 214, 10) if kw else ((255, 243, 166) if t <= nxt else (255, 255, 255))) if cur else (255, 255, 255, 235)
            paste_c(base, text_img(g['w'][i], size, col, 9, pk), x + ww / 2, y0 + li * size * 1.18); x += ww + sp
def draw_ui(base, t, heads):
    heads = {k: [v[0] * SCL, v[1] * SCL, v[2]] for k, v in heads.items()}
    sh = SPEC['shots'][0]
    for s in SPEC['shots']:
        if t >= s['t0']: sh = s
    sg = sh.get('sign')
    if sg and t >= sg['at']:
        fs = min(92, int(92 * 960 / max(1, font(92).getlength(sg['t'])))); paste_c(base, text_img(sg['t'], fs, sg.get('c', '#ffd60a'), max(6, fs // 10), back((t - sg['at']) / .35), -.04), W / 2, 400)
    d = ImageDraw.Draw(base)
    for fx in SPEC.get('fx', []):
        dt = t - fx['t']
        if dt < 0 or dt > 1.0: continue
        hp = heads.get(fx['who'])
        if not hp or not hp[2]: continue
        x, y = hp[0], hp[1]; big = fx.get('big', 1)
        for r in range(3):
            rd = dt - r * .1
            if rd < 0: continue
            a = int(max(0, 1 - rd / .7) * 230); R = (30 + rd * 420) * big
            d.ellipse([x - R, y - R, x + R, y + R], outline=(255, 255, 255, a), width=int(10 * big))
        if dt < .85: paste_c(base, text_img(fx['txt'], 104 * big, fx.get('c', '#ffd60a'), 10 * big, back(dt / .22), .15), clamp(x + 110 * big, 250, 830), max(250, y - 150 * big))
    draw_sub(base, t)
VIG = None
SCL = 1.0
def load(p):
    global SCL
    im = Image.open(p).convert('RGBA')
    if im.size != (W, H): SCL = W / im.width; im = im.resize((W, H), Image.LANCZOS)
    return im
def vignette():
    global VIG
    if VIG is None:
        import numpy as np
        y, x = np.mgrid[0:H, 0:W]; r = np.sqrt(((x - W / 2) / (W * .62)) ** 2 + ((y - H * .45) / (H * .62)) ** 2)
        a = (np.clip((r - .55) / .6, 0, 1) ** 1.5 * 255 * .32).astype('uint8'); VIG = Image.new('RGBA', (W, H), (0, 0, 0, 0)); VIG.putalpha(Image.fromarray(a))
    return VIG
def meta():
    M = {}
    for p in glob.glob(os.path.join(FD, 'meta_*.json')): M.update(json.load(open(p)))
    return M
if sys.argv[4] == '--stills':
    M = meta(); outs = []
    for p in sorted(glob.glob(os.path.join(FD, 's_*.png'))):
        t = float(os.path.basename(p)[2:-4]); im = load(p); im.alpha_composite(vignette()); draw_ui(im, t, M.get(f'{t:.2f}', {}))
        o = p.replace('s_', 'u_').replace('.png', '.jpg'); im.convert('RGB').save(o, quality=92); outs.append(o)
    ims = [Image.open(o).resize((360, 640)) for o in outs]; cols = min(4, len(ims)); rows = (len(ims) + cols - 1) // cols
    g = Image.new('RGB', (360 * cols, 640 * rows)); [g.paste(im, ((i % cols) * 360, (i // cols) * 640)) for i, im in enumerate(ims)]; g.save(os.path.join(FD, 'luoi.jpg'), quality=88); print('stills', len(outs))
else:
    out, f0, f1 = sys.argv[4], int(sys.argv[5]), int(sys.argv[6]); step = int(sys.argv[7]) if len(sys.argv) > 7 else 1; M = meta()
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-vf', 'eq=saturation=1.12:contrast=1.04', out], stdin=subprocess.PIPE)
    last = None
    for f in range(f0, f1):
        src = f - ((f - f0) % step); p = os.path.join(FD, f'f_{src:05d}.png')
        if os.path.exists(p): last = p
        im = load(last); im.alpha_composite(vignette()); draw_ui(im, f / FPS, M.get(str(src), {})); ff.stdin.write(im.convert('RGB').tobytes())
    ff.stdin.close(); ff.wait(); print('doan', out)
