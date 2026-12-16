#!/usr/bin/env python3
"""Spec collage: Nhận định thị trường 16/12/2026 – "GIÁ CĂN HỘ GIẢM 39%: CÓ THẬT KHÔNG".
Mở kiểu C (vệ tinh lao vào khu căn hộ ven sông Thạnh Mỹ Tây + phủ tím + big -39%). Chạy: python3 nd161226_nhan_dinh.py tts.json > ../spec/nd161226.json"""
import json, sys

d = json.load(open(sys.argv[1], encoding='utf-8'))
C = 'cp/nd161226/'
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
BLUEC = [40, 90, 200]
TEALC = [20, 150, 140]
GOLDC = [200, 150, 30]
PURC = [130, 60, 190]
C4 = 'cp/nd141226/'
LOI = (10.7945, 106.7215)       # khu căn hộ ven sông, phường Thạnh Mỹ Tây (Bình Thạnh cũ), TP.HCM
DONG = (10.8020, 106.7480)      # khu Đông, An Phú – Thảo Điền
HANOI = (21.0065, 105.7960)     # khu chung cư Trung Hòa – Nhân Chính, Hà Nội
QH = (21.0376, 105.8375)        # Nhà Quốc hội, Ba Đình, Hà Nội
HOSE = (10.7713, 106.7040)      # Sở GDCK TP.HCM, Q1
BOJ = (35.6866, 139.7716)       # Ngân hàng Trung ương Nhật Bản, Tokyo
S = []
A = S.append
# --- MỞ (C): vệ tinh lao thẳng vào khu căn hộ ven sông
A(SAT(0, *LOI, [big('-39%', None, y=.34, size=330, c='red', dt=-0.3),
                w('GIÁ CĂN HỘ KHU LÕI TP.HCM', 0, size=104, y=.54, dt=0.5, hl=['CĂN', 'HỘ']),
                w('CHỈ SAU MỘT QUÝ', 0, size=100, y=.7, dt=2.4)], PURC, .26, z0=11, z1=16))
A(G(1, [cut('c01_thap_can_ho', 1, y=.42, wd=520), w('NHÀ ĐẤT SẬP GIÁ?', 1, size=130, y=.8, dt=0.4, hl=['SẬP', 'GIÁ?'])], RED))
A(G(2, [w('HƠN 900 DỰ ÁN ĐƯỢC KHẢO SÁT', 2, size=100, y=.28, maxw=920), big('≈ -3%', 2, y=.52, size=300, dt=1.8),
        w('MỨC GIẢM PHỔ BIẾN', 2, size=100, y=.7, dt=2.6)], PUR))
A(P(3, 'p01_can_ho_ven_song', [w('GIÁ NHÀ THẬT SỰ RẺ ĐI BAO NHIÊU?', 3, size=120, y=.5, hl=['THẬT', 'SỰ'])], PURC, .25))
A(G(4, [w('CĂN HỘ PHÍA NAM', 4, size=104, y=.24, dt=1.0, hl=['CĂN', 'HỘ']), w('CHUNG CƯ HÀ NỘI', 4, size=104, y=.38, dt=2.2, hl=['HÀ', 'NỘI']),
        w('LUẬT MỚI VỀ ĐẤT', 4, size=104, y=.52, dt=3.4, hl=['LUẬT']), w('CHỨNG KHOÁN', 4, size=104, y=.66, dt=4.6, hl=['CHỨNG', 'KHOÁN']),
        cut('c03_kinh_lup_nha', 4, y=.84, wd=330)], 'gray'))
# --- 01 CĂN HỘ TP.HCM
A(G(5, [big('01', 5, y=.3, size=260), w('CĂN HỘ TP.HCM', 5, size=170, hl=['CĂN', 'HỘ'])], PUR))
A(G(6, [art(6, 'Giá chào bán căn hộ khu lõi TP.HCM: khoảng 102 triệu đồng/m2', 'Cushman & Wakefield · quý III/2026',
            ['Giảm 39% so với quý trước, giảm 26% so với cùng kỳ.']),
        big('102 TRIỆU/M2', 6, y=.8, size=150, dt=3.6)], PUR))
