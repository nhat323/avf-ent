#!/usr/bin/env python3
"""Ảnh bìa YouTube + video có bìa cho mọi kênh AVF (viết lại 05/12/2026, repo nhat323/avf-ent).

Spec (JSON, do avf.thumb_claim() trả về):
  {channel, video_url, name, cap, text, hl, sub, badge, focus?:[x0,y0,x1,y1], t?: giây lấy khung}
  - text: chữ to trên bìa; hl: cụm trong text tô màu nhấn; sub: dòng nhỏ; badge: nhãn phụ (vd "TẬP 6").
  - focus: vùng cắt (toạ độ khung dọc 1080x1920) để lấy hình; thiếu thì dùng mặc định theo kênh.
Ra (thư mục out/):
  thumb.jpg  1280x720 cho YouTube (mẫu bám bìa Chuyện Đêm 04/12: chữ to trái, hình phải, nhãn kênh đỏ).
  cover.jpg  bìa dọc 1080x1920.
  out.mp4    video gốc có 6 khung bìa (0,2 s) ở đầu, cho TikTok/Facebook lấy bìa.
Dùng:  SPEC_JSON=<đường dẫn | chuỗi JSON> python3 thumb/thumb.py   (NO_VIDEO=1 bỏ qua out.mp4)
"""
import json, os, re, subprocess, sys, urllib.request
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance

HERE = os.path.dirname(os.path.abspath(__file__))
FD = os.path.join(HERE, 'fonts')
OUT = os.environ.get('OUT_DIR', 'out')
WORK = os.environ.get('WORK_DIR', 'work')

KENH = {
    'mnmb': ('MỖI NGÀY MỘT BƯỚC', (247, 148, 40), [190, 960, 890, 1460]),
    'cd': ('CHUYỆN ĐÊM', (235, 45, 45), None),
    'cck': ('CHUYỆN CHƯA KỂ', (235, 45, 45), None),
    'war': ('CHIẾN SỬ KÝ', (235, 45, 45), None),
    'lt': ('LIÊN THIÊN', (235, 45, 45), None),
}
PILL = (214, 30, 38)
WHITE = (255, 255, 255)
SUBC = (236, 230, 220)


def F(size, w='Black'):
    return ImageFont.truetype(os.path.join(FD, f'BeVietnamPro-{w}.ttf'), size)


def up(s):
    return (s or '').upper()


def load_spec():
    s = os.environ.get('SPEC_JSON', '')
    if not s:
        sys.exit('thieu SPEC_JSON')
    if os.path.exists(s):
        s = open(s, encoding='utf-8').read()
    spec = json.loads(s)
    if isinstance(spec, str):
        spec = json.loads(spec)
    if not spec.get('text'):
        spec['text'] = (spec.get('name') or '').split('\n')[0][:40]
    return spec


def sh(cmd):
    subprocess.run(cmd, check=True)


def probe(path):
    o = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                        'stream=width,height,r_frame_rate:format=duration', '-of', 'json', path],
                       capture_output=True, text=True, check=True).stdout
    j = json.loads(o)
    st = j['streams'][0]
    a, b = st['r_frame_rate'].split('/')
    return int(st['width']), int(st['height']), float(a) / float(b or 1), float(j['format']['duration'])


def has_audio(path):
    o = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'a', '-show_entries', 'stream=index',
                        '-of', 'csv=p=0', path], capture_output=True, text=True).stdout
    return bool(o.strip())


def grab(path, t):
    p = os.path.join(WORK, 'frame.png')
    sh(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.2f}', '-i', path, '-frames:v', '1', p])
    return Image.open(p).convert('RGB')


def inner_vertical(im):
    """Video ngang mà nội dung dọc ở giữa (Chuyện Đêm) → lấy cột 9:16 giữa, đưa về 1080x1920."""
    w, h = im.size
    if w > h:
        cw = int(h * 9 / 16)
        x0 = (w - cw) // 2
        im = im.crop((x0, 0, x0 + cw, h))
    return im.resize((1080, 1920), Image.LANCZOS)


