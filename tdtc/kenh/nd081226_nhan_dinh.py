"""Nhận định thị trường 08/12/2026. Dựng spec motion2 từ tts.json (W87) + bảng cảnh.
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


IMG = 'cp/nd081226/'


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
# MỞ ĐẦU – hook có hình từ khung 0
boards.append(B(None, [
    tx('16 NGÀY', None, y=0.17, c='yellow', size=110),
    tx('QUYẾT ĐỊNH DÒNG TIỀN', None, y=0.24, size=64, maxw=0.85),
    ic('bank', S('Fed họp lãi suất'), x=0.2, y=0.42, c='red', size=170, label='Fed họp', lmaxw=0.26),
    ic('land', S('Thủ Thiêm đấu giá 5 lô'), x=0.5, y=0.42, c='yellow', size=170, label='Đấu giá Thủ Thiêm', lmaxw=0.26),
    ic('right', S('Và sân bay Long Thành'), x=0.8, y=0.42, c='cyan', size=170, label='Long Thành 24/12', lmaxw=0.26),
    ic('chart_down', S('Trong khi đó, chứng khoán'), x=0.3, y=0.66, c='red', size=150, label='Chứng khoán ảm đạm', lmaxw=0.3),
    ic('gold', S('Trong khi đó, chứng khoán'), x=0.7, y=0.66, c='yellow', size=150, label='Mua vàng vẫn lỗ', lmaxw=0.3, dt=1.2),
    chip('GÓC NHÌN CÁ NHÂN', S('Hôm nay mình sẽ cùng bạn'), y=0.84, c='lime'),
]))
# CHỨNG KHOÁN
def sec(prefix, t, c='yellow'):
    i = S(prefix)
    return B(i, [chip(t, i, y=0.4, c=c), tx(prefix.split(':')[1].strip().upper() if ':' in prefix else '', i, y=0.5, size=70, maxw=0.85, dt=0.3)], trans='through', zoom=1.06)
boards.append(sec('Chứng khoán: tiền đang đứng ngoài', 'CHỨNG KHOÁN'))
i = S('Phiên 7 tháng 12')
boards.append(B(i, [
    ph('g01_bang_dien', 'Phiên 7/12', i, y=0.22, capc='red'),
    num(1657.8, '', i, y=0.42, c='white', dec=1, size=130, dt=0.5),
    tx('−1,75 ĐIỂM', i, y=0.5, c='red', size=60, dt=1.0),
    num(-3.92, '% / 1 THÁNG', S('Nếu tính một tháng'), y=0.6, dec=2, size=80),
    box('VÙNG ĐÁY CŨ 1.650 – 1.680', S('Hiện chỉ số đang giằng co'), y=0.72, c='yellow'),
]))
i = S('Điều đáng chú ý không nằm')
boards.append(B(i, [
    tx('KHÔNG PHẢI ĐIỂM SỐ', i, y=0.14, c='gray', size=60, strike_at=S('Mà nằm ở dòng tiền')),
    tx('MÀ LÀ DÒNG TIỀN', S('Mà nằm ở dòng tiền'), y=0.22, c='lime', size=80),
    num(8000, ' TỶ', S('Thanh khoản khớp lệnh'), y=0.35, c='yellow', size=110),
    tx('KHỚP LỆNH HOSE · DƯỚI TB 20 PHIÊN', S('Thanh khoản khớp lệnh'), y=0.42, c='gray', size=34, dt=0.6),
    lst([['down', 'Người bán hết hoảng loạn', S('Khi giá giảm mà thanh khoản')], ['x', 'Người mua chưa dám xuống tiền', S('Nhưng người mua cũng chưa')]], S('Khi giá giảm mà thanh khoản'), y=0.56),
    chip('TRẠNG THÁI CHỜ', S('Thị trường đang ở trạng thái chờ'), y=0.7, c='yellow'),
    tx('TÂM LÝ CHÁN NẢN LÊN CAO', S('Theo kinh nghiệm của mình'), y=0.8, c='red', size=50),
]))
i = S('Một điểm sáng nhỏ là khối ngoại')
boards.append(B(i, [
    ic('people', i, y=0.16, c='lime', size=170, label='Khối ngoại'),
    num(97, ' TỶ', i, pre='+', y=0.3, c='lime', size=120, dt=0.8),
    tx('MUA RÒNG PHIÊN ĐẦU TUẦN', i, y=0.37, c='white', size=40, dt=1.2),
    box('GÓC NHÌN CỦA MÌNH', S('Góc nhìn của mình là thế này'), y=0.48, c='yellow'),
    ic('target', S('Vùng 1.650 điểm là phép thử'), y=0.6, c='yellow', size=150, label='1.650 điểm = phép thử'),
    box('Giữ được → tạo nền', S('Nếu vùng này giữ được'), x=0.28, y=0.76, c='lime', size=36, maxw=0.38),
    box('Thủng → kiểm định thấp hơn', S('Còn nếu thủng'), x=0.72, y=0.76, c='red', size=36, maxw=0.38),
    chip('GIỮ TIỀN MẶT, KHÔNG MARGIN BẮT ĐÁY', S('Với nhà đầu tư cá nhân'), y=0.88, c='red'),
]))
# VÀNG
boards.append(sec('Vàng: tăng giá nhưng người mua vẫn lỗ', 'VÀNG'))
i = S('Sáng 8 tháng 12, vàng miếng SJC')
boards.append(B(i, [
    ph('g03_vang_mieng', 'Vàng miếng SJC 8/12', i, y=0.22, capc='yellow'),
    tx('MUA 133 · BÁN 137', i, y=0.42, c='yellow', size=80, dt=0.8),
    tx('TRIỆU ĐỒNG/LƯỢNG', i, y=0.49, c='white', size=40, dt=1.0),
    chip('CHÊNH MUA–BÁN ~4 TRIỆU', S('Khoảng cách giữa giá mua'), y=0.58),
    tx('MUA 137 → BÁN 133 = −4 TR', S('Nếu bạn mua một lượng'), y=0.68, c='red', size=60, maxw=0.9),
    num(3, '% ĐỂ HÒA VỐN', S('Tức là giá phải tăng gần 3%'), pre='+', y=0.78, c='yellow', size=90),
]))
i = S('Vì vậy, dù giá đã nhích lên')
boards.append(B(i, [
    tx('MUA TUẦN TRƯỚC VẪN CHƯA LÃI', i, y=0.14, c='red', size=60, maxw=0.85),
    num(17.4, ' TR/LƯỢNG', S('Giá vàng trong nước vẫn cao hơn'), y=0.3, dec=1, c='yellow', size=110),
    tx('CAO HƠN GIÁ THẾ GIỚI QUY ĐỔI', S('Giá vàng trong nước vẫn cao hơn'), y=0.37, c='white', size=38, dt=0.6),
    ic('down', S('Khoảng chênh này đang thu hẹp'), y=0.48, c='red', size=130, label='Khoảng chênh co lại'),
    lst([['x', 'Rủi ro giá thế giới', S('Điều đó có nghĩa là người mua')], ['x', 'Rủi ro chênh lệch co lại', S('Mà còn chịu rủi ro')]], S('Điều đó có nghĩa là người mua'), y=0.64),
    box('Dài hạn: giữ giá trị', S('Góc nhìn của mình là: vàng'), x=0.28, y=0.8, c='lime', size=36, maxw=0.38),
    box('Lướt sóng: rất khó thắng', S('Nhưng mua vàng để lướt sóng'), x=0.72, y=0.8, c='red', size=36, maxw=0.38),
]))
# FED
boards.append(sec('Fed: biến số lớn nhất của tuần', 'FED'))
i = S('Fed họp vào ngày 8 và 9 tháng 12')
boards.append(B(i, [
    ph('g04_fed', 'Fed họp 8–9/12', i, y=0.22, capc='red'),
    tx('CÔNG BỐ RẠNG SÁNG 10/12 (GIỜ VN)', i, y=0.4, c='white', size=44, maxw=0.85, dt=1.0),
    {'type': 'bars', 'x': 0.5, 'y': 0.58, 'vals': [3.75, 3.75, 4.0], 'labels': ['Tháng 9: tăng', 'Tháng 10: giữ', 'Tháng 12: ?'],
     'tops': ['3,75–4%', '3,75–4%', '+0,25%?'], 'cols': ['red', 'gray', 'yellow'], 'w': 0.8, 'h': 0.16,
     'at': S('Trước đó, Fed đã tăng lãi suất'), 'ats': [S('Trước đó, Fed đã tăng lãi suất'), S('Trước đó, Fed đã tăng lãi suất'), S('Thị trường hiện đang đặt cược')]},
]))
i = S('Nếu Fed tăng lãi suất')
boards.append(B(i, [
    box('FED TĂNG LÃI SUẤT', i, y=0.12, c='red'),
    lst([['up', 'Đô la mạnh lên', i], ['up', 'Áp lực tỷ giá quay lại', S('Áp lực tỷ giá sẽ quay lại')],
         ['down', 'Vàng chịu sức ép', S('Vàng thế giới cũng thường')], ['down', 'Dư địa giữ lãi suất thấp hẹp lại', S('Với Việt Nam, khi đồng đô la')]], i, y=0.34, mc='red'),
    ic('chart', S('Và lãi suất trong nước lại tác động'), y=0.55, c='yellow', size=120, label='Tác động chứng khoán, BĐS', lmaxw=0.5),
    box('FED GIỮ NGUYÊN → THỞ PHÀO', S('Ngược lại, nếu Fed bất ngờ'), y=0.73, c='lime'),
    chip('ĐỪNG TẤT TAY · CHUẨN BỊ 2 KỊCH BẢN', S('Điều mình muốn nhấn mạnh'), y=0.85, c='yellow'),
]))
# BĐS
boards.append(sec('Bất động sản: phép thử ở Thủ Thiêm', 'BẤT ĐỘNG SẢN'))
i = S('Ngày 11 tháng 12, TP Hồ Chí Minh')
boards.append(B(i, [
    ph('g05_thu_thiem', 'Thủ Thiêm – đấu giá 11/12', i, y=0.22),
    tx('5 LÔ · 38,4 HA', S('Tổng diện tích khoảng 38,4'), y=0.41, c='white', size=70),
    num(3650, ' TỶ ĐẶT TRƯỚC', S('Tiền đặt trước hơn 3.650'), y=0.5, c='yellow', size=70),
    num(18200, ' TỶ', S('Tức là tổng giá khởi điểm'), y=0.6, c='red', size=110),
    tx('GIÁ KHỞI ĐIỂM', S('Tức là tổng giá khởi điểm'), y=0.67, c='white', size=40, dt=0.6),
    tx('≈ 47 TR/M² (BÌNH QUÂN)', S('Nếu chia bình quân'), y=0.76, c='yellow', size=60),
]))
i = S('Nhưng có một chi tiết rất đáng suy nghĩ')
boards.append(B(i, [
    tx('27/11', i, y=0.14, c='yellow', size=90),
    tx('3/4 LÔ KHÔNG AI THAM GIA', S('Ngày 27 tháng 11 vừa qua'), y=0.22, c='red', size=64, maxw=0.9, dt=1.5),
    box('2021: trả gấp nhiều lần', S('Năm 2021, đất Thủ Thiêm'), x=0.28, y=0.36, c='gray', size=36, maxw=0.38),
    box('Nay: cân nhắc rất kỹ', S('Còn bây giờ, doanh nghiệp'), x=0.72, y=0.36, c='yellow', size=36, maxw=0.38),
    tx('THỊ TRƯỜNG BỚT NÓNG, THỰC TẾ HƠN', S('Theo mình, đây là tín hiệu'), y=0.5, c='lime', size=52, maxw=0.88),
    ic('gauge', S('Phiên đấu giá ngày 11 tháng 12 sẽ'), y=0.63, c='yellow', size=140, label='Thước đo sức khoẻ tài chính'),
    box('Có cạnh tranh → niềm tin quay lại', S('Nếu có cạnh tranh'), y=0.78, c='lime'),
    box('Vắng người → dòng vốn còn thận trọng', S('Nếu lại vắng người'), y=0.87, c='red'),
]))
# LONG THÀNH
boards.append(sec('Long Thành: hạ tầng đi trước', 'HẠ TẦNG'))
i = S('Theo ACV, sân bay Long Thành')
boards.append(B(i, [
    ph('g06_san_bay', 'Long Thành – 0h 24/12', i, y=0.22),
    num(366, ' CHUYẾN/TUẦN', S('Giai đoạn đầu, sân bay'), y=0.42, c='cyan', size=100),
    ic('land', S('Mỗi khi một công trình hạ tầng'), y=0.56, c='yellow', size=140, label='Giá đất được kỳ vọng tăng'),
    chip('KỲ VỌNG ĐÃ VÀO GIÁ TỪ LÂU', S('Kỳ vọng thường đã được tính'), y=0.72),
]))
i = S('Người hưởng lợi nhiều nhất')
boards.append(B(i, [
    ic('person', i, x=0.27, y=0.18, c='lime', label='Mua sớm: lợi nhiều nhất', lmaxw=0.42),
    ic('person', S('Còn người mua vào lúc tin tức'), x=0.73, y=0.18, c='red', label='Mua lúc tin nóng: giá cao nhất', lmaxw=0.42),
    ph('g07_dat_ven', 'Chờ dân cư về', S('Không ít người mua đất'), y=0.5, capc='red'),
    lst([['dot', 'Giá đã tăng bao nhiêu?'], ['dot', 'Nhu cầu ở thực có theo kịp?'], ['dot', 'Cho thuê thực có theo kịp?']],
        S('Vì vậy, nếu bạn quan tâm'), y=0.78, step=1.5, mc='yellow'),
]))
# KẾT
i = S('Vậy nhà đầu tư nhỏ nên nhìn')
boards.append(B(i, [
    chip('NHÀ ĐẦU TƯ NHỎ NÊN NHÌN THẾ NÀO?', i, y=0.12, c='yellow'),
    tx('1. GIAI ĐOẠN CHỜ TÍN HIỆU', S('Thứ nhất, thị trường đang'), y=0.26, c='white', size=56, maxw=0.88),
    tx('FED · TỶ GIÁ · ĐẤU GIÁ', S('Chờ Fed, chờ tỷ giá'), y=0.33, c='yellow', size=46),
    ph('g08_tien_mat', 'Giữ tiền mặt, giữ bình tĩnh', S('Trong giai đoạn chờ'), y=0.56),
], trans='through'))
i = S('Thứ hai, đừng để tin tức nóng')
boards.append(B(i, [
    tx('2. ĐỪNG ĐỂ TIN NÓNG DẪN DẮT', i, y=0.14, c='white', size=56, maxw=0.88),
    tx('GIÁ BẠN MUA QUYẾT ĐỊNH LỜI LỖ', S('Sân bay mở cửa hay vàng'), y=0.23, c='lime', size=48, maxw=0.88),
    tx('3. TÍNH CHI PHÍ ẨN', S('Thứ ba, hãy luôn tính chi phí'), y=0.36, c='white', size=56, maxw=0.88),
    lst([['x', 'Chênh lệch mua bán vàng'], ['x', 'Lãi vay bất động sản'], ['x', 'Phí giao dịch chứng khoán']], S('Chênh lệch mua bán của vàng'), y=0.52, step=1.3),
    tx('HIỂU MÌNH ĐANG LÀM GÌ VÀ VÌ SAO', S('Mà là người hiểu rõ'), y=0.7, c='yellow', size=54, maxw=0.88),
    chip('TIỀN MẶT · VÀNG · CỔ PHIẾU · BĐS?', S('Bạn đang ưu tiên giữ'), y=0.8),
    tx('Nội dung chỉ nhằm chia sẻ góc nhìn, không phải khuyến nghị đầu tư. Số liệu tổng hợp từ báo chí ngày 7–8/12/2026.',
       S('Hãy để lại ý kiến'), y=0.9, c='gray', size=28, upper=False, maxw=0.85, w='SemiBold', focus=False),
]))
spec = dict(tts)
spec.update(boards=boards, music_db=-34, thumb={
    'lines': [{'t': 'FED · THỦ THIÊM', 'c': 'white', 'size': 62}, {'t': 'LONG THÀNH', 'c': 'yellow', 'size': 84},
              {'t': 'TIỀN SẼ CHẠY', 'c': 'white', 'size': 62}, {'t': 'VỀ ĐÂU?', 'c': 'red', 'size': 100}],
    'img': IMG + 'g05_thu_thiem.jpg', 'chip': 'nhận định 08/12'})
json.dump(spec, open('spec.json', 'w'), ensure_ascii=False)
print('boards', len(boards), 'cau', n, 'kb', len(json.dumps(spec, ensure_ascii=False)) // 1024)
