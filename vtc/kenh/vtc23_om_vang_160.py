"""vtc23 – "Đang giữ vàng giá 160 triệu nên làm gì" (kịch bản 1 chủ gửi 08/12/2026, nguyên văn) – @financialnews88888.
Giọng: W87 với số đọc thành chữ (docso.doc). Dùng: python3 vtc23_om_vang_160.py tts.json a_dir > spec.json"""
import json, sys
from lib import Tl, tx, chip, box, ic, ph, cut, spec

tl = Tl(sys.argv[1], sys.argv[2]); T = tl.T
P = 'cp/vtc23/'
DIS = 'Thông tin tham khảo, không phải lời khuyên đầu tư.'
B = []
B.append(dict(trans='cut', items=[
    chip('ĐANG GIỮ VÀNG GIÁ', 0, y=0.15),
    tx('160 TRIỆU', 0, y=0.23, c='yellow', size=120),
    ph(P + 'g01_om_vang.jpg', 0, cap='mua ở vùng giá cao', capc='red', y=0.42, w=0.56),
    box('ĐIỀU TÔI MUỐN CHIA SẺ', T(0, 1), y=0.62, c='lime'),
]))
B.append(dict(**{'from': T(1)}, trans='through', items=[
    tx('MUA Ở VÙNG GIÁ CAO', T(1), y=0.16, size=70),
    ic('up', T(2, 1), x=0.27, y=0.3, c='lime', size=130, label='nghĩ sẽ còn tăng', lc='lime', lsize=34),
    ic('shield', T(2, 2), x=0.73, y=0.3, c='yellow', size=130, label='tài sản an toàn', lc='yellow', lsize=34),
    ic('chart_down', T(3, 0), y=0.5, c='red', size=170, label='thị trường quay đầu', lc='red'),
    tx('HAO HỤT TỪNG NGÀY', T(3, 2), y=0.67, c='red', size=60),
]))
B.append(dict(**{'from': T(4)}, items=[
    tx('ĐIỀU ĐẦU TIÊN', T(4), y=0.16, size=74),
    ph(P + 'g02_cam_xuc.jpg', T(4, 0, 0.8), cap='bình tĩnh trước đã', capc='lime', y=0.35, w=0.54),
    box('ĐỪNG ĐỂ CẢM XÚC QUYẾT ĐỊNH', T(4, 0, 2.0), y=0.56, c='red'),
]))
B.append(dict(**{'from': T(5)}, trans='through', items=[
    chip('BÀI TOÁN THỰC TẾ', T(5), y=0.13),
    tx('MUA', T(6), x=0.27, y=0.24, size=50),
    tx('160', T(6, 0, 2.4), x=0.27, y=0.32, c='yellow', size=120),
    tx('MUA VÀO 8/12', T(7, 1), x=0.73, y=0.24, size=44),
    tx('133', T(7, 1, 1.8), x=0.73, y=0.32, c='lime', size=120),
    tx('triệu đồng/lượng SJC', T(7, 1, 2.6), y=0.4, size=36, upper=False),
    tx('-27 TRIỆU', T(8, 2), y=0.53, c='red', size=110),
    tx('MỖI LƯỢNG', T(8, 2, 1.6), y=0.62, size=44),
    tx('chưa kể loại vàng, thương hiệu', T(8, 3), y=0.7, size=34, upper=False),
]))
B.append(dict(**{'from': T(9)}, items=[
    chip('CÂU HỎI QUAN TRỌNG HƠN', T(9), y=0.15),
    ph(P + 'g03_tiem_vang.jpg', T(9, 1), cap='quay lại 160 triệu?', capc='yellow', y=0.33, w=0.54),
    tx('KHÔNG CHỈ LÀ', T(10, 1), y=0.53, size=48),
    tx('"DÀI HẠN SẼ TĂNG"', T(10, 1, 1.2), y=0.6, c='red', size=60),
    box('BA YẾU TỐ', T(11), y=0.7, c='yellow'),
]))
B.append(dict(**{'from': T(12)}, trans='through', items=[
    chip('1 · CHÍNH SÁCH FED', T(12), y=0.14),
    ph(P + 'g04_fed.jpg', T(12, 1), cap='lãi suất cao', capc='red', y=0.31, w=0.52),
    ic('up', T(13, 1), x=0.27, y=0.52, c='red', size=110, label='USD mạnh', lc='red', lsize=34),
    ic('up', T(13, 1, 1.4), x=0.73, y=0.52, c='red', size=110, label='lợi suất tăng', lc='red', lsize=34),
    box('VÀNG CHỊU ÁP LỰC', T(13, 2), y=0.68, c='red'),
]))
B.append(dict(**{'from': T(14)}, items=[
    chip('2 · NGÂN HÀNG TRUNG ƯƠNG', T(14), y=0.14, c='lime'),
    ph(P + 'g05_kho_vang.jpg', T(14, 1), cap='tích trữ + dòng tiền toàn cầu', capc='lime', y=0.31, w=0.52),
    box('NỀN TẢNG HỖ TRỢ DÀI HẠN', T(15), y=0.52, c='lime'),
]))
B.append(dict(**{'from': T(16)}, trans='through', items=[
    chip('3 · CHÊNH LỆCH TRONG NƯỚC', T(16), y=0.14),
    ic('scale', T(16, 1), y=0.3, c='yellow', size=170, label='trong nước – thế giới', lc='yellow'),
    tx('GIÁ QUỐC TẾ', T(17, 0, 1.6), x=0.27, y=0.5, size=46),
    tx('+', T(17, 0, 2.6), y=0.5, c='yellow', size=70),
    tx('CHÊNH LỆCH NỘI ĐỊA', T(17, 0, 3.4), x=0.73, y=0.5, c='red', size=40),
    tx('HAI LỚP RỦI RO', T(17, 0, 4.6), y=0.6, c='red', size=60),
]))
B.append(dict(**{'from': T(18)}, items=[
    tx('MUA 160', T(18), y=0.16, c='yellow', size=96),
    tx('NÊN LÀM GÌ?', T(18, 0, 1.4), y=0.25, size=80),
    box('XÁC ĐỊNH MỤC ĐÍCH NẮM GIỮ', T(19, 1), y=0.37, c='yellow'),
    ic('check', T(20), x=0.2, y=0.5, c='lime', size=80),
    tx('tích lũy dài hạn', T(20, 0, 0.3), x=0.58, y=0.48, c='lime', size=44, upper=False),
    tx('không vay · không cần tiền gấp', T(20, 1), x=0.58, y=0.54, size=34, upper=False),
    box('ĐÁNH GIÁ LẠI KẾ HOẠCH', T(20, 2), y=0.66, c='lime', size=40),
]))
B.append(dict(**{'from': T(21)}, trans='through', items=[
    ph(P + 'g06_tien_vay.jpg', T(21), cap='tiền vay · tiền sinh hoạt', capc='red', y=0.26, w=0.52),
    tx('DỒN QUÁ NHIỀU VÀO VÀNG', T(21, 1), y=0.45, c='red', size=50),
    box('ƯU TIÊN QUẢN TRỊ RỦI RO', T(21, 2), y=0.55, c='red'),
    tx('TRƯỚC KHI CHỜ HỒI', T(21, 2, 2.2), y=0.64, size=46),
]))
B.append(dict(**{'from': T(22)}, items=[
    ic('x', T(22), y=0.22, c='red', size=170),
    tx('ĐỪNG MUA THÊM', T(22, 0, 0.4), y=0.36, c='red', size=86),
    tx('chỉ để bình quân giá gỡ lỗ', T(22, 0, 1.6), y=0.44, size=42, upper=False),
    tx('SAI LẦM SỬA ĐƯỢC', T(23), y=0.56, c='lime', size=56),
    tx('SAI TIẾP – HẬU QUẢ LỚN HƠN', T(23, 1), y=0.64, c='red', size=50),
]))
B.append(dict(**{'from': T(24)}, trans='through', zoom=1.0, items=[
    chip('BẠN ĐANG GIỮ VÀNG 160?', T(24), y=0.16),
    box('TIẾP TỤC NẮM GIỮ', T(24, 1), x=0.5, y=0.28, c='lime'),
    tx('hay', T(24, 1, 1.6), y=0.36, size=44, upper=False),
    box('CHỜ HỒI ĐỂ CƠ CẤU', T(24, 1, 2.2), y=0.44, c='yellow'),
    tx('BÌNH LUẬN BÊN DƯỚI', T(25), y=0.56, c='yellow', size=60),
    tx('DỮ LIỆU THAY VÌ CẢM XÚC', T(26), y=0.65, c='lime', size=52),
    tx(DIS, T(26, 0, 1.6), y=0.73, size=34, upper=False, w='Medium', glow=0.1, maxw=0.7, focus=False),
]))
json.dump(spec(tl, B), sys.stdout, ensure_ascii=False)
