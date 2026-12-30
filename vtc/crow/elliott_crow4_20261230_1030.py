import json
from chartlib import *
allc = json.load(open('mon.json')); T = [x['t'] for x in allc]
c = allc[T.index('29/12 15:00'):]
n = len(c)
SUB = 'XAUUSD · M30 · Thứ Tư 30/12 · 10:30'
C = Chart(c, 3526, 3630, fut=16, title='Elliott + Fibo Buy Setup', sub=SUB, brand='CrowConcept 4.0')
C.axis()
E_LO, E_HI, SL, TP1, TP2 = 3542, 3545, 3532, 3570, 3585
end = n + C.fut - 1
C.position(E_LO, SL, TP2, i0=n + 2, i1=end)
a, b = 3533.04, 3557.47
for r in (0.5, 0.618):
    C.dash(b - (b - a) * r, '30/12 08:30', n + 1, BLUE, None, gap=8)
C.candles()
C.dash(a, '30/12 08:00', end, RED, None, gap=6)
C.text('30/12 04:00', 3530.2, 'Điểm đầu sóng 1 · 3.533', RED, 13, anchor='mm')
C.dash(SL, n + 2, end, RED, 'SL : 3.532', lpos='rb', size=16)
C.dash(E_HI, n + 2, end, BLUE, None)
C.dash(E_LO, n + 2, end, BLUE, 'Buy 3.542–3.545', lpos='rb', size=16)
C.text(n + 2, 3547.6, 'Fibo 0.5–0.618 sóng 1', BLUE, 12, anchor='lm')
C.dash(TP1, n + 2, end, GREEN, 'TP1 3.570 (sóng 3 = sóng 1)', lpos='rb', size=15)
C.dash(TP2, n + 2, end, GREEN, 'TP2 3.585 (1.618 sóng 1)', lpos='r', size=15)
# sóng đẩy giảm đã xong
for t, p, s, up in [('29/12 15:30', 3623.32, '0', True), ('29/12 16:30', 3605.55, '(1)', False), ('29/12 17:00', 3611.41, '(2)', True),
                    ('29/12 17:30', 3585.26, '(3)', False), ('29/12 20:30', 3599.32, '(4)', True)]:
    C.wave(t, p, s, up, GREY, circle=False, size=19, off=22)
C.wave('30/12 08:00', 3533.04, '(5)', False, GREY, circle=False, size=19, off=40)
C.wave('30/12 08:30', 3557.47, '1', True, BLUE, off=30)
C.wave('30/12 09:00', 3545.22, '2', False, BLUE, off=30)
C.path([(n - 1, c[-1]['c']), (n + 3, 3544.5), (n + 11, TP1), (n + 13, 3562), (n + 15, TP2)])
C.wave(n + 11, TP1, '3', True, BLUE, off=34)
C.tag('30/12 08:00', 3533.04 - 7, '3,533.040')
C.tag('29/12 15:30', 3623.32 + 2, '3,623.320', dx=60)
C.finish('/home/claude/out/crow4_1.jpg')
text_card('/home/claude/out/crow4_2.png', 'Elliott + Fibo Buy', SUB, [
    'Kèo Sell tối qua khớp 20:30 và chạm cả TP1 lẫn TP2 lúc 21:30. Con sóng đẩy giảm 5 sóng từ đỉnh 3.623,3 đã chạy xong: sóng 5 kéo dài xuống 3.533 lúc 08:00 sáng nay.',
    'Ngay sau đó giá bật mạnh lên 3.557,5 (sóng 1 của nhịp tăng mới), rồi chỉnh sóng 2 về 3.545,2, đúng Fibo 0.5. Sóng 2 không được thủng điểm đầu sóng 1 ở 3.533.',
    'Mình canh Buy 3.542–3.545, vùng Fibo 0.5–0.618 của sóng 1 (3.545,2–3.542,4). SL 3.532, dưới điểm đầu sóng 1: thủng đó thì cách đếm sai, mình cắt.',
    'TP1 3.570: sóng 3 = sóng 1. TP2 3.585: sóng 3 = 1.618 sóng 1. Chạm TP1 thì dời SL về điểm vào.',
    'Giá chạy thẳng lên không về 3.545 thì mình bỏ lệnh chờ, không đuổi. Rủi ro tối đa 1–2% tài khoản.',
], [('Entry', '3.542–3.545', BLUE), ('SL', '3.532', RED), ('TP1 / TP2', '3.570 / 3.585', GREEN)], 'CrowConcept 4.0')
