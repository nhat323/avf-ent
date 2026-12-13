#!/usr/bin/env python3
"""Spec collage: Nhận định thị trường 13/12/2026 – "TUẦN 14–18/12: 4 NGÒI NỔ".
Mở kiểu B (lưới xanh + đồng hồ bấm giờ to giữa màn). Chạy: python3 nd131226_nhan_dinh.py tts.json > ../spec/nd131226.json"""
import json, sys

d = json.load(open(sys.argv[1], encoding='utf-8'))
C = 'cp/nd131226/'
C1 = 'cp/nd111226/'
C2 = 'cp/nd121226/'
K = 'cp/kt091226/'


def w(text, at, **k):
    return dict(type='words', text=text, at=at, **k)


def cut(src, at, x=.5, y=.5, wd=560, base=C, **k):
    return dict(type='cut', src=base + src + '.png', at=at, x=x, y=y, w=wd, bob=True, **k)


def vcard(src, at, base=C, **k):
    return dict(type='vcard', src=base + src + '.jpg', at=at, w=k.pop('w', 820), y=k.pop('y', .5), anim='up', **k)


def big(text, at, x=.5, y=.5, size=170, **k):
    return dict(type='big', text=text, at=at, x=x, y=y, size=size, **k)


def art(at, title, source, body, y=.42, **k):
    return dict(type='article', at=at, y=y, w=960, anim='up', title=title, source=source, body=body, **k)


def bars(at, vals, cols, labels, tops, **k):
    return dict(type='bars', at=at, vals=vals, cols=cols, labels=labels, tops=tops, y=k.pop('y', .8), h=k.pop('h', 800),
                bw=k.pop('bw', 240), step=k.pop('step', 1.0), **k)


def G(at, el, tint, **k):
    return dict(at=at, bg='grid', tint=tint, el=el, **k)


def B(at, el, **k):
    return dict(at=at, bg='black', el=el, **k)


def P(at, src, el, ov, a=.25, base=C, **k):
    return dict(at=at, bg='photo', src=base + src + '.jpg', dim=.2, overlay=ov, overlay_a=a, el=el, **k)


def SAT(at, lat, lon, el, ov, a=.24, z0=10, z1=15):
    return dict(at=at, bg='sat', lat=lat, lon=lon, z0=z0, z1=z1, zoom_dur=2.4, overlay=ov, overlay_a=a, el=el)


RED, GOLD, BLUE, GREEN, PUR, TEAL = 'red', 'gold', 'blue', 'green', 'purple', 'teal'
BLUEC = [40, 90, 200]
TEALC = [20, 150, 140]
HOSE = (10.7713, 106.7040)      # Sở GDCK TP.HCM, Võ Văn Kiệt Q1
NHNN = (21.0262, 105.8556)      # Ngân hàng Nhà nước, 49 Lý Thái Tổ, Hà Nội
BOJ = (35.6862, 139.7714)       # Ngân hàng Trung ương Nhật, Nihonbashi Tokyo
S = []
# --- MỞ (B): lưới xanh + đồng hồ bấm giờ
S.append(G(0, [cut('c01_dong_ho_bam_gio', None, y=.47, wd=700, anim='pop', dt=-0.3),
               big('4 SỰ KIỆN', None, y=.11, size=170, dt=0.2),
               w('1 TUẦN · 14 – 18/12', 0, size=110, y=.78, dt=1.2, hl=['14', '–', '18/12'])], BLUE))
S.append(P(1, 'p01_tokyo', [w('NHẬT BẢN TĂNG LÃI SUẤT', 1, size=100, y=.3, hl=['NHẬT', 'BẢN']),
                            big('CAO NHẤT TỪ 1995', 1, y=.52, size=130, dt=1.6)], BLUEC, .26))
S.append(G(2, [cut('c04_lich_ban', 2, x=.3, y=.32, wd=420), big('ĐÁO HẠN', 2, x=.66, y=.3, size=120, c='white'),
               big('830 TRIỆU USD', 2, y=.56, size=150, dt=1.6), w('ETF CƠ CẤU DANH MỤC', 2, size=96, y=.72, dt=2.4)], BLUE))
