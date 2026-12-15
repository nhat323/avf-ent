"""vtc33 – "Vàng hai lần chạm 3.654 rồi bật 47 USD" (tác vụ tự động, khung trưa 15/12/2026, bài 1) – @financialnews88888.
Số liệu: Twelve Data XAU/USD M30 11:00 15/12; Reuters (dầu tăng, mốc 3.639); FxBrokerTrust (chỉ số USD 105,96, cao nhất 21 tháng);
Investing.com (PPI dự báo -0,2%, kỳ trước +0,3%); VCB bán 26.180. Dùng: python3 vtc33_hai_lan_3654.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc33/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('HAI LẦN CHẠM ĐÁY', 0, y=0.13),
    tx('3.654 × 2', 0, y=0.22, c='yellow', size=120),
    ph(P + 'g01_hai_lan_day.jpg', 0, cap='cả hai lần đều có người đỡ', capc='lime', y=0.41, w=0.58),
    tx('LẦN 1 · NỬA ĐÊM', T(1), y=0.59, c='white', size=52),
    tx('LẦN 2 · SAU 6:30 SÁNG', T(1, 1), y=0.66, c='white', size=52),
]))
B.append(dict(**{'from': T(2)}, trans='through', items=[
    chip('SÁNG 15/12 · TWELVE DATA', T(2), y=0.13),
    tx('+47 USD', T(2, 0, 0.6), y=0.24, c='lime', size=130),
    tx('3.701', T(2, 1), y=0.38, c='yellow', size=120),
    tx('USD/ounce · đỉnh sau 10 giờ sáng', T(2, 1, 1.2), y=0.46, size=36, upper=False),
    tx('3.697', T(3, 1), y=0.57, c='white', size=96),
    tx('giá lúc hơn 11 giờ trưa', T(3, 1, 1.0), y=0.64, size=36, upper=False),
]))
B.append(dict(**{'from': T(4)}, items=[
    chip('GIẰNG CO QUANH 3.700', T(4), y=0.13),
    ph(P + 'g04_giang_co.jpg', T(4), cap='mua và bán kéo nhau', capc='yellow', y=0.32, w=0.56),
    box('THỨ NHẤT · GIÁ DẦU', T(5), y=0.5, c='yellow', size=46),
]))
B.append(dict(**{'from': T(6)}, trans='through', items=[
    chip('THỨ NHẤT · GIÁ DẦU', T(6), y=0.13),
    ph(P + 'g02_gia_dau.jpg', T(6), cap='dầu tăng · theo Reuters', capc='yellow', y=0.31, w=0.56),
    tx('LO FED CÒN NÂNG LÃI SUẤT', T(6, 2), y=0.48, c='red', size=52, maxw=0.88),
    tx('lạm phát tăng → vàng tăng?', T(7, 1), y=0.56, size=40, upper=False),
    box('LÃI SUẤT LÊN → CHỌN USD', T(8), y=0.65, c='red', size=36),
    tx('vàng đứng sau', T(8, 2), y=0.72, c='yellow', size=40, upper=False),
]))
B.append(dict(**{'from': T(9)}, trans='through', items=[
    chip('THỨ HAI · ĐỒNG USD', T(9), y=0.13),
    ph('cp/vtc25/g02_usd.jpg', T(9, 1), cap='chỉ số USD hôm qua', capc='lime', y=0.31, w=0.52),
    tx('105,96', T(10, 0, 1.0), y=0.5, c='lime', size=130),
    tx('CAO NHẤT 21 THÁNG', T(10, 1), y=0.585, c='yellow', size=50),
    tx('theo FxBrokerTrust', T(10, 2), y=0.635, size=32, upper=False),
    ic('down', T(11, 1), y=0.72, c='red', size=70, label='vàng khó đi xa', lc='red', lsize=34),
]))
B.append(dict(**{'from': T(12)}, items=[
    chip('THỨ BA · PPI MỸ', T(12), y=0.13),
    tx('20:30 TỐI NAY', T(12, 1, 0.8), y=0.21, c='yellow', size=76),
    ph(P + 'g03_nha_may.jpg', T(13), cap='giá bán của nhà sản xuất', capc='yellow', y=0.38, w=0.54),
    tx('DỰ BÁO', T(14, 1), x=0.27, y=0.55, size=34),
    tx('-0,2%', T(14, 1, 0.8), x=0.27, y=0.615, c='lime', size=92),
    tx('KỲ TRƯỚC', T(14, 2), x=0.73, y=0.55, size=34),
    tx('+0,3%', T(14, 2, 0.8), x=0.73, y=0.615, c='red', size=92),
    box('CAO HƠN → ÁP LỰC LÊN VÀNG', T(15, 1), y=0.72, c='red', size=32),
]))
B.append(dict(**{'from': T(16)}, trans='through', items=[
    chip('PHÉP TÍNH DỄ HIỂU', T(16), y=0.13),
    tx('47 USD/oz', T(17), y=0.24, c='lime', size=96),
    tx('× tỷ giá bán VCB 26.180', T(17, 1), y=0.33, size=42, upper=False),
    tx('≈ 1,5 TRIỆU', T(17, 2), y=0.45, c='yellow', size=120),
    tx('đồng mỗi lượng', T(17, 2, 1.0), y=0.53, size=40, upper=False),
    tx('CHỈ SAU MỘT ĐÊM', T(18), y=0.63, c='red', size=60),
]))
B.append(dict(**{'from': T(19)}, trans='through', items=[
    chip('KỸ THUẬT XAU/USD · 3 MỐC', T(19), y=0.12),
    tx('3.717', T(21), y=0.24, c='red', size=90),
    tx('kháng cự xa · đỉnh tối qua', T(21, 1), y=0.3, size=34, upper=False),
    tx('3.701', T(20), y=0.4, c='red', size=90),
    tx('kháng cự gần · đỉnh sáng nay', T(20, 1), y=0.46, size=34, upper=False),
    tx('3.654', T(22), y=0.56, c='lime', size=90),
    tx('hỗ trợ · đã thử hai lần', T(22, 1), y=0.62, size=34, upper=False),
]))
B.append(dict(**{'from': T(23)}, items=[
    chip('QUAN ĐIỂM CÁ NHÂN', T(23), y=0.13),
    ic('up', T(23, 1), y=0.22, c='lime', size=80),
    tx('ĐÓNG NẾN TRÊN 3.701', T(23, 1, 0.5), y=0.3, c='lime', size=58),
    tx('→ 3.717', T(23, 2), y=0.38, c='lime', size=84),
    ic('down', T(24), y=0.49, c='red', size=80),
    tx('THỦNG 3.654', T(24, 1), y=0.57, c='red', size=62),
    tx('→ 3.639', T(24, 3), y=0.65, c='red', size=84),
    tx('mốc chuyên gia kỹ thuật Reuters nhắc tới', T(24, 4), y=0.72, size=32, upper=False, maxw=0.85),
]))
B.append(dict(**{'from': T(25)}, trans='through', items=[
    chip('TRƯỚC GIỜ RA TIN', T(25), y=0.13),
    ph(P + 'g05_truoc_gio_tin.jpg', T(25), cap='trước tin chỉ là phỏng đoán', capc='yellow', y=0.32, w=0.58),
    tx('3.654 – 3.701', T(25, 0, 0.6), y=0.52, c='yellow', size=92),
    tx('giá vẫn nằm giữa hai mốc', T(25, 1), y=0.6, size=38, upper=False),
]))
B.append(dict(**{'from': T(26)}, zoom=1.0, items=[
    ph('cp/vtc31/g05_hai_nga.jpg', T(26), cap='tối nay đi ngả nào?', capc='yellow', y=0.26, w=0.54),
    tx('VƯỢT 3.701 HAY QUAY LẠI 3.654?', T(26, 1), y=0.45, c='yellow', size=52, maxw=0.85),
    tx('ĐỂ LẠI Ý KIẾN BÊN DƯỚI', T(27), y=0.54, c='lime', size=46),
    tx('THỬ HAI LẦN CHƯA CHẮC LÀ ĐÁY', T(28), y=0.62, c='white', size=46, maxw=0.85),
    tx(DIS, T(28, 1), y=0.71, size=32, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
