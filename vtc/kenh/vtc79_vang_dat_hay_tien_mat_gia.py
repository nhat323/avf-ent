"""vtc79 – "Vàng đắt lên, hay tiền đang mất giá?" (KỊCH BẢN NHÂN VIÊN – Drive "2812_TOI _FF_ VANG DAT LEN, HAY TIEN DANG MAT GIA", giữ nguyên văn, chỉ đổi cách viết số + dấu câu; giọng Vbee Mạnh Dũng) – @firefighter88888, tối 28/12/2026.
Dùng: python3 vtc79_vang_dat_hay_tien_mat_gia.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc79/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('VÀNG ĐẮT LÊN?', 0, y=0.13),
    ph(P + 'g01_vi_teo.jpg', 0, cap='tờ tiền nhỏ lại', capc='red', y=0.31, w=0.6),
    tx('VÀNG KHÔNG LỚN THÊM', 0, y=0.5, c='lime', size=48, maxw=0.92),
    tx('1 GRAM NÀO', T(0, 0, 0.9), y=0.58, c='white', size=44),
    box('TỜ TIỀN NHỎ LẠI', T(0, 1), y=0.68, c='red', size=54),
]))
B.append(dict(**{'from': T(1)}, trans='through', items=[
    chip('VÍ DỤ · TÔ PHỞ', T(1), y=0.13),
    ph(P + 'g02_to_pho.jpg', T(1), cap='cùng một tô phở', capc='yellow', y=0.31, w=0.58),
    tx('VÀI NĂM TRƯỚC: RẺ HƠN', T(1, 1), y=0.5, c='white', size=42, maxw=0.92),
    tx('KHÔNG NGON HƠN, KHÔNG TO HƠN', T(2), y=0.59, c='white', size=34, maxw=0.92),
    box('TIỀN MUA ĐƯỢC ÍT ĐI', T(2, 1), y=0.69, c='yellow', size=48, maxw=0.92),
]))
B.append(dict(**{'from': T(3)}, items=[
    chip('LẠM PHÁT', T(3), y=0.13),
    ph('cp/vtc77/g03_gia_nong.jpg', T(3), cap='giá cả chung tăng', capc='red', y=0.31, w=0.58),
    tx('LẠM PHÁT', T(3), y=0.52, c='red', size=96),
    box('ĂN MÒN SỨC MUA', T(3, 1), y=0.64, c='yellow', size=54),
]))
B.append(dict(**{'from': T(4)}, trans='through', items=[
    chip('VÌ SAO NHẮC VÀNG?', T(4), y=0.13),
    ph(P + 'g03_in_tien.jpg', T(4), cap='tiền giấy in thêm được', capc='red', y=0.31, w=0.58),
    tx('TIỀN GIẤY: TẠO THÊM ĐƯỢC', T(5), y=0.5, c='red', size=40, maxw=0.92),
    tx('VÀNG: PHẢI KHAI THÁC', T(6), y=0.6, c='lime', size=44, maxw=0.92),
    box('NGUỒN CUNG TĂNG CHẬM', T(6, 1), y=0.7, c='yellow', size=44, maxw=0.92),
]))
B.append(dict(**{'from': T(7)}, items=[
    chip('DEBASEMENT TRADE', T(7), y=0.13),
    ph('cp/vtc39/g02_do_la.jpg', T(7), cap='lo tiền mất giá', capc='yellow', y=0.31, w=0.58),
    tx('LO VAY NỢ · TIỀN MẤT GIÁ', T(7), y=0.5, c='white', size=38, maxw=0.92),
    tx('→ CHUYỂN SANG VÀNG', T(7, 1), y=0.59, c='lime', size=46, maxw=0.92),
    box('PHÒNG TIỀN MẤT GIÁ TRỊ', T(8, 1), y=0.69, c='yellow', size=44, maxw=0.92),
]))
B.append(dict(**{'from': T(9)}, trans='through', items=[
    chip('GÓC NHÌN SPROTT', T(9), y=0.13),
    ph('cp/vtc35/g04_dong_tien.jpg', T(9), cap='công ty kim loại quý', capc='yellow', y=0.31, w=0.58),
    tx('MCINTYRE · SPROTT', T(9), y=0.5, c='white', size=46, maxw=0.92),
    tx('→ ĐẨY VÀNG TĂNG', T(9, 2), y=0.59, c='lime', size=50, maxw=0.92),
    box('KHÔNG PHẢI NGƯỜI ĐỨNG NGOÀI', T(10, 1), y=0.69, c='red', size=36, maxw=0.92),
]))
B.append(dict(**{'from': T(11)}, items=[
    chip('MẶT CÒN LẠI', T(11), y=0.13),
    ph(P + 'g04_khien_vang.jpg', T(11), cap='lá chắn có vết nứt', capc='red', y=0.31, w=0.58),
    tx('LÁ CHẮN HOÀN HẢO?', T(11, 1), y=0.5, c='white', size=46, maxw=0.92),
    tx('SAO GIẢM MẠNH?', T(11, 2), y=0.59, c='red', size=54),
    tx('FED TĂNG LÃI · ĐÔ ĐƯỢC ĐỠ', T(12, 1), y=0.68, c='yellow', size=38, maxw=0.92),
    box('DÀI HẠN ≠ TỪNG THÁNG', T(13, 1), y=0.77, c='lime', size=42, maxw=0.92),
]))
B.append(dict(**{'from': T(14)}, trans='through', items=[
    chip('PHÉP THỬ VÍ TIỀN', T(14), y=0.13),
    ph('cp/vtc30/g02_quay_vang.jpg', T(14), cap='vàng miếng SJC', capc='yellow', y=0.31, w=0.58),
    tx('MUA 135,5 TRIỆU', T(14, 3), y=0.5, c='white', size=52),
    tx('BÁN 131,5 TRIỆU', T(15), y=0.6, c='yellow', size=52),
    box('−4 TRIỆU', T(16), y=0.71, c='red', size=76),
]))
B.append(dict(**{'from': T(17)}, items=[
    chip('LẠM PHÁT 4%/NĂM', T(17), y=0.13),
    ph('cp/vtc30/g01_dung_yen.jpg', T(17), cap='giá vàng đứng yên', capc='red', y=0.31, w=0.58),
    tx('GIẢ SỬ LẠM PHÁT 4%', T(17), y=0.5, c='white', size=44, maxw=0.92),
    tx('MẤT SỨC MUA', T(17, 1), y=0.6, c='red', size=56),
    tx('+ CHỊU CHÊNH LỆCH', T(17, 2), y=0.7, c='yellow', size=48),
]))
B.append(dict(**{'from': T(18)}, trans='through', items=[
    chip('GIỮ VÀNG ĐỂ LÀM GÌ?', T(18), y=0.13),
    ph(P + 'g05_ba_ngan.jpg', T(18), cap='tiền mặt · tiền gửi · vàng', capc='lime', y=0.31, w=0.58),
    tx('LÀM GIÀU NHANH = CƯỢC GIÁ', T(19), y=0.5, c='red', size=38, maxw=0.92),
    tx('PHÒNG THÂN = 1 PHẦN TIẾT KIỆM', T(20, 1), y=0.59, c='lime', size=34, maxw=0.92),
    box('KHÔNG DỒN HẾT 1 CHỖ', T(21), y=0.69, c='yellow', size=46, maxw=0.92),
]))
B.append(dict(**{'from': T(22)}, trans='through', zoom=1.0, items=[
    chip('BẠN NGHĨ SAO?', T(22), y=0.13),
    ph('cp/vtc58/g04_tu_hoi.jpg', T(22), capc='yellow', y=0.27, w=0.5),
    tx('TRƯỚC KHI HỎI: LÊN BAO NHIÊU?', T(22), y=0.45, c='white', size=34, maxw=0.92),
    tx('MÌNH ĐANG SỢ ĐIỀU GÌ?', T(22, 1), y=0.52, c='yellow', size=44, maxw=0.92),
    tx('KIẾM THÊM HAY KHỎI MẤT?', T(23), y=0.6, c='lime', size=42, maxw=0.92),
    tx(DIS, T(24), y=0.7, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
