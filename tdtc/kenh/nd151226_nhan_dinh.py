#!/usr/bin/env python3
"""Spec collage: Nhận định thị trường 15/12/2026 – "CPI GIẢM 1,41% MÀ LÃI SUẤT VẪN CAO".
Mở kiểu B (lưới vàng + vòi bơm xăng to giữa + big -1,41%). Chạy: python3 nd151226_nhan_dinh.py tts.json > ../spec/nd151226.json"""
import json, sys

d = json.load(open(sys.argv[1], encoding='utf-8'))
C = 'cp/nd151226/'
C3 = 'cp/nd131226/'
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
GOLDC = [200, 150, 30]
PURC = [130, 60, 190]
C4 = 'cp/nd141226/'
NSO = (21.0233, 105.8090)       # Cục Thống kê, 54 Nguyễn Chí Thanh, Hà Nội
NHNN = (21.0262, 105.8556)      # Ngân hàng Nhà nước, 49 Lý Thái Tổ, Hà Nội
HOSE = (10.7713, 106.7040)      # Sở GDCK TP.HCM, Q1
THAODIEN = (10.8030, 106.7380)  # khu căn hộ Thảo Điền, TP.HCM
BOJ = (35.6866, 139.7716)       # Ngân hàng Trung ương Nhật Bản, Nihonbashi, Tokyo
S = []
# --- MỞ (B): lưới vàng + vòi bơm xăng to giữa + big
S.append(G(0, [cut('c01_voi_bom_xang', None, y=.6, wd=760, anim='pop', dt=-0.3),
               big('-1,41%', None, y=.22, size=240, c='red', dt=-0.3),
               w('CPI THÁNG 11 · CHỈ 1 THÁNG', 0, size=88, y=.36, dt=0.8, hl=['CPI'])], GOLD))
S.append(G(1, [cut('c04_chia_khoa_nha', 1, y=.34, wd=460), big('13 – 16%', 1, y=.6, size=190, c='red', dt=1.2),
               w('LÃI VAY MUA NHÀ THẢ NỔI', 1, size=96, y=.75, dt=2.2, hl=['THẢ', 'NỔI'])], RED))
S.append(G(2, [cut('c09_can_can', 2, y=.36, wd=600), w('AI ĐƯỢC LỢI · AI CHỊU THIỆT?', 2, size=110, y=.72, dt=1.4,
                                                       hl=['LỢI', 'THIỆT?'])], 'gray'))
S.append(G(3, [w('LẠM PHÁT · TIẾT KIỆM · VAY NHÀ · CHỨNG KHOÁN', 3, size=96, y=.4, maxw=920, hl=['LẠM', 'PHÁT', 'VAY', 'NHÀ']),
               cut('c10_kinh_lup', 3, y=.72, wd=480, dt=2.6)], 'gray'))
# --- 01 LẠM PHÁT
S.append(G(4, [big('01', 4, y=.3, size=260), w('LẠM PHÁT', 4, size=190, hl=['LẠM', 'PHÁT'])], GOLD))
S.append(SAT(5, *NSO, [w('SÁNG 3/12 · CỤC THỐNG KÊ', 5, size=92, y=.28, hl=['3/12']),
                       big('CPI -1,41%', 5, y=.48, size=180, dt=1.4), w('SO VỚI THÁNG 10', 5, size=96, y=.64, dt=2.4)],
             GOLDC, .24, z0=10, z1=16))
S.append(P(6, 'p01_cay_xang', [w('NHÓM GIAO THÔNG', 6, size=110, y=.3, hl=['GIAO', 'THÔNG']),
                               big('-10,51%', 6, y=.48, size=210, c='red', dt=1.2),
                               w('KÉO CPI XUỐNG HƠN 1 ĐIỂM', 6, size=92, y=.64, dt=3.0)], 'red', .2))