S.append(G(3, [big('> 7%', 3, y=.38, size=280, c='red'), w('LÃI LIÊN NGÂN HÀNG · 1 THÁNG', 3, size=96, y=.6, hl=['1', 'THÁNG'])], RED))
S.append(B(4, [vcard('p04_xem_dien_thoai', 4), big('TIỀN ĐẮT HAY RẺ?', 4, y=.88, size=120, dt=0.4)]))
S.append(G(5, [w('CHỨNG KHOÁN · NGÂN HÀNG · THẾ GIỚI · VÀNG', 5, size=96, y=.45, maxw=920,
                 hl=['CHỨNG', 'KHOÁN', 'THẾ', 'GIỚI', 'VÀNG'])], 'gray'))
# --- 01 CHỨNG KHOÁN
S.append(G(6, [big('01', 6, y=.3, size=260), w('CHỨNG KHOÁN', 6, size=170, hl=['CHỨNG', 'KHOÁN'])], RED))
S.append(SAT(7, *HOSE, [big('1.660,1', 7, y=.36, size=220, dt=0.4), big('+0,6 ĐIỂM / TUẦN', 7, y=.56, size=120, c='white', dt=1.6),
                        w('SÀN HOSE · 11/12', 7, size=90, y=.72, dt=2.4)], 'red', .22, z0=10, z1=16))
S.append(G(8, [bars(8, [1660, 1670, 1660, 1670, 1660], ['gray', 'green', 'red', 'green', 'red'],
                    ['T2', 'LÊN', 'LÙI', 'LÊN', 'T6'], ['1.658', '1.672', '1.643', '1.672', '1.660'], bw=150, step=0.6, h=700),
               big('CHẠM 1.670 HAI LẦN', 8, y=.12, size=96, c='white')], RED))
S.append(G(9, [big('≈ -2.300 TỶ', 9, y=.42, size=180, c='red'), w('KHỐI NGOẠI BÁN RÒNG · CẢ TUẦN', 9, size=96, y=.62)], RED))
S.append(G(10, [big('≈ 1.900 TỶ', 10, y=.34, size=190, c='red'), w('1 MÃ · PHIÊN 8/12', 10, size=110, y=.52, dt=1.0),
                w('CHỦ YẾU THỎA THUẬN', 10, size=100, y=.66, dt=2.6, hl=['THỎA', 'THUẬN'])], RED))
S.append(G(11, [w('KHÔNG NẰM Ở CON SỐ BÁN RÒNG', 11, size=110, strike=['BÁN', 'RÒNG'])], RED))
S.append(G(12, [big('2/5', 12, y=.34, size=300), w('PHIÊN KHỚP LỆNH VƯỢT TRUNG BÌNH 20 PHIÊN', 12, size=86, y=.58, maxw=900, dt=1.4),
                cut('c06_nen_ck', 12, y=.8, wd=600, base=C1, dt=2.6)], RED))
S.append(B(13, [vcard('p11_bang_dien', 13), w('BÁN KHÔNG HOẢNG · MUA CHƯA DÁM', 13, size=86, y=.88, hl=['CHƯA', 'DÁM'])]))
S.append(G(14, [cut('c05_dong_ho_bao_thuc', 14, y=.38, wd=480), w('2 SỰ KIỆN KỸ THUẬT', 14, size=120, y=.72, hl=['KỸ', 'THUẬT'])], BLUE))
S.append(G(15, [big('THỨ NĂM 17/12', 15, y=.34, size=150), w('VN30 THÁNG 12 ĐÁO HẠN', 15, size=110, y=.54, dt=1.4, hl=['ĐÁO', 'HẠN']),
                cut('c04_lich_ban', 15, y=.76, wd=340, dt=2.0)], BLUE))
S.append(G(16, [art(16, 'Hai quỹ ETF ngoại gần 830 triệu USD cơ cấu danh mục', 'Dự báo của CTCK · giao dịch 14 – 18/12/2026',
                    ['Hoàn tất cơ cấu ngày 18/12']),
                big('18/12', 16, y=.78, size=180, dt=2.6)], BLUE))
S.append(G(17, [bars(17, [204, 191], ['green', 'red'], ['MUA', 'BÁN'], ['≈204 TỶ', '≈191 TỶ'], h=850, bw=280, step=1.2),
                big('QUỸ VANECK · DỰ BÁO', 17, y=.12, size=96, c='white')], BLUE))
S.append(G(18, [big('+13 TỶ', 18, y=.4, size=280, c='green'), w('MUA RÒNG · RẤT NHỎ', 18, size=110, y=.62, hl=['RẤT', 'NHỎ'])], GREEN))
S.append(B(19, [vcard('p11_bang_dien', 19), w('XÁO TRỘN TỪNG MÃ · KHÔNG PHẢI TIỀN MỚI', 19, size=82, y=.88, maxw=960, hl=['KHÔNG'])]))
S.append(P(20, 'p11_bang_dien', [w('GÓC NHÌN CỦA MÌNH', 20, size=110, y=.28, hl=['GÓC', 'NHÌN']),
                                 big('1.650 – 1.670', 20, y=.48, size=150, dt=1.6),
                                 w('ĐÁY CŨ THÁNG 7', 20, size=110, y=.64, dt=3.0)], 'red', .2))
