#!/usr/bin/env python3
"""Spec collage: Nhận định 22/12/2026 (thứ Ba) – vĩ mô: xuất nhập khẩu 11 tháng 1.137 tỷ USD nhưng nhập siêu 7,81 tỷ,
ai cầm tiền xuất khẩu (FDI 81,6%), vốn FDI đăng ký 58,11 / giải ngân 26,8 tỷ USD, chứng khoán 21/12 -24,67 về 1.618,66.
Mở kiểu A (ảnh cảng container punch + phủ xanh dương)."""
import json, sys

d = json.load(open(sys.argv[1], encoding='utf-8'))
C = 'cp/nd221226/'
C21 = 'cp/nd211226/'
C20 = 'cp/nd201226/'
C14 = 'cp/nd141226/'
C9 = 'cp/nd191226/'
C8 = 'cp/nd181226/'
C7 = 'cp/nd171226/'
C6 = 'cp/nd161226/'
C2 = 'cp/nd121226/'


def w(text, at, **k):
    return dict(type='words', text=text, at=at, **k)


def cut(src, at, x=.5, y=.5, wd=560, base=C, **k):
    return dict(type='cut', src=base + src + '.png', at=at, x=x, y=y, w=wd, bob=True, **k)


def big(text, at, x=.5, y=.5, size=170, **k):
    return dict(type='big', text=text, at=at, x=x, y=y, size=size, **k)


def art(at, title, source, body, y=.42, **k):
    return dict(type='article', at=at, y=y, w=960, anim='up', title=title, source=source, body=body, **k)


def bars(at, vals, cols, labels, tops, **k):
    return dict(type='bars', at=at, vals=vals, cols=cols, labels=labels, tops=tops, y=k.pop('y', .84), h=k.pop('h', 720),
                bw=k.pop('bw', 260), step=k.pop('step', 1.0), **k)


def G(at, el, tint, **k):
    return dict(at=at, bg='grid', tint=tint, el=el, **k)


def P(at, src, el, ov, a=.25, base=C, **k):
    return dict(at=at, bg='photo', src=base + src + '.jpg', dim=.2, overlay=ov, overlay_a=a, el=el, **k)


def SAT(at, lat, lon, el, ov, a=.24, z0=11, z1=16):
    return dict(at=at, bg='sat', lat=lat, lon=lon, z0=z0, z1=z1, zoom_dur=2.4, overlay=ov, overlay_a=a, el=el)


RED, GOLD, BLUE, GREEN, PUR, TEAL = 'red', 'gold', 'blue', 'green', 'purple', 'teal'
BLUEC = [40, 90, 200]
TEALC = [20, 150, 140]
REDC = [200, 40, 40]
PURC = [120, 50, 170]
HOSE = (10.7713, 106.7040)      # Sở GDCK TP.HCM, Q1
NHNN = (21.0262, 105.8556)      # Ngân hàng Nhà nước, 49 Lý Thái Tổ, Hà Nội
BXD = (21.0118, 105.8496)       # Bộ Xây dựng, 37 Lê Đại Hành, Hà Nội
HANOI = (21.0065, 105.7960)     # khu chung cư Trung Hòa – Nhân Chính, Hà Nội
TT = (10.7740, 106.7180)        # Thủ Thiêm, TP.HCM
DONG = (10.8020, 106.7480)      # khu Đông, An Phú – Thảo Điền
CATLAI = (10.7620, 106.7880)    # cảng Cát Lái, TP.HCM
NSO = (21.0232, 105.8085)       # Cục Thống kê, 54 Nguyễn Chí Thanh, Hà Nội
YENPHONG = (21.2010, 105.9550)  # KCN Yên Phong, Bắc Ninh
CAIMEP = (10.5330, 107.0230)    # cảng Cái Mép
SING = (1.2830, 103.8590)       # Marina Bay, Singapore
GREENC = [30, 150, 70]
GOLDC = [190, 150, 20]
S = []
A = S.append
# --- MỞ (A): ảnh cảng container punch + phủ xanh dương, big 1.137 TỶ USD
A(dict(P(0, 'p01_cang_container', [w('11 THÁNG 2026 · KỶ LỤC', None, size=104, y=.14, dt=-0.3, maxw=980, hl=['KỶ', 'LỤC']),
        big('1.137 TỶ USD', None, y=.3, size=170, dt=-0.3),
        w('XUẤT NHẬP KHẨU', 0, size=110, y=.43, dt=1.4, hl=['XUẤT', 'NHẬP'])], BLUEC, .24), punch=True))
