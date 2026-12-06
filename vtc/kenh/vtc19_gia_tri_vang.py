"""vtc19 – "Tại sao vàng có giá trị" (kịch bản chủ gửi 06/12/2026, giữ nguyên văn) – kênh @financialnews88888.
Dùng: python3 vtc19_gia_tri_vang.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2])
T = tl.T
V = 'cp/vtc/'
P = 'cp/vtc19/'
B = []
# 0 hook: giá hôm nay, tăng hay giảm, có lỗ không
B.append(dict(trans='cut', items=[
    chip('ĐIỀU ÍT AI ĐỂ Ý', 0, y=0.2),
    ph(P + 'g01_xem_gia.jpg', 0, cap='1 chỉ vàng bao nhiêu?', capc='yellow', y=0.38, w=0.56),
    tx('TĂNG?', T(0, 2), x=0.3, y=0.6, c='lime', size=92),
    tx('GIẢM?', T(0, 2, 0.6), x=0.7, y=0.6, c='red', size=92),
    chip('MUA LÚC NÀY CÓ LỖ?', T(0, 3), y=0.71),
]))
# 1-2 tại sao vàng có giá trị
B.append(dict(**{'from': T(1)}, trans='through', items=[
    tx('RẤT ÍT NGƯỜI HỎI', T(1), y=0.22, size=64),
    tx('TẠI SAO VÀNG', T(1, 1), y=0.31, c='yellow', size=96),
    tx('CÓ GIÁ TRỊ?', T(1, 1, 0.5), y=0.39, c='yellow', size=96),
    cut(V + 'c_vang.jpg', T(1, 1, 0.9), y=0.53, w=0.42),
    ic('up', T(2, 1), x=0.28, y=0.7, c='lime', size=150, label='giá đã tăng'),
    chip('VẪN SẴN SÀNG MUA', T(2, 1, 1.0), x=0.66, y=0.7, c='lime'),
]))
# 3-6 ví dụ: 10 năm trước / hôm nay
B.append(dict(**{'from': T(3)}, items=[
    chip('VÍ DỤ ĐƠN GIẢN', T(3), y=0.17),
    ph(P + 'g02_cho_xua.jpg', T(4, 0), cap='10 năm trước', capc='lime', x=0.28, y=0.33, w=0.4),
    ph(P + 'g03_cho_nay.jpg', T(5, 0), cap='hôm nay', capc='red', x=0.72, y=0.33, w=0.4),
    tx('CÙNG SỐ TIỀN', T(5, 1), y=0.47, size=60),
    cut(V + 'c_tien.jpg', T(6, 0), y=0.58, w=0.4),
    tx('CON SỐ GIỮ NGUYÊN', T(6, 1), y=0.69, size=58, c='white'),
    chip('SỨC MUA ĐÃ GIẢM', T(6, 2), y=0.77),
]))
# 7-9 tiền mặt dài hạn, gửi ngân hàng
B.append(dict(**{'from': T(7)}, items=[
    tx('GIỮ TIỀN MẶT DÀI HẠN', T(7), y=0.2, size=66),
    chip('VẤN ĐỀ LỚN NHẤT', T(7, 0, 1.6), y=0.28),
    ic('bank', T(8), y=0.42, c='cyan', size=200, label='gửi ngân hàng'),
    tx('AN TOÀN?', T(8, 0, 2.2), y=0.55, c='lime', size=70),
    dict(type='list', at=T(9, 1), y=0.67, rows=[['check', 'an toàn về con số', T(9, 1)], ['x', 'an toàn về giá trị', T(9, 1, 1.6)]]),
]))
# 10 lãi suất < mất giá -> nghèo đi âm thầm
B.append(dict(**{'from': T(10)}, trans='through', items=[
    tx('NẾU', T(10), y=0.2, size=60),
    dict(type='bars', at=T(10, 0, 0.6), y=0.42, w=0.62, h=0.2, vals=[4, 7], labels=['lãi tiền gửi', 'mất sức mua'], cols=['lime', 'red'],
         tops=['THẤP', 'CAO'], ats=[T(10, 0, 0.6), T(10, 0, 2.0)]),
    tx('TÀI SẢN THỰC', T(10, 1), y=0.63, size=58),
    tx('NGHÈO ĐI ÂM THẦM', T(10, 2), y=0.72, c='red', size=84),
]))
# 11-12 bất ổn -> vàng được nhắc đến
B.append(dict(**{'from': T(11)}, items=[
    tx('KINH TẾ BẤT ỔN', T(11), y=0.18, size=70),
    cut(V + 'c_vang.jpg', T(11, 0, 1.4), y=0.33, w=0.36, out=T(12, 0, -0.2), focus=False),
    ph(P + 'g05_in_tien.jpg', T(12, 0), cap='mở rộng cung tiền', capc='red', y=0.32, w=0.52),
    dict(type='list', at=T(12, 1), y=0.53, rows=[['up', 'nợ công gia tăng', T(12, 1)], ['up', 'căng thẳng địa chính trị', T(12, 2)],
                                                ['down', 'niềm tin tiền tệ suy yếu', T(12, 2, 2.6)]], mc='red'),
    cut(V + 'c_vang.jpg', T(12, 3), x=0.32, y=0.71, w=0.28),
    box('NGUỒN CUNG HỮU HẠN', T(12, 3, 1.6), x=0.68, y=0.71, c='yellow', maxw=0.4),
]))
# 13-14 không phải cứ tiền mất giá là vàng tăng ngay
B.append(dict(**{'from': T(13)}, trans='through', items=[
    tx('TIỀN MẤT GIÁ', T(13, 1), y=0.2, size=72),
    chip('CHƯA CHẮC VÀNG TĂNG NGAY', T(13, 1, 1.4), y=0.29),
    tx('NGẮN HẠN', T(14), y=0.4, c='lime', size=74),
    dict(type='list', at=T(14, 1), y=0.6, rows=[['dot', 'lãi suất thực', T(14, 1)], ['dot', 'sức mạnh đồng USD', T(14, 2)],
                                               ['dot', 'dòng vốn đầu tư', T(14, 3)], ['dot', 'tổ chức lớn mua bán', T(14, 3, 1.4)]]),
]))
# 15 chỉ nhìn biểu đồ -> bỏ qua bức tranh lớn
B.append(dict(**{'from': T(15)}, items=[
    ph(P + 'g06_bieu_do.jpg', T(15, 1), cap='chỉ nhìn biểu đồ?', capc='red', y=0.33, w=0.6),
    tx('BỎ QUA', T(15, 2), y=0.55, size=64),
    tx('BỨC TRANH LỚN HƠN', T(15, 2, 0.8), y=0.63, c='lime', size=84),
]))
# 16-17 không chỉ đầu cơ: đa dạng hoá + bảo vệ sức mua
B.append(dict(**{'from': T(16)}, trans='through', items=[
    tx('CÔNG CỤ ĐẦU CƠ', T(16, 1), y=0.22, size=78, strike_at=T(16, 1, 1.8)),
    cut(V + 'c_vang.jpg', T(17), y=0.42, w=0.4),
    box('ĐA DẠNG HOÁ', T(17, 0, 1.2), y=0.58, c='lime'),
    box('BẢO VỆ SỨC MUA DÀI HẠN', T(17, 0, 2.6), y=0.68, c='yellow'),
]))
# 18-19 không dồn hết tiền
B.append(dict(**{'from': T(18)}, items=[
    tx('DỒN TOÀN BỘ TIỀN MUA VÀNG?', T(18), y=0.2, size=64, maxw=0.8),
    chip('KHÔNG NÊN', T(18, 0, 2.0), y=0.31),
    tx('MỖI NGƯỜI MỘT HOÀN CẢNH', T(19), y=0.42, c='yellow', size=56),
    dict(type='list', at=T(19, 1), y=0.6, rows=[['dot', 'cần tiền kinh doanh', T(19, 1)], ['dot', 'cần thanh khoản', T(19, 2)],
                                               ['dot', 'đang tích luỹ tài sản', T(19, 3)]]),
]))
# 20 điều quan trọng
B.append(dict(**{'from': T(20)}, trans='through', items=[
    tx('MUA GIÁ THẤP NHẤT', T(20), y=0.2, size=70, strike_at=T(20, 1)),
    tx('HIỂU MÌNH ĐANG GIỮ GÌ', T(20, 1, 0.3), y=0.31, c='lime', size=70),
    tx('VÀ VÌ SAO GIỮ', T(20, 1, 2.4), y=0.39, c='yellow', size=70),
    ph(P + 'g07_ke_hoach.jpg', T(20, 1, 1.2), y=0.58, w=0.55),
]))
# 21 câu hỏi 10 năm tới
B.append(dict(**{'from': T(21)}, items=[
    chip('TỰ HỎI MÌNH', T(21), y=0.17),
    ph(P + 'g08_suy_nghi.jpg', T(21, 1), cap='10 năm tới', capc='yellow', y=0.33, w=0.55),
    tx('CON SỐ GIỮ NGUYÊN', T(21, 2), y=0.52, size=58),
    tx('SỨC MUA GIẢM', T(21, 3), y=0.6, c='red', size=72),
    tx('BẢO TOÀN TÀI SẢN?', T(21, 4), y=0.71, c='lime', size=84),
]))
# 22-24 cộng đồng + kết
B.append(dict(**{'from': T(22)}, trans='through', zoom=1.0, items=[
    tx('VÀNG · KINH TẾ · TƯ DUY TÀI SẢN', T(22), y=0.2, c='yellow', size=44, maxw=0.8),
    ic('people', T(22, 2), y=0.33, c='lime', size=200, label='cộng đồng'),
    box('KIẾN THỨC', T(23, 1), x=0.3, y=0.5, c='lime'),
    box('GÓC NHÌN', T(23, 2), x=0.7, y=0.5, c='cyan'),
    box('KINH NGHIỆM TÍCH SẢN', T(23, 2, 1.4), y=0.59, c='yellow'),
    tx('TƯ DUY TÍCH SẢN', T(24), y=0.7, size=90),
    tx('Nội dung chỉ nhằm chia sẻ góc nhìn, không phải khuyến nghị đầu tư.', T(24, 0, 0.6), y=0.78, size=34, upper=False, w='Medium',
       glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
