"""vtc47 – "Vàng mất 70 đô trong một ngày: đáy ở đâu?" (tác vụ tự động, khung tối 18/12/2026, bài 1, kiểu CD nhóm 2) – @financialnews88888.
Số liệu: Twelve Data XAU/USD M30 (đỉnh 3.720 nến 1:30 18/12 -> 3.650 nến 18:00, đáy ngày 3.644 nến 17:00; 2 đáy 3.614 nến 23:30 16/12 và 3.615 nến 1:00 17/12);
SJC 132/136 (Báo Nghệ An 16:00), VCB bán 26.290 (VTC News 8:30) -> quy đổi 115,7, chênh 20,3; 70 USD ≈ 2,2 triệu/lượng;
BoJ 1,5% cao nhất 31 năm, lần thứ 3 trong năm (Invezz, Longbridge); FedWatch ~85% nâng tháng 1, tuần giảm thứ 2 liên tiếp, kháng cự 3.740–3.760 (Invezz);
chỉ số USD 106,1 sát đỉnh 21 tháng (vietnam.vn); thủng 3.610 -> 3.517 (FX Leaders); PCE 20:30 VN thứ Tư 23/12, kỳ trước 3,8% (BEA, forexfundamentals).
Dùng: python3 vtc47_mat_70_do_day_o_dau.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc47/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('TỐI 18/12 · CUỐI TUẦN', 0, y=0.13),
    ph(P + 'g01_truot_dem.jpg', 0, cap='không thể bỏ qua', capc='yellow', y=0.31, w=0.6),
    tx('TỪ 3.720 RẠNG SÁNG', T(1, 0), y=0.48, c='lime', size=54, maxw=0.9),
    tx('3.650', T(1, 1, 1.2), y=0.57, c='red', size=150),
    box('−70 ĐÔ TRONG 1 NGÀY', T(1, 2), y=0.67, c='red', size=40),
]))
B.append(dict(**{'from': T(2)}, trans='through', items=[
    chip('CÂU HỎI LỚN NHẤT', T(2), y=0.13),
    ph('cp/vtc41/g01_day.jpg', T(2), cap='đáy ở đâu?', capc='yellow', y=0.33, w=0.6),
    tx('ĐÁY CỦA VÀNG', T(2, 1), y=0.53, c='yellow', size=80),
    tx('Ở ĐÂU?', T(2, 1, 0.5), y=0.62, c='red', size=110),
]))
B.append(dict(**{'from': T(3)}, items=[
    chip('TRONG NƯỚC · SJC', T(3), y=0.13),
    ph('cp/vtc24/g03_vang_mieng.jpg', T(3), cap='chiều nay', capc='lime', y=0.3, w=0.42),
    tx('MUA VÀO', T(3, 1), x=0.27, y=0.46, size=36),
    tx('132', T(3, 1, 1.0), x=0.27, y=0.525, c='lime', size=100),
    tx('BÁN RA', T(3, 2), x=0.73, y=0.46, size=36),
    tx('136', T(3, 2, 0.5), x=0.73, y=0.525, c='yellow', size=100),
    tx('QUY ĐỔI THẾ GIỚI ~115,7 TRIỆU', T(3, 3), y=0.62, size=40, maxw=0.9),
    box('CAO HƠN 20,3 TRIỆU', T(3, 3, 1.6), y=0.69, c='red', size=48),
]))
B.append(dict(**{'from': T(4)}, trans='through', items=[
    chip('NGHỊCH CHIỀU', T(4), y=0.13),
    ph('cp/vtc30/g02_quay_vang.jpg', T(4), cap='trong nước vẫn tăng', capc='yellow', y=0.31, w=0.58),
    ic('down', T(4), x=0.2, y=0.5, c='red', size=70),
    tx('THẾ GIỚI −70 ĐÔ', T(4), x=0.58, y=0.5, c='red', size=60),
    tx('≈ 2,2 TRIỆU/LƯỢNG', T(4, 1), x=0.58, y=0.565, size=42),
    ic('up', T(4, 2), x=0.2, y=0.65, c='lime', size=70),
    tx('SJC +500 NGHÌN', T(4, 2), x=0.58, y=0.65, c='lime', size=60),
]))
B.append(dict(**{'from': T(5)}, items=[
    chip('VÌ SAO?', T(5), y=0.13),
    ph('cp/vtc43/g02_de_nang.jpg', T(5), cap='vàng bị đè', capc='red', y=0.33, w=0.6),
    tx('VÌ SAO VÀNG BỊ ĐÈ?', T(5), y=0.55, c='yellow', size=70, maxw=0.9),
]))
B.append(dict(**{'from': T(6)}, trans='through', items=[
    chip('THỨ NHẤT · NHẬT BẢN', T(6), y=0.13),
    ph(P + 'g02_tokyo_mua.jpg', T(6), cap='Nhật Bản nâng lãi', capc='yellow', y=0.3, w=0.56),
    tx('1,5%', T(6, 1, 1.6), y=0.47, c='red', size=120),
    tx('CAO NHẤT 31 NĂM', T(6, 2), y=0.55, c='yellow', size=54),
    box('LẦN THỨ 3 TRONG NĂM', T(6, 3), y=0.63, c='red', size=42),
]))
B.append(dict(**{'from': T(7)}, items=[
    chip('THỨ HAI · FED', T(7), y=0.13),
    ph('cp/vtc23/g04_fed.jpg', T(7), cap='lạm phát dai dẳng', capc='red', y=0.3, w=0.56),
    tx('KHẢ NĂNG FED NÂNG TIẾP', T(7, 2), y=0.46, size=44, maxw=0.9),
    tx('85%', T(7, 2, 2.0), y=0.545, c='red', size=130),
    tx('tháng 1/2027 · CME FedWatch', T(7, 2, 2.4), y=0.625, size=32, upper=False),
]))
B.append(dict(**{'from': T(8)}, trans='through', items=[
    chip('THỨ BA · ĐỒNG USD', T(8), y=0.13),
    ph(P + 'g03_do_la_cao.jpg', T(8), cap='USD đứng trên cao', capc='yellow', y=0.31, w=0.58),
    tx('CHỈ SỐ USD', T(8, 1), y=0.49, size=44),
    tx('106,1', T(8, 1, 1.2), y=0.57, c='lime', size=120),
    box('SÁT ĐỈNH 21 THÁNG', T(8, 2), y=0.66, c='red', size=44),
]))
B.append(dict(**{'from': T(9)}, items=[
    chip('BẢN CHẤT', T(9), y=0.13),
    ph('cp/vtc35/g03_trai_phieu.jpg', T(9), cap='vàng không đẻ ra lãi', capc='yellow', y=0.3, w=0.56),
    ic('up', T(9, 1), x=0.2, y=0.48, c='red', size=64),
    tx('LÃI SUẤT KHẮP NƠI TĂNG', T(9, 1), x=0.58, y=0.48, c='red', size=42, maxw=0.74),
    ic('down', T(9, 2), x=0.2, y=0.56, c='red', size=64),
    tx('TIỀN RÚT BỚT KHỎI VÀNG', T(9, 2), x=0.58, y=0.56, c='yellow', size=42, maxw=0.74),
    box('TUẦN GIẢM THỨ 2 LIÊN TIẾP', T(10, 1), y=0.66, c='red', size=42),
]))
B.append(dict(**{'from': T(11)}, trans='through', items=[
    chip('HỖ TRỢ CỨNG', T(11), y=0.13),
    ph(P + 'g04_hai_lan_cham.jpg', T(11), cap='hai lần chạm, hai lần bật', capc='lime', y=0.3, w=0.56),
    tx('3.614', T(11, 2, 0.8), y=0.48, c='lime', size=140),
    tx('ĐÊM THỨ TƯ', T(12), x=0.27, y=0.57, size=34),
    tx('3.614', T(12, 0, 0.6), x=0.27, y=0.625, c='yellow', size=64),
    tx('RẠNG SÁNG THỨ NĂM', T(12, 0, 0.9), x=0.73, y=0.57, size=34),
    tx('3.615', T(12, 0, 1.3), x=0.73, y=0.625, c='yellow', size=64),
    box('ĐỀU BẬT LÊN', T(12, 1, 1.0), y=0.7, c='lime', size=40),
]))
B.append(dict(**{'from': T(13)}, items=[
    chip('HAI KỊCH BẢN', T(13), y=0.13),
    ic('up', T(13), y=0.21, c='lime', size=76),
    tx('GIỮ 3.614 + VƯỢT 3.720', T(13, 1), y=0.29, c='lime', size=50, maxw=0.9),
    tx('→ 3.740–3.760', T(13, 2, 1.5), y=0.36, c='lime', size=72, maxw=0.9),
    ic('down', T(14), y=0.47, c='red', size=76),
    tx('PCE NÓNG + THỦNG 3.610', T(14, 1), y=0.55, c='red', size=50, maxw=0.9),
    tx('→ VỀ 3.517', T(14, 2), y=0.62, c='red', size=72, maxw=0.9),
    tx('mốc dưới theo FX Leaders', T(14, 3), y=0.69, size=30, upper=False),
]))
B.append(dict(**{'from': T(15)}, trans='through', items=[
    chip('CẦN CANH', T(15), y=0.13),
    ph(P + 'g05_lich_tuan_sau.jpg', T(15), cap='lạm phát PCE của Mỹ', capc='yellow', y=0.32, w=0.56),
    tx('20:30 THỨ TƯ', T(15), y=0.51, c='yellow', size=64),
    tx('23/12', T(15, 1), y=0.585, c='lime', size=90),
    tx('KỲ TRƯỚC 3,8%', T(15, 2), y=0.66, size=48),
]))
B.append(dict(**{'from': T(16)}, items=[
    chip('GÓC NHÌN CÁ NHÂN', T(16), y=0.13),
    ph('cp/vtc39/g05_dao_roi.jpg', T(16), cap='nhịp rũ hàng', capc='red', y=0.3, w=0.54),
    ic('x', T(17), x=0.14, y=0.47, c='red', size=56),
    tx('KHÔNG BẮT DAO RƠI', T(17), x=0.55, y=0.47, c='red', size=42, maxw=0.74),
    ic('x', T(17, 1), x=0.14, y=0.535, c='red', size=56),
    tx('KHÔNG BÁN THÁO', T(17, 1), x=0.55, y=0.535, c='red', size=42, maxw=0.74),
    ic('check', T(18, 1), x=0.14, y=0.6, c='lime', size=56),
    tx('CHỈ TIỀN NHÀN RỖI', T(18, 1), x=0.55, y=0.6, c='lime', size=42, maxw=0.74),
    ic('check', T(18, 2), x=0.14, y=0.665, c='lime', size=56),
    tx('CHIA NHỎ, GOM THEO TUẦN', T(18, 2), x=0.55, y=0.665, c='lime', size=42, maxw=0.74),
    ic('check', T(18, 3), x=0.14, y=0.73, c='lime', size=56),
    tx('KHÔNG VAY, KHÔNG TẤT TAY', T(18, 3), x=0.55, y=0.73, c='lime', size=42, maxw=0.74),
    ic('check', T(18, 5), x=0.14, y=0.795, c='lime', size=56),
    tx('GIỮ TIỀN MẶT DỰ PHÒNG', T(18, 5), x=0.55, y=0.795, c='lime', size=42, maxw=0.74),
]))
B.append(dict(**{'from': T(19)}, trans='through', zoom=1.0, items=[
    ph(P + 'g01_truot_dem.jpg', T(19), cap='anh chị em chọn gì?', capc='yellow', y=0.27, w=0.56),
    tx('CHỜ VỀ 3.614 MỚI TÍNH', T(19, 1), y=0.45, c='yellow', size=58, maxw=0.9),
    tx('HAY GOM DẦN NGAY?', T(19, 2), y=0.53, c='lime', size=60, maxw=0.9),
    tx('ĐỂ LẠI BÌNH LUẬN NHÉ', T(19, 2, 1.4), y=0.61, size=46),
    tx(DIS, T(19, 2, 1.8), y=0.7, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
