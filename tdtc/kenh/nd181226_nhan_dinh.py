#!/usr/bin/env python3
"""Spec collage: Nhận định 18/12/2026 – khối ngoại rút vốn, VN-Index 3 phiên giảm. Mở kiểu C (vệ tinh lao vào HOSE + phủ đỏ)."""
import json, sys

d = json.load(open(sys.argv[1], encoding='utf-8'))
C = 'cp/nd181226/'
C7 = 'cp/nd171226/'
C5 = 'cp/nd151226/'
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

RED, GOLD, BLUE, GREEN, PUR, TEAL = 'red', 'gold', 'blue', 'green', 'purple', 'teal'
BLUEC = [40, 90, 200]
TEALC = [20, 150, 140]
REDC = [200, 40, 40]
C4 = 'cp/nd141226/'
C6 = 'cp/nd161226/'
HOSE = (10.7713, 106.7040)      # Sở GDCK TP.HCM, Q1
HNX = (21.0236, 105.8585)       # Sở GDCK Hà Nội, 2 Phan Chu Trinh
NHNN = (21.0262, 105.8556)      # Ngân hàng Nhà nước, 49 Lý Thái Tổ, Hà Nội
BOJ = (35.6862, 139.7717)       # Ngân hàng Trung ương Nhật Bản, Nihonbashi, Tokyo
S = []
A = S.append
# --- MỞ (C): vệ tinh lao thẳng vào sàn HOSE + phủ đỏ
A(SAT(0, *HOSE, [w('NĂM 2026 · KHỐI NGOẠI ĐÃ RÚT', None, size=92, y=.24, dt=-0.3, maxw=980, hl=['KHỐI', 'NGOẠI']),
                 big('5 TỶ ĐÔ', None, y=.4, size=260, dt=-0.3),
                 w('KHỎI CHỨNG KHOÁN VIỆT NAM', 0, size=96, y=.56, dt=1.6, maxw=980, hl=['VIỆT', 'NAM']),
                 w('SÀN HOSE · QUẬN 1', 0, size=80, y=.84, dt=2.6)], REDC, .26, z0=10, z1=16))
A(G(1, [cut('c07_mui_ten_do', 1, y=.3, wd=360, base=C4), w('PHIÊN HÔM QUA · BÁN RÒNG', 1, size=96, y=.52, maxw=980), big('-745 TỶ', 1, y=.68, size=240, c='red', dt=1.4)], RED))
A(G(2, [cut('c01_nen_xanh_do', 2, y=.36, wd=740), w('3 PHIÊN GIẢM LIÊN TIẾP', 2, size=100, y=.66, maxw=980, hl=['3', 'PHIÊN']), big('1.648', 2, y=.8, size=190, dt=2.0)], RED))
A(G(3, [cut('c04_ten_lua', 3, y=.3, wd=260), w('VẪN CÓ MÃ NHỎ TĂNG KỊCH TRẦN', 3, size=100, y=.72, maxw=940, hl=['TĂNG', 'KỊCH', 'TRẦN'])], GREEN))
A(P(4, 'p01_phong_giao_dich', [w('TIỀN ĐANG CHẠY ĐI ĐÂU?', 4, size=130, y=.36, hl=['ĐI', 'ĐÂU?']), w('NGƯỜI NGOÀI ĐANG TRÁNH ĐIỀU GÌ?', 4, size=100, y=.6, dt=2.2, maxw=920, hl=['TRÁNH'])], REDC, .2))
A(G(5, [w('4 CHUYỆN HÔM NAY', 5, size=130, y=.5, hl=['4'])], 'gray'))
A(G(6, [w('PHIÊN ĐÁO HẠN', 6, size=100, y=.2, dt=0.2, hl=['ĐÁO', 'HẠN']), w('DÒNG VỐN NGOẠI', 6, size=100, y=.33, dt=1.2, hl=['VỐN', 'NGOẠI']),
        w('TIỀN TRONG NGÂN HÀNG', 6, size=100, y=.46, dt=2.4, maxw=980, hl=['NGÂN', 'HÀNG']), w('LÃI SUẤT NHẬT BẢN', 6, size=100, y=.59, dt=3.6, hl=['NHẬT', 'BẢN']),
        cut('c07_kinh_lup_bieu_do', 6, y=.81, wd=380, dt=0.6)], 'gray'))
