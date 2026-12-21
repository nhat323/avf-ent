#!/usr/bin/env python3
"""Spec collage: Nhận định 21/12/2026 (thứ Hai) – bất động sản: tháng 12 đỉnh trả nợ trái phiếu (55.800 tỷ), giá nhà giảm 5–20%,
lãi vay mua nhà vs tiền liên ngân hàng dư ngắn hạn, chứng khoán tuần cuối năm. Mở kiểu B (lưới tím + chung cư bị xích)."""
import json, sys

d = json.load(open(sys.argv[1], encoding='utf-8'))
C = 'cp/nd211226/'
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
S = []
A = S.append
# --- MỞ (B): lưới tím + chung cư bị xích to giữa + big 55.800 TỶ
A(G(0, [cut('c01_chung_cu_xich', None, y=.4, wd=760, anim='pop', dt=-0.3),
        w('THÁNG 12 · TRẢ NỢ', None, size=104, y=.1, dt=-0.3, maxw=980, hl=['TRẢ', 'NỢ']),
        big('55.800 TỶ', 0, y=.73, size=200, dt=0.6),
        w('CAO NHẤT NĂM 2026', 0, size=100, y=.85, dt=2.4, hl=['CAO', 'NHẤT'])], PUR))
A(G(1, [cut('c06_ke_ep_nha', 1, y=.36, wd=600), w('PHẦN LỚN LÀ BẤT ĐỘNG SẢN', 1, size=100, y=.64, maxw=980, hl=['BẤT', 'ĐỘNG', 'SẢN']),
        w('ĐÚNG LÚC GIÁ NHÀ GIẢM', 1, size=104, y=.77, dt=1.6, hl=['GIÁ', 'NHÀ', 'GIẢM'])], PUR))
A(SAT(2, *BXD, [w('BỘ XÂY DỰNG · TỪ ĐẦU NĂM', 2, size=96, y=.24, maxw=980), big('-5% ĐẾN -20%', 2, y=.42, size=160, dt=1.6),
                w('CHUNG CƯ · NHÀ RIÊNG LẺ · ĐẤT NỀN', 2, size=84, y=.58, dt=3.0, maxw=980)], PURC, .26, z0=12, z1=16))
A(P(3, 'p01_cong_truong_dang_do', [w('AI ĐANG PHẢI BÁN?', 3, size=140, y=.3, hl=['PHẢI', 'BÁN?']),
                                   w('NGƯỜI MUA NHỎ ĐỨNG Ở ĐÂU?', 3, size=104, y=.46, dt=1.4, maxw=980)], PURC, .26))
A(G(4, [w('THỨ HAI · 4 CHUYỆN', 4, size=110, y=.18, hl=['4']),
        w('01 ĐỈNH TRẢ NỢ', 4, size=100, y=.34, dt=1.6, hl=['01']), w('02 GIÁ NHÀ', 4, size=100, y=.45, dt=2.2, hl=['02']),
        w('03 LÃI VAY', 4, size=100, y=.56, dt=2.8, hl=['03']), w('04 CHỨNG KHOÁN CUỐI NĂM', 4, size=100, y=.67, dt=3.4, maxw=980, hl=['04']),
        cut('c02_kinh_lup_giay', 4, y=.85, wd=300, base=C9, dt=0.6)], 'gray'))
# --- 01 ĐỈNH TRẢ NỢ
A(G(5, [big('01', 5, y=.3, size=260), w('ĐỈNH TRẢ NỢ THÁNG 12', 5, size=130, y=.56, maxw=960, hl=['TRẢ', 'NỢ'])], RED))
A(G(6, [art(6, 'Tháng 12/2026: nghĩa vụ trả gốc và lãi trái phiếu doanh nghiệp khoảng 55.800 tỷ đồng', 'FiinGroup · Báo Đấu thầu 27/11/2026',
            ['Mức cao nhất năm 2026, gồm cả gốc và lãi.']), cut('c02_cap_ho_so_no', 6, y=.8, wd=420, dt=1.2)], PUR))
