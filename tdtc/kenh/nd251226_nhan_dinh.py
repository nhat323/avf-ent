#!/usr/bin/env python3
"""Spec collage: Nhận định 25/12/2026 (thứ Sáu) – chứng khoán: VN-Index 24/12 -34,48 về 1.571,11 thủng đáy 2026,
dư nợ ký quỹ 457.500 tỷ kỷ lục, khối ngoại mua ròng 174,8 tỷ ngược chiều, chuỗi giảm 4 tháng chưa từng có (MBS).
Mở kiểu A (ảnh sàn bảng điện đỏ punch + phủ đỏ, big "-34 ĐIỂM")."""
import json, sys

d = json.load(open(sys.argv[1], encoding='utf-8'))
C = 'cp/nd251226/'
C24 = 'cp/nd241226/'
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

# 25/12: 8pn gpt-image-2 lỗi (auth_not_found) → dùng lại ảnh cũ
C6 = 'cp/nd161226/'
REMAP = {'c01_bieu_do_lao_doc': (C6, 'c08_bieu_do_nen'), 'c02_don_bay': (C8, 'c05_can_can'),
         'c03_phao_cuu_sinh': (C20, 'c06_o_bao_ve'), 'c04_lich_xe': (C20, 'c09_lich_ban'),
         'c05_chuong_bao_dong': (C23, 'c02_dong_ho_bao_thuc'), 'c06_dien_thoai_do': (C14, 'c06_tui_tien'),
         'c07_gio_tien_nho': (C20, 'c07_vi_tien'),
         'p01_san_dien_do': (C8, 'p01_phong_giao_dich'), 'p02_nha_dau_tu_dem': (C9, 'p10_nha_dau_tu_tre'),
         'p03_moi_gioi_goi_dien': (C21, 'p02_phong_hop_tai_chinh'), 'p04_nha_dau_tu_ngoai': (C8, 'p06_phong_hop_quy'),
         'p05_sai_gon_giang_sinh': (C8, 'p09_sai_gon_dem'), 'p06_ban_lam_viec_cuoi_nam': (C22, 'p12_ke_hoach_tai_chinh')}


def w(text, at, **k):
    k['size'] = min(k.get('size', 110), int(940 / (len(text) * 0.5)))  # vừa 1 dòng
    k.setdefault('maxw', 980)
    return dict(type='words', text=text, at=at, **k)


def cut(src, at, x=.5, y=.5, wd=560, base=C, **k):
    if src in REMAP: base, src = REMAP[src]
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
    if src in REMAP: base, src = REMAP[src]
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
SSC = (21.0247, 105.8590)       # Ủy ban Chứng khoán Nhà nước, Trần Quang Khải, Hà Nội
Q1FIN = (10.7717, 106.7044)     # khu tài chính Q1 (Bitexco), TP.HCM
S = []
A = S.append
# --- MỞ (A): ảnh sàn bảng điện đỏ + punch + phủ đỏ, big -34 ĐIỂM
A(dict(P(0, 'p01_san_dien_do', [w('MỘT BUỔI CHIỀU', None, size=104, y=.14, dt=-0.3, hl=['CHIỀU']),
        big('-34 ĐIỂM', None, y=.3, size=210, dt=-0.3),
        w('VN-INDEX THỦNG ĐÁY 2026', 0, size=110, y=.44, dt=1.4, hl=['THỦNG', 'ĐÁY'])], REDC, .26), punch=True))
A(G(1, [w('PHIÊN 24/12', 1, size=110, y=.2), big('1.571,11', 1, y=.36, size=220, c='white', dt=0.6),
        w('-2,15%', 1, size=150, y=.52, dt=2.4, hl=['-2,15%']), cut('c01_bieu_do_lao_doc', 1, y=.75, wd=720, dt=1.0)], RED))
A(SAT(2, *HOSE, [w('THẤP NHẤT', 2, size=130, y=.22), w('TỪ GIỮA NĂM 2025', 2, size=120, y=.36, dt=0.8, hl=['2025'])], REDC, .26, z0=11, z1=16))
A(P(3, 'p02_nha_dau_tu_dem', [w('AI ĐANG BÁN?', 3, size=140, y=.22, hl=['BÁN?']),
                              w('TIỀN ĐANG NẰM Ở ĐÂU?', 3, size=120, y=.36, dt=1.8, hl=['Ở', 'ĐÂU?'])], REDC, .26))
