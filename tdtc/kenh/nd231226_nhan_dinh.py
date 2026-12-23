#!/usr/bin/env python3
"""Spec collage: Nhận định 23/12/2026 (thứ Tư) – bất động sản × hạ tầng: sân bay Long Thành đề xuất lùi khai thác từ 24/12/2026
sang 10/2027, đất quanh sân bay và chi phí chờ (vay 2 tỷ, lãi 10% → ≈167 triệu/10 tháng), chứng khoán 22/12 hồi chữ V 1.619,59.
Mở kiểu C (vệ tinh lao vào nhà ga Long Thành + phủ tím)."""
import json, sys

d = json.load(open(sys.argv[1], encoding='utf-8'))
C = 'cp/nd231226/'
C22 = 'cp/nd221226/'
C21 = 'cp/nd211226/'
C20 = 'cp/nd201226/'
C14 = 'cp/nd141226/'
C9 = 'cp/nd191226/'
C8 = 'cp/nd181226/'
C7 = 'cp/nd171226/'
C6 = 'cp/nd161226/'
C2 = 'cp/nd121226/'


def w(text, at, **k):
    k['size'] = min(k.get('size', 110), int(940 / (len(text) * 0.5)))  # vừa 1 dòng
    k.setdefault('maxw', 980)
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
LT = (10.7745, 107.0465)        # Nhà ga sân bay Long Thành, Đồng Nai
LTTOWN = (10.7783, 106.9403)    # phường Long Thành (quỹ đất thu hồi đấu giá)
NHONTRACH = (10.7167, 106.8833) # Nhơn Trạch, Đồng Nai
S = []
A = S.append
# --- MỞ (C): vệ tinh lao vào nhà ga Long Thành + phủ tím
o = SAT(None, *LT, [w('NGÀY MAI · 24/12', None, size=110, y=.16, dt=-0.3, hl=['24/12']),
                    big('LÙI 10 THÁNG', None, y=.32, size=170, dt=-0.3),
                    w('SÂN BAY LONG THÀNH', 0, size=104, y=.46, dt=1.4, hl=['LONG', 'THÀNH'])], PURC, .26, z0=10, z1=15)
o['at'] = 0
A(o)
A(G(1, [cut('c06_dong_ho_cat', 1, y=.36, wd=440), w('ĐỀ XUẤT MỚI', 1, size=120, y=.6, hl=['MỚI']),
        big('THÁNG 10/2027', 1, y=.74, size=150, c='white', dt=1.2)], PUR))
A(P(2, 'p07_nguoi_nhin_dat', [w('VAY TIỀN MUA ĐẤT', 2, size=120, y=.22, hl=['VAY']),
                              w('TRẢ GIÁ THẾ NÀO?', 2, size=130, y=.37, dt=1.8, hl=['THẾ', 'NÀO?'])], PURC, .26))
A(SAT(3, *HOSE, [w('HÔM QUA · VN-INDEX', 3, size=100, y=.22, maxw=980), big('THỦNG 1.600', 3, y=.38, size=180, c='white', dt=1.0),
                 w('RỒI BẬT LẠI BUỔI CHIỀU', 3, size=96, y=.53, dt=2.6, maxw=980, hl=['BẬT', 'LẠI'])], GREENC, .26, z0=12, z1=16))
A(G(4, [w('THỨ TƯ · 3 CHUYỆN', 4, size=110, y=.18, hl=['3']),
        w('01 SÂN BAY LÙI LỊCH', 4, size=100, y=.34, dt=1.4, hl=['01']), w('02 ĐẤT QUANH SÂN BAY', 4, size=100, y=.46, dt=2.6, hl=['02']),
        w('03 CHỨNG KHOÁN HỒI', 4, size=100, y=.58, dt=3.8, hl=['03']),
        cut('c05_ban_do_ghim', 4, y=.8, wd=360, dt=0.6)], 'gray'))
# --- 01 SÂN BAY LÙI LỊCH
A(G(5, [big('01', 5, y=.3, size=260), w('SÂN BAY LÙI LỊCH', 5, size=150, y=.56, maxw=960, hl=['LÙI', 'LỊCH'])], BLUE))
A(P(6, 'p01_nha_ga_trong', [w('KẾ HOẠCH CÔNG BỐ THÁNG 11', 6, size=96, y=.22, maxw=980), big('0H · 24/12/2026', 6, y=.37, size=130, dt=1.6),
                            w('KHAI THÁC THƯƠNG MẠI', 6, size=104, y=.5, dt=3.0, hl=['THƯƠNG', 'MẠI'])], BLUEC, .24))
