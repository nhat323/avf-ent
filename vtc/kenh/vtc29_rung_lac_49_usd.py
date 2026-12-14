"""vtc29 – "Vàng lên 3.749 rồi rơi về 3.701 trong một buổi sáng" (tác vụ tự động, khung trưa 14/12/2026, bài 1) – @financialnews88888.
Số liệu: Twelve Data XAU/USD M30 11:00 14/12, FXStreet (FED, CME FedWatch, ING), tỷ giá VCB 26.240. Dùng: python3 vtc29_rung_lac_49_usd.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc29/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('SÁNG NAY · PHIÊN Á', 0, y=0.13),
    tx('3.749', 0, y=0.22, c='lime', size=120),
    ph(P + 'g01_dinh_roi.jpg', 0, cap='đỉnh lúc 7 giờ sáng', capc='lime', y=0.41, w=0.56),
    tx('3.701', T(0, 1), y=0.6, c='red', size=120),
    tx('-49 USD', T(1, 1), y=0.69, c='red', size=80),
    tx('chưa đầy 4 tiếng', T(1, 1, 0.6), y=0.75, size=36, upper=False),
]))
B.append(dict(**{'from': T(2)}, trans='through', items=[
    chip('TWELVE DATA · 11:00 14/12', T(2), y=0.13),
    tx('3.702', T(2, 1), y=0.24, c='yellow', size=140),
    tx('USD/ounce · vàng giao ngay', T(2, 1, 1.0), y=0.33, size=36, upper=False),
    tx('-27 USD', T(2, 2), y=0.43, c='red', size=96),
    tx('-0,73%', T(2, 3), y=0.51, c='red', size=72),
    tx('so với giá đóng cửa tuần trước', T(2, 3, 0.6), y=0.57, size=34, upper=False),
    box('VÌ SAO BẬT LÊN RỒI BỊ BÁN MẠNH?', T(3), y=0.67, c='yellow', size=38),
]))
B.append(dict(**{'from': T(4)}, items=[
    chip('THỨ NHẤT · FED', T(4), y=0.13),
    ph('cp/vtc23/g04_fed.jpg', T(4, 1), cap='lãi suất lên 4–4,25%', capc='yellow', y=0.31, w=0.54),
    tx('82,7%', T(5, 1), y=0.5, c='red', size=120),
    tx('khả năng tăng tiếp tháng 1/2027 · CME FedWatch', T(5, 1, 1.0), y=0.58, size=32, upper=False, maxw=0.8),
    box('VÀNG KHÔNG TRẢ LÃI', T(6, 1), y=0.66, c='red'),
    ic('down', T(6, 3), y=0.75, c='red', size=90, label='kém hấp dẫn hơn', lc='red', lsize=32),
]))
B.append(dict(**{'from': T(7)}, trans='through', items=[
    chip('THỨ HAI · ĐỒNG USD', T(7), y=0.13),
    ph('cp/vtc25/g02_usd.jpg', T(7, 1), cap='đồng bạc xanh mạnh lên', capc='lime', y=0.31, w=0.52),
    tx('MẠNH NHẤT TỪ 5/2025', T(8, 1), y=0.5, c='lime', size=64),
    tx('phiên tăng trong ngày lớn nhất · ING', T(8, 1, 1.0), y=0.57, size=34, upper=False),
    ic('down', T(9, 1), y=0.68, c='red', size=90, label='lực mua vàng yếu đi', lc='red', lsize=32),
]))
B.append(dict(**{'from': T(10)}, items=[
    chip('THỨ BA · CHỜ TIN MỸ', T(10), y=0.13),
    ph(P + 'g03_cho_tin.jpg', T(10, 1), cap='thị trường đang chờ dữ liệu', capc='yellow', y=0.31, w=0.54),
    tx('PPI', T(11), y=0.49, c='yellow', size=96),
    tx('+ DOANH SỐ BÁN LẺ', T(11, 0, 1.2), y=0.56, c='yellow', size=56),
    tx('cuối tuần này', T(11, 0, 1.8), y=0.62, size=34, upper=False),
    box('TRƯỚC TIN LỚN → DỄ CHỐT LỜI', T(12, 1), y=0.71, c='red', size=38),
]))
B.append(dict(**{'from': T(13)}, trans='through', items=[
    chip('PHÉP TÍNH DỄ HIỂU', T(13), y=0.13),
    tx('49 USD/oz', T(14), y=0.23, c='red', size=96),
    tx('biên độ buổi sáng', T(14, 0, 0.8), y=0.3, size=34, upper=False),
    tx('× tỷ giá bán VCB 26.240', T(14, 1), y=0.38, size=40, upper=False),
    tx('≈ 1,5 TRIỆU', T(14, 2), y=0.48, c='yellow', size=110),
    tx('mỗi lượng · chỉ trong một buổi sáng', T(15), y=0.56, size=34, upper=False),
    box('NHIỀU NGƯỜI CHƯA KỊP MỞ BẢNG GIÁ', T(15, 2), y=0.66, c='yellow', size=36),
]))
B.append(dict(**{'from': T(16)}, trans='through', items=[
    chip('KỸ THUẬT XAU/USD · 3 MỐC', T(16), y=0.12),
    tx('3.749', T(18), y=0.22, c='red', size=90),
    tx('kháng cự mạnh · đỉnh buổi sáng', T(18, 0, 0.8), y=0.28, size=32, upper=False),
    tx('3.722', T(17), y=0.37, c='red', size=90),
    tx('kháng cự gần · vùng hồi 9:30', T(17, 0, 0.8), y=0.43, size=32, upper=False),
    tx('3.701', T(19), y=0.52, c='lime', size=90),
    tx('hỗ trợ gần · đáy trước giờ trưa', T(19, 0, 0.8), y=0.58, size=32, upper=False),
    tx('3.685', T(20, 1), y=0.67, c='yellow', size=80),
    tx('vùng dưới · FXStreet', T(20, 1, 0.8), y=0.73, size=32, upper=False),
]))
B.append(dict(**{'from': T(21)}, items=[
    chip('QUAN ĐIỂM CÁ NHÂN', T(21), y=0.13),
    ic('up', T(21, 1), y=0.22, c='lime', size=80),
    tx('GIỮ 3.701 + VƯỢT 3.722', T(21, 1, 0.5), y=0.3, c='lime', size=58),
    tx('có thể chỉ là rung lắc trước tin', T(21, 2), y=0.36, size=36, upper=False),
    ic('down', T(22, 1), y=0.47, c='red', size=80),
    tx('THỦNG 3.701', T(22, 1, 0.4), y=0.55, c='red', size=70),
    tx('dễ về vùng 3.685', T(22, 2), y=0.61, size=36, upper=False),
    tx('FED + USD đang cùng một phía', T(22, 2, 1.5), y=0.69, c='yellow', size=38, upper=False),
]))
B.append(dict(**{'from': T(23)}, trans='through', items=[
    chip('CẦN CANH TRONG NGÀY', T(23), y=0.13),
    ph(P + 'g02_chau_a.jpg', T(23), cap='khi phiên Âu mở cửa', capc='lime', y=0.31, w=0.56),
    tx('3.701', T(23, 0, 1.8), y=0.5, c='yellow', size=110),
    tx('+ SỨC MẠNH ĐỒNG USD', T(23, 0, 3.4), y=0.59, c='lime', size=50),
]))
B.append(dict(**{'from': T(24)}, zoom=1.0, items=[
    ph(P + 'g05_ky_luat.jpg', T(24), cap='kỷ luật ở từng mốc giá', capc='yellow', y=0.26, w=0.54),
    tx('RUNG LẮC HAY NHỊP GIẢM MỚI?', T(24, 1), y=0.45, c='yellow', size=54, maxw=0.85),
    tx('ĐỂ LẠI Ý KIẾN BÊN DƯỚI', T(25), y=0.54, c='lime', size=46),
    tx('BIẾT TRƯỚC MÌNH LÀM GÌ', T(26, 1), y=0.62, c='white', size=52),
    tx(DIS, T(26, 1, 1.2), y=0.71, size=32, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
