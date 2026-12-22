import json
from chartlib import *
from PIL import Image, ImageDraw, ImageFont
allc = json.load(open('mon.json'))
T = [x['t'] for x in allc]
c = allc[T.index('18/12 17:30'):T.index('22/12 18:30') + 1]
n = len(c)
C = Chart(c, 3578, 3695, fut=5, title='Elliott + Fibo Sell · After', sub='XAUUSD · M30 · Thứ Ba 22/12 · 18:30', brand='CrowConcept 4.0')
C.axis()
E_LO, E_HI, SL, TP1, TP2 = 3645, 3648, 3653, 3626, 3599
iP = C.idx['21/12 19:30']; end = n + C.fut - 1
C.position(E_LO, SL, TP2, i0=iP, i1=end)
C.zone(iP, end, E_LO, E_HI, (40, 90, 220, 70))
C.d.line([(C.px(iP) - C.cw / 2, C.Y0 - 10 * S), (C.px(iP) - C.cw / 2, C.Y1)], fill=(60, 62, 70), width=2 * S)
C.candles()
C.dash(SL, iP, end, RED, 'SL : 3.653', lpos='r', size=16)
C.dash(E_LO, iP, end, BLUE, 'Entry 3.645–3.648', lpos='r', size=16)
C.dash(TP1, iP, end, BLUE, 'TP1 3.626', lpos='r', size=16)
C.dash(TP2, iP, end, BLUE, 'TP2 3.599', lpos='l', size=16)
C.text(iP - 1, 3690, 'Kèo đăng 19:32', INK, 15, anchor='rm')
C.text('21/12 20:00', 3647.92 + 9, 'Khớp 20:00', BLUE, 15)
C.text('21/12 20:30', 3625.09 - 6, 'TP1 20:30', GREEN, 15, anchor='rm')
C.text('22/12 11:00', 3598.99 - 12, 'TP2 11:00', GREEN, 15, anchor='mm')
C.finish('/home/claude/out/crow4_after.png')
im = Image.open('/home/claude/out/crow4_after.png'); d = ImageDraw.Draw(im)
f = ImageFont.truetype(MON, 46); f.set_variation_by_name('ExtraBold')
ck = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 46)
x, y = 70, 985
w = d.textlength('FULL TP ', font=f) + d.textlength('✔', font=ck)
d.rounded_rectangle([x - 22, y - 16, x + w + 22, y + 66], 14, fill=(25, 130, 95))
d.text((x, y), 'FULL TP ', font=f, fill='white')
d.text((x + d.textlength('FULL TP ', font=f), y + 2), '✔', font=ck, fill='white')
g = ImageFont.truetype(MON, 21); g.set_variation_by_name('SemiBold')
for k, s in enumerate(['Kèo đăng 19:32 21/12 · khớp 20:00 · TP1 20:30', 'FULL TP (TP2 3.599) lúc 11:00 22/12']):
    bb = d.textbbox((x - 20, y + 84 + 30 * k), s, font=g)
    d.rectangle([bb[0]-4, bb[1]-3, bb[2]+4, bb[3]+3], fill=(182,186,194))
    d.text((x - 20, y + 84 + 30 * k), s, font=g, fill=INK)
im.save('/home/claude/out/crow4_after.png')
