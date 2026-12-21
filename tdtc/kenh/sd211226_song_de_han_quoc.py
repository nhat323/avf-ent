#!/usr/bin/env python3
"""Spec collage: "SONG ĐỀ HÀN QUỐC: GIÀU HƠN, KHÓ NUÔI CON?" (21/12/2026, nguồn TikTok – kịch bản W131 viết mới, đã kiểm số liệu).
Mở kiểu A (ảnh chung cư Seoul + sân chơi trống, punch + phủ đỏ + 0,72). Chạy: python3 sd211226_luong_thap.py tts.json dur.json > ../spec/sd211226.json"""
import json, sys

d = json.load(open(sys.argv[1], encoding='utf-8'))
C = 'cp/sd211226/'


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
# --- MỞ (A): ảnh chung cư Seoul, sân chơi trống, lao vào, phủ đỏ
S.append(P(0, 'p01_seoul_can_ho', [big('0,72', 0, y=.62, size=330, dt=-0.3),
                                   w('CON / PHỤ NỮ · HÀN QUỐC 2023', 0, size=72, y=.76, dt=0.2, maxw=1000),
                                   w('TĂNG LƯƠNG VẪN KHÔNG DƯ?', 0, size=104, y=.1, dt=1.0, maxw=900, hl=['KHÔNG', 'DƯ?'])], REDC, .26, punch=True))
S.append(P(1, 'p03_phong_tro_nho', [w('VIỆC TỐT HƠN', 1, size=140, y=.16, hl=['TỐT', 'HƠN']),
                                    big('TIỀN THUÊ CAO HƠN?', 1, y=.83, size=104, dt=1.8)], PURPLEC, .22))
S.append(G(2, [cut('c03_xe_day_em_be', 2, y=.32, wd=620, anim='pop'),
               w('GIÀU HƠN, NUÔI CON KHÓ HƠN?', 2, size=110, y=.72, dt=0.6, hl=['NUÔI', 'CON'])], RED))
S.append(G(3, [w('VẤN ĐỀ NẰM Ở ĐÂU?', 3, size=160, hl=['ĐÂU?'])], GOLD))
# --- 01
S.append(G(4, [big('01', 4, y=.28, size=260), w('LƯƠNG CAO CHƯA CHẮC DƯ NHIỀU', 4, size=110, y=.56, hl=['CHƯA', 'CHẮC'])], BLUE))
S.append(G(5, [w('GIẢ ĐỊNH: 2 LỜI MỜI', 5, size=120, y=.24, hl=['2', 'LỜI', 'MỜI']),
               cut('c02_phong_bi_luong', 5, y=.58, wd=600, anim='pop', dt=0.4)], GOLD))
S.append(G(6, [big('A: LƯƠNG CAO', 6, y=.22, size=150), cut('c07_nha_mo_hinh', 6, y=.5, wd=460, anim='pop', dt=0.6),
               w('PHẢI THUÊ NHÀ ĐẮT HƠN', 6, size=104, y=.78, dt=1.2, hl=['ĐẮT', 'HƠN'])], RED))
S.append(G(7, [big('B: LƯƠNG THẤP HƠN', 7, y=.22, size=120), cut('c01_chia_khoa_nha', 7, y=.5, wd=460, anim='pop', dt=0.6),
               w('GIỮ NHÀ CŨ · ĐI LÀM GẦN', 7, size=100, y=.78, dt=1.4, hl=['ĐI', 'LÀM', 'GẦN'])], GREEN))
S.append(G(8, [cut('c08_can_can', 8, y=.32, wd=600, anim='pop'), w('CHỈ NHÌN LƯƠNG?', 8, size=130, y=.62, hl=['LƯƠNG?']),
               w('DỄ BỎ QUA CÁCH TIẾT KIỆM ĐỀU', 8, size=84, y=.76, dt=1.4, maxw=980)], TEAL))
S.append(dict(at=9, bg='sat', lat=37.4979, lon=127.0276, z0=10, z1=15, zoom_dur=2.4, overlay=PURPLEC, overlay_a=.24,
              el=[w('GANGNAM · SEOUL', None, size=70, y=.12, dt=-0.3),
                  w('VIỆC TỐT DỒN VỀ ĐÔ THỊ LỚN', 9, size=110, y=.42, dt=0.6, hl=['ĐÔ', 'THỊ', 'LỚN']),
                  big('CẠNH TRANH CẢ CHỖ Ở', 9, y=.62, size=100, dt=2.2)]))
S.append(G(10, [w('ĐỪNG SO LƯƠNG HỢP ĐỒNG', 10, size=104, y=.26, strike=['LƯƠNG', 'HỢP', 'ĐỒNG']),
                big('SO TIỀN CÒN LẠI', 10, y=.48, size=140, dt=1.6),
                w('SAU TIỀN NHÀ · ĐI LẠI', 10, size=100, y=.64, dt=2.4, hl=['NHÀ', 'ĐI', 'LẠI'])], TEAL))
# --- 02
S.append(G(11, [big('02', 11, y=.26, size=260), w('VIỆC TỐT DỒN VỀ VÀI TẬP ĐOÀN', 11, size=110, y=.52, hl=['VÀI', 'TẬP', 'ĐOÀN']),
                w('ÁP LỰC CHI TIÊU TỪ LÚC CON CÒN NHỎ', 11, size=80, y=.72, dt=2.6, maxw=980, hl=['CHI', 'TIÊU'])], PURPLE))
