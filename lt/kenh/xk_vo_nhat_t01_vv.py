"""LIÊN THIÊN – XUYÊN KHÔNG: Vợ nhặt, Tập 1/10 «Bốn bát bánh đúc» (mở đầu tác phẩm thứ ba, sau Lão Hạc và Chí Phèo).
PHÓNG TÁC: giữ tay bảo thị ăn chậm, gói ba bát mang theo, nói thật hoàn cảnh, đổi bữa cơm hàng thành gạo tấm + hạt rau muống,
gánh nước đầy ang, thắp đèn đón vợ là sáng tác.
Chi tiết truyện gốc (Kim Lân, in trong tập Con chó xấu xí), mỗi chi tiết ≥ 2 nguồn (kiểm 12/12):
- nạn đói năm Ất Dậu 1945, từ Quảng Trị ra Bắc Kì (vietjack tóm tắt Vợ nhặt; vietjack các dạng đề Vợ nhặt; luatduonggia);
- Tràng dân ngụ cư, kéo xe bò thuê, nuôi mẹ già, cha mất (vietjack tóm tắt; hoatieu tóm tắt; loigiaihay phân tích Tràng);
- ngoại hình: hai con mắt nhỏ tí, hai bên quai hàm bạnh ra, thân hình to lớn vập vạp (loigiaihay phân tích Tràng; vietjack nghị luận Vợ nhặt; bản dàn ý docs);
- kéo xe thóc Liên đoàn lên tỉnh, qua cửa nhà kho thấy mấy chị con gái ngồi (vietjack tóm tắt; hoatieu tóm tắt);
- câu hò nửa đùa về cơm trắng, thị chạy ra đẩy xe, cong cớn (vietjack tóm tắt; vietjack phân tích; loigiaihay; vietjack soạn bài KNTT);
- lần sau gặp lại: rách tả tơi, gầy sọp, mắt trũng, mặt xám; thị mắng Tràng hẹn rồi không thấy xuống (vietjack phân tích; vietjack soạn bài; vietjack nghị luận);
- nghe đãi ăn, mắt thị sáng lên, đon đả (loigiaihay; vietjack soạn bài); bốn bát bánh đúc (toplist tóm tắt; vietjack tóm tắt mẫu "vài câu nói đùa và bốn bát bánh đúc");
- vài câu nói đùa mà thị theo về thật (vietjack phân tích; toplist tóm tắt); Tràng chợn rồi tặc lưỡi "chậc, kệ" (vietjack dàn ý; hoatieu dàn ý);
- mua cho thị cái thúng con, hai hào dầu, ăn một bữa no ở hàng cơm (vietjack kể lại; vietjack nhân vật Tràng; bản dàn ý docs);
- thị ôm khư khư cái thúng, mặt bần thần (toplist soạn bài; SGK bố cục); trẻ con xóm chọc ghẹo Tràng (loigiaihay; vietjack kể lại);
- về nhà Tràng xăm xăm dọn dẹp, đống quần áo rách (bản dàn ý docs; vietjack nghị luận); bà cụ Tứ về, húng hắng ho (vietjack kể lại; vietjack sơ đồ).
ĐÃ BỎ: cảnh xác người, tiếng quạ, mùi tử khí (không tả); nguyên văn câu hò và câu rủ về (chỉ kể lại ý); "hai cái ang khô dưới gốc ổi" chỉ 1 nguồn → không nói là "trong truyện".
Kiến thức hiện đại: người nhịn đói lâu không được ăn dồn, ăn ít một, chia nhiều bữa, đồ loãng mềm trước rồi tăng dần;
rau muống gieo hạt chừng một tháng cắt được lứa đầu; không ăn hết hạt giống; nước sạch.
python3 xk_vo_nhat_t01_vv.py <thu_muc_ra> -> spec.json + dry.json
"""
import json, os, re, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
CAST = {
    'toi': dict(tag='TRÀNG (TÔI)', toc='ngan', mat='rau', da='#b8865a', ao='#5a4a3a', quan='#3a3028'),
    'thi': dict(tag='THỊ', toc='mai', ao='#7a6a62', dai=True, quan='#3e3a34'),
    'me': dict(tag='BÀ CỤ TỨ', toc='bac', ao='#4a4a52', quan='#3e3a34', dai=True),
    'hx': dict(tag='HÀNG XÓM', toc='khan', ao='#6a5a4a', quan='#cfc4ac'),
    'ban': dict(tag='HÀNG BÁNH ĐÚC', toc='non', mau_toc='#c8a060', ao='#7a5a4a', quan='#3e3a34'),
}
C = lambda c, x, **k: dict(c=c, x=x, **k)
I = lambda k, x, y=700, s=1.0, **kw: dict(k=k, x=x, y=y, s=s, **kw)
P2 = [[1.0, 506, 384]]
Z1 = [[1.0, 506, 384], [1.25, 506, 430]]
S = [
 dict(bg='cho_tinh', cast=[C('toi', 506, s=1.15, expr='surprised', act=[[0, 'run']])], cams=[[1.0, 506, 384], [2.2, 506, 330]], nen=0,
      say='Tôi là người xuyên không vào thân anh Tràng.'),
 dict(bg='cho_tinh', cast=[C('toi', 280, expr='surprised')], icons=[I('xe_thoc', 720, 760, 1.0)], cams=Z1, nen=2,
      say='Vừa xong chuyện Chí Phèo, tôi mở mắt ra đã đứng giữa nạn đói năm Ất Dậu.'),
 dict(bg='cho_tinh', cast=[C('toi', 280, expr='sad', act=[[0, 'gat'], [1.2, 'gat']])], icons=[I('xe_thoc', 720, 760, 1.0)], cams=Z1,
      say='Hai tay tôi đang nắm càng một chiếc xe bò chở thóc, mồ hôi chảy ròng ròng.'),
 dict(bg='cho_tinh', cast=[C('toi', 480, s=1.15, expr='normal')], cams=[[1.0, 506, 384], [2.0, 480, 360]], nen=0,
      say='Người tôi to lớn, vập vạp, hai con mắt nhỏ tí, hai bên quai hàm bạnh ra.'),
 dict(bg='giay', lines=[dict(t='Anh cu Tràng', at=0, fs=64), dict(t='DÂN NGỤ CƯ', at=0, fs=70, mark='v', col='#a83a2a'), dict(t='kéo xe bò thuê', at=0, fs=60)], icons=[I('xe_thoc', 506, 1200, 1.7)],
      say='Đó là anh cu Tràng, dân ngụ cư, kéo xe bò thuê, nuôi mẹ già.'),
 dict(bg='cho_tinh', cast=[C('toi', -300, to=420, mv=0.9, expr='normal')], icons=[I('xe_thoc', 740, 760, 1.0)], nen=3,
      say='Mấy hôm nay, Tràng kéo xe thóc Liên đoàn lên tỉnh, chiều nào cũng qua cửa nhà kho.'),
 dict(bg='cho_tinh', cast=[C('thi', 300, pose='ngoi', expr='sad'), C('ban', 720, face=-1, pose='ngoi', expr='sad')], cams=P2, nen=2,
      say='Trước cửa kho, mấy chị con gái ngồi bó gối chờ việc.'),
 dict(bg='giay', lines=[dict(t='Năm Ất Dậu 1945', at=0, fs=60), dict(t='ĐÓI TO', at=0, fs=78, mark='v', col='#a83a2a'), dict(t='Quảng Trị ra Bắc', at=0, fs=60)], icons=[I('thung_con', 480, 1110, 2.2)],
      say='Năm ấy đói to, từ Quảng Trị ra tới Bắc Kì, đâu đâu cũng thấy người gầy rộc.'),
 dict(bg='cho_tinh', cast=[C('toi', 480, s=1.1, expr='happy', act=[[0, 'gat']])], icons=[I('xe_thoc', 740, 760, 1.0)], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Trong truyện, Tràng buột miệng hò một câu đùa, ai đẩy xe giúp thì có cơm trắng ăn.'),
 dict(bg='cho_tinh', cast=[C('thi', -300, to=300, mv=0.65, expr='happy', act=[[0, 'run']])], icons=[I('xe_thoc', 720, 760, 1.0)],
      say='Một chị cong cớn chạy ra đẩy xe thật, cười tít cả mắt.'),
 dict(bg='cho_tinh', cast=[C('toi', -300, to=300, mv=0.65, expr='normal')], icons=[I('xe_thoc', 720, 760, 1.0)], nen=2,
      say='Hôm nay đi qua, tôi gặp lại chị ấy, nhưng khác hẳn.'),
 dict(bg='cho_tinh', cast=[C('thi', 480, s=1.15, expr='sad')], cams=[[1.0, 506, 384], [2.0, 480, 360]], nen=0,
      say='Quần áo rách tả tơi, người gầy sọp, hai con mắt trũng sâu trên khuôn mặt xám ngoét.'),
 dict(bg='cho_tinh', cast=[C('thi', 720, face=-1, expr='angry', tay='chi', act=[[0, 'nhay']]), C('toi', 300, expr='surprised')], cams=P2,
      say='Thị đứng chống nạnh trước xe, mắng tôi hôm ấy hẹn rồi chẳng thấy xuống.'),
 dict(bg='cho_tinh', cast=[C('toi', 300, expr='happy', tay='chi'), C('thi', 720, face=-1, expr='surprised')], cams=P2,
      say='Tôi cười, bảo thị ngồi xuống đây ăn miếng gì đã.'),
 dict(bg='cho_tinh', cast=[C('thi', -300, to=300, mv=0.65, expr='happy', act=[[0, 'run']])], icons=[I('banh_duc', 720, 750, 1.2)], nen=2,
      say='Hai mắt thị sáng lên, đon đả theo tôi ra hàng bánh đúc đầu chợ.'),
 dict(bg='giay', lines=[dict(t='Trong truyện', at=0, fs=62), dict(t='BỐN BÁT BÁNH ĐÚC', at=0, fs=62, mark='v', col='#a83a2a'), dict(t='ăn một mạch', at=0, fs=60)], icons=[I('banh_duc', 506, 1120, 2.2)],
      say='Trong truyện, thị cắm đầu ăn liền bốn bát bánh đúc.'),
 dict(bg='hang_com', cast=[C('toi', 300, expr='normal', tay='chi'), C('thi', 720, face=-1, expr='surprised', do='bat')], cams=P2,
      say='Bát thứ nhất vừa vơi một nửa, tôi giữ tay thị lại, bảo ăn chậm thôi.'),
 dict(bg='giay', lines=[dict(t='Nhịn đói lâu ngày', at=0, fs=58), dict(t='ĐỪNG ĂN DỒN', at=0, fs=72, mark='v', col='#a83a2a'), dict(t='ăn ít, nhiều bữa', at=0, fs=60)], icons=[I('banh_duc', 506, 1120, 2.0)],
      say='Ở thời tôi, người nhịn đói lâu ngày mà ăn dồn một lúc rất dễ nguy hiểm.'),
 dict(bg='giay', lines=[dict(t='Ăn ít một', at=0, fs=64), dict(t='LOÃNG TRƯỚC', at=0, fs=72, mark='v', col='#2e7a3a'), dict(t='rồi tăng dần', at=0, fs=60)], icons=[I('banh_duc', 506, 1120, 2.0)],
      say='Phải ăn ít một, chia nhiều bữa, đồ mềm, loãng trước, rồi mới tăng dần.'),
 dict(bg='hang_com', cast=[C('ban', 280, expr='happy', act=[[0, 'gat']])], icons=[I('banh_duc', 680, 750, 1.2)], cams=Z1,
      say='Tôi xin bà hàng bánh mấy tàu lá chuối, gói ba bát còn lại cho thị mang theo.'),
 dict(bg='hang_com', cast=[C('thi', 480, s=1.1, expr='happy', do='bat', act=[[0, 'gat'], [1.4, 'gat']])], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Thị ăn chậm từng miếng, vừa ăn vừa nhìn tôi, lần đầu không còn cong cớn.'),
 dict(bg='hang_com', cast=[C('thi', 720, face=-1, expr='sad'), C('toi', 300, expr='normal')], cams=P2,
      say='Ăn xong, thị ngồi im, rồi hỏi khẽ, tối nay anh về đâu.'),
 dict(bg='cho_tinh', cast=[C('toi', 480, s=1.1, expr='smug')], icons=[I('xe_thoc', 740, 760, 1.0)], cams=[[1.0, 506, 384], [1.6, 480, 420]], nen=2,
      say='Trong truyện, Tràng chỉ nói đùa một câu rủ thị về, thế mà thị theo về thật.'),
 dict(bg='cho_tinh', cast=[C('toi', 300, expr='normal', tay='chi'), C('thi', 720, face=-1, expr='surprised')], cams=P2,
      say='Tôi không đùa, tôi nói thật hết với thị.'),
 dict(bg='san', cast=[C('toi', 480, s=1.1, expr='sad')], cams=[[1.0, 506, 384], [1.6, 480, 420]], nen=0,
      say='Nhà tôi ở xóm ngụ cư, một túp nhà tranh, một mẹ già, gạo không đủ ăn qua ngày.'),
 dict(bg='cho_tinh', cast=[C('toi', 300, expr='normal'), C('thi', 720, face=-1, expr='sad')], cams=P2,
      say='Về với tôi thì không có cơm trắng, chỉ có cháo, có rau, có sức hai người cùng làm.'),
 dict(bg='cho_tinh', cast=[C('thi', 480, s=1.15, pose='cui', expr='sad')], cams=[[1.0, 506, 384], [2.0, 480, 360]], nen=0,
      say='Thị nhìn xuống đôi tay gầy guộc rất lâu.'),
 dict(bg='cho_tinh', cast=[C('thi', 280, expr='normal', act=[[0.3, 'gat'], [1.2, 'gat']])], icons=[I('xe_thoc', 720, 760, 1.0)], cams=Z1,
      say='Rồi thị đứng dậy, khuân luôn bao thóc cuối cùng lên xe, không nói một lời.'),
 dict(bg='giay', lines=[dict(t='Trong truyện', at=0, fs=62), dict(t='CHẬC, KỆ!', at=0, fs=78, mark='v', col='#a83a2a'), dict(t='tặc lưỡi một cái', at=0, fs=58)], icons=[I('thung_con', 480, 1110, 2.2)],
      say='Trong truyện, Tràng chợn nghĩ tới thêm một miệng ăn, rồi tặc lưỡi, chậc, kệ.'),
 dict(bg='cho_tinh', cast=[C('toi', 480, s=1.15, expr='normal')], cams=[[1.0, 506, 384], [2.0, 480, 360]], nen=0,
      say='Còn tôi, tôi không tặc lưỡi, tôi bắt đầu tính.'),
 dict(bg='cho_tinh', cast=[C('toi', 480, s=1.1, pose='cui', expr='normal', do='tien', act=[[0, 'gat'], [1, 'gat']])], cams=[[1.0, 506, 384], [1.6, 480, 420]], nen=2,
      say='Giao thóc xong, tôi nhận tiền công, đếm đi đếm lại từng hào.'),
 dict(bg='giay', lines=[dict(t='Trong truyện', at=0, fs=62), dict(t='CÁI THÚNG CON', at=0, fs=66, mark='v', col='#a83a2a'), dict(t='và hai hào dầu', at=0, fs=60)], icons=[I('thung_con', 480, 1110, 2.2)],
      say='Trong truyện, Tràng mua cho thị cái thúng con, hai hào dầu, và một bữa no ở hàng cơm.'),
 dict(bg='cho_tinh', cast=[C('thi', 280, expr='happy', do='thung')], icons=[I('thung_con', 690, 740, 1.3)], cams=Z1, nen=2,
      say='Tôi vẫn mua cái thúng con và hai hào dầu, vì thúng để đựng, dầu để thắp.'),
 dict(bg='cho_tinh', cast=[C('toi', 300, expr='happy', do='ro'), C('ban', 720, face=-1, expr='happy')], cams=P2,
      say='Nhưng bữa cơm hàng, tôi đổi thành hai bơ gạo tấm, mang về nấu cháo cho cả nhà.'),
 dict(bg='giay', lines=[dict(t='Hạt rau muống', at=0, fs=62), dict(t='MỘT THÁNG', at=0, fs=74, mark='v', col='#2e7a3a'), dict(t='là cắt được ngọn', at=0, fs=58)], icons=[I('bau', 506, 1190, 2.0)],
      say='Thêm một gói hạt rau muống, thứ rau gieo chừng một tháng là cắt được ngọn.'),
 dict(bg='ngo', cast=[C('thi', -300, to=440, mv=0.9, expr='sad', do='thung')], nen=0,
      say='Thị ôm khư khư cái thúng, đi sát bên xe, mặt bần thần.'),
 dict(bg='ngo', cast=[C('toi', -300, to=300, mv=0.65, expr='normal'), C('thi', -620, to=720, mv=0.65, expr='sad', do='thung')], nen=0,
      say='Chúng tôi đẩy xe bò về, nắng chiều đỏ quạch trên con đường đất.'),
 dict(bg='lang', cast=[C('toi', -300, to=440, mv=0.9, expr='sad')], nen=4,
      say='Hai bên đường, người đói đi lại dật dờ, ngồi ủ rũ dưới gốc cây.'),
 dict(bg='lang', cast=[C('toi', 480, s=1.15, expr='normal')], cams=[[1.0, 506, 384], [2.0, 480, 360]], nen=0,
      say='Tôi nhớ bài lịch sử, nạn đói này còn kéo dài qua mấy tháng giáp hạt.'),
 dict(bg='giay', lines=[dict(t='Muốn qua mùa đói', at=0, fs=58), dict(t='CÓ RAU, CÓ NƯỚC', at=0, fs=62, mark='v', col='#2e7a3a'), dict(t='giữ lại hạt giống', at=0, fs=58)], icons=[I('chum', 506, 1200, 1.5)],
      say='Muốn qua được, nhà tôi phải có rau, có nước sạch, và không được ăn hết hạt giống.'),
 dict(bg='lang', cast=[C('toi', 300, expr='happy'), C('thi', 720, face=-1, expr='scared', do='thung')], nen=4, cams=P2,
      say='Về đến xóm ngụ cư, lũ trẻ con chạy ùa ra, reo hò trêu Tràng có vợ.'),
 dict(bg='lang', cast=[C('hx', 480, s=1.1, expr='smug', tay='chi')], nen=3, cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Người lớn ló đầu ra cửa, thì thầm to nhỏ, ai cũng tò mò.'),
 dict(bg='lang', cast=[C('thi', 480, s=1.15, pose='cui', expr='scared', do='thung')], cams=[[1.0, 506, 384], [2.0, 480, 360]], nen=0,
      say='Thị cúi gằm mặt, hai tay bấu chặt vành thúng.'),
 dict(bg='lang', cast=[C('thi', 300, expr='sad', do='thung'), C('toi', 720, face=-1, expr='happy', tay='chi')], nen=3, cams=P2,
      say='Tôi đi chậm lại, đứng chắn giữa thị và đám đông, cười bảo, vợ tôi đấy.'),
 dict(bg='san', cast=[C('toi', -300, to=440, mv=0.9, expr='normal')], nen=0,
      say='Ngôi nhà hiện ra, vắng teo, cỏ dại mọc lổn nhổn quanh sân.'),
 dict(bg='nha', cast=[C('toi', 480, s=1.1, pose='cui', expr='normal', do='choi', act=[[0, 'gat'], [1, 'gat']])], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Tôi xăm xăm bước vào, vơ vội đống quần áo rách trên giường, quét qua một lượt.'),
 dict(bg='san', cast=[C('toi', 280, expr='normal', act=[[0, 'gat'], [1.2, 'gat']])], icons=[I('chum', 700, 750, 1.0)], cams=Z1,
      say='Rồi tôi ra giếng gánh nước, đổ đầy cái ang khô cong.'),
 dict(bg='nha', cast=[C('thi', 480, s=1.1, pose='ngoi', expr='sad', do='thung')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Thị ngồi mớm ở mép giường, nhìn quanh, ôm cái thúng con vào lòng.'),
 dict(bg='nha_dem', cast=[C('toi', 480, s=1.1, expr='happy', do='den')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Tôi thắp ngọn đèn dầu, ánh sáng vàng hắt lên vách đất.'),
 dict(bg='ngo_dem', cast=[C('me', -300, to=440, mv=0.6, expr='sad', do='gay')], nen=0,
      say='Ngoài ngõ, có tiếng chân lọng khọng và tiếng ho húng hắng.'),
 dict(bg='nha_dem', cast=[C('thi', 300, pose='ngoi', expr='scared', do='thung'), C('me', 720, face=-1, expr='surprised', do='gay')], cams=P2,
      say='Mẹ tôi, bà cụ Tứ, đã về, và bà sững lại ở cửa khi thấy người đàn bà lạ.'),
]
for s in S: s['type'] = 'vv'
NAMES = ['Tràng', 'Chí Phèo', 'Kim Lân', 'Liên Thiên', 'Quảng Trị', 'Bắc Kì', 'Ất Dậu', 'Liên đoàn']
def tts(x):
    for n in sorted(NAMES, key=len, reverse=True):
        x = re.sub(r'(?<!\[\[)(?<![\wÀ-ỹ])' + re.escape(n) + r'(?![\wÀ-ỹ])(?!\]\])', '[[' + n + ']]', x)
    return x
for s in S: s['tts'] = tts(s['say'])
sp = dict(style='vv', full=True, dao_dien=False, grade='none', format='vertical', title='Vợ nhặt', part='(Tập 1)', series='LIÊN THIÊN – XUYÊN KHÔNG', badge='TẬP 1/10',
          hook_text='Xuyên không thành anh Tràng', end_text='CÒN TIẾP', tts=True, speed=0.9, tag='lt-xkvn1', cast=CAST, shots=S,
          thumb=dict(text='Bốn bát bánh đúc', hl='bánh đúc', sub='Xuyên không – Vợ nhặt', badge='TẬP 1/10'))
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w'), ensure_ascii=False)
t = json.loads(json.dumps(sp)); t['tts'] = False
for s in t['shots']:
    n = [x for x in re.split(r'(?<=[.?!…])\s+', s['say']) if x]; d = 0.0; se = []
    for x in n: se.append(round(d, 2)); d += .3 * len(x.split()) + .35
    s['dur'] = d + .5; s['_sent'] = se
t['durs'] = [s['dur'] for s in t['shots']]
json.dump(t, open(os.path.join(OUT, 'dry.json'), 'w'), ensure_ascii=False)
print(len(S), 'canh', sum(len(s['say'].split()) for s in S), 'tu', round(sum(t['durs'])), 's')
