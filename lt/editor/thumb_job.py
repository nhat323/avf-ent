"""Dung ANH BIA tu video da xong (moi kenh, 27/11). Chay trong ent.yml kind=thumb.
SPEC_JSON: {"channel","video_url","text"?,"hl"?,"badge"?,"sub"?,"cap"?,"band"?:[y0,y1],"t"?:giay}
- Lay cac khung ngay SAU moi lan chuyen canh (luc chu/phu de chua kip hien), chi giu dai giua (band) - bo chu khoa o tren va phu de o duoi.
- Cham diem do net + mau + do sang, chon khung tot nhat trong 10%-85% thoi luong.
- Thieu chu bia thi tu rut tu caption (dong 1, cat theo dau – : , .), badge tu "Phần n/m".
Ra out/thumb.jpg (< 2 MB, 1080x1920) + out/thumb.json (khung da chon)
+ out/out.mp4 = video goc co ANH BIA o khung dau tien (1 khung) de TikTok/Facebook tu lay lam bia (chu chot 27/11)."""
import json
import os
import re
import subprocess
import sys
import urllib.request

import numpy as np
from PIL import Image, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from thumb import make_thumb  # noqa: E402
import ngat  # noqa: E402

OUT = 'out'
# 28/11 22:29 chu chot: MOI KENH lay khung dau video (da co hook tu khung 0) lam anh bia, khong ve/chen bia them
BIA_SAN = None   # None = tat ca kenh
# dai hinh "sach" (khong chu) cua tung loai video, toa do tren khung 1080x1920
BAND = {'mnmb': (880, 1480), 'cd': (520, 1080), 'cck': (430, 1300), 'lt': (430, 1300), 'ksc': (430, 1300),
        'war': (440, 1150)}


def dur(p):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]).decode().strip())


def cuts(p, d):
    """moc chuyen canh (giay)"""
    try:
        r = subprocess.run(['ffmpeg', '-hide_banner', '-i', p, '-vf', "select='gt(scene,0.28)',showinfo", '-an', '-f', 'null', '-'],
                           capture_output=True, text=True, timeout=600)
        ts = [float(x) for x in re.findall(r'pts_time:([\d.]+)', r.stderr)]
    except Exception:
        ts = []
    if len(ts) < 4: ts = list(np.arange(d * 0.1, d * 0.85, 2.0))
    return ts


def frame(p, t):
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-ss', '%.3f' % t, '-i', p, '-frames:v', '1', '-vf', 'scale=1080:1920',
                                   '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'])
    return Image.frombytes('RGB', (1080, 1920), raw)


def score(im):
    a = np.asarray(im.convert('L').resize((270, int(270 * im.height / im.width))), np.float32)
    lap = np.asarray(im.convert('L').resize((270, int(270 * im.height / im.width))).filter(ImageFilter.FIND_EDGES), np.float32)
    c = np.asarray(im.resize((90, int(90 * im.height / im.width))), np.float32)
    col = np.std(c[..., 0] - c[..., 1]) + np.std(0.5 * (c[..., 0] + c[..., 1]) - c[..., 2])
    br = a.mean()
    pen = 0.35 if br < 35 else (0.6 if br > 225 else 1.0)
    return (lap.std() + 0.6 * col) * pen


def tu_cap(cap, name=''):
    l1 = (cap or name or '').split('\n')[0]
    l1 = re.sub(r'#\S+', '', l1)
    l1 = re.sub(r'[\U0001F000-\U0001FFFF☀-➿]', '', l1).strip()
    m = re.search(r'[Pp]hần\s*(\d+\s*/\s*\d+)', l1)
    badge = ('PHẦN ' + m.group(1).replace(' ', '')) if m else ''
    head = re.split(r'\s[–-]\s|:|\||[.?!,]', l1)[0].strip()
    ws = head.split()
    if len(ws) > 6: head = ' '.join(ws[:5]) + '…'
    return head, badge


