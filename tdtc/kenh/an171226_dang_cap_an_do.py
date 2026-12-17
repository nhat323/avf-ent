#!/usr/bin/env python3
"""Spec collage: "ĐẲNG CẤP ẤN ĐỘ" (17/12/2026, nguồn TikTok – kịch bản W131 viết mới, đã kiểm số liệu).
Mở kiểu A (ảnh tiệm may + punch + phủ vàng + 4,7%). Chạy: python3 an171226_dang_cap_an_do.py tts.json dur.json > ../spec/an171226.json"""
import json, sys

d = json.load(open(sys.argv[1], encoding='utf-8'))
C = 'cp/an171226/'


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
PURPLEC = [110, 50, 160]
# --- MỞ (A): ảnh tiệm may Ấn Độ, lao vào, phủ vàng
S.append(P(0, 'p01_tiem_may', [big('4,7%', 0, y=.66, size=320, dt=-0.3), w('VỐN VAY TỚI NHÓM BẤT LỢI', 0, size=84, y=.79, dt=0.2, maxw=1000),
                               w('GIỎI MÀ KHÔNG VAY ĐƯỢC VỐN?', 0, size=104, y=.1, dt=1.2, maxw=860, hl=['KHÔNG', 'VỐN?'])], GOLDC, .24, punch=True))
S.append(P(1, 'p02_phong_van_doc', [w('ĐỦ NĂNG LỰC', 1, size=130, y=.16, hl=['NĂNG', 'LỰC']),
                                big('HỒ SƠ KHÔNG HỒI ĐÁP?', 1, y=.83, size=104, dt=1.8)], REDC, .22))
S.append(G(2, [cut('c07_dong_ho', 2, y=.32, wd=560, anim='pop'), w('VIỆC ĐẾN MUỘN, TIẾT KIỆM LÙI BAO LÂU?', 2, size=104, y=.73, dt=0.6, hl=['BAO', 'LÂU?'])], TEAL))
S.append(G(3, [w('VẤN ĐỀ NẰM Ở ĐÂU?', 3, size=160, hl=['ĐÂU?'])], GOLD))
S.append(P(4, 'p03_pho_an_do', [w('ĐẲNG CẤP = NƠI BẠN SINH RA', 4, size=116, y=.2, dt=0.3, hl=['NƠI', 'BẠN', 'SINH', 'RA']),
                                w('KHÔNG PHẢI THU NHẬP', 4, size=98, maxw=1000, y=.82, dt=2.4, strike=['THU', 'NHẬP'])], GOLDC, .24))
S.append(G(5, [cut('c04_dong_xu', 5, y=.34, wd=700, anim='pop'), w('NHIỀU TIỀN, VẪN CỘNG ĐỒNG CŨ', 5, size=112, y=.74, dt=0.4, hl=['CỘNG', 'ĐỒNG', 'CŨ'])], GOLD))
S.append(G(6, [cut('c03_xo_tien', 6, y=.36, wd=400, anim='pop'), w('CƠ HỘI KIẾM TIỀN', 6, size=104, y=.72, dt=1.2, hl=['KIẾM', 'TIỀN']),
               w('KHẢ NĂNG TÍCH LŨY', 6, size=104, y=.83, dt=2.2, hl=['TÍCH', 'LŨY'])], RED))
# --- 01 vốn
S.append(G(7, [big('01', 7, y=.28, size=260), w('VỐN CHƯA CHẮC ĐẾN ĐÚNG NƠI', 7, size=124, hl=['ĐÚNG', 'NƠI'])], GOLD))
S.append(G(8, [w('NHÓM CHỊU BẤT LỢI Ở ẤN ĐỘ', 8, size=84, y=.13, maxw=1010),
               dict(type='bars', at=8, dt=0.6, x=.5, y=.68, vals=[29.5, 4.7], labels=['DÂN SỐ', 'TÍN DỤNG'], tops=['29,5%', '4,7%'],
                    cols=['cyan', 'red'], bw=250, h=720, step=4.4, anim='fade'),
               w('Nguồn: Goraya, Journal of Monetary Economics, 2023', 8, size=40, y=.8, dt=0.8, maxw=1000)], BLUE))
S.append(G(9, [w('CÙNG MỘT LƯỢNG VỐN VAY', 9, size=88, y=.2, maxw=1010), big('GẤP 2 LẦN', 9, y=.44, size=220, dt=2.0),
               w('SẢN LƯỢNG TẠO RA', 9, size=110, y=.62, dt=2.4, hl=['SẢN', 'LƯỢNG']),
               w('So với nhóm đẳng cấp cao · Goraya, 2023', 9, size=44, y=.74, dt=2.8, maxw=1000)], GREEN))
S.append(G(10, [cut('c01_may_khau', 10, y=.4, wd=740, anim='pop'), w('CÓ KHÁCH, THIẾU TIỀN MUA MÁY', 10, size=100, y=.76, dt=0.3, hl=['THIẾU', 'TIỀN'])], GOLD))
S.append(B(11, [card('p05_tu_choi_don', 11, y=.42, wd=980, rot=-2), big('ĐÀNH TỪ CHỐI ĐƠN HÀNG', 11, y=.68, size=88, dt=0.6)]))
# --- 02 tìm việc
S.append(G(12, [big('02', 12, y=.28, size=260), w('KHÓ TÌM VIỆC CŨNG LÀ CHI PHÍ', 12, size=124, hl=['CHI', 'PHÍ'])], RED))
S.append(G(13, [big('+20% HỒ SƠ', 13, y=.2, size=190, c='red', dt=1.8), cut('c02_ho_so', 13, y=.42, wd=540, anim='pop', dt=0.1),
                art(13, 'Phải nộp thêm 20% hồ sơ để được phản hồi như nhau', 'Siddique · Labour Economics · 2011', ['Thử nghiệm gửi hồ sơ xin việc, khu vực tư nhân Ấn Độ'], y=.76, dt=2.6)], RED))