A(G(7, [big('-39%', 7, y=.3, size=250, c='red'), w('SO VỚI QUÝ TRƯỚC', 7, size=92, y=.42, dt=0.6),
        big('-26%', 7, y=.6, size=250, c='red', dt=2.2), w('SO VỚI NĂM NGOÁI', 7, size=92, y=.72, dt=2.8)], RED))
A(G(8, [w('KHÔNG NẰM Ở CON SỐ 39', 8, size=130, strike=['39'])], PUR))
A(P(9, 'p07_can_ho_mau', [w('KHU TRUNG TÂM', 9, size=110, y=.3), w('KHÔNG CÓ CĂN HỘ MỚI MỞ BÁN', 9, size=110, y=.5, dt=1.6, hl=['KHÔNG', 'CÓ'])], PURC, .25))
A(G(10, [cut('c02_the_gia', 10, y=.36, wd=500), w('HÀNG ĐẮT VẮNG MẶT', 10, size=110, y=.66, hl=['VẮNG', 'MẶT']),
         w('BÌNH QUÂN TỰ TỤT', 10, size=110, y=.78, dt=1.8)], PUR))
A(G(11, [bars(11, [100, 115, 180], ['gray', 'gray', 'yellow'], ['BẠN A', 'BẠN B', 'CAO NHẤT'], ['', '', ''], h=620, bw=220, step=0.4, y=.72),
         w('BẠN CAO NHẤT NGHỈ HỌC', 11, size=84, y=.18, dt=0.2, maxw=960, hl=['NGHỈ', 'HỌC'])], PUR))
A(G(11, [bars(11, [100, 115], ['gray', 'gray'], ['BẠN A', 'BẠN B'], ['', ''], h=400, bw=220, step=0, y=.72),
         w('TRUNG BÌNH GIẢM · KHÔNG AI LÙN ĐI', 11, size=96, y=.24, dt=0.2, maxw=920, hl=['KHÔNG', 'AI'])], PUR, dt=2.5))
A(P(12, 'p03_xem_nha', [w('NHÌN CÙNG MỘT DỰ ÁN', 12, size=120, y=.34, hl=['CÙNG', 'MỘT']), w('QUA THỜI GIAN', 12, size=120, y=.54, dt=1.8)], PURC, .22))
A(G(13, [art(13, '65,8% dự án giảm giá rao bán', 'Batdongsan.com.vn · tháng 3–11/2026', ['Khảo sát 907 dự án tại TP.HCM và Bình Dương (cũ)']),
         big('597 / 907 DỰ ÁN', 13, y=.78, size=140, dt=3.2)], PUR))
A(G(14, [bars(14, [658, 322], ['red', 'green'], ['GIẢM GIÁ', 'TĂNG GIÁ'], ['≈66%', '≈32%'], h=700, bw=280, step=2.4, y=.8),
         big('TRUNG VỊ ≈ -3%', 14, y=.16, size=130, c='white')], PUR))
A(SAT(15, *DONG, [w('RIÊNG KHU ĐÔNG', 15, size=120, y=.28, hl=['KHU', 'ĐÔNG']), big('-15 ĐẾN -20%', 15, y=.48, size=150, c='yellow', dt=1.4)], PURC, .24))
A(G(16, [w('GIÁ RAO KHÁC GIÁ CHỐT', 16, size=140, hl=['CHỐT'])], PUR))
A(P(17, 'p05_bat_tay_mua_nha', [w('CĂN HỘ 88 M2', 17, size=110, y=.26), big('CHỐT 9 TỶ', 17, y=.42, size=200, dt=1.8),
                                w('THẤP HƠN GIÁ RAO THÁNG 7', 17, size=88, y=.58, dt=3.4), big('-2,6 TỶ', 17, y=.72, size=190, c='red', dt=4.0)], PURC, .22))
