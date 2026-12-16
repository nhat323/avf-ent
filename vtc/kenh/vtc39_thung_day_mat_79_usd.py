"""vtc39 – "Vàng thủng đáy đầu tuần, mất 79 USD trong một ngày" (tác vụ tự động, khung tối 16/12/2026, bài 1, kiểu CD nhóm 1) – @financialnews88888.
Số liệu: Twelve Data XAU/USD M30 (3.726 lúc 01:00, 3.647 nến 16:00, 3.649 nến 18:00 16/12; nến 18:00 15/12 3.694); SJC 131,5/135,5 (CafeF 14h);
DXY 106,29 + FedWatch ~80% (FXStreet); Fed New York (Reuters); 3.606 (FXEmpire); VCB bán 26.260 -> chênh 20 triệu (trưa 18,7).
Dùng: python3 vtc39_thung_day_mat_79_usd.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc39/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('CĂNG RỒI · TỐI 16/12', 0, y=0.13),
    ph(P + 'g01_vo_san.jpg', 0, cap='thủng đáy đầu tuần', capc='red', y=0.32, w=0.58),
    tx('VÀNG THỦNG ĐÁY 3.654', 0, y=0.5, c='yellow', size=60, maxw=0.9),
    tx('-79 USD', T(1, 1, 0.3), y=0.595, c='red', size=150),
    tx('CHỈ TRONG MỘT NGÀY', T(1, 1, 1.2), y=0.69, size=46),
]))
B.append(dict(**{'from': T(2)}, trans='through', items=[
    chip('XAU/USD · TWELVE DATA', T(2), y=0.13),
    tx('1 GIỜ SÁNG', T(2), x=0.27, y=0.22, size=40),
    tx('3.726', T(2, 1, 0.6), x=0.27, y=0.285, c='lime', size=110),
    tx('HƠN 4 GIỜ CHIỀU', T(3), x=0.73, y=0.22, size=40, maxw=0.44),
    tx('3.647', T(3, 1, 0.5), x=0.73, y=0.285, c='red', size=110),
    tx('LÚC 6 GIỜ TỐI', T(4), y=0.4, size=40),
    tx('3.649', T(4, 1, 0.5), y=0.485, c='yellow', size=170),
    tx('USD/ounce', T(4, 1, 1.2), y=0.57, size=40, upper=False),
    box('KÉM HÔM QUA 45 USD', T(4, 2), y=0.67, c='red', size=42),
]))
B.append(dict(**{'from': T(5)}, items=[
    chip('TRONG NƯỚC · SJC CHIỀU', T(5), y=0.13, size=44),
    ph('cp/vtc24/g03_vang_mieng.jpg', T(5), cap='vàng miếng SJC', capc='yellow', y=0.31, w=0.54),
    tx('MUA VÀO', T(5, 1, 0.3), x=0.27, y=0.48, size=38),
    tx('131,5', T(5, 1, 1.1), x=0.27, y=0.545, c='lime', size=96),
    tx('BÁN RA', T(5, 2), x=0.73, y=0.48, size=38),
    tx('135,5', T(5, 2, 0.5), x=0.73, y=0.545, c='yellow', size=96),
    tx('triệu đồng/lượng', T(5, 2, 1.2), y=0.61, size=36, upper=False),
    box('ĐỨNG YÊN SO VỚI HÔM QUA', T(5, 3), y=0.68, c='yellow', size=40),
]))
B.append(dict(**{'from': T(6)}, trans='through', items=[
    chip('THỨ NHẤT · ĐÔ LA', T(6), y=0.13),
    ph(P + 'g02_do_la.jpg', T(6), cap='vì sao bị bán mạnh?', capc='yellow', y=0.31, w=0.5),
    tx('CHỈ SỐ USD', T(8), y=0.495, size=44),
    tx('106,29', T(8, 0, 0.8), y=0.575, c='red', size=150),
    box('CAO NHẤT 21 THÁNG', T(8, 1), y=0.67, c='red', size=44),
    tx('theo FXStreet', T(8, 2), y=0.725, size=34, upper=False),
]))
B.append(dict(**{'from': T(10)}, items=[
    chip('THỨ HAI · LÃI SUẤT', T(10), y=0.13),
    ph(P + 'g03_lai_suat.jpg', T(10), cap='năm tới có thể còn tăng', capc='yellow', y=0.31, w=0.58),
    tx('Fed New York (theo Reuters): nhiều khả năng còn tăng thêm', T(11), y=0.49, size=38, upper=False, maxw=0.82),
    tx('80%', T(12, 0, 1.2), y=0.595, c='red', size=160),
    tx('KHẢ NĂNG TĂNG NGAY THÁNG 1', T(12, 0, 2.0), y=0.69, size=40, maxw=0.9),
    tx('CME FedWatch', T(12, 0, 2.4), y=0.735, size=34, upper=False),
]))
B.append(dict(**{'from': T(13)}, trans='through', items=[
    chip('NGHỊCH LÝ TỐI NAY', T(13), y=0.13),
    ph(P + 'g04_dung_yen.jpg', T(13), cap='SJC chưa chạy theo', capc='yellow', y=0.29, w=0.52),
    tx('THẾ GIỚI', T(13, 1), x=0.27, y=0.45, size=38),
    tx('-2,5 TR', T(13, 2, 0.3), x=0.27, y=0.515, c='red', size=84),
    tx('SJC', T(13, 3), x=0.73, y=0.45, size=38),
    tx('0 ĐỒNG', T(13, 3, 0.5), x=0.73, y=0.515, c='yellow', size=84),
    tx('KHOẢNG CHÊNH VỚI THẾ GIỚI', T(14), y=0.6, size=40, maxw=0.9),
    tx('18,7 → 20 TRIỆU', T(14, 0, 1.6), y=0.67, c='red', size=84, maxw=0.9),
    tx('quy đổi tỷ giá bán Vietcombank 26.260', T(15), y=0.73, size=32, upper=False),
]))
B.append(dict(**{'from': T(16)}, items=[
    chip('HAI MỐC PHẢI CANH', T(16), y=0.13),
    ph('cp/vtc33/g05_truoc_gio_tin.jpg', T(16), cap='tối nay chờ tin Mỹ', capc='yellow', y=0.31, w=0.56),
    tx('20:30', T(17), y=0.495, c='yellow', size=92),
    tx('BÁN LẺ MỸ THÁNG 11', T(17, 1), y=0.56, size=44),
    tx('21:00', T(18), y=0.645, c='yellow', size=92),
    tx('PHÓ CHỦ TỊCH FED PHÁT BIỂU', T(18, 1), y=0.71, size=40, maxw=0.9),
]))
B.append(dict(**{'from': T(19)}, trans='through', items=[
    chip('HAI KỊCH BẢN', T(19), y=0.13),
    ic('up', T(19), y=0.21, c='lime', size=76),
    tx('SỐ LIỆU YẾU + LẤY LẠI 3.671', T(19, 1), y=0.285, c='lime', size=46, maxw=0.9),
    tx('NHỊP HỒI LÊN 3.700', T(19, 3, 0.8), y=0.36, c='lime', size=72, maxw=0.9),
    ic('down', T(20), y=0.48, c='red', size=76),
    tx('SỐ LIỆU MẠNH + GÃY 3.647', T(20, 1), y=0.555, c='red', size=46, maxw=0.9),
    tx('CANH VÙNG 3.606', T(20, 3, 0.5), y=0.63, c='red', size=80),
    tx('theo FXEmpire', T(20, 4), y=0.69, size=36, upper=False),
]))
B.append(dict(**{'from': T(21)}, items=[
    chip('GÓC NHÌN CÁ NHÂN', T(21), y=0.13),
    ph(P + 'g05_dao_roi.jpg', T(21), cap='đừng vội bắt dao rơi', capc='red', y=0.31, w=0.5),
    ic('x', T(22), x=0.14, y=0.5, c='red', size=56),
    tx('KHÔNG BÁN THÁO HOẢNG LOẠN', T(22), x=0.55, y=0.5, c='red', size=42, maxw=0.74),
    ic('check', T(23), x=0.14, y=0.565, c='lime', size=56),
    tx('TIỀN NHÀN RỖI, CHIA NHỎ VỐN', T(23), x=0.55, y=0.565, c='lime', size=42, maxw=0.74),
    ic('x', T(23, 2), x=0.14, y=0.63, c='red', size=56),
    tx('KHÔNG VAY, KHÔNG TẤT TAY', T(23, 2), x=0.55, y=0.63, c='red', size=42, maxw=0.74),
    ic('check', T(23, 4), x=0.14, y=0.695, c='lime', size=56),
    tx('LUÔN GIỮ LẠI TIỀN MẶT', T(23, 4), x=0.55, y=0.695, c='lime', size=42, maxw=0.74),
]))
B.append(dict(**{'from': T(24)}, trans='through', zoom=1.0, items=[
    ph('cp/vtc31/g04_phien_my.jpg', T(24), cap='phiên Mỹ tối nay', capc='yellow', y=0.28, w=0.56),
    tx('3.671 HAY 3.606?', T(24, 1), y=0.46, c='yellow', size=84, maxw=0.88),
    tx('ĐỂ LẠI BÌNH LUẬN NHÉ', T(25), y=0.56, c='lime', size=50),
    tx(DIS, T(26), y=0.68, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
