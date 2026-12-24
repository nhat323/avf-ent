#!/usr/bin/env python3
"""Spec collage: Nhận định 24/12/2026 (thứ Năm) – lãi suất/ngân hàng: lãi tiền gửi bắt đầu hạ (6 ngân hàng, chỉ còn 3 nơi 7%),
liên ngân hàng qua đêm ~1,5% nhưng 3 tháng ~8,8%, hoán đổi 1 tỷ USD, tín dụng vượt huy động 1,06 triệu tỷ, lãi suất 2027,
chứng khoán 23/12 1.605,59. Mở kiểu B (lưới xanh + heo đất mũi tên xuống, big "1,5%")."""
import json, sys

d = json.load(open(sys.argv[1], encoding='utf-8'))
C = 'cp/nd241226/'
C23 = 'cp/nd231226/'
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
FED = (38.8929, -77.0457)       # Fed, tòa Eccles, Washington
S = []
A = S.append
# --- MỞ (B): lưới xanh + heo đất mũi tên xuống
o = G(None, [cut('c01_heo_dat_mui_ten', None, y=.33, wd=760, anim='pop', dt=-0.3),
             big('1,5%', None, y=.62, size=240, dt=-0.3),
             w('LÃI QUA ĐÊM', 0, size=110, y=.75, dt=0.6, hl=['QUA', 'ĐÊM']), w('LIÊN NGÂN HÀNG', 0, size=104, y=.84, dt=1.4)], BLUE)
o['at'] = 0
A(o)
A(G(1, [big('8,8%', 1, y=.34, size=240, c='white'), w('KỲ HẠN 3 THÁNG', 1, size=120, y=.54, dt=0.5, hl=['3', 'THÁNG']),
        cut('c10_dong_ho_cat', 1, y=.77, wd=300, base=C7, dt=0.8)], GOLD))
A(P(2, 'p01_bang_lai_suat', [big('6 NGÂN HÀNG', 2, y=.24, size=150), w('HẠ LÃI TIỀN GỬI', 2, size=120, y=.38, dt=1.0, hl=['HẠ'])], BLUEC, .26))
A(G(3, [w('LÃI TIẾT KIỆM', 3, size=130, y=.3), w('ĐÃ QUA ĐỈNH?', 3, size=150, y=.45, dt=0.8, hl=['QUA', 'ĐỈNH?']),
        cut('c07_cau_thang_xu_xuong', 3, y=.74, wd=540, dt=0.5)], TEAL))
A(P(4, 'p02_dien_thoai_ngan_hang', [w('GỬI DÀI', 4, size=140, y=.22, hl=['DÀI']), w('HAY GỬI NGẮN?', 4, size=130, y=.36, dt=0.9, hl=['NGẮN?'])], TEALC, .26))
A(SAT(5, *HOSE, [w('HÔM QUA · VN-INDEX', 5, size=100, y=.22), big('SÁT 1.600', 5, y=.38, size=180, c='white', dt=1.0)], REDC, .26, z0=12, z1=16))
A(G(6, [w('HÔM NAY · 4 CHUYỆN', 6, size=110, y=.16, hl=['4']),
        w('01 LÃI TIỀN GỬI', 6, size=100, y=.3, dt=0.8, hl=['01']), w('02 TIỀN LIÊN NGÂN HÀNG', 6, size=96, y=.41, dt=1.6, hl=['02']),
        w('03 LÃI SUẤT 2027', 6, size=100, y=.52, dt=2.4, hl=['03']), w('04 CHỨNG KHOÁN', 6, size=100, y=.63, dt=3.2, hl=['04']),
        cut('c04_bo_so_tiet_kiem', 6, y=.83, wd=340, dt=0.6)], 'gray'))
# --- 01 LÃI TIỀN GỬI
A(G(7, [big('01', 7, y=.3, size=260), w('LÃI TIỀN GỬI HẠ', 7, size=150, y=.56, maxw=960, hl=['HẠ'])], TEAL))
A(G(8, [art(8, 'Lãi suất tiết kiệm tháng 12/2026: chỉ còn 3 ngân hàng niêm yết 7%/năm kỳ hạn 12 tháng', 'VnEconomy · biểu lãi trực tuyến 33 ngân hàng ngày 21/12/2026',
            ['Kỳ hạn 12 tháng: 4,5–7%/năm. Kỳ hạn 6 tháng: 3,5–7%/năm.']), cut('c01_so_tiet_kiem', 8, y=.8, wd=420, base=C9, dt=1.6)], TEAL))
