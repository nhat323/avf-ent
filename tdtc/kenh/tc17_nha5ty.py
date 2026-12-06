"""tc17 – Một căn nhà 5 tỷ … vốn vay. Dựng spec motion2 từ tts.json (W87) + bảng cảnh.
at = cụm đầu câu (tìm tuần tự từ câu trước) → chỉ số câu."""
import json, re, sys, unicodedata

tts = json.load(open('tts.json'))
n = max(tts['sents']) + 1
stext = [''] * n
for si, t in zip(tts['sents'], tts['texts']):
    stext[si] = (stext[si] + ' ' + t).strip()


def norm(s):
    s = unicodedata.normalize('NFC', s).lower()
    return re.sub(r'[^\w%]+', ' ', s).strip()


NS = [norm(x) for x in stext]
cur = [0]


def S(prefix):
    p = norm(prefix)
    for i in range(cur[0], n):
        if NS[i].startswith(p):
            cur[0] = i
            return i
    for i in range(n):
        if NS[i].startswith(p):
            print('LUI LAI', prefix, i, file=sys.stderr)
            return i
    sys.exit('KHONG THAY: ' + prefix)


IMG = 'cp/tc17/'


def ph(name, cap, at=None, x=0.5, y=0.3, capc='lime', w=0.62, **k):
    d = dict(type='photo', src=IMG + name + '.jpg', cap=cap, capc=capc, x=x, y=y, w=w)
    if at is not None:
        d['at'] = at
    d.update(k)
    return d


def tx(t, at=None, x=0.5, y=0.5, c='white', size=None, **k):
    d = dict(type='text', t=t, x=x, y=y, c=c)
    if size:
        d['size'] = size
    if at is not None:
        d['at'] = at
    d.update(k)
    return d


def ic(name, at=None, x=0.5, y=0.5, c='white', label=None, size=None, **k):
    d = dict(type='icon', name=name, x=x, y=y, c=c)
    if label:
        d['label'] = label
    if size:
        d['size'] = size
    if at is not None:
        d['at'] = at
    d.update(k)
    return d


def num(v, suf, at=None, x=0.5, y=0.5, c='red', pre='', dec=0, size=None, **k):
    d = dict(type='num', v=v, suf=suf, pre=pre, dec=dec, x=x, y=y, c=c)
    if size:
        d['size'] = size
    if at is not None:
        d['at'] = at
    d.update(k)
    return d


def chip(t, at=None, x=0.5, y=0.8, c='red', **k):
    d = dict(type='chip', t=t, x=x, y=y, c=c)
    if at is not None:
        d['at'] = at
    d.update(k)
    return d


def box(t, at=None, x=0.5, y=0.5, c='white', **k):
    d = dict(type='box', t=t, x=x, y=y, c=c)
    if at is not None:
        d['at'] = at
    d.update(k)
    return d


def lst(rows, at, x=0.5, y=0.6, **k):
    d = dict(type='list', rows=rows, at=at, x=x, y=y)
    d.update(k)
    return d


def B(frm, items, trans='slide', **k):
    d = dict(items=items, trans=trans)
    if frm is not None:
        d['from'] = frm
    d.update(k)
    return d


def heading(prefix, so, t):
    i = S(re.sub(r'^\d+\.\s*', '', prefix))
    if i > 0 and re.fullmatch(r'\d+', NS[i - 1]):
        i -= 1
    return B(i, [chip(f'PHẦN {so}', i, y=0.36, c='yellow'), tx(t, i, y=0.47, size=72, maxw=0.82, dt=0.3)], trans='through', zoom=1.06)


