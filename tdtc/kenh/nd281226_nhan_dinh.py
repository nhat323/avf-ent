#!/usr/bin/env python3
"""Spec collage: Nhận định 28/12/2026 (thứ Hai): BẤT ĐỘNG SẢN 2026 – năm nghịch lý (VARS: 9T mở bán 104.400 +21,5%,
giao dịch 55.000 vs 87.600 cả 2025, Q3 hấp thụ 39,3%), cuộc đua giảm giá (-18% so đỉnh, HN 83%/HCM 58% dự án hạ giá,
12 DN nợ 370.000 tỷ +48%), lãi vay mua nhà 9–12%, thả nổi 13–15%, NOXH 910.933 căn; mốc 2027 (3 luật 1/7/2027,
hệ số K, 136.700 căn bàn giao). Mở kiểu A (ảnh chung cư tối đèn punch + phủ tím, big "104.400")."""
import json, sys

d = json.load(open(sys.argv[1], encoding='utf-8'))
C = 'cp/nd281226/'
C24 = 'cp/nd241226/'
C23 = 'cp/nd231226/'
C21 = 'cp/nd211226/'
C16 = 'cp/nd161226/'
C14 = 'cp/nd141226/'
C8 = 'cp/nd181226/'
C2 = 'cp/nd121226/'
MISSING = set(json.load(open(sys.argv[2]))) if len(sys.argv) > 2 else set()
FALLBACK = {'c01_toa_can_ho_toi': (C16, 'c01_thap_can_ho'), 'c02_the_gia_cat': (C16, 'c02_the_gia'),
            'c03_can_can_nha': (C8, 'c05_can_can'), 'c04_nha_qua_ta': (C21, 'c06_ke_ep_nha'),
            'c05_chia_khoa_ban_giao': (C16, 'c04_chum_chia_khoa'), 'c06_ba_cuon_luat': (C16, 'c05_bua_luat'),
            'c07_ban_do_quy_hoach': (C23, 'c05_ban_do_ghim'), 'c08_nha_xa_hoi': (C16, 'c01_thap_can_ho'),
            'c09_mui_ten_tim_xuong': (C21, 'c03_nha_mui_ten_xuong'), 'c10_nha_ton_kho': (C21, 'c01_chung_cu_xich'),
            'p01_chung_cu_toi_den': (C16, 'p01_can_ho_ven_song'), 'p02_sa_ban_vang': (C16, 'p07_can_ho_mau'),
            'p03_cap_doi_nhin_toa_nha': (C21, 'p05_vo_chong_xem_nha'), 'p04_le_mo_ban_vang': (C16, 'p02_phong_trong'),
            'p05_cong_truong_can_ho': (C21, 'p01_cong_truong_dang_do'), 'p06_tinh_lai_dem': (C21, 'p07_tinh_lai_bep'),
            'p07_quay_tu_van_vay': (C21, 'p06_ky_hop_dong_vay'), 'p08_nha_o_xa_hoi': (C16, 'p04_ha_noi_chung_cu'),
            'p09_ban_giao_can_ho': (C16, 'p02_phong_trong'), 'p10_nguoi_thue_nha': (C16, 'p09_cho_thue'),
            'p11_ban_luat': (C16, 'p10_gia_dinh'), 'p12_ha_noi_khu_do_thi': (C21, 'p03_can_ho_ha_noi')}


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
TT = (10.7738, 106.7215)        # Thủ Thiêm
KD = (10.8420, 106.8380)        # khu Đông – TP Thủ Đức
QH = (21.0373, 105.8370)        # Nhà Quốc hội, Ba Đình
NHNN = (21.0262, 105.8556)      # Ngân hàng Nhà nước, Hà Nội
UB = (10.7765, 106.7009)        # UBND TP.HCM
HNK = (21.0060, 105.8030)       # Trung Hòa – Nhân Chính, Hà Nội
PURC = [130, 50, 190]
S = []
A = S.append
# --- MỞ (A): ảnh chung cư tối đèn + punch + phủ tím
A(dict(at=None, bg='photo', src=(C + 'p01_chung_cu_toi_den.jpg') if 'p01_chung_cu_toi_den' not in MISSING else C16 + 'p01_can_ho_ven_song.jpg',
       punch=True, dim=.2, overlay=PURC, overlay_a=.26,
       el=[w('9 THÁNG 2026 · MỞ BÁN', None, size=100, y=.2, dt=-0.3), big('104.400', None, y=.35, size=230, c='white', dt=-0.3),
           w('SẢN PHẨM NHÀ Ở', 0, size=110, y=.49, dt=1.2, hl=['NHÀ', 'Ở'])]))
