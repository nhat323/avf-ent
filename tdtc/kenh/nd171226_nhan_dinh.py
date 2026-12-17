#!/usr/bin/env python3
"""Spec collage: Nhận định 17/12/2026 – thuế hộ kinh doanh 2027. Mở kiểu A (ảnh tiệm tạp hóa punch + phủ xanh ngọc)."""
import json, sys

d = json.load(open(sys.argv[1], encoding='utf-8'))
C = 'cp/nd171226/'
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
C4 = 'cp/nd141226/'
C6 = 'cp/nd161226/'
QH = (21.0376, 105.8375)        # Nhà Quốc hội, Ba Đình, Hà Nội
BTX = (10.7725, 106.6980)       # chợ Bến Thành, TP.HCM
NHNN = (21.0262, 105.8556)      # Ngân hàng Nhà nước, 49 Lý Thái Tổ, Hà Nội
HOSE = (10.7713, 106.7040)      # Sở GDCK TP.HCM, Q1
S = []
A = S.append
# --- MỞ (A): ảnh tiệm tạp hóa lao vào + phủ xanh ngọc
A(P(0, 'p01_tap_hoa', [w('CÙNG BÁN 5 TỶ MỘT NĂM', None, size=92, y=.2, dt=-0.3, maxw=980, hl=['5', 'TỶ']),
                       big('59,5 TRIỆU', None, y=.38, size=200, dt=-0.3),
                       w('HAY', 0, size=90, y=.52, dt=3.0), big('14 TRIỆU', 0, y=.65, size=220, c='white', dt=3.3),
                       w('TIỀN THUẾ?', 0, size=110, y=.79, dt=3.7, hl=['THUẾ?'])], TEALC, .24, punch=True))
S[0]['dim'] = .5
A(G(1, [cut('c01_tiem_tap_hoa', 1, y=.42, wd=760), w('CẢ HAI ĐỀU ĐÚNG LUẬT', 1, size=100, y=.74, maxw=980, hl=['ĐÚNG', 'LUẬT'])], TEAL))
A(G(2, [cut('c05_bien_hai_huong', 2, y=.4, wd=640), w('MỘT LỰA CHỌN · TỪ 1/1/2027', 2, size=100, y=.76, maxw=920, hl=['1/1/2027'])], TEAL))
A(P(3, 'p12_chu_quan_ca_phe', [w('NGƯỜI LÀM ĂN NHỎ NÊN CHỌN CÁCH NÀO?', 3, size=120, y=.5, hl=['CHỌN', 'CÁCH', 'NÀO?'])], TEALC, .24))
A(G(4, [w('THUẾ HỘ KINH DOANH', 4, size=100, y=.2, dt=1.2, maxw=980, hl=['THUẾ']), w('SỨC MUA CUỐI NĂM', 4, size=100, y=.33, dt=2.2, maxw=980, hl=['SỨC', 'MUA']),
        w('LÃI VAY', 4, size=100, y=.46, dt=3.2, hl=['LÃI']), w('CHỨNG KHOÁN', 4, size=100, y=.59, dt=3.8, hl=['CHỨNG', 'KHOÁN']),
        cut('c02_may_tinh_tien', 4, y=.8, wd=460)], 'gray'))
# --- 01 THUẾ
A(G(5, [big('01', 5, y=.3, size=260), w('THUẾ HỘ KINH DOANH', 5, size=150, y=.55, hl=['THUẾ'])], TEAL))
A(SAT(6, *QH, [w('QUỐC HỘI THÔNG QUA 20/11/2026', 6, size=90, y=.25, maxw=980, hl=['20/11/2026']), w('NGƯỠNG ĐƯỢC CHỌN CÁCH TÍNH THUẾ', 6, size=86, y=.4, dt=1.4, maxw=940),
               big('3 TỶ', 6, x=.5, y=.56, size=150, c='white', dt=2.6), big('LÊN 10 TỶ', 6, y=.69, size=210, dt=3.2)], TEALC, .24))
