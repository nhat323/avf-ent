"""vtc83 – "Bom nổ, vàng vẫn giảm" (KỊCH BẢN NHÂN VIÊN – Drive "2912_TOI_FF_ BOM NO, VANG VAN GIAM", giữ nguyên văn, chỉ đổi cách viết số; giọng Vbee Mạnh Dũng) – @firefighter88888, tối 29/12/2026.
Dùng: python3 vtc83_bom_no_vang_van_giam.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc83/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('BOM NỔ, VÀNG VẪN GIẢM', 0, y=0.13),
    ph(P + 'g01_tin_nong.jpg', 0, cap='"sắp đánh nhau, mua vàng đi!"', capc='yellow', y=0.31, w=0.6),
    tx('NGHE HỢP LÝ?', T(1), y=0.5, c='white', size=56),
    tx('MÁY BAY NÉM BOM', T(2), y=0.59, c='red', size=52),
    box('GIÁ VÀNG… ĐI XUỐNG', T(3), y=0.7, c='red', size=52, maxw=0.92),
    tx('LẠ THẬT.', T(4), y=0.8, c='yellow', size=48),
]))
B.append(dict(**{'from': T(5)}, trans='through', items=[
    chip('NGHE 3 PHÚT ĐÃ', T(5), y=0.13),
    ph(P + 'g06_cham_lai.jpg', T(5), cap='đừng vội vì tin nóng', capc='yellow', y=0.31, w=0.58),
    tx('KHÔNG BÁN VÀNG · KHÔNG XÚI BÁN', T(6), y=0.5, c='white', size=36, maxw=0.92),
    tx('KHÔNG BÀN CHÍNH TRỊ', T(7), y=0.59, c='white', size=44, maxw=0.92),
    box('XEM TIỀN CHẠY ĐI ĐÂU', T(8), y=0.69, c='lime', size=48, maxw=0.92),
]))
B.append(dict(**{'from': T(9)}, items=[
    chip('NGÀY 28/12', T(9), y=0.13),
    ph(P + 'g02_cang_dem.jpg', T(9, 1), cap='Havana, thủ đô Cuba', capc='yellow', y=0.31, w=0.6),
    tx('MỸ NÉM BOM CƠ SỞ QUÂN SỰ', T(9, 1), y=0.5, c='white', size=40, maxw=0.92),
    tx('LẼ THƯỜNG: TÌM ĐẾN VÀNG', T(10, 1), y=0.6, c='yellow', size=42, maxw=0.92),
    box('VÀNG = CHỖ TRÚ ẨN', T(10, 2), y=0.7, c='lime', size=50, maxw=0.92),
]))
B.append(dict(**{'from': T(11)}, trans='through', items=[
    chip('NHƯNG HÔM ĐÓ', T(11), y=0.13),
    ph(P + 'g03_vang_giam.jpg', T(11), cap='vàng trượt dốc', capc='red', y=0.3, w=0.58),
    tx('−1,2%', T(11, 1), y=0.5, c='red', size=110),
    box('DƯỚI 3.600 USD/OUNCE', T(11, 2), y=0.63, c='red', size=46, maxw=0.92),
    tx('1 OUNCE ≈ 31 GRAM', T(12, 1), y=0.73, c='white', size=44),
]))
B.append(dict(**{'from': T(13)}, items=[
    chip('LÝ DO TẠI SAO?', T(13), y=0.13),
    ph(P + 'g04_chay_sang_do.jpg', T(14), cap='chạy sang giữ đô la', capc='lime', y=0.31, w=0.58),
    tx('1. GIỮ ĐÔ LA', T(14), y=0.5, c='lime', size=52),
    tx('2. LO FED CÒN TĂNG LÃI SUẤT', T(15), y=0.6, c='yellow', size=38, maxw=0.92),
    tx('GIỮ ĐÔ CÓ LÃI · ÔM VÀNG THÌ KHÔNG', T(16, 1), y=0.7, c='white', size=32, maxw=0.92),
    box('BẠN CHỌN CÁI NÀO?', T(17), y=0.8, c='red', size=46),
]))
B.append(dict(**{'from': T(18)}, trans='through', items=[
    chip('KHOAN ĐÃ', T(18), y=0.13),
    ph('cp/vtc39/g02_do_la.jpg', T(18), cap='lãi suất vs nỗi sợ', capc='yellow', y=0.31, w=0.58),
    tx('ĐỪNG VỘI BẢO VÀNG HẾT THỜI', T(18, 1), y=0.5, c='white', size=38, maxw=0.92),
    tx('1 PHIÊN GIẢM CHƯA NÓI LÊN ĐIỀU ĐÓ', T(19), y=0.59, c='yellow', size=34, maxw=0.92),
    box('TIỀN LÃI THẮNG NỖI SỢ', T(20, 1), y=0.69, c='lime', size=46, maxw=0.92),
]))
B.append(dict(**{'from': T(21)}, items=[
    chip('TÍNH CHUYỆN VÍ MÌNH', T(21), y=0.13),
    ph(P + 'g05_vi_mat.jpg', T(21), cap='giảm 1,2% như thế giới', capc='yellow', y=0.3, w=0.56),
    tx('100 TRIỆU → 98,8 TRIỆU', T(22, 2), y=0.48, c='white', size=46, maxw=0.92),
    tx('500 TRIỆU', T(23), y=0.58, c='white', size=56),
    box('BAY 6 TRIỆU / 1 PHIÊN', T(23, 0, 1.0), y=0.69, c='red', size=50, maxw=0.92),
]))
B.append(dict(**{'from': T(24)}, trans='through', items=[
    chip('HAY BỊ QUÊN', T(24), y=0.13),
    ph('cp/vtc30/g02_quay_vang.jpg', T(24), cap='giả sử', capc='yellow', y=0.3, w=0.56),
    tx('TIỆM BÁN 134 TRIỆU', T(25), y=0.48, c='yellow', size=50, maxw=0.92),
    tx('MUA LẠI 130 TRIỆU', T(25, 1), y=0.57, c='white', size=50, maxw=0.92),
    box('MUA XONG BÁN NGAY: −4 TRIỆU', T(26, 2), y=0.68, c='red', size=40, maxw=0.92),
    tx('CỠ 3% – ĐAU HƠN PHIÊN GIẢM', T(26, 3), y=0.78, c='white', size=36, maxw=0.92),
]))
B.append(dict(**{'from': T(27)}, trans='through', zoom=1.0, items=[
    chip('CHẬM LẠI MỘT NHỊP', T(27), y=0.13),
    ph('cp/vtc71/g02_ham_tru_an.jpg', T(27), capc='yellow', y=0.27, w=0.5),
    tx('PHÒNG NĂM KHÓ KHĂN?', T(28), y=0.44, c='lime', size=42, maxw=0.92),
    tx('HAY SỢ CHẬM CHÂN?', T(28, 1), y=0.52, c='yellow', size=44, maxw=0.92),
    tx('MAI GIẢM NỮA, CÓ CẦN RÚT TIỀN?', T(29), y=0.6, c='white', size=34, maxw=0.92),
    box('ÔM VÀNG HAY TIỀN LÃI LÀ VUA?', T(30), y=0.69, c='red', size=36, maxw=0.92),
    tx(DIS, T(30, 2), y=0.79, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