A(G(7, [art(7, 'Chủ đầu tư đề xuất lùi khai thác sân bay Long Thành sang tháng 10/2027', 'ACV báo cáo 4/12 · VnExpress, SGGP, VietnamPlus 18/12/2026',
            ['Lùi gần một năm so với kế hoạch 24/12/2026.']), cut('c10_may_bay_trang', 7, y=.8, wd=560, dt=1.4)], BLUE))
A(SAT(8, *BXD, [w('BỘ XÂY DỰNG · 18/12', 8, size=104, y=.24, maxw=980, hl=['18/12']),
                w('BÁO CÁO CHÍNH PHỦ', 8, size=120, y=.38, dt=1.2), w('PHƯƠNG ÁN MỚI', 8, size=110, y=.51, dt=2.2, hl=['MỚI'])], BLUEC, .26, z0=12, z1=16))
A(G(9, [cut('c10_may_bay_trang', 9, y=.3, wd=560), w('CHUYẾN NỘI ĐỊA', 9, size=120, y=.52, hl=['NỘI', 'ĐỊA']),
        big('TỪ 10/2027', 9, y=.66, size=180, dt=1.0), w('LỊCH BAY MÙA ĐÔNG 2027 – 2028', 9, size=84, y=.8, dt=2.6, maxw=980)], BLUE))
A(G(10, [cut('c07_vali_du_lich', 10, y=.34, wd=440), w('CHUYẾN QUỐC TẾ', 10, size=120, y=.58, hl=['QUỐC', 'TẾ']),
         big('CHƯA CÓ MỐC', 10, y=.72, size=160, c='white', dt=1.2)], RED))
A(P(11, 'p02_cong_truong_san_bay', [w('DỰ ÁN THÀNH PHẦN 3', 11, size=110, y=.22, maxw=980, hl=['3']),
                                    w('KHÔNG KỊP XONG NĂM 2026', 11, size=104, y=.36, dt=1.8, maxw=980, hl=['KHÔNG', 'KỊP'])], PURC, .24))
A(G(12, [w('PHẦN LÕI CỦA SÂN BAY', 12, size=104, y=.18, maxw=980), w('ĐƯỜNG BĂNG · NHÀ GA · GA HÀNG HÓA', 12, size=84, y=.3, dt=1.0, maxw=980),
         big('HƠN 99.000 TỶ', 12, y=.46, size=150, dt=2.6), cut('c04_mu_bao_ho_ban_ve', 12, y=.74, wd=460, dt=1.6)], GOLD))
A(G(13, [cut('c01_thap_dieu_khien', 13, y=.3, wd=360), w('NHÀ GA · HỆ THỐNG QUẢN LÝ', 13, size=96, y=.54, maxw=980),
         big('THÁNG 6/2027', 13, y=.67, size=160, dt=1.4), w('XONG HOẶC CHẠY THỬ XONG', 13, size=90, y=.8, dt=2.8, maxw=980)], BLUE))
A(G(14, [w('ĐIỀU ĐÁNG CHÚ Ý', 14, size=130, y=.38, hl=['ĐÁNG', 'CHÚ', 'Ý']),
         w('KHÔNG NẰM Ở CHẬM TIẾN ĐỘ', 14, size=104, y=.55, dt=0.8, maxw=980, strike=['CHẬM', 'TIẾN', 'ĐỘ'])], GOLD))
A(G(15, [w('MÀ Ở CHỖ', 15, size=110, y=.34), w('HÃNG BAY', 15, size=150, y=.5, dt=0.5, hl=['HÃNG', 'BAY']),
         w('CHƯA MUỐN SANG SỚM', 15, size=120, y=.65, dt=1.4)], GOLD))
A(P(16, 'p11_san_bay_dong_khach', [big('34 HÃNG QUỐC TẾ', 16, y=.24, size=120), w('MUỐN CHUYỂN TỪ MÙA ĐÔNG', 16, size=96, y=.38, dt=1.6, maxw=980),
                                   w('2027 – 2028 HOẶC MUỘN HƠN', 16, size=96, y=.49, dt=2.8, maxw=980, hl=['MUỘN', 'HƠN'])], BLUEC, .26))