A(G(7, [big('≤ 1 TỶ', 7, y=.38, size=240, c='green'), w('KHÔNG PHẢI NỘP', 7, size=130, y=.6, dt=0.9, hl=['KHÔNG'])], GREEN))
A(G(8, [cut('c05_bien_hai_huong', 8, y=.3, wd=460), big('1 – 10 TỶ', 8, y=.58, size=200, dt=0.3), w('CHỌN MỘT TRONG HAI CÁCH', 8, size=96, y=.74, dt=1.1, maxw=980, hl=['HAI', 'CÁCH'])], TEAL))
A(G(9, [w('CÁCH 1 · TRÊN DOANH THU', 9, size=96, y=.2, maxw=980, hl=['DOANH', 'THU']), cut('c02_may_tinh_tien', 9, y=.42, wd=520, dt=0.4),
        big('0,5%', 9, y=.66, size=260, dt=2.0), w('PHẦN VƯỢT 1 TỶ · BÁN HÀNG HÓA', 9, size=80, y=.79, dt=2.6, maxw=980)], TEAL))
A(G(10, [w('CÁCH 2 · TRÊN LÃI', 10, size=110, y=.2, hl=['LÃI']), w('DOANH THU TRỪ CHI PHÍ HỢP LỆ', 10, size=96, y=.4, dt=1.4, maxw=900),
         big('15% – 17%', 10, y=.62, size=200, dt=3.2), w('TÙY QUY MÔ', 10, size=90, y=.75, dt=3.8)], BLUE))
A(P(11, 'p02_tinh_so_dem', [w('VÍ DỤ GIẢ ĐỊNH', 11, size=96, y=.22, hl=['GIẢ', 'ĐỊNH']), big('BÁN 5 TỶ', 11, y=.42, size=190, c='white', dt=1.2),
                            big('LÃI 500 TRIỆU', 11, y=.6, size=150, dt=2.3)], TEALC, .22))
A(G(12, [w('TÍNH TRÊN LÃI', 12, size=120, y=.2, hl=['LÃI']), w('17% CỦA 500 = 85 TRIỆU', 12, size=94, y=.36, dt=1.2, maxw=980),
         w('GIẢM 30%', 12, size=100, y=.48, dt=3.0, hl=['30%']), big('59,5 TRIỆU', 12, y=.66, size=210, c='red', dt=4.0)], RED))
A(G(13, [w('TÍNH TRÊN DOANH THU', 13, size=104, y=.2, maxw=980, hl=['DOANH', 'THU']), w('0,5% CỦA 4 TỶ = 20 TRIỆU', 13, size=94, y=.36, dt=1.2, maxw=980),
         w('GIẢM 30%', 13, size=100, y=.48, dt=2.8, hl=['30%']), big('14 TRIỆU', 13, y=.66, size=230, c='green', dt=3.5)], GREEN))
A(G(14, [bars(14, [595, 140], ['red', 'green'], ['TRÊN LÃI', 'TRÊN DOANH THU'], ['59,5 TRIỆU', '14 TRIỆU'], h=760, bw=330, step=0.4, y=.82),
         big('CHÊNH 45,5 TRIỆU', 14, y=.15, size=110, c='white', dt=0.2)], TEAL))
A(G(15, [w('CHƯA PHẢI ĐIỀU ĐÁNG CHÚ Ý NHẤT', 15, size=120, maxw=920, hl=['ĐÁNG', 'CHÚ', 'Ý'])], TEAL))
A(P(16, 'p05_shop_vang', [w('CÁI BẪY', 16, size=130, y=.32, dt=0.7, hl=['BẪY']), big('LỖ VẪN PHẢI NỘP', 16, y=.52, size=130, c='white', dt=1.4)], 'red', .24))
A(G(17, [w('ĐIỂM HÒA CỦA TIỆM 5 TỶ', 17, size=94, y=.22, maxw=980, hl=['ĐIỂM', 'HÒA']), big('≈ 118 TRIỆU', 17, y=.42, size=190, dt=2.0),
         w('TIỀN LÃI MỘT NĂM', 17, size=90, y=.54, dt=2.6), big('≈ 2,4%', 17, y=.7, size=220, c='white', dt=3.4), w('DOANH THU', 17, size=90, y=.82, dt=3.9)], TEAL))
A(G(18, [cut('c03_cuon_hoa_don', 18, y=.36, wd=700), w('LÃI MỎNG HƠN? TÍNH TRÊN LÃI NHẸ HƠN', 18, size=88, y=.62, maxw=920, hl=['MỎNG', 'HƠN?']),
         w('CẦN ĐỦ HÓA ĐƠN CHỨNG TỪ', 18, size=88, y=.8, dt=2.3, maxw=980, hl=['HÓA', 'ĐƠN'])], BLUE))