A(G(7, [bars(7, [247, 558], ['gray', 'red'], ['THÁNG 11', 'THÁNG 12'], ['24.700 TỶ', '55.800 TỶ']),
        big('+125%', 7, y=.14, size=170, c='white', dt=1.0)], RED))
A(G(8, [cut('c08_can_cau', 8, y=.32, wd=520), w('GỐC BẤT ĐỘNG SẢN ĐẾN HẠN', 8, size=100, y=.56, maxw=980),
        big('≈ 24.000 TỶ', 8, y=.69, size=170, dt=1.0), w('GẤP ≈ 3,4 LẦN THÁNG 11', 8, size=96, y=.82, dt=3.0, maxw=980, hl=['3,4'])], PUR))
A(G(9, [w('CỘNG CẢ TIỀN LÃI', 9, size=110, y=.28), big('≈ 31.000 TỶ', 9, y=.46, size=190, dt=1.0),
        w('CHỈ TRONG MỘT THÁNG', 9, size=104, y=.62, dt=2.6, hl=['MỘT', 'THÁNG'])], RED))
A(P(10, 'p02_phong_hop_tai_chinh', [w('THÁNG CAO ĐIỂM NHẤT NĂM', 10, size=104, y=.28, maxw=980, hl=['CAO', 'ĐIỂM']),
                                    w('BẤT ĐỘNG SẢN GÁNH GẦN TRỌN', 10, size=100, y=.44, dt=1.8, maxw=980)], PURC, .24))
A(G(11, [w('VIS RATING · ĐẾN HẠN THÁNG 12', 11, size=92, y=.2, maxw=980), big('≈ 10.000 TỶ', 11, y=.38, size=180, dt=1.0),
         w('TỪNG CHẬM TRẢ HOẶC GIA HẠN', 11, size=100, y=.56, dt=2.6, maxw=980, hl=['CHẬM', 'TRẢ']), cut('c10_dong_ho_cat', 11, y=.78, wd=300, base=C7, dt=1.6)], RED))
A(G(12, [w('ĐÃ LÙI MỘT LẦN', 12, size=130, y=.4, hl=['LÙI']), w('GIỜ LẠI ĐẾN HẠN', 12, size=130, y=.56, dt=1.0, hl=['ĐẾN', 'HẠN'])], RED))
A(G(13, [w('ĐIỀU ĐÁNG CHÚ Ý', 13, size=130, y=.36, hl=['ĐÁNG', 'CHÚ', 'Ý']), w('KHÔNG NẰM Ở CON SỐ ĐÁO HẠN', 13, size=100, y=.54, dt=0.8, maxw=980, strike=['ĐÁO', 'HẠN'])], GOLD))
A(G(14, [cut('c04_phan_tram_xanh', 14, y=.38, wd=480), w('MÀ Ở GIÁ CỦA ĐỒNG VỐN', 14, size=120, y=.66, maxw=980, hl=['GIÁ'])], GOLD))
A(G(15, [bars(15, [118, 92], ['red', 'gray'], ['BẤT ĐỘNG SẢN', 'NGÂN HÀNG'], ['11,8%', '9,2%']),
         big('LÃI TRÁI PHIẾU THÁNG 11', 15, y=.14, size=92, c='white')], PUR))
A(G(16, [cut('c02_may_tinh_tien', 16, y=.24, wd=360, base=C7), w('1.000 TỶ · LÃI 11,8%', 16, size=110, y=.46, hl=['11,8%']),
         big('118 TỶ/NĂM', 16, y=.64, size=190, dt=2.0)], GOLD))
A(G(17, [big('≈ 320 TRIỆU', 17, y=.34, size=170), w('MỖI NGÀY', 17, size=120, y=.5, dt=0.6, hl=['NGÀY']),
         w('KỂ CẢ KHI CHƯA BÁN ĐƯỢC CĂN NÀO', 17, size=92, y=.66, dt=1.8, maxw=980), cut('c09_tui_tien_lo', 17, y=.84, wd=300, dt=1.0)], RED))
