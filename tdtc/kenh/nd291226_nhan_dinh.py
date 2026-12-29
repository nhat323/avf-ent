#!/usr/bin/env python3
"""Spec collage: Nhận định 29/12/2026 (thứ Ba): CHỨNG KHOÁN – phiên đầu 712 mã chung HOSE (28/12: VN-Index -16,2 về 1.556,94,
398 giảm/108 tăng, 70 sàn; 4 mã trụ góp hơn 13 điểm), bộ lọc Prime 153 / Standard 559 (22/299 mã HNX), bài toán năm 2026
(-12,8% so 1.784,49; T12 -5,8%; khối ngoại bán ròng hơn 133.000 tỷ; P/E 9,7), tuần đầu 2027 (nghỉ 1–3/1, VNPrime 4/1,
hoán đổi 7 ngày đáo hạn 4/1). Mở kiểu C (vệ tinh lao vào HOSE Q1 + phủ đỏ, big "70 MÃ NẰM SÀN")."""
import json, sys

d = json.load(open(sys.argv[1], encoding='utf-8'))
C = 'cp/nd291226/'
C27 = 'cp/nd271226/'
C24 = 'cp/nd241226/'
C23 = 'cp/nd231226/'
C19 = 'cp/nd191226/'
C18 = 'cp/nd181226/'
C16 = 'cp/nd161226/'
MISSING = set()
FALLBACK = {}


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
HNX = (21.0236, 105.8585)       # Sở GDCK Hà Nội
NHNN = (21.0262, 105.8556)      # Ngân hàng Nhà nước, Hà Nội
NH = (10.7740, 106.7030)        # Bến Nghé – phố ngân hàng Q1
S = []
A = S.append
# --- MỞ (C): vệ tinh lao vào HOSE + phủ đỏ
A(dict(at=None, bg='sat', lat=HOSE[0], lon=HOSE[1], z0=10, z1=16, zoom_dur=2.4, overlay=REDC, overlay_a=.28,
       el=[w('SỞ GDCK TP.HCM · 28/12', None, size=96, y=.18, dt=-0.3), big('70 MÃ NẰM SÀN', None, y=.34, size=140, c='white', dt=-0.3),
           w('712 MÃ CHUNG SÀN', 0, size=120, y=.48, dt=1.6, hl=['712'])]))
S[0]['at'] = 0
A(G(1, [w('VN-INDEX ĐÓNG CỬA', 1, size=110, y=.26), big('1.556,94', 1, y=.42, size=220, c='white', dt=0.6),
        w('THẤP NHẤT TỪ ĐẦU NĂM', 1, size=110, y=.58, dt=2.0, hl=['THẤP', 'NHẤT']), cut('c01_mui_ten_xuyen_san', 1, y=.8, wd=380, dt=1.0)], RED))
A(G(2, [w('SO VỚI CUỐI NĂM 2025', 2, size=110, y=.3), big('≈ -13%', 2, y=.47, size=240, c='white', dt=1.0),
        cut('c08_bieu_do_nen', 2, y=.74, wd=380, base=C16, dt=1.4)], RED))
A(G(3, [cut('c05_lich_cuoi_nam', 3, y=.34, wd=560, anim='pop'), w('NĂM 2026 CÒN', 3, size=120, y=.6, dt=0.4),
        w('3 PHIÊN GIAO DỊCH', 3, size=120, y=.71, dt=1.2, hl=['3'])], GOLD))
A(P(4, 'p05_ghe_hang_dau', [w('CHIA HAI HẠNG', 4, size=130, y=.18, hl=['HAI']),
                            w('BẢNG CHÍNH · BẢNG TIÊU CHUẨN', 4, size=96, y=.31, dt=2.4)], GOLDC, .22))
