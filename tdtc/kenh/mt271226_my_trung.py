#!/usr/bin/env python3
"""Spec collage: "MỸ – TRUNG HẠ NHIỆT: ví tiền vẫn cần phòng xa" (27/12/2026, nguồn TikTok – kịch bản W131 viết mới, đã kiểm số liệu).
Mở kiểu A (ảnh xưởng linh kiện dừng máy, punch + phủ đỏ + 94%). Chạy: python3 mt271226_my_trung.py tts.json dur.json > ../spec/mt271226.json"""
import json, sys

d = json.load(open(sys.argv[1], encoding='utf-8'))
C = 'cp/mt271226/'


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
GREENC, PURPLEC = [30, 150, 80], [120, 50, 170]
# --- MỞ (A): ảnh xưởng linh kiện dừng máy, punch + phủ đỏ, 94%
S.append(P(0, 'p01_xuong_dung', [big('94%', 0, y=.6, size=330, dt=-0.3),
                                 w('NAM CHÂM ĐẤT HIẾM TỪ TRUNG QUỐC', 0, size=70, y=.74, dt=0.4, maxw=980),
                                 w('TĂNG CA CÒN KHÔNG?', 0, size=116, y=.11, dt=1.4, maxw=950, hl=['CÒN', 'KHÔNG?'])], REDC, .26, punch=True))
S.append(G(1, [cut('c04_container', 1, x=.3, y=.34, wd=420, anim='pop'),
               cut('c05_chip', 1, x=.72, y=.34, wd=320, anim='pop', dt=0.6),
               w('MỸ – TRUNG HẠ NHIỆT', 1, size=116, y=.6, dt=0.4, hl=['HẠ', 'NHIỆT']),
               w('XƯỞNG VẪN TÍNH CẮT CA?', 1, size=104, y=.74, dt=2.6, strike=['CẮT', 'CA?'])], BLUE))
S.append(G(2, [w('VẤN ĐỀ NẰM Ở ĐÂU?', 2, size=160, hl=['ĐÂU?'])], GOLD))
S.append(P(3, 'p03_cang', [w('THỎA THUẬN ≠ ĐỦ HÀNG', 3, size=116, y=.14, hl=['ĐỦ', 'HÀNG']),
                           big('ĐÚNG HẸN?', 3, y=.84, size=150, dt=2.4)], BLUEC, .22))
S.append(G(4, [cut('c02_dong_co', 4, x=.25, y=.3, wd=340, anim='pop'),
               cut('c03_vi_tien', 4, x=.75, y=.3, wd=360, anim='pop', dt=2.6),
               w('MẮT XÍCH THIẾU HÀNG', 4, size=104, y=.56, dt=0.6, hl=['THIẾU', 'HÀNG']),
               w('BẢNG LƯƠNG · HÓA ĐƠN NHÀ BẠN', 4, size=86, y=.7, dt=3.0, maxw=1000)], TEAL))
# --- 01
S.append(G(5, [big('01', 5, y=.28, size=260), w('THIẾU 1 LINH KIỆN NHỎ', 5, size=120, y=.56, hl=['LINH', 'KIỆN']),
               w('CHẬM CẢ DÂY CHUYỀN', 5, size=100, y=.69, dt=1.6)], RED))
S.append(G(6, [cut('c01_nam_cham', 6, y=.24, wd=420, anim='pop'),
               art(6, 'Trung Quốc chiếm 94% sản lượng nam châm vĩnh cửu thiêu kết toàn cầu', 'IEA · Rare earth elements · số liệu 2024', ['Năm 2005: khoảng 50%'], y=.6, dt=0.8)], RED))
S.append(G(7, [cut('c02_dong_co', 7, x=.3, y=.36, wd=420, anim='pop'),
               cut('c05_chip', 7, x=.72, y=.36, wd=340, anim='pop', dt=1.6),
               w('ĐỘNG CƠ · MÁY LÀM CHIP', 7, size=110, y=.66, dt=0.4, hl=['MÁY', 'LÀM', 'CHIP'])], PURPLE))
S.append(P(8, 'p04_nha_may_o_to', [w('2025: TRUNG QUỐC SIẾT ĐẤT HIẾM', 8, size=86, y=.12, maxw=1000, hl=['SIẾT']),
                                   art(8, 'Nhà máy ô tô ở Chicago tạm dừng một tuần vì thiếu nam châm đất hiếm', 'Reuters · Bloomberg · 06/2025', ['Nguồn cung từ Trung Quốc bị siết giấy phép'], y=.6, dt=1.0)], REDC, .26))
S.append(P(9, 'p02_tang_ca', [w('GIẢ SỬ: TĂNG CA = 10% THU NHẬP', 9, size=84, y=.13, maxw=1000, hl=['10%'])], GOLDC, .22))
S.append(G(10, [big('-10%', 10, y=.3, size=240), w('TRẢ GÓP VẪN ĐẾN HẠN', 10, size=116, y=.56, dt=0.8, hl=['ĐẾN', 'HẠN']),
                cut('c07_dong_ho_cat', 10, y=.78, wd=300, dt=1.2)], RED))
S.append(G(11, [w('TÍNH SỨC TRẢ NỢ', 11, size=110, y=.2),
                big('LƯƠNG CƠ BẢN', 11, y=.38, size=150, dt=1.6),
                w('THÁNG THU NHẬP CAO NHẤT', 11, size=92, y=.56, dt=3.0, strike=['CAO', 'NHẤT'])], TEAL))
# --- 02
S.append(G(12, [big('02', 12, y=.28, size=260), w('ĐỔI NGUỒN HÀNG ≠ GIÁ GIỮ NGUYÊN', 12, size=96, y=.56, maxw=1000, hl=['GIÁ'])], GOLD))
S.append(G(13, [cut('c05_chip', 13, y=.32, wd=480, anim='pop'),
                w('MỸ SIẾT CHIP TIÊN TIẾN', 13, size=116, y=.62, dt=0.4, hl=['SIẾT', 'CHIP'])], BLUE))
