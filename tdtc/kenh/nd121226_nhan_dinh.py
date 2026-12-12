#!/usr/bin/env python3
"""Spec collage: Nhận định thị trường 12/12/2026 – "THỦ THIÊM CHỐT 18.314 TỶ".
Mở kiểu C (vệ tinh lao thẳng vào khu 5 lô R1–R5 Thủ Thiêm + phủ tím). Chạy: python3 nd121226_nhan_dinh.py tts.json > ../spec/nd121226.json"""
import json, sys

d = json.load(open(sys.argv[1], encoding='utf-8'))
C = 'cp/nd121226/'
C2 = 'cp/nd111226/'
K = 'cp/kt091226/'


def w(text, at, **k):
    return dict(type='words', text=text, at=at, **k)


def cut(src, at, x=.5, y=.5, wd=560, base=C, **k):
    return dict(type='cut', src=base + src + '.png', at=at, x=x, y=y, w=wd, bob=True, **k)


def vcard(src, at, base=C, **k):
    return dict(type='vcard', src=base + src + '.jpg', at=at, w=k.pop('w', 860), y=k.pop('y', .5), anim='up', **k)


def big(text, at, x=.5, y=.5, size=170, **k):
    return dict(type='big', text=text, at=at, x=x, y=y, size=size, **k)


def art(at, title, source, body, y=.42, **k):
    return dict(type='article', at=at, y=y, w=960, anim='up', title=title, source=source, body=body, **k)


def G(at, el, tint, **k):
    return dict(at=at, bg='grid', tint=tint, el=el, **k)


def B(at, el, **k):
    return dict(at=at, bg='black', el=el, **k)


def P(at, src, el, ov, a=.25, base=C, **k):
    return dict(at=at, bg='photo', src=base + src + '.jpg', dim=.2, overlay=ov, overlay_a=a, el=el, **k)


def SAT(at, lat, lon, el, ov, a=.24, z0=10, z1=15):
    return dict(at=at, bg='sat', lat=lat, lon=lon, z0=z0, z1=z1, zoom_dur=2.4, overlay=ov, overlay_a=a, el=el)


RED, GOLD, BLUE, GREEN, PUR, TEAL = 'red', 'gold', 'blue', 'green', 'purple', 'teal'
PURC = [120, 50, 170]
TT = (10.7870, 106.7450)  # khu 5 lô R1–R5, phường An Khánh (Thủ Thiêm)
S = []
# --- MỞ (C): vệ tinh lao thẳng vào Thủ Thiêm
S.append(SAT(0, *TT, [w('THỦ THIÊM · TP.HCM', 0, size=100, y=.24, hl=['THỦ', 'THIÊM']),
                      big('18.314 TỶ', 0, y=.5, size=220, dt=0.3),
                      w('3.790 CĂN HỘ', 0, size=110, y=.66, dt=1.6)], PURC, .26, z0=10, z1=16))
S.append(G(1, [big('4 LẦN', 1, y=.34, size=250, c='red'), w('ĐẤU GIÁ BẤT THÀNH', 1, size=110, y=.54, strike=['BẤT', 'THÀNH']),
               big('LẦN 5: CÓ CHỦ', 1, y=.72, size=130, c='green', dt=2.4)], PUR))
S.append(G(2, [cut('c06_nen_ck', 2, x=.5, y=.3, wd=760, base=C2), w('VN-INDEX ĐỨNG IM', 2, size=100, y=.5, dt=0.6),
               cut('c04_thoi_vang', 2, y=.7, wd=440, dt=2.6), w('VÀNG NỘI ĐI NGƯỢC', 2, size=96, y=.86, dt=3.2, hl=['NGƯỢC'])], 'gray'))
S.append(B(3, [vcard('p09_dau_gia', 3, w=820), big('TIỀN LỚN CHẠY VỀ ĐÂU?', 3, y=.88, size=100, dt=0.4)]))
S.append(G(4, [w('THỦ THIÊM · LONG THÀNH · CHỨNG KHOÁN · VÀNG', 4, size=92, y=.45,
                 hl=['THỦ', 'THIÊM', 'LONG', 'THÀNH', 'VÀNG'], maxw=920)], 'gray'))