A(G(19, [w('THUẾ GIÁ TRỊ GIA TĂNG', 19, size=110, y=.38, maxw=980), w('TÍNH RIÊNG', 19, size=150, y=.56, dt=1.2, hl=['RIÊNG'])], GOLD))
A(G(20, [w('GÓC NHÌN CỦA MÌNH', 20, size=110, y=.2, hl=['GÓC', 'NHÌN']), cut('c04_so_sach', 20, y=.48, wd=760, dt=0.6),
         w('CUỐN SỔ GHI ĐÚNG LÃI THẬT', 20, size=96, y=.78, dt=2.0, maxw=940, hl=['LÃI', 'THẬT'])], TEAL))
A(P(21, 'p02_tinh_so_dem', [w('KHÔNG BIẾT MÌNH LÃI BAO NHIÊU', 21, size=104, y=.36, maxw=920), w('THÌ KHÔNG THỂ CHỌN ĐÚNG', 21, size=104, y=.6, dt=1.1, maxw=920, hl=['CHỌN', 'ĐÚNG'])], TEALC, .24))
A(G(22, [cut('c02_lich_trong', 22, y=.36, wd=520, base=C4), big('31/1/2027', 22, y=.63, size=210, c='red', dt=0.5),
         w('HẠN THÔNG BÁO DOANH THU 2026', 23, size=84, y=.76, maxw=980), w('KỂ CẢ HỘ DƯỚI 1 TỶ', 23, size=90, y=.86, dt=2.4, hl=['DƯỚI', '1', 'TỶ'])], GOLD))
A(G(24, [art(24, 'Chuyển tiếp cách tính thuế cho hộ trên 3 tỷ: mới là dự thảo', 'Bộ Tài chính · lấy ý kiến từ đầu tháng 12/2026',
             ['Đề xuất cho chọn lại nếu doanh thu 2027 không quá 10 tỷ.']),
         w('CHỜ VĂN BẢN CHÍNH THỨC', 24, size=96, y=.8, dt=2.4, maxw=980, hl=['CHỜ'])], GOLD))
A(G(25, [big('2 NĂM', 25, y=.36, size=280, dt=0.3), w('GIỮ ỔN ĐỊNH CÁCH TÍNH', 25, size=100, y=.54, dt=1.3, maxw=980), w('CHỌN VỘI DỄ MẮC KẸT', 25, size=100, y=.7, dt=2.8, maxw=980, hl=['MẮC', 'KẸT'])], RED))
# --- 02 SỨC MUA
A(G(26, [big('02', 26, y=.3, size=260), w('SỨC MUA CUỐI NĂM', 26, size=160, y=.55, hl=['SỨC', 'MUA'])], GOLD))
A(SAT(27, *BTX, [w('THÁNG 11 · MUA SẮM, DỊCH VỤ', 27, size=90, y=.25, maxw=980), big('718.000 TỶ', 27, y=.43, size=200, dt=1.2),
                 big('+16,7%', 27, y=.61, size=210, c='white', dt=3.4), w('SO VỚI CÙNG KỲ', 27, size=90, y=.73, dt=4.2)], GOLDC, .22, z1=16))
A(P(28, 'p03_quan_an_dong', [w('ĂN UỐNG, LƯU TRÚ', 28, size=110, y=.34), big('+21,2%', 28, y=.52, size=250, dt=0.9)], GOLDC, .18))
A(P(29, 'p10_pho_mua_sam', [w('AI BÁN HÀNG CŨNG KHÁ LÊN?', 29, size=130, y=.5, hl=['KHÁ', 'LÊN?'])], GOLDC, .2))
A(G(30, [bars(30, [139, 84], ['yellow', 'green'], ['THEO GIÁ HIỆN HÀNH', 'BỎ PHẦN TĂNG GIÁ'], ['+13,9%', '+8,4%'], h=740, bw=390, step=2.8, y=.82),
         big('BÁN LẺ 11 THÁNG', 30, y=.15, size=110, c='white')], GOLD))
A(G(31, [cut('c06_gio_hang', 31, y=.34, wd=600), w('DOANH THU TĂNG CHƯA TỚI 5%?', 31, size=92, y=.6, maxw=980, hl=['5%?']),
         w('CÓ THỂ BẠN BÁN ÍT HÀNG HƠN', 31, size=100, y=.77, dt=2.3, maxw=940, hl=['ÍT', 'HÀNG', 'HƠN'])], RED))