A(G(1, [cut('c10_ong_nhom_can', 1, y=.36, wd=600), w('NHƯNG LẠI NHẬP SIÊU', 1, size=110, y=.64, hl=['NHẬP', 'SIÊU']),
        big('≈ 7,8 TỶ USD', 1, y=.78, size=160, c='white', dt=1.6)], BLUE))
A(SAT(2, *HOSE, [w('HÔM QUA · VN-INDEX', 2, size=100, y=.22, maxw=980), big('-25 ĐIỂM', 2, y=.38, size=200, dt=1.0),
                 w('KHỐI NGOẠI BÁN RÒNG HƠN 760 TỶ', 2, size=88, y=.53, dt=2.4, maxw=980, hl=['760'])], REDC, .26, z0=12, z1=16))
A(P(3, 'p11_cau_cang_dem', [w('TIỀN VÀO NHÀ MÁY KỶ LỤC', 3, size=104, y=.26, maxw=980, hl=['NHÀ', 'MÁY']),
                            w('TIỀN TRÊN SÀN ĐI ĐÂU?', 3, size=120, y=.42, dt=1.8, maxw=980, hl=['ĐI', 'ĐÂU?'])], BLUEC, .26))
A(G(4, [w('THỨ BA · 4 CHUYỆN', 4, size=110, y=.17, hl=['4']),
        w('01 XUẤT NHẬP KHẨU', 4, size=100, y=.32, dt=1.2, hl=['01']), w('02 AI CẦM TIỀN', 4, size=100, y=.43, dt=2.4, hl=['02']),
        w('03 VỐN FDI', 4, size=100, y=.54, dt=3.6, hl=['03']), w('04 CHỨNG KHOÁN', 4, size=100, y=.65, dt=4.6, hl=['04']),
        cut('c02_kinh_lup_giay', 4, y=.84, wd=300, base=C9, dt=0.6)], 'gray'))
# --- 01 XUẤT NHẬP KHẨU
A(G(5, [big('01', 5, y=.3, size=260), w('XUẤT NHẬP KHẨU', 5, size=150, y=.56, maxw=960, hl=['XUẤT', 'NHẬP'])], BLUE))
A(G(6, [art(6, 'Xuất nhập khẩu 11 tháng năm 2026 đạt 1.137,17 tỷ USD, tăng 35,2% so với cùng kỳ', 'Cục Thống kê · Báo Văn hóa, TBTCO 12/2026',
            ['Xuất khẩu 564,68 tỷ USD, nhập khẩu 572,49 tỷ USD.']), cut('c02_tau_hang', 6, y=.8, wd=560, dt=1.4)], BLUE))
A(G(7, [bars(7, [840, 1137], ['gray', 'yellow'], ['11T/2025', '11T/2026'], ['≈ 840 TỶ', '1.137 TỶ']),
        big('TỔNG KIM NGẠCH · USD', 7, y=.14, size=96, c='white', dt=0.6)], BLUE))
A(G(8, [w('CHỈ TRONG MỘT NĂM', 8, size=110, y=.3), big('+≈ 300 TỶ USD', 8, y=.47, size=160, dt=1.0),
        cut('c01_container_xanh', 8, y=.72, wd=520, dt=1.6)], GREEN))
A(SAT(9, *CATLAI, [w('RIÊNG THÁNG 11', 9, size=110, y=.24), big('≈ 126,4 TỶ USD', 9, y=.4, size=150, dt=1.0),
                   w('CẢNG CÁT LÁI · TP.HCM', 9, size=72, y=.53, dt=2.0)], BLUEC, .24, z0=11, z1=15))
A(G(10, [w('XUẤT KHẨU', 10, size=130, y=.26, hl=['XUẤT']), big('564,7 TỶ USD', 10, y=.42, size=160, dt=0.8),
         big('+31%', 10, y=.58, size=200, c='white', dt=2.0)], GREEN))