# --- 01 BẤT ĐỘNG SẢN
S.append(G(5, [big('01', 5, y=.3, size=260), w('BẤT ĐỘNG SẢN', 5, size=150, hl=['BẤT', 'ĐỘNG', 'SẢN'])], PUR))
S.append(P(6, 'p01_thu_thiem', [w('SÁNG 11/12 · ĐẤU GIÁ TRỰC TUYẾN', 6, size=90, y=.3, hl=['11/12']),
                                big('5 LÔ R1 – R5', 6, y=.5, size=170, dt=1.8),
                                cut('c05_bua_go', 6, y=.74, wd=440, base=C2, dt=3.0)], PURC, .24))
S.append(G(7, [art(7, 'Trúng đấu giá hơn 18.313 tỷ đồng', 'Trung tâm DV đấu giá tài sản TP.HCM · 11/12/2026',
                   ['Giá khởi điểm: hơn 18.253 tỷ đồng', 'Cao hơn khởi điểm khoảng 60 tỷ']),
               big('+60 TỶ', 7, y=.78, size=170, c='green', dt=2.4)], PUR))
S.append(G(8, [dict(type='bars', at=8, vals=[11316, 6360], cols=['magenta', 'cyan'], y=.8, h=900, bw=280, step=1.6,
                    labels=['ĐẤT', 'CÔNG TRÌNH'], tops=['11.316 TỶ', '6.360 TỶ']),
               big('CƠ CẤU GIÁ KHỞI ĐIỂM', 8, y=.12, size=90, c='white')], PUR))
S.append(G(9, [big('18.314 : 3.790', 9, y=.34, size=130, c='white'), big('≈ 4,83 TỶ/CĂN', 9, y=.54, size=150, dt=2.0),
               cut('c03_may_tinh', 9, y=.76, wd=360, dt=1.0)], PUR))
S.append(B(10, [vcard('p02_chung_cu_trong', 10, w=820), big('ĐÃ GỒM CẢ ĐẤT', 10, y=.88, size=120, dt=0.6)]))
S.append(G(11, [big('20%', 11, y=.36, size=260), w('TIỀN ĐẶT TRƯỚC THÀNH TIỀN CỌC', 11, size=96, y=.58, dt=1.6, hl=['CỌC'])], PUR))
S.append(G(12, [w('KHÔNG NẰM Ở CON SỐ NGHÌN TỶ', 12, size=110, strike=['NGHÌN', 'TỶ'])], PUR))
S.append(G(13, [big('60 TỶ', 13, y=.3, size=200, c='green'), w('TRÊN', 13, size=100, y=.45, dt=1.0),
                big('18.000 TỶ', 13, y=.6, size=180, c='white', dt=1.6)], PUR))
S.append(G(14, [big('+0,33%', 14, y=.4, size=260), w('SO VỚI GIÁ KHỞI ĐIỂM', 14, size=100, y=.62)], PUR))
S.append(G(15, [big('2', 15, y=.36, size=320), w('DOANH NGHIỆP THAM GIA', 15, size=110, y=.6, hl=['2'])], PUR))
S.append(B(16, [vcard('p09_dau_gia', 16, w=820), w('NHÍCH MỘT CHÚT RỒI DỪNG', 16, size=96, y=.88, hl=['DỪNG'])]))
S.append(G(17, [w('KHÔNG PHẢI TRANH NHAU GIÀNH ĐẤT', 17, size=110, strike=['TRANH', 'NHAU'])], RED))
S.append(G(18, [cut('c05_kinh_lup', 18, y=.38, wd=520), w('TÍNH KỸ BIÊN LỢI NHUẬN', 18, size=110, y=.72, hl=['BIÊN', 'LỢI', 'NHUẬN'])], PUR))
S.append(G(19, [big('3/4 LÔ', 19, y=.38, size=230, c='red'), w('KHÔNG AI ĐẤU · 27/11', 19, size=100, y=.6, dt=2.0)], RED))
S.append(G(20, [cut('c01_toa_nha', 20, y=.38, wd=640), w('CHUYỂN SANG NHÀ Ở THƯƠNG MẠI', 20, size=96, y=.74, dt=1.6, hl=['THƯƠNG', 'MẠI'])], PUR))
S.append(G(21, [cut('c08_chia_khoa', 21, y=.4, wd=480, base=C2), w('ĐƯỢC BÁN LẠI CHO NGƯỜI MUA NHÀ', 21, size=96, y=.72)], PUR))
S.append(G(22, [w('+ CẢI TẠO', 22, size=110, y=.28, c='white'), w('+ LÃI VỐN', 22, size=110, y=.4, dt=1.3),
                w('+ THỜI GIAN CHỜ', 22, size=110, y=.52, dt=2.4), big('> 4,83 TỶ?', 22, y=.72, size=170, c='red', dt=4.0)], PUR))