# --- 01 PHIÊN ĐÁO HẠN
A(G(7, [big('01', 7, y=.3, size=260), w('PHIÊN ĐÁO HẠN PHÁI SINH', 7, size=130, y=.56, maxw=960, hl=['ĐÁO', 'HẠN'])], RED))
A(SAT(8, *HOSE, [w('PHIÊN 17/12 · VN-INDEX', 8, size=100, y=.26, maxw=980, hl=['17/12']), big('1.648,63', 8, y=.45, size=220, dt=0.8),
                 big('-8,97 ĐIỂM', 8, y=.61, size=150, c='white', dt=2.0)], REDC, .26, z0=12, z1=16))
A(G(9, [bars(9, [5, 22], ['green', 'red'], ['MÃ TĂNG', 'MÃ GIẢM'], ['5', '22'], h=620, bw=300, step=1.0, y=.74), big('RỔ VN30 · -0,78%', 9, y=.16, size=96, c='white')], RED))
A(G(10, [cut('c08_bieu_do_nen', 10, y=.34, wd=620, base=C6), w('3 MÃ LỚN LẤY ĐI', 10, size=100, y=.6, hl=['3', 'MÃ', 'LỚN']), big('≈ 4,7 ĐIỂM', 10, y=.75, size=200, c='red', dt=1.2)], RED))
A(SAT(11, *HNX, [w('SÀN HÀ NỘI · HNX-INDEX', 11, size=96, y=.3, maxw=980), big('+2,41%', 11, y=.5, size=280, dt=0.6)], [30, 140, 60], .22, z0=12, z1=16))
A(G(12, [cut('c04_ten_lua', 12, y=.3, wd=250), w('NHIỀU MÃ VỪA VÀ NHỎ ĐÓNG CỬA Ở GIÁ TRẦN', 12, size=92, y=.66, maxw=940, hl=['GIÁ', 'TRẦN']),
         w('DƯ MUA HÀNG TRIỆU CỔ PHIẾU', 12, size=88, y=.82, dt=2.6, maxw=980)], GREEN))
A(G(13, [w('ĐIỀU ĐÁNG CHÚ Ý', 13, size=130, y=.4, hl=['ĐÁNG', 'CHÚ', 'Ý']), w('KHÔNG NẰM Ở ĐIỂM SỐ', 13, size=110, y=.58, dt=1.2, strike=['ĐIỂM', 'SỐ'])], RED))
A(G(14, [w('KHỚP LỆNH HOSE SO VỚI TRUNG BÌNH 20 PHIÊN', 14, size=84, y=.26, maxw=960), big('≈ -16%', 14, y=.5, size=280, c='red', dt=1.6)], RED))
A(P(15, 'p10_nguoi_cho_lenh', [w('TIỀN KHÔNG VÀO THÊM', 15, size=120, y=.34, strike=['VÀO', 'THÊM']), w('TIỀN CHỈ ĐỔI CHỖ', 15, size=130, y=.56, dt=1.6, hl=['ĐỔI', 'CHỖ'])], REDC, .2))
A(G(16, [bars(16, [100, 100], ['red', 'green'], ['NHÓM LỚN', 'MÃ NHỎ'], ['RỜI ĐI', 'CHẠY VÀO'], h=560, bw=300, step=0.4, y=.72),
         big('TIỀN ĐỔI CHỖ', 16, y=.16, size=130, c='white')], GOLD))
