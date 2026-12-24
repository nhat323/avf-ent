"""vtc64 – "Vàng giảm 4 phiên liên tiếp, chạm đáy 1 tháng: đừng vội bắt dao rơi!" (KỊCH BẢN NHÂN VIÊN – Drive "2412_TOI_FF_VANG GIAM 4 PHIEN LIEN TIEP", giữ nguyên văn, chỉ đổi cách viết số; giọng Vbee Mạnh Dũng) – @firefighter88888, tối 24/12/2026.
Dùng: python3 vtc64_vang_giam_4_phien.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc64/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('ĐỪNG VỘI BẮT DAO RƠI', 0, y=0.13),
    ph(P + 'g01_bon_bac.jpg', 0, cap='4 phiên giảm liên tiếp', capc='red', y=0.31, w=0.6),
    tx('4 PHIÊN GIẢM', 0, y=0.5, c='red', size=72),
    tx('ĐÁY GẦN 1 THÁNG', T(0, 1), y=0.59, c='yellow', size=50),
    box('HÃY KHOAN!', T(2), y=0.69, c='red', size=60),
]))
B.append(dict(**{'from': T(4)}, trans='through', items=[
    chip('SỐ LIỆU REUTERS 24/12', T(4), y=0.13),
    ph('cp/vtc31/g04_phien_my.jpg', T(4), cap='vàng giao ngay', capc='yellow', y=0.3, w=0.58),
    tx('~3.622 USD/OZ', T(5), y=0.48, c='yellow', size=56),
    tx('ĐÁY 3.577,59', T(5, 1), y=0.57, c='red', size=54),
    tx('THẤP NHẤT TỪ CUỐI THÁNG 11', T(5, 2), y=0.65, size=36, maxw=0.9),
]))
B.append(dict(**{'from': T(6)}, items=[
    chip('NĂM 2026', T(6), y=0.13),
    ph('cp/vtc37/g03_vang_truot.jpg', T(6), cap='năm tệ nhất từ 2013?', capc='red', y=0.3, w=0.56),
    tx('TỪ ĐẦU NĂM: −16%', T(6, 1), y=0.48, c='red', size=56),
    box('TỆ NHẤT TỪ 2013', T(7, 1), y=0.58, c='red', size=54),
]))
B.append(dict(**{'from': T(8)}, trans='through', items=[
    chip('THỦ PHẠM: PCE THÁNG 11', T(8), y=0.13),
    ph('cp/vtc63/g02_bao_cao.jpg', T(8), cap='lạm phát Mỹ', capc='yellow', y=0.3, w=0.56),
    tx('PCE 3,8%', T(9), x=0.3, y=0.48, c='red', size=54),
    tx('LÕI 3,4%', T(9, 1), x=0.72, y=0.48, c='red', size=54),
    tx('CHƯA CHỊU HẠ NHIỆT', T(10, 1), y=0.57, c='yellow', size=46),
    box('FED CÓ THỂ TĂNG THÁNG 1/2027', T(11, 1), y=0.66, c='red', size=36, maxw=0.92),
]))
B.append(dict(**{'from': T(12)}, items=[
    chip('KHOAN ĐÃ!', T(12), y=0.13),
    ph('cp/vtc33/g04_giang_co.jpg', T(12), cap='nghịch lý lớn nhất', capc='yellow', y=0.3, w=0.56),
    tx('LẠM PHÁT CAO', T(13, 1), x=0.3, y=0.48, c='lime', size=44),
    tx('VÀNG LẠI SẬP?', T(13, 2), x=0.72, y=0.48, c='red', size=44),
    tx('PHÒNG NGỪA LẠM PHÁT DÀI HẠN', T(14, 1), y=0.57, size=36, maxw=0.9),
]))
B.append(dict(**{'from': T(15)}, trans='through', items=[
    chip('VÌ SAO KÉM HẤP DẪN?', T(15), y=0.13),
    ph(P + 'g02_ket_sat.jpg', T(15), cap='nằm im trong két', capc='yellow', y=0.3, w=0.58),
    tx('LÃI SUẤT CAO KÉO DÀI', T(15), y=0.48, c='red', size=46),
    box('VÀNG KHÔNG ĐẺ RA LÃI', T(15, 2), y=0.58, c='yellow', size=48),
]))
B.append(dict(**{'from': T(16)}, items=[
    chip('GÓC NHÌN THẾ GIỚI', T(16), y=0.13),
    ph('cp/vtc40/g01_dinh_nui.jpg', T(16), cap='từ đỉnh xuống', capc='red', y=0.3, w=0.56),
    tx('5.500', T(18, 1), x=0.27, y=0.49, c='lime', size=64),
    tx('→', T(18, 1, 1.0), x=0.5, y=0.49, size=60),
    tx('3.622', T(18, 1, 1.8), x=0.73, y=0.49, c='red', size=64),
    box('CHIẾT KHẤU HƠN 34%', T(18, 2), y=0.6, c='red', size=50),
]))
B.append(dict(**{'from': T(19)}, trans='through', items=[
    chip('VÍ TIỀN VIỆT · 1 LƯỢNG', T(19), y=0.13),
    ph(P + 'g03_vi_tien.jpg', T(19), cap='mua SJC 134,5 triệu', capc='yellow', y=0.3, w=0.56),
    tx('SJC 134,5 TRIỆU', T(19, 1), y=0.48, c='yellow', size=50),
    tx('TRƯỢT 5%: −6,73 TRIỆU', T(20, 1), y=0.57, c='red', size=46, maxw=0.9),
    tx('TRƯỢT 10%: −13,45 TRIỆU', T(21, 1), y=0.65, c='red', size=46, maxw=0.9),
]))
B.append(dict(**{'from': T(22)}, items=[
    chip('ÔM SỐ LƯỢNG LỚN', T(22), y=0.13),
    ph('cp/vtc58/g01_nam_luong.jpg', T(22), cap='5 lượng', capc='yellow', y=0.3, w=0.56),
    tx('VỐN 672,5 TRIỆU', T(22, 2), y=0.48, c='yellow', size=52),
    tx('CHỈNH 10%', T(22, 3), y=0.57, size=44),
    box('−67,25 TRIỆU', T(22, 3, 2.4), y=0.66, c='red', size=64),
]))
B.append(dict(**{'from': T(23)}, trans='through', items=[
    chip('HÃY TỰ HỎI 2 CÂU', T(23), y=0.13),
    ph('cp/vtc39/g05_dao_roi.jpg', T(23), cap='trước khi giải ngân', capc='yellow', y=0.3, w=0.56),
    tx('1. "ĐÃ GIẢM NHIỀU RỒI"?', T(23, 3), y=0.48, c='yellow', size=42, maxw=0.9),
    tx('HAY XU HƯỚNG GIẢM ĐÃ HẾT?', T(23, 4), y=0.55, c='lime', size=38, maxw=0.9),
    tx('2. NĂM 2027 GIẢM THÊM 10%', T(24, 1), y=0.63, c='red', size=40, maxw=0.9),
    box('ĐỦ BÌNH TĨNH GIỮ?', T(24, 2), y=0.72, c='red', size=46),
]))
B.append(dict(**{'from': T(25)}, trans='through', zoom=1.0, items=[
    chip('BẠN NGHĨ SAO?', T(25), y=0.13),
    ph(P + 'g04_con_bao.jpg', T(25), capc='yellow', y=0.27, w=0.5),
    tx('VÙNG GIÁ ĐỂ GOM HÀNG?', T(25, 1), y=0.45, c='lime', size=42, maxw=0.9),
    tx('HAY BÃO CHƯA QUA?', T(25, 2), y=0.53, c='red', size=44, maxw=0.9),
    tx(DIS, T(26), y=0.66, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
