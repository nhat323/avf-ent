"""vtc31 – "Vàng thủng 3.700: chạm 3.676 trước tuần dày tin" (tác vụ tự động, khung tối 14/12/2026, bài 1) – @financialnews88888.
Số liệu: Twelve Data XAU/USD M30 18:00 14/12, Reuters (85% FED tăng tháng 1), FxBrokerTrust (chỉ số USD > 105), Invezz (PPI 15/12, ECB/BoE 17/12, BoJ 18/12, đáy thứ Sáu 3.662),
Hội đồng Vàng Thế giới (NHTW mua 40 tấn tháng 10), VCB bán 26.180. Dùng: python3 vtc31_thung_3700.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc31/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('TỐI NAY · MỐC TÂM LÝ BỊ PHÁ', 0, y=0.13),
    tx('3.700', 0, y=0.22, c='yellow', size=130),
    ph(P + 'g01_thung_san.jpg', 0, cap='sàn tâm lý đã thủng', capc='red', y=0.42, w=0.56),
    tx('XUYÊN THỦNG', T(0, 1), y=0.61, c='red', size=90),
    tx('chiều 14/12', T(0, 1, 0.8), y=0.68, size=36, upper=False),
]))
B.append(dict(**{'from': T(1)}, trans='through', items=[
    chip('VÀNG GIAO NGAY · 17:30', T(1), y=0.13),
    tx('3.676', T(1, 1), y=0.24, c='red', size=140),
    tx('USD/ounce · đáy trong ngày', T(1, 1, 1.0), y=0.33, size=36, upper=False),
    tx('-73 USD', T(1, 2), y=0.43, c='red', size=96),
    tx('so với đỉnh 3.749 sáng nay', T(1, 2, 0.8), y=0.5, size=36, upper=False),
]))
B.append(dict(**{'from': T(2)}, items=[
    chip('TWELVE DATA · NẾN 18:00', T(2), y=0.13),
    tx('3.688', T(2, 1), y=0.24, c='yellow', size=140),
    tx('USD/ounce', T(2, 1, 1.0), y=0.32, size=36, upper=False),
    tx('-41 USD', T(2, 2), y=0.42, c='red', size=96),
    tx('-1,1%', T(2, 3), y=0.5, c='red', size=72),
    tx('so với giá đóng cửa tuần trước', T(2, 3, 0.6), y=0.56, size=34, upper=False),
    box('VÌ SAO KHÔNG GIỮ NỔI 3.700?', T(3), y=0.67, c='yellow', size=40),
]))
B.append(dict(**{'from': T(4)}, trans='through', items=[
    chip('THỨ NHẤT · FED', T(4), y=0.13),
    ph('cp/vtc23/g04_fed.jpg', T(4, 1), cap='kỳ vọng tăng lãi suất tiếp', capc='yellow', y=0.31, w=0.54),
    tx('85%', T(5, 1), y=0.5, c='red', size=130),
    tx('khả năng FED tăng tiếp tháng 1 · Reuters', T(5, 1, 1.0), y=0.58, size=32, upper=False, maxw=0.8),
    box('VÀNG KHÔNG TRẢ LÃI', T(6, 2), y=0.67, c='red'),
    ic('down', T(6, 2, 0.6), y=0.76, c='red', size=80, label='chi phí giữ vàng tăng', lc='red', lsize=32),
]))
B.append(dict(**{'from': T(7)}, trans='through', items=[
    chip('THỨ HAI · ĐỒNG USD', T(7), y=0.13),
    ph('cp/vtc25/g02_usd.jpg', T(7, 1), cap='đồng bạc xanh đứng vững', capc='lime', y=0.31, w=0.52),
    tx('> 105', T(8, 1), y=0.5, c='lime', size=120),
    tx('chỉ số USD · FxBrokerTrust', T(8, 1, 1.0), y=0.58, size=34, upper=False),
    ic('down', T(9, 1), y=0.69, c='red', size=80, label='vàng đắt hơn với người cầm tiền khác', lc='red', lsize=30),
]))
B.append(dict(**{'from': T(10)}, items=[
    chip('THỨ BA · TUẦN DÀY TIN', T(10), y=0.13),
    ph(P + 'g03_tuan_tin.jpg', T(10, 1), cap='lịch tin tuần này', capc='yellow', y=0.29, w=0.5),
    tx('PPI MỸ · 20:30 THỨ BA 15/12', T(11, 1), y=0.46, c='yellow', size=46, maxw=0.85),
    tx('ECB + BoE · THỨ NĂM 17/12', T(12, 1), y=0.53, c='lime', size=46, upper=False, maxw=0.85),
    tx('BoJ · THỨ SÁU 18/12', T(12, 2), y=0.6, c='lime', size=46, upper=False),
    tx('lịch theo Invezz', T(12, 2, 1.0), y=0.65, size=30, upper=False),
    box('TRƯỚC TIN LỚN → ĐỨNG NGOÀI / CHỐT LỜI', T(13, 1), y=0.73, c='red', size=34),
]))
B.append(dict(**{'from': T(14)}, trans='through', items=[
    chip('LỰC ĐỠ', T(14), y=0.13),
    ph('cp/vtc23/g05_kho_vang.jpg', T(15), cap='ngân hàng trung ương vẫn mua', capc='lime', y=0.31, w=0.54),
    tx('+40 TẤN', T(15, 1), y=0.5, c='lime', size=110),
    tx('mua ròng tháng 10 · Hội đồng Vàng Thế giới', T(15, 1, 1.0), y=0.58, size=32, upper=False, maxw=0.8),
    tx('THÁNG THỨ 7 LIÊN TIẾP', T(15, 2), y=0.66, c='yellow', size=50),
]))
B.append(dict(**{'from': T(16)}, trans='through', items=[
    chip('PHÉP TÍNH DỄ HIỂU', T(16), y=0.13),
    tx('3.749 → 3.688', T(17), y=0.23, c='white', size=80),
    tx('-61,5 USD/oz', T(17, 1), y=0.32, c='red', size=86),
    tx('× tỷ giá bán VCB 26.180', T(18), y=0.41, size=40, upper=False),
    tx('≈ 1,9 TRIỆU', T(18, 1), y=0.51, c='yellow', size=110),
    tx('mỗi lượng · chỉ trong một ngày', T(18, 2), y=0.59, size=34, upper=False),
]))
B.append(dict(**{'from': T(19)}, trans='through', items=[
    chip('KỸ THUẬT XAU/USD · 3 MỐC', T(19), y=0.12),
    tx('3.722', T(21), y=0.24, c='red', size=90),
    tx('kháng cự xa · vùng hồi sáng nay', T(21, 0, 0.8), y=0.3, size=32, upper=False),
    tx('3.705', T(20), y=0.4, c='red', size=90),
    tx('kháng cự gần · hỗ trợ cũ vừa bị phá', T(20, 0, 0.8), y=0.46, size=32, upper=False),
    tx('3.676', T(22), y=0.56, c='lime', size=90),
    tx('hỗ trợ gần · đáy 17:30', T(22, 0, 0.8), y=0.62, size=32, upper=False),
]))
B.append(dict(**{'from': T(23)}, items=[
    chip('QUAN ĐIỂM CÁ NHÂN', T(23), y=0.13),
    ic('up', T(23, 1), y=0.22, c='lime', size=80),
    tx('GIỮ 3.676 + LẤY LẠI 3.705', T(23, 1, 0.5), y=0.3, c='lime', size=54, maxw=0.85),
    tx('có thể chỉ là cú rũ trước tin', T(23, 2), y=0.36, size=36, upper=False),
    ic('down', T(24, 1), y=0.47, c='red', size=80),
    tx('ĐÓNG NẾN DƯỚI 3.676', T(24, 1, 0.4), y=0.55, c='red', size=60),
    tx('→ 3.662', T(24, 2), y=0.63, c='red', size=90),
    tx('đáy thứ Sáu tuần trước · Invezz', T(24, 3), y=0.7, size=32, upper=False),
]))
B.append(dict(**{'from': T(25)}, trans='through', items=[
    chip('CẦN CANH ĐÊM NAY', T(25), y=0.13),
    ph(P + 'g04_phien_my.jpg', T(25), cap='khi phiên Mỹ mở cửa', capc='lime', y=0.31, w=0.56),
    tx('3.700', T(25, 1, 1.5), y=0.5, c='yellow', size=120),
    tx('phản ứng của giá quanh mốc này', T(25, 1, 2.3), y=0.58, size=36, upper=False),
]))
B.append(dict(**{'from': T(26)}, zoom=1.0, items=[
    ph('cp/vtc29/g05_ky_luat.jpg', T(26), cap='chuẩn bị cho cả hai kịch bản', capc='yellow', y=0.26, w=0.54),
    tx('BẬT LẠI 3.700 HAY TRƯỢT VỀ 3.662?', T(26, 1), y=0.45, c='yellow', size=50, maxw=0.85),
    tx('ĐỂ LẠI Ý KIẾN BÊN DƯỚI', T(27), y=0.54, c='lime', size=46),
    tx('CHUẨN BỊ TRƯỚC CẢ HAI KỊCH BẢN', T(28, 1), y=0.62, c='white', size=46, maxw=0.85),
    tx(DIS, T(28, 1, 1.2), y=0.71, size=32, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