A(G(17, [cut('c04_ten_lua', 17, y=.3, wd=250), w('THANH KHOẢN MỎNG', 17, size=110, y=.62, hl=['MỎNG']), w('VÀI LỆNH LỚN ĐỦ ĐẨY LÊN TRẦN', 17, size=96, y=.77, dt=1.6, maxw=960)], GOLD))
A(G(18, [cut('c07_mui_ten_do', 18, y=.36, wd=380, base=C4), w('VÀI LỆNH BÁN LỚN', 18, size=110, y=.62), w('QUAY ĐẦU NHANH NHƯ VẬY', 18, size=110, y=.77, dt=1.4, maxw=980, hl=['QUAY', 'ĐẦU'])], RED))
A(G(19, [w('GÓC NHÌN CỦA MÌNH', 19, size=110, y=.22, hl=['GÓC', 'NHÌN']), big('1.630 – 1.650', 19, y=.46, size=170, dt=1.6), w('VÙNG ĐANG BỊ THỬ THÁCH', 19, size=100, y=.62, dt=2.6, maxw=980)], BLUE))
A(G(20, [cut('c08_mui_ten_xanh', 20, y=.32, wd=380, base='cp/nd121226/'), w('GIỮ ĐƯỢC VÙNG NÀY', 20, size=104, y=.56), w('VÀ THANH KHOẢN TĂNG LẠI', 20, size=104, y=.68, dt=1.2, maxw=980),
         w('CÓ CƠ SỞ TÍCH LŨY', 20, size=110, y=.82, dt=2.6, hl=['TÍCH', 'LŨY'])], GREEN))
A(G(21, [big('1.630', 21, y=.3, size=280, c='red'), w('THỦNG KHI KHỐI NGOẠI VẪN BÁN', 21, size=96, y=.52, dt=1.0, maxw=940),
         w('TÌM MỨC CÂN BẰNG THẤP HƠN', 21, size=100, y=.68, dt=2.6, maxw=980, hl=['THẤP', 'HƠN'])], RED))
A(G(22, [big('1.680 – 1.700', 22, y=.4, size=170, c='green'), w('CỬA ẢI PHÍA TRÊN', 22, size=120, y=.6, dt=1.0, hl=['CỬA', 'ẢI'])], GREEN))
# --- 02 DÒNG VỐN NGOẠI
A(G(23, [big('02', 23, y=.3, size=260), w('DÒNG VỐN NGOẠI', 23, size=160, y=.55, hl=['VỐN', 'NGOẠI'])], RED))
A(P(24, 'p02_rut_von', [w('TỪ ĐẦU NĂM ĐẾN 11/12 · BÁN RÒNG', 24, size=84, y=.24, maxw=980), big('133.500 TỶ', 24, y=.42, size=190, dt=1.4)], REDC, .24))
A(G(25, [cut('c06_tui_tien', 25, y=.32, wd=520, base=C4), big('≈ 5,1 TỶ ĐÔ', 25, y=.6, size=180, c='red'), w('NĂM THỨ 4 LIÊN TIẾP RÚT VỐN', 25, size=92, y=.76, dt=2.0, maxw=980, hl=['NĂM', 'THỨ', '4'])], RED))
A(G(26, [w('RIÊNG THÁNG 11', 26, size=110, y=.32), big('-10.300 TỶ', 26, y=.52, size=200, c='red', dt=0.8)], RED))
A(G(27, [w('TUẦN NÀY VẪN BÁN', 27, size=110, y=.2, hl=['VẪN', 'BÁN']),
         bars(27, [589, 745], ['red', 'red'], ['PHIÊN 16/12', 'PHIÊN 17/12'], ['≈ 590 TỶ', '≈ 745 TỶ'], h=660, bw=300, step=1.2, y=.84)], RED))
A(G(28, [cut('c02_may_tinh_tien', 28, y=.42, wd=560, base=C7), w('MỘT PHÉP TÍNH NHỎ', 28, size=120, y=.74, hl=['PHÉP', 'TÍNH'])], GOLD))
A(G(29, [w('KHỚP LỆNH HOSE HÔM QUA', 29, size=100, y=.3, maxw=980), big('≈ 7.500 TỶ', 29, y=.5, size=210, dt=1.4)], GOLD))
A(G(30, [bars(30, [7500, 745], ['yellow', 'red'], ['KHỚP LỆNH', 'BÁN RÒNG'], ['7.500 TỶ', '745 TỶ'], h=760, bw=300, step=0.4, y=.84),
         big('≈ 1/10', 30, y=.15, size=150, c='white', dt=2.0)], RED))
