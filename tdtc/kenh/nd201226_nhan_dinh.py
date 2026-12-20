#!/usr/bin/env python3
"""Spec collage: Nhận định 20/12/2026 (Chủ nhật) – chính sách 1/1/2027 chạm túi tiền: lương tối thiểu vùng, BHXH tự nguyện, thuế TTĐB; tuần tới Long Thành + chứng khoán. Mở kiểu A (ảnh công nhân tan ca + phủ xanh ngọc)."""
import json, sys

d = json.load(open(sys.argv[1], encoding='utf-8'))
C = 'cp/nd201226/'
C9 = 'cp/nd191226/'
C8 = 'cp/nd181226/'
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
BLUEC = [40, 90, 200]
TEALC = [20, 150, 140]
REDC = [200, 40, 40]
GOLDC = [200, 150, 30]
PURC = [120, 50, 170]
C4 = 'cp/nd141226/'
C6 = 'cp/nd161226/'
HOSE = (10.7713, 106.7040)      # Sở GDCK TP.HCM, Q1
VPCP = (21.0378, 105.8340)      # Văn phòng Chính phủ, 1 Hoàng Hoa Thám, Hà Nội
BHXH = (21.0262, 105.8468)      # BHXH Việt Nam, 7 Tràng Thi, Hà Nội
QH = (21.0373, 105.8368)        # Nhà Quốc hội, Ba Đình
LT = (10.7745, 107.0465)        # Nhà ga sân bay Long Thành, Đồng Nai
BT = (10.7725, 106.6980)        # Chợ Bến Thành, TP.HCM
S = []
A = S.append
# --- MỞ (A): ảnh công nhân tan ca + punch + phủ xanh ngọc + big +390.000Đ
A(dict(at=0, bg='photo', src=C + 'p01_cong_nhan_tan_ca.jpg', dim=.2, punch=True, overlay=TEALC, overlay_a=.24,
       el=[w('TỪ 1/1/2027 · LƯƠNG TỐI THIỂU', None, size=96, y=.2, dt=-0.3, maxw=980),
           big('+390.000Đ', None, y=.4, size=200, dt=-0.3),
           w('MỖI THÁNG · VÙNG 1', 0, size=104, y=.56, dt=1.4, hl=['VÙNG', '1'])]))
A(G(1, [cut('c02_lon_bia', 1, x=.3, y=.36, wd=420), cut('c03_chai_nuoc_ngot', 1, x=.72, y=.36, wd=400, dt=0.6),
        w('BIA · RƯỢU · THUỐC LÁ TĂNG THUẾ', 1, size=92, y=.62, dt=1.0, maxw=980, hl=['TĂNG', 'THUẾ']),
        w('NƯỚC NGỌT LẦN ĐẦU BỊ ĐÁNH THUẾ', 1, size=92, y=.75, dt=3.2, maxw=980, hl=['LẦN', 'ĐẦU'])], GOLD))
A(G(2, [cut('c06_o_bao_ve', 2, y=.34, wd=520), w('BẢO HIỂM XÃ HỘI TỰ NGUYỆN', 2, size=96, y=.6, maxw=980), big('GẦN +47%', 2, y=.75, size=180, dt=1.6)], TEAL))
A(P(3, 'p02_nhan_luong', [w('TIỀN THẬT VỀ TAY', 3, size=120, y=.32, hl=['VỀ', 'TAY']), w('TĂNG HAY GIẢM?', 3, size=140, y=.5, dt=1.2, hl=['TĂNG', 'GIẢM?'])], TEALC, .22))
A(SAT(4, *LT, [w('SÂN BAY LONG THÀNH', 4, size=110, y=.24, hl=['LONG', 'THÀNH']), big('0H · 24/12', 4, y=.42, size=200, dt=1.4),
               w('KHAI THÁC THƯƠNG MẠI', 4, size=100, y=.58, dt=2.6)], BLUEC, .24, z0=10, z1=15))