A(G(18, [w('ÁP LỰC CHƯA DỪNG Ở THÁNG 12', 18, size=104, y=.5, maxw=980, hl=['CHƯA', 'DỪNG'])], RED))
A(G(19, [bars(19, [148, 183], ['gray', 'red'], ['2026', '2027'], ['≈ 147.600 TỶ', '182.700 TỶ']),
         big('BĐS TRẢ GỐC VÀ LÃI', 19, y=.14, size=100, c='white'), w('+23,8% · FIINGROUP', 19, size=72, y=.24, dt=2.6)], PUR))
A(G(20, [w('GÓC NHÌN CỦA MÌNH', 20, size=110, y=.26, hl=['GÓC', 'NHÌN']), w('ĐÁO HẠN LỚN', 20, size=120, y=.44, dt=1.2),
         w('KHÔNG PHẢI VỠ NỢ HÀNG LOẠT', 20, size=100, y=.58, dt=2.0, maxw=980, hl=['KHÔNG'])], PUR))
A(G(21, [w('TỶ LỆ CHẬM TRẢ 12 THÁNG', 21, size=100, y=.3, maxw=980), big('≈ 0,18%', 21, y=.48, size=240, c='white', dt=1.2),
         w('VIS RATING', 21, size=80, y=.64, dt=2.4)], GREEN))
A(G(22, [cut('c03_nha_mui_ten_xuong', 22, y=.34, wd=560), w('THIẾU TIỀN MẶT', 22, size=110, y=.6, hl=['THIẾU']),
         w('BÁN HÀNG · BÁN BẰNG GIÁ', 22, size=110, y=.74, dt=2.2, maxw=980, hl=['BẰNG', 'GIÁ'])], RED))
# --- 02 GIÁ NHÀ
A(G(23, [big('02', 23, y=.3, size=260), w('GIÁ NHÀ', 23, size=160, y=.56, hl=['GIÁ', 'NHÀ'])], PUR))
A(G(24, [art(24, 'Thứ trưởng Bộ Xây dựng: giá chung cư, nhà riêng lẻ, đất nền ở một số địa phương giảm khoảng 5–20%',
             'Diễn đàn sáng 16/12/2026 · Thời báo Tài chính VN', ['Tùy khu vực và phân khúc, tính từ đầu năm 2026.']), cut('c03_nha_mui_ten_xuong', 24, y=.76, wd=460, dt=1.6)], PUR))
A(SAT(25, *HANOI, [w('HÀ NỘI · CĂN HỘ THỨ CẤP QUÝ 3', 25, size=92, y=.24, maxw=980), big('≈ 83 TRIỆU/M²', 25, y=.42, size=150, dt=1.6)], PURC, .26, z0=12, z1=16))
A(G(26, [bars(26, [100, 87], ['gray', 'red'], ['ĐỈNH Q4/2025', 'QUÝ 3/2026'], ['ĐỈNH', '≈ 83 TR/M²'], bw=280), w('-13% SO ĐỈNH · -8% SO CÙNG KỲ', 26, size=72, y=.31, dt=2.6, maxw=980),
         big('GIÁ CHÀO BÁN', 26, y=.14, size=130, c='white'), w('ONE MOUNT GROUP', 26, size=64, y=.23, dt=1.0)], PUR))
A(P(27, 'p04_nha_mau_vang_khach', [w('MỞ BÁN MỚI QUÝ 3 · HÀ NỘI', 27, size=96, y=.24, maxw=980), big('2.558 CĂN', 27, y=.4, size=190, dt=1.4),
                                   big('-62%', 27, y=.56, size=200, c='white', dt=2.8)], PURC, .26))
A(P(28, 'p05_vo_chong_xem_nha', [w('NGƯỜI MUA CŨNG CHẬM LẠI', 28, size=110, y=.3, maxw=980, hl=['CHẬM', 'LẠI'])], PURC, .22))
A(G(29, [bars(29, [9, 15, 11], ['red', 'red', 'red'], ['HÀ NỘI', 'ĐÀ NẴNG', 'TP.HCM'], ['-9%', '-15%', '-11%'], bw=220),
         big('TÌM MUA CHUNG CƯ T11', 29, y=.14, size=100, c='white'), w('SO VỚI THÁNG 10', 29, size=72, y=.23, dt=1.0)], RED))
