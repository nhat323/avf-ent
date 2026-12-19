#!/usr/bin/env python3
"""Spec collage: Nhận định 19/12/2026 (thứ Bảy) – lãi tiết kiệm cuối năm 9–10% và điều kiện; 3 NHTW tăng lãi; chứng khoán tuần. Mở kiểu B (lưới xanh ngọc + sổ tiết kiệm to giữa)."""
import json, sys

d = json.load(open(sys.argv[1], encoding='utf-8'))
C = 'cp/nd191226/'
C8 = 'cp/nd181226/'
C7 = 'cp/nd171226/'
C5 = 'cp/nd151226/'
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

RED, GOLD, BLUE, GREEN, PUR, TEAL = 'red', 'gold', 'blue', 'green', 'purple', 'teal'
BLUEC = [40, 90, 200]
TEALC = [20, 150, 140]
REDC = [200, 40, 40]
C4 = 'cp/nd141226/'
C6 = 'cp/nd161226/'
HOSE = (10.7713, 106.7040)      # Sở GDCK TP.HCM, Q1
HNX = (21.0236, 105.8585)       # Sở GDCK Hà Nội, 2 Phan Chu Trinh
NHNN = (21.0262, 105.8556)      # Ngân hàng Nhà nước, 49 Lý Thái Tổ, Hà Nội
BOJ = (35.6862, 139.7717)       # Ngân hàng Trung ương Nhật Bản, Nihonbashi, Tokyo
FED = (38.8928, -77.0458)       # Fed, tòa Eccles, Washington
ECB = (50.1096, 8.7032)         # ECB, Frankfurt
GUOM = (21.0288, 105.8525)      # Hồ Gươm, Hà Nội
S = []
A = S.append
# --- MỞ (B): lưới xanh ngọc + sổ tiết kiệm to giữa + big 10%
A(G(0, [w('LÃI TIẾT KIỆM', None, size=110, y=.14, dt=-0.3, hl=['TIẾT', 'KIỆM']),
        cut('c01_so_tiet_kiem', None, y=.42, wd=760, anim='pop', dt=-0.3),
        big('10%/NĂM', None, y=.68, size=230, dt=-0.3),
        w('NHƯNG PHẢI CÓ 2.000 TỶ', 0, size=104, y=.83, dt=2.6, maxw=980, hl=['2.000', 'TỶ'])], TEAL))
A(G(1, [cut('c08_cai_keo', 1, y=.3, wd=420), w('GỬI VÀI TRĂM TRIỆU TẠI QUẦY', 1, size=96, y=.54, maxw=980), big('≈ 5%', 1, y=.72, size=260, c='white', dt=1.8)], TEAL))
A(P(2, 'p12_xep_hang_ngan_hang', [w('CUỐI NĂM · BẢNG LÃI SUẤT', 2, size=96, y=.3, maxw=980), big('8% · 9%', 2, y=.5, size=230, dt=1.2)], TEALC, .24))
A(G(3, [cut('c09_qua_dia_cau', 3, y=.32, wd=460), w('MỸ · CHÂU ÂU · NHẬT BẢN', 3, size=104, y=.58, maxw=980, hl=['MỸ', 'ÂU', 'NHẬT']),
        w('CÙNG TĂNG LÃI TRONG 10 NGÀY', 3, size=96, y=.72, dt=1.4, maxw=980, hl=['10', 'NGÀY'])], BLUE))
A(P(4, 'p11_gia_dinh_tiet_kiem', [w('TIỀN GỬI CỦA BẠN NHẬN BAO NHIÊU?', 4, size=104, y=.3, maxw=940, hl=['BAO', 'NHIÊU?']),
                                  w('LÃI NĂM SAU ĐI ĐÂU?', 4, size=120, y=.56, dt=2.6, hl=['ĐI', 'ĐÂU?'])], TEALC, .22))
