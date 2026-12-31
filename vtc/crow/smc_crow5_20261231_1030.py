import json
from chartlib import *
allc = json.load(open('mon.json')); T = [x['t'] for x in allc]
c = allc[T.index('30/12 13:00'):]
n = len(c)
SUB = 'XAUUSD · M30 · Thứ Năm 31/12 · 10:30'
C = Chart(c, 3500, 3606, fut=16, title='SMC + Liquidity Buy Setup', sub=SUB, brand='CrowConcept 5.0')
C.axis()
E_LO, E_HI, SL, TP1, TP2 = 3538, 3541, 3528, 3575, 3598
end = n + C.fut - 1
C.position(E_HI, SL, TP2, i0=n + 3, i1=end)
C.zone('31/12 09:00', n + 2, 3540.2, 3562.84, (40, 160, 90, 40), 'FVG', GREEN, 'r')
C.zone('31/12 09:00', n + 2, 3529.7, 3540.2, (40, 90, 220, 45), 'OB', BLUE, 'r')
C.candles()
C.dash(3543.09, '31/12 01:30', n + 2, GREY, None, gap=8)
C.text('31/12 02:00', 3546.0, 'EQ 3.543,1', GREY, 12, anchor='mm')
C.dash(3513.83, '31/12 00:30', '31/12 08:00', GREEN, None, gap=6)
C.text('31/12 03:00', 3507.0, 'Quét SSL 3.513,8 → 3.509,3', RED, 13, anchor='mm')
C.dash(3546.0, '31/12 06:00', '31/12 09:30', BLUE, None, gap=6)
C.text('31/12 06:30', 3550.0, 'CHoCH 3.546', BLUE, 13)
C.dash(3558.59, '30/12 22:00', '31/12 09:30', BLUE, None, gap=6)
C.text('31/12 01:30', 3562.0, 'BOS 3.558,6', BLUE, 13)
C.dash(3576.92, '31/12 10:30', end, GREEN, None, gap=6)
C.dash(3599.32, '30/12 13:00', end, GREEN, None, gap=6)
C.text('30/12 17:00', 3602.0, 'BSL 3.599,3 (đỉnh 29/12)', GREEN, 13, anchor='mm')
C.dash(SL, n + 3, end, RED, 'SL : 3.528', lpos='rb', size=16)
C.dash(E_LO, n + 3, end, BLUE, None)
C.dash(E_HI, n + 3, end, BLUE, 'Buy limit 3.538–3.541', lpos='r', size=16)
C.dash(TP1, n + 3, end, GREEN, 'TP1 3.575', lpos='rb', size=16)
C.dash(TP2, n + 3, end, GREEN, 'TP2 3.598', lpos='rb', size=16)
C.path([(n - 1, c[-1]['c']), (n + 4, 3539.5), (n + 10, TP1), (n + 12, 3566), (n + 15, TP2)])
C.finish('/home/claude/out/crow5_1.jpg')
text_card('/home/claude/out/crow5_2.png', 'SMC + Liquidity Buy', SUB, [
    'Kèo Sell tối qua không khớp: giá không hồi lên vùng 3.555–3.558 mà đổ thẳng qua TP1 lúc 19:00, nên kèo hết hiệu lực.',
    'Sáng nay vàng quét thanh khoản đáy 3.513,8 (SSL) xuống 3.509,3 lúc 08:00, rồi đảo chiều: nến 09:30 phá đỉnh thấp 3.546 (CHoCH) và vượt luôn 3.558,6 (BOS tăng), để lại khoảng trống FVG 3.540,2–3.562,8.',
    'Mình canh Buy limit 3.538–3.541: đáy FVG trùng nến gốc 09:00 (OB 3.529,7–3.540,2), nằm trong vùng discount dưới EQ 3.543,1 của nhịp 3.509–3.577. SL 3.528, dưới nến gốc: thủng đó thì lực mua hỏng, mình cắt.',
    'TP1 3.575, dưới đỉnh mới 3.576,9. TP2 3.598, dưới thanh khoản đỉnh 3.599,3 hôm 29/12. Chạm TP1 thì dời SL về điểm vào.',
    'Giá chạy thẳng lên không về 3.541 thì bỏ lệnh chờ, không đuổi. Rủi ro tối đa 1–2% tài khoản; cuối năm phiên có thể đóng sớm.',
], [('Entry', '3.538–3.541', BLUE), ('SL', '3.528', RED), ('TP1 / TP2', '3.575 / 3.598', GREEN)], 'CrowConcept 5.0')