A(P(31, 'p05_dien_thoai_ca_phe', [w('NHÀ ĐẦU TƯ TRONG NƯỚC PHẢI ĐỠ', 31, size=100, y=.32, maxw=920, hl=['ĐỠ']), w('TRONG LÚC CŨNG ĐANG DÈ DẶT', 31, size=96, y=.56, dt=2.0, maxw=920)], REDC, .18))
A(G(32, [w('QUỸ NGOẠI KHÔNG CHỈ BÁN', 32, size=104, y=.36, maxw=980), w('MÀ CÒN ĐANG TEO LẠI', 32, size=120, y=.56, dt=1.4, hl=['TEO', 'LẠI'])], RED))
A(P(33, 'p06_phong_hop_quy', [w('QUỸ VANECK VIETNAM ETF', 33, size=96, y=.26, maxw=980), w('KỲ CƠ CẤU THÁNG 9', 33, size=90, y=.38, dt=1.2), big('513 TRIỆU ĐÔ', 33, y=.56, size=160, dt=2.2)], BLUEC, .24))
A(G(34, [bars(34, [213, 113], ['yellow', 'red'], ['THÁNG 9', 'NGÀY 10/12'], ['513 TRIỆU ĐÔ', '413 TRIỆU ĐÔ'], h=700, bw=320, step=0.3, y=.84),
         big('MẤT ≈ 100 TRIỆU ĐÔ', 34, y=.15, size=100, c='white', dt=1.6)], RED))
A(G(35, [big('18/12', 35, y=.36, size=260), w('HÔM NAY · QUỸ CƠ CẤU DANH MỤC', 35, size=96, y=.56, dt=0.8, maxw=980, hl=['HÔM', 'NAY'])], BLUE))
A(G(36, [art(36, 'VanEck Vietnam ETF dự kiến mua 204,4 tỷ, bán 191 tỷ đồng', 'Ước tính của Chứng khoán An Bình (ABS) · tháng 12/2026',
             ['Kỳ cơ cấu quý IV/2026, danh mục mới hiệu lực từ 21/12.'])], BLUE))
A(G(37, [w('MUA RÒNG CHỈ', 37, size=110, y=.3), big('≈ 13 TỶ', 37, y=.48, size=240, dt=0.6), w('QUÁ NHỎ ĐỂ ĐỔI CHIỀU', 37, size=104, y=.66, dt=1.8, maxw=980, hl=['QUÁ', 'NHỎ'])], BLUE))
A(G(38, [w('GÓC NHÌN CỦA MÌNH', 38, size=110, y=.2, hl=['GÓC', 'NHÌN']), cut('c08_may_bay_giay', 38, y=.42, wd=600, dt=0.6),
         w('LÃI SUẤT MỸ CÒN CAO · ĐỒNG ĐÔ CÒN MẠNH', 38, size=88, y=.66, dt=2.4, maxw=940, hl=['MỸ', 'ĐÔ']), w('VỐN NGOẠI KHÓ QUAY LẠI', 38, size=100, y=.8, dt=3.6, maxw=980)], BLUE))
A(G(39, [cut('c09_den_giao_thong', 39, y=.3, wd=300), w('TÍN HIỆU ĐẦU TIÊN', 39, size=110, y=.54, hl=['ĐẦU', 'TIÊN']),
         w('BÁN RÒNG CHẬM LẠI RÕ RỆT', 39, size=92, y=.68, dt=1.2, maxw=980), w('NGÂN HÀNG HẾT BỊ XẢ', 39, size=96, y=.8, dt=2.8, maxw=980)], GOLD))
# --- 03 TIỀN TRONG NGÂN HÀNG
A(G(40, [big('03', 40, y=.3, size=260), w('TIỀN TRONG NGÂN HÀNG', 40, size=140, y=.56, maxw=960, hl=['NGÂN', 'HÀNG'])], BLUE))
A(SAT(41, *NHNN, [w('TUẦN 7–11/12 · THỊ TRƯỜNG MỞ', 41, size=90, y=.26, maxw=980), big('HÚT RÒNG', 41, y=.42, size=170, c='white', dt=1.4),
                  big('≈ 25.100 TỶ', 41, y=.58, size=190, dt=2.6)], BLUEC, .26, z0=12, z1=16))
