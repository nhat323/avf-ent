import json
from chartlib import *
allc = json.load(open('mon.json')); T = [x['t'] for x in allc]
c = allc[T.index('24/12 12:00'):]
n = len(c)
SUB = 'XAUUSD · M30 · Thứ Hai 28/12 · 10:30'
C = Chart(c, 3560, 3672, fut=18, title='SMC + Liquidity Sell Setup', sub=SUB, brand='CrowConcept 5.0')
C.axis()
E_LO, E_HI, SL, TP1, TP2 = 3604, 3607, 3613, 3588, 3570
end = n + C.fut - 1
C.position(E_LO, SL, TP2, i0=n + 3, i1=end)
gx = (C.px('24/12 18:30') + C.px('28/12 05:00')) / 2
for yy in range(int(C.Y0), int(C.Y1), 14 * S):
    C.d.line([(gx, yy), (gx, yy + 7 * S)], fill=GREY, width=S)
C.text('24/12 18:30', 3669, 'Nghỉ lễ 25–27/12', GREY, 13, anchor='lm')
C.zone('28/12 09:30', n + 2, 3596.73, 3606.85, (200, 60, 70, 55), 'FVG', RED, 'r')
C.candles()
C.dash(3604.88, '28/12 09:00', n + 2, GREY, None, gap=8)
C.text('28/12 08:00', 3602.0, 'EQ 3.604,9', GREY, 13)
C.dash(3640.87, '28/12 05:30', '28/12 08:30', GREEN, None, gap=6)
C.text('28/12 07:00', 3646.5, 'Quét BSL 3.640,9', GREEN, 13)
C.dash(3615.83, '28/12 07:00', '28/12 09:00', BLUE, None, gap=6)
C.text('28/12 06:30', 3613.5, 'BOS 3.615,8', BLUE, 13)
C.text('28/12 09:30', 3621.5, 'LH 3.619,6', INK, 13, anchor='lm')
C.dash(3590.17, '28/12 10:00', n + 2, RED, None, gap=6)
C.text('28/12 09:00', 3587.0, 'SSL 3.590,2', RED, 13)
C.dash(3568.75, '24/12 12:00', end, RED, None, gap=6)
C.text('24/12 15:00', 3571.5, 'SSL đáy 23/12 · 3.568,8', RED, 13)
C.dash(SL, n + 3, end, RED, 'SL : 3.613', lpos='r', size=16)
C.dash(E_HI, n + 3, end, RED, None)
C.dash(E_LO, n + 3, end, RED, 'Sell limit 3.604–3.607', lpos='rb', size=16)
C.dash(TP1, n + 3, end, GREEN, 'TP1 3.588', lpos='rb', size=16)
C.dash(TP2, n + 3, end, GREEN, 'TP2 3.570', lpos='r', size=16)
C.path([(n - 1, c[-1]['c']), (n + 5, 3605.5), (n + 10, TP1), (n + 12, 3594), (n + 17, TP2)])
C.finish('/home/claude/out/crow5_1.jpg')
text_card('/home/claude/out/crow5_2.png', 'SMC + Liquidity Sell', SUB, [
    'Kèo Buy tối 24/12 khớp rồi dính SL sáng nay. Cấu trúc M30 đã đảo: giá quét BSL 3.640,9 lên 3.642,9 lúc 8:00 rồi sập, phá đáy 3.615,8 (BOS), để lại LH 3.619,6 và xuống đáy mới 3.590,2.',
    'Nến giảm mạnh 9:30 để lại FVG 3.596,7–3.606,9. Nửa trên FVG nằm trong vùng premium, trên EQ 3.604,9 của nhịp 3.619,6–3.590,2.',
    'Mình canh Sell limit 3.604–3.607 ở mép trên FVG. SL 3.613, trên nến xuất phát nhịp phá 3.611: giá lấp hết FVG và đứng trên đó thì lực bán yếu, mình cắt.',
    'TP1 3.588, dưới đáy 3.590,2 (SSL). TP2 3.570, ngay trên thanh khoản đáy 23/12 3.568,8. Chạm TP1 thì dời SL về điểm vào.',
    'Giá giảm thẳng không hồi về 3.604 thì bỏ lệnh chờ, không đuổi. Đầu tuần sau lễ biến động mạnh, rủi ro tối đa 1–2% tài khoản.',
], [('Entry', '3.604–3.607', RED), ('SL', '3.613', RED), ('TP1 / TP2', '3.588 / 3.570', GREEN)], 'CrowConcept 5.0')