A(P(5, 'p03_phong_moi_gioi', [w('TIỀN CHẢY VỀ ĐÂU?', 5, size=130, y=.2, hl=['ĐÂU?'])], REDC, .24))
A(G(6, [w('HÔM NAY · 4 CHUYỆN', 6, size=110, y=.16, hl=['4']),
        w('01 CHUYỂN SÀN', 6, size=110, y=.3, dt=1.0, hl=['01']), w('02 HAI BẢNG', 6, size=110, y=.41, dt=1.8, hl=['02']),
        w('03 CẢ NĂM 2026', 6, size=110, y=.52, dt=2.6, hl=['03']), w('04 ĐẦU NĂM 2027', 6, size=110, y=.63, dt=3.6, hl=['04']),
        cut('c10_bang_dien_mini', 6, y=.83, wd=300, base=C27, dt=0.6)], 'gray'))
# --- 01 CHUYỂN SÀN
A(G(7, [big('01', 7, y=.3, size=260), w('PHIÊN CHUYỂN SÀN', 7, size=130, y=.52, hl=['CHUYỂN', 'SÀN']),
        cut('c10_ke_hang_lon', 7, y=.76, wd=260, dt=0.6)], RED))
A(SAT(8, *HOSE, [w('299 MÃ TỪ SÀN HÀ NỘI', 8, size=110, y=.2), big('712 MÃ', 8, y=.36, size=220, c='white', dt=2.6)], GREENC, .26, z0=12, z1=16))
A(G(9, [w('BUỔI SÁNG KHÁ ÊM', 9, size=120, y=.28), w('CÓ LÚC GẦN', 9, size=110, y=.4, dt=1.4),
        big('1.584', 9, y=.55, size=230, c='white', dt=2.0), cut('c09_cau_thang_len', 9, y=.78, wd=340, dt=1.0)], GREEN))
A(P(10, 'p03_phong_moi_gioi', [w('TỪ 13 GIỜ 30', 10, size=130, y=.18), w('BÁN DỒN DẬP', 10, size=130, y=.31, dt=1.4, hl=['DỒN', 'DẬP'])], REDC, .26))
A(G(11, [art(11, 'VN-Index giảm 16,2 điểm (-1,03%) về 1.556,94 điểm', 'Phiên 28/12/2026 · VTV, Vietstock, Công Luận',
             ['Có lúc tăng hơn 10 điểm trong phiên sáng.']), cut('c01_mui_ten_xuyen_san', 11, y=.8, wd=320, dt=1.6)], RED))
A(G(12, [bars(12, [398, 108], ['red', 'green'], ['MÃ GIẢM', 'MÃ TĂNG'], ['398', '108'], bw=300),
         big('70 MÃ GIẢM SÀN', 12, y=.14, size=120, c='white', dt=3.0)], RED))
A(P(13, 'p02_nha_dau_tu_lo_lang', [w('NGÂN HÀNG · TÀI CHÍNH', 13, size=104, y=.18), w('CÔNG NGHỆ', 13, size=130, y=.3, dt=1.4, hl=['CÔNG', 'NGHỆ'])], REDC, .24))
A(G(14, [w('ĐIỀU ĐÁNG CHÚ Ý', 14, size=130, y=.38, hl=['ĐÁNG', 'CHÚ', 'Ý']),
         w('KHÔNG NẰM Ở 16 ĐIỂM', 14, size=110, y=.54, dt=0.8, strike=['16', 'ĐIỂM'])], GOLD))
A(G(15, [cut('c02_cot_chong', 15, y=.36, wd=640, anim='pop'), w('VÀI MÃ TRỤ', 15, size=130, y=.62, dt=0.6),
         w('CHE BỚT MỨC GIẢM', 15, size=120, y=.73, dt=1.8, hl=['CHE'])], GOLD))
A(G(16, [w('1 MÃ BẤT ĐỘNG SẢN', 16, size=110, y=.24), big('+3%', 16, y=.4, size=230, dt=1.2),
         w('GÓP KHOẢNG 10 ĐIỂM', 16, size=110, y=.56, dt=2.6, hl=['10'])], GREEN))
A(G(17, [bars(17, [16.2, 29.6], ['red', 'red'], ['THỰC TẾ', 'NẾU KHÔNG CÓ 4 MÃ'], ['-16,2', '≈ -29,6'], bw=300),
         big('4 MÃ TRỤ GÓP HƠN 13 ĐIỂM', 17, y=.14, size=84, c='white', dt=0.4)], RED))
