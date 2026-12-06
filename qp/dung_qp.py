"""Chiến Sử Ký – CLIP QUỐC PHÒNG (chép 06/12/2026 sang repo nhat323/avf-ent từ bản 05/12, bám mẫu T-1 chủ duyệt 02/12).
CLIP THẬT kênh chính thống + giọng Vbee Mạnh Dũng đọc LIỀN cả bài (chỉ chuẩn hoá khoảng nghỉ) + chữ kick/big, 1080x1920.
Chạy trên GitHub Actions (.github/workflows/qp.yml) -> release ent-<job> (out.mp4 + qc.jpg). KHÔNG dựng trên VPS.
SPEC_JSON (đường dẫn file hoặc chuỗi JSON) = {
  "title": "XE TĂNG T-1", "sub": "\"Made in Việt Nam\"", "credit": "QPVN",
  "clips":  [{"url": "<facebook/vnanet/mp4/m3u8>", "referer": ""}],
  "voice":  "<mp3 Vbee W88 đọc LIỀN cả bài>", "sentences": [15, 16, ...],      # số âm tiết từng câu (= số cảnh)
  "scenes": [{"clip": 0, "ss": 2.3, "crop": [x,y,w,h] (tuỳ chọn), "cy": 0.5, "kick": "…", "big": "…\\n…"}]   # = số câu
}
Soi nguồn: {"mode":"xem","clips":[…]} -> log 'clip i WxH dai' + qc.jpg lưới khung 2 s/khung có giờ.
Chặn nguồn mờ: cạnh ngắn < 720 px -> dừng 'NGUON MO' (trừ "cho_mo": true).
Log soát nhịp: 'giong lien … het cau', 'cuts', 'canh i …', 'ok'."""
import json, os, re, subprocess, sys, urllib.request
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
OUT = 'out'; SEG = os.path.join(OUT, 'seg'); os.makedirs(SEG, exist_ok=True)
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'
VANG, DO = (245, 197, 66), (200, 30, 30)
PW, PH, PY = 1080, 680, 545


def font(names, size, var=None):
    dirs = [os.path.expanduser('~/.local/share/fonts'), os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts'),
            '/usr/share/fonts/truetype/dejavu']
    for n in names:
        for d in dirs:
            p = os.path.join(d, n)
            if os.path.exists(p):
                f = ImageFont.truetype(p, size)
                if var:
                    try: f.set_variation_by_name(var)
                    except Exception: pass
                return f
    return ImageFont.truetype('DejaVuSans-Bold.ttf', size)


F_TITLE = font(['Bitter[wght].ttf', 'BeVietnamPro-ExtraBold.ttf'], 76, 'Black')
F_SUB = font(['Roboto[wdth,wght].ttf', 'BeVietnamPro-ExtraBold.ttf'], 40, 'Bold')
F_BRAND = font(['Bitter[wght].ttf', 'BeVietnamPro-ExtraBold.ttf'], 34, 'Bold')
F_KICK = font(['Roboto[wdth,wght].ttf', 'BeVietnamPro-ExtraBold.ttf'], 40, 'Bold')
F_BIG = font(['Bitter[wght].ttf', 'BeVietnamPro-ExtraBold.ttf'], 62, 'ExtraBold')
F_SMALL = font(['Roboto[wdth,wght].ttf', 'BeVietnamPro-ExtraBold.ttf'], 28, 'Medium')


def run(c): subprocess.check_call(c)


def dur(p):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p],
                                capture_output=True, text=True).stdout.strip() or 0)


def wh(p):
    o = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height',
                        '-of', 'csv=p=0', p], capture_output=True, text=True).stdout.strip()
    w0, h0 = [int(x) for x in o.split(',')[:2]]
    return w0, h0


def get(url, dst, ref=''):
    for k in range(3):
        try:
            h = {'User-Agent': UA}
            if ref: h['Referer'] = ref
            with urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=180) as r: open(dst, 'wb').write(r.read())
            return dst
        except Exception as ex: print('tai loi', k, type(ex).__name__, url[:90], flush=True)
    return None


def tai_clip(c, i):
    u, ref = c['url'], c.get('referer', '')
    src = os.path.join(OUT, f'src{i}.mp4')
    if os.path.exists(u): return u
    if re.search(r'\.mp4(\?|$)', u) and get(u, src, ref): return src
    if re.search(r'\.m3u8(\?|$)', u):
        hd = ['-headers', f'Referer: {ref}\r\n'] if ref else []
        run(['ffmpeg', '-y', '-v', 'error', '-user_agent', UA] + hd + ['-i', u, '-c', 'copy', src]); return src
    subprocess.run(['yt-dlp', '-q', '--no-warnings', '-f', 'bv*[height<=2160]+ba/bv*/b', '-S', 'res,br',
                    '--merge-output-format', 'mp4', '-o', src, u], timeout=420, check=True)
    return src