S.append(G(21, [big('> 1.700', 21, y=.34, size=220, c='green'), w('+ THANH KHOẢN CAO HƠN TRUNG BÌNH', 21, size=92, y=.54, dt=1.6),
                cut('c08_mui_ten_xanh', 21, y=.76, wd=320, base=C2, dt=3.0)], GREEN))
S.append(G(22, [big('< 1.630', 22, y=.36, size=220, c='red'), w('TÍCH LŨY THÊM TRƯỚC TẾT', 22, size=110, y=.56, dt=2.2),
                cut('c02_bieu_do_giam', 22, y=.78, wd=360, base=C1, dt=3.0)], RED))
# --- 02 TIỀN TRONG NGÂN HÀNG
S.append(G(23, [big('02', 23, y=.3, size=260), w('TIỀN TRONG NGÂN HÀNG', 23, size=130, hl=['NGÂN', 'HÀNG'])], TEAL))
S.append(SAT(24, *NHNN, [w('NGÂN HÀNG NHÀ NƯỚC · HÀ NỘI', 24, size=90, y=.26, hl=['NHÀ', 'NƯỚC']),
                         big('HÚT RÒNG', 24, y=.46, size=170, c='white', dt=0.8),
                         big('≈ 25.100 TỶ', 24, y=.62, size=170, dt=1.8)], TEALC, .26, z0=10, z1=16))
S.append(G(25, [big('TUẦN 2', 25, y=.32, size=220), w('LIÊN TIẾP HÚT RÒNG', 25, size=110, y=.5),
                big('x2', 25, y=.7, size=200, c='red', dt=2.0)], TEAL))
S.append(G(26, [big('4,5%', 26, y=.4, size=280, c='white'), w('QUA ĐÊM · LIÊN NGÂN HÀNG', 26, size=100, y=.62)], TEAL))
S.append(G(27, [art(27, 'Lãi suất liên ngân hàng kỳ hạn 1 tháng lên 7,28%', 'Số liệu đến 9/12/2026 · tổng hợp báo chí',
                    ['Tăng 1,15 điểm % so với tuần trước', 'Qua đêm: 4,52%']),
                big('7,28%', 27, y=.78, size=180, c='red', dt=2.4)], RED))
S.append(G(28, [bars(28, [4.52, 4.67, 5.04, 7.28, 8.0], ['teal', 'teal', 'cyan', 'red', 'red'],
                     ['QUA ĐÊM', '1 TUẦN', '2 TUẦN', '1 THÁNG', '3 THÁNG'], ['4,52', '4,67', '5,04', '7,28', '8,0'],
                     bw=150, step=0.5, h=800),
                big('LÃI LIÊN NGÂN HÀNG %', 28, y=.12, size=96, c='white')], TEAL))
S.append(G(29, [big('4,5%', 29, x=.5, y=.3, size=160, c='white'), w('KHOẢNG CÁCH', 29, size=110, y=.47, dt=1.0, hl=['KHOẢNG', 'CÁCH']),
                big('7,3%', 29, x=.5, y=.64, size=180, c='red', dt=1.8)], TEAL))
S.append(P(30, 'p10_ngan_hang_dem', [w('KHÔNG THIẾU HÔM NAY', 30, size=110, y=.36, strike=['THIẾU']),
                                     w('LO THIẾU CUỐI NĂM · TRƯỚC TẾT', 30, size=100, y=.54, dt=2.0, hl=['CUỐI', 'NĂM'])], TEALC, .26))
S.append(B(31, [vcard('p02_quay_ngan_hang', 31), w('TRANH NHAU TIỀN GỬI', 31, size=110, y=.88, hl=['TIỀN', 'GỬI'])]))
S.append(G(32, [cut('c10_so_tiet_kiem', 32, y=.3, wd=460), big('≈ 8,5%/NĂM', 32, y=.56, size=170, dt=1.6),
                w('KỲ 6 – 11 THÁNG · CÓ ĐIỀU KIỆN', 32, size=92, y=.72, dt=3.0, hl=['ĐIỀU', 'KIỆN'])], TEAL))
