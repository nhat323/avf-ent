import json
from chartlib import *
allc = json.load(open('mon.json')); T = [x['t'] for x in allc]
c = allc[T.index('23/12 20:00'):]
n = len(c)
C = Chart(c, 3562, 3658, fut=18, title='SMC + Liquidity Buy Setup', sub='XAUUSD · M30 · Thứ Năm 24/12 · 10:30', brand='CrowConcept 5.0')
C.axis()
E_LO, E_HI, SL, TP1, TP2 = 3613, 3616, 3603, 3638, 3650
end = n + C.fut - 1
C.position(E_HI, SL, TP2, i0=n + 3, i1=end)
C.zone('24/12 08:00', n + 2, 3605.07, 3615.72, (40, 150, 90, 55), 'OB 08:00', GREEN, 'r')
C.zone('24/12 08:30', n + 2, 3615.72, 3620.56, (60, 110, 200, 45), 'FVG · EQ 50% 3.620', BLUE, 'r')
C.candles()
C.dash(3620.19, '24/12 09:30', n + 2, GREY, None, gap=8)
C.dash(3575.26, '23/12 20:30', '24/12 00:00', RED, None, gap=6)
C.text('24/12 00:00', 3571.0, 'SSL bị quét', RED, 14)
C.dash(3612.6, '23/12 21:00', '24/12 02:30', BLUE, None, gap=6)
C.text('24/12 01:00', 3615.0, 'CHoCH', BLUE, 15)
C.dash(3626.34, '24/12 05:00', '24/12 09:30', BLUE, None, gap=6)
C.text('24/12 07:00', 3629.0, 'BOS', BLUE, 15)
C.dash(3635.31, '24/12 09:30', end, GREEN, None, gap=6)
C.text(n + 1, 3638.0, 'BSL 3.635,3', GREEN, 14)
C.text('23/12 22:00', 3568.75 - 3.2, 'LL 3.568,8', INK, 14)
C.text('24/12 08:00', 3605.07 - 3.0, 'HL 3.605,1', INK, 14)
C.dash(SL, n + 3, end, RED, 'SL : 3.603 (dưới HL)', lpos='rb', size=16)
C.dash(E_LO, n + 3, end, GREEN, None)
C.dash(E_HI, n + 3, end, GREEN, 'Buy limit 3.613–3.616', lpos='r', size=16)
C.dash(TP1, n + 3, end, GREEN, 'TP1 3.638', lpos='rb', size=16)
C.dash(TP2, n + 3, end, GREEN, 'TP2 3.650', lpos='r', size=16)
C.path([(n - 1, c[-1]['c']), (n + 3, 3614.5), (n + 9, 3638), (n + 11, 3630), (n + 17, TP2)])
C.finish('/home/claude/out/crow5_1.png')
text_card('/home/claude/out/crow5_2.png', 'SMC + Liquidity Buy', 'XAUUSD · M30 · Thứ Năm 24/12 · 10:30', [
    'Tối qua giá quét thanh khoản dưới các đáy 3.575 (SSL) xuống 3.568,8 lúc 22:00 rồi bật mạnh. Đêm qua giá phá cụm đỉnh 3.612,6 (CHoCH), sáng nay phá tiếp đỉnh 3.626,3 (BOS) lên 3.635,3. Cấu trúc M30 đã tăng rõ.',
    'Nhịp phá đỉnh xuất phát từ Order Block nến giảm 08:00 (3.605,1–3.615,7), ngay trên là khoảng trống FVG 3.615,7–3.620,6. Vùng vào nằm dưới mức 50% (3.620,2) của dải 3.605,1–3.635,3, tức vùng discount.',
    'Mình canh Buy limit 3.613–3.616, chỗ FVG gặp mép trên OB. SL 3.603, dưới đáy HL 3.605,1: thủng đáy này thì nhịp tăng sai, mình cắt.',
    'Mục tiêu là thanh khoản trên đỉnh 3.635,3 (BSL). TP1 3.638 khi giá quét đỉnh này, TP2 3.650. Chạm TP1 thì dời SL về điểm vào.',
    'Hôm nay áp lễ Giáng sinh, thanh khoản mỏng. Giá chạy thẳng lên không về vùng 3.616 thì bỏ lệnh chờ, không đuổi. Rủi ro tối đa 1–2% tài khoản.',
], [('Entry', '3.613–3.616', GREEN), ('SL', '3.603', RED), ('TP1 / TP2', '3.638 / 3.650', GREEN)], 'CrowConcept 5.0')
