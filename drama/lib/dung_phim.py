"""May dung phim DRAMA CONG SO tu cac CLIP (chu chot 04/12/2026).

Moi canh la 1 trong 2 loai:
  * clip: video HeyGen (anh nhan vat + giong -> nhan vat nhep moi, cu dong dau/mat/vai). Am thanh lay tu clip.
  * img (+ voice): anh tinh + giong (canh nguoi ke, canh khong ai noi) -> chuyen dong may Ken Burns.
Sau do: cat theo khung 9:16 (portrait, 1080x1920) hoac 16:9 (landscape), phu de co ten nguoi noi,
tieng dong tu tao (mo/dong cua, buoc chan, dien thoai, tiep giay, nen van phong), nhac theo tinh tiet
(nhac_cam) tu ha khi co loi thoai, the ket "Con tiep". Ra out/out.mp4 (dung.yml tu day len kho).

spec = {style:'drama', format:'portrait'|'landscape', tag, end_note, ambience:'office'|'none',
        shots:[{clip|img, voice?, say, who:'MINH'|'LAN'|'HUONG'|'KE', focus_x?:0..1, move?:'in|out|left|right',
                sfx?:[[giay, 'door_open'|'door_slam'|'steps'|'phone'|'paper'|'whoosh'|'hit', am_luong]], mood?, hold?}]}
Chay: SPEC_JSON='...' python3 kenh/drama/dung_phim.py   (hoac goi tu editor/ksc_svg.py khi style == 'drama')
"""
import json
import os
import re
import subprocess
import sys
import urllib.request
import wave

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'editor'))
OUT = os.environ.get('OUT_DIR', os.path.join(ROOT, 'out'))
SR = 48000
FPS = 30
NAME = {'MINH': ('Minh', '&H00F5C46A&'), 'LAN': ('Lan', '&H00C08CF5&'), 'HUONG': ('Hương', '&H004A5AF0&'), 'KE': ('', '')}


def sh(*a):
    r = subprocess.run(['ffmpeg', '-y', '-v', 'error', *a], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError('ffmpeg: ' + (r.stderr or '')[-400:].replace('\n', ' | '))


def dur(p):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]).decode().strip())


def get(u, p):
    if os.path.exists(u):
        return u
    for k in range(3):
        try:
            req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0 (AVF drama)'})
            with urllib.request.urlopen(req, timeout=180) as r, open(p, 'wb') as f:
                f.write(r.read())
            return p
        except Exception as ex:
            print('tai lai', k, type(ex).__name__)
    raise SystemExit('khong tai duoc ' + u[:80])


# ------------------------------------------------------------------ tieng dong tu tao (khong ban quyen)
def _noise(n, rng):
    return rng.standard_normal(n).astype(np.float32)


def _lp(x, a):          # loc thong thap 1 cuc (a co the la hang so hoac mang theo thoi gian)
    aa = np.broadcast_to(np.asarray(a, np.float64), x.shape)
    y = np.empty(len(x), np.float32); acc = 0.0
    for i in range(len(x)):
        acc += aa[i] * (x[i] - acc); y[i] = acc
    return y