def fit_lines(draw, words, font, maxw):
    lines, cur = [], []
    for wd in words:
        t = ' '.join(cur + [wd])
        if cur and draw.textlength(t, font=font) > maxw:
            lines.append(cur)
            cur = [wd]
        else:
            cur.append(wd)
    if cur:
        lines.append(cur)
    return lines


def hl_mask(words, hl):
    """Đánh dấu chữ thuộc cụm nhấn (so không phân biệt hoa thường, bỏ dấu câu)."""
    norm = lambda x: re.sub(r'[^\w]', '', x.lower())
    ws = [norm(w) for w in words]
    hs = [norm(w) for w in (hl or '').split() if norm(w)]
    m = [False] * len(words)
    if hs:
        for i in range(len(ws) - len(hs) + 1):
            if ws[i:i + len(hs)] == hs:
                for k in range(i, i + len(hs)):
                    m[k] = True
                break
    return m


def big_text(img, text, hl, accent, box, max_size, min_size, max_lines=3, align='left'):
    """Vẽ chữ to in hoa, viền đen dày, cụm nhấn màu accent. box=(x0,y0,x1,y1); căn trên. Trả y cuối."""
    d = ImageDraw.Draw(img)
    raw = up(text).split()
    m0 = hl_mask(raw, hl)
    # gộp cụm nhấn thành 1 khối để không bị ngắt dòng giữa cụm
    words, mask = [], []
    for wd, m in zip(raw, m0):
        if m and mask and mask[-1]:
            words[-1] += '\u00a0' + wd
        else:
            words.append(wd)
            mask.append(m)
    x0, y0, x1, y1 = box
    maxw = x1 - x0
    size = max_size
    while True:
        f = F(size)
        lines = fit_lines(d, words, f, maxw)
        lh = int(size * 1.08)
        if (len(lines) <= max_lines and lh * len(lines) <= (y1 - y0)
                and all(d.textlength(' '.join(l), font=f) <= maxw for l in lines)) or size <= min_size:
            break
        size -= 4
    stroke = max(4, size // 11)
    y = y0
    k = 0
    for line in lines:
        lw = d.textlength(' '.join(line), font=f)
        x = x0 if align == 'left' else x0 + (maxw - lw) / 2
        for wd in line:
            col = accent if mask[k] else WHITE
            # bóng đổ
            d.text((x + stroke * 0.9, y + stroke * 1.1), wd, font=f, fill=(0, 0, 0), stroke_width=stroke,
                   stroke_fill=(0, 0, 0))
            d.text((x, y), wd, font=f, fill=col, stroke_width=stroke, stroke_fill=(0, 0, 0))
            x += d.textlength(wd + ' ', font=f)
            k += 1
        y += lh
    return y


def pill(img, xy, text, size, fill, color=WHITE, pad=(26, 12)):
    d = ImageDraw.Draw(img)
    f = F(size, 'ExtraBold')
    tw = d.textlength(text, font=f)
    bb = f.getbbox('ĐÂY')
    th = bb[3] - bb[1]
    x, y = xy
    r = (x, y, x + tw + pad[0] * 2, y + th + pad[1] * 2)
    d.rounded_rectangle(r, radius=(r[3] - r[1]) // 2, fill=fill)
    d.text((x + pad[0], y + pad[1] - bb[1]), text, font=f, fill=color)
    return r


def small_caps(img, xy, text, size, color=SUBC, maxw=None, align='left'):
    d = ImageDraw.Draw(img)
    t = up(text)
    while maxw and size > 18 and d.textlength(t, font=F(size, 'ExtraBold')) > maxw:
        size -= 2
    f = F(size, 'ExtraBold')
    x, y = xy
    if align == 'center' and maxw:
        x = x + (maxw - d.textlength(t, font=f)) / 2
    d.text((x, y), t, font=f, fill=color, stroke_width=3, stroke_fill=(0, 0, 0))


def scene_crop(vert, focus):
    x0, y0, x1, y1 = [int(v) for v in focus]
    x0, y0 = max(0, x0), max(0, y0)
    x1, y1 = min(1080, x1), min(1920, y1)
    return vert.crop((x0, y0, x1, y1))


def make_thumb(spec, vert, accent, kenh, focus):
    W, H = 1280, 720
    bg = vert.resize((W, int(W * 1920 / 1080))).crop((0, 300, W, 300 + H))
    bg = ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(28))).enhance(0.35)
    img = bg.copy()
    sc = scene_crop(vert, focus)
    # hình bên phải: cao 720, căn phải
    s = H / sc.height
    sw = int(sc.width * s)
    if sw > 760:
        s = 760 / sc.width
        sw = 760
    sc = sc.resize((sw, int(sc.height * s)), Image.LANCZOS)
    sc = ImageEnhance.Brightness(sc).enhance(1.12)
    sx, sy = W - sw + 10, (H - sc.height) // 2
    fm = Image.new('L', sc.size, 0)
    ImageDraw.Draw(fm).rectangle((30, 30, sc.width - 1, sc.height - 31), fill=255)
    img.paste(sc, (sx, sy), fm.filter(ImageFilter.GaussianBlur(22)))
    # dải tối từ trái sang để chữ đọc rõ
    grad = Image.new('L', (W, 1))
    for x in range(W):
        a = 235 if x < 420 else max(0, int(235 * (1 - (x - 420) / 420)))
        grad.putpixel((x, 0), a)
    grad = grad.resize((W, H))
    img = Image.composite(Image.new('RGB', (W, H), (0, 0, 0)), img, grad)
    # vignette nhẹ
    vg = Image.new('L', (W, H), 0)
    ImageDraw.Draw(vg).rectangle((0, 0, W, H), outline=180, width=40)
    img = Image.composite(Image.new('RGB', (W, H), (0, 0, 0)), img, vg.filter(ImageFilter.GaussianBlur(40)))
    # nhãn kênh
    r = pill(img, (40, 38), kenh, 30, PILL)
    if (spec.get('badge') or '').strip():
        pill(img, (r[2] + 14, 38), up(spec['badge']), 30, (255, 214, 0), color=(20, 20, 20))
    y = big_text(img, spec.get('text', ''), spec.get('hl', ''), accent, (40, 170, 780, 560), 150, 70)
    if (spec.get('sub') or '').strip():
        small_caps(img, (46, min(y + 12, 620)), spec['sub'], 34, maxw=740)
    return img