A(G(4, [w('HÔM NAY · 4 CHUYỆN', 4, size=110, y=.17, hl=['4']),
        w('01 PHIÊN THỦNG ĐÁY', 5, size=100, y=.32, dt=0.2, hl=['01']), w('02 NÚI NỢ KÝ QUỸ', 5, size=100, y=.43, dt=1.6, hl=['02']),
        w('03 KHỐI NGOẠI ĐI NGƯỢC', 5, size=96, y=.54, dt=3.0, hl=['03']), w('04 CHUỖI GIẢM 4 THÁNG', 5, size=96, y=.65, dt=4.4, hl=['04']),
        cut('c07_kinh_lup_bieu_do', 4, y=.84, wd=300, base=C8, dt=0.4)], 'gray'))
# --- 01 PHIÊN THỦNG ĐÁY
A(G(6, [big('01', 6, y=.3, size=260), w('PHIÊN THỦNG ĐÁY', 6, size=150, y=.56, maxw=960, hl=['THỦNG', 'ĐÁY'])], RED))
A(G(7, [w('MỞ CỬA', 7, size=130, y=.26), big('1.594,53', 7, y=.42, size=200, c='white', dt=0.6),
        w('THẤP HƠN THAM CHIẾU HƠN 10 ĐIỂM', 7, size=88, y=.57, dt=1.8), cut('c07_mui_ten_do', 7, y=.78, wd=300, base=C14, dt=1.2)], RED))
A(P(8, 'p10_nguoi_cho_lenh', [w('BUỔI SÁNG · GIẰNG CO', 8, size=110, y=.22), big('1.590 – 1.600', 8, y=.37, size=160, dt=1.0)], REDC, .24, base=C8))
A(G(9, [w('SAU 14 GIỜ', 9, size=140, y=.26, hl=['14']), w('LỰC BÁN DỒN DẬP', 9, size=130, y=.41, dt=0.8, hl=['BÁN']),
        cut('c01_bieu_do_lao_doc', 9, y=.7, wd=760, dt=1.2)], RED))
A(G(10, [bars(10, [288, 46], ['red', 'green'], ['MÃ GIẢM', 'MÃ TĂNG'], ['288', '46']),
         big('SÀN HOSE · 24/12', 10, y=.14, size=110, c='white', dt=0.3)], RED))
A(G(11, [big('26 / 30', 11, y=.34, size=230), w('MÃ VN30 GIẢM', 11, size=130, y=.54, dt=0.8, hl=['GIẢM']),
         cut('c09_den_giao_thong', 11, y=.77, wd=240, base=C8, dt=1.0)], RED))
A(G(12, [w('RIÊNG VIC LẤY ĐI', 12, size=120, y=.28), big('≈ 6,8 ĐIỂM', 12, y=.44, size=200, c='white', dt=1.0),
         cut('c01_chung_cu_xich', 12, y=.74, wd=380, base=C21, dt=0.8)], PUR))
A(P(13, 'p07_san_chung_khoan_vang', [w('NGÂN HÀNG · CHỨNG KHOÁN', 13, size=96, y=.2), w('BẤT ĐỘNG SẢN · DẦU KHÍ · THÉP', 13, size=88, y=.3, dt=1.0),
                                     big('-3% ĐẾN -7%', 13, y=.44, size=150, dt=2.6)], REDC, .26, base=C24))
A(G(14, [w('ĐIỀU ĐÁNG CHÚ Ý', 14, size=130, y=.38, hl=['ĐÁNG', 'CHÚ', 'Ý']),
         w('KHÔNG NẰM Ở 34 ĐIỂM', 14, size=110, y=.54, dt=0.8, strike=['34', 'ĐIỂM'])], GOLD))