A(G(18, [bars(18, [116, 90], ['gray', 'yellow'], ['GIÁ RAO', 'GIÁ CHỐT'], ['11,6 TỶ', '9 TỶ'], h=700, bw=280, step=0.3, y=.8),
         big('≈ -22%', 18, y=.17, size=200, c='red', dt=0.5)], PUR))
A(G(19, [w('GÓC NHÌN CỦA MÌNH', 19, size=110, y=.22, hl=['GÓC', 'NHÌN']), cut('c01_thap_can_ho', 19, y=.52, wd=330, dt=0.4),
         w('GIÁ NIÊM YẾT SẼ LÌ', 19, size=110, y=.84, dt=0.6, hl=['LÌ'])], PUR))
A(P(19, 'p10_gia_dinh', [w('GIẢM THẬT NẰM Ở', 19, size=110, y=.32), w('NGƯỜI BÁN GÁNH LÃI VAY', 19, size=120, y=.52, dt=0.8, hl=['LÃI', 'VAY'])], 'red', .2, dt=2.9))
A(G(20, [cut('c04_chum_chia_khoa', 20, y=.34, wd=500), w('LÃI VAY CÒN CAO', 20, size=110, y=.62),
         w('NGƯỜI CÓ TIỀN MẶT GIỮ QUYỀN MẶC CẢ', 20, size=96, y=.77, dt=3.0, maxw=920, hl=['MẶC', 'CẢ'])], PUR))
# --- 02 HÀ NỘI
A(G(21, [big('02', 21, y=.3, size=260), w('CHUNG CƯ HÀ NỘI', 21, size=160, hl=['HÀ', 'NỘI'])], TEAL))
A(SAT(22, *HANOI, [w('GIÁ RAO CHUNG CƯ · QUÝ 4', 22, size=96, y=.27, hl=['QUÝ', '4']), big('-13%', 22, y=.47, size=300, c='red', dt=2.6),
                   w('DỰ KIẾN SO VỚI ĐẦU NĂM', 22, size=86, y=.65, maxw=980, dt=3.0)], TEALC, .24))
A(G(23, [bars(23, [18, 13, 6], ['red', 'yellow', 'gray'], ['ĐẤT NỀN', 'CHUNG CƯ', 'NHÀ RIÊNG'], ['-18%', '-13%', '-6%'], h=740, bw=230, step=0.6, y=.82),
         big('MỨC GIẢM TỪ ĐẦU NĂM', 23, y=.14, size=88, c='white')], TEAL))
A(P(24, 'p04_ha_noi_chung_cu', [big('83%', 24, y=.36, size=320, c='red'), w('DỰ ÁN DỰ KIẾN HẠ GIÁ RAO', 24, size=104, y=.58, dt=1.6)], TEALC, .24))
A(P(25, 'p09_cho_thue', [w('GIÁ THUÊ', 25, size=150, y=.36, hl=['THUÊ']), w('ỔN ĐỊNH HƠN', 25, size=140, y=.54, dt=1.0)], TEALC, .2))
A(G(26, [w('CHI TIẾT ĐÁNG SUY NGHĨ', 26, size=130, hl=['ĐÁNG'])], TEAL))
A(G(27, [cut('c04_chum_chia_khoa', 27, y=.34, wd=460), w('GIÁ THUÊ', 27, size=140, y=.62, hl=['THUÊ']), w('GIÁ TRỊ ĐỂ Ở', 27, size=120, y=.76, dt=0.9)], TEAL))
A(G(27, [cut('c02_the_gia', 27, y=.34, wd=460), w('GIÁ BÁN', 27, size=140, y=.62, hl=['BÁN']), w('CÓ THÊM KỲ VỌNG', 27, size=120, y=.76, dt=0.9, hl=['KỲ', 'VỌNG'])], PUR, dt=2.4))
A(G(28, [w('GIÁ BÁN GIẢM · GIÁ THUÊ ĐỨNG YÊN', 28, size=100, y=.32, maxw=900), w('KỲ VỌNG ĐANG XẸP', 28, size=130, y=.6, dt=2.6, hl=['XẸP'])], TEAL))
A(G(29, [cut('c07_may_tinh', 29, y=.42, wd=480, base=C5), w('PHÉP TÍNH GIẢ ĐỊNH', 29, size=120, y=.76, hl=['GIẢ', 'ĐỊNH'])], TEAL))
A(G(30, [big('CĂN HỘ 5 TỶ', 30, y=.28, size=150, c='white'), w('CHO THUÊ 2,5% MỘT NĂM', 30, size=96, y=.43, dt=1.4),
         big('125 TRIỆU', 30, y=.6, size=210, c='green', dt=3.4), w('TIỀN THUÊ MỖI NĂM', 30, size=92, y=.73, dt=3.9)], TEAL))