A(G(5, [w('CHỦ NHẬT · 4 THAY ĐỔI CHẠM TÚI TIỀN', 5, size=96, y=.2, maxw=980, hl=['4', 'THAY', 'ĐỔI']),
        w('01 LƯƠNG TỐI THIỂU', 5, size=96, y=.36, dt=1.6, maxw=980, hl=['01']), w('02 BHXH TỰ NGUYỆN', 5, size=96, y=.47, dt=2.4, maxw=980, hl=['02']),
        w('03 THUẾ TIÊU THỤ ĐẶC BIỆT', 5, size=96, y=.58, dt=3.2, maxw=980, hl=['03']), w('04 TUẦN TỚI', 5, size=96, y=.69, dt=4.0, maxw=980, hl=['04']),
        cut('c02_kinh_lup_giay', 5, y=.86, wd=300, base=C9, dt=0.6)], 'gray'))
# --- 01 LƯƠNG TỐI THIỂU VÙNG
A(G(6, [big('01', 6, y=.3, size=260), w('LƯƠNG TỐI THIỂU VÙNG', 6, size=130, y=.56, maxw=960, hl=['TỐI', 'THIỂU'])], TEAL))
A(SAT(7, *VPCP, [w('NGHỊ ĐỊNH 399/2026 · VÙNG 1', 7, size=92, y=.24, maxw=980), big('5,31 TRIỆU', 7, y=.4, size=150, c='white', dt=1.6),
                 big('5,7 TRIỆU', 7, y=.56, size=200, dt=2.8)], TEALC, .26, z0=12, z1=16))
A(G(8, [bars(8, [473, 508], ['gray', 'yellow'], ['2026', '2027'], ['4,73 TR', '5,08 TR'], h=720, bw=300, step=1.0, y=.84),
        big('VÙNG 2', 8, y=.14, size=150, c='white')], TEAL))
A(G(9, [w('VÙNG 3 LÊN', 9, size=104, y=.22), big('4,45 TRIỆU', 9, y=.36, size=170, dt=0.8),
        w('VÙNG 4 THẤP NHẤT', 9, size=104, y=.56, dt=2.2), big('4,04 TRIỆU', 9, y=.7, size=170, c='white', dt=3.0)], TEAL))
A(G(10, [cut('c01_phong_bi_luong', 10, y=.36, wd=560), w('BÌNH QUÂN TĂNG', 10, size=110, y=.62), big('≈ 7,8%', 10, y=.77, size=200, dt=1.0)], TEAL))
A(G(11, [w('LẠM PHÁT BÌNH QUÂN 11 THÁNG', 11, size=96, y=.3, maxw=980), big('≈ 4,44%', 11, y=.5, size=240, c='white', dt=1.4)], GOLD))
A(G(12, [bars(12, [78, 44], ['green', 'red'], ['LƯƠNG SÀN', 'GIÁ CẢ'], ['7,8%', '4,44%'], h=700, bw=300, step=1.0, y=.84),
         big('THÊM ≈ 3,4 ĐIỂM', 12, y=.14, size=100, c='white', dt=1.6)], TEAL))
A(G(13, [w('ĐIỀU ĐÁNG CHÚ Ý', 13, size=130, y=.4, hl=['ĐÁNG', 'CHÚ', 'Ý']), w('KHÔNG NẰM Ở 390.000 ĐỒNG', 13, size=104, y=.58, dt=1.0, maxw=980, strike=['390.000'])], GOLD))
A(SAT(14, *BHXH, [w('LƯƠNG TỐI THIỂU VÙNG', 14, size=104, y=.28), w('CŨNG LÀ SÀN ĐÓNG BẢO HIỂM', 14, size=100, y=.42, dt=1.4, maxw=980, hl=['SÀN'])], TEALC, .26, z0=12, z1=16))
A(G(15, [cut('c06_o_bao_ve', 15, y=.32, wd=440), big('10,5%', 15, y=.56, size=240, dt=0.6), w('XÃ HỘI · Y TẾ · THẤT NGHIỆP', 15, size=92, y=.72, dt=1.8, maxw=980)], TEAL))
A(G(16, [cut('c02_may_tinh_tien', 16, y=.24, wd=360, base=C7), w('GIẢ ĐỊNH · LƯƠNG ĐÚNG SÀN VÙNG 1', 16, size=88, y=.44, maxw=980, hl=['GIẢ', 'ĐỊNH']),
         big('557.000Đ', 16, y=.58, size=150, c='white', dt=2.6), big('598.000Đ', 16, y=.72, size=170, dt=4.0)], GOLD))
