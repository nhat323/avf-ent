"""vtc35 – "Một bản tin, hai kịch bản vàng cách nhau 250 USD" (tác vụ tự động, khung tối 15/12/2026, bài 1) – @financialnews88888.
Số liệu: Twelve Data XAU/USD M30 18:00 15/12 (3.700; từ trưa 3.692–3.712); Reuters qua Business Recorder (kịch bản 3.800/3.550); CNBC
(lợi suất 10 năm 4,8631%, 2 năm 4,7253%, FedWatch 85%, PPI dự báo -0,2%, kỳ trước +0,3%); Hội đồng Vàng Thế giới (ETF tháng 11 -1,6 tỷ USD, từ đầu năm +40 tỷ);
VCB bán 26.240. Dùng: python3 vtc35_hai_kich_ban_250_usd.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc35/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('MỘT BẢN TIN · HAI NGẢ', 0, y=0.13),
    ph(P + 'g01_hai_cua.jpg', 0, cap='vàng trước giờ ra tin', capc='yellow', y=0.31, w=0.58),
    tx('CÁCH NHAU 250 USD', 0, y=0.49, c='yellow', size=64),
    tx('SỐ LIỆU NHẸ', T(1, 1), x=0.27, y=0.57, size=38),
    tx('3.800', T(1, 2, 0.9), x=0.27, y=0.63, c='lime', size=104),
    tx('SỐ LIỆU NÓNG', T(1, 3), x=0.73, y=0.57, size=38),
    tx('3.550', T(1, 4, 0.9), x=0.73, y=0.63, c='red', size=104),
    tx('kịch bản của chuyên gia · theo Reuters', T(1, 4, 1.6), y=0.71, size=34, upper=False),
]))
B.append(dict(**{'from': T(2)}, trans='through', items=[
    chip('HƠN 18 GIỜ · TWELVE DATA', T(2), y=0.13),
    tx('3.700', T(2, 2), y=0.26, c='yellow', size=150),
    tx('USD/ounce · đứng ở khoảng giữa', T(2, 3), y=0.35, size=38, upper=False),
    box('VÌ SAO GIÁ ĐỨNG YÊN?', T(3), y=0.47, c='yellow', size=46),
    tx('THỨ NHẤT', T(4), y=0.58, c='lime', size=56),
    tx('bên mua và bên bán chờ nhau', T(4, 1), y=0.65, size=42, upper=False),
]))
B.append(dict(**{'from': T(5)}, items=[
    chip('THỨ NHẤT · GIÁ BỊ NÉN', T(5), y=0.13),
    ph(P + 'g02_nen_lo_xo.jpg', T(5), cap='từ 11:30 đến hơn 18:00', capc='yellow', y=0.31, w=0.52),
    tx('3.692 – 3.712', T(5, 1, 0.8), y=0.48, c='yellow', size=92),
    tx('BIÊN ĐỘ 20 USD', T(5, 2), y=0.55, c='lime', size=50),
    tx('tối qua: 3.717 → 3.654', T(6, 1), y=0.62, size=42, upper=False),
    tx('RƠI HƠN 60 USD', T(6, 2), y=0.675, c='red', size=50),
    tx('càng nén chặt, cú bật có thể càng mạnh', T(7), y=0.735, size=34, upper=False),
]))
B.append(dict(**{'from': T(8)}, trans='through', items=[
    chip('THỨ HAI · LỢI SUẤT MỸ', T(8), y=0.13),
    ph(P + 'g03_trai_phieu.jpg', T(8, 1), cap='trái phiếu trả lãi', capc='yellow', y=0.31, w=0.52),
    tx('KỲ HẠN 10 NĂM', T(9), x=0.27, y=0.48, size=36),
    tx('4,86%', T(9, 0, 1.0), x=0.27, y=0.54, c='red', size=92),
    tx('KỲ HẠN 2 NĂM', T(9, 1), x=0.73, y=0.48, size=36),
    tx('4,73%', T(9, 1, 1.0), x=0.73, y=0.54, c='red', size=92),
    box('VÀNG KHÔNG TRẢ LÃI', T(10), y=0.66, c='yellow', size=42),
]))
B.append(dict(**{'from': T(11)}, items=[
    chip('CME FEDWATCH', T(11), y=0.13),
    ph('cp/vtc23/g04_fed.jpg', T(11), cap='cuộc họp tháng 1', capc='yellow', y=0.32, w=0.54),
    tx('85%', T(11, 0, 1.7), y=0.53, c='red', size=160),
    tx('KHẢ NĂNG FED TĂNG TIẾP LÃI SUẤT', T(11, 0, 2.6), y=0.63, size=44, maxw=0.88),
]))
B.append(dict(**{'from': T(12)}, trans='through', items=[
    chip('THỨ BA · DÒNG TIỀN', T(12), y=0.13),
    ph(P + 'g04_dong_tien.jpg', T(12, 1), cap='quỹ ETF vàng toàn cầu', capc='yellow', y=0.31, w=0.52),
    tx('THÁNG 11', T(13, 1), x=0.27, y=0.48, size=38),
    tx('-1,6 TỶ', T(13, 1, 2.2), x=0.27, y=0.54, c='red', size=76),
    tx('sau 4 tháng hút tiền', T(13, 2), x=0.27, y=0.605, size=32, upper=False, maxw=0.4),
    tx('TỪ ĐẦU NĂM', T(14), x=0.73, y=0.48, size=38),
    tx('+40 TỶ', T(14, 1, 0.8), x=0.73, y=0.54, c='lime', size=76),
    tx('tỷ USD · Hội đồng Vàng Thế giới', T(14, 1, 1.4), y=0.665, size=32, upper=False),
    box('BỚT HÀO HỨNG · CHƯA QUAY LƯNG', T(14, 2), y=0.725, c='yellow', size=34),
]))
B.append(dict(**{'from': T(15)}, trans='through', items=[
    chip('PHÉP TÍNH DỄ HIỂU', T(15), y=0.13),
    tx('3.700 → 3.800', T(16), y=0.22, c='lime', size=72),
    tx('+100 USD ≈ 3,2 TRIỆU', T(16, 1), y=0.3, c='lime', size=68),
    tx('3.700 → 3.550', T(17), y=0.42, c='red', size=72),
    tx('-150 USD ≈ 4,7 TRIỆU', T(17, 1), y=0.5, c='red', size=68),
    tx('đồng mỗi lượng · tỷ giá bán VCB 26.240', T(17, 1, 1.2), y=0.57, size=34, upper=False),
    box('PHÍA GIẢM RỘNG GẤP RƯỠI', T(18, 1), y=0.67, c='yellow', size=42),
]))
B.append(dict(**{'from': T(19)}, items=[
    chip('PPI MỸ THÁNG 11', T(19), y=0.13),
    tx('20:30 TỐI NAY', T(19), y=0.22, c='yellow', size=88),
    ph('cp/vtc33/g03_nha_may.jpg', T(19, 1), cap='chỉ số giá sản xuất', capc='yellow', y=0.39, w=0.52),
    tx('DỰ BÁO', T(19, 2), x=0.27, y=0.56, size=36),
    tx('-0,2%', T(19, 2, 0.6), x=0.27, y=0.625, c='lime', size=92),
    tx('KỲ TRƯỚC', T(19, 3), x=0.73, y=0.56, size=36),
    tx('+0,3%', T(19, 3, 0.6), x=0.73, y=0.625, c='red', size=92),
]))
B.append(dict(**{'from': T(20)}, trans='through', items=[
    chip('QUAN ĐIỂM CÁ NHÂN', T(20), y=0.13),
    ic('up', T(20, 1), y=0.21, c='lime', size=76),
    tx('PPI THẤP + ĐÓNG TRÊN 3.712', T(20, 1, 0.6), y=0.285, c='lime', size=48, maxw=0.9),
    tx('→ 3.717 → 3.749', T(20, 2), y=0.36, c='lime', size=72),
    ic('down', T(21), y=0.48, c='red', size=76),
    tx('PPI CAO + MẤT 3.692', T(21, 1), y=0.555, c='red', size=48, maxw=0.9),
    tx('→ 3.654', T(21, 2), y=0.63, c='red', size=72),
]))
B.append(dict(**{'from': T(22)}, items=[
    chip('GIỮ CÁI ĐẦU LẠNH', T(22), y=0.13),
    ph(P + 'g05_binh_tinh.jpg', T(22), cap='chờ nến đóng đã', capc='lime', y=0.32, w=0.58),
    tx('KỊCH BẢN ≠ ĐIỂM ĐẾN', T(22, 0, 1.2), y=0.51, c='yellow', size=64),
    tx('PHÚT ĐẦU DỄ QUÉT HAI CHIỀU', T(23, 1), y=0.6, c='red', size=46, maxw=0.88),
]))
B.append(dict(**{'from': T(24)}, zoom=1.0, items=[
    ph(P + 'g01_hai_cua.jpg', T(24), cap='tối nay cửa nào?', capc='yellow', y=0.26, w=0.54),
    tx('3.800 HAY 3.550?', T(24, 1), y=0.44, c='yellow', size=84, maxw=0.88),
    tx('ĐỂ LẠI Ý KIẾN BÊN DƯỚI', T(25), y=0.53, c='lime', size=46),
    tx('GIỮ ĐƯỢC BÌNH TĨNH MỚI LÀ LỢI THẾ', T(26), y=0.61, c='white', size=44, maxw=0.85),
    tx(DIS, T(26, 1), y=0.71, size=32, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