A(G(9, [bars(9, [5, 3], ['gray', 'red'], ['GIỮA T11', '21/12'], ['5 NGÂN HÀNG', '3 NGÂN HÀNG']),
        big('MỨC 7% · 12 THÁNG', 9, y=.14, size=110, c='white', dt=0.4)], BLUE))
A(G(10, [big('6 NGÂN HÀNG', 10, y=.3, size=150), w('HẠ LÃI SO VỚI GIỮA THÁNG 11', 10, size=90, y=.45, dt=1.0),
         cut('c03_phan_tram_xuong', 10, y=.72, wd=460, dt=0.8)], BLUE))
A(G(11, [w('CÓ NƠI GIẢM', 11, size=120, y=.24), big('-0,5 ĐIỂM', 11, y=.4, size=190, c='white', dt=0.6),
         w('12 THÁNG CÒN 6,5%', 11, size=110, y=.56, dt=1.8, hl=['6,5%'])], RED))
A(G(12, [bars(12, [13, 6], ['yellow', 'blue'], ['THÁNG 6', 'THÁNG 11'], ['6,3%', '5,6%']),
         big('BÌNH QUÂN 12 THÁNG', 12, y=.14, size=100, c='white', dt=0.4)], BLUE))
A(G(13, [w('ĐIỀU ĐÁNG CHÚ Ý', 13, size=130, y=.38, hl=['ĐÁNG', 'CHÚ', 'Ý']),
         w('KHÔNG NẰM Ở CON SỐ NIÊM YẾT', 13, size=100, y=.55, dt=0.8, maxw=980, strike=['NIÊM', 'YẾT'])], GOLD))
A(G(14, [w('MÀ Ở', 14, size=110, y=.34), w('PHẦN CỘNG THÊM', 14, size=150, y=.5, dt=0.4, hl=['CỘNG', 'THÊM']),
         cut('c03_hop_qua', 14, y=.76, wd=360, base=C9, dt=0.6)], GOLD))
A(P(15, 'p06_ky_so_tiet_kiem', [big('CỘNG 2 – 3 ĐIỂM', 15, y=.22, size=130),
                                w('KHÁCH MỚI · GỬI ONLINE · TRƯỚC 31/12', 15, size=80, y=.36, dt=1.6, maxw=980)], TEALC, .26))
A(G(16, [w('LÃI THỰC NHẬN', 16, size=120, y=.26), big('9 – 9,1%', 16, y=.44, size=200, dt=0.8),
         w('MỘT NĂM · CÓ ĐIỀU KIỆN', 16, size=104, y=.6, dt=2.0, hl=['ĐIỀU', 'KIỆN'])], TEAL))
A(G(17, [w('BẢNG NIÊM YẾT ĐANG HẠ', 17, size=110, y=.3, hl=['HẠ']), w('CUỘC ĐUA TIỀN GỬI', 17, size=120, y=.45, dt=1.4),
         w('CHƯA KẾT THÚC', 17, size=130, y=.58, dt=2.4, hl=['CHƯA'])], GOLD))
A(G(18, [cut('c05_kinh_lup_hop_dong', 18, y=.32, wd=520), w('TỪ BẢNG GIÁ CÔNG KHAI', 18, size=104, y=.6, strike=['CÔNG', 'KHAI']),
         w('SANG ƯU ĐÃI CÓ ĐIỀU KIỆN', 18, size=100, y=.72, dt=1.6, hl=['ĐIỀU', 'KIỆN'])], GOLD))
A(G(19, [w('THỬ TÍNH NHANH', 19, size=140, y=.28, hl=['TÍNH']), big('500 TRIỆU · 12 THÁNG', 19, y=.44, size=100, dt=0.6),
         cut('c09_may_tinh_xu', 19, y=.72, wd=460, base=C23, dt=0.4)], GOLD))
