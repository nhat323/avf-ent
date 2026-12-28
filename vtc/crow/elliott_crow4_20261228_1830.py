import json
from chartlib import *
allc = json.load(open('mon.json')); T = [x['t'] for x in allc]
c = allc[T.index('28/12 05:00'):]
n = len(c)
SUB = 'XAUUSD · M30 · Thứ Hai 28/12 · 18:30'
C = Chart(c, 3576, 3652, fut=20, title='Elliott + Fibo Buy Setup', sub=SUB, brand='CrowConcept 4.0')
C.axis()
E_LO, E_HI, SL, TP1, TP2 = 3594, 3597, 3586, 3622, 3644
end = n + C.fut - 1
C.position(E_LO, SL, TP2, i0=n + 2, i1=end)
a, b = 3587.51, 3606.27
for r, col in [(0.5, BLUE), (0.618, BLUE)]:
    p = b - (b - a) * r
    C.dash(p, '28/12 15:30', n + 1, col, f'Fibo {r} · {vn(p, 1)}', lpos='r', size=12, gap=8)
C.candles()
C.dash(3585.39, '28/12 11:00', end, RED, None, gap=6)
C.text('28/12 15:30', 3583.6, 'Điểm đầu sóng 1 · 3.585,4', RED, 13, anchor='lm')
C.dash(SL, n + 2, end, RED, 'SL : 3.586', lpos='r', size=16)
C.dash(E_HI, n + 2, end, BLUE, None)
C.dash(E_LO, n + 2, end, BLUE, 'Buy 3.594–3.597', lpos='rb', size=16)
C.dash(TP1, n + 2, end, GREEN, 'TP1 3.622 (sóng 3 = sóng 1)', lpos='rb', size=15)
C.dash(TP2, n + 2, end, GREEN, 'TP2 3.644 (1.618 sóng 1)', lpos='rb', size=15)
C.wave('28/12 08:00', 3642.91, 'Đỉnh', True, GREY, circle=False, size=14, off=20)
C.wave('28/12 11:00', 3585.39, '0', False, GREY, off=30)
C.wave('28/12 12:00', 3620.78, '1', True, BLUE, off=30)
C.wave('28/12 14:30', 3587.51, '2', False, BLUE, off=30)
C.wave('28/12 15:30', 3606.27, '(i)', True, BLUE, off=26, size=14)
C.wave('28/12 17:30', 3596.09, '(ii)', False, BLUE, off=26, size=14)
C.path([(n - 1, c[-1]['c']), (n + 2, 3595.5), (n + 11, TP1), (n + 14, 3612), (n + 19, TP2)])
C.wave(n + 19, TP2, '3', True, BLUE, off=30)
C.tag('28/12 12:00', 3620.78 + 9, '3,620.780')
C.tag('28/12 14:30', 3587.51 - 10, '3,587.510')
C.finish('/home/claude/out/crow4_1.jpg')
text_card('/home/claude/out/crow4_2.png', 'Elliott + Fibo Buy', SUB, [
    'Kèo Sell sáng dính SL khi nến 11:30 bật mạnh lên 3.616,6, cách đếm giảm bỏ. Đáy 3.585,4 lúc 11:00 hoàn tất nhịp điều chỉnh từ đỉnh 3.642,9. Từ đó vàng lên sóng 1 tới 3.620,8, sóng 2 hồi sâu về 3.587,5 lúc 14:30 nhưng không thủng điểm đầu sóng 1.',
    'Sóng 3 đang mở: nhịp (i) lên 3.606,3, nhịp (ii) hồi về 3.596. Mình canh Buy 3.594–3.597, vùng Fibo 0.5–0.618 của nhịp (i) (3.596,9–3.594,7).',
    'SL 3.586, dưới đáy sóng 2 và điểm đầu sóng 1 3.585,4. Giá thủng đó thì sóng 2 đã phá luật, cách đếm sai, mình cắt.',
    'TP1 3.622: sóng 3 = sóng 1, vượt đỉnh sóng 1. TP2 3.644: sóng 3 = 1.618 sóng 1. Chạm TP1 thì dời SL về điểm vào.',
    'Giá chạy thẳng lên không hồi về 3.597 thì mình bỏ lệnh chờ, không đuổi. Rủi ro tối đa 1–2% tài khoản.',
], [('Entry', '3.594–3.597', BLUE), ('SL', '3.586', RED), ('TP1 / TP2', '3.622 / 3.644', GREEN)], 'CrowConcept 4.0')