S.append(G(7, [big('+3,14%', 7, y=.4, size=240, c='white'), w('SO VỚI CÙNG KỲ 2025', 7, size=104, y=.6, dt=1.0)], GOLD))
S.append(G(8, [bars(8, [444, 450], ['yellow', 'gray'], ['11 THÁNG', 'MỤC TIÊU'], ['4,44%', '≈4,5%'], h=700, bw=280, step=0.8, y=.78),
               big('DƯỚI MỤC TIÊU', 8, y=.14, size=130, c='green', dt=2.4)], GOLD))
S.append(G(9, [w('KHÔNG NẰM Ở CON SỐ GIẢM', 9, size=120, strike=['GIẢM'])], GOLD))
S.append(G(10, [art(10, 'Thuế tiêu thụ đặc biệt với xăng về 0% từ 1/11/2026', 'Nghị quyết 45/2026/NQ-CP',
                    ['Áp dụng đến hết 31/3/2027']),
                cut('c01_voi_bom_xang', 10, y=.8, wd=380, dt=3.0)], GOLD))
S.append(G(11, [cut('c02_lich_trong', 11, y=.34, wd=480, base=C4), big('31/3/2027', 11, y=.62, size=190, dt=1.0),
                w('HẾT MỨC THUẾ 0%', 11, size=100, y=.77, dt=2.0, hl=['0%'])], RED))
S.append(P(12, 'p02_cho', [w('CHÍNH SÁCH TẠM THỜI', 12, size=110, y=.32, hl=['TẠM', 'THỜI']),
                           w('KHÔNG PHẢI GIÁ TỰ HẠ', 12, size=110, y=.5, dt=2.4, strike=['TỰ', 'HẠ'])], GOLDC, .22))
S.append(G(13, [w('LẠM PHÁT CƠ BẢN', 13, size=120, y=.3, hl=['CƠ', 'BẢN']), big('+3,68%', 13, y=.5, size=220, dt=3.0),
                w('BỎ LƯƠNG THỰC · NĂNG LƯỢNG · GIÁ NHÀ NƯỚC', 13, size=72, y=.68, maxw=960, dt=1.0)], GOLD))
S.append(B(14, [vcard('p09_sieu_thi', 14), w('THÁNG 4 THUẾ QUAY LẠI · CPI DỄ BẬT', 14, size=84, y=.88, maxw=960, hl=['BẬT'])]))
S.append(G(15, [cut('c07_mui_ten_do', 15, y=.36, wd=360, base=C4, anim='down'), w('DẦU GIẢM TIẾP', 15, size=120, y=.6, dt=0.6),
                w('ÁP LỰC GIÁ 2027 NHẸ HƠN', 15, size=100, y=.75, dt=2.6, hl=['NHẸ', 'HƠN'])], GOLD))
S.append(G(16, [cut('c02_gio_hang', 16, y=.36, wd=620), w('XĂNG RẺ CHƯA PHẢI MẶT BẰNG GIÁ MỚI', 16, size=96, y=.74, dt=1.6, maxw=920, hl=['CHƯA', 'PHẢI'])], GOLD))
# --- 02 TIẾT KIỆM
S.append(G(17, [big('02', 17, y=.3, size=260), w('LÃI TIẾT KIỆM', 17, size=170, hl=['TIẾT', 'KIỆM'])], TEAL))
S.append(P(18, 'p03_quay_ngan_hang', [w('LÃI NIÊM YẾT ĐÃ HẠ NHẸ', 18, size=104, y=.32, hl=['HẠ']),
                                       w('TIỀN GỬI CHƯA HỀ RẺ', 18, size=110, y=.5, dt=2.6, hl=['CHƯA', 'HỀ'])], TEALC, .24))
S.append(G(19, [w('ĐẦU THÁNG 12 · PHỔ BIẾN', 19, size=96, y=.3), big('4,75 – 7,5%', 19, y=.5, size=180, c='green', dt=1.2),
                cut('c03_heo_dat', 19, y=.76, wd=420, dt=2.0)], TEAL))
