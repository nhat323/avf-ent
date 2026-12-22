import json
from chartlib import *
c = json.load(open('mon.json'))[-40:]
n = len(c)
C = Chart(c, 3585, 3660, fut=22, title='SMC + Liquidity Sell Setup', sub='XAUUSD · M30 · Thứ Ba 22/12 · 10:30', brand='CrowConcept 5.0')
C.axis()
E_LO, E_HI, SL, TP1, TP2 = 3621, 3624, 3631, 3604, 3592
end = n + C.fut - 1
C.position(E_LO, SL, TP2, i0=n + 4, i1=end)
C.zone('22/12 10:00', n + 3, 3621, 3627.64, (200, 50, 60, 55), 'OB', RED, 'r')
C.candles()
C.dash(3617.27, '22/12 02:00', end, GREY, 'EQ 50% · 3.617', lpos='rb', size=14, gap=8)
C.dash(3619.5, '22/12 08:30', '22/12 10:00', GREEN, None, gap=6)
C.text('22/12 09:00', 3633.5, 'BSL bị quét', GREEN, 14)
C.dash(3612.19, '22/12 03:00', '22/12 08:00', BLUE, None, gap=6)
C.text('22/12 05:30', 3610.2, 'BOS', BLUE, 15)
C.dash(3604.51, '22/12 08:00', end, GREEN, None, gap=6)
C.text('22/12 06:00', 3630.03 + 2.6, 'LH 3.630', INK, 15)
C.text('21/12 20:00', 3647.92 + 2.6, 'LH', INK, 15)
C.text('22/12 08:00', 3604.51 - 2.8, 'LL · SSL 3.604,5', INK, 15)
C.dash(SL, n + 4, end, RED, 'SL : 3.631 (trên LH)', lpos='r', size=16)
C.dash(E_LO, n + 4, end, RED, None)
C.dash(E_HI, n + 4, end, RED, 'Sell limit 3.621–3.624', lpos='r', size=16)
C.dash(TP1, n + 4, end, GREEN, 'TP1 3.604 (SSL)', lpos='rb', size=16)
C.dash(TP2, n + 4, end, GREEN, 'TP2 3.592 (−0.5 dải)', lpos='rb', size=16)
C.path([(n - 1, c[-1]['c']), (n + 3, 3622.5), (n + 9, 3606), (n + 12, 3612), (n + 19, TP2)])
C.finish('crow5_1.png')
text_card('crow5_2.png', 'SMC + Liquidity Sell', 'XAUUSD · M30 · Thứ Ba 22/12 · 10:30', [
    'Từ tối qua cấu trúc M30 vẫn giảm: đỉnh thấp dần 3.648 → 3.635 → 3.630, đáy thấp dần. Sáng nay giá phá đáy 3.612 (BOS) xuống 3.604,5.',
    'Nến 10:00 bật lên 3.627,6, quét thanh khoản trên 2 đỉnh bằng 3.619,5 (BSL) vào vùng premium nhưng không vượt LH 3.630, rồi bị bán ngược. Mình xem đây là cú quét lấy thanh khoản để đi tiếp xu hướng giảm.',
    'Mình canh Sell limit 3.621–3.624, vùng Order Block nến 10:00 nằm trên mức 50% của dải 3.630–3.604,5. SL 3.631, trên LH 3.630: vượt đỉnh này thì cấu trúc giảm sai, mình cắt.',
    'TP1 3.604: thanh khoản dưới đáy 3.604,5 (SSL). TP2 3.592: mở rộng −0.5 của dải. Chạm TP1 thì dời SL về điểm vào.',
    'Giá chạy thẳng xuống không hồi về vùng 3.621 thì bỏ lệnh chờ, không đuổi. Rủi ro tối đa 1–2% tài khoản.',
], [('Entry', '3.621–3.624', RED), ('SL', '3.631', RED), ('TP1 / TP2', '3.604 / 3.592', GREEN)], 'CrowConcept 5.0')
