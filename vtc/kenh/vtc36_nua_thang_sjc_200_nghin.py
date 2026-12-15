"""vtc36 – "Nửa tháng SJC tăng 200 nghìn, người mua vẫn lỗ 3,8 triệu" (tác vụ tự động, khung tối 15/12/2026, bài 2) – @firefighter88888.
Số liệu: SJC 1/12 17:30 130,8/135,3 và XAU 3.629,94 (Báo Đà Nẵng); SJC 15/12 15:45 131,5/135,5 (Báo Nghệ An); sáng 15/12 131/135 (CafeF);
Twelve Data XAU 18:00 15/12 3.700; VCB bán 26.050 (1/12), 26.240 (15/12). Dùng: python3 vtc36_nua_thang_sjc_200_nghin.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc36/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('VÀNG SJC · NỬA THÁNG 12', 0, y=0.13),
    ph(P + 'g01_nua_thang.jpg', 0, cap='từ 1/12 đến chiều 15/12', capc='yellow', y=0.32, w=0.54),
    tx('GIÁ BÁN +200 NGHÌN', T(0, 1), y=0.51, c='lime', size=68),
    tx('NGƯỜI MUA LỖ', T(1, 0), y=0.59, size=44),
    tx('-3,8 TRIỆU', T(1, 2), y=0.665, c='red', size=116),
]))
B.append(dict(**{'from': T(2)}, trans='through', items=[
    chip('GIÁ TĂNG · VẪN LỖ', T(2), y=0.13),
    ph(P + 'g02_hai_cot.jpg', T(2), cap='bảng giá luôn có hai cột', capc='yellow', y=0.33, w=0.56),
    tx('ĐIỀU GÌ ĐANG XẢY RA?', T(2, 1), y=0.53, c='yellow', size=58),
    box('THỨ NHẤT · NHÌN CẢ HAI CỘT', T(3), y=0.64, c='lime', size=40),
]))
B.append(dict(**{'from': T(4)}, items=[
    chip('THỨ NHẤT · HAI CỘT GIÁ', T(4), y=0.13),
    tx('MUA VÀO', T(4, 1), x=0.27, y=0.2, size=38),
    tx('BÁN RA', T(4, 2), x=0.73, y=0.2, size=38),
    tx('CHIỀU 1/12', T(4), y=0.25, c='yellow', size=38),
    tx('130,8', T(4, 1, 0.7), x=0.27, y=0.315, size=92),
    tx('135,3', T(4, 2, 0.5), x=0.73, y=0.315, size=92),
    tx('CHIỀU 15/12', T(5), y=0.4, c='yellow', size=38),
    tx('131,5', T(5, 1, 0.5), x=0.27, y=0.465, c='lime', size=92),
    tx('135,5', T(5, 2, 0.5), x=0.73, y=0.465, c='lime', size=92),
    tx('+700K', T(6, 1, 0.5), x=0.27, y=0.555, c='lime', size=66),
    tx('+200K', T(6, 0, 0.5), x=0.73, y=0.555, c='lime', size=66),
    box('CHÊNH MUA – BÁN 4,5 → 4', T(7), y=0.65, c='yellow', size=40),
    tx('chịu ngay khi bước ra khỏi cửa tiệm', T(8, 1), y=0.72, size=36, upper=False),
]))
B.append(dict(**{'from': T(9)}, trans='through', items=[
    chip('THỨ HAI · GIÁ THẾ GIỚI', T(9), y=0.13),
    ph(P + 'g03_duong_dua.jpg', T(9, 1), cap='thế giới chạy nhanh hơn', capc='yellow', y=0.3, w=0.54),
    tx('3.630 → 3.700', T(10, 1), y=0.46, c='yellow', size=80),
    tx('USD/ounce · trưa 1/12 và tối 15/12', T(10, 2), y=0.52, size=34, upper=False),
    tx('+70 USD', T(10, 3), y=0.6, c='lime', size=100),
    box('QUY ĐỔI ≈ +3 TRIỆU MỖI LƯỢNG', T(11, 1), y=0.7, c='lime', size=38),
]))
B.append(dict(**{'from': T(12)}, items=[
    chip('CHÊNH LỆCH VỚI THẾ GIỚI', T(12), y=0.13),
    tx('THẾ GIỚI', T(12), x=0.27, y=0.22, size=38),
    tx('+3 TR', T(12, 0, 0.5), x=0.27, y=0.285, c='lime', size=84),
    tx('SJC BÁN RA', T(12, 1), x=0.73, y=0.22, size=38),
    tx('+200K', T(12, 1, 0.6), x=0.73, y=0.285, c='yellow', size=84),
    tx('trong nước vốn đã đứng rất cao', T(12, 2), y=0.37, size=38, upper=False),
    tx('21,3 → 18,4', T(13, 1, 1.0), y=0.49, c='yellow', size=116),
    tx('triệu đồng mỗi lượng', T(13, 1, 2.0), y=0.57, size=38, upper=False),
    box('ĐÃ HẸP LẠI · VẪN CÒN RỘNG', T(13, 1, 3.2), y=0.67, c='red', size=40),
]))
B.append(dict(**{'from': T(14)}, trans='through', items=[
    chip('THỨ BA · MỘT VÒNG TRÒN', T(14), y=0.13),
    ph(P + 'g04_vong_tron.jpg', T(14, 1), cap='về lại mức hôm qua', capc='yellow', y=0.31, w=0.54),
    tx('SÁNG', T(15), x=0.27, y=0.49, size=38),
    tx('-500K', T(15, 0, 0.7), x=0.27, y=0.555, c='red', size=92),
    tx('CHIỀU', T(15, 1), x=0.73, y=0.49, size=38),
    tx('+500K', T(15, 1, 0.8), x=0.73, y=0.555, c='lime', size=92),
    box('LỆCH VÀI TIẾNG · THIỆT 500K', T(16, 2), y=0.68, c='red', size=34),
]))
B.append(dict(**{'from': T(17)}, items=[
    chip('PHÉP TÍNH VỚI 1 LƯỢNG', T(17), y=0.13),
    tx('mua đầu tháng 135,3 triệu', T(18), y=0.22, size=46, upper=False),
    tx('bán chiều nay 131,5 triệu', T(18, 1), y=0.28, size=46, upper=False),
    tx('-3,8 TRIỆU', T(18, 2), y=0.375, c='red', size=120),
    tx('ĐỂ HÒA VỐN, CỘT MUA VÀO CẦN', T(19), y=0.49, size=38, maxw=0.88),
    tx('+2,9%', T(19, 1, 1.0), y=0.56, c='yellow', size=100),
    tx('nửa tháng qua mới tăng', T(20), y=0.645, size=38, upper=False),
    tx('+0,5%', T(20, 1, 0.8), y=0.705, c='lime', size=76),
]))
B.append(dict(**{'from': T(21)}, trans='through', items=[
    chip('QUAN ĐIỂM CÁ NHÂN', T(21), y=0.13),
    ph(P + 'g05_gia_von.jpg', T(21), cap='người đang giữ vàng', capc='lime', y=0.32, w=0.54),
    ic('check', T(21, 2), x=0.14, y=0.53, c='lime', size=60),
    tx('SO VỚI CỘT MUA VÀO', T(21, 2), x=0.55, y=0.53, c='lime', size=52, maxw=0.72),
    tx('đừng so với cột bán ra', T(21, 3), y=0.6, c='red', size=44, upper=False),
]))
B.append(dict(**{'from': T(22)}, items=[
    chip('NGƯỜI MUA · NGƯỜI CHỜ', T(22), y=0.13),
    tx('ĐỊNH MUA', T(22), y=0.21, c='lime', size=56),
    tx('giữ đủ lâu để vượt 4 triệu?', T(22, 1), y=0.27, size=42, upper=False),
    tx('CÓ THỂ CẦN TIỀN SỚM', T(23, 1), y=0.36, c='red', size=52),
    tx('khoảng chênh là chi phí rất thật', T(23, 2), y=0.42, size=42, upper=False),
    tx('ĐANG CHỜ', T(24), y=0.51, c='yellow', size=56),
    tx('20:30 · PPI MỸ', T(24, 1), y=0.59, c='yellow', size=80),
    tx('bảng giá sáng mai có thể đổi khác', T(24, 2), y=0.66, size=40, upper=False),
]))
B.append(dict(**{'from': T(25)}, zoom=1.0, items=[
    ph('cp/vtc24/g03_vang_mieng.jpg', T(25), cap='lần mua gần nhất', capc='yellow', y=0.27, w=0.5),
    tx('GIÁ BAO NHIÊU? LÃI HAY LỖ?', T(25, 0, 0.8), y=0.46, c='yellow', size=54, maxw=0.88),
    tx('VIẾT VÀO BÌNH LUẬN', T(26), y=0.54, c='lime', size=46),
    tx('BẢNG GIÁ TĂNG CHƯA PHẢI LÀ LÃI', T(27), y=0.62, c='white', size=42, maxw=0.85),
    tx(DIS, T(27, 1), y=0.72, size=32, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
