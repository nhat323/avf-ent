#!/usr/bin/env python3
"""CCK – "NHỮNG TIN NHẮN ĐỪNG TÌM" (vụ Hoàng Trọng Đông, TP.HCM → Bà Rịa–Vũng Tàu, 2015–2019). 3 phần.

NGUỒN (chỉ ở đây và dòng "Tư liệu" của caption – KHÔNG đọc trong video):
 [BA]  Bản án phúc thẩm 209/2019/HS-PT, TAND Cấp cao tại TP.HCM, 25/4/2019 (thuvienphapluat.vn)
 [VOV] vov.vn – "Kẻ giết người tình, chôn xác phi tang lĩnh án tử hình" (9/2018)
 [PLVN] baophapluat.vn – "Tuyên án tử hình kẻ phi tang xác người tình" (9/2018)
 [DT]  dantri.com.vn – truy tố 2/8/2018
 [NLĐ] Người Lao Động – truy tố 2/8/2018
 [VTC] vtcnews.vn – bắt giữ 5/2017
 [VNN] vietnamnet.vn – 21/5/2017
Chi tiết dùng:
 - Đầu tháng 4/2017 người chăn bò phát hiện bộ xương ở khu du lịch sinh thái bỏ hoang, xã Mỹ Xuân, huyện Tân Thành, BR-VT;
   bọc khăn + nhiều lớp nylon; gần đó quần đùi nam màu xám, nút áo màu tím [BA][NLĐ][DT][VNN]. (ngày 3/4 hay 4/4 khác nhau -> nói "đầu tháng 4")
 - Cơ quan điều tra ra thông báo truy tìm tung tích; người nhà một phụ nữ mất tích liên hệ [VTC][DT][NLĐ]; công an gửi ảnh nữ trang, nút áo cho gia đình nhận dạng [VTC]; giám định ADN xác định danh tính [VOV][BA].
 - Rà các mối quan hệ -> Hoàng Trọng Đông, sinh 1974, quê Vĩnh Phúc [VTC][NLĐ][BA]; lời báo chỗ cầm xe khiến Đông thành nghi can số 1 [PLVN].
 - 20/5/2017 Công an BR-VT phối hợp Công an Vĩnh Phúc bắt Đông, Đông khai nhận [BA][VTC][PLVN].
 - Lời khai: quan hệ tình cảm nhiều năm, ghen vì nghi chị qua lại với bạn học cũ; 30/6/2015 gọi chị tới phòng trọ mới thuê ở P.9 Tân Bình,
   cãi nhau rồi ra tay [BA][VOV][PLVN]; khai tưởng chị ngất, tìm cách cứu [VTC]; tại tòa khai không cố ý [PLVN].
 - Giữ thi thể trong phòng 2 ngày; lấy điện thoại, tiền lẻ (56.000đ), cầm xe tay ga (24 triệu) [BA] -> nói chung "mấy chục nghìn", "hơn hai chục triệu".
 - ~6 giờ sáng 2/7/2015 chở thi thể bằng xe máy tới khu du lịch bỏ hoang, bỏ xuống hố [BA].
 - Lắp sim mới vào điện thoại của chị, nhắn chồng và em gái rằng chị đi xuất khẩu lao động, đừng tìm [BA][DT][VTC].
 - ~1 tuần sau, ở Vũng Tàu, báo em gái chỗ cầm xe; rồi về Bình Xuyên, Vĩnh Phúc sống bình thường [BA][VTC].
 - Sơ thẩm 17/9/2018 TAND TP.HCM: tử hình (Giết người) + 4 năm (Cướp tài sản), tổng hợp tử hình; ghi nhận thành khẩn, bồi thường,
   gia đình bị hại xin giảm nhẹ, nhưng sau khi giết còn cướp tài sản, phi tang [VOV][PLVN][BA].
 - Phúc thẩm 25/4/2019 TAND Cấp cao tại TP.HCM bác kháng cáo, giữ nguyên án tử hình [BA].
Kiến thức chung (phòng phân tích): ADN trong xương/răng bền lâu, nhận dạng cần mẫu người thân cùng huyết thống; điện thoại có mã nhận dạng
 máy riêng (IMEI) khác số sim – KHÔNG nói điều tra viên đã dùng mã này.
ĐÃ BỎ (không kiểm chứng / các báo ghi khác): tên đầy đủ & tuổi nạn nhân; tên chồng, em gái; "đôi bông tai quà cưới" (chỉ Kenh14);
 "mẫu máu ở phòng trọ cũ" (chỉ Kenh14); áo len tím (chỉ VTC); đăng Facebook tìm người 1/2016 (chỉ VTC); pháp y "chết 2–3 năm" (chỉ VTC);
 ngày thông báo 5/4 (chỉ VTC); nghề nghiệp của Đông; năm quen nhau (2006/2007/2008); mọi chi tiết thân mật; tình trạng hài cốt.
Dùng: python3 cck/kb/tinnhan_v3.py <thư mục ra>  -> p1.json p2.json p3.json
"""
import json, os, re, sys

SERIES = 'Những tin nhắn đừng tìm'
VU = 'tinnhan'
KEYS = ['đừng tìm', 'xuất khẩu lao động', 'nylon', 'nút áo màu tím', 'ADN', 'sim mới', 'tiệm cầm đồ', 'Hoàng Trọng Đông',
        'Tân Bình', 'Mỹ Xuân', 'Vĩnh Phúc', 'tử hình', 'giả thuyết thứ nhất', 'giả thuyết thứ hai', 'ghi chú thứ nhất',
        'ghi chú thứ hai', 'ghi chú thứ ba', 'hai ngày']