A(G(17, [bars(17, [390, 41, 349], ['yellow', 'red', 'green'], ['TĂNG', 'BẢO HIỂM', 'VỀ TAY'], ['390K', '41K', '349K'], h=700, bw=230, step=1.0, y=.84),
         big('VỀ TAY ≈ 349.000Đ', 17, y=.14, size=96, c='white', dt=2.6)], TEAL))
A(P(18, 'p03_xuong_may', [w('DOANH NGHIỆP CŨNG ĐÓNG THÊM', 18, size=100, y=.3, maxw=980), w('CHI PHÍ NHÂN CÔNG NHÍCH LÊN', 18, size=104, y=.46, dt=2.0, maxw=980, hl=['NHÍCH', 'LÊN'])], TEALC, .22))
A(G(19, [w('GÓC NHÌN CỦA MÌNH', 19, size=110, y=.22, hl=['GÓC', 'NHÌN']), w('TIN TỐT CHO LAO ĐỘNG PHỔ THÔNG', 19, size=96, y=.42, dt=1.2, maxw=980, hl=['TIN', 'TỐT']),
         w('KHÔNG PHẢI AI CŨNG ĐƯỢC TĂNG', 19, size=100, y=.58, dt=3.0, maxw=980, hl=['KHÔNG'])], TEAL))
A(G(20, [cut('c07_vi_tien', 20, y=.36, wd=520), w('LƯƠNG ĐÃ CAO HƠN SÀN', 20, size=110, y=.62), w('PHIẾU LƯƠNG GẦN NHƯ KHÔNG ĐỔI', 20, size=96, y=.76, dt=1.6, maxw=980)], GOLD))
A(G(21, [cut('c08_may_khau', 21, y=.36, wd=560), w('MAY MẶC · DA GIÀY', 21, size=110, y=.62, hl=['MAY', 'DA']),
         w('BIÊN LỢI NHUẬN MỎNG THÊM', 21, size=100, y=.76, dt=2.0, maxw=980, hl=['MỎNG'])], RED))
# --- 02 BHXH TỰ NGUYỆN
A(G(22, [big('02', 22, y=.3, size=260), w('BẢO HIỂM XÃ HỘI TỰ NGUYỆN', 22, size=120, y=.56, maxw=960, hl=['TỰ', 'NGUYỆN'])], TEAL))
A(P(23, 'p04_ban_hang_rong', [w('LÀM TỰ DO · BUÔN BÁN NHỎ', 23, size=100, y=.28, maxw=980), w('KHÔNG CÓ HỢP ĐỒNG LAO ĐỘNG', 23, size=96, y=.42, dt=1.6, maxw=980)], TEALC, .22))
A(G(24, [w('CHUẨN NGHÈO NÔNG THÔN', 24, size=104, y=.22), big('1,5 TRIỆU', 24, y=.4, size=150, c='white', dt=1.6), big('2,2 TRIỆU', 24, y=.56, size=200, dt=2.8)], TEAL))
A(P(25, 'p11_nong_dan', [w('THU NHẬP THẤP NHẤT ĐỂ ĐÓNG', 25, size=100, y=.3, maxw=980), w('BẰNG ĐÚNG CHUẨN NGHÈO', 25, size=110, y=.46, dt=1.8, maxw=980, hl=['CHUẨN', 'NGHÈO'])], TEALC, .22))
A(G(26, [bars(26, [330, 484], ['gray', 'yellow'], ['2026', '2027'], ['330.000Đ', '484.000Đ'], h=720, bw=300, step=1.0, y=.84),
         big('ĐÓNG 22%', 26, y=.14, size=150, c='white')], TEAL))