A(G(42, [cut('c09_ket_sat', 42, y=.38, wd=520, base=C7), w('TUẦN THỨ HAI LIÊN TIẾP', 42, size=110, y=.72, maxw=980, hl=['THỨ', 'HAI'])], BLUE))
A(G(43, [w('LIÊN NGÂN HÀNG · ĐẾN 9/12', 43, size=96, y=.26, maxw=980), w('QUA ĐÊM', 43, size=110, y=.42, dt=1.6), big('4,52%', 43, y=.6, size=260, c='green', dt=2.2)], BLUE))
A(G(44, [bars(44, [452, 728, 800], ['green', 'yellow', 'red'], ['QUA ĐÊM', '1 THÁNG', '3 THÁNG'], ['4,52%', '7,28%', '8%'], h=720, bw=240, step=0.6, y=.84),
         big('KỲ HẠN CÀNG DÀI CÀNG ĐẮT', 44, y=.13, size=88, c='white', dt=2.0)], BLUE))
A(G(45, [w('TIỀN QUA ĐÊM', 45, size=110, y=.3), w('RẺ', 45, size=150, y=.43, dt=0.6, hl=['RẺ']), w('TIỀN DÀI HƠN', 45, size=110, y=.6, dt=1.4), big('ĐẮT', 45, y=.74, size=200, c='red', dt=2.0)], BLUE))
A(P(46, 'p03_quay_ngan_hang', [w('NGÂN HÀNG CẦN VỐN DÀI', 46, size=110, y=.34, maxw=980, hl=['VỐN', 'DÀI']), w('ĐỂ QUA MÙA CUỐI NĂM', 46, size=100, y=.54, dt=1.6, maxw=980)], BLUEC, .24))
A(G(47, [cut('c06_heo_dat', 47, y=.38, wd=560), w('LÃI TIẾT KIỆM', 47, size=110, y=.66), w('KHÓ GIẢM NHANH', 47, size=120, y=.79, dt=1.4, hl=['KHÓ', 'GIẢM'])], TEAL))
A(G(48, [cut('c05_can_can', 48, y=.38, wd=640), w('ĐỐI THỦ TRỰC TIẾP CỦA CỔ PHIẾU', 48, size=96, y=.72, maxw=940, hl=['ĐỐI', 'THỦ'])], TEAL))
A(G(49, [cut('c02_may_tinh_tien', 49, y=.42, wd=520, base=C7), w('PHÉP TÍNH ĐƠN GIẢN', 49, size=120, y=.74, hl=['PHÉP', 'TÍNH'])], TEAL))
A(P(50, 'p07_so_tiet_kiem', [w('100 TRIỆU · 12 THÁNG · GIẢ ĐỊNH 7%', 50, size=84, y=.24, maxw=980, hl=['GIẢ', 'ĐỊNH']), big('≈ 7 TRIỆU', 50, y=.44, size=200, dt=2.2),
                             w('GẦN NHƯ KHÔNG RỦI RO', 50, size=96, y=.6, dt=3.6, maxw=980)], TEALC, .22))
A(G(51, [w('CỔ PHIẾU PHẢI MANG LẠI', 51, size=100, y=.24, maxw=980), big('HƠN 7%', 51, y=.44, size=230, c='green', dt=0.8),
         w('CỔ TỨC VÀ TĂNG GIÁ', 51, size=100, y=.62, dt=1.8, maxw=980), w('MỚI ĐÁNG ĐỂ CHỊU RỦI RO', 51, size=96, y=.76, dt=3.2, maxw=980, hl=['RỦI', 'RO'])], GREEN))
