#!/usr/bin/env python3
"""Spec collage: Nhận định thị trường 11/12/2026 – "VÀNG RƠI 150 ĐÔ, SJC ĐỨNG IM".
Mở kiểu A (ảnh tiệm vàng + punch + phủ đỏ). Chạy: python3 nd111226_nhan_dinh.py tts.json > ../spec/nd111226.json"""
import json, sys

d = json.load(open(sys.argv[1], encoding='utf-8'))
C = 'cp/nd111226/'
K = 'cp/kt091226/'


def w(text, at, **k):
    return dict(type='words', text=text, at=at, **k)


def cut(src, at, x=.5, y=.5, wd=560, base=C, **k):
    return dict(type='cut', src=base + src + '.png', at=at, x=x, y=y, w=wd, bob=True, **k)


def card(src, at, x=.5, y=.5, wd=860, **k):
    return dict(type='card', src=C + src + '.jpg', at=at, x=x, y=y, w=wd, **k)


def vcard(src, at, **k):
    return dict(type='vcard', src=C + src + '.jpg', at=at, w=k.pop('w', 860), y=k.pop('y', .5), anim='up', **k)


def big(text, at, x=.5, y=.5, size=170, **k):
    return dict(type='big', text=text, at=at, x=x, y=y, size=size, **k)


def art(at, title, source, body, y=.42, **k):
    return dict(type='article', at=at, y=y, w=960, anim='up', title=title, source=source, body=body, **k)


def G(at, el, tint, **k):
    return dict(at=at, bg='grid', tint=tint, el=el, **k)


def B(at, el, **k):
    return dict(at=at, bg='black', el=el, **k)


def P(at, src, el, ov, a=.25, **k):
    return dict(at=at, bg='photo', src=C + src + '.jpg', dim=.2, overlay=ov, overlay_a=a, el=el, **k)


RED, GOLD, BLUE, GREEN, PUR, TEAL = 'red', 'gold', 'blue', 'green', 'purple', 'teal'
PURC = [120, 50, 170]
S = []
# --- MỞ (A): ảnh tiệm vàng, punch, phủ đỏ
S.append(dict(at=0, bg='photo', src=C + 'p01_tiem_vang.jpg', punch=True, dim=.2, overlay='red', overlay_a=.24,
              el=[big('-150 USD', 0, y=.36, size=210),
                  w('TRONG MỘT ĐÊM', 0, size=120, y=.54, dt=1.4)]))
S.append(G(1, [big('-4%', 1, y=.36, size=300, c='red'), w('MẠNH NHẤT 2 TUẦN', 1, size=110, y=.6, hl=['2', 'TUẦN'])], RED))
S.append(G(2, [cut('c01_vang_roi', 2, y=.36, wd=720),
               big('SJC: 136,5 TRIỆU', 2, y=.7, size=120, dt=1.6),
               w('VẪN ĐỨNG IM', 2, size=100, y=.82, dt=2.6, hl=['ĐỨNG', 'IM'])], GOLD))
S.append(G(3, [big('~20 TRIỆU', 3, y=.42, size=200), w('CHÊNH MỖI LƯỢNG', 3, size=110, y=.6)], RED))
S.append(B(4, [vcard('p02_khach_vang', 4, w=820), big('AI GÁNH RỦI RO?', 4, y=.88, size=110, dt=1.0)]))
S.append(G(5, [w('VÀNG · FED · CHỨNG KHOÁN · THỦ THIÊM', 5, size=96, y=.45, hl=['VÀNG', 'FED', 'THỦ', 'THIÊM'], maxw=920)], 'gray'))
# --- 01 VÀNG
S.append(G(6, [big('01', 6, y=.3, size=260), w('VÀNG', 6, size=200, hl=['VÀNG'])], GOLD))
S.append(G(7, [art(7, 'Vàng giao ngay lùi về ~3.680 USD/ounce', 'Kitco · rạng sáng 11/12/2026 (giờ VN)',
                   ['Giảm khoảng 150 USD, gần -4% trong phiên 10/12', 'Fed phát tín hiệu thắt chặt tiếp năm 2027']),
               big('3.680 USD', 7, y=.78, size=150, dt=2.6)], GOLD))