A(G(27, [big('+154.000Đ', 27, y=.36, size=190), big('≈ +47%', 27, y=.56, size=220, c='white', dt=1.4)], RED))
A(G(28, [art(28, 'Nhà nước hỗ trợ 20–50% mức đóng BHXH tự nguyện', 'Bảo hiểm xã hội Việt Nam · áp dụng từ 1/1/2027',
             ['Người tham gia tự đóng thấp nhất khoảng 242.000–387.200 đồng/tháng tùy nhóm.'])], TEAL))
A(G(29, [cut('c06_heo_dat', 29, y=.36, wd=460, base=C8), w('HỖ TRỢ TÍNH THEO PHẦN TRĂM', 29, size=100, y=.62, maxw=980), w('CHUẨN NGHÈO TĂNG · HỖ TRỢ TĂNG', 29, size=96, y=.76, dt=2.4, maxw=980, hl=['HỖ', 'TRỢ'])], GREEN))
A(G(30, [cut('c10_ganh_hang_rong', 30, y=.36, wd=600), w('THÊM VÀI CHỤC NGHÌN MỖI THÁNG', 30, size=96, y=.64, maxw=980), w('VẪN PHẢI CÂN NHẮC', 30, size=110, y=.77, dt=1.8, hl=['CÂN', 'NHẮC'])], RED))
A(G(31, [w('GÓC NHÌN CỦA MÌNH', 31, size=110, y=.22, hl=['GÓC', 'NHÌN']), w('ĐÓNG TRÊN NỀN CAO HƠN', 31, size=104, y=.42, dt=1.2, maxw=980),
         w('LƯƠNG HƯU TÍNH TRÊN NỀN CAO HƠN', 31, size=96, y=.56, dt=2.6, maxw=980, hl=['LƯƠNG', 'HƯU'])], TEAL))
A(G(32, [cut('c09_lich_ban', 32, y=.34, wd=460), w('XEM LẠI KẾ HOẠCH TỪ BÂY GIỜ', 32, size=100, y=.6, maxw=980, hl=['BÂY', 'GIỜ']),
         w('ĐỪNG ĐỂ THÁNG 1 MỚI BẤT NGỜ', 32, size=96, y=.74, dt=2.4, maxw=980)], TEAL))
# --- 03 THUẾ TIÊU THỤ ĐẶC BIỆT
A(G(33, [big('03', 33, y=.3, size=260), w('THUẾ TIÊU THỤ ĐẶC BIỆT', 33, size=130, y=.56, maxw=960, hl=['ĐẶC', 'BIỆT'])], GOLD))
A(P(34, 'p06_quan_nhau', [w('TỪ 1/1/2027 · THUẾ VỚI BIA', 34, size=96, y=.26, maxw=980), big('65%', 34, y=.42, size=150, c='white', dt=1.6), big('70%', 34, y=.58, size=240, dt=2.6)], GOLDC, .24))
A(G(35, [w('RƯỢU TỪ 20 ĐỘ', 35, size=104, y=.2), big('70%', 35, y=.34, size=200, dt=0.6),
         w('RƯỢU DƯỚI 20 ĐỘ', 35, size=104, y=.54, dt=1.8), big('35% · 40%', 35, y=.68, size=180, c='white', dt=2.6)], GOLD))
A(G(36, [cut('c04_bao_thuoc', 36, y=.36, wd=440), w('THUỐC LÁ ĐIẾU THÊM', 36, size=104, y=.6), big('2.000Đ/BAO', 36, y=.75, size=170, dt=1.2)], RED))
A(P(37, 'p05_tu_do_uong', [w('NƯỚC NGỌT TRÊN 5G ĐƯỜNG/100ML', 37, size=88, y=.26, maxw=980), big('THUẾ 8%', 37, y=.44, size=230, dt=2.2),
                           w('LẦN ĐẦU TIÊN', 37, size=110, y=.62, dt=3.2, hl=['LẦN', 'ĐẦU'])], GOLDC, .24))
