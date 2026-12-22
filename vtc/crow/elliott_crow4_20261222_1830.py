import json
from chartlib import *
allc = json.load(open('mon.json')); T = [x['t'] for x in allc]
c = allc[T.index('22/12 01:00'):]
n = len(c)
C = Chart(c, 3552, 3640, fut=20, title='Elliott + Fibo Sell Setup', sub='XAUUSD · M30 · Thứ Ba 22/12 · 18:30', brand='CrowConcept 4.0')
C.axis()
E_LO, E_HI, SL, TP1, TP2 = 3598, 3601, 3605, 3575, 3560
end = n + C.fut - 1
C.position(E_LO, SL, TP2, i0=n + 3, i1=end)
a, b = 3627.64, 3583.13
i0 = C.idx['22/12 10:00']
for r, col, lp in [(0.382, BLUE, 'lt'), (0.5, GREY, 'l')]:
    p = b + (a - b) * r
    C.dash(p, '22/12 01:00', n + 2, col, f'Fibo {r} · {vn(p, 1)}', lpos=lp, size=14, gap=8)
C.candles()
C.dash(3604.51, '22/12 08:00', end, RED, None, gap=6)
C.text(n + 11, 3610, 'Đáy sóng 1 · 3.604,5 (không chồng)', RED, 14)
C.dash(SL, n + 3, end, RED, 'SL : 3.605', lpos='r', size=16)
C.dash(E_LO, n + 3, end, BLUE, 'Sell 3.598–3.601', lpos='rb', size=16)
C.dash(E_HI, n + 3, end, BLUE, None)
C.dash(TP1, n + 3, end, BLUE, 'TP1 3.575 (sóng 5 = 1.0 sóng 1)', lpos='r', size=15)
C.dash(TP2, n + 3, end, BLUE, 'TP2 3.560 (1.618 sóng 1)', lpos='r', size=15)
C.wave('22/12 06:00', 3630.03, '(0)', True, GREY, circle=False, size=15, off=20)
C.wave('22/12 08:00', 3604.51, '1', False, BLUE, off=30)
C.wave('22/12 10:00', 3627.64, '2', True, BLUE, off=30)
C.wave('22/12 17:00', 3583.13, '3', False, BLUE, off=30)
C.path([(n - 1, c[-1]['c']), (n + 3, 3599.5), (n + 12, TP1), (n + 15, 3582), (n + 19, TP2)])
C.wave(n + 3, 3599.5, '4', True, BLUE, off=30)
C.wave(n + 19, TP2, '5', False, BLUE, off=30)
C.tag('22/12 10:00', 3627.64 + 7, '3,627.640', dx=0)
C.tag('22/12 17:00', 3583.13 - 7, '3,583.130', dx=0)
C.finish('/home/claude/out/crow4_1.png')
text_card('/home/claude/out/crow4_2.png', 'Elliott + Fibo Sell', 'XAUUSD · M30 · Thứ Ba 22/12 · 18:30', [
    'Hôm nay vàng đang giảm theo cấu trúc 5 sóng. Sóng 1 từ 3.630 xuống 3.604,5 lúc 8:00, sóng 2 hồi lên 3.627,6 (chưa vượt đỉnh 3.630). Sóng 3 kéo từ 3.627,6 xuống 3.583,1, dài 44,5 giá, dài hơn hẳn sóng 1 (25,5).',
    'Giá đang hồi sóng 4. Fibo 0.5 của sóng 3 nằm ở 3.605,4, đã lấn vào vùng đáy sóng 1 nên mình không dùng. Mình canh Sell 3.598–3.601, quanh Fibo 0.382 (3.600,1) và vẫn nằm dưới đáy sóng 1.',
    'SL 3.605, ngay trên đáy sóng 1 3.604,5. Sóng 4 lấn vào vùng sóng 1 thì cách đếm 5 sóng sai, mình cắt.',
    'TP1 3.575: sóng 5 dài bằng sóng 1. TP2 3.560: sóng 5 bằng 1.618 sóng 1. Chạm TP1 thì dời SL về điểm vào.',
    'Giá rơi thẳng không hồi về vùng 3.598 thì mình bỏ lệnh chờ. Rủi ro tối đa 1–2% tài khoản.',
], [('Entry', '3.598–3.601', BLUE), ('SL', '3.605', RED), ('TP1 / TP2', '3.575 / 3.560', GREEN)], 'CrowConcept 4.0')