S[0]['at'] = 0
A(G(1, [cut('c01_toa_can_ho_toi', 1, y=.32, wd=520, anim='pop'), w('10 SẢN PHẨM MỞ BÁN', 1, size=110, y=.6, dt=0.4),
        w('CHỈ 4 CÓ NGƯỜI MUA', 1, size=120, y=.71, dt=1.8, hl=['4'])], PUR))
A(G(2, [w('GIÁ SO VỚI ĐẦU NĂM', 2, size=110, y=.3), big('≈ -13%', 2, y=.46, size=230, c='white', dt=0.6),
        cut('c09_mui_ten_tim_xuong', 2, y=.72, wd=320, dt=1.0)], RED))
A(P(3, 'p07_quay_tu_van_vay', [w('LÃI VAY MUA NHÀ', 3, size=120, y=.2), big('9 – 12%', 3, y=.36, size=200, dt=1.2)], BLUEC, .26))
A(P(4, 'p03_cap_doi_nhin_toa_nha', [w('NHÀ RẺ ĐI?', 4, size=140, y=.2, hl=['RẺ']), w('HAY NGƯỜI MUA ĐỨNG NGOÀI?', 4, size=104, y=.33, dt=1.6, hl=['ĐỨNG', 'NGOÀI?'])], PURC, .24))
A(G(5, [cut('c06_ba_cuon_luat', 5, y=.32, wd=520, anim='pop'), w('2027 · BA LUẬT MỚI', 5, size=120, y=.58, dt=0.6, hl=['2027']),
        w('TIỀN CHẢY VỀ ĐÂU?', 5, size=120, y=.69, dt=2.0, hl=['ĐÂU?'])], BLUE))
A(G(6, [w('HÔM NAY · 4 CHUYỆN', 6, size=110, y=.16, hl=['4']),
        w('01 NGHỊCH LÝ', 6, size=110, y=.3, dt=1.4, hl=['01']), w('02 GIẢM GIÁ', 6, size=110, y=.41, dt=2.0, hl=['02']),
        w('03 LÃI VAY', 6, size=110, y=.52, dt=2.6, hl=['03']), w('04 NĂM 2027', 6, size=110, y=.63, dt=3.2, hl=['04']),
        cut('c10_nha_ton_kho', 6, y=.82, wd=300, dt=0.6)], 'gray'))
# --- 01 NGHỊCH LÝ
A(G(7, [big('01', 7, y=.3, size=260), w('MỘT NĂM NGHỊCH LÝ', 7, size=130, y=.52, hl=['NGHỊCH', 'LÝ']),
        cut('c03_can_can_nha', 7, y=.76, wd=380, dt=0.6)], PUR))
A(G(8, [art(8, 'Chín tháng 2026: 104.400 sản phẩm mở bán mới, tăng 21,5%', 'VARS · VietTimes 25/12/2026',
            ['Bằng 81% nguồn cung cả năm 2025.']), cut('c01_toa_can_ho_toi', 8, y=.8, wd=320, dt=1.6)], PUR))
A(G(9, [bars(9, [1, 1.56, 2], ['gray', 'gray', 'red'], ['TB 2021–23', '2024', '2026'], ['MỐC', '≈ 1,56 LẦN', '2 LẦN'], bw=230),
        big('NGUỒN CUNG 9 THÁNG', 9, y=.14, size=96, c='white', dt=0.4)], PUR))
A(P(10, 'p02_sa_ban_vang', [w('GIAO DỊCH 9 THÁNG', 10, size=120, y=.2), big('≈ 55.000', 10, y=.36, size=210, dt=1.0)], PURC, .26))
A(G(11, [bars(11, [87.6, 55], ['gray', 'red'], ['CẢ NĂM 2025', '9 THÁNG 2026'], ['87.600', '55.000'], bw=300),
         big('SỐ GIAO DỊCH', 11, y=.14, size=130, c='white', dt=0.4)], RED))