# CAST – người thật chỉ: Đông (đã bị kết án). Nạn nhân KHÔNG vẽ. Người nhà chỉ là "em gái", không tên.
DT = dict(who='trinhsat', name='ĐIỀU TRA VIÊN')
CB = dict(who='canbo', name='TRINH SÁT')
GD = dict(who='giamdinh', name='GIÁM ĐỊNH')
DONG = dict(who='hungthu', name='HOÀNG TRỌNG ĐÔNG')
EM = dict(who='em_gai', name='NGƯỜI NHÀ')
CHANBO = dict(who='nguoi_chan_bo', name='NGƯỜI CHĂN BÒ')
TP = dict(who='thamphan', name='HỘI ĐỒNG XÉT XỬ')


def P(base, **kw):
    d = dict(base); d.update(kw); return d


SMS = {'head': 'TIN NHẮN', 'msgs': [{'t': 'Đi xuất khẩu lao động rồi'}, {'t': 'Đừng tìm'}], 'foot': 'minh họa nội dung'}
DAN = [dict(who='dan_ong', x=90, act='wait'), dict(who='phu_nu', x=990, act='phone_read', face=-1)]

# ---------------------------------------------------------------- PHẦN 1
P1 = [
    dict(type='insert', prop='dien_thoai', popts=dict(SMS, every=1.2), mood='cang',
         say='Một người phụ nữ nhắn về nhà rằng mình đi xuất khẩu lao động, đừng tìm. '
             'Nhưng lúc những tin nhắn ấy được gửi đi, chị đã không còn sống.'),
    dict(type='stage', bg='lang_tre_ngay', opts={'cows': True}, cam='wide', label='MỸ XUÂN • 4/2017', mood='dieu_tra',
         cast=[P(CHANBO, x=420, act='walk', **{'from': 150})],
         say='Đầu tháng 4 năm 2017, một người chăn bò đi ngang khu du lịch sinh thái bỏ hoang ở xã Mỹ Xuân, huyện Tân Thành, Bà Rịa – Vũng Tàu. '
             'Trên một bãi đất trống, ông thấy một cái bọc nylon nhiều lớp. '
             'Bên trong là một bộ hài cốt. '
             'Ông vội đi báo công an.'),
    dict(type='stage', bg='office', cam='two', label='HỒ SƠ SỐ 1', mood='dieu_tra',
         cast=[P(DT, x=380, act='read'), P(CB, x=760, act='write', face=-1)],
         say='Mở hồ sơ ra, mình làm thám tử với các bạn. '
             'Ghi chú thứ nhất: hài cốt được bọc bằng khăn và nhiều lớp nylon. '
             'Ghi chú thứ hai: gần đó có một chiếc quần đùi nam, và một chiếc nút áo màu tím. '
             'Với một bộ hài cốt không giấy tờ, quần áo và đồ vật đi kèm thường là manh mối đầu tiên để người nhà nhận ra. '
             'Nhưng ở đây, không có gì cho biết người này là ai.'),
    dict(type='board', mood='dieu_tra',
         say='Dừng lại ở cái bọc nylon một chút. '
             'Giả thuyết thứ nhất: một người đi lạc, chết tự nhiên ở bãi đất này. '
             'Cái bọc loại ngay giả thuyết ấy, vì không ai tự bọc mình trong nhiều lớp nylon. '
             'Giả thuyết thứ hai: có người đã đưa thi thể tới đây, bọc kín, rồi bỏ lại ở nơi vắng người.'),
    dict(type='stage', bg='lab', cam='mid:540', label='GIÁM ĐỊNH', mood='dieu_tra',
         cast=[P(GD, x=540, act='search')],
         say='Nhưng trước câu hỏi ai đã làm, điều tra viên phải trả lời câu hỏi: người này là ai. '
             'Khi chỉ còn lại xương và răng, cách chắc chắn nhất là giám định ADN, vì ADN trong xương và răng có thể còn giữ được rất lâu. '
             'Có điều, ADN chỉ có nghĩa khi có người thân cùng huyết thống để so sánh.'),
    dict(type='insert', prop='thong_bao', popts={'head': 'TRUY TÌM TUNG TÍCH', 'lines': ['Phát hiện hài cốt', 'Xã Mỹ Xuân, Tân Thành', 'Ai biết xin báo công an']},
         mood='dieu_tra',
         say='Ngay sau đó, cơ quan điều tra ra thông báo truy tìm tung tích.'),
    dict(type='stage', bg='phong_khach', cam='mid:560', label='NHÂN CHỨNG', mood='buon',
         cast=[P(EM, x=560, act='walk')],
         say='Người nhà của một phụ nữ mất tích tìm đến công an. '
             'Người phụ nữ ấy đã mất liên lạc với gia đình từ giữa năm 2015. '
             'Công an cho gia đình xem ảnh những món đồ tìm thấy, trong đó có chiếc nút áo màu tím. '
             'Nhưng đồ vật chỉ là gợi ý, muốn kết luận vẫn phải chờ ADN.'),
    dict(type='stage', bg='office', cam='mid:420', label='HỒ SƠ SỐ 1', mood='cang',
         cast=[P(DT, x=420, act='write'), P(CB, x=820, act='nod', face=-1)],
         say='Ghi chú thứ ba nằm trong lời kể của gia đình. '
             'Sau khi chị đi, họ từng nhận được tin nhắn: chị đã đi xuất khẩu lao động, đừng tìm. '
             'Thử đặt mình vào vị trí điều tra viên. '
             'Nếu bộ hài cốt ở khu đất hoang ấy đúng là chị, thì người nằm đó không thể nhắn tin. '
             '[nghỉ 0.6] Vậy ai đã cầm điện thoại của chị, và gõ những dòng chữ ấy?'),
]