A(G(30, [w('ĐIỀU ĐÁNG CHÚ Ý', 30, size=130, y=.38, hl=['ĐÁNG', 'CHÚ', 'Ý']), w('KHÔNG NẰM Ở CHỮ GIẢM GIÁ', 30, size=104, y=.56, dt=0.8, maxw=980, strike=['GIẢM', 'GIÁ'])], GOLD))
A(G(31, [w('MÀ Ở CHỖ', 31, size=110, y=.38), w('AI LÀ NGƯỜI GIẢM', 31, size=140, y=.54, dt=0.6, hl=['AI'])], GOLD))
A(P(32, 'p07_tinh_lai_bep', [w('NGƯỜI ĐANG CHỊU LÃI', 32, size=110, y=.24, hl=['CHỊU', 'LÃI']), w('NHÀ ĐẦU TƯ VAY ĐỂ MUA', 32, size=96, y=.4, dt=2.0, maxw=980),
                             w('CHỦ ĐẦU TƯ CẦN TIỀN TRẢ NỢ', 32, size=96, y=.52, dt=3.4, maxw=980, hl=['TRẢ', 'NỢ'])], REDC, .24))
A(G(33, [cut('c01_thap_can_ho', 33, y=.34, wd=440, base=C6), w('PHÁP LÝ ĐỦ · VỊ TRÍ TỐT', 33, size=100, y=.62, maxw=980),
         w('CHỦ ÍT VAY · VẪN GIỮ GIÁ', 33, size=104, y=.75, dt=1.8, maxw=980, hl=['GIỮ', 'GIÁ'])], GREEN))
A(G(34, [big('5% – 20%', 34, y=.34, size=200), w('MỘT KHOẢNG RẤT RỘNG', 34, size=110, y=.52, dt=1.0, hl=['RẤT', 'RỘNG']),
         w('KHÔNG PHẢI CĂN NÀO CŨNG RẺ 20%', 34, size=92, y=.66, dt=2.4, maxw=980, strike=['20%'])], PUR))
A(SAT(35, *DONG, [w('GÓC NHÌN CỦA MÌNH', 35, size=110, y=.22, hl=['GÓC', 'NHÌN']), w('LÃI CAO QUA QUÝ 1', 35, size=110, y=.38, dt=1.4, hl=['QUÝ', '1']),
                  w('HÀNG CHIẾT KHẤU NHIỀU HƠN', 35, size=100, y=.52, dt=3.0, maxw=980, hl=['CHIẾT', 'KHẤU'])], PURC, .28, z0=11, z1=15))
A(G(36, [cut('c04_chum_chia_khoa', 36, y=.32, wd=420, base=C6), w('MUA Ở THẬT CÓ LỢI THẾ ĐÀM PHÁN', 36, size=92, y=.58, maxw=980, hl=['ĐÀM', 'PHÁN']),
         w('ƯU TIÊN PHÁP LÝ · TIẾN ĐỘ RÕ', 36, size=96, y=.72, dt=2.4, maxw=980, hl=['PHÁP', 'LÝ'])], TEAL))
# --- 03 LÃI VAY
A(G(37, [big('03', 37, y=.3, size=260), w('LÃI VAY · TIỀN NGÂN HÀNG', 37, size=120, y=.56, maxw=960, hl=['LÃI', 'VAY'])], BLUE))
A(P(38, 'p06_ky_hop_dong_vay', [w('VAY MUA NHÀ · ƯU ĐÃI ĐẦU', 38, size=96, y=.26, maxw=980), big('3,99% – 11%', 38, y=.42, size=170, dt=1.8),
                                w('TCBS RESEARCH', 38, size=70, y=.55, dt=2.6)], BLUEC, .26))