A(G(12, [w('RIÊNG QUÝ III', 12, size=120, y=.2), w('12.520 GIAO DỊCH', 12, size=110, y=.32, dt=1.2),
         big('HẤP THỤ 39%', 12, y=.48, size=170, c='white', dt=2.6), w('GIẢM 3 QUÝ LIÊN TIẾP', 12, size=100, y=.62, dt=4.0, hl=['3'])], RED))
A(SAT(13, *HNK, [w('CĂN HỘ SƠ CẤP HÀ NỘI · QUÝ III', 13, size=86, y=.2), big('-76%', 13, y=.36, size=230, c='white', dt=1.6)], PURC, .26, z0=11, z1=15))
A(G(14, [bars(14, [76, 83], ['red', 'red'], ['HÀ NỘI', 'TP.HCM'], ['≈ 1.700 · -76%', '≈ 1.600 · -83%'], bw=300),
         big('GIAO DỊCH SƠ CẤP Q3', 14, y=.14, size=100, c='white', dt=0.4)], RED))
A(G(15, [w('ĐIỀU ĐÁNG CHÚ Ý', 15, size=130, y=.38, hl=['ĐÁNG', 'CHÚ', 'Ý']),
         w('KHÔNG PHẢI THIẾU NGƯỜI MUA', 15, size=104, y=.54, dt=0.8, strike=['THIẾU'])], GOLD))
A(P(16, 'p03_cap_doi_nhin_toa_nha', [w('HÀNG MỞ BÁN', 16, size=120, y=.2), w('KHÔNG KHỚP TÚI TIỀN', 16, size=120, y=.33, dt=1.2, hl=['TÚI', 'TIỀN'])], PURC, .26))
A(G(17, [art(17, 'Quý III: gần một nửa căn hộ mở bán mới có giá 70–100 triệu đồng/m²', 'VARS, SHS · VnExpress 15/12/2026',
             ['Hơn 21.400 căn hộ thương mại, khoảng 30% trên 100 triệu/m².']), cut('c02_the_gia_cat', 17, y=.8, wd=320, dt=1.6)], GOLD))
A(G(18, [w('CUNG TĂNG MẠNH', 18, size=120, y=.3), w('CHỦ YẾU HÀNG CAO CẤP', 18, size=120, y=.42, dt=1.0, hl=['CAO', 'CẤP']),
         cut('c01_toa_can_ho_toi', 18, y=.7, wd=420, dt=0.6)], PUR))
A(SAT(19, *TT, [w('GÓC NHÌN CỦA MÌNH', 19, size=120, y=.2, hl=['GÓC', 'NHÌN']),
                w('THIẾU NHÀ VỪA TÚI TIỀN', 19, size=110, y=.33, dt=2.2, hl=['VỪA', 'TÚI', 'TIỀN'])], PURC, .28, z0=11, z1=15))
A(G(20, [w('2027 VẪN DỒN VÀO', 20, size=110, y=.22), big('TRÊN 70 TRIỆU/M²', 20, y=.36, size=100, c='white', dt=1.0),
         w('TỒN KHO PHÌNH RA', 20, size=120, y=.5, dt=3.2, hl=['TỒN', 'KHO']), cut('c10_nha_ton_kho', 20, y=.74, wd=380, dt=3.0)], RED))
# --- 02 GIẢM GIÁ
A(G(21, [big('02', 21, y=.3, size=260), w('CUỘC ĐUA GIẢM GIÁ', 21, size=130, y=.52, hl=['GIẢM', 'GIÁ']),
         cut('c02_the_gia_cat', 21, y=.76, wd=360, dt=0.6)], RED))
A(G(22, [w('SO VỚI ĐỈNH QUÝ III/2025', 22, size=100, y=.28), big('≈ -18%', 22, y=.44, size=230, c='white', dt=1.0),
         cut('c09_mui_ten_tim_xuong', 22, y=.7, wd=300, dt=1.6)], RED))
A(SAT(23, *HNK, [w('HÀ NỘI · ≈ 700 DỰ ÁN', 23, size=110, y=.2), big('83% HẠ GIÁ', 23, y=.36, size=170, c='white', dt=1.8)], PURC, .26, z0=12, z1=16))
A(G(24, [bars(24, [83, 58], ['red', 'red'], ['HÀ NỘI', 'TP.HCM'], ['83%', '58%'], bw=300),
         big('DỰ ÁN HẠ GIÁ QUÝ IV', 24, y=.14, size=100, c='white', dt=0.4)], RED))