A(G(31, [bars(31, [125, 650], ['green', 'red'], ['THUÊ 1 NĂM', 'MẤT GIÁ 13%'], ['125', '650'], h=760, bw=290, step=1.6, y=.82),
         big('HƠN 5 NĂM TIỀN THUÊ', 31, y=.13, size=92, c='red', dt=3.6), big('TRIỆU ĐỒNG', 31, y=.21, size=64, c='white')], RED))
A(P(32, 'p03_quay_ngan_hang', [w('5 TỶ GỬI LÃI 7%', 32, size=120, y=.32, hl=['7%']), big('≈ 350 TRIỆU', 32, y=.52, size=180, c='green', dt=2.6),
                               w('MỖI NĂM', 32, size=110, y=.66, dt=3.2)], TEALC, .24, base=C5))
A(G(33, [w('GÓC NHÌN CỦA MÌNH', 33, size=110, y=.22, hl=['GÓC', 'NHÌN']), cut('c09_can_can', 33, y=.48, wd=540, base=C5, dt=0.8),
         w('RẺ KHI TIỀN THUÊ SO ĐƯỢC LÃI TIẾT KIỆM', 33, size=92, y=.76, dt=1.0, maxw=940, hl=['RẺ', 'KHI'])], TEAL))
A(G(33, [w('KHÔNG PHẢI KHI THẤP HƠN ĐỈNH', 33, size=130, strike=['ĐỈNH'])], TEAL, dt=3.7))
A(G(34, [big('64%', 34, y=.3, size=300), w('NGƯỜI ĐƯỢC KHẢO SÁT CHỌN LÃI VAY ƯU ĐÃI', 34, size=88, y=.52, dt=1.6, maxw=920),
         big('TỪ 8% TRỞ XUỐNG', 34, y=.7, size=130, c='green', dt=3.8)], TEAL))
A(P(35, 'p02_phong_trong', [w('LÃI CHƯA VỀ GẦN 8%', 35, size=110, y=.32, hl=['8%']), w('GIAO DỊCH KHÓ BẬT MẠNH', 35, size=110, y=.52, dt=1.8, hl=['KHÓ'])], TEALC, .24))
# --- 03 LUẬT MỚI
A(G(36, [big('03', 36, y=.3, size=260), w('LUẬT MỚI VỀ ĐẤT', 36, size=160, hl=['LUẬT', 'MỚI'])], GOLD))
A(SAT(37, *QH, [w('TỪ 1/7/2027 · ĐẤT BỎ HOANG', 37, size=96, y=.28, hl=['1/7/2027']), big('THUẾ 0,2%', 37, y=.48, size=210, c='red', dt=2.4),
                w('MỖI NĂM', 37, size=110, y=.62, dt=3.6)], GOLDC, .22))
