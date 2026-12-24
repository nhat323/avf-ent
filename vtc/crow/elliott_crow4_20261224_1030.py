import json
from chartlib import *
allc = json.load(open('mon.json')); T = [x['t'] for x in allc]
c = allc[T.index('23/12 19:30'):]
n = len(c)
C = Chart(c, 3560, 3672, fut=20, title='Elliott + Fibo Buy Setup', sub='XAUUSD · M30 · Thứ Năm 24/12 · 10:30', brand='CrowConcept 4.0')
C.axis()
E_LO, E_HI, SL, TP1, TP2 = 3616, 3619, 3604, 3647, 3662
end = n + C.fut - 1
C.position(E_HI, SL, TP2, i0=n + 3, i1=end)
a, b = 3605.07, 3635.31
for r, col, lp in [(0.5, BLUE, 'r'), (0.618, GREY, 'rb')]:
    p = b - (b - a) * r
    C.dash(p, '24/12 08:00', n + 2, col, f'Fibo {r} · {vn(p, 1)}', lpos=lp, size=14, gap=8)
C.candles()
C.dash(3605.07, '24/12 08:00', end, RED, None, gap=6)
C.text(n + 11, 3600.5, 'Đáy sóng 2 · 3.605,1', RED, 14)
C.dash(SL, n + 3, end, RED, 'SL : 3.604', lpos='rb', size=16)
C.dash(E_HI, n + 3, end, BLUE, 'Buy 3.616–3.619', lpos='r', size=16)
C.dash(E_LO, n + 3, end, BLUE, None)
C.dash(TP1, n + 3, end, BLUE, 'TP1 3.647 ((iii) = 1.0 (i))', lpos='rb', size=15)
C.dash(TP2, n + 3, end, BLUE, 'TP2 3.662 (sóng 3 = sóng 1)', lpos='r', size=15)
C.wave('23/12 22:00', 3568.75, '0', False, GREY, off=30)
C.wave('24/12 00:30', 3611.02, 'i', True, GREY, circle=False, size=15, off=22)
C.wave('24/12 01:30', 3601.92, 'ii', False, GREY, circle=False, size=15, off=22)
C.wave('24/12 05:00', 3626.34, '1', True, BLUE, off=30)
C.wave('24/12 08:00', 3605.07, '2', False, BLUE, off=30)
C.wave('24/12 09:30', 3635.31, '(i)', True, BLUE, circle=False, size=16, off=24)
C.path([(n - 1, c[-1]['c']), (n + 3, 3617.5), (n + 8, TP1), (n + 11, 3636), (n + 19, TP2)])
C.wave(n + 3, 3617.5, '(ii)', False, BLUE, circle=False, size=16, off=26)
C.wave(n + 19, TP2, '3', True, BLUE, off=30)
C.tag('24/12 05:00', 3626.34 + 9, '3,626.340', dx=0)
C.tag('23/12 22:00', 3568.75 - 8, '3,568.750', dx=0)
C.finish('/home/claude/out/crow4_1.png')
text_card('/home/claude/out/crow4_2.png', 'Elliott + Fibo Buy', 'XAUUSD · M30 · Thứ Năm 24/12 · 10:30', [
    'Tối qua vàng rơi về đáy 3.568,8 lúc 22:00 rồi bật lên. Sóng 1 chạy 5 nhịp lên 3.626,3 lúc 05:00 sáng nay. Sóng 2 hồi về 3.605,1 lúc 08:00 (0.37 sóng 1), vẫn nằm xa trên đáy 3.568,8.',
    'Từ 3.605,1 giá vọt lên 3.635,3 lúc 09:30, vượt đỉnh sóng 1, mình đếm là sóng (i) của sóng 3. Giờ chờ sóng (ii) hồi: mình canh Buy 3.616–3.619, vùng Fibo 0.5–0.618 của sóng (i) (3.620,2–3.616,6).',
    'SL 3.604, dưới đáy sóng 2 3.605,1. Theo luật, sóng (ii) không được thủng điểm đầu sóng (i); thủng thì cách đếm sai, mình cắt.',
    'TP1 3.647: sóng (iii) dài bằng sóng (i). TP2 3.662: sóng 3 dài bằng sóng 1 tính từ đáy sóng 2. Chạm TP1 thì dời SL về điểm vào.',
    'Hôm nay áp lễ Giáng sinh, thanh khoản mỏng, giá dễ giật. Giá chạy thẳng lên không về vùng 3.619 thì mình bỏ lệnh chờ. Rủi ro tối đa 1–2% tài khoản.',
], [('Entry', '3.616–3.619', BLUE), ('SL', '3.604', RED), ('TP1 / TP2', '3.647 / 3.662', GREEN)], 'CrowConcept 4.0')
