import json
from chartlib import *
allc = json.load(open('mon.json')); T = [x['t'] for x in allc]
c = allc[T.index('23/12 21:00'):]
n = len(c)
C = Chart(c, 3560, 3698, fut=20, title='Elliott + Fibo Buy Setup', sub='XAUUSD · M30 · Thứ Năm 24/12 · 18:30', brand='CrowConcept 4.0')
C.axis()
E_LO, E_HI, SL, TP1, TP2 = 3630, 3633, 3625, 3662, 3688
end = n + C.fut - 1
C.position(E_HI, SL, TP2, i0=n + 3, i1=end)
a, b = 3605.07, 3663.22
for r, col, lp in [(0.382, GREY, 'r'), (0.5, BLUE, 'r'), (0.618, GREY, 'rb')]:
    p = b - (b - a) * r
    C.dash(p, '24/12 08:00', n + 2, col, f'Fibo {r} · {vn(p, 1)}', lpos=lp, size=14, gap=8)
C.candles()
C.dash(3626.34, '24/12 05:00', end, RED, None, gap=6)
C.text('24/12 00:30', 3630.5, 'Đỉnh sóng 1 · 3.626,3', RED, 14)
C.dash(SL, n + 3, end, RED, 'SL : 3.625', lpos='rb', size=16)
C.dash(E_HI, n + 3, end, BLUE, 'Buy 3.630–3.633', lpos='r', size=16)
C.dash(E_LO, n + 3, end, BLUE, None)
C.dash(TP1, n + 3, end, BLUE, 'TP1 3.662 (đỉnh sóng 3)', lpos='rb', size=15)
C.dash(TP2, n + 3, end, BLUE, 'TP2 3.688 (sóng 5 = sóng 1)', lpos='r', size=15)
C.wave('23/12 22:00', 3568.75, '0', False, GREY, off=30)
C.wave('24/12 05:00', 3626.34, '1', True, BLUE, off=30)
C.wave('24/12 08:00', 3605.07, '2', False, BLUE, off=30)
C.wave('24/12 09:30', 3635.31, 'i', True, GREY, circle=False, size=15, off=22)
C.wave('24/12 10:00', 3625.55, 'ii', False, GREY, circle=False, size=15, off=22)
C.wave('24/12 13:00', 3662.09, 'iii', True, GREY, circle=False, size=15, off=22)
C.wave('24/12 14:00', 3649.37, 'iv', False, GREY, circle=False, size=15, off=22)
C.wave('24/12 16:00', 3663.22, '3', True, BLUE, off=30)
C.path([(n - 1, c[-1]['c']), (n + 5, 3631.5), (n + 11, 3660), (n + 13, 3650), (n + 19, TP2)])
C.wave(n + 5, 3631.5, '4', False, BLUE, off=30)
C.wave(n + 19, TP2, '5', True, BLUE, off=30)
C.tag('24/12 16:00', 3663.22 + 10, '3,663.220', dx=0)
C.tag('23/12 22:00', 3568.75 - 8, '3,568.750', dx=0)
C.finish('/home/claude/out/crow4_1.png')
text_card('/home/claude/out/crow4_2.png', 'Elliott + Fibo Buy', 'XAUUSD · M30 · Thứ Năm 24/12 · 18:30', [
    'Từ đáy 3.568,8 tối qua, vàng đi đủ 3 sóng: sóng 1 lên 3.626,3, sóng 2 hồi về 3.605,1, rồi sóng 3 chạy 5 nhịp con lên 3.663,2 lúc 16:00. Sóng 3 dài hơn sóng 1, đúng luật.',
    'Chiều tối giá hạ về 3.643 là đang vào sóng 4. Mình canh Buy 3.630–3.633, vùng Fibo 0.5–0.618 của sóng 3 (3.634,1–3.627,3), ngay dưới đỉnh nhịp con (i) 3.635,3.',
    'SL 3.625, dưới đỉnh sóng 1 3.626,3. Theo luật, sóng 4 không được lấn vào vùng giá sóng 1; giá xuống dưới đó thì cách đếm sai, mình cắt.',
    'TP1 3.662 là đỉnh sóng 3. TP2 3.688, nơi sóng 5 dài bằng sóng 1. Chạm TP1 thì dời SL về điểm vào.',
    'Tối nay áp lễ, thị trường đóng sớm, mai nghỉ Giáng sinh, thanh khoản rất mỏng. Giá chạy thẳng lên không về vùng 3.633 thì mình bỏ lệnh chờ. Rủi ro tối đa 1–2% tài khoản.',
], [('Entry', '3.630–3.633', BLUE), ('SL', '3.625', RED), ('TP1 / TP2', '3.662 / 3.688', GREEN)], 'CrowConcept 4.0')