A(G(38, [bars(38, [3, 20], ['gray', 'red'], ['ĐẤT Ở', 'BỎ HOANG'], ['0,03%', '0,2%'], h=720, bw=290, step=0.7, y=.8),
         big('GẤP GẦN 7 LẦN', 38, y=.15, size=140, c='white', dt=1.0)], GOLD))
A(G(39, [cut('c05_bua_luat', 39, y=.4, wd=580), w('THỬ TÍNH RA TIỀN', 39, size=130, y=.74, dt=0.8, hl=['TÍNH'])], GOLD))
A(G(40, [cut('c06_lo_dat_co', 40, y=.3, wd=560), w('GIÁ TÍNH THUẾ 3 TỶ', 40, size=100, y=.54, maxw=960), big('≈ 6 TRIỆU', 40, y=.7, size=210, dt=2.4),
         w('THUẾ MỖI NĂM', 40, size=92, y=.82, dt=2.8)], GOLD))
A(G(41, [bars(41, [6, 210], ['yellow', 'green'], ['THUẾ', 'LÃI 7%'], ['6', '210'], h=780, bw=290, step=1.8, y=.82),
         big('TRIỆU MỖI NĂM', 41, y=.14, size=110, c='white')], GOLD))
A(P(42, 'p06_dat_bo_hoang', [w('CHI PHÍ LỚN NHẤT', 42, size=110, y=.28), w('CHƯA PHẢI THUẾ', 42, size=110, y=.42, dt=1.6, strike=['THUẾ']),
                             w('LÀ TIỀN LÃI BỎ LỠ', 42, size=120, y=.6, dt=3.2, hl=['LÃI', 'BỎ', 'LỠ'])], GOLDC, .2))
A(G(43, [cut('c07_phong_bi_coc', 43, y=.36, wd=560), w('CẤM THU TIỀN GIỮ CHỖ', 43, size=100, y=.62, dt=0.8, maxw=960, hl=['CẤM']),
         w('KHI CHƯA ĐỦ ĐIỀU KIỆN BÁN', 43, size=90, y=.78, dt=2.6, maxw=980)], RED))
A(G(44, [art(44, 'Đặt cọc tối đa 5%, lần thanh toán đầu không quá 30% hợp đồng', 'Luật Kinh doanh bất động sản (sửa đổi)',
             ['Quốc hội thông qua 21/11/2026, hiệu lực từ 1/7/2027']), big('5% · 30%', 44, y=.8, size=210, dt=2.8)], GOLD))
A(G(45, [w('GÓC NHÌN CỦA MÌNH', 45, size=110, y=.26, hl=['GÓC', 'NHÌN']), big('THUẾ 0,2%', 45, y=.46, size=190, dt=0.8),
         w('CHƯA ĐỦ ÉP BÁN', 45, size=120, y=.64, dt=1.7, hl=['CHƯA', 'ĐỦ'])], GOLD))
A(P(45, 'p06_dat_bo_hoang', [w('NHƯNG CHO THẤY HƯỚNG ĐI CỦA CHÍNH SÁCH', 45, size=110, y=.5, maxw=920, hl=['HƯỚNG', 'ĐI'])], GOLDC, .24, dt=3.1))
A(G(46, [cut('c06_lo_dat_co', 46, y=.34, wd=600), w('ĐẤT KHÔNG TẠO DÒNG TIỀN', 46, size=100, y=.62, dt=1.4, hl=['DÒNG', 'TIỀN']),
         w('CHỊU ÁP LỰC TRƯỚC', 46, size=100, y=.8, maxw=960, dt=2.6)], RED))