A(P(25, 'p04_le_mo_ban_vang', [w('CHIẾT KHẤU TỚI 30%', 25, size=110, y=.2, hl=['30%']),
                               w('TRẢ 1%/THÁNG · 32 THÁNG', 25, size=104, y=.33, dt=2.4)], PURC, .26))
A(G(26, [w('ĐIỀU ĐÁNG CHÚ Ý', 26, size=130, y=.38, hl=['ĐÁNG', 'CHÚ', 'Ý']),
         w('KHÔNG NẰM Ở MỨC CHIẾT KHẤU', 26, size=104, y=.54, dt=0.8, strike=['CHIẾT', 'KHẤU'])], GOLD))
A(G(27, [cut('c04_nha_qua_ta', 27, y=.34, wd=560, anim='pop'), w('SỨC KHỎE TÀI CHÍNH', 27, size=120, y=.6, dt=0.4, hl=['TÀI', 'CHÍNH'])], RED))
A(G(28, [art(28, '12 doanh nghiệp địa ốc nợ vay gần 370.000 tỷ, tăng 48% từ đầu năm', 'SHS · VnExpress 15/12/2026',
             ['Số liệu cuối tháng 9/2026.']), cut('c04_nha_qua_ta', 28, y=.8, wd=320, dt=1.6)], RED))
A(G(29, [bars(29, [48, 29], ['red', 'gray'], ['NỢ VAY', 'TỒN KHO'], ['+48%', '+29%'], bw=300),
         big('NỢ TĂNG NHANH HƠN', 29, y=.14, size=96, c='white', dt=0.4)], RED))
A(P(30, 'p02_sa_ban_vang', [w('ĐỔI NHÀ', 30, size=140, y=.2), w('LẤY TIỀN MẶT', 30, size=130, y=.33, dt=1.4, hl=['TIỀN', 'MẶT'])], REDC, .26))
A(G(31, [w('THỬ TÍNH NHANH', 31, size=120, y=.24, hl=['TÍNH']), w('CĂN HỘ GIẢ ĐỊNH', 31, size=110, y=.36, dt=0.8),
         big('5 TỶ', 31, y=.52, size=230, c='white', dt=1.4), cut('c09_may_tinh_xu', 31, y=.76, wd=320, base=C23, dt=0.6)], GOLD))
A(G(32, [w('CHIẾT KHẤU 30%', 32, size=120, y=.3), big('1,5 TỶ', 32, y=.46, size=230, dt=1.0)], GOLD))
A(G(33, [w('ĐI KÈM ĐIỀU KIỆN', 33, size=120, y=.26), w('THANH TOÁN NHANH', 33, size=120, y=.38, dt=1.2, hl=['NHANH']),
         w('CÓ SẴN TIỀN HOẶC VAY SỚM', 33, size=100, y=.52, dt=2.8), cut('c09_tui_tien_lo', 33, y=.76, wd=300, base=C21, dt=2.0)], GOLD))
A(G(34, [w('GÓI 1%/THÁNG', 34, size=120, y=.22), big('≈ 32%', 34, y=.38, size=210, c='white', dt=1.0),
         w('TRƯỚC KHI NHẬN NHÀ', 34, size=110, y=.53, dt=1.8), w('PHẦN CÒN LẠI TRẢ KHI BÀN GIAO', 34, size=92, y=.64, dt=3.4, hl=['BÀN', 'GIAO'])], GOLD))
A(SAT(35, *KD, [w('GÓC NHÌN CỦA MÌNH', 35, size=120, y=.2, hl=['GÓC', 'NHÌN']),
                w('NHÌN GIÁ CHỐT THẬT', 35, size=120, y=.33, dt=1.6, hl=['CHỐT', 'THẬT']),
                w('ĐỪNG NHÌN TỜ RƠI', 35, size=110, y=.45, dt=3.6, strike=['TỜ', 'RƠI'])], PURC, .28, z0=11, z1=15))