S.append(P(23, 'p12_thu_thiem_dem', [w('GÓC NHÌN CỦA MÌNH', 23, size=110, y=.3, hl=['GÓC', 'NHÌN']),
                                     big('GIÁ SỈ', 23, y=.5, size=220, dt=1.6),
                                     w('KHÔNG PHẢI GIÁ BẠN MUA', 23, size=100, y=.68, dt=2.6, hl=['KHÔNG'])], PURC, .24))
S.append(G(24, [big('GIÁ VỪA PHẢI', 24, y=.36, size=160, c='green'), w('KHU ĐÔNG KHÓ BỊ ĐẨY GIÁ NHANH', 24, size=96, y=.58, dt=2.4)], PUR))
S.append(G(25, [big('ĐỊNH GIÁ CAO', 25, y=.36, size=160, c='red'), w('XUNG QUANH CÓ CỚ TĂNG THEO', 25, size=100, y=.58, dt=1.8)], RED))
S.append(B(26, [vcard('p07_cap_doi_xem_nha', 26, w=820), w('CHỜ GIÁ BÁN THẬT', 26, size=110, y=.88, hl=['THẬT'], dt=1.0)]))
# --- 02 LONG THÀNH
S.append(G(27, [big('02', 27, y=.3, size=260), w('SÂN BAY LONG THÀNH', 27, size=130, hl=['LONG', 'THÀNH'])], BLUE))
S.append(SAT(28, 10.7930, 107.0400, [cut('c02_may_bay', 28, y=.3, wd=640, dt=0.8),
                                     big('0H · 24/12', 28, y=.58, size=190, dt=1.6),
                                     w('KHAI THÁC THƯƠNG MẠI', 28, size=100, y=.74, dt=2.6)], 'cyan', .22, z0=9, z1=13))
S.append(G(29, [art(29, 'Tối đa khoảng 366 chuyến bay mỗi tuần', 'ACV gửi UBND Đồng Nai · giai đoạn đầu',
                    ['322 chuyến nội địa', '44 chuyến quốc tế']),
                big('366/TUẦN', 29, y=.78, size=160, dt=2.6)], BLUE))
S.append(G(30, [big('20 – 30', 30, y=.38, size=250), w('CHUYẾN MỖI NGÀY · ĐẾN 3/2027', 30, size=96, y=.6)], BLUE))
S.append(B(31, [vcard('p03_san_bay', 31, w=820), big('MỚI LÀ KHỞI ĐỘNG', 31, y=.88, size=110, dt=0.6)]))
S.append(G(32, [w('KHÔNG NẰM Ở NGÀY KHAI TRƯƠNG', 32, size=110, strike=['KHAI', 'TRƯƠNG'])], BLUE))
S.append(P(33, 'p08_dat_nen', [w('GIÁ ĐẤT QUANH SÂN BAY', 33, size=110, y=.36),
                               w('ĐÃ TĂNG TỪ NHIỀU NĂM TRƯỚC', 33, size=100, y=.54, dt=2.0, hl=['NHIỀU', 'NĂM'])], 'cyan', .2))
