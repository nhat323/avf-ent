"""vtc74 – "1,6 tỷ đô rời vàng, dòng tiền lớn đã bỏ chạy?" (KỊCH BẢN NHÂN VIÊN – Drive "2712_TOI_FN_1.6 TY DO ROI VANG, DONG TIEN LON DA BO CHAY", giữ nguyên văn, chỉ đổi cách viết số; giọng Vbee Mạnh Dũng) – @financialnews88888, tối 27/12/2026.
Dùng: python3 vtc74_quy_rut_1_6_ty.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc74/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('DÒNG TIỀN RỜI VÀNG?', 0, y=0.13),
    ph(P + 'g01_quy_rut_vang.jpg', 0, cap='tiền rút khỏi quỹ', capc='red', y=0.31, w=0.6),
    tx('-1,6 TỶ USD', 0, y=0.5, c='red', size=84),
    box('CHỈ TRONG 1 THÁNG', T(0, 0, 1.5), y=0.61, c='yellow', size=48, maxw=0.92),
    tx('HỌ BIẾT GÌ MÀ MÌNH CHƯA BIẾT?', T(1, 2), y=0.71, c='white', size=38, maxw=0.92),
]))
B.append(dict(**{'from': T(2)}, trans='through', items=[
    chip('KHOAN BÁN VỘI', T(2), y=0.13),
    ph('cp/vtc29/g03_cho_tin.jpg', T(2), cap='mới một nửa câu chuyện', capc='yellow', y=0.31, w=0.58),
    box('MỚI 1/2 CÂU CHUYỆN', T(3), y=0.52, c='lime', size=50, maxw=0.92),
]))
B.append(dict(**{'from': T(4)}, items=[
    chip('ETF VÀNG LÀ GÌ?', T(4), y=0.13),
    ph(P + 'g02_chung_chi_quy.jpg', T(4), cap='mua chứng chỉ quỹ', capc='lime', y=0.31, w=0.58),
    tx('ĐẦU TƯ VÀNG', T(5), y=0.5, c='yellow', size=56),
    tx('KHÔNG CẦN CẤT TRONG TỦ', T(5, 0, 1.2), y=0.59, c='white', size=42, maxw=0.92),
    box('QUỸ GIỮ VÀNG HỘ BẠN', T(6, 1), y=0.69, c='lime', size=46, maxw=0.92),
]))
B.append(dict(**{'from': T(7)}, trans='through', items=[
    chip('THÁNG 11 · WGC', T(7), y=0.13),
    ph('cp/vtc35/g04_dong_tien.jpg', T(7), cap='rút ròng', capc='red', y=0.31, w=0.58),
    tx('RÚT RÒNG 1,6 TỶ USD', T(7, 1), y=0.5, c='red', size=50, maxw=0.92),
    tx('RA > VÀO', T(7, 2), y=0.59, c='yellow', size=52),
    tx('HẾT CHUỖI 4 THÁNG HÚT TIỀN', T(8), y=0.68, c='white', size=38, maxw=0.92),
    box('-21 TẤN VÀNG', T(8, 1), y=0.77, c='red', size=52),
]))
B.append(dict(**{'from': T(9)}, items=[
    chip('AI RÚT NHIỀU NHẤT?', T(9), y=0.13),
    ph('cp/vtc31/g04_phien_my.jpg', T(9), cap='Bắc Mỹ và châu Âu', capc='red', y=0.31, w=0.58),
    tx('BẮC MỸ', T(10), y=0.5, c='white', size=46),
    box('~1,13 TỶ USD', T(10), y=0.58, c='red', size=52),
    tx('CHÂU ÂU', T(10, 1), y=0.67, c='white', size=46),
    box('~709 TRIỆU USD', T(10, 1), y=0.75, c='red', size=48),
]))
B.append(dict(**{'from': T(11)}, trans='through', items=[
    chip('3 LÝ DO', T(11), y=0.13),
    ph('cp/vtc49/g01_do_la_de.jpg', T(11), cap='đô la đè vàng', capc='yellow', y=0.31, w=0.58),
    tx('1 · LẠM PHÁT MỸ DAI', T(13), y=0.5, c='white', size=42, maxw=0.92),
    tx('2 · LÃI CAO, ĐÔ LÊN', T(14), y=0.59, c='yellow', size=42, maxw=0.92),
    tx('3 · CẦN TIỀN MẶT', T(15), y=0.68, c='white', size=42, maxw=0.92),
    box('BÁN VÌ CẦN TIỀN, KHÔNG PHẢI HẾT TIN', T(16), y=0.78, c='lime', size=32, maxw=0.92),
]))
B.append(dict(**{'from': T(18)}, items=[
    chip('NỬA CÒN LẠI', T(18), y=0.13),
    ph(P + 'g03_an_do_mua_vang.jpg', T(18), cap='Ấn Độ vẫn mua', capc='lime', y=0.31, w=0.58),
    tx('ẤN ĐỘ +1 TỶ USD', T(19, 1), y=0.5, c='lime', size=52, maxw=0.92),
    tx('TỪ ĐẦU NĂM → HẾT THÁNG 11', T(20, 1), y=0.59, c='white', size=38, maxw=0.92),
    box('+40 TỶ USD', T(20, 2), y=0.68, c='lime', size=60),
    tx('+225 TẤN', T(20, 3), y=0.78, c='yellow', size=52),
]))
B.append(dict(**{'from': T(21)}, trans='through', items=[
    chip('BỂ NƯỚC', T(21), y=0.13),
    ph(P + 'g04_be_nuoc_vang.jpg', T(21), cap='cả bể vs một gáo', capc='yellow', y=0.31, w=0.58),
    tx('CẢ NĂM ĐỔ VÀO RẤT NHIỀU', T(22), y=0.5, c='lime', size=40, maxw=0.92),
    tx('THÁNG CUỐI MÚC RA MỘT ÍT', T(22, 1), y=0.59, c='red', size=40, maxw=0.92),
    box('NHÌN CẢ BỂ', T(23, 1), y=0.69, c='lime', size=54),
]))
B.append(dict(**{'from': T(24)}, items=[
    chip('BÀI HỌC', T(24), y=0.13),
    ph('cp/vtc31/g03_tuan_tin.jpg', T(24), cap='đặt đúng khung thời gian', capc='yellow', y=0.31, w=0.58),
    tx('TRONG BAO LÂU?', T(25, 2), y=0.5, c='white', size=46),
    tx('Ở ĐÂU?', T(25, 3), y=0.59, c='yellow', size=46),
    tx('SO VỚI CÁI GÌ?', T(25, 4), y=0.68, c='white', size=46),
]))
B.append(dict(**{'from': T(26)}, trans='through', items=[
    chip('ĐỪNG CHỦ QUAN', T(26), y=0.13),
    ph('cp/vtc41/g05_bang_nut.jpg', T(26), cap='theo dõi tiếp', capc='red', y=0.31, w=0.58),
    tx('1 THÁNG: CHƯA THÀNH XU HƯỚNG', T(28), y=0.5, c='white', size=36, maxw=0.92),
    box('3–4 THÁNG: PHẢI XEM LẠI', T(28, 1), y=0.6, c='red', size=42, maxw=0.92),
]))
B.append(dict(**{'from': T(29)}, items=[
    chip('VIẾT RA GIẤY', T(29), y=0.13),
    ph(P + 'g05_viet_ra_giay.jpg', T(29), cap='trước khi mua hay bán', capc='lime', y=0.31, w=0.58),
    tx('GIỮ VÀNG ĐỂ LÀM GÌ?', T(29, 2), y=0.5, c='white', size=44, maxw=0.92),
    tx('KHI NÀO CẦN TIỀN?', T(29, 3), y=0.59, c='yellow', size=44, maxw=0.92),
]))
B.append(dict(**{'from': T(30)}, trans='through', zoom=1.0, items=[
    chip('BẠN NGHĨ SAO?', T(30), y=0.13),
    ph('cp/vtc35/g01_hai_cua.jpg', T(30), capc='yellow', y=0.27, w=0.5),
    tx('TẠM NGHỈ', T(30), y=0.45, c='lime', size=56),
    tx('HAY RỜI CUỘC CHƠI?', T(30, 0, 0.9), y=0.53, c='yellow', size=46, maxw=0.92),
    tx(DIS, T(31), y=0.66, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