A(G(20, [w('LÃI 7%', 20, size=140, y=.28), big('≈ 35 TRIỆU', 20, y=.46, size=200, dt=0.6),
         cut('c06_heo_dat', 20, y=.76, wd=340, base=C8, dt=1.0)], TEAL))
A(G(21, [w('HẠ CÒN 6,5%', 21, size=140, y=.26, hl=['6,5%']), big('≈ 32,5 TRIỆU', 21, y=.44, size=180, c='white', dt=1.4),
         cut('c07_cau_thang_xu_xuong', 21, y=.74, wd=440, dt=1.0)], RED))
A(G(22, [bars(22, [5, 2.5], ['green', 'red'], ['LÃI 7%', 'LÃI 6,5%'], ['35 TR', '32,5 TR']),
         big('CHÊNH 2,5 TRIỆU', 22, y=.14, size=110, c='white', dt=0.4)], GOLD))
A(SAT(23, *NHNN, [w('GÓC NHÌN CỦA MÌNH', 23, size=110, y=.2, hl=['GÓC', 'NHÌN']), w('THÁNG 12 · THÁNG 1 THÊM NHIỀU NƠI HẠ', 23, size=84, y=.33, dt=1.2),
                  w('ĐỈNH LÃI TIỀN GỬI CÓ THỂ ĐÃ QUA', 23, size=88, y=.46, dt=3.0, hl=['ĐÃ', 'QUA'])], BLUEC, .28, z0=12, z1=16))
A(P(24, 'p09_cho_tet', [w('SÁT TẾT · THANH KHOẢN CĂNG', 24, size=100, y=.22, hl=['CĂNG']),
                        w('NGÂN HÀNG NHỎ CÓ THỂ TĂNG LẠI', 24, size=92, y=.36, dt=1.6)], REDC, .26))
# --- 02 TIỀN LIÊN NGÂN HÀNG
A(G(25, [big('02', 25, y=.3, size=260), w('TIỀN LIÊN NGÂN HÀNG', 25, size=130, y=.56, maxw=960, hl=['LIÊN'])], BLUE))
A(G(26, [art(26, 'Lãi suất liên ngân hàng giảm mạnh, qua đêm còn 2,16%/năm – thấp nhất từ đầu tháng 10/2026', 'CafeF, Thời báo Ngân hàng · tuần đến phiên 17/12/2026',
             ['Qua đêm giảm 2,95 điểm %; kỳ hạn 1 tuần còn 3,05%.']), cut('c02_ong_nuoc_tien', 26, y=.8, wd=460, dt=1.6)], BLUE))
A(P(27, 'p03_phong_giao_dich_tien_te', [w('NGÀY 18/12 · QUA ĐÊM', 27, size=110, y=.22), big('≈ 1,5%', 27, y=.38, size=200, dt=1.0)], BLUEC, .24))
A(G(28, [bars(28, [1.5, 8.4, 8.8], ['green', 'yellow', 'red'], ['QUA ĐÊM', '1 THÁNG', '3 THÁNG'], ['1,5%', '8,4%', '8,8%'], bw=240),
         big('LIÊN NGÂN HÀNG 18/12', 28, y=.14, size=100, c='white', dt=0.4)], RED))
A(G(29, [w('KHOẢNG CÁCH 3 THÁNG – QUA ĐÊM', 29, size=88, y=.24), big('3,7 LÊN 7,3', 29, y=.4, size=170, dt=1.2),
         w('ĐIỂM % · CHỈ NỬA THÁNG', 29, size=104, y=.56, dt=2.6, hl=['NỬA', 'THÁNG'])], RED))
A(G(30, [w('TIỀN VÀI NGÀY · RẺ', 30, size=120, y=.3, hl=['RẺ']), w('TIỀN VÀI THÁNG · RẤT ĐẮT', 30, size=110, y=.46, dt=1.6, hl=['ĐẮT']),
         cut('c10_dong_ho_cat', 30, y=.74, wd=300, base=C7, dt=0.8)], GOLD))