A(G(39, [w('HẾT ƯU ĐÃI · THẢ NỔI', 39, size=110, y=.3, maxw=980), big('12% – 16%', 39, y=.48, size=180, c='white', dt=1.0)], RED))
A(G(40, [cut('c05_chia_khoa_may_tinh', 40, y=.3, wd=460), w('GIẢ ĐỊNH · VAY 2 TỶ · LÃI 8%', 40, size=92, y=.56, maxw=980, hl=['GIẢ', 'ĐỊNH']),
         big('≈ 13,3 TRIỆU/THÁNG', 40, y=.7, size=110, dt=2.2)], BLUE))
A(G(41, [bars(41, [133, 217], ['yellow', 'red'], ['LÃI 8%', 'LÃI 13%'], ['13,3 TR', '21,7 TR']),
         big('THÊM HƠN 8 TRIỆU/THÁNG', 41, y=.14, size=96, c='white', dt=1.6)], RED))
A(G(42, [cut('c07_voi_nuoc_xu', 42, y=.36, wd=540), w('TIỀN NGẮN HẠN GIỮA NGÂN HÀNG', 42, size=92, y=.64, maxw=980),
         w('LẠI ĐANG DƯ', 42, size=130, y=.77, dt=1.6, hl=['DƯ'])], BLUE))
A(G(43, [w('LIÊN NGÂN HÀNG QUA ĐÊM · 17/12', 43, size=92, y=.2, maxw=980), big('≈ 2,16%', 43, y=.38, size=230, dt=1.0),
         w('GIẢM GẦN 3 ĐIỂM TRONG TUẦN', 43, size=96, y=.56, dt=2.6, maxw=980, hl=['3', 'ĐIỂM'])], BLUE))
A(SAT(44, *NHNN, [w('NGÂN HÀNG NHÀ NƯỚC HÚT RÒNG', 44, size=92, y=.22, maxw=980), big('15.170 TỶ', 44, y=.38, size=160, c='white', dt=1.2),
                  w('3 TUẦN · HƠN 51.500 TỶ', 44, size=100, y=.54, dt=3.2, maxw=980, hl=['51.500'])], BLUEC, .26, z0=12, z1=16))
A(G(45, [cut('c03_chong_dong_xu', 45, y=.32, wd=440, base=C8), w('HOÁN ĐỔI NGOẠI TỆ', 45, size=110, y=.56, hl=['HOÁN', 'ĐỔI']),
         big('1 TỶ USD · 63 NGÀY', 45, y=.7, size=110, dt=1.4)], BLUE))
A(G(46, [w('TỶ GIÁ TRUNG TÂM CHỐT TUẦN', 46, size=96, y=.3, maxw=980), big('25.725', 46, y=.46, size=230, dt=1.0),
         w('+36 ĐỒNG', 46, size=110, y=.62, dt=2.2, hl=['+36'])], BLUE))
A(G(47, [bars(47, [22, 75], ['green', 'red'], ['QUA ĐÊM', '1 THÁNG'], ['2,16%', '7,46%']),
         big('TIỀN RẺ · TIỀN ĐẮT', 47, y=.14, size=110, c='white', dt=1.0)], BLUE))
A(G(48, [w('DƯ TIỀN VÀI NGÀY', 48, size=120, y=.36, hl=['VÀI', 'NGÀY']), w('CHƯA DƯ TIỀN DÀI HẠN', 48, size=110, y=.52, dt=1.6, maxw=980, hl=['DÀI', 'HẠN']),
         w('ĐỂ CHO VAY MUA NHÀ RẺ', 48, size=100, y=.66, dt=2.8, maxw=980)], BLUE))
A(G(49, [w('GÓC NHÌN CỦA MÌNH', 49, size=110, y=.22, hl=['GÓC', 'NHÌN']), w('LÃI MUA NHÀ KHÓ GIẢM NHANH', 49, size=100, y=.4, dt=1.2, maxw=980, hl=['KHÓ']),
         w('FED VÀ NHIỀU NGÂN HÀNG TRUNG ƯƠNG', 49, size=88, y=.56, dt=3.4, maxw=980), w('VẪN ĐANG TĂNG LÃI', 49, size=104, y=.66, dt=4.4, hl=['TĂNG'])], BLUE))
