"""LIÊN THIÊN – XUYÊN KHÔNG: Vợ nhặt, Tập 2/10 «Bảy nắm gạo».
PHÓNG TÁC: kể thật với mẹ, bày hết đồ ăn ra chiếu, chia gạo bảy nắm cho bảy ngày, nấu cháo loãng chia ba bữa, gieo rau muống bờ ao,
mót rau dại, đun nước sôi, bà cụ còn giấu một thứ dưới chân giường là sáng tác.
Chi tiết truyện gốc (Kim Lân), mỗi chi tiết ≥ 2 nguồn (kiểm 12/12 + 13/12):
- bà cụ Tứ về, ngạc nhiên thấy người đàn bà lạ ngồi ở đầu giường con mình, quay sang nhìn con tỏ ý không hiểu (hoatieu phân tích nhân vật bà cụ Tứ; hoatieu diễn biến tâm trạng; vietjack kể lại);
- thị chào bà bằng "u" (vietjack kể lại; hoatieu phân tích bà cụ Tứ);
- Tràng nói người ta mới về làm bạn với mình, hai đứa phải duyên phải kiếp (hoatieu diễn biến tâm trạng; vietjack phân tích Vợ nhặt);
- bà cúi đầu nín lặng, hiểu ra bao cơ sự, ai oán, xót thương số kiếp đứa con (hoatieu phân tích bà cụ Tứ; vietjack đề thi THPT 2022 đề 22);
- người ta có gặp bước đói khổ mới lấy đến con mình (vietjack đề 22; loigiaihay phân tích Vợ nhặt);
- nước mắt rủ xuống từ kẽ mắt kèm nhèm; "u cũng mừng lòng"; bảo con dâu ngồi xuống cho đỡ mỏi chân (hoatieu diễn biến tâm trạng; hoatieu phân tích bà cụ Tứ);
- nhà ta nghèo, vợ chồng liệu bảo nhau làm ăn; ai giàu ba họ, ai khó ba đời (hoatieu cảm nhận bà cụ Tứ; hoatieu diễn biến tâm trạng; vietjack phân tích);
- Tràng thở đánh phào một cái (vietjack kể lại; loigiaihay phân tích Tràng).
ĐÃ BỎ: nguyên văn lời bà cụ dài (chỉ kể ý); tiếng khóc hờ, xác người, quạ (không tả); "ang khô dưới gốc ổi" chỉ 1 nguồn → không nói "trong truyện".
Kiến thức hiện đại: kiểm kê lương thực, chia khẩu phần theo ngày; cháo loãng nhiều bữa, dễ tiêu cho người đói lâu; độn rau khoai; rau muống ưa ẩm, gieo
chừng một tháng cắt lứa đầu; đun sôi nước uống để tránh đau bụng.
python3 xk_vo_nhat_t02_vv.py <thu_muc_ra> -> spec.json + dry.json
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
 dict(bg='nha_dem', cast=[C('toi', 506, s=1.15, expr='surprised', act=[[0, 'run']])], cams=[[1.0, 506, 384], [2.2, 506, 330]],
      say='Tôi là người xuyên không vào thân anh Tràng.'),
 dict(bg='nha_dem', cast=[C('toi', 480, s=1.1, expr='happy', do='den')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Tập trước, tôi dẫn người vợ nhặt về túp nhà tranh giữa nạn đói.'),
 dict(bg='nha_dem', cast=[C('me', 480, s=1.15, expr='surprised', do='gay')], cams=[[1.0, 506, 384], [2.0, 480, 360]],
      say='Mẹ tôi đứng sững ở bậc cửa, tay còn chống cái gậy tre.'),
 dict(bg='nha_dem', cast=[C('thi', 300, pose='ngoi', expr='scared', do='thung'), C('me', 720, face=-1, expr='surprised', do='gay')], cams=P2,
      say='Bà lão hấp háy mắt, ngạc nhiên thấy một người đàn bà lạ ngồi ngay đầu giường con mình.'),
 dict(bg='nha_dem', cast=[C('thi', 300, expr='sad', act=[[0.2, 'gat']]), C('me', 720, face=-1, expr='surprised', do='gay')], cams=P2,
      say='Thị vội đứng dậy, khép nép chào một tiếng u.'),
 dict(bg='nha_dem', cast=[C('toi', 300, expr='normal'), C('me', 720, face=-1, expr='surprised', do='gay', act=[[0.3, 'gat']])], cams=P2,
      say='Bà càng ngạc nhiên, quay sang nhìn tôi, tỏ ý không hiểu.'),
 dict(bg='nha_dem', cast=[C('toi', -300, to=300, mv=0.65, expr='normal', tay='chi'), C('me', 720, face=-1, expr='sad', do='gay')],
      say='Tôi bước tới đỡ cái gậy, dắt mẹ ngồi xuống mép giường.'),
 dict(bg='giay', lines=[dict(t='Trong truyện', at=0, fs=62), dict(t='MỚI VỀ LÀM BẠN', at=0, fs=64, mark='v', col='#a83a2a'), dict(t='với con đấy u ạ', at=0, fs=58)], icons=[I('thung_con', 480, 1110, 2.2)],
      say='Trong truyện, Tràng chỉ nói gọn, người này mới về làm bạn với con.'),
 dict(bg='nha_dem', cast=[C('toi', 480, s=1.1, expr='smug')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Rồi Tràng bảo, hai đứa phải duyên phải kiếp với nhau.'),
 dict(bg='nha_dem', cast=[C('me', 480, s=1.15, pose='cui', expr='sad', do='gay')], cams=[[1.0, 506, 384], [2.0, 480, 360]],
      say='Bà lão cúi đầu nín lặng.'),
 dict(bg='nha_dem', cast=[C('me', 480, s=1.1, expr='sad', do='gay', act=[[0.5, 'gat']])], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Bà hiểu ra, người ta có gặp bước đói khổ này mới lấy đến con mình.'),
 dict(bg='giay', lines=[dict(t='Lòng người mẹ', at=0, fs=62), dict(t='AI OÁN, XÓT THƯƠNG', at=0, fs=58, mark='v', col='#a83a2a'), dict(t='cho số kiếp con', at=0, fs=58)], icons=[I('chum', 506, 1200, 1.4)],
      say='Trong lòng bà vừa ai oán, vừa xót thương cho số kiếp đứa con mình.'),
 dict(bg='nha_dem', cast=[C('me', 480, s=1.2, expr='cry', do='gay')], cams=[[1.0, 506, 384], [2.1, 480, 350]],
      say='Từ kẽ mắt kèm nhèm, hai dòng nước mắt rủ xuống đôi má nhăn nheo.'),
 dict(bg='nha_dem', cast=[C('toi', 300, pose='ngoi', expr='sad'), C('me', 720, face=-1, pose='ngoi', expr='cry', do='gay')], cams=P2,
      say='Tôi ngồi xuống bên mẹ, nắm lấy bàn tay khô như que củi.'),
 dict(bg='nha_dem', cast=[C('toi', 480, s=1.1, expr='normal', tay='chi')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Tôi không muốn mẹ khóc vì lo, nên tôi kể thật hết.'),
 dict(bg='cho_tinh', cast=[C('thi', 280, expr='normal', act=[[0.3, 'gat'], [1.2, 'gat']])], icons=[I('xe_thoc', 720, 760, 1.0)], cams=Z1, nen=2,
      say='Kể câu hò ở cửa kho, kể bát bánh đúc, kể chuyện thị khuân bao thóc cuối cùng lên xe.'),
 dict(bg='nha_dem', cast=[C('toi', 300, expr='normal', tay='chi'), C('me', 720, face=-1, expr='sad', do='gay')], cams=P2,
      say='Tôi bảo, người ta theo con không phải vì miếng ăn, mà vì con hứa hai đứa cùng làm.'),
 dict(bg='nha_dem', cast=[C('thi', 480, s=1.15, pose='cui', expr='sad')], cams=[[1.0, 506, 384], [2.0, 480, 360]],
      say='Thị đứng nép bên vách, hai tay bấu vạt áo rách, mắt đỏ hoe.'),
 dict(bg='nha_dem', cast=[C('thi', 300, expr='sad'), C('me', 720, face=-1, expr='normal', do='gay', tay='chi')], cams=P2,
      say='Bà lão nhìn thị hồi lâu, rồi bảo, con ngồi xuống đây cho đỡ mỏi chân.'),
 dict(bg='giay', lines=[dict(t='Trong truyện', at=0, fs=62), dict(t='U CŨNG MỪNG LÒNG', at=0, fs=62, mark='v', col='#2e7a3a'), dict(t='phải duyên phải kiếp', at=0, fs=56)], icons=[I('chum', 506, 1200, 1.4)],
      say='Trong truyện, bà nói các con đã phải duyên phải kiếp với nhau thì u cũng mừng lòng.'),
 dict(bg='nha_dem', cast=[C('me', 480, s=1.1, pose='ngoi', expr='sad', do='gay', act=[[0, 'gat'], [1.3, 'gat']])], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Bà dặn, nhà ta nghèo, vợ chồng liệu mà bảo nhau làm ăn.'),
 dict(bg='giay', lines=[dict(t='Ai giàu ba họ', at=0, fs=66), dict(t='AI KHÓ BA ĐỜI', at=0, fs=70, mark='v', col='#a83a2a'), dict(t='lời bà cụ Tứ', at=0, fs=58)], icons=[I('chum', 506, 1200, 1.4)],
      say='Rồi bà nhắc một câu người xưa, ai giàu ba họ, ai khó ba đời.'),
 dict(bg='nha_dem', cast=[C('toi', 480, s=1.15, expr='normal')], cams=[[1.0, 506, 384], [2.0, 480, 360]],
      say='Nghe đến đó, tôi biết mình phải làm nhiều hơn một lời an ủi.'),
 dict(bg='nha_dem', cast=[C('toi', 480, s=1.1, pose='cui', expr='normal', act=[[0, 'gat'], [1, 'gat']])], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Tôi xin mẹ bày hết đồ ăn trong nhà ra giữa chiếu.'),
 dict(bg='nha_dem', cast=[C('me', 480, s=1.1, pose='cui', expr='sad', do='ro')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Mẹ lục góc nhà, lấy ra cái niêu đất, dưới đáy còn chừng hai bơ gạo.'),
 dict(bg='nha_dem', cast=[C('toi', 280, expr='normal', do='ro')], icons=[I('banh_duc', 680, 740, 1.2)], cams=[[1.25, 506, 430]],
      say='Tôi đổ thêm hai bơ gạo tấm mua ở chợ tỉnh, và ba bát bánh đúc gói lá chuối.'),
 dict(bg='nha_dem', cast=[C('thi', 280, pose='ngoi', expr='normal', do='thung')], icons=[I('thung_con', 690, 740, 1.3)], cams=[[1.25, 506, 430]],
      say='Thị mở cái thúng con, trong có gói hạt rau muống và chai dầu.'),
 dict(bg='nha_dem', cast=[C('thi', 300, pose='ngoi', expr='sad'), C('me', 720, face=-1, pose='ngoi', expr='sad', do='gay')], cams=P2,
      say='Ba người ngồi nhìn đống đồ ăn bé tí, không ai nói gì.'),
 dict(bg='giay', lines=[dict(t='Gặp lúc khó', at=0, fs=64), dict(t='KIỂM KÊ TRƯỚC', at=0, fs=70, mark='v', col='#2e7a3a'), dict(t='ăn được bao lâu?', at=0, fs=58)], icons=[I('chia_gao', 506, 1170, 1.4)],
      say='Ở thời tôi, gặp lúc khó, việc đầu tiên là ngồi tính còn bao nhiêu, ăn được bao lâu.'),
 dict(bg='nha_dem', cast=[C('toi', 280, pose='cui', expr='normal', act=[[0, 'gat'], [1, 'gat']])], icons=[I('chia_gao', 700, 740, 1.0)], cams=[[1.25, 506, 430]],
      say='Tôi lấy cái mẹt, chia gạo ra làm bảy nắm nhỏ bằng nhau.'),
 dict(bg='giay', lines=[dict(t='Mỗi nắm', at=0, fs=64), dict(t='MỘT NGÀY', at=0, fs=78, mark='v', col='#a83a2a'), dict(t='không ăn lấn sang mai', at=0, fs=54)], icons=[I('chia_gao', 506, 1170, 1.4)],
      say='Mỗi nắm là một ngày, ăn hết nắm hôm nay thì không đụng tới nắm ngày mai.'),
 dict(bg='nha_dem', cast=[C('toi', 300, expr='normal'), C('me', 720, face=-1, expr='sad', do='gay', act=[[0.2, 'gat'], [0.8, 'gat']])], cams=P2,
      say='Mẹ tôi lắc đầu, bảy nắm gạo thì nấu được mấy bát cơm.'),
 dict(bg='nha_dem', cast=[C('toi', 480, s=1.1, expr='happy', tay='chi')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Tôi cười, không nấu cơm, mình nấu cháo.'),
 dict(bg='giay', lines=[dict(t='Một nắm gạo', at=0, fs=64), dict(t='BA BỮA CHÁO', at=0, fs=74, mark='v', col='#2e7a3a'), dict(t='sáng, trưa, tối', at=0, fs=60)], icons=[I('noi_chao', 506, 1200, 1.3)],
      say='Một nắm gạo nấu cháo loãng, chia ba bữa sáng, trưa, tối, ai cũng có bát ăn.'),
 dict(bg='giay', lines=[dict(t='Cháo loãng', at=0, fs=64), dict(t='DỄ TIÊU', at=0, fs=78, mark='v', col='#2e7a3a'), dict(t='hợp người đói lâu', at=0, fs=58)], icons=[I('noi_chao', 506, 1200, 1.3)],
      say='Cháo loãng lại dễ tiêu, người đói lâu ngày ăn vào không bị nặng bụng.'),
 dict(bg='nha_dem', cast=[C('toi', 480, s=1.1, expr='normal', tay='chi')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Độn thêm rau, thêm khoai, nồi cháo sẽ đặc hơn mà không tốn thêm hạt gạo nào.'),
 dict(bg='nha_dem', cast=[C('thi', 300, pose='ngoi', expr='surprised'), C('toi', 720, face=-1, expr='normal')], cams=P2,
      say='Thị khẽ hỏi, rau ở đâu ra, vườn nhà mình toàn cỏ dại.'),
 dict(bg='xom_dem', cast=[C('toi', 480, s=1.1, expr='happy', tay='chi')], cams=[[1.0, 506, 384], [1.5, 480, 420]],
      say='Tôi chỉ ra bờ ao sau nhà, sáng mai mình phát cỏ, gieo gói hạt rau muống này.'),
 dict(bg='giay', lines=[dict(t='Rau muống ưa nước', at=0, fs=58), dict(t='MỘT THÁNG', at=0, fs=74, mark='v', col='#2e7a3a'), dict(t='cắt lứa đầu', at=0, fs=60)], icons=[I('bau', 506, 1190, 2.0)],
      say='Rau muống ưa ẩm, gieo mép ao, chừng một tháng là cắt được lứa đầu.'),
 dict(bg='dong', cast=[C('thi', -300, to=440, mv=0.9, expr='normal', do='ro')], nen=2,
      say='Trong lúc chờ, mình đi mót rau dại, ngọn khoai lang, rau má ngoài bờ ruộng.'),
 dict(bg='nha_dem', cast=[C('toi', 280, expr='happy', tay='chi')], icons=[I('banh_duc', 680, 740, 1.2)], cams=[[1.25, 506, 430]],
      say='Còn ba bát bánh đúc, tôi bảo để dành sáng mai, mỗi người một bát.'),
 dict(bg='nha_dem', cast=[C('me', 480, s=1.15, expr='surprised', do='gay')], cams=[[1.0, 506, 384], [2.0, 480, 360]],
      say='Mẹ tôi nhìn cái mẹt gạo chia bảy, rồi nhìn tôi, như không nhận ra con mình.'),
 dict(bg='xom_dem', cast=[C('toi', 280, pose='cui', expr='normal', act=[[0, 'gat'], [1, 'gat']])], icons=[I('noi_chao', 680, 740, 1.0)], cams=[[1.25, 506, 430]],
      say='Đêm ấy, tôi nhóm bếp rơm ngoài sân, nấu nồi cháo loãng đầu tiên.'),
 dict(bg='xom_dem', cast=[C('thi', 280, pose='ngoi', expr='normal', act=[[0.2, 'gat'], [1.1, 'gat']])], icons=[I('noi_chao', 680, 740, 1.0)], cams=[[1.25, 506, 430]],
      say='Thị ngồi canh lửa, khều từng nắm rơm cho lửa cháy đều.'),
 dict(bg='nha_dem', cast=[C('me', 480, s=1.1, expr='happy', do='bat', act=[[0, 'gat'], [1.2, 'gat']])], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Mẹ tôi múc cho mỗi người một bát, phần thị bát đầy nhất.'),
 dict(bg='nha_dem', cast=[C('thi', 300, expr='happy', do='bat', tay='chi'), C('me', 720, face=-1, expr='surprised')], cams=P2,
      say='Thị đẩy bát lại, bảo u ăn trước đi u.'),
 dict(bg='nha_dem', cast=[C('toi', 480, s=1.15, expr='happy')], cams=[[1.0, 506, 384], [2.0, 480, 360]],
      say='Lần đầu tiên, tôi nghe thị gọi u bằng giọng dịu dàng như thế.'),
 dict(bg='xom_dem', cast=[C('toi', 280, expr='normal', tay='chi')], icons=[I('chum', 700, 740, 1.0)], cams=[[1.25, 506, 430]],
      say='Tôi dặn cả nhà, nước uống phải đun sôi, để nguội trong ang, không uống nước ao.'),
 dict(bg='giay', lines=[dict(t='Đang đói', at=0, fs=64), dict(t='ĐỪNG ĐAU BỤNG', at=0, fs=68, mark='v', col='#a83a2a'), dict(t='nước phải đun sôi', at=0, fs=58)], icons=[I('chum', 506, 1200, 1.4)],
      say='Đang đói mà đau bụng thêm thì không ai còn sức đi làm.'),
 dict(bg='xom_dem', cast=[C('toi', 480, s=1.1, expr='happy', act=[[0.4, 'gat']])], cams=[[1.0, 506, 384], [1.5, 480, 420]],
      say='Ăn xong, tôi đứng giữa sân, thở đánh phào một cái.'),
 dict(bg='xom_dem', cast=[C('toi', -300, to=440, mv=0.9, expr='normal')], nen=0,
      say='Ngoài xóm tối om, chỉ nhà tôi le lói một ngọn đèn dầu.'),
 dict(bg='nha_dem', cast=[C('toi', 300, expr='surprised'), C('me', 720, face=-1, expr='normal', do='gay', tay='chi')], cams=P2,
      say='Bỗng mẹ tôi kéo tay áo tôi, ghé tai thì thầm.'),
 dict(bg='nha_dem', cast=[C('me', 480, s=1.2, expr='smug', do='gay')], cams=[[1.0, 506, 384], [2.1, 480, 350]],
      say='U còn giấu một thứ, giấu từ hồi thầy con còn sống.'),
 dict(bg='nha_dem', cast=[C('me', 480, s=1.1, pose='cui', expr='normal', act=[[0, 'gat'], [1, 'gat']])], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Rồi bà lần ra góc vách, lặng lẽ bới lớp đất dưới chân giường.'),
]
for s in S: s['type'] = 'vv'
NAMES = ['Tràng', 'bà cụ Tứ', 'Chí Phèo', 'Kim Lân', 'Liên Thiên', 'Quảng Trị', 'Bắc Kì', 'Ất Dậu', 'Liên đoàn']
def tts(x):
    for n in sorted(NAMES, key=len, reverse=True):
        x = re.sub(r'(?<!\[\[)(?<![\wÀ-ỹ])' + re.escape(n) + r'(?![\wÀ-ỹ])(?!\]\])', '[[' + n + ']]', x)
    return x
for s in S: s['tts'] = tts(s['say'])
sp = dict(style='vv', full=True, dao_dien=False, grade='none', format='vertical', title='Vợ nhặt', part='(Tập 2)', series='LIÊN THIÊN – XUYÊN KHÔNG', badge='TẬP 2/10',
          hook_text='Xuyên không thành anh Tràng', end_text='CÒN TIẾP', tts=True, speed=0.9, tag='lt-xkvn2', cast=CAST, shots=S,
          thumb=dict(text='Bảy nắm gạo', hl='nắm gạo', sub='Xuyên không – Vợ nhặt', badge='TẬP 2/10'))
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w'), ensure_ascii=False)
t = json.loads(json.dumps(sp)); t['tts'] = False
for s in t['shots']:
    n = [x for x in re.split(r'(?<=[.?!…])\s+', s['say']) if x]; d = 0.0; se = []
    for x in n: se.append(round(d, 2)); d += .3 * len(x.split()) + .35
    s['dur'] = d + .5; s['_sent'] = se
t['durs'] = [s['dur'] for s in t['shots']]
json.dump(t, open(os.path.join(OUT, 'dry.json'), 'w'), ensure_ascii=False)
print(len(S), 'canh', sum(len(s['say'].split()) for s in S), 'tu', round(sum(t['durs'])), 's')