A(G(18, [w('KHỚP LỆNH', 18, size=130, y=.26), big('≈ 10.400 TỶ', 18, y=.42, size=170, c='white', dt=0.8),
         w('TĂNG KHOẢNG 14%', 18, size=120, y=.58, dt=2.4, hl=['14%'])], GREEN))
A(P(19, 'p07_nguoi_tre_xem_app', [w('TIỀN ĐÃ QUAY LẠI?', 19, size=130, y=.2, hl=['QUAY', 'LẠI?'])], GREENC, .22))
A(G(20, [cut('c10_ke_hang_lon', 20, y=.36, wd=380, anim='pop'), w('HOSE CỘNG THÊM', 20, size=120, y=.64, dt=0.6),
         w('GẦN 300 MÃ', 20, size=130, y=.75, dt=2.0, hl=['300'])], GOLD))
A(G(21, [w('RỔ LỚN HƠN', 21, size=140, y=.32, hl=['LỚN']), w('TIỀN THẬT CHƯA TĂNG', 21, size=120, y=.46, dt=1.2, strike=['CHƯA', 'TĂNG'])], GOLD))
A(SAT(22, *HOSE, [w('GÓC NHÌN CỦA MÌNH', 22, size=120, y=.2, hl=['GÓC', 'NHÌN']),
                  w('TRỤ XANH LÀ TẤM ÁO CHE', 22, size=104, y=.33, dt=2.6), w('CHƯA PHẢI TÍN HIỆU ĐÁY', 22, size=104, y=.45, dt=4.4, strike=['ĐÁY'])], REDC, .3, z0=13, z1=17))
A(G(23, [bars(23, [30, 80, 100], ['red', 'gray', 'green'], ['HỖ TRỢ XA', 'HỖ TRỢ GẦN', 'KHÁNG CỰ'], ['1.500', '1.530', '1.580–1.600'], bw=240),
         big('VÙNG ĐIỂM CẦN NHỚ', 23, y=.14, size=110, c='white', dt=0.4)], BLUE))
A(G(24, [w('VƯỢT 1.600', 24, size=140, y=.28, hl=['1.600']), w('KÈM THANH KHOẢN THẬT', 24, size=110, y=.41, dt=1.4),
         w('MỚI NÓI CHUYỆN HỒI PHỤC', 24, size=104, y=.53, dt=3.0, hl=['HỒI', 'PHỤC']), cut('c09_cau_thang_len', 24, y=.76, wd=340, dt=2.0)], GREEN))
# --- 02 HAI BẢNG
A(G(25, [big('02', 25, y=.3, size=260), w('BỘ LỌC HAI BẢNG', 25, size=130, y=.52, hl=['HAI', 'BẢNG']),
         cut('c04_cai_pheu', 25, y=.77, wd=300, dt=0.6)], GOLD))
A(P(26, 'p04_chuyen_nha_van_phong', [w('TỪ 28/12', 26, size=130, y=.18), w('712 MÃ · 2 BẢNG', 26, size=130, y=.31, dt=1.6, hl=['2'])], GOLDC, .24))
A(G(27, [w('BẢNG CHÍNH', 27, size=130, y=.26, hl=['CHÍNH']), big('153 MÃ', 27, y=.42, size=220, c='white', dt=0.6),
         w('≈ 21,5%', 27, size=130, y=.58, dt=1.8), cut('c03_tu_hai_ngan', 27, y=.8, wd=320, dt=1.0)], GREEN))
A(G(28, [bars(28, [153, 559], ['green', 'gray'], ['BẢNG CHÍNH', 'TIÊU CHUẨN'], ['153', '559'], bw=300),
         big('≈ 78,5% LÀ TIÊU CHUẨN', 28, y=.14, size=96, c='white', dt=0.8)], GOLD))
A(G(29, [w('299 MÃ TỪ SÀN HÀ NỘI', 29, size=110, y=.24), w('LỌT BẢNG CHÍNH', 29, size=120, y=.36, dt=1.6),
         big('22 MÃ', 29, y=.52, size=230, c='white', dt=2.6), w('≈ 7,4%', 29, size=130, y=.67, dt=3.4, hl=['7,4%'])], RED))