A(G(36, [w('GIẢM SÂU LIÊN TỤC', 36, size=120, y=.24), w('CHỦ ĐẦU TƯ CẦN TIỀN?', 36, size=110, y=.36, dt=1.6, hl=['CẦN', 'TIỀN?']),
         w('SOI PHÁP LÝ · TIẾN ĐỘ', 36, size=110, y=.5, dt=3.6, hl=['PHÁP', 'LÝ']), cut('c05_kinh_lup_hop_dong', 36, y=.76, wd=360, base=C24, dt=2.6)], PUR))
# --- 03 LÃI VAY
A(G(37, [big('03', 37, y=.3, size=260), w('LÃI VAY · NÚT THẮT', 37, size=130, y=.52, hl=['NÚT', 'THẮT']),
         cut('c04_nha_qua_ta', 37, y=.76, wd=340, dt=0.6)], BLUE))
A(G(38, [art(38, 'Một ngân hàng lớn cho vay mua nhà khoảng 10–12%/năm trong 6–24 tháng đầu', 'Khảo sát VnBusiness tháng 12/2026',
             ['Nơi khác phổ biến 9–10%, có nơi 11,5–11,9%.']), cut('c05_chia_khoa_ban_giao', 38, y=.8, wd=320, dt=1.6)], BLUE))
A(P(39, 'p07_quay_tu_van_vay', [w('LÃI ƯU ĐÃI', 39, size=130, y=.2), big('9 – 12%', 39, y=.35, size=200, dt=0.8)], BLUEC, .26))
A(G(40, [w('HẾT ƯU ĐÃI · THẢ NỔI', 40, size=110, y=.3), big('13 – 15%', 40, y=.46, size=200, c='white', dt=1.0)], RED))
A(G(41, [w('THỬ TÍNH NHANH', 41, size=120, y=.24, hl=['TÍNH']), w('KHOẢN VAY GIẢ ĐỊNH', 41, size=110, y=.36, dt=0.8),
         big('2 TỶ', 41, y=.52, size=230, c='white', dt=1.4), cut('c09_may_tinh_xu', 41, y=.76, wd=320, base=C23, dt=0.6)], GOLD))
A(P(42, 'p06_tinh_lai_dem', [w('LÃI 10%', 42, size=130, y=.18), big('≈ 16,7 TRIỆU', 42, y=.32, size=150, dt=1.0),
                             w('MỖI THÁNG · CHƯA KỂ GỐC', 42, size=100, y=.45, dt=2.4)], BLUEC, .26))
A(G(43, [bars(43, [16.7, 23.3], ['gray', 'red'], ['LÃI 10%', 'LÃI 14%'], ['16,7 TR', '23,3 TR'], bw=300),
         big('TIỀN LÃI MỖI THÁNG', 43, y=.14, size=96, c='white', dt=0.4)], BLUE))
A(G(44, [w('CHÊNH MỖI THÁNG', 44, size=110, y=.24), big('≈ 6,7 TRIỆU', 44, y=.38, size=170, c='white', dt=0.8),
         w('MỖI NĂM KHOẢNG', 44, size=110, y=.52, dt=2.2), big('80 TRIỆU', 44, y=.65, size=170, dt=2.8)], RED))
A(G(45, [w('ĐIỀU ĐÁNG CHÚ Ý', 45, size=130, y=.38, hl=['ĐÁNG', 'CHÚ', 'Ý']),
         w('KHÔNG NẰM Ở LÃI NĂM ĐẦU', 45, size=104, y=.54, dt=0.8, strike=['NĂM', 'ĐẦU'])], GOLD))
A(P(46, 'p06_tinh_lai_dem', [w('NHỮNG NĂM SAU ƯU ĐÃI', 46, size=104, y=.2), w('KHOẢN NỢ THẬT', 46, size=130, y=.33, dt=1.6, hl=['NỢ', 'THẬT'])], REDC, .26))
A(P(47, 'p08_nha_o_xa_hoi', [w('NHÀ Ở XÃ HỘI', 47, size=130, y=.2), w('ĐIỂM SÁNG', 47, size=130, y=.33, dt=1.0, hl=['SÁNG'])], TEALC, .24))
A(G(48, [w('947 DỰ ÁN · HƠN 910.000 CĂN', 48, size=96, y=.24), big('≈ 91%', 48, y=.4, size=230, c='white', dt=1.6),
         w('MỤC TIÊU 1 TRIỆU CĂN', 48, size=110, y=.56, dt=3.0), cut('c08_nha_xa_hoi', 48, y=.78, wd=340, dt=1.0)], TEAL))
