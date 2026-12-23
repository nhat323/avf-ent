import json
from chartlib import *
allc = json.load(open('mon.json')); T = [x['t'] for x in allc]
c = allc[T.index('22/12 17:00'):]
n = len(c)
C = Chart(c, 3558, 3652, fut=20, title='Elliott + Fibo Buy Setup', sub='XAUUSD · M30 · Thứ Tư 23/12 · 18:30', brand='CrowConcept 4.0')
C.axis()
E_LO, E_HI, SL, TP1, TP2 = 3595, 3598, 3582, 3626, 3644
end = n + C.fut - 1
C.position(E_HI, SL, TP2, i0=n + 3, i1=end)
a, b = 3583.2, 3612.59
for r, col, lp in [(0.5, BLUE, 'r'), (0.618, GREY, 'rb')]:
    p = b - (b - a) * r
    C.dash(p, '23/12 12:00', n + 2, col, f'Fibo {r} · {vn(p, 1)}', lpos=lp, size=14, gap=8)
C.candles()
C.dash(3583.2, '23/12 12:00', end, RED, None, gap=6)
C.text(n + 11, 3578.5, 'Đáy sóng 2 · 3.583,2', RED, 14)
C.dash(SL, n + 3, end, RED, 'SL : 3.582', lpos='rb', size=16)
C.dash(E_HI, n + 3, end, BLUE, 'Buy 3.595–3.598', lpos='r', size=16)
C.dash(E_LO, n + 3, end, BLUE, None)
C.dash(TP1, n + 3, end, BLUE, 'TP1 3.626 ((iii) = 1.0 (i))', lpos='r', size=15)
C.dash(TP2, n + 3, end, BLUE, 'TP2 3.644 (1.618 (i))', lpos='rb', size=15)
C.wave('22/12 20:00', 3567.61, '0', False, GREY, off=30)
C.wave('22/12 21:30', 3620.70, '1', True, BLUE, off=30)
C.wave('23/12 00:30', 3585.64, 'a', False, GREY, circle=False, size=16, off=22)
C.wave('23/12 09:30', 3612.26, 'b', True, GREY, circle=False, size=16, off=22)
C.wave('23/12 12:00', 3583.20, '2', False, BLUE, off=30)
C.wave('23/12 16:00', 3612.59, '(i)', True, BLUE, circle=False, size=16, off=24)
C.path([(n - 1, c[-1]['c']), (n + 3, 3596.5), (n + 10, TP1), (n + 13, 3614), (n + 19, TP2)])
C.wave(n + 3, 3596.5, '(ii)', False, BLUE, circle=False, size=16, off=26)
C.wave(n + 19, TP2, '(iii)', True, BLUE, circle=False, size=16, off=24)
C.tag('22/12 21:30', 3620.70 + 8, '3,620.700', dx=0)
C.tag('23/12 12:00', 3583.20 - 8, '3,583.200', dx=0)
C.finish('/home/claude/out/crow4_1.png')
text_card('/home/claude/out/crow4_2.png', 'Elliott + Fibo Buy', 'XAUUSD · M30 · Thứ Tư 23/12 · 18:30', [
    'Từ đáy 3.567,6 tối qua, vàng chạy sóng 1 lên 3.620,7. Sóng 2 điều chỉnh dạng phẳng a-b-c: 3.585,6 → 3.612,3 → 3.583,2 lúc 12:00 trưa nay, hồi 0.71 sóng 1 và vẫn trên đáy 3.567,6.',
    'Từ 3.583,2 giá bật lên 3.612,6 thành 5 nhịp nhỏ, mình đếm là sóng (i) của sóng 3. Giờ giá đang hồi sóng (ii). Mình canh Buy 3.595–3.598, đúng vùng Fibo 0.5–0.618 của sóng (i) (3.597,9–3.594,4).',
    'SL 3.582, dưới đáy sóng 2 3.583,2. Giá thủng đáy này thì sóng 3 chưa bắt đầu, cách đếm sai, mình cắt.',
    'TP1 3.626: sóng (iii) dài bằng sóng (i), vượt đỉnh sóng 1. TP2 3.644: sóng (iii) bằng 1.618 sóng (i). Chạm TP1 thì dời SL về điểm vào.',
    'Giá chạy thẳng lên không hồi về vùng 3.598 thì mình bỏ lệnh chờ. Rủi ro tối đa 1–2% tài khoản.',
], [('Entry', '3.595–3.598', BLUE), ('SL', '3.582', RED), ('TP1 / TP2', '3.626 / 3.644', GREEN)], 'CrowConcept 4.0')