BEATS = {}
BEATS[(1, 0)] = [
    {'ev': 'TIN NHẮN GỬI VỀ NHÀ'},
    {'cont': True, 'cards': [{'t': 'LÚC ẤY, CHỊ ĐÃ MẤT', 'style': 'red'}], 'stamp': 'NGƯỜI GỬI LÀ AI?', 'stamp_s': 1},
]
BEATS[(1, 1)] = [
    {'cards': ['KHU DU LỊCH BỎ HOANG']},
    {'cam': 'mid:420', 'cast': [P(CHANBO, x=420, act='walk>crouch', **{'from': 330})], 'cards': ['BỌC NYLON NHIỀU LỚP']},
    {'cam': 'close:420,800', 'cast': [P(CHANBO, x=420, act='turn>shock')], 'cards': [{'t': 'MỘT BỘ HÀI CỐT', 'style': 'red'}]},
    {'cam': 'wide', 'cast': [P(CHANBO, x=420, act='run', to_x=1250), ], 'opts': {'cows': True},
     'cast_note': 'chạy ra khỏi khung', 'label': 'MỸ XUÂN • 4/2017'},
]
# 'run' + to_x không có trong exit -> dùng exit để chạy ra
BEATS[(1, 1)][3]['cast'] = [P(CHANBO, x=420, act='exit', to_x=1300)]
BEATS[(1, 2)] = [
    {'cards': ['MỞ HỒ SƠ']},
    {'type': 'stage', 'bg': 'lang_tre_ngay', 'opts': {'tape': True, 'gate': False}, 'cam': 'two', 'label': 'HIỆN TRƯỜNG',
     'cast': [P(CB, x=330, act='search'), P(GD, x=740, act='write', face=-1)], 'cards': ['GHI CHÚ 1: KHĂN + NHIỀU LỚP NYLON']},
    {'type': 'insert', 'prop': 'nut_ao', 'popts': {'head': 'VẬT CHỨNG'}, 'ev': 'NÚT ÁO MÀU TÍM', 'tag1': 'GẦN ĐÓ:|QUẦN ĐÙI NAM',
     'cards': ['GHI CHÚ 2']},
    {'cont': True, 'cards': ['GIẢI MÃ VẬT CHỨNG'], 'tag2': 'ĐỒ VẬT ĐI KÈM|GIÚP NGƯỜI NHÀ NHẬN RA'},
    {'cam': 'close:380,800', 'cast': [P(DT, x=380, act='shake_head'), P(CB, x=760, act='wait', face=-1)],
     'cards': [{'t': 'CHƯA RÕ DANH TÍNH', 'style': 'red'}]},
]
BEATS[(1, 3)] = [
    {'cards': ['PHÂN TÍCH VẬT CHỨNG'], 'board_add': [{'t': 'BỌC NYLON NHIỀU LỚP', 'x': 540, 'y': 600, 'style': 'red'}]},
    {'cont': True, 'cards': ['GIẢ THUYẾT 1'], 'board_add': [{'t': 'CHẾT TỰ NHIÊN?', 'x': 320, 'y': 830}],
     'board_link': [{'a': 'BỌC NYLON NHIỀU LỚP', 'b': 'CHẾT TỰ NHIÊN?'}]},
    {'cont': True, 'cards': [{'t': 'GIẢ THUYẾT 1', 'strike': True, 'strike_at': 0.5}], 'board_strike': ['CHẾT TỰ NHIÊN?']},
    {'cont': True, 'cards': [{'t': 'GIẢ THUYẾT 2', 'style': 'gold'}], 'board_add': [{'t': 'CÓ NGƯỜI MANG TỚI, GIẤU ĐI', 'x': 640, 'y': 1000}],
     'board_link': [{'a': 'BỌC NYLON NHIỀU LỚP', 'b': 'CÓ NGƯỜI MANG TỚI, GIẤU ĐI'}]},
]
BEATS[(1, 4)] = [
    {'type': 'stage', 'bg': 'office', 'cam': 'close:420,800', 'label': 'HỒ SƠ SỐ 1', 'cast': [P(DT, x=420, act='point'), P(CB, x=780, act='nod', face=-1)],
     'cards': [{'t': 'NGƯỜI NÀY LÀ AI?', 'style': 'red'}]},
    {'type': 'insert', 'prop': 'adn', 'ev': 'ADN TRONG XƯƠNG, RĂNG', 'tag1': 'BỀN LÂU HƠN MÔ MỀM', 'cards': ['GIẢI MÃ VẬT CHỨNG']},
    {'cont': True, 'tag2': 'CẦN MẪU NGƯỜI THÂN|CÙNG HUYẾT THỐNG', 'ev': 'SO SÁNH VỚI NGƯỜI THÂN'},
]
BEATS[(1, 5)] = [
    {'ev': 'THÔNG BÁO', 'cards': ['TRUY TÌM TUNG TÍCH']},
]
BEATS[(1, 6)] = [
    {'cards': ['NGƯỜI NHÀ TÌM ĐẾN'], 'cast': [P(EM, x=560, act='walk', **{'from': 240})]},
    {'cast': [P(EM, x=560, act='sad')], 'cards': [{'t': 'MẤT LIÊN LẠC TỪ GIỮA 2015', 'style': 'red'}]},
    {'type': 'insert', 'prop': 'nut_ao', 'popts': {'head': 'ẢNH VẬT CHỨNG'}, 'ev': 'CHO NGƯỜI NHÀ XEM', 'cards': ['NHẬN DẠNG']},
    {'type': 'insert', 'prop': 'adn', 'ev': 'CHỜ KẾT QUẢ ADN', 'cards': ['GỢI Ý ≠ KẾT LUẬN']},
]
BEATS[(1, 7)] = [
    {'cards': ['GHI CHÚ 3']},
    {'type': 'insert', 'prop': 'dien_thoai', 'popts': SMS, 'ev': 'TIN NHẮN GIA ĐÌNH NHẬN', 'cards': ['ĐỪNG TÌM']},
    {'cam': 'close:420,800', 'cast': [P(DT, x=420, act='look'), P(CB, x=820, act='wait', face=-1)], 'cards': ['NẾU LÀ MÌNH…']},
    {'type': 'board', 'board_cards': [{'t': 'HÀI CỐT = CHỊ?', 'x': 320, 'y': 640, 'style': 'red'}, {'t': 'TIN NHẮN SAU KHI MẤT TÍCH', 'x': 600, 'y': 900}],
     'board_links': [{'a': 'HÀI CỐT = CHỊ?', 'b': 'TIN NHẮN SAU KHI MẤT TÍCH'}]},
    {'type': 'insert', 'prop': 'dien_thoai', 'popts': SMS, 'cards': [{'t': 'AI ĐÃ NHẮN?', 'style': 'red'}], 'shake': 1},
]

