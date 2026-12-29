import json
from chartlib import *
from PIL import Image, ImageDraw, ImageFont
allc = json.load(open('mon.json')); T = [x['t'] for x in allc]
c = allc[T.index('28/12 15:00'):T.index('29/12 18:30') + 1]
n = len(c)
C = Chart(c, 3576, 3640, fut=3, title='SMC + Liquidity Buy · After', sub='XAUUSD · M30 · Thứ Ba 29/12 · 18:30', brand='CrowConcept 5.0')
C.axis()
E_LO, E_HI, SL, TP1, TP2 = 3604, 3607, 3599, 3620, 3630
iP = C.idx['29/12 11:00']; end = n + C.fut - 1
C.position(E_LO, SL, TP2, i0=iP, i1=end)
C.zone(iP, end, E_LO, E_HI, (40, 90, 220, 70))
C.d.line([(C.px(iP) - C.cw / 2, C.Y0 + 60 * S), (C.px(iP) - C.cw / 2, C.Y1)], fill=(60, 62, 70), width=2 * S)
C.candles()
C.dash(SL, iP, end, RED, 'SL : 3.599', lpos='rb', size=16)
C.dash(E_LO, iP, end, BLUE, None)
C.dash(E_HI, iP, end, BLUE, 'Buy limit 3.604–3.607', lpos='l', size=15)
C.dash(TP1, iP, end, GREEN, 'TP1 3.620', lpos='r', size=16)
C.dash(TP2, iP, end, GREEN, 'TP2 3.630', lpos='r', size=16)
C.text(iP - 1, 3579, 'Kèo đăng 10:57', INK, 15, anchor='rm')
C.text('29/12 11:30', 3603.6 - 2.5, 'Khớp 11:30', BLUE, 14)
C.text('29/12 14:00', 3621.09 + 2.5, 'TP1 14:00', GREEN, 15)
C.text('29/12 17:00', 3596.5, 'Về điểm vào 17:00', INK, 13, anchor='rm')
C.finish('/home/claude/out/crow5_after.png')
im = Image.open('/home/claude/out/crow5_after.png'); d = ImageDraw.Draw(im)
f = ImageFont.truetype(MON, 46); f.set_variation_by_name('ExtraBold')
ck = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 46)
x, y = 70, 285
w = d.textlength('TP1 ', font=f) + d.textlength('✔', font=ck)
d.rounded_rectangle([x - 22, y - 16, x + w + 22, y + 66], 14, fill=(25, 130, 95))
d.text((x, y), 'TP1 ', font=f, fill='white')
d.text((x + d.textlength('TP1 ', font=f), y + 2), '✔', font=ck, fill='white')
g = ImageFont.truetype(MON, 21); g.set_variation_by_name('SemiBold')
for k, s in enumerate(['Kèo đăng 10:57 29/12 · khớp 11:30 · TP1 lúc 14:00', 'SL dời về điểm vào, giá về lại lúc 17:00 → đóng hòa vốn']):
    bb = d.textbbox((x - 20, y + 84 + 30 * k), s, font=g)
    d.rectangle([bb[0]-4, bb[1]-3, bb[2]+4, bb[3]+3], fill=(182,186,194))
    d.text((x - 20, y + 84 + 30 * k), s, font=g, fill=INK)
im.convert('RGB').save('/home/claude/out/crow5_2_after.jpg', quality=92)
