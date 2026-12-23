"""vtc57 – "Vứt tiền qua cửa sổ nếu bạn không biết 3 con số này!" (KỊCH BẢN NHÂN VIÊN – Drive "2312_TRUA_FN_ VUT TIEN QUA CUA SO NEU KHONG BIET 3 CON SO NAY", giữ nguyên văn, chỉ đổi cách viết số) – @financialnews88888, trưa 23/12/2026.
Dùng: python3 vtc57_vut_tien_3_con_so.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc57/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('23/12 · 3 CON SỐ', 0, y=0.13),
    ph(P + 'g02_nin_tho.jpg', 0, cap='đứng ngồi không yên', capc='red', y=0.31, w=0.6),
    tx('CẦM VÀNG: NÍN THỞ', T(1, 0), y=0.5, c='yellow', size=48),
    tx('CẦM TIỀN: NGỨA TAY', T(1, 1), y=0.58, c='lime', size=48),
    box('3 SỰ THẬT SAU BẢNG GIÁ', T(2, 2), y=0.68, c='red', size=44),
]))
B.append(dict(**{'from': T(3)}, trans='through', items=[
    chip('SỐ 1 · VỪA MUA ĐÃ ÂM', T(3), y=0.13),
    ph(P + 'g04_lo_von.jpg', T(3), cap='bán lại ngay', capc='red', y=0.3, w=0.58),
    tx('-4 ĐẾN -4,5 TRIỆU/LƯỢNG', T(3, 2), y=0.48, c='red', size=50, maxw=0.9),
    tx('SJC 130,5 – 134,5', T(4, 1), y=0.57, c='yellow', size=66),
    box('CHÊNH 4 TRIỆU', T(4, 1, 3.2), y=0.67, c='red', size=48),
]))
B.append(dict(**{'from': T(5)}, items=[
    chip('NHẪN TRƠN PNJ', T(5), y=0.13),
    ph('cp/vtc30/g05_nhan_vang.jpg', T(5), cap='nhẫn trơn', capc='yellow', y=0.3, w=0.56),
    tx('124,5 – 129', T(5, 0, 1.2), y=0.48, c='yellow', size=80),
    box('CHÊNH 4,5 TRIỆU', T(5, 0, 3.4), y=0.57, c='red', size=46),
    tx('BÁN LẠI NGAY: MẤT 3–3,5% VỐN', T(6, 1), y=0.66, c='red', size=40, maxw=0.9),
]))
B.append(dict(**{'from': T(7)}, trans='through', items=[
    chip('SỐ 2 · THẾ GIỚI NÍN THỞ', T(7), y=0.13),
    ph('cp/vtc33/g05_truoc_gio_tin.jpg', T(7), cap='chờ tin', capc='yellow', y=0.3, w=0.56),
    tx('SÁT 3.600 USD/OZ', T(7, 1), y=0.48, c='yellow', size=56),
    tx('3.595 – 3.597', T(8), y=0.56, size=64),
    box('HÔM NAY: PCE LÕI MỸ', T(9), y=0.66, c='red', size=46),
    tx('LỆCH KỲ VỌNG = RUNG LẮC MẠNH', T(10), y=0.75, size=36, maxw=0.9),
]))
B.append(dict(**{'from': T(11)}, items=[
    chip('SỐ 3 · USD & FED', T(11), y=0.13),
    ph(P + 'g03_dai_bang.jpg', T(11), cap='Fed vẫn "diều hâu"', capc='red', y=0.29, w=0.55),
    tx('DXY 106,16', T(12), y=0.47, c='yellow', size=80),
    tx('SÁT ĐỈNH TỪ THÁNG 2/2025', T(12, 1), y=0.55, size=38, maxw=0.9),
    tx('THÁNG 12: +0,25%', T(13), x=0.5, y=0.62, size=44),
    tx('2027: THÊM +0,5%', T(13, 1), y=0.69, c='red', size=44),
    box('LỰC CẢN KHỔNG LỒ', T(14), y=0.78, c='red', size=44),
]))
B.append(dict(**{'from': T(15)}, trans='through', items=[
    chip('NGHỊCH LÝ TRONG NƯỚC', T(15), y=0.13),
    ph('cp/vtc33/g04_giang_co.jpg', T(15), cap='kéo – đẩy', capc='yellow', y=0.3, w=0.6),
    tx('TỶ GIÁ TRUNG TÂM', T(16, 1), y=0.48, size=40),
    tx('26.958', T(16, 1, 1.4), y=0.56, c='yellow', size=86),
    tx('TRUNG ĐÔNG CĂNG THẲNG', T(16, 2), y=0.64, c='red', size=40),
    box('LÃI SUẤT FED vs ĐỊA CHÍNH TRỊ', T(17), y=0.73, c='red', size=34, maxw=0.9),
]))
B.append(dict(**{'from': T(18)}, items=[
    chip('NHẪN 9999 VÊNH NHAU', T(18), y=0.13),
    ph('cp/vtc34/g03_hai_tiem.jpg', T(18), cap='hai tiệm, hai giá', capc='yellow', y=0.3, w=0.58),
    tx('DOJI 129,8 – 133,8', T(18, 1), y=0.49, c='yellow', size=54),
    tx('PNJ 124,5 – 129', T(18, 2), y=0.57, c='lime', size=54),
    box('DỄ MUA ĐẮT TỪ VẠCH XUẤT PHÁT', T(19, 1), y=0.67, c='red', size=34, maxw=0.9),
]))
B.append(dict(**{'from': T(20)}, trans='through', items=[
    chip('RỦI RO LỚN NHẤT', T(20), y=0.13),
    ph(P + 'g01_cua_so.jpg', T(20), cap='vứt tiền qua cửa sổ', capc='red', y=0.3, w=0.58),
    tx('KHÔNG TẤT TAY', T(20, 0, 0.8), y=0.48, c='yellow', size=56),
    tx('TIỀN CẦN GẤP', T(21, 1), y=0.56, c='red', size=54),
    box('+ CHÊNH 4–4,5 TRIỆU/LƯỢNG', T(21, 1, 2.0), y=0.65, c='red', size=36, maxw=0.9),
]))
B.append(dict(**{'from': T(22)}, trans='through', zoom=1.0, items=[
    chip('CÒN BẠN?', T(22), y=0.13),
    ph(P + 'g05_chon_lua.jpg', T(22), capc='yellow', y=0.27, w=0.5),
    tx('TIỀN MẶT', T(22, 1), x=0.28, y=0.45, c='lime', size=54),
    tx('HAY', T(22, 1, 0.8), x=0.5, y=0.45, size=36),
    tx('VÀNG?', T(22, 1, 1.4), x=0.73, y=0.45, c='yellow', size=54),
    tx('FOLLOW KÊNH ĐỂ CẬP NHẬT', T(23), y=0.55, size=40),
    tx(DIS, T(23, 0, 1.0), y=0.68, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