# ---------------------------------------------------------------- PHẦN 2
P2 = [
    dict(type='insert', prop='dien_thoai', popts=SMS, mood='cang',
         say='Không phải chị. '
             'Kết quả giám định ADN xác nhận: bộ hài cốt ở khu du lịch bỏ hoang chính là người phụ nữ mất liên lạc từ giữa năm 2015. '
             'Phần trước, mình dừng lại ở câu hỏi: ai đã nhắn tin thay chị?'),
    dict(type='stage', bg='office', cam='two', label='HỒ SƠ SỐ 2', mood='dieu_tra',
         cast=[P(DT, x=380, act='read'), P(CB, x=760, act='write', face=-1)],
         say='Điều tra viên rà lại toàn bộ các mối quan hệ của chị. '
             'Có một cái tên: Hoàng Trọng Đông, sinh năm 1974, quê Vĩnh Phúc. '
             'Hai người có quan hệ tình cảm từ nhiều năm trước. '
             'Và từ giữa năm 2015, Đông cũng rời khỏi Thành phố Hồ Chí Minh, về quê.'),
    dict(type='insert', prop='sim', mood='dieu_tra',
         say='Giờ mình soi kỹ những tin nhắn. '
             'Theo hồ sơ vụ án, chúng được gửi từ một sim mới, lắp vào chính chiếc điện thoại của chị. '
             'Đổi sim thì đổi số, nhưng chiếc máy vẫn là chiếc máy cũ. '
             'Mỗi chiếc điện thoại di động có một mã nhận dạng riêng của máy, khác với số sim. '
             'Hồ sơ không nói điều tra viên có lần theo mã này hay không, nhưng câu hỏi đặt ra là: ai đang giữ chiếc máy của chị?'),
    dict(type='board', mood='dieu_tra',
         say='Giả thuyết thứ nhất: chị gặp chuyện trên đường đi xuất khẩu lao động. '
             'Không khớp, vì người được nói là đã đi nước ngoài lại nằm ở một khu đất hoang cách Thành phố Hồ Chí Minh chưa tới trăm cây số. '
             'Giả thuyết thứ hai: người nhắn tin biết chị đã chết, và muốn gia đình đừng đi tìm. '
             'Người ấy phải giữ điện thoại của chị, và biết số của người nhà chị.'),
    dict(type='insert', prop='giay_cam_do', popts={'head': 'GIẤY CẦM ĐỒ'}, mood='cang',
         say='Rồi một chi tiết khác lộ ra: chiếc xe tay ga của chị. '
             'Khoảng một tuần sau khi chị mất tích, có người báo cho em gái chị rằng chiếc xe đang nằm ở một tiệm cầm đồ, để gia đình đi chuộc. '
             'Thử nghĩ xem: ai biết chiếc xe nằm ở tiệm nào, nếu không phải người đã mang nó đi cầm? '
             'Chính lời báo về chiếc xe ấy đã đưa Đông thành nghi can số một.'),
    dict(type='stage', bg='nha_que', opts={'tod': 'sang'}, cam='wide', label='VĨNH PHÚC • 20/5/2017', mood='cang',
         cast=[P(CB, x=300, act='walk>knock', **{'from': 60}), dict(who='canbo', x=170, act='walk', **{'from': -60}), P(DONG, x=760, act='turn', face=-1)],
         say='Ngày 20 tháng 5 năm 2017, công an Bà Rịa – Vũng Tàu phối hợp công an Vĩnh Phúc bắt giữ Đông. '
             'Gần hai năm sau ngày chị được nói là đã đi xuất khẩu lao động, hắn vẫn sống ở quê như bình thường. '
             'Đông khai nhận hành vi. '
             'Nhưng hắn khai rằng hắn không cố ý giết chị. '
             '[nghỉ 0.6] Nếu không cố ý, thì chiếc sim mới, và những dòng chữ đừng tìm kia, để làm gì?'),
]
BEATS[(2, 0)] = [
    {'cards': [{'t': 'KHÔNG PHẢI CHỊ', 'style': 'red'}], 'ev': 'NGƯỜI GỬI KHÔNG PHẢI CHỊ'},
    {'type': 'stage', 'bg': 'lab', 'cam': 'mid:540', 'label': 'GIÁM ĐỊNH', 'cast': [P(GD, x=540, act='read')],
     'cards': [{'t': 'ADN: ĐÚNG LÀ CHỊ', 'style': 'gold'}]},
    {'type': 'board', 'board_cards': [{'t': 'AI NHẮN TIN THAY CHỊ?', 'x': 540, 'y': 700, 'style': 'red'}], 'cards': ['PHẦN TRƯỚC']},
]
BEATS[(2, 1)] = [
    {'cards': ['RÀ CÁC MỐI QUAN HỆ']},
    {'type': 'stage', 'bg': 'pho_chieu', 'cam': 'mid:560', 'label': 'NGHI VẤN', 'cast': [P(DONG, x=560, act='walk', **{'from': 200})],
     'cards': ['HOÀNG TRỌNG ĐÔNG • SINH 1974']},
    {'cam': 'close:380,800', 'cast': [P(DT, x=380, act='write'), P(CB, x=760, act='wait', face=-1)], 'cards': ['QUAN HỆ TÌNH CẢM NHIỀU NĂM']},
    {'type': 'insert', 'prop': 'ban_do', 'popts': {'pins': [(320, 560, 'TP.HCM'), (740, 940, 'VĨNH PHÚC')], 'draw': 2.0},
     'ev': 'GIỮA 2015: RỜI TP.HCM'},
]
BEATS[(2, 1)][3]['popts'] = {'pins': [(360, 450, 'VĨNH PHÚC'), (720, 960, 'TP.HCM')], 'draw': 2.0}
BEATS[(2, 2)] = [
    {'type': 'insert', 'prop': 'dien_thoai', 'popts': SMS, 'cards': ['GIẢI MÃ VẬT CHỨNG']},
    {'ev': 'SIM MỚI', 'tag1': 'LẮP VÀO MÁY CỦA CHỊ'},
    {'cont': True, 'tag2': 'ĐỔI SỐ|KHÔNG ĐỔI MÁY'},
    {'type': 'insert', 'prop': 'dien_thoai', 'popts': {'head': 'THÔNG TIN MÁY', 'msgs': [{'t': 'Mã máy: 35 •• •• ••'}, {'t': 'Số sim: thay đổi được'}]},
     'ev': 'MÃ MÁY ≠ SỐ SIM', 'cards': ['KIẾN THỨC CHUNG']},
    {'type': 'stage', 'bg': 'office', 'cam': 'close:420,800', 'label': 'HỒ SƠ SỐ 2', 'cast': [P(DT, x=420, act='point'), P(CB, x=800, act='nod', face=-1)],
     'cards': [{'t': 'AI GIỮ MÁY CỦA CHỊ?', 'style': 'red'}]},
]
BEATS[(2, 3)] = [
    {'cards': ['GIẢ THUYẾT 1'], 'board_add': [{'t': 'GẶP CHUYỆN KHI ĐI NƯỚC NGOÀI?', 'x': 540, 'y': 620}]},
    {'cont': True, 'cards': [{'t': 'GIẢ THUYẾT 1', 'strike': True, 'strike_at': 1.2}], 'board_strike': ['GẶP CHUYỆN KHI ĐI NƯỚC NGOÀI?'],
     'board_add': [{'t': 'HÀI CỐT: CÁCH TP.HCM < 100 KM', 'x': 540, 'y': 760, 'style': 'red'}]},
    {'cont': True, 'cards': [{'t': 'GIẢ THUYẾT 2', 'style': 'gold'}], 'board_add': [{'t': 'BIẾT CHỊ ĐÃ CHẾT', 'x': 330, 'y': 930}]},
    {'cont': True, 'board_add': [{'t': 'GIỮ MÁY + BIẾT SỐ NGƯỜI NHÀ', 'x': 600, 'y': 1040}],
     'board_link': [{'a': 'BIẾT CHỊ ĐÃ CHẾT', 'b': 'GIỮ MÁY + BIẾT SỐ NGƯỜI NHÀ'}]},
]
BEATS[(2, 4)] = [
    {'type': 'insert', 'prop': 'xe_may', 'ev': 'CHIẾC XE TAY GA CỦA CHỊ', 'cards': ['CHỨNG CỨ']},
    {'type': 'stage', 'bg': 'phong_khach', 'cam': 'mid:560', 'label': 'MỘT TUẦN SAU', 'cast': [P(EM, x=560, act='phone')],
     'cards': ['"XE Ở TIỆM CẦM ĐỒ"']},
    {'type': 'stage', 'bg': 'tiem_cam_do', 'opts': {'bike': True}, 'cam': 'two', 'label': 'TIỆM CẦM ĐỒ',
     'cast': [dict(who='chu_tiem', x=420, act='read', name='CHỦ TIỆM')], 'cards': [{'t': 'AI MANG XE ĐI CẦM?', 'style': 'red'}]},
    {'ev': 'NGHI CAN SỐ 1', 'stamp': 'NGHI CAN SỐ 1', 'stamp_s': 3},
]
BEATS[(2, 5)] = [
    {'cards': ['BẮT GIỮ']},
    {'cam': 'mid:760', 'cast': [P(DONG, x=760, act='wait', face=-1), P(CB, x=420, act='point')], 'cards': ['GẦN HAI NĂM SAU']},
    {'type': 'stage', 'bg': 'hoi_cung', 'cam': 'two', 'label': 'PHÒNG HỎI CUNG', 'cast': [P(DT, x=330, act='write'), P(DONG, x=760, act='talk', face=-1)],
     'cards': ['KHAI NHẬN']},
    {'cont': True, 'cam': 'close:760,800', 'cast': [P(DONG, x=760, act='shake_head', face=-1)], 'cards': [{'t': '"KHÔNG CỐ Ý"', 'style': 'gold'}]},
    {'type': 'insert', 'prop': 'dien_thoai', 'popts': SMS, 'cards': [{'t': 'VẬY SIM MỚI ĐỂ LÀM GÌ?', 'style': 'red'}], 'shake': 1},
]