A(P(32, 'p04_cho_truyen_thong', [w('CON SỐ ÍT NGƯỜI ĐỂ Ý', 32, size=130, y=.5, hl=['ÍT', 'NGƯỜI'])], GOLDC, .22))
A(G(33, [w('HỘ KINH DOANH ĐÃ ĐĂNG KÝ THUẾ', 33, size=90, y=.2, maxw=940), cut('c01_tiem_tap_hoa', 33, y=.42, wd=480, dt=0.3), big('3,53 TRIỆU', 33, y=.62, size=190, dt=1.3),
         big('+24,4%', 33, y=.77, size=170, c='red', dt=3.8), w('SO VỚI CUỐI 2025', 33, size=80, y=.87, dt=4.4)], GOLD))
A(P(34, 'p07_mat_bang_trong', [w('CÓ CẢ HỘ CŨ MỚI ĐĂNG KÝ', 34, size=94, y=.34, maxw=980), w('ÁP LỰC CẠNH TRANH LÀ CÓ THẬT', 34, size=110, y=.56, dt=1.5, maxw=920, hl=['CẠNH', 'TRANH'])], 'red', .18))
A(G(35, [bars(35, [139, 244], ['green', 'red'], ['CHIẾC BÁNH', 'NGƯỜI CHIA'], ['+14%', '+24%'], h=760, bw=300, step=1.6, y=.82),
         big('AI CHIA PHẦN?', 35, y=.15, size=130, c='white')], RED))
A(B(36, [vcard('p05_shop_vang', 36, y=.42), w('THÊM TIỆM, KHÔNG THÊM KHÁCH', 36, size=88, y=.87, maxw=980, hl=['KHÔNG'])]))
A(G(37, [w('GÓC NHÌN CỦA MÌNH', 37, size=110, y=.2, hl=['GÓC', 'NHÌN']), cut('c08_hop_hang_online', 37, y=.45, wd=620, dt=0.8), w('HÀNG SẼ CHẠY', 37, size=100, y=.68, dt=2.2, hl=['CHẠY']),
         w('LÃI MỖI MÓN KHÓ DÀY', 37, size=100, y=.8, dt=3.0, maxw=980, hl=['KHÓ', 'DÀY'])], GOLD))
A(P(38, 'p09_kho_hang', [w('ÔM HÀNG VÌ THẤY THỊ TRƯỜNG TĂNG', 38, size=100, y=.34, maxw=920), w('LÀ ĐÁNH CƯỢC', 38, size=140, y=.6, dt=1.8, hl=['ĐÁNH', 'CƯỢC'])], GOLDC, .2))
# --- 03 LÃI VAY
A(G(39, [big('03', 39, y=.3, size=260), w('LÃI VAY', 39, size=200, y=.55, hl=['LÃI', 'VAY'])], BLUE))
A(SAT(40, *NHNN, [w('LÃI VAY MỚI BÌNH QUÂN · ĐẦU T11', 40, size=84, y=.25, maxw=980), big('8,54%', 40, y=.45, size=280, dt=1.8),
                  w('GIẢM NỬA ĐIỂM SO VỚI GIỮA T10', 40, size=84, y=.63, dt=3.2, maxw=980, hl=['GIẢM'])], BLUEC, .24, z1=16))
A(G(41, [cut('c09_ket_sat', 41, y=.36, wd=560), w('LÃI TIỀN GỬI MỚI', 41, size=100, y=.62), big('6,06%', 41, y=.76, size=220, dt=0.9)], BLUE))
A(G(42, [w('SO VỚI CUỐI NĂM 2025', 42, size=104, y=.38, maxw=980), big('VẪN CAO HƠN', 42, y=.55, size=170, c='red', dt=1.0)], BLUE))
A(G(43, [bars(43, [83, 46], ['red', 'yellow'], ['TIỀN GỬI', 'CHO VAY'], ['+0,83 ĐIỂM', '+0,46 ĐIỂM'], h=740, bw=320, step=2.0, y=.82, dt=0.7),
         big('SO VỚI CUỐI 2025', 43, y=.15, size=110, c='white')], BLUE))
