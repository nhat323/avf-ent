#!/usr/bin/env python3
"""Spec collage: "5 TUYẾN METRO: TIỀN TỪ ĐÂU?" (13/12/2026, nguồn TikTok – kịch bản W131 viết mới, đã kiểm số liệu).
Mở kiểu C (vệ tinh lao thẳng xuống trung tâm Hà Nội + phủ xanh + 1 TRIỆU TỶ). Chạy: python3 mt131226_metro_ha_noi.py tts.json > ../spec/mt131226.json"""
import json, sys

d = json.load(open(sys.argv[1], encoding='utf-8'))
C = 'cp/mt131226/'


def w(text, at, **k):
    return dict(type='words', text=text, at=at, **k)


def cut(src, at, x=.5, y=.5, wd=560, **k):
    return dict(type='cut', src=C + src + '.png', at=at, x=x, y=y, w=wd, bob=True, **k)


def card(src, at, x=.5, y=.5, wd=860, **k):
    return dict(type='card', src=C + src + '.jpg', at=at, x=x, y=y, w=wd, **k)


def vcard(src, at, **k):
    return dict(type='vcard', src=C + src + '.jpg', at=at, w=k.pop('w', 860), y=k.pop('y', .5), anim='up', **k)


def big(text, at, x=.5, y=.5, size=170, **k):
    return dict(type='big', text=text, at=at, x=x, y=y, size=size, **k)


def art(at, title, source, body, y=.4, **k):
    return dict(type='article', at=at, y=y, w=960, anim='up', title=title, source=source, body=body, **k)


def G(at, el, tint, **k):
    return dict(at=at, bg='grid', tint=tint, el=el, **k)


def B(at, el, **k):
    return dict(at=at, bg='black', el=el, **k)


def P(at, src, el, ov, a=.24, **k):
    return dict(at=at, bg='photo', src=C + src + '.jpg', dim=.2, overlay=ov, overlay_a=a, el=el, **k)


BLUE, RED, GOLD, GREEN, TEAL, PURPLE = 'blue', 'red', 'gold', 'green', 'teal', 'purple'
BLUEC, REDC, TEALC, PURC = [30, 80, 190], [190, 30, 40], [20, 140, 140], [110, 40, 170]
S = []
# --- MỞ (C): vệ tinh lao xuống Ga Hà Nội / trung tâm + phủ xanh
S.append(dict(at=0, bg='sat', lat=21.0245, lon=105.8412, z0=10, z1=15, zoom_dur=2.4, overlay=BLUEC, overlay_a=.22,
              el=[big('HÀ NỘI', 0, y=.2, size=120, c='white'),
                  w('5 TUYẾN METRO CÙNG LÚC', 0, size=96, y=.56, dt=1.0, hl=['5', 'METRO']),
                  w('TIỀN Ở ĐÂU RA?', 0, size=130, y=.8, dt=2.6, hl=['ĐÂU']) ]))
S.append(G(1, [big('1 TRIỆU TỶ', 1, y=.36, size=220), w('VỐN CHO 5 TUYẾN', 1, size=100, y=.52),
               cut('c02_coc_xu', 1, y=.74, wd=520, dt=1.2)], BLUE))
S.append(G(2, [w('THUẾ · PHÍ · NGÂN SÁCH', 2, size=110, y=.38, hl=['THUẾ', 'PHÍ']), cut('c08_can_can', 2, y=.64, wd=560, dt=1.4)], BLUE))
S.append(G(3, [w('VẤN ĐỀ NẰM Ở ĐÂU?', 3, size=160, hl=['ĐÂU?'])], BLUE))
# --- 01 ngân sách
S.append(G(4, [big('01', 4, y=.28, size=260), w('NGÂN SÁCH KHÔNG ĐỨNG MỘT MÌNH', 4, size=110, hl=['MỘT', 'MÌNH'])], BLUE))
S.append(G(5, [art(5, 'Năm tuyến metro cần khoảng 902.500 tỷ đồng giai đoạn 2026–2030', 'Tờ trình UBND TP Hà Nội · 11/2026',
                   ['Tuyến số 1, 2, 8, 10 và 14', 'Mục tiêu hoàn thành năm 2030'], y=.36),
               big('~902.500 TỶ', 5, y=.74, size=150, dt=2.2)], BLUE))
S.append(B(6, [vcard('p03_truong_hoc', 6, w=820), big('TRƯỜNG · VIỆN · AN SINH', 6, y=.88, size=96, dt=1.0)]))
S.append(G(7, [cut('c04_ngoi_nha', 7, y=.42, wd=620, anim='pop'), w('HÌNH DUNG ĐƠN GIẢN', 7, size=120, y=.74)], TEAL))
S.append(G(8, [dict(type='bars', at=8, vals=[3, 1], cols=['gray', 'green'], y=.8, h=860, bw=280, step=2.4,
                    labels=['GIÁ NHÀ', 'ĐANG CÓ'], tops=['3 TỶ', '1 TỶ']),
               big('GIẢ ĐỊNH', 8, y=.12, size=100, c='white')], TEAL))
S.append(G(9, [cut('c07_dong_ho_cat', 9, x=.28, y=.38, wd=380, anim='left'), big('ĐỢI TÍCH LŨY', 9, x=.28, y=.64, size=72, c='white'),
               cut('c03_trai_phieu', 9, x=.72, y=.38, wd=420, anim='right', dt=2.6), big('VAY MUA NGAY', 9, x=.72, y=.64, size=72, dt=3.2)], TEAL))