A(G(15, [w('MÀ Ở', 15, size=110, y=.34), w('THANH KHOẢN', 15, size=170, y=.5, dt=0.3, hl=['THANH', 'KHOẢN'])], GOLD))
A(G(16, [art(16, 'VN-Index mất hơn 34 điểm, thanh khoản HOSE cao hơn 31% so với trung bình 20 phiên', 'index.vn, Dân Việt · phiên 24/12/2026',
             ['Giá trị giao dịch HOSE khoảng 13.077 tỷ đồng.']), cut('c06_dien_thoai_do', 16, y=.8, wd=360, dt=1.6)], RED))
A(P(17, 'p10_xem_app_chung_khoan', [w('PHIÊN TRƯỚC', 17, size=120, y=.22), w('GIẢM TRONG VẮNG LẶNG', 17, size=110, y=.35, dt=1.0, hl=['VẮNG', 'LẶNG'])], BLUEC, .26, base=C23))
A(G(18, [w('GIẢM KÈM', 18, size=120, y=.26), w('THANH KHOẢN TĂNG', 18, size=130, y=.39, dt=0.6, hl=['TĂNG']),
         w('BÁN BẰNG MỌI GIÁ', 18, size=130, y=.56, dt=2.4, hl=['MỌI', 'GIÁ'])], RED))
A(SAT(19, *HOSE, [w('MỐC 1.600 BỊ THỦNG', 19, size=110, y=.22, hl=['THỦNG']),
                  w('CẮT LỖ DÂY CHUYỀN', 19, size=120, y=.36, dt=2.0, hl=['DÂY', 'CHUYỀN'])], REDC, .26, z0=12, z1=16))
A(G(20, [w('CHỈ BÁO RSI', 20, size=130, y=.26), big('≈ 24', 20, y=.44, size=240, dt=1.0),
         w('QUÁ BÁN SÂU', 20, size=130, y=.62, dt=2.4, hl=['QUÁ', 'BÁN'])], BLUE))
A(G(21, [w('GÓC NHÌN CỦA MÌNH', 21, size=110, y=.28, hl=['GÓC', 'NHÌN']), w('QUÁ BÁN', 21, size=140, y=.42, dt=1.0),
         w('CHƯA PHẢI LÀ ĐÁY', 21, size=130, y=.55, dt=1.8, strike=['ĐÁY'])], GOLD))
A(G(22, [w('GIỮ 1.565 – 1.570', 22, size=110, y=.3, hl=['GIỮ']), w('CẦU BẮT ĐÁY XUẤT HIỆN', 22, size=100, y=.42, dt=1.8),
         cut('c03_kinh_lup_nha', 22, y=.7, wd=380, base=C6, dt=0.8)], GREEN))
o = G(22, [w('NHỊP HỒI KỸ THUẬT', None, size=110, y=.26, dt=0.1), big('1.585 – 1.605', None, y=.42, size=160, c='white', dt=0.6),
           cut('c08_mui_ten_xanh', None, y=.7, wd=320, base=C2, dt=1.0)], GREEN)
o['dt'] = 4.6
A(o)
A(G(23, [cut('c07_mui_ten_do', 23, y=.3, wd=360, base=C14), w('MẤT VÙNG NÀY', 23, size=130, y=.54, hl=['MẤT']),
         w('TÌM MẶT BẰNG MỚI THẤP HƠN', 23, size=96, y=.66, dt=1.8)], RED))
# --- 02 NÚI NỢ KÝ QUỸ
A(G(24, [big('02', 24, y=.3, size=260), w('NÚI NỢ KÝ QUỸ', 24, size=150, y=.56, maxw=960, hl=['NỢ'])], RED))
A(G(25, [art(25, 'Dư nợ cho vay ký quỹ tại 78 công ty chứng khoán vượt 457.500 tỷ đồng, cao kỷ lục', 'FiinTrade qua Báo Pháp luật VN · cuối quý III/2026',
             ['Tăng 14,1% so với cuối năm 2025.']), cut('c02_don_bay', 25, y=.8, wd=480, dt=1.8)], RED))
A(G(26, [big('457.500 TỶ', 26, y=.32, size=180), w('TĂNG 14,1% SO VỚI CUỐI 2025', 26, size=92, y=.48, dt=1.0, hl=['14,1%']),
         cut('c09_tui_tien_lo', 26, y=.74, wd=360, base=C21, dt=0.6)], RED))