A(G(5, [w('THỨ BẢY · 4 CHUYỆN CHO TUẦN TỚI', 5, size=100, y=.5, maxw=960, hl=['4', 'CHUYỆN'])], 'gray'))
A(G(6, [w('LÃI TIẾT KIỆM CUỐI NĂM', 6, size=96, y=.2, dt=0.2, maxw=980, hl=['TIẾT', 'KIỆM']), w('VÌ SAO NGÂN HÀNG TRẢ CAO', 6, size=96, y=.33, dt=1.4, maxw=980, hl=['TRẢ', 'CAO']),
        w('3 NGÂN HÀNG TRUNG ƯƠNG', 6, size=96, y=.46, dt=3.0, maxw=980, hl=['3']), w('CHỨNG KHOÁN KHÉP TUẦN', 6, size=96, y=.59, dt=4.6, maxw=980, hl=['KHÉP', 'TUẦN']),
        cut('c02_kinh_lup_giay', 6, y=.81, wd=380, dt=0.6)], 'gray'))
# --- 01 LÃI TIẾT KIỆM CUỐI NĂM
A(G(7, [big('01', 7, y=.3, size=260), w('LÃI TIẾT KIỆM CUỐI NĂM', 7, size=130, y=.56, maxw=960, hl=['CUỐI', 'NĂM'])], TEAL))
A(G(8, [art(8, 'Lãi niêm yết cao nhất phổ biến kỳ hạn 12–24 tháng: 7,3%/năm', 'Báo Pháp luật Việt Nam · số liệu đến 13/12/2026',
            ['Một số ngân hàng cộng thêm ưu đãi đưa lãi thực nhận vượt 9%/năm.'])], TEAL))
A(G(9, [cut('c04_cau_thang_xu', 9, y=.38, wd=600), w('NHỮNG CON SỐ LỚN HƠN NHIỀU', 9, size=104, y=.7, maxw=980, hl=['LỚN', 'HƠN'])], TEAL))
A(P(10, 'p01_phong_vip_ngan_hang', [w('KỲ HẠN 12 THÁNG · TẠI QUẦY', 10, size=92, y=.24, maxw=980), big('10%', 10, y=.42, size=280, dt=0.8),
                                    w('GỬI TỪ 2.000 TỶ ĐỒNG', 10, size=110, y=.62, dt=2.6, maxw=980, hl=['2.000', 'TỶ'])], TEALC, .24))
A(G(11, [big('9%', 11, y=.32, size=280), w('KHOẢN GỬI TỪ 500 TỶ', 11, size=110, y=.56, dt=1.2, maxw=980, hl=['500', 'TỶ'])], TEAL))
A(G(12, [w('CÙNG NGÂN HÀNG · KHÁCH THƯỜNG', 12, size=96, y=.28, maxw=980), big('4,8 – 5%', 12, y=.5, size=230, c='white', dt=1.6)], TEAL))
A(G(13, [bars(13, [10, 5], ['yellow', 'gray'], ['TỪ 2.000 TỶ', 'KHÁCH THƯỜNG'], ['10%', '≈ 5%'], h=700, bw=300, step=1.0, y=.84),
         big('GẤP ĐÔI', 13, y=.15, size=150, c='white', dt=1.0)], GOLD))
A(G(14, [cut('c05_o_khoa_xich', 14, y=.36, wd=460), w('NGƯỜI GỬI NHỎ VẪN CÓ 9%', 14, size=104, y=.62, maxw=980), w('NHƯNG KÈM ĐIỀU KIỆN', 14, size=110, y=.76, dt=1.6, hl=['ĐIỀU', 'KIỆN'])], TEAL))
A(P(15, 'p03_app_ngan_hang', [w('NGÂN HÀNG SỐ · KHÁCH HÀNG MỚI', 15, size=92, y=.22, maxw=980, hl=['MỚI']), big('6,9% KÈM 2,2', 15, y=.4, size=150, c='white', dt=1.6),
                              big('TỐI ĐA 9,1%', 15, y=.56, size=180, dt=3.0), w('ĐẾN HẾT 31/12', 15, size=96, y=.7, dt=3.8)], TEALC, .24))
