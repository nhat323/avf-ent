"""vtc49 – "Đô la mạnh nhất 21 tháng, vàng vẫn chưa chịu thủng đáy" (tác vụ tự động, khung trưa 21/12/2026, bài 1, kiểu CD nhóm 3) – @financialnews88888.
Số liệu: Twelve Data XAU/USD M30 sáng 21/12 (mở ~3.654, đỉnh 3.688 nến 7:30, đáy 3.644 nến 10:00, 3.654 nến 11:00);
đóng cửa tuần 3.657, tuần giảm thứ 2 (Eastern Herald/FinanceFeeds); SJC 131,5/135,5 (VOV 9:04, Báo Nghệ An 10:51), VCB bán 26.260 (VOV, Thanh Niên)
-> quy đổi 115,7, chênh 19,8; Fed 4–4,25%, dot plot thêm 2 lần 2027; lợi suất 10 năm ~4,86%; DXY chốt tuần 106,44, tuần tăng thứ 8 (index.vn);
BoJ 1,5% cao nhất từ 1995 (TBTCVN); khảo sát BofA: vị thế mua USD đông nhất từ đầu 2023, mốc 3.625–3.640 / 3.690–3.700 / 3.740–3.760 / 3.565–3.582 (Mitrade);
PCE 20:30 VN thứ Tư 23/12, lõi dự báo 3,3% (Eastern Herald).
Dùng: python3 vtc49_do_la_manh_vang_chua_thung.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc49/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('TRƯA 21/12 · ĐẦU TUẦN', 0, y=0.13),
    ph(P + 'g01_do_la_de.jpg', 0, cap='nghịch lý', capc='yellow', y=0.31, w=0.6),
    tx('ĐÔ LA TĂNG 8 TUẦN', T(0, 0), y=0.48, c='red', size=60, maxw=0.9),
    tx('MẠNH NHẤT 21 THÁNG', T(0, 1), y=0.555, c='yellow', size=56, maxw=0.9),
    box('VÀNG VẪN CHƯA THỦNG ĐÁY', T(0, 2), y=0.64, c='lime', size=40),
]))
B.append(dict(**{'from': T(1)}, trans='through', items=[
    chip('PHIÊN Á SÁNG NAY', T(1), y=0.13),
    ph(P + 'g02_phien_a_sang.jpg', T(1), cap='mở cửa đầu tuần', capc='lime', y=0.3, w=0.56),
    tx('MỞ CỬA ~3.654', T(1, 1), y=0.47, size=50),
    ic('up', T(1, 2), x=0.2, y=0.55, c='lime', size=64),
    tx('3.688 · HƠN 7 GIỜ', T(1, 2), x=0.58, y=0.55, c='lime', size=52, maxw=0.74),
    ic('down', T(1, 3), x=0.2, y=0.63, c='red', size=64),
    tx('3.644 · 10 GIỜ', T(1, 3), x=0.58, y=0.63, c='red', size=52, maxw=0.74),
    tx('Twelve Data, nến 30 phút', T(1, 3, 1.0), y=0.7, size=30, upper=False),
]))
B.append(dict(**{'from': T(2)}, items=[
    chip('GIÁ HIỆN TẠI', T(2), y=0.13),
    tx('3.654', T(2, 0, 0.8), y=0.3, c='yellow', size=150),
    tx('ĐÓNG CỬA TUẦN TRƯỚC 3.657', T(2, 1), y=0.4, size=40, maxw=0.9),
    tx('ĐỈNH THÁNG 1', T(3, 0), y=0.5, size=40),
    tx('5.600', T(3, 0, 0.8), y=0.575, c='lime', size=100),
    box('THẤP HƠN GẦN 1.950 ĐÔ', T(3, 1), y=0.67, c='red', size=44),
]))
B.append(dict(**{'from': T(4)}, trans='through', items=[
    chip('TRONG NƯỚC · SJC', T(4), y=0.13),
    ph('cp/vtc24/g03_vang_mieng.jpg', T(4), cap='sáng nay', capc='lime', y=0.3, w=0.42),
    tx('MUA VÀO', T(4, 1), x=0.27, y=0.46, size=36),
    tx('131,5', T(4, 1, 0.8), x=0.27, y=0.525, c='lime', size=90),
    tx('BÁN RA', T(4, 2), x=0.73, y=0.46, size=36),
    tx('135,5', T(4, 2, 0.5), x=0.73, y=0.525, c='yellow', size=90),
    tx('QUY ĐỔI THẾ GIỚI ~115,7 TRIỆU', T(5, 0), y=0.62, size=40, maxw=0.9),
    box('CAO HƠN 19,8 TRIỆU', T(5, 1), y=0.69, c='red', size=48),
    tx('khoảng mua – bán 4 triệu', T(5, 2), y=0.76, size=34, upper=False),
]))
B.append(dict(**{'from': T(6)}, items=[
    chip('ĐIỀU GÌ CHI PHỐI?', T(6), y=0.13),
    ph('cp/vtc31/g02_ngan_hang.jpg', T(6), cap='lãi suất khắp nơi', capc='red', y=0.33, w=0.6),
    tx('ĐIỀU GÌ ĐANG', T(6), y=0.54, c='yellow', size=70),
    tx('CHI PHỐI VÀNG?', T(6, 0, 0.6), y=0.62, c='red', size=74),
]))
B.append(dict(**{'from': T(7)}, trans='through', items=[
    chip('THỨ NHẤT · FED', T(7), y=0.13),
    ph('cp/vtc23/g04_fed.jpg', T(7), capc='red', y=0.3, w=0.56),
    tx('4–4,25%', T(7, 1, 1.0), y=0.47, c='red', size=110),
    tx('2027: DỰ BÁO THÊM 2 LẦN', T(7, 2), y=0.555, c='yellow', size=46, maxw=0.9),
    ph('cp/vtc35/g03_trai_phieu.jpg', T(8), cap='vàng không đẻ ra lãi', capc='yellow', y=0.3, w=0.56),
    tx('LỢI SUẤT MỸ 10 NĂM', T(8, 1), y=0.63, size=40),
    tx('~4,86%', T(8, 1, 1.0), y=0.7, c='lime', size=80),
]))
B.append(dict(**{'from': T(9)}, items=[
    chip('THỨ HAI · ĐỒNG ĐÔ LA', T(9), y=0.13),
    ph('cp/vtc25/g02_usd.jpg', T(9), cap='8 tuần tăng liền', capc='yellow', y=0.3, w=0.56),
    tx('CHỈ SỐ USD', T(9, 1), y=0.47, size=44),
    tx('106,44', T(9, 1, 1.2), y=0.55, c='lime', size=120),
    box('TUẦN TĂNG THỨ 8 LIÊN TIẾP', T(9, 2), y=0.64, c='red', size=42),
]))
B.append(dict(**{'from': T(10)}, trans='through', items=[
    chip('THỨ BA · NHẬT BẢN', T(10), y=0.13),
    ph('cp/vtc47/g02_tokyo_mua.jpg', T(10), cap='Nhật Bản nâng lãi', capc='yellow', y=0.3, w=0.56),
    tx('1,5%', T(10, 1, 1.4), y=0.48, c='red', size=120),
    box('CAO NHẤT TỪ NĂM 1995', T(10, 2), y=0.57, c='red', size=44),
]))
B.append(dict(**{'from': T(11)}, items=[
    chip('NGHỊCH LÝ', T(11), y=0.13),
    ph(P + 'g03_lo_xo_cang.jpg', T(11), capc='red', y=0.3, w=0.56),
    tx('VẪN GIỮ VÙNG HỖ TRỢ CỨNG', T(11, 2), y=0.47, size=42, maxw=0.9),
    tx('3.625–3.640', T(11, 2, 1.5), y=0.55, c='lime', size=96),
    ph(P + 'g04_mot_phia.jpg', T(12), cap='đông về một phía', capc='yellow', y=0.3, w=0.56),
    tx('CƯỢC ĐÔ LA ĐÔNG NHẤT TỪ 2023', T(12, 1), y=0.65, c='yellow', size=40, maxw=0.9),
    tx('khảo sát BofA, theo Mitrade', T(12, 1, 1.2), y=0.71, size=28, upper=False),
    box('XÁC SUẤT NGHIÊNG VỀ NHỊP RŨ NGƯỢC', T(13, 1), y=0.78, c='lime', size=34),
]))
B.append(dict(**{'from': T(14)}, trans='through', items=[
    chip('HAI KỊCH BẢN', T(14), y=0.13),
    ic('up', T(14), y=0.21, c='lime', size=76),
    tx('GIỮ 3.625–3.640', T(14, 1), y=0.29, c='lime', size=50, maxw=0.9),
    tx('+ ĐÓNG CỬA TRÊN 3.690–3.700', T(14, 2), y=0.35, c='lime', size=42, maxw=0.9),
    tx('→ 3.740–3.760', T(14, 3), y=0.42, c='lime', size=72, maxw=0.9),
    ic('down', T(15), y=0.52, c='red', size=76),
    tx('THỦNG 3.625', T(15, 1), y=0.6, c='red', size=56, maxw=0.9),
    tx('→ 3.565–3.582', T(15, 2), y=0.67, c='red', size=72, maxw=0.9),
    tx('mốc theo Mitrade', T(15, 2, 1.5), y=0.74, size=30, upper=False),
]))
B.append(dict(**{'from': T(16)}, items=[
    chip('CẦN CANH', T(16), y=0.13),
    ph('cp/vtc31/g03_tuan_tin.jpg', T(16), capc='yellow', y=0.3, w=0.56),
    tx('20:30 THỨ TƯ', T(16), y=0.47, c='yellow', size=64),
    tx('23/12', T(16, 0, 1.6), y=0.545, c='lime', size=90),
    tx('LÕI DỰ BÁO 3,3%', T(16, 2), y=0.62, size=46),
    ph(P + 'g05_giang_sinh.jpg', T(17), cap='nghỉ lễ Giáng sinh', capc='yellow', y=0.3, w=0.56),
    box('THANH KHOẢN MỎNG · DỄ GIẬT', T(17, 1), y=0.7, c='red', size=38),
]))
B.append(dict(**{'from': T(18)}, trans='through', items=[
    chip('GÓC NHÌN CÁ NHÂN', T(18), y=0.13),
    ph('cp/vtc39/g05_dao_roi.jpg', T(18), cap='rủi ro quản trị vốn', capc='red', y=0.3, w=0.54),
    ic('x', T(18, 1), x=0.14, y=0.47, c='red', size=56),
    tx('KHÔNG BẮT DAO RƠI', T(18, 1), x=0.55, y=0.47, c='red', size=42, maxw=0.74),
    ic('x', T(18, 2), x=0.14, y=0.535, c='red', size=56),
    tx('KHÔNG BÁN THÁO', T(18, 2), x=0.55, y=0.535, c='red', size=42, maxw=0.74),
    ic('check', T(19), x=0.14, y=0.6, c='lime', size=56),
    tx('CHỈ TIỀN NHÀN RỖI', T(19), x=0.55, y=0.6, c='lime', size=42, maxw=0.74),
    ic('check', T(19, 1), x=0.14, y=0.665, c='lime', size=56),
    tx('KHÔNG VAY, KHÔNG TẤT TAY', T(19, 1), x=0.55, y=0.665, c='lime', size=42, maxw=0.74),
    ic('check', T(19, 3), x=0.14, y=0.73, c='lime', size=56),
    tx('CHIA NHỎ VỐN', T(19, 3), x=0.55, y=0.73, c='lime', size=42, maxw=0.74),
    ic('check', T(19, 3, 1.0), x=0.14, y=0.795, c='lime', size=56),
    tx('GIỮ TIỀN MẶT DỰ PHÒNG', T(19, 3, 1.0), x=0.55, y=0.795, c='lime', size=42, maxw=0.74),
]))
B.append(dict(**{'from': T(20)}, trans='through', zoom=1.0, items=[
    ph(P + 'g01_do_la_de.jpg', T(20), cap='anh chị em chọn gì?', capc='yellow', y=0.27, w=0.56),
    tx('CHỜ QUA TIN PCE', T(20), y=0.45, c='yellow', size=60, maxw=0.9),
    tx('HAY GOM DẦN NGAY?', T(20, 1), y=0.53, c='lime', size=60, maxw=0.9),
    tx('ĐỂ LẠI BÌNH LUẬN NHÉ', T(20, 1, 1.2), y=0.61, size=46),
    tx(DIS, T(20, 1, 1.6), y=0.7, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
