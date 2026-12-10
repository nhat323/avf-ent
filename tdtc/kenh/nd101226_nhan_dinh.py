"""Nhận định thị trường 10/12/2026. Dựng spec motion2 từ tts.json (W87) + bảng cảnh.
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


IMG = 'cp/nd101226/'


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




def sec(prefix, t, c='yellow'):
    i = S(prefix)
    return B(i, [chip(t, i, y=0.4, c=c), tx(prefix.split(':')[1].strip().upper() if ':' in prefix else '', i, y=0.5, size=70, maxw=0.85, dt=0.3)], trans='through', zoom=1.06)


boards = []
# MỞ ĐẦU – hook có hình từ khung 0
boards.append(B(None, [
    tx('FED TĂNG LÃI SUẤT', None, y=0.15, c='red', size=96, maxw=0.9),
    tx('VÀNG LẠI TĂNG', None, y=0.23, c='yellow', size=80, maxw=0.9),
    ic('bank', None, x=0.25, y=0.42, c='red', size=170, label='+0,25 điểm %', lmaxw=0.3),
    ic('gold', None, x=0.75, y=0.42, c='yellow', size=170, label='Vàng TG +2%', lmaxw=0.3),
    ic('chart', S('Cùng lúc đó, VN-Index'), x=0.25, y=0.66, c='lime', size=150, label='VN-Index +29 điểm', lmaxw=0.34),
    ic('lock', S('Còn vàng miếng trong nước'), x=0.75, y=0.66, c='gray', size=150, label='SJC đứng im', lmaxw=0.34),
    chip('ĐÂU LÀ TÍN HIỆU THẬT?', S('Ba thị trường, ba phản ứng'), y=0.82, c='red'),
    chip('GÓC NHÌN CÁ NHÂN', S('Hôm nay mình sẽ cùng bạn'), y=0.9, c='lime'),
]))
# FED
boards.append(sec('Fed: tăng lãi suất nhưng thị trường không hoảng', 'FED'))
i = S('Rạng sáng 10 tháng 12')
boards.append(B(i, [
    ph('g01_fed', 'Fed – họp 9/12 (giờ Mỹ)', i, y=0.22, capc='red'),
    tx('+0,25 ĐIỂM %', i, y=0.41, c='red', size=90, dt=0.8),
    tx('4% – 4,25%', S('Biên độ lãi suất mới'), y=0.5, c='white', size=100),
    {'type': 'bars', 'x': 0.5, 'y': 0.7, 'vals': [3.75, 3.75, 4.0, 4.5], 'labels': ['T9/2026: tăng', 'T10: giữ', 'T12: tăng', '2027: ≥2 lần?'],
     'tops': ['3,75–4%', '3,75–4%', '4–4,25%', '?'], 'cols': ['red', 'gray', 'red', 'yellow'], 'w': 0.86, 'h': 0.16,
     'at': S('Đây là lần tăng thứ hai'), 'ats': [S('Đây là lần tăng thứ hai'), S('Đây là lần tăng thứ hai'), S('Đây là lần tăng thứ hai'), S('Fed còn phát tín hiệu')]},
]))
i = S('Nghe thì rất cứng rắn')
boards.append(B(i, [
    tx('KHÔNG PHẢI QUYẾT ĐỊNH TĂNG', i, y=0.13, c='gray', size=56, maxw=0.9, strike_at=S('Mà nằm ở chỗ thị trường')),
    num(90, '% ĐÃ ĐẶT CƯỢC', S('Mà nằm ở chỗ thị trường'), pre='>', y=0.25, c='yellow', size=100),
    chip('ĐÃ VÀO GIÁ TỪ LÂU', S('Tức là cú tăng lãi suất'), y=0.35, c='yellow'),
    ic('person', S('Thứ khiến thị trường phản ứng'), y=0.49, c='cyan', size=150, label='Chủ tịch Fed: điều kiện tài chính đã chặt hơn', lmaxw=0.7),
    lst([['down', 'Lợi suất trái phiếu Mỹ giảm', S('Ngay sau đó, lợi suất')], ['down', 'Đô la thu hẹp đà tăng', S('Ngay sau đó, lợi suất')],
         ], S('Ngay sau đó, lợi suất'), y=0.7, mc='yellow'),
]))
i = S('Góc nhìn của mình là thế này')
boards.append(B(i, [
    box('GÓC NHÌN CỦA MÌNH', i, y=0.14, c='yellow'),
    ic('hourglass', S('Fed vẫn đang đi trên'), y=0.32, c='cyan', size=160, label='Vẫn thắt chặt – nhưng chậm lại', lmaxw=0.7),
    box('Lạm phát hạ → 2027 có thể bớt tăng', S('Nếu lạm phát Mỹ hạ nhiệt'), y=0.58, c='lime', size=40, maxw=0.86),
    box('Lạm phát nóng → áp lực tỷ giá VN', S('Còn nếu lạm phát nóng'), y=0.74, c='red', size=40, maxw=0.86),
]))
# LÃI SUẤT TRONG NƯỚC
boards.append(sec('Lãi suất trong nước: tiền gửi đang được trả giá cao', 'TỶ GIÁ · LÃI SUẤT'))
i = S('Sáng 10 tháng 12, tỷ giá')
boards.append(B(i, [
    ph('g02_ty_gia', 'Tỷ giá sáng 10/12', i, y=0.22, capc='yellow'),
    tx('TRUNG TÂM ~25.690', i, y=0.41, c='white', size=70, dt=0.6),
    tx('VCB BÁN ~26.140', i, y=0.49, c='yellow', size=70, dt=1.6),
    chip('CHƯA CÓ CÚ SỐC TỶ GIÁ', S('Tức là quyết định của Fed'), y=0.58, c='lime'),
    ic('up', S('Nhưng chi tiết đáng chú ý'), y=0.7, c='red', size=120, label='Lãi tiền gửi đang lên', lmaxw=0.6),
]))
i = S('Chỉ riêng tuần đầu tháng 12')
boards.append(B(i, [
    num(6, ' NGÂN HÀNG', i, y=0.13, c='yellow', size=100),
    tx('TĂNG LÃI HUY ĐỘNG TUẦN ĐẦU T12', i, y=0.2, c='white', size=40, maxw=0.88, dt=0.6),
    tx('12 THÁNG: 5,7% – 7%', S('Kỳ hạn 12 tháng phổ biến'), y=0.3, c='lime', size=70),
    chip('THANH KHOẢN HỆ THỐNG KHÁ CĂNG', S('Khi ngân hàng phải trả giá'), y=0.4, c='red'),
    ph('g03_gui_tiet_kiem', '1 tỷ × 7%/năm', S('Gửi 1 tỷ đồng với lãi suất'), y=0.62, capc='lime', w=0.56),
    tx('≈ 70 TR/NĂM · ~5,8 TR/THÁNG', S('Gửi 1 tỷ đồng với lãi suất'), y=0.85, c='yellow', size=54, maxw=0.92),
]))
i = S('Đây là mức lợi nhuận gần như')
boards.append(B(i, [
    ic('target', i, y=0.18, c='yellow', size=160, label='Mức sàn mọi kênh phải vượt', lmaxw=0.7),
    box('GÓC NHÌN CỦA MÌNH', S('Góc nhìn của mình: lãi suất cao'), y=0.38, c='yellow'),
    tx('LÃI SUẤT CAO = CÁI PHANH CỦA ĐÒN BẨY', S('Góc nhìn của mình: lãi suất cao'), y=0.48, c='red', size=54, maxw=0.9, dt=0.6),
    box('Fed còn tăng → lãi suất VN khó hạ nhanh', S('Nếu Fed còn tăng trong năm 2027'), y=0.66, c='red', size=40, maxw=0.88),
]))
# VÀNG
boards.append(sec('Vàng: thế giới tăng, trong nước đứng im', 'VÀNG'))
i = S('Ngay sau quyết định của Fed, giá vàng')
boards.append(B(i, [
    ph('g04_vang_the_gioi', 'Vàng thế giới 9–10/12', i, y=0.22, capc='yellow'),
    tx('< 3.720 $', i, y=0.41, c='red', size=80, dt=0.8),
    ic('right', S('Rồi đảo chiều tăng mạnh'), y=0.49, c='white', size=90),
    tx('~3.830 $/OUNCE', S('Rồi đảo chiều tăng mạnh'), y=0.57, c='lime', size=80, dt=0.4),
    tx('CAO NHẤT TỪ 18/11', S('Rồi đảo chiều tăng mạnh'), y=0.64, c='white', size=40, dt=1.0),
    chip('LỢI SUẤT MỸ GIẢM → GIỮ VÀNG RẺ HƠN', S('Rồi đảo chiều tăng mạnh'), y=0.76, c='yellow', dt=2.5),
]))
i = S('Thế nhưng sáng nay, vàng miếng')
boards.append(B(i, [
    ph('g05_tiem_vang', 'Vàng miếng SJC sáng 10/12', i, y=0.2, capc='yellow'),
    tx('MUA 132,5 · BÁN 136,5', i, y=0.38, c='yellow', size=70, dt=0.8),
    tx('KHÔNG PHẢI GIÁ ĐỨNG IM', S('Điều đáng chú ý không nằm ở chuyện giá'), y=0.46, c='gray', size=46, strike_at=S('Mà nằm ở khoảng cách')),
    tx('MÀ LÀ KHOẢNG CÁCH VỚI THẾ GIỚI', S('Mà nằm ở khoảng cách'), y=0.53, c='lime', size=52, maxw=0.9),
    tx('THẾ GIỚI QUY ĐỔI ~121 TR', S('Giá vàng thế giới quy đổi'), y=0.62, c='white', size=56),
    num(15.6, ' TR/LƯỢNG', S('Tức là vàng miếng trong nước'), pre='+', dec=1, y=0.72, c='red', size=100),
    chip('TẤM ĐỆM KHIẾN GIÁ ÍT NHÚC NHÍCH', S('Khoảng chênh này chính là'), y=0.83, c='yellow'),
]))
i = S('Phép tính quen thuộc')
boards.append(B(i, [
    tx('MUA 136,5 → BÁN 132,5 = −4 TR', i, y=0.22, c='red', size=56, maxw=0.92),
    num(3, '% ĐỂ HÒA VỐN', S('Giá cần tăng gần 3%'), pre='+', y=0.37, c='yellow', size=90),
    box('GÓC NHÌN CỦA MÌNH', S('Góc nhìn của mình: vàng vẫn'), y=0.49, c='yellow'),
    ic('shield', S('Góc nhìn của mình: vàng vẫn'), y=0.6, c='lime', size=120, label='Dài hạn: giữ giá trị', lmaxw=0.6, dt=0.8),
    lst([['x', 'Chênh >15 tr: thêm 1 lớp rủi ro', S('Nhưng với mức chênh hơn 15')], ['up', 'TG tăng → trong nước tăng chậm hơn', S('Nếu thế giới tiếp tục đi lên')],
         ['down', 'Cung nới → chênh co nhanh', S('Còn nếu nguồn cung vàng')]], S('Nhưng với mức chênh hơn 15'), y=0.82, mc='red'),
]))
# CHỨNG KHOÁN
boards.append(sec('Chứng khoán: phiên tăng đẹp nhưng cần soi kỹ', 'CHỨNG KHOÁN'))
i = S('Phiên 9 tháng 12, VN-Index')
boards.append(B(i, [
    ph('g06_san_chung_khoan', 'Phiên 9/12', i, y=0.2, capc='lime'),
    num(1671.98, '', i, y=0.39, c='white', dec=2, size=120, dt=0.5),
    tx('+29,02 ĐIỂM (+1,77%)', i, y=0.47, c='lime', size=60, dt=1.0),
    tx('ĐÁY TRONG PHIÊN 1.632', i, y=0.55, c='red', size=50, dt=2.5),
    num(400, ' TỶ MUA RÒNG', S('Khối ngoại quay lại mua ròng'), pre='>', y=0.65, c='lime', size=80),
    tx('PHIÊN TRƯỚC: BÁN RÒNG ~2.000 TỶ', S('Chỉ một phiên trước đó'), y=0.74, c='red', size=48, maxw=0.9),
]))
i = S('Điều đáng chú ý không nằm ở con số 29')
boards.append(B(i, [
    tx('KHÔNG PHẢI 29 ĐIỂM', i, y=0.12, c='gray', size=56, strike_at=S('Mà nằm ở cách đọc dòng tiền')),
    tx('MÀ LÀ CÁCH ĐỌC DÒNG TIỀN', S('Mà nằm ở cách đọc dòng tiền'), y=0.2, c='lime', size=60, maxw=0.9),
    box('~2.000 tỷ: phần lớn là 1 giao dịch thỏa thuận', S('Phiên bán ròng gần 2.000'), y=0.32, c='yellow', size=38, maxw=0.88),
    chip('SỐ LỚN ≠ RÚT VỐN', S('Tức là con số lớn'), y=0.42, c='yellow'),
    lst([['up', 'Nhóm Vingroup', S('Lực kéo chính của phiên')], ['up', 'Ngân hàng', S('Lực kéo chính của phiên')], ['up', 'Chứng khoán bứt phá cuối phiên', S('Lực kéo chính của phiên')]],
        S('Lực kéo chính của phiên'), y=0.56, mc='lime'),
    num(14370, ' TỶ', S('Thanh khoản trên HOSE'), y=0.72, c='yellow', size=90),
    tx('KHỚP LỆNH > TB 20 PHIÊN CHƯA TỚI 20%', S('Thanh khoản trên HOSE'), y=0.79, c='white', size=36, maxw=0.9, dt=0.8),
    chip('HỒI PHỤC – CHƯA BÙNG NỔ', S('Đây là phiên hồi phục'), y=0.87, c='lime'),
]))
i = S('Vùng kháng cự được nhắc')
boards.append(B(i, [
    tx('NHỊP HỒI KỸ THUẬT?', i, y=0.13, c='yellow', size=70),
    box('KHÁNG CỰ 1.680 – 1.700', i, y=0.24, c='red', dt=1.0),
    box('GÓC NHÌN CỦA MÌNH', S('Góc nhìn của mình là thế này'), y=0.36, c='yellow'),
    box('Vượt 1.700 + tiền lan rộng → xu hướng đổi', S('Nếu chỉ số vượt 1.700'), y=0.5, c='lime', size=38, maxw=0.88),
    box('Bị đẩy lùi → thử lại 1.630', S('Còn nếu chạm 1.700'), y=0.64, c='red', size=38, maxw=0.88),
    chip('ĐỪNG MUA ĐUỔI SAU PHIÊN TĂNG MẠNH', S('Với nhà đầu tư cá nhân, mua đuổi'), y=0.8, c='red'),
]))
# BĐS
boards.append(sec('Bất động sản: thanh khoản hồi, nhưng lãi vay là ẩn số', 'BẤT ĐỘNG SẢN'))
i = S('Hội Môi giới Bất động sản')
boards.append(B(i, [
    ph('g07_chung_cu', 'Thị trường nhà ở cuối 2026', i, y=0.2),
    num(25000, ' GIAO DỊCH', i, y=0.39, c='lime', size=90, dt=0.6),
    tx('QUÝ 4 DỰ BÁO · GẤP ĐÔI QUÝ 3', i, y=0.46, c='white', size=40, maxw=0.9, dt=1.2),
    tx('HN THỨ CẤP ~83 TR/M²', S('Ở Hà Nội, giá chào bán'), y=0.55, c='yellow', size=60),
    tx('−13% SO VỚI ĐỈNH', S('Ở Hà Nội, giá chào bán'), y=0.62, c='red', size=56, dt=1.5),
]))
i = S('Điều đáng chú ý không nằm ở chuyện giảm giá')
boards.append(B(i, [
    tx('KHÔNG PHẢI GIẢM GIÁ', i, y=0.12, c='gray', size=56, strike_at=S('Mà nằm ở chi phí vốn')),
    tx('MÀ LÀ CHI PHÍ VỐN', S('Mà nằm ở chi phí vốn'), y=0.2, c='lime', size=66),
    ic('percent', S('Khi lãi suất huy động đã'), y=0.33, c='red', size=130, label='Huy động 7% → vay thả nổi khó thấp', lmaxw=0.7),
    box('Vay mua nhà > 13–15% = áp lực lên giá', S('Giới phân tích thường coi'), y=0.5, c='red', size=38, maxw=0.88),
    box('GÓC NHÌN CỦA MÌNH', S('Góc nhìn của mình: giai đoạn này'), y=0.61, c='yellow'),
    box('Mua để ở, vay vừa sức: thuận lợi hơn', S('Góc nhìn của mình: giai đoạn này'), x=0.28, y=0.73, c='lime', size=32, maxw=0.42, dt=0.8),
    box('Đầu tư vốn vay lớn: áp lực trả nợ', S('Còn người mua đầu tư'), x=0.72, y=0.73, c='red', size=32, maxw=0.42),
    chip('TÍNH LÃI SAU ƯU ĐÃI', S('Hãy tính lãi vay ở mức sau'), y=0.87, c='yellow'),
]))
# KẾT
i = S('Vậy nhà đầu tư nhỏ nên nhìn')
boards.append(B(i, [
    chip('NHÀ ĐẦU TƯ NHỎ NÊN NHÌN THẾ NÀO?', i, y=0.12, c='yellow'),
    tx('1. FED TĂNG ≠ THỊ TRƯỜNG SẬP', S('Thứ nhất, Fed tăng lãi suất'), y=0.24, c='white', size=54, maxw=0.9),
    tx('XEM KỲ VỌNG ĐÃ VÀO GIÁ TỚI ĐÂU', S('Thứ nhất, Fed tăng lãi suất'), y=0.31, c='yellow', size=40, maxw=0.9, dt=1.5),
    tx('2. 7% TIẾT KIỆM LÀ THƯỚC ĐO', S('Thứ hai, lãi suất tiết kiệm'), y=0.41, c='white', size=54, maxw=0.9),
    ph('g08_so_tay_tinh_toan', 'Tính trước khi xuống tiền', S('Thứ hai, lãi suất tiết kiệm'), y=0.62, dt=1.5),
], trans='through'))
i = S('Thứ ba, hãy tính chi phí ẩn')
boards.append(B(i, [
    tx('3. TÍNH CHI PHÍ ẨN', i, y=0.14, c='white', size=60, maxw=0.88),
    lst([['x', 'Chênh mua – bán vàng'], ['x', 'Chênh với giá thế giới'], ['x', 'Lãi vay sau ưu đãi']], S('Chênh lệch mua bán của vàng'), y=0.32, step=1.3),
    tx('KHÔNG ĐỂ 1 QUYẾT ĐỊNH SAI LÀM MẤT QUÁ NHIỀU', S('Người đi đường dài'), y=0.52, c='yellow', size=50, maxw=0.9),
    chip('TIỀN GỬI · VÀNG · CỔ PHIẾU · BĐS?', S('Còn bạn, sau quyết định'), y=0.68),
    ic('question', S('Còn bạn, sau quyết định'), y=0.79, c='red', size=100, dt=1.0),
    tx('Nội dung chỉ nhằm chia sẻ góc nhìn, không phải khuyến nghị đầu tư. Số liệu tổng hợp từ báo chí ngày 8–10/12/2026.',
       S('Còn bạn, sau quyết định'), y=0.92, c='gray', size=28, upper=False, maxw=0.85, w='SemiBold', focus=False),
]))
spec = dict(tts)
spec.update(boards=boards, music_db=-34, thumb={
    'lines': [{'t': 'FED TĂNG LÃI SUẤT', 'c': 'white', 'size': 62}, {'t': 'VÀNG LẠI TĂNG', 'c': 'yellow', 'size': 84},
              {'t': 'NGHỊCH LÝ', 'c': 'white', 'size': 62}, {'t': 'VÌ SAO?', 'c': 'red', 'size': 100}],
    'img': IMG + 'g04_vang_the_gioi.jpg', 'chip': 'nhận định 10/12'})
json.dump(spec, open('spec.json', 'w'), ensure_ascii=False)
print('boards', len(boards), 'cau', n, 'kb', len(json.dumps(spec, ensure_ascii=False)) // 1024)