A(G(16, [w('TỪ 10 TRIỆU · KỲ HẠN 6 THÁNG', 16, size=96, y=.3, maxw=980, hl=['6', 'THÁNG']), big('≈ 9%', 16, y=.52, size=260, dt=1.6)], TEAL))
A(G(17, [w('ĐIỀU ĐÁNG CHÚ Ý', 17, size=130, y=.4, hl=['ĐÁNG', 'CHÚ', 'Ý']), w('KHÔNG NẰM Ở CON SỐ 9%', 17, size=110, y=.58, dt=1.0, maxw=980, strike=['9%'])], GOLD))
A(P(18, 'p02_doc_hop_dong', [w('KHÁCH HÀNG MỚI', 18, size=110, y=.26, dt=1.0, hl=['MỚI']), w('KỲ HẠN NGẮN', 18, size=110, y=.4, dt=2.0, hl=['NGẮN']),
                             w('THỜI HẠN ƯU ĐÃI', 18, size=110, y=.54, dt=2.8, hl=['THỜI', 'HẠN'])], TEALC, .2))
A(G(19, [cut('c03_hop_qua', 19, y=.38, wd=520), w('CỘNG THÊM CHỈ CHO KỲ ĐẦU', 19, size=104, y=.68, maxw=980, hl=['KỲ', 'ĐẦU'])], GOLD))
A(G(20, [w('ĐÁO HẠN · TỰ QUAY VÒNG', 20, size=100, y=.3, maxw=980), w('VỀ LÃI NIÊM YẾT THƯỜNG', 20, size=104, y=.44, dt=1.2, maxw=980, hl=['THƯỜNG']),
         cut('c07_mui_ten_do', 20, y=.7, wd=360, base=C4, dt=1.6)], RED))
A(G(21, [cut('c02_may_tinh_tien', 21, y=.42, wd=560, base=C7), w('PHÉP TÍNH GIẢ ĐỊNH', 21, size=120, y=.74, hl=['GIẢ', 'ĐỊNH'])], GOLD))
A(G(22, [w('200 TRIỆU · 6 THÁNG · LÃI 9%', 22, size=96, y=.28, maxw=980, hl=['9%']), big('≈ 9 TRIỆU', 22, y=.5, size=230, c='green', dt=2.4)], TEAL))
A(G(23, [w('CÙNG SỐ TIỀN · LÃI 5%', 23, size=104, y=.28, maxw=980), big('≈ 5 TRIỆU', 23, y=.5, size=230, c='white', dt=1.4)], TEAL))
A(G(24, [bars(24, [9, 5], ['green', 'gray'], ['LÃI 9%', 'LÃI 5%'], ['9 TRIỆU', '5 TRIỆU'], h=640, bw=300, step=1.0, y=.82),
         big('CHÊNH 4 TRIỆU', 24, y=.14, size=130, c='white', dt=1.2)], GOLD))
A(G(25, [w('GÓC NHÌN CỦA MÌNH', 25, size=110, y=.22, hl=['GÓC', 'NHÌN']), cut('c03_hop_qua', 25, y=.46, wd=380, dt=0.5),
         w('QUÀ NGẮN HẠN', 25, size=120, y=.68, dt=2.4, hl=['NGẮN', 'HẠN']), w('KHÔNG PHẢI LÃI BỀN VỮNG', 25, size=96, y=.8, dt=3.6, maxw=980)], TEAL))
A(G(26, [cut('c08_cai_keo', 26, y=.34, wd=440), w('TÁCH NHỎ KHOẢN GỬI', 26, size=110, y=.6, hl=['TÁCH', 'NHỎ']), w('VẪN GIỮ THANH KHOẢN', 26, size=100, y=.74, dt=2.0, maxw=980)], TEAL))
A(P(27, 'p09_pho_ngan_hang_hn', [w('ĐỪNG DỒN HẾT VÀO MỘT NƠI', 27, size=110, y=.36, maxw=940, hl=['ĐỪNG', 'DỒN']), w('VÌ VÀI PHẦN MƯỜI PHẦN TRĂM', 27, size=96, y=.56, dt=2.0, maxw=980)], REDC, .2))
# --- 02 VÌ SAO NGÂN HÀNG TRẢ CAO
A(G(28, [big('02', 28, y=.3, size=260), w('VÌ SAO NGÂN HÀNG TRẢ CAO', 28, size=130, y=.56, maxw=960, hl=['TRẢ', 'CAO'])], BLUE))
A(G(29, [cut('c05_can_can', 29, y=.38, wd=600, base=C8), w('CHO VAY ĐUA VỚI HUY ĐỘNG', 29, size=104, y=.7, maxw=980, hl=['CHO', 'VAY', 'HUY', 'ĐỘNG'])], BLUE))
A(G(30, [w('ĐẾN 20/11 · TÍN DỤNG TĂNG', 30, size=100, y=.3, maxw=980), big('13,63%', 30, y=.5, size=260, dt=1.6)], BLUE))
A(G(31, [bars(31, [363, 346], ['yellow', 'gray'], ['TÍN DỤNG', 'HUY ĐỘNG'], ['13,63%', '13,46%'], h=700, bw=300, step=1.0, y=.84),
         big('HUY ĐỘNG CHẬM HƠN', 31, y=.14, size=100, c='white', dt=0.8)], BLUE))