A(SAT(49, *NHNN, [w('GÓC NHÌN CỦA MÌNH', 49, size=120, y=.2, hl=['GÓC', 'NHÌN']),
                  w('NỬA ĐẦU 2027', 49, size=120, y=.33, dt=1.6), w('LÃI VAY KHÓ GIẢM SÂU', 49, size=110, y=.45, dt=2.8, hl=['KHÓ'])], BLUEC, .28, z0=12, z1=16))
A(G(50, [w('TÍNH THEO LÃI THẢ NỔI', 50, size=110, y=.26, hl=['THẢ', 'NỔI']), w('TRẢ NỢ DƯỚI', 50, size=110, y=.38, dt=2.0),
         big('40% THU NHẬP', 50, y=.52, size=160, c='white', dt=2.8)], TEAL))
A(G(51, [w('CHỈ CHỊU ĐƯỢC LÃI ƯU ĐÃI', 51, size=100, y=.3), big('QUÁ SỨC', 51, y=.46, size=210, dt=1.6),
         cut('c04_nha_qua_ta', 51, y=.72, wd=340, dt=1.0)], RED))
# --- 04 NĂM 2027
A(G(52, [big('04', 52, y=.3, size=260), w('NHỮNG MỐC 2027', 52, size=130, y=.52, hl=['2027']),
         cut('c06_ba_cuon_luat', 52, y=.76, wd=360, dt=0.6)], BLUE))
A(SAT(53, *QH, [w('21/11 · QUỐC HỘI THÔNG QUA', 53, size=96, y=.18), w('ĐẤT ĐAI · NHÀ Ở · KINH DOANH BĐS', 53, size=86, y=.3, dt=2.2),
                big('HIỆU LỰC 1/7/2027', 53, y=.44, size=100, c='white', dt=5.0)], BLUEC, .28, z0=11, z1=16))
A(SAT(54, *UB, [w('TP.HCM · TỪ 1/1/2027', 54, size=110, y=.2), w('HỆ SỐ ĐIỀU CHỈNH GIÁ ĐẤT MỚI', 54, size=92, y=.33, dt=1.8, hl=['GIÁ', 'ĐẤT'])], PURC, .26, z0=12, z1=16))
A(G(55, [w('HÀ NỘI · HỆ SỐ BIẾN ĐỘNG', 55, size=100, y=.28), big('0,85 – 1,5', 55, y=.44, size=200, c='white', dt=1.2),
         cut('c07_ban_do_quy_hoach', 55, y=.72, wd=420, dt=0.8)], PUR))
A(G(56, [art(56, 'Từ 2028, bảng giá đất và hệ số K dự kiến điều chỉnh 3 năm một lần', 'Luật Đất đai sửa đổi · VnExpress 15/12/2026',
             ['Thay vì điều chỉnh hằng năm như hiện nay.']), cut('c06_ba_cuon_luat', 56, y=.8, wd=320, dt=1.6)], BLUE))
A(P(57, 'p09_ban_giao_can_ho', [w('2027 · CĂN HỘ BÀN GIAO', 57, size=104, y=.18), big('≈ 136.700', 57, y=.32, size=190, dt=2.0),
                                w('GẤP HƠN 2 LẦN 2026', 57, size=110, y=.46, dt=3.8, hl=['2'])], PURC, .26))
A(G(58, [w('ĐIỀU ĐÁNG CHÚ Ý', 58, size=130, y=.38, hl=['ĐÁNG', 'CHÚ', 'Ý']),
         w('KHÔNG NẰM Ở NHÀ MỚI', 58, size=110, y=.54, dt=0.8, strike=['NHÀ', 'MỚI'])], GOLD))
A(G(59, [cut('c05_chia_khoa_ban_giao', 59, y=.32, wd=520, anim='pop'), w('NHẬN NHÀ', 59, size=130, y=.58, dt=0.4),
         w('TRẢ ĐỦ GỐC · LÃI', 59, size=120, y=.69, dt=1.6, hl=['GỐC', 'LÃI'])], PUR))
