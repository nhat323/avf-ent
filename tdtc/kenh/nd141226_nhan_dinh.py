#!/usr/bin/env python3
"""Spec collage: Nhận định thị trường 14/12/2026 – "MUA VÀNG ĐẦU NĂM LỖ 20 TRIỆU: 1 TỶ ĐỂ ĐÂU MỚI THẮNG?".
Mở kiểu A (ảnh vàng trong tay + punch + phủ đỏ). Chạy: python3 nd141226_nhan_dinh.py tts.json > ../spec/nd141226.json"""
import json, sys

d = json.load(open(sys.argv[1], encoding='utf-8'))
C = 'cp/nd141226/'
C3 = 'cp/nd131226/'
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
SJC = (10.7697, 106.6840)       # Trụ sở Công ty Vàng bạc đá quý Sài Gòn, Nguyễn Thị Minh Khai Q3
HOSE = (10.7713, 106.7040)      # Sở GDCK TP.HCM, Võ Văn Kiệt Q1
NHNN = (21.0262, 105.8556)      # Ngân hàng Nhà nước, 49 Lý Thái Tổ, Hà Nội
THAODIEN = (10.8030, 106.7380)  # khu căn hộ Thảo Điền, TP.HCM
S = []
# --- MỞ (A): ảnh vàng trong tay, punch, phủ đỏ
S.append(dict(at=0, bg='photo', src=C + 'p01_vang_trong_tay.jpg', punch=True, dim=.2, overlay='red', overlay_a=.26,
              el=[big('-20,8 TRIỆU', None, y=.3, size=170, dt=-0.3),
                  w('MỖI LƯỢNG VÀNG MUA ĐẦU NĂM', 0, size=96, y=.46, dt=0.8, hl=['ĐẦU', 'NĂM'])]))
S.append(G(1, [big('ĐỈNH 29/1', 1, y=.3, size=150, c='white'), big('≈ -60 TRIỆU', 1, y=.5, size=180, c='red', dt=1.2),
               cut('c07_mui_ten_do', 1, y=.76, wd=380, dt=1.8)], RED))
S.append(G(2, [cut('c10_so_tiet_kiem', 2, y=.36, wd=520, base=C3), w('SỔ TIẾT KIỆM VẪN CÓ LÃI', 2, size=110, y=.7, dt=1.0,
                                                                  hl=['CÓ', 'LÃI'])], TEAL))
S.append(P(3, 'p02_phao_hoa', [big('CÒN 2 TUẦN', 3, y=.36, size=170), w('TẾT CÒN ≈ 7 TUẦN', 3, size=110, y=.54, dt=1.6)], BLUEC, .22))
S.append(G(4, [cut('c06_tui_tien', 4, y=.34, wd=520), big('1 TỶ ĐẦU NĂM', 4, y=.62, size=150, dt=1.4),
               w('GIỜ CÒN BAO NHIÊU?', 4, size=120, y=.77, dt=3.2, hl=['BAO', 'NHIÊU?'])], GOLD))
S.append(G(5, [w('VÀNG · CHỨNG KHOÁN · TIẾT KIỆM · ĐÔ LA', 5, size=96, y=.4, maxw=920, hl=['VÀNG', 'TIẾT', 'KIỆM']),
               cut('c05_buc_podium', 5, y=.68, wd=620, dt=2.6)], 'gray'))
# --- 01 VÀNG
S.append(G(6, [big('01', 6, y=.3, size=260), w('VÀNG', 6, size=200, hl=['VÀNG'])], GOLD))
S.append(SAT(7, *SJC, [w('1/1/2026 · SJC BÁN RA', 7, size=96, y=.28, hl=['1/1/2026']),
                       big('152,8 TRIỆU', 7, y=.48, size=170, dt=1.2), w('MỖI LƯỢNG', 7, size=96, y=.64, dt=2.2)], GOLDC, .24, z0=10, z1=16))
S.append(P(8, 'p09_tiem_vang', [w('SÁNG NAY · 14/12', 8, size=100, y=.3, hl=['14/12']),
                                big('132 – 136', 8, y=.5, size=200, dt=1.0), w('TRIỆU ĐỒNG / LƯỢNG', 8, size=96, y=.66, dt=2.0)],
           'yellow', .18, base=C3))