A(G(32, [cut('c06_tui_tien', 32, y=.38, wd=520, base=C4), w('TIỀN RA NHANH HƠN TIỀN VÀO', 32, size=104, y=.68, maxw=980, hl=['RA', 'NHANH'])], RED))
A(G(33, [art(33, 'Tỷ lệ cho vay trên huy động toàn hệ thống khoảng 112%', 'VIS Rating · quý III/2026', ['Ngân hàng cho vay ra nhiều hơn tiền gửi nhận vào.'])], BLUE))
A(G(34, [cut('c07_toa_nha_ngan_hang', 34, y=.36, wd=560), w('CHO VAY NHIỀU HƠN', 34, size=110, y=.64, hl=['NHIỀU', 'HƠN']), w('TIỀN GỬI NHẬN VÀO', 34, size=104, y=.77, dt=1.4)], BLUE))
A(P(35, 'p04_kho_hang_tet', [w('MÙA DOANH NGHIỆP VAY VỐN', 35, size=100, y=.28, maxw=980), w('NHẬP HÀNG · TRẢ LƯƠNG · THƯỞNG TẾT', 35, size=88, y=.44, dt=1.6, maxw=980, hl=['THƯỞNG', 'TẾT'])], BLUEC, .22))
A(G(36, [cut('c06_bieu_do_cot_xanh', 36, y=.38, wd=560), w('THIẾU VỐN THÌ TĂNG LÃI', 36, size=110, y=.68, maxw=980, hl=['TĂNG', 'LÃI'])], BLUE))
A(P(37, 'p05_thuong_tet', [w('LÃI CỘNG THÊM NỞ RỘ', 37, size=110, y=.34, maxw=980, hl=['NỞ', 'RỘ']), big('THÁNG 12', 37, y=.54, size=200, dt=1.2)], TEALC, .22))
A(SAT(38, *NHNN, [w('NHNN · PHÁT SINH MỚI ĐẦU THÁNG 11', 38, size=86, y=.24, maxw=980), w('LÃI TIỀN GỬI BÌNH QUÂN', 38, size=96, y=.36, dt=1.4, maxw=980),
                  big('≈ 6,06%', 38, y=.52, size=220, dt=2.6), w('CAO HƠN CUỐI 2025 · 0,83 ĐIỂM', 38, size=88, y=.68, dt=3.4, maxw=980)], BLUEC, .26, z0=12, z1=16))
A(G(39, [w('NHƯNG HÃY NHÌN', 39, size=120, y=.4), w('CHIỀU NGƯỢC LẠI', 39, size=130, y=.56, dt=0.8, hl=['NGƯỢC', 'LẠI'])], RED))
A(G(40, [w('LÃI CHO VAY MỚI BÌNH QUÂN', 40, size=100, y=.3, maxw=980), big('≈ 8,54%', 40, y=.5, size=250, c='white', dt=1.4)], RED))
A(G(41, [bars(41, [100, 100], ['green', 'red'], ['NGƯỜI GỬI', 'NGƯỜI VAY'], ['ĐƯỢC THÊM', 'TRẢ THÊM'], h=560, bw=300, step=0.4, y=.74),
         big('HAI MẶT', 41, y=.16, size=150, c='white')], GOLD))