S.append(G(33, [w('PHÉP TÍNH', 33, size=110, y=.22, hl=['PHÉP', 'TÍNH']), big('1 TỶ x 8,5%', 33, y=.42, size=160, c='white', dt=0.6),
                big('x 6/12 THÁNG', 33, y=.58, size=140, c='white', dt=2.0), cut('c07_tien_vnd', 33, y=.8, wd=440, dt=2.6)], TEAL))
S.append(G(34, [big('≈ 42,5 TRIỆU', 34, y=.4, size=190, c='green'), w('GẦN NHƯ KHÔNG RỦI RO GIÁ', 34, size=100, y=.6, dt=1.4)], GREEN))
S.append(G(35, [cut('c06_can_dia', 35, y=.36, wd=560), w('MỨC SÀN CỔ PHIẾU VÀ NHÀ ĐẤT PHẢI VƯỢT', 35, size=90, y=.72, maxw=920,
                                                         hl=['PHẢI', 'VƯỢT'], dt=1.0)], TEAL))
S.append(G(36, [art(36, 'Tỷ giá trung tâm kết tuần 25.689 đồng/USD', 'NHNN · tuần 7 – 11/12/2026',
                    ['Giảm 11 đồng so với cuối tuần trước', 'DXY lùi về khoảng 105,1']),
                big('-11 ĐỒNG', 36, y=.78, size=170, c='green', dt=2.6)], BLUE))
S.append(G(37, [cut('c04_dola', 37, y=.36, wd=560, base=C1), big('≈ 26.220', 37, y=.64, size=180, dt=1.0),
                w('USD TỰ DO · CHIỀU BÁN', 37, size=96, y=.78, dt=2.0)], BLUE))
S.append(P(38, 'p03_dem_tien', [w('GÓC NHÌN CỦA MÌNH', 38, size=110, y=.26, hl=['GÓC', 'NHÌN']),
                                big('1 THÁNG > 7%', 38, y=.46, size=150, dt=1.6),
                                w('LÃI HUY ĐỘNG KHÓ GIẢM', 38, size=100, y=.62, dt=3.6, hl=['KHÓ'])], TEALC, .24))
S.append(B(39, [vcard('p08_vo_chong_tiet_kiem', 39), w('LÃI VAY MUA NHÀ KHÓ RẺ', 39, size=100, y=.88, hl=['KHÓ', 'RẺ'])]))
S.append(G(40, [cut('c03_ket_sat', 40, y=.32, wd=520), big('≈ 187 NGHÌN TỶ', 40, y=.6, size=150, dt=1.6),
                w('BƠM BÙ: ÁP LỰC NHẸ ĐI', 40, size=100, y=.76, dt=3.4, hl=['NHẸ'])], GREEN))
# --- 03 LÃI SUẤT THẾ GIỚI
S.append(G(41, [big('03', 41, y=.3, size=260), w('LÃI SUẤT THẾ GIỚI', 41, size=140, hl=['THẾ', 'GIỚI'])], BLUE))
S.append(SAT(42, *BOJ, [w('NGÂN HÀNG TRUNG ƯƠNG NHẬT · TOKYO', 42, size=84, y=.24, maxw=960, hl=['NHẬT']),
                        big('17 – 18/12', 42, y=.48, size=200, dt=1.0), w('HỌP CHÍNH SÁCH', 42, size=110, y=.66, dt=2.0)],
             BLUEC, .26, z0=10, z1=16))
S.append(G(43, [big('1,25%', 43, y=.3, size=180, c='white'), cut('c08_mui_ten_xanh', 43, y=.48, wd=200, base=C2, dt=1.6),
                big('1,5%', 43, y=.66, size=240, dt=2.4), w('THEO KYODO', 43, size=80, y=.84, c='white')], BLUE))
S.append(P(44, 'p12_den_long_tokyo', [big('≈ 31 NĂM', 44, y=.36, size=200),
                                      w('LẦN TĂNG THỨ 3 TRONG NĂM', 44, size=100, y=.56, dt=2.4, hl=['THỨ', '3'])], BLUEC, .24))
S.append(G(45, [big('FED +0,25', 45, y=.4, size=210), w('ĐIỂM PHẦN TRĂM · THÁNG 12', 45, size=100, y=.6)], BLUE))
S.append(G(46, [big('17/19', 46, y=.34, size=260), w('THÀNH VIÊN FED: TĂNG ≥ 0,5 ĐIỂM NĂM 2027', 46, size=86, y=.58, maxw=920, dt=1.6,
                                                    hl=['2027'])], BLUE))