A(G(17, [big('3 HÃNG NỘI ĐỊA', 17, y=.3, size=130), w('CŨNG ĐỀ NGHỊ LÙI', 17, size=120, y=.46, dt=1.0, hl=['LÙI']),
         w('SANG SAU NĂM 2026', 17, size=110, y=.58, dt=2.0), cut('c07_vali_du_lich', 17, y=.8, wd=300, dt=1.4)], BLUE))
A(G(18, [w('NHU CẦU THẬT', 18, size=150, y=.4, hl=['THẬT']), w('CHƯA SẴN SÀNG', 18, size=140, y=.56, dt=0.9)], GOLD))
A(G(19, [cut('c02_dong_ho_bao_thuc', 19, y=.34, wd=440), w('MỤC TIÊU BAN ĐẦU', 19, size=120, y=.58),
         big('CHẬM NHẤT 2025', 19, y=.72, size=140, c='white', dt=1.6)], RED))
A(G(20, [bars(20, [12, 24, 34], ['gray', 'yellow', 'red'], ['GỐC', 'KẾ HOẠCH', 'ĐỀ XUẤT'], ['2025', '12/2026', '10/2027'], bw=240),
         big('MỐC KHAI THÁC', 20, y=.14, size=120, c='white', dt=0.4)], RED))
A(SAT(21, *LT, [w('GÓC NHÌN CỦA MÌNH', 21, size=110, y=.22, hl=['GÓC', 'NHÌN']), w('SÂN BAY CHẮC CHẮN SẼ CHẠY', 21, size=100, y=.36, dt=1.2, maxw=980),
                w('KHI NÀO · BAO NHIÊU CHUYẾN?', 21, size=100, y=.5, dt=3.0, maxw=980, hl=['KHI', 'NÀO'])], PURC, .28, z0=12, z1=16))
A(G(22, [w('KẾ HOẠCH CŨ · GIAI ĐOẠN ĐẦU', 22, size=96, y=.2, maxw=980), big('20 – 30 CHUYẾN', 22, y=.34, size=120, dt=1.0),
         w('MỖI NGÀY', 22, size=110, y=.46, dt=1.8), w('CÔNG SUẤT 25 TRIỆU KHÁCH/NĂM', 22, size=88, y=.6, dt=3.4, maxw=980, hl=['25', 'TRIỆU']),
         cut('c10_may_bay_trang', 22, y=.8, wd=380, dt=2.4)], BLUE))
A(G(23, [w('GIỮA 2027 CHẠY THỬ ĐÚNG HẸN', 23, size=96, y=.3, maxw=980, hl=['ĐÚNG', 'HẸN']), w('MỐC THÁNG 10 CÓ CƠ SỞ', 23, size=110, y=.45, dt=1.8, maxw=980),
         cut('c08_mui_ten_xanh', 23, y=.72, wd=300, base=C2, dt=1.0)], GREEN))
A(G(24, [cut('c07_mui_ten_do', 24, y=.3, wd=400, base=C14), w('CHẠY THỬ TIẾP TỤC TRỄ', 24, size=104, y=.56, maxw=980, hl=['TRỄ']),
         w('CHỜ THÊM MỘT MÙA BAY', 24, size=110, y=.7, dt=1.6, maxw=980)], RED))
# --- 02 ĐẤT QUANH SÂN BAY
A(G(25, [big('02', 25, y=.3, size=260), w('ĐẤT QUANH SÂN BAY', 25, size=140, y=.56, maxw=960, hl=['ĐẤT'])], PUR))
A(P(26, 'p04_bien_ban_dat', [w('GẦN SÂN BAY', 26, size=140, y=.22, hl=['SÂN', 'BAY']),
                             w('CÂU CHÀO HÀNG QUEN THUỘC NHẤT', 26, size=92, y=.36, dt=1.6, maxw=980)], PURC, .26))
A(P(27, 'p06_cao_toc', [w('GIAO THÔNG ĐƯỢC ĐẨY NHANH', 27, size=100, y=.22, maxw=980, hl=['ĐẨY', 'NHANH']),
                        w('ĐỂ KỊP MỐC KHAI THÁC', 27, size=104, y=.36, dt=1.6, maxw=980)], TEALC, .24))