A(G(50, [cut('c06_heo_dat', 50, y=.34, wd=440, base=C8), w('TÍNH THEO LÃI THẢ NỔI', 50, size=110, y=.6, hl=['THẢ', 'NỔI']),
         w('KHÔNG THEO LÃI ƯU ĐÃI', 50, size=104, y=.74, dt=1.6, maxw=980, strike=['ƯU', 'ĐÃI'])], TEAL))
# --- 04 CHỨNG KHOÁN
A(G(51, [big('04', 51, y=.3, size=260), w('CHỨNG KHOÁN CUỐI NĂM', 51, size=120, y=.56, maxw=960, hl=['CUỐI', 'NĂM'])], GREEN))
A(SAT(52, *HOSE, [w('VN-INDEX · PHIÊN 18/12', 52, size=100, y=.24, maxw=980), big('1.643,33', 52, y=.42, size=220, dt=1.2),
                  w('-5,3 ĐIỂM · 4 PHIÊN GIẢM', 52, size=96, y=.58, dt=2.6, maxw=980)], REDC, .26, z0=12, z1=16))
A(G(53, [bars(53, [60, 43], ['gray', 'red'], ['11/12', '18/12'], ['1.660,1', '1.643,33']),
         big('TUẦN ≈ -17 ĐIỂM', 53, y=.14, size=120, c='white', dt=1.0)], RED))
A(G(54, [w('THANH KHOẢN HOSE', 54, size=110, y=.24), big('≈ 13.500 TỶ', 54, y=.4, size=170, dt=1.0),
         w('HƠN 4.000 TỶ THỎA THUẬN', 54, size=100, y=.56, dt=2.6, maxw=980, hl=['THỎA', 'THUẬN'])], BLUE))
A(G(55, [cut('c08_may_bay_giay', 55, y=.36, wd=440, base=C8), w('KHỐI NGOẠI MUA RÒNG NHẸ', 55, size=104, y=.6, maxw=980),
         big('+100 TỶ', 55, y=.74, size=170, dt=1.2)], GREEN))
A(G(56, [w('P/E DỰ PHÓNG 2026 · SSI', 56, size=100, y=.3, maxw=980), big('11,1 LẦN', 56, y=.48, size=220, dt=1.6), w('CUỐI THÁNG 11 · CHƯA ĐẮT', 56, size=96, y=.64, dt=3.8, maxw=980)], GREEN))
A(G(57, [bars(57, [111, 85], ['yellow', 'green'], ['CẢ CHỈ SỐ', 'BỎ NHÓM LỚN'], ['11,1', '8,5'], bw=260, step=1.5),
         big('P/E · LẦN', 57, y=.14, size=130, c='white')], GREEN))
A(P(58, 'p09_toa_nha_tai_chinh_dem', [w('THỊ TRƯỜNG RẺ', 58, size=120, y=.24, hl=['RẺ']), w('TIỀN CHƯA VÀO', 58, size=120, y=.38, dt=1.0, hl=['CHƯA']),
                                       w('BẬN TRẢ NỢ · CHỜ LÃI SUẤT', 58, size=96, y=.52, dt=2.4, maxw=980)], BLUEC, .24))
A(G(59, [cut('c08_bieu_do_nen', 59, y=.34, wd=520, base=C6), w('CỔ PHIẾU BẤT ĐỘNG SẢN', 59, size=104, y=.6, maxw=980),
         w('BÁO NỖI LO NỢ SỚM HƠN GIÁ NHÀ', 59, size=92, y=.73, dt=2.0, maxw=980, hl=['SỚM', 'HƠN'])], PUR))