A(G(11, [w('NHẬP KHẨU TĂNG NHANH HƠN', 11, size=104, y=.24, maxw=980, hl=['NHANH', 'HƠN']),
         bars(11, [310, 395], ['green', 'red'], ['XUẤT KHẨU', 'NHẬP KHẨU'], ['+31%', '+39,5%'], y=.86, h=640)], RED))
A(G(12, [w('11 THÁNG · CÁN CÂN', 12, size=104, y=.2), big('-7,81 TỶ USD', 12, y=.36, size=160, c='white', dt=0.8),
         w('CÙNG KỲ: XUẤT SIÊU HƠN 20 TỶ', 12, size=92, y=.52, dt=2.6, maxw=980, hl=['XUẤT', 'SIÊU']),
         cut('c10_ong_nhom_can', 12, y=.76, wd=420, dt=1.6)], RED))
A(G(13, [w('ĐIỀU ĐÁNG CHÚ Ý', 13, size=130, y=.38, hl=['ĐÁNG', 'CHÚ', 'Ý']),
         w('KHÔNG NẰM Ở CHỮ NHẬP SIÊU', 13, size=104, y=.55, dt=0.8, maxw=980, strike=['NHẬP', 'SIÊU'])], GOLD))
A(G(14, [w('MÀ Ở CHỖ', 14, size=110, y=.38), w('MÌNH NHẬP CÁI GÌ', 14, size=140, y=.54, dt=0.5, hl=['CÁI', 'GÌ'])], GOLD))
A(G(15, [big('94,1%', 15, y=.24, size=230), w('LÀ TƯ LIỆU SẢN XUẤT', 15, size=110, y=.42, dt=0.8, hl=['SẢN', 'XUẤT']),
         w('MÁY MÓC · LINH KIỆN · NGUYÊN LIỆU', 15, size=84, y=.54, dt=2.4, maxw=980), cut('c03_chip_dien_tu', 15, y=.78, wd=440, dt=1.4)], BLUE))
A(P(16, 'p02_nha_may_dien_tu', [w('NHẬP LINH KIỆN', 16, size=120, y=.24, hl=['LINH', 'KIỆN']),
                                w('LẮP RÁP · RỒI XUẤT THÀNH PHẨM', 16, size=96, y=.38, dt=1.6, maxw=980, hl=['XUẤT'])], BLUEC, .24))
A(G(17, [w('THÁNG 11 · XUẤT SIÊU', 17, size=110, y=.24, hl=['XUẤT', 'SIÊU']), big('+4,24 TỶ USD', 17, y=.4, size=160, dt=1.0),
         w('THÁNG THỨ BA LIÊN TIẾP', 17, size=104, y=.56, dt=2.6, maxw=980, hl=['THỨ', 'BA']), cut('c08_mui_ten_xanh', 17, y=.78, wd=300, base=C2, dt=1.4)], GREEN))
A(G(18, [bars(18, [2188, 781], ['red', 'yellow'], ['GIỮA T8', 'HẾT T11'], ['≈ 21,9 TỶ', '7,81 TỶ']),
         big('NHẬP SIÊU LŨY KẾ · USD', 18, y=.14, size=92, c='white', dt=0.6)], GREEN))
A(G(19, [w('GÓC NHÌN CỦA MÌNH', 19, size=110, y=.2, hl=['GÓC', 'NHÌN']), cut('c05_nha_may', 19, y=.42, wd=520, dt=0.6),
         w('XƯỞNG VỪA MUA THÊM MÁY', 19, size=100, y=.64, dt=1.6, maxw=980, hl=['MUA', 'MÁY']),
         w('CHƯA PHẢI TIÊU XÀI QUÁ TAY', 19, size=96, y=.76, dt=3.4, maxw=980, strike=['QUÁ', 'TAY'])], BLUE))
A(G(20, [w('NẾU THÁNG 12 VẪN XUẤT SIÊU', 20, size=100, y=.3, maxw=980, hl=['XUẤT', 'SIÊU']), w('CẢ NĂM GẦN CÂN BẰNG', 20, size=110, y=.45, dt=1.6, maxw=980),
         w('TỶ GIÁ NHẸ BỚT ÁP LỰC', 20, size=110, y=.6, dt=3.0, maxw=980, hl=['NHẸ', 'BỚT']), cut('c05_can_can', 20, y=.8, wd=320, base=C8, dt=2.0)], GREEN))