S.append(G(14, [w('TRUNG QUỐC', 14, size=110, y=.26), big('TỰ LÀM CHIP', 14, y=.44, size=170, dt=1.2),
                cut('c05_chip', 14, y=.68, wd=300, dt=2.0)], RED))
S.append(G(15, [cut('c08_quang_dat_hiem', 15, y=.3, wd=460, anim='pop'),
                w('BÊN KIA TÌM NGUỒN', 15, size=116, y=.58, dt=1.0, hl=['TÌM', 'NGUỒN']),
                w('ĐẤT HIẾM NGOÀI TRUNG QUỐC', 15, size=88, y=.71, dt=2.2)], GREEN))
S.append(G(16, [cut('c07_dong_ho_cat', 16, y=.3, wd=380, anim='pop'),
                w('THỬ CHẤT LƯỢNG', 16, size=116, y=.58, dt=0.6), w('BẢO ĐẢM GIAO HÀNG', 16, size=116, y=.7, dt=1.6, hl=['GIAO', 'HÀNG'])], PURPLE))
S.append(G(17, [w('GIẢ SỬ', 17, size=90, y=.2), big('+10%', 17, y=.4, size=260, dt=0.4),
                w('HÓA ĐƠN THAY LINH KIỆN', 17, size=100, y=.6, dt=1.0)], GOLD))
S.append(G(18, [w('VẪN DÙNG TỐT?', 18, size=140, y=.3, hl=['TỐT?']),
                big('LÙI NÂNG CẤP', 18, y=.5, size=150, dt=1.4)], TEAL))
S.append(P(19, 'p06_sua_chua', [w('ĐỒ NGHỀ KIẾM SỐNG', 19, size=110, y=.13, hl=['KIẾM', 'SỐNG']),
                                big('ĐỂ SẴN TIỀN SỬA', 19, y=.84, size=130, dt=2.2)], TEALC, .22))
# --- 03
S.append(G(20, [big('03', 20, y=.28, size=260), w('NHÌN NĂNG LỰC SẢN XUẤT', 20, size=110, y=.56, hl=['NĂNG', 'LỰC']),
                w('KHÔNG CHỈ TÀI NGUYÊN', 20, size=96, y=.69, dt=2.4, strike=['TÀI', 'NGUYÊN'])], BLUE))
S.append(P(21, 'p07_mo_dat_hiem', [w('CÓ ĐẤT HIẾM DƯỚI ĐẤT', 21, size=110, y=.13),
                                   big('≠ CÓ NHÀ MÁY TINH LUYỆN', 21, y=.85, size=88, dt=1.8)], PURPLEC, .24))
S.append(P(22, 'p08_tim_viec', [w('GIẢ SỬ: XEM 100 TIN TUYỂN DỤNG', 22, size=84, y=.13, maxw=1000, hl=['100'])], BLUEC, .22))
S.append(G(23, [w('ĐỪNG CHỈ ĐẾM CHỮ "ĐẤT HIẾM"', 23, size=88, y=.16, maxw=1000, strike=['ĐẾM']),
                big('KỸ NĂNG LẶP LẠI', 23, y=.34, size=130, dt=1.6),
                card('p09_kiem_tra_chat_luong', 23, y=.6, wd=640, dt=2.6),
                w('KIỂM SOÁT CHẤT LƯỢNG · BẢO TRÌ', 23, size=72, y=.85, dt=3.6, maxw=1000)], GREEN))
S.append(G(24, [cut('c06_heo_dat', 24, y=.32, wd=460, anim='pop'),
                w('CHỌN KHÓA HỌC', 24, size=130, y=.6, dt=0.4, hl=['KHÓA', 'HỌC']),
                w('BẰNG TIỀN TIẾT KIỆM', 24, size=100, y=.73, dt=1.4)], TEAL))
# --- KẾT
S.append(G(25, [cut('c01_nam_cham', 25, x=.3, y=.32, wd=360, anim='pop'),
                cut('c05_chip', 25, x=.72, y=.32, wd=320, anim='pop', dt=0.4),
                w('CÁI GIÁ CỦA', 25, size=110, y=.58, dt=1.6), big('SỰ PHỤ THUỘC', 25, y=.72, size=150, dt=2.4)], RED))
S.append(G(26, [w('KHÔNG CẦN ĐOÁN', 26, size=120, y=.3), w('AI THẮNG', 26, size=150, y=.44, dt=0.6, strike=['AI', 'THẮNG']),
                w('VẪN QUẢN LÝ ĐƯỢC TIỀN', 26, size=100, y=.6, dt=1.6, hl=['QUẢN', 'LÝ'])], BLUE))
S.append(B(27, [vcard('p10_ghi_chep', 27, w=820), big('DỰ PHÒNG TRƯỚC – TRẢ GÓP SAU', 27, y=.89, size=72, dt=1.4)]))
S.append(G(28, [w('CHIA SẺ GÓC NHÌN – KHÔNG PHẢI KHUYẾN NGHỊ ĐẦU TƯ', 28, size=76, maxw=900)], 'gray'))
DUR = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else None
for i, sc in enumerate(S):
    m = max([e.get('dt', 0) for e in sc['el']] + [0])
    if DUR and m > DUR[i] * .55:
        for e in sc['el']:
            if e.get('dt', 0) > 0:
                e['dt'] = round(e['dt'] * DUR[i] * .55 / m, 2)

spec = dict(d, scenes=S, music_db=-30, tint=RED)
print(json.dumps(spec, ensure_ascii=False))
