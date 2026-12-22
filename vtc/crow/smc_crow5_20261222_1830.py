import json
from chartlib import *
allc = json.load(open('mon.json')); T = [x['t'] for x in allc]
c = allc[T.index('22/12 07:30'):]
n = len(c)
C = Chart(c, 3562, 3632, fut=18, title='SMC + Liquidity Sell Setup', sub='XAUUSD · M30 · Thứ Ba 22/12 · 18:30', brand='CrowConcept 5.0')
C.axis()
E_LO, E_HI, SL, TP1, TP2 = 3597, 3600, 3605, 3582, 3572
end = n + C.fut - 1
C.position(E_LO, SL, TP2, i0=n + 3, i1=end)
C.zone('22/12 15:30', n + 2, 3597, 3601.29, (200, 50, 60, 55), 'OB 15:30', RED, 'r')
C.candles()
C.dash(3593.6, '22/12 16:00', n + 2, GREY, 'EQ 50% · 3.593,6', lpos='lt', size=13, gap=8)
C.dash(3604.02, '22/12 14:30', n + 2, GREEN, None, gap=6)
C.text('22/12 15:00', 3607.5, 'BSL 2 đỉnh 3.604', GREEN, 14)
C.dash(3589.38, '22/12 14:00', '22/12 17:00', BLUE, None, gap=6)
C.text('22/12 15:30', 3587.2, 'BOS', BLUE, 15)
C.dash(3583.13, '22/12 17:00', end, GREEN, None, gap=6)
C.text('22/12 10:00', 3627.64 + 2.6, 'LH 3.627,6', INK, 14)
C.text('22/12 13:00', 3611.15 + 2.6, 'LH 3.611', INK, 14)
C.text('22/12 18:00', 3595.18 + 2.6, 'LH', INK, 14)
C.text('22/12 17:00', 3583.13 - 2.8, 'LL · SSL 3.583', INK, 14)
C.dash(SL, n + 3, end, RED, 'SL : 3.605 (trên BSL)', lpos='r', size=16)
C.dash(E_LO, n + 3, end, RED, None)
C.dash(E_HI, n + 3, end, RED, 'Sell limit 3.597–3.600', lpos='rb', size=16)
C.dash(TP1, n + 3, end, GREEN, 'TP1 3.582 (dưới SSL)', lpos='rb', size=16)
C.dash(TP2, n + 3, end, GREEN, 'TP2 3.572 (−0.5 dải)', lpos='rb', size=16)
C.path([(n - 1, c[-1]['c']), (n + 3, 3598.5), (n + 9, 3584), (n + 12, 3590), (n + 17, TP2)])
C.finish('/home/claude/out/crow5_1.png')
text_card('/home/claude/out/crow5_2.png', 'SMC + Liquidity Sell', 'XAUUSD · M30 · Thứ Ba 22/12 · 18:30', [
    'Cấu trúc M30 vẫn giảm cả ngày: đỉnh thấp dần 3.627,6 → 3.611 → 3.604 → 3.595, đáy thấp dần. Lúc 17:00 giá phá đáy 3.589,4 (BOS) xuống 3.583,1.',
    'Nhịp phá xuất phát từ 2 đỉnh bằng 3.604, Order Block là nến tăng 15:30 (3.597–3.601). Vùng này nằm trên mức 50% (3.593,6) của dải 3.604–3.583, tức vùng premium để canh bán.',
    'Mình canh Sell limit 3.597–3.600. SL 3.605, trên 2 đỉnh bằng 3.604 (BSL): giá quét lên vượt hẳn vùng này thì cấu trúc giảm sai, mình cắt.',
    'TP1 3.582: thanh khoản dưới đáy 3.583,1 (SSL). TP2 3.572: mở rộng −0.5 của dải. Chạm TP1 thì dời SL về điểm vào.',
    'Giá rơi thẳng không hồi về vùng 3.597 thì bỏ lệnh chờ, không đuổi. Rủi ro tối đa 1–2% tài khoản.',
], [('Entry', '3.597–3.600', RED), ('SL', '3.605', RED), ('TP1 / TP2', '3.582 / 3.572', GREEN)], 'CrowConcept 5.0')
