import json
from chartlib import *
allc = json.load(open('mon.json')); T = [x['t'] for x in allc]
c = allc[T.index('28/12 15:00'):]
n = len(c)
SUB = 'XAUUSD · M30 · Thứ Ba 29/12 · 10:30'
C = Chart(c, 3576, 3640, fut=18, title='SMC + Liquidity Buy Setup', sub=SUB, brand='CrowConcept 5.0')
C.axis()
E_LO, E_HI, SL, TP1, TP2 = 3604, 3607, 3599, 3620, 3630
end = n + C.fut - 1
C.position(E_LO, SL, TP2, i0=n + 3, i1=end)
C.zone('29/12 10:00', n + 2, 3604.77, 3610.39, (40, 150, 110, 60), 'OB', GREEN, 'r')
C.candles()
C.dash(3605.32, '29/12 09:00', n + 2, GREY, None, gap=8)
C.text(n + 2, 3603.3, 'EQ 3.605,3', GREY, 12, anchor='rm')
C.dash(3582.43, '28/12 20:00', '29/12 02:30', RED, None, gap=6)
C.text('28/12 21:00', 3579.4, 'Quét SSL 3.585 → 3.582,4', RED, 13, anchor='lm')
C.dash(3600.62, '28/12 21:00', '29/12 06:00', BLUE, None, gap=6)
C.text('29/12 01:00', 3602.6, 'CHoCH 3.600,6', BLUE, 13)
C.dash(3609.29, '29/12 06:30', '29/12 08:00', BLUE, None, gap=6)
C.text('29/12 06:00', 3611.6, 'BOS', BLUE, 13)
C.text('29/12 09:00', 3592.8, 'HL 3.595,6', INK, 13)
C.text('29/12 10:30', 3598.6, 'Quét 3.601,4', RED, 12)
C.dash(3620.78, '28/12 15:00', end, GREEN, None, gap=6)
C.text('28/12 15:30', 3623.0, 'BSL 3.620,8', GREEN, 13, anchor='lm')
C.dash(3615.07, '29/12 08:30', n + 2, GREEN, None, gap=6)
C.text('29/12 07:00', 3617.3, 'BSL 2 đỉnh 3.615', GREEN, 12, anchor='lm')
C.dash(SL, n + 3, end, RED, 'SL : 3.599', lpos='r', size=16)
C.dash(E_HI, n + 3, end, BLUE, None)
C.dash(E_LO, n + 3, end, BLUE, 'Buy limit 3.604–3.607', lpos='rb', size=16)
C.dash(TP1, n + 3, end, GREEN, 'TP1 3.620', lpos='rb', size=16)
C.dash(TP2, n + 3, end, GREEN, 'TP2 3.630', lpos='r', size=16)
C.path([(n - 1, c[-1]['c']), (n + 4, 3605.5), (n + 10, TP1), (n + 12, 3614), (n + 17, TP2)])
C.finish('/home/claude/out/crow5_1.jpg')
text_card('/home/claude/out/crow5_2.png', 'SMC + Liquidity Buy', SUB, [
    'Kèo Sell tối qua không khớp: giá giảm thẳng qua TP1 mà không hồi về 3.607, kèo hết hiệu lực. Đêm qua vàng quét thanh khoản đáy 3.585 xuống 3.582,4 rồi đi ngang, sáng nay phá đỉnh 3.600,6 (CHoCH tăng) và tiếp tục phá 3.609,3 (BOS) lên 3.615.',
    'Nhịp hồi về 3.595,6 là đáy cao hơn (HL), sau đó nến 10:30 quét đáy 3.604,8 xuống 3.601,4 rồi bật lên thử lại 2 đỉnh 3.615 (BSL).',
    'Mình canh Buy limit 3.604–3.607: Order Block nến 10:00 (3.604,8–3.610,4) nằm trong vùng discount dưới EQ 3.605,3 của nhịp 3.595,6–3.615. SL 3.599, dưới đáy quét 3.601,4: giá thủng đó thì lực mua hỏng, mình cắt.',
    'TP1 3.620, ngay dưới thanh khoản đỉnh 3.620,8 (BSL). TP2 3.630. Chạm TP1 thì dời SL về điểm vào.',
    'Giá chạy thẳng lên không hồi về 3.607 thì bỏ lệnh chờ, không đuổi. Rủi ro tối đa 1–2% tài khoản.',
], [('Entry', '3.604–3.607', BLUE), ('SL', '3.599', RED), ('TP1 / TP2', '3.620 / 3.630', GREEN)], 'CrowConcept 5.0')