A(G(42, [w('GÓC NHÌN CỦA MÌNH', 42, size=110, y=.22, hl=['GÓC', 'NHÌN']), w('TÍN DỤNG CÒN CHẠY NHANH HƠN', 42, size=96, y=.42, dt=1.2, maxw=980),
         w('LÃI TIẾT KIỆM KHÓ GIẢM SÂU', 42, size=104, y=.58, dt=3.0, maxw=980, hl=['KHÓ', 'GIẢM'])], BLUE))
A(G(43, [cut('c03_hop_qua', 43, y=.36, wd=420), w('SAU TẾT TIỀN GỬI QUAY LẠI', 43, size=100, y=.6, maxw=980), w('LÃI CỘNG THÊM BIẾN MẤT ĐẦU TIÊN', 43, size=92, y=.74, dt=2.2, maxw=940, hl=['BIẾN', 'MẤT'])], RED))
# --- 03 BA NGÂN HÀNG TRUNG ƯƠNG
A(G(44, [big('03', 44, y=.3, size=260), w('3 NGÂN HÀNG TRUNG ƯƠNG CÙNG TĂNG LÃI', 44, size=110, y=.56, maxw=960, hl=['TĂNG', 'LÃI'])], BLUE))
A(SAT(45, *FED, [w('9/12 · CỤC DỰ TRỮ LIÊN BANG MỸ', 45, size=88, y=.26, maxw=980), big('4 – 4,25%', 45, y=.45, size=220, dt=1.6)], BLUEC, .26, z0=11, z1=16))
A(SAT(46, *ECB, [w('17/12 · CHÂU ÂU', 46, size=110, y=.3), w('CŨNG TĂNG LÃI', 46, size=120, y=.46, dt=1.2, hl=['TĂNG', 'LÃI'])], BLUEC, .26, z0=11, z1=16))
A(SAT(47, *BOJ, [w('18/12 · NHẬT BẢN', 47, size=110, y=.24), big('1,25%', 47, y=.4, size=160, c='white', dt=1.6), big('LÊN 1,5%', 47, y=.56, size=210, dt=2.6)], BLUEC, .26, z0=11, z1=16))
A(P(48, 'p08_tokyo_sang', [big('CAO NHẤT TỪ 1995', 48, y=.32, size=100), w('7 PHIẾU THUẬN · 2 PHIẾU CHỐNG', 48, size=92, y=.5, dt=2.0, maxw=980)], BLUEC, .24))
A(G(49, [w('LẦN ĐẦU TỪ 1989', 49, size=120, y=.3, hl=['1989']), big('3 LẦN', 49, y=.5, size=260, dt=1.4), w('TĂNG LÃI TRONG MỘT NĂM', 49, size=100, y=.68, dt=2.2, maxw=980)], BLUE))
A(G(50, [w('ĐIỀU ĐÁNG CHÚ Ý', 50, size=130, y=.36, hl=['ĐÁNG', 'CHÚ', 'Ý']), w('KHÔNG NẰM Ở MỨC 1,5%', 50, size=110, y=.54, dt=0.7, maxw=980, strike=['1,5%']),
         w('ĐÃ ĐƯỢC DỰ BÁO TRƯỚC', 50, size=96, y=.7, dt=1.8, maxw=980)], GOLD))
A(G(51, [cut('c03_chong_dong_xu', 51, y=.34, wd=520, base=C8), w('ĐỒNG YÊN VẪN YẾU', 51, size=110, y=.58, hl=['YẾU']), big('≈ 161 YÊN/USD', 51, y=.74, size=130, dt=1.6)], RED))
A(G(52, [bars(52, [425, 150], ['yellow', 'red'], ['MỸ', 'NHẬT'], ['4,25%', '1,5%'], h=700, bw=300, step=1.0, y=.84),
         big('CHÊNH LỆCH QUÁ LỚN', 52, y=.14, size=100, c='white', dt=1.6)], BLUE))
