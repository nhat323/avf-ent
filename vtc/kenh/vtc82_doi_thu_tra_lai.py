"""vtc82 – "Đối thủ trả lãi của vàng" (KỊCH BẢN NHÂN VIÊN – Drive "2912_TOI_FN_DOI THU TRA LAI CUA VANG", giữ nguyên văn, chỉ đổi cách viết số; giọng Vbee Mạnh Dũng) – @financialnews88888, tối 29/12/2026.
Dùng: python3 vtc82_doi_thu_tra_lai.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc82/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('ĐỐI THỦ CỦA VÀNG', 0, y=0.13),
    ph(P + 'g01_doi_thu.jpg', 0, cap='ít người để ý', capc='yellow', y=0.31, w=0.6),
    tx('KHÔNG LẤP LÁNH', T(1), y=0.5, c='white', size=50),
    tx('KHÔNG ĐEO ĐƯỢC', T(1, 1), y=0.59, c='white', size=50),
    box('TRẢ LÃI > 5%/NĂM', T(1, 2), y=0.7, c='lime', size=54),
]))
B.append(dict(**{'from': T(2)}, trans='through', items=[
    chip('TRÁI PHIẾU MỸ', T(2), y=0.13),
    ph('cp/vtc77/g04_giay_no.jpg', T(2), cap='tờ giấy vay nợ', capc='yellow', y=0.31, w=0.58),
    tx('BẠN CHO CHÍNH PHỦ MỸ VAY', T(3, 2), y=0.5, c='white', size=40, maxw=0.92),
    tx('HỌ TRẢ LÃI CHO BẠN', T(3, 3), y=0.59, c='lime', size=46, maxw=0.92),
    box('KHÔNG RỦ BẠN ĐI MUA', T(4, 1), y=0.69, c='red', size=46, maxw=0.92),
    tx('KHÔNG PHẢI AI CŨNG MUA ĐƯỢC · CÓ RỦI RO', T(5), y=0.78, c='yellow', size=30, maxw=0.92),
]))
B.append(dict(**{'from': T(6)}, items=[
    chip('LỢI SUẤT', T(6), y=0.13),
    ph('cp/vtc35/g03_trai_phieu.jpg', T(6), cap='trái phiếu vs vàng', capc='yellow', y=0.3, w=0.56),
    tx('28/12 · LOẠI 10 NĂM', T(7), y=0.48, c='white', size=46, maxw=0.92),
    tx('≈ 5,03%', T(7, 1), y=0.6, c='lime', size=96),
]))
B.append(dict(**{'from': T(8)}, trans='through', items=[
    chip('CÒN THỎI VÀNG?', T(8), y=0.13),
    ph(P + 'g02_ket_vang.jpg', T(8), cap='cất 10 năm vẫn vậy', capc='yellow', y=0.31, w=0.58),
    box('KHÔNG ĐẺ THÊM GAM NÀO', T(8, 1), y=0.5, c='red', size=44, maxw=0.92),
    tx('ĐÔ LA GẦN ĐỈNH 21 THÁNG', T(9, 1), y=0.61, c='yellow', size=42, maxw=0.92),
    tx('NGƯỜI NƯỚC KHÁC MUA THẤY ĐẮT HƠN', T(10, 1), y=0.7, c='white', size=32, maxw=0.92),
]))
B.append(dict(**{'from': T(11)}, items=[
    chip('THẾ THÌ ÔM VÀNG LÀM GÌ?', T(11), y=0.13),
    tx('TỪ TỪ.', T(12), y=0.27, c='yellow', size=80),
    ph(P + 'g04_lam_phat_an.jpg', T(13), cap='lạm phát ăn mòn', capc='red', y=0.45, w=0.56),
    tx('5% CHƯA TRỪ LẠM PHÁT', T(13), y=0.64, c='white', size=44, maxw=0.92),
]))
B.append(dict(**{'from': T(14)}, trans='through', items=[
    chip('LÃI THẬT', T(14), y=0.13),
    tx('NGÀY 22/12', T(14, 1), y=0.27, c='white', size=48),
    tx('2,86%', T(14, 1, 1.2), y=0.4, c='lime', size=110),
    tx('VẪN KHÁ – NHƯNG ĐÂU CÒN LÀ 5', T(15), y=0.53, c='yellow', size=38, maxw=0.92),
    ph('cp/vtc39/g05_dao_roi.jpg', T(16), y=0.7, w=0.44),
    box('BÁN TRƯỚC HẠN VẪN CÓ THỂ LỖ', T(16, 1), y=0.85, c='red', size=36, maxw=0.92),
]))
B.append(dict(**{'from': T(17)}, items=[
    chip('TÍNH THỬ', T(17), y=0.13),
    ph(P + 'g03_lai_moc.jpg', T(17), cap='chưa tính thuế, tỷ giá', capc='yellow', y=0.3, w=0.56),
    tx('≈ 100 TRIỆU ĐỒNG', T(18), y=0.48, c='white', size=52),
    box('LÃI 1 NĂM ≈ 5 TRIỆU', T(19), y=0.59, c='lime', size=52, maxw=0.92),
    tx('VÀNG PHẢI LÊN ≈ 105 TRIỆU MỚI HÒA', T(20, 1), y=0.7, c='yellow', size=34, maxw=0.92),
    tx('CHƯA KỂ CHÊNH LỆCH MUA BÁN', T(20, 2), y=0.78, c='white', size=32, maxw=0.92),
]))
B.append(dict(**{'from': T(21)}, trans='through', items=[
    chip('LÃI GỘP VÀO GỐC', T(21), y=0.13),
    tx('GIỮ NGUYÊN 3 NĂM', T(21, 1), y=0.3, c='white', size=52),
    tx('100 TRIỆU', T(21, 1), y=0.42, c='white', size=60),
    tx('→ GẦN 116 TRIỆU', T(21, 2), y=0.54, c='lime', size=66, maxw=0.92),
    ph('cp/vtc42/g05_can_do.jpg', T(21, 2), y=0.74, w=0.46),
]))
B.append(dict(**{'from': T(22)}, items=[
    chip('VÀNG THUA À?', T(22), y=0.13),
    tx('KHÔNG HẲN.', T(23), y=0.27, c='yellow', size=76),
    ph(P + 'g05_khien_vang.jpg', T(24), cap='tấm khiên hay cây tiền', capc='yellow', y=0.45, w=0.56),
    tx('VÀNG KHÔNG HỨA TRẢ LÃI', T(24), y=0.64, c='white', size=42, maxw=0.92),
    box('KHÔNG CẦN AI GIỮ LỜI HỨA TRẢ NỢ', T(24, 1), y=0.74, c='lime', size=34, maxw=0.92),
]))
B.append(dict(**{'from': T(25)}, trans='through', zoom=1.0, items=[
    chip('HỎI LẠI MÌNH', T(25), y=0.13),
    ph(P + 'g06_hai_phe.jpg', T(25), capc='yellow', y=0.28, w=0.52),
    tx('CẦN TIỀN SINH RA TIỀN?', T(25, 1), y=0.46, c='lime', size=42, maxw=0.92),
    tx('HAY CẦN TẤM KHIÊN?', T(25, 2), y=0.54, c='yellow', size=44, maxw=0.92),
    tx('CHỜ ĐƯỢC MẤY NĂM KHÔNG LÃI?', T(26), y=0.62, c='white', size=36, maxw=0.92),
    box('PHE LẤY LÃI · PHE GIỮ VÀNG?', T(27), y=0.71, c='red', size=38, maxw=0.92),
    tx(DIS, T(27, 1), y=0.8, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
