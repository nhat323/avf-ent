"""LIÊN THIÊN – XUYÊN KHÔNG: Vợ nhặt, Tập 3/10 «Hũ hạt giống».
PHÓNG TÁC: hũ hạt giống bà cụ giấu dưới chân giường, không ăn hạt giống, thử nảy mầm mười hạt trong giẻ ướt, ngâm hạt rau muống nước ấm,
gieo rau muống bờ ao, cắm cành tre quanh luống, hàng xóm trêu, ổ rơm ủ hạt là sáng tác.
Chi tiết truyện gốc (Kim Lân), mỗi chi tiết ≥ 2 nguồn (kiểm 12/12 + 13/12):
- sáng hôm sau Tràng thức dậy thấy trong người êm ái lửng lơ như người vừa ở trong giấc mơ đi ra (vietjack tóm tắt Vợ nhặt; loigiaihay phân tích sự thay đổi của Tràng);
- nhà cửa dọn dẹp sạch sẽ: mẹ nhổ cỏ vườn, vợ quét sân, tiếng chổi đều đều (loigiaihay sự thay đổi của Tràng; vietjack dàn ý "thị dậy sớm quét tước"; luatduonggia giá trị nhân đạo);
- quần áo rách vứt góc nhà đem ra sân hong, hai cái ang nước đầy, đống rác ở lối đi được hót sạch (toplist phân tích Tràng sáng hôm sau; dàn ý nhân vật Tràng docs.google "sân vườn, ang nước, quần áo"; hoatieu tóm tắt "mọi thứ bừa bộn trở nên tươm tất");
- Tràng thấy thương yêu gắn bó với cái nhà lạ lùng, thấy mình nên người, có bổn phận lo cho vợ con (dàn ý nhân vật Tràng docs.google; loigiaihay sự thay đổi của Tràng);
- thị hiền hậu, đúng mực, không còn chao chát chỏng lỏn (vietjack dàn ý; luatduonggia giá trị nhân đạo);
- bà cụ Tứ rạng rỡ, nói toàn chuyện vui, chuyện mua đôi gà, chẳng mấy mà có đàn gà (loigiaihay vẻ đẹp tâm hồn bà cụ Tứ; hoatieu diễn biến tâm trạng bà cụ Tứ; luatduonggia cảm nhận bà cụ Tứ "rạng rỡ hơn vào sáng hôm sau");
- bữa ăn ngày đói có nồi cám bà gọi là "chè khoán" (luatduonggia cảm nhận bà cụ Tứ "mâm cháo cám"; hoatieu tóm tắt bữa sáng thảm hại) – chỉ gợi ở cảnh kết, tập 4 kể tiếp.
ĐÃ BỎ: tiếng trống thúc thuế, quạ, xác người (không tả); nguyên văn câu bà cụ dài (chỉ kể ý); "khuôn mặt bủng beo u ám" giữ ý "bủng beo".
Kiến thức hiện đại: không ăn hạt giống (vốn của mùa sau); thử tỉ lệ nảy mầm bằng 10 hạt trong giẻ ẩm, để ấm 3–4 ngày, đếm hạt nứt nanh; hạt yếu thì gieo dày hơn;
ngâm hạt rau muống nước ấm vài giờ cho vỏ mềm, nảy mầm nhanh; phủ đất mỏng, tưới nhẹ; rào cành khô chống gà bới.
python3 xk_vo_nhat_t03_vv.py <thu_muc_ra> -> spec.json + dry.json
"""
import json, os, re, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
CAST = {
    'toi': dict(tag='TRÀNG (TÔI)', toc='ngan', mat='rau', da='#b8865a', ao='#5a4a3a', quan='#3a3028'),
    'thi': dict(tag='THỊ', toc='mai', ao='#7a6a62', dai=True, quan='#3e3a34'),
    'me': dict(tag='BÀ CỤ TỨ', toc='bac', ao='#4a4a52', quan='#3e3a34', dai=True),
    'hx': dict(tag='HÀNG XÓM', toc='khan', ao='#6a5a4a', quan='#cfc4ac'),
}
C = lambda c, x, **k: dict(c=c, x=x, **k)
I = lambda k, x, y=700, s=1.0, **kw: dict(k=k, x=x, y=y, s=s, **kw)
P2 = [[1.0, 506, 384]]
Z1 = [[1.0, 506, 384], [1.25, 506, 430]]
ZI = [[1.25, 506, 430]]
S = [
 dict(bg='nha_dem', cast=[C('toi', 506, s=1.15, expr='surprised', act=[[0, 'run']])], cams=[[1.0, 506, 384], [2.2, 506, 330]],
      say='Tôi là người xuyên không vào thân anh Tràng.'),
 dict(bg='nha_dem', cast=[C('me', 480, s=1.1, pose='cui', expr='normal', do='gay', act=[[0, 'gat'], [1, 'gat']])], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Tập trước, nhà tôi chia gạo làm bảy nắm, rồi mẹ tôi lần ra bới đất dưới chân giường.'),
 dict(bg='nha_dem', cast=[C('me', 280, pose='cui', expr='normal')], icons=[I('hu_giong', 700, 740, 1.0)], cams=ZI,
      say='Bà moi lên một cái hũ sành nhỏ, miệng bịt lá chuối, buộc lạt kỹ càng.'),
 dict(bg='nha_dem', cast=[C('thi', 300, pose='ngoi', expr='surprised'), C('toi', 720, face=-1, expr='surprised')], cams=P2,
      say='Thị nín thở, tôi cũng nín thở, ngọn đèn dầu chập chờn trên vách.'),
 dict(bg='nha_dem', cast=[C('me', 280, pose='ngoi', expr='normal', act=[[0.2, 'gat']])], icons=[I('hu_giong', 700, 740, 1.0)], cams=ZI,
      say='Bà gỡ lớp lá, gạt lớp tro bếp phủ trên miệng hũ.'),
 dict(bg='giay', lines=[dict(t='Thóc giống', at=0, fs=66), dict(t='HẠT BÍ, HẠT ĐỖ', at=0, fs=64, mark='v', col='#2e7a3a'), dict(t='cất trong tro bếp', at=0, fs=58)], icons=[I('hu_giong', 470, 1180, 1.3)],
      say='Bên dưới là thóc giống vàng óng, lẫn hạt bí trắng dẹt và mấy nắm đỗ đen.'),
 dict(bg='nha_dem', cast=[C('me', 480, s=1.2, expr='sad', do='gay')], cams=[[1.0, 506, 384], [2.1, 480, 350]],
      say='Mẹ tôi thì thầm, hạt giống thầy con để lại, đói mấy u cũng không dám ăn.'),
 dict(bg='nha_dem', cast=[C('me', 480, s=1.1, expr='normal', do='gay', tay='chi')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Bà bảo, ăn hạt giống là ăn mất cả mùa sau.'),
 dict(bg='nha_dem', cast=[C('thi', 480, s=1.15, pose='ngoi', expr='sad')], cams=[[1.0, 506, 384], [2.0, 480, 360]],
      say='Thị nhìn chằm chằm vào nắm thóc, khẽ nuốt nước bọt.'),
 dict(bg='nha_dem', cast=[C('toi', 480, s=1.1, expr='sad')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Tôi hiểu, với người đang đói, nắm thóc ấy là cả một bữa cơm.'),
 dict(bg='nha_dem', cast=[C('toi', 300, expr='normal', tay='chi'), C('thi', 720, face=-1, pose='ngoi', expr='surprised')], cams=P2,
      say='Nhưng tôi đậy nắp lại, nói chắc nịch, cái này nhà mình không ăn.'),
 dict(bg='giay', lines=[dict(t='Hạt giống', at=0, fs=66), dict(t='LÀ VỐN', at=0, fs=84, mark='v', col='#a83a2a'), dict(t='ăn vốn là trắng tay', at=0, fs=56)], icons=[I('hu_giong', 470, 1180, 1.3)],
      say='Ở thời tôi, người ta gọi hạt giống là vốn, ăn vốn thì sang năm trắng tay.'),
 dict(bg='nha_dem', cast=[C('toi', 280, pose='cui', expr='normal')], icons=[I('hu_giong', 700, 740, 1.0)], cams=ZI,
      say='Có điều, hạt cất lâu năm chưa chắc hạt nào cũng còn sống.'),
 dict(bg='nha_dem', cast=[C('toi', 480, s=1.1, expr='happy', tay='chi')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Tôi bày cho cả nhà một cách thử rất đơn giản.'),
 dict(bg='giay', lines=[dict(t='Mười hạt bí', at=0, fs=66), dict(t='Ủ GIẺ ƯỚT', at=0, fs=74, mark='v', col='#2e7a3a'), dict(t='để cạnh bếp cho ấm', at=0, fs=56)], icons=[I('u_mam', 506, 1170, 1.5)],
      say='Đếm mười hạt bí, ủ trong miếng giẻ ướt, đặt cạnh bếp cho ấm.'),
 dict(bg='giay', lines=[dict(t='Nứt nanh 7 hạt', at=0, fs=64), dict(t='SỐNG 7 PHẦN', at=0, fs=72, mark='v', col='#2e7a3a'), dict(t='thì gieo dày hơn', at=0, fs=58)], icons=[I('u_mam', 506, 1170, 1.5)],
      say='Ba bốn ngày sau, mười hạt nứt nanh bảy hạt, là biết hạt còn sống chừng bảy phần.'),
 dict(bg='nha_dem', cast=[C('toi', 300, expr='normal', tay='chi'), C('me', 720, face=-1, pose='ngoi', expr='happy', do='gay')], cams=P2,
      say='Biết thế, lúc gieo mình rắc dày hơn một chút, không phí một hạt nào.'),
 dict(bg='nha_dem', cast=[C('me', 280, pose='cui', expr='happy', act=[[0, 'gat'], [1.1, 'gat']])], icons=[I('hu_giong', 700, 740, 1.0)], cams=ZI,
      say='Mẹ tôi gật gù, cẩn thận vùi hũ hạt giống trở lại dưới chân giường.'),
 dict(bg='xom_dem', cast=[C('toi', -300, to=440, mv=0.65, expr='normal')], nen=0,
      say='Đêm ấy, ba người nằm nghe tiếng gió lùa qua mái rạ thủng.'),
 dict(bg='nha', cast=[C('toi', 480, s=1.15, expr='happy', act=[[0.3, 'gat']])], cams=[[1.0, 506, 384], [2.0, 480, 360]],
      say='Sáng hôm sau, tôi thức dậy, thấy trong người êm ái lửng lơ.'),
 dict(bg='nha', cast=[C('toi', 480, s=1.1, expr='happy', pose='ngoi')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Cảm giác như vừa ở trong giấc mơ đi ra.'),
 dict(bg='nha', cast=[C('toi', 480, s=1.1, expr='surprised')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Nắng đã lên cao, rọi qua khe cửa vào tận đầu giường.'),
 dict(bg='xom', cast=[C('thi', 440, expr='normal', do='choi', act=[[0, 'gat'], [0.8, 'gat'], [1.6, 'gat']])], nen=1,
      say='Ngoài sân, tiếng chổi tre vang lên đều đều.'),
 dict(bg='xom', cast=[C('thi', 480, s=1.15, pose='cui', expr='happy', do='choi')], cams=[[1.0, 506, 384], [1.8, 480, 380]],
      say='Thị dậy từ lúc trời còn tối, đang cắm cúi quét sân.'),
 dict(bg='xom', cast=[C('me', 480, s=1.1, pose='cui', expr='happy', act=[[0, 'gat'], [1, 'gat']])], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Mẹ tôi lom khom ngoài vườn, nhổ từng búi cỏ dại.'),
 dict(bg='xom', cast=[C('toi', 280, expr='surprised')], icons=[I('quan_ao', 700, 720, 1.2)], cams=ZI,
      say='Mấy bộ quần áo rách vứt xó bấy lâu, nay được đem ra sân hong nắng.'),
 dict(bg='xom', cast=[C('toi', 280, expr='happy')], icons=[I('chum', 700, 740, 1.0)], cams=ZI,
      say='Hai cái ang nước dưới gốc ổi đã đầy ăm ắp.'),
 dict(bg='xom', cast=[C('toi', -300, to=420, mv=0.65, expr='happy')], nen=1,
      say='Đống rác ngay lối đi cũng đã được hót sạch.'),
 dict(bg='giay', lines=[dict(t='Trong truyện', at=0, fs=62), dict(t='THƯƠNG CÁI NHÀ', at=0, fs=68, mark='v', col='#2e7a3a'), dict(t='lạ lùng', at=0, fs=60)], icons=[I('chum', 506, 1200, 1.4)],
      say='Trong truyện, Tràng đứng giữa sân, bỗng thấy thương yêu gắn bó với cái nhà của mình lạ lùng.'),
 dict(bg='xom', cast=[C('toi', 480, s=1.15, expr='happy')], cams=[[1.0, 506, 384], [2.0, 480, 360]],
      say='Anh thấy mình nên người, thấy có bổn phận lo cho vợ con sau này.'),
 dict(bg='xom', cast=[C('toi', 480, s=1.1, expr='normal', tay='chi')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Đứng ở chỗ anh, tôi hiểu cảm giác ấy, và tôi muốn nó kéo dài thật lâu.'),
 dict(bg='xom', cast=[C('toi', 300, expr='happy'), C('me', 720, face=-1, expr='happy', act=[[0.3, 'gat']])], cams=P2,
      say='Mẹ tôi đi vào, khuôn mặt bủng beo bỗng rạng rỡ hẳn lên.'),
 dict(bg='xom', cast=[C('me', 280, expr='happy', tay='chi')], icons=[I('chuong_ga', 700, 760, 1.2)], cams=ZI,
      say='Bà bảo, khi nào có tiền, mua lấy đôi gà, làm cái chuồng ở đầu bếp.'),
 dict(bg='giay', lines=[dict(t='Bà cụ Tứ nói', at=0, fs=62), dict(t='CHUYỆN VUI', at=0, fs=76, mark='v', col='#2e7a3a'), dict(t='rồi sẽ có đàn gà', at=0, fs=58)], icons=[I('chuong_ga', 506, 1200, 1.5)],
      say='Ngoảnh đi ngoảnh lại, chẳng mấy mà có đàn gà cho mà xem.'),
 dict(bg='nha', cast=[C('thi', 280, pose='ngoi', expr='happy', do='bat')], icons=[I('banh_duc', 680, 740, 1.2)], cams=ZI,
      say='Bữa sáng, ba bát bánh đúc chia đều, ai cũng ăn chậm, nhai kỹ.'),
 dict(bg='ao', cast=[C('toi', -300, to=440, mv=0.65, expr='normal')], nen=0,
      say='Ăn xong, tôi vác dao ra bờ ao sau nhà phát cỏ.'),
 dict(bg='ao', cast=[C('thi', -300, to=420, mv=0.65, expr='normal', do='thung')], nen=0,
      say='Thị xách cái thúng con theo sau, trong có gói hạt rau muống.'),
 dict(bg='ao', cast=[C('toi', 480, s=1.1, pose='cui', expr='normal', act=[[0, 'gat'], [0.7, 'gat'], [1.4, 'gat']])], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Tôi cuốc đất mép ao, đập nhỏ từng hòn đất cho tơi.'),
 dict(bg='giay', lines=[dict(t='Hạt rau muống', at=0, fs=62), dict(t='NGÂM NƯỚC ẤM', at=0, fs=68, mark='v', col='#2e7a3a'), dict(t='từ tối hôm trước', at=0, fs=58)], icons=[I('bau', 506, 1190, 2.0)],
      say='Tối qua, tôi đã dặn thị ngâm hạt rau muống vào nước ấm.'),
 dict(bg='giay', lines=[dict(t='Vỏ hạt mềm ra', at=0, fs=62), dict(t='MỌC NHANH HƠN', at=0, fs=68, mark='v', col='#2e7a3a'), dict(t='phủ đất mỏng thôi', at=0, fs=58)], icons=[I('bau', 506, 1190, 2.0)],
      say='Ngâm vài tiếng cho vỏ hạt mềm ra, gieo xuống sẽ nảy mầm nhanh hơn.'),
 dict(bg='ao', cast=[C('thi', 480, s=1.1, pose='cui', expr='happy', act=[[0, 'gat'], [0.8, 'gat'], [1.6, 'gat']])], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Thị rắc hạt đều tay theo từng hàng, tôi phủ lên một lớp đất mỏng.'),
 dict(bg='ao', cast=[C('toi', 280, expr='normal', tay='chi')], icons=[I('rao', 700, 740, 1.4)], cams=ZI,
      say='Rồi tôi cắm một hàng cành tre khô quanh luống, cho gà vịt hàng xóm khỏi bới.'),
 dict(bg='ao', cast=[C('me', 480, s=1.1, pose='cui', expr='happy', act=[[0, 'gat'], [1, 'gat']])], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Mẹ tôi cầm gáo múc nước ao, tưới nhẹ lên luống từng gáo một.'),
 dict(bg='ao', cast=[C('toi', 480, s=1.1, expr='normal', tay='chi')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Nước ao để tưới rau thì được, còn nước uống vẫn phải đun sôi.'),
 dict(bg='xom', cast=[C('hx', 300, expr='smug', tay='chi'), C('toi', 720, face=-1, expr='normal')], cams=P2,
      say='Bà hàng xóm đi qua, ngó vào, cười bảo, đói đến nơi rồi còn trồng với tỉa.'),
 dict(bg='xom', cast=[C('hx', 300, expr='surprised'), C('toi', 720, face=-1, expr='happy', tay='chi')], cams=P2,
      say='Tôi chỉ cười, một tháng nữa, mời bà sang ăn rau muống luộc.'),
 dict(bg='nha', cast=[C('thi', 280, pose='ngoi', expr='normal')], icons=[I('u_mam', 690, 740, 1.0)], cams=ZI,
      say='Trưa ấy, thị đặt miếng giẻ ủ hạt bí vào ổ rơm cạnh bếp cho ấm.'),
 dict(bg='nha', cast=[C('thi', 480, s=1.15, expr='happy')], cams=[[1.0, 506, 384], [2.0, 480, 360]],
      say='Tôi thấy thị cười, cái cười hiền hậu, không còn chỏng lỏn như hôm ở cửa kho.'),
 dict(bg='nha', cast=[C('toi', 480, s=1.1, expr='sad')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Hóa ra người ta chỉ chua ngoa khi bụng đói và không còn ai để tin.'),
 dict(bg='xom', cast=[C('toi', 300, expr='normal'), C('me', 720, face=-1, expr='smug', tay='chi')], cams=P2,
      say='Chiều xuống, mẹ tôi bảo, nắm gạo hôm nay cứ để dành.'),
 dict(bg='xom', cast=[C('me', 480, s=1.15, expr='smug')], cams=[[1.0, 506, 384], [2.0, 480, 360]],
      say='Tối nay, u nấu món khác, món của nhà nghèo ngày đói.'),
 dict(bg='xom_dem', cast=[C('me', 280, pose='cui', expr='normal', act=[[0, 'gat'], [1, 'gat']])], icons=[I('noi_chao', 680, 740, 1.0)], cams=ZI,
      say='Bà bắc lên bếp một cái nồi đất, khói bốc lên, mùi vừa chát vừa khét.'),
 dict(bg='xom_dem', cast=[C('thi', 300, expr='surprised'), C('toi', 720, face=-1, expr='surprised')], cams=P2,
      say='Thị ngơ ngác nhìn, tôi cũng ngơ ngác nhìn.'),
 dict(bg='xom_dem', cast=[C('me', 480, s=1.15, expr='happy', act=[[0.2, 'gat'], [0.9, 'gat']])], cams=[[1.0, 506, 384], [2.0, 480, 360]],
      say='Mẹ tôi cười, gõ đôi đũa vào miệng nồi, bảo, chè khoán đây, ngon đáo để.'),
 dict(bg='xom_dem', cast=[C('toi', 280, expr='surprised')], icons=[I('noi_chao', 680, 740, 1.0)], cams=[[1.0, 506, 384], [1.5, 560, 400]],
      say='Tôi ghé mắt nhìn vào lòng nồi, và tôi sững người.'),
]
for s in S: s['type'] = 'vv'
NAMES = ['Tràng', 'bà cụ Tứ', 'Chí Phèo', 'Kim Lân', 'Liên Thiên', 'Ất Dậu', 'Liên đoàn']
def tts(x):
    for n in sorted(NAMES, key=len, reverse=True):
        x = re.sub(r'(?<!\[\[)(?<![\wÀ-ỹ])' + re.escape(n) + r'(?![\wÀ-ỹ])(?!\]\])', '[[' + n + ']]', x)
    return x
for s in S: s['tts'] = tts(s['say'])
sp = dict(style='vv', full=True, dao_dien=False, grade='none', format='vertical', title='Vợ nhặt', part='(Tập 3)', series='LIÊN THIÊN – XUYÊN KHÔNG', badge='TẬP 3/10',
          hook_text='Xuyên không thành anh Tràng', end_text='CÒN TIẾP', tts=True, speed=0.9, tag='lt-xkvn3', cast=CAST, shots=S,
          thumb=dict(text='Hũ hạt giống', hl='hạt giống', sub='Xuyên không – Vợ nhặt', badge='TẬP 3/10'))
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w'), ensure_ascii=False)
t = json.loads(json.dumps(sp)); t['tts'] = False
for s in t['shots']:
    n = [x for x in re.split(r'(?<=[.?!…])\s+', s['say']) if x]; d = 0.0; se = []
    for x in n: se.append(round(d, 2)); d += .3 * len(x.split()) + .35
    s['dur'] = d + .5; s['_sent'] = se
t['durs'] = [s['dur'] for s in t['shots']]
json.dump(t, open(os.path.join(OUT, 'dry.json'), 'w'), ensure_ascii=False)
print(len(S), 'canh', sum(len(s['say'].split()) for s in S), 'tu', round(sum(t['durs'])), 's')