# ---------------------------------------------------------------- PHẦN 3
P3 = [
    dict(type='stage', bg='court', cam='two', label='TUYÊN ÁN', mood='cang',
         cast=[P(TP, x=540, y=990, act='read', s=0.85), P(DONG, x=820, act='sad', face=-1)],
         say='Tòa kết tội Đông giết người, và tại phiên phúc thẩm, chính hắn thừa nhận đã giết chị. '
             'Phần trước, mình dừng lại ở việc hắn bị bắt ở Vĩnh Phúc, và khai rằng mình không cố ý. '
             'Giờ dựng lại những ngày đầu tháng 7 năm 2015, theo lời khai của chính hắn và bản án.'),
    dict(type='stage', bg='hem_dem', cam='wide', label='TÂN BÌNH • 30/6/2015', mood='cang',
         cast=[P(DONG, x=560, act='phone', **{'from': 300})],
         say='Ngày 30 tháng 6 năm 2015, Đông gọi chị tới căn phòng trọ hắn mới thuê ở quận Tân Bình. '
             'Hai người cãi nhau, vì Đông ghen, nghi chị qua lại với một người bạn học cũ. '
             'Rồi hắn ra tay. '
             'Tại tòa, Đông khai hắn không cố ý giết, chỉ định dọa, rồi hoảng loạn.'),
    dict(type='stage', bg='phong_tro_dem', opts={'empty': True}, cam='wide', label='PHÒNG TRỌ • 1/7/2015', mood='cang',
         say='Bước tiếp theo: hắn làm gì sau đó? '
             'Thi thể bị giữ trong phòng trọ suốt hai ngày. '
             'Hắn lấy chiếc điện thoại, mấy chục nghìn đồng trong túi chị, và đem chiếc xe tay ga đi cầm được hơn hai chục triệu. '
             'Khoảng sáu giờ sáng ngày 2 tháng 7, hắn chở thi thể bằng xe máy tới khu du lịch bỏ hoang ở Tân Thành, bỏ xuống một hố trên bãi đất trống. '
             'Hắn còn lắp sim mới vào điện thoại của chị, nhắn cho chồng và em gái chị: chị đã đi xuất khẩu lao động, đừng tìm. '
             'Khoảng một tuần sau, từ Vũng Tàu, hắn báo cho em gái chị chỗ cầm xe, rồi về quê ở Vĩnh Phúc.'),
    dict(type='board', mood='dieu_tra',
         say='Lật sang trang phân tích hành vi. '
             'Bỏ thi thể ở một nơi hoang vắng, giữ điện thoại của chị, nhắn rằng chị đi xuất khẩu lao động, rồi rời khỏi thành phố. '
             'Đặt cạnh nhau, các bước ấy cùng dẫn tới một kết quả: gia đình không đi tìm chị ở gần. '
             'Còn chiếc xe đem đi cầm, tòa xác định là cướp tài sản. '
             'Vậy vì sao hắn tự báo cho gia đình chỗ cầm xe? '
             'Hồ sơ không nói vì sao hắn làm vậy. '
             'Nhưng đó lại là sợi dây nối thẳng chiếc xe của chị với hắn.'),
    dict(type='insert', prop='lich', popts={'head': '2/7/2015 → 4/2017'}, mood='dieu_tra',
         say='Ghi chú cuối, đặt hai mốc thời gian cạnh nhau: sáng ngày 2 tháng 7 năm 2015, và đầu tháng 4 năm 2017. '
             'Khoảng hai mươi mốt tháng. '
             'Vì thế khi được tìm thấy, phải nhờ giám định ADN mới xác nhận được chị là ai.'),
    dict(type='stage', bg='court', cam='wide', label='17/9/2018', mood='buon',
         cast=[P(TP, x=540, y=990, act='read', s=0.85), P(DONG, x=820, act='wait', face=-1), dict(who='luatsu', x=230, act='talk', name='LUẬT SƯ')],
         extras=[dict(who='dan_ong', x=900, act='wait', face=-1)],
         say='Ngày 17 tháng 9 năm 2018, Tòa án nhân dân Thành phố Hồ Chí Minh xét xử sơ thẩm. '
             'Tòa ghi nhận Đông thành khẩn, đã bồi thường, và gia đình bị hại xin giảm nhẹ cho hắn. '
             'Nhưng tòa nhận định: sau khi giết người, bị cáo còn chiếm đoạt tài sản và phi tang thi thể. '
             'Đông bị tuyên tử hình về tội giết người, và bốn năm tù về tội cướp tài sản. '
             'Ngày 25 tháng 4 năm 2019, Tòa án nhân dân cấp cao tại Thành phố Hồ Chí Minh bác kháng cáo, giữ nguyên án tử hình.'),
    dict(type='insert', prop='dien_thoai', popts=SMS, mood='ket',
         say='Những dòng tin nhắn đừng tìm được gửi đi để không ai đi tìm chị. '
             '[nghỉ 0.6] Nhưng cuối cùng, một mẫu ADN, và lời báo về chiếc xe đem cầm, đã đưa người ta tìm tới hắn.'),
]
BEATS[(3, 0)] = [
    {'cards': [{'t': 'TỘI GIẾT NGƯỜI', 'style': 'red'}]},
    {'type': 'stage', 'bg': 'hoi_cung', 'cam': 'two', 'label': 'PHẦN TRƯỚC', 'cast': [P(DT, x=330, act='write'), P(DONG, x=760, act='shake_head', face=-1)],
     'cards': ['"KHÔNG CỐ Ý"']},
    {'type': 'insert', 'prop': 'lich', 'popts': {'head': 'THÁNG 7 • 2015'}, 'ev': 'THEO LỜI KHAI VÀ BẢN ÁN'},
]
BEATS[(3, 1)] = [
    {'cards': ['TÂN BÌNH • 30/6/2015']},
    {'type': 'stage', 'bg': 'phong_tro_dem', 'opts': {'empty': True}, 'cam': 'mid:540', 'label': 'THEO LỜI KHAI',
     'cast': [P(DONG, x=540, act='argue')], 'cards': ['GHEN']},
    {'type': 'stage', 'bg': 'phong_trong', 'cam': 'wide', 'label': '30/6/2015', 'shake': 2, 'cards': [], 'cast': []},
    {'type': 'stage', 'bg': 'phong_trong', 'cam': 'mid:540', 'cast': [P(DONG, x=420, act='tremble')], 'label': 'THEO LỜI KHAI',
     'cards': [{'t': 'LỜI KHAI: "CHỈ ĐỊNH DỌA"', 'style': 'gold'}]},
]
BEATS[(3, 2)] = [
    {'cast': [P(DONG, x=540, act='look')], 'cards': ['SAU ĐÓ']},
    {'type': 'insert', 'prop': 'lich', 'popts': {'head': 'THÁNG 7 • 2015', 'cross': 0, 'cross_rate': 0.8}, 'ev': 'HAI NGÀY',
     'tag1': 'GIỮ TRONG PHÒNG TRỌ'},
    {'type': 'stage', 'bg': 'tiem_cam_do', 'opts': {'bike': True}, 'cam': 'two', 'label': 'TIỆM CẦM ĐỒ',
     'cast': [P(DONG, x=360, act='give'), dict(who='chu_tiem', x=760, act='read', face=-1, name='CHỦ TIỆM')], 'cards': ['CẦM XE: HƠN 20 TRIỆU']},
    {'type': 'stage', 'bg': 'duong_sang', 'cam': 'wide', 'label': '6 GIỜ SÁNG 2/7/2015',
     'cast': [P(DONG, x=640, act='ride', ride=True, y=1150, **{'from': 260})], 'cards': ['ĐƯỜNG RA TÂN THÀNH']},
    {'type': 'insert', 'prop': 'dien_thoai', 'popts': SMS, 'ev': 'SIM MỚI', 'tag1': 'GỬI CHỒNG VÀ EM GÁI CHỊ',
     'cards': [{'t': 'NHẮN TIN GIẢ', 'style': 'red'}]},
    {'type': 'insert', 'prop': 'ban_do', 'popts': {'pins': [(320, 990, 'VŨNG TÀU'), (700, 420, 'VĨNH PHÚC')], 'draw': 2.5},
     'ev': 'BÁO CHỖ CẦM XE, RỒI VỀ QUÊ'},
]
BEATS[(3, 3)] = [
    {'cards': ['ĐỌC HÀNH VI']},
    {'cont': True, 'board_add': [{'t': 'NƠI HOANG VẮNG', 'x': 300, 'y': 600}, {'t': 'GIỮ ĐIỆN THOẠI', 'x': 760, 'y': 600},
                                  {'t': 'TIN NHẮN "ĐI XKLĐ"', 'x': 300, 'y': 780}, {'t': 'RỜI THÀNH PHỐ', 'x': 760, 'y': 780}]},
    {'cont': True, 'board_add': [{'t': 'KHÔNG AI TÌM Ở GẦN', 'x': 540, 'y': 960, 'style': 'red'}],
     'board_link': [{'a': 'TIN NHẮN "ĐI XKLĐ"', 'b': 'KHÔNG AI TÌM Ở GẦN'}, {'a': 'RỜI THÀNH PHỐ', 'b': 'KHÔNG AI TÌM Ở GẦN'},
                    {'a': 'NƠI HOANG VẮNG', 'b': 'KHÔNG AI TÌM Ở GẦN'}]},
    {'type': 'insert', 'prop': 'giay_cam_do', 'popts': {'head': 'GIẤY CẦM ĐỒ'}, 'ev': 'TÒA: CƯỚP TÀI SẢN'},
    {'type': 'stage', 'bg': 'office', 'cam': 'close:420,800', 'label': 'CÂU HỎI', 'cast': [P(DT, x=420, act='look'), P(CB, x=800, act='wait', face=-1)],
     'cards': [{'t': 'VÌ SAO TỰ BÁO CHỖ CẦM XE?', 'style': 'red'}]},
    {'cont': True, 'cast': [P(DT, x=420, act='shake_head'), P(CB, x=800, act='wait', face=-1)], 'cards': ['HỒ SƠ KHÔNG NÓI']},
    {'type': 'insert', 'prop': 'xe_may', 'ev': 'SỢI DÂY: CHIẾC XE → HẮN'},
]
BEATS[(3, 4)] = [
    {'ev': 'HAI MỐC THỜI GIAN', 'cards': ['GIẢI MÃ VẬT CHỨNG']},
    {'cont': True, 'popts': {'head': '2/7/2015 → 4/2017', 'cross': 0, 'cross_rate': 12}, 'ev': 'KHOẢNG 21 THÁNG'},
    {'type': 'insert', 'prop': 'adn', 'ev': 'ADN XÁC NHẬN DANH TÍNH', 'tag1': 'SAU KHOẢNG 21 THÁNG'},
]
BEATS[(3, 5)] = [
    {'cards': ['SƠ THẨM']},
    {'cam': 'two', 'cast': [P(TP, x=540, y=1000, act='read', s=0.85), dict(who='luatsu', x=250, act='talk', name='LUẬT SƯ'), P(DONG, x=760, act='sad', face=-1)],
     'cards': ['THÀNH KHẨN • ĐÃ BỒI THƯỜNG']},
    {'cam': 'mid:540', 'cast': [P(TP, x=540, y=1000, act='talk', s=0.85)], 'cards': ['CƯỚP TÀI SẢN • PHI TANG']},
    {'type': 'insert', 'prop': 'ho_so', 'popts': {'head': 'BẢN ÁN'}, 'ev': 'TỬ HÌNH + 4 NĂM TÙ', 'stamp': 'TỬ HÌNH', 'stamp_s': 3},
    {'type': 'insert', 'prop': 'ho_so', 'popts': {'head': 'PHÚC THẨM'}, 'ev': '25/4/2019', 'stamp': 'GIỮ NGUYÊN', 'stamp_s': 4},
]
BEATS[(3, 6)] = [
    {'ev': 'ĐỪNG TÌM', 'cards': [{'t': 'ĐỂ KHÔNG AI TÌM CHỊ', 'style': 'red'}]},
    {'type': 'board', 'board_cards': [{'t': 'MẪU ADN', 'x': 320, 'y': 620}, {'t': 'LỜI BÁO CHỖ CẦM XE', 'x': 720, 'y': 760},
                                      {'t': 'HOÀNG TRỌNG ĐÔNG', 'x': 540, 'y': 980, 'style': 'red'}],
     'board_links': [{'a': 'MẪU ADN', 'b': 'HOÀNG TRỌNG ĐÔNG'}, {'a': 'LỜI BÁO CHỖ CẦM XE', 'b': 'HOÀNG TRỌNG ĐÔNG'}]},
]

