"""vtc34 – "Cùng nhẫn trơn, hai nơi bán lệch 3,8 triệu/lượng" (tác vụ tự động, khung trưa 15/12/2026, bài 2) – @firefighter88888.
Số liệu: CafeF 10:00 15/12 – nhẫn SJC 130,8/134,8, nhẫn PNJ 126/131, miếng SJC 131/135; sáng 14/12 nhẫn SJC 131,8/135,8, PNJ 129/134;
Twelve Data XAU 11:00 3.697; VCB bán 26.180. Dùng: python3 vtc34_nhan_lech_3ty8.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc34/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('CÙNG LÀ NHẪN TRƠN 9999', 0, y=0.13),
    ph(P + 'g01_hai_nhan.jpg', 0, cap='cùng một buổi sáng', capc='yellow', y=0.32, w=0.54),
    tx('LỆCH 3,8 TRIỆU', T(0, 2), y=0.53, c='red', size=96),
    tx('mỗi lượng · giữa hai thương hiệu', T(0, 2, 1.2), y=0.6, size=38, upper=False),
]))
B.append(dict(**{'from': T(1)}, trans='through', items=[
    chip('GIÁ BÁN RA · 10:00 · 15/12', T(1), y=0.13),
    ph(P + 'g03_hai_tiem.jpg', T(1), cap='bảng giá theo CafeF', capc='yellow', y=0.31, w=0.56),
    tx('NHẪN SJC', T(1, 2), x=0.27, y=0.49, size=38),
    tx('134,8', T(1, 2, 0.9), x=0.27, y=0.56, c='yellow', size=100),
    tx('NHẪN PNJ', T(1, 3), x=0.73, y=0.49, size=38),
    tx('131', T(1, 3, 0.9), x=0.73, y=0.56, c='lime', size=100),
    tx('triệu đồng/lượng', T(1, 3, 1.3), y=0.63, size=34, upper=False),
    box('RẺ HƠN CÓ CHẮC LỢI HƠN?', T(2), y=0.71, c='yellow', size=40),
]))
B.append(dict(**{'from': T(4)}, items=[
    chip('THỨ NHẤT · GIÁ MUA LẠI', T(4), y=0.13),
    ph(P + 'g02_ban_lai.jpg', T(4, 1), cap='khi mang nhẫn đi bán', capc='yellow', y=0.3, w=0.52),
    tx('SJC MUA VÀO', T(5), x=0.27, y=0.46, size=34),
    tx('130,8', T(5, 0, 0.9), x=0.27, y=0.525, c='lime', size=88),
    tx('PNJ MUA VÀO', T(5, 1), x=0.73, y=0.46, size=34),
    tx('126', T(5, 1, 0.9), x=0.73, y=0.525, c='yellow', size=88),
    tx('CÁCH 4 TRIỆU', T(6, 0, 1.0), x=0.27, y=0.61, c='red', size=48),
    tx('CÁCH 5 TRIỆU', T(6, 1, 0.5), x=0.73, y=0.61, c='red', size=48),
    box('RẺ LÚC MUA · LỖ LÚC BÁN', T(7, 1), y=0.71, c='red', size=34),
]))
B.append(dict(**{'from': T(8)}, trans='through', items=[
    chip('THỨ HAI · TỐC ĐỘ GIẢM', T(8), y=0.13),
    tx('SO VỚI SÁNG HÔM QUA', T(9), y=0.21, size=42),
    tx('NHẪN PNJ', T(9, 1), y=0.29, size=38),
    tx('-3 TRIỆU', T(9, 1, 0.6), y=0.37, c='red', size=116),
    tx('NHẪN SJC', T(9, 2), y=0.47, size=38),
    tx('-1 TRIỆU', T(9, 2, 0.6), y=0.55, c='yellow', size=116),
    box('MỖI NƠI MỘT NHỊP CHỈNH GIÁ', T(10, 1), y=0.67, c='yellow', size=38),
]))
B.append(dict(**{'from': T(11)}, trans='through', items=[
    chip('THỨ BA · GIÁ THẾ GIỚI', T(11), y=0.13),
    tx('THẾ GIỚI', T(12), y=0.2, size=38),
    tx('+47 USD', T(12, 0, 1.0), y=0.27, c='lime', size=104),
    tx('từ đáy đêm qua lên 3.701', T(12, 1), y=0.34, size=38, upper=False),
    tx('VÀNG MIẾNG SJC', T(13), y=0.44, size=38),
    tx('-500 NGHÌN', T(13, 0, 1.0), y=0.51, c='red', size=96),
    tx('131 mua vào · 135 bán ra', T(13, 1), y=0.58, size=38, upper=False),
    box('ĐANG BÙ CÚ RƠI TỐI QUA?', T(14), y=0.68, c='yellow', size=40),
]))
B.append(dict(**{'from': T(15)}, items=[
    chip('QUY ĐỔI · HƠN 11 GIỜ TRƯA', T(15), y=0.13),
    tx('≈ 116,7 TRIỆU', T(15, 1), y=0.23, c='lime', size=92),
    tx('giá thế giới · tỷ giá bán VCB 26.180', T(15, 2), y=0.3, size=34, upper=False, maxw=0.85),
    tx('CAO HƠN 18,3 TRIỆU', T(16, 0, 0.8), y=0.39, c='red', size=70),
    ph('cp/vtc24/g03_vang_mieng.jpg', T(16), cap='miếng SJC bán ra 135', capc='yellow', y=0.57, w=0.52),
]))
B.append(dict(**{'from': T(17)}, trans='through', items=[
    chip('PHÉP TÍNH VỚI 1 CHỈ', T(17), y=0.12),
    ph(P + 'g04_mot_chi.jpg', T(17), cap='mua rồi bán lại ngay', capc='yellow', y=0.27, w=0.46),
    tx('NHẪN SJC', T(18), x=0.27, y=0.42, size=38),
    tx('trả 13,48', T(18, 1), x=0.27, y=0.475, size=46, upper=False),
    tx('nhận 13,08', T(18, 2), x=0.27, y=0.525, size=46, upper=False),
    tx('-400K', T(18, 3), x=0.27, y=0.59, c='red', size=82),
    tx('NHẪN PNJ', T(19), x=0.73, y=0.42, size=38),
    tx('trả 13,1', T(19, 1), x=0.73, y=0.475, size=46, upper=False),
    tx('nhận 12,6', T(19, 2), x=0.73, y=0.525, size=46, upper=False),
    tx('-500K', T(19, 3), x=0.73, y=0.59, c='red', size=82),
    box('RẺ HƠN 380K · MẤT THÊM 100K', T(20), y=0.7, c='yellow', size=38),
]))
B.append(dict(**{'from': T(21)}, items=[
    chip('QUAN ĐIỂM CÁ NHÂN', T(21), y=0.13),
    ic('check', T(21, 1), y=0.22, c='lime', size=80),
    tx('ĐỊNH GIỮ LÂU', T(21, 1, 0.3), y=0.3, c='lime', size=62),
    tx('so cả cột mua vào lẫn bán ra', T(21, 2), y=0.36, size=40, upper=False),
    ic('down', T(22), y=0.47, c='red', size=80),
    tx('CÓ THỂ CẦN TIỀN SỚM', T(22, 1), y=0.55, c='red', size=58),
    tx('để ý khoảng mua – bán nhất', T(22, 2), y=0.61, size=40, upper=False),
]))
B.append(dict(**{'from': T(23)}, trans='through', items=[
    chip('NGƯỜI GIỮ · NGƯỜI CHỜ', T(23), y=0.13),
    tx('HỎI TRƯỚC ĐIỀU KIỆN THU LẠI', T(23, 0, 0.6), y=0.22, c='yellow', size=50, maxw=0.88),
    tx('mỗi nơi có quy định riêng', T(23, 1), y=0.28, size=38, upper=False),
    ph('cp/vtc32/g05_nguoi_cho.jpg', T(24), cap='người đang chờ', capc='lime', y=0.46, w=0.54),
    tx('20:30 · PPI MỸ', T(24, 1), y=0.63, c='lime', size=72),
    tx('bảng giá sáng mai có thể khác', T(24, 3), y=0.7, size=38, upper=False),
]))
B.append(dict(**{'from': T(25)}, zoom=1.0, items=[
    ph(P + 'g05_can_nhac.jpg', T(25), cap='nhìn cột nào trước?', capc='yellow', y=0.27, w=0.5),
    tx('GIÁ BÁN RA HAY GIÁ THU LẠI?', T(25, 0, 0.7), y=0.47, c='yellow', size=54, maxw=0.85),
    tx('VIẾT VÀO BÌNH LUẬN', T(26), y=0.55, c='lime', size=46),
    tx('GIÁ THU LẠI MỚI LÀ THỨ BẠN CẦM VỀ', T(27, 1), y=0.63, c='white', size=44, maxw=0.85),
    tx(DIS, T(27, 1, 1.0), y=0.72, size=32, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
