"""vtc58 – "Vàng thế giới rơi, SJC vẫn đứng giá: ai trả tiền cho khoảng cách 20 triệu?" (KỊCH BẢN NHÂN VIÊN – Drive "2312_TRUA_FF_GIA VANG TG ROI, VANG SJC VAN DUNG GIA", giữ nguyên văn, chỉ đổi cách viết số) – @firefighter88888, trưa 23/12/2026.
Dùng: python3 vtc58_the_gioi_roi_sjc_dung.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc58/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('THẾ GIỚI RƠI · SJC ĐỨNG', 0, y=0.13),
    ph('cp/vtc30/g01_dung_yen.jpg', 0, cap='vàng đứng yên', capc='yellow', y=0.31, w=0.6),
    tx('THẾ GIỚI: GIẢM', T(0), x=0.5, y=0.5, c='red', size=50),
    tx('SJC: ĐỨNG GIÁ', T(0, 1), x=0.5, y=0.58, c='yellow', size=50),
    box('CÁCH NHAU HƠN 20 TRIỆU', T(1), y=0.68, c='red', size=44),
]))
B.append(dict(**{'from': T(2)}, trans='through', items=[
    chip('CƠ HỘI HAY CÁI GIÁ?', T(2), y=0.13),
    ph(P + 'g02_tiem_dong.jpg', T(2), cap='tiệm vàng sáng nay', capc='yellow', y=0.3, w=0.6),
    tx('MUA GIÁ RẺ?', T(2), y=0.48, c='lime', size=56),
    tx('HAY TRẢ THÊM TIỀN?', T(2, 1), y=0.56, c='red', size=52),
    tx('KHÔNG KHUYÊN MUA HAY BÁN', T(3), y=0.64, size=34),
    box('SJC GẦN NHƯ KHÔNG ĐỔI', T(4, 2), y=0.72, c='yellow', size=42),
]))
B.append(dict(**{'from': T(5)}, items=[
    chip('SÁNG 23/12', T(5), y=0.13),
    ph('cp/vtc30/g02_quay_vang.jpg', T(5), cap='bảng giá SJC', capc='yellow', y=0.3, w=0.56),
    tx('MUA 130,5', T(5, 1), x=0.3, y=0.48, c='lime', size=54),
    tx('BÁN 134,5', T(5, 1, 2.4), x=0.72, y=0.48, c='red', size=54),
    tx('THẾ GIỚI QUY ĐỔI', T(6, 0), y=0.57, size=40),
    tx('~113,67 TRIỆU', T(6, 1), y=0.65, c='yellow', size=66),
    box('KHÁC BIỆT TỪ ĐÂU?', T(7), y=0.75, c='red', size=44),
]))
B.append(dict(**{'from': T(8)}, trans='through', items=[
    chip('3 SỨC ÉP · TRÁI PHIẾU', T(8), y=0.13),
    ph(P + 'g05_ba_luc_ep.jpg', T(8), cap='sức ép từ ba phía', capc='red', y=0.3, w=0.58),
    tx('LỢI SUẤT MỸ 10 NĂM', T(9, 1), y=0.48, size=44),
    tx('> 5%', T(9, 1, 2.0), y=0.56, c='red', size=90),
    box('VÀNG KHÔNG TRẢ LÃI', T(10, 1), y=0.67, c='yellow', size=44),
]))
B.append(dict(**{'from': T(11)}, items=[
    chip('USD MẠNH · FED', T(11), y=0.13),
    ph('cp/vtc49/g01_do_la_de.jpg', T(11), cap='đô la đè vàng', capc='red', y=0.3, w=0.56),
    tx('2 · USD MẠNH LÊN', T(11, 1), y=0.48, c='yellow', size=50),
    tx('3 · FED CÓ THỂ TĂNG LÃI', T(12, 1), y=0.56, c='red', size=44, maxw=0.9),
    box('ÁP LỰC LÊN KIM LOẠI QUÝ', T(13), y=0.66, c='red', size=40),
]))
B.append(dict(**{'from': T(14)}, trans='through', items=[
    chip('CÒN TRONG NƯỚC?', T(14), y=0.13),
    ph('cp/vtc46/g01_tiem_vang.jpg', T(14), cap='thị trường riêng', capc='yellow', y=0.3, w=0.56),
    tx('CUNG CẦU NỘI ĐỊA', T(16), y=0.48, size=46),
    tx('NGUỒN CUNG', T(16, 1), y=0.555, size=46),
    tx('CƠ CHẾ + CHÊNH LỆCH RIÊNG', T(16, 2), y=0.63, size=40, maxw=0.9),
    box('KHÔNG GIẢM TƯƠNG ỨNG', T(17, 1), y=0.72, c='red', size=42),
]))
B.append(dict(**{'from': T(18)}, items=[
    chip('PHÉP TÍNH 1', T(18), y=0.13),
    ph(P + 'g03_cau_vang.jpg', T(18), cap='khoảng cách', capc='red', y=0.3, w=0.58),
    tx('SJC 134,5', T(19, 1), x=0.28, y=0.48, c='red', size=52),
    tx('TG 113,67', T(19, 2), x=0.72, y=0.48, c='lime', size=52),
    tx('CÁCH 20,83 TRIỆU', T(20), y=0.57, c='yellow', size=62),
    box('CAO HƠN ~18,3%', T(21), y=0.67, c='red', size=50),
]))
B.append(dict(**{'from': T(22)}, trans='through', items=[
    chip('PHÉP TÍNH 2 · 5 LƯỢNG', T(22), y=0.13),
    ph(P + 'g01_nam_luong.jpg', T(22), cap='mua 5 lượng', capc='yellow', y=0.3, w=0.58),
    tx('MUA: 672,5 TRIỆU', T(22, 2), y=0.48, c='yellow', size=54),
    tx('BÁN NGAY: 652,5 TRIỆU', T(23, 1), y=0.56, c='lime', size=50, maxw=0.9),
    box('MẤT 20 TRIỆU', T(24), y=0.66, c='red', size=56),
]))
B.append(dict(**{'from': T(25)}, items=[
    chip('PHÉP TÍNH 3', T(25), y=0.13),
    ph('cp/vtc37/g03_vang_truot.jpg', T(25), cap='nếu thế giới giảm tiếp', capc='red', y=0.3, w=0.56),
    tx('THẾ GIỚI -5%', T(25, 1), y=0.48, c='red', size=60),
    tx('TRONG NƯỚC CHƯA ĐỔI', T(25, 2), y=0.56, size=46),
    box('KHOẢNG CÁCH RỘNG HƠN', T(25, 3), y=0.65, c='red', size=42),
    tx('CƯỢC 2 THỨ: GIÁ + KHOẢNG CÁCH', T(26, 1), y=0.74, c='yellow', size=34, maxw=0.9),
]))
B.append(dict(**{'from': T(27)}, trans='through', items=[
    chip('TỰ HỎI TRƯỚC KHI MUA', T(27), y=0.13),
    ph(P + 'g04_tu_hoi.jpg', T(27), cap='mình đang mua gì?', capc='yellow', y=0.3, w=0.56),
    tx('GIÁ TRỊ CỦA VÀNG?', T(27, 2), y=0.48, c='lime', size=52),
    tx('HAY TIỀN CHÊNH LỆCH?', T(27, 2, 2.6), y=0.56, c='red', size=50),
    box('20 TRIỆU THU HẸP: CHỊU ĐƯỢC?', T(28), y=0.66, c='yellow', size=36, maxw=0.9),
]))
B.append(dict(**{'from': T(29)}, trans='through', zoom=1.0, items=[
    chip('THEO BẠN?', T(29), y=0.13),
    ph('cp/vtc35/g05_binh_tinh.jpg', T(29), capc='yellow', y=0.27, w=0.5),
    tx('SỨC CẦU THẬT SỰ MẠNH?', T(29, 1), y=0.45, c='lime', size=44, maxw=0.9),
    tx('HAY CHƯA PHẢN ÁNH HẾT?', T(29, 2), y=0.53, c='red', size=44, maxw=0.9),
    tx(DIS, T(30), y=0.66, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