A(G(28, [art(28, 'Cao tốc Biên Hòa – Vũng Tàu thông toàn tuyến từ tháng 5; Bến Lức – Long Thành thông toàn tuyến từ 30/9/2026',
             'Thị trường Tài chính Tiền tệ 11/11/2026', ['Kết nối sân bay, khu công nghiệp và cảng Cái Mép.']),
         cut('c08_cau_vuot_mo_hinh', 28, y=.8, wd=560, dt=1.6)], TEAL))
A(SAT(29, *LTTOWN, [w('ĐỒNG NAI THU HỒI', 29, size=110, y=.22), big('1.164,5 HA', 29, y=.37, size=180, dt=1.0),
                    w('TẠO QUỸ ĐẤT ĐẤU GIÁ', 29, size=104, y=.52, dt=2.4, hl=['ĐẤU', 'GIÁ'])], PURC, .26, z0=11, z1=15))
A(G(30, [w('ĐIỀU ĐÁNG CHÚ Ý', 30, size=130, y=.38, hl=['ĐÁNG', 'CHÚ', 'Ý']),
         w('KHÔNG NẰM Ở GIẢM GIÁ NGAY', 30, size=104, y=.55, dt=0.8, maxw=980, strike=['GIẢM', 'GIÁ', 'NGAY'])], GOLD))
A(G(31, [w('KỲ VỌNG SÂN BAY', 31, size=130, y=.28, hl=['KỲ', 'VỌNG']), w('ĐÃ VÀO GIÁ TỪ TRƯỚC', 31, size=120, y=.43, dt=1.4, maxw=980, hl=['VÀO', 'GIÁ']),
         cut('c03_coc_moc_dat', 31, y=.72, wd=400, dt=0.8)], GOLD))
A(G(32, [w('MUA SỚM · TIỀN NHÀN RỖI', 32, size=104, y=.3, maxw=980, hl=['NHÀN', 'RỖI']), big('ÍT ẢNH HƯỞNG', 32, y=.47, size=160, dt=1.6),
         cut('c07_phong_bi_coc', 32, y=.74, wd=380, base=C6, dt=1.0)], TEAL))
A(P(33, 'p08_xem_ban_do_dat', [w('NGƯỜI KHÓ NHẤT', 33, size=120, y=.22, hl=['KHÓ']),
                               w('VAY ĐỂ MUA · CHỜ BÁN DỊP MỞ CỬA', 33, size=88, y=.36, dt=1.4, maxw=980, hl=['VAY'])], PURC, .26))
A(G(34, [w('THỬ TÍNH NHANH', 34, size=140, y=.32, hl=['TÍNH']), cut('c09_may_tinh_xu', 34, y=.62, wd=520, dt=0.3)], GOLD))
A(G(35, [w('VAY ĐỦ', 35, size=120, y=.24), big('2 TỶ ĐỒNG', 35, y=.4, size=200, dt=0.6),
         w('MUA LÔ ĐẤT GIÁ 2 TỶ', 35, size=104, y=.56, dt=1.8, maxw=980), cut('c03_coc_moc_dat', 35, y=.78, wd=300, dt=1.2)], GOLD))
A(G(36, [art(36, 'Lãi vay mua nhà đất phổ biến khoảng 9–12%/năm sau ưu đãi, thả nổi có nơi 13–16%',
             'DKRA, TCBS · 12/2026', ['Gói ưu đãi ban đầu thấp hơn, chỉ kéo dài vài tháng đến vài năm.']),
         cut('c05_chia_khoa_may_tinh', 36, y=.8, wd=440, base=C21, dt=1.6)], BLUE))
A(G(37, [w('GIẢ ĐỊNH LÃI 10%/NĂM', 37, size=110, y=.26, maxw=980, hl=['10%']), big('≈ 16,7 TRIỆU', 37, y=.42, size=170, dt=1.2),
         w('TIỀN LÃI MỖI THÁNG', 37, size=110, y=.57, dt=2.4)], GOLD))