A(P(52, 'p07_doi_ngoai_te', [w('TỶ GIÁ TRUNG TÂM', 52, size=110, y=.3), big('≈ 25.700', 52, y=.48, size=220, dt=1.0), w('ĐỒNG / ĐÔ LA · VẪN VÙNG CAO', 52, size=90, y=.63, dt=2.2, maxw=980)], BLUEC, .24, base=C4))
A(G(53, [w('GÓC NHÌN CỦA MÌNH', 53, size=110, y=.2, hl=['GÓC', 'NHÌN']), cut('c10_dong_ho_cat', 53, y=.45, wd=240, base=C7, dt=0.5),
         w('LÃI KỲ HẠN DÀI CHƯA HẠ', 53, size=100, y=.66, dt=1.6, maxw=980), w('DÒNG TIỀN KHÓ BÙNG NỔ', 53, size=104, y=.79, dt=3.2, maxw=980, hl=['KHÓ'])], BLUE))
A(G(54, [w('NẾU LÃI 1 THÁNG LÙI RÕ', 54, size=100, y=.3, maxw=980), big('DƯỚI 6%', 54, y=.48, size=230, c='green', dt=1.2), w('ÁP LỰC NHẸ ĐI ĐÁNG KỂ', 54, size=100, y=.66, dt=2.4, maxw=980, hl=['NHẸ'])], GREEN))
# --- 04 NHẬT BẢN
A(G(55, [big('04', 55, y=.3, size=260), w('LÃI SUẤT NHẬT BẢN', 55, size=150, y=.55, hl=['NHẬT', 'BẢN'])], BLUE))
A(SAT(56, *BOJ, [w('NGÂN HÀNG TRUNG ƯƠNG NHẬT BẢN', 56, size=86, y=.24, maxw=980), w('HỌP 17–18/12', 56, size=110, y=.38, dt=1.6, hl=['17–18/12']),
                 w('CÔNG BỐ HÔM NAY', 56, size=110, y=.52, dt=3.0, hl=['HÔM', 'NAY'])], BLUEC, .26, z0=11, z1=16))
A(P(57, 'p04_tokyo_dem', [w('DỰ KIẾN · KYODO, NIKKEI', 57, size=86, y=.24, maxw=980), big('1,25%', 57, y=.42, size=170, c='white', dt=1.6), big('LÊN 1,5%', 57, y=.58, size=200, dt=2.4)], BLUEC, .24))
A(G(58, [big('CAO NHẤT ≈ 31 NĂM', 58, y=.36, size=100), w('LẦN TĂNG THỨ BA TRONG NĂM', 58, size=100, y=.56, dt=1.8, maxw=980, hl=['THỨ', 'BA'])], BLUE))
A(G(59, [w('MỸ VỪA NÂNG LÃI SUẤT', 59, size=104, y=.32, maxw=980), big('4 – 4,25%', 59, y=.52, size=220, dt=1.2)], BLUE))
A(G(60, [cut('c03_chong_dong_xu', 60, y=.38, wd=560), w('ĐỒNG YÊN RẺ', 60, size=120, y=.66, hl=['YÊN', 'RẺ']), w('NGUỒN VỐN VAY GIÁ RẺ CỦA THẾ GIỚI', 60, size=88, y=.8, dt=1.8, maxw=940)], GOLD))
A(G(61, [cut('c08_may_bay_giay', 61, y=.34, wd=560), w('VAY YÊN LÃI THẤP', 61, size=104, y=.58), w('MUA TÀI SẢN LỢI SUẤT CAO HƠN', 61, size=96, y=.72, dt=2.0, maxw=940, hl=['CAO', 'HƠN'])], BLUE))
A(G(62, [cut('c10_nam_cham', 62, y=.38, wd=600), w('YÊN ĐẮT LÊN', 62, size=120, y=.66, hl=['ĐẮT']), w('TIỀN PHẢI THU VỀ TRẢ NỢ', 62, size=100, y=.79, dt=1.6, maxw=980)], RED))
A(P(63, 'p09_sai_gon_dem', [w('THỊ TRƯỜNG MỚI NỔI', 63, size=110, y=.34), w('THƯỜNG BỊ RÚT TRƯỚC', 63, size=120, y=.54, dt=1.6, hl=['RÚT', 'TRƯỚC'])], REDC, .2))
A(G(64, [w('GÓC NHÌN CỦA MÌNH', 64, size=110, y=.2, hl=['GÓC', 'NHÌN']), w('TĂNG ĐÚNG DỰ KIẾN · LỜI LẼ NHẸ NHÀNG', 64, size=92, y=.42, dt=1.4, maxw=940),
         big('ĐÃ VÀO GIÁ', 64, y=.62, size=170, c='green', dt=3.6)], GREEN))