A(G(21, [cut('c03_chong_dong_xu', 21, y=.34, wd=440, base=C8), w('NHẬP KHẨU VẪN TĂNG NHANH', 21, size=100, y=.58, maxw=980),
         w('ĐÔ LA KHAN HƠN CUỐI NĂM', 21, size=110, y=.72, dt=2.0, maxw=980, hl=['KHAN', 'HƠN'])], RED))
# --- 02 AI CẦM TIỀN
A(G(22, [big('02', 22, y=.3, size=260), w('AI CẦM TIỀN XUẤT KHẨU?', 22, size=130, y=.56, maxw=960, hl=['AI', 'CẦM', 'TIỀN'])], TEAL))
A(G(23, [bars(23, [461, 104], ['yellow', 'gray'], ['KHỐI FDI', 'TRONG NƯỚC'], ['461 TỶ · 81,6%', '103,7 TỶ']),
         big('XUẤT KHẨU 11 THÁNG · USD', 23, y=.14, size=88, c='white', dt=0.6)], TEAL))
A(P(24, 'p04_xuong_go', [w('DOANH NGHIỆP TRONG NƯỚC', 24, size=100, y=.24, maxw=980), big('CHƯA TỚI 1/5', 24, y=.4, size=170, dt=1.4)], TEALC, .24))
A(G(25, [w('NHÌN VÀO CÁN CÂN', 25, size=130, y=.42, hl=['CÁN', 'CÂN']), w('CÀNG RÕ HƠN', 25, size=120, y=.57, dt=1.0)], TEAL))
A(SAT(26, *YENPHONG, [w('KHU VỰC VỐN NƯỚC NGOÀI', 26, size=96, y=.22, maxw=980), big('+34,9 TỶ USD', 26, y=.38, size=160, dt=1.0),
                      w('XUẤT SIÊU · KCN YÊN PHONG', 26, size=72, y=.52, dt=2.2, maxw=980)], TEALC, .24, z0=11, z1=15))
A(G(27, [w('KHU VỰC TRONG NƯỚC', 27, size=110, y=.26, maxw=980), big('-42,7 TỶ USD', 27, y=.42, size=170, c='white', dt=1.0),
         w('NHẬP SIÊU', 27, size=130, y=.58, dt=2.0, hl=['NHẬP', 'SIÊU']), cut('c09_tui_tien_lo', 27, y=.8, wd=320, base=C21, dt=1.6)], RED))
A(G(28, [w('CON SỐ KỶ LỤC', 28, size=130, y=.34, hl=['KỶ', 'LỤC']),
         w('KHÔNG BẰNG TIỀN KỶ LỤC', 28, size=110, y=.5, dt=1.4, maxw=980, strike=['BẰNG']), w('VỀ TÚI DOANH NGHIỆP VIỆT', 28, size=100, y=.63, dt=2.6, maxw=980)], GOLD))
A(G(29, [cut('c02_tau_hang', 29, y=.34, wd=560), w('XUẤT SIÊU SANG MỸ', 29, size=110, y=.58, hl=['MỸ']),
         big('+157,7 TỶ USD', 29, y=.72, size=150, dt=1.2)], GREEN))
A(G(30, [cut('c06_dien_thoai_linh_kien', 30, y=.34, wd=560), w('NHẬP SIÊU TỪ TRUNG QUỐC', 30, size=100, y=.58, maxw=980, hl=['TRUNG', 'QUỐC']),
         big('-149,5 TỶ USD', 30, y=.72, size=150, c='white', dt=1.2)], RED))
A(G(31, [w('3 ĐỊA PHƯƠNG DẪN ĐẦU', 31, size=110, y=.2, maxw=980), w('BẮC NINH · TP.HCM · PHÚ THỌ', 31, size=96, y=.33, dt=1.2, maxw=980, hl=['BẮC', 'NINH']),
         w('ĐỀU ĐANG NHẬP SIÊU', 31, size=120, y=.48, dt=3.2, hl=['NHẬP', 'SIÊU']), cut('c04_thung_hang', 31, y=.74, wd=420, dt=2.0)], RED))
