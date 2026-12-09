"""vtc25 – "Vàng phục hồi nhưng thận trọng trước FED" (kịch bản 1 chủ gửi 09/12/2026, nguyên văn) – @financialnews88888.
Giọng: W87 với số đọc thành chữ (docso.doc). Dùng: python3 vtc25_fed_than_trong.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc25/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('VÀNG TRƯỚC FED', 0, y=0.15),
    tx('PHỤC HỒI MẠNH', 0, y=0.24, c='lime', size=76),
    ph(P + 'g01_phuc_hoi.jpg', 0, cap='nhịp hồi mạnh', capc='lime', y=0.42, w=0.56),
    box('NHƯNG CÀNG THẬN TRỌNG', T(1, 1), y=0.62, c='yellow'),
]))
B.append(dict(**{'from': T(2)}, trans='through', items=[
    chip('REUTERS · 9/12', T(2), y=0.14),
    tx('+0,6%', T(2, 1), y=0.24, c='lime', size=110),
    tx('3.779', T(2, 2), y=0.35, c='yellow', size=120),
    tx('USD/ounce · phiên châu Á', T(2, 2, 1.0), y=0.43, size=36, upper=False),
    tx('ĐỈNH 3.822', T(3, 1), y=0.54, c='red', size=80),
    ic('down', T(3, 1, 1.6), y=0.64, c='red', size=100, label='quay đầu điều chỉnh', lc='red', lsize=34),
]))
B.append(dict(**{'from': T(4)}, items=[
    tx('ĐIỀU GÌ KHIẾN', T(4), y=0.16, size=62),
    tx('GIỚI ĐẦU TƯ LO NGẠI?', T(4, 0, 1.0), y=0.24, c='yellow', size=58),
    ph('cp/vtc23/g04_fed.jpg', T(5), cap='câu trả lời: FED', capc='red', y=0.42, w=0.56),
]))
B.append(dict(**{'from': T(6)}, trans='through', items=[
    chip('THỊ TRƯỜNG ĐẶT CƯỢC', T(6), y=0.13),
    tx('94%', T(6, 0, 2.0), y=0.24, c='yellow', size=150),
    tx('FED TĂNG +0,25 ĐIỂM %', T(6, 0, 3.4), y=0.34, c='red', size=54),
    ph(P + 'g02_usd.jpg', T(7), cap='USD + tài sản sinh lời hấp dẫn hơn', capc='lime', y=0.5, w=0.5),
    tx('VÀNG KHÔNG TẠO DÒNG TIỀN', T(7, 1), y=0.67, c='red', size=46),
]))
B.append(dict(**{'from': T(8)}, items=[
    tx('NHÌN SÂU HƠN', T(8), y=0.17, size=74),
    tx('KHÔNG CHỈ TĂNG BAO NHIÊU', T(9), y=0.28, size=50),
    box('FED NÓI GÌ VỀ 2027?', T(9, 2), y=0.38, c='yellow'),
    ic('down', T(10), x=0.27, y=0.53, c='red', size=110, label='cứng rắn → vàng chịu áp lực', lc='red', lsize=30),
    ic('up', T(11, 1), x=0.73, y=0.53, c='lime', size=110, label='bớt thắt chặt → nhịp tăng bất ngờ', lc='lime', lsize=30),
    tx('tin đã phản ánh vào giá trước', T(12), y=0.68, size=38, upper=False),
]))
B.append(dict(**{'from': T(13)}, trans='through', items=[
    chip('DÒNG TIỀN ĐẦU TƯ', T(13), y=0.14),
    ph(P + 'g03_etf.jpg', T(14), cap='Hội đồng Vàng Thế giới', capc='yellow', y=0.31, w=0.52),
    tx('ETF VÀNG RÚT', T(14, 1), y=0.5, size=50),
    tx('-1,6 TỶ USD', T(14, 1, 1.4), y=0.58, c='red', size=100),
    tx('tháng 11 · dừng chuỗi 4 tháng hút vốn', T(14, 2), y=0.66, size=36, upper=False),
    box('TỔ CHỨC THẬN TRỌNG HƠN', T(15), y=0.74, c='yellow', size=40),
]))
B.append(dict(**{'from': T(16)}, items=[
    chip('KỸ THUẬT', T(16), y=0.12),
    tx('3.891', T(17, 1), y=0.21, c='lime', size=84),
    tx('mục tiêu nếu vượt', T(17, 1, 0.8), y=0.27, size=34, upper=False),
    tx('3.821', T(16, 2), y=0.35, c='red', size=96),
    tx('kháng cự quan trọng', T(16, 2, 0.8), y=0.41, size=36, upper=False),
    tx('3.747', T(16, 1), y=0.5, c='lime', size=96),
    tx('hỗ trợ gần', T(16, 1, 0.8), y=0.56, size=36, upper=False),
    tx('3.683', T(18, 1), y=0.65, c='red', size=84),
    tx('nếu mất 3.747', T(18, 1, 0.8), y=0.71, size=34, upper=False),
]))
B.append(dict(**{'from': T(19)}, trans='through', items=[
    tx('CHƯA XÁC NHẬN', T(19), y=0.16, size=70),
    tx('XU HƯỚNG TĂNG MỚI', T(19, 0, 1.4), y=0.24, c='yellow', size=64),
    ph(P + 'g04_than_trong.jpg', T(20), cap='quan sát phản ứng giá', capc='lime', y=0.42, w=0.54),
    box('ĐỪNG VỘI CƯỢC MỘT CHIỀU', T(20, 1), y=0.62, c='red'),
]))
B.append(dict(**{'from': T(21)}, items=[
    ph(P + 'g05_dong_tien.jpg', T(21), cap='một thông điệp – hàng tỷ USD dịch chuyển', capc='yellow', y=0.28, w=0.56),
    chip('NẾU FED TĂNG ĐÚNG KỲ VỌNG', T(22, 1), y=0.48),
    box('VÀNG GIẢM TIẾP', T(22, 2), x=0.5, y=0.57, c='red'),
    tx('hay', T(22, 3), y=0.64, size=42, upper=False),
    box('MUA THEO TIN', T(22, 3, 1.0), x=0.5, y=0.71, c='lime'),
]))
B.append(dict(**{'from': T(23)}, zoom=1.0, items=[
    tx('BẠN NGHĨ SAO?', T(23), y=0.22, c='yellow', size=90),
    tx('ĐỂ LẠI NHẬN ĐỊNH BÊN DƯỚI', T(24), y=0.33, c='lime', size=50),
    tx(DIS, T(24, 0, 1.0), y=0.45, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