A(G(60, [w('GÓC NHÌN CỦA MÌNH', 60, size=110, y=.22, hl=['GÓC', 'NHÌN']), big('1.630 – 1.640', 60, y=.4, size=170, dt=1.2),
         w('GIỮ ĐƯỢC · THANH KHOẢN TĂNG', 60, size=96, y=.56, dt=3.0, maxw=980, hl=['THANH', 'KHOẢN']),
         w('NHỊP HỒI CÓ CƠ SỞ', 60, size=104, y=.67, dt=4.2, hl=['NHỊP', 'HỒI']), cut('c08_mui_ten_xanh', 60, y=.84, wd=280, base=C2, dt=4.0)], GREEN))
A(G(61, [cut('c07_mui_ten_do', 61, y=.34, wd=440, base='cp/nd141226/'), w('THỦNG KHI THANH KHOẢN THẤP', 61, size=100, y=.6, maxw=980),
         w('MẶT BẰNG THẤP HƠN TRƯỚC TẾT', 61, size=100, y=.74, dt=2.2, maxw=980, hl=['THẤP', 'HƠN'])], RED))
# --- KẾT
A(P(62, 'p10_gia_dinh_ban_bac', [w('NHÀ ĐẦU TƯ NHỎ NÊN NHÌN THẾ NÀO?', 62, size=110, hl=['THẾ', 'NÀO?'])], TEALC, .24))
A(G(63, [big('1', 63, y=.2, size=220), w('HÀNG GIẢM GIÁ CHỈ CÓ LỢI', 63, size=100, y=.4, maxw=920, dt=0.3),
         w('KHI MUA BẰNG TIỀN THẬT', 63, size=104, y=.54, dt=2.4, maxw=980, hl=['TIỀN', 'THẬT']), cut('c04_chum_chia_khoa', 63, y=.78, wd=360, base=C6, dt=0.8)], TEAL))
A(G(64, [big('2', 64, y=.2, size=220), w('TÍNH THEO LÃI THẢ NỔI 12–13%', 64, size=96, y=.4, maxw=920, dt=0.3, hl=['12–13%']),
         w('VẪN ỔN MỚI VAY', 64, size=110, y=.54, dt=2.4, hl=['MỚI', 'VAY']), cut('c05_chia_khoa_may_tinh', 64, y=.78, wd=380, dt=0.8)], BLUE))
A(G(65, [big('3', 65, y=.2, size=220), w('TRÁI PHIẾU LÃI CAO · RỦI RO CAO', 65, size=96, y=.4, maxw=920, dt=0.3, hl=['RỦI', 'RO']),
         w('ĐỌC KỸ TÀI SẢN BẢO ĐẢM', 65, size=100, y=.54, dt=2.6, maxw=980, hl=['TÀI', 'SẢN']), cut('c02_cap_ho_so_no', 65, y=.78, wd=380, dt=0.8)], RED))
A(SAT(66, *TT, [w('BẠN ĐANG CHỜ GIÁ NHÀ GIẢM THÊM', 66, size=96, y=.3, maxw=980), w('HAY ĐÃ SẴN SÀNG XUỐNG TIỀN?', 66, size=104, y=.44, dt=1.6, maxw=980, hl=['XUỐNG', 'TIỀN?'])],
      PURC, .28, z0=12, z1=16))
A(G(67, [w('BÌNH LUẬN CHO MÌNH BIẾT NHÉ', 67, size=110, y=.5, maxw=940, hl=['BÌNH', 'LUẬN']), cut('c01_chung_cu_xich', 67, y=.76, wd=380, dt=0.4)], PUR))
A(G(68, [w('CHIA SẺ GÓC NHÌN – KHÔNG PHẢI KHUYẾN NGHỊ ĐẦU TƯ', 68, size=92, maxw=900)], 'gray'))

thumb = dict(lines=[dict(t='NỢ 55.800 TỶ', c='white', size=96),
                    dict(t='GIÁ NHÀ GIẢM', c='red', size=104),
                    dict(t='AI PHẢI BÁN?', c='yellow', size=110)],
             img=C + 'p01_cong_truong_dang_do.jpg', chip='Nhận định 21/12')
spec = dict(d, scenes=S, music_db=-30, tint='purple', thumb=thumb)
print(json.dumps(spec, ensure_ascii=False))
