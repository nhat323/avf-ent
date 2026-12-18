"""vtc46 – "Đắt hơn thế giới 19,5 triệu, vì sao người Việt vẫn mua vàng?" (tác vụ tự động, khung trưa 18/12/2026, bài 2, kiểu CD nhóm 6) – @firefighter88888.
Số liệu: SJC 132/136 +0,5 (Báo Lâm Đồng 10:22), nhẫn SJC 131,8/135,8 (Thanh Niên), VCB bán 26.290 (VOV 9:26), XAU 3.675 (Twelve Data nến 11:00)
-> quy đổi 116,5, chênh 19,5, khoảng mua–bán 4 = ~126 USD; đỉnh SJC 191,3 (29/1/2026) -> lỗ 59,3; mốc lịch sử từ kỹ năng CD (1985, 1986, 2021–2022, WGC ~15%).
Dùng: python3 vtc46_dat_hon_19_trieu_van_mua.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc46/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('TRƯA 18/12 · VÌ SAO?', 0, y=0.13),
    ph(P + 'g01_tiem_vang.jpg', 0, cap='vẫn đi mua vàng', capc='yellow', y=0.31, w=0.6),
    tx('ĐẮT HƠN THẾ GIỚI', 0.3, y=0.48, size=56, maxw=0.9),
    tx('19,5 TRIỆU', T(0, 0, 1.4), y=0.565, c='red', size=120, maxw=0.92),
    tx('VÌ SAO NGƯỜI VIỆT VẪN MUA?', T(0, 1), y=0.66, c='yellow', size=48, maxw=0.9),
]))
B.append(dict(**{'from': T(1)}, trans='through', items=[
    chip('SÁNG NAY · SJC', T(1), y=0.13),
    tx('THẾ GIỚI TRẢ LẠI GẦN HẾT', T(1), y=0.21, c='red', size=44, maxw=0.9),
    tx('SJC VẪN +500 NGHÌN', T(1, 1), y=0.27, c='lime', size=52, maxw=0.9),
    tx('MUA VÀO', T(2), x=0.27, y=0.35, size=36),
    tx('132', T(2, 0, 1.0), x=0.27, y=0.415, c='lime', size=100),
    tx('BÁN RA', T(2, 1), x=0.73, y=0.35, size=36),
    tx('136', T(2, 1, 0.6), x=0.73, y=0.415, c='yellow', size=100),
    tx('NHẪN TRƠN SJC 131,8 / 135,8', T(2, 2), y=0.5, size=42, maxw=0.9),
    tx('THẾ GIỚI QUY ĐỔI', T(3, 1), y=0.575, size=38),
    tx('~116,5 TRIỆU', T(3, 1, 0.8), y=0.64, c='yellow', size=76),
    tx('tỷ giá Vietcombank 26.290 · XAU 3.675', T(3), y=0.7, size=30, upper=False),
]))
B.append(dict(**{'from': T(4)}, items=[
    chip('MUA 1 LƯỢNG VÀNG MIẾNG', T(4), y=0.13),
    ph('cp/vtc32/g01_hoa_von.jpg', T(4), cap='trả đắt hơn bao nhiêu?', capc='red', y=0.31, w=0.56),
    tx('ĐẮT HƠN THẾ GIỚI', T(4, 1), y=0.48, size=44),
    tx('19,5 TRIỆU', T(4, 1, 1.6), y=0.55, c='red', size=100),
    tx('MUA XONG BÁN NGAY', T(5), y=0.63, size=44),
    box('MẤT LUÔN 4 TRIỆU', T(5, 1), y=0.7, c='red', size=52),
]))
B.append(dict(**{'from': T(6)}, trans='through', items=[
    chip('THỨ NHẤT · KÝ ỨC', T(6), y=0.13),
    ph(P + 'g02_tien_cu.jpg', T(7), cap='thế hệ cha mẹ mình', capc='yellow', y=0.31, w=0.58),
    tx('VÀNG VẪN LÀ THỨ ĐƯỢC TIN NHẤT', T(6), y=0.49, size=40, maxw=0.9),
    tx('1985 · ĐỔI TIỀN', T(8, 0, 1.5), y=0.56, c='yellow', size=60),
    tx('1986 · LẠM PHÁT BA CON SỐ', T(8, 1, 1.2), y=0.625, c='red', size=52, maxw=0.92),
    tx('GIỮ VÀNG = GIỮ ĐƯỢC CỦA', T(9, 1), y=0.7, c='lime', size=50, maxw=0.9),
]))
B.append(dict(**{'from': T(10)}, items=[
    chip('THỨ HAI · CẦM TRONG TAY', T(10), y=0.13),
    ph(P + 'g03_cuoi_hoi.jpg', T(10), cap='của để dành', capc='yellow', y=0.31, w=0.56),
    tx('KHÔNG CẦN HIỂU CỔ PHIẾU', T(11), y=0.49, size=44, maxw=0.9),
    tx('CƯỚI HỎI', T(11, 1), x=0.2, y=0.57, c='yellow', size=44),
    tx('LÀM NHÀ', T(11, 2), x=0.5, y=0.57, c='yellow', size=44),
    tx('ỐM ĐAU', T(11, 3), x=0.8, y=0.57, c='yellow', size=44),
    box('ĐỀU QUY RA VÀNG', T(11, 3, 0.8), y=0.65, c='lime', size=48),
]))
B.append(dict(**{'from': T(12)}, trans='through', items=[
    chip('THỨ BA · BÀI HỌC GẦN ĐÂY', T(12), y=0.13),
    ph(P + 'g04_ba_the_he.jpg', T(12), cap='truyền cho con cháu', capc='yellow', y=0.31, w=0.56),
    tx('2021 – 2022', T(13), y=0.48, size=48),
    tx('50 – 60 TRIỆU', T(13, 2, 0.5), y=0.55, c='lime', size=88),
    ic('up', T(13, 3), y=0.625, c='yellow', size=56),
    tx('CÓ LÚC GẦN 190 TRIỆU', T(13, 3, 0.4), y=0.695, c='yellow', size=60, maxw=0.9),
]))
B.append(dict(**{'from': T(14)}, items=[
    chip('MẶT CÒN LẠI', T(14), y=0.13),
    ph('cp/vtc40/g01_dinh_nui.jpg', T(14), cap='người mua đúng đỉnh', capc='red', y=0.3, w=0.54),
    tx('LẠM PHÁT CHỈ GIẢI THÍCH ~15%', T(15, 1), y=0.46, size=40, maxw=0.9),
    tx('LÃI SUẤT THỰC + NIỀM TIN TIỀN TỆ', T(15, 2), y=0.52, c='yellow', size=38, maxw=0.9),
    tx('Hội đồng Vàng Thế giới', T(15, 2, 1.5), y=0.565, size=30, upper=False),
    tx('ĐỈNH SJC 191,3 → MUA VÀO 132', T(16), y=0.63, size=40, maxw=0.9),
    tx('LỖ 59,3 TRIỆU', T(16, 1, 1.5), y=0.7, c='red', size=84),
]))
B.append(dict(**{'from': T(17)}, trans='through', items=[
    chip('BẢN CHẤT CỦA VÀNG', T(17), y=0.13),
    ph(P + 'g05_hai_dia_gia.jpg', T(17), cap='không làm giàu nhanh', capc='yellow', y=0.3, w=0.56),
    ic('down', T(18), y=0.45, c='red', size=60),
    tx('CHÊNH 19,5 THU HẸP', T(18, 1), y=0.51, c='red', size=48, maxw=0.9),
    tx('THẾ GIỚI ĐỨNG YÊN VẪN LỖ', T(18, 2), y=0.565, size=40, maxw=0.9),
    ic('up', T(19), y=0.63, c='lime', size=60),
    tx('CHÊNH GIỮ NGUYÊN', T(19, 1), y=0.69, c='lime', size=48, maxw=0.9),
    tx('THẾ GIỚI +126 ĐÔ MỚI HÒA 4 TRIỆU', T(19, 3), y=0.745, size=38, maxw=0.92),
]))
B.append(dict(**{'from': T(20)}, items=[
    chip('GÓC NHÌN CÁ NHÂN', T(20), y=0.13),
    ph('cp/vtc38/g02_hai_nhan.jpg', T(20), cap='tích sản đúng cách', capc='lime', y=0.3, w=0.5),
    ic('check', T(21), x=0.14, y=0.47, c='lime', size=56),
    tx('CHỈ TIỀN NHÀN RỖI', T(21), x=0.55, y=0.47, c='lime', size=42, maxw=0.74),
    ic('x', T(21, 1), x=0.14, y=0.535, c='red', size=56),
    tx('KHÔNG VAY', T(21, 1), x=0.55, y=0.535, c='red', size=42, maxw=0.74),
    ic('check', T(21, 2), x=0.14, y=0.6, c='lime', size=56),
    tx('CHIA NHỎ VỐN, MUA DẦN', T(21, 2), x=0.55, y=0.6, c='lime', size=42, maxw=0.74),
    ic('check', T(21, 3), x=0.14, y=0.665, c='lime', size=56),
    tx('GIỮ LẠI TIỀN MẶT', T(21, 3), x=0.55, y=0.665, c='lime', size=42, maxw=0.74),
    ic('x', T(21, 4), x=0.14, y=0.73, c='red', size=56),
    tx('ĐỪNG BÁN THÁO HOẢNG LOẠN', T(21, 4), x=0.55, y=0.73, c='red', size=42, maxw=0.74),
]))
B.append(dict(**{'from': T(22)}, trans='through', zoom=1.0, items=[
    ph(P + 'g04_ba_the_he.jpg', T(22), cap='cô chú anh chị chọn gì?', capc='yellow', y=0.27, w=0.56),
    tx('NIỀM TIN THẾ HỆ TRƯỚC', T(22, 0, 0.5), y=0.45, c='yellow', size=56, maxw=0.9),
    tx('HAY BÀI TOÁN LỢI NHUẬN?', T(22, 1), y=0.53, c='lime', size=54, maxw=0.9),
    tx('ĐỂ LẠI BÌNH LUẬN NHÉ', T(23), y=0.61, size=46),
    tx(DIS, T(23, 0, 0.6), y=0.7, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
