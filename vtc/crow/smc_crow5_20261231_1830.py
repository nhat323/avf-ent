import json
from chartlib import *
allc = json.load(open('mon.json')); T = [x['t'] for x in allc]
c = allc[T.index('30/12 17:00'):]
n = len(c)
SUB = 'XAUUSD · M30 · Thứ Năm 31/12 · 18:30'
C = Chart(c, 3500, 3606, fut=16, title='SMC + Liquidity Buy Setup', sub=SUB, brand='CrowConcept 5.0')
C.axis()
E_LO, E_HI, SL, TP1, TP2 = 3540, 3543, 3528, 3576, 3598
end = n + C.fut - 1
C.position(E_HI, SL, TP2, i0=n + 3, i1=end)
C.zone('31/12 09:00', n + 2, 3529.7, 3540.2, (40, 90, 220, 45), None)
C.text('31/12 13:30', 3535.0, 'OB nến 09:00', BLUE, 13, anchor='mm')
C.zone('31/12 09:00', n + 2, 3540.2, 3548.7, (40, 160, 90, 40))
C.text('31/12 12:00', 3546.2, 'FVG 3.540,2–3.548,7', GREEN, 13, anchor='mm')
C.candles()
C.dash(3543.8, '31/12 03:00', n + 2, GREY, None, gap=8)
C.text('31/12 04:00', 3540.0, 'EQ 3.543,8', GREY, 12, anchor='mm')
C.text('31/12 08:00', 3504.0, 'LL 3.509,3', RED, 13, anchor='mm')
C.dash(3558.59, '30/12 22:00', '31/12 09:30', BLUE, None, gap=6)
C.text('31/12 01:30', 3562.0, 'BOS 3.558,6', BLUE, 13)
C.dash(3578.33, '31/12 10:30', end, GREEN, None, gap=6)
C.text('31/12 12:30', 3582.0, 'BSL 3 đỉnh 3.578', GREEN, 13, anchor='mm')
C.dash(3555.72, '31/12 15:30', '31/12 17:00', RED, None, gap=6)
C.text('31/12 14:30', 3552.5, 'CHoCH nội bộ', RED, 12, anchor='mm')
C.dash(3548.71, '31/12 17:30', n + 2, GREEN, None, gap=6)
C.text('31/12 16:30', 3545.5, 'SSL 3.548,7', GREEN, 12, anchor='mm')
C.dash(3599.32, '30/12 17:00', end, GREEN, None, gap=6)
C.text('30/12 21:00', 3602.0, 'BSL 3.599,3 (đỉnh 29/12)', GREEN, 13, anchor='mm')
C.dash(SL, n + 3, end, RED, 'SL : 3.528', lpos='rb', size=16)
C.dash(E_LO, n + 3, end, BLUE, None)
C.dash(E_HI, n + 3, end, BLUE, 'Buy limit 3.540–3.543', lpos='r', size=16)
C.dash(TP1, n + 3, end, GREEN, 'TP1 3.576', lpos='rb', size=16)
C.dash(TP2, n + 3, end, GREEN, 'TP2 3.598', lpos='rb', size=16)
C.path([(n - 1, c[-1]['c']), (n + 4, 3541.5), (n + 10, TP1), (n + 12, 3566), (n + 15, TP2)])
C.finish('/home/claude/out/crow5_1.jpg')
text_card('/home/claude/out/crow5_2.png', 'SMC + Liquidity Buy', SUB, [
    'Kèo Buy sáng nay không khớp: giá không về vùng 3.538–3.541 mà chạy lên 3.578 lúc 11:00, vượt TP1 3.575, nên kèo hết hiệu lực.',
    'Cấu trúc lớn vẫn tăng: đáy 3.509,3 sáng nay giữ nguyên, đỉnh 3.578 chạm 3 lần tạo cụm thanh khoản BSL. Chiều nay giá hồi, nến 17:00 thủng đáy 3.555,7 (CHoCH nội bộ) xuống 3.548,7 – đây là nhịp điều chỉnh về vùng discount.',
    'Mình canh Buy limit 3.540–3.543: dưới EQ 3.543,8 của nhịp 3.509–3.578, đáy FVG trùng đỉnh nến gốc 09:00 (OB 3.529,7–3.540,2), lại nằm dưới SSL 3.548,7 nên chờ giá quét đáy rồi mới vào. SL 3.528, dưới OB: thủng đó là cấu trúc tăng hỏng, mình cắt.',
    'TP1 3.576, dưới cụm đỉnh 3.578. TP2 3.598, dưới thanh khoản đỉnh 3.599,3 hôm 29/12. Chạm TP1 thì dời SL về điểm vào.',
    'Giá chạy thẳng lên không về 3.543 thì bỏ lệnh chờ, không đuổi. Rủi ro tối đa 1–2% tài khoản; đêm giao thừa thanh khoản mỏng, 01/01 nghỉ.',
], [('Entry', '3.540–3.543', BLUE), ('SL', '3.528', RED), ('TP1 / TP2', '3.576 / 3.598', GREEN)], 'CrowConcept 5.0')