S.append(G(9, [bars(9, [72.8, 52], ['yellow', 'red'], ['MUA 1/1', 'BÁN 14/12'], ['152,8', '132'], h=820, bw=280, step=0.8),
               big('-20,8 TRIỆU · -13,6%', 9, y=.12, size=96, c='red', dt=3.0)], GOLD))
S.append(G(10, [big('1 TỶ', 10, y=.3, size=220, c='white'), big('≈ 6,5 LƯỢNG', 10, y=.52, size=170, dt=1.2),
                cut('c04_thoi_vang', 10, y=.76, wd=420, base='cp/nd121226/', dt=1.6)], GOLD))
S.append(G(11, [big('≈ 864 TRIỆU', 11, y=.36, size=180, c='white'), big('≈ -136 TRIỆU', 11, y=.56, size=180, c='red', dt=2.0)], RED))
S.append(G(12, [art(12, 'Vàng nhẫn: bán ra 148,9 triệu ngày 1/1, nay mua vào 131,8 triệu', 'SJC · 1/1/2026 và sáng 14/12/2026',
                    ['Lỗ hơn 17 triệu đồng mỗi lượng', 'Tương đương khoảng -11,5%']),
                big('≈ -17,1 TRIỆU', 12, y=.8, size=150, c='red', dt=4.2)], GOLD))
S.append(G(13, [w('KHÔNG NẰM Ở CON SỐ LỖ', 13, size=120, strike=['LỖ'])], GOLD))
S.append(G(14, [big('200 TRIỆU?', 14, y=.4, size=180), w('ĐẦU NĂM AI CŨNG TIN', 14, size=110, y=.6, dt=1.2)], GOLD))
S.append(G(15, [big('29/1', 15, y=.26, size=170, c='white'), big('191,3 TRIỆU', 15, y=.46, size=190, dt=1.0),
                w('CÁCH 200 CHƯA ĐẦY 9 TRIỆU', 15, size=96, y=.64, dt=3.0), cut('c01_vang_roi', 15, y=.8, wd=300, base='cp/nd111226/', dt=3.4)], GOLD))
S.append(B(16, [vcard('p02_khach_vang', 16, base='cp/nd111226/'), w('LÚC NHIỀU NGƯỜI MUA NHẤT', 16, size=100, y=.88, hl=['NHIỀU'])]))
S.append(G(17, [bars(17, [4330, 5000, 3730], ['yellow', 'green', 'red'], ['ĐẦU NĂM', 'CUỐI T1', '14/12'], ['≈4.330', '> 5.000', '≈3.730'],
                     h=820, bw=220, step=0.9),
                big('VÀNG THẾ GIỚI · USD/OUNCE', 17, y=.12, size=88, c='white'),
                w('ĐỈNH > 5.000 · RỒI RƠI', 17, size=90, y=.92, dt=4.0, hl=['RƠI'])], GOLD))
S.append(G(18, [big('≈ -14%', 18, y=.36, size=260, c='red'), w('THẾ GIỚI SO VỚI ĐẦU NĂM', 18, size=90, y=.56, maxw=960),
                w('GẦN NGANG VÀNG MIẾNG', 18, size=100, y=.74, dt=2.6, hl=['VÀNG', 'MIẾNG'])], RED))
S.append(G(19, [cut('c03_can_vang', 19, y=.36, wd=560, base='cp/nd111226/'), w('2 KHOẢN CHÊNH CHỈ NGƯỜI VIỆT GÁNH', 19, size=96, y=.72,
                                                                                  maxw=920, hl=['2', 'KHOẢN', 'CHÊNH'], dt=1.4)], GOLD))
S.append(G(20, [big('1', 20, y=.22, size=200), w('CHÊNH MUA – BÁN', 20, size=110, y=.4), big('4 TRIỆU ≈ 3%', 20, y=.58, size=150, c='red', dt=1.6),
                cut('c09_vong_vang', 20, y=.8, wd=360, base=C3, dt=2.0)], GOLD))
S.append(G(21, [big('2', 21, y=.2, size=200), bars(21, [118.3, 136], ['cyan', 'yellow'], ['THẾ GIỚI', 'SJC BÁN'], ['≈118', '136'],
                                                     h=640, bw=260, step=0.6, y=.84),
                big('ĐẮT HƠN ≈ 17,7 TRIỆU', 21, y=.36, size=100, c='red', dt=1.8)], GOLD))
