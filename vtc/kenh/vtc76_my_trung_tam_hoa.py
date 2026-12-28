"""vtc76 – "Mỹ – Trung tạm hòa, sao vàng vẫn nhích lên?" (KỊCH BẢN NHÂN VIÊN – Drive "2812_TRUA_FN_ MY-TRUNG TAM HOA, SAO VANG VAN NHICH LEN", giữ nguyên văn, chỉ đổi cách viết số + dấu câu; giọng Vbee Mạnh Dũng) – @financialnews88888, trưa 28/12/2026.
Dùng: python3 vtc76_my_trung_tam_hoa.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc76/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('MỸ – TRUNG TẠM HÒA', 0, y=0.13),
    ph(P + 'g01_bat_tay.jpg', 0, cap='thế giới bớt căng', capc='lime', y=0.31, w=0.6),
    tx('BỚT CĂNG THẲNG', 0, y=0.5, c='white', size=56),
    box('VÀNG LẠI TĂNG?', T(0, 0, 1.2), y=0.6, c='yellow', size=60),
    tx('VÀNG THÍCH KHỦNG HOẢNG?', T(1), y=0.7, c='red', size=42, maxw=0.92),
]))
B.append(dict(**{'from': T(3)}, trans='through', items=[
    chip('NƠI TRÚ ẨN', T(3), y=0.13),
    ph(P + 'g02_mai_hien.jpg', T(3), cap='trời mưa tìm mái hiên', capc='yellow', y=0.31, w=0.58),
    tx('BẤT ỔN → TÌM VÀNG', T(4, 1), y=0.5, c='white', size=50, maxw=0.92),
    box('TRỜI TẠNH → VÀNG XUỐNG?', T(5), y=0.61, c='red', size=44, maxw=0.92),
]))
B.append(dict(**{'from': T(6)}, items=[
    chip('TRƯỚC GIÁNG SINH', T(6), y=0.13),
    ph('cp/vtc49/g05_giang_sinh.jpg', T(6), cap='chuyện gì đã xảy ra?', capc='yellow', y=0.31, w=0.58),
    tx('MỸ – TRUNG HƯU CHIẾN', T(7, 1), y=0.5, c='white', size=48, maxw=0.92),
    tx('THƯƠNG MẠI', T(7, 1, 0.8), y=0.58, c='white', size=48),
    box('VÀNG, BẠC NHÍCH LÊN', T(8, 1), y=0.68, c='lime', size=50, maxw=0.92),
]))
B.append(dict(**{'from': T(9)}, trans='through', items=[
    chip('MẢNH GHÉP BỊ QUÊN', T(9), y=0.13),
    ph('cp/vtc33/g02_gia_dau.jpg', T(9), cap='đô la và giá dầu', capc='yellow', y=0.31, w=0.58),
    tx('ĐÔ LA YẾU ĐI', T(9, 0, 1.6), y=0.5, c='red', size=58),
    tx('GIÁ DẦU GIẢM', T(9, 1), y=0.6, c='red', size=58),
]))
B.append(dict(**{'from': T(10)}, items=[
    chip('VÀNG TÍNH BẰNG ĐÔ', T(10), y=0.13),
    ph(P + 'g03_euro_do_la.jpg', T(10), cap='euro vs đô la', capc='yellow', y=0.31, w=0.58),
    tx('1 OUNCE ≈ 31,1 GRAM', T(10, 1), y=0.5, c='yellow', size=48, maxw=0.92),
    tx('HƠN 8 CHỈ', T(10, 2), y=0.58, c='white', size=46),
    box('ĐÔ RẺ → TRẢ ÍT EURO HƠN', T(11, 1), y=0.68, c='lime', size=42, maxw=0.92),
]))
B.append(dict(**{'from': T(12)}, trans='through', items=[
    chip('SỨC MUA · LẠM PHÁT', T(12), y=0.13),
    ph('cp/vtc37/g02_gia_xang.jpg', T(12), cap='dầu giảm', capc='lime', y=0.31, w=0.58),
    tx('GIÁ DỄ CHỊU → SỨC MUA TĂNG', T(12), y=0.5, c='white', size=38, maxw=0.92),
    tx('BỚT LO LẠM PHÁT', T(13), y=0.59, c='yellow', size=48),
    box('BỚT LO FED SIẾT MẠNH', T(13, 1), y=0.69, c='lime', size=46, maxw=0.92),
]))
B.append(dict(**{'from': T(14)}, items=[
    chip('KÉO CO NHIỀU ĐẦU DÂY', T(14), y=0.13),
    ph(P + 'g04_keo_co_nhieu_day.jpg', T(14), cap='nhiều lực cùng kéo', capc='yellow', y=0.31, w=0.58),
    tx('ĐÔ LA · LÃI SUẤT', T(14, 1), y=0.5, c='white', size=44, maxw=0.92),
    tx('GIÁ DẦU · ĐỊA CHÍNH TRỊ', T(14, 2), y=0.58, c='yellow', size=42, maxw=0.92),
    tx('QUỸ ĐẦU TƯ', T(14, 6), y=0.66, c='white', size=44),
    tx('NGÂN HÀNG TRUNG ƯƠNG', T(14, 7), y=0.74, c='lime', size=42, maxw=0.92),
]))
B.append(dict(**{'from': T(15)}, trans='through', items=[
    chip('ĐỪNG VỘI KẾT LUẬN', T(15), y=0.13),
    ph('cp/vtc29/g03_cho_tin.jpg', T(15), cap='trước kỳ lễ ít giao dịch', capc='yellow', y=0.31, w=0.58),
    tx('MỘT ĐẦU NỚI RA', T(15), y=0.5, c='white', size=48),
    box('CÙNG LÚC ≠ NGUYÊN NHÂN', T(16), y=0.6, c='red', size=44, maxw=0.92),
    tx('ĐỪNG ĐỌC QUÁ NHIỀU', T(17, 1), y=0.7, c='yellow', size=44, maxw=0.92),
]))
B.append(dict(**{'from': T(18)}, items=[
    chip('NHÌN RỘNG RA', T(18), y=0.13),
    ph('cp/vtc64/g01_bon_bac.jpg', T(18), cap='3 tuần giảm', capc='red', y=0.31, w=0.58),
    tx('TUẦN GIẢM ~0,55%', T(18, 1), y=0.5, c='red', size=56, maxw=0.92),
    tx('TUẦN GIẢM THỨ 3 LIÊN TIẾP', T(18, 2), y=0.59, c='white', size=40, maxw=0.92),
    box('1 NGÀY TĂNG ≠ ĐẢO CHIỀU', T(19), y=0.69, c='yellow', size=44, maxw=0.92),
]))
B.append(dict(**{'from': T(20)}, trans='through', items=[
    chip('3 CÂU HỎI', T(20), y=0.13),
    ph(P + 'g05_doc_tin.jpg', T(20), cap='trước khi tin tiêu đề', capc='lime', y=0.31, w=0.58),
    tx('1 · TÁC ĐỘNG ĐÔ LA, LÃI SUẤT?', T(20, 1), y=0.5, c='white', size=36, maxw=0.92),
    tx('2 · 1 NGÀY HAY NHIỀU TUẦN?', T(21), y=0.59, c='yellow', size=38, maxw=0.92),
    tx('3 · TIN NÀO KHÁC CÙNG LÚC?', T(22), y=0.68, c='white', size=38, maxw=0.92),
]))
B.append(dict(**{'from': T(23)}, trans='through', zoom=1.0, items=[
    chip('BẠN ĐỌC KIỂU NÀO?', T(23), y=0.13),
    ph('cp/vtc35/g01_hai_cua.jpg', T(23), capc='yellow', y=0.27, w=0.5),
    tx('VÀNG TĂNG VÌ TIN GÌ?', T(23), y=0.45, c='white', size=44, maxw=0.92),
    tx('LỰC NÀO ĐANG KÉO?', T(24), y=0.53, c='lime', size=50, maxw=0.92),
    tx(DIS, T(25), y=0.66, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