A(P(27, 'p05_dien_thoai_ca_phe', [w('TIỀN MẶT TRÊN TÀI KHOẢN', 27, size=100, y=.2), big('≈ 71.500 TỶ', 27, y=.34, size=170, dt=1.2),
                               w('GIẢM 15%', 27, size=120, y=.48, dt=2.6, hl=['15%'])], BLUEC, .26, base=C8))
A(G(28, [bars(28, [71.5, 457.5], ['green', 'red'], ['TIỀN MẶT', 'TIỀN VAY'], ['71.500', '457.500']),
         big('1 ĐỒNG MẶT · HƠN 6 ĐỒNG VAY', 28, y=.14, size=84, c='white', dt=0.4)], RED))
A(G(29, [w('NGHỊCH LÝ', 29, size=160, y=.28, hl=['NGHỊCH', 'LÝ']), w('NỢ VAY LẬP ĐỈNH', 29, size=120, y=.44, dt=1.0),
         w('THANH KHOẢN THẤP NHẤT NĂM', 29, size=100, y=.56, dt=2.4, hl=['THẤP'])], GOLD))
A(G(30, [w('THANH KHOẢN THÁNG 12', 30, size=110, y=.22), big('≈ 15.000 TỶ', 30, y=.38, size=170, dt=1.0),
         w('MỖI PHIÊN · -42% CÙNG KỲ', 30, size=104, y=.54, dt=2.8, hl=['-42%']), cut('c07_gio_tien_nho', 30, y=.77, wd=320, dt=1.4)], BLUE))
A(P(31, 'p03_moi_gioi_goi_dien', [w('VAY NHIỀU · NGƯỜI MUA ÍT', 31, size=100, y=.2),
                                  w('DỄ THÀNH BÁN GIẢI CHẤP', 31, size=104, y=.33, dt=1.8, hl=['GIẢI', 'CHẤP'])], REDC, .26))
A(G(32, [cut('c05_chuong_bao_dong', 32, y=.32, wd=440), w('GIẢI CHẤP KHÔNG HỎI GIÁ', 32, size=104, y=.58, hl=['KHÔNG']),
         w('BÁN ĐỂ TRẢ NỢ', 32, size=130, y=.7, dt=1.6, hl=['TRẢ', 'NỢ'])], RED))
A(G(33, [w('THỬ TÍNH NHANH', 33, size=140, y=.3, hl=['TÍNH']), w('VÍ DỤ GIẢ ĐỊNH', 33, size=110, y=.44, dt=0.6),
         cut('c09_may_tinh_xu', 33, y=.7, wd=440, base=C23, dt=0.4)], GOLD))
A(G(34, [w('500 TRIỆU VỐN', 34, size=120, y=.24), w('VAY THÊM 500 TRIỆU', 34, size=110, y=.36, dt=1.0, hl=['VAY']),
         big('DANH MỤC 1 TỶ', 34, y=.52, size=150, dt=2.4), cut('c02_don_bay', 34, y=.76, wd=400, dt=1.6)], GOLD))
A(G(35, [w('LÃI KÝ QUỸ ≈ 13,5%/NĂM', 35, size=96, y=.24), big('≈ 67,5 TRIỆU', 35, y=.4, size=170, c='white', dt=1.4),
         w('HƠN 5,6 TRIỆU MỖI THÁNG', 35, size=104, y=.56, dt=3.0, hl=['5,6'])], RED))
A(G(36, [w('DANH MỤC -12%', 36, size=120, y=.24, hl=['-12%']), w('NHƯ VN-INDEX TỪ ĐẦU NĂM', 36, size=96, y=.35, dt=1.2),
         big('-120 TRIỆU', 36, y=.52, size=190, dt=3.0)], RED))
A(G(37, [bars(37, [12, 24], ['gray', 'red'], ['VN-INDEX', 'VỐN TỰ CÓ'], ['-12%', '-24%']),
         big('CHƯA TÍNH TIỀN LÃI', 37, y=.14, size=104, c='white', dt=0.4)], RED))