A(G(30, [art(30, 'Tiêu chí vào bảng chính', 'HOSE · Báo Pháp luật VN, CafeF',
             ['Vốn góp từ 1.000 tỷ đồng.', 'Đủ tỷ lệ tự do chuyển nhượng hoặc room ngoại.', 'Không bị cảnh báo, kiểm soát, hạn chế.'], y=.4),
         cut('c04_cai_pheu', 30, y=.82, wd=260, dt=2.0)], GOLD))
A(G(31, [w('VNPRIME · VNSTANDARD', 31, size=110, y=.3, hl=['VNPRIME']), w('DỰ KIẾN TÍNH TỪ', 31, size=110, y=.42, dt=1.6),
         big('4/1/2027', 31, y=.57, size=200, c='white', dt=2.6)], BLUE))
A(G(32, [w('ĐIỀU ĐÁNG CHÚ Ý', 32, size=130, y=.38, hl=['ĐÁNG', 'CHÚ', 'Ý']),
         w('KHÔNG NẰM Ở TÊN BẢNG', 32, size=110, y=.54, dt=0.8, strike=['TÊN', 'BẢNG'])], GOLD))
A(P(33, 'p05_ghe_hang_dau', [w('TIÊU CHUẨN', 33, size=130, y=.18), w('KHÔNG CÓ NGHĨA LÀ XẤU', 33, size=110, y=.31, dt=1.2, strike=['XẤU']),
                             w('CÓ CẢ DN HÀNG CHỤC NGHÌN TỶ', 33, size=92, y=.43, dt=3.0)], GOLDC, .24))
A(G(34, [cut('c03_cai_ray_loc', 34, y=.36, wd=560, base=C27, anim='pop'), w('QUỸ CÓ THÊM', 34, size=120, y=.62, dt=0.4),
         w('MỘT KHUNG CHỌN LỌC', 34, size=120, y=.73, dt=1.4, hl=['CHỌN', 'LỌC'])], BLUE))
A(P(35, 'p06_phong_hop_quy', [w('CHỈ SỐ RIÊNG BẢNG CHÍNH', 35, size=100, y=.18), w('SẢN PHẨM BÁM THEO', 35, size=120, y=.31, dt=2.0, hl=['BÁM'])], BLUEC, .24))
A(SAT(36, *HOSE, [w('GÓC NHÌN CỦA MÌNH', 36, size=120, y=.2, hl=['GÓC', 'NHÌN']),
                  w('2027 PHÂN HÓA RÕ HƠN', 36, size=110, y=.33, dt=2.0, hl=['PHÂN', 'HÓA'])], GOLDC, .28, z0=12, z1=17))
A(G(37, [w('LÀM ĂN TỐT · ĐỦ TIÊU CHÍ', 37, size=100, y=.26), w('VẪN CÓ THỂ', 37, size=120, y=.38, dt=1.6),
         w('LÊN BẢNG CHÍNH', 37, size=130, y=.5, dt=2.4, hl=['BẢNG', 'CHÍNH']), cut('c09_hai_bac_ke', 37, y=.76, wd=360, base=C27, dt=1.6)], GREEN))
A(G(38, [w('ĐỪNG MUA VÌ TẤM NHÃN', 38, size=110, y=.36, strike=['NHÃN']), w('ĐỪNG BÁN VÌ TẤM NHÃN', 38, size=110, y=.5, dt=1.6, strike=['NHÃN']),
         cut('c03_tu_hai_ngan', 38, y=.76, wd=340, dt=0.8)], TEAL))
# --- 03 CẢ NĂM 2026
A(G(39, [big('03', 39, y=.3, size=260), w('BÀI TOÁN NĂM 2026', 39, size=130, y=.52, hl=['2026']),
         cut('c05_lich_cuoi_nam', 39, y=.77, wd=340, dt=0.6)], RED))
A(G(40, [w('31/12/2025', 40, size=130, y=.3), big('1.784,49', 40, y=.46, size=220, c='white', dt=1.0)], GREEN))
A(G(41, [bars(41, [284.5, 57], ['gray', 'red'], ['31/12/2025', '28/12/2026'], ['1.784,49', '1.556,94'], bw=300),
         big('≈ -12,8%', 41, y=.14, size=150, c='white', dt=2.4)], RED))