boards = []
# ---- MỞ ĐẦU (hook: có hình từ khung 0)
boards.append(B(None, [
    tx('CĂN NHÀ 5 TỶ', None, y=0.2, size=96),
    tx('VAY 4 TỶ', None, y=0.27, c='red', size=110),
    chip('BẠN MẤT BAO NHIÊU TIỀN?', None, y=0.345),
    ph('g01_mo_nha', 'Căn nhà đầu tiên', S('Đó là mua căn nhà đầu tiên'), y=0.56, w=0.7),
    ic('hourglass', S('Bạn có thể phải mất 10 năm'), x=0.3, y=0.8, c='yellow', size=170, label='10–15 năm tích lũy'),
    ph('g02_tich_luy', 'Tích lũy', S('Bạn có thể phải mất 10 năm'), x=0.72, y=0.8, w=0.4, dt=0.8, focus=False),
], zoom=1.08))
i = S('Và khi nhìn thấy một căn nhà')
boards.append(B(i, [
    ic('house', i, x=0.5, y=0.2, c='white', label='Căn nhà'), num(5, ' TỶ', i, x=0.5, y=0.37, c='white', dt=0.4),
    ic('money', S('Mình có 1 tỷ'), x=0.27, y=0.5, c='lime', label='1 tỷ trong tay'),
    ic('bank', S('Mình có 1 tỷ'), x=0.73, y=0.5, c='red', label='Vay thêm 4 tỷ', dt=1.6),
    ic('chart', S('Giá nhà đất về lâu dài'), x=0.27, y=0.72, c='lime', size=170, label='Giá có thể tăng'),
    ic('calendar', S('Tiền thuê nhà hàng tháng'), x=0.73, y=0.72, c='yellow', size=170, label='Tiền thuê mỗi tháng'),
    chip('TẠI SAO KHÔNG VAY?', S('Vậy tại sao không vay'), y=0.86),
]))
i = S('Nghe qua, đây có vẻ')
boards.append(B(i, [
    tx('HỢP LÝ?', i, y=0.16, c='lime', size=90),
    ph('g03_ky_vay', 'Ký hợp đồng vay', S('Nhưng có một vấn đề'), y=0.36, capc='red'),
    box('Tiền để MUA căn nhà', S('Đó là họ chỉ tính xem'), y=0.58, c='lime', maxw=0.7),
    box('Tiền để GIỮ căn nhà', S('Nhưng lại chưa tính xem'), y=0.68, c='red'),
    tx('?', S('Nhưng lại chưa tính xem'), x=0.86, y=0.68, c='red', size=110, dt=0.6),
]))
i = S('Và đôi khi, thứ khiến')
boards.append(B(i, [
    ph('g04_ganh_no', 'Kiệt quệ tài chính', i, y=0.3, capc='red'),
    tx('GIÁ MUA QUÁ CAO', i, y=0.52, c='gray', size=60, strike_at=S('Mà là khoản nợ phải trả')),
    tx('NỢ HÀNG THÁNG', S('Mà là khoản nợ phải trả'), y=0.63, c='red', size=84),
    tx('15 – 20 NĂM', S('Mà là khoản nợ phải trả'), y=0.71, c='red', size=70, dt=0.8),
]))
i = S('Hôm nay, chúng ta sẽ cùng')
boards.append(B(i, [
    tx('VÍ DỤ THỰC TẾ', i, y=0.14, c='yellow', size=64),
    ic('house', S('Một căn nhà trị giá 5 tỷ'), x=0.27, y=0.3, label='Nhà 5 tỷ'),
    ic('money', S('Bạn có 1 tỷ đồng tiền tích lũy'), x=0.73, y=0.3, c='lime', label='Vốn 1 tỷ'),
    ic('bank', S('Và quyết định vay ngân hàng 4 tỷ'), x=0.27, y=0.56, c='red', label='Vay 4 tỷ'),
    ic('calendar', S('Và quyết định vay ngân hàng 4 tỷ'), x=0.73, y=0.56, c='yellow', label='20 năm', dt=1.4),
    chip('KHÔN NGOAN?', S('Liệu đây có phải'), y=0.76),
], trans='through'))
# ---- PHẦN 1
boards.append(heading('1. Đừng chỉ nhìn', 1, 'ĐỪNG CHỈ NHÌN GIÁ NHÀ, HÃY NHÌN KHOẢN NỢ'))
i = S('Đầu tiên, chúng ta hãy nhìn')
boards.append(B(i, [
    box('BÀI TOÁN', i, y=0.14, c='yellow'),
    lst([['dot', 'Giá trị căn nhà: 5 tỷ', S('Giá trị căn nhà: 5 tỷ')], ['dot', 'Vốn tự có: 1 tỷ', S('Vốn tự có')],
         ['dot', 'Vay ngân hàng: 4 tỷ', S('Khoản vay ngân hàng')], ['dot', 'Thời hạn: 20 năm', S('Thời hạn vay')]],
        S('Giá trị căn nhà: 5 tỷ'), y=0.36, mc='yellow'),
    ic('percent', S('Giả sử lãi suất vay là 8%'), x=0.3, y=0.62, c='red', size=170, label='8%/năm (giả định)'),
    num(33.5, ' TR', S('Nếu ngân hàng áp dụng'), x=0.68, y=0.6, dec=1, size=130, dt=2.5),
    tx('MỖI THÁNG', S('Nếu ngân hàng áp dụng'), x=0.68, y=0.67, c='red', size=48, dt=3.2),
    tx('TRẢ GÓP ĐỀU · GỐC + LÃI THEO DƯ NỢ', S('Nếu ngân hàng áp dụng'), y=0.78, c='gray', size=34, dt=0.5),
]))
i = S('Hãy dừng lại một chút')
boards.append(B(i, [
    ph('g08_vi_mong', 'Chi tiêu gia đình', i, y=0.27),
    lst([['check', 'Ăn uống, sinh hoạt'], ['check', 'Nuôi con'], ['check', 'Chăm sóc gia đình']], S('Bạn không chỉ phải kiếm đủ'), y=0.5, step=0.9),
    chip('+33 TRIỆU/THÁNG → NGÂN HÀNG', S('Bạn còn phải dành ra'), y=0.66),
]))
i = S('Một năm là khoảng 402')
boards.append(B(i, [
    num(402, ' TR/NĂM', i, y=0.14, c='red', size=110),
    num(8.03, ' TỶ', S('Trong 20 năm, tổng số tiền'), x=0.27, y=0.28, dec=2, size=86),
    tx('TRẢ NGÂN HÀNG 20 NĂM', S('Trong 20 năm, tổng số tiền'), x=0.27, y=0.33, c='red', size=30, dt=0.5),
    num(9.03, ' TỶ', S('Cộng với 1 tỷ đồng vốn'), x=0.74, y=0.28, dec=2, c='yellow', size=86),
    tx('TỔNG BỎ RA', S('Cộng với 1 tỷ đồng vốn'), x=0.74, y=0.33, c='yellow', size=30, dt=0.5),
    {'type': 'bars', 'x': 0.5, 'y': 0.56, 'vals': [5, 9.03], 'labels': ['Giá nhà', 'Tổng bỏ ra'], 'tops': ['5 tỷ', '9,03 tỷ'],
     'cols': ['lime', 'red'], 'w': 0.6, 'h': 0.2, 'at': S('Một căn nhà giá 5 tỷ đồng, nhưng'), 'step': 1.0},
    chip('HƠN 4 TỶ ĐI ĐÂU?', S('Vậy hơn 4 tỷ đồng chênh lệch'), y=0.74),
    tx('= TIỀN LÃI VAY', S('Đó chính là chi phí lãi vay'), y=0.82, c='red', size=80),
]))
i = S('Và đây mới chỉ là phép tính')
boards.append(B(i, [
    ph('g10_bao_tri', 'Chi phí phát sinh', i, y=0.28, capc='yellow'),
    tx('PHÉP TÍNH MINH HOẠ', i, y=0.48, c='yellow', size=48),
    lst([['x', 'Mua bán, thuế phí'], ['x', 'Bảo trì, nội thất'], ['x', 'Khoản phát sinh khác']], i, y=0.62, dt=1.2, step=1.0),
]))
i = S('Rất nhiều người khi mua nhà')
boards.append(B(i, [
    ic('eye', i, x=0.27, y=0.22, c='gray', label='Giá trị tài sản'),
    ic('eye', S('Nhưng người có tư duy tài chính'), x=0.73, y=0.22, c='lime', label='Tổng chi phí sở hữu'),
    ic('house', S('Bởi vì một căn nhà có thể là tài sản'), x=0.27, y=0.56, c='lime', label='Tài sản'),
    ic('doc', S('Nhưng khoản vay đi kèm'), x=0.73, y=0.56, c='red', label='Nghĩa vụ nhiều năm'),
    {'type': 'line', 'x1': 0.5, 'y1': 0.1, 'x2': 0.5, 'y2': 0.7, 'at': S('Nhưng người có tư duy tài chính')},
]))
# ---- PHẦN 2
boards.append(heading('2. Điều gì xảy ra', 2, 'ĐIỀU GÌ XẢY RA NẾU LÃI SUẤT TĂNG?'))
i = S('Đây mới là phần đáng sợ')
boards.append(B(i, [
    ph('g06_lai_tang', 'Lãi suất điều chỉnh', i, y=0.28, capc='red'),
    box('LÃI ƯU ĐÃI', S('Bởi vì nhiều người ký'), x=0.3, y=0.52, c='lime'),
    ic('right', S('Nhưng sau thời gian ưu đãi'), x=0.52, y=0.52, c='gray', size=90, focus=False),
    box('ĐIỀU CHỈNH', S('Nhưng sau thời gian ưu đãi'), x=0.74, y=0.52, c='red', dt=0.3),
    ic('up', S('Nhưng sau thời gian ưu đãi'), x=0.74, y=0.64, c='red', size=110, dt=0.8),
]))
i = S('Hãy cùng nhìn vào ba kịch bản')
k1, k2, k3 = S('Kịch bản thứ nhất'), S('Kịch bản thứ hai'), S('Kịch bản thứ ba')
boards.append(B(i, [
    tx('3 KỊCH BẢN', i, y=0.12, c='yellow', size=80),
    tx('VAY 4 TỶ · 20 NĂM · TRẢ GÓP ĐỀU', S('Vẫn là khoản vay 4 tỷ'), y=0.19, c='gray', size=36),
    {'type': 'bars', 'x': 0.5, 'y': 0.44, 'vals': [33.5, 38.6, 44], 'labels': ['Lãi 8%', 'Lãi 10%', 'Lãi 12%'],
     'tops': ['33,5 tr/th', '38,6 tr/th', '44 tr/th'], 'cols': ['lime', 'yellow', 'red'], 'w': 0.8, 'h': 0.24,
     'at': k1, 'ats': [S('Bạn phải trả khoảng 33,5'), S('Khoản trả tăng lên khoảng 38,6'), S('Bạn phải trả khoảng 44')]},
    num(10, ' TR/THÁNG', S('Khi lãi suất tăng từ 8%'), pre='+', y=0.72, size=110),
    num(127, ' TR/NĂM', S('Một năm tăng thêm khoảng 127'), pre='+', y=0.81, size=90),
]))
i = S('Với một gia đình có thu nhập trung bình')
boards.append(B(i, [
    ph('g04_ganh_no', 'Chất lượng sống giảm', i, y=0.26, capc='red'),
    lst([['down', 'Cắt giảm chi tiêu', S('Bạn phải cắt giảm')], ['down', 'Trì hoãn kế hoạch', S('Trì hoãn những kế hoạch')],
         ['down', 'Hạn chế đầu tư khác', S('Hạn chế các khoản đầu tư')], ['x', 'Dùng tiền tiết kiệm trả nợ', S('Thậm chí, có những gia đình')]],
        S('Bạn phải cắt giảm'), y=0.6, mc='red'),
]))
i = S('Điều đáng nói là ngân hàng')
boards.append(B(i, [
    ic('bank', i, x=0.27, y=0.2, c='red', label='Ngân hàng'),
    ic('calendar', S('Đến kỳ thanh toán'), x=0.73, y=0.2, c='yellow', label='Kỳ trả nợ vẫn đến'),
    tx('ĐỪNG TÍNH THEO LÃI ƯU ĐÃI', S('Vì vậy, khi vay tiền mua nhà'), y=0.42, c='lime', size=56, maxw=0.85),
    chip('+2%? +4%? VẪN TRẢ ĐƯỢC?', S('Hãy tự hỏi'), y=0.56),
    ic('warning', S('Nếu câu trả lời là không'), y=0.72, c='red', size=170, label='Vượt quá khả năng'),
]))
# ---- PHẦN 3
boards.append(heading('3. Khi thu nhập giảm', 3, 'KHI THU NHẬP GIẢM, KHOẢN NỢ THÀNH ÁP LỰC'))
i = S('Hãy tưởng tượng một gia đình')
boards.append(B(i, [
    ic('people', i, y=0.15, c='white', label='Hai vợ chồng'),
    num(70, ' TR/THÁNG', S('Tổng thu nhập mỗi tháng'), y=0.3, c='lime', size=110),
    ic('bank', S('Họ quyết định vay 4 tỷ'), x=0.27, y=0.47, c='red', size=170, label='Vay 4 tỷ'),
    num(33.5, ' TR', S('Khi lãi suất ở mức 8%'), x=0.72, y=0.45, dec=1, size=110),
    tx('TRẢ NGÂN HÀNG', S('Khi lãi suất ở mức 8%'), x=0.72, y=0.51, c='red', size=36, dt=0.6),
    tx('≈ 1/2 THU NHẬP', S('Như vậy, gần một nửa'), y=0.63, c='yellow', size=76),
    tx('CÒN LẠI CHO MỌI CHI TIÊU', S('30 triệu đồng còn lại'), y=0.72, c='white', size=44),
]))
i = S('Thoạt nhìn, họ vẫn')
boards.append(B(i, [
    ph('g07_mat_viec', 'Mất việc', S('Nhưng chuyện gì sẽ xảy ra'), y=0.26, capc='red'),
    tx('70 TR → 40 TR', S('Thu nhập gia đình giảm'), y=0.47, c='red', size=86),
    tx('NỢ VẪN 33,5 TR', S('Trong khi khoản trả ngân hàng vẫn'), y=0.56, c='white', size=66),
    num(6.5, ' TR', S('Chỉ còn 6,5 triệu'), y=0.68, dec=1, size=150),
    tx('ĐỂ SỐNG CẢ THÁNG', S('Chỉ còn 6,5 triệu'), y=0.76, c='red', size=44, dt=0.7),
    ic('check', i, y=0.2, c='lime', size=120, out=S('Nhưng chuyện gì sẽ xảy ra'), focus=False),
]))
i = S('Bạn có thể thấy vấn đề')
boards.append(B(i, [
    tx('VẤN ĐỀ Ở ĐÂU?', i, y=0.1, c='yellow', size=64),
    lst([['check', 'Không phải nhà xấu', S('Họ không nhất thiết mua')], ['check', 'Không phải đầu tư sai', S('Họ cũng không nhất thiết')],
         ['x', 'Vị thế quá mong manh', S('Nhưng họ đã đặt mình')]], S('Họ không nhất thiết mua'), y=0.24),
    ic('warning', S('Chỉ cần một biến cố nhỏ'), y=0.45, c='red', size=170, label='Biến cố nhỏ, kế hoạch đảo lộn'),
    box('Thu nhập TỐT NHẤT', S('Họ tính toán dựa trên'), x=0.5, y=0.63, c='lime'),
    box('Thu nhập XẤU ĐI?', S('Nhưng lại không chuẩn bị'), x=0.5, y=0.72, c='red'),
    ic('shield', S('Một quyết định tài chính tốt không chỉ'), y=0.86, c='lime', size=130, label='Tồn tại khi hoàn cảnh đổi'),
]))
# ---- PHẦN 4
boards.append(heading('4. Căn nhà tăng giá', 4, 'NHÀ TĂNG GIÁ CHƯA CHẮC BẠN CÓ LỜI'))
i = S('Đây là một trong những nhầm lẫn')
boards.append(B(i, [
    tx('GIÁ TĂNG = CÓ LỜI?', i, y=0.14, c='yellow', size=72),
    ic('house', S('Ví dụ, bạn mua căn nhà 5 tỷ'), x=0.27, y=0.32, label='Mua 5 tỷ'),
    {'type': 'arrow', 'x1': 0.42, 'y1': 0.3, 'x2': 0.58, 'y2': 0.3, 'c': 'gray', 'at': S('Sau 5 năm, giá căn nhà')},
    ic('house', S('Sau 5 năm, giá căn nhà'), x=0.73, y=0.32, c='lime', label='5 năm sau: 6 tỷ', dt=0.5),
    chip('+1 TỶ?', S('Bạn nghĩ rằng mình đã kiếm'), y=0.47, c='lime'),
    lst([['x', 'Vốn ban đầu 1 tỷ', S('Bạn đã bỏ ra 1 tỷ')], ['x', 'Gốc + lãi 5 năm', S('Bạn đã trả tiền gốc')],
         ['x', 'Thuế phí, bảo trì, sửa chữa', S('Bạn còn có những khoản')], ['x', 'Không có dòng tiền thuê', S('Đồng thời, nếu căn nhà')]],
        S('Bạn đã bỏ ra 1 tỷ'), y=0.66),
]))
i = S('Vì vậy, mức tăng giá 1 tỷ')
boards.append(B(i, [
    tx('TĂNG 1 TỶ ≠ LỜI 1 TỶ', i, y=0.14, c='red', size=74),
    lst([['dot', 'Dư nợ còn lại'], ['dot', 'Tổng lãi đã trả'], ['dot', 'Chi phí sở hữu'], ['dot', 'Giá bán thực tế']],
        S('Bạn phải tính đến số dư nợ'), y=0.3, step=0.8, mc='yellow'),
    ph('g09_kho_ban', 'Rao 6 tỷ ≠ bán được 6 tỷ', S('Đặc biệt, đừng nhầm lẫn'), y=0.6, capc='red'),
    ic('hourglass', S('Nếu thị trường thanh khoản yếu'), y=0.83, c='yellow', size=130, label='Chờ lâu hoặc giảm giá'),
]))
i = S('Đó là lý do người đầu tư')
boards.append(B(i, [
    tx('3 YẾU TỐ', i, y=0.16, c='yellow', size=80),
    ic('house', S('Giá trị tài sản'), x=0.2, y=0.38, c='white', size=170, label='Giá trị tài sản', lmaxw=0.26),
    ic('money', S('Dòng tiền'), x=0.5, y=0.38, c='lime', size=170, label='Dòng tiền', lmaxw=0.26),
    ic('coin', S('Khả năng thanh khoản'), x=0.8, y=0.38, c='cyan', size=170, label='Thanh khoản', lmaxw=0.26),
    ic('warning', S('Thiếu một trong ba'), y=0.62, c='red', size=150, label='Thiếu 1 = rủi ro hơn'),
], trans='through'))
# ---- PHẦN 5
boards.append(heading('5. Vậy khi nào', 5, 'KHI NÀO VAY MUA NHÀ LÀ HỢP LÝ?'))
i = S('Đến đây, có thể bạn')
boards.append(B(i, [
    tx('VAY = SAI LẦM?', i, y=0.14, c='gray', size=76, strike_at=S('Nhưng không phải như vậy')),
    ic('scale', S('Vấn đề nằm ở việc bạn sử dụng'), y=0.3, c='yellow', size=200, label='Đòn bẩy vừa sức'),
    lst([['check', 'Công việc ổn định'], ['check', 'Thu nhập tốt'], ['check', 'Quỹ dự phòng đủ'], ['check', 'Nợ trong tầm kiểm soát']],
        S('Nếu bạn có công việc ổn định'), y=0.6, step=1.4),
]))
i = S('Đặc biệt, nếu căn nhà phục vụ')
boards.append(B(i, [
    ph('g11_on_dinh', 'Nhà để ở thực', i, y=0.27),
    lst([['check', 'Có nơi sinh sống', S('Bạn có một nơi')], ['check', 'Không lo tăng tiền thuê', S('Không phải lo lắng')],
         ['check', 'Không chuyển nhà liên tục', S('Không phải chuyển nhà')], ['check', 'Cuộc sống ổn định hơn', S('Và có thể xây dựng')]],
        S('Bạn có một nơi'), y=0.62),
]))
i = S('Tuy nhiên, có một nguyên tắc')
boards.append(B(i, [
    box('NGUYÊN TẮC', i, y=0.12, c='yellow'),
    ic('gauge', S('Đừng để khoản trả nợ nhà'), y=0.27, c='red', size=190, label='Trả nợ / thu nhập'),
    tx('30–35%', S('Bạn có thể lấy mốc'), y=0.45, c='yellow', size=130),
    tx('THU NHẬP RÒNG (THAM KHẢO)', S('Bạn có thể lấy mốc'), y=0.52, c='white', size=40, dt=0.6),
    tx('DỰ PHÒNG 3–6 THÁNG', S('Đừng quên dự phòng'), y=0.63, c='lime', size=66),
    tx('TÍNH THEO LÃI CAO HƠN ƯU ĐÃI', S('Và quan trọng nhất'), y=0.73, c='red', size=50, maxw=0.85),
]))
i = S('Bạn mua nhà để có một cuộc sống')
boards.append(B(i, [
    ph('g16_tu_do', 'Cuộc sống tốt hơn', i, y=0.3),
    ph('g15_lo_lang', 'Lo tiền trả ngân hàng', S('Không phải để mỗi sáng'), y=0.64, capc='red'),
]))
# ---- PHẦN 6
boards.append(heading('6. Nếu chưa đủ tiền', 6, 'CHƯA ĐỦ TIỀN, CÓ NÊN MUA BẰNG MỌI GIÁ?'))
i = S('Đây là câu hỏi mà rất nhiều người trẻ')
boards.append(B(i, [
    ph('g13_so_lo', 'Nỗi sợ bỏ lỡ', i, y=0.26, capc='red'),
    ic('chart', S('Họ nhìn thấy giá nhà tăng'), x=0.27, y=0.5, c='red', size=170, label='Giá nhà tăng mỗi năm'),
    ic('clock', S('Họ sợ rằng nếu không mua'), x=0.73, y=0.5, c='yellow', size=170, label='Sợ không bao giờ mua được'),
    lst([['x', 'Vay quá khả năng', S('Họ vay nhiều hơn')], ['x', 'Dùng gần hết tiết kiệm', S('Họ sử dụng gần như')],
         ['x', 'Vay người thân đặt cọc', S('Họ thậm chí vay thêm')]], S('Họ vay nhiều hơn'), y=0.74),
]))
i = S('Nhưng hãy nhớ rằng')
boards.append(B(i, [
    tx('MUA ĐƯỢC ≠ ĐỦ KHẢ NĂNG SỞ HỮU', i, y=0.16, c='yellow', size=60, maxw=0.85),
    num(1, ' NGÀY KÝ', S('Bạn có thể hoàn thành'), x=0.5, y=0.33, c='lime', size=100),
    tx('HÀNG NGHÌN NGÀY TRẢ GIÁ', S('Nhưng bạn phải dành hàng nghìn'), y=0.43, c='red', size=60, maxw=0.85),
    ph('g12_thue_nha', 'Thuê nhà + tích lũy', S('Nếu hiện tại tài chính'), y=0.64),
    tx('THUÊ NHÀ ≠ THẤT BẠI', S('Đừng xem việc thuê nhà'), y=0.84, c='lime', size=62),
]))
i = S('Một người thuê nhà nhưng có')
boards.append(B(i, [
    ic('person', i, x=0.27, y=0.28, c='lime', label='Thuê nhà, có tiết kiệm, không nợ'),
    ic('person', i, x=0.73, y=0.28, c='red', label='Có nhà tỷ đồng, vật lộn trả nợ', dt=2.5),
    {'type': 'line', 'x1': 0.5, 'y1': 0.15, 'x2': 0.5, 'y2': 0.45, 'at': i},
    chip('ĐỪNG ĐỂ ÁP LỰC XÃ HỘI QUYẾT ĐỊNH', S('Đừng để áp lực xã hội'), y=0.58),
    ic('check', S('Hãy mua khi bạn thực sự'), y=0.72, c='lime', size=150, label='Mua khi thật sự sẵn sàng'),
]))
# ---- PHẦN 7
i = S('Lời kết')
if re.fullmatch(r'\d+', NS[i - 1]):
    i -= 1