A(P(38, 'p08_nha_dau_tu_lo', [w('MẤT GẤP ĐÔI THỊ TRƯỜNG', 38, size=100, y=.2, hl=['GẤP', 'ĐÔI']),
                              w('CÁI GIÁ CỦA ĐÒN BẨY', 38, size=110, y=.33, dt=2.0, hl=['ĐÒN', 'BẨY'])], REDC, .26, base=C22))
A(SAT(39, *HOSE, [w('GÓC NHÌN CỦA MÌNH', 39, size=110, y=.2, hl=['GÓC', 'NHÌN']), w('NỢ CHƯA HẠ NHIỆT', 39, size=110, y=.33, dt=1.4),
                  w('NHỊP HỒI DÙNG ĐỂ GIẢM NỢ', 39, size=100, y=.46, dt=3.2, hl=['GIẢM', 'NỢ'])], REDC, .26, z0=12, z1=16))
A(SAT(40, *SSC, [w('DỰ THẢO SIẾT KÝ QUỸ', 40, size=110, y=.2, hl=['SIẾT']), w('DƯ NỢ MỘT CÔNG TY', 40, size=104, y=.33, dt=2.0),
                 big('TỐI ĐA 200% VỐN', 40, y=.48, size=130, c='white', dt=3.6)], BLUEC, .28, z0=12, z1=16))
# --- 03 KHỐI NGOẠI ĐI NGƯỢC
A(G(41, [big('03', 41, y=.3, size=260), w('KHỐI NGOẠI ĐI NGƯỢC', 41, size=130, y=.56, maxw=960, hl=['NGƯỢC'])], GREEN))
A(G(42, [art(42, 'Khối ngoại mua ròng 174,8 tỷ đồng trên HOSE trong phiên VN-Index giảm hơn 34 điểm', 'index.vn, Dân Việt, ASEANSC · phiên 24/12/2026',
             ['Mua vào 1.667,6 tỷ đồng, bán ra 1.492,8 tỷ đồng.']), cut('c10_nam_cham', 42, y=.8, wd=360, base=C8, dt=1.8)], GREEN))
A(P(43, 'p04_nha_dau_tu_ngoai', [w('MUA THÉP · CÔNG NGHỆ', 43, size=104, y=.2), w('NGÂN HÀNG · TIÊU DÙNG', 43, size=104, y=.31, dt=1.4)], GREENC, .24))
A(G(44, [w('ĐỪNG VỘI COI LÀ', 44, size=120, y=.32), w('ĐẢO CHIỀU', 44, size=170, y=.48, dt=0.6, strike=['ĐẢO', 'CHIỀU'])], GOLD))
A(G(45, [w('BÁN RÒNG TỪ ĐẦU NĂM', 45, size=104, y=.22), big('≈ 133.500 TỶ', 45, y=.38, size=160, dt=1.2),
         w('HƠN 5 TỶ USD · ĐẾN 11/12', 45, size=100, y=.54, dt=3.0, hl=['5', 'TỶ']), cut('c08_may_bay_giay', 45, y=.77, wd=300, base=C8, dt=1.6)], RED))
A(G(46, [bars(46, [133500, 1750], ['red', 'green'], ['BÁN RÒNG 2026', 'MUA 24/12'], ['133.500 TỶ', '175 TỶ']),
         big('MỘT GIỌT NƯỚC', 46, y=.14, size=120, c='white', dt=0.4)], BLUE))
A(G(47, [w('HỌ MUA KHI GIÁ ĐÃ GIẢM SÂU', 47, size=96, y=.26, hl=['GIẢM', 'SÂU']), w('TRONG NƯỚC BÁN', 47, size=120, y=.4, dt=2.0),
         w('VÌ SỢ HÃI · VÌ NỢ VAY', 47, size=110, y=.52, dt=3.0, hl=['NỢ'])], GOLD))
A(G(48, [w('TIỀN CỦA MÌNH', 48, size=130, y=.28, hl=['MÌNH']), w('VÀ', 48, size=90, y=.39, dt=1.0),
         w('TIỀN CỦA NGƯỜI KHÁC', 48, size=120, y=.5, dt=1.6, strike=['NGƯỜI', 'KHÁC']), cut('c08_cai_keo', 48, y=.76, wd=360, base=C9, dt=0.8)], GOLD))