S.append(P(22, 'p01_tiem_vang', [w('GÓC NHÌN CỦA MÌNH', 22, size=110, y=.26, hl=['GÓC', 'NHÌN']),
                                 w('LÃI SUẤT MỸ + NHẬT ĐI LÊN', 22, size=100, y=.44, dt=1.6),
                                 big('KHÓ SỚM VỀ ĐỈNH', 22, y=.62, size=100, c='red', dt=3.4)], 'yellow', .18, base='cp/nd111226/'))
S.append(G(23, [big('> 3.700 USD', 23, y=.34, size=170, c='green'), w('TRONG NƯỚC ĐI NGANG', 23, size=110, y=.54, dt=1.8),
                w('CHÊNH CO LẠI DẦN', 23, size=100, y=.68, dt=3.4, hl=['CO', 'LẠI'])], GOLD))
S.append(G(24, [big('< 3.640 USD', 24, y=.34, size=170, c='red'), w('VÀNG MIẾNG GIẢM NHANH HƠN', 24, size=100, y=.54, dt=1.8),
                cut('c07_mui_ten_do', 24, y=.76, wd=340, dt=3.0)], RED))
# --- 02 CHỨNG KHOÁN
S.append(G(25, [big('02', 25, y=.3, size=260), w('CHỨNG KHOÁN', 25, size=170, hl=['CHỨNG', 'KHOÁN'])], GREEN))
S.append(SAT(26, *HOSE, [w('31/12/2025 · ĐỈNH LỊCH SỬ', 26, size=80, y=.26, maxw=980, hl=['ĐỈNH']), big('1.784,49', 26, y=.46, size=210, dt=1.0),
                         big('+41% CẢ NĂM 2025', 26, y=.64, size=100, c='white', dt=3.0),
                         w('SÀN HOSE · TP.HCM', 26, size=84, y=.78, dt=4.6)], 'green', .2, z0=10, z1=16))
S.append(B(27, [vcard('p11_bang_dien', 27, base=C3), big('1.660,1', 27, y=.86, size=170, dt=1.2)]))
S.append(G(28, [bars(28, [284, 160], ['green', 'red'], ['31/12/2025', '11/12/2026'], ['1.784', '1.660'], h=820, bw=280, step=0.8),
                big('-124 ĐIỂM · ≈ -7%', 28, y=.12, size=100, c='red', dt=2.0)], RED))
S.append(G(29, [cut('c06_tui_tien', 29, y=.34, wd=480), big('≈ 930 TRIỆU', 29, y=.62, size=180, dt=1.4),
                w('CHƯA TÍNH CỔ TỨC', 29, size=96, y=.77, dt=3.0)], GREEN))
S.append(G(30, [w('KHÔNG NẰM Ở CON SỐ -7%', 30, size=120, strike=['-7%'])], GREEN))
S.append(G(31, [art(31, 'Từ 14/5 đến hết 2025, VN-Index tăng 474,76 điểm, riêng 2 mã trụ góp 309 điểm', 'Tổng hợp báo chí · 31/12/2025',
                    ['Đà tăng dồn vào nhóm nhỏ cổ phiếu trụ']),
                w('CHỈ SỐ ≠ TÀI KHOẢN', 31, size=120, y=.8, dt=3.6, hl=['≠'])], GREEN))
S.append(P(32, 'p04_xem_co_phieu', [w('CÓ NGƯỜI VẪN LÃI', 32, size=110, y=.32, hl=['LÃI']),
                                    w('CÓ NGƯỜI LỖ SÂU HƠN 7%', 32, size=110, y=.5, dt=2.2, hl=['SÂU', 'HƠN'])], 'red', .2))
S.append(G(33, [big('≈ -2.300 TỶ', 33, y=.3, size=180, c='red'), w('KHỐI NGOẠI BÁN RÒNG · TUẦN TRƯỚC', 33, size=90, y=.48),
                w('2 LẦN CHẠM 1.670 · KHÔNG GIỮ', 33, size=96, y=.64, dt=2.6, hl=['1.670']),
                cut('c06_nen_ck', 33, y=.82, wd=520, base='cp/nd111226/', dt=3.2)], RED))
