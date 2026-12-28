import json
from chartlib import *
allc = json.load(open('mon.json')); T = [x['t'] for x in allc]
c = allc[T.index('28/12 05:00'):]
n = len(c)
SUB = 'XAUUSD · M30 · Thứ Hai 28/12 · 18:30'
C = Chart(c, 3576, 3650, fut=18, title='SMC + Liquidity Sell Setup', sub=SUB, brand='CrowConcept 5.0')
C.axis()
E_LO, E_HI, SL, TP1, TP2 = 3607, 3610, 3614, 3596, 3586
end = n + C.fut - 1
C.position(E_LO, SL, TP2, i0=n + 3, i1=end)
C.zone('28/12 13:00', n + 2, 3604.0, 3610.38, (200, 60, 70, 55), 'OB', RED, 'r')
C.candles()
C.dash(3603.09, '28/12 15:00', n + 2, GREY, None, gap=8)
C.text(n + 2, 3601.6, 'EQ 3.603,1', GREY, 12, anchor='rm')
C.dash(3619.59, '28/12 09:00', '28/12 12:30', GREEN, None, gap=6)
C.text('28/12 09:30', 3623.5, 'Quét BSL 3.619,6', GREEN, 13, anchor='lm')
C.dash(3597.12, '28/12 12:30', '28/12 15:00', BLUE, None, gap=6)
C.text('28/12 13:00', 3595.4, 'BOS 3.597,1', BLUE, 13)
C.text('28/12 13:30', 3613.5, 'LH 3.610,4', INK, 13)
C.dash(3606.27, '28/12 15:30', n + 2, GREEN, None, gap=6)
C.text('28/12 15:30', 3608.6, 'BSL 3.605–3.606', GREEN, 12, anchor='lm')
C.dash(3596.09, '28/12 17:30', n + 2, RED, None, gap=6)
C.dash(3585.39, '28/12 11:00', end, RED, None, gap=6)
C.text('28/12 05:30', 3583.2, 'SSL đáy 3.585,4', RED, 13, anchor='lm')
C.dash(SL, n + 3, end, RED, 'SL : 3.614', lpos='r', size=16)
C.dash(E_HI, n + 3, end, RED, None)
C.dash(E_LO, n + 3, end, RED, 'Sell limit 3.607–3.610', lpos='rb', size=16)
C.dash(TP1, n + 3, end, GREEN, 'TP1 3.596', lpos='rb', size=16)
C.dash(TP2, n + 3, end, GREEN, 'TP2 3.586', lpos='r', size=16)
C.path([(n - 1, c[-1]['c']), (n + 4, 3608.5), (n + 10, TP1), (n + 12, 3601), (n + 17, TP2)])
C.finish('/home/claude/out/crow5_1.jpg')
text_card('/home/claude/out/crow5_2.png', 'SMC + Liquidity Sell', SUB, [
    'Kèo Sell sáng dính SL khi nến 11:30 bật lên 3.616,6. Nhịp bật đó lên tới 3.620,8 là cú quét BSL đỉnh 3.619,6 rồi sập lại, phá đáy 3.597,1 lúc 14:30 (BOS giảm) xuống 3.587,5.',
    'Từ đó đỉnh thấp dần 3.610,4 → 3.606,3 → 3.605,3 → 3.603,2, giá nén dưới EQ 3.603,1 của nhịp 3.620,8–3.585,4. Cụm đỉnh 3.605–3.606 là BSL dễ bị quét.',
    'Mình canh Sell limit 3.607–3.610: sau khi quét BSL đó, giá chạm Order Block nến 13:00–13:30 (3.604–3.610,4) trong vùng premium. SL 3.614, trên LH 3.610,4: giá đứng trên đó thì lực bán hỏng, mình cắt.',
    'TP1 3.596, cụm đáy 3.596,1–3.596,2 (SSL). TP2 3.586, ngay trên thanh khoản đáy 3.585,4. Chạm TP1 thì dời SL về điểm vào.',
    'Giá giảm thẳng không hồi về 3.607 thì bỏ lệnh chờ, không đuổi. Rủi ro tối đa 1–2% tài khoản.',
], [('Entry', '3.607–3.610', RED), ('SL', '3.614', RED), ('TP1 / TP2', '3.596 / 3.586', GREEN)], 'CrowConcept 5.0')
