#!/usr/bin/env python3
"""Spec collage: Nhận định 27/12/2026 (Chủ nhật – bài "tuần tới", tuần cuối năm): 299 cổ phiếu HNX chuyển sang HOSE từ 28/12
(biên độ ±7%, lô chẵn phiên đầu, vào VN-Index), phân loại bảng chính/tiêu chuẩn, ngân hàng khát vốn cuối năm (NHNN bơm ròng
36.555 tỷ, liên ngân hàng 2 tuần–1 tháng ≈8,7%, hoán đổi 7 ngày, TT 25.701), thưởng Tết 2027 (8,91 tr, +4%; lương +12%).
Mở kiểu C (vệ tinh lao vào Sở GDCK Hà Nội + phủ xanh lá, big "299 MÃ")."""
import json, sys

d = json.load(open(sys.argv[1], encoding='utf-8'))
C = 'cp/nd271226/'
C23 = 'cp/nd231226/'
C24 = 'cp/nd241226/'
C22 = 'cp/nd221226/'
C20 = 'cp/nd201226/'
C19 = 'cp/nd191226/'
C14 = 'cp/nd141226/'
C8 = 'cp/nd181226/'
C6 = 'cp/nd161226/'
C2 = 'cp/nd121226/'
MISSING = set(json.load(open(sys.argv[2]))) if len(sys.argv) > 2 else set()
FALLBACK = {'c01_thung_chuyen_nha': (C22, 'c04_thung_hang'), 'c02_xe_tai_chuyen_nha': (C22, 'c09_xe_container'),
            'c03_cai_ray_loc': (C24, 'c05_kinh_lup_hop_dong'), 'c04_dong_ho_toc_do': (C14, 'c08_dong_ho_treo'),
            'c05_cua_ket_ngan_hang': (C19, 'c07_toa_nha_ngan_hang'), 'c06_phong_bi_thuong': (C20, 'c01_phong_bi_luong'),
            'c07_bieu_do_tron': (C24, 'c04_bo_so_tiet_kiem'), 'c08_tui_mua_sam_tet': (C19, 'c03_hop_qua'),
            'c09_hai_bac_ke': (C14, 'c05_buc_podium'), 'c10_bang_dien_mini': (C8, 'c01_nen_xanh_do'),
            'p01_san_giao_dich_moi': (C8, 'p01_phong_giao_dich'), 'p02_xem_app_chung_khoan': (C23, 'p10_xem_app_chung_khoan'),
            'p03_van_phong_chuyen_nha': (C22, 'p03_kho_hang'), 'p04_bang_dien_xanh_do': (C24, 'p07_san_chung_khoan_vang'),
            'p05_toa_nha_ngan_hang_dem': (C24, 'p11_pho_tai_chinh_dem'), 'p06_xep_hang_atm': (C19, 'p12_xep_hang_ngan_hang'),
            'p07_nhan_thuong_tet': (C19, 'p05_thuong_tet'), 'p08_mua_sam_tet': (C24, 'p09_cho_tet'),
            'p09_tat_nien_van_phong': (C19, 'p05_thuong_tet'), 'p10_chia_tien_phong_bi': (C24, 'p12_bon_so_ky_han'),
            'p11_pho_tai_chinh_sang': (C8, 'p09_sai_gon_dem'), 'p12_tiet_kiem_app': (C24, 'p02_dien_thoai_ngan_hang')}


def w(text, at, **k):
    k['size'] = min(k.get('size', 110), int(940 / (len(text) * 0.5)))  # vừa 1 dòng
    k.setdefault('maxw', 980)
    return dict(type='words', text=text, at=at, **k)


def cut(src, at, x=.5, y=.5, wd=560, base=C, **k):
    if base == C and src in MISSING: base, src = FALLBACK[src]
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
    if base == C and src in MISSING: base, src = FALLBACK[src]
    return dict(at=at, bg='photo', src=base + src + '.jpg', dim=.2, overlay=ov, overlay_a=a, el=el, **k)


