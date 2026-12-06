"""Lay anh THAT giay phep tu do tu Wikimedia Commons (05/12/2026) cho video do hoa chuyen dong.
Chi nhan: Public domain, CC0, CC BY, CC BY-SA (ghi tac gia vao credits.json de dua vao mo ta video).
dau vao (env Q_JSON): {"dir": "cp/tc16/pool", "items": [{"key": "nganhang", "q": "Vietcombank building", "n": 4}, ...]}
ra: <dir>/<key>_<i>.jpg (rong 900), <dir>/credits.json, <dir>/sheet_<k>.jpg (bang xem nhanh)
"""
import json, os, re, sys, urllib.parse, urllib.request
from PIL import Image, ImageDraw

UA = {'User-Agent': 'AVF-video-bot/1.0 (https://github.com/imtunn2001-hash/avf-hoathinh)'}
OK = re.compile(r'^(public domain|pd|cc0|cc by(-sa)? ?[0-9.]*)', re.I)


def api(params):
    u = 'https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode(dict(params, format='json'))
    with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60) as r: return json.load(r)


def clean(h): return re.sub(r'<[^>]+>', '', h or '').strip()


def main():
    cfg = json.loads(os.environ['Q_JSON']); d = cfg['dir']; os.makedirs(d, exist_ok=True)
    cred_p = os.path.join(d, 'credits.json'); cred = json.load(open(cred_p)) if os.path.exists(cred_p) else {}
    got = []
    for it in cfg['items']:
        key, q, n = it['key'], it['q'], int(it.get('n', 4))
        try:
            r = api(dict(action='query', generator='search', gsrnamespace=6, gsrsearch=q + ' filetype:bitmap', gsrlimit=25,
                         prop='imageinfo', iiprop='url|extmetadata|size', iiurlwidth=900))
        except Exception as ex:
            print('loi tim', key, ex); continue
        pages = sorted((r.get('query') or {}).get('pages', {}).values(), key=lambda p: p.get('index', 99))
        k = 0
        for p in pages:
            if k >= n: break
            ii = (p.get('imageinfo') or [{}])[0]; md = ii.get('extmetadata') or {}
            lic = clean((md.get('LicenseShortName') or {}).get('value'))
            if not OK.match(lic) or ii.get('width', 0) < 600: continue
            try:
                with urllib.request.urlopen(urllib.request.Request(ii['thumburl'], headers=UA), timeout=60) as rr: raw = rr.read()
                fn = os.path.join(d, f'{key}_{k}.jpg'); open(fn, 'wb').write(raw)
                Image.open(fn).convert('RGB').save(fn, quality=88)
            except Exception as ex:
                print('loi tai', key, ex); continue
            cred[f'{key}_{k}'] = dict(title=p.get('title'), license=lic, artist=clean((md.get('Artist') or {}).get('value'))[:120],
                                      page=ii.get('descriptionurl'))
            got.append((f'{key}_{k}', fn)); k += 1
        print(key, '->', k, 'anh')
    json.dump(cred, open(cred_p, 'w'), ensure_ascii=False, indent=1)
    for s in range(0, len(got), 20):   # bang xem nhanh 5x4
        sub = got[s:s + 20]; W, H = 300, 200; g = Image.new('RGB', (W * 5, (H + 22) * 4), 'white'); dr = ImageDraw.Draw(g)
        for i, (nm, fn) in enumerate(sub):
            im = Image.open(fn).convert('RGB'); im.thumbnail((W, H)); x, y = (i % 5) * W, (i // 5) * (H + 22)
            g.paste(im, (x, y + 22)); dr.text((x + 4, y + 4), nm, fill='red')
        g.save(os.path.join(d, f'sheet_{s // 20}.jpg'), quality=80)


if __name__ == '__main__':
    main()