def main():
    sp = json.loads(os.environ.get('SPEC_JSON') or open(sys.argv[1]).read())
    ch = sp.get('channel', '')
    os.makedirs(OUT, exist_ok=True)
    vp = os.path.join(OUT, 'src.mp4')
    src = sp.get('video_url') or ''
    if src.startswith('http'):
        urllib.request.urlretrieve(src, vp)
    else:
        vp = src
    d = dur(vp)
    wh = subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', vp]).decode().strip().split(',')
    if int(wh[0]) > int(wh[1]) or sp.get('ngang'):
        # 02/12 chu chot: video DAI (ngang 16:9) -> anh bia 1280x720 rieng (thumb169), khong lay khung dau doc
        import shutil, thumb169
        raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-ss', '%.2f' % (d * 0.3), '-i', vp, '-frames:v', '1', '-f', 'image2pipe', '-vcodec', 'png', '-'])
        import io; fr = Image.open(io.BytesIO(raw))
        thumb169.tu_spec(sp, vp_frame=fr, out=os.path.join(OUT, 'thumb.jpg'))
        json.dump({'ngang': True, 'text': sp.get('text')}, open(os.path.join(OUT, 'thumb.json'), 'w'), ensure_ascii=False)
        shutil.copyfile(vp, os.path.join(OUT, 'out.mp4'))
        print('anh bia NGANG 1280x720 -', sp.get('text')); return
    if (BIA_SAN is None or ch in BIA_SAN) and sp.get('t') is None and not sp.get('ve_bia'):
        # 28/11 chu chot: kenh da co ANH BIA + HOOK ngay khung dau -> lay luon khung 0,05 s lam bia, khong ve them, khong chen bia vao video
        frame(vp, 0.05).save(os.path.join(OUT, 'thumb.jpg'), quality=90)
        json.dump({'t': 0.05, 'bia_san': True}, open(os.path.join(OUT, 'thumb.json'), 'w'))
        import shutil; shutil.copyfile(vp, os.path.join(OUT, 'out.mp4'))
        print('anh bia: lay khung dau 0,05 s'); return
    y0, y1 = sp.get('band') or BAND.get(ch, (430, 1300))
    if sp.get('t') is not None:
        ts = [float(sp['t'])]
    else:
        off = 0.7 if ch == 'cd' else 0.12   # Chuyen Dem: tranh khung nhieu VHS ngay luc chuyen canh
        ts = [t + off for t in cuts(vp, d) if d * 0.10 <= t <= d * 0.85]
        if len(ts) > 24: ts = ts[::max(1, len(ts) // 24)]
    best = None
    for t in ts:
        try: im = frame(vp, min(t, d - 0.2)).crop((0, y0, 1080, y1))
        except Exception: continue
        sc = score(im)
        if best is None or sc > best[0]: best = (sc, t, im)
    if best is None: sys.exit('khong lay duoc khung hinh')
    text, hl, badge, sub = sp.get('text'), sp.get('hl', ''), sp.get('badge'), sp.get('sub', '')
    if not text or badge is None:
        h2, b2 = tu_cap(sp.get('cap', ''), sp.get('name', ''))
        text = text or h2; badge = b2 if badge is None else badge
    text = ngat.nfc(text)
    make_thumb(best[2], ch, text, hl, badge or '', sub, os.path.join(OUT, 'thumb.jpg'))
    json.dump({'t': round(best[1], 2), 'score': round(float(best[0]), 1), 'text': text, 'badge': badge, 'n': len(ts)},
              open(os.path.join(OUT, 'thumb.json'), 'w'), ensure_ascii=False)
    print('anh bia: khung', round(best[1], 2), 's /', len(ts), 'khung thu -', text)
    try:
        ghep_bia(vp, os.path.join(OUT, 'thumb.jpg'), os.path.join(OUT, 'out.mp4'))
    except Exception as e:
        print('khong ghep duoc bia vao video:', str(e)[:200])


def ghep_bia(vp, img, out, giay=None):
    """Chen anh bia lam cac KHUNG DAU (mac dinh 1 khung; giay=0.2 -> giu bia 0,2 s) roi noi video goc; tieng day lui dung bay nhieu."""
    r = subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=r_frame_rate,width,height',
                                 '-of', 'csv=p=0', vp]).decode().strip().split(',')
    w, h = int(r[0]), int(r[1]); a, b = r[2].split('/'); fps = float(a) / float(b or 1)
    n = max(1, round((giay or 0) * fps)); one = n / fps
    mr = int(max(800, min(3000, 42e6 * 8 / 1000 / max(dur(vp), 1) - 200)))   # kho chi nhan ~50MB: chia bitrate theo do dai
    has_a = bool(subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'a', '-show_entries', 'stream=index', '-of', 'csv=p=0', vp]).strip())
    fc = ('[1:v]scale=%d:%d:force_original_aspect_ratio=increase,crop=%d:%d,setsar=1,fps=%s,format=yuv420p,trim=end_frame=%d[c];'
          '[0:v]setsar=1,format=yuv420p[v];[c][v]concat=n=2:v=1:a=0[vo]') % (w, h, w, h, r[2], n)
    cmd = ['ffmpeg', '-v', 'error', '-y', '-i', vp, '-loop', '1', '-t', '%.4f' % (one + 2.0 / fps), '-i', img, '-filter_complex']
    if has_a:
        fc += ';[0:a]adelay=%d:all=1[ao]' % round(one * 1000)
        cmd += [fc, '-map', '[vo]', '-map', '[ao]', '-c:a', 'aac', '-b:a', '192k']
    else:
        cmd += [fc, '-map', '[vo]']
    cmd += ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-maxrate', '%dk' % mr, '-bufsize', '%dk' % (2 * mr), '-movflags', '+faststart', out]   # kho chi nhan ~50MB
    subprocess.run(cmd, check=True)
    print('video co bia khung dau:', out, round(one, 3), 's')