S.append(G(8, [big('BẠC -8%', 8, y=.42, size=230, c='red'), cut('c02_bieu_do_giam', 8, y=.7, wd=420, dt=1.0)], RED))
S.append(G(9, [dict(type='bars', at=9, vals=[132.5, 136.5], cols=['green', 'red'], y=.8, h=900, bw=280, step=1.0,
                    labels=['MUA VÀO', 'BÁN RA'], tops=['132,5', '136,5']),
               big('SJC · TRIỆU/LƯỢNG', 9, y=.12, size=90, c='white')], GOLD))
S.append(B(10, [vcard('p01_tiem_vang', 10, w=820), big('NHẪN TRƠN: GẦN NHƯ KHÔNG ĐỔI', 10, y=.89, size=64)]))
S.append(G(11, [cut('c03_can_vang', 11, y=.36, wd=700), big('THẾ GIỚI ~116 TRIỆU', 11, y=.72, size=110, dt=2.0)], GOLD))
S.append(G(12, [dict(type='bars', at=12, vals=[116, 136.5], cols=['cyan', 'yellow'], y=.8, h=900, bw=280, step=1.0,
                     labels=['THẾ GIỚI', 'SJC'], tops=['≈116', '136,5']),
                big('+20 TRIỆU', 12, y=.12, size=120, c='red', dt=1.8)], GOLD))
S.append(G(13, [w('KHÔNG NẰM Ở VIỆC THẾ GIỚI GIẢM', 13, size=110, strike=['GIẢM'])], GOLD))
S.append(G(14, [w('MÀ Ở CHỖ TRONG NƯỚC KHÔNG GIẢM THEO', 14, size=110, hl=['KHÔNG', 'GIẢM', 'THEO'])], RED))
S.append(G(15, [big('THẾ GIỚI TĂNG', 15, y=.36, size=130, c='green'), w('TRONG NƯỚC TĂNG NHANH', 15, size=110, y=.56, dt=1.2, hl=['NHANH'])], GREEN))
S.append(G(16, [big('THẾ GIỚI GIẢM', 16, y=.36, size=130, c='red'), w('TRONG NƯỚC ĐI CHẬM', 16, size=110, y=.56, dt=1.2, hl=['CHẬM'])], RED))
S.append(B(17, [vcard('p02_khach_vang', 17, w=820), big('NGƯỜI MUA SAU CÙNG', 17, y=.88, size=100, c='red', dt=1.5)]))
S.append(G(18, [cut('c10_ong_nhom', 18, y=.42, wd=520), w('PHÉP TÍNH NHỎ', 18, size=130, y=.72)], GOLD))
S.append(G(19, [big('MUA 136,5', 19, y=.36, size=150), big('BÁN 132,5', 19, y=.54, size=150, c='red', dt=2.2)], GOLD))
S.append(G(20, [big('-4 TRIỆU', 20, y=.38, size=200, c='red'), w('≈ -3% NGAY KHI RA KHỎI TIỆM', 20, size=96, y=.58, dt=1.2)], RED))
S.append(G(21, [big('20 TRIỆU', 21, y=.3, size=150, c='white'), cut('c02_bieu_do_giam', 21, y=.5, wd=320, dt=1.4),
                big('10 TRIỆU', 21, y=.66, size=150, dt=2.6), big('≈ -7%', 21, y=.82, size=140, c='red', dt=4.2)], RED))