def SAT(at, lat, lon, el, ov, a=.24, z0=11, z1=16):
    return dict(at=at, bg='sat', lat=lat, lon=lon, z0=z0, z1=z1, zoom_dur=2.4, overlay=ov, overlay_a=a, el=el)


def split(at, sc, dt):
    """cảnh thứ 2 trong cùng câu: phần tử at=None tính từ đầu cảnh"""
    sc['at'] = at
    sc['dt'] = dt
    return sc


RED, GOLD, BLUE, GREEN, PUR, TEAL = 'red', 'gold', 'blue', 'green', 'purple', 'teal'
BLUEC = [40, 90, 200]
TEALC = [20, 150, 140]
REDC = [200, 40, 40]
GREENC = [30, 150, 70]
GOLDC = [190, 150, 20]
HOSE = (10.7713, 106.7040)      # Sở GDCK TP.HCM, Q1
HNX = (21.0236, 105.8585)       # Sở GDCK Hà Nội, 2 Phan Chu Trinh
NHNN = (21.0262, 105.8556)      # Ngân hàng Nhà nước, 49 Lý Thái Tổ, Hà Nội
BT = (10.7725, 106.6980)        # Chợ Bến Thành, TP.HCM
S = []
A = S.append
# --- MỞ (C): vệ tinh lao vào Sở GDCK Hà Nội + phủ xanh lá
A(dict(at=None, bg='sat', lat=HNX[0], lon=HNX[1], z0=10, z1=16, zoom_dur=2.4, overlay=GREENC, overlay_a=.26,
       el=[w('SỞ GDCK HÀ NỘI', None, size=110, y=.2, dt=-0.3), big('299 MÃ', None, y=.36, size=230, c='white', dt=-0.3),
           w('RỜI SÀN · SÁNG MAI SANG HOSE', 0, size=96, y=.5, dt=1.4, hl=['SANG', 'HOSE'])]))
S[0]['at'] = 0
A(G(1, [cut('c02_xe_tai_chuyen_nha', 1, y=.32, wd=720, anim='pop'), w('TÁI CẤU TRÚC', 1, size=130, y=.58, dt=0.4),
        w('LỚN NHẤT LỊCH SỬ', 1, size=120, y=.69, dt=1.4, hl=['LỚN', 'NHẤT'])], GREEN))
A(P(2, 'p05_toa_nha_ngan_hang_dem', [w('NGÂN HÀNG VAY NHAU', 2, size=110, y=.2), big('≈ 9%/NĂM', 2, y=.36, size=190, dt=1.4)], BLUEC, .26))
A(G(3, [cut('c06_phong_bi_thuong', 3, y=.34, wd=560, anim='pop'), w('CHỜ THƯỞNG TẾT', 3, size=130, y=.62, dt=0.4, hl=['THƯỞNG'])], TEAL))
A(P(4, 'p11_pho_tai_chinh_sang', [w('4 PHIÊN CUỐI NĂM', 4, size=120, y=.2, hl=['4']), w('TIỀN CHẠY VỀ ĐÂU?', 4, size=130, y=.34, dt=1.8, hl=['ĐÂU?'])], TEALC, .24))
A(G(5, [w('HÔM NAY · 4 CHUYỆN', 5, size=110, y=.16, hl=['4']),
        w('01 CHUYỂN SÀN', 5, size=110, y=.3, dt=1.2, hl=['01']), w('02 BẢNG CHÍNH', 5, size=110, y=.41, dt=1.8, hl=['02']),
        w('03 NGÂN HÀNG KHÁT VỐN', 5, size=100, y=.52, dt=2.6, hl=['03']), w('04 THƯỞNG TẾT', 5, size=110, y=.63, dt=3.6, hl=['04']),
        cut('c01_thung_chuyen_nha', 5, y=.82, wd=300, dt=0.6)], 'gray'))