A(SAT(31, *NHNN, [w('ĐIỀU ĐÁNG CHÚ Ý', 31, size=120, y=.22, hl=['ĐÁNG', 'CHÚ', 'Ý']), w('CÁCH NGÂN HÀNG NHÀ NƯỚC', 31, size=100, y=.36, dt=1.0),
                  w('ĐƯA TIỀN VÀO HỆ THỐNG', 31, size=100, y=.48, dt=2.2, hl=['ĐƯA', 'TIỀN'])], BLUEC, .28, z0=12, z1=16))
A(G(32, [w('16/12 · HOÁN ĐỔI NGOẠI TỆ', 32, size=100, y=.22), big('1 TỶ USD', 32, y=.38, size=190, dt=1.0),
         w('KỲ HẠN 63 NGÀY', 32, size=110, y=.54, dt=2.2, hl=['63']), cut('c08_cuon_tien_vnd', 32, y=.77, wd=420, base=C22, dt=1.4)], BLUE))
A(G(33, [big('≈ 24.465 TỶ', 33, y=.3, size=170), w('NẾU KHỚP HẾT', 33, size=110, y=.46, dt=0.8),
         w('ĐỢT THỨ 3 TRONG HƠN 1 THÁNG', 33, size=92, y=.58, dt=2.2, hl=['3']), cut('c07_voi_nuoc_xu', 33, y=.8, wd=320, base=C21, dt=1.4)], TEAL))
A(G(34, [w('THỊ TRƯỜNG MỞ · CÙNG TUẦN', 34, size=100, y=.24), big('HÚT RÒNG', 34, y=.4, size=180, c='white', dt=1.0),
         w('≈ 15.169 TỶ', 34, size=130, y=.56, dt=2.0, hl=['15.169'])], RED))
A(G(35, [w('BƠM KỲ HẠN DÀI', 35, size=130, y=.32, hl=['DÀI']), w('RÚT BỚT TIỀN NGẮN HẠN', 35, size=110, y=.48, dt=1.6, hl=['RÚT']),
         cut('c02_ong_nuoc_tien', 35, y=.74, wd=420, dt=0.6)], BLUE))
A(G(36, [w('GỐC RỄ', 36, size=150, y=.38, hl=['GỐC', 'RỄ']), w('VẪN LÀ TÍN DỤNG', 36, size=130, y=.54, dt=0.8)], GOLD))
A(G(37, [art(37, 'Dư nợ tín dụng 21,1 triệu tỷ đồng, tăng 14,7%; huy động 20,04 triệu tỷ, tăng 14,1%', 'SHS Research qua Báo Pháp luật VN · số liệu đến 30/11/2026',
             ['So với cuối năm 2025.']), cut('c08_bao_tien_lon', 37, y=.8, wd=420, dt=1.6)], GOLD))
A(G(38, [bars(38, [1.7, 1.1], ['red', 'blue'], ['TÍN DỤNG', 'HUY ĐỘNG'], ['+14,7%', '+14,1%']),
         big('SO VỚI CUỐI 2025', 38, y=.14, size=110, c='white', dt=0.4)], BLUE))
A(G(39, [w('CHO VAY VƯỢT HUY ĐỘNG', 39, size=110, y=.26), big('≈ 1,06 TRIỆU TỶ', 39, y=.42, size=150, dt=1.0),
         cut('c08_bao_tien_lon', 39, y=.72, wd=400, dt=0.6)], RED))
A(P(40, 'p04_may_dem_tien', [w('CẦN TIỀN DÀI HẠN', 40, size=120, y=.22, hl=['DÀI', 'HẠN']),
                             w('KHÓ HẠ LÃI QUÁ NHANH', 40, size=110, y=.36, dt=1.4)], GOLDC, .24))
A(SAT(41, *NHNN, [w('GÓC NHÌN CỦA MÌNH', 41, size=110, y=.2, hl=['GÓC', 'NHÌN']), w('KỲ HẠN 1 – 3 THÁNG HẠ THEO', 41, size=92, y=.33, dt=1.2),
                  w('LÃI TIỀN GỬI CÒN DƯ ĐỊA GIẢM', 41, size=92, y=.46, dt=3.0, hl=['GIẢM'])], BLUEC, .28, z0=13, z1=16))
