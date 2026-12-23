"""vtc59 – "Có nên mua vàng hay gom USD cuối năm nay?" (KỊCH BẢN NHÂN VIÊN – Drive "2312_TOI_FN_ CO NEN MUA VANG HAY GOM USD VÀO CUOI NAM NAY", giữ nguyên văn, chỉ đổi cách viết số) – @financialnews88888, tối 23/12/2026.
Dùng: python3 vtc59_lo_xo_vang_usd.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc59/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('VÀNG HAY USD?', 0, y=0.13),
    ph('cp/vtc35/g02_nen_lo_xo.jpg', 0, cap='lò xo hai đầu', capc='yellow', y=0.31, w=0.6),
    tx('23/12', T(0), y=0.5, c='yellow', size=64),
    tx('CẦM VÀNG: SỢ SẬP', T(1), y=0.58, c='red', size=48),
    tx('CẦM TIỀN: SỢ TĂNG', T(1, 1), y=0.655, c='lime', size=48),
    box('KHÔNG KHUYÊN MUA HAY BÁN', T(2, 1), y=0.74, c='yellow', size=38, maxw=0.9),
]))
B.append(dict(**{'from': T(3)}, trans='through', items=[
    chip('TỶ GIÁ SÁNG NAY', T(3), y=0.13),
    ph(P + 'g01_bang_ty_gia.jpg', T(3), cap='bảng điện tử', capc='yellow', y=0.3, w=0.6),
    tx('TRUNG TÂM ↑ 26.958', T(3, 2), y=0.48, c='lime', size=50),
    tx('NGÂN HÀNG ↓ 26.275–26.291', T(3, 3), y=0.56, c='red', size=42, maxw=0.9),
    tx('TỰ DO ~26.280', T(4), y=0.64, c='yellow', size=48),
    box('NGHỊCH LÝ', T(3, 1), y=0.73, c='red', size=50),
]))
B.append(dict(**{'from': T(5)}, items=[
    chip('VÀNG ĐỨNG IM', T(5), y=0.13),
    ph('cp/vtc30/g01_dung_yen.jpg', T(5), cap='yên ắng lạ thường', capc='yellow', y=0.3, w=0.58),
    tx('THẾ GIỚI ~3.596 USD', T(5, 1), y=0.48, c='yellow', size=54),
    tx('SJC 134,5 TRIỆU', T(5, 2), y=0.56, c='red', size=56),
    box('VÌ SAO YÊN ẮNG?', T(6), y=0.67, c='lime', size=48),
]))
B.append(dict(**{'from': T(7)}, trans='through', items=[
    chip('LÒ XO NÉN 2 PHÍA', T(7), y=0.13),
    ph('cp/vtc49/g03_lo_xo_cang.jpg', T(7), cap='bị nén chặt', capc='red', y=0.3, w=0.58),
    tx('ĐẦU 1 · FED', T(8), y=0.48, c='red', size=60),
    tx('DXY 106,16', T(8, 3), y=0.57, c='yellow', size=70),
    box('SÁT ĐỈNH TỪ 2/2025', T(8, 4), y=0.67, c='red', size=44),
]))
B.append(dict(**{'from': T(9)}, items=[
    chip('LÃI SUẤT FED', T(9), y=0.13),
    ph('cp/vtc39/g03_lai_suat.jpg', T(9), cap='ngân hàng trung ương', capc='red', y=0.3, w=0.56),
    tx('THÁNG 12: +0,25%', T(9), y=0.48, c='red', size=56),
    tx('2027: THÊM 0,5%?', T(9, 1), y=0.56, c='yellow', size=56),
    box('TRỌNG LỰC KÉO VÀNG XUỐNG', T(10), y=0.66, c='red', size=38, maxw=0.9),
]))
B.append(dict(**{'from': T(11)}, trans='through', items=[
    chip('ĐẦU 2 · TRUNG ĐÔNG', T(11), y=0.13),
    ph(P + 'g02_trung_dong.jpg', T(11), cap='căng thẳng leo thang', capc='red', y=0.3, w=0.6),
    tx('KÉO VÀNG ĐI LÊN', T(11), y=0.48, c='lime', size=56),
    tx('LO ĐỨT GÃY NĂNG LƯỢNG', T(12), y=0.56, size=44, maxw=0.9),
    box('TIỀN LỚN Ở LẠI TRÚ ẨN', T(12, 0, 2.5), y=0.65, c='yellow', size=42),
    tx('CHỜ PCE LÕI MỸ HÔM NAY', T(13, 1), y=0.74, c='red', size=38, maxw=0.9),
]))
B.append(dict(**{'from': T(14)}, items=[
    chip('NHƯNG KHOAN!', T(14), y=0.13),
    ph(P + 'g03_bay_vi_tien.jpg', T(14), cap='cái bẫy trong túi tiền', capc='red', y=0.3, w=0.6),
    tx('THẾ GIỚI MỚI LÀ 1 PHẦN', T(14, 1), y=0.49, size=44, maxw=0.9),
    box('BẪY Ở NGAY VIỆT NAM', T(15), y=0.59, c='red', size=50),
]))
B.append(dict(**{'from': T(16)}, trans='through', items=[
    chip('PHÉP TÍNH 1', T(16), y=0.13),
    ph('cp/vtc30/g02_quay_vang.jpg', T(16), cap='bảng giá sáng 23/12', capc='yellow', y=0.3, w=0.56),
    tx('MUA 130,5', T(16, 2), x=0.3, y=0.48, c='lime', size=54),
    tx('BÁN 134,5', T(16, 3), x=0.72, y=0.48, c='red', size=54),
    tx('CHÊNH 4 TRIỆU', T(17), y=0.57, c='yellow', size=60),
    box('VỪA MUA ĐÃ ÂM > 3%', T(17, 2), y=0.66, c='red', size=46),
    tx('NHẪN PNJ 124,5–129 · ÂM 4,5', T(18, 1), y=0.75, size=36, maxw=0.9),
]))
B.append(dict(**{'from': T(19)}, items=[
    chip('PHÉP TÍNH 2', T(19), y=0.13),
    ph('cp/vtc37/g03_vang_truot.jpg', T(19), cap='nếu thế giới rung lắc', capc='red', y=0.3, w=0.56),
    tx('THẾ GIỚI -10%', T(19, 1), y=0.48, c='red', size=62),
    tx('BỐC HƠI ~13,5 TRIỆU', T(19, 2), y=0.56, c='yellow', size=50),
    tx('+ 4 TRIỆU CHÊNH LỆCH', T(20), y=0.635, size=46),
    box('LỖ GẦN 17,5 TRIỆU / LƯỢNG', T(20, 1), y=0.72, c='red', size=42, maxw=0.9),
]))
B.append(dict(**{'from': T(21)}, trans='through', items=[
    chip('BÌNH TĨNH', T(21), y=0.13),
    ph('cp/vtc35/g05_binh_tinh.jpg', T(21), cap='quản trị rủi ro', capc='lime', y=0.3, w=0.56),
    tx('QUẢN TRỊ RỦI RO', T(22, 1), y=0.48, c='lime', size=56),
    tx('> NÓNG VỘI', T(22, 1, 1.5), y=0.56, c='red', size=56),
    box('TIỀN CẦN DÙNG TRƯỚC TẾT?', T(23, 3), y=0.66, c='yellow', size=40, maxw=0.9),
]))
B.append(dict(**{'from': T(24)}, trans='through', zoom=1.0, items=[
    chip('CÒN BẠN?', T(24), y=0.13),
    ph(P + 'g04_ba_lua_chon.jpg', T(24), capc='yellow', y=0.27, w=0.5),
    tx('ÔM VÀNG', T(24, 1), y=0.45, c='yellow', size=50),
    tx('GIỮ USD', T(24, 2), y=0.52, c='lime', size=50),
    tx('GỬI NGÂN HÀNG', T(24, 3), y=0.59, size=50),
    tx(DIS, T(25), y=0.7, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