# --- 01 CHUYỂN SÀN
A(G(6, [big('01', 6, y=.3, size=260), w('299 MÃ CHUYỂN NHÀ', 6, size=130, y=.52, hl=['299']),
        cut('c01_thung_chuyen_nha', 6, y=.76, wd=380, dt=0.6)], GREEN))
A(P(7, 'p03_van_phong_chuyen_nha', [w('23/12 · PHIÊN CUỐI Ở HNX', 7, size=100, y=.2), w('24 – 25/12 · TẠM NGỪNG', 7, size=100, y=.32, dt=2.0)], GREENC, .26))
A(split(7, G(None, [big('28/12', None, y=.4, size=240, c='white', dt=0.1), w('GIAO DỊCH TRÊN HOSE', None, size=110, y=.56, dt=0.8, hl=['HOSE']),
                    cut('c02_xe_tai_chuyen_nha', None, y=.76, wd=520, dt=1.2)], GREEN), 4.2))
A(SAT(8, *HOSE, [w('SỞ GDCK TP.HCM', 8, size=110, y=.2), big('≈ 703 MÃ', 8, y=.36, size=200, c='white', dt=1.0)], GREENC, .26, z0=12, z1=16))
A(G(9, [w('3 THAY ĐỔI', 9, size=150, y=.34, hl=['3']), w('NGƯỜI CẦM CỔ PHIẾU CẦN NHỚ', 9, size=96, y=.48, dt=0.8),
        cut('c10_bang_dien_mini', 9, y=.72, wd=420, dt=0.4)], GREEN))
A(G(10, [bars(10, [10, 7], ['gray', 'green'], ['HNX', 'HOSE'], ['±10%', '±7%']),
         big('BIÊN ĐỘ GIÁ', 10, y=.14, size=130, c='white', dt=0.4)], GREEN))
A(G(11, [big('PHIÊN ĐẦU', 11, y=.26, size=170), w('CHỈ KHỚP LỆNH LÔ CHẴN', 11, size=110, y=.42, dt=0.8, hl=['LÔ', 'CHẴN']),
         w('LÔ LẺ · THỎA THUẬN', 11, size=104, y=.54, dt=2.4, strike=['LÔ', 'LẺ', 'THỎA', 'THUẬN']), w('CHỜ PHIÊN SAU', 11, size=104, y=.64, dt=3.2)], GOLD))
A(G(12, [art(12, 'Cổ phiếu chuyển sàn vào rổ VN-Index ngay từ phiên 28/12', 'HOSE, HNX · Báo Pháp luật VN 14/12 và 22/12/2026',
             ['HNX-Index, HNX30 dừng cập nhật từ 28/12/2026.']), cut('c09_hai_bac_ke', 12, y=.8, wd=380, dt=1.6)], GREEN))
A(P(13, 'p02_xem_app_chung_khoan', [w('KHÔNG CẦN BÁN RỒI MUA LẠI', 13, size=96, y=.2),
                                    w('CỔ PHIẾU VẪN GIỮ NGUYÊN', 13, size=104, y=.33, dt=1.6, hl=['GIỮ', 'NGUYÊN'])], GREENC, .26))
A(G(14, [w('ĐIỀU ĐÁNG CHÚ Ý', 14, size=130, y=.38, hl=['ĐÁNG', 'CHÚ', 'Ý']),
         w('KHÔNG NẰM Ở CHUYỆN ĐỔI SÀN', 14, size=104, y=.54, dt=0.8, strike=['ĐỔI', 'SÀN'])], GOLD))
A(G(15, [cut('c04_dong_ho_toc_do', 15, y=.32, wd=560, anim='pop'), w('BIÊN ĐỘ HẸP HƠN', 15, size=120, y=.58, dt=0.6),
         w('ĐỔI TÍNH CÁCH CỔ PHIẾU', 15, size=104, y=.69, dt=1.8, hl=['TÍNH', 'CÁCH'])], GOLD))