A(P(42, 'p10_vay_mua_nha', [w('KỲ HẠN DÀI VẪN ≈ 8%', 42, size=110, y=.22, hl=['8%']),
                            w('LÃI VAY KHÓ GIẢM NỬA ĐẦU 2027', 42, size=90, y=.36, dt=1.8, hl=['KHÓ', 'GIẢM'])], PURC, .26))
# --- 03 LÃI SUẤT 2027
A(G(43, [big('03', 43, y=.3, size=260), w('LÃI SUẤT 2027', 43, size=150, y=.56, maxw=960, hl=['2027'])], BLUE))
A(G(44, [w('TIỀN GỬI DÂN CƯ · CUỐI THÁNG 9', 44, size=84, y=.22), big('≈ 11,6 TRIỆU TỶ', 44, y=.38, size=150, dt=1.0),
         w('TĂNG HƠN 1 TRIỆU TỶ · 9 THÁNG', 44, size=88, y=.54, dt=2.6, hl=['1', 'TRIỆU']), cut('c01_so_tiet_kiem', 44, y=.78, wd=360, base=C9, dt=1.6)], TEAL))
A(P(45, 'p01_phong_vip_ngan_hang', [w('KHÓ GIẢM SÂU', 45, size=140, y=.22, hl=['KHÓ']),
                                    w('NHU CẦU TÍN DỤNG VẪN LỚN', 45, size=100, y=.36, dt=1.4)], BLUEC, .26, base=C9))
A(G(46, [w('CAO NỬA ĐẦU 2027', 46, size=120, y=.3), w('HẠ NHIỆT TỪ GIỮA NĂM', 46, size=120, y=.46, dt=1.8, hl=['HẠ', 'NHIỆT']),
         cut('c08_dong_ho_treo', 46, y=.74, wd=340, base=C14, dt=1.0)], BLUE))
A(SAT(47, *FED, [w('RỦI RO BÊN NGOÀI · FED', 47, size=100, y=.22), big('≈ 4,6%', 47, y=.38, size=200, c='white', dt=1.2),
                 w('DỰ BÁO GIỮA 2027', 47, size=110, y=.54, dt=2.4, hl=['2027'])], BLUEC, .28, z0=11, z1=16))
A(G(48, [w('ĐIỀU ĐÁNG CHÚ Ý', 48, size=130, y=.38, hl=['ĐÁNG', 'CHÚ', 'Ý']),
         w('LỰA CHỌN', 48, size=120, y=.54, dt=0.8), w('CỦA NGƯỜI GỬI TIỀN', 48, size=110, y=.64, dt=1.4, hl=['NGƯỜI', 'GỬI'])], GOLD))
A(G(49, [w('GỬI NGẮN', 49, size=150, y=.26, hl=['NGẮN']), w('LINH HOẠT', 49, size=120, y=.4, dt=0.6),
         w('RỦI RO TÁI TỤC LÃI THẤP HƠN', 49, size=90, y=.54, dt=1.8, strike=['THẤP', 'HƠN']), cut('c10_dong_ho_cat', 49, y=.78, wd=280, base=C7, dt=1.0)], TEAL))
A(G(50, [w('GỬI DÀI', 50, size=150, y=.26, hl=['DÀI']), w('GIỮ MỨC LÃI HIỆN TẠI', 50, size=110, y=.4, dt=0.6),
         w('RÚT TRƯỚC HẠN · LÃI KHÔNG KỲ HẠN', 50, size=84, y=.54, dt=2.0, strike=['RÚT']), cut('c05_o_khoa_xich', 50, y=.78, wd=320, base=C9, dt=1.0)], BLUE))
A(P(51, 'p12_bon_so_ky_han', [w('GÓC NHÌN CỦA MÌNH', 51, size=110, y=.2, hl=['GÓC', 'NHÌN']), w('CHIA NHIỀU SỔ', 51, size=130, y=.33, dt=1.4, hl=['NHIỀU', 'SỔ']),
                              w('MỘT PHẦN KỲ HẠN DÀI', 51, size=110, y=.46, dt=3.0)], TEALC, .26))