A(G(53, [cut('c09_den_giao_thong', 53, y=.32, wd=280, base=C8), w('CÂN NHẮC TĂNG LÃI', 53, size=110, y=.58, hl=['TĂNG', 'LÃI']), w('Ở MỖI CUỘC HỌP', 53, size=120, y=.72, dt=1.4, hl=['MỖI'])], RED))
A(P(54, 'p07_doi_ngoai_te', [w('LÃI THẾ GIỚI CHƯA HẠ', 54, size=110, y=.28, maxw=980), w('ĐÔ LA CÒN MẠNH', 54, size=120, y=.44, dt=1.4, hl=['MẠNH']),
                             w('TỶ GIÁ CÒN CHỊU SỨC ÉP', 54, size=104, y=.6, dt=2.8, maxw=980, hl=['SỨC', 'ÉP'])], BLUEC, .24, base=C4))
A(SAT(55, *NHNN, [w('NGÂN HÀNG NHÀ NƯỚC', 55, size=110, y=.3), w('KHÓ CÓ DƯ ĐỊA HẠ LÃI', 55, size=110, y=.46, dt=1.4, maxw=980, hl=['KHÓ'])], BLUEC, .26, z0=12, z1=16))
A(G(56, [w('GÓC NHÌN CỦA MÌNH', 56, size=110, y=.22, hl=['GÓC', 'NHÌN']), w('LÃI GIẢM MẠNH NHƯ 2023', 56, size=104, y=.44, dt=1.4, maxw=980, strike=['MẠNH']),
         big('KHÓ XẢY RA', 56, y=.62, size=180, dt=3.0)], BLUE))
A(G(57, [cut('c08_mui_ten_xanh', 57, y=.32, wd=380, base=C2), w('MỸ DỪNG TĂNG', 57, size=110, y=.56, hl=['DỪNG']), w('TỶ GIÁ DỊU · LÃI TRONG NƯỚC MỚI CÓ CỬA HẠ', 57, size=88, y=.71, dt=2.0, maxw=940, hl=['CỬA', 'HẠ'])], GREEN))
# --- 04 CHỨNG KHOÁN KHÉP TUẦN
A(G(58, [big('04', 58, y=.3, size=260), w('CHỨNG KHOÁN KHÉP TUẦN', 58, size=140, y=.56, maxw=960, hl=['KHÉP', 'TUẦN'])], RED))
A(SAT(59, *HOSE, [w('PHIÊN 18/12 · VN-INDEX', 59, size=100, y=.24, maxw=980, hl=['18/12']), big('1.643,33', 59, y=.42, size=220, dt=0.8),
                  big('-5,3 ĐIỂM', 59, y=.58, size=150, c='white', dt=1.8), w('4 PHIÊN GIẢM LIÊN TIẾP', 59, size=96, y=.72, dt=3.0, maxw=980)], REDC, .26, z0=12, z1=16))
A(G(60, [bars(60, [60, 43], ['gray', 'red'], ['11/12', '18/12'], ['1.660,1', '1.643,33'], h=680, bw=300, step=1.0, y=.84),
         big('TUẦN ≈ -17 ĐIỂM', 60, y=.14, size=100, c='white', dt=1.0)], RED))