A(G(32, [cut('c09_cua_xoay_tien', 32, y=.36, wd=560), w('KIẾM Ở CHIỀU NÀY', 32, size=110, y=.62, hl=['KIẾM']),
         w('CHẢY RA Ở CHIỀU KIA', 32, size=110, y=.75, dt=1.8, hl=['CHẢY', 'RA'])], TEAL))
A(P(33, 'p05_khu_cong_nghiep', [w('GÓC NHÌN CỦA MÌNH', 33, size=110, y=.2, hl=['GÓC', 'NHÌN']), w('PHẦN Ở LẠI VIỆT NAM', 33, size=104, y=.34, dt=1.2, maxw=980),
                                w('LƯƠNG · THUÊ ĐẤT · ĐIỆN NƯỚC · THUẾ', 33, size=84, y=.47, dt=2.8, maxw=980, hl=['LƯƠNG'])], TEALC, .26))
A(G(34, [w('CHEN ĐƯỢC VÀO CHUỖI CUNG ỨNG', 34, size=96, y=.22, maxw=980, hl=['CHUỖI']), w('BAO BÌ · VẬN TẢI · LINH KIỆN', 34, size=96, y=.36, dt=1.8, maxw=980),
         w('MỚI ĂN ĐƯỢC PHẦN CHÊNH', 34, size=110, y=.5, dt=3.2, maxw=980, hl=['PHẦN', 'CHÊNH']), cut('c07_xe_nang', 34, y=.76, wd=440, dt=1.2)], TEAL))
A(P(35, 'p09_xe_container', [w('LƯƠNG KHU CÔNG NGHIỆP TĂNG', 35, size=100, y=.24, maxw=980, hl=['TĂNG']),
                             w('XƯỞNG NHỎ TRONG NƯỚC CHẬT VẬT', 35, size=96, y=.38, dt=2.4, maxw=980, hl=['CHẬT', 'VẬT'])], TEALC, .24))
# --- 03 VỐN FDI
A(G(36, [big('03', 36, y=.3, size=260), w('VỐN FDI', 36, size=170, y=.56, hl=['FDI'])], GREEN))
A(G(37, [art(37, 'Vốn đầu tư nước ngoài đăng ký 11 tháng 2026 đạt 58,11 tỷ USD, tăng 72,5%; vốn thực hiện 26,8 tỷ USD, cao nhất 5 năm',
             'Cục Thống kê · VCCI, Báo Pháp luật VN 12/2026', ['Giải ngân tăng 13,6% so với cùng kỳ.']), cut('c05_nha_may', 37, y=.8, wd=440, dt=1.6)], GREEN))
A(P(38, 'p06_cong_truong_nha_may', [w('VỐN THỰC SỰ GIẢI NGÂN', 38, size=104, y=.22, maxw=980), big('26,8 TỶ USD', 38, y=.37, size=170, dt=1.0),
                                    w('CAO NHẤT 5 NĂM · +13,6%', 38, size=96, y=.51, dt=2.6, maxw=980, hl=['5', 'NĂM'])], GREENC, .24))
A(G(39, [big('≈ 83%', 39, y=.3, size=240), w('VÀO CHẾ BIẾN · CHẾ TẠO', 39, size=110, y=.48, dt=0.8, maxw=980, hl=['CHẾ', 'TẠO']),
         cut('c03_chip_dien_tu', 39, y=.74, wd=400, dt=1.4)], GREEN))
A(SAT(40, *SING, [w('NHÀ ĐẦU TƯ LỚN NHẤT', 40, size=104, y=.22, maxw=980), big('SINGAPORE', 40, y=.38, size=170, dt=0.8),
                  w('≈ 9,69 TỶ USD VỐN CẤP MỚI', 40, size=92, y=.53, dt=2.2, maxw=980, hl=['9,69'])], GREENC, .26, z0=11, z1=15))
A(G(41, [w('ĐIỀU ĐÁNG CHÚ Ý', 41, size=130, y=.36, hl=['ĐÁNG', 'CHÚ', 'Ý']), w('KHOẢNG CÁCH GIỮA HAI CON SỐ', 41, size=100, y=.53, dt=0.8, maxw=980, hl=['KHOẢNG', 'CÁCH'])], GOLD))
A(G(42, [bars(42, [5811, 2680], ['gray', 'green'], ['ĐĂNG KÝ', 'GIẢI NGÂN'], ['58,11 TỶ', '26,8 TỶ']),
         big('CHƯA TỚI MỘT NỬA', 42, y=.14, size=110, c='white', dt=1.4)], GREEN))
