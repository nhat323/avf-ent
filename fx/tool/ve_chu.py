#!/usr/bin/env python3
"""Ve anh chu (noi dung phan tich) 1080x1080 cho bai nhan dinh vang (kieu chu duyet 01/12/2026).

Dung: python3 ve_chu.py chu.json out.jpg
chu.json: {"title","sub","body","box":{"head","lines":[...]},"after","note","h":1080}
Chu than bai tu co nho lai cho vua khung (toi thieu 19 px).
"""
import json, os, sys
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ve_tpo import font, BG  # noqa: E402

INK = (22, 22, 26)
SUB = (70, 72, 80)


def wrap(d, text, f, maxw):
    lines = []
    for para in str(text).split('\n'):
        cur = ''
        for w in para.split(' '):
            t = (cur + ' ' + w).strip()
            if d.textlength(t, font=f) <= maxw:
                cur = t
            else:
                if cur:
                    lines.append(cur)
                cur = w
        lines.append(cur)
    return lines


def main(spec_path, out_path):
    sp = json.load(open(spec_path, encoding='utf-8'))
    W = int(sp.get('w', 1080)); H = int(sp.get('h', 1080))
    M = 60
    img = Image.new('RGB', (W, H), BG)
    d = ImageDraw.Draw(img)
    f_t = font(40, 'Bold'); f_s = font(23)
    y = 58
    d.text((M, y), sp['title'], font=f_t, fill=INK); y += 58
    d.text((M, y), sp.get('sub', ''), font=f_s, fill=SUB); y += 42
    d.line([(M, y), (W - M, y)], fill=INK, width=4); y += 22
    box = sp.get('box') or {}
    note = sp.get('note', 'Chỉ tham khảo, không phải lời khuyên đầu tư. Anh em tự quản lý vốn, có SL cũng đừng ném đá nhá.')
    for size in range(28, 18, -1):
        fb = font(size); fbb = font(size, 'SemiBold'); fn = font(max(14, size - 8))
        lh = int(size * 1.5)
        body = wrap(d, sp.get('body', ''), fb, W - 2 * M)
        after = wrap(d, sp.get('after', ''), fb, W - 2 * M)
        blines = [box.get('head', 'Đặt Limit 2 lệnh:')] + list(box.get('lines', []))
        need = len(body) * lh + 26 + (len(blines) * lh + 28) + 22 + len(after) * lh + 16 + lh
        if y + need <= H - 40:
            break
    for ln in body:
        d.text((M, y), ln, font=fb, fill=INK); y += lh
    y += 14
    bh = len(blines) * lh + 24
    d.rounded_rectangle([M - 12, y, W - M + 12, y + bh], radius=14, fill=(255, 255, 255), outline=INK, width=3)
    yy = y + 12
    for k, ln in enumerate(blines):
        d.text((M + 6, yy), ln, font=fbb if k == 0 else fb, fill=INK); yy += lh
    y += bh + 22
    for ln in after:
        d.text((M, y), ln, font=fb, fill=INK); y += lh
    y += 10
    for ln in wrap(d, note, fn, W - 2 * M):
        d.text((M, y), ln, font=fn, fill=SUB); y += int(fn.size * 1.4)
    img.save(out_path, quality=92)
    print('ok', out_path, 'co chu', size, 'het o y', y)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