def sfx(kind, rng):
    t = lambda s: np.arange(int(s * SR)) / SR
    if kind == 'door_slam':
        tt = t(0.9)
        boom = np.sin(2 * np.pi * 55 * tt) * np.exp(-tt * 9) * 1.0
        crack = _noise(len(tt), rng) * np.exp(-tt * 40) * 0.6
        rattle = _noise(len(tt), rng) * np.exp(-((tt - 0.12) / 0.08) ** 2) * 0.15
        return boom + _lp(crack, 0.35) + rattle
    if kind == 'door_open':
        tt = t(1.2)
        f = 260 + 140 * np.sin(2 * np.pi * 1.3 * tt)
        creak = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.08 * np.exp(-((tt - 0.5) / 0.35) ** 2)
        latch = _noise(len(tt), rng) * np.exp(-tt * 60) * 0.5
        return _lp(creak + latch, 0.25)
    if kind == 'steps':
        out = np.zeros(int(2.4 * SR), np.float32)
        for k in range(5):
            a = int((0.1 + k * 0.45) * SR); n = int(0.09 * SR); tt = np.arange(n) / SR
            click = (_noise(n, rng) * np.exp(-tt * 70) * 0.5 + np.sin(2 * np.pi * 180 * tt) * np.exp(-tt * 45) * 0.4)
            out[a:a + n] += _lp(click, 0.5) * (0.8 if k % 2 else 1.0)
        return out
    if kind == 'phone':
        out = np.zeros(int(2.6 * SR), np.float32); tt = np.arange(int(0.9 * SR)) / SR
        ring = (np.sin(2 * np.pi * 1400 * tt) + np.sin(2 * np.pi * 1750 * tt)) * 0.12 * (np.sin(2 * np.pi * 20 * tt) > 0)
        for a in (0.0, 1.4):
            i = int(a * SR); out[i:i + len(tt)] += ring
        return out
    if kind == 'paper':
        tt = t(0.6)
        return _lp(_noise(len(tt), rng), 0.6) * 0.25 * np.exp(-((tt - 0.25) / 0.15) ** 2)
    if kind == 'whoosh':
        tt = t(0.8)
        x = _noise(len(tt), rng); env = np.sin(np.pi * tt / 0.8) ** 2
        return (_lp(x, 0.05 + 0.25 * tt / 0.8) * env * 0.9).astype(np.float32)
    if kind == 'hit':          # nhac nhan kich tinh (cu soc)
        tt = t(2.5)
        boom = np.sin(2 * np.pi * 42 * tt) * np.exp(-tt * 1.6) * 0.9
        hi = (np.sin(2 * np.pi * 660 * tt) + np.sin(2 * np.pi * 698 * tt)) * np.exp(-tt * 2.2) * 0.08
        return boom + hi + _lp(_noise(len(tt), rng), 0.2) * np.exp(-tt * 8) * 0.3
    raise ValueError('sfx la: ' + kind)


def ambience(D, kind, rng):
    n = int(D * SR)
    if kind == 'none' or n == 0:
        return np.zeros(n, np.float32)
    x = _lp(_noise(n, rng), 0.02) * 0.6                       # tieng may lanh / phong
    tt = np.arange(n) / SR
    x += np.sin(2 * np.pi * 100 * tt) * 0.01                    # u u dien
    for _ in range(int(D / 6)):                                  # go phim xa xa
        a = int(rng.uniform(0, max(D - 1, 0.1)) * SR); m = int(0.03 * SR)
        x[a:a + m] += _noise(min(m, n - a), rng) * 0.05
    return x * 0.18


