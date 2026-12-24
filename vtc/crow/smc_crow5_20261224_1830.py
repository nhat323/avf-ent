import json
from chartlib import *
allc = json.load(open('mon.json')); T = [x['t'] for x in allc]
c = allc[T.index('24/12 03:00'):]
n = len(c)
C = Chart(c, 3600, 3672, fut=18, title='SMC + Liquidity Buy Setup', sub='XAUUSD · M30 · Thứ Năm 24/12 · 18:30', brand='CrowConcept 5.0')
C.axis()
E_LO, E_HI, SL, TP1, TP2 = 3628, 3631, 3623, 3650, 3662
end = n + C.fut - 1
C.position(E_HI, SL, TP2, i0=n + 3, i1=end)
C.zone('24/12 10:00', n + 2, 3625.55, 3634.65, (40, 150, 90, 55), 'OB 10:00', GREEN, 'r')
C.candles()
C.dash(3644.39, '24/12 16:00', n + 2, GREY, None, gap=8)
C.text(n + 1, 3640.6, 'EQ 3.644,4', GREY, 13)
C.dash(3635.31, '24/12 09:30', '24/12 11:00', BLUE, None, gap=6)
C.text('24/12 10:30', 3639.0, 'BOS', BLUE, 15)
C.dash(3642.99, '24/12 17:30', n + 2, RED, None, gap=6)
C.text('24/12 15:30', 3640.0, 'SSL 3.643', RED, 14)
C.dash(3663.22, '24/12 13:00', end, GREEN, None, gap=6)
C.text('24/12 14:30', 3666.5, 'BSL 2 đỉnh 3.662–3.663', GREEN, 14)
C.text('24/12 10:00', 3625.55 - 3.0, 'HL 3.625,6', INK, 14)
C.text('24/12 08:00', 3605.07 - 3.0, 'HL 3.605,1', INK, 14)
C.dash(SL, n + 3, end, RED, 'SL : 3.623 (dưới HL)', lpos='rb', size=16)
C.dash(E_LO, n + 3, end, GREEN, None)
C.dash(E_HI, n + 3, end, GREEN, 'Buy limit 3.628–3.631', lpos='r', size=16)
C.dash(TP1, n + 3, end, GREEN, 'TP1 3.650', lpos='rb', size=16)
C.dash(TP2, n + 3, end, GREEN, 'TP2 3.662 (BSL)', lpos='rb', size=16)
C.path([(n - 1, c[-1]['c']), (n + 4, 3629.5), (n + 10, TP1), (n + 12, 3644), (n + 17, TP2)])
C.finish('/home/claude/out/crow5_1.png')
text_card('/home/claude/out/crow5_2.png', 'SMC + Liquidity Buy', 'XAUUSD · M30 · Thứ Năm 24/12 · 18:30', [
    'Cấu trúc M30 vẫn tăng: sau HL 3.605,1, giá phá đỉnh 3.635,3 (BOS) lúc 11:00, tạo HL mới 3.625,6 rồi lên 2 đỉnh gần bằng nhau 3.662,1 và 3.663,2. Chiều tối giá hồi về quanh mức 50% (EQ 3.644,4) của nhịp 3.625,6–3.663,2.',
    'Dưới giá còn cụm đáy 3.643–3.644 (SSL), dễ bị quét. Bên dưới là Order Block nến giảm 10:00 (3.625,6–3.634,7), nơi xuất phát nhịp phá đỉnh, nằm sâu trong vùng discount.',
    'Mình canh Buy limit 3.628–3.631 ở nửa dưới OB. SL 3.623, dưới HL 3.625,6: thủng đáy này thì cấu trúc tăng gãy, mình cắt.',
    'TP1 3.650, TP2 3.662 ngay dưới thanh khoản 2 đỉnh 3.662–3.663 (BSL). Chạm TP1 thì dời SL về điểm vào.',
    'Tối nay áp lễ, đóng sớm, mai nghỉ Giáng sinh, thanh khoản mỏng. Giá bật lên không về vùng 3.631 thì bỏ lệnh chờ, không đuổi. Rủi ro tối đa 1–2% tài khoản.',
], [('Entry', '3.628–3.631', GREEN), ('SL', '3.623', RED), ('TP1 / TP2', '3.650 / 3.662', GREEN)], 'CrowConcept 5.0')