A(G(38, [w('ĐIỀU ĐÁNG CHÚ Ý', 38, size=130, y=.36, hl=['ĐÁNG', 'CHÚ', 'Ý']), w('KHÔNG NẰM Ở NĂM 2027', 38, size=110, y=.54, dt=0.8, maxw=980, strike=['2027']),
         w('MÀ Ở LỘ TRÌNH PHÍA SAU', 38, size=104, y=.7, dt=2.0, maxw=980, hl=['LỘ', 'TRÌNH'])], GOLD))
A(G(39, [bars(39, [65, 70, 75, 80, 85, 90], ['gray', 'yellow', 'yellow', 'yellow', 'yellow', 'red'], ['2026', '27', '28', '29', '30', '2031'],
              ['65%', '70%', '75%', '80%', '85%', '90%'], h=720, bw=130, step=1.0, y=.84),
         big('BIA · RƯỢU MẠNH', 39, y=.14, size=100, c='white')], GOLD))
A(G(40, [bars(40, [2, 4, 6, 8, 10], ['yellow', 'yellow', 'yellow', 'yellow', 'red'], ['2027', '28', '29', '30', '2031'],
              ['2.000', '4.000', '6.000', '8.000', '10.000'], h=720, bw=150, step=1.0, y=.84),
         big('THUỐC LÁ · ĐỒNG/BAO', 40, y=.14, size=100, c='white')], RED))
A(G(41, [cut('c02_may_tinh_tien', 41, y=.24, wd=340, base=C7), w('GIẢ ĐỊNH · GIÁ CHƯA THUẾ 100', 41, size=92, y=.44, maxw=980, hl=['GIẢ', 'ĐỊNH']),
         big('165', 41, y=.6, size=170, c='white', dt=2.6), big('170', 41, y=.75, size=210, dt=3.6)], GOLD))
A(G(42, [cut('c02_lon_bia', 42, y=.34, wd=440), big('≈ +3%', 42, y=.6, size=240, dt=0.4), w('NẾU ĐẨY HẾT SANG NGƯỜI MUA', 42, size=96, y=.76, dt=1.4, maxw=980)], GOLD))
A(G(43, [cut('c04_bao_thuoc', 43, x=.3, y=.34, wd=360), big('25.000Đ', 43, x=.68, y=.3, size=120, c='white', dt=1.0),
         w('THÊM 2.000Đ', 43, size=110, y=.58, dt=2.4, hl=['2.000Đ']), big('≈ +8%', 43, y=.74, size=220, dt=3.2)], RED))
A(G(44, [cut('c09_lich_ban', 44, y=.34, wd=440), w('MỖI NĂM MỘT BẬC', 44, size=110, y=.6, hl=['MỖI', 'NĂM']), w('TĂNG GIÁ CÓ LỊCH HẸN TRƯỚC', 44, size=100, y=.74, dt=1.8, maxw=980, hl=['LỊCH', 'HẸN'])], GOLD))
A(G(45, [w('GÓC NHÌN CỦA MÌNH', 45, size=110, y=.22, hl=['GÓC', 'NHÌN']), w('RỦI RO KHÔNG CHỈ LÀ THUẾ', 45, size=104, y=.42, dt=1.4, maxw=980),
         big('MÀ LÀ SẢN LƯỢNG', 45, y=.6, size=100, dt=2.8)], GOLD))
