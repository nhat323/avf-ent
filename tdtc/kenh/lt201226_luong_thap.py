#!/usr/bin/env python3
"""Spec collage: "LƯƠNG THẤP: LỢI THẾ CỦA AI?" (20/12/2026, nguồn TikTok – kịch bản W131 viết mới, đã kiểm số liệu).
Mở kiểu C (vệ tinh lao xuống KCN Yên Phong, Bắc Ninh + phủ xanh ngọc). Chạy: python3 lt201226_luong_thap.py tts.json dur.json > ../spec/lt201226.json"""
import json, sys

d = json.load(open(sys.argv[1], encoding='utf-8'))
C = 'cp/lt201226/'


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
# --- MỞ (C): vệ tinh lao xuống KCN Yên Phong (Bắc Ninh) + phủ xanh ngọc
S.append(dict(at=0, bg='sat', lat=21.2170, lon=105.9440, z0=10, z1=15, zoom_dur=2.4, overlay=TEALC, overlay_a=.24,
              el=[w('KCN YÊN PHONG · BẮC NINH', None, size=70, y=.12, dt=-0.3),
                  w('TĂNG CA ĐỀU ĐẶN', 0, size=130, y=.42, dt=0.6, hl=['TĂNG', 'CA']),
                  big('VẪN KHÔNG DƯ?', 0, y=.6, size=150, dt=1.6)]))
S.append(P(1, 'p02_phong_tro', [w('HẾT CA TỐI', 1, size=140, y=.18, hl=['CA', 'TỐI']),
                                big('TIỀN TRỌ LẤY ĐÂU?', 1, y=.82, size=104, dt=1.4)], TEALC, .22))
S.append(G(2, [cut('c06_mu_bao_ho', 2, y=.3, wd=520, anim='pop'), w('LƯƠNG THẤP HÚT NHÀ MÁY', 2, size=104, y=.56, hl=['LƯƠNG', 'THẤP']),
               big('NGƯỜI LÀM KHÓ TÍNH XA?', 2, y=.74, size=82, dt=2.4)], TEAL))
S.append(G(3, [w('VẤN ĐỀ NẰM Ở ĐÂU?', 3, size=160, hl=['ĐÂU?'])], BLUE))
S.append(G(4, [cut('c08_can_can', 4, y=.3, wd=560, anim='pop'), w('DOANH NGHIỆP: CHI PHÍ', 4, size=110, y=.58, hl=['CHI', 'PHÍ']),
               w('BẠN: TIỀN ĐỦ SỐNG', 4, size=110, y=.72, dt=2.4, hl=['ĐỦ', 'SỐNG'])], BLUE))
# --- 01
S.append(G(5, [big('01', 5, y=.28, size=260), w('VIỆC NHIỀU CHƯA CHẮC THU NHẬP VỮNG', 5, size=100, y=.56, hl=['CHƯA', 'CHẮC'])], GOLD))
S.append(G(6, [big('8,4 TRIỆU', 6, y=.2, size=200),
               art(6, 'Thu nhập bình quân của người lao động năm 2025 đạt 8,4 triệu đồng/tháng', 'Cục Thống kê · 01/2026',
                   ['Tăng 685.000 đồng so với năm 2024'], y=.58, dt=1.0)], GOLD))
S.append(P(7, 'p05_ca_dem', [w('MỨC BÌNH QUÂN', 7, size=130, y=.18, hl=['BÌNH', 'QUÂN']),
                             big('THÁNG ÍT VIỆC?', 7, y=.82, size=130, dt=1.6)], GOLDC, .22))
S.append(G(8, [w('GIẢ ĐỊNH: 2 THÁNG KHÔNG TĂNG CA', 8, size=84, y=.16, hl=['2', 'THÁNG']),
               cut('c03_chia_khoa_nha', 8, y=.42, wd=460, anim='pop', dt=0.6),
               w('TIỀN ĂN: BỚT ĐƯỢC', 8, size=110, y=.66, dt=1.8), w('TIỀN TRỌ: KHÓ GIẢM', 8, size=110, y=.79, dt=2.8, hl=['KHÓ', 'GIẢM'])], RED))
S.append(P(9, 'p04_so_chi_tieu', [w('NGÂN SÁCH', 9, size=150, y=.18, hl=['NGÂN', 'SÁCH']),
                                  big('TÍNH BẰNG LƯƠNG CHẮC', 9, y=.82, size=96, dt=1.6)], TEALC, .22))
S.append(G(10, [cut('c05_heo_dat', 10, y=.32, wd=560, anim='pop'), w('TIỀN TĂNG CA ĐỂ TÍCH LŨY', 10, size=100, y=.6, hl=['TÍCH', 'LŨY']),
                w('KHÔNG GÁNH TRẢ GÓP CỐ ĐỊNH', 10, size=86, y=.74, dt=2.4, strike=['TRẢ', 'GÓP'])], TEAL))
# --- 02
S.append(G(11, [big('02', 11, y=.28, size=260), w('NHÂN CÔNG RẺ KHÔNG GIỮ ĐƠN HÀNG MÃI', 11, size=100, y=.56, hl=['KHÔNG', 'GIỮ'])], PURPLE))
S.append(P(12, 'p03_day_chuyen', [big('2008', 12, y=.2, size=220),
                                  art(12, 'Samsung khởi công nhà máy điện thoại đầu tiên tại Bắc Ninh', 'Samsung Newsroom · VCCI',
                                      ['Năm 2008, dự án đầu tiên của tập đoàn tại Việt Nam'], y=.6, dt=1.0)], PURPLEC, .22))
