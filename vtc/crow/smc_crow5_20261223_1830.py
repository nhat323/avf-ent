import json
from chartlib import *
allc = json.load(open('mon.json')); T = [x['t'] for x in allc]
c = allc[T.index('22/12 23:00'):]
n = len(c)
C = Chart(c, 3570, 3638, fut=18, title='SMC + Liquidity Buy Setup', sub='XAUUSD · M30 · Thứ Tư 23/12 · 18:30', brand='CrowConcept 5.0')
C.axis()
E_LO, E_HI, SL, TP1, TP2 = 3592, 3595, 3582, 3620, 3630
end = n + C.fut - 1
C.position(E_HI, SL, TP2, i0=n + 3, i1=end)
C.zone('23/12 13:00', n + 2, 3589.47, 3598.87, (40, 150, 90, 55), 'OB 13:00', GREEN, 'r')
C.zone('23/12 14:00', n + 2, 3597.51, 3600.49, (60, 110, 200, 45), 'FVG', BLUE, 'l')
C.candles()
C.dash(3597.9, '23/12 16:00', n + 2, GREY, 'EQ 50% · 3.597,9', lpos='lt', size=13, gap=8)
C.dash(3585.64, '23/12 00:30', '23/12 12:00', RED, None, gap=6)
C.text('23/12 06:00', 3583.3, 'SSL 3.585,6 bị quét', RED, 14)
C.dash(3606.98, '23/12 10:00', '23/12 14:30', BLUE, None, gap=6)
C.text('23/12 12:30', 3609.2, 'CHoCH', BLUE, 15)
C.dash(3612.4, '23/12 09:30', end, GREEN, None, gap=6)
C.text('23/12 13:00', 3615.0, 'BSL 2 đỉnh 3.612', GREEN, 14)
C.text('23/12 12:00', 3583.2 - 2.8, 'LL 3.583,2', INK, 14)
C.dash(3620.7, '22/12 23:00', n + 2, GREEN, 'BSL 3.620,7', lpos='lt', size=13, gap=6)
C.dash(SL, n + 3, end, RED, 'SL : 3.582 (dưới LL)', lpos='rb', size=16)
C.dash(E_LO, n + 3, end, GREEN, None)
C.dash(E_HI, n + 3, end, GREEN, 'Buy limit 3.592–3.595', lpos='r', size=16)
C.dash(TP1, n + 3, end, GREEN, 'TP1 3.620', lpos='rb', size=16)
C.dash(TP2, n + 3, end, GREEN, 'TP2 3.630', lpos='r', size=16)
C.path([(n - 1, c[-1]['c']), (n + 3, 3593.5), (n + 9, 3613), (n + 11, 3607), (n + 17, TP2)])
C.finish('/home/claude/out/crow5_1.png')
text_card('/home/claude/out/crow5_2.png', 'SMC + Liquidity Buy', 'XAUUSD · M30 · Thứ Tư 23/12 · 18:30', [
    'Trưa nay lúc 12:00 giá quét thanh khoản dưới đáy 3.585,6 (SSL) xuống 3.583,2 rồi bật mạnh. Lúc 14:30 giá phá đỉnh thấp 3.607 (CHoCH), cấu trúc M30 chuyển sang tăng.',
    'Nhịp tăng xuất phát từ Order Block nến giảm 13:00 (3.589,5–3.598,9), phía trên còn khoảng trống FVG 3.597,5–3.600,5. Vùng vào nằm dưới mức 50% (3.597,9) của dải 3.583,2–3.612,6, tức vùng discount để canh mua.',
    'Mình canh Buy limit 3.592–3.595 trong OB. SL 3.582, dưới đáy LL 3.583,2: giá thủng đáy vừa quét thì cấu trúc tăng sai, mình cắt.',
    'Mục tiêu là thanh khoản phía trên: giá cần quét 2 đỉnh bằng 3.612 (BSL) trước. TP1 3.620, dưới đỉnh 3.620,7. TP2 3.630. Chạm TP1 thì dời SL về điểm vào.',
    'Giá chạy thẳng lên không về vùng 3.595 thì bỏ lệnh chờ, không đuổi. Rủi ro tối đa 1–2% tài khoản.',
], [('Entry', '3.592–3.595', GREEN), ('SL', '3.582', RED), ('TP1 / TP2', '3.620 / 3.630', GREEN)], 'CrowConcept 5.0')