S.append(P(22, 'p03_trader', [w('GÓC NHÌN CỦA MÌNH', 22, size=110, y=.3, hl=['GÓC', 'NHÌN']),
                              big('DƯỚI 3.700 USD?', 22, y=.5, size=130, dt=2.2),
                              w('GIÁ TRONG NƯỚC PHẢI ĐIỀU CHỈNH', 22, size=90, y=.68, dt=4.5)], 'red', .22))
S.append(G(23, [big('HỒI NHANH?', 23, y=.36, size=170, c='green'), w('KHOẢNG CHÊNH TỰ CO LẠI', 23, size=110, y=.58, dt=2.2)], GOLD))
S.append(B(24, [vcard('p10_dong_tien', 24, w=820, ratio=None), big('ĐỪNG VỘI VÀNG', 24, y=.88, size=120, dt=1.0)]))
# --- 02 FED & TỶ GIÁ
S.append(G(25, [big('02', 25, y=.3, size=260), w('FED & TỶ GIÁ', 25, size=150, hl=['FED'])], BLUE))
S.append(G(26, [big('+0,25%', 26, y=.36, size=230), w('LÃI SUẤT FED: 4 – 4,25%', 26, size=100, y=.58, dt=1.6)], BLUE))
S.append(G(27, [w('ĐÃ ĐƯỢC ĐOÁN TRƯỚC', 27, size=130, hl=['ĐOÁN', 'TRƯỚC'])], BLUE))
S.append(P(28, 'p03_trader', [w('CÁI LÀM VÀNG SẬP', 28, size=120, y=.38, hl=['SẬP']), w('BIỂU ĐỒ DỰ BÁO LÃI SUẤT', 28, size=96, y=.56, dt=1.2)], 'cyan', .2))
S.append(G(29, [dict(type='bars', at=29, vals=[4.1, 4.6], cols=['cyan', 'red'], y=.8, h=900, bw=280, step=1.4,
                     labels=['DỰ BÁO CŨ', 'DỰ BÁO MỚI'], tops=['4,1%', '4,6%']),
                big('LÃI SUẤT CUỐI 2027', 29, y=.12, size=96, c='white')], BLUE))
S.append(G(30, [big('+2 LẦN', 30, y=.4, size=230), w('TĂNG THÊM NĂM 2027?', 30, size=110, y=.62)], BLUE))
S.append(G(31, [big('~80%', 31, y=.4, size=260), w('CƯỢC FED TĂNG TIẾP THÁNG 1', 31, size=96, y=.62)], BLUE))
S.append(G(32, [cut('c01_vang_roi', 32, x=.3, y=.42, wd=440), cut('c04_dola', 32, x=.72, y=.42, wd=440, dt=1.5),
                w('VÀNG KHÔNG TRẢ LÃI', 32, size=110, y=.72, dt=2.5)], BLUE))
S.append(G(33, [cut('c04_dola', 33, y=.38, wd=640), big('DXY ~105', 33, y=.72, size=160, dt=1.4)], BLUE))
S.append(B(34, [vcard('p04_ngan_hang', 34, w=860), big('ÁP LỰC: TỶ GIÁ', 34, y=.86, size=110)]))
S.append(G(35, [art(35, 'Tỷ giá trung tâm ~25.694 đồng/USD', 'NHNN · công bố ngày 09/12/2026',
                    ['Sát vùng cao nhất từ trước tới nay', 'Lãi tiết kiệm 12 tháng nhóm NH lớn ~5,64%']),
                big('25.694', 35, y=.78, size=170, dt=2.4)], BLUE))
S.append(G(36, [big('8% – ~10%', 36, y=.4, size=190, c='red'), w('LÃI TRÁI PHIẾU NGÂN HÀNG', 36, size=100, y=.6, dt=1.4)], BLUE))
S.append(G(37, [cut('c09_dong_ho_cat', 37, y=.4, wd=520), w('TIỀN DÀI HẠN VẪN ĐẮT', 37, size=120, y=.74, hl=['ĐẮT'])], BLUE))
S.append(P(38, 'p04_ngan_hang', [w('GÓC NHÌN CỦA MÌNH', 38, size=110, y=.32, hl=['GÓC', 'NHÌN']),
                                 w('LÃI VAY KHÓ GIẢM MẠNH', 38, size=110, y=.52, dt=2.0, hl=['KHÓ'])], 'cyan', .22))