A(G(42, [bars(42, [3.47, 1.53, 5.11], ['red', 'red', 'red'], ['THÁNG 9', 'THÁNG 10', 'THÁNG 11'], ['-3,47%', '-1,53%', '-5,11%'], bw=240),
         big('3 THÁNG GIẢM LIỀN', 42, y=.14, size=110, c='white', dt=0.4)], RED))
A(G(43, [w('CUỐI THÁNG 11 · 1.652,64', 43, size=100, y=.26), w('THÁNG 12 ĐẾN NAY', 43, size=110, y=.38, dt=2.6),
         big('≈ -5,8%', 43, y=.54, size=230, c='white', dt=3.4)], RED))
A(G(44, [w('MUỐN THOÁT THÁNG GIẢM THỨ 4', 44, size=92, y=.26), w('3 PHIÊN PHẢI TĂNG', 44, size=120, y=.38, dt=2.4),
         big('HƠN 6%', 44, y=.54, size=230, c='white', dt=3.4)], GOLD))
A(P(45, 'p11_doanh_nhan_san_bay', [w('KHỐI NGOẠI BÁN RÒNG', 45, size=110, y=.18), big('133.000 TỶ', 45, y=.31, size=170, dt=1.0),
                                   w('NĂM THỨ 4 LIÊN TIẾP', 45, size=104, y=.44, dt=3.0, hl=['4'])], REDC, .26))
A(G(46, [w('THỬ TÍNH NHANH', 46, size=130, y=.38, hl=['TÍNH']), cut('c09_may_tinh_xu', 46, y=.66, wd=420, base=C23, anim='pop')], GOLD))
A(G(47, [w('ĐẦU NĂM · 100 TRIỆU', 47, size=110, y=.24), w('THEO SÁT VN-INDEX', 47, size=110, y=.36, dt=1.2),
         big('≈ 87 TRIỆU', 47, y=.52, size=190, c='white', dt=2.8), w('CHƯA TÍNH CỔ TỨC', 47, size=90, y=.65, dt=4.0)], RED))
A(G(48, [w('VỀ LẠI 100 TRIỆU', 48, size=120, y=.28), w('CẦN TĂNG', 48, size=120, y=.4, dt=1.0),
         big('≈ 14,6%', 48, y=.55, size=230, c='white', dt=1.6), w('KHÔNG PHẢI 12,8%', 48, size=110, y=.7, dt=3.0, strike=['12,8%'])], GOLD))
A(P(49, 'p08_so_tiet_kiem_ban', [w('TIẾT KIỆM 12 THÁNG · 5,2–5,3%', 49, size=90, y=.18), big('≈ 105 TRIỆU', 49, y=.31, size=170, dt=3.0)], TEALC, .24))
A(G(50, [bars(50, [87, 105], ['red', 'green'], ['THEO VN-INDEX', 'TIẾT KIỆM'], ['≈ 87 TR', '≈ 105 TR'], bw=300),
         big('CHÊNH GẦN 18 TRIỆU', 50, y=.14, size=110, c='white', dt=0.4)], TEAL))
A(G(51, [w('ĐIỀU ĐÁNG CHÚ Ý', 51, size=130, y=.38, hl=['ĐÁNG', 'CHÚ', 'Ý']),
         w('KHÔNG NẰM Ở CON SỐ LỖ', 51, size=110, y=.54, dt=0.8, strike=['LỖ'])], GOLD))
A(G(52, [w('MẶT BẰNG ĐỊNH GIÁ', 52, size=130, y=.38, hl=['ĐỊNH', 'GIÁ']), cut('c07_kinh_lup_bieu_do', 52, y=.64, wd=380, base=C18, dt=0.4)], BLUE))
A(G(53, [art(53, 'P/E của VN-Index khoảng 9,7 lần, tương đương đáy tháng 11/2022', 'SHS · 1thegioi 28/12/2026',
             ['Giá trên lợi nhuận: càng thấp, cổ phiếu càng rẻ so với lãi.']), cut('c08_luoi_do', 53, y=.8, wd=380, dt=1.6)], BLUE))