A(G(38, [w('10 THÁNG CHỜ THÊM', 38, size=120, y=.24, hl=['10', 'THÁNG']), big('≈ 167 TRIỆU', 38, y=.4, size=190, c='white', dt=1.0),
         w('CHƯA TÍNH TRẢ GỐC', 38, size=100, y=.55, dt=2.4), cut('c06_dong_ho_cat', 38, y=.78, wd=300, dt=1.6)], RED))
A(G(39, [w('LÔ ĐẤT PHẢI TĂNG', 39, size=120, y=.26), big('HƠN 8%', 39, y=.43, size=240, dt=0.8),
         w('CHỈ ĐỂ BÙ PHẦN LÃI', 39, size=110, y=.6, dt=2.0, hl=['BÙ'])], RED))
A(P(40, 'p05_nha_pho_dong_cua', [w('CHI PHÍ CHỜ ĐỢI', 40, size=130, y=.22, hl=['CHỜ', 'ĐỢI']),
                                 w('HIẾM KHI CÓ TRONG TỜ RƠI', 40, size=100, y=.36, dt=1.4, maxw=980, strike=['TỜ', 'RƠI'])], PURC, .26))
A(G(41, [w('GIÁ TRỊ CỦA ĐẤT', 41, size=130, y=.36, hl=['GIÁ', 'TRỊ']),
         w('KHÔNG ĐẾN TỪ NGÀY CẮT BĂNG', 41, size=100, y=.52, dt=1.0, maxw=980, strike=['CẮT', 'BĂNG'])], PUR))
A(P(42, 'p03_dat_nen_trong', [w('MÀ TỪ', 42, size=110, y=.2), w('ĐƯỜNG ĐI · VIỆC LÀM · DÂN CƯ THẬT', 42, size=88, y=.32, dt=0.8, maxw=980, hl=['DÂN', 'CƯ', 'THẬT'])], PURC, .26))
A(G(43, [cut('c05_ban_do_ghim', 43, y=.3, wd=460), w('XA HƠN NHƯNG KẾT NỐI TỐT', 43, size=100, y=.54, maxw=980, hl=['KẾT', 'NỐI']),
         w('CÓ THỂ HƠN SÁT HÀNG RÀO', 43, size=100, y=.67, dt=2.6, maxw=980)], PUR))
A(SAT(44, *NHONTRACH, [w('GÓC NHÌN CỦA MÌNH', 44, size=110, y=.22, hl=['GÓC', 'NHÌN']), w('KHÓ CÓ SÓNG TĂNG NHANH', 44, size=104, y=.36, dt=1.2, maxw=980),
                       w('CHỈ NHỜ TIN SÂN BAY', 44, size=104, y=.49, dt=2.6, maxw=980, strike=['TIN'])], PURC, .28, z0=11, z1=15))
A(G(45, [w('NGƯỜI DÙNG ĐÒN BẨY PHẢI BÁN', 45, size=96, y=.2, maxw=980, hl=['ĐÒN', 'BẨY']), w('ĐẤT NỀN XA · CHƯA HẠ TẦNG', 45, size=96, y=.33, dt=2.0, maxw=980),
         w('CHỊU SỨC ÉP NHẤT', 45, size=120, y=.47, dt=3.2, hl=['SỨC', 'ÉP']), cut('c06_lo_dat_co', 45, y=.74, wd=440, base=C6, dt=1.0)], RED))
A(G(46, [w('ĐƯỜNG XONG ĐÚNG HẸN', 46, size=110, y=.22, maxw=980, hl=['ĐÚNG', 'HẸN']), w('KHU CÓ DÂN · CÓ KHU CÔNG NGHIỆP', 46, size=90, y=.35, dt=1.8, maxw=980),
         w('GIỮ GIÁ TỐT HƠN', 46, size=120, y=.49, dt=3.4, hl=['GIỮ', 'GIÁ']), cut('c08_cau_vuot_mo_hinh', 46, y=.74, wd=440, dt=1.0)], GREEN))
A(P(47, 'p03_xem_nha', [w('MUA ĐỂ Ở', 47, size=140, y=.22, hl=['Ở']),
                        w('THÊM THỜI GIAN XEM KỸ · MẶC CẢ', 47, size=88, y=.36, dt=1.4, maxw=980, hl=['MẶC', 'CẢ'])], TEALC, .24, base=C6))