boards.append(B(i, [
    chip('LỜI KẾT', i, y=0.14, c='yellow'),
    tx('ĐỪNG ĐỂ CĂN NHÀ THÀNH CHIẾC LỒNG TÀI CHÍNH', i, y=0.24, size=64, maxw=0.85, dt=0.3),
    ph('g14_long', 'Chiếc lồng tài chính', i, y=0.5, capc='yellow', dt=1.0),
], trans='through'))
i = S('Có một điều mà tôi muốn')
boards.append(B(i, [
    ic('house', i, y=0.18, c='lime', label='Mục tiêu đáng trân trọng'),
    tx('CÓ NHÀ ≠ GIÀU', S('Nhưng sở hữu một căn nhà không'), y=0.36, c='red', size=86),
    ic('person', S('Một người có thể sở hữu căn nhà 5 tỷ'), x=0.27, y=0.56, c='red', label='Nhà 5 tỷ, nợ 4 tỷ'),
    ic('person', S('Một người khác có thể chưa có nhà'), x=0.73, y=0.56, c='lime', label='2 tỷ tiết kiệm, không nợ'),
    chip('AI VỮNG HƠN?', S('Ai có nền tảng'), y=0.76),
]))
i = S('Câu trả lời không đơn giản')
boards.append(B(i, [
    lst([['dot', 'Tài sản ròng'], ['dot', 'Dòng tiền'], ['dot', 'Khả năng thanh toán'], ['dot', 'An toàn tài chính']],
        i, y=0.2, step=1.2, mc='cyan'),
    box('Những gì bạn CÓ', S('Đừng chỉ nhìn vào những gì'), x=0.28, y=0.44, c='lime', size=36, maxw=0.38),
    box('Những gì bạn NỢ', S('Hãy nhìn cả những gì'), x=0.72, y=0.44, c='red', size=36, maxw=0.38),
    box('Tăng giá bao nhiêu?', S('Đừng chỉ tính xem căn nhà'), x=0.28, y=0.56, c='gray', size=36, maxw=0.38),
    box('Phải trả bao nhiêu?', S('Hãy tính xem bạn phải trả'), x=0.72, y=0.56, c='red', size=36, maxw=0.38),
    box('Đủ tiền mua?', S('Và đừng chỉ hỏi mình'), x=0.28, y=0.68, c='gray', size=36, maxw=0.38),
    box('Sống tốt sau khi mua?', S('Hãy hỏi mình có đủ khả năng'), x=0.72, y=0.68, c='lime', size=36, maxw=0.38),
]))
i = S('Bởi vì mục đích cuối cùng')
boards.append(B(i, [
    ph('g16_tu_do', 'Cuộc sống tốt đẹp hơn', i, y=0.26),
    tx('20 NĂM CHỈ ĐỂ TRẢ NỢ', S('Chứ không phải để dành 20 năm'), y=0.47, c='red', size=60, strike_at=S('Hãy mua một căn nhà mà bạn')),
    tx('SỐNG THOẢI MÁI, KHÔNG LO LẮNG', S('Hãy mua một căn nhà mà bạn'), y=0.55, c='lime', size=54, maxw=0.85),
    tx('NHÀ TỐT = XÂY DỰNG CUỘC SỐNG', S('Một căn nhà tốt là nơi'), y=0.67, c='white', size=56, maxw=0.85),
    tx('QUYẾT ĐỊNH TỐT = GIỮ TỰ DO', S('Một quyết định tài chính tốt là'), y=0.76, c='yellow', size=60, maxw=0.85),
    tx('Nội dung chỉ nhằm chia sẻ góc nhìn, không phải khuyến nghị đầu tư. Số liệu là ví dụ minh hoạ, giả định.',
       S('Một quyết định tài chính tốt là'), y=0.88, c='gray', size=30, upper=False, maxw=0.85, w='SemiBold', dt=1.5, focus=False),
], trans='through'))

spec = dict(tts)
spec.update(boards=boards, music_db=-34, thumb={
    'lines': [{'t': 'NHÀ 5 TỶ', 'c': 'white', 'size': 96}, {'t': 'VAY 4 TỶ', 'c': 'red', 'size': 96},
              {'t': 'TỔNG TRẢ', 'c': 'white', 'size': 60}, {'t': 'HƠN 9 TỶ?', 'c': 'yellow', 'size': 104}],
    'img': IMG + 'g04_ganh_no.jpg', 'chip': 'đừng chỉ nhìn giá nhà'})
json.dump(spec, open('spec.json', 'w'), ensure_ascii=False)
print('boards', len(boards), 'cau', n, 'kb', len(json.dumps(spec, ensure_ascii=False)) // 1024)