S.append(G(34, [big('ĐÃ VÀO GIÁ', 34, y=.38, size=200), w('TIN TỐT ÍT DƯ ĐỊA', 34, size=110, y=.6, dt=2.6, hl=['ÍT'])], BLUE))
S.append(G(35, [w('ĐƯỜNG KẾT NỐI', 35, size=120, y=.3, dt=1.2), w('VIỆC LÀM', 35, size=120, y=.46, dt=2.2),
                w('DÂN CƯ THẬT', 35, size=120, y=.62, dt=3.0, hl=['THẬT']), cut('c06_ghim_ban_do', 35, x=.82, y=.8, wd=240)], BLUE))
S.append(P(36, 'p04_cao_toc', [w('SỐNG · LÀM VIỆC · ĐI LẠI', 36, size=110, y=.4, hl=['SỐNG']),
                               w('MỖI NGÀY', 36, size=130, y=.56, dt=2.4)], 'cyan', .18))
S.append(P(37, 'p10_may_bay_ha_canh', [w('GÓC NHÌN CỦA MÌNH', 37, size=110, y=.26, hl=['GÓC', 'NHÌN']),
                                       w('VẬN HÀNH TRƠN TRU + ĐƯỜNG XONG ĐÚNG HẸN', 37, size=86, y=.46, dt=1.8, maxw=900),
                                       big('CÂU CHUYỆN THẬT', 37, y=.66, size=130, c='green', dt=5.4)], 'cyan', .22))
S.append(G(38, [cut('c09_dong_ho_cat', 38, y=.38, wd=480, base=C2), w('HẠ TẦNG CHẬM: ĐẤT NỀN ĐỨNG GIÁ', 38, size=96, y=.72, hl=['ĐỨNG', 'GIÁ'])], BLUE))
# --- 03 CHỨNG KHOÁN
S.append(G(39, [big('03', 39, y=.3, size=260), w('CHỨNG KHOÁN', 39, size=170, hl=['CHỨNG', 'KHOÁN'])], RED))
S.append(SAT(40, 10.7713, 106.7040, [big('1.660,1', 40, y=.36, size=210, dt=0.6),
                                     big('-11,93 ĐIỂM', 40, y=.56, size=140, c='red', dt=1.8),
                                     w('PHIÊN 11/12 · SÀN HOSE', 40, size=90, y=.72, dt=2.6)], 'red', .22, z0=10, z1=16))
S.append(G(41, [big('+0,55', 41, y=.38, size=260, c='white'), w('ĐIỂM CẢ TUẦN', 41, size=110, y=.6, dt=1.2)], 'gray'))
S.append(G(42, [dict(type='bars', at=42, vals=[1659, 1630, 1672, 1660], cols=['gray', 'red', 'green', 'red'], y=.8, h=700, bw=180,
                     step=0.8, labels=['TUẦN TRƯỚC', 'ĐÁY TUẦN', '10/12', '11/12'], tops=['1.659', '≈1.630', '1.672', '1.660'])],
                RED))