def _x264_params(vp):
    """Doc chuoi tuy chon x264 ghi trong video goc -> x264-params de doan bia co SPS/PPS giong het."""
    b = open(vp, 'rb').read(600000)
    m = re.search(rb'options: ([^\x00]+)', b)
    if not m: return None
    kv = dict(x.split('=', 1) for x in m.group(1).decode('latin1').split() if '=' in x)
    skip = {'threads', 'lookahead_threads', 'sliced_threads', 'rc', 'mbtree', 'crf', 'qcomp', 'qpmin', 'qpmax', 'qpstep', 'ip_ratio', 'aq',
            'rc_lookahead', 'keyint', 'keyint_min', 'scenecut', 'intra_refresh', 'stats', 'qp', 'bitrate', 'ratetol', 'vbv_maxrate',
            'vbv_bufsize', 'nal_hrd', 'filler', 'crf_max', 'pb_ratio', 'decimate', 'interlaced', 'bluray_compat', 'constrained_intra',
            'open_gop', 'chroma_qp_offset', 'cqm', 'analyse'}
    out = []
    for k, v in kv.items():
        if k in skip: continue
        if k == 'deblock':
            a = v.split(':'); out.append('deblock=%s,%s' % (a[1], a[2]) if a[0] == '1' else 'no-deblock=1'); continue
        if k == 'psy_rd': out.append('psy-rd=' + v.replace(':', ',')); continue
        if k == 'deadzone': out.append('deadzone-inter=%s:deadzone-intra=%s' % tuple(v.split(','))); continue
        if ':' in v or ',' in v: continue
        out.append('%s=%s' % (k.replace('_', '-'), v))
    return ':'.join(out)


def _hdr(vp):
    """SPS/PPS cua khung dau (de so sanh)."""
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', vp, '-c:v', 'copy', '-an', '-bsf:v', 'trace_headers', '-frames:v', '1', '-f', 'null', '-'],
                       capture_output=True, text=True)
    L, on = [], False
    for ln in r.stderr.splitlines():
        if 'trace_headers' not in ln: continue
        t = re.sub(r'^\[[^]]*\]\s*', '', ln)
        if 'Sequence Parameter Set' in t or 'Picture Parameter Set' in t: on = True
        elif 'Slice' in t or 'Supplemental' in t or 'bytes, key frame' in t: on = False
        if on: L.append(' '.join(t.split()[1:]))
    return L