S.append(P(14, 'p06_tim_viec_dem', [w('NGÀY ĐI LÀM, TỐI TÌM VIỆC', 14, size=112, y=.18, hl=['TỐI', 'TÌM', 'VIỆC'])], REDC, .18))
S.append(G(15, [cut('c07_dong_ho', 15, y=.36, wd=600, anim='pop'), w('MỖI HỒ SƠ = THÊM THỜI GIAN', 15, size=112, y=.74, dt=0.2, hl=['THỜI', 'GIAN'])], PURPLE))
S.append(G(16, [cut('c05_hu_tien', 16, y=.32, wd=480, anim='pop'), w('QUỸ DỰ PHÒNG CẠN DẦN', 16, size=94, maxw=1000, y=.64, dt=1.6, hl=['CẠN', 'DẦN']),
                w('KHÓA HỌC PHẢI HOÃN', 16, size=94, y=.76, maxw=1000, dt=3.0, hl=['HOÃN'])], TEAL))
# --- 03 của cải truyền lại
S.append(G(17, [big('03', 17, y=.28, size=260), w('LỢI THẾ KHÔNG NẰM TRÊN BẢNG LƯƠNG', 17, size=118, hl=['KHÔNG', 'NẰM'])], PURPLE))
S.append(G(18, [w('NHÓM ĐẲNG CẤP CAO Ở ẤN ĐỘ', 18, size=74, y=.13, maxw=1020),
                dict(type='bars', at=18, dt=0.8, x=.5, y=.68, vals=[25, 55], labels=['DÂN SỐ', 'CỦA CẢI'], tops=['~25%', '~55%'],
                     cols=['cyan', 'magenta'], bw=250, h=720, step=2.6, anim='fade'),
                w('Nguồn: World Inequality Lab, 2024 (khảo sát 2018–2019)', 18, size=40, y=.8, dt=0.8, maxw=1040)], PURPLE))
S.append(P(19, 'p03_pho_an_do', [card('p07_dam_cuoi', 19, y=.38, wd=940, rot=-3), w('KẾT HÔN CÙNG CỘNG ĐỒNG', 19, size=88, y=.14, dt=0.2, maxw=1020),
                                 big('ĐẤT ĐAI Ở LẠI', 19, y=.66, size=150, dt=1.8), w('QUAN HỆ LÀM ĂN Ở LẠI', 19, size=88, maxw=1000, y=.79, dt=2.4)], PURPLEC, .34))
S.append(P(20, 'p08_quan_an', [w('MẶT BẰNG CỦA GIA ĐÌNH', 20, size=116, y=.18, hl=['GIA', 'ĐÌNH']),
                               cut('c06_chia_khoa', 20, y=.78, wd=420, anim='pop', dt=0.6)], GOLDC, .16))
S.append(P(21, 'p09_dong_cua', [w('ĐẶT CỌC + TIỀN THUÊ', 21, size=104, maxw=1000, y=.17, dt=0.2, hl=['CỌC', 'THUÊ']),
                                big('ÁP LỰC ĐÓNG CỬA SỚM', 21, y=.83, size=104, dt=3.0)], REDC, .2))
# --- KẾT
S.append(dict(at=22, bg='sat', lat=18.9298, lon=72.8335, z0=10, z1=15, zoom_dur=2.4, overlay=TEALC, overlay_a=.2,
              el=[w('MUMBAI · ẤN ĐỘ', 22, size=70, y=.14), w('MỘT RÀO CẢN KINH TẾ', 22, size=124, y=.42, dt=1.0, hl=['RÀO', 'CẢN']),
                  w('KHÔNG PHẢI LỜI GIẢI CHO MỌI THÀNH BẠI', 22, size=80, y=.72, dt=2.6)]))
S.append(P(23, 'p10_ngan_sach_doc', [w('ĐỪNG LẬP NGÂN SÁCH THEO', 23, size=84, y=.13, dt=0.2, maxw=1020), big('TIỀN CHƯA CHẮC CÓ', 23, y=.83, size=116, dt=2.2)], TEALC, .2))
S.append(G(24, [cut('c05_hu_tien', 24, y=.34, wd=560, anim='pop'), w('QUỸ DỰ PHÒNG TRƯỚC, MỞ RỘNG SAU', 24, size=96, y=.76, dt=0.2, hl=['QUỸ', 'DỰ', 'PHÒNG', 'TRƯỚC,'])], TEAL))
S.append(G(25, [w('CHIA SẺ GÓC NHÌN – KHÔNG PHẢI KHUYẾN NGHỊ ĐẦU TƯ', 25, size=76, maxw=900)], 'gray'))

# giây của từng cảnh theo giọng thật: co các dt để phần tử cuối hiện trước 55% cảnh
DUR = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else None
for i, sc in enumerate(S):
    m = max([e.get('dt', 0) for e in sc['el']] + [0])
    if DUR and m > DUR[i] * .55:
        for e in sc['el']:
            if e.get('dt', 0) > 0:
                e['dt'] = round(e['dt'] * DUR[i] * .55 / m, 2)

spec = dict(d, scenes=S, music_db=-30, tint=GOLD)
print(json.dumps(spec, ensure_ascii=False))