S.append(G(20, [art(20, 'Chương trình cộng thêm đưa lãi thực nhận lên 8,5% – hơn 9%/năm', 'Khảo sát CafeF, VnBusiness · 7–8/12/2026',
                    ['Kèm điều kiện: gửi trực tuyến, số tiền, kỳ hạn']),
                big('8,5 – 9%+', 20, y=.8, size=170, c='green', dt=3.6)], TEAL))
S.append(G(21, [w('GIÁ CẢ HẠ · TIỀN VẪN ĐẮT?', 21, size=130, hl=['ĐẮT?'])], BLUE))
S.append(G(22, [cut('c06_bieu_do_nen', 22, y=.4, wd=600), w('TỐC ĐỘ CHO VAY', 22, size=130, y=.74, dt=0.8, hl=['CHO', 'VAY'])], BLUE))
S.append(SAT(23, *NHNN, [w('CUỐI THÁNG 11 · TÍN DỤNG', 23, size=92, y=.26, hl=['TÍN', 'DỤNG']),
                         big('21,2 TRIỆU TỶ', 23, y=.46, size=150, dt=1.2), big('+14,4%', 23, y=.62, size=190, c='green', dt=3.0)],
             BLUEC, .26, z0=10, z1=16))
S.append(G(24, [bars(24, [144, 150], ['green', 'gray'], ['ĐÃ ĐẠT', 'MỤC TIÊU'], ['14,4%', '15%'], h=700, bw=280, step=0.8, y=.78),
                big('CÒN ≈ 0,6 ĐIỂM', 24, y=.14, size=130, c='white', dt=2.4)], BLUE))
S.append(G(25, [bars(25, [1363, 1346], ['green', 'cyan'], ['TÍN DỤNG', 'TIỀN GỬI'], ['13,63%', '13,46%'], h=700, bw=280, step=0.6, y=.78),
                big('ĐẾN 20/11/2026', 25, y=.14, size=110, c='white')], BLUE))
S.append(G(26, [art(26, 'Tỷ lệ cho vay trên tiền gửi (LDR) khoảng 112%', 'VIS Rating · cuối quý III/2026',
                    ['Nhóm ngân hàng được theo dõi']),
                big('LDR ≈ 112%', 26, y=.8, size=170, c='red', dt=3.0)], BLUE))
S.append(G(27, [cut('c08_xap_tien', 27, y=.36, wd=560), w('TRẢ GIÁ CAO ĐỂ GIỮ NGƯỜI GỬI', 27, size=104, y=.72, dt=1.6,
                                                         hl=['GIỮ', 'NGƯỜI', 'GỬI'])], BLUE))
S.append(G(28, [w('NGƯỜI GỬI TIỀN ĐANG CÓ LỢI', 28, size=120, hl=['CÓ', 'LỢI'])], TEAL))
S.append(G(29, [cut('c07_may_tinh', 29, y=.42, wd=480), w('PHÉP TÍNH', 29, size=150, y=.76, hl=['PHÉP', 'TÍNH'])], TEAL))
S.append(G(30, [big('1 TỶ · 12 THÁNG · 7%', 30, y=.3, size=110, c='white'), big('+70 TRIỆU', 30, y=.5, size=210, c='green', dt=2.6),
                cut('c06_tui_tien', 30, y=.76, wd=380, base=C4, dt=3.0)], TEAL))
S.append(G(31, [bars(31, [70, 31, 39], ['green', 'red', 'yellow'], ['LÃI', 'TRƯỢT GIÁ', 'LÃI THẬT'], ['70', '≈31', '≈39'],
                     h=720, bw=220, step=0.8, y=.8), big('TRIỆU ĐỒNG', 31, y=.14, size=110, c='white')], TEAL))
S.append(P(32, 'p04_dem_tien', [big('≈ +4%', 32, y=.36, size=230, c='green'), w('LÃI SUẤT THỰC DƯƠNG', 32, size=110, y=.56, dt=1.2,
                                                                                  hl=['THỰC', 'DƯƠNG'])], TEALC, .24))