def noi_bia(vp, img, out, giay=0.2):
    """30/11 chu chot: KHONG nen lai video goc. Dung rieng doan bia (giay s) dung thong so ma hoa cua video goc
    (cung SPS/PPS) roi noi thang (-c copy). Khong khop duoc thi tra False de dung cach cu."""
    try:
        P = _x264_params(vp)
        if not P: print('noi_bia: video goc khong phai x264'); return False
        st = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-show_streams', '-of', 'json', vp]))['streams']
        v = next(x for x in st if x['codec_type'] == 'video'); a = next((x for x in st if x['codec_type'] == 'audio'), None)
        if v.get('codec_name') != 'h264' or v.get('pix_fmt') != 'yuv420p': return False
        w, h = int(v['width']), int(v['height']); fr = v['r_frame_rate']; na, nb = fr.split('/'); fps = float(na) / float(nb or 1)
        tb = v.get('time_base', '1/15360').split('/')[1]
        H0 = _hdr(vp)
        g = lambda key: next((int(x.split('=')[-1]) for x in H0 if x.startswith(key + ' ')), None)
        prof = {66: 'baseline', 77: 'main', 100: 'high'}.get(g('profile_idc'))
        lev = g('level_idc'); qp = 26 + (g('pic_init_qp_minus26') or 0)
        if not prof or not lev: return False
        n = max(1, round(giay * fps)); d = n / fps
        cov = out + '.bia.mp4'
        cmd = ['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-i', img]
        if a: cmd += ['-f', 'lavfi', '-i', 'anullsrc=r=%s:cl=%s' % (a['sample_rate'], 'mono' if int(a.get('channels', 2)) == 1 else 'stereo')]
        cmd += ['-t', '%.4f' % d, '-vf', 'scale=%d:%d:force_original_aspect_ratio=increase,crop=%d:%d,setsar=0,fps=%s,scale=out_range=tv,format=yuv420p,setparams=range=tv:color_primaries=unknown:color_trc=unknown:colorspace=unknown' % (w, h, w, h, fr),
                '-c:v', 'libx264', '-preset', 'veryfast', '-crf', str(qp), '-profile:v', prof, '-level', '%.1f' % (lev / 10.0), '-x264-params', P + ':fullrange=off:colorprim=undef:transfer=undef:colormatrix=undef:chromaloc=0',
                '-color_primaries', 'unknown', '-color_trc', 'unknown', '-colorspace', 'unknown', '-chroma_sample_location', 'unspecified',
                '-color_range', 'unknown', '-video_track_timescale', tb]
        if a: cmd += ['-c:a', 'aac', '-b:a', str(int(a.get('bit_rate') or 160000)), '-ar', str(a['sample_rate']), '-shortest']
        cmd += [cov]
        subprocess.run(cmd, check=True)
        H1 = _hdr(cov)
        if H1 != H0:
            import difflib
            print('noi_bia: SPS/PPS khong khop, dung cach cu'); print('\n'.join(list(difflib.unified_diff(H0, H1, lineterm='', n=0))[:30])); return False
        lst = out + '.txt'
        open(lst, 'w').write("file '%s'\nfile '%s'\n" % (os.path.abspath(cov), os.path.abspath(vp)))
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', '-movflags', '+faststart', out], check=True)
        e = subprocess.run(['ffmpeg', '-v', 'error', '-i', out, '-f', 'null', '-'], capture_output=True, text=True).stderr.strip()
        if e: print('noi_bia: giai ma loi, dung cach cu:', e[:200]); return False
        print('video co bia dau (noi thang, khong nen lai):', out, round(d, 3), 's')
        return True
    except Exception as ex:
        print('noi_bia: loi', str(ex)[:200]); return False

if __name__ == '__main__':
    main()