PARTS = [P1, P2, P3]
TITLES = ['Ai đã nhắn tin?', 'Chiếc xe ở tiệm cầm đồ', 'Hai ngày trong phòng trọ']


def split_sents(text):
    t = re.sub(r'\[ngh[iỉ][^\]]*\]', ' ', text)
    t = re.sub(r'\s+', ' ', t).strip()
    return [p for p in re.split(r'(?<=[.!?…])\s+', t) if p.strip()]


def build(outdir):
    os.makedirs(outdir, exist_ok=True)
    n = len(PARTS)
    for pi, shots in enumerate(PARTS, 1):
        sh2 = []
        for si, sh in enumerate(shots):
            sh = dict(sh)
            b = BEATS.get((pi, si))
            ns = len(split_sents(sh['say']))
            if b is None:
                b = [{} for _ in range(ns)]
            if len(b) != ns:
                sys.exit(f'P{pi} shot {si}: {ns} cau / {len(b)} beat')
            sh['beats'] = [{k: v for k, v in x.items() if k != 'cast_note'} for x in b]
            sh2.append(sh)
        spec = dict(job=f'cck-{VU}-p{pi}', series=SERIES, part=pi, total=n, part_tag=f'P{pi}', badge=f'PHẦN {pi}',
                    title=TITLES[pi - 1], style='cck3', tempo=0.9, keys=KEYS,
                    end_text='HẾT' if pi == n else 'CÒN TIẾP', cliff=pi != n, shots=sh2)
        json.dump(spec, open(os.path.join(outdir, f'p{pi}.json'), 'w'), ensure_ascii=False)
        text = ' '.join(s['say'] for s in sh2)
        open(os.path.join(outdir, f'p{pi}.txt'), 'w').write(text)
        nsent = sum(len(split_sents(s['say'])) for s in sh2)
        words = len(re.sub(r'\[[^\]]*\]', '', text).split())
        print(f'P{pi}: {len(sh2)} shot, {nsent} cau/beat, {words} chu')


if __name__ == '__main__':
    build(sys.argv[1] if len(sys.argv) > 1 else 'out_kb')