def wav_write(p, x):
    x = np.clip(x, -1, 1); y = (np.stack([x, x], 1) * 32000).astype(np.int16)
    with wave.open(p, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(y.tobytes())


# ------------------------------------------------------------------ hinh
def cover_crop(W, H, fx):
    """bieu thuc ffmpeg: phong cho phu khung WxH roi cat theo tam ngang fx (0..1)."""
    return (f"scale='if(gt(a,{W}/{H}),-2,{W})':'if(gt(a,{W}/{H}),{H},-2)',"
            f"crop={W}:{H}:'max(0,min(iw-{W},iw*{fx}-{W}/2))':'(ih-{H})/2',setsar=1")


def seg_clip(k, s, W, H, d):
    src = get(s['clip'], os.path.join(OUT, f'c{k}.mp4'))
    D = dur(src) + float(s.get('hold', 0.15))
    vf = cover_crop(W, H, s.get('focus_x', 0.5)) + f',fps={FPS},tpad=stop_mode=clone:stop_duration={s.get("hold", 0.15)}'
    sh('-i', src, '-vf', vf, '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-t', f'{D:.3f}', d)
    a = os.path.join(OUT, f'a{k}.wav')
    try:
        sh('-i', src, '-vn', '-ar', str(SR), '-ac', '2', '-af', f'apad=whole_dur={D:.3f}', '-t', f'{D:.3f}', a)
    except subprocess.CalledProcessError:
        sh('-f', 'lavfi', '-i', f'anullsrc=r={SR}:cl=stereo', '-t', f'{D:.3f}', a)
    return D, a


def seg_img(k, s, W, H, d):
    src = get(s['img'], os.path.join(OUT, f'i{k}.jpg'))
    a = os.path.join(OUT, f'a{k}.wav')
    if s.get('voice'):
        v = get(s['voice'], os.path.join(OUT, f'v{k}.mp3'))
        D = dur(v) + float(s.get('hold', 0.45)) + 0.25
        sh('-i', v, '-ar', str(SR), '-ac', '2', '-af', f'adelay=250|250,apad=whole_dur={D:.3f}', '-t', f'{D:.3f}', a)
    else:
        D = float(s.get('hold', 2.5))
        sh('-f', 'lavfi', '-i', f'anullsrc=r={SR}:cl=stereo', '-t', f'{D:.3f}', a)
    N = int(round(D * FPS)); mv = s.get('move', 'in'); z0, z1 = (1.0, 1.12) if mv != 'out' else (1.12, 1.0)
    # Ken Burns muot: phong anh to truoc (giam rung) roi zoompan
    zx = {'left': f"(iw-iw/zoom)*(1-on/{N})", 'right': f"(iw-iw/zoom)*on/{N}"}.get(mv, "(iw-iw/zoom)/2")
    zz = f"{z0}+({z1}-{z0})*on/{N}"
    vf = (cover_crop(W, H, s.get('focus_x', 0.5)) + f",scale={W * 3}:{H * 3},zoompan=z='{zz}':x='{zx}':y='(ih-ih/zoom)/2':d={N}:s={W}x{H}:fps={FPS}")
    sh('-loop', '1', '-i', src, '-vf', vf, '-frames:v', str(N), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', d)
    return N / FPS, a


def ass_time(x):
    h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60
    return f'{h}:{m:02d}:{s:05.2f}'


def subtitles(path, events, W, H, portrait):
    fs = 64 if portrait else 54
    mv = 520 if portrait else 70                 # 9:16: tranh vung nut TikTok/Reels phia duoi
    head = (f"[Script Info]\nScriptType: v4.00+\nPlayResX: {W}\nPlayResY: {H}\nWrapStyle: 0\n\n[V4+ Styles]\n"
            "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
            f"Style: Sub,Be Vietnam Pro,{fs},&H00FFFFFF,&H00FFFFFF,&H00101010,&H64000000,1,0,0,0,100,100,0,0,1,5,2,2,70,70,{mv},1\n"
            f"Style: Ke,Be Vietnam Pro,{fs - 6},&H00E6F2FF,&H00FFFFFF,&H00101010,&H64000000,1,1,0,0,100,100,0,0,1,5,2,2,70,70,{mv},1\n"
            f"Style: End,Be Vietnam Pro,{fs + 24},&H0060D0FF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,2,0,1,4,0,5,60,60,0,1\n\n"
            "[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
    lines = []
    for a, b, who, txt, style in events:
        txt = txt.replace('\n', ' ')
        nm, col = NAME.get(who, ('', ''))
        body = (f"{{\\c{col}}}{nm.upper()}{{\\c&H00FFFFFF&}}\\N{txt}" if nm and style == 'Sub' else txt)
        lines.append(f"Dialogue: 0,{ass_time(a)},{ass_time(b)},{style},,0,0,0,,{{\\fad(120,120)}}{body}")
    open(path, 'w', encoding='utf-8').write(head + '\n'.join(lines) + '\n')


def main():
    sp = json.loads(os.environ['SPEC_JSON'])
    os.makedirs(OUT, exist_ok=True)
    portrait = sp.get('format', 'portrait') == 'portrait'
    W, H = (1080, 1920) if portrait else (1920, 1080)
    rng = np.random.default_rng(abs(hash(sp.get('tag', 'drama'))) % 2 ** 32)
    segs, auds, events, starts, t = [], [], [], [], 0.0
    for k, s in enumerate(sp['shots']):
        d = os.path.join(OUT, f's{k}.mp4')
        D, a = seg_clip(k, s, W, H, d) if s.get('clip') else seg_img(k, s, W, H, d)
        segs.append(d); auds.append(a); starts.append(t)
        if s.get('say'):
            events.append((t + 0.1, t + D - 0.05, s.get('who', 'KE'), s['say'], 'Ke' if s.get('who', 'KE') == 'KE' else 'Sub'))
        print(f'canh {k}: {D:.2f}s', 'clip' if s.get('clip') else 'anh')
        t += D
    # the ket "Con tiep"
    END = 2.6
    endv = os.path.join(OUT, 'end.mp4')
    sh('-f', 'lavfi', '-i', f'color=c=black:s={W}x{H}:r={FPS}', '-t', str(END), '-c:v', 'libx264', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', endv)
    enda = os.path.join(OUT, 'end.wav'); sh('-f', 'lavfi', '-i', f'anullsrc=r={SR}:cl=stereo', '-t', str(END), enda)
    events.append((t + 0.2, t + END, 'KE', sp.get('end_note', 'Còn tiếp...'), 'End'))
    segs.append(endv); auds.append(enda); D_all = t + END
    # noi hinh + giong
    lv = os.path.join(OUT, 'lv.txt'); open(lv, 'w').write(''.join(f"file '{x}'\n" for x in segs))
    la = os.path.join(OUT, 'la.txt'); open(la, 'w').write(''.join(f"file '{x}'\n" for x in auds))
    raw = os.path.join(OUT, 'raw.mp4'); sh('-f', 'concat', '-safe', '0', '-i', lv, '-c', 'copy', raw)
    voice = os.path.join(OUT, 'voice.wav'); sh('-f', 'concat', '-safe', '0', '-i', la, '-c', 'copy', voice)
    # tieng dong + nen
    n = int(D_all * SR) + SR
    fx = np.zeros(n, np.float32)
    amb = ambience(D_all, sp.get('ambience', 'office'), rng)
    fx[:len(amb)] += amb
    for k, s in enumerate(sp['shots']):
        for ev in s.get('sfx', []):
            at, kind = float(ev[0]), ev[1]; g = float(ev[2]) if len(ev) > 2 else 0.8
            x = sfx(kind, rng); x = x / max(1e-6, float(np.abs(x).max())) * 0.9 * g; i = int((starts[k] + at) * SR)
            if i < n: fx[i:i + len(x)] += x[:n - i]
    fxw = os.path.join(OUT, 'fx.wav'); wav_write(fxw, fx)
    # nhac theo tinh tiet
    mus = None
    try:
        import nhac_cam
        marks, last = [], None
        for k, s in enumerate(sp['shots']):
            m = s.get('mood') or last or 'mo'
            if m != last: marks.append((starts[k], m)); last = m
        mus = os.path.join(OUT, 'nhac.wav'); nhac_cam.build(mus, marks, D_all)
    except Exception as ex:
        print('khong tao duoc nhac:', type(ex).__name__, ex); mus = None
    ass = os.path.join(OUT, 'sub.ass'); subtitles(ass, events, W, H, portrait)
    ins = ['-i', raw, '-i', voice, '-i', fxw] + (['-i', mus] if mus else [])
    fc = ('[1:a]highpass=f=80,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2[vx];[vx]asplit=2[v][vk];'
          '[2:a]volume=1.0[s];')
    if mus:
        fc += '[3:a]volume=0.16[m0];[m0][vk]sidechaincompress=threshold=0.03:ratio=8:attack=25:release=450[m];[v][s][m]amix=inputs=3:duration=first:normalize=0'
    else:
        fc += '[vk]anullsink;[v][s]amix=inputs=2:duration=first:normalize=0'
    fc += f',afade=t=out:st={D_all - 1.2:.2f}:d=1.2,loudnorm=I=-14:TP=-1.5[a];[0:v]subtitles={ass}:fontsdir=/usr/share/fonts,fade=t=in:st=0:d=0.4[vv]'
    sh(*ins, '-filter_complex', fc, '-map', '[vv]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20',
       '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', '-t', f'{D_all:.2f}', os.path.join(OUT, 'out.mp4'))
    print('ok', round(D_all, 2), 'frames', int(D_all * FPS), 'canh', len(sp['shots']))


if __name__ == '__main__':
    try:
        main()
    except BaseException as ex:
        import traceback
        tb = traceback.format_exc().replace('\n', ' | ')
        print('::error::drama ' + type(ex).__name__ + ': ' + str(ex)[:600].replace('\n', ' | '))
        print('::error::trace ' + tb[-900:])
        sys.exit(1)