A(B(47, [vcard('p05_bat_tay_mua_nha', 47, y=.44), w('GIỮ CHỖ? HỎI KỸ PHÁP LÝ TRƯỚC', 47, size=84, y=.88, maxw=960, dt=1.2, hl=['PHÁP', 'LÝ'])]))
# --- 04 CHỨNG KHOÁN
A(G(48, [big('04', 48, y=.3, size=260), w('CHỨNG KHOÁN', 48, size=170, hl=['CHỨNG', 'KHOÁN'])], BLUE))
A(SAT(49, *HOSE, [w('PHIÊN 15/12 · VN-INDEX', 49, size=100, y=.28, hl=['15/12']), big('1.659,18', 49, y=.47, size=230, dt=1.0),
                  big('-2,84 ĐIỂM', 49, y=.63, size=140, c='white', dt=2.0)], BLUEC, .24, z1=16))
A(G(50, [big('16.300 TỶ', 50, y=.38, size=210), w('GIÁ TRỊ GIAO DỊCH HOSE', 50, size=92, y=.52, dt=1.0), big('+28%', 50, y=.68, size=230, c='green', dt=3.4)], GREEN))
A(G(51, [cut('c08_mui_ten_xanh', 51, y=.3, wd=340, base=C2), big('+100 TỶ', 51, y=.54, size=220, c='green', dt=0.8),
         w('KHỐI NGOẠI MUA RÒNG TRỞ LẠI', 51, size=92, y=.7, dt=1.4, maxw=940)], GREEN))
A(G(52, [cut('c09_tang_bang', 52, y=.42, wd=640), w('BÌNH QUÂN DỄ ĐÁNH LỪA', 52, size=110, y=.78, dt=0.8, hl=['ĐÁNH', 'LỪA'])], BLUE))
A(P(53, 'p05_bang_dien', [w('VN-INDEX · ĐẾN 20/11', 53, size=104, y=.32), big('-5,36%', 53, y=.5, size=250, dt=2.0), w('TỪ ĐẦU NĂM', 53, size=104, y=.64, dt=3.0)], BLUEC, .24, base=C2))
A(G(54, [bars(54, [536, 1416], ['yellow', 'red'], ['VN-INDEX', '388 MÃ CHIA ĐỀU'], ['-5,36%', '-14,16%'], h=740, bw=330, step=2.0, y=.82),
         big('MỨC GIẢM TỪ ĐẦU NĂM', 54, y=.14, size=88, c='white')], RED))
A(P(55, 'p08_nha_dau_tu_lo', [big('149 MÃ', 55, y=.4, size=250, c='red'), w('MẤT ÍT NHẤT 20%', 55, size=120, y=.6, dt=1.0, hl=['20%'])], 'red', .18))
A(G(56, [cut('c08_bieu_do_nen', 56, y=.38, wd=640), w('VÀI MÃ RẤT LỚN ĐỠ CHỈ SỐ', 56, size=104, y=.74, dt=0.8, hl=['ĐỠ'])], BLUE))
A(G(57, [cut('c10_ca_phe_vi', 57, y=.36, wd=560), w('LỖ NẶNG HƠN CHỈ SỐ?', 57, size=100, y=.6, maxw=960, hl=['LỖ']), w('BẠN KHÔNG HỀ CÁ BIỆT', 57, size=100, y=.78, maxw=960, dt=2.2)], BLUE))
A(G(58, [w('GÓC NHÌN CỦA MÌNH', 58, size=110, y=.24, hl=['GÓC', 'NHÌN']), w('TÍN HIỆU TỐT', 58, size=150, y=.42, dt=1.5, hl=['TỐT']),
         w('MỘT PHIÊN CHƯA ĐỦ THÀNH XU HƯỚNG', 58, size=104, y=.64, dt=2.9, maxw=920, hl=['CHƯA', 'ĐỦ'])], BLUE))
A(G(59, [big('1.680 – 1.700', 59, y=.36, size=160, c='green'), w('VƯỢT KÈM THANH KHOẢN', 59, size=104, y=.52, dt=2.0),
         w('NHỊP HỒI MỚI ĐÁNG TIN', 59, size=104, y=.68, dt=3.6, hl=['ĐÁNG', 'TIN'])], GREEN))