S.append(G(34, [cut('c05_bua_go', 34, x=.5, y=.34, wd=440, base='cp/nd111226/'), w('LÃI SUẤT TĂNG = LỰC CẢN', 34, size=110, y=.66, dt=1.8,
                                                                                    hl=['LỰC', 'CẢN'])], BLUE))
S.append(P(35, 'p05_bang_dien', [w('GÓC NHÌN CỦA MÌNH', 35, size=110, y=.28, hl=['GÓC', 'NHÌN']),
                                 big('1.650 – 1.670', 35, y=.48, size=150, dt=1.4), w('VÙNG CÂN BẰNG', 35, size=110, y=.64, dt=2.6)],
           'green', .2, base='cp/nd121226/'))
S.append(G(36, [big('> 1.700', 36, y=.34, size=220, c='green'), w('+ THANH KHOẢN CAO', 36, size=104, y=.54, dt=1.6),
                cut('c08_mui_ten_xanh', 36, y=.76, wd=320, base='cp/nd121226/', dt=3.0)], GREEN))
S.append(G(37, [big('< 1.630', 37, y=.36, size=220, c='red'), w('TÍCH LŨY THÊM TRƯỚC TẾT', 37, size=110, y=.56, dt=2.0),
                cut('c03_bao_li_xi', 37, y=.78, wd=340, dt=3.0)], RED))
# --- 03 TIẾT KIỆM & ĐÔ LA
S.append(G(38, [big('03', 38, y=.3, size=260), w('TIẾT KIỆM & ĐÔ LA', 38, size=140, hl=['TIẾT', 'KIỆM'])], TEAL))
S.append(B(39, [vcard('p02_quay_ngan_hang', 39, base=C3), big('5,2 – 5,3%', 39, y=.86, size=150, dt=1.6)]))
S.append(G(40, [big('6,5% – > 7%', 40, y=.4, size=170, c='green'), w('NGÂN HÀNG NHỎ HƠN · 12 THÁNG', 40, size=96, y=.6)], TEAL))
S.append(G(41, [w('PHÉP TÍNH', 41, size=110, y=.22, hl=['PHÉP', 'TÍNH']), big('1 TỶ x 12 THÁNG', 41, y=.4, size=100, c='white', dt=0.8),
                big('+52 – 72 TRIỆU', 41, y=.58, size=160, c='green', dt=2.6), cut('c07_tien_vnd', 41, y=.8, wd=420, base=C3, dt=3.0)], TEAL))
S.append(G(42, [big('0 ĐỒNG', 42, y=.38, size=240, c='white'), w('LỖ VÌ GIÁ', 42, size=120, y=.58, strike=['LỖ'])], TEAL))
S.append(P(43, 'p08_vo_chong_ke_hoach', [w('LÃI SUẤT TĂNG CẢ NĂM', 43, size=104, y=.3),
                                         w('MÓN QUÀ CHO KÊNH ÍT RỦI RO', 43, size=100, y=.48, dt=1.8, hl=['MÓN', 'QUÀ'])], TEALC, .24))
S.append(G(44, [cut('c04_dola', 44, y=.38, wd=560, base='cp/nd111226/'), w('ĐÔ LA = GIỮ GIÁ?', 44, size=130, y=.7, dt=1.2, hl=['GIỮ', 'GIÁ?'])], BLUE))
S.append(SAT(45, *NHNN, [w('2/1/2026 · BÁN RA', 45, size=100, y=.3, hl=['2/1/2026']), big('26.377', 45, y=.5, size=220, dt=1.0),
                         w('ĐỒNG / USD', 45, size=100, y=.66, dt=2.0)], BLUEC, .26, z0=10, z1=16))
S.append(P(46, 'p07_doi_ngoai_te', [w('11/12 · MUA VÀO', 46, size=100, y=.32, hl=['11/12']), big('≈ 25.890', 46, y=.5, size=200, dt=1.0)],
           BLUEC, .24))