A(G(44, [big('BIÊN LÃI BỊ BÓP', 44, y=.36, size=140, c='red'), w('ÍT CHỖ GIẢM THÊM LÃI VAY', 44, size=110, y=.58, dt=1.5, maxw=920, hl=['ÍT', 'CHỖ'])], BLUE))
A(G(45, [cut('c10_dong_ho_cat', 45, y=.38, wd=430), w('ĐỢI LÃI RẺ HẲN?', 45, size=120, y=.7, maxw=980, hl=['RẺ', 'HẲN?']), w('CÓ THỂ KHÁ LÂU', 45, size=110, y=.82, dt=2.6)], BLUE))
A(P(46, 'p08_vay_von', [w('VAY 500 TRIỆU · 3 THÁNG', 46, size=94, y=.28, maxw=980), big('LÃI ≈ 10,7 TRIỆU', 46, y=.5, size=125, dt=2.0)], BLUEC, .24))
A(G(47, [cut('c08_hop_hang_online', 47, y=.3, wd=520), w('LÃI RÒNG 10% THÌ PHẢI BÁN THÊM', 47, size=88, y=.54, maxw=940), big('107 TRIỆU', 47, y=.7, size=220, c='red', dt=1.8),
         w('CHỈ ĐỂ TRẢ LÃI', 47, size=96, y=.83, dt=2.8)], RED))
A(G(48, [w('GÓC NHÌN CỦA MÌNH', 48, size=110, y=.22, hl=['GÓC', 'NHÌN']), big('HÀNG QUAY TRONG 3 THÁNG', 48, y=.46, size=88, c='white', dt=0.9), w('KHOẢN VAY CÒN CÓ LÝ', 48, size=104, y=.64, dt=2.0, maxw=980, hl=['CÓ', 'LÝ'])], GREEN))
A(P(49, 'p09_kho_hang', [w('QUA TẾT KHO VẪN ĐẦY', 49, size=108, y=.36, maxw=980, hl=['ĐẦY']), w('LÃI VAY ĂN VÀO VỐN', 49, size=110, y=.56, dt=1.2, maxw=980, hl=['VỐN'])], 'red', .2))
A(G(50, [cut('c08_dong_ho_treo', 50, y=.38, wd=480, base=C4), w('HÀNG TRONG KHO CŨNG TRẢ LÃI MỖI NGÀY', 50, size=96, y=.74, maxw=920, hl=['MỖI', 'NGÀY'])], BLUE))
# --- 04 CHỨNG KHOÁN
A(G(51, [big('04', 51, y=.3, size=260), w('CHỨNG KHOÁN', 51, size=170, y=.55, hl=['CHỨNG', 'KHOÁN'])], RED))
A(SAT(52, *HOSE, [w('PHIÊN 16/12 · VN-INDEX', 52, size=100, y=.28, maxw=980, hl=['16/12']), big('1.657,60', 52, y=.47, size=230, dt=0.5),
                  big('-1,58 ĐIỂM', 52, y=.63, size=140, c='white', dt=1.2)], BLUEC, .24, z1=16))
A(G(53, [big('12.314 TỶ', 53, y=.38, size=210), w('GIÁ TRỊ GIAO DỊCH HOSE', 53, size=92, y=.52, dt=1.0, maxw=980), big('-24,5%', 53, y=.68, size=220, c='red', dt=2.8)], RED))
A(G(54, [cut('c07_mui_ten_do', 54, y=.32, wd=320, base=C4), big('-589 TỶ', 54, y=.57, size=230, c='red', dt=0.3), w('KHỐI NGOẠI BÁN RÒNG HOSE', 54, size=90, y=.72, dt=0.5, maxw=980)], RED))
A(G(55, [bars(55, [8, 19], ['green', 'red'], ['MÃ TĂNG', 'MÃ GIẢM'], ['8', '19'], h=600, bw=280, step=0.8, y=.72), big('30 MÃ LỚN', 55, y=.17, size=130, c='white'),
         w('CẢ SÀN: TĂNG NHIỀU HƠN GIẢM', 55, size=80, y=.86, dt=2.3, maxw=980, hl=['TĂNG'])], BLUE))
