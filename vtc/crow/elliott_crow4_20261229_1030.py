import json
from chartlib import *
allc = json.load(open('mon.json')); T = [x['t'] for x in allc]
c = allc[T.index('28/12 15:00'):]
n = len(c)
SUB = 'XAUUSD · M30 · Thứ Ba 29/12 · 10:30'
C = Chart(c, 3576, 3656, fut=20, title='Elliott + Fibo Buy Setup', sub=SUB, brand='CrowConcept 4.0')
C.axis()
E_LO, E_HI, SL, TP1, TP2 = 3606, 3609, 3600, 3628, 3648
end = n + C.fut - 1
C.position(E_LO, SL, TP2, i0=n + 2, i1=end)
a, b = 3601.4, 3615.07
for r in (0.5, 0.618):
    p = b - (b - a) * r
    C.dash(p, '29/12 10:30', n + 1, BLUE, None, gap=8)
    C.text(n + 3, p + (1.0 if r == 0.5 else -0.6), f'Fibo {r} · {vn(p, 1)}', BLUE, 12, anchor='lm')
C.candles()
C.dash(3582.43, '28/12 20:30', end, RED, None, gap=6)
C.text('28/12 22:00', 3579.6, 'Điểm đầu sóng 1 · 3.582,4', RED, 13, anchor='lm')
C.dash(SL, n + 2, end, RED, 'SL : 3.600', lpos='r', size=16)
C.dash(E_HI, n + 2, end, BLUE, None)
C.dash(E_LO, n + 2, end, BLUE, 'Buy 3.606–3.609', lpos='rb', size=16)
C.dash(TP1, n + 2, end, GREEN, 'TP1 3.628 (sóng 3 = sóng 1)', lpos='rb', size=15)
C.dash(TP2, n + 2, end, GREEN, 'TP2 3.648 (1.618 sóng 1)', lpos='rb', size=15)
C.wave('28/12 20:30', 3582.43, '0', False, GREY, off=30)
C.wave('29/12 08:30', 3615.07, '1', True, BLUE, off=30)
C.wave('29/12 09:00', 3595.57, '2', False, BLUE, off=30)
C.wave('29/12 09:30', 3611.79, '(i)', True, BLUE, off=26, size=14)
C.wave('29/12 10:30', 3601.4, '(ii)', False, BLUE, off=26, size=14)
C.path([(n - 1, c[-1]['c']), (n + 2, 3607.5), (n + 10, TP1), (n + 13, 3619), (n + 19, TP2)])
C.wave(n + 19, TP2, '3', True, BLUE, off=30)
C.tag('29/12 08:30', 3615.07 + 9, '3,615.070')
C.tag('29/12 09:00', 3595.57 - 10, '3,595.570')
C.finish('/home/claude/out/crow4_1.jpg')
text_card('/home/claude/out/crow4_2.png', 'Elliott + Fibo Buy', SUB, [
    'Kèo Buy tối qua khớp rồi dính SL khi giá thủng 3.586 lúc 20:00. Sau đó vàng tạo đáy 3.582,4 lúc 20:30, đi ngang qua đêm rồi bật lên sóng 1 tới 3.615,1 lúc 08:30. Sóng 2 hồi về 3.595,6 (Fibo 0.6), không thủng điểm đầu sóng 1.',
    'Sóng 3 đang chạy: nhịp (i) lên 3.611,8, nhịp (ii) hồi về 3.601,4, giờ giá thử lại đỉnh 3.615. Mình canh Buy 3.606–3.609 khi giá hồi, vùng Fibo 0.5–0.618 của nhịp từ đáy (ii) (3.608,2–3.606,6).',
    'SL 3.600, dưới đáy (ii) 3.601,4. Giá thủng đó thì nhịp (iii) không thành, cách đếm sai, mình cắt.',
    'TP1 3.628: sóng 3 = sóng 1. TP2 3.648: sóng 3 = 1.618 sóng 1. Chạm TP1 thì dời SL về điểm vào.',
    'Giá chạy thẳng lên không hồi về 3.609 thì mình bỏ lệnh chờ, không đuổi. Rủi ro tối đa 1–2% tài khoản.',
], [('Entry', '3.606–3.609', BLUE), ('SL', '3.600', RED), ('TP1 / TP2', '3.628 / 3.648', GREEN)], 'CrowConcept 4.0')