S.append(G(33, [w('GÓC NHÌN CỦA MÌNH', 33, size=110, y=.28, hl=['GÓC', 'NHÌN']),
                w('TÍN DỤNG > TIỀN GỬI', 33, size=120, y=.46, dt=1.4),
                big('LÃI KHÓ GIẢM SÂU', 33, y=.64, size=120, c='red', dt=3.2)], TEAL))
S.append(P(34, 'p06_chung_cu_hoang_hon', [w('HẠN MỨC MỚI ĐẦU 2027', 34, size=104, y=.3),
                                          w('CUỘC ĐUA KÉO DÀI QUA TẾT?', 34, size=104, y=.48, dt=2.8, hl=['QUA', 'TẾT?'])], TEALC, .24, base=C4))
# --- 03 VAY MUA NHÀ
S.append(G(35, [big('03', 35, y=.3, size=260), w('VAY MUA NHÀ', 35, size=180, hl=['VAY'])], PUR))
S.append(P(36, 'p06_vo_chong_hop_dong', [w('MẶT TRÁI CỦA TIỀN ĐẮT', 36, size=110, y=.32, hl=['MẶT', 'TRÁI'])], PURC, .26))
S.append(G(37, [art(37, 'Lãi vay mua nhà phổ biến 9,5% – 12%/năm', 'DKRA khảo sát 11 ngân hàng · 12/2026',
                    ['Thả nổi 13–16%, cá biệt 17–18%/năm']),
                big('9,5 – 12%', 37, y=.8, size=170, dt=3.0)], PUR))
S.append(G(38, [cut('c04_chia_khoa_nha', 38, y=.3, wd=400), big('13 – 16%', 38, y=.54, size=180, c='red', dt=1.4),
                big('CÁ BIỆT 17 – 18%', 38, y=.72, size=110, c='red', dt=3.0)], RED))
S.append(G(39, [w('TẤT TOÁN SỚM?', 39, size=130, y=.32), big('PHÍ 4 – 5%', 39, y=.52, size=190, c='red', dt=1.8)], PUR))
S.append(G(40, [cut('c07_may_tinh', 40, y=.42, wd=460), w('PHÉP TÍNH THỨ HAI', 40, size=130, y=.76, hl=['THỨ', 'HAI'])], PUR))
S.append(G(41, [big('VAY 2 TỶ · 9%', 41, y=.32, size=140, c='white'), big('≈ 15 TRIỆU', 41, y=.52, size=200, dt=1.8),
                w('TIỀN LÃI THÁNG ĐẦU', 41, size=100, y=.68, dt=2.6)], PUR))
S.append(G(42, [bars(42, [15, 23.3], ['yellow', 'red'], ['LÃI 9%', 'LÃI 14%'], ['≈15', '≈23'], h=760, bw=280, step=0.8, y=.82),
                big('LÃI MỖI THÁNG · TRIỆU', 42, y=.12, size=88, c='white')], RED))
S.append(G(43, [big('+8 TRIỆU', 43, y=.38, size=230, c='red'), w('MỖI THÁNG · CHỈ VÌ HẾT ƯU ĐÃI', 43, size=96, y=.58, dt=1.4)], RED))
S.append(G(44, [w('THỊ TRƯỜNG ĐÃ PHẢN ỨNG', 44, size=130, hl=['PHẢN', 'ỨNG'])], PUR))
S.append(SAT(45, *THAODIEN, [w('CĂN HỘ TP.HCM · QUÝ 3', 45, size=96, y=.28, hl=['QUÝ', '3']),
                             big('HẤP THỤ ≈ 58%', 45, y=.48, size=150, dt=1.2), w('NGƯỜI MUA Ở THỰC HOÃN LẠI', 45, size=92, y=.64, dt=3.0)],
             PURC, .26, z0=10, z1=16))