A(G(65, [w('BÁO HIỆU TĂNG NHANH HƠN NĂM 2027', 65, size=96, y=.32, maxw=920, hl=['NHANH', 'HƠN']), big('RUNG LẮC KÉO DÀI', 65, y=.56, size=100, c='white', dt=2.4)], RED))
# --- KẾT
A(P(66, 'p08_vo_chong_tinh', [w('NHÀ ĐẦU TƯ NHỎ NÊN NHÌN THẾ NÀO?', 66, size=110, hl=['THẾ', 'NÀO?'])], TEALC, .24))
A(G(67, [big('1', 67, y=.2, size=220), w('NHÌN THANH KHOẢN VÀ VỐN NGOẠI', 67, size=100, y=.42, maxw=920, dt=0.3, hl=['THANH', 'KHOẢN']),
         w('ĐỪNG CHỈ NHÌN ĐIỂM SỐ', 67, size=96, y=.56, dt=1.8, maxw=980), cut('c07_kinh_lup_bieu_do', 67, y=.78, wd=420, dt=0.6)], TEAL))
A(G(68, [big('2', 68, y=.2, size=220), w('MÃ NHỎ TĂNG TRẦN LÚC THIẾU TIỀN', 68, size=96, y=.42, maxw=920, dt=0.3), w('ĐỪNG MUA ĐUỔI', 68, size=120, y=.56, dt=2.4, hl=['ĐỪNG', 'MUA', 'ĐUỔI']),
         cut('c04_ten_lua', 68, y=.84, wd=150, dt=0.8)], GOLD))
A(G(69, [big('3', 69, y=.2, size=220), w('LÃI TIẾT KIỆM LÀ THƯỚC ĐO', 69, size=100, y=.4, maxw=920, dt=0.3, hl=['THƯỚC', 'ĐO']),
         w('GIỮ TIỀN MẶT · KHÔNG VAY ĐỂ CƯỢC', 69, size=88, y=.54, dt=2.4, maxw=980, hl=['KHÔNG', 'VAY']), cut('c06_heo_dat', 69, y=.79, wd=400, dt=0.8)], TEAL))
A(SAT(70, *HOSE, [w('ĐÁNG SỢ NHẤT', 70, size=110, y=.32), w('LÀ KHÔNG BIẾT MÌNH ĐANG CHỊU RỦI RO GÌ', 70, size=100, y=.52, dt=1.4, maxw=920, hl=['RỦI', 'RO'])], TEALC, .28, z0=12, z1=16))
A(G(71, [w('TIỀN MẶT · TIẾT KIỆM · HAY CỔ PHIẾU?', 71, size=100, y=.4, maxw=920, hl=['TIỀN', 'MẶT', 'TIẾT', 'KIỆM', 'CỔ', 'PHIẾU?']), w('BÌNH LUẬN NHÉ', 72, size=110, y=.72, hl=['BÌNH', 'LUẬN'])], TEAL))
A(G(73, [w('CHIA SẺ GÓC NHÌN – KHÔNG PHẢI KHUYẾN NGHỊ ĐẦU TƯ', 73, size=92, maxw=900)], 'gray'))

thumb = dict(lines=[dict(t='KHỐI NGOẠI', c='white', size=116),
                    dict(t='RÚT 5 TỶ ĐÔ', c='red', size=104),
                    dict(t='VN-INDEX 1.648?', c='yellow', size=80)],
             img=C + 'p01_phong_giao_dich.jpg', chip='Nhận định 18/12')
spec = dict(d, scenes=S, music_db=-30, tint='red', thumb=thumb)
print(json.dumps(spec, ensure_ascii=False))
