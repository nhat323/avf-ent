import json
from chartlib import *
allc = json.load(open('mon.json')); T = [x['t'] for x in allc]
c = allc[T.index('29/12 02:00'):]
n = len(c)
SUB = 'XAUUSD · M30 · Thứ Ba 29/12 · 18:30'
C = Chart(c, 3572, 3632, fut=16, title='Elliott + Fibo Sell Setup', sub=SUB, brand='CrowConcept 4.0')
C.axis()
E_LO, E_HI, SL, TP1, TP2 = 3598, 3601, 3606, 3586, 3582
end = n + C.fut - 1
C.position(E_HI, SL, TP2, i0=n + 2, i1=end)
a, b = 3611.41, 3585.26
for r in (0.5, 0.618):
    p = b + (a - b) * r
    C.dash(p, '29/12 17:30', n + 1, BLUE, None, gap=8)
C.candles()
C.dash(3605.55, '29/12 16:30', end, RED, None, gap=6)
C.text('29/12 13:00', 3605.55, 'Đáy sóng 1 · 3.605,5', RED, 13, anchor='mm')
C.dash(SL, n + 2, end, RED, 'SL : 3.606', lpos='r', size=16)
C.dash(E_LO, n + 2, end, BLUE, None)
C.dash(E_HI, n + 2, end, BLUE, 'Sell 3.598–3.601', lpos='r', size=16)
C.text(n + 2, 3597.0, 'Fibo 0.5–0.618 sóng 3', BLUE, 12, anchor='lm')
C.dash(TP1, n + 2, end, GREEN, 'TP1 3.586 (đáy sóng 3)', lpos='r', size=15)
C.dash(TP2, n + 2, end, GREEN, 'TP2 3.582 (sóng 5 = sóng 1)', lpos='rb', size=15)
C.wave('29/12 15:30', 3623.32, '0', True, GREY, off=30)
C.wave('29/12 16:30', 3605.55, '1', False, BLUE, off=30)
C.wave('29/12 17:00', 3611.41, '2', True, BLUE, off=30)
C.wave('29/12 17:30', 3585.26, '3', False, BLUE, off=30)
C.path([(n - 1, c[-1]['c']), (n + 3, 3599.5), (n + 10, TP1), (n + 12, 3591), (n + 15, TP2)])
C.wave(n + 3, 3599.5, '4', True, BLUE, off=30)
C.wave(n + 15, TP2, '5', False, BLUE, off=30)
C.tag('29/12 15:30', 3623.32 + 4, '3,623.320')
C.tag('29/12 17:30', 3585.26 - 6, '3,585.260')
C.finish('/home/claude/out/crow4_1.jpg')
text_card('/home/claude/out/crow4_2.png', 'Elliott + Fibo Sell', SUB, [
    'Kèo Buy sáng nay khớp lúc 11:00, giá lên cao nhất 3.623,3 nhưng chưa tới TP1 3.628, rồi quay đầu dính SL 3.600 lúc 17:30. Từ đỉnh 3.623,3 (15:30), vàng giảm thành con sóng đẩy mới.',
    'Sóng 1 xuống 3.605,5, sóng 2 hồi 3.611,4 (Fibo 0.33, không vượt điểm đầu sóng 1), sóng 3 đổ mạnh xuống 3.585,3, dài hơn sóng 1. Giờ giá đang hồi sóng 4 quanh 3.590–3.596.',
    'Mình canh Sell 3.598–3.601, vùng Fibo 0.5–0.618 của sóng 3 (3.598,3–3.601,4). SL 3.606, trên đáy sóng 1 3.605,5: sóng 4 không được chồng lên vùng giá sóng 1, giá vượt đó thì cách đếm sai, mình cắt.',
    'TP1 3.586, đáy sóng 3. TP2 3.582: sóng 5 = sóng 1. Chạm TP1 thì dời SL về điểm vào.',
    'Giá giảm thẳng không hồi về 3.598 thì mình bỏ lệnh chờ, không đuổi. Rủi ro tối đa 1–2% tài khoản.',
], [('Entry', '3.598–3.601', BLUE), ('SL', '3.606', RED), ('TP1 / TP2', '3.586 / 3.582', GREEN)], 'CrowConcept 4.0')