A(P(60, 'p10_nguoi_thue_nha', [w('KHÔNG CHO THUÊ ĐƯỢC', 60, size=110, y=.2), w('PHẢI BÁN LẠI', 60, size=130, y=.33, dt=1.6, hl=['BÁN', 'LẠI'])], REDC, .26))
A(SAT(61, *TT, [w('GÓC NHÌN CỦA MÌNH', 61, size=120, y=.2, hl=['GÓC', 'NHÌN']), w('LÃI HẠ NỬA CUỐI 2027', 61, size=110, y=.33, dt=1.4),
                w('PHỤC HỒI · PHÂN HÓA MẠNH', 61, size=100, y=.45, dt=3.4, hl=['PHÂN', 'HÓA'])], PURC, .28, z0=12, z1=16))
A(G(62, [w('LÃI ĐỨNG YÊN', 62, size=130, y=.26), w('NGƯỜI MUA Ở THỰC', 62, size=120, y=.38, dt=1.2),
         big('CÓ LỢI THẾ ĐÀM PHÁN', 62, y=.54, size=96, c='white', dt=2.8), cut('c03_can_can_nha', 62, y=.76, wd=360, dt=1.4)], TEAL))
# --- KẾT
A(P(63, 'p12_ha_noi_khu_do_thi', [w('NHÀ ĐẦU TƯ NHỎ', 63, size=130, y=.4), w('NÊN NHÌN THẾ NÀO?', 63, size=130, y=.54, dt=0.8, hl=['THẾ', 'NÀO?'])], TEALC, .24))
A(G(64, [big('1', 64, y=.2, size=220), w('SO GIÁ CHỐT THẬT', 64, size=120, y=.38, dt=0.3, hl=['CHỐT', 'THẬT']),
         w('ĐỪNG NHÌN GIÁ RAO', 64, size=110, y=.5, dt=1.4, strike=['GIÁ', 'RAO']), cut('c02_the_gia_cat', 64, y=.76, wd=320, dt=1.0)], TEAL))
A(G(65, [big('2', 65, y=.2, size=220), w('TÍNH THEO LÃI THẢ NỔI', 65, size=110, y=.38, dt=0.3, hl=['THẢ', 'NỔI']),
         w('KHÔNG THEO LÃI NĂM ĐẦU', 65, size=104, y=.5, dt=1.6, strike=['NĂM', 'ĐẦU']), cut('c09_may_tinh_xu', 65, y=.76, wd=320, base=C23, dt=1.0)], TEAL))
A(G(66, [big('3', 66, y=.2, size=220), w('ĐỪNG VAY NGẮN ĐỂ LƯỚT SÓNG', 66, size=96, y=.38, dt=0.3, strike=['LƯỚT', 'SÓNG']),
         w('2027 LÀ NĂM BÀN GIAO LỚN', 66, size=100, y=.5, dt=2.4, hl=['BÀN', 'GIAO']), cut('c05_chia_khoa_ban_giao', 66, y=.76, wd=320, dt=1.4)], TEAL))
A(SAT(67, *TT, [w('NĂM 2027 BẠN SẼ', 67, size=110, y=.22), w('MUA NHÀ HAY THUÊ VÀ CHỜ?', 67, size=104, y=.35, dt=1.4, hl=['MUA', 'THUÊ'])], TEALC, .28, z0=11, z1=16))
A(G(68, [w('BÌNH LUẬN CHO MÌNH BIẾT NHÉ', 68, size=110, y=.5, maxw=940, hl=['BÌNH', 'LUẬN']), cut('c08_nha_xa_hoi', 68, y=.76, wd=380, dt=0.4)], TEAL))
A(G(69, [w('CHIA SẺ GÓC NHÌN', 69, size=110, y=.44), w('KHÔNG PHẢI KHUYẾN NGHỊ ĐẦU TƯ', 69, size=90, y=.55, dt=1.0)], 'gray'))

thumb = dict(lines=[dict(t='CUNG BÙNG NỔ', c='white', size=92),
                    dict(t='CHỈ 39% BÁN', c='red', size=100),
                    dict(t='2027 RA SAO?', c='yellow', size=104)],
             img=(C + 'p01_chung_cu_toi_den.jpg') if 'p01_chung_cu_toi_den' not in MISSING else C16 + 'p01_can_ho_ven_song.jpg',
             chip='Nhận định 28/12')
spec = dict(d, scenes=S, music_db=-30, tint='purple', thumb=thumb)
print(json.dumps(spec, ensure_ascii=False))