A(G(16, [w('MÃ NHỎ · 1 PHIÊN', 16, size=110, y=.24), big('10%', 16, y=.4, size=200, c='white', dt=0.8),
         w('GIỜ TỐI ĐA', 16, size=104, y=.55, dt=2.6), big('7%', 16, y=.68, size=200, dt=3.2)], GREEN))
A(P(17, 'p04_bang_dien_xanh_do', [w('TĂNG NÓNG CHẬM LẠI', 17, size=110, y=.2, hl=['CHẬM']),
                                  w('BÁN THÁO KÉO DÀI NHIỀU PHIÊN', 17, size=96, y=.33, dt=2.0, hl=['NHIỀU', 'PHIÊN'])], REDC, .26))
A(G(18, [w('GẦN 300 MÃ', 18, size=130, y=.24, hl=['300']), w('NHẬP CHUNG MỘT RỔ', 18, size=110, y=.36, dt=1.0),
         big('VN-INDEX MỚI', 18, y=.52, size=160, c='white', dt=2.6), cut('c09_hai_bac_ke', 18, y=.76, wd=360, dt=1.4)], GREEN))
A(G(19, [bars(19, [143, 73], ['gray', 'red'], ['18/12', '25/12'], ['1.643,33', '1.573,14']),
         big('TUẦN -70 ĐIỂM · -4,27%', 19, y=.14, size=96, c='white', dt=0.4)], RED))
A(G(20, [bars(20, [284, 73], ['gray', 'red'], ['31/12/2025', '25/12/2026'], ['1.784,49', '1.573,14']),
         big('≈ -11,8% TỪ ĐẦU NĂM', 20, y=.14, size=96, c='white', dt=0.4)], RED))
A(SAT(21, *HOSE, [w('GÓC NHÌN CỦA MÌNH', 21, size=120, y=.24, hl=['GÓC', 'NHÌN'])], GREENC, .28, z0=13, z1=16))
A(G(22, [w('28/12 GIAO DỊCH TRƠN TRU', 22, size=104, y=.22), w('THANH KHOẢN TĂNG', 22, size=120, y=.35, dt=2.2, hl=['TĂNG']),
         big('TÍN HIỆU TỐT', 22, y=.52, size=160, dt=3.8), cut('c08_mui_ten_xanh', 22, y=.76, wd=240, base=C2, dt=2.4)], GREEN))
A(P(23, 'p01_phong_giao_dich', [w('BẢNG ĐIỆN VẪN ĐỎ RỘNG', 23, size=104, y=.2), w('TÂM LÝ CHƯA HỒI', 23, size=120, y=.33, dt=2.2),
                                w('ĐỪNG VỘI GỌI LÀ CƠ HỘI', 23, size=96, y=.46, dt=3.8, strike=['CƠ', 'HỘI'])], REDC, .26, base=C8))
# --- 02 BẢNG CHÍNH
A(G(24, [big('02', 24, y=.3, size=260), w('BẢNG CHÍNH', 24, size=140, y=.52, hl=['CHÍNH']), w('BẢNG TIÊU CHUẨN', 24, size=120, y=.63, dt=1.0)], GOLD))
A(P(25, 'p01_san_giao_dich_moi', [w('28/12 · DỰ KIẾN CÔNG BỐ', 25, size=104, y=.2), w('PHÂN LOẠI LẦN ĐẦU', 25, size=120, y=.33, dt=2.4, hl=['LẦN', 'ĐẦU'])], GOLDC, .24))
A(G(26, [cut('c03_cai_ray_loc', 26, y=.32, wd=620, anim='pop'), w('4 NHÓM TIÊU CHÍ', 26, size=130, y=.6, dt=0.8, hl=['4']),
         w('PHẢI ĐẠT CÙNG LÚC', 26, size=110, y=.71, dt=1.8)], GOLD))
