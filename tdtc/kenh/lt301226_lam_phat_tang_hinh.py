#!/usr/bin/env python3
"""lt301226 – "Lạm phát tàng hình" (lon nước ngọt 10.000 đồng gần 10 năm).
Kịch bản của chủ (30/12/2026), đọc nguyên văn (bỏ dòng tiêu đề + mốc giờ). Máy collage: chữ canh theo giọng (align.py),
mỗi hình có nhãn riêng hiện đúng lúc đọc, soát đè bằng overlap.py. Lon Coca-Cola có logo theo yêu cầu chủ 30/12; cảnh 500ml/300ml là chai chung + nhãn VÍ DỤ GIẢ ĐỊNH.
  python3 lt301226_lam_phat_tang_hinh.py tts.json [spec_cu_co_wt.json] > tdtc/spec/lt301226.json
"""
import json, sys

J = 'cp/lt301226/'
PFX = {'@': 'cp/cu291226/', '#': 'cp/hd291226/'}


def src(s):
    return PFX[s[0]] + s[1:] if s[0] in PFX else J + s


def wd(t, at, **kw):
    return dict(type='words', text=t, at=at, **kw)


def big(t, at, **kw):
    return dict(type='big', text=t, at=at, **kw)


def lab(t, at, x, y, **kw):
    size = kw.pop('size', 58)
    if size <= 62 and 'maxw' not in kw:
        kw['maxw'] = 290   # nhãn xếp 3 cột: tự xuống dòng, không chạm nhãn bên cạnh
    return dict(type='big', text=t, at=at, x=x, y=y, size=size, c=kw.pop('c', 'white'), shake=False, anim='pop', **kw)


def cut(s, at, **kw):
    return dict(type='cut', src=src(s), at=at, **kw)


def photo(at, s, **kw):
    return dict(at=at, bg='photo', src=src(s), **kw)


def grid(at, tint, el, **kw):
    return dict(at=at, bg='grid', tint=tint, el=el, **kw)


