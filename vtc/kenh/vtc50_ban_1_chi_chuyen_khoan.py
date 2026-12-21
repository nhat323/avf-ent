"""vtc50 – "Mua bán 1 chỉ vàng cuối năm cũng phải chuyển khoản: 3 điều cần biết" (tác vụ tự động, khung trưa 21/12/2026, bài 2, kiểu CD nhóm 5) – @firefighter88888.
Số liệu: SJC 131,5/135,5 (VOV 9:04, Báo Nghệ An 10:51), nhẫn SJC 131,3/135,3 = 13,13/13,53 triệu/chỉ (24h, VietTimes); XAU 3.654 (Twelve Data nến 11:00),
VCB bán 26.260 -> quy đổi 115,7, chênh 19,8; khoảng mua–bán 4 triệu ≈ 126 USD; Nghị định 390/2026 hiệu lực 16/10/2026: mua, bán từ 5 triệu/ngày không dùng tiền mặt (VOV);
NHNN trả lời Bảo Tín Minh Châu: tính tổng trong ngày, chia nhỏ không đổi cách tính (CafeF 29/10/2026); phạt 10–20 triệu theo Nghị định 340/2025 (Znews).
Dùng: python3 vtc50_ban_1_chi_chuyen_khoan.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc50/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('TRƯA 21/12 · LƯU Ý', 0, y=0.13),
    ph(P + 'g01_ban_nhan_quay.jpg', 0, cap='1 chỉ nhẫn SJC', capc='yellow', y=0.31, w=0.6),
    tx('13,53 TRIỆU', T(0, 0, 1.2), y=0.48, c='yellow', size=110),
    tx('GẤP HƠN 2,7 LẦN', T(0, 1), y=0.57, c='red', size=60),
    box('NGƯỠNG 5 TRIỆU PHẢI CHUYỂN KHOẢN', T(0, 1, 1.0), y=0.65, c='red', size=34),
]))
B.append(dict(**{'from': T(1)}, trans='through', items=[
    chip('CUỐI NĂM · LO TẾT', T(1), y=0.13),
    ph(P + 'g04_tet_vang.jpg', T(1), cap='mua bán vàng lo Tết', capc='yellow', y=0.33, w=0.6),
    tx('NÓI KỸ CHUYỆN NÀY', T(1, 1), y=0.55, c='yellow', size=64, maxw=0.9),
]))
B.append(dict(**{'from': T(2)}, items=[
    chip('GIÁ SÁNG NAY', T(2), y=0.13),
    ph('cp/vtc24/g03_vang_mieng.jpg', T(2), cap='vàng miếng SJC', capc='lime', y=0.29, w=0.4),
    tx('MUA VÀO', T(2), x=0.27, y=0.44, size=34),
    tx('131,5', T(2, 0, 1.6), x=0.27, y=0.5, c='lime', size=84),
    tx('BÁN RA', T(2, 1), x=0.73, y=0.44, size=34),
    tx('135,5', T(2, 1, 0.5), x=0.73, y=0.5, c='yellow', size=84),
    tx('NHẪN SJC', T(3), y=0.58, size=38),
    tx('131,3 – 135,3', T(3, 0, 0.8), y=0.645, c='yellow', size=70),
    tx('triệu đồng/lượng · đứng yên so với cuối tuần', T(3, 1), y=0.71, size=28, upper=False),
]))
B.append(dict(**{'from': T(4)}, trans='through', items=[
    chip('SO VỚI THẾ GIỚI', T(4), y=0.13),
    ph('cp/vtc30/g02_quay_vang.jpg', T(4), cap='thế giới ~3.654 đô', capc='lime', y=0.3, w=0.56),
    tx('QUY ĐỔI ~115,7 TRIỆU', T(4, 1), y=0.48, size=48, maxw=0.9),
    tx('CAO HƠN', T(4, 2), y=0.555, size=40),
    tx('19,8 TRIỆU', T(4, 2, 1.0), y=0.635, c='red', size=100),
]))
B.append(dict(**{'from': T(5)}, items=[
    chip('ĐIỀU 1 · NGHỊ ĐỊNH 390', T(5), y=0.13),
    ph('cp/vtc44/g02_bua_luat.jpg', T(5), cap='hiệu lực từ 16/10/2026', capc='yellow', y=0.3, w=0.56),
    tx('MUA HOẶC BÁN', T(5, 3), y=0.47, size=50),
    tx('TỪ 5 TRIỆU/NGÀY', T(5, 3, 1.0), y=0.545, c='yellow', size=74, maxw=0.9),
    box('KHÔNG DÙNG TIỀN MẶT', T(5, 3, 2.0), y=0.63, c='red', size=48),
]))
B.append(dict(**{'from': T(6)}, trans='through', items=[
    chip('ĐIỀU 2 · TÍNH GỘP', T(6), y=0.13),
    ph('cp/vtc31/g02_ngan_hang.jpg', T(6, 1), capc='lime', y=0.3, w=0.56),
    tx('TỔNG GIÁ TRỊ TRONG NGÀY', T(6, 2), y=0.47, c='yellow', size=48, maxw=0.9),
    tx('CHIA NHỎ CŨNG VẬY', T(6, 3), y=0.54, c='red', size=56, maxw=0.9),
    ph(P + 'g02_bong_tai_day_chuyen.jpg', T(7), cap='bông tai + dây chuyền', capc='yellow', y=0.3, w=0.56),
    tx('CỘNG LẠI TỪ 5 TRIỆU', T(7, 2), y=0.62, c='yellow', size=50, maxw=0.9),
    box('PHẢI CHUYỂN KHOẢN', T(7, 2, 1.0), y=0.69, c='red', size=46),
]))
B.append(dict(**{'from': T(8)}, items=[
    chip('ĐIỀU 3 · CHÍNH CHỦ', T(8), y=0.13),
    ph(P + 'g03_chinh_chu.jpg', T(8), cap='tài khoản chính chủ', capc='lime', y=0.3, w=0.56),
    ic('check', T(8, 1), x=0.14, y=0.47, c='lime', size=56),
    tx('TÀI KHOẢN CHÍNH CHỦ', T(8, 1), x=0.55, y=0.47, c='lime', size=42, maxw=0.74),
    ic('check', T(8, 2), x=0.14, y=0.54, c='lime', size=56),
    tx('KHỚP GIẤY TỜ TÙY THÂN', T(8, 2), x=0.55, y=0.54, c='lime', size=42, maxw=0.74),
    ic('x', T(9), x=0.14, y=0.61, c='red', size=56),
    tx('LÀM SAI · PHẠT', T(9), x=0.55, y=0.61, c='red', size=42, maxw=0.74),
    tx('10–20 TRIỆU', T(9, 1, 0.8), y=0.69, c='red', size=90),
    tx('Nghị định 340/2025 · mức cho cá nhân', T(9, 2), y=0.76, size=28, upper=False),
]))
B.append(dict(**{'from': T(10)}, trans='through', items=[
    chip('ĐỂ DỄ HÌNH DUNG', T(10), y=0.13),
    ph('cp/vtc30/g05_nhan_vang.jpg', T(10), cap='theo giá hôm nay', capc='yellow', y=0.33, w=0.6),
    tx('PHẠT CAO NHẤT', T(10), y=0.53, size=48),
    box('≈ GẦN 1,5 CHỈ NHẪN', T(10, 0, 1.6), y=0.61, c='red', size=52),
]))
B.append(dict(**{'from': T(11)}, items=[
    chip('CON SỐ HAY BỊ QUÊN', T(11), y=0.13),
    ph(P + 'g05_quet_ma.jpg', T(11), cap='mua xong bán ngay', capc='red', y=0.3, w=0.56),
    tx('KHOẢNG MUA – BÁN', T(11, 1), y=0.47, size=46),
    tx('4 TRIỆU/LƯỢNG', T(11, 1, 1.0), y=0.545, c='red', size=80, maxw=0.9),
    tx('= 400 NGHÌN/CHỈ', T(12, 3), y=0.625, c='yellow', size=56),
    box('THẾ GIỚI PHẢI +126 ĐÔ MỚI BÙ', T(13, 1), y=0.7, c='lime', size=38),
]))
B.append(dict(**{'from': T(14)}, trans='through', items=[
    chip('HAI KỊCH BẢN', T(14), y=0.13),
    ic('up', T(14), y=0.21, c='lime', size=76),
    tx('SAU PCE, THẾ GIỚI BẬT LÊN', T(14, 1), y=0.29, c='lime', size=46, maxw=0.9),
    tx('→ TRONG NƯỚC NHÍCH THEO, CHẬM HƠN', T(14, 3), y=0.36, c='lime', size=38, maxw=0.9),
    ic('down', T(15), y=0.47, c='red', size=76),
    tx('THẾ GIỚI GIẢM, SJC ĐỨNG YÊN', T(15, 1), y=0.55, c='red', size=44, maxw=0.9),
    tx('→ CHÊNH LỆCH PHÌNH TO', T(15, 2), y=0.62, c='red', size=52, maxw=0.9),
    tx('người mua giá cao chịu rủi ro lớn hơn', T(15, 3), y=0.69, size=30, upper=False),
]))
B.append(dict(**{'from': T(16)}, items=[
    chip('GÓC NHÌN CÁ NHÂN', T(16), y=0.13),
    ph('cp/vtc42/g04_thoi_gian.jpg', T(16), cap='tích sản tối ưu', capc='lime', y=0.3, w=0.54),
    ic('check', T(16, 1), x=0.14, y=0.47, c='lime', size=56),
    tx('MUA NƠI ĐƯỢC CẤP PHÉP', T(16, 1), x=0.55, y=0.47, c='lime', size=40, maxw=0.74),
    ic('check', T(16, 2), x=0.14, y=0.535, c='lime', size=56),
    tx('GIỮ HÓA ĐƠN', T(16, 2), x=0.55, y=0.535, c='lime', size=40, maxw=0.74),
    ic('check', T(17), x=0.14, y=0.6, c='lime', size=56),
    tx('CHIA NHỎ TIỀN NHÀN RỖI', T(17), x=0.55, y=0.6, c='lime', size=40, maxw=0.74),
    ic('x', T(17, 1), x=0.14, y=0.665, c='red', size=56),
    tx('KHÔNG VAY, KHÔNG TẤT TAY', T(17, 1), x=0.55, y=0.665, c='red', size=40, maxw=0.74),
    ic('x', T(17, 3), x=0.14, y=0.73, c='red', size=56),
    tx('KHÔNG BÁN THÁO HOẢNG LOẠN', T(17, 3), x=0.55, y=0.73, c='red', size=40, maxw=0.74),
]))
B.append(dict(**{'from': T(18)}, trans='through', zoom=1.0, items=[
    ph(P + 'g04_tet_vang.jpg', T(18), cap='cô chú anh chị chọn gì?', capc='yellow', y=0.27, w=0.56),
    tx('MUA THÊM ĐỂ DÀNH TẾT', T(18), y=0.45, c='yellow', size=56, maxw=0.9),
    tx('HAY CHỜ QUA TIN PCE?', T(18, 1), y=0.53, c='lime', size=56, maxw=0.9),
    tx('LƯU VÀ GỬI NGƯỜI THÂN NHÉ', T(19), y=0.61, size=44, maxw=0.9),
    tx(DIS, T(19, 0, 1.0), y=0.7, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