S.append(G(43, [cut('c02_bieu_do_giam', 43, y=.38, wd=560, base=C2), big('NĂNG LƯỢNG -3%', 43, y=.7, size=140, c='red', dt=1.2)], RED))
S.append(G(44, [big('-735 TỶ', 44, y=.42, size=220, c='red'), w('KHỐI NGOẠI BÁN RÒNG · HOSE', 44, size=96, y=.62)], RED))
S.append(G(45, [big('≈ -2.200 TỶ', 45, y=.42, size=180, c='red'), w('CẢ TUẦN · HAI SÀN', 45, size=110, y=.62)], RED))
S.append(B(46, [vcard('p05_bang_dien', 46, w=820), w('TIN TỐT CÓ · TIỀN CHƯA THEO', 46, size=90, y=.88, hl=['CHƯA'])]))
S.append(G(47, [w('ĐÀM PHÁN VIỆT – MỸ: XONG', 47, size=110, y=.38, hl=['XONG']), w('FED: ĐÃ QUYẾT', 47, size=110, y=.56, dt=1.8, hl=['ĐÃ'])], BLUE))
S.append(G(48, [w('BẤT ĐỊNH ĐÃ QUA', 48, size=120, y=.38), w('CHỈ SỐ VỀ CHỖ CŨ', 48, size=120, y=.56, dt=1.6, hl=['CHỖ', 'CŨ'])], RED))
S.append(G(49, [cut('c04_dola', 49, y=.38, wd=560, base=C2), big('CHỜ DÒNG TIỀN MỚI', 49, y=.72, size=120, dt=1.6)], GREEN))
S.append(G(50, [big('7.950 TỶ', 50, y=.42, size=210), w('KHỚP LỆNH HOSE · 11/12', 50, size=100, y=.62)], RED))
S.append(B(51, [vcard('p05_bang_dien', 51, base=C2, w=820), big('MỨC KHÁ THẤP', 51, y=.88, size=120, c='red', dt=0.6)]))
S.append(P(52, 'p05_bang_dien', [w('GÓC NHÌN CỦA MÌNH', 52, size=110, y=.3, hl=['GÓC', 'NHÌN']),
                                 big('1.700', 52, y=.5, size=230, dt=1.6), w('KHÁNG CỰ QUAN TRỌNG', 52, size=100, y=.68, dt=2.4)], 'red', .2))
S.append(G(53, [big('> 1.700', 53, y=.36, size=210, c='green'), w('+ THANH KHOẢN TĂNG RÕ', 53, size=110, y=.56, dt=2.0),
                cut('c08_mui_ten_xanh', 53, y=.76, wd=320, dt=3.4)], GREEN))
S.append(G(54, [big('< 1.630', 54, y=.38, size=210, c='red'), w('TÍCH LŨY THÊM TRƯỚC TẾT', 54, size=110, y=.58, dt=2.6)], RED))
# --- 04 VÀNG
S.append(G(55, [big('04', 55, y=.3, size=260), w('VÀNG', 55, size=200, hl=['VÀNG'])], GOLD))
S.append(G(56, [art(56, 'Vàng thế giới hồi lên khoảng 3.731 USD/ounce', 'Báo tổng hợp · sáng 12/12/2026 (giờ VN)',
                    ['Tăng khoảng 50 USD so với sáng 11/12']),
                big('3.731 USD', 56, y=.76, size=160, c='green', dt=2.4)], GOLD))
S.append(G(57, [big('3.641', 57, y=.4, size=240, c='red'), w('THẤP NHẤT TỪ 4/12', 57, size=110, y=.62)], GOLD))
S.append(G(58, [cut('c04_thoi_vang', 58, y=.4, wd=640), w('TRONG NƯỚC ĐI NGƯỢC', 58, size=120, y=.74, hl=['NGƯỢC'])], RED))
S.append(G(59, [dict(type='bars', at=59, vals=[131.3, 135.3], cols=['green', 'red'], y=.8, h=900, bw=280, step=1.0,
                     labels=['MUA VÀO', 'BÁN RA'], tops=['131,3', '135,3']),
                big('SJC -1,2 TRIỆU', 59, y=.12, size=110, c='red')], GOLD))
S.append(G(60, [big('≈ 17 TRIỆU', 60, y=.42, size=200), w('CHÊNH VỚI THẾ GIỚI / LƯỢNG', 60, size=96, y=.62)], GOLD))
S.append(B(61, [vcard('p06_tiem_vang', 61, w=820), w('KHOẢNG CHÊNH ĐANG CO LẠI', 61, size=96, y=.88, hl=['CO', 'LẠI'])]))
S.append(G(62, [big('20 TRIỆU', 62, y=.32, size=150, c='white'), cut('c02_bieu_do_giam', 62, y=.52, wd=320, base=C2, dt=1.0),
                big('17 TRIỆU', 62, y=.72, size=170, dt=1.8)], GOLD))
S.append(G(63, [cut('c10_ong_nhom', 63, y=.2, wd=360, base=C2), big('MUA 136,5', 63, y=.42, size=150, dt=1.0),
                big('BÁN 131,3', 63, y=.58, size=150, c='white', dt=3.0), big('-5,2 TRIỆU', 63, y=.76, size=150, c='red', dt=5.0)], GOLD))