S = []
# 0–3: mở – lon 10.000 đồng
S.append(grid(0, 'red', [big('10.000Đ', 0, y=0.45, size=280, c='lime', count=True, count_dur=0.7)]))
S.append(grid(1, 'red', [
    lab('GẦN 10 NĂM TRƯỚC', 1, 0.5, 0.14, kw='gần', size=80, c='yellow'),
    cut('c21_lon_coca.png', 1, kw='lon', y=0.4, w=440, bob=True),
    big('MỘT LON COCA-COLA', 1, kw='lon', y=0.66, size=110, c='white', shake=False),
    big('10.000Đ', 1, kw='mua', y=0.8, size=150, c='lime'),
]))
S.append(grid(2, 'purple', [
    cut('#c09_dau_hoi.png', 2, y=0.34, w=360, bob=True),
    wd('BẠN CÓ TIN KHÔNG?', 2, y=0.62, size=150, hl=['TIN']),
], tr='cut'))
S.append(photo(3, 'p05_ke_coca.jpg', punch=True, dim=0.35, el=[
    big('NĂM 2026', 3, y=0.26, size=170, c='yellow'),
    wd('VẪN CÓ NƠI BÁN ĐÚNG', 3, kw='vẫn', y=0.44, size=104, c='white'),
    big('10.000Đ', 3, kw='10 nghìn', y=0.58, size=190, c='lime'),
]))
# 4–6: chi phí tăng
S.append(grid(4, 'blue', [
    cut('#c08_kinh_lup.png', 4, y=0.34, w=460, bob=True),
    wd('HÃY NHÌN VÀO THỰC TẾ', 4, y=0.64, size=130, box=['THỰC', 'TẾ']),
]))
S.append(grid(5, 'red', [
    lab('BÁT PHỞ ĐẦU NGÕ', 5, 0.5, 0.14, size=84, c='white'),
    cut('c04_to_pho.png', 5, y=0.38, w=600),
    big('10.000Đ', 5, kw='từ', x=0.27, y=0.66, size=110, c='white', shake=False),
    dict(type='strike', at=5, kw='lên', x1=0.1, x2=0.44, y=0.66),
    big('50.000Đ', 5, kw='lên', x=0.73, y=0.66, size=120, c='red'),
]))
S.append(grid(5, 'red', [
    cut('@c03_voi_xang.png', 5, kw='xăng', x=0.2, y=0.36, w=280),
    lab('GIÁ XĂNG', 5, 0.2, 0.5, kw='xăng', size=56, c='yellow'),
    cut('c09_cong_to_dien.png', 5, kw='điện', x=0.5, y=0.36, w=260),
    lab('GIÁ ĐIỆN', 5, 0.5, 0.5, kw='điện', size=56, c='yellow'),
    cut('#c15_cua_hang.png', 5, kw='mặt bằng', x=0.8, y=0.36, w=280),
    lab('MẶT BẰNG', 5, 0.8, 0.5, kw='mặt bằng', size=56, c='yellow'),
    wd('ĐỀU TĂNG CHÓNG MẶT', 5, kw='chóng mặt', y=0.7, size=120, box=['CHÓNG', 'MẶT']),
], kw='giá xăng', tr='slide'))
S.append(grid(6, 'gold', [
    lab('NGUYÊN VẬT LIỆU', 6, 0.5, 0.12, size=84, c='white'),
    cut('c05_duong.png', 6, kw='đường', x=0.2, y=0.34, w=280),
    lab('ĐƯỜNG, NƯỚC', 6, 0.2, 0.48, kw='đường', size=52, c='yellow'),
    cut('c06_binh_khi.png', 6, kw='xê', x=0.5, y=0.34, w=200),
    lab('KHÍ CO2', 6, 0.5, 0.48, kw='xê', size=52, c='yellow'),
    cut('c07_cuon_nhom.png', 6, kw='nhôm', x=0.8, y=0.34, w=290),
    lab('NHÔM VỎ LON', 6, 0.8, 0.48, kw='nhôm', size=52, c='yellow'),
    cut('@c16_nha_may.png', 6, kw='sản xuất', x=0.2, y=0.66, w=280),
    lab('SẢN XUẤT', 6, 0.2, 0.8, kw='sản xuất', size=52, c='yellow'),
    cut('c08_mu_bao_ho.png', 6, kw='lương', x=0.5, y=0.66, w=250),
    lab('NHÂN CÔNG', 6, 0.5, 0.8, kw='lương', size=52, c='yellow'),
    cut('@c04_xe_tai.png', 6, kw='vận chuyển', x=0.8, y=0.66, w=290),
    lab('VẬN CHUYỂN', 6, 0.8, 0.8, kw='vận chuyển', size=52, c='yellow'),
]))
S.append(grid(6, 'red', [
    cut('#c17_bieu_do_tang.png', 6, y=0.32, w=520),
    wd('TẤT CẢ ĐỀU TĂNG', 6, y=0.58, size=130, c='white'),
    wd('CÓ KHOẢN TĂNG GẤP NHIỀU LẦN', 6, kw='gấp', y=0.72, size=104, box=['NHIỀU', 'LẦN']),
], kw='gần như', tr='slide'))
# 7–14: câu hỏi phản biện
S.append(grid(7, 'blue', [
    lab('VỀ MẶT TOÁN HỌC', 7, 0.5, 0.14, size=84, c='yellow'),
    cut('c15_may_tinh.png', 7, y=0.36, w=360),
    wd('KHÔNG THỂ GIỮ NGUYÊN GIÁ GẦN 10 NĂM', 7, kw='không một', y=0.6, size=104, box=['KHÔNG', 'THỂ']),
    wd('KHI CHI PHÍ CỨ TĂNG MÃI', 7, kw='chi phí', y=0.76, size=104, c='red'),
]))
S.append(grid(8, 'red', [
    cut('c05_duong.png', 8, y=0.34, w=460, bob=True),
    wd('MUA ĐƯỜNG BẰNG GIÁ 10 NĂM TRƯỚC?', 8, y=0.64, size=120, hl=['10', 'NĂM', 'TRƯỚC?']),
], tr='cut'))
S.append(grid(9, 'red', [
    cut('c08_mu_bao_ho.png', 9, y=0.34, w=460, bob=True),
    wd('CÔNG NHÂN KHÔNG CẦN LƯƠNG?', 9, y=0.64, size=130, hl=['LƯƠNG?']),
], tr='cut'))
S.append(grid(10, 'red', [
    cut('@c04_xe_tai.png', 10, y=0.34, w=600, anim='left'),
    wd('XE TẢI CHẠY BẰNG NƯỚC LÃ?', 10, y=0.64, size=130, hl=['NƯỚC', 'LÃ?']),
], tr='cut'))
S.append(grid(11, 'red', [
    cut('c09_cong_to_dien.png', 11, y=0.34, w=400, bob=True),
    wd('KHÔNG CẦN ĐÓNG TIỀN ĐIỆN?', 11, y=0.64, size=130, hl=['TIỀN', 'ĐIỆN?']),
], tr='cut'))
S.append(grid(12, 'gold', [
    cut('c21_lon_coca.png', 12, y=0.34, w=420, bob=True),
    wd('VÌ SAO VẪN GIỮ ĐƯỢC GIÁ QUEN THUỘC?', 12, y=0.66, size=120, box=['GIỮ', 'ĐƯỢC', 'GIÁ']),
]))
S.append(grid(13, 'gold', [
    cut('c11_hop_tu_thien.png', 13, y=0.34, w=480, bob=True),
    wd('HỌ ĐANG LÀM TỪ THIỆN?', 13, y=0.66, size=140, hl=['TỪ', 'THIỆN?']),
]))
S.append(grid(14, 'red', [big('KHÔNG PHẢI VẬY!', 14, size=170, c='red')], tr='cut'))
S.append(photo(15, 'p06_day_chuyen_coca.jpg', punch=True, dim=0.45, overlay='purple', overlay_a=0.25, tint='purple', el=[
    wd('CHÀO MỪNG ĐẾN VỚI', 15, y=0.32, size=104, c='white'),
    big('LẠM PHÁT', 15, kw='lạm phát', y=0.46, size=170, c='lime'),
    big('TÀNG HÌNH', 15, kw='tàng hình', y=0.6, size=170, c='lime'),
]))
# 16–17: định nghĩa
S.append(grid(16, 'purple', [
    cut('c25_lon_coca_bop.png', 16, y=0.34, w=460, bob=True),
    wd('LẠM PHÁT TÀNG HÌNH LÀ GÌ?', 16, y=0.66, size=130, box=['TÀNG', 'HÌNH']),
]))
S.append(photo(17, 'p05_ke_coca.jpg', dim=0.4, el=[
    wd('GIÁ TRÊN KỆ VẪN ĐỨNG YÊN', 17, y=0.4, size=120, box=['ĐỨNG', 'YÊN']),
]))
S.append(grid(17, 'purple', [
    cut('c25_lon_coca_bop.png', 17, y=0.3, w=400),
    lab('KÍCH THƯỚC', 17, 0.22, 0.56, kw='kích thước', size=60, c='yellow'),
    lab('TRỌNG LƯỢNG', 17, 0.5, 0.56, kw='trọng lượng', size=60, c='yellow'),
    lab('DUNG TÍCH', 17, 0.78, 0.56, kw='dung tích', size=60, c='yellow'),
    wd('ÂM THẦM GIẢM XUỐNG', 17, kw='âm thầm', y=0.72, size=130, c='red'),
], kw='kích thước', tr='slide'))
# 18–21: ví dụ 500ml → 300ml
S.append(grid(18, 'green', [
    lab('THỬ TƯỞNG TƯỢNG: 10 NĂM TRƯỚC', 18, 0.5, 0.12, size=70, c='white', maxw=980),
    lab('VÍ DỤ GIẢ ĐỊNH', 18, 0.5, 0.18, size=44, c='gray', sync=False, maxw=700),
    cut('c23_chai_coca_lon.png', 18, kw='500', y=0.39, w=230),
    big('500ML', 18, kw='500', y=0.64, size=190, c='lime', count=True),
    big('VỚI 10.000Đ', 18, kw='10 nghìn', y=0.79, size=110, c='white', shake=False),
]))
S.append(grid(19, 'red', [
    lab('NĂM 2026', 19, 0.5, 0.12, kw='2026', size=84, c='white'),
    lab('VÍ DỤ GIẢ ĐỊNH', 19, 0.5, 0.18, size=44, c='gray', sync=False, maxw=700),
    cut('c23_chai_coca_lon.png', 19, x=0.3, y=0.37, w=190),
    lab('TRƯỚC: 500ML', 19, 0.3, 0.56, size=50, c='gray'),
    cut('c24_chai_coca_nho.png', 19, kw='300', x=0.7, y=0.42, w=190),
    lab('NAY', 19, 0.7, 0.56, kw='300', size=50, c='red'),
    big('300ML', 19, kw='300', y=0.68, size=190, c='red', count=True),
    big('VẪN 10.000Đ', 19, kw='10 nghìn', y=0.83, size=110, c='white', shake=False),
]))
S.append(grid(20, 'blue', [
    wd('NGHE CÓ VẺ CHẲNG CÓ GÌ TO TÁT?', 20, size=130, hl=['TO', 'TÁT?']),
]))
S.append(grid(21, 'blue', [
    cut('c10_the_gia.png', 21, y=0.36, w=640),
    big('10.000Đ', 21, kw='10 nghìn', y=0.36, size=140, c='red', shake=False, over=True),
    wd('CÓ TĂNG THÊM ĐỒNG NÀO ĐÂU!', 21, kw='tăng thêm', y=0.66, size=120, c='white'),
]))
# 22–28: phép tính
S.append(grid(22, 'gold', [big('KHOAN ĐÃ!', 22, size=230, c='yellow')], tr='cut'))
S.append(grid(23, 'gold', [
    cut('c15_may_tinh.png', 23, y=0.34, w=380, bob=True),
    wd('MỘT PHÉP TÍNH ĐƠN GIẢN', 23, y=0.64, size=130, box=['PHÉP', 'TÍNH']),
]))
S.append(grid(24, 'green', [
    lab('NGÀY TRƯỚC', 24, 0.5, 0.2, size=90, c='yellow'),
    big('10.000Đ : 500ML', 24, kw='mỗi', y=0.4, size=110, c='white', shake=False),
    big('= 20 ĐỒNG/ML', 24, kw='20', y=0.58, size=150, c='lime'),
]))
S.append(grid(25, 'red', [
    lab('BÂY GIỜ', 25, 0.5, 0.2, size=90, c='yellow'),
    big('10.000Đ : 300ML', 25, kw='300', y=0.4, size=110, c='white', shake=False),
    big('HƠN 33 ĐỒNG/ML', 25, kw='33', y=0.58, size=140, c='red'),
]))
S.append(grid(26, 'red', [
    big('GIÁ THỰC TẾ MỖI ML', 26, y=0.12, size=96, c='white', shake=False),
    dict(type='bars', at=26, vals=[20, 33.3], cols=['green', 'red'], y=0.66, h=760, bw=300, step=1.6,
         labels=['NGÀY TRƯỚC', 'BÂY GIỜ'], tops=['20Đ', '33,3Đ']),
    big('+66,7%', 26, kw='66', y=0.8, size=190, c='red', count=True),
]))
S.append(grid(27, 'gold', [
    wd('MUỐN ĐỦ 500ML NHƯ NGÀY TRƯỚC', 27, y=0.2, size=104, c='white'),
    cut('c23_chai_coca_lon.png', 27, y=0.45, w=200),
    big('GẦN 16.700Đ', 27, kw='16', y=0.7, size=170, c='lime', count=True),
]))
S.append(photo(28, 'p05_ke_coca.jpg', dim=0.45, el=[
    cut('c10_the_gia.png', 28, kw='bảng giá', y=0.32, w=600),
    big('10.000Đ', 28, kw='10 nghìn', y=0.32, size=130, c='red', shake=False, over=True),
    wd('VẪN NẰM IM Ở ĐÓ', 28, kw='nằm im', y=0.56, size=120, c='white'),
    wd('NHƯ THỂ CHẲNG CÓ GÌ XẢY RA', 28, kw='như thể', y=0.7, size=104, box=['CHẲNG', 'CÓ', 'GÌ']),
]))
# 29–36: vì sao doanh nghiệp làm vậy
S.append(grid(29, 'purple', [
    cut('c19_duong_vong.png', 29, y=0.32, w=600),
    wd('VÌ SAO ĐI ĐƯỜNG VÒNG?', 29, y=0.6, size=130, box=['ĐƯỜNG', 'VÒNG?']),
    lab('THAY VÌ TĂNG GIÁ THẲNG THỪNG', 29, 0.5, 0.74, kw='thay vì', size=66, c='yellow', maxw=980),
]))
S.append(photo(30, 'p04_nguoi_mua_sam.jpg', dim=0.35, el=[
    wd('NGƯỜI TIÊU DÙNG', 30, y=0.3, size=120, c='white'),
    wd('RẤT NHẠY CẢM VỚI GIÁ CẢ', 30, kw='nhạy cảm', y=0.44, size=120, box=['NHẠY', 'CẢM']),
]))
S.append(grid(31, 'red', [
    lab('NẾU NGÀY MAI TĂNG GIÁ', 31, 0.5, 0.14, size=80, c='white'),
    cut('c21_lon_coca.png', 31, y=0.38, w=380),
    big('10.000Đ', 31, kw='từ', x=0.27, y=0.66, size=110, c='white', shake=False),
    dict(type='strike', at=31, kw='17', x1=0.1, x2=0.44, y=0.66),
    big('17.000Đ', 31, kw='17', x=0.73, y=0.66, size=120, c='red', count=True),
]))
S.append(grid(31, 'red', [
    cut('c16_loa.png', 31, kw='kêu', x=0.2, y=0.36, w=280),
    lab('KÊU ĐẮT', 31, 0.2, 0.5, kw='kêu', size=56, c='yellow'),
    cut('c26_doi_hang.png', 31, kw='chuyển', x=0.5, y=0.36, w=300),
    lab('ĐỔI HÃNG KHÁC', 31, 0.5, 0.5, kw='chuyển', size=56, c='yellow'),
    cut('c17_ban_tay_stop.png', 31, kw='tẩy chay', x=0.8, y=0.36, w=260),
    lab('TẨY CHAY', 31, 0.8, 0.5, kw='tẩy chay', size=56, c='yellow'),
    wd('NGƯỜI MUA PHẢN ỨNG NGAY', 31, y=0.72, size=110, c='white', sync=False, dt=0.2),
], kw='kêu đắt', tr='slide'))
S.append(photo(32, 'p04_nguoi_mua_sam.jpg', dim=0.4, el=[
    wd('GIỮ NGUYÊN GIÁ 10.000Đ', 32, y=0.26, size=110, c='lime'),
    wd('ÂM THẦM ĐỔI DUNG TÍCH', 32, kw='âm thầm', y=0.4, size=110, box=['DUNG', 'TÍCH']),
]))
S.append(grid(32, 'gold', [
    cut('c18_vi_tien.png', 32, y=0.32, w=460),
    wd('TA VẪN VUI VẺ MUA HÀNG', 32, y=0.58, size=116, c='white'),
    wd('MÀ KHÔNG BIẾT MÌNH ĐANG TRẢ NHIỀU HƠN', 32, kw='chẳng hề', y=0.72, size=100, box=['TRẢ', 'NHIỀU', 'HƠN']),
], kw='vui vẻ', tr='slide'))
S.append(grid(33, 'blue', [
    lab('GÓC ĐỘ QUẢN TRỊ DOANH NGHIỆP', 33, 0.5, 0.14, size=70, c='yellow', maxw=980),
    cut('@c22_banh_rang.png', 33, y=0.36, w=440, bob=True),
    wd('THÍCH NGHI VỚI LẠM PHÁT CHI PHÍ', 33, kw='thích nghi', y=0.64, size=116, box=['LẠM', 'PHÁT', 'CHI', 'PHÍ']),
]))
S.append(grid(34, 'blue', [
    cut('c05_duong.png', 34, kw='nguyên liệu', x=0.2, y=0.2, w=220),
    lab('NGUYÊN LIỆU', 34, 0.2, 0.31, kw='nguyên liệu', size=50, c='yellow'),
    cut('c08_mu_bao_ho.png', 34, kw='nhân công', x=0.5, y=0.2, w=220),
    lab('NHÂN CÔNG', 34, 0.5, 0.31, kw='nhân công', size=50, c='yellow'),
    cut('@c04_xe_tai.png', 34, kw='vận chuyển', x=0.8, y=0.2, w=240),
    lab('VẬN CHUYỂN', 34, 0.8, 0.31, kw='vận chuyển', size=50, c='yellow'),
    cut('@c30_khien.png', 34, kw='bảo vệ', y=0.52, w=300),
    big('BẢO VỆ BIÊN LỢI NHUẬN', 34, kw='bảo vệ', y=0.74, size=110, c='lime'),
]))
S.append(grid(35, 'teal', [
    wd('HỌ CÓ 3 CÁCH', 35, y=0.12, size=110, c='white', sync=False),
    cut('@c10_mui_ten_tang.png', 35, kw='tăng giá', x=0.2, y=0.36, w=260),
    lab('TĂNG GIÁ', 35, 0.2, 0.5, kw='tăng giá', size=56, c='white'),
    cut('@c19_bieu_do_giam.png', 35, kw='cắt giảm', x=0.5, y=0.36, w=260),
    lab('CẮT CHI PHÍ', 35, 0.5, 0.5, kw='cắt giảm', size=56, c='white'),
    cut('c25_lon_coca_bop.png', 35, kw='giảm lượng', x=0.8, y=0.36, w=240),
    lab('GIẢM LƯỢNG', 35, 0.8, 0.5, kw='giảm lượng', size=56, c='lime'),
    wd('TRONG MỖI ĐƠN VỊ BÁN RA', 35, kw='mỗi', y=0.7, size=100, box=['MỖI', 'ĐƠN', 'VỊ']),
]))
S.append(grid(36, 'purple', [
    lab('TRONG KINH TẾ HỌC', 36, 0.5, 0.22, size=84, c='white'),
    big('SHRINKFLATION', 36, kw='Shrink', y=0.42, size=140, c='lime'),
    wd('LẠM PHÁT QUA VIỆC THU NHỎ SẢN PHẨM', 36, kw='tức', y=0.6, size=110, box=['THU', 'NHỎ']),
]))
# 37–39: không chỉ nước ngọt
S.append(grid(37, 'gold', [
    cut('c21_lon_coca.png', 37, y=0.34, w=400),
    wd('KHÔNG PHẢI TRƯỜNG HỢP DUY NHẤT', 37, kw='không phải', y=0.64, size=120, box=['DUY', 'NHẤT']),
]))
S.append(grid(38, 'gold', [
    cut('c12_goi_banh.png', 38, kw='bánh', x=0.2, y=0.36, w=280),
    lab('GÓI BÁNH', 38, 0.2, 0.52, kw='bánh', size=56, c='yellow'),
    cut('c13_hop_ca_phe.png', 38, kw='cà phê', x=0.5, y=0.36, w=240),
    lab('CÀ PHÊ', 38, 0.5, 0.52, kw='cà phê', size=56, c='yellow'),
    cut('c14_dau_goi.png', 38, kw='dầu gội', x=0.8, y=0.36, w=200),
    lab('DẦU GỘI', 38, 0.8, 0.52, kw='dầu gội', size=56, c='yellow'),
    wd('VÀ RẤT NHIỀU SẢN PHẨM KHÁC', 38, kw='rất nhiều', y=0.72, size=110, c='white'),
]))
S.append(grid(39, 'red', [
    cut('c12_goi_banh.png', 39, y=0.32, w=440),
    wd('GIÁ TIỀN VẪN THẾ', 39, y=0.58, size=120, c='lime'),
    wd('HÀNG BÊN TRONG ÍT ĐI', 39, kw='lượng hàng', y=0.72, size=120, c='red'),
]))
# 40–43: ai chịu thiệt
S.append(grid(40, 'purple', [
    cut('#c09_dau_hoi.png', 40, y=0.34, w=320, bob=True),
    wd('AI CHỊU THIỆT CUỐI CÙNG?', 40, y=0.62, size=140, hl=['THIỆT']),
], tr='cut'))
S.append(grid(41, 'red', [big('CHÍNH LÀ CHÚNG TA', 41, size=170, c='red')], tr='cut'))
S.append(grid(42, 'gold', [
    cut('c18_vi_tien.png', 42, y=0.32, w=460),
    wd('CÙNG SỐ TIỀN ẤY', 42, kw='cùng số', y=0.58, size=120, c='white'),
    wd('MUA ÍT SẢN PHẨM HƠN', 42, kw='mua ít', y=0.72, size=120, box=['ÍT']),
]))
S.append(grid(43, 'purple', [
    cut('c25_lon_coca_bop.png', 43, y=0.32, w=420),
    wd('BỊ TĂNG GIÁ MÀ CHẲNG HAY BIẾT', 43, kw='chẳng biết', y=0.64, size=120, box=['CHẲNG', 'HAY', 'BIẾT']),
]))
# 44–48: lời khuyên + câu hỏi
S.append(photo(44, '@p16_sieu_thi.jpg', dim=0.35, el=[
    wd('LẦN TỚI VÀO SIÊU THỊ', 44, y=0.28, size=116, c='white'),
    wd('ĐỪNG CHỈ NHÌN BẢNG GIÁ', 44, kw='đừng', y=0.42, size=120, box=['BẢNG', 'GIÁ']),
]))
S.append(grid(45, 'teal', [
    cut('#c08_kinh_lup.png', 45, y=0.3, w=420),
    lab('DUNG TÍCH', 45, 0.22, 0.56, kw='dung tích', size=62, c='yellow'),
    lab('TRỌNG LƯỢNG', 45, 0.5, 0.56, kw='trọng lượng', size=62, c='yellow'),
    lab('BÊN TRONG', 45, 0.78, 0.56, kw='bên trong', size=62, c='yellow'),
    wd('NHÌN CẢ NHỮNG GÌ TRONG BAO BÌ', 45, kw='bao bì', y=0.72, size=110, box=['BAO', 'BÌ']),
]))
S.append(photo(46, 'p04_nguoi_mua_sam.jpg', dim=0.4, el=[
    wd('THỨ ĐẮT LÊN KHÔNG PHẢI GIÁ TIỀN', 46, y=0.28, size=110, strike=['GIÁ', 'TIỀN']),
    wd('MÀ LÀ THỨ BẠN NHẬN ĐƯỢC', 46, kw='mà là', y=0.44, size=120, box=['NHẬN', 'ĐƯỢC']),
]))
S.append(grid(47, 'gold', [
    cut('@c26_can_dia.png', 47, y=0.3, w=460),
    wd('BÌNH ỔN GIÁ CÓ LỢI?', 47, kw='bình ổn', y=0.58, size=120, c='lime'),
    wd('HAY TĂNG GIÁ KHÉO LÉO?', 47, kw='hay chỉ', y=0.72, size=120, c='red'),
]))
S.append(grid(48, 'gold', [
    big('BẠN NGHĨ SAO?', 48, y=0.38, size=180, c='yellow'),
    wd('ĐỂ LẠI Ý KIẾN BÊN DƯỚI', 48, y=0.54, size=110, c='white'),
    wd('CHIA SẺ GÓC NHÌN – KHÔNG PHẢI KHUYẾN NGHỊ ĐẦU TƯ', 48, y=0.82, size=52, c='gray', sync=False, dt=1.5),
]))

if __name__ == '__main__':
    tts = json.load(open(sys.argv[1], encoding='utf-8'))
    spec = {k: tts[k] for k in ('texts', 'sents', 'voice_urls', 'pauses')}
    spec.update(scenes=S, tint='purple', music_db=-33,
                thumb=dict(lines=[dict(t='GIÁ VẪN 10.000Đ', c='white', size=120),
                                  dict(t='NHƯNG BẠN ĐANG MẤT TIỀN', c='lime', size=110),
                                  dict(t='LẠM PHÁT TÀNG HÌNH', c='yellow', size=120)],
                           img=J + 'p05_ke_coca.jpg', chip='Tư Duy Tài Chính'))
    if len(sys.argv) > 2:
        old = json.load(open(sys.argv[2], encoding='utf-8'))
        if old.get('wt'):
            spec['wt'] = old['wt']
    print(json.dumps(spec, ensure_ascii=False))
