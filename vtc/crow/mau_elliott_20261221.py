import json
from chartlib import *
c = json.load(open('mon.json'))[-52:]
n = len(c)
C = Chart(c, 3620, 3712, fut=24, title='Elliott + Fibo Buy Setup', sub='XAUUSD · M30 · Thứ Hai 21/12 · 14:00', brand='CrowConcept 4.0')
C.axis()
E_HI, E_LO, SL, TP1, TP2 = 3655, 3652, 3642, 3688, 3703
C.position(E_HI, SL, TP2, i0=n + 5)
a, b = 3643.70, 3670.13
i0 = C.idx['21/12 10:00']
for r, col in [(0.5, BLUE), (0.618, GREY)]:
    p = b - (b - a) * r
    C.dash(p, i0, n + C.fut - 1, col, f'Fibo {r} · {vn(p, 1)}', lpos='r' if r == 0.5 else 'rb', size=15, gap=8)
C.candles()
C.dash(TP1, '21/12 07:30', n + C.fut - 1, BLUE, 'TP1 3.688 (đỉnh sóng 1)', lpos='r', size=16)
C.dash(TP2, n + 3, n + C.fut - 1, BLUE, 'TP2 3.703 (sóng 3 = 1.0 sóng 1)', lpos='r', size=16)
C.dash(SL, '21/12 09:00', n + C.fut - 1, RED, 'SL : 3.642', lpos='rb')
C.text(n + 13, E_LO - 2.2, 'Entry 3.652–3.655', BLUE, 16)
C.wave('19/12 01:00', 3663.24, '(1)', True, GREY, circle=False, size=16, off=22)
C.wave('18/12 22:00', 3628.54, 'C', False, RED, off=34)
C.wave('21/12 07:30', 3687.86, '1', True, BLUE)
C.wave('21/12 10:00', 3643.70, '2', False, BLUE, off=34)
C.wave('21/12 11:30', 3670.13, '(i)', True, INK, circle=False, size=17, off=22)
C.path([(n - 1, c[-1]['c']), (n + 2, 3653), (n + 9, 3688), (n + 12, 3678), (n + 19, TP2)])
C.wave(n + 2, 3653, '(ii)', False, INK, circle=False, size=17, off=24)
C.wave(n + 19, TP2, '3', True, BLUE, off=34)
C.tag('21/12 07:30', 3687.86, '3,687.860', dx=-80)
C.tag('21/12 10:00', 3643.70 - 3.5, '3,643.700', dx=70)
C.finish('crow4_1.png')
text_card('crow4_2.png', 'Elliott + Fibo Buy', 'XAUUSD · M30 · Thứ Hai 21/12 · 14:00', [
    'Đầu tuần vàng bật mạnh từ 3.654 lên 3.688 trong phiên Á. Mình xem nhịp từ đáy 3.628 lên 3.688 là sóng 1, cú rơi về 3.643,7 sáng nay là sóng 2 (hồi 0.74, chưa thủng đáy 3.628).',
    'Nhịp lên 3.670 lúc 11:30 là sóng (i) của sóng 3. Hiện giá đang hồi sóng (ii) về vùng Fibo 0.5–0.618 của (i), tức 3.654–3.657. Mình canh Buy 3.652–3.655.',
    'SL 3.642, dưới đáy sóng 2. Thủng đáy này thì cách đếm sóng 3 sai, mình cắt.',
    'TP1 3.688 là đỉnh sóng 1. TP2 3.703, nơi sóng 3 dài bằng sóng 1. Chạm TP1 thì dời SL về điểm vào.',
    'Giá chạy thẳng lên không về vùng vào thì mình bỏ lệnh chờ. Rủi ro tối đa 1–2% tài khoản.',
], [('Entry', '3.652–3.655', BLUE), ('SL', '3.642', RED), ('TP1 / TP2', '3.688 / 3.703', GREEN)], 'CrowConcept 4.0')