S.append(B(39, [vcard('p09_nguoi_tinh', 39, w=820), big('LÃI CAO LÂU HƠN?', 39, y=.88, size=110, dt=1.2)]))
# --- 03 CHỨNG KHOÁN
S.append(G(40, [big('03', 40, y=.3, size=260), w('CHỨNG KHOÁN', 40, size=170, hl=['CHỨNG', 'KHOÁN'])], GREEN))
S.append(G(41, [big('+29 ĐIỂM', 41, y=.38, size=220, c='green'), w('PHIÊN 9/12', 41, size=110, y=.6, dt=1.0)], GREEN))
S.append(dict(at=42, bg='sat', lat=21.0245, lon=105.8412, z0=10, z1=15, zoom_dur=2.4, overlay='green', overlay_a=.22,
              el=[cut('c07_container', 42, y=.34, wd=620, dt=0.6),
                  w('HOÀN TẤT ĐÀM PHÁN THƯƠNG MẠI VIỆT – MỸ', 42, size=92, y=.68, dt=1.2, hl=['VIỆT', 'MỸ'])]))
S.append(G(43, [cut('c06_nen_ck', 43, y=.36, wd=940), big('1.672,03', 43, y=.66, size=180, dt=1.6),
                w('+0,05 ĐIỂM · 10/12', 43, size=90, y=.8, dt=3.2)], GREEN))
S.append(G(44, [dict(type='bars', at=44, vals=[14400, 9762], cols=['green', 'red'], y=.8, h=900, bw=280, step=1.2,
                     labels=['9/12', '10/12'], tops=['≈14.400 TỶ', '9.762 TỶ']),
                big('-32% THANH KHOẢN', 44, y=.12, size=100, c='red')], GREEN))
S.append(G(45, [big('-60 TỶ', 45, y=.42, size=220, c='red'), w('KHỐI NGOẠI BÁN RÒNG', 45, size=100, y=.62)], GREEN))
S.append(B(46, [vcard('p05_bang_dien', 46, w=820), big('TIN TỐT ĐẾN, TIỀN KHÔNG THEO', 46, y=.89, size=74, dt=0.8)]))
S.append(G(47, [w('MUA TIN TRONG 1 BUỔI CHIỀU', 47, size=110, y=.4, hl=['MUA', 'TIN']), w('RỒI CHỜ CHI TIẾT', 47, size=110, y=.58, dt=1.8)], GREEN))
S.append(dict(at=48, bg='photo', src=C + 'p06_cang_bien.jpg', dim=.2, overlay='green', overlay_a=.18,
              el=[w('THUẾ TỪNG NHÓM HÀNG', 48, size=110, y=.38, hl=['THUẾ']), w('CAM KẾT MUA HÀNG MỸ', 48, size=110, y=.56, dt=2.4)]))
S.append(G(49, [big('20%', 49, x=.3, y=.42, size=230, c='red'), big('0%', 49, x=.74, y=.42, size=230, c='green', dt=2.2),
                w('THUẾ ĐỐI ỨNG · MỘT SỐ NHÓM VỀ 0', 49, size=84, y=.66, dt=0.8)], GREEN))
