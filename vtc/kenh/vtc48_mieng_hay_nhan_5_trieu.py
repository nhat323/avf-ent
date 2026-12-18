"""vtc48 – "Cuối tuần mua vàng: miếng hay nhẫn? Chọn sai đắt hơn 5 triệu" (tác vụ tự động, khung tối 18/12/2026, bài 2, kiểu CD nhóm 4) – @firefighter88888.
Số liệu: Báo Nghệ An 16:00 18/12: SJC miếng 132/136, nhẫn SJC 131,8/135,8, nhẫn BTMC 130,5/134,5, nhẫn PNJ 126,5/131 (+1,5/+1);
XAU 3.650 (Twelve Data nến 18:00), VCB bán 26.290 (VTC News 8:30) -> quy đổi 115,7; chênh miếng 20,3, nhẫn PNJ 15,3;
khoảng mua–bán 4 / 4,5 -> hòa vốn cần +3,0% / +3,6% giá mua vào; 1 chỉ PNJ bán ~13,1 triệu.
Dùng: python3 vtc48_mieng_hay_nhan_5_trieu.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc48/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('TỐI 18/12 · NGƯỜI MUA', 0, y=0.13),
    ph(P + 'g01_mieng_va_nhan.jpg', 0, cap='cuối tuần mua vàng', capc='yellow', y=0.31, w=0.6),
    tx('VÀNG MIẾNG', T(0, 1), x=0.27, y=0.49, c='yellow', size=54),
    tx('HAY', T(0, 1, 0.6), y=0.49, size=40),
    tx('VÀNG NHẪN?', T(0, 1, 1.0), x=0.75, y=0.49, c='lime', size=54),
    tx('CHỌN SAI', T(1), y=0.58, c='red', size=60),
    box('ĐẮT HƠN TỚI 5 TRIỆU', T(1, 1), y=0.66, c='red', size=50),
]))
rows = [('MIẾNG SJC', '132', '136', 3), ('NHẪN SJC', '131,8', '135,8', 4), ('NHẪN BTMC', '130,5', '134,5', 5), ('NHẪN PNJ', '126,5', '131', 6)]
items = [chip('GIÁ CHIỀU NAY (TRIỆU)', T(2), y=0.13),
         tx('MUA', T(2), x=0.6, y=0.22, size=36), tx('BÁN', T(2), x=0.84, y=0.22, size=36)]
for i, (n, m, b, s) in enumerate(rows):
    y = 0.3 + i * 0.085
    items += [tx(n, T(s), x=0.24, y=y, size=42, c='yellow' if i == 0 else 'white'),
              tx(m, T(s, 0, 0.6), x=0.6, y=y, c='lime', size=60), tx(b, T(s, 0, 1.4), x=0.84, y=y, c='red', size=60)]
items += [tx('nguồn: Báo Nghệ An 16:00', T(6, 0, 1.6), y=0.7, size=28, upper=False)]
B.append(dict(**{'from': T(2)}, trans='through', items=items))
B.append(dict(**{'from': T(7)}, items=[
    chip('THẾ GIỚI QUY ĐỔI', T(7), y=0.13),
    ph('cp/vtc32/g02_bang_gia.jpg', T(7), cap='XAU 3.650 · Twelve Data 18:00', capc='yellow', y=0.31, w=0.58),
    tx('CHỈ KHOẢNG', T(7), y=0.5, size=44),
    tx('115,7', T(7, 0, 1.6), y=0.59, c='lime', size=140),
    tx('TRIỆU/LƯỢNG', T(7, 0, 1.8), y=0.67, size=44),
]))
B.append(dict(**{'from': T(8)}, items=[
    chip('CAO HƠN THẾ GIỚI', T(8), y=0.13),
    ph(P + 'g04_khoang_trong.jpg', T(8), cap='khoảng cách phải trả', capc='yellow', y=0.3, w=0.56),
    tx('VÀNG MIẾNG', T(8, 1), x=0.27, y=0.46, size=38),
    tx('+20,3', T(8, 1, 1.0), x=0.27, y=0.53, c='red', size=96),
    tx('NHẪN PNJ', T(8, 2), x=0.73, y=0.46, size=38),
    tx('+15,3', T(8, 2, 1.0), x=0.73, y=0.53, c='yellow', size=96),
    box('RẺ HƠN 5 TRIỆU/LƯỢNG', T(8, 3), y=0.64, c='lime', size=46),
]))
B.append(dict(**{'from': T(9)}, trans='through', items=[
    chip('VÌ SAO NHẪN?', T(9), y=0.13),
    ph(P + 'g03_bo_lo.jpg', T(9), cap='hợp với người tích sản', capc='lime', y=0.31, w=0.58),
    tx('THỨ NHẤT', T(10), y=0.5, c='yellow', size=48),
    tx('BÁM GIÁ THẾ GIỚI SÁT HƠN', T(10, 1), y=0.57, c='lime', size=46, maxw=0.9),
    tx('CHÊNH LỆCH THẤP HƠN MIẾNG', T(10, 2), y=0.64, size=42, maxw=0.9),
]))
B.append(dict(**{'from': T(11)}, items=[
    chip('DỄ CHIA NHỎ', T(11), y=0.13),
    ph('cp/vtc34/g04_mot_chi.jpg', T(11), cap='một chỉ, hai chỉ', capc='yellow', y=0.3, w=0.56),
    tx('THỨ HAI · 1 CHỈ NHẪN PNJ', T(11, 4), y=0.46, size=42, maxw=0.9),
    tx('~13,1 TRIỆU', T(11, 4, 1.6), y=0.535, c='lime', size=96),
    tx('THỨ BA', T(12), y=0.62, c='yellow', size=44),
    box('BÁN VÀI CHỈ LINH HOẠT', T(12, 2), y=0.69, c='lime', size=44),
]))
B.append(dict(**{'from': T(13)}, trans='through', items=[
    chip('NGHỊCH LÝ HÔM NAY', T(13), y=0.13),
    ph(P + 'g02_so_gia.jpg', T(13), cap='mỗi tiệm một giá', capc='yellow', y=0.31, w=0.58),
    ic('down', T(13, 1), x=0.2, y=0.5, c='red', size=70),
    tx('THẾ GIỚI −70 ĐÔ', T(13, 1), x=0.58, y=0.5, c='red', size=56),
    ic('up', T(13, 2), x=0.2, y=0.59, c='lime', size=70),
    tx('NHẪN PNJ +1,5 / +1', T(13, 2), x=0.58, y=0.59, c='lime', size=56, maxw=0.74),
    box('NHẪN KHÔNG LUÔN RẺ', T(14), y=0.68, c='yellow', size=44),
]))
B.append(dict(**{'from': T(15)}, items=[
    chip('CÁI BẪY LỚN NHẤT', T(15), y=0.13),
    ph('cp/vtc27/g04_bay.jpg', T(15), cap='khoảng mua – bán', capc='red', y=0.3, w=0.56),
    tx('SJC', T(16), x=0.27, y=0.46, size=40),
    tx('4 TRIỆU', T(16, 0, 1.6), x=0.27, y=0.53, c='red', size=72),
    tx('NHẪN PNJ', T(16, 1), x=0.73, y=0.46, size=40),
    tx('4,5 TRIỆU', T(16, 1, 0.8), x=0.73, y=0.53, c='red', size=72),
    tx('MUA XONG BÁN NGAY = MẤT LUÔN', T(17), y=0.61, size=40, maxw=0.9),
    box('TĂNG 3%–3,6% MỚI HÒA VỐN', T(17, 2), y=0.68, c='yellow', size=38),
]))
B.append(dict(**{'from': T(18)}, trans='through', items=[
    chip('HAI KỊCH BẢN', T(18), y=0.13),
    ic('up', T(18), y=0.21, c='lime', size=76),
    tx('THẾ GIỚI HỒI, CHÊNH GIỮ NGUYÊN', T(18, 1), y=0.29, c='lime', size=44, maxw=0.9),
    tx('→ MUA GIÁ THẤP VỀ BỜ SỚM', T(18, 2), y=0.36, c='lime', size=50, maxw=0.9),
    ic('down', T(19), y=0.47, c='red', size=76),
    tx('THẾ GIỚI GIẢM, CHÊNH HẸP LẠI', T(19, 1), y=0.55, c='red', size=44, maxw=0.9),
    tx('→ MUA CHÊNH 20 TRIỆU THIỆT HƠN', T(19, 2), y=0.62, c='red', size=46, maxw=0.9),
]))
B.append(dict(**{'from': T(20)}, items=[
    chip('GÓC NHÌN CÁ NHÂN', T(20), y=0.13),
    ph(P + 'g05_ghi_chep.jpg', T(20), cap='tích sản tối ưu', capc='lime', y=0.3, w=0.54),
    ic('check', T(20, 1), x=0.14, y=0.47, c='lime', size=56),
    tx('MUA ĐỀU, MUA NHỎ', T(20, 1), x=0.55, y=0.47, c='lime', size=42, maxw=0.74),
    ic('check', T(20, 3), x=0.14, y=0.535, c='lime', size=56),
    tx('CHỈ TIỀN NHÀN RỖI', T(20, 3), x=0.55, y=0.535, c='lime', size=42, maxw=0.74),
    ic('x', T(21), x=0.14, y=0.6, c='red', size=56),
    tx('KHÔNG VAY, KHÔNG TẤT TAY', T(21), x=0.55, y=0.6, c='red', size=42, maxw=0.74),
    ic('check', T(21, 2), x=0.14, y=0.665, c='lime', size=56),
    tx('SO GIÁ VÀI NƠI', T(21, 2), x=0.55, y=0.665, c='lime', size=42, maxw=0.74),
    ic('check', T(21, 3), x=0.14, y=0.73, c='lime', size=56),
    tx('GIỮ HÓA ĐƠN', T(21, 3), x=0.55, y=0.73, c='lime', size=42, maxw=0.74),
    box('LƯỚT SÓNG = RỦI RO LỚN', T(22), y=0.81, c='red', size=40),
]))
B.append(dict(**{'from': T(23)}, trans='through', zoom=1.0, items=[
    ph(P + 'g01_mieng_va_nhan.jpg', T(23), cap='anh chị em tích gì?', capc='yellow', y=0.27, w=0.56),
    tx('VÀNG NHẪN', T(23), y=0.45, c='lime', size=66),
    tx('HAY VÀNG MIẾNG?', T(23, 0, 1.0), y=0.53, c='yellow', size=60, maxw=0.9),
    tx('ĐỂ LẠI BÌNH LUẬN NHÉ', T(24), y=0.61, size=46),
    tx(DIS, T(24, 0, 0.6), y=0.7, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