S.append(G(46, [w('GÓC NHÌN CỦA MÌNH', 46, size=110, y=.28, hl=['GÓC', 'NHÌN']),
                w('CPI GIẢM · LÃI VAY CHƯA GIẢM', 46, size=110, y=.48, dt=1.0, hl=['CHƯA']),
                cut('c05_mo_hinh_chung_cu', 46, y=.74, wd=420, dt=2.4)], PUR))
S.append(P(47, 'p05_cong_truong', [w('HUY ĐỘNG HẠ SAU TẾT', 47, size=104, y=.3),
                                   w('LÃI VAY GIẢM THEO · CHẬM VÀI THÁNG', 47, size=92, y=.46, dt=2.4, maxw=920, hl=['CHẬM'])], PURC, .24))
S.append(G(48, [w('TÍNH TRẢ NỢ Ở MỨC', 48, size=110, y=.3), big('THẢ NỔI 14%', 48, y=.5, size=170, c='red', dt=1.4),
                w('KHÔNG PHẢI MỨC ƯU ĐÃI', 48, size=100, y=.68, dt=2.8, strike=['ƯU', 'ĐÃI'])], PUR))
# --- 04 CHỨNG KHOÁN
S.append(G(49, [big('04', 49, y=.3, size=260), w('CHỨNG KHOÁN', 49, size=170, hl=['CHỨNG', 'KHOÁN'])], GREEN))
S.append(SAT(50, *HOSE, [w('PHIÊN 14/12 · CÓ LÚC', 50, size=96, y=.28, hl=['14/12']), big('≈ 1.678', 50, y=.48, size=220, dt=1.2),
                         w('NHỜ NHÓM VINGROUP', 50, size=96, y=.64, dt=2.6)], 'green', .2, z0=10, z1=16))
S.append(B(51, [vcard('p07_nha_dau_tu', 51), big('1.662,02', 51, y=.86, size=170, dt=1.6)]))
S.append(G(52, [big('≈ -400 TỶ', 52, y=.4, size=220, c='red'), w('KHỐI NGOẠI BÁN RÒNG', 52, size=110, y=.6, dt=0.8),
                cut('c07_mui_ten_do', 52, y=.8, wd=300, base=C4, dt=1.4)], RED))
S.append(G(53, [big('-8,42%', 53, y=.4, size=230, c='red'), w('GIÁ TRỊ GIAO DỊCH', 53, size=110, y=.6, dt=0.8)], RED))
S.append(G(54, [w('KHÔNG NẰM Ở SẮC XANH', 54, size=120, strike=['XANH'])], GREEN))
S.append(G(55, [cut('c09_can_can', 55, y=.36, wd=560), w('TIẾT KIỆM 7% · GẦN NHƯ KHÔNG RỦI RO', 55, size=92, y=.66, maxw=940, dt=1.2,
                                                        hl=['7%']),
                w('CỔ PHIẾU PHẢI HỨA NHIỀU HƠN', 55, size=96, y=.8, dt=4.0, hl=['NHIỀU', 'HƠN'])], GREEN))
S.append(G(56, [big('1.670 – 1.680', 56, y=.38, size=150, c='red'), w('CHẠM RỒI QUAY ĐẦU', 56, size=120, y=.56, dt=2.0),
                cut('c06_bieu_do_nen', 56, y=.78, wd=420, dt=2.6)], RED))
S.append(SAT(57, *BOJ, [w('NGÂN HÀNG TRUNG ƯƠNG NHẬT', 57, size=96, y=.28, maxw=960), big('HỌP 17 – 18/12', 57, y=.46, size=150, dt=1.6),
                        w('CHỜ KHẢ NĂNG TĂNG LÃI', 57, size=100, y=.62, dt=3.4, hl=['TĂNG', 'LÃI'])], BLUEC, .26, z0=10, z1=16))