S.append(G(47, [big('≈ -500 ĐỒNG', 47, y=.36, size=180, c='red'), big('≈ -1,8%', 47, y=.56, size=200, c='red', dt=2.0)], RED))
S.append(G(48, [art(48, 'Tỷ giá trung tâm tăng từ 25.121 lên khoảng 25.689 đồng/USD', 'NHNN · 2/1/2026 và 11/12/2026',
                    ['Tăng hơn 2% từ đầu năm']),
                big('+2,3%', 48, y=.78, size=190, c='green', dt=2.4)], BLUE))
S.append(G(49, [big('ĐẦU NĂM', 49, y=.32, size=150, c='white'), w('BÁN SÁT MỨC TRẦN', 49, size=120, y=.5, hl=['TRẦN'])], BLUE))
S.append(G(50, [bars(50, [1173, 500], ['gray', 'cyan'], ['TRẦN', 'GIÁ BÁN'], ['26.973', '26.300'], h=640, bw=260, step=0.8, y=.74),
                big('THẤP HƠN TRẦN ≈ 700', 50, y=.12, size=100, c='white'),
                w('NGUỒN CUNG ĐÔ LA DỒI DÀO HƠN', 50, size=86, y=.88, dt=3.6, hl=['DỒI', 'DÀO'])], BLUE))
S.append(P(51, 'p03_dem_tien', [w('GÓC NHÌN CỦA MÌNH', 51, size=110, y=.26, hl=['GÓC', 'NHÌN']),
                                big('6 – 7% TIỀN ĐỒNG', 51, y=.44, size=100, dt=1.6),
                                w('ĐÔ LA CHỈ KHI CẦN CHI BẰNG ĐÔ', 51, size=92, y=.6, dt=4.0, maxw=920, hl=['CẦN'])], BLUEC, .24, base=C3))
S.append(G(52, [big('FED 2027', 52, y=.3, size=190, c='white'), w('ÁP LỰC TỶ GIÁ CÓ THỂ QUAY LẠI', 52, size=96, y=.48, maxw=920),
                w('LÃI TIỀN ĐỒNG = TẤM ĐỆM', 52, size=104, y=.64, dt=3.0, hl=['TẤM', 'ĐỆM'])], BLUE))
# --- 04 XẾP HẠNG
S.append(G(53, [big('04', 53, y=.3, size=260), w('XẾP HẠNG CẢ NĂM', 53, size=150, hl=['XẾP', 'HẠNG']),
                cut('c01_cup_vang', 53, y=.72, wd=360, dt=1.0)], PUR))
S.append(G(54, [cut('c01_cup_vang', 54, y=.32, wd=380), big('TIẾT KIỆM', 54, y=.58, size=160, c='white'),
                big('+5 – 7%', 54, y=.74, size=170, c='green', dt=0.8)], GREEN))
S.append(G(55, [big('ĐÔ LA', 55, y=.4, size=180, c='white'), big('≈ -1,8%', 55, y=.58, size=180, c='red', dt=0.6)], BLUE))
S.append(G(56, [big('VN-INDEX', 56, y=.4, size=170, c='white'), big('≈ -7%', 56, y=.58, size=190, c='red', dt=0.6)], RED))
S.append(G(57, [big('VÀNG NHẪN', 57, y=.4, size=160, c='white'), big('≈ -11,5%', 57, y=.58, size=180, c='red', dt=0.6)], GOLD))
S.append(G(58, [bars(58, [360, 282, 230, 185, 164], ['green', 'cyan', 'red', 'yellow', 'yellow'],
                     ['TIẾT KIỆM', 'ĐÔ LA', 'VN-INDEX', 'NHẪN', 'MIẾNG'], ['≈1.060', '≈982', '≈930', '≈885', '≈864'],
                     bw=150, step=0.4, h=760),
                big('GIỜ CÒN · TRIỆU ĐỒNG', 58, y=.12, size=96, c='white')], PUR))
S.append(SAT(59, *THAODIEN, [w('CÒN CHUNG CƯ?', 59, size=130, y=.42, hl=['CHUNG', 'CƯ?'])], 'purple', .26, z0=11, z1=16))
S.append(G(60, [art(60, 'Giá chung cư TP.HCM cũ quý 3 cao hơn khoảng 12% so với cuối năm 2025', 'Dữ liệu Biggee · CafeF 12/10/2026',
                    ['Là giá chào bán sơ cấp']),
                big('≈ +12%', 60, y=.8, size=190, c='green', dt=3.0)], PUR))
