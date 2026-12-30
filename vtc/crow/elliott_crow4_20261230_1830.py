import json
from chartlib import *
allc = json.load(open('mon.json')); T = [x['t'] for x in allc]
c = allc[T.index('29/12 23:00'):]
n = len(c)
SUB = 'XAUUSD · M30 · Thứ Tư 30/12 · 18:30'
C = Chart(c, 3518, 3580, fut=16, title='Elliott + Fibo Sell Setup', sub=SUB, brand='CrowConcept 4.0')
C.axis()
E_LO, E_HI, SL, TP1, TP2 = 3550, 3553, 3558, 3536, 3527
end = n + C.fut - 1
C.position(E_HI, SL, TP2, i0=n + 2, i1=end)
a, b = 3568.12, 3539.07
for r in (0.382, 0.5):
    p = b + (a - b) * r
    C.dash(p, '30/12 18:30', n + 1, BLUE, None, gap=8)
C.candles()
C.dash(3557.45, '30/12 14:30', end, RED, None, gap=6)
C.text('30/12 10:00', 3559.6, 'Đáy sóng 1 · 3.557,5', RED, 13, anchor='mm')
C.dash(SL, n + 2, end, RED, 'SL : 3.558', lpos='r', size=16)
C.dash(E_LO, n + 2, end, BLUE, None)
C.dash(E_HI, n + 2, end, BLUE, 'Sell 3.550–3.553', lpos='r', size=16)
C.text(n + 2, 3548.0, 'Fibo 0.382–0.5 sóng 3', BLUE, 12, anchor='lm')
C.dash(TP1, n + 2, end, GREEN, 'TP1 3.536 (sóng 5 = sóng 1)', lpos='r', size=15)
C.dash(TP2, n + 2, end, GREEN, 'TP2 3.527 (1.618 sóng 1)', lpos='rb', size=15)
C.wave('30/12 13:00', 3571.94, '0', True, GREY, off=30)
C.wave('30/12 14:30', 3557.45, '1', False, BLUE, off=30)
C.wave('30/12 15:00', 3568.12, '2', True, BLUE, off=30)
C.wave('30/12 18:30', 3539.07, '3', False, BLUE, off=30)
C.path([(n - 1, c[-1]['c']), (n + 3, 3551.5), (n + 9, TP1), (n + 11, 3542), (n + 15, TP2)])
C.wave(n + 3, 3551.5, '4', True, BLUE, off=30)
C.wave(n + 15, TP2, '5', False, BLUE, off=30)
C.tag('30/12 13:00', 3571.94 + 4, '3,571.940')
C.tag('30/12 08:00', 3533.04 - 6, '3,533.040')
C.finish('/home/claude/out/crow4_1.jpg')
text_card('/home/claude/out/crow4_2.png', 'Elliott + Fibo Sell', SUB, [
    'Kèo Buy sáng nay chưa kịp về vùng vào 3.542–3.545 thì giá đã chạy thẳng lên 3.571,9 lúc 13:00, vượt TP1 3.570 nên kèo hết hiệu lực, mình không tính. Nhịp tăng 3.533 → 3.571,9 chỉ là nhịp hồi, Fibo 0.43 của cả đợt giảm 3.623 → 3.533.',
    'Từ đỉnh 3.571,9 vàng giảm lại thành sóng đẩy mới: sóng 1 xuống 3.557,5, sóng 2 hồi 3.568,1 (không vượt điểm đầu 3.571,9), sóng 3 đổ xuống 3.539,1, dài gấp đôi sóng 1. Giá đang ở cuối sóng 3, chờ sóng 4 hồi lên.',
    'Mình canh Sell 3.550–3.553, vùng Fibo 0.382–0.5 của sóng 3 (3.550,2–3.553,6). SL 3.558, trên đáy sóng 1 3.557,5: sóng 4 không được chồng lên vùng giá sóng 1, giá vượt đó thì cách đếm sai, mình cắt.',
    'TP1 3.536: sóng 5 = sóng 1. TP2 3.527: sóng 5 = 1.618 sóng 1, dưới đáy 3.533 sáng nay. Chạm TP1 thì dời SL về điểm vào.',
    'Giá giảm thẳng không hồi về 3.550 thì mình bỏ lệnh chờ, không đuổi. Rủi ro tối đa 1–2% tài khoản.',
], [('Entry', '3.550–3.553', BLUE), ('SL', '3.558', RED), ('TP1 / TP2', '3.536 / 3.527', GREEN)], 'CrowConcept 4.0')