S.append(G(64, [big('≈ -3,8%', 64, y=.38, size=250, c='red'), w('CHÊNH MUA BÁN + CHÊNH THẾ GIỚI CO', 64, size=86, y=.6, dt=1.6)], RED))
S.append(P(65, 'p06_tiem_vang', [w('GÓC NHÌN CỦA MÌNH', 65, size=110, y=.3, hl=['GÓC', 'NHÌN']),
                                 big('CHÊNH > 15 TRIỆU', 65, y=.5, size=130, dt=2.0),
                                 w('RỦI RO RIÊNG CỦA VÀNG MIẾNG', 65, size=90, y=.66, dt=4.0)], 'yellow', .18))
S.append(G(66, [big('> 3.700 USD', 66, y=.38, size=170, c='green'), w('TRONG NƯỚC ĐI NGANG', 66, size=110, y=.58, dt=2.0)], GOLD))
S.append(G(67, [big('< 3.650 USD', 67, y=.38, size=170, c='red'), w('GIÁ TRONG NƯỚC GIẢM NHANH HƠN', 67, size=96, y=.58, dt=2.4)], RED))
# --- KẾT
S.append(SAT(68, 10.7760, 106.7030, [w('NHÀ ĐẦU TƯ NHỎ NÊN NHÌN THẾ NÀO?', 68, size=110, hl=['THẾ', 'NÀO?'])], 'cyan', .2, z0=11, z1=16))
S.append(G(69, [big('1', 69, y=.24, size=220), w('BĐS: NHÌN GIÁ GIAO DỊCH THẬT', 69, size=100, y=.5, hl=['THẬT']),
                cut('c01_toa_nha', 69, y=.76, wd=420, dt=2.4)], TEAL))
S.append(G(70, [big('2', 70, y=.24, size=220), w('CHỨNG KHOÁN: THANH KHOẢN & KHỐI NGOẠI', 70, size=92, y=.5, hl=['THANH', 'KHOẢN']),
                cut('c06_nen_ck', 70, y=.76, wd=800, base=C2, dt=2.4)], TEAL))
S.append(G(71, [big('3', 71, y=.24, size=220), w('VÀNG: TÍNH HAI KHOẢN CHÊNH', 71, size=100, y=.5, hl=['CHÊNH']),
                cut('c03_can_vang', 71, y=.76, wd=420, base=C2, dt=2.6)], TEAL))
S.append(G(72, [cut('c07_heo', 72, y=.38, wd=480, base=K), w('HẠN CHẾ VAY NỢ KHI LÃI CÒN CAO', 72, size=100, y=.72, hl=['HẠN', 'CHẾ'])], TEAL))
S.append(SAT(73, *TT, [big('4,83 TỶ', 73, y=.36, size=200), w('SẼ BÁN RA BAO NHIÊU MỘT CĂN?', 73, size=100, y=.56, dt=1.2, hl=['BAO', 'NHIÊU'])],
             PURC, .26, z0=12, z1=16))
S.append(G(74, [w('BÌNH LUẬN CHO MÌNH BIẾT NHÉ', 74, size=120, hl=['BÌNH', 'LUẬN'])], TEAL))
S.append(G(75, [w('CHIA SẺ GÓC NHÌN – KHÔNG PHẢI KHUYẾN NGHỊ ĐẦU TƯ', 75, size=92, maxw=900)], 'gray'))

thumb = dict(lines=[dict(t='THỦ THIÊM CHỐT', c='white', size=90),
                    dict(t='18.314 TỶ', c='yellow', size=116),
                    dict(t='GIÁ SỈ 4,83 TỶ/CĂN', c='red', size=72)],
             img=C + 'p01_thu_thiem.jpg', chip='Nhận định 12/12')
spec = dict(d, scenes=S, music_db=-30, tint='purple', thumb=thumb)
print(json.dumps(spec, ensure_ascii=False))
