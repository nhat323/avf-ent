"""vtc21 – "Đừng nhầm nhịp phục hồi với xu hướng tăng" (kịch bản 2 chủ gửi 08/12/2026, nguyên văn) – @firefighter88888.
Giọng: W87 với số đọc thành chữ (docso.doc) để đọc đúng "3.700–3.750" -> "ba nghìn bảy trăm đến ...".
Dùng: python3 vtc21_phuc_hoi_hay_xu_huong.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
V = 'cp/vtc/'; P = 'cp/vtc21/'
DIS = 'Nội dung chỉ nhằm chia sẻ góc nhìn, không phải khuyến nghị đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('ĐỪNG NHẦM LẪN', 0, y=0.17),
    ph(P + 'g01_chot_loi.jpg', 0, cap='phục hồi hay xu hướng?', capc='yellow', y=0.33, w=0.56),
    box('HỒI NGẮN HẠN', T(0, 1, 0.5), x=0.27, y=0.55, c='red', size=40),
    box('TĂNG BỀN VỮNG', T(0, 1, 1.6), x=0.73, y=0.55, c='lime', size=40),
]))
B.append(dict(**{'from': T(1)}, trans='through', items=[
    tx('+3,7%', T(1, 0, 1.2), y=0.2, c='lime', size=140),
    tx('MỘT TUẦN PHỤC HỒI', T(1, 0, 1.8), y=0.29, size=50),
    chip('VIỆC LÀM MỸ YẾU', T(1, 1), y=0.36),
    tx('3.820 USD', T(2, 1), y=0.5, c='yellow', size=110),
    chip('CHỐT LỜI · QUAY ĐẦU', T(2, 2), y=0.6),
    cut(V + 'c_vang.jpg', T(2, 2, 0.6), y=0.72, w=0.26, focus=False),
]))
B.append(dict(**{'from': T(3)}, items=[
    tx('NHỊP NGHỈ?', T(3, 0, 1.6), y=0.26, c='lime', size=96),
    tx('HAY', T(3, 0, 3.6), y=0.35, size=56),
    tx('ĐIỀU CHỈNH LỚN?', T(3, 0, 4.8), y=0.44, c='red', size=90),
    box('CẢ HAI ĐỀU CẦN TÍNH ĐẾN', T(4, 1), y=0.58, c='yellow'),
]))
B.append(dict(**{'from': T(5)}, trans='through', items=[
    chip('KỊCH BẢN TÍCH CỰC', T(5), y=0.16, c='lime'),
    dict(type='list', at=T(5, 1), y=0.33, rows=[['down', 'dữ liệu Mỹ yếu đi', T(5, 1)], ['down', 'đồng USD suy yếu', T(5, 2)],
                                               ['check', 'FED mềm mỏng hơn', T(5, 2, 2.4)]]),
    tx('VƯỢT 3.823', T(6, 1), y=0.5, c='lime', size=100),
    ic('up', T(7), y=0.61, c='lime', size=110),
    tx('3.850 – 3.900', T(7, 0, 1.6), y=0.71, c='yellow', size=86),
]))
B.append(dict(**{'from': T(8)}, items=[
    chip('KỊCH BẢN TIÊU CỰC', T(8, 1), y=0.14),
    dict(type='list', at=T(8, 2), y=0.28, mc='red', rows=[['up', 'FED giữ thắt chặt', T(8, 2)], ['up', 'lợi suất trái phiếu tăng', T(8, 3)],
                                                         ['up', 'USD mạnh trở lại', T(8, 3, 1.8)]]),
    box('3.750 · MỐC ĐẦU TIÊN', T(9), y=0.46, c='yellow', size=42),
    box('3.700', T(10, 1, 1.0), y=0.56, c='red', size=46),
    box('3.600 · LỰC BÁN ÁP ĐẢO', T(11, 2), y=0.66, c='red', size=42),
]))
B.append(dict(**{'from': T(12)}, trans='through', items=[
    tx('NGÂN HÀNG TRUNG ƯƠNG', T(12), y=0.17, size=56),
    tx('VẪN MUA VÀNG', T(12, 0, 2.6), y=0.25, c='yellow', size=84),
    ph(P + 'g03_kho_vang.jpg', T(13), cap='Trung Quốc mua thêm tháng 11', capc='yellow', y=0.43, w=0.56),
    box('HỖ TRỢ DÀI HẠN', T(14), y=0.63, c='lime'),
    box('VẪN CÓ NHỊP ĐIỀU CHỈNH MẠNH', T(14, 1, 1.4), y=0.72, c='red', size=40),
]))
B.append(dict(**{'from': T(15)}, items=[
    chip('GIÁ TRONG NƯỚC SÁNG 8/12', T(15), y=0.14),
    ph(P + 'g04_tiem_vang.jpg', T(15, 0, 0.8), cap='vàng miếng SJC', capc='yellow', y=0.3, w=0.52),
    tx('MUA 133 TRIỆU', T(15, 2, 2.0), y=0.48, c='lime', size=66),
    tx('BÁN 137 TRIỆU', T(15, 2, 4.0), y=0.56, c='red', size=66),
    box('CHÊNH LỆCH MUA BÁN', T(16, 0, 2.6), y=0.66, c='yellow', size=40),
    box('CHÊNH TRONG NƯỚC VỚI THẾ GIỚI', T(16, 0, 5.0), y=0.74, c='yellow', size=40),
]))
B.append(dict(**{'from': T(18)}, trans='through', items=[
    tx('DÀI HẠN', T(18, 1), x=0.28, y=0.2, c='lime', size=66),
    ic('up', T(18, 1, 0.6), x=0.28, y=0.3, c='lime', size=110, label='có hỗ trợ', lc='lime', lsize=36),
    tx('NGẮN HẠN', T(18, 2), x=0.72, y=0.2, c='red', size=66),
    ic('question', T(18, 2, 0.8), x=0.72, y=0.3, c='red', size=110, label='nhiều biến số', lc='red', lsize=36),
    box('3.700 – 3.750 · SỨC MẠNH LỰC MUA', T(19, 1), y=0.5, c='lime', size=38),
    box('3.820 – 3.850 · VÙNG QUYẾT ĐỊNH', T(20), y=0.6, c='yellow', size=38),
]))
B.append(dict(**{'from': T(21)}, items=[
    tx('ĐỪNG VỘI XUỐNG TIỀN', T(21), y=0.18, size=70),
    ph(P + 'g05_cho_doi.jpg', T(21, 1), cap='chờ FED và CPI', capc='lime', y=0.36, w=0.52),
    box('GIỮ VỐN · CHỜ ĐÚNG THỜI ĐIỂM', T(22, 1), y=0.57, c='lime', size=40),
]))
B.append(dict(**{'from': T(23)}, trans='through', zoom=1.0, items=[
    tx('CỘNG ĐỒNG VÀNG', T(23), y=0.2, c='yellow', size=70),
    ic('people', T(23, 0, 1.4), y=0.34, c='lime', size=200, label='trao đổi · cập nhật góc nhìn'),
    chip('LINK Ở PHẦN TIỂU SỬ', T(24), y=0.52),
    tx(DIS, T(24, 0, 0.8), y=0.62, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