# --- 03 CHỨNG KHOÁN
A(G(48, [big('03', 48, y=.3, size=260), w('CHỨNG KHOÁN', 48, size=160, y=.56, hl=['CHỨNG', 'KHOÁN'])], GREEN))
A(SAT(49, *HOSE, [w('PHIÊN 22/12 · ĐÁY TRONG PHIÊN', 49, size=90, y=.22, maxw=980), big('≈ 1.594', 49, y=.38, size=220, c='white', dt=1.2),
                  w('THỦNG MỐC 1.600', 49, size=110, y=.54, dt=2.6, hl=['THỦNG'])], REDC, .28, z0=12, z1=16))
A(G(50, [w('SAU 14 GIỜ', 50, size=120, y=.24), big('CHỮ V', 50, y=.42, size=240, dt=0.8),
         w('LỰC MUA BẮT ĐÁY', 50, size=110, y=.6, dt=1.8, hl=['BẮT', 'ĐÁY']), cut('c08_mui_ten_xanh', 50, y=.8, wd=260, base=C2, dt=1.2)], GREEN))
A(G(51, [art(51, 'VN-Index tăng 0,93 điểm lên 1.619,59 điểm, chấm dứt chuỗi 5 phiên giảm liên tiếp',
             'Phiên 22/12/2026 · VietnamPlus, CafeF, TBTCO', ['Có lúc xuống dưới 1.595 điểm, hồi khoảng 25 điểm từ đáy.']),
         cut('c07_kinh_lup_bieu_do', 51, y=.8, wd=420, base=C8, dt=1.6)], GREEN))
A(G(52, [bars(52, [765, 362], ['red', 'green'], ['PHIÊN 21/12', 'PHIÊN 22/12'], ['BÁN ≈ 765', 'MUA ≈ 362']),
         big('KHỐI NGOẠI · TỶ ĐỒNG', 52, y=.14, size=110, c='white', dt=0.4)], GREEN))
A(P(53, 'p10_xem_app_chung_khoan', [w('DẪN DẮT NHỊP HỒI', 53, size=110, y=.22, hl=['DẪN', 'DẮT']),
                                    w('CHỨNG KHOÁN · CÔNG NGHỆ', 53, size=104, y=.36, dt=1.2, maxw=980)], GREENC, .24))
A(G(54, [bars(54, [142, 164], ['green', 'red'], ['MÃ TĂNG', 'MÃ GIẢM'], ['142', '164']),
         big('ĐỘ RỘNG HOSE', 54, y=.14, size=130, c='white', dt=0.4)], RED))
A(G(55, [w('GIÁ TRỊ GIAO DỊCH HOSE', 55, size=100, y=.26, maxw=980), big('≈ 14.600 TỶ', 55, y=.42, size=170, dt=0.8),
         w('DƯỚI TRUNG BÌNH 20 PHIÊN', 55, size=100, y=.58, dt=2.2, maxw=980, hl=['DƯỚI'])], BLUE))
A(G(56, [w('ĐIỀU ĐÁNG CHÚ Ý', 56, size=130, y=.38, hl=['ĐÁNG', 'CHÚ', 'Ý']),
         w('KHÔNG NẰM Ở 0,93 ĐIỂM', 56, size=110, y=.55, dt=0.6, maxw=980, strike=['0,93', 'ĐIỂM'])], GOLD))
A(G(57, [w('MỐC 1.600 ĐÃ ĐƯỢC THỬ', 57, size=110, y=.36, maxw=980, hl=['1.600']), w('VÀ CÓ NGƯỜI MUA Ở ĐÓ', 57, size=120, y=.52, dt=1.6, maxw=980, hl=['MUA'])], GOLD))
A(P(58, 'p08_nha_dau_tu_lo', [w('THANH KHOẢN THẤP', 58, size=120, y=.22, hl=['THẤP']),
                              w('TIỀN LỚN CÒN ĐỨNG NGOÀI', 58, size=104, y=.36, dt=1.4, maxw=980)], BLUEC, .26, base=C22))
A(SAT(59, *HOSE, [w('GÓC NHÌN CỦA MÌNH', 59, size=110, y=.2, hl=['GÓC', 'NHÌN']), w('GIỮ 1.600 · NGOẠI KHÔNG BÁN MẠNH', 59, size=88, y=.33, dt=1.4, maxw=980),
                  big('1.630 – 1.650', 59, y=.5, size=150, dt=3.4)], GREENC, .28, z0=13, z1=16))