A(G(27, [w('VỐN ĐIỀU LỆ ĐÃ GÓP', 27, size=110, y=.3), big('≥ 1.000 TỶ', 27, y=.46, size=190, c='white', dt=0.8)], GOLD))
A(G(28, [w('TỰ DO CHUYỂN NHƯỢNG · ROOM NGOẠI', 28, size=86, y=.24), big('≥ 50%', 28, y=.4, size=210, c='white', dt=1.0),
         w('HOẶC PHẦN VỐN ≥ 500 TỶ', 28, size=104, y=.56, dt=3.2, hl=['500'])], GOLD))
A(G(29, [w('GIAO DỊCH BÌNH THƯỜNG', 29, size=110, y=.26), w('KHÔNG CẢNH BÁO', 29, size=110, y=.38, dt=1.6, strike=['CẢNH', 'BÁO']),
         w('KHÔNG KIỂM SOÁT · HẠN CHẾ', 29, size=100, y=.49, dt=2.6), cut('c09_hai_bac_ke', 29, y=.74, wd=380, dt=0.8)], GOLD))
A(G(30, [art(30, 'Mã chưa đủ tiêu chí vào bảng tiêu chuẩn, hai bảng chung cơ chế giao dịch', 'HOSE · Báo Pháp luật VN 14/12/2026',
             ['HOSE dự kiến lập thêm chỉ số VNPrime và VNStandard.']), cut('c09_hai_bac_ke', 30, y=.8, wd=360, dt=1.6)], GOLD))
A(G(31, [w('ĐIỀU ĐÁNG CHÚ Ý', 31, size=130, y=.38, hl=['ĐÁNG', 'CHÚ', 'Ý']),
         w('KHÔNG NẰM Ở TÊN BẢNG', 31, size=110, y=.54, dt=0.8, strike=['TÊN', 'BẢNG'])], GOLD))
A(G(32, [w('BỘ LỌC CÔNG KHAI', 32, size=130, y=.3, hl=['BỘ', 'LỌC']), w('QUY MÔ · MINH BẠCH', 32, size=110, y=.43, dt=1.6),
         cut('c03_cai_ray_loc', 32, y=.7, wd=440, dt=0.8)], GOLD))
A(P(33, 'p06_phong_hop_quy', [w('QUỸ ĐẦU TƯ · KHỐI NGOẠI', 33, size=104, y=.2), w('NHÌN DANH SÁCH TRƯỚC', 33, size=110, y=.33, dt=1.4)], GOLDC, .26, base=C8))
A(SAT(34, *HOSE, [w('GÓC NHÌN CỦA MÌNH', 34, size=120, y=.22, hl=['GÓC', 'NHÌN']),
                  w('BẢNG CHÍNH KHÔNG PHẢI VÉ TĂNG GIÁ', 34, size=86, y=.34, dt=1.6, strike=['VÉ', 'TĂNG', 'GIÁ'])], GOLDC, .28, z0=13, z1=16))
A(G(35, [w('VÀO BẢNG CHÍNH', 35, size=120, y=.26), w('LỢI NHUẬN ĐI XUỐNG', 35, size=110, y=.38, dt=1.2),
         big('GIÁ VẪN GIẢM', 35, y=.54, size=160, c='white', dt=2.4), cut('c07_mui_ten_do', 35, y=.76, wd=300, base=C14, dt=2.0)], RED))
A(G(36, [w('BỊ CẢNH BÁO', 36, size=130, y=.26, hl=['CẢNH', 'BÁO']), w('RƠI XUỐNG BẢNG TIÊU CHUẨN', 36, size=100, y=.38, dt=1.2),
         w('XEM LẠI LÝ DO NẮM GIỮ', 36, size=104, y=.52, dt=2.6, hl=['LÝ', 'DO']), cut('c07_kinh_lup_bieu_do', 36, y=.76, wd=380, base=C8, dt=1.0)], RED))
# --- 03 NGÂN HÀNG KHÁT VỐN
A(G(37, [big('03', 37, y=.3, size=260), w('NGÂN HÀNG KHÁT VỐN', 37, size=130, y=.52, hl=['KHÁT']),
         cut('c05_cua_ket_ngan_hang', 37, y=.76, wd=360, dt=0.6)], BLUE))
