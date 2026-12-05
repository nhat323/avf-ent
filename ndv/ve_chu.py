#!/usr/bin/env python3
"""Ảnh 2: nội dung phân tích 1080×1080 (viết lại 05/12/2026, bám mẫu đã đăng 04/12 19h).

Dùng:  python3 ndv/ve_chu.py chu.json out.jpg
chu.json:
{
  "title": "NHẬN ĐỊNH VÀNG M30 · 19H 04/12",
  "sub":   "Trường phái SMC (Smart Money Concepts)",
  "body":  "Phiên Mỹ mình dự giá ...",
  "box":   ["Đặt Limit 2 lệnh:", "Sell Limit 3672 và 3679", "SL 3696 · TP1 3622 · TP2 3608"],
  "after": "Mỗi vị thế tầm 2% rủi ro là đẹp. Nếu M30 đóng nến ... thì hủy kèo, có thay đổi gì mình sẽ cập nhật sau.",
  "note":  "Chỉ tham khảo, không phải lời khuyên đầu tư. Anh em tự quản lý vốn, có SL cũng đừng ném đá nhá.",
  "h": 1080
}
Chữ dài quá thì tự thu cỡ chữ thân bài (28 → 24) cho vừa khung; vẫn tràn thì báo lỗi (rút gọn body).
"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFont

W = 1080
BG = (178, 181, 190)
INK = (12, 12, 18)
SUB = (40, 43, 52)
NOTE = (58, 61, 70)
L, R = 64, 1016
WRAP = 943
FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts')
NOTE_MAC_DINH = 'Chỉ tham khảo, không phải lời khuyên đầu tư. Anh em tự quản lý vốn, có SL cũng đừng ném đá nhá.'


def F(w, s):
    fn = {'R': 'Inter-Regular.otf', 'M': 'Inter-Medium.otf', 'S': 'Inter-SemiBold.otf', 'B': 'Inter-Bold.otf'}[w]
    return ImageFont.truetype(os.path.join(FD, fn), s)


def boc(txt, f, w):
    out = []
    for para in str(txt).split('\n'):
        line = ''
        for word in para.split(' '):
            t = (line + ' ' + word).strip()
            if f.getlength(t) <= w or not line:
                line = t
            else:
                out.append(line)
                line = word
        out.append(line)
    return out


def bo_cuc(sp, size):
    """Trả danh sách lệnh vẽ và đáy nội dung (y)."""
    fb = F('M', size - 0.25)
    pitch = round(size * 39 / 28)
    ops = []
    ts = 46
    while ts > 30 and F('S', ts).getlength(sp['title']) > R - L:
        ts -= 1
    ops.append(('t', (L, 102), sp['title'], F('S', ts), INK))
    ops.append(('t', (L, 146), sp.get('sub', ''), F('R', 28), SUB))
    ops.append(('r', (L, 168, R, 172)))
    y = 227  # đường chân chữ dòng 1 thân bài
    for ln in boc(sp.get('body', ''), fb, WRAP):
        ops.append(('t', (L, y), ln, fb, INK))
        y += pitch
    # ô lệnh
    box = sp.get('box') or []
    if box:
        top = y - pitch + round(size * 0.55) + 11
        yy = top + 16 + round(size * 1.05)
        y0 = yy
        for k, ln in enumerate(box):
            ops.append(('t', (L + 4, yy), ln, F('B' if k == 0 else 'M', size - 0.25), INK))
            yy += pitch
        bot = yy - pitch + round(size * 0.35) + 20
        ops.insert(3, ('box', (48, top, 1032, bot)))
        y = bot + 23 + round(size * 0.95)
    for ln in boc(sp.get('after', ''), fb, WRAP):
        if ln:
            ops.append(('t', (L, y), ln, fb, INK))
            y += pitch
    note = sp.get('note', NOTE_MAC_DINH)
    fn = F('M', 20)
    yn = y - pitch + round(size * 0.35) + 18 + 14
    for ln in boc(note, fn, R - L):
        ops.append(('t', (L, yn), ln, fn, NOTE))
        yn += 26
    return ops, yn - 26 + 8


def ve(sp, out):
    H = int(sp.get('h', 1080))
    for size in (28, 27, 26, 25, 24):
        ops, bottom = bo_cuc(sp, size)
        if bottom <= H - 40:
            break
    else:
        raise SystemExit('ve_chu: chu qua dai, rut gon body')
    im = Image.new('RGB', (W, H), BG)
    d = ImageDraw.Draw(im)
    for op in ops:
        if op[0] == 'r':
            d.rectangle(op[1], fill=(0, 0, 2))
        elif op[0] == 'box':
            d.rounded_rectangle(op[1], radius=16, fill=(255, 255, 255), outline=(0, 0, 3), width=3)
        else:
            d.text(op[1], op[2], font=op[3], fill=op[4], anchor='ls')
    im.save(out, quality=93)
    return {'size': size, 'bottom': bottom}


if __name__ == '__main__':
    sp = json.load(open(sys.argv[1], encoding='utf-8'))
    print(json.dumps(ve(sp, sys.argv[2])))