A(G(60, [cut('c07_mui_ten_do', 60, y=.3, wd=400, base=C14), w('THỦNG 1.600 · THANH KHOẢN LỚN', 60, size=92, y=.56, maxw=980, hl=['THỦNG']),
         w('ĐIỀU CHỈNH CÓ THỂ SANG 2027', 60, size=96, y=.7, dt=2.0, maxw=980, hl=['2027'])], RED))
A(G(61, [cut('c10_may_bay_trang', 61, y=.3, wd=500), w('CỔ PHIẾU GẮN SÂN BAY · ĐẤT ĐỒNG NAI', 61, size=84, y=.52, maxw=980),
         w('KỲ VỌNG NGẮN HẠN HẠ NHIỆT', 61, size=100, y=.66, dt=2.6, maxw=980, hl=['HẠ', 'NHIỆT'])], PUR))
# --- KẾT
A(P(62, 'p12_gia_dinh_tinh_toan', [w('NHÀ ĐẦU TƯ NHỎ', 62, size=130, y=.4), w('NÊN NHÌN THẾ NÀO?', 62, size=130, y=.54, dt=0.8, hl=['THẾ', 'NÀO?'])], TEALC, .24))
A(G(63, [big('1', 63, y=.2, size=220), w('ĐỪNG MUA CÂU CHUYỆN HẠ TẦNG', 63, size=96, y=.4, maxw=920, dt=0.3),
         w('BẰNG TIỀN VAY NGẮN HẠN', 63, size=100, y=.52, dt=1.8, maxw=980, strike=['VAY']), cut('c02_dong_ho_bao_thuc', 63, y=.76, wd=340, dt=1.0)], TEAL))
A(G(64, [big('2', 64, y=.2, size=220), w('TÍNH CHI PHÍ CHỜ ĐỢI', 64, size=110, y=.4, maxw=920, dt=0.3, hl=['CHỜ', 'ĐỢI']),
         w('TRƯỚC KHI TÍNH LỢI NHUẬN', 64, size=100, y=.53, dt=2.4, maxw=980), cut('c06_dong_ho_cat', 64, y=.77, wd=300, dt=1.0)], TEAL))
A(G(65, [big('3', 65, y=.2, size=220), w('GIỮ TIỀN MẶT HỢP LÝ', 65, size=110, y=.4, maxw=920, dt=0.3, hl=['TIỀN', 'MẶT']),
         w('KHÔNG VAY THÊM ĐỂ BẮT ĐÁY', 65, size=100, y=.53, dt=2.0, maxw=980, strike=['VAY', 'THÊM']), cut('c06_heo_dat', 65, y=.77, wd=340, base=C8, dt=1.0)], TEAL))
A(SAT(66, *LT, [w('LONG THÀNH LÙI 10 THÁNG', 66, size=104, y=.26, maxw=980, hl=['10', 'THÁNG']),
                w('TIN XẤU HAY CƠ HỘI MUA RẺ?', 66, size=100, y=.4, dt=2.0, maxw=980, hl=['MUA', 'RẺ?'])], PURC, .28, z0=11, z1=15))
A(G(67, [w('BÌNH LUẬN CHO MÌNH BIẾT NHÉ', 67, size=110, y=.5, maxw=940, hl=['BÌNH', 'LUẬN']), cut('c10_may_bay_trang', 67, y=.76, wd=460, dt=0.4)], PUR))
A(G(68, [w('CHIA SẺ GÓC NHÌN', 68, size=110, y=.44), w('KHÔNG PHẢI KHUYẾN NGHỊ ĐẦU TƯ', 68, size=90, y=.55, dt=1.0)], 'gray'))

thumb = dict(lines=[dict(t='LONG THÀNH', c='white', size=112),
                    dict(t='LÙI 10 THÁNG', c='red', size=104),
                    dict(t='CHỜ MẤT 167 TR?', c='yellow', size=80)],
             img=C + 'p02_cong_truong_san_bay.jpg', chip='Nhận định 23/12')
spec = dict(d, scenes=S, music_db=-30, tint='purple', thumb=thumb)
print(json.dumps(spec, ensure_ascii=False))