def make_cover(spec, vert, accent, kenh, focus):
    W, H = 1080, 1920
    bg = ImageEnhance.Brightness(vert.filter(ImageFilter.GaussianBlur(30))).enhance(0.4)
    img = bg.copy()
    pill(img, (70, 120), kenh, 40, PILL)
    sc = scene_crop(vert, focus)
    bw, bh = 940, 760
    s = max(bw / sc.width, bh / sc.height)
    sc = sc.resize((int(sc.width * s), int(sc.height * s)), Image.LANCZOS)
    cx, cy = (sc.width - bw) // 2, (sc.height - bh) // 2
    sc = sc.crop((cx, cy, cx + bw, cy + bh))
    m = Image.new('L', (bw, bh), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, bw, bh), radius=34, fill=255)
    x, y = 70, 230
    ImageDraw.Draw(img).rounded_rectangle((x - 5, y - 5, x + bw + 5, y + bh + 5), radius=38, fill=PILL)
    img.paste(sc, (x, y), m)
    yb = big_text(img, spec.get('text', ''), spec.get('hl', ''), accent, (70, 1110, 1010, 1600), 150, 80,
                  max_lines=3, align='center')
    if (spec.get('sub') or '').strip():
        small_caps(img, (70, yb + 24), spec['sub'], 46, maxw=940, align='center')
    if (spec.get('badge') or '').strip():
        d = ImageDraw.Draw(img)
        f = F(40, 'ExtraBold')
        tw = d.textlength(up(spec['badge']), font=f)
        pill(img, (int((W - tw) / 2) - 26, 1760), up(spec['badge']), 40, (255, 214, 0), color=(20, 20, 20))
    return img


