"""vtc41 – "Vàng rơi về 3.614 rồi bật 67 USD: đã là đáy chưa?" (tác vụ tự động, khung trưa 17/12/2026, bài 1, kiểu CD nhóm 2) – @financialnews88888.
Số liệu: Twelve Data XAU/USD M30 (đáy 3.613,89 nến 23:30 16/12, 3.680,87 nến 11:00 17/12); SJC 131,5/135,5 (CafeF); VCB bán 26.270 (VOV) -> chênh 18,9;
bán lẻ lõi Mỹ +0,7% vs 0,4%, mốc 3.690-3.700/3.740/3.565-3.582 (Mitrade); 3.640 (FinScans); đáy từ 2/12 + FedWatch 83% (Reuters); BoE 19:00, ECB 20:15 (Pomegra).
Dùng: python3 vtc41_day_3614_bat_67_usd.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc41/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('BIẾN LỚN · TRƯA 17/12', 0, y=0.13),
    ph(P + 'g01_day.jpg', 0, cap='đáy của vàng ở đâu?', capc='yellow', y=0.32, w=0.56),
    tx('VÀNG RƠI VỀ 3.614', 0, y=0.505, c='red', size=70, maxw=0.9),
    tx('+67 USD', T(1, 1, 0.4), y=0.6, c='lime', size=140),
    tx('ĐÃ LÀ ĐÁY CHƯA?', T(2), y=0.7, c='yellow', size=64, maxw=0.9),
]))
B.append(dict(**{'from': T(3)}, trans='through', items=[
    chip('XAU/USD · TWELVE DATA', T(3), y=0.13),
    ph(P + 'g03_bat_len.jpg', T(3), cap='rơi rồi bật lại', capc='yellow', y=0.31, w=0.54),
    tx('GẦN NỬA ĐÊM QUA', T(3), x=0.27, y=0.49, size=38, maxw=0.44),
    tx('3.614', T(3, 1, 0.8), x=0.27, y=0.555, c='red', size=110),
    tx('thấp nhất từ 2/12', T(3, 2), x=0.27, y=0.62, size=36, upper=False),
    tx('HƠN 11 GIỜ TRƯA', T(4), x=0.73, y=0.49, size=38, maxw=0.44),
    tx('3.681', T(4, 1, 0.6), x=0.73, y=0.555, c='lime', size=110),
    tx('USD/ounce', T(4, 1, 1.4), x=0.73, y=0.62, size=36, upper=False),
]))
B.append(dict(**{'from': T(5)}, items=[
    chip('TRONG NƯỚC · SJC SÁNG NAY', T(5), y=0.13, size=44),
    ph('cp/vtc24/g03_vang_mieng.jpg', T(5), cap='vàng miếng SJC', capc='yellow', y=0.3, w=0.52),
    tx('MUA VÀO', T(5, 1, 0.3), x=0.27, y=0.465, size=38),
    tx('131,5', T(5, 1, 1.1), x=0.27, y=0.53, c='lime', size=96),
    tx('BÁN RA', T(5, 2), x=0.73, y=0.465, size=38),
    tx('135,5', T(5, 2, 0.5), x=0.73, y=0.53, c='yellow', size=96),
    tx('triệu đồng/lượng · không đổi so với hôm qua', T(5, 3), y=0.595, size=34, upper=False, maxw=0.9),
    box('CAO HƠN THẾ GIỚI 18,9 TRIỆU', T(6, 1), y=0.67, c='red', size=40),
    tx('quy đổi tỷ giá bán Vietcombank 26.270', T(6, 1, 1.0), y=0.73, size=32, upper=False),
]))
B.append(dict(**{'from': T(7)}, trans='through', items=[
    chip('THỨ NHẤT · BÁN LẺ MỸ', T(7), y=0.13),
    ph(P + 'g02_ban_le.jpg', T(7), cap='người Mỹ vẫn mạnh tay', capc='yellow', y=0.31, w=0.52),
    tx('THỰC TẾ', T(9), x=0.27, y=0.485, size=38),
    tx('+0,7%', T(9, 2, 0.2), x=0.27, y=0.55, c='red', size=100),
    tx('DỰ BÁO', T(9, 3), x=0.73, y=0.485, size=38),
    tx('+0,4%', T(9, 3, 0.6), x=0.73, y=0.55, size=100),
    tx('tháng 11, không tính ô tô và xăng', T(9, 1), y=0.62, size=36, upper=False, maxw=0.9),
    box('FED CÀNG CÓ LÝ DO TĂNG', T(10, 1), y=0.69, c='red', size=42),
]))
B.append(dict(**{'from': T(11)}, items=[
    chip('THỨ HAI · ĐÔ LA + LÃI SUẤT', T(11), y=0.13, size=44),
    ph('cp/vtc39/g02_do_la.jpg', T(11), cap='đô la cao nhất 21 tháng', capc='yellow', y=0.31, w=0.5),
    tx('83%', T(12, 1, 0.7), y=0.515, c='red', size=170),
    tx('KHẢ NĂNG FED TĂNG THÁNG 1', T(12, 1, 1.8), y=0.61, size=42, maxw=0.9),
    tx('CME FedWatch, theo Reuters', T(12, 1, 2.2), y=0.655, size=34, upper=False),
    box('LÃI CAO · VÀNG BỊ BÁN', T(13, 1), y=0.72, c='yellow', size=40),
]))
B.append(dict(**{'from': T(14)}, trans='through', items=[
    chip('CHỖ NHIỀU NGƯỜI NHẦM', T(14), y=0.13),
    ph(P + 'g05_bang_nut.jpg', T(14), cap='phải thử mới biết chắc', capc='yellow', y=0.31, w=0.56),
    ic('x', T(15), x=0.14, y=0.51, c='red', size=60),
    tx('BẬT 67 USD CHƯA PHẢI ĐÁY', T(15), x=0.56, y=0.51, c='red', size=46, maxw=0.74),
    ic('check', T(16, 1), x=0.14, y=0.61, c='lime', size=60),
    tx('QUAY LẠI MÀ KHÔNG THỦNG', T(16, 1), x=0.56, y=0.61, c='lime', size=46, maxw=0.74),
    tx('lúc đó đáy mới được xác nhận', T(16, 1, 1.0), y=0.69, size=38, upper=False, maxw=0.9),
]))
B.append(dict(**{'from': T(17)}, items=[
    chip('HAI KỊCH BẢN', T(17), y=0.13),
    ic('up', T(18), y=0.21, c='lime', size=76),
    tx('GIỮ 3.640 + VƯỢT 3.690 – 3.700', T(18, 1), y=0.285, c='lime', size=44, maxw=0.9),
    tx('HỒI TIẾP LÊN 3.740', T(18, 3, 0.5), y=0.36, c='lime', size=72, maxw=0.9),
    ic('down', T(19), y=0.48, c='red', size=76),
    tx('THỦNG LẠI 3.614', T(19, 1), y=0.555, c='red', size=50, maxw=0.9),
    tx('CANH 3.565 – 3.582', T(19, 3), y=0.63, c='red', size=72, maxw=0.9),
    tx('mốc kỹ thuật theo Mitrade, FinScans', T(19, 3, 1.0), y=0.69, size=34, upper=False),
]))
B.append(dict(**{'from': T(20)}, trans='through', items=[
    chip('PHÉP THỬ TỐI NAY', T(20), y=0.13),
    ph(P + 'g04_chau_au.jpg', T(20), cap='tối nay hai nơi họp', capc='yellow', y=0.31, w=0.54),
    tx('19:00', T(21), y=0.495, c='yellow', size=92),
    tx('NGÂN HÀNG TW ANH', T(21, 1), y=0.56, size=42, maxw=0.9),
    tx('20:15', T(22), y=0.64, c='yellow', size=92),
    tx('CHÂU ÂU · DỰ BÁO LÊN 2,75%', T(22, 1), y=0.705, size=42, maxw=0.9),
]))
B.append(dict(**{'from': T(23)}, items=[
    chip('GÓC NHÌN CÁ NHÂN', T(23), y=0.13),
    ph('cp/vtc39/g05_dao_roi.jpg', T(23), cap='đừng cố đoán đáy', capc='red', y=0.31, w=0.5),
    ic('check', T(24), x=0.14, y=0.5, c='lime', size=56),
    tx('CHỈ DÙNG TIỀN NHÀN RỖI', T(24), x=0.55, y=0.5, c='lime', size=42, maxw=0.74),
    ic('check', T(24, 1), x=0.14, y=0.565, c='lime', size=56),
    tx('CHIA NHỎ VỐN', T(24, 1), x=0.55, y=0.565, c='lime', size=42, maxw=0.74),
    ic('x', T(24, 2), x=0.14, y=0.63, c='red', size=56),
    tx('KHÔNG VAY, KHÔNG TẤT TAY', T(24, 2), x=0.55, y=0.63, c='red', size=42, maxw=0.74),
    ic('check', T(24, 4), x=0.14, y=0.695, c='lime', size=56),
    tx('LUÔN GIỮ LẠI TIỀN MẶT', T(24, 4), x=0.55, y=0.695, c='lime', size=42, maxw=0.74),
]))
B.append(dict(**{'from': T(25)}, trans='through', zoom=1.0, items=[
    ph(P + 'g01_day.jpg', T(25), cap='anh chị em nghĩ sao?', capc='yellow', y=0.27, w=0.52),
    tx('3.614 LÀ ĐÁY', T(25, 0, 0.9), y=0.45, c='lime', size=76, maxw=0.9),
    tx('HAY CÒN RŨ HÀNG NỮA?', T(25, 1), y=0.535, c='red', size=56, maxw=0.9),
    tx('ĐỂ LẠI BÌNH LUẬN NHÉ', T(26), y=0.615, c='yellow', size=46),
    tx(DIS, T(27), y=0.7, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
