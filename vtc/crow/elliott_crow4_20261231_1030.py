import json
from chartlib import *
allc = json.load(open('mon.json')); T = [x['t'] for x in allc]
c = allc[T.index('30/12 13:00'):]
n = len(c)
SUB = 'XAUUSD · M30 · Thứ Năm 31/12 · 10:30'
C = Chart(c, 3500, 3656, fut=16, title='Elliott + Fibo Buy Setup', sub=SUB, brand='CrowConcept 4.0')
C.axis()
E_LO, E_HI, SL, TP1, TP2 = 3537, 3540, 3508, 3606, 3648
end = n + C.fut - 1
C.position(E_LO, SL, TP2, i0=n + 2, i1=end)
a, b = 3509.26, 3576.92
for r in (0.5, 0.618):
    C.dash(b - (b - a) * r, '31/12 08:30', n + 1, BLUE, None, gap=8)
C.candles()
C.dash(a, '31/12 08:00', end, RED, None, gap=6)
C.text('31/12 01:00', 3505.5, 'Điểm đầu sóng 1 · 3.509', RED, 13, anchor='mm')
C.dash(SL, n + 2, end, RED, 'SL : 3.508', lpos='rb', size=16)
C.dash(E_HI, n + 2, end, BLUE, None)
C.dash(E_LO, n + 2, end, BLUE, 'Buy 3.537–3.540', lpos='rb', size=16)
C.text(n + 2, 3545.5, 'Fibo 0.5–0.618 sóng 1', BLUE, 12, anchor='lm')
C.dash(TP1, n + 2, end, GREEN, 'TP1 3.606 (sóng 3 = sóng 1)', lpos='rb', size=15)
C.dash(TP2, n + 2, end, GREEN, 'TP2 3.648 (1.618 sóng 1)', lpos='rb', size=15)
C.wave('31/12 08:00', 3509.26, '0', False, GREY, circle=False, size=19, off=34)
C.wave('31/12 08:30', 3536.62, '(i)', True, GREY, circle=False, size=16, off=20)
C.wave('31/12 09:00', 3529.70, '(ii)', False, GREY, circle=False, size=16, off=20)
C.wave('31/12 10:00', 3571.94, '(iii)', True, GREY, circle=False, size=16, off=22)
C.wave('31/12 10:30', 3576.92, '1', True, BLUE, off=46)
C.path([(n - 1, c[-1]['c']), (n + 4, 3538.5), (n + 12, TP1), (n + 13, 3596), (n + 15, TP2)])
C.wave(n + 4, 3538.5, '2', False, BLUE, off=30)
C.wave(n + 12, TP1, '3', True, BLUE, off=30)
C.tag('31/12 08:00', 3509.26 - 7, '3,509.260', dx=80)
C.tag('31/12 10:30', 3576.92 + 3, '3,576.920', dx=-60)
C.finish('/home/claude/out/crow4_1.jpg')
text_card('/home/claude/out/crow4_2.png', 'Elliott + Fibo Buy', SUB, [
    'Kèo Sell tối qua không khớp: nến 19:00 đổ thẳng xuống 3.528, qua TP1 khi giá chưa hồi về vùng vào, nên kèo hết hiệu lực.',
    'Đêm qua vàng giảm tiếp và tạo đáy 3.509,3 lúc 08:00 sáng nay. Từ đó giá bật một mạch lên 3.576,9: nhịp nhỏ (i) lên 3.536,6, (ii) chỉnh nhẹ 3.529,7, (iii) bứt mạnh lên 3.571,9. Mình xem cả nhịp 3.509 → 3.577 là sóng 1 của đợt tăng mới.',
    'Mình chờ sóng 2 chỉnh về Fibo 0.5–0.618 của sóng 1 (3.543,1–3.535,1) và canh Buy 3.537–3.540. SL 3.508, dưới điểm đầu sóng 1: sóng 2 thủng 3.509 thì cách đếm sai, mình cắt.',
    'TP1 3.606: sóng 3 = sóng 1. TP2 3.648: sóng 3 = 1.618 sóng 1. Chạm TP1 thì dời SL về điểm vào.',
    'Giá chạy thẳng lên không về 3.540 thì mình bỏ lệnh chờ, không đuổi. SL xa nên vào khối lượng nhỏ, rủi ro tối đa 1–2% tài khoản. Hôm nay cuối năm, phiên có thể đóng sớm.',
], [('Entry', '3.537–3.540', BLUE), ('SL', '3.508', RED), ('TP1 / TP2', '3.606 / 3.648', GREEN)], 'CrowConcept 4.0')