S.append(P(13, 'p06_xe_may_di_lam', [w('VIỆC LÀM NGAY TẠI ĐỊA PHƯƠNG', 13, size=100, y=.18, hl=['ĐỊA', 'PHƯƠNG']),
                                     cut('c04_dien_thoai', 13, x=.82, y=.74, wd=220, dt=1.2)], PURPLEC, .2))
S.append(G(14, [w('GIẢ ĐỊNH: 2 LỜI MỜI', 14, size=100, y=.16),
                big('A: NHIỀU NHỜ CA ĐÊM', 14, y=.38, size=92, dt=1.0), big('B: LƯƠNG CƠ BẢN ỔN', 14, y=.54, size=92, dt=2.6),
                cut('c02_dong_ho_bao_thuc', 14, y=.78, wd=340, dt=1.4)], GOLD))
S.append(G(15, [w('BỎ PHỤ CẤP CA ĐÊM', 15, size=110, y=.22, strike=['PHỤ', 'CẤP']), w('TRỪ ĐI LẠI', 15, size=120, y=.38, dt=1.6),
                w('TRỪ ĂN UỐNG', 15, size=120, y=.52, dt=2.6), cut('c01_phong_bi_luong', 15, y=.76, wd=460, dt=3.0)], RED))
S.append(P(16, 'p07_bang_tuyen_dung', [w('SO PHẦN THỰC CÒN LẠI', 16, size=110, y=.18, hl=['THỰC', 'CÒN', 'LẠI']),
                                       big('ĐỪNG SO SỐ TRÊN TIN', 16, y=.82, size=100, dt=2.0)], PURPLEC, .22))
# --- 03
S.append(G(17, [big('03', 17, y=.28, size=260), w('KỸ NĂNG MANG ĐI ĐƯỢC', 17, size=120, y=.56, hl=['MANG', 'ĐI'])], GREEN))
S.append(G(18, [big('10 GIỜ', 18, y=.26, size=240), w('HỌC THÊM · GIẢ ĐỊNH', 18, size=90, y=.5, dt=0.8),
                cut('c07_ban_ve', 18, y=.74, wd=560, dt=1.2)], GREEN))
S.append(P(19, 'p09_hoc_ban_ve', [w('ĐỌC TIN TUYỂN DỤNG QUANH NHÀ', 19, size=96, y=.18, hl=['TIN', 'TUYỂN', 'DỤNG']),
                                  big('ĐỪNG CHỌN VÌ TÊN HAY', 19, y=.82, size=96, dt=2.0)], GREENC, .22))
S.append(B(20, [vcard('p08_kiem_tra_loi', 20, w=820), big('KIỂM LỖI · ĐỌC BẢN VẼ', 20, y=.89, size=84, dt=2.0)]))
S.append(G(21, [w('VIỆC KHÓ HƠN, ÍT LỖI HƠN', 21, size=110, y=.3, hl=['KHÓ', 'ÍT', 'LỖI']),
                big('LƯƠNG KHÔNG CÒN', 21, y=.54, size=100, dt=2.6), big('LÀ TẤT CẢ', 21, y=.65, size=100, dt=3.2)], BLUE))
# --- KẾT
S.append(P(22, 'p01_cong_nhan_tan_ca', [w('NHÂN CÔNG RẺ', 22, size=140, y=.18, hl=['RẺ']),
                                        big('VIỆC LÀM BAN ĐẦU', 22, y=.72, size=110, dt=1.8),
                                        w('KHÔNG PHẢI NỀN TẢNG LÂU DÀI', 22, size=72, y=.84, dt=3.0)], TEALC, .24))
S.append(G(23, [cut('c05_heo_dat', 23, y=.3, wd=520, anim='pop'), w('THU NHẬP GIẢM?', 23, size=120, y=.56, hl=['GIẢM?']),
                w('CÓ DỰ PHÒNG VÀ KỸ NĂNG?', 23, size=100, y=.7, dt=2.4, hl=['DỰ', 'PHÒNG', 'KỸ', 'NĂNG?'])], TEAL))
S.append(P(24, 'p10_tiet_kiem', [w('SỐNG BẰNG LƯƠNG CHẮC', 24, size=110, y=.18, hl=['LƯƠNG', 'CHẮC']),
                                 w('ĐỂ DÀNH THU NHẬP THÊM', 24, size=104, y=.82, dt=1.4, hl=['ĐỂ', 'DÀNH'])], TEALC, .22))
S.append(G(25, [w('CHIA SẺ GÓC NHÌN – KHÔNG PHẢI KHUYẾN NGHỊ ĐẦU TƯ', 25, size=76, maxw=900)], 'gray'))
# giây của từng cảnh theo giọng thật: co các dt để phần tử cuối hiện trước 55% cảnh
DUR = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else None
for i, sc in enumerate(S):
    m = max([e.get('dt', 0) for e in sc['el']] + [0])
    if DUR and m > DUR[i] * .55:
        for e in sc['el']:
            if e.get('dt', 0) > 0:
                e['dt'] = round(e['dt'] * DUR[i] * .55 / m, 2)

spec = dict(d, scenes=S, music_db=-30, tint=TEAL)
print(json.dumps(spec, ensure_ascii=False))