A(G(54, [bars(54, [177, 285], ['green', 'green'], ['KHỐI NGOẠI', 'TỰ DOANH'], ['≈ 177 TỶ', 'HƠN 285 TỶ'], bw=300),
         big('MUA RÒNG PHIÊN 28/12', 54, y=.14, size=100, c='white', dt=0.4)], GREEN))
A(SAT(55, *HOSE, [w('GÓC NHÌN CỦA MÌNH', 55, size=120, y=.2, hl=['GÓC', 'NHÌN']),
                  w('RẺ LÀ ĐIỀU KIỆN CẦN', 55, size=110, y=.33, dt=1.8), w('CHƯA PHẢI ĐIỀU KIỆN ĐỦ', 55, size=104, y=.45, dt=3.4, strike=['ĐỦ'])], BLUEC, .28, z0=12, z1=17))
A(P(56, 'p02_nha_dau_tu_lo_lang', [w('RẺ VẪN CÓ THỂ', 56, size=130, y=.18), w('RẺ THÊM', 56, size=150, y=.31, dt=1.0, hl=['THÊM'])], REDC, .26))
A(G(57, [w('TÍN HIỆU ĐÁNG TIN', 57, size=120, y=.24), w('MUA RÒNG NHIỀU PHIÊN', 57, size=110, y=.36, dt=1.6, hl=['NHIỀU', 'PHIÊN']),
         w('THANH KHOẢN TĂNG THẬT', 57, size=110, y=.48, dt=3.2, hl=['THẬT']), cut('c09_cau_thang_len', 57, y=.74, wd=340, dt=2.2)], GREEN))
# --- 04 ĐẦU NĂM 2027
A(G(58, [big('04', 58, y=.3, size=260), w('TUẦN ĐẦU NĂM 2027', 58, size=130, y=.52, hl=['2027']),
         cut('c07_phao_hoa', 58, y=.78, wd=200, dt=0.6)], BLUE))
A(P(59, 'p10_phao_hoa_saigon', [w('NGHỈ TẾT DƯƠNG LỊCH', 59, size=110, y=.18), big('1 – 3/1/2027', 59, y=.31, size=160, dt=2.0)], BLUEC, .2))
A(G(60, [w('NGÀY 4/1', 60, size=130, y=.28, hl=['4/1']), w('VNPRIME · VNSTANDARD', 60, size=110, y=.4, dt=1.0),
         w('BẮT ĐẦU ĐƯỢC TÍNH', 60, size=120, y=.52, dt=2.4), cut('c03_tu_hai_ngan', 60, y=.76, wd=340, dt=1.4)], BLUE))
A(SAT(61, *NHNN, [w('NGÂN HÀNG NHÀ NƯỚC', 61, size=110, y=.18), w('HOÁN ĐỔI NGOẠI TỆ 7 NGÀY', 61, size=96, y=.3, dt=2.0),
                  big('ĐÁO HẠN 4/1', 61, y=.44, size=150, c='white', dt=4.0)], BLUEC, .28, z0=12, z1=16))
A(G(62, [bars(62, [63, 14, 7], ['gray', 'gray', 'red'], ['16/12', '22/12', 'GẦN NHẤT'], ['63 NGÀY', '14 NGÀY', '7 NGÀY'], bw=240),
         big('KỲ HẠN HOÁN ĐỔI', 62, y=.14, size=120, c='white', dt=0.4)], BLUE))
A(G(63, [w('ĐIỀU ĐÁNG CHÚ Ý', 63, size=130, y=.38, hl=['ĐÁNG', 'CHÚ', 'Ý']),
         w('KHÔNG NẰM Ở LÃI QUA ĐÊM', 63, size=104, y=.54, dt=0.8, strike=['QUA', 'ĐÊM'])], GOLD))
A(P(64, 'p09_ngan_hang_cuoi_nam', [w('TIỀN RẺ CHƯA QUAY LẠI', 64, size=104, y=.18, hl=['RẺ']),
                                   w('KHÓ BÙNG NỔ NGAY', 64, size=120, y=.31, dt=2.4, strike=['BÙNG', 'NỔ'])], BLUEC, .26))
