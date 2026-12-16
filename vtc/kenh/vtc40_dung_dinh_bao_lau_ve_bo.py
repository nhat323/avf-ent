"""vtc40 – "Mua vàng đúng đỉnh, bao lâu mới về bờ?" (tác vụ tự động, khung tối 16/12/2026, bài 2, kiểu CD nhóm 6) – @firefighter88888.
Nguồn: đỉnh SJC 191,3 triệu ngày 29/1/2026 (VietnamFinance, Nhà đầu tư); lịch sử giá vàng 1980/2011/2020 (meltvalue.com, Gainesville Coins);
SJC 131,5/135,5 (CafeF 14h 16/12); XAU 3.649 (Twelve Data 18:00), VCB bán 26.260 -> chênh 20 triệu.
Dùng: python3 vtc40_dung_dinh_bao_lau_ve_bo.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc40/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('CÂU HỎI ĐAU NHẤT', 0, y=0.13),
    ph(P + 'g01_dinh_nui.jpg', 0, cap='mua vàng đúng đỉnh', capc='yellow', y=0.32, w=0.5),
    tx('BAO LÂU MỚI VỀ BỜ?', 0, y=0.515, c='yellow', size=64, maxw=0.9),
    tx('28 NĂM', T(1, 0, 1.2), x=0.29, y=0.62, c='red', size=72),
    tx('GẦN 9 NĂM', T(1, 1, 0.5), x=0.71, y=0.62, c='red', size=72),
    tx('lịch sử từng ghi nhận', T(1, 0, 0.3), y=0.7, size=38, upper=False),
]))
B.append(dict(**{'from': T(2)}, trans='through', items=[
    chip('ĐỈNH GẦN NHẤT · 29/1/2026', T(2), y=0.13, size=44),
    tx('SJC BÁN RA', T(3), x=0.27, y=0.21, size=38),
    tx('191,3', T(3, 0, 1.0), x=0.27, y=0.275, c='yellow', size=100),
    tx('THẾ GIỚI', T(3, 1), x=0.73, y=0.21, size=38),
    tx('5.600', T(3, 1, 0.6), x=0.73, y=0.275, c='yellow', size=100),
    tx('triệu đồng/lượng', T(3, 0, 1.4), x=0.27, y=0.335, size=32, upper=False),
    tx('USD/ounce (gần chạm)', T(3, 1, 1.0), x=0.73, y=0.335, size=32, upper=False),
    chip('CHIỀU NAY 16/12', T(4), y=0.43, size=40),
    tx('SJC MUA VÀO', T(4, 1), x=0.27, y=0.51, size=38),
    tx('131,5', T(4, 1, 0.8), x=0.27, y=0.575, c='lime', size=100),
    tx('SJC BÁN RA', T(4, 2), x=0.73, y=0.51, size=38),
    tx('135,5', T(4, 2, 0.5), x=0.73, y=0.575, c='lime', size=100),
    tx('triệu đồng/lượng · CafeF', T(4, 2, 1.0), y=0.65, size=34, upper=False),
]))
B.append(dict(**{'from': T(5)}, items=[
    chip('MUA ĐỈNH, BÁN BÂY GIỜ', T(5), y=0.13, size=44),
    ph('cp/vtc32/g02_bang_gia.jpg', T(5), cap='191,3 mua · 131,5 bán lại', capc='yellow', y=0.31, w=0.54),
    tx('LỖ MỖI LƯỢNG', T(5, 1), y=0.48, size=42),
    tx('59,8 TRIỆU', T(5, 1, 0.7), y=0.56, c='red', size=120, maxw=0.92),
    tx('MUỐN VỀ BỜ PHẢI TĂNG HƠN', T(6), y=0.65, size=40, maxw=0.9),
    tx('45%', T(6, 1, 1.0), y=0.72, c='yellow', size=100),
]))
B.append(dict(**{'from': T(7)}, trans='through', items=[
    chip('LẦN 1 · NĂM 1980', T(7), y=0.13),
    ph(P + 'g03_nam_1980.jpg', T(7), cap='ngày xưa chờ bao lâu?', capc='yellow', y=0.31, w=0.56),
    tx('35 → 850 USD', T(9), y=0.49, c='lime', size=84, maxw=0.9),
    tx('chưa đầy 10 năm', T(9, 0, 2.0), y=0.545, size=38, upper=False),
    tx('ĐỈNH 1980 → THÁNG 1/2008', T(10), y=0.615, size=42, maxw=0.9),
    tx('28 NĂM', T(10, 1), y=0.695, c='red', size=120),
]))
B.append(dict(**{'from': T(11)}, items=[
    chip('LẦN 2 · NĂM 2011', T(11), y=0.13),
    ph(P + 'g02_cho_doi.jpg', T(11), cap='chờ ngày về bờ', capc='yellow', y=0.31, w=0.56),
    tx('ĐỈNH HƠN 1.900 USD', T(12), y=0.48, size=48),
    tx('RƠI GẦN 45%', T(12, 1), y=0.55, c='red', size=80),
    tx('THÁNG 7/2020 MỚI QUAY LẠI', T(13), y=0.62, size=42, maxw=0.9),
    tx('GẦN 9 NĂM', T(13, 1, 0.3), y=0.695, c='red', size=100),
]))
B.append(dict(**{'from': T(14)}, trans='through', items=[
    chip('LẦN 3 · ĐỈNH 8/2020', T(14), y=0.13),
    tx('HƠN 3 NĂM', T(15, 1), y=0.23, c='lime', size=110),
    tx('lần về bờ nhanh hơn', T(15, 1, 0.6), y=0.295, size=40, upper=False),
    tx('1980', T(15), x=0.2, y=0.42, size=56),
    tx('28 NĂM', T(15), x=0.65, y=0.42, c='red', size=72),
    tx('2011', T(15, 0, 0.3), x=0.2, y=0.52, size=56),
    tx('GẦN 9 NĂM', T(15, 0, 0.3), x=0.65, y=0.52, c='red', size=72),
    tx('2020', T(15, 1), x=0.2, y=0.62, size=56),
    tx('HƠN 3 NĂM', T(15, 1), x=0.65, y=0.62, c='lime', size=72),
]))
B.append(dict(**{'from': T(16)}, items=[
    chip('NGHỊCH LÝ', T(16), y=0.13),
    ph('cp/vtc31/g05_hai_nga.jpg', T(16), cap='cùng là vàng, hai kết cục', capc='yellow', y=0.31, w=0.56),
    tx('TÍCH SẢN', T(16, 2), x=0.27, y=0.5, c='lime', size=68, maxw=0.44),
    tx('ĐU ĐỈNH', T(16, 3), x=0.73, y=0.5, c='red', size=68, maxw=0.44),
    tx('KHÁC NHAU Ở', T(17), y=0.6, size=44),
    tx('CÁCH XUỐNG TIỀN', T(17, 1), y=0.67, c='yellow', size=72, maxw=0.9),
]))
B.append(dict(**{'from': T(18)}, trans='through', items=[
    chip('HAI KỊCH BẢN', T(18), y=0.13),
    ph(P + 'g04_mua_rai.jpg', T(18), y=0.25, w=0.4),
    tx('CHIA NHỎ, MUA RẢI NHIỀU NĂM', T(18, 1), y=0.355, c='lime', size=44, maxw=0.9),
    tx('đỉnh chỉ là một lần mua trong nhiều lần', T(18, 3), y=0.405, size=36, upper=False, maxw=0.9),
    ph(P + 'g05_don_het.jpg', T(19), y=0.545, w=0.4),
    tx('FOMO, DỒN HẾT MỘT NGÀY', T(19, 1), y=0.66, c='red', size=44, maxw=0.9),
    tx('cần tiền sớm là dễ phải bán lỗ', T(19, 3), y=0.71, size=36, upper=False, maxw=0.9),
]))
B.append(dict(**{'from': T(20)}, items=[
    chip('HAI KHOẢN PHẢI NHÌN', T(20), y=0.13),
    ph('cp/vtc24/g03_vang_mieng.jpg', T(20), cap='mua SJC hôm nay', capc='yellow', y=0.3, w=0.52),
    tx('CAO HƠN THẾ GIỚI', T(21), y=0.465, size=42),
    tx('20 TRIỆU', T(21, 0, 1.2), y=0.54, c='red', size=110),
    tx('KHOẢNG MUA – BÁN', T(22), y=0.63, size=42),
    tx('4 TRIỆU', T(22, 0, 0.8), y=0.7, c='yellow', size=100),
]))
B.append(dict(**{'from': T(23)}, trans='through', items=[
    chip('GÓC NHÌN CÁ NHÂN', T(23), y=0.13),
    ph('cp/vtc37/g05_chia_von.jpg', T(23), cap='không ai biết chắc bao lâu', capc='yellow', y=0.31, w=0.56),
    ic('check', T(24, 1), x=0.14, y=0.49, c='lime', size=56),
    tx('CHỈ DÙNG TIỀN NHÀN RỖI', T(24, 1), x=0.55, y=0.49, c='lime', size=44, maxw=0.74),
    ic('check', T(24, 2), x=0.14, y=0.56, c='lime', size=56),
    tx('CHIA NHỎ VỐN', T(24, 2), x=0.55, y=0.56, c='lime', size=44, maxw=0.74),
    ic('x', T(24, 3), x=0.14, y=0.63, c='red', size=56),
    tx('KHÔNG VAY ĐỂ MUA', T(24, 3), x=0.55, y=0.63, c='red', size=44, maxw=0.74),
    ic('check', T(24, 4), x=0.14, y=0.7, c='lime', size=56),
    tx('GIỮ LẠI TIỀN DỰ PHÒNG', T(24, 4), x=0.55, y=0.7, c='lime', size=44, maxw=0.74),
]))
B.append(dict(**{'from': T(25)}, zoom=1.0, items=[
    ph(P + 'g02_cho_doi.jpg', T(25), cap='đang giữ vàng giá cao?', capc='yellow', y=0.27, w=0.54),
    tx('CHỜ VỀ BỜ', T(25, 1), y=0.45, c='lime', size=76),
    tx('HAY GIẢM BỚT KHI HỒI?', T(25, 2), y=0.53, c='red', size=56, maxw=0.9),
    tx('ĐỂ LẠI BÌNH LUẬN NHÉ', T(26), y=0.61, c='yellow', size=46),
    tx(DIS, T(27), y=0.7, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