A(G(43, [w('ĐĂNG KÝ LÀ LỜI HỨA', 43, size=120, y=.3, strike=['LỜI', 'HỨA']), w('GIẢI NGÂN MỚI LÀ TIỀN THẬT', 43, size=110, y=.46, dt=1.8, maxw=980, hl=['TIỀN', 'THẬT']),
         cut('c08_cuon_tien_vnd', 43, y=.72, wd=480, dt=2.4)], GREEN))
A(G(44, [w('26,8 TỶ USD', 44, size=120, y=.22, maxw=980), w('NHÂN TỶ GIÁ TRUNG TÂM 25.725', 44, size=92, y=.35, dt=1.6, maxw=980, hl=['25.725']),
         big('≈ 690.000 TỶ ĐỒNG', 44, y=.52, size=120, dt=3.0), cut('c08_cuon_tien_vnd', 44, y=.76, wd=380, dt=3.4)], GOLD))
A(SAT(45, *HOSE, [w('KHỐI NGOẠI TRÊN SÀN · ĐẾN 11/12', 45, size=88, y=.22, maxw=980), big('BÁN RÒNG ≈ 133.500 TỶ', 45, y=.38, size=100, c='white', dt=1.4),
                  w('KHOẢNG 5 TỶ USD', 45, size=110, y=.52, dt=3.4, hl=['5', 'TỶ', 'USD'])], REDC, .28, z0=12, z1=16))
A(G(46, [bars(46, [268, 51], ['green', 'red'], ['VÀO NHÀ MÁY', 'RÚT KHỎI SÀN'], ['26,8 TỶ', '≈ 5 TỶ']),
         big('HAI DÒNG TIỀN · USD', 46, y=.14, size=110, c='white', dt=0.4)], BLUE))
A(G(47, [w('GÓC NHÌN CỦA MÌNH', 47, size=110, y=.22, hl=['GÓC', 'NHÌN']), w('TIỀN NGOẠI KHÔNG RỜI BỎ', 47, size=110, y=.38, dt=1.2, maxw=980, strike=['RỜI', 'BỎ']),
         w('NÓ ĐANG CHỌN CHỖ', 47, size=130, y=.53, dt=2.4, hl=['CHỌN', 'CHỖ']), cut('c10_nam_cham', 47, y=.76, wd=360, base=C8, dt=1.6)], BLUE))
A(P(48, 'p07_phong_hop_dau_tu', [w('DÀI HẠN · ĐẶT CƯỢC SẢN XUẤT', 48, size=96, y=.22, maxw=980, hl=['SẢN', 'XUẤT']),
                                 w('NGẮN HẠN · VỀ NƠI LÃI ĐÔ LA CAO', 48, size=92, y=.36, dt=2.4, maxw=980, hl=['LÃI', 'ĐÔ', 'LA'])], BLUEC, .26))
A(G(49, [w('NẾU FED DỪNG TĂNG LÃI', 49, size=110, y=.3, maxw=980, hl=['DỪNG']), w('TIỀN TRÊN SÀN CÓ CƠ SỞ QUAY LẠI', 49, size=96, y=.46, dt=1.4, maxw=980, hl=['QUAY', 'LẠI']),
         cut('c08_mui_ten_xanh', 49, y=.72, wd=300, base=C2, dt=1.0)], GREEN))
A(G(50, [w('NẾU FED TIẾP TỤC TĂNG', 50, size=110, y=.3, maxw=980, hl=['TĂNG']), w('SÀN VẪN CHỊU SỨC ÉP', 50, size=110, y=.45, dt=1.2, maxw=980, hl=['SỨC', 'ÉP']),
         w('DÙ NHÀ MÁY VẪN MỌC LÊN', 50, size=96, y=.58, dt=2.6, maxw=980), cut('c07_mui_ten_do', 50, y=.8, wd=320, base=C14, dt=1.0)], RED))
