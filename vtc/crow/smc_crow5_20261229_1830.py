import json
from chartlib import *
allc = json.load(open('mon.json')); T = [x['t'] for x in allc]
c = allc[T.index('29/12 02:00'):]
n = len(c)
SUB = 'XAUUSD · M30 · Thứ Ba 29/12 · 18:30'
C = Chart(c, 3572, 3632, fut=16, title='SMC + Liquidity Sell Setup', sub=SUB, brand='CrowConcept 5.0')
C.axis()
E_LO, E_HI, SL, TP1, TP2 = 3604, 3607, 3613, 3590, 3583
end = n + C.fut - 1
C.position(E_LO, SL, TP2, i0=n + 3, i1=end)
C.zone('29/12 16:30', n + 2, 3605.55, 3611.41, (200, 60, 80, 60), 'OB', RED, 'r')
C.zone('29/12 17:30', n + 2, 3596.19, 3600.62, (40, 90, 220, 45), 'FVG', BLUE, 'r')
C.candles()
C.dash(3604.29, '29/12 15:30', n + 2, GREY, None, gap=8)
C.text('29/12 13:00', 3604.29, 'EQ 3.604,3', GREY, 12, anchor='mm')
C.dash(3621.17, '29/12 14:00', '29/12 16:30', GREEN, None, gap=6)
C.text('29/12 13:00', 3625.5, 'Quét BSL 3.621 → 3.623,3', RED, 13, anchor='mm')
C.dash(3602.37, '29/12 12:30', '29/12 17:00', BLUE, None, gap=6)
C.text('29/12 12:00', 3600.0, 'BOS 3.602,4', BLUE, 13)
C.text('29/12 17:00', 3615.2, 'LH 3.611,4', INK, 13)
C.dash(3585.26, '29/12 17:30', end, GREEN, None, gap=6)
C.text('29/12 15:00', 3585.26, 'SSL 3.585,3', GREEN, 13, anchor='mm')
C.dash(SL, n + 3, end, RED, 'SL : 3.613', lpos='r', size=16)
C.dash(E_HI, n + 3, end, BLUE, None)
C.dash(E_LO, n + 3, end, BLUE, 'Sell limit 3.604–3.607', lpos='rb', size=16)
C.dash(TP1, n + 3, end, GREEN, 'TP1 3.590', lpos='r', size=16)
C.dash(TP2, n + 3, end, GREEN, 'TP2 3.583', lpos='rb', size=16)
C.path([(n - 1, c[-1]['c']), (n + 4, 3605.5), (n + 10, TP1), (n + 12, 3596), (n + 15, TP2)])
C.finish('/home/claude/out/crow5_1.jpg')
text_card('/home/claude/out/crow5_2.png', 'SMC + Liquidity Sell', SUB, [
    'Kèo Buy sáng nay khớp lúc 11:30, chạm TP1 3.620 lúc 14:00 rồi giá quay về điểm vào lúc 17:00: SL đã dời về điểm vào nên kèo đóng hòa vốn.',
    'Chiều nay vàng quét thanh khoản đỉnh 3.621 lên 3.623,3 rồi đảo chiều, phá đáy 3.602,4 (BOS giảm) xuống 3.585,3. Đỉnh thấp hơn (LH) ở 3.611,4, để lại FVG 3.596,2–3.600,6.',
    'Mình canh Sell limit 3.604–3.607: Order Block 3.605,5–3.611,4 nằm trong vùng premium trên EQ 3.604,3 của nhịp 3.623,3–3.585,3. SL 3.613, trên LH 3.611,4: giá vượt đó thì cấu trúc giảm hỏng, mình cắt.',
    'TP1 3.590, TP2 3.583 sau khi quét thanh khoản đáy 3.585,3 (SSL). Chạm TP1 thì dời SL về điểm vào.',
    'Giá giảm thẳng không hồi về 3.604 thì bỏ lệnh chờ, không đuổi. Rủi ro tối đa 1–2% tài khoản.',
], [('Entry', '3.604–3.607', BLUE), ('SL', '3.613', RED), ('TP1 / TP2', '3.590 / 3.583', GREEN)], 'CrowConcept 5.0')