S.append(G(50, [big('-6%', 50, y=.42, size=280, c='red'), w('VN-INDEX TỪ ĐẦU NĂM', 50, size=100, y=.64)], RED))
S.append(G(51, [big('1.700', 51, y=.4, size=260), w('VÙNG KHÁNG CỰ', 51, size=110, y=.62, hl=['KHÁNG', 'CỰ'])], GREEN))
S.append(P(52, 'p05_bang_dien', [w('GÓC NHÌN CỦA MÌNH', 52, size=110, y=.28, hl=['GÓC', 'NHÌN']),
                                 big('> 15.000 TỶ', 52, y=.5, size=150, c='green', dt=3.0),
                                 w('DÒNG TIỀN THẬT', 52, size=110, y=.66, dt=4.8)], 'green', .2))
S.append(G(53, [big('< 10.000 TỶ', 53, y=.38, size=150, c='red'), w('NHỊP HỒI ĐỂ QUAN SÁT', 53, size=110, y=.58, dt=2.6, hl=['QUAN', 'SÁT'])], GREEN))
# --- 04 THỦ THIÊM
S.append(G(54, [big('04', 54, y=.3, size=260), w('BẤT ĐỘNG SẢN', 54, size=150, hl=['BẤT', 'ĐỘNG', 'SẢN'])], PUR))
S.append(dict(at=55, bg='sat', lat=10.7745, lon=106.7262, z0=10, z1=15, zoom_dur=2.4, overlay=PURC, overlay_a=.24,
              el=[w('THỦ THIÊM · SÁNG NAY 9:30', 55, size=110, y=.3, hl=['THỦ', 'THIÊM']),
                  cut('c05_bua_go', 55, y=.66, wd=520, dt=2.6)]))
S.append(B(56, [vcard('p08_chung_cu_trong', 56, w=820), big('3.790 CĂN · XÂY XONG 2015', 56, y=.89, size=76, dt=1.0)]))
S.append(G(57, [big('18.253 TỶ', 57, y=.42, size=200), w('TỔNG GIÁ KHỞI ĐIỂM', 57, size=110, y=.62)], PUR))
S.append(G(58, [art(58, 'Đấu giá 5 lô R1–R5, Thủ Thiêm', 'Trung tâm DV đấu giá tài sản TP.HCM · 11/12/2026',
                    ['Tiền đặt trước: hơn 3.650 tỷ (20%)', 'Bước giá: 30 tỷ đồng', 'Tổng diện tích: ~78.823 m²'])], PUR))
S.append(G(59, [big('18.253 : 3.790', 59, y=.34, size=130, c='white'), big('≈ 4,8 TỶ/CĂN', 59, y=.54, size=150, dt=3.0),
                w('ĐÃ GỒM CẢ ĐẤT', 59, size=90, y=.7, dt=5.0)], PUR))
S.append(G(60, [cut('c08_chia_khoa', 60, y=.38, wd=520), w('CHƯA TÍNH CẢI TẠO & LÃI VỐN', 60, size=100, y=.72, hl=['CẢI', 'TẠO', 'LÃI', 'VỐN'])], PUR))
S.append(G(61, [w('KHÔNG NẰM Ở CON SỐ NGHÌN TỶ', 61, size=110, strike=['NGHÌN', 'TỶ'])], PUR))
S.append(G(62, [big('3/4 LÔ', 62, y=.38, size=230, c='red'), w('KHÔNG AI ĐẤU GIÁ · 27/11', 62, size=100, y=.6, dt=2.0)], RED))
S.append(G(63, [art(63, 'Lô duy nhất trúng chỉ cao hơn khởi điểm ~27 tỷ', 'Đấu giá Thủ Thiêm · 27/11/2026',
                    ['3 lô còn lại không có người tham gia']), ], PUR))
S.append(B(64, [vcard('p11_dau_gia', 64, w=860), w('HẾT THỜI TRẢ GIÁ BẰNG MỌI GIÁ', 64, size=80, y=.88, strike=['MỌI', 'GIÁ'])]))
S.append(G(65, [cut('c09_dong_ho_cat', 65, x=.3, y=.42, wd=420), cut('c04_dola', 65, x=.72, y=.42, wd=420, dt=1.0),
                w('TIỀN VAY VẪN ĐẮT', 65, size=120, y=.72, dt=1.6, hl=['ĐẮT'])], PUR))
