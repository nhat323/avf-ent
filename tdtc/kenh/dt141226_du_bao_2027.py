#!/usr/bin/env python3
"""Spec collage: "DỰ BÁO 2027: VÍ TIỀN CỦA BẠN" (14/12/2026, nguồn TikTok – kịch bản W131 viết mới, đã kiểm số liệu).
Mở kiểu A (ảnh quầy thu ngân + phủ vàng + 2027). Chạy: python3 dt141226_du_bao_2027.py tts.json > ../spec/dt141226.json"""
import json, sys

d = json.load(open(sys.argv[1], encoding='utf-8'))
C = 'cp/dt141226/'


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
BLUEC, REDC, TEALC, GOLDC = [30, 80, 190], [190, 30, 40], [20, 140, 140], [200, 150, 20]
S = []
# --- MỞ (A): ảnh quầy thu ngân + phủ vàng + 2027 + câu hỏi
S.append(P(0, 'p01_sieu_thi', [big('2027', 0, y=.22, size=280),
                               w('TIN DỰ BÁO MỚI CHỊU ĐỂ DÀNH?', 0, size=100, y=.72, dt=0.8, hl=['ĐỂ', 'DÀNH?'])], GOLDC, .26, punch=True))
S.append(G(1, [cut('c09_dia_cau', 1, y=.3, wd=520, anim='pop'), w('THẾ GIỚI VẪN TĂNG TRƯỞNG', 1, size=96, y=.55, hl=['TĂNG', 'TRƯỞNG']),
               w('HÓA ĐƠN VẪN CAO HƠN', 1, size=110, y=.75, dt=2.4, hl=['CAO', 'HƠN'])], GOLD))
S.append(P(2, 'p05_van_phong', [w('LỜI HỨA TĂNG LƯƠNG', 2, size=110, y=.28, hl=['TĂNG', 'LƯƠNG']),
                                big('CÓ NÊN TÍNH TRƯỚC?', 2, y=.44, size=110, dt=2.2)], BLUEC, .26))
S.append(G(3, [w('VẤN ĐỀ NẰM Ở ĐÂU?', 3, size=160, hl=['ĐÂU?'])], GOLD))
S.append(G(4, [cut('c01_qua_cau', 4, y=.36, wd=600, anim='pop'), w('KHÔNG AI BIẾT CHẮC', 4, size=130, y=.72, hl=['CHẮC'])], BLUE))
S.append(B(5, [vcard('p03_cho_rau', 5, w=820), big('TỪ BẢN TIN ĐẾN TIỀN CHỢ', 5, y=.88, size=90, dt=1.0)]))
# --- 01 giá cả
S.append(G(6, [big('01', 6, y=.28, size=260), w('GIÁ CẢ BỊ ÉP NHIỀU PHÍA', 6, size=120, hl=['NHIỀU', 'PHÍA'])], GOLD))
S.append(P(7, 'p07_tau_dau', [art(7, 'Giá phân urê vượt 850 đô la mỗi tấn, cao nhất từ năm 2022', 'Ngân hàng Thế giới · WTO · 04/2026',
                                  ['Tăng hơn gấp đôi chỉ trong vài tháng'], y=.34),
                              cut('c03_bao_phan', 7, y=.72, wd=560, dt=2.0)], REDC, .22))
S.append(P(8, 'p02_ruong_kho', [w('PHÂN ĐẮT + THỜI TIẾT XẤU', 8, size=100, y=.16, hl=['ĐẮT', 'XẤU']),
                                cut('c07_nhiet_ke', 8, x=.5, y=.48, wd=170, dt=1.4),
                                big('THU HOẠCH ÍT HƠN', 8, y=.8, size=120, c='red', dt=3.4)], REDC, .2))
S.append(G(9, [cut('c02_gio_hang', 9, y=.4, wd=720, anim='pop'), w('CÙNG MỘT GIỎ MỖI TUẦN', 9, size=110, y=.74, hl=['MỖI', 'TUẦN'])], GOLD))
S.append(G(10, [cut('c05_hoa_don', 10, y=.34, wd=680), w('CHƯA CHẮC DO THIẾU KỶ LUẬT', 10, size=104, y=.7, dt=1.2, strike=['THIẾU', 'KỶ', 'LUẬT'])], GOLD))
S.append(B(11, [vcard('p06_tinh_ngan_sach', 11, w=820), big('CHỈNH THEO TIỀN THỰC TRẢ', 11, y=.88, size=88, dt=1.0)]))
# --- 02 công nghệ
S.append(G(12, [big('02', 12, y=.28, size=260), w('CÔNG NGHỆ TĂNG ≠ LƯƠNG TĂNG', 12, size=116, hl=['≠', 'LƯƠNG'])], RED))
S.append(P(13, 'p04_data_center', [w('VAY THÊM ĐỂ MUA CHIP', 13, size=120, y=.24, hl=['VAY', 'THÊM']),
                                   cut('c04_chip', 13, y=.56, wd=560, anim='pop', dt=1.2)], BLUEC, .24))