S.append(P(58, 'p05_bang_dien', [w('GÓC NHÌN CỦA MÌNH', 58, size=110, y=.28, hl=['GÓC', 'NHÌN']),
                                 big('> 1.680', 58, y=.46, size=190, c='green', dt=1.2),
                                 w('KÈM THANH KHOẢN · MỞ ĐƯỜNG 1.700', 58, size=92, y=.62, dt=2.6, maxw=920, hl=['1.700'])],
           'green', .2, base='cp/nd121226/'))
S.append(G(59, [big('< 1.646', 59, y=.36, size=220, c='red'), w('QUAN SÁT VÙNG 1.630', 59, size=110, y=.56, dt=1.4, hl=['1.630'])], RED))
S.append(G(60, [w('LÃI HUY ĐỘNG HẠ · QUÝ 1/2027', 60, size=100, y=.32, maxw=940), big('CHẤT XÚC TÁC', 60, y=.52, size=170, c='green', dt=2.4),
                cut('c08_mui_ten_xanh', 60, y=.76, wd=320, base='cp/nd121226/', dt=3.0)], GREEN))
# --- KẾT
S.append(SAT(61, *HOSE, [w('NHÀ ĐẦU TƯ NHỎ NÊN NHÌN THẾ NÀO?', 61, size=110, hl=['THẾ', 'NÀO?'])], TEALC, .24, z0=11, z1=16))
S.append(G(62, [big('1', 62, y=.22, size=220), w('CPI GIẢM CHỦ YẾU NHỜ XĂNG VÀ THUẾ TẠM THỜI', 62, size=96, y=.46, maxw=920,
                                                 hl=['XĂNG', 'THUẾ']), cut('c02_gio_hang', 62, y=.76, wd=420, dt=3.0)], TEAL))
S.append(G(63, [big('2', 63, y=.22, size=220), w('LÃI THẬT ≈ 4% LÀ THƯỚC ĐO SO MỌI KÊNH', 63, size=96, y=.46, maxw=920,
                                                 hl=['≈', '4%']), cut('c03_heo_dat', 63, y=.76, wd=400, dt=3.0)], TEAL))
S.append(G(64, [big('3', 64, y=.22, size=220), w('VAY: TÍNH THEO LÃI THẢ NỔI', 64, size=104, y=.46, hl=['THẢ', 'NỔI']),
                cut('c04_chia_khoa_nha', 64, y=.74, wd=380, dt=2.4)], TEAL))
S.append(P(65, 'p08_hcm_dem', [w('TIỀN ĐẮT', 65, size=130, y=.28, hl=['ĐẮT']),
                               w('CƠ HỘI CHO NGƯỜI CÓ TIỀN NHÀN RỖI', 65, size=88, y=.44, dt=1.2, maxw=940, hl=['CƠ', 'HỘI']),
                               w('ÁP LỰC CHO NGƯỜI MANG NỢ', 65, size=96, y=.6, dt=2.2, hl=['ÁP', 'LỰC'])], TEALC, .22))
S.append(G(66, [w('BẠN ĐANG GỬI TIỀN HAY VAY TIỀN?', 66, size=110, y=.4, hl=['GỬI', 'VAY']),
                w('BÌNH LUẬN NHÉ', 67, size=110, y=.6)], TEAL))
S.append(G(68, [w('CHIA SẺ GÓC NHÌN – KHÔNG PHẢI KHUYẾN NGHỊ ĐẦU TƯ', 68, size=92, maxw=900)], 'gray'))

thumb = dict(lines=[dict(t='CPI GIẢM 1,41%', c='white', size=94),
                    dict(t='LÃI VAY 16%', c='red', size=120),
                    dict(t='AI ĐƯỢC · AI MẤT?', c='yellow', size=80)],
             img=C + 'p01_cay_xang.jpg', chip='Nhận định 15/12')
spec = dict(d, scenes=S, music_db=-30, tint='gold', thumb=thumb)
print(json.dumps(spec, ensure_ascii=False))