def giong_lien(url, syl):
    """CHỦ DUYỆT 02/12 18:47: Vbee đọc LIỀN 1 lần cả bài; chỉ chuẩn hoá khoảng lặng: dấu phẩy ~0,2 s, hết câu ~0,46 s.
    Hết câu = khoảng lặng gần mốc ước theo tỷ lệ âm tiết (syl = số âm tiết từng câu). Trả voice.wav, cuts."""
    COMMA, STOP, EDGE = 0.12, 0.38, 0.04
    src = os.path.join(SEG, 'g.mp3')
    if not get(url, src): sys.exit('khong tai duoc giong')
    raw = os.path.join(SEG, 'g_raw.wav'); run(['ffmpeg', '-y', '-v', 'error', '-i', src, '-ar', '44100', '-ac', '1', raw])
    T = dur(raw)
    o = subprocess.run(['ffmpeg', '-i', raw, '-af', 'silencedetect=noise=-40dB:d=0.12', '-f', 'null', '-'], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', o)]
    en = [float(m) for m in re.findall(r'silence_end: ([\d.]+)', o)]
    sil = [(a, b) for a, b in zip(st, en) if a > 0.05 and b < T - 0.05]
    head = en[0] if st and st[0] <= 0.05 and en else 0.0
    tail = st[-1] if len(st) > len(en) or (st and en and en[-1] >= T - 0.05) else T
    speech = (tail - head) - sum(b - a for a, b in sil)
    acc, c = [], 0
    for n in syl[:-1]:
        c += n; acc.append(c / sum(syl) * speech)

    def t_goc(x):
        t = head; left = x
        for a, b in sil:
            if a - t >= left: return t + left
            left -= (a - t); t = b
        return t + left
    stops = set()
    for x in acc:
        tg = t_goc(x); cand = [i for i in range(len(sil)) if i not in stops]
        if cand: stops.add(min(cand, key=lambda k: abs((sil[k][0] + sil[k][1]) / 2 - tg)))
    parts, t0, newt, cuts = [], head, 0.0, [0.0]
    for i, (a, b) in enumerate(sil + [(tail, None)]):
        sa, sb = max(0, t0 - EDGE), min(T, a + EDGE)
        parts.append(('a', sa, sb)); newt += sb - sa
        if b is None: break
        gp = min(STOP if i in stops else COMMA, b - a)
        if i in stops: cuts.append(round(newt + gp / 2, 2))
        parts.append(('z', gp)); newt += gp; t0 = b
    fl, lab = [], []
    for k, p in enumerate(parts):
        fl.append(f'[0:a]atrim={p[1]:.3f}:{p[2]:.3f},asetpts=PTS-STARTPTS[p{k}]' if p[0] == 'a'
                  else f'anullsrc=r=44100:cl=mono,atrim=0:{p[1]:.3f}[p{k}]')
        lab.append(f'[p{k}]')
    v = os.path.join(SEG, 'voice.wav')
    run(['ffmpeg', '-y', '-v', 'error', '-i', raw, '-filter_complex', ';'.join(fl) + ';' + ''.join(lab) + f'concat=n={len(lab)}:v=0:a=1[o]',
         '-map', '[o]', '-c:a', 'pcm_s16le', v])
    cuts.append(round(dur(v) + 0.8, 2))
    print('giong lien: goc', round(T, 2), 's, lang', len(sil), ', het cau', len(stops), sorted(stops), ', am_tiet/giay',
          round(sum(syl) / max(1, speech), 2), flush=True)
    print('cuts', cuts, flush=True)
    return v, cuts


def xem(sp):
    """Soi nguồn: in WxH + bảng định dạng, lưới khung 2 s/khung có giờ -> qc.jpg; out.mp4 = 3 s đầu clip 0."""
    srcs, info = [], []
    for i, c in enumerate(sp['clips']):
        if not os.path.exists(c['url']) and not re.search(r'\.(mp4|m3u8)(\?|$)', c['url']):
            print(subprocess.run(['yt-dlp', '-F', '--no-warnings', c['url']], capture_output=True, text=True).stdout[-2500:], flush=True)
        p = tai_clip(c, i); srcs.append(p); w0, h0 = wh(p); info.append((w0, h0, dur(p)))
        print('clip', i, f'{w0}x{h0}', 'dai', round(info[-1][2], 1), flush=True)
        run(['ffmpeg', '-y', '-v', 'error', '-i', p, '-vf', "fps=1/2,scale=320:-2,drawtext=text='%{pts\\:hms}':x=4:y=4:fontsize=18:fontcolor=yellow:box=1:boxcolor=black@0.6,tile=6x6:padding=3:color=white",
             '-frames:v', '1', '-q:v', '3', os.path.join(OUT, f'xem{i}.jpg')])
    ims = [Image.open(os.path.join(OUT, f'xem{i}.jpg')).convert('RGB') for i in range(len(srcs))]
    ims = [im.resize((1200, int(im.height * 1200 / im.width))) for im in ims]
    sh = Image.new('RGB', (1200, sum(im.height + 40 for im in ims)), (255, 255, 255)); y = 0; dq = ImageDraw.Draw(sh)
    for i, im in enumerate(ims):
        dq.text((10, y + 5), f'CLIP {i}  {info[i][0]}x{info[i][1]}  {info[i][2]:.0f}s', font=F_SMALL, fill=(200, 0, 0)); sh.paste(im, (0, y + 40)); y += im.height + 40
    sh.save(os.path.join(OUT, 'qc.jpg'), quality=80)
    run(['ffmpeg', '-y', '-v', 'error', '-i', srcs[0], '-t', '3', '-c:v', 'libx264', '-an', os.path.join(OUT, 'out.mp4')])
    print('ok xem', flush=True)


def lop_chu(sp):
    tl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(tl)
    d.text((W // 2, 330), sp['title'], font=F_TITLE, fill=VANG, anchor='mm', stroke_width=5, stroke_fill=(0, 0, 0))
    if sp.get('sub'): d.text((W // 2, 425), sp['sub'], font=F_SUB, fill=(255, 255, 255), anchor='mm', stroke_width=3, stroke_fill=(0, 0, 0))
    d.rounded_rectangle((330, 470, 750, 520), radius=24, fill=DO)
    d.text((W // 2, 495), 'CHIẾN SỬ KÝ', font=F_BRAND, fill=(255, 255, 255), anchor='mm')
    d.rectangle((0, PY - 6, W, PY - 1), fill=VANG); d.rectangle((0, PY + PH, W, PY + PH + 5), fill=VANG)
    d.text((W - 40, PY + PH - 18), 'Nguồn: ' + sp.get('credit', 'QPVN'), font=F_SMALL, fill=(255, 255, 255), anchor='rs',
           stroke_width=2, stroke_fill=(0, 0, 0))
    tb = d.textbbox((W // 2, 330), sp['title'], font=F_TITLE, anchor='mm')
    if tb[0] < 40 or tb[2] > W - 40: print('CANH BAO tieu de qua dai', tb, flush=True)
    return tl


def the_chu(tl, s, i):
    im = tl.copy(); dl = ImageDraw.Draw(im); yk = PY + PH + 50
    dl.text((W // 2, yk), s.get('kick', ''), font=F_KICK, fill=VANG, anchor='mm', stroke_width=3, stroke_fill=(0, 0, 0))
    dl.multiline_text((W // 2, yk + 38), s.get('big', ''), font=F_BIG, fill=(255, 255, 255), anchor='ma', align='center',
                      stroke_width=4, stroke_fill=(0, 0, 0), spacing=10)
    bb = dl.multiline_textbbox((W // 2, yk + 38), s.get('big', ''), font=F_BIG, anchor='ma', spacing=10)
    if bb[3] > 1462 or bb[0] < 70 or bb[2] > 1010: print('CANH BAO the', i, 'ra ngoai vung an toan', bb, flush=True)
    png = os.path.join(SEG, f'c{i}.png'); im.save(png); return png


def main():
    s = os.environ.get('SPEC_JSON') or (sys.argv[1] if len(sys.argv) > 1 else '')
    if s and os.path.exists(s): s = open(s, encoding='utf-8').read()
    sp = json.loads(s)
    if isinstance(sp, str): sp = json.loads(sp)
    if sp.get('mode') == 'xem': return xem(sp)
    if sp.get('mode') == 'don': sys.exit('mode "don" chu da bo (02/12 23:41) - dung dang T-1 co chu')
    sc = sp['scenes']; syl = [int(x) for x in sp['sentences']]
    if len(sc) != len(syl): sys.exit(f'so canh {len(sc)} khac so cau {len(syl)}')
    srcs, info = [], []
    for i, c in enumerate(sp['clips']):
        p = tai_clip(c, i); srcs.append(p); w0, h0 = wh(p); info.append((w0, h0, dur(p)))
        print('clip', i, f'{w0}x{h0}', 'dai', round(info[-1][2], 1), flush=True)
        if min(w0, h0) < 720 and not sp.get('cho_mo'): sys.exit(f'NGUON MO: clip {i} chi {w0}x{h0} (<720p) - chu yeu cau nguon chat luong, doi clip khac')
    voice, cuts = giong_lien(sp['voice'], syl)
    if len(cuts) - 1 != len(sc): print('CANH BAO lech cau: cuts', len(cuts) - 1, 'canh', len(sc), flush=True)
    while len(cuts) - 1 < len(sc):  # thiếu chỗ hết câu -> chẻ đều cảnh dài nhất
        k = max(range(len(cuts) - 1), key=lambda j: cuts[j + 1] - cuts[j]); cuts.insert(k + 1, round((cuts[k] + cuts[k + 1]) / 2, 2))
    total = cuts[len(sc)]
    tl = lop_chu(sp); parts = []
    for i, s in enumerate(sc):
        t0 = cuts[i]; du = cuts[i + 1] - cuts[i]
        ci = int(s.get('clip', 0)); src = srcs[ci]; w0, h0, L = info[ci]
        if s.get('crop'):
            x, y, w, h = [int(v) for v in s['crop']]; w = min(w, w0 - x); h = min(h, h0 - y)
        else:
            asp = PW / PH
            if w0 / h0 > asp: h = h0; w = int(h0 * asp); x = int(min(max(0, s.get('cx', 0.5) * w0 - w / 2), w0 - w)); y = 0
            else: w = w0; h = int(w0 / asp); x = 0; y = int(min(max(0, s.get('cy', 0.5) * h0 - h / 2), h0 - h))
        if w < 1000: print('CANH BAO canh', i, 'vung cat hep', w, 'px (nen >= 1000)', flush=True)
        ss = float(s.get('ss', 0))
        if L and ss + du > L: ss = max(0.0, L - du - 0.05)
        png = the_chu(tl, s, i)
        vf = (f'[0:v]crop={w}:{h}:{x}:{y},split[a][b];'
              f'[a]scale=270:480:force_original_aspect_ratio=increase,crop=270:480,boxblur=8:2,eq=brightness=-0.3,scale={W}:{H}[bg];'
              f'[b]scale={PW}:{PH}:force_original_aspect_ratio=increase:flags=lanczos,crop={PW}:{PH}[fg];'
              f'[bg][fg]overlay=0:{PY},fps={FPS}[m];[m][1:v]overlay=0:0,'
              f"drawbox=x=0:y={PY + PH}:w='iw*(t+{t0:.3f})/{total:.2f}':h=6:color=0xC81E1E:t=fill,setsar=1,format=yuv420p[v]")
        o = os.path.join(SEG, f's{i}.mp4')
        run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{ss:.2f}', '-t', f'{du:.3f}', '-i', src, '-i', png, '-filter_complex', vf,
             '-map', '[v]', '-an', '-r', str(FPS), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', o])
        parts.append(o); print('canh', i, 'clip', ci, 'ss', round(ss, 2), 'dai', round(du, 2), 'vung', [x, y, w, h], flush=True)
    lst = os.path.join(SEG, 'list.txt'); open(lst, 'w').write(''.join(f"file '{os.path.basename(p)}'\n" for p in parts))
    run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-i', voice, '-filter_complex',
         f'anoisesrc=c=brown:a=0.05:d={total:.2f},lowpass=f=140,volume=0.5[bed];[1:a]apad,atrim=0:{total:.2f}[vv];'
         f'[vv][bed]amix=inputs=2:duration=first:normalize=0,afade=t=out:st={total - 1:.2f}:d=1[ao]',
         '-map', '0:v', '-map', '[ao]', '-t', f'{total:.2f}', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k',
         '-movflags', '+faststart', os.path.join(OUT, 'out.mp4')])
    # qc.jpg: 1 khung giữa mỗi cảnh (đúng thứ tự câu)
    mids = [(cuts[i] + cuts[i + 1]) / 2 for i in range(len(sc))]
    for k, t in enumerate(mids):
        run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{t:.2f}', '-i', os.path.join(OUT, 'out.mp4'), '-frames:v', '1',
             '-vf', 'scale=270:480', os.path.join(SEG, f'q{k:02d}.jpg')])
    cols = 5; rows = (len(mids) + cols - 1) // cols
    sh = Image.new('RGB', (cols * 276, rows * 486), (255, 255, 255))
    for k in range(len(mids)): sh.paste(Image.open(os.path.join(SEG, f'q{k:02d}.jpg')), ((k % cols) * 276 + 3, (k // cols) * 486 + 3))
    sh.save(os.path.join(OUT, 'qc.jpg'), quality=85)
    print('ok', total, 'giay', len(sc), 'canh', flush=True)


if __name__ == '__main__':
    main()
