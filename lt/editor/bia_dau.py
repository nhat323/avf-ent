"""Chen ANH BIA lam khung dau video ngay luc dung (chu chot 27/11: TikTok/Facebook tu lay khung dau lam bia).
Dung cho video KHONG di qua W102 (W102 chi lam cho mnmb/cd/cck/war/lt sau khi len YouTube):
- bantin (ban tin vang 5 page): chu bia lay spec.thumb {text,hl,sub} neu co, khong thi rut tu headline (cum co con so).
- ksc/cck/lt/csk (dung.yml), mnmb2, dem (ent.yml): chu bia = spec.thumb hoac hook; kenh theo tien to job (env JOB).
30/11 chu chot: bia giu 0 -> 0,2 s (giay 0,1 la bia) cho TAT CA kenh.
Cach goi: python3 bia_dau.py <kind> [video=out/out.mp4]  (SPEC_JSON trong env).
Video goc doi ten thanh out/goc.mp4; loi thi giu nguyen video goc (khong bao gio lam hong ban dung)."""
import json
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import thumb  # noqa: E402
import thumb_job as TJ  # noqa: E402


def cum_so(headline):
    """Lay cum ngan co con so trong headline (uu tien cum noi lo/lai/tang/giam), toi da 7 chu."""
    h = re.sub(r'\s+', ' ', str(headline).replace('\n', ' ')).strip().rstrip('…. ')
    parts = [p.strip() for p in re.split(r'[,.:;–|]\s|\s-\s', h) if p.strip()]
    parts = [re.sub(r'^(SÁNG|TRƯA|CHIỀU|TỐI|ĐÊM|HÔM)\s+(NAY|QUA)\s+', '', p, flags=re.I) for p in parts]
    KW = re.compile(r'MẤT|LỖ|HỤT|LỜI|LÃI|TĂNG|GIẢM|RƠI|BẬT|THỦNG|VỌT', re.I)
    co_so = [p for p in parts if re.search(r'\d', p)]
    if co_so:
        t = sorted(co_so, key=lambda p: (not KW.search(p), len(p.split())))[0]
    else:
        t = parts[0] if parts else h
    ws = t.split()[:7]
    while len(ws) > 2 and ws[-1].upper() in ('RỒI', 'VÀ', 'NHƯNG', 'MÀ', 'THÌ', 'CỦA', 'LÀ', 'CHO', 'ĐỂ', 'VỚI'):
        ws.pop()
    return ' '.join(ws)


KENH_JOB = (('cck-', 'cck'), ('lt-', 'lt'), ('csk-', 'war'), ('mxct-', 'war'), ('war-', 'war'), ('ksc-', 'ksc'),
            ('dem-', 'cd'), ('mnmb', 'mnmb'))


def chu_ngan(t, n=7):
    t = re.sub(r'\s+', ' ', str(t or '').replace('|', ' ')).strip().rstrip('.…!?')
    ws = t.split()
    return ' '.join(ws[:n])


def main():
    kind = sys.argv[1] if len(sys.argv) > 1 else ''
    vp = sys.argv[2] if len(sys.argv) > 2 else 'out/out.mp4'
    sp = json.loads(os.environ.get('SPEC_JSON') or '{}')
    job = os.environ.get('JOB', '') or str(sp.get('job') or '')
    th = sp.get('thumb') or {}
    hl, sub = th.get('hl', ''), th.get('sub', '')
    badge = th.get('badge')
    if kind == 'bantin':
        P = sp.get('page') or {}
        acc = tuple(P.get('accent') or (230, 57, 70))
        thumb.STYLE['_page'] = (str(P.get('name') or 'BẢN TIN VÀNG').upper()[:24], acc, (255, 255, 255), tuple(P.get('accent2') or (255, 212, 0)), 'key')
        ch = '_page'
        text = th.get('text') or cum_so(sp.get('headline', ''))
        if badge is None: badge = str(sp.get('date', ''))[:5]
        band = (300, 1300)
    else:
        # 30/11 chu chot: MOI kenh co anh bia o dau video (giu tu 0 den 0,2 s, giay 0,1 van la bia)
        ch = 'ksc' if kind == 'ksc' else next((c for pre, c in KENH_JOB if job.startswith(pre)), {'mnmb2': 'mnmb', 'dem': 'cd'}.get(kind, ''))
        if not ch:
            print('bia_dau: khong biet kenh', kind, job); return
        if ch == 'cck':
            # 30/11 chu chot: CCK kieu noir da co the tieu de (PHAN x + ten vu an) o khung dau -> do chinh la bia.
            # Chen bia cu de len lam TikTok/FB lay sai bia (Canh cua lach P1 mat bia PHAN 1/3).
            print('bia_dau: CCK dung khung dau cua video lam bia, khong chen'); return
        if kind == 'mnmb2':
            text = th.get('text') or chu_ngan(sp.get('hook'), 6)
            sub = sub or chu_ngan(sp.get('hook_sub'), 8)
        elif kind == 'dem':
            text = th.get('text') or chu_ngan(sp.get('hook'), 7)
            if badge is None:
                m = re.search(r'(\d+)\s*/\s*(\d+)', sp.get('kicker') or '')
                badge = ('PHẦN %s/%s' % m.groups()) if m else ''
        else:
            text = th.get('text') or chu_ngan(sp.get('hook_text') or sp.get('series'), 7)
            sub = sub or chu_ngan(sp.get('cover_sub'), 8)
            if badge is None: badge = str(sp.get('badge') or '')
        band = TJ.BAND.get(ch, (430, 1300))
        if (not text or badge is None) and sp.get('cap'):   # gan bia cho video da dung san (dung.yml job bia-<id>)
            t2, b2 = TJ.tu_cap(sp.get('cap', ''), sp.get('name', ''))
            text = text or t2; badge = b2 if badge is None else badge
    if not text or not os.path.exists(vp):
        print('bia_dau: thieu chu bia hoac video, bo qua'); return
    d = TJ.dur(vp)
    ts = [t + 0.12 for t in TJ.cuts(vp, d) if d * 0.10 <= t <= d * 0.85]
    if len(ts) > 24: ts = ts[::max(1, len(ts) // 24)]
    best = None
    for t in ts:
        try: im = TJ.frame(vp, min(t, d - 0.2)).crop((0, band[0], 1080, band[1]))
        except Exception: continue
        sc = TJ.score(im)
        if best is None or sc > best[0]: best = (sc, t, im)
    if best is None:
        print('bia_dau: khong lay duoc khung, bo qua'); return
    od = os.path.dirname(vp) or '.'
    jpg = os.path.join(od, 'bia.jpg')
    thumb.make_thumb(best[2], ch, TJ.ngat.nfc(text), hl, badge or '', sub, jpg)
    goc = os.path.join(od, 'goc.mp4'); tmp = os.path.join(od, 'co_bia.mp4')
    shutil.copyfile(vp, goc)
    TJ.noi_bia(goc, jpg, tmp, giay=0.2) or TJ.ghep_bia(goc, jpg, tmp, giay=0.2)
    if os.path.getsize(tmp) > 10000:
        shutil.move(tmp, vp)
        print('bia_dau: da chen bia khung dau -', text)


if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        print('bia_dau: loi, giu video goc:', str(e)[:200])