A(SAT(38, *NHNN, [w('TUẦN 21 – 25/12', 38, size=110, y=.2), w('NHNN BƠM RÒNG', 38, size=120, y=.32, dt=1.4, hl=['BƠM']),
                  big('36.555 TỶ', 38, y=.47, size=190, c='white', dt=2.8)], BLUEC, .28, z0=12, z1=16))
A(G(39, [bars(39, [51.5, 36.6], ['red', 'green'], ['3 TUẦN HÚT', 'TUẦN NÀY BƠM'], ['≈ 51.500 TỶ', '36.555 TỶ'], bw=300),
         big('ĐẢO CHIỀU', 39, y=.14, size=130, c='white', dt=0.4)], BLUE))
A(G(40, [w('LÃI SUẤT OMO', 40, size=120, y=.32), big('4,5%', 40, y=.48, size=230, c='white', dt=0.6), w('GIỮ NGUYÊN', 40, size=110, y=.64, dt=1.4)], BLUE))
A(P(41, 'p05_toa_nha_ngan_hang_dem', [w('LIÊN NGÂN HÀNG', 41, size=120, y=.2), w('GIÁ VỐN TĂNG VỌT', 41, size=120, y=.33, dt=1.2, hl=['TĂNG', 'VỌT'])], BLUEC, .28))
A(G(42, [bars(42, [4.2, 8.7, 8.7], ['gray', 'red', 'red'], ['QUA ĐÊM', '2 TUẦN', '1 THÁNG'], ['≈ 4,2%', '≈ 8,7%', '≈ 8,7%'], bw=230),
         big('LIÊN NGÂN HÀNG 24/12', 42, y=.14, size=100, c='white', dt=0.4)], BLUE))
A(G(43, [w('MỘT TUẦN TRƯỚC · QUA ĐÊM', 43, size=96, y=.3), big('≈ 1,5%', 43, y=.46, size=220, c='white', dt=1.0)], BLUE))
A(G(44, [art(44, 'NHNN hoán đổi ngoại tệ thêm 1 đợt 7 ngày, tối đa 1 tỷ USD', 'Thời báo Tài chính VN 25/12/2026',
             ['Cung ứng ngày 28/12, đáo hạn dự kiến 4/1/2027.']), cut('c05_cua_ket_ngan_hang', 44, y=.8, wd=360, dt=1.6)], BLUE))
A(G(45, [w('TỶ GIÁ TRUNG TÂM', 45, size=120, y=.28), big('25.701', 45, y=.44, size=220, c='white', dt=0.8),
         w('-24 ĐỒNG SO TUẦN TRƯỚC', 45, size=100, y=.6, dt=2.4, hl=['-24'])], BLUE))
A(G(46, [w('ĐIỀU ĐÁNG CHÚ Ý', 46, size=130, y=.38, hl=['ĐÁNG', 'CHÚ', 'Ý']),
         w('KHÔNG NẰM Ở CON SỐ BƠM RÒNG', 46, size=100, y=.54, dt=0.8, strike=['BƠM', 'RÒNG'])], GOLD))
A(G(47, [w('VAY ĐÁO HẠN SANG 2027', 47, size=110, y=.28, hl=['2027']), big('ĐẮT GẤP ĐÔI', 47, y=.44, size=170, c='white', dt=1.4),
         w('SO VỚI QUA ĐÊM', 47, size=110, y=.58, dt=2.6)], RED))
A(P(48, 'p06_xep_hang_atm', [w('THIẾU TIỀN CHO', 48, size=120, y=.18), w('CHỐT SỔ CUỐI NĂM', 48, size=110, y=.3, dt=1.6, hl=['CHỐT', 'SỔ']),
                             w('RÚT TIỀN TRƯỚC TẾT', 48, size=110, y=.41, dt=3.2, hl=['TẾT'])], BLUEC, .26))