A(G(52, [cut('c04_bo_so_tiet_kiem', 52, y=.32, wd=560), w('PHẦN CÒN LẠI · KỲ HẠN NGẮN', 52, size=96, y=.58),
         w('LINH HOẠT SAU TẾT', 52, size=110, y=.7, dt=1.6, hl=['SAU', 'TẾT'])], TEAL))
A(P(53, 'p06_ky_hop_dong_vay', [w('VAY LÃI THẢ NỔI', 53, size=120, y=.22, hl=['THẢ', 'NỔI']),
                                w('ĐỪNG CHỜ LÃI VAY GIẢM NGAY', 53, size=96, y=.36, dt=1.6, strike=['GIẢM', 'NGAY'])], PURC, .26, base=C21))
# --- 04 CHỨNG KHOÁN
A(G(54, [big('04', 54, y=.3, size=260), w('CHỨNG KHOÁN', 54, size=160, y=.56, hl=['CHỨNG', 'KHOÁN'])], GREEN))
A(SAT(55, *HOSE, [w('PHIÊN 23/12', 55, size=110, y=.22), big('1.605,59', 55, y=.38, size=200, c='white', dt=1.0),
                  w('-14 ĐIỂM · -0,86%', 55, size=110, y=.54, dt=2.4, hl=['-14', 'ĐIỂM'])], REDC, .28, z0=12, z1=16))
A(G(56, [art(56, 'VN-Index lùi sát mốc 1.600 điểm, khối ngoại quay lại bán ròng', 'Phiên 23/12/2026 · Báo Tin tức (TTXVN), TBTCO, Báo Đầu tư',
             ['Bất động sản, năng lượng giảm mạnh; có lúc xuyên thủng 1.600.']), cut('c07_mui_ten_do', 56, y=.8, wd=380, base=C14, dt=1.6)], RED))
A(G(57, [w('GIÁ TRỊ GIAO DỊCH', 57, size=120, y=.28), big('≈ -25%', 57, y=.44, size=210, dt=0.8),
         w('SO VỚI PHIÊN TRƯỚC', 57, size=110, y=.6, dt=1.8)], BLUE))
A(P(58, 'p07_san_chung_khoan_vang', [w('KHỐI NGOẠI BÁN RÒNG', 58, size=110, y=.22), big('≈ 230 TỶ', 58, y=.36, size=170, dt=1.2),
                                     w('TẬP TRUNG CỔ PHIẾU NGÂN HÀNG', 58, size=90, y=.5, dt=2.6)], REDC, .26))
A(G(59, [bars(59, [284, 106], ['gray', 'red'], ['31/12/2025', '23/12/2026'], ['1.784,49', '1.605,59']),
         big('≈ -10% TỪ ĐẦU NĂM', 59, y=.14, size=100, c='white', dt=0.4)], RED))
A(G(60, [w('ĐIỀU ĐÁNG CHÚ Ý', 60, size=130, y=.38, hl=['ĐÁNG', 'CHÚ', 'Ý']),
         w('KHÔNG NẰM Ở 14 ĐIỂM', 60, size=110, y=.55, dt=0.6, maxw=980, strike=['14', 'ĐIỂM'])], GOLD))
A(P(61, 'p08_nguoi_dung_ngoai', [w('TIỀN LIÊN NGÂN HÀNG RẺ ĐI', 61, size=100, y=.22, hl=['RẺ']),
                                 w('NHƯNG CHƯA CHẢY SANG CỔ PHIẾU', 61, size=92, y=.36, dt=1.8),
                                 cut('c06_ong_nhom', 61, y=.74, wd=420, dt=1.0)], BLUEC, .26))
A(SAT(62, *HOSE, [w('GÓC NHÌN CỦA MÌNH', 62, size=110, y=.2, hl=['GÓC', 'NHÌN']), w('GIỮ 1.594 – 1.600 · THANH KHOẢN TĂNG', 62, size=84, y=.33, dt=1.4),
                  w('NHỊP HỒI CÓ THỂ VỀ', 62, size=104, y=.47, dt=3.0, hl=['HỒI'])], GREENC, .28, z0=13, z1=16))
