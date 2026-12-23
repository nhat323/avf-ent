"""vtc60 – "Mua vàng chưa kịp tăng đã mất 4 triệu: cái bẫy nằm ở đâu?" (KỊCH BẢN NHÂN VIÊN – Drive "2312_TOI_FF_ VANG CHUA KIP TANG ĐA MAT 4TR", giữ nguyên văn, chỉ đổi cách viết số) – @firefighter88888, tối 23/12/2026.
Dùng: python3 vtc60_mat_4_trieu.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc60/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('CHƯA TĂNG ĐÃ MẤT 4 TRIỆU', 0, y=0.13),
    ph(P + 'g01_mat_ngay.jpg', 0, cap='lỗ ngay khi vừa mua', capc='red', y=0.31, w=0.6),
    tx('VÀNG KHÔNG GIẢM', T(0), y=0.5, c='lime', size=52),
    tx('= KHÔNG MẤT TIỀN?', T(0, 0, 1.6), y=0.58, c='yellow', size=50),
    box('SAI RỒI!', T(1), y=0.68, c='red', size=64),
]))
B.append(dict(**{'from': T(2)}, trans='through', items=[
    chip('KHOẢN LỖ VÔ HÌNH', T(2), y=0.13),
    ph('cp/vtc27/g04_bay.jpg', T(2), cap='giá chưa hề đổi', capc='yellow', y=0.3, w=0.58),
    tx('LỖ NGAY KHI MUA', T(2), y=0.48, c='red', size=56),
    tx('CÓ THỂ HÀNG CHỤC TRIỆU', T(3), y=0.56, c='yellow', size=46, maxw=0.9),
    tx('KHÔNG KHUYÊN MUA HAY ĐỨNG NGOÀI', T(4), y=0.64, size=32, maxw=0.9),
    box('CHÊNH MUA VÀO – BÁN RA', T(5, 2), y=0.73, c='red', size=42),
]))
B.append(dict(**{'from': T(6)}, items=[
    chip('SJC NGÀY 23/12', T(6), y=0.13),
    ph(P + 'g02_hai_muc_gia.jpg', T(6), cap='hai mức giá', capc='yellow', y=0.3, w=0.58),
    tx('MUA 130,5', T(6, 1), x=0.3, y=0.48, c='lime', size=54),
    tx('BÁN 134,5', T(6, 1, 2.6), x=0.72, y=0.48, c='red', size=54),
    tx('MUA RỒI BÁN NGAY', T(7), y=0.57, size=46),
    box('MẤT 4 TRIỆU / LƯỢNG', T(7, 1), y=0.66, c='red', size=50),
    tx('MỚI LÀ CHI PHÍ ĐẦU TIÊN', T(8), y=0.75, c='yellow', size=38),
]))
B.append(dict(**{'from': T(9)}, trans='through', items=[
    chip('HỎI ĐÚNG CÂU', T(9), y=0.13),
    ph('cp/vtc29/g03_cho_tin.jpg', T(9), cap='mai tăng hay giảm?', capc='yellow', y=0.3, w=0.56),
    tx('MAI TĂNG HAY GIẢM?', T(9, 1), y=0.48, c='lime', size=50),
    tx('NẾU SAI, MẤT BAO NHIÊU?', T(10, 1), y=0.57, c='red', size=48, maxw=0.9),
]))
B.append(dict(**{'from': T(11)}, items=[
    chip('THẾ GIỚI GIẢM', T(11), y=0.13),
    ph('cp/vtc49/g01_do_la_de.jpg', T(11), cap='đô la đè vàng', capc='red', y=0.3, w=0.56),
    tx('~3.591,6 USD', T(11, 1), y=0.48, c='red', size=64),
    tx('LỢI SUẤT ↑ · USD ↑ · FED', T(12), y=0.56, c='yellow', size=42, maxw=0.9),
    tx('TRONG NƯỚC: ĐI NGANG', T(13, 1), y=0.64, size=46),
    box('GIÁ BÁN VẪN RẤT CAO', T(14, 1), y=0.73, c='red', size=44),
]))
B.append(dict(**{'from': T(15)}, trans='through', items=[
    chip('CÁI BẪY Ở GIỮA', T(15), y=0.13),
    ph(P + 'g04_ban_lai.jpg', T(15), cap='bán lại cho cửa hàng', capc='red', y=0.3, w=0.58),
    tx('GIỮA MUA VÀO – BÁN RA', T(15), y=0.48, c='yellow', size=46),
    box('NGƯỜI BÁN KHÔNG NHẬN GIÁ NIÊM YẾT BÁN', T(16), y=0.58, c='red', size=34, maxw=0.9),
]))
B.append(dict(**{'from': T(17)}, items=[
    chip('PHÉP TÍNH 1 · 1 LƯỢNG', T(17), y=0.13),
    ph('cp/vtc32/g04_quay_ban.jpg', T(17), cap='tính bằng tiền thật', capc='yellow', y=0.3, w=0.56),
    tx('MUA 134,5', T(18, 1), x=0.3, y=0.48, c='red', size=54),
    tx('BÁN 130,5', T(19), x=0.72, y=0.48, c='lime', size=54),
    tx('MẤT 4 TRIỆU', T(19, 1), y=0.57, c='yellow', size=60),
    box('≈ GẦN 3%', T(19, 2), y=0.67, c='red', size=56),
]))
B.append(dict(**{'from': T(20)}, trans='through', items=[
    chip('PHÉP TÍNH 2 · 5 LƯỢNG', T(20), y=0.13),
    ph('cp/vtc58/g01_nam_luong.jpg', T(20), cap='mua 5 lượng', capc='yellow', y=0.3, w=0.58),
    tx('MUA: 672,5 TRIỆU', T(20, 2), y=0.48, c='yellow', size=54),
    tx('BÁN NGAY: 652,5 TRIỆU', T(21), y=0.56, c='lime', size=50, maxw=0.9),
    box('MẤT 20 TRIỆU', T(22), y=0.66, c='red', size=56),
]))
B.append(dict(**{'from': T(23)}, items=[
    chip('PHÉP TÍNH 3 · 1 TỶ', T(23), y=0.13),
    ph(P + 'g03_mot_ty.jpg', T(23), cap='bỏ ra 1 tỷ', capc='yellow', y=0.3, w=0.58),
    tx('1 TỶ ĐỒNG', T(23, 1), y=0.48, c='yellow', size=62),
    box('CHÊNH LỆCH ≈ GẦN 30 TRIỆU', T(24, 1), y=0.58, c='red', size=42, maxw=0.9),
    tx('HÒA VỐN: GIÁ MUA VÀO PHẢI TĂNG ĐỦ', T(25, 1), y=0.68, size=34, maxw=0.9),
]))
B.append(dict(**{'from': T(26)}, trans='through', items=[
    chip('TRƯỚC KHI XUỐNG TIỀN', T(26), y=0.13),
    ph('cp/vtc42/g04_thoi_gian.jpg', T(26), cap='thời gian nắm giữ', capc='lime', y=0.3, w=0.56),
    tx('KHÔNG PHẢI MAI TĂNG LÀ LÃI', T(26, 1), y=0.48, c='red', size=40, maxw=0.9),
    tx('ĐỦ THỜI GIAN GIỮ?', T(27, 2), y=0.57, c='lime', size=50),
    box('CÓ PHẢI BÁN LẤY TIỀN?', T(28, 1), y=0.66, c='yellow', size=44),
]))
B.append(dict(**{'from': T(29)}, trans='through', zoom=1.0, items=[
    chip('THEO BẠN?', T(29), y=0.13),
    ph('cp/vtc37/g03_vang_truot.jpg', T(29), capc='yellow', y=0.27, w=0.5),
    tx('GIÁ GIẢM MẠNH?', T(29, 1), y=0.45, c='red', size=50),
    tx('HAY MUA GIÁ QUÁ CAO?', T(29, 2), y=0.53, c='yellow', size=46, maxw=0.9),
    tx(DIS, T(29, 2, 3.0), y=0.66, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
