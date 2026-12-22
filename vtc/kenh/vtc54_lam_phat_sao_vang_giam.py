"""vtc54 – "Lạm phát còn cao, sao năm nay vàng vẫn giảm?" (KỊCH BẢN NHÂN VIÊN – Drive "2212_TRUA_FF_ NGHICH LY VANG VA LAM PHAT", giữ nguyên văn, chỉ đổi cách viết số) – @firefighter88888, trưa 22/12/2026.
Dùng: python3 vtc54_lam_phat_sao_vang_giam.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc54/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('LẠM PHÁT & VÀNG', 0, y=0.13),
    ph(P + 'g01_cho_rau.jpg', 0, cap='giá cứ nhích lên', capc='red', y=0.31, w=0.6),
    tx('RAU', T(0, 0), x=0.2, y=0.5, c='red', size=50),
    tx('XĂNG', T(0, 1), x=0.47, y=0.5, c='red', size=50),
    tx('TIỀN NHÀ', T(0, 2), x=0.77, y=0.5, c='red', size=50),
    box('TIỀN MUA ĐƯỢC ÍT ĐI', T(0, 2, 2.4), y=0.6, c='yellow', size=46),
]))
B.append(dict(**{'from': T(1)}, trans='through', items=[
    chip('NGHỊCH LÝ NĂM NAY', T(1), y=0.13),
    ph('cp/vtc37/g03_vang_truot.jpg', T(1), cap='vàng lại giảm', capc='red', y=0.3, w=0.58),
    tx('NƠI GIỮ GIÁ TRỊ?', T(1, 0, 0.6), y=0.48, c='lime', size=52),
    tx('FED: LẠM PHÁT CÒN QUÁ CAO', T(2, 1), y=0.56, size=40, maxw=0.9),
    box('SAO VÀNG LẠI GIẢM?', T(2, 2), y=0.65, c='red', size=52),
]))
B.append(dict(**{'from': T(3)}, items=[
    chip('GIÁ TĂNG 3% MỖI NĂM', T(4), y=0.13),
    ph(P + 'g03_tien_tan.jpg', T(3), cap='sức mua bị cắt dần', capc='red', y=0.3, w=0.56),
    tx('100 TRIỆU', T(5), x=0.28, y=0.49, size=56),
    tx('10 NĂM SAU', T(5, 1), x=0.5, y=0.56, c='yellow', size=34),
    tx('≈ 74 TRIỆU', T(5, 1, 2.6), x=0.72, y=0.49, c='red', size=56),
    box('MẤT SỨC MUA ÂM THẦM', T(6), y=0.66, c='red', size=44),
]))
B.append(dict(**{'from': T(7)}, trans='through', items=[
    chip('ƯỚC TÍNH CỦA WGC', T(8), y=0.13),
    ph('cp/vtc24/g05_can_vang.jpg', T(7), cap='phản ứng rất nhỏ', capc='yellow', y=0.3, w=0.54),
    tx('LẠM PHÁT +2 ĐIỂM %', T(8, 1), y=0.48, c='yellow', size=50, maxw=0.9),
    tx('VÀNG CHỈ NHÍCH ~1%', T(8, 2), y=0.56, c='lime', size=62),
    box('THỨ MẠNH HƠN: LÃI SUẤT', T(9, 1), y=0.66, c='red', size=42),
]))
B.append(dict(**{'from': T(10)}, items=[
    chip('CÂU CHUYỆN NĂM NAY', T(10), y=0.13),
    ph('cp/vtc39/g03_lai_suat.jpg', T(10), cap='Fed nâng lãi suất', capc='red', y=0.29, w=0.52),
    tx('9/12: FED NÂNG LÊN', T(12), y=0.46, size=42),
    tx('4–4,25%', T(12, 0, 2.2), y=0.54, c='yellow', size=90),
    tx('2027: +0,5 ĐIỂM %', T(12, 1), y=0.62, size=42),
    box('THÁNG 1 TĂNG TIẾP: ~82%', T(13), y=0.71, c='red', size=40),
    tx('vàng không trả lãi: giữ càng "thiệt"', T(14), y=0.79, size=32, upper=False, maxw=0.9),
]))
B.append(dict(**{'from': T(15)}, trans='through', items=[
    chip('MỘT CUỘC KÉO CO', T(15), y=0.13),
    ph('cp/vtc33/g04_giang_co.jpg', T(15), cap='lạm phát vs lãi suất', capc='yellow', y=0.3, w=0.6),
    tx('LẠM PHÁT: KÉO LÊN CHÚT', T(16), y=0.5, c='lime', size=42, maxw=0.9),
    tx('LÃI SUẤT + ĐÔ LA: KÉO XUỐNG', T(17), y=0.58, c='red', size=40, maxw=0.9),
    box('KÉO XUỐNG ĐANG THẮNG', T(17, 0, 3.0), y=0.68, c='red', size=38),
]))
B.append(dict(**{'from': T(18)}, items=[
    chip('KỊCH BẢN WGC 2027', T(18), y=0.13),
    ph('cp/vtc33/g02_gia_dau.jpg', T(18), cap='xung đột Trung Đông', capc='red', y=0.3, w=0.56),
    tx('LẠM PHÁT DAI DẲNG', T(18, 1), y=0.48, size=46),
    tx('FED > 5%', T(18, 3), y=0.56, c='red', size=72),
    tx('VÀNG CÓ THỂ -10%', T(19), y=0.65, c='red', size=54),
    box('HẠ NHIỆT: ÁP LỰC NHẸ ĐI', T(20, 1), y=0.75, c='lime', size=34),
]))
B.append(dict(**{'from': T(21)}, trans='through', items=[
    chip('GIỚI HẠN VIDEO NÀY', T(21), y=0.13),
    ph(P + 'g04_dai_han.jpg', T(21), cap='dài hạn cần video khác', capc='yellow', y=0.3, w=0.56),
    tx('CHỈ LÀ SỐ LIỆU 2026', T(22), y=0.49, c='yellow', size=48),
    tx('NGẮN HẠN', T(22, 0, 2.6), y=0.56, size=46),
    box('ĐỪNG VỘI KẾT LUẬN TỪ 1 NĂM', T(24), y=0.66, c='red', size=38),
]))
B.append(dict(**{'from': T(25)}, trans='through', zoom=1.0, items=[
    chip('LẦN SAU ĐỌC TIN', T(25), y=0.13),
    ph('cp/vtc32/g05_nguoi_cho.jpg', T(25), capc='yellow', y=0.27, w=0.5),
    tx('ĐỪNG CHỈ HỎI: CAO HAY THẤP?', T(25, 1), y=0.44, size=36, maxw=0.9),
    tx('FED PHẢN ỨNG THẾ NÀO?', T(26, 1), y=0.52, c='yellow', size=46, maxw=0.9),
    tx('LÃI SUẤT ĐI VỀ ĐÂU?', T(26, 2), y=0.6, c='lime', size=46, maxw=0.9),
    tx(DIS, T(27), y=0.71, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