A(SAT(49, *NHNN, [w('GÓC NHÌN CỦA MÌNH', 49, size=120, y=.22, hl=['GÓC', 'NHÌN']),
                  w('LÃI TIẾT KIỆM KHÓ GIẢM SÂU', 49, size=100, y=.34, dt=1.4, hl=['KHÓ'])], BLUEC, .28, z0=13, z1=16))
A(G(50, [w('SAU 4/1', 50, size=140, y=.26), w('LIÊN NGÂN HÀNG HẠ NHIỆT', 50, size=104, y=.4, dt=1.0),
         big('ÁP LỰC DỊU', 50, y=.56, size=160, dt=2.4), cut('c08_mui_ten_xanh', 50, y=.78, wd=220, base=C2, dt=1.6)], TEAL))
A(G(51, [w('1 THÁNG VẪN TRÊN 8%', 51, size=110, y=.24, hl=['8%']), w('SANG GIỮA THÁNG 1', 51, size=110, y=.36, dt=1.4),
         w('NGÂN HÀNG NHỎ CHÀO LÃI CAO', 51, size=100, y=.5, dt=3.2, hl=['LÃI', 'CAO']), cut('c06_heo_dat', 51, y=.76, wd=320, base=C8, dt=2.0)], BLUE))
# --- 04 THƯỞNG TẾT
A(G(52, [big('04', 52, y=.3, size=260), w('THƯỞNG TẾT', 52, size=150, y=.52, hl=['TẾT']),
         cut('c06_phong_bi_thuong', 52, y=.76, wd=360, dt=0.6)], TEAL))
A(P(53, 'p07_nhan_thuong_tet', [w('TẾT NGUYÊN ĐÁN 2027', 53, size=110, y=.18), big('8,91 TRIỆU', 53, y=.32, size=180, dt=1.6),
                                w('BÌNH QUÂN · +4%', 53, size=110, y=.46, dt=3.4, hl=['+4%'])], TEALC, .26))
A(G(54, [w('TẾT DƯƠNG LỊCH', 54, size=120, y=.28), big('1,39 TRIỆU', 54, y=.44, size=180, c='white', dt=0.8),
         w('+21%', 54, size=130, y=.6, dt=2.0, hl=['+21%'])], TEAL))
A(G(55, [art(55, 'Lương bình quân 2026 khoảng 10,85 triệu đồng/tháng, tăng 12%', 'Bộ Nội vụ · họp báo Chính phủ 2/12/2026 (VnEconomy, Báo Văn hóa)',
             ['Thưởng Tết Nguyên đán bình quân 8,91 triệu, năm trước 8,53 triệu.']), cut('c07_bieu_do_tron', 55, y=.8, wd=340, dt=1.6)], TEAL))
A(G(56, [w('THỬ TÍNH NHANH', 56, size=120, y=.18, hl=['TÍNH']), w('8,91 CHIA 10,85', 56, size=120, y=.31, dt=1.2),
         big('≈ 0,82 THÁNG LƯƠNG', 56, y=.48, size=130, c='white', dt=3.6), cut('c09_may_tinh_xu', 56, y=.74, wd=360, base=C23, dt=0.6)], GOLD))
A(G(57, [w('ĐIỀU ĐÁNG CHÚ Ý', 57, size=130, y=.38, hl=['ĐÁNG', 'CHÚ', 'Ý']),
         w('KHÔNG NẰM Ở MỨC 1,8 TỶ', 57, size=110, y=.54, dt=0.8, strike=['1,8', 'TỶ'])], GOLD))
A(G(58, [bars(58, [12, 4], ['green', 'gray'], ['LƯƠNG', 'THƯỞNG TẾT'], ['+12%', '+4%']),
         big('TĂNG KHÔNG ĐỀU', 58, y=.14, size=120, c='white', dt=0.4)], TEAL))