A(G(46, [cut('c03_chai_nuoc_ngot', 46, y=.34, wd=420), w('NGƯỜI MUA CHUYỂN LOẠI RẺ HƠN', 46, size=96, y=.62, maxw=980), w('BIÊN LỢI NHUẬN MỎNG ĐI', 46, size=104, y=.75, dt=2.0, maxw=980, hl=['MỎNG'])], RED))
A(P(47, 'p10_gia_dinh_chi_tieu', [w('CÁCH TIẾT KIỆM ĐƠN GIẢN NHẤT', 47, size=96, y=.28, maxw=980), w('CẮT BỚT THỨ ĐANG BỊ ĐÁNH THUẾ', 47, size=100, y=.44, dt=2.0, maxw=980, hl=['CẮT', 'BỚT'])], TEALC, .22))
# --- 04 TUẦN TỚI
A(G(48, [big('04', 48, y=.3, size=260), w('TUẦN TỚI CÓ GÌ', 48, size=140, y=.56, maxw=960, hl=['TUẦN', 'TỚI'])], BLUE))
A(SAT(49, *LT, [w('CẢNG HÀNG KHÔNG LONG THÀNH', 49, size=96, y=.24, maxw=980), big('24/12', 49, y=.42, size=240, dt=2.0), w('KHAI THÁC THƯƠNG MẠI', 49, size=100, y=.6, dt=3.0)], BLUEC, .24, z0=11, z1=16))
A(P(50, 'p08_may_bay_duong_bang', [w('ĐẾN HẾT THÁNG 3/2027', 50, size=100, y=.26, maxw=980), big('20 – 30', 50, y=.44, size=230, dt=1.4), w('CHUYẾN BAY MỖI NGÀY', 50, size=104, y=.62, dt=2.2)], BLUEC, .22))
A(G(51, [bars(51, [10, 100], ['yellow', 'gray'], ['GIAI ĐOẠN ĐẦU', 'THIẾT KẾ'], ['6–10%', '100%'], h=720, bw=300, step=1.0, y=.84),
         big('CÔNG SUẤT', 51, y=.14, size=150, c='white')], BLUE))
A(G(52, [cut('c05_may_bay', 52, y=.32, wd=640), big('34 HÃNG QUỐC TẾ', 52, y=.56, size=100, dt=0.6), w('CUỐI 2027 HOẶC MUỘN HƠN', 52, size=100, y=.72, dt=2.0, maxw=980, hl=['MUỘN', 'HƠN'])], BLUE))
A(P(53, 'p09_bien_ban_dat', [w('KỲ VỌNG LONG THÀNH', 53, size=110, y=.28, hl=['KỲ', 'VỌNG']), w('ĐÃ NẰM TRONG GIÁ ĐẤT ĐỒNG NAI', 53, size=96, y=.44, dt=1.6, maxw=980)], PURC, .26))
A(P(54, 'p07_nha_ga_moi', [w('DÒNG KHÁCH THẬT', 54, size=120, y=.3, hl=['THẬT']), w('TĂNG TỪ TỪ THEO MÙA LỊCH BAY', 54, size=96, y=.46, dt=1.4, maxw=980)], BLUEC, .22))
A(G(55, [w('GÓC NHÌN CỦA MÌNH', 55, size=110, y=.2, hl=['GÓC', 'NHÌN']), cut('c06_lo_dat_co', 55, y=.42, wd=460, base=C6, dt=0.4),
         w('HỎI LƯỢNG KHÁCH THẬT 2027', 55, size=100, y=.66, dt=2.4, maxw=980, hl=['KHÁCH', 'THẬT']),
         w('KHÔNG PHẢI CÔNG SUẤT 2030', 55, size=100, y=.78, dt=4.0, maxw=980, strike=['2030'])], PUR))
A(SAT(56, *HOSE, [w('VN-INDEX · PHIÊN 18/12', 56, size=100, y=.24, maxw=980), big('1.643,33', 56, y=.42, size=220, dt=1.2),
                  w('4 PHIÊN GIẢM · TUẦN ≈ -17 ĐIỂM', 56, size=92, y=.58, dt=2.6, maxw=980)], REDC, .26, z0=12, z1=16))
A(G(57, [bars(57, [284, 143], ['gray', 'red'], ['31/12/2025', '18/12/2026'], ['1.784,49', '1.643,33'], h=700, bw=300, step=1.0, y=.84),
         big('≈ -8% TỪ ĐẦU NĂM', 57, y=.14, size=100, c='white', dt=1.0)], RED))
A(G(58, [cut('c05_can_can', 58, y=.34, wd=520, base=C8), w('KHÔNG CÒN ĐÁO HẠN · CƠ CẤU QUỸ', 58, size=92, y=.6, maxw=980),
         w('XEM THANH KHOẢN', 58, size=120, y=.74, dt=2.6, hl=['THANH', 'KHOẢN'])], BLUE))