A(SAT(65, *NH, [w('GÓC NHÌN CỦA MÌNH', 65, size=120, y=.2, hl=['GÓC', 'NHÌN']), w('TIỀN DỊU SAU ĐÁO HẠN', 65, size=110, y=.33, dt=2.0),
                w('TÂM LÝ DỄ THỞ HƠN', 65, size=110, y=.45, dt=4.4, hl=['DỄ', 'THỞ'])], TEALC, .28, z0=12, z1=16))
A(G(66, [w('TIỀN VẪN CĂNG', 66, size=130, y=.26), big('1.500 – 1.530', 66, y=.42, size=150, c='white', dt=1.2),
         w('PHÉP THỬ QUAN TRỌNG', 66, size=110, y=.57, dt=2.8, hl=['PHÉP', 'THỬ']), cut('c08_luoi_do', 66, y=.78, wd=360, dt=2.0)], RED))
# --- KẾT
A(P(67, 'p12_gia_dinh_ke_hoach', [w('NHÀ ĐẦU TƯ NHỎ', 67, size=130, y=.4), w('NÊN NHÌN THẾ NÀO?', 67, size=130, y=.54, dt=0.8, hl=['THẾ', 'NÀO?'])], TEALC, .24))
A(G(68, [big('1', 68, y=.2, size=220), w('ĐỪNG CHỈ NHÌN VN-INDEX', 68, size=104, y=.38, dt=0.3, strike=['VN-INDEX']),
         w('NHÌN SỐ MÃ · THANH KHOẢN', 68, size=104, y=.5, dt=1.6, hl=['THANH', 'KHOẢN']), cut('c10_bang_dien_mini', 68, y=.76, wd=320, base=C27, dt=1.0)], TEAL))
A(G(69, [big('2', 69, y=.2, size=220), w('TẤM NHÃN LÀ BỘ LỌC ĐẦU', 69, size=100, y=.38, dt=0.3),
         w('SỨC KHỎE DOANH NGHIỆP', 69, size=110, y=.5, dt=2.4, hl=['SỨC', 'KHỎE']), cut('c04_cai_pheu', 69, y=.77, wd=260, dt=1.0)], TEAL))
A(G(70, [big('3', 70, y=.2, size=220), w('ĐỪNG VAY KÝ QUỸ', 70, size=120, y=.38, dt=0.3, strike=['VAY', 'KÝ', 'QUỸ']),
         w('ĐỂ BẮT ĐÁY CUỐI NĂM', 70, size=110, y=.5, dt=1.4), cut('c01_mui_ten_xuyen_san', 70, y=.76, wd=320, dt=1.0)], TEAL))
A(SAT(71, *HOSE, [w('3 PHIÊN CUỐI NĂM', 71, size=120, y=.2), w('HỒI LÊN HAY GIẢM TIẾP?', 71, size=110, y=.33, dt=1.6, hl=['HỒI', 'GIẢM'])], TEALC, .28, z0=11, z1=16))
A(G(72, [w('BÌNH LUẬN', 72, size=140, y=.44, hl=['BÌNH', 'LUẬN']), w('CHO MÌNH BIẾT NHÉ', 72, size=120, y=.55, dt=0.5), cut('c07_phao_hoa', 72, y=.76, wd=200, dt=0.4)], TEAL))
A(G(73, [w('CHIA SẺ GÓC NHÌN', 73, size=110, y=.44), w('KHÔNG PHẢI KHUYẾN NGHỊ ĐẦU TƯ', 73, size=90, y=.55, dt=1.0)], 'gray'))

thumb = dict(lines=[dict(t='712 MÃ CHUNG SÀN', c='white', size=66),
                    dict(t='70 MÃ NẰM SÀN', c='red', size=72),
                    dict(t='NĂM 2026 -12,8%', c='yellow', size=70)],
             img=C + 'p03_phong_moi_gioi.jpg', chip='Nhận định 29/12')
spec = dict(d, scenes=S, music_db=-30, tint='green', thumb=thumb)
print(json.dumps(spec, ensure_ascii=False))
