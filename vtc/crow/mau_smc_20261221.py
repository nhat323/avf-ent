import json
from chartlib import *
c = json.load(open('mon.json'))[-52:]
n = len(c)
C = Chart(c, 3620, 3712, fut=24, title='SMC + Liquidity Sell Setup', sub='XAUUSD · M30 · Thứ Hai 21/12 · 14:00', brand='CrowConcept 5.0')
C.axis()
E_LO, E_HI, SL, TP1, TP2 = 3666, 3670, 3679, 3644, 3629
C.position(E_LO, SL, TP2, i0=n + 5)
C.zone('21/12 07:00', n + 4, 3672.53, 3685.92, (200, 50, 60, 45), 'OB M30', RED, 'r')
C.zone('21/12 08:30', n + 4, 3655.63, 3668.62, (120, 124, 132, 70), 'FVG', INK, 'r')
C.candles()
C.dash(3681.07, 0, '21/12 07:30', GREEN, None, gap=6)
C.text(8, 3681.07 + 2.6, 'BSL 3.681', GREEN, 15)
C.text('21/12 06:00', 3692.5, 'quét BSL', GREEN, 15)
C.dash(3667.84, '21/12 07:00', '21/12 09:30', BLUE, None, gap=6)
C.text('21/12 09:30', 3664.6, 'CHoCH', BLUE, 15, anchor='lm')
C.dash(3678.91, '21/12 08:30', n + C.fut - 1, RED, 'SL : 3.679 (trên LH)', lpos='r', size=16)
C.dash(E_LO, n + 5, n + C.fut - 1, RED, 'Sell limit 3.666–3.670', lpos='rb', size=16)
C.dash(TP1, '21/12 09:30', n + C.fut - 1, GREEN, 'TP1 3.644 (SSL đáy bằng)', lpos='rb', size=16)
C.dash(TP2, '18/12 22:00', n + C.fut - 1, GREEN, 'TP2 3.629 (SSL đáy 18/12)', lpos='rb', size=16)
C.text('21/12 07:30', 3687.86 + 3.5, 'HH', INK, 15)
C.text('21/12 09:00', 3678.91 + 1.5, 'LH', INK, 15)
C.path([(n - 1, c[-1]['c']), (n + 4, 3668), (n + 9, 3650), (n + 12, 3657), (n + 19, TP2)])
C.finish('crow5_1.png')
text_card('crow5_2.png', 'SMC + Liquidity Sell', 'XAUUSD · M30 · Thứ Hai 21/12 · 14:00', [
    'Phiên Á giá vọt lên 3.688, quét thanh khoản phía trên đỉnh 3.681 của thứ Năm (BSL) rồi bị bán ngược ngay.',
    'Cú rơi thủng đáy 3.667, tạo CHoCH: cấu trúc M30 chuyển sang giảm, để lại vùng FVG 3.656–3.669 và Order Block 3.673–3.686.',
    'Lúc 11:30 giá hồi lên lấp FVG tới 3.670 rồi quay xuống. Mình canh Sell limit 3.666–3.670 nếu giá hồi lại vùng premium này. SL 3.679, trên đỉnh thấp hơn (LH) 3.678,9.',
    'TP1 3.644: thanh khoản dưới 2 đáy bằng 3.645 / 3.643,7. TP2 3.629: đáy quét thứ Sáu. Chạm TP1 thì dời SL về điểm vào.',
    'Giá không hồi lên vùng 3.666 thì bỏ lệnh chờ, không đuổi. Rủi ro tối đa 1–2% tài khoản.',
], [('Entry', '3.666–3.670', RED), ('SL', '3.679', RED), ('TP1 / TP2', '3.644 / 3.629', GREEN)], 'CrowConcept 5.0')