S.append(G(47, [w('KHÔNG NẰM Ở NHẬT HAY MỸ', 47, size=110, y=.38, strike=['NHẬT', 'MỸ']),
                w('MÀ Ở ĐỒNG TIỀN ĐI VAY', 47, size=110, y=.56, dt=1.8, hl=['ĐI', 'VAY'])], BLUE))
S.append(G(48, [cut('c02_dong_yen', 48, y=.38, wd=600), w('YÊN RẺ = VỐN VAY TOÀN CẦU', 48, size=104, y=.72, hl=['YÊN', 'RẺ'])], BLUE))
S.append(P(49, 'p06_cang_container', [w('VAY YÊN ĐẮT LÊN', 49, size=110, y=.32, hl=['ĐẮT']),
                                      w('VỐN RÚT VỀ', 49, size=120, y=.48, dt=1.8),
                                      w('MỚI NỔI BỊ BÁN TRƯỚC', 49, size=100, y=.64, dt=3.6, hl=['BÁN', 'TRƯỚC'])], 'red', .24))
S.append(G(50, [big('KHỐI NGOẠI', 50, y=.38, size=170, c='white'), w('KHÓ MUA RÒNG MẠNH NGẮN HẠN', 50, size=100, y=.58, dt=1.4, hl=['KHÓ'])], RED))
S.append(P(51, 'p01_tokyo', [w('GÓC NHÌN CỦA MÌNH', 51, size=110, y=.28, hl=['GÓC', 'NHÌN']),
                             big('1,5% ĐÃ VÀO GIÁ?', 51, y=.48, size=140, dt=2.0)], BLUEC, .26))
S.append(G(52, [big('2%', 52, y=.36, size=300), w('GIỮA NĂM SAU?', 52, size=130, y=.6, dt=1.4, hl=['NĂM', 'SAU?'])], BLUE))
S.append(G(53, [cut('c08_den_giao_thong', 53, x=.22, y=.45, wd=300), big('CÓ', 53, x=.62, y=.36, size=200, c='red'),
                w('USD & CỔ PHIẾU RUNG THÊM', 53, size=86, y=.6, x=.62, maxw=640, dt=1.0)], RED))
S.append(G(54, [big('KHÔNG', 54, y=.38, size=220, c='green'), w('ÁP LỰC DỊU BỚT', 54, size=120, y=.6, dt=1.2)], GREEN))
# --- 04 VÀNG
S.append(G(55, [big('04', 55, y=.3, size=260), w('VÀNG', 55, size=200, hl=['VÀNG'])], GOLD))
S.append(P(56, 'p09_tiem_vang', [w('SJC CHỐT TUẦN · 12/12', 56, size=96, y=.3, hl=['SJC']),
                                 big('132 – 136', 56, y=.5, size=200, dt=1.6), w('TRIỆU ĐỒNG / LƯỢNG', 56, size=96, y=.66, dt=2.4)],
           'yellow', .18))
S.append(G(57, [big('-2 TRIỆU', 57, y=.4, size=230, c='red'), w('SO VỚI CUỐI TUẦN TRƯỚC', 57, size=100, y=.6)], RED))
S.append(G(58, [art(58, 'Vàng thế giới khép tuần quanh 3.731 USD/ounce', 'Tổng hợp báo chí · 12/12/2026',
                    ['Quy đổi khoảng 118 triệu đồng/lượng', 'Chưa tính thuế, phí']),
                big('≈ 118 TRIỆU', 58, y=.78, size=160, dt=2.6)], GOLD))
S.append(G(59, [bars(59, [118, 136], ['cyan', 'yellow'], ['THẾ GIỚI', 'SJC BÁN'], ['≈118', '136'], h=880, bw=280, step=0.8),
                big('ĐẮT HƠN ≈ 18 TRIỆU', 59, y=.12, size=110, c='red')], GOLD))
S.append(G(60, [cut('c09_vong_vang', 60, y=.3, wd=480), big('MUA – BÁN: 4 TRIỆU', 60, y=.56, size=100, dt=1.4),
                big('≈ 3%', 60, y=.74, size=200, c='red', dt=3.0)], GOLD))
S.append(G(61, [big('+3%', 61, y=.4, size=280, c='green'), w('MỚI HÒA VỐN', 61, size=130, y=.62, hl=['HÒA', 'VỐN'])], GOLD))
S.append(G(62, [big('18', 62, x=.5, y=.24, size=170, c='white'), cut('c02_bieu_do_giam', 62, y=.4, wd=260, base=C1, dt=0.8),
                big('10 TRIỆU', 62, y=.56, size=160, dt=1.6), big('≈ -6%', 62, y=.76, size=190, c='red', dt=4.0)], RED))