# --- 04 CHỨNG KHOÁN
A(G(51, [big('04', 51, y=.3, size=260), w('CÚ GIẢM ĐẦU TUẦN', 51, size=140, y=.56, maxw=960, hl=['GIẢM'])], RED))
A(SAT(52, *HOSE, [w('VN-INDEX · PHIÊN 21/12', 52, size=100, y=.22, maxw=980), big('1.618,66', 52, y=.38, size=220, dt=1.2),
                  w('-24,67 ĐIỂM · -1,5%', 52, size=104, y=.54, dt=2.6, maxw=980)], REDC, .28, z0=12, z1=16))
A(G(53, [w('PHIÊN GIẢM THỨ 5 LIÊN TIẾP', 53, size=100, y=.26, maxw=980, hl=['5']), big('THỦNG 1.630', 53, y=.44, size=180, c='white', dt=1.4),
         cut('c08_bieu_do_nen', 53, y=.72, wd=460, base=C6, dt=0.8)], RED))
A(G(54, [bars(54, [60, 258], ['green', 'red'], ['MÃ TĂNG', 'MÃ GIẢM'], ['≈ 60', 'HƠN 250']),
         big('ĐỘ RỘNG HOSE', 54, y=.14, size=130, c='white', dt=0.4)], RED))
A(P(55, 'p01_phong_giao_dich', [w('CHỈ NHÓM Y TẾ ĐỨNG VỮNG', 55, size=100, y=.22, maxw=980, hl=['Y', 'TẾ']),
                               w('NGÂN HÀNG · BẤT ĐỘNG SẢN · CHỨNG KHOÁN', 55, size=84, y=.36, dt=2.4, maxw=980), w('GIẢM MẠNH NHẤT', 55, size=110, y=.47, dt=3.6, hl=['MẠNH'])], REDC, .26, base=C8))
A(G(56, [w('THANH KHOẢN HOSE', 56, size=110, y=.26), big('≈ 14.700 TỶ', 56, y=.42, size=180, dt=0.8),
         w('TĂNG SO VỚI PHIÊN TRƯỚC', 56, size=100, y=.58, dt=2.0, maxw=980, hl=['TĂNG'])], BLUE))
A(G(57, [cut('c05_may_bay', 57, y=.3, wd=500, base=C20), w('KHỐI NGOẠI BÁN RÒNG', 57, size=110, y=.52, hl=['BÁN', 'RÒNG']),
         big('≈ 765 TỶ', 57, y=.65, size=170, c='white', dt=1.0), w('RIÊNG 1 MÃ HÀNG KHÔNG · HƠN 555 TỶ', 57, size=80, y=.78, dt=2.6, maxw=980)], RED))
A(G(58, [bars(58, [284, 119], ['gray', 'red'], ['31/12/2025', '21/12/2026'], ['1.784,49', '1.618,66']),
         big('≈ -9% TỪ ĐẦU NĂM', 58, y=.14, size=120, c='white', dt=1.0)], RED))
A(G(59, [w('ĐIỀU ĐÁNG CHÚ Ý', 59, size=130, y=.38, hl=['ĐÁNG', 'CHÚ', 'Ý']), w('KHÔNG NẰM Ở 25 ĐIỂM', 59, size=110, y=.55, dt=0.6, maxw=980, strike=['25', 'ĐIỂM'])], GOLD))
A(G(60, [w('MÀ Ở CHỖ', 60, size=110, y=.34), w('THANH KHOẢN TĂNG', 60, size=130, y=.5, dt=0.5, hl=['TĂNG']), w('ĐÚNG LÚC GIÁ GIẢM', 60, size=120, y=.65, dt=1.4, hl=['GIẢM'])], GOLD))
A(P(61, 'p08_nha_dau_tu_lo', [w('CÓ NGƯỜI CHẤP NHẬN BÁN RẺ', 61, size=100, y=.22, maxw=980, hl=['BÁN', 'RẺ']),
                              w('KHÔNG CHỈ VÌ VẮNG NGƯỜI MUA', 61, size=96, y=.36, dt=2.6, maxw=980, strike=['VẮNG'])], REDC, .24))
A(SAT(62, *HOSE, [w('GÓC NHÌN CỦA MÌNH', 62, size=110, y=.22, hl=['GÓC', 'NHÌN']), big('1.600', 62, y=.4, size=240, dt=1.4),
                  w('MỐC TÂM LÝ VÀI PHIÊN TỚI', 62, size=100, y=.56, dt=2.6, maxw=980, hl=['TÂM', 'LÝ'])], BLUEC, .28, z0=13, z1=16))
