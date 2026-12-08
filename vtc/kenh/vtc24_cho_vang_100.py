"""vtc24 – "Chờ vàng về 100 triệu: bài toán nào?" (kịch bản 2 chủ gửi 08/12/2026, nguyên văn) – @firefighter88888.
Giọng: W87 với số đọc thành chữ (docso.doc); cụm 48 đọc lại bằng W57 (lần đầu nuốt chữ "về").
Dùng: python3 vtc24_cho_vang_100.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc24/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('ĐANG CHỜ VÀNG VỀ', 0, y=0.15),
    tx('100 TRIỆU?', 0, y=0.23, c='yellow', size=120),
    ph(P + 'g01_cho_doi.jpg', 0, cap='đứng ngoài chờ giá', capc='yellow', y=0.42, w=0.56),
    box('BÀI TOÁN NÀO CHO BẠN', T(0, 0, 2.4), y=0.62, c='lime'),
]))
B.append(dict(**{'from': T(1)}, trans='through', items=[
    tx('ĐỨNG NGOÀI THỊ TRƯỜNG', T(1), y=0.16, size=62),
    ph(P + 'g02_so_hai.jpg', T(2), cap='chờ lúc mọi người sợ hãi', capc='red', y=0.34, w=0.54),
    tx('"GIÁ ĐÃ QUÁ CAO"', T(2, 0, 0.4), y=0.53, c='red', size=60),
    box('CHỜ ĐIỀU CHỈNH LỚN', T(2, 1), y=0.62, c='yellow'),
]))
B.append(dict(**{'from': T(3)}, items=[
    tx('VÀNG CÓ VỀ', T(3), y=0.2, size=80),
    tx('100 TRIỆU?', T(3, 0, 1.2), y=0.29, c='yellow', size=110),
    ic('question', T(4, 1), y=0.47, c='white', size=170, label='cần điều kiện gì?', lc='yellow'),
]))
B.append(dict(**{'from': T(5)}, trans='through', items=[
    chip('BÀI TOÁN ĐƠN GIẢN', T(5), y=0.13),
    tx('SJC BÁN RA 8/12', T(6, 1), y=0.21, size=44),
    tx('137', T(6, 1, 2.2), x=0.27, y=0.3, c='yellow', size=120),
    ic('right', T(7), y=0.3, c='white', size=90),
    tx('100', T(7, 0, 0.3), x=0.73, y=0.3, c='lime', size=120),
    tx('triệu đồng/lượng', T(7), y=0.38, size=36, upper=False),
    tx('-37 TRIỆU', T(7, 1), y=0.5, c='red', size=110),
    tx('≈ -27%', T(7, 2), y=0.6, c='red', size=96),
    box('MỨC GIẢM RẤT ĐÁNG KỂ', T(9), y=0.7, c='red', size=40),
]))
B.append(dict(**{'from': T(10)}, items=[
    tx('ĐIỀU GÌ KHIẾN VÀNG', T(10), y=0.15, size=60),
    tx('GIẢM MẠNH?', T(10, 0, 1.4), y=0.23, c='red', size=96),
    chip('1 · FED GIỮ LÃI SUẤT CAO', T(11, 1), y=0.35),
    ic('up', T(12), x=0.27, y=0.48, c='red', size=110, label='lợi suất thực', lc='red', lsize=34),
    ic('up', T(12, 1), x=0.73, y=0.48, c='red', size=110, label='USD mạnh', lc='red', lsize=34),
    box('VÀNG KÉM HẤP DẪN', T(12, 2), y=0.64, c='red'),
]))
B.append(dict(**{'from': T(13)}, trans='through', items=[
    chip('2 · ĐỊA CHÍNH TRỊ HẠ NHIỆT', T(13), y=0.14),
    ph(P + 'g04_dia_cau.jpg', T(13, 1), cap='bớt cần nơi trú ẩn', capc='yellow', y=0.31, w=0.52),
    ic('chart_down', T(14, 1), y=0.53, c='red', size=130, label='nhu cầu mua suy yếu', lc='red', lsize=36),
]))
B.append(dict(**{'from': T(15)}, items=[
    chip('3 · NHU CẦU TÍCH TRỮ CHẬM LẠI', T(15), y=0.14),
    ph(P + 'g03_vang_mieng.jpg', T(15, 1), cap='ngân hàng trung ương · quỹ', capc='lime', y=0.31, w=0.52),
    box('LỰC CẦU DÀI HẠN', T(16), y=0.52, c='yellow'),
]))
B.append(dict(**{'from': T(17)}, trans='through', items=[
    tx('ĐIỀU THƯỜNG BỊ BỎ QUÊN', T(17), y=0.15, c='yellow', size=56),
    ph(P + 'g05_can_vang.jpg', T(18), cap='trong nước vs thế giới', capc='yellow', y=0.33, w=0.52),
    tx('THẾ GIỚI QUY ĐỔI', T(19, 1), x=0.27, y=0.52, size=36),
    tx('119,6', T(19, 1, 1.6), x=0.27, y=0.59, c='lime', size=92),
    tx('SJC BÁN RA', T(19, 2), x=0.73, y=0.52, size=36),
    tx('137', T(19, 2, 1.2), x=0.73, y=0.59, c='yellow', size=92),
    tx('CHÊNH ~17,4 TRIỆU', T(20), y=0.7, c='red', size=72),
]))
B.append(dict(**{'from': T(21)}, items=[
    tx('THẾ GIỚI KHÔNG GIẢM SÂU', T(21), y=0.17, size=52),
    ic('down', T(21, 1), y=0.3, c='red', size=130, label='chênh lệch thu hẹp', lc='red', lsize=36),
    tx('GIÁ TRONG NƯỚC VẪN BỊ ÁP LỰC', T(21, 1, 1.6), y=0.44, c='red', size=46),
    chip('SJC VỀ 100 CẦN TÍNH', T(22, 1), y=0.55),
    tx('giá thế giới · tỷ giá · chênh lệch', T(22, 2), y=0.63, c='yellow', size=40, upper=False),
]))
B.append(dict(**{'from': T(23)}, trans='through', items=[
    box('KHÔNG BẤT KHẢ THI', T(23), y=0.18, c='lime'),
    tx('NHƯNG ĐỪNG MẶC ĐỊNH CHẮC CHẮN', T(23, 1), y=0.28, c='red', size=46),
    tx('CHỜ GIẢM 30–40 TRIỆU', T(24), y=0.42, size=60),
    ic('up', T(24, 1), y=0.56, c='lime', size=140, label='thị trường có thể phục hồi', lc='lime', lsize=36),
]))
B.append(dict(**{'from': T(25)}, items=[
    tx('ĐẦU TƯ KHÔNG PHẢI', T(25), y=0.15, size=60),
    tx('CUỘC THI CHỜ GIÁ THẤP NHẤT', T(25, 0, 1.4), y=0.23, c='red', size=48),
    ic('check', T(26), x=0.2, y=0.36, c='lime', size=70),
    tx('phân bổ vốn hợp lý', T(26, 0, 0.3), x=0.58, y=0.36, c='lime', size=42, upper=False),
    ic('check', T(26, 1), x=0.2, y=0.45, c='lime', size=70),
    tx('biết mức rủi ro chấp nhận', T(26, 1, 0.3), x=0.58, y=0.45, c='lime', size=42, upper=False),
    ic('check', T(26, 1, 2.4), x=0.2, y=0.54, c='lime', size=70),
    tx('phương án cả hai chiều', T(26, 1, 2.7), x=0.58, y=0.54, c='lime', size=42, upper=False),
]))
B.append(dict(**{'from': T(27)}, trans='through', items=[
    chip('NẾU NGÀY MAI VÀNG VỀ', T(27, 1), y=0.15),
    tx('120 TRIỆU', T(27, 1, 1.6), y=0.24, c='yellow', size=110),
    box('DÁM XUỐNG TIỀN?', T(27, 2), x=0.5, y=0.35, c='lime'),
    tx('hay vẫn chờ 100?', T(27, 2, 1.8), y=0.43, size=46, upper=False),
    ph(P + 'g06_lo_tau.jpg', T(28), cap='luôn chờ giá tốt hơn', capc='red', y=0.6, w=0.5),
]))
B.append(dict(**{'from': T(29)}, zoom=1.0, items=[
    tx('BẠN CHỌN', T(29), y=0.2, size=80),
    tx('CHỜ HAY HÀNH ĐỘNG?', T(29, 0, 0.8), y=0.29, c='yellow', size=72),
    tx('BÌNH LUẬN BÊN DƯỚI', T(29, 0, 1.6), y=0.42, c='lime', size=60),
    tx(DIS, T(30, 0, 1.0), y=0.56, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