A(P(59, 'p10_chia_tien_phong_bi', [w('GÓC NHÌN CỦA MÌNH', 59, size=120, y=.18, hl=['GÓC', 'NHÌN']),
                                   w('CHIA THƯỞNG TRƯỚC KHI NHẬN', 59, size=100, y=.31, dt=1.4, hl=['CHIA'])], TEALC, .26))
A(G(60, [cut('c07_bieu_do_tron', 60, y=.3, wd=520, anim='pop'), w('CHI TIÊU TẾT', 60, size=110, y=.54, dt=0.4),
         w('TRẢ NỢ LÃI CAO', 60, size=110, y=.64, dt=1.4, hl=['NỢ']), w('ĐỂ DÀNH · KỲ HẠN NGẮN', 60, size=104, y=.74, dt=2.6)], TEAL))
# --- KẾT
A(P(61, 'p08_mua_sam_tet', [w('NHÀ ĐẦU TƯ NHỎ', 61, size=130, y=.4), w('NÊN NHÌN THẾ NÀO?', 61, size=130, y=.54, dt=0.8, hl=['THẾ', 'NÀO?'])], TEALC, .24))
A(G(62, [big('1', 62, y=.2, size=220), w('ĐỪNG PHẢN ỨNG QUÁ MỨC', 62, size=110, y=.38, dt=0.3, strike=['QUÁ', 'MỨC']),
         w('CHỜ VÀI PHIÊN SAU CHUYỂN SÀN', 62, size=92, y=.5, dt=1.8), cut('c10_bang_dien_mini', 62, y=.76, wd=360, dt=1.0)], TEAL))
A(G(63, [big('2', 63, y=.2, size=220), w('CỔ PHIẾU MÌNH GIỮ', 63, size=120, y=.38, dt=0.3), w('THUỘC BẢNG NÀO?', 63, size=120, y=.5, dt=1.0, hl=['BẢNG']),
         cut('c09_hai_bac_ke', 63, y=.76, wd=360, dt=0.8)], TEAL))
A(G(64, [big('3', 64, y=.2, size=220), w('ƯU TIÊN KỲ HẠN NGẮN', 64, size=110, y=.36, dt=0.3, hl=['NGẮN']),
         w('ĐỪNG VAY THÊM ĐỂ BẮT ĐÁY', 64, size=100, y=.48, dt=2.0, strike=['VAY', 'THÊM']),
         cut('c06_heo_dat', 64, y=.76, wd=320, base=C8, dt=1.2)], TEAL))
A(SAT(65, *BT, [w('TIỀN THƯỞNG TẾT NĂM NAY', 65, size=100, y=.24), w('BẠN DÙNG VÀO VIỆC GÌ?', 65, size=110, y=.37, dt=1.6, hl=['VIỆC', 'GÌ?'])], TEALC, .28, z0=11, z1=16))
A(G(66, [w('BÌNH LUẬN CHO MÌNH BIẾT NHÉ', 66, size=110, y=.5, maxw=940, hl=['BÌNH', 'LUẬN']), cut('c08_tui_mua_sam_tet', 66, y=.76, wd=420, dt=0.4)], TEAL))
A(G(67, [w('CHIA SẺ GÓC NHÌN', 67, size=110, y=.44), w('KHÔNG PHẢI KHUYẾN NGHỊ ĐẦU TƯ', 67, size=90, y=.55, dt=1.0)], 'gray'))

thumb = dict(lines=[dict(t='299 MÃ', c='white', size=116),
                    dict(t='SANG HOSE', c='red', size=110),
                    dict(t='NGÂN HÀNG 8,7%', c='yellow', size=96)],
             img=(FALLBACK['p01_san_giao_dich_moi'][0] + FALLBACK['p01_san_giao_dich_moi'][1] if 'p01_san_giao_dich_moi' in MISSING
                  else C + 'p01_san_giao_dich_moi') + '.jpg', chip='Nhận định 27/12')
spec = dict(d, scenes=S, music_db=-30, tint='green', thumb=thumb)
print(json.dumps(spec, ensure_ascii=False))