A(G(56, [w('DÈ DẶT NHÓM LỚN', 56, size=110, y=.38, maxw=980, strike=['LỚN']), w('TÌM SANG NHÓM VỪA VÀ NHỎ', 56, size=110, y=.6, dt=1.6, maxw=920, hl=['VỪA', 'NHỎ'])], BLUE))
A(P(57, 'p11_san_chung_khoan', [w('CHỈ SỐ ĐI NGANG', 57, size=120, y=.3, maxw=980), w('DANH MỤC CỦA BẠN THÌ CHƯA CHẮC', 57, size=100, y=.7, dt=1.3, maxw=900, hl=['CHƯA', 'CHẮC'])], BLUEC, .16))
A(G(58, [big('17/12', 58, y=.26, size=210), w('ĐÁO HẠN PHÁI SINH', 58, size=100, y=.39, maxw=980, dt=0.4), big('18/12', 58, y=.6, size=210, dt=1.5), w('ETF CƠ CẤU DANH MỤC', 58, size=100, y=.73, maxw=980, dt=1.9)], BLUE))
A(G(59, [cut('c08_bieu_do_nen', 59, y=.36, wd=640, base=C6), w('GIẬT MẠNH CHƯA PHẢI DOANH NGHIỆP YẾU', 59, size=96, y=.72, maxw=920, dt=0.6, hl=['GIẬT', 'MẠNH'])], BLUE))
A(G(60, [w('GÓC NHÌN CỦA MÌNH', 60, size=100, y=.2, hl=['GÓC', 'NHÌN']), big('1.680 – 1.700', 60, y=.4, size=160, c='green', dt=1.2), w('VƯỢT KÈM THANH KHOẢN TĂNG', 60, size=92, y=.56, dt=2.4, maxw=980),
         w('HỒI MỚI ĐÁNG TIN', 60, size=104, y=.7, dt=3.6, maxw=980, hl=['ĐÁNG', 'TIN'])], GREEN))
A(G(61, [big('1.630', 61, y=.34, size=280, c='red'), w('THỦNG · TÌM VÙNG CÂN BẰNG THẤP HƠN', 61, size=100, y=.6, dt=1.0, maxw=900, hl=['THẤP', 'HƠN'])], RED))
# --- KẾT
A(P(62, 'p12_chu_quan_ca_phe', [w('NHÀ ĐẦU TƯ NHỎ NÊN NHÌN THẾ NÀO?', 62, size=110, hl=['THẾ', 'NÀO?'])], TEALC, .24))
A(G(63, [big('1', 63, y=.2, size=220), w('BIẾT LÃI THẬT TRƯỚC KHI CHỌN THUẾ', 63, size=100, y=.42, maxw=920, dt=0.3, hl=['LÃI', 'THẬT']), cut('c04_so_sach', 63, y=.73, wd=620, dt=0.6)], TEAL))
A(G(64, [big('2', 64, y=.2, size=220), w('DOANH THU TĂNG TRỪ ĐI PHẦN TĂNG GIÁ', 64, size=100, y=.42, maxw=920, dt=0.3, hl=['TRỪ', 'ĐI']), cut('c06_gio_hang', 64, y=.74, wd=560, dt=0.8)], GOLD))
A(G(65, [big('3', 65, y=.2, size=220), w('VAY THEO VÒNG QUAY CỦA HÀNG', 65, size=100, y=.42, maxw=920, dt=0.3, hl=['VÒNG', 'QUAY']), cut('c10_dong_ho_cat', 65, y=.75, wd=300, dt=0.6)], BLUE))
A(SAT(66, *BTX, [w('DOANH THU ĐỂ NGƯỜI NGOÀI NHÌN', 66, size=100, y=.34, maxw=920), w('LÃI THẬT NUÔI SỐNG BẠN', 66, size=110, y=.6, dt=1.3, maxw=920, hl=['LÃI', 'THẬT'])], TEALC, .26, z0=12, z1=16))
A(G(67, [w('LÃI THẬT NĂM NAY ĐƯỢC BAO NHIÊU % DOANH THU?', 67, size=104, y=.4, maxw=920, hl=['LÃI', 'THẬT']), w('BÌNH LUẬN NHÉ', 68, size=110, y=.74, hl=['BÌNH', 'LUẬN'])], TEAL))
A(G(69, [w('CHIA SẺ GÓC NHÌN – KHÔNG PHẢI KHUYẾN NGHỊ ĐẦU TƯ', 69, size=92, maxw=900)], 'gray'))

thumb = dict(lines=[dict(t='BÁN 5 TỶ', c='white', size=120),
                    dict(t='THUẾ 59,5', c='red', size=112),
                    dict(t='HAY 14 TRIỆU?', c='yellow', size=92)],
             img=C + 'p01_tap_hoa.jpg', chip='Nhận định 17/12')
spec = dict(d, scenes=S, music_db=-30, tint='teal', thumb=thumb)
print(json.dumps(spec, ensure_ascii=False))
