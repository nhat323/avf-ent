import json
from chartlib import *
allc = json.load(open('mon.json')); T = [x['t'] for x in allc]
c = allc[T.index('29/12 23:00'):]
n = len(c)
SUB = 'XAUUSD · M30 · Thứ Tư 30/12 · 18:30'
C = Chart(c, 3518, 3580, fut=16, title='SMC + Liquidity Sell Setup', sub=SUB, brand='CrowConcept 5.0')
C.axis()
E_LO, E_HI, SL, TP1, TP2 = 3555, 3558, 3563, 3540, 3532
end = n + C.fut - 1
C.position(E_LO, SL, TP2, i0=n + 3, i1=end)
C.zone('30/12 15:00', n + 2, 3557.98, 3562.4, (200, 60, 80, 60), 'OB', RED, 'r')
C.zone('30/12 15:30', n + 2, 3556.69, 3557.98, (40, 90, 220, 45), 'FVG', BLUE, 'r')
C.candles()
C.dash(3555.5, '30/12 13:00', n + 2, GREY, None, gap=8)
C.text('30/12 09:30', 3555.5, 'EQ 3.555,5', GREY, 12, anchor='mm')
C.text('30/12 13:00', 3574.6, 'HH 3.571,9', INK, 13, anchor='mm')
C.text('30/12 15:00', 3572.0, 'LH 3.568,1', INK, 13, anchor='mm')
C.dash(3557.45, '30/12 14:30', '30/12 15:30', BLUE, None, gap=6)
C.text('30/12 14:00', 3554.0, 'CHoCH', BLUE, 13, anchor='mm')
C.dash(3545.22, '30/12 09:00', '30/12 17:30', BLUE, None, gap=6)
C.text('30/12 12:30', 3543.2, 'BOS 3.545,2', BLUE, 13, anchor='mm')
C.dash(3533.04, '30/12 08:00', end, GREEN, None, gap=6)
C.text('30/12 03:30', 3530.8, 'SSL 3.537,4 / 3.533', GREEN, 13, anchor='mm')
C.dash(SL, n + 3, end, RED, 'SL : 3.563', lpos='r', size=16)
C.dash(E_HI, n + 3, end, BLUE, None)
C.dash(E_LO, n + 3, end, BLUE, 'Sell limit 3.555–3.558', lpos='rb', size=16)
C.dash(TP1, n + 3, end, GREEN, 'TP1 3.540', lpos='r', size=16)
C.dash(TP2, n + 3, end, GREEN, 'TP2 3.532', lpos='rb', size=16)
C.path([(n - 1, c[-1]['c']), (n + 4, 3556.5), (n + 10, TP1), (n + 12, 3546), (n + 15, TP2)])
C.finish('/home/claude/out/crow5_1.jpg')
text_card('/home/claude/out/crow5_2.png', 'SMC + Liquidity Sell', SUB, [
    'Kèo Buy sáng nay không khớp: giá chưa về 3.540–3.543 đã chạy lên 3.566 lúc 12:00, qua TP1 3.565, nên kèo hết hiệu lực.',
    'Sau đỉnh 3.571,9 (HH) lúc 13:00, vàng làm đỉnh thấp hơn 3.568,1 (LH), phá đáy 3.557,5 (CHoCH giảm) rồi phá tiếp 3.545,2 (BOS). Cấu trúc ngắn hạn đã quay sang giảm, giá đang dồn xuống vùng thanh khoản đáy 3.537,4 / 3.533 (SSL).',
    'Mình canh Sell limit 3.555–3.558: FVG 3.556,7–3.558 sát dưới Order Block nến 15:00 (3.558–3.562,4), nằm trong vùng premium trên EQ 3.555,5. SL 3.563, trên OB: giá vượt đó thì cấu trúc giảm hỏng, mình cắt.',
    'TP1 3.540 ở cụm đáy chiều nay. TP2 3.532, dưới đáy 3.533 sau khi quét SSL. Chạm TP1 thì dời SL về điểm vào.',
    'Giá giảm thẳng không hồi về 3.555 thì bỏ lệnh chờ, không đuổi. Rủi ro tối đa 1–2% tài khoản.',
], [('Entry', '3.555–3.558', BLUE), ('SL', '3.563', RED), ('TP1 / TP2', '3.540 / 3.532', GREEN)], 'CrowConcept 5.0')