A(SAT(49, *Q1FIN, [w('GÓC NHÌN CỦA MÌNH', 49, size=110, y=.2, hl=['GÓC', 'NHÌN']), w('MUA RÒNG 3 – 5 PHIÊN LIỀN', 49, size=100, y=.33, dt=1.6, hl=['3', '5']),
                   w('VỐN NGOẠI MỚI THẬT SỰ VỀ', 49, size=100, y=.46, dt=3.8)], GREENC, .26, z0=12, z1=16))
A(G(50, [w('MỘT PHIÊN RỒI BÁN TIẾP', 50, size=110, y=.3), w('CHỈ LÀ GIAO DỊCH NGẮN HẠN', 50, size=100, y=.44, dt=1.8, hl=['NGẮN', 'HẠN']),
         cut('c09_den_giao_thong', 50, y=.72, wd=240, base=C8, dt=1.0)], BLUE))
# --- 04 CHUỖI GIẢM 4 THÁNG
A(G(51, [big('04', 51, y=.3, size=260), w('CHUỖI GIẢM 4 THÁNG', 51, size=140, y=.56, maxw=960, hl=['4', 'THÁNG'])], GOLD))
A(G(52, [bars(52, [3.47, 1.53, 5.11], ['red', 'red', 'red'], ['THÁNG 9', 'THÁNG 10', 'THÁNG 11'], ['-3,47%', '-1,53%', '-5,11%'], bw=240),
         big('VN-INDEX NĂM 2026', 52, y=.14, size=110, c='white', dt=0.4)], RED))
A(G(53, [art(53, 'VN-Index đứng trước nguy cơ giảm 4 tháng liên tiếp, điều chưa từng có trong 20 năm', 'MBS qua CafeF, 24HMoney · thống kê từ năm 2006, 12/2026',
             ['Chưa năm nào giảm liên tục từ tháng 9 đến tháng 12.']), cut('c04_lich_xe', 53, y=.8, wd=380, dt=1.8)], GOLD))
A(G(54, [w('NĂM 2008 · CẢ NĂM', 54, size=110, y=.22), big('≈ -66%', 54, y=.38, size=200, c='white', dt=0.8),
         w('THÁNG 12 VẪN +0,28%', 54, size=110, y=.54, dt=2.4, hl=['+0,28%'])], BLUE))
A(G(55, [w('THÁNG 12 NĂM NAY', 55, size=120, y=.3), w('VẪN ĐANG GIẢM', 55, size=150, y=.45, dt=1.0, hl=['GIẢM']),
         cut('c01_bieu_do_lao_doc', 55, y=.72, wd=700, dt=0.6)], RED))
A(G(56, [bars(56, [284, 71], ['gray', 'red'], ['31/12/2025', '24/12/2026'], ['1.784,49', '1.571,11']),
         big('≈ -12% TỪ ĐẦU NĂM', 56, y=.14, size=100, c='white', dt=0.4)], RED))
A(P(57, 'p05_sai_gon_giang_sinh', [w('TÍNH CẢ HÔM NAY', 57, size=110, y=.2), big('5 PHIÊN', 57, y=.34, size=190, dt=1.0),
                                   w('NỮA LÀ HẾT NĂM', 57, size=110, y=.48, dt=2.2)], GOLDC, .22))
A(G(58, [w('GÓC NHÌN CỦA MÌNH', 58, size=110, y=.22, hl=['GÓC', 'NHÌN']), w('TÍCH CỰC', 58, size=140, y=.36, dt=1.6, hl=['TÍCH', 'CỰC']),
         w('NHỊP HỒI · THÁNG 12 BỚT ĐỎ', 58, size=96, y=.48, dt=2.6), w('CẦN CẦU BẮT ĐÁY THẬT', 58, size=100, y=.59, dt=4.4, hl=['THẬT']),
         cut('c03_phao_cuu_sinh', 58, y=.8, wd=300, dt=1.0)], GREEN))
A(G(59, [w('THẬN TRỌNG', 59, size=150, y=.28, hl=['THẬN', 'TRỌNG']), w('GIẢI CHẤP KÉO SANG THÁNG 1', 59, size=96, y=.42, dt=1.2),
         w('TRƯỚC TẾT', 59, size=120, y=.53, dt=3.0), cut('c05_chuong_bao_dong', 59, y=.76, wd=300, dt=1.6)], RED))