A(G(63, [w('GIỮ 1.600 · NGOẠI BỚT BÁN', 63, size=104, y=.26, maxw=980, hl=['GIỮ']), w('CÓ THỂ HỒI VỀ', 63, size=110, y=.4, dt=1.8),
         big('1.630 – 1.650', 63, y=.55, size=170, dt=2.6), cut('c08_mui_ten_xanh', 63, y=.78, wd=280, base=C2, dt=2.0)], GREEN))
A(G(64, [cut('c07_mui_ten_do', 64, y=.32, wd=420, base=C14), w('MẤT 1.600 · THANH KHOẢN LỚN', 64, size=100, y=.58, maxw=980, hl=['MẤT']),
         w('ĐIỀU CHỈNH CÓ THỂ SANG 2027', 64, size=100, y=.72, dt=2.2, maxw=980, hl=['2027'])], RED))
# --- KẾT
A(P(65, 'p12_ke_hoach_tai_chinh', [w('NHÀ ĐẦU TƯ NHỎ NÊN NHÌN THẾ NÀO?', 65, size=110, hl=['THẾ', 'NÀO?'])], TEALC, .24))
A(G(66, [big('1', 66, y=.2, size=220), w('KỶ LỤC KHÔNG CHIA ĐỀU CHO MỌI CỔ PHIẾU', 66, size=92, y=.4, maxw=920, dt=0.3, strike=['CHIA', 'ĐỀU']),
         w('XEM DOANH NGHIỆP ĐỨNG ĐÂU TRONG CHUỖI', 66, size=92, y=.55, dt=3.0, maxw=980, hl=['CHUỖI']), cut('c01_container_xanh', 66, y=.78, wd=380, dt=0.8)], TEAL))
A(G(67, [big('2', 67, y=.2, size=220), w('THEO DÕI TỶ GIÁ', 67, size=110, y=.4, maxw=920, dt=0.3, hl=['TỶ', 'GIÁ']),
         w('VÀ CÁN CÂN THÁNG 12', 67, size=110, y=.54, dt=1.6, maxw=980, hl=['CÁN', 'CÂN']), cut('c10_ong_nhom_can', 67, y=.78, wd=400, dt=0.8)], BLUE))
A(G(68, [big('3', 68, y=.2, size=220), w('GIỮ TIỀN MẶT HỢP LÝ', 68, size=110, y=.4, maxw=920, dt=0.3, hl=['TIỀN', 'MẶT']),
         w('KHÔNG VAY THÊM ĐỂ BẮT ĐÁY', 68, size=100, y=.54, dt=2.4, maxw=980, strike=['VAY', 'THÊM']), cut('c06_heo_dat', 68, y=.78, wd=360, base=C8, dt=0.8)], TEAL))
A(SAT(69, *CAIMEP, [w('KỶ LỤC 1.137 TỶ USD', 69, size=110, y=.28, maxw=980, hl=['1.137']), w('CÓ CHẠM TỚI TÚI TIỀN CỦA BẠN?', 69, size=100, y=.42, dt=1.8, maxw=980, hl=['TÚI', 'TIỀN'])],
      BLUEC, .28, z0=11, z1=15))
A(G(70, [w('BÌNH LUẬN CHO MÌNH BIẾT NHÉ', 70, size=110, y=.5, maxw=940, hl=['BÌNH', 'LUẬN']), cut('c02_tau_hang', 70, y=.76, wd=460, dt=0.4)], BLUE))
A(G(71, [w('CHIA SẺ GÓC NHÌN – KHÔNG PHẢI KHUYẾN NGHỊ ĐẦU TƯ', 71, size=92, maxw=900)], 'gray'))

thumb = dict(lines=[dict(t='1.137 TỶ USD', c='white', size=100),
                    dict(t='VẪN NHẬP SIÊU', c='red', size=100),
                    dict(t='TIỀN VỀ AI?', c='yellow', size=110)],
             img=C + 'p01_cang_container.jpg', chip='Nhận định 22/12')
spec = dict(d, scenes=S, music_db=-30, tint='blue', thumb=thumb)
print(json.dumps(spec, ensure_ascii=False))
