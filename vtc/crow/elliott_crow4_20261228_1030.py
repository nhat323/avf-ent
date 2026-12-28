import json
from chartlib import *
allc = json.load(open('mon.json')); T = [x['t'] for x in allc]
c = allc[T.index('24/12 12:00'):]
n = len(c)
SUB = 'XAUUSD · M30 · Thứ Hai 28/12 · 10:30'
C = Chart(c, 3566, 3672, fut=24, title='Elliott + Fibo Sell Setup', sub=SUB, brand='CrowConcept 4.0')
C.axis()
E_LO, E_HI, SL, TP1, TP2 = 3601, 3604, 3608, 3590, 3580
end = n + C.fut - 1
C.position(E_LO, SL, TP2, i0=n + 9, i1=end)
# vạch nghỉ lễ
gx = (C.px('24/12 18:30') + C.px('28/12 05:00')) / 2
for yy in range(int(C.Y0), int(C.Y1), 14 * S):
    C.d.line([(gx, yy), (gx, yy + 7 * S)], fill=GREY, width=S)
C.text('24/12 18:30', 3669, 'Nghỉ lễ 25–27/12', GREY, 13, anchor='lm')
a, b = 3590.17, 3619.59
for r, col, lp in [(0.382, BLUE, 'r'), (0.5, BLUE, 'r'), (0.618, GREY, 'r')]:
    p = a + (b - a) * r
    C.dash(p, '28/12 09:30', n + 8, col, f'Fibo {r} · {vn(p, 1)}', lpos=lp, size=13, gap=8)
C.candles()
C.dash(3607.02, '28/12 08:30', end, RED, None, gap=6)
C.text('28/12 06:00', 3605.0, 'Đáy sóng 1 · 3.607,0', RED, 13)
C.dash(SL, n + 9, end, RED, 'SL : 3.608', lpos='r', size=16)
C.dash(E_HI, n + 9, end, BLUE, None)
C.dash(E_LO, n + 9, end, BLUE, 'Sell 3.601–3.604', lpos='rb', size=16)
C.dash(TP1, n + 9, end, BLUE, 'TP1 3.590 (đáy sóng 3)', lpos='rb', size=15)
C.dash(TP2, n + 9, end, BLUE, 'TP2 3.580 (sóng 5)', lpos='rb', size=15)
C.wave('24/12 16:00', 3663.22, 'Đỉnh', True, GREY, circle=False, size=14, off=20)
C.wave('28/12 08:00', 3642.91, '0', True, GREY, off=30)
C.wave('28/12 08:30', 3607.02, '1', False, BLUE, off=30)
C.wave('28/12 09:00', 3619.59, '2', True, BLUE, off=30)
C.wave('28/12 10:00', 3590.17, '3', False, BLUE, off=30)
C.path([(n - 1, c[-1]['c']), (n + 10, 3602.5), (n + 15, 3591), (n + 17, 3596), (n + 23, TP2)])
C.wave(n + 10, 3602.5, '4', True, BLUE, off=30)
C.wave(n + 23, TP2, '5', False, BLUE, off=30)
C.tag('28/12 08:00', 3642.91 + 13, '3,642.910')
C.tag('28/12 10:00', 3590.17 - 14, '3,590.170')
C.finish('/home/claude/out/crow4_1.jpg')
text_card('/home/claude/out/crow4_2.png', 'Elliott + Fibo Sell', SUB, [
    'Kèo Buy tối 24/12 đã khớp nhưng sáng nay dính SL khi giá thủng đỉnh sóng 1 cũ, nên cách đếm tăng bỏ. Từ đỉnh 3.642,9 lúc 8:00, vàng mở nhịp giảm mới: sóng 1 xuống 3.607,0, sóng 2 hồi lên 3.619,6 (0.35), sóng 3 xuống 3.590,2 lúc 10:00.',
    'Giá đang hồi lên là sóng 4. Mình canh Sell 3.601–3.604, vùng Fibo 0.382–0.5 của sóng 3 (3.601,4–3.604,9). Fibo 0.618 = 3.608,3 đã chạm vào vùng giá sóng 1 nên không dùng.',
    'SL 3.608, trên đáy sóng 1 3.607,0. Theo luật, sóng 4 không được chồng vùng giá sóng 1; giá lên quá đó là đếm sai, mình cắt.',
    'TP1 3.590 là đáy sóng 3. TP2 3.580: sóng 5 = 0.618 sóng 1, vẫn ngắn hơn sóng 3 để sóng 3 không là sóng ngắn nhất. Chạm TP1 thì dời SL về điểm vào.',
    'Giá giảm thẳng không hồi về 3.601 thì mình bỏ lệnh chờ, không đuổi. Đầu tuần sau lễ biến động mạnh, rủi ro tối đa 1–2% tài khoản.',
], [('Entry', '3.601–3.604', BLUE), ('SL', '3.608', RED), ('TP1 / TP2', '3.590 / 3.580', GREEN)], 'CrowConcept 4.0')