A(P(60, 'p06_ban_lam_viec_cuoi_nam', [w('2027 BẮT ĐẦU', 60, size=120, y=.2), w('THỊ TRƯỜNG RẺ HƠN', 60, size=110, y=.32, dt=1.4, hl=['RẺ']),
                                      w('NHƯNG MỎNG TIỀN HƠN', 60, size=110, y=.43, dt=3.0, hl=['MỎNG'])], GOLDC, .24))
# --- KẾT
A(P(61, 'p12_gia_dinh_tinh_toan', [w('NHÀ ĐẦU TƯ NHỎ', 61, size=130, y=.4), w('NÊN NHÌN THẾ NÀO?', 61, size=130, y=.54, dt=0.8, hl=['THẾ', 'NÀO?'])], TEALC, .24, base=C23))
A(G(62, [big('1', 62, y=.2, size=220), w('ĐỪNG VAY TIỀN', 62, size=130, y=.38, dt=0.3, strike=['VAY']), w('ĐỂ BẮT ĐÁY', 62, size=120, y=.49, dt=0.9),
         w('ĐÁY CHỈ RÕ KHI NHÌN LẠI', 62, size=100, y=.6, dt=2.2, hl=['NHÌN', 'LẠI']), cut('c02_don_bay', 62, y=.8, wd=340, dt=1.0)], TEAL))
A(G(63, [big('2', 63, y=.2, size=220), w('ĐANG DÙNG KÝ QUỸ', 63, size=120, y=.36, dt=0.3), w('TỰ TÍNH TRƯỚC', 63, size=120, y=.47, dt=1.6, hl=['TỰ', 'TÍNH']), w('GIÁ BỊ GỌI KÝ QUỸ', 63, size=104, y=.57, dt=2.4),
         w('ĐỪNG ĐỂ AI TÍNH THAY', 63, size=104, y=.67, dt=3.6), cut('c05_chuong_bao_dong', 63, y=.85, wd=240, dt=1.0)], TEAL))
A(G(64, [big('3', 64, y=.2, size=220), w('CHIA NHỎ TIỀN', 64, size=130, y=.36, dt=0.3, hl=['CHIA', 'NHỎ']), w('GIÁ VÀ THANH KHOẢN', 64, size=110, y=.47, dt=1.4),
         w('CÙNG XÁC NHẬN', 64, size=120, y=.58, dt=2.4, hl=['XÁC', 'NHẬN']), cut('c07_gio_tien_nho', 64, y=.8, wd=320, dt=1.0)], TEAL))
A(SAT(65, *HOSE, [w('ĐÓNG NĂM 2026', 65, size=120, y=.24), w('TRÊN HAY DƯỚI', 65, size=120, y=.37, dt=1.6, hl=['TRÊN', 'DƯỚI']),
                  big('1.600?', 65, y=.52, size=200, c='white', dt=2.8)], TEALC, .28, z0=11, z1=15))
A(G(66, [w('BÌNH LUẬN', 66, size=160, y=.42, hl=['BÌNH', 'LUẬN']), w('CHO MÌNH BIẾT NHÉ', 66, size=120, y=.55, dt=0.6), cut('c06_dien_thoai_do', 66, y=.76, wd=360, dt=0.4)], TEAL))
A(G(67, [w('CHIA SẺ GÓC NHÌN', 67, size=110, y=.44), w('KHÔNG PHẢI', 67, size=110, y=.55, dt=1.0), w('KHUYẾN NGHỊ ĐẦU TƯ', 67, size=110, y=.65, dt=1.6)], 'gray'))

thumb = dict(lines=[dict(t='VN-INDEX', c='white', size=116),
                    dict(t='-34 ĐIỂM', c='red', size=116),
                    dict(t='THỦNG ĐÁY 2026', c='yellow', size=84)],
             img=C8 + 'p01_phong_giao_dich.jpg', chip='Nhận định 25/12')
spec = dict(d, scenes=S, music_db=-30, tint='red', thumb=thumb)
print(json.dumps(spec, ensure_ascii=False))