A(G(59, [w('GÓC NHÌN CỦA MÌNH', 59, size=110, y=.22, hl=['GÓC', 'NHÌN']), big('1.630 – 1.640', 59, y=.42, size=170, dt=1.2),
         w('GIỮ ĐƯỢC · NHỊP HỒI CÓ CƠ SỞ', 59, size=100, y=.6, dt=3.0, maxw=980, hl=['NHỊP', 'HỒI']), cut('c08_mui_ten_xanh', 59, y=.8, wd=300, base=C2, dt=3.4)], GREEN))
A(G(60, [cut('c08_bieu_do_nen', 60, y=.34, wd=560, base=C6), w('THỦNG KHI THANH KHOẢN THẤP', 60, size=100, y=.62, maxw=980), w('TÌM MẶT BẰNG THẤP HƠN', 60, size=104, y=.76, dt=2.0, maxw=980, hl=['THẤP', 'HƠN'])], RED))
# --- KẾT
A(P(61, 'p12_dien_thoai_bang_gia', [w('NHÀ ĐẦU TƯ NHỎ NÊN NHÌN THẾ NÀO?', 61, size=110, hl=['THẾ', 'NÀO?'])], TEALC, .24))
A(G(62, [big('1', 62, y=.2, size=220), w('TÍNH TRÊN TIỀN THỰC NHẬN', 62, size=104, y=.4, maxw=920, dt=0.3, hl=['THỰC', 'NHẬN']),
         w('SAU BẢO HIỂM · SAU LẠM PHÁT', 62, size=92, y=.54, dt=2.2, maxw=980), cut('c07_vi_tien', 62, y=.78, wd=420, dt=0.6)], TEAL))
A(G(63, [big('2', 63, y=.2, size=220), w('KHOẢN BỊ ĐÁNH THUẾ THEO LỘ TRÌNH', 63, size=96, y=.4, maxw=920, dt=0.3),
         w('CẮT SỚM LÀ TIẾT KIỆM CHẮC CHẮN', 63, size=96, y=.54, dt=2.4, maxw=980, hl=['CHẮC', 'CHẮN']), cut('c02_lon_bia', 63, y=.79, wd=360, dt=0.8)], GOLD))
A(G(64, [big('3', 64, y=.2, size=220), w('KỲ VỌNG KHÁC DÒNG TIỀN THẬT', 64, size=100, y=.4, maxw=920, dt=0.3, hl=['DÒNG', 'TIỀN']),
         w('ĐỪNG VAY ĐỂ CƯỢC KỲ VỌNG', 64, size=100, y=.54, dt=2.4, maxw=980, hl=['ĐỪNG', 'VAY']), cut('c05_o_khoa_xich', 64, y=.78, wd=380, base=C9, dt=0.8)], RED))
A(SAT(65, *BT, [w('TỪ THÁNG 1', 65, size=110, y=.28), w('THAY ĐỔI NÀO CHẠM TÚI TIỀN BẠN NHẤT?', 65, size=100, y=.44, dt=1.0, maxw=940, hl=['TÚI', 'TIỀN'])], TEALC, .28, z0=12, z1=16))
A(G(66, [w('BÌNH LUẬN CHO MÌNH BIẾT NHÉ', 66, size=110, y=.5, maxw=940, hl=['BÌNH', 'LUẬN']), cut('c01_phong_bi_luong', 66, y=.76, wd=420, dt=0.4)], TEAL))
A(G(67, [w('CHIA SẺ GÓC NHÌN – KHÔNG PHẢI KHUYẾN NGHỊ ĐẦU TƯ', 67, size=92, maxw=900)], 'gray'))

thumb = dict(lines=[dict(t='LƯƠNG +390K', c='white', size=100),
                    dict(t='BIA, THUỐC LÁ', c='red', size=100),
                    dict(t='THUẾ 2027', c='yellow', size=110)],
             img=C + 'p02_nhan_luong.jpg', chip='Nhận định 20/12')
spec = dict(d, scenes=S, music_db=-30, tint='teal', thumb=thumb)
print(json.dumps(spec, ensure_ascii=False))