S.append(P(61, 'p06_chung_cu_hoang_hon', [w('GIÁ CHÀO BÁN', 61, size=120, y=.3, hl=['CHÀO']),
                                          w('≠ GIÁ BÁN ĐƯỢC NGAY', 61, size=110, y=.46, dt=1.4, hl=['≠']),
                                          w('GIAO DỊCH CHẬM LẠI', 61, size=104, y=.62, dt=3.0)], 'purple', .24))
S.append(G(62, [cut('c05_buc_podium', 62, y=.62, wd=700), w('BÀN TÁN NHIỀU NHẤT = CUỐI BẢNG', 62, size=104, y=.28, maxw=920,
                                                             hl=['CUỐI', 'BẢNG'])], PUR))
S.append(G(63, [w('NHÀM CHÁN NHẤT', 63, size=130, y=.32), big('VỀ NHẤT', 63, y=.52, size=200, dt=0.8),
                cut('c01_cup_vang', 63, y=.76, wd=300, dt=1.0)], GREEN))
S.append(B(64, [vcard('p03_dem_vang_o_nha', 64), w('GIÁ ĐẦU NĂM CHỨA QUÁ NHIỀU KỲ VỌNG', 64, size=84, y=.88, maxw=960, hl=['KỲ', 'VỌNG'])]))
# --- KẾT
S.append(SAT(65, *HOSE, [w('NHÀ ĐẦU TƯ NHỎ NÊN NHÌN THẾ NÀO?', 65, size=110, hl=['THẾ', 'NÀO?'])], TEALC, .24, z0=11, z1=16))
S.append(G(66, [big('1', 66, y=.22, size=220), w('SO MỌI KÊNH VỚI LÃI GỬI 6 – 7%', 66, size=100, y=.46, maxw=920, hl=['6', '–', '7%']),
                cut('c10_so_tiet_kiem', 66, y=.74, wd=400, base=C3, dt=3.0)], TEAL))
S.append(G(67, [big('2', 67, y=.22, size=220), w('VÀNG: TÍNH CẢ HAI KHOẢN CHÊNH', 67, size=100, y=.46, hl=['HAI', 'KHOẢN', 'CHÊNH']),
                cut('c06_can_dia', 67, y=.74, wd=420, base=C3, dt=2.4)], TEAL))
S.append(G(68, [big('3', 68, y=.22, size=220), w('CHIA NHỎ THỜI ĐIỂM MUA', 68, size=110, y=.46, hl=['CHIA', 'NHỎ']),
                cut('c02_lich_trong', 68, y=.74, wd=420, dt=2.0)], TEAL))
S.append(G(69, [cut('c07_heo', 69, y=.38, wd=480, base=K), w('HẠN CHẾ VAY NỢ ĐỂ ĐẦU TƯ', 69, size=104, y=.72, hl=['HẠN', 'CHẾ'])], TEAL))
S.append(P(70, 'p05_cho_hoa_tet', [w('NĂM 2026 TIỀN CỦA BẠN Ở ĐÂU?', 70, size=100, y=.3, hl=['Ở', 'ĐÂU?']),
                                   w('VÀNG · CỔ PHIẾU · TIẾT KIỆM · ĐÔ LA', 70, size=92, y=.48, dt=2.6, maxw=920, hl=['VÀNG', 'TIẾT', 'KIỆM'])],
           TEALC, .22))
S.append(G(71, [w('BÌNH LUẬN: LÃI HAY LỖ?', 71, size=120, hl=['LÃI', 'LỖ?'])], TEAL))
S.append(G(72, [w('CHIA SẺ GÓC NHÌN – KHÔNG PHẢI KHUYẾN NGHỊ ĐẦU TƯ', 72, size=92, maxw=900)], 'gray'))

thumb = dict(lines=[dict(t='MUA VÀNG ĐẦU NĂM', c='white', size=92),
                    dict(t='LỖ 20 TRIỆU', c='red', size=124),
                    dict(t='1 TỶ ĐỂ ĐÂU MỚI THẮNG?', c='yellow', size=60)],
             img=C + 'p01_vang_trong_tay.jpg', chip='Nhận định 14/12')
spec = dict(d, scenes=S, music_db=-30, tint='gold', thumb=thumb)
print(json.dumps(spec, ensure_ascii=False))