A(G(61, [cut('c08_mui_ten_xanh', 61, y=.3, wd=360, base=C2), w('KHỐI NGOẠI MUA RÒNG', 61, size=110, y=.54, hl=['MUA', 'RÒNG']), big('HƠN 143 TỶ', 61, y=.7, size=190, dt=1.4)], GREEN))
A(P(62, 'p06_phong_hop_quy', [w('MUA THEO LỊCH CƠ CẤU QUỸ', 62, size=100, y=.3, maxw=980), w('CHƯA PHẢI VỐN NGOẠI QUAY LẠI', 62, size=100, y=.48, dt=2.0, maxw=980, strike=['QUAY', 'LẠI'])], REDC, .2, base=C8))
A(G(63, [cut('c05_can_can', 63, y=.36, wd=560, base=C8), w('TIẾT KIỆM TRÊN 7%', 63, size=110, y=.64, hl=['7%']), w('CỔ PHIẾU BÙ RỦI RO BAO NHIÊU', 63, size=96, y=.77, dt=1.8, maxw=980, hl=['RỦI', 'RO'])], GOLD))
A(G(64, [w('GÓC NHÌN CỦA MÌNH', 64, size=110, y=.22, hl=['GÓC', 'NHÌN']), big('1.630 – 1.640', 64, y=.46, size=170, dt=1.4), w('MỐC CẦN GIỮ TUẦN TỚI', 64, size=100, y=.62, dt=2.6, maxw=980)], BLUE))
A(G(65, [cut('c08_bieu_do_nen', 65, y=.34, wd=560, base=C6), w('THỦNG KHI THANH KHOẢN THẤP', 65, size=100, y=.62, maxw=980), w('TÌM MỨC CÂN BẰNG THẤP HƠN', 65, size=100, y=.76, dt=2.0, maxw=980, hl=['THẤP', 'HƠN'])], RED))
A(P(66, 'p10_nha_dau_tu_tre', [w('GIỮ ĐƯỢC · KHỐI NGOẠI KHÔNG BÁN MẠNH', 66, size=88, y=.3, maxw=940), w('NHỊP HỒI CUỐI NĂM CÓ CƠ SỞ', 66, size=100, y=.5, dt=2.4, maxw=980, hl=['NHỊP', 'HỒI'])], [30, 140, 60], .2))
# --- KẾT
A(P(67, 'p08_vo_chong_tinh', [w('NHÀ ĐẦU TƯ NHỎ NÊN NHÌN THẾ NÀO?', 67, size=110, hl=['THẾ', 'NÀO?'])], TEALC, .24, base=C8))
A(G(68, [big('1', 68, y=.2, size=220), w('ĐỌC KỸ ĐIỀU KIỆN LÃI CAO', 68, size=100, y=.4, maxw=920, dt=0.3, hl=['ĐIỀU', 'KIỆN']),
         w('TIỀN TỐI THIỂU · KHÁCH MỚI · LÃI TÁI TỤC', 68, size=84, y=.54, dt=2.2, maxw=980), cut('c02_kinh_lup_giay', 68, y=.78, wd=420, dt=0.6)], TEAL))
A(G(69, [big('2', 69, y=.2, size=220), w('LÃI TIẾT KIỆM KHÓ GIẢM SÂU', 69, size=100, y=.4, maxw=920, dt=0.3), w('THƯỚC ĐO CHO MỌI KÊNH KHÁC', 69, size=100, y=.54, dt=2.4, maxw=980, hl=['THƯỚC', 'ĐO']),
         cut('c06_heo_dat', 69, y=.79, wd=400, base=C8, dt=0.8)], GOLD))
A(G(70, [big('3', 70, y=.2, size=220), w('ĐỪNG VAY ĐỂ ĐẦU TƯ', 70, size=110, y=.4, maxw=920, dt=0.3, hl=['ĐỪNG', 'VAY']), w('KHI CHI PHÍ VỐN ĐANG TĂNG', 70, size=96, y=.54, dt=1.6, maxw=980),
         cut('c05_o_khoa_xich', 70, y=.78, wd=380, dt=0.8)], RED))
A(SAT(71, *GUOM, [w('BẠN ĐANG GỬI LÃI BAO NHIÊU?', 71, size=104, y=.32, maxw=940, hl=['BAO', 'NHIÊU?']), w('CÓ ĐƯỢC CỘNG THÊM KHÔNG?', 71, size=100, y=.5, dt=2.0, maxw=980, hl=['CỘNG', 'THÊM'])], TEALC, .28, z0=12, z1=16))
A(G(72, [w('BÌNH LUẬN CHO MÌNH BIẾT NHÉ', 72, size=110, y=.5, maxw=940, hl=['BÌNH', 'LUẬN']), cut('c01_so_tiet_kiem', 72, y=.76, wd=420, dt=0.4)], TEAL))
A(G(73, [w('CHIA SẺ GÓC NHÌN – KHÔNG PHẢI KHUYẾN NGHỊ ĐẦU TƯ', 73, size=92, maxw=900)], 'gray'))

thumb = dict(lines=[dict(t='LÃI 10%', c='white', size=116),
                    dict(t='CẦN 2.000 TỶ', c='red', size=104),
                    dict(t='BẠN ĐƯỢC 5%?', c='yellow', size=96)],
             img=C + 'p01_phong_vip_ngan_hang.jpg', chip='Nhận định 19/12')
spec = dict(d, scenes=S, music_db=-30, tint='teal', thumb=thumb)
print(json.dumps(spec, ensure_ascii=False))
