"""vtc27 – "FED tăng lãi suất: vàng rơi 174 USD rồi hồi 91 USD" (tác vụ tự động 11/12/2026, bài 1) – @financialnews88888.
Số liệu: Twelve Data XAU/USD M30 18:00 11/12, Reuters, tỷ giá VCB. Dùng: python3 vtc27_fed_174_usd.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc27/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('FED TĂNG LÃI SUẤT', 0, y=0.14),
    tx('-174 USD', 0, y=0.23, c='red', size=120),
    ph(P + 'g01_vang_roi.jpg', 0, cap='chưa đầy 15 tiếng', capc='red', y=0.42, w=0.56),
    tx('+91 USD', T(0, 2), y=0.62, c='lime', size=110),
    tx('rồi lại bật lên', T(0, 2, 0.6), y=0.69, size=38, upper=False),
]))
B.append(dict(**{'from': T(1)}, trans='through', items=[
    chip('TWELVE DATA · 18:00 11/12', T(1), y=0.14),
    tx('3.734', T(1, 1), y=0.25, c='yellow', size=140),
    tx('USD/ounce · vàng giao ngay', T(1, 1, 1.0), y=0.34, size=36, upper=False),
    tx('-1,3%', T(1, 2), y=0.45, c='red', size=110),
    tx('so với cùng giờ hôm qua', T(1, 2, 0.8), y=0.53, size=36, upper=False),
    box('ĐIỀU GÌ KHIẾN VÀNG LAO DỐC?', T(2), y=0.64, c='yellow', size=40),
]))
B.append(dict(**{'from': T(3)}, items=[
    chip('THỨ NHẤT · FED', T(3), y=0.13),
    ph('cp/vtc23/g04_fed.jpg', T(3), cap='lãi suất lên 4–4,25%', capc='yellow', y=0.31, w=0.54),
    tx('+0,25 ĐIỂM %', T(3, 1), y=0.5, c='red', size=90),
    tx('Reuters: tín hiệu thắt chặt thêm', T(3, 3), y=0.59, size=38, upper=False),
]))
B.append(dict(**{'from': T(4)}, trans='through', items=[
    tx('+2 LẦN TĂNG', T(4), y=0.15, c='red', size=86),
    tx('dự báo của FED cho năm 2027', T(4, 0, 1.0), y=0.22, size=36, upper=False),
    ph(P + 'g02_phong_hop.jpg', T(5), cap='lãi suất càng cao', capc='lime', y=0.38, w=0.54),
    box('VÀNG KHÔNG TRẢ LÃI', T(5, 2), y=0.55, c='red'),
    ic('down', T(5, 3), y=0.66, c='red', size=100, label='kém hấp dẫn hơn', lc='red', lsize=34),
]))
B.append(dict(**{'from': T(6)}, items=[
    chip('THỨ HAI · ĐỒNG USD', T(6), y=0.13),
    ph('cp/vtc25/g02_usd.jpg', T(6, 1), cap='đồng bạc xanh mạnh lên', capc='lime', y=0.3, w=0.5),
    tx('105,7', T(7), y=0.49, c='lime', size=130),
    tx('chỉ số USD · cao nhất từ tháng 3/2025', T(7, 1), y=0.57, size=34, upper=False),
    ic('down', T(8, 2), y=0.68, c='red', size=100, label='vàng bị ép xuống', lc='red', lsize=34),
]))
B.append(dict(**{'from': T(9)}, trans='through', items=[
    chip('THỨ BA · REUTERS', T(9), y=0.13),
    ph('cp/vtc24/g03_vang_mieng.jpg', T(9), cap='tuần giảm mạnh', capc='red', y=0.31, w=0.52),
    tx('-3,7%', T(9, 2), y=0.5, c='red', size=130),
    tx('riêng tuần này', T(9, 2, 0.8), y=0.58, size=38, upper=False),
    box('THẤP NHẤT TỪ NGÀY 4/12', T(9, 3), y=0.67, c='yellow', size=40),
]))
B.append(dict(**{'from': T(10)}, items=[
    chip('PHÉP TÍNH DỄ HIỂU', T(10), y=0.12),
    tx('ĐỈNH 3.816', T(11), y=0.21, c='lime', size=76),
    tx('tối 10/12', T(11, 0, 0.6), y=0.27, size=32, upper=False),
    tx('ĐÁY 3.643', T(11, 0, 2.2), y=0.35, c='red', size=76),
    tx('trưa 11/12', T(11, 0, 2.8), y=0.41, size=32, upper=False),
    tx('-174 USD/oz', T(11, 1), y=0.5, c='red', size=72),
    tx('tỷ giá bán VCB 26.300', T(12), y=0.58, size=38, upper=False),
    tx('≈ -5,5 TRIỆU', T(12, 1), y=0.66, c='red', size=96),
    tx('mỗi lượng · một tối + một sáng', T(12, 2), y=0.74, size=34, upper=False),
]))
B.append(dict(**{'from': T(13)}, trans='through', items=[
    ph(P + 'g03_bat_len.jpg', T(13), cap='bật lên từ đáy', capc='lime', y=0.28, w=0.56),
    tx('+91 USD', T(13, 1), y=0.48, c='lime', size=110),
    tx('+2,5%', T(13, 2), y=0.57, c='lime', size=70),
    box('ĐÁY THẬT HAY HỒI KỸ THUẬT?', T(14), y=0.67, c='yellow', size=40),
]))
B.append(dict(**{'from': T(15)}, items=[
    chip('KỸ THUẬT XAU/USD', T(15), y=0.12),
    tx('3.816', T(16, 1), y=0.21, c='lime', size=84),
    tx('mục tiêu nếu vượt', T(16, 1, 0.8), y=0.27, size=34, upper=False),
    tx('3.748', T(15, 1), y=0.35, c='red', size=96),
    tx('kháng cự · vùng gãy đêm qua', T(15, 1, 0.8), y=0.41, size=34, upper=False),
    tx('3.710', T(17, 1), y=0.5, c='lime', size=96),
    tx('hỗ trợ gần', T(17, 1, 0.8), y=0.56, size=34, upper=False),
    tx('3.643', T(17, 2), y=0.65, c='yellow', size=84),
    tx('hỗ trợ mạnh · đáy sáng nay', T(17, 2, 0.8), y=0.71, size=34, upper=False),
]))
B.append(dict(**{'from': T(18)}, trans='through', items=[
    chip('QUAN ĐIỂM CÁ NHÂN', T(18), y=0.13),
    ic('up', T(18, 1), y=0.23, c='lime', size=90),
    tx('TRÊN 3.748', T(18, 1, 0.4), y=0.31, c='lime', size=72),
    tx('nhịp hồi có cơ sở kéo dài', T(18, 2), y=0.37, size=38, upper=False),
    ic('down', T(19, 1), y=0.47, c='red', size=90),
    tx('THỦNG 3.710', T(19, 1, 0.4), y=0.55, c='red', size=72),
    tx('dễ quay lại 3.643', T(19, 2), y=0.61, size=38, upper=False),
    tx('FED + USD đang cùng một phía', T(19, 3), y=0.69, c='yellow', size=40, upper=False),
]))
B.append(dict(**{'from': T(20)}, items=[
    tx('KHÔNG CẦN ĐOÁN ĐÚNG ĐÁY', T(20), y=0.16, size=52),
    ph(P + 'g05_ky_luat.jpg', T(20), cap='kỷ luật', capc='yellow', y=0.35, w=0.54),
    box('BIẾT TRƯỚC KHI NÀO MÌNH SAI', T(20, 1), y=0.55, c='yellow', size=40),
]))
B.append(dict(**{'from': T(21)}, zoom=1.0, items=[
    ph(P + 'g04_bay.jpg', T(21), cap='nhịp hồi 91 USD', capc='yellow', y=0.27, w=0.54),
    tx('CƠ HỘI HAY CÁI BẪY?', T(21, 1), y=0.46, c='yellow', size=66),
    tx('ĐỂ LẠI NHẬN ĐỊNH BÊN DƯỚI', T(22), y=0.54, c='lime', size=46),
    tx('KỶ LUẬT > ĐOÁN NHANH', T(23, 1), y=0.63, c='white', size=56),
    tx(DIS, T(23, 1, 1.2), y=0.72, size=32, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