A(G(60, [big('1.630', 60, y=.34, size=280, c='red'), w('THỦNG · TÌM VÙNG CÂN BẰNG THẤP HƠN', 60, size=100, y=.6, dt=1.2, maxw=900, hl=['THẤP', 'HƠN'])], RED))
A(SAT(61, *BOJ, [w('NGÂN HÀNG TRUNG ƯƠNG NHẬT', 61, size=96, y=.28, maxw=960), big('HỌP 17 – 18/12', 61, y=.46, size=150, dt=1.8),
                 w('VỐN NGOẠI CÓ THỂ ĐỔI CHIỀU', 61, size=92, y=.62, dt=2.5, hl=['ĐỔI', 'CHIỀU'])], BLUEC, .26, z1=16))
# --- KẾT
A(P(62, 'p10_gia_dinh', [w('NHÀ ĐẦU TƯ NHỎ NÊN NHÌN THẾ NÀO?', 62, size=110, hl=['THẾ', 'NÀO?'])], TEALC, .24))
A(G(63, [big('1', 63, y=.2, size=220), w('BÌNH QUÂN ĐƯỢC TÍNH TỪ NHỮNG GÌ?', 63, size=100, y=.42, maxw=920, dt=1.0, hl=['TỪ', 'NHỮNG', 'GÌ?']),
         cut('c03_kinh_lup_nha', 63, y=.74, wd=480, dt=1.8)], TEAL))
A(G(64, [big('2', 64, y=.2, size=220), w('SO TIỀN THUÊ VỚI LÃI TIẾT KIỆM', 64, size=100, y=.42, maxw=920, dt=0.8, hl=['TIỀN', 'THUÊ']),
         w('GIÁ CHỐT HƠN GIÁ RAO', 64, size=100, y=.62, dt=3.2, hl=['CHỐT']), cut('c04_chum_chia_khoa', 64, y=.82, wd=330, dt=3.4)], TEAL))
A(G(65, [big('3', 65, y=.2, size=220), w('CHI PHÍ LỚN NHẤT LÀ THỜI GIAN', 65, size=104, y=.44, dt=1.6, maxw=900, hl=['THỜI', 'GIAN']),
         cut('c08_dong_ho_treo', 65, y=.75, wd=420, base=C4, dt=0.6)], TEAL))
A(SAT(66, *LOI, [w('ĐÃ GIẢM CHƯA CHẮC ĐÃ RẺ', 66, size=110, y=.36, hl=['RẺ']), w('CHƯA GIẢM CHƯA CHẮC LÀ ĐẮT', 66, size=100, y=.6, dt=2.2, hl=['ĐẮT'])],
      TEALC, .24, z0=12, z1=16))
A(G(67, [w('GIÁ NHÀ NƠI BẠN Ở GIẢM THẬT HAY GIẢM TRÊN GIẤY?', 67, size=104, y=.4, maxw=920, hl=['THẬT', 'GIẤY?']),
         w('BÌNH LUẬN NHÉ', 68, size=110, y=.74, hl=['BÌNH', 'LUẬN'])], PUR))
A(G(69, [w('CHIA SẺ GÓC NHÌN – KHÔNG PHẢI KHUYẾN NGHỊ ĐẦU TƯ', 69, size=92, maxw=900)], 'gray'))

thumb = dict(lines=[dict(t='GIÁ CĂN HỘ', c='white', size=110),
                    dict(t='GIẢM 39%?', c='red', size=116),
                    dict(t='HAY CHỈ 3%?', c='yellow', size=100)],
             img=C + 'p01_can_ho_ven_song.jpg', chip='Nhận định 16/12')
spec = dict(d, scenes=S, music_db=-30, tint='purple', thumb=thumb)
print(json.dumps(spec, ensure_ascii=False))
