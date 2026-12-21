"""vtc52 – "Vàng rơi từ 30% trở lên: từ 1971 đến nay chỉ ba lần" (KỊCH BẢN NHÂN VIÊN – file "Financial_News" bài 2, chủ gửi 21/12/2026, giữ nguyên văn; sửa "tăng 100." → "tăng 100%") – @firefighter88888, tối 21/12.
Dùng: python3 vtc52_vang_roi_30_ba_lan.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc52/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('LỊCH SỬ VÀNG', 0, y=0.13),
    ph(P + 'g01_mat_ngu.jpg', 0, cap='mất ngủ vì vàng', capc='red', y=0.31, w=0.6),
    tx('RƠI TỪ 30% TRỞ LÊN', 0.4, y=0.49, c='red', size=62, maxw=0.9),
    tx('TỪ 1971: CHỈ 3 LẦN', 0.9, y=0.57, c='yellow', size=62, maxw=0.9),
    tx('-5%: KHÔNG ĐỂ Ý', T(0, 1), x=0.5, y=0.67, size=42),
    box('-30%: MẤT NGỦ', T(0, 3), y=0.75, c='red', size=46),
]))
B.append(dict(**{'from': T(2)}, trans='through', items=[
    chip('WGC ĐẾM LẠI · 1971 → 11/2026', T(2), y=0.13),
    ph(P + 'g05_lich_su.jpg', T(2), cap='55 năm thị trường vàng', capc='yellow', y=0.29, w=0.54),
    tx('GIẢM ≥ 5%', T(3, 1), x=0.32, y=0.46, size=44),
    tx('30 ĐỢT', T(3, 1, 0.8), x=0.74, y=0.46, c='white', size=54),
    tx('GIẢM ≥ 10%', T(3, 2), x=0.32, y=0.53, size=44),
    tx('11 ĐỢT', T(3, 2, 0.6), x=0.74, y=0.53, c='yellow', size=54),
    tx('GIẢM ≥ 20%', T(3, 3), x=0.32, y=0.6, size=44),
    tx('8 ĐỢT', T(3, 3, 0.6), x=0.74, y=0.6, c='yellow', size=54),
    tx('GIẢM ≥ 30%', T(3, 4), x=0.32, y=0.67, c='red', size=44),
    tx('3 ĐỢT', T(3, 4, 0.8), x=0.74, y=0.67, c='red', size=60),
    box('TRUNG BÌNH RƠI 54%', T(4), y=0.77, c='red', size=46),
]))
B.append(dict(**{'from': T(5)}, items=[
    chip('1 LƯỢNG SJC = 135,5 TRIỆU', T(5), y=0.13),
    ph('cp/vtc24/g03_vang_mieng.jpg', T(5), cap='giá bán ra sáng nay', capc='lime', y=0.29, w=0.44),
    tx('giả sử trong nước theo cùng tỷ lệ', T(6), y=0.44, size=32, upper=False),
    tx('-5%', T(7), x=0.3, y=0.51, c='yellow', size=56),
    tx('≈ 6,8 TRIỆU', T(7), x=0.68, y=0.51, size=50),
    tx('-10%', T(7, 1), x=0.3, y=0.58, c='yellow', size=56),
    tx('≈ 13,5 TRIỆU', T(7, 1), x=0.68, y=0.58, size=50),
    tx('-30%', T(7, 2), x=0.3, y=0.65, c='red', size=56),
    tx('≈ 40 TRIỆU', T(7, 2), x=0.68, y=0.65, size=50),
    tx('-54%', T(8), x=0.3, y=0.72, c='red', size=60),
    tx('> 73 TRIỆU', T(8), x=0.68, y=0.72, c='red', size=54),
    box('HƠN NỬA SỐ TIỀN BỎ RA', T(8, 1), y=0.81, c='red', size=40),
]))
B.append(dict(**{'from': T(9)}, trans='through', items=[
    chip('PHÉP TÍNH ÍT AI ĐỂ Ý', T(9), y=0.13),
    ph(P + 'g02_vuc_sau.jpg', T(9), capc='red', y=0.3, w=0.5),
    tx('100 → 50 TRIỆU', T(9, 0, 2.2), y=0.47, c='red', size=70),
    tx('= GIẢM 50%', T(9, 1), y=0.54, c='red', size=56),
    ph(P + 'g03_leo_doc.jpg', T(10), cap='leo lại gấp đôi', capc='yellow', y=0.3, w=0.5),
    tx('50 → 100 TRIỆU', T(10), y=0.63, c='lime', size=70),
    tx('= TĂNG 100%', T(10, 2), y=0.7, c='lime', size=60),
    box('RƠI SÂU RẤT KHÓ HỒI PHỤC', T(11), y=0.79, c='yellow', size=42),
]))
B.append(dict(**{'from': T(12)}, items=[
    chip('VỪA MUA ĐÃ "ÂM"', T(12), y=0.13),
    ph('cp/vtc30/g02_quay_vang.jpg', T(12), cap='khoảng mua – bán', capc='red', y=0.3, w=0.54),
    tx('SJC', T(13), x=0.3, y=0.47, size=46),
    tx('4 TRIỆU', T(13, 0, 1.5), x=0.7, y=0.47, c='red', size=56),
    tx('NHẪN PNJ', T(14), x=0.3, y=0.54, size=46),
    tx('~4,5 TRIỆU', T(14, 0, 1.2), x=0.7, y=0.54, c='red', size=56),
    tx('MIẾNG BTMC', T(14, 1), x=0.3, y=0.61, size=46),
    tx('~4 TRIỆU', T(14, 1, 1.0), x=0.7, y=0.61, c='red', size=56),
    tx('4 / 135,5 ≈ 3%', T(15), y=0.7, c='yellow', size=60),
    box('BÁN NGAY = ÂM ~3%', T(16, 2), y=0.79, c='red', size=46),
]))
B.append(dict(**{'from': T(17)}, trans='through', items=[
    chip('QUAY LẠI NĂM NAY', T(17), y=0.13),
    ph('cp/vtc40/g01_dinh_nui.jpg', T(17), cap='từ đỉnh tháng 1', capc='red', y=0.3, w=0.56),
    tx('ĐÃ GIẢM', T(18, 1), y=0.47, size=50),
    tx('34–35%', T(18, 1, 1.4), y=0.56, c='red', size=130),
    box('ĐÃ VÀO NHÓM HIẾM', T(19), y=0.67, c='red', size=48),
]))
B.append(dict(**{'from': T(20)}, items=[
    chip('NHƯNG WGC CHỈ RA', T(20), y=0.13),
    ph(P + 'g05_lich_su.jpg', T(21), cap='thập niên 1970 – 1980', capc='yellow', y=0.29, w=0.54),
    ic('check', T(21), x=0.14, y=0.47, c='lime', size=54),
    tx('ĐỢT SÂU NHẤT: THỊ TRƯỜNG RẤT KHÁC', T(21, 1), x=0.56, y=0.47, c='white', size=34, maxw=0.78),
    ic('check', T(22), x=0.14, y=0.55, c='lime', size=54),
    tx('TỪ GIỮA 1990S: CHƯA GIẢM 2 NĂM LIỀN', T(22, 1), x=0.56, y=0.55, c='white', size=34, maxw=0.78),
    ic('check', T(23), x=0.14, y=0.63, c='lime', size=54),
    tx('NHTW MUA RÒNG 17 NĂM', T(23), x=0.56, y=0.63, c='white', size=36, maxw=0.78),
    box('KHÓ GIẢM THÊM QUÁ 15%', T(24), y=0.73, c='lime', size=44),
    tx('nếu không có cú sốc riêng của thị trường vàng', T(24, 0, 2.5), y=0.8, size=30, upper=False),
]))
B.append(dict(**{'from': T(25)}, trans='through', items=[
    chip('NHỚ HAI ĐIỀU', T(25), y=0.13),
    tx('1', T(26), x=0.14, y=0.3, c='yellow', size=90),
    tx('WGC LÀ TỔ CHỨC CỦA NGÀNH VÀNG', T(26, 1), x=0.57, y=0.29, size=38, maxw=0.76),
    tx('góc nhìn có thể thiên về vàng', T(26, 2), x=0.57, y=0.35, size=32, upper=False, maxw=0.76),
    tx('2', T(27), x=0.14, y=0.47, c='yellow', size=90),
    tx('LỊCH SỬ KHÔNG LOẠI TRỪ', T(27, 1), x=0.57, y=0.46, size=38, maxw=0.76),
    tx('đợt giảm sâu hơn, dài hơn', T(27, 1, 2.0), x=0.57, y=0.52, size=32, upper=False, maxw=0.76),
]))
B.append(dict(**{'from': T(28)}, trans='through', zoom=1.0, items=[
    ph(P + 'g04_ban_do_cu.jpg', T(28), cap='bản đồ, không phải lời hứa', capc='yellow', y=0.27, w=0.56),
    tx('NẾU GIẢM 30%', T(30, 1), y=0.45, c='red', size=60),
    tx('MÌNH CÒN BÌNH TĨNH?', T(30, 2), y=0.53, c='yellow', size=52, maxw=0.9),
    tx('TIỀN NÀY CÓ CẦN GẤP?', T(30, 3), y=0.61, c='lime', size=52, maxw=0.9),
    tx(DIS, T(31), y=0.71, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
