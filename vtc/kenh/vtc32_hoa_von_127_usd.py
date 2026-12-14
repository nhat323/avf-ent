"""vtc32 – "Mua SJC tối nay: thế giới phải tăng 127 USD mới hòa vốn" (tác vụ tự động, khung tối 14/12/2026, bài 2) – @firefighter88888.
Số liệu: SJC 16:00 14/12 131,5/135,5 (VietnamPlus), nhẫn SJC 131,3/135,3 (Techz 16:30), Twelve Data XAU 18:00 3.688, VCB bán 26.180 (VietnamPlus).
Dùng: python3 vtc32_hoa_von_127_usd.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc32/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('HÒA VỐN · SJC TỐI NAY', 0, y=0.13),
    ph(P + 'g01_hoa_von.jpg', 0, cap='muốn hòa vốn ngay tại cửa hàng', capc='yellow', y=0.31, w=0.56),
    tx('+127 USD', T(0, 2), y=0.5, c='lime', size=120),
    tx('thế giới phải tăng thêm mỗi ounce', T(0, 2, 1.0), y=0.58, size=36, upper=False),
    tx('3.749 → 3.676', T(1, 1), y=0.67, c='red', size=72),
    tx('hôm nay vàng vừa rơi', T(1, 1, 1.2), y=0.73, size=34, upper=False),
]))
B.append(dict(**{'from': T(2)}, trans='through', items=[
    chip('SJC · 16:00 CHIỀU 14/12', T(2), y=0.13),
    tx('MUA VÀO', T(3, 2), x=0.27, y=0.22, size=34),
    tx('131,5', T(3, 2, 0.4), x=0.27, y=0.29, c='lime', size=100),
    tx('BÁN RA', T(3, 2, 1.6), x=0.73, y=0.22, size=34),
    tx('135,5', T(3, 2, 2.0), x=0.73, y=0.29, c='yellow', size=100),
    tx('-500 nghìn so với mở cửa sáng · VietnamPlus', T(3, 3), y=0.37, size=32, upper=False, maxw=0.85),
    ph(P + 'g02_bang_gia.jpg', T(4), cap='nhẫn SJC 131,3 / 135,3', capc='yellow', y=0.56, w=0.52),
    box('VÌ SAO LÀ 127 USD?', T(5), y=0.73, c='yellow', size=40),
]))
B.append(dict(**{'from': T(6)}, items=[
    chip('THỨ NHẤT · MUA – BÁN', T(6), y=0.13),
    ph(P + 'g04_quay_ban.jpg', T(6, 1), cap='mua 135,5 · bán lại 131,5', capc='yellow', y=0.31, w=0.54),
    tx('-4 TRIỆU', T(8), y=0.51, c='red', size=120),
    tx('mỗi lượng · ngay từ giây đầu tiên', T(8, 1), y=0.59, size=36, upper=False),
]))
B.append(dict(**{'from': T(9)}, trans='through', items=[
    chip('THỨ HAI · CHÊNH LỆCH', T(9), y=0.13),
    tx('3.688', T(10), y=0.23, c='yellow', size=110),
    tx('USD/ounce · Twelve Data 18:00', T(10, 1), y=0.3, size=34, upper=False),
    tx('× tỷ giá bán VCB 26.180', T(11), y=0.38, size=40, upper=False),
    tx('≈ 116,4 TRIỆU', T(11, 1), y=0.47, c='lime', size=90),
    tx('SJC BÁN RA 135,5', T(12), y=0.56, c='yellow', size=56),
    tx('CHÊNH 19,1 TRIỆU', T(12, 0, 1.0), y=0.65, c='red', size=80),
    tx('trưa nay: 18,9 triệu', T(12, 1), y=0.72, size=36, upper=False),
]))
B.append(dict(**{'from': T(13)}, trans='through', items=[
    chip('THỨ BA · GIẢM CHẬM', T(13), y=0.13),
    ph(P + 'g03_hai_tang.jpg', T(13, 1), cap='hai bảng giá, hai tốc độ', capc='yellow', y=0.31, w=0.54),
    tx('THẾ GIỚI', T(14, 1), x=0.27, y=0.5, size=34),
    tx('-1,9', T(14, 1, 0.5), x=0.27, y=0.57, c='red', size=100),
    tx('triệu/lượng', T(14, 1, 0.8), x=0.27, y=0.63, size=30, upper=False),
    tx('SJC', T(14, 2), x=0.73, y=0.5, size=34),
    tx('-0,5', T(14, 2, 0.4), x=0.73, y=0.57, c='yellow', size=100),
    tx('triệu/lượng', T(14, 2, 0.7), x=0.73, y=0.63, size=30, upper=False),
]))
B.append(dict(**{'from': T(15)}, items=[
    chip('PHÉP TÍNH CHO NGƯỜI MUA', T(15), y=0.13),
    tx('BÙ 4 TRIỆU MUA – BÁN', T(16), y=0.23, c='white', size=58),
    tx('giá mua vào phải +4 triệu', T(16, 1), y=0.3, size=36, upper=False),
    tx('chênh lệch giữ nguyên', T(17), y=0.38, size=36, upper=False),
    tx('≈ +127 USD/oz', T(17, 1), y=0.47, c='lime', size=96),
    tx('3.815', T(17, 2), y=0.58, c='yellow', size=130),
    tx('mức thế giới cần lên để hòa vốn', T(17, 2, 1.0), y=0.66, size=34, upper=False),
]))
B.append(dict(**{'from': T(18)}, trans='through', items=[
    chip('NGƯỜI GIỮ · NGƯỜI CHỜ', T(18), y=0.13),
    ph('cp/vtc30/g05_nhan_vang.jpg', T(18), cap='người đang giữ vàng', capc='yellow', y=0.27, w=0.46),
    tx('-500 NGHÌN  vs  CHÊNH 19,1 TRIỆU', T(18, 1), y=0.43, c='yellow', size=40, maxw=0.88),
    ph(P + 'g05_nguoi_cho.jpg', T(19), cap='người đang chờ', capc='lime', y=0.6, w=0.46),
    box('CHÊNH LỆCH CÓ THU HẸP KHÔNG?', T(19, 2), y=0.76, c='lime', size=36),
]))
B.append(dict(**{'from': T(20)}, items=[
    chip('QUAN ĐIỂM CÁ NHÂN', T(20), y=0.13),
    ic('down', T(20, 1), y=0.22, c='red', size=80),
    tx('THẾ GIỚI GIẢM · SJC ĐỨNG 135,5', T(20, 1, 0.5), y=0.3, c='red', size=48, maxw=0.88),
    tx('rủi ro ở phía người mua giá cao', T(20, 2), y=0.36, size=36, upper=False),
    ic('check', T(21, 1), y=0.47, c='lime', size=80),
    tx('CHÊNH CO VỀ DƯỚI 18,9', T(21, 1, 0.4), y=0.55, c='lime', size=58),
    tx('giá trong nước mới phản ánh nhịp giảm', T(21, 2), y=0.61, size=34, upper=False, maxw=0.85),
    tx('TỐI MAI · PPI MỸ', T(22, 1), y=0.7, c='yellow', size=52),
]))
B.append(dict(**{'from': T(23)}, zoom=1.0, items=[
    ph('cp/vtc30/g04_ba_nguoi.jpg', T(23), cap='bạn đang ở nhóm nào?', capc='yellow', y=0.26, w=0.54),
    tx('MUA · GIỮ · CHỜ?', T(23, 1), y=0.45, c='yellow', size=64),
    tx('VIẾT VÀO BÌNH LUẬN', T(24), y=0.54, c='lime', size=46),
    tx('GIÁ BẠN TRẢ GỒM CẢ KHOẢNG CHÊNH', T(25, 2), y=0.62, c='white', size=44, maxw=0.85),
    tx(DIS, T(25, 2, 1.2), y=0.71, size=32, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