S.append(P(12, 'p05_lop_hoc_them', [w('SỢ CON KHÔNG THEO KỊP', 12, size=110, y=.16, hl=['THEO', 'KỊP']),
                                    big('HỌC THÊM', 12, y=.83, size=160, dt=0.8)], REDC, .22))
S.append(G(13, [w('GIẢ ĐỊNH', 13, size=80, y=.12), big('100 ĐỒNG THU NHẬP', 13, y=.26, size=110, dt=0.2),
                cut('c04_sach_hoc_them', 13, y=.54, wd=480, anim='pop', dt=0.8),
                w('THÊM MỘT PHẦN CHO LỚP NGOÀI GIỜ', 13, size=80, y=.82, dt=1.6, maxw=980, hl=['LỚP', 'NGOÀI', 'GIỜ'])], GOLD))
S.append(G(14, [cut('c05_heo_dat', 14, y=.32, wd=560, anim='pop'), w('LẤY TỪ QUỸ DỰ PHÒNG?', 14, size=120, y=.62, hl=['DỰ', 'PHÒNG?']),
                w('KHÔNG CHỈ LÀ HỌC PHÍ', 14, size=96, y=.76, dt=1.4)], RED))
S.append(P(15, 'p06_cha_me_lo', [w('THU NHẬP GIÁN ĐOẠN', 15, size=116, y=.16, hl=['GIÁN', 'ĐOẠN']),
                                 big('KHÓ XOAY XỞ', 15, y=.83, size=140, dt=1.0)], REDC, .22))
S.append(G(16, [cut('c06_dong_ho', 16, y=.22, wd=300, anim='pop'),
                w('NHU CẦU THẬT CỦA CON?', 16, size=116, y=.46, hl=['NHU', 'CẦU', 'THẬT']),
                w('HAY VÌ NHÀ KHÁC CŨNG HỌC?', 16, size=100, y=.66, dt=2.4, hl=['NHÀ', 'KHÁC'])], BLUE))
# --- 03
S.append(G(17, [big('03', 17, y=.26, size=260), w('CÓ CON = CHI PHÍ LÂU DÀI', 17, size=116, y=.52, hl=['LÂU', 'DÀI']),
                w('KHÔNG CHỈ MỨC SỐNG HÔM NAY', 17, size=84, y=.7, dt=2.2, maxw=980)], TEAL))
S.append(P(18, 'p07_vo_chong_em_be_doc', [w('GIẢ ĐỊNH: CẢ HAI CÙNG ĐI LÀM', 18, size=88, y=.14, maxw=980, hl=['CẢ', 'HAI']),
                                      big('MỘT NGƯỜI GIẢM GIỜ LÀM', 18, y=.83, size=92, dt=1.8)], PURPLEC, .22))
S.append(G(19, [w('THU NHẬP MẤT ĐI', 19, size=120, y=.24, hl=['MẤT', 'ĐI']), big('+', 19, y=.38, size=160, dt=1.0),
                w('TIỀN CHĂM TRẺ PHÁT SINH', 19, size=110, y=.52, dt=1.4, hl=['CHĂM', 'TRẺ']),
                cut('c03_xe_day_em_be', 19, y=.78, wd=360, dt=1.8)], RED))
S.append(G(20, [big('0,72', 20, y=.2, size=240),
                art(20, 'Tổng tỷ suất sinh của Hàn Quốc năm 2023 giảm còn 0,72, thấp nhất thế giới', 'Thống kê Hàn Quốc · 28/02/2024',
                    ['Năm 2022: 0,78'], y=.58, dt=1.0)], RED))
# --- KẾT
S.append(P(21, 'p04_tau_dien_dong', [w('SONG ĐỀ HÀN QUỐC', 21, size=130, y=.16, hl=['SONG', 'ĐỀ']),
                                     big('NHÌN THẾ NÀO?', 21, y=.83, size=140, dt=1.0)], BLUEC, .22))
S.append(B(22, [vcard('p08_khu_van_phong', 22, w=820), big('VIỆC TỐT ≠ DỄ LẬP GIA ĐÌNH', 22, y=.89, size=72, dt=2.4)]))
S.append(P(23, 'p09_so_chi_tieu', [w('TÍNH NGÂN SÁCH KHI THU NHẬP GIẢM', 23, size=92, y=.16, maxw=980, hl=['THU', 'NHẬP', 'GIẢM']),
                                   big('TRƯỚC KHOẢN CHI DÀI HẠN', 23, y=.83, size=88, dt=2.2)], TEALC, .22))
S.append(P(24, 'p10_gia_dinh_vn', [w('CHỌN MỨC SỐNG', 24, size=130, y=.16, hl=['MỨC', 'SỐNG']),
                                   big('THÁNG KHÓ VẪN GÁNH ĐƯỢC', 24, y=.83, size=90, dt=1.0)], TEALC, .24))
S.append(G(25, [w('CHIA SẺ GÓC NHÌN – KHÔNG PHẢI KHUYẾN NGHỊ ĐẦU TƯ', 25, size=76, maxw=900)], 'gray'))
DUR = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else None
for i, sc in enumerate(S):
    m = max([e.get('dt', 0) for e in sc['el']] + [0])
    if DUR and m > DUR[i] * .55:
        for e in sc['el']:
            if e.get('dt', 0) > 0:
                e['dt'] = round(e['dt'] * DUR[i] * .55 / m, 2)

spec = dict(d, scenes=S, music_db=-30, tint=RED)
print(json.dumps(spec, ensure_ascii=False))