S.append(G(14, [w('DOANH THU AI KHÓ ĐOÁN', 14, size=110, y=.34, hl=['KHÓ', 'ĐOÁN']),
                big('TIỀN LÃI VẪN ĐẾN HẠN', 14, y=.6, size=100, c='red', dt=2.0)], RED))
S.append(P(15, 'p05_van_phong', [w('HOÃN TUYỂN NGƯỜI', 15, size=110, y=.26, hl=['HOÃN']),
                                 w('CHƯA CHỐT THƯỞNG', 15, size=110, y=.42, dt=2.6, hl=['THƯỞNG'])], REDC, .24))
S.append(G(16, [w('ƯU TIÊN KHOẢN NÀY', 16, size=120, y=.38, hl=['ƯU', 'TIÊN']),
                w('CẮT KHOẢN KHÁC', 16, size=120, y=.58, dt=2.0, strike=['CẮT'])], RED))
S.append(G(17, [cut('c06_heo_dat', 17, y=.32, wd=520), w('THƯỞNG CHƯA VỀ TÀI KHOẢN', 17, size=96, y=.6, dt=1.0),
                w('ĐỪNG NHẬN THÊM TRẢ GÓP', 17, size=104, y=.76, dt=3.0, hl=['TRẢ', 'GÓP'])], TEAL))
# --- 03 thử sức chịu đựng
S.append(G(18, [big('03', 18, y=.28, size=260), w('THỬ SỨC CHỊU ĐỰNG CỦA NGÂN SÁCH', 18, size=110, hl=['SỨC', 'CHỊU', 'ĐỰNG'])], BLUE))
S.append(G(19, [w('DỰ BÁO: MỸ SUY THOÁI 2023', 19, size=100, y=.2, strike=['SUY', 'THOÁI']),
                art(19, 'Kinh tế Mỹ năm 2023 tăng trưởng 2,9%', 'BEA (Bộ Thương mại Mỹ) · số liệu điều chỉnh 09/2024',
                    ['Không có suy thoái như nhiều dự báo'], y=.52, dt=2.4)], BLUE))
S.append(G(20, [big('3,4%', 20, y=.24, size=260, c='green'),
                art(20, 'IMF dự báo kinh tế toàn cầu tăng 3,4% năm 2027', 'IMF · Triển vọng Kinh tế Thế giới · 10/2026',
                    ['Năm 2026 dự kiến tăng 3,1%'], y=.6, dt=1.6)], BLUE))
S.append(P(21, 'p03_cho_rau', [w('SỐ CHUNG ≠ TIỀN CHỢ NHÀ BẠN', 21, size=104, y=.28, hl=['TIỀN', 'CHỢ'])], GOLDC, .24))
S.append(G(22, [w('THU NHẬP ĐỨNG YÊN', 22, size=100, y=.2), w('CHI PHÍ NHÍCH LÊN', 22, size=100, y=.32, dt=1.2, hl=['NHÍCH', 'LÊN']),
                w('TIỀN NHÀ · TIỀN ĐIỆN · TRẢ NỢ', 22, size=84, y=.52, dt=3.6),
                big('KHOẢN NÀO HOÃN ĐƯỢC?', 22, y=.74, size=96, dt=5.0)], TEAL))
# --- KẾT
S.append(dict(at=23, bg='sat', lat=10.7725, lon=106.6980, z0=10, z1=15.5, zoom_dur=2.4, overlay=TEALC, overlay_a=.24,
              el=[w('CHỢ BẾN THÀNH · TP.HCM', 23, size=70, y=.14),
                  w('RÀ LẠI CAM KẾT CHI TIÊU', 23, size=120, y=.44, dt=1.2, hl=['CAM', 'KẾT'])]))
S.append(P(24, 'p09_pho_dem', [w('KHÔNG CẦN ĐOÁN ĐÚNG', 24, size=110, y=.26, strike=['ĐOÁN', 'ĐÚNG']),
                               w('CHỈ CẦN CHUẨN BỊ', 24, size=120, y=.42, dt=2.0, hl=['CHUẨN', 'BỊ'])], TEALC, .22))
S.append(B(25, [vcard('p08_tiet_kiem', 25, w=820), big('CHỪA MỘT KHOẢNG ĐỆM', 25, y=.88, size=96, c='gold', dt=1.0)]))
S.append(G(26, [w('CHIA SẺ GÓC NHÌN – KHÔNG PHẢI KHUYẾN NGHỊ ĐẦU TƯ', 26, size=76, maxw=900)], 'gray'))

spec = dict(d, scenes=S, music_db=-30, tint=GOLD)
print(json.dumps(spec, ensure_ascii=False))
