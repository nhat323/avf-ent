"""vtc43 – "Nâng lãi suất đè vàng, mà vẫn gom ròng 40 tấn" (tác vụ tự động, khung tối 17/12/2026, bài 1, kiểu CD nhóm 3) – @financialnews88888.
Số liệu: Twelve Data XAU/USD M30 (3.674 nến 18:00 17/12; chiều 3.671–3.688; đáy sáng 3.656; đáy 3.614 nến 23:30 16/12; đỉnh 3.726 nến 1:00 16/12);
SJC 131,5/135,5 (bảng 17:30), VCB bán 26.290 (Báo Lâm Đồng) -> chênh 19,0; FedWatch 80,4% + lợi suất 10 năm 4,91% (Reuters); ECB 2,75, BoJ 1,5 (forex.com);
WGC: mua ròng 40 tấn tháng 10, tháng thứ 7; Trung Quốc +19,9 tấn tháng 11, tháng thứ 25.
Dùng: python3 vtc43_gom_40_tan_vang.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc43/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('TỐI 17/12 · CHUYỆN LẠ', 0, y=0.13),
    ph(P + 'g01_gom_vang.jpg', 0, cap='ai đang gom vàng?', capc='yellow', y=0.31, w=0.6),
    tx('NGÂN HÀNG TRUNG ƯƠNG', 0, y=0.475, size=54, maxw=0.9),
    tx('NÂNG LÃI SUẤT', T(1, 0, 1.2), y=0.545, c='red', size=72, maxw=0.9),
    tx('MÀ VẪN GOM', T(2, 1), y=0.615, size=46),
    tx('40 TẤN VÀNG', T(2, 1, 0.7), y=0.69, c='yellow', size=104, maxw=0.92),
]))
B.append(dict(**{'from': T(4)}, trans='through', items=[
    chip('XAU/USD · TWELVE DATA', T(4), y=0.13),
    tx('HƠN 18 GIỜ TỐI NAY', T(4), y=0.2, size=42),
    tx('3.674', T(4, 1, 0.9), y=0.28, c='yellow', size=150),
    tx('CẢ BUỔI CHIỀU: 3.671 – 3.688', T(5, 1, 0.5), y=0.365, size=44, maxw=0.9),
    ph('cp/vtc24/g03_vang_mieng.jpg', T(6), cap='vàng miếng SJC', capc='yellow', y=0.485, w=0.36),
    tx('MUA VÀO', T(6, 1), x=0.27, y=0.6, size=36),
    tx('131,5', T(6, 1, 0.7), x=0.27, y=0.655, c='lime', size=88),
    tx('BÁN RA', T(6, 2), x=0.73, y=0.6, size=36),
    tx('135,5', T(6, 2, 0.5), x=0.73, y=0.655, c='yellow', size=88),
    box('CAO HƠN THẾ GIỚI 19 TRIỆU', T(6, 3), y=0.73, c='red', size=40),
]))
B.append(dict(**{'from': T(7)}, items=[
    chip('THỨ NHẤT · FED', T(7), y=0.13),
    ph(P + 'g02_de_nang.jpg', T(7), cap='vì sao vàng bị đè?', capc='red', y=0.31, w=0.58),
    tx('LÃI SUẤT FED', T(8, 1), y=0.48, size=44),
    tx('4 – 4,25%', T(8, 1, 1.3), y=0.55, c='red', size=110, maxw=0.9),
    tx('KHẢ NĂNG THÁNG 1 NÂNG TIẾP', T(9, 1), y=0.63, size=40, maxw=0.9),
    tx('HƠN 80%', T(9, 1, 1.4), y=0.695, c='yellow', size=88),
    tx('CME FedWatch', T(9, 1, 1.8), y=0.745, size=32, upper=False),
]))
B.append(dict(**{'from': T(10)}, trans='through', items=[
    chip('THỨ HAI · LỢI SUẤT', T(10), y=0.13),
    ph('cp/vtc39/g02_do_la.jpg', T(10), cap='vàng không đẻ ra lãi', capc='yellow', y=0.31, w=0.5),
    tx('TRÁI PHIẾU MỸ 10 NĂM', T(10, 1), y=0.48, size=44, maxw=0.9),
    tx('4,91%', T(10, 1, 1.3), y=0.56, c='red', size=140),
    tx('ÔM 100 ĐÔ VÀNG MỘT NĂM', T(11), y=0.65, size=42, maxw=0.9),
    tx('BỎ LỠ GẦN 5 ĐÔ LÃI', T(11, 1), y=0.71, c='yellow', size=60, maxw=0.9),
]))
B.append(dict(**{'from': T(12)}, items=[
    chip('THỨ BA · THÊM HAI NƠI', T(12), y=0.13),
    ph(P + 'g04_chau_au_dem.jpg', T(12), cap='tối nay châu Âu họp', capc='yellow', y=0.31, w=0.58),
    tx('TỐI NAY', T(12, 1), x=0.27, y=0.5, size=40),
    tx('2,75%', T(12, 1, 1.5), x=0.27, y=0.565, c='red', size=92, maxw=0.44),
    tx('CHÂU ÂU', T(12, 1, 0.3), x=0.27, y=0.63, c='yellow', size=44),
    tx('NGÀY MAI', T(12, 2), x=0.73, y=0.5, size=40),
    tx('1,5%', T(12, 2, 1.5), x=0.73, y=0.565, c='red', size=92),
    tx('NHẬT BẢN', T(12, 2, 0.4), x=0.73, y=0.63, c='yellow', size=44),
    tx('mức dự báo, chưa phải kết quả', T(12, 2, 1.9), y=0.7, size=36, upper=False),
]))
B.append(dict(**{'from': T(13)}, trans='through', items=[
    chip('PHẦN CHÌM CỦA TẢNG BĂNG', T(13), y=0.13, size=44),
    ph(P + 'g03_tang_bang.jpg', T(13), cap='nhìn xuống dưới mặt nước', capc='yellow', y=0.32, w=0.56),
    tx('THÁNG THỨ 7 LIÊN TIẾP', T(14, 1, 0.5), y=0.505, c='yellow', size=64, maxw=0.9),
    tx('CẢ KHỐI MUA RÒNG', T(14, 1, 1.3), y=0.565, size=46),
    ic('down', T(15), x=0.15, y=0.635, c='red', size=54),
    tx('NGA, KAZAKHSTAN BÁN RA', T(15), x=0.56, y=0.635, c='red', size=42, maxw=0.74),
    ic('up', T(15, 1), x=0.15, y=0.7, c='lime', size=54),
    tx('TÍNH CHUNG VẪN LÀ MUA', T(15, 1), x=0.56, y=0.7, c='lime', size=42, maxw=0.74),
    tx('Hội đồng Vàng Thế giới, số liệu tháng 10', T(14, 1, 1.6), y=0.755, size=32, upper=False),
]))
B.append(dict(**{'from': T(16)}, items=[
    chip('RIÊNG TRUNG QUỐC', T(16), y=0.13),
    ph('cp/vtc23/g05_kho_vang.jpg', T(16), cap='tháng 11 vẫn mua', capc='yellow', y=0.31, w=0.54),
    tx('GẦN 20 TẤN', T(16, 1, 0.7), y=0.5, c='yellow', size=100, maxw=0.9),
    tx('THÁNG THỨ 25 LIÊN TIẾP', T(16, 2), y=0.575, c='lime', size=52, maxw=0.9),
    tx('LÃI SUẤT: VÀI THÁNG', T(17), y=0.665, c='red', size=50, maxw=0.9),
    tx('DỰ TRỮ VÀNG: NHIỀU NĂM', T(17, 1), y=0.725, c='lime', size=50, maxw=0.9),
]))
B.append(dict(**{'from': T(18)}, trans='through', items=[
    chip('HAI KỊCH BẢN TỐI NAY', T(18), y=0.13),
    ic('up', T(19), y=0.21, c='lime', size=76),
    tx('CHÂU ÂU BÁO CÒN NÂNG NỮA', T(19, 1), y=0.285, c='lime', size=44, maxw=0.9),
    tx('ĐÔ LA HẠ NHIỆT', T(19, 2), y=0.335, size=40, maxw=0.9),
    tx('VƯỢT 3.688 → 3.726', T(19, 3, 0.4), y=0.405, c='lime', size=72, maxw=0.9),
    ic('down', T(20), y=0.51, c='red', size=76),
    tx('NÂNG XONG RỒI DỪNG', T(20, 1), y=0.585, c='red', size=44, maxw=0.9),
    tx('ĐÔ LA MẠNH LÊN', T(20, 2), y=0.635, size=40, maxw=0.9),
    tx('THỦNG 3.656 → 3.614', T(20, 3, 0.4), y=0.705, c='red', size=72, maxw=0.9),
]))
B.append(dict(**{'from': T(21)}, items=[
    chip('GÓC NHÌN CÁ NHÂN', T(21), y=0.13),
    ph(P + 'g05_hoa_don.jpg', T(21), cap='mình còn hóa đơn', capc='yellow', y=0.31, w=0.54),
    ic('x', T(21, 2), x=0.14, y=0.5, c='red', size=56),
    tx('ĐỪNG TẤT TAY MUA THEO', T(21, 2), x=0.55, y=0.5, c='red', size=42, maxw=0.74),
    ic('check', T(23), x=0.14, y=0.565, c='lime', size=56),
    tx('CHỈ DÙNG TIỀN NHÀN RỖI', T(23), x=0.55, y=0.565, c='lime', size=42, maxw=0.74),
    ic('check', T(23, 1), x=0.14, y=0.63, c='lime', size=56),
    tx('CHIA NHỎ VỐN, KHÔNG VAY', T(23, 1), x=0.55, y=0.63, c='lime', size=42, maxw=0.74),
    ic('check', T(23, 3), x=0.14, y=0.695, c='lime', size=56),
    tx('LUÔN GIỮ LẠI TIỀN MẶT', T(23, 3), x=0.55, y=0.695, c='lime', size=42, maxw=0.74),
]))
B.append(dict(**{'from': T(24)}, trans='through', zoom=1.0, items=[
    ph(P + 'g01_gom_vang.jpg', T(24), cap='anh chị em tin bên nào?', capc='yellow', y=0.27, w=0.56),
    tx('SỨC ÉP LÃI SUẤT', T(24, 0, 0.7), y=0.45, c='red', size=70, maxw=0.9),
    tx('HAY NGƯỜI ĐANG GOM VÀNG?', T(24, 1), y=0.535, c='yellow', size=54, maxw=0.9),
    tx('ĐỂ LẠI BÌNH LUẬN NHÉ', T(25), y=0.615, size=46),
    tx(DIS, T(26), y=0.7, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
