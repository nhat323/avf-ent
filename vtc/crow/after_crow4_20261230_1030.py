import json
from chartlib import *
from PIL import Image, ImageDraw, ImageFont
allc = json.load(open('mon.json')); T = [x['t'] for x in allc]
c = allc[T.index('29/12 02:00'):T.index('30/12 10:30') + 1]
n = len(c)
C = Chart(c, 3526, 3632, fut=3, title='Elliott + Fibo Sell · After', sub='XAUUSD · M30 · Thứ Tư 30/12 · 10:30', brand='CrowConcept 4.0')
C.axis()
E_LO, E_HI, SL, TP1, TP2 = 3598, 3601, 3606, 3586, 3582
iP = C.idx['29/12 19:00']; end = n + C.fut - 1
C.position(E_HI, SL, TP2, i0=iP, i1=end)
C.zone(iP, end, E_LO, E_HI, (40, 90, 220, 70))
C.d.line([(C.px(iP) - C.cw / 2, C.Y0 + 230 * S), (C.px(iP) - C.cw / 2, C.Y1)], fill=(60, 62, 70), width=2 * S)
C.candles()
C.dash(SL, iP, end, RED, 'SL : 3.606', lpos='r', size=16)
C.dash(E_LO, iP, end, BLUE, None)
C.dash(E_HI, iP, end, BLUE, 'Sell 3.598–3.601', lpos='r', size=16)
C.dash(TP1, iP, end, GREEN, 'TP1 3.586', lpos='r', size=16)
C.dash(TP2, iP, end, GREEN, 'TP2 3.582', lpos='rb', size=16)
C.text(iP - 1, 3530, 'Kèo đăng 18:56', INK, 15, anchor='rm')
C.text('29/12 20:30', 3599.32 + 4, 'Khớp 20:30', BLUE, 14)
C.text('29/12 21:30', 3574.36 - 3, 'TP1 + TP2 21:30', GREEN, 14, anchor='rm')
C.finish('/home/claude/out/crow4_after.png')
im = Image.open('/home/claude/out/crow4_after.png'); d = ImageDraw.Draw(im)
f = ImageFont.truetype(MON, 46); f.set_variation_by_name('ExtraBold')
ck = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 46)
x, y = 560, 300
w = d.textlength('FULL TP ', font=f) + d.textlength('✔', font=ck)
d.rounded_rectangle([x - 22, y - 16, x + w + 22, y + 66], 14, fill=(25, 130, 95))
d.text((x, y), 'FULL TP ', font=f, fill='white')
d.text((x + d.textlength('FULL TP ', font=f), y + 2), '✔', font=ck, fill='white')
g = ImageFont.truetype(MON, 21); g.set_variation_by_name('SemiBold')
for k, s in enumerate(['Kèo đăng 18:56 29/12 · khớp 20:30', 'FULL TP (TP1 + TP2) lúc 21:30 29/12']):
    bb = d.textbbox((x - 20, y + 84 + 30 * k), s, font=g)
    d.rectangle([bb[0]-4, bb[1]-3, bb[2]+4, bb[3]+3], fill=(182,186,194))
    d.text((x - 20, y + 84 + 30 * k), s, font=g, fill=INK)
im.convert('RGB').save('/home/claude/out/crow4_2_after.jpg', quality=92)