S.append(P(66, 'p07_thu_thiem', [w('GÓC NHÌN CỦA MÌNH', 66, size=110, y=.28, hl=['GÓC', 'NHÌN']),
                                 big('SÁT GIÁ KHỞI ĐIỂM?', 66, y=.48, size=120, dt=2.2),
                                 w('KỲ VỌNG ĐANG HẠ NHIỆT', 66, size=100, y=.64, dt=4.4)], PURC, .24))
S.append(dict(at=67, bg='sat', lat=10.787, lon=106.745, z0=11, z1=15, zoom_dur=2.4, overlay=PURC, overlay_a=.24,
              el=[w('RƯỢT ĐUỔI GIÁ?', 67, size=130, y=.32, hl=['RƯỢT', 'ĐUỔI']),
                  w('GIÁ CĂN HỘ KHU ĐÔNG BỊ KÉO LÊN', 67, size=90, y=.68, dt=2.6)]))
S.append(B(68, [vcard('p12_gia_dinh', 68, w=820), w('NHÌN GIÁ GIAO DỊCH THẬT', 68, size=96, y=.88, hl=['THẬT'], dt=1.6)]))
# --- KẾT
S.append(dict(at=69, bg='sat', lat=10.7735, lon=106.7044, z0=11, z1=16, zoom_dur=2.4, overlay='cyan', overlay_a=.2,
              el=[w('NHÀ ĐẦU TƯ NHỎ NÊN NHÌN THẾ NÀO?', 69, size=110, hl=['THẾ', 'NÀO?'])]))
S.append(G(70, [big('1', 70, y=.24, size=220), w('TÍNH CHÊNH MUA–BÁN & CHÊNH THẾ GIỚI', 70, size=96, y=.5, hl=['CHÊNH']),
                cut('c03_can_vang', 70, y=.76, wd=420, dt=3.0)], TEAL))
S.append(G(71, [big('2', 71, y=.24, size=220), w('HẠN CHẾ VAY NỢ · CÓ QUỸ DỰ PHÒNG', 71, size=96, y=.5, hl=['QUỸ', 'DỰ', 'PHÒNG']),
                cut('c07_heo', 71, y=.76, wd=380, base=K, dt=2.0)], TEAL))
S.append(G(72, [big('3', 72, y=.24, size=220), w('NHÌN THANH KHOẢN KHÔNG CHỈ ĐIỂM SỐ', 72, size=96, y=.5, hl=['THANH', 'KHOẢN']),
                cut('c06_nen_ck', 72, y=.76, wd=800, dt=2.4)], TEAL))
S.append(P(73, 'p02_khach_vang', [big('GIỮ · BÁN · ĐỨNG NGOÀI?', 73, y=.42, size=100),
                                  w('VỚI KHOẢNG CHÊNH 20 TRIỆU', 73, size=96, y=.6, dt=0.5)], 'yellow', .15))
S.append(G(74, [w('BÌNH LUẬN CHO MÌNH BIẾT NHÉ', 74, size=120, hl=['BÌNH', 'LUẬN'])], TEAL))
S.append(G(75, [w('CHIA SẺ GÓC NHÌN – KHÔNG PHẢI KHUYẾN NGHỊ ĐẦU TƯ', 75, size=76, maxw=900)], 'gray'))

thumb = dict(lines=[dict(t='VÀNG RƠI 150 USD', c='white', size=100),
                    dict(t='SJC ĐỨNG IM', c='red', size=112),
                    dict(t='CHÊNH 20 TRIỆU', c='yellow', size=104)],
             img=C + 'p01_tiem_vang.jpg', chip='Nhận định 11/12')
spec = dict(d, scenes=S, music_db=-30, tint='gray', thumb=thumb)
print(json.dumps(spec, ensure_ascii=False))