S.append(B(63, [vcard('p09_tiem_vang', 63), w('RỦI RO NẰM Ở KHOẢNG CHÊNH', 63, size=96, y=.88, hl=['KHOẢNG', 'CHÊNH'])]))
S.append(P(64, 'p09_tiem_vang', [w('GÓC NHÌN CỦA MÌNH', 64, size=110, y=.28, hl=['GÓC', 'NHÌN']),
                                 w('LÃI SUẤT MỸ + NHẬT ĐI LÊN', 64, size=100, y=.46, dt=1.4),
                                 big('LỰC CẢN', 64, y=.62, size=190, c='red', dt=3.2)], 'yellow', .18))
S.append(G(65, [big('> 3.700 USD', 65, y=.36, size=170, c='green'), w('TRONG NƯỚC ĐI NGANG', 65, size=110, y=.56, dt=2.0),
                cut('c04_thoi_vang', 65, y=.78, wd=380, base=C2, dt=2.6)], GOLD))
S.append(G(66, [big('< 3.640 USD', 66, y=.36, size=170, c='red'), w('VÀNG MIẾNG GIẢM NHANH HƠN', 66, size=100, y=.56, dt=2.0)], RED))
# --- KẾT
S.append(SAT(67, *HOSE, [w('NHÀ ĐẦU TƯ NHỎ NÊN NHÌN THẾ NÀO?', 67, size=110, hl=['THẾ', 'NÀO?'])], TEALC, .24, z0=11, z1=16))
S.append(G(68, [big('1', 68, y=.22, size=220), w('TUẦN ĐÁO HẠN NHIỄU: ĐỪNG ĐỌC 1 PHIÊN THÀNH XU HƯỚNG', 68, size=88, y=.48, maxw=920,
                                                  hl=['NHIỄU']), cut('c06_nen_ck', 68, y=.78, wd=700, base=C1, dt=2.6)], TEAL))
S.append(G(69, [big('2', 69, y=.22, size=220), w('LÃI GỬI ≈ 8% LÀ THƯỚC ĐO', 69, size=104, y=.48, hl=['THƯỚC', 'ĐO']),
                cut('c10_so_tiet_kiem', 69, y=.76, wd=400, dt=2.6)], TEAL))
S.append(G(70, [big('3', 70, y=.22, size=220), w('VÀNG: TÍNH CẢ HAI KHOẢN CHÊNH', 70, size=100, y=.48, hl=['HAI', 'KHOẢN', 'CHÊNH']),
                cut('c06_can_dia', 70, y=.76, wd=420, dt=2.4)], TEAL))
S.append(G(71, [cut('c07_heo', 71, y=.38, wd=480, base=K), w('HẠN CHẾ VAY NỢ ĐỂ ĐẦU TƯ', 71, size=104, y=.72, hl=['HẠN', 'CHẾ'])], TEAL))
S.append(P(72, 'p07_lich_ke_hoach', [w('TUẦN NÀY TIỀN CỦA BẠN Ở ĐÂU?', 72, size=100, y=.3, hl=['Ở', 'ĐÂU?']),
                                     w('TIẾT KIỆM · CỔ PHIẾU · VÀNG', 72, size=100, y=.5, dt=2.0, hl=['TIẾT', 'KIỆM', 'VÀNG'])], TEALC, .24))
S.append(G(73, [w('BÌNH LUẬN CHO MÌNH BIẾT NHÉ', 73, size=120, hl=['BÌNH', 'LUẬN'])], TEAL))
S.append(G(74, [w('CHIA SẺ GÓC NHÌN – KHÔNG PHẢI KHUYẾN NGHỊ ĐẦU TƯ', 74, size=92, maxw=900)], 'gray'))

thumb = dict(lines=[dict(t='TUẦN 14 – 18/12', c='white', size=92),
                    dict(t='4 NGÒI NỔ', c='red', size=120),
                    dict(t='LÃI SUẤT > 7% · VÀNG -2 TRIỆU', c='yellow', size=54)],
             img=C + 'p01_tokyo.jpg', chip='Nhận định 13/12')
spec = dict(d, scenes=S, music_db=-30, tint='blue', thumb=thumb)
print(json.dumps(spec, ensure_ascii=False))