o = G(62, [big('1.630 – 1.650', None, y=.4, size=160, dt=0.1), w('KỊCH BẢN CÓ ĐIỀU KIỆN', None, size=104, y=.56, dt=0.8),
           cut('c08_mui_ten_xanh', None, y=.76, wd=280, base=C2, dt=0.4)], GREEN)
o['dt'] = 4.4
A(o)
A(G(63, [cut('c07_mui_ten_do', 63, y=.3, wd=400, base=C14), w('THỦNG VÙNG NÀY', 63, size=120, y=.54, hl=['THỦNG']), w('THANH KHOẢN LỚN', 63, size=110, y=.63, dt=1.0),
         w('ĐIỀU CHỈNH CÓ THỂ SANG 2027', 63, size=96, y=.73, dt=2.2, hl=['2027'])], RED))
# --- KẾT
A(P(64, 'p05_gia_dinh_tet_ngan_sach', [w('NHÀ ĐẦU TƯ NHỎ', 64, size=130, y=.4), w('NÊN NHÌN THẾ NÀO?', 64, size=130, y=.54, dt=0.8, hl=['THẾ', 'NÀO?'])], TEALC, .24))
A(G(65, [big('1', 65, y=.2, size=220), w('ĐỌC KỸ ĐIỀU KIỆN', 65, size=120, y=.4, dt=0.3, hl=['ĐIỀU', 'KIỆN']),
         w('CỦA MỌI MỨC LÃI CỘNG THÊM', 65, size=96, y=.53, dt=2.0), cut('c05_kinh_lup_hop_dong', 65, y=.77, wd=380, dt=1.0)], TEAL))
A(G(66, [big('2', 66, y=.2, size=220), w('CHIA TIỀN', 66, size=130, y=.36, dt=0.3, hl=['CHIA']), w('THEO LÚC CẦN DÙNG', 66, size=110, y=.46, dt=1.0),
         w('ĐỪNG DỒN MỘT KỲ HẠN', 66, size=110, y=.57, dt=2.2, strike=['DỒN']), cut('c04_bo_so_tiet_kiem', 66, y=.77, wd=380, dt=1.0)], TEAL))
A(G(67, [big('3', 67, y=.2, size=220), w('TIỀN RẺ', 67, size=130, y=.36, dt=0.3, hl=['RẺ']), w('CHƯA PHẢI TÍN HIỆU TĂNG', 67, size=100, y=.46, dt=1.0),
         w('CHỜ THANH KHOẢN XÁC NHẬN', 67, size=100, y=.57, dt=2.4, hl=['XÁC', 'NHẬN']), cut('c06_ong_nhom', 67, y=.77, wd=360, dt=1.0)], TEAL))
A(SAT(68, *NHNN, [w('LÃI TIẾT KIỆM ĐÃ QUA ĐỈNH', 68, size=100, y=.26, hl=['QUA', 'ĐỈNH']),
                  w('HAY SÁT TẾT TĂNG LẠI?', 68, size=110, y=.4, dt=2.0, hl=['TĂNG', 'LẠI?'])], TEALC, .28, z0=11, z1=15))
A(G(69, [w('BÌNH LUẬN CHO MÌNH BIẾT NHÉ', 69, size=110, y=.5, maxw=940, hl=['BÌNH', 'LUẬN']), cut('c01_heo_dat_mui_ten', 69, y=.76, wd=460, dt=0.4)], BLUE))
A(G(70, [w('CHIA SẺ GÓC NHÌN', 70, size=110, y=.44), w('KHÔNG PHẢI KHUYẾN NGHỊ ĐẦU TƯ', 70, size=90, y=.55, dt=1.0)], 'gray'))

thumb = dict(lines=[dict(t='LÃI TIẾT KIỆM', c='white', size=104),
                    dict(t='ĐÃ QUA ĐỈNH?', c='red', size=94),
                    dict(t='6 NGÂN HÀNG HẠ', c='yellow', size=84)],
             img=C + 'p01_bang_lai_suat.jpg', chip='Nhận định 24/12')
spec = dict(d, scenes=S, music_db=-30, tint='blue', thumb=thumb)
print(json.dumps(spec, ensure_ascii=False))
