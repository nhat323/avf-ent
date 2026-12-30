import json
from chartlib import *
allc = json.load(open('mon.json')); T = [x['t'] for x in allc]
c = allc[T.index('29/12 20:00'):]
n = len(c)
SUB = 'XAUUSD · M30 · Thứ Tư 30/12 · 10:30'
C = Chart(c, 3526, 3604, fut=16, title='SMC + Liquidity Buy Setup', sub=SUB, brand='CrowConcept 5.0')
C.axis()
E_LO, E_HI, SL, TP1, TP2 = 3540, 3543, 3531, 3565, 3580
end = n + C.fut - 1
C.position(E_HI, SL, TP2, i0=n + 3, i1=end)
C.zone('30/12 08:00', n + 2, 3533.87, 3548.23, (40, 90, 220, 45), 'OB', BLUE, 'r')
C.candles()
C.dash(3545.25, '30/12 08:00', n + 2, GREY, None, gap=8)
C.text('30/12 06:30', 3549.2, 'EQ 3.545,3', GREY, 12, anchor='mm')
C.dash(3537.44, '30/12 02:30', '30/12 08:00', GREEN, None, gap=6)
C.text('30/12 01:30', 3534.6, 'Quét SSL 3.537,4 → 3.533', RED, 13, anchor='mm')
C.dash(3551.14, '30/12 07:30', '30/12 08:30', BLUE, None, gap=6)
C.text('30/12 05:30', 3553.4, 'CHoCH 3.551,1', BLUE, 13)
C.dash(3566.84, '29/12 22:30', end, GREEN, None, gap=6)
C.text('30/12 01:00', 3569.3, 'BSL 3.566,3–3.566,8', GREEN, 13, anchor='mm')
C.dash(SL, n + 3, end, RED, 'SL : 3.531', lpos='rb', size=16)
C.dash(E_LO, n + 3, end, BLUE, None)
C.dash(E_HI, n + 3, end, BLUE, 'Buy limit 3.540–3.543', lpos='r', size=16)
C.dash(TP1, n + 3, end, GREEN, 'TP1 3.565', lpos='lb', size=16)
C.dash(TP2, n + 3, end, GREEN, 'TP2 3.580', lpos='r', size=16)
C.path([(n - 1, c[-1]['c']), (n + 4, 3541.5), (n + 10, TP1), (n + 12, 3558), (n + 15, TP2)])
C.finish('/home/claude/out/crow5_1.jpg')
text_card('/home/claude/out/crow5_2.png', 'SMC + Liquidity Buy', SUB, [
    'Kèo Sell tối qua không khớp: giá chỉ hồi lên 3.599,3 rồi đổ thẳng qua TP1 lúc 21:30, nên kèo hết hiệu lực.',
    'Sáng nay vàng quét thanh khoản đáy 3.537,4 (SSL) xuống 3.533 lúc 08:00, rồi nến 08:30 đảo chiều mạnh lên 3.557,5, phá đỉnh thấp gần nhất 3.551,1: CHoCH tăng.',
    'Mình canh Buy limit 3.540–3.543: Order Block nến 08:00, nằm trong vùng discount dưới EQ 3.545,3 của nhịp 3.533–3.557,5. SL 3.531, dưới đáy vừa quét 3.533: thủng đó thì cấu trúc tăng hỏng, mình cắt.',
    'TP1 3.565, ngay dưới cụm đỉnh 3.566,3–3.566,8 (BSL). TP2 3.580. Chạm TP1 thì dời SL về điểm vào.',
    'Giá chạy thẳng lên không về 3.543 thì bỏ lệnh chờ, không đuổi. Rủi ro tối đa 1–2% tài khoản.',
], [('Entry', '3.540–3.543', BLUE), ('SL', '3.531', RED), ('TP1 / TP2', '3.565 / 3.580', GREEN)], 'CrowConcept 5.0')