def video_with_cover(src, cover, w, h, fps, dur, path):
    """Ghép 6 khung bìa (0,2 s) trước video gốc. Video ngang: bìa dọc ở giữa, hai bên là bìa mờ."""
    cv = os.path.join(WORK, 'cover_frame.png')
    if w > h:
        canvas = cover.resize((w, int(w * 1920 / 1080))).crop((0, 0, w, h))
        canvas = ImageEnhance.Brightness(canvas.filter(ImageFilter.GaussianBlur(40))).enhance(0.5)
        fg = cover.resize((int(h * 1080 / 1920), h), Image.LANCZOS)
        canvas.paste(fg, ((w - fg.width) // 2, 0))
    else:
        canvas = cover.resize((w, h), Image.LANCZOS)
    canvas.save(cv)
    n = 6
    cd = n / fps
    aud = has_audio(src)
    fc = (f"[1:v]scale={w}:{h},setsar=1,fps={fps},format=yuv420p,trim=end_frame={n}[c];"
          f"[0:v]setsar=1,fps={fps},format=yuv420p[v];[c][v]concat=n=2:v=1:a=0[ov]")
    cmd = ['ffmpeg', '-v', 'error', '-y', '-i', src, '-loop', '1', '-t', f'{cd + 0.5:.3f}', '-i', cv]
    if aud:
        fc += f";[0:a]adelay={int(round(cd * 1000))}:all=1[oa]"
    cmd += ['-filter_complex', fc, '-map', '[ov]']
    if aud:
        cmd += ['-map', '[oa]', '-c:a', 'aac', '-b:a', '160k']
    cmd += ['-c:v', 'libx264', '-preset', os.environ.get('X264_PRESET', 'veryfast'), '-crf', '20',
            '-pix_fmt', 'yuv420p', '-movflags', '+faststart', path]
    sh(cmd)


def main():
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(WORK, exist_ok=True)
    spec = load_spec()
    ch = spec.get('channel') or 'mnmb'
    kenh, accent, dfocus = KENH.get(ch, (up(ch), (235, 45, 45), None))
    src = os.path.join(WORK, 'src.mp4')
    url = spec.get('video_url') or ''
    if os.path.exists(url):
        src = url
    else:
        req = urllib.request.Request(url, headers={'User-Agent': 'avf-thumb'})
        with urllib.request.urlopen(req, timeout=300) as r, open(src, 'wb') as f:
            while True:
                b = r.read(1 << 20)
                if not b:
                    break
                f.write(b)
    w, h, fps, dur = probe(src)
    t = float(spec.get('t') or (min(dur * 0.4, 30.0) if ch == 'mnmb' else min(dur * 0.15, 40.0)))
    vert = inner_vertical(grab(src, t))
    focus = spec.get('focus') or dfocus or [90, 520, 990, 1500]
    thumb = make_thumb(spec, vert, accent, kenh, focus)
    thumb.save(os.path.join(OUT, 'thumb.jpg'), quality=90)
    cover = make_cover(spec, vert, accent, kenh, focus)
    cover.save(os.path.join(OUT, 'cover.jpg'), quality=92)
    if os.environ.get('NO_VIDEO') != '1':
        video_with_cover(src, cover, w, h, fps, dur, os.path.join(OUT, 'out.mp4'))
    print(json.dumps({'channel': ch, 'src': [w, h, round(fps, 2), round(dur, 2)], 't': round(t, 2),
                      'thumb': os.path.getsize(os.path.join(OUT, 'thumb.jpg'))}))


if __name__ == '__main__':
    main()