# --- 02 vay
S.append(G(10, [big('02', 10, y=.28, size=260), w('VAY NHANH, CÁI GIÁ Ở PHÍA SAU', 10, size=110, hl=['CÁI', 'GIÁ'])], RED))
S.append(G(11, [dict(type='bars', at=11, vals=[184.1, 24.3, 38.1], cols=['gray', 'blue', 'green'], y=.8, h=820, bw=230, step=2.0,
                     labels=['CẦN', 'TRUNG ƯƠNG', 'THÀNH PHỐ'], tops=['184.100', '24.300', '38.100']),
                big('NĂM 2027 · TỶ ĐỒNG', 11, y=.12, size=96, c='white')], RED))
S.append(G(12, [cut('c03_trai_phieu', 12, y=.32, wd=620, anim='pop'), big('121.667 TỶ', 12, y=.6, size=170, c='red', dt=1.0),
                w('TRÁI PHIẾU · KỲ HẠN 5–20 NĂM', 12, size=88, y=.74, dt=2.4)], RED))
S.append(G(13, [big('8% / NĂM', 13, y=.3, size=170), w('GIẢ ĐỊNH', 13, size=80, y=.42),
                big('~9.700 TỶ TIỀN LÃI', 13, y=.6, size=120, c='red', dt=2.0), w('CHƯA KỂ TIỀN GỐC', 13, size=100, y=.76, dt=4.0, hl=['GỐC'])], RED))
# --- 03 đất đai
S.append(G(14, [big('03', 14, y=.28, size=260), w('THU HỒI GIÁ TRỊ ĐẤT ĐAI', 14, size=120, hl=['ĐẤT', 'ĐAI'])], PURPLE))
S.append(P(15, 'p05_ngoai_o', [w('HƠN 1 TIẾNG VÀO TRUNG TÂM', 15, size=104, y=.3, hl=['1', 'TIẾNG'])], PURC, .22))
S.append(P(16, 'p06_khu_do_thi', [cut('c06_manh_dat', 16, y=.42, wd=520, dt=0.4), big('GIÁ ĐẤT TĂNG', 16, y=.74, size=150, c='green', dt=3.0)], PURC, .2))
S.append(G(17, [cut('c01_tau_metro', 17, y=.36, wd=860, anim='left'), w('AI HƯỞNG PHẦN TĂNG GIÁ?', 17, size=116, y=.7, dt=2.0, hl=['HƯỞNG'])], PURPLE))
S.append(B(18, [vcard('p02_ga_metro', 18, w=820), big('ĐÔ THỊ QUANH NHÀ GA', 18, y=.88, size=100, dt=1.0)]))
S.append(G(19, [w('KỲ VỌNG', 19, size=160, y=.38), w('≠ TIỀN TRONG QUỸ', 19, size=130, y=.56, dt=1.4, hl=['TIỀN'])], PURPLE))
# --- 04 thế giới
S.append(G(20, [big('04', 20, y=.28, size=260), w('THẾ GIỚI CŨNG LÀM VẬY', 20, size=130, hl=['THẾ', 'GIỚI'])], GREEN))
S.append(P(21, 'p07_singapore', [art(21, 'Singapore phát hành trái phiếu xanh quốc gia đầu tiên', 'MAS · 08/2022',
                                     ['Quy mô 2,4 tỷ đô la Singapore', 'Kỳ hạn 50 năm, cho 2 tuyến đường sắt mới'], y=.42)], TEALC, .2))
S.append(P(22, 'p08_hong_kong', [w('HỒNG KÔNG', 22, size=130, y=.26, hl=['HỒNG', 'KÔNG']), w('ĐƯỜNG SẮT + BẤT ĐỘNG SẢN', 22, size=96, y=.4, dt=1.4)], PURC, .24))
S.append(P(23, 'p09_london', [w('LONDON', 23, size=140, y=.26), big('+2% THUẾ', 23, y=.42, size=150, c='gold', dt=1.4),
                              w('CHO TUYẾN ELIZABETH', 23, size=90, y=.56, dt=3.0)], BLUEC, .24))
S.append(G(24, [cut('c08_can_can', 24, y=.36, wd=580), w('CÔNG BẰNG VÀ MINH BẠCH', 24, size=116, y=.7, hl=['MINH', 'BẠCH'])], GREEN))
# --- KẾT
S.append(dict(at=25, bg='sat', lat=21.0285, lon=105.8542, z0=11, z1=15.5, zoom_dur=2.4, overlay=TEALC, overlay_a=.22,
              el=[w('NHÌN NHẬN THẾ NÀO?', 25, size=140, y=.4, hl=['THẾ', 'NÀO?'])]))
S.append(P(26, 'p11_ha_noi_dem', [w('ĐẦU TƯ CHO NHIỀU THẾ HỆ', 26, size=110, y=.3, hl=['NHIỀU', 'THẾ', 'HỆ'])], TEALC, .2))
S.append(G(27, [cut('c05_xich_khoa', 27, y=.34, wd=640), w('TRẢ BẰNG THU NHẬP THẬT', 27, size=110, y=.62, hl=['THẬT'], dt=1.6),
                w('KHÔNG PHẢI KỲ VỌNG', 27, size=100, y=.76, dt=3.4, strike=['KỲ', 'VỌNG'])], TEAL))
S.append(B(28, [vcard('p10_tinh_toan', 28, w=820), big('TÍNH CẢ NĂM XẤU NHẤT', 28, y=.88, size=96, c='gold', dt=1.4)]))
S.append(G(29, [w('CHIA SẺ GÓC NHÌN – KHÔNG PHẢI KHUYẾN NGHỊ ĐẦU TƯ', 29, size=76, maxw=900)], 'gray'))

spec = dict(d, scenes=S, music_db=-30, tint=BLUE)
print(json.dumps(spec, ensure_ascii=False))
