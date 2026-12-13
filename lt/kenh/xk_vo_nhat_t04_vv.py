"""LIÊN THIÊN – XUYÊN KHÔNG: Vợ nhặt, Tập 4/10 «Nồi chè khoán».
PHÓNG TÁC: soát cám mốc, rang cám lửa nhỏ, nấu loãng trộn rau má ngọn khoai, ăn vừa phải uống nước đun sôi, tính gạo bảy ngày kéo thành mười ngày,
xem giẻ ủ hạt bí, ngó luống rau muống, câu bà nói "có mày, u thấy cái nhà này còn sống được" là sáng tác.
Chi tiết truyện gốc (Kim Lân), mỗi chi tiết ≥ 2 nguồn (kiểm 14/12):
- bà cụ lật đật/lễ mễ bưng ra cái nồi khói bốc nghi ngút, cầm môi khuấy (hoatieu cảm nhận bữa cơm ngày đói; toplist 12 bài phân tích nồi cháo cám);
- bà gọi là "chè khoán", "ngon đáo để" (hoatieu bữa cơm ngày đói; toplist nồi cháo cám; luatduonggia cảm nhận bà cụ Tứ);
- thực chất là cháo cám (hoatieu; loigiaihay ý nghĩa nồi cháo cám; luatminhkhue phân tích nồi cháo cám);
- thị đón bát, hai con mắt tối lại, rồi điềm nhiên đưa vào miệng (hoatieu bữa cơm ngày đói; toplist nồi cháo cám bài 2–3);
- miếng cám đắng chát, nghẹn bứ trong cổ (loigiaihay phân tích vợ Tràng; toplist nồi cháo cám; vietjack tóm tắt mẫu 4 "chát bứ, nghẹn cổ");
- không ai nói, tránh nhìn mặt nhau, nỗi tủi hờn len vào (loigiaihay phân tích vợ Tràng; toplist nồi cháo cám "ăn mà không nhìn nhau");
- trong bữa, bà cụ toàn kể chuyện làm ăn vui vẻ (vietjack tóm tắt Vợ nhặt; hoatieu diễn biến tâm trạng bà cụ Tứ);
- sáng hôm sau tiếng trống thúc thuế dồn dập (vietjack tóm tắt; toplist soạn bài) – chỉ gợi ở cảnh kết, tập 5 kể tiếp.
ĐÃ BỎ: quạ, xác người (không tả); "xóm mình còn khối người không có cám mà ăn" (1 nguồn); Tràng "gợt một miếng", "mặt chun lại" (1 nguồn); bữa trong truyện là bữa sáng – phóng tác dời sang bữa tối.
Kiến thức hiện đại: cám gạo nhiều dầu, để lâu dễ ôi; cám mốc có thể có độc tố nấm mốc, đun sôi không hết → bỏ; rang khô lửa nhỏ cho bớt hôi, cất được lâu hơn;
nấu loãng, rắc từ từ khuấy cho khỏi vón, thêm rau thái nhỏ, chút muối; cám nhiều xơ → ăn vừa phải, ăn chậm, uống đủ nước đun sôi. Không nói cám chữa được đói/bệnh.
python3 xk_vo_nhat_t04_vv.py <thu_muc_ra> -> spec.json + dry.json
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
 dict(bg='nha_dem', cast=[C('me', 280, pose='cui', expr='happy')], icons=[I('hu_giong', 700, 740, 1.0)], cams=ZI,
      say='Tập trước, nhà tôi giữ được hũ hạt giống, rồi tối ấy mẹ tôi bắc lên một nồi chè khoán.'),
 dict(bg='xom_dem', cast=[C('toi', 280, expr='surprised')], icons=[I('noi_cam', 690, 740, 1.0)], cams=ZI,
      say='Trong lòng nồi, một thứ bột nâu xám sền sệt đang sủi lăn tăn.'),
 dict(bg='xom_dem', cast=[C('toi', 480, s=1.1, expr='sad')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Không phải chè, đó là cám, thứ cám người ta vẫn đổ cho lợn ăn.'),
 dict(bg='nha_dem', cast=[C('me', -300, to=300, mv=0.6, expr='happy'), C('thi', 760, face=-1, pose='ngoi', expr='normal')], nen=0,
      say='Mẹ tôi lễ mễ bưng nồi vào, đặt xuống cạnh mẹt, tay cầm cái môi khuấy khuấy.'),
 dict(bg='nha_dem', cast=[C('me', 280, pose='ngoi', expr='happy', act=[[0.2, 'gat'], [0.9, 'gat']])], icons=[I('noi_cam', 690, 740, 1.0)], cams=ZI,
      say='Bà múc ra một bát, cười, bảo, chè khoán đây, ngon đáo để cơ.'),
 dict(bg='nha_dem', cast=[C('me', 480, s=1.2, expr='sad', do='gay')], cams=[[1.0, 506, 384], [2.1, 480, 350]],
      say='Bà cười, mà đôi mắt kèm nhèm cứ chớp chớp liên hồi.'),
 dict(bg='nha_dem', cast=[C('thi', 480, s=1.15, pose='ngoi', expr='sad', do='bat')], cams=[[1.0, 506, 384], [2.0, 480, 360]],
      say='Thị đón lấy cái bát, hai con mắt bỗng tối lại.'),
 dict(bg='nha_dem', cast=[C('thi', 480, s=1.1, pose='ngoi', expr='normal', do='bat', act=[[0.4, 'gat']])], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Rồi thị điềm nhiên đưa vào miệng, không nói một lời.'),
 dict(bg='nha_dem', cast=[C('toi', 480, s=1.1, pose='ngoi', expr='normal', do='bat')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Tôi cũng múc một miếng ăn thử.'),
 dict(bg='giay', lines=[dict(t='Miếng cám', at=0, fs=66), dict(t='ĐẮNG CHÁT', at=0, fs=80, mark='v', col='#a83a2a'), dict(t='nghẹn bứ trong cổ', at=0, fs=58)], icons=[I('noi_cam', 470, 1200, 1.2)],
      say='Miếng cám vừa vào đã đắng chát, nghẹn bứ ngay trong cổ.'),
 dict(bg='nha_dem', cast=[C('thi', 300, pose='ngoi', expr='sad'), C('toi', 720, face=-1, pose='ngoi', expr='sad')], cams=P2,
      say='Cả nhà bỗng im bặt, ai cũng cúi đầu, tránh nhìn mặt nhau.'),
 dict(bg='nha_dem', cast=[C('me', 480, s=1.1, pose='ngoi', expr='sad')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Một nỗi tủi hờn len vào giữa bữa ăn đầu tiên có con dâu.'),
 dict(bg='nha_dem', cast=[C('toi', 480, s=1.15, pose='ngoi', expr='sad')], cams=[[1.0, 506, 384], [2.0, 480, 360]],
      say='Tôi biết, nếu bây giờ tôi nhăn mặt, mẹ tôi sẽ còn khổ hơn.'),
 dict(bg='nha_dem', cast=[C('toi', 300, expr='happy', tay='chi'), C('me', 720, face=-1, pose='ngoi', expr='surprised')], cams=P2,
      say='Nên tôi cố nuốt cho trôi, đặt bát xuống, nói thật to, ấm bụng lắm, u ạ.'),
 dict(bg='nha_dem', cast=[C('me', 480, s=1.1, pose='ngoi', expr='happy', tay='chi')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Mẹ tôi cười, rồi kể toàn chuyện làm ăn, chuyện đôi gà, chuyện mùa sau.'),
 dict(bg='nha_dem', cast=[C('toi', 480, s=1.1, pose='ngoi', expr='sad')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Nhưng tôi để ý, bát của bà chỉ lưng lửng, còn bát của thị đầy nhất.'),
 dict(bg='xom_dem', cast=[C('toi', -300, to=300, mv=0.6, expr='normal')], icons=[I('thung_con', 700, 740, 1.3)], nen=0,
      say='Ăn xong, tôi bê thúng cám ra sân, soi dưới ngọn đèn dầu.'),
 dict(bg='xom_dem', cast=[C('toi', 280, pose='cui', expr='normal')], icons=[I('thung_con', 700, 740, 1.3)], cams=ZI,
      say='Cám mẹ tôi để dành từ lâu, ngửi đã hơi hôi dầu.'),
 dict(bg='giay', lines=[dict(t='Cám gạo', at=0, fs=66), dict(t='NHIỀU DẦU', at=0, fs=80, mark='v', col='#a83a2a'), dict(t='để lâu dễ bị ôi', at=0, fs=58)], icons=[I('thung_con', 506, 1110, 2.2)],
      say='Ở thời tôi, người ta biết cám gạo có nhiều dầu, để lâu rất dễ bị ôi.'),
 dict(bg='giay', lines=[dict(t='Cám đã mốc', at=0, fs=66), dict(t='BỎ NGAY', at=0, fs=84, mark='v', col='#a83a2a'), dict(t='đun sôi không hết độc', at=0, fs=54)], icons=[I('cam_moc', 506, 1180, 1.8)],
      say='Còn cám đã mốc xanh, mốc đen thì nhất định phải bỏ.'),
 dict(bg='xom_dem', cast=[C('toi', 480, s=1.1, expr='normal', tay='chi')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Vì mốc sinh ra chất độc, đun sôi cũng không hết.'),
 dict(bg='xom_dem', cast=[C('toi', 480, s=1.1, pose='cui', expr='happy', act=[[0, 'gat'], [0.9, 'gat']])], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Tôi bới từng lớp trong thúng, may mà chưa thấy đốm mốc nào.'),
 dict(bg='xom', cast=[C('toi', 300, expr='normal', tay='chi'), C('me', 720, face=-1, expr='surprised', do='gay')], cams=P2,
      say='Sáng hôm sau, tôi xin mẹ cho tôi nấu thử một nồi chè khoán của riêng tôi.'),
 dict(bg='xom', cast=[C('toi', 480, s=1.1, pose='cui', expr='normal', act=[[0, 'gat'], [0.7, 'gat'], [1.4, 'gat']])], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Tôi đổ cám ra cái sàng, sàng đi sàng lại, bỏ hết trấu vụn và sạn nhỏ.'),
 dict(bg='xom', cast=[C('toi', 280, pose='cui', expr='normal')], icons=[I('rang_cam', 690, 740, 1.1)], cams=ZI,
      say='Rồi bắc chảo đất lên bếp, rang cám với lửa thật nhỏ.'),
 dict(bg='xom', cast=[C('toi', 280, pose='cui', expr='normal', act=[[0, 'gat'], [0.6, 'gat'], [1.2, 'gat']])], icons=[I('rang_cam', 690, 740, 1.1)], cams=ZI,
      say='Tay tôi đảo đều, không dám ngừng, sợ cám cháy khét.'),
 dict(bg='giay', lines=[dict(t='Rang lửa nhỏ', at=0, fs=66), dict(t='VÀNG NÂU', at=0, fs=80, mark='v', col='#2e7a3a'), dict(t='thơm như bỏng gạo', at=0, fs=58)], icons=[I('rang_cam', 506, 1190, 1.5)],
      say='Chừng một khắc sau, cám ngả sang màu vàng nâu, thơm như mùi bỏng gạo.'),
 dict(bg='giay', lines=[dict(t='Rang khô rồi', at=0, fs=66), dict(t='BỚT HÔI', at=0, fs=84, mark='v', col='#2e7a3a'), dict(t='cất được lâu hơn', at=0, fs=58)], icons=[I('rang_cam', 506, 1190, 1.5)],
      say='Rang khô thế này, cám bớt mùi hôi dầu, lại cất được lâu hơn.'),
 dict(bg='xom', cast=[C('thi', -300, to=300, mv=0.6, expr='happy', do='ro'), C('toi', 760, face=-1, pose='cui', expr='normal')], nen=1,
      say='Thị đi vào, mang theo nắm rau má với mấy ngọn khoai lang mót được ngoài bờ.'),
 dict(bg='xom', cast=[C('thi', 480, s=1.1, pose='cui', expr='normal', act=[[0, 'gat'], [0.5, 'gat'], [1.0, 'gat'], [1.5, 'gat']])], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Tôi bảo thị thái thật nhỏ, rau càng nhỏ thì cháo càng dễ nuốt.'),
 dict(bg='xom', cast=[C('toi', 280, pose='cui', expr='normal', act=[[0, 'gat'], [0.5, 'gat'], [1.0, 'gat']])], icons=[I('noi_chao', 690, 740, 1.0)], cams=ZI,
      say='Nồi nước sôi, tôi rắc cám vào từng nắm, tay kia khuấy liên hồi cho khỏi vón cục.'),
 dict(bg='xom', cast=[C('toi', 280, expr='normal', tay='chi')], icons=[I('noi_chao', 690, 740, 1.0)], cams=ZI,
      say='Nấu loãng hơn hẳn nồi tối qua, rồi mới thả rau vào, thêm một nhúm muối.'),
 dict(bg='xom', cast=[C('me', 480, s=1.15, expr='smug', do='gay', act=[[0.3, 'gat']])], cams=[[1.0, 506, 384], [2.0, 480, 360]],
      say='Mẹ tôi chống gậy đứng xem, miệng cứ lẩm bẩm, thằng này lắm trò.'),
 dict(bg='nha', cast=[C('toi', 300, expr='happy', do='bat'), C('me', 720, face=-1, pose='ngoi', expr='normal')], cams=P2,
      say='Bát đầu tiên, tôi múc đầy, hai tay bưng lên mời mẹ.'),
 dict(bg='nha', cast=[C('me', 480, s=1.15, pose='ngoi', expr='surprised', do='bat')], cams=[[1.0, 506, 384], [2.0, 480, 360]],
      say='Bà thổi phù phù, húp một ngụm, rồi ngồi lặng đi một lúc.'),
 dict(bg='nha', cast=[C('me', 480, s=1.1, pose='ngoi', expr='happy', do='bat')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Bà bảo, cám mà thơm thế này thì u chưa được ăn bao giờ.'),
 dict(bg='nha', cast=[C('thi', 480, s=1.15, pose='ngoi', expr='happy', do='bat')], cams=[[1.0, 506, 384], [2.0, 480, 360]],
      say='Thị húp một hơi, rồi ngẩng lên cười, lần này không phải cố nuốt nữa.'),
 dict(bg='giay', lines=[dict(t='Cám nhiều xơ', at=0, fs=66), dict(t='ĂN VỪA PHẢI', at=0, fs=72, mark='v', col='#2e7a3a'), dict(t='uống đủ nước sôi', at=0, fs=58)], icons=[I('chum', 506, 1200, 1.4)],
      say='Tôi dặn cả nhà, cám nhiều xơ, ăn một bát vừa phải, ăn chậm.'),
 dict(bg='nha', cast=[C('toi', 280, expr='normal', tay='chi')], icons=[I('chum', 700, 740, 1.0)], cams=ZI,
      say='Uống thêm nước đun sôi để nguội, kẻo đầy bụng.'),
 dict(bg='nha', cast=[C('toi', 480, s=1.1, expr='sad')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Cám vẫn chỉ là cám, không thay được gạo, cũng chẳng làm cái đói biến mất.'),
 dict(bg='nha', cast=[C('toi', 480, s=1.1, expr='normal', tay='chi')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Nhưng nấu cho đúng, nó giúp nhà tôi giữ được nắm gạo, giữ được hũ hạt giống.'),
 dict(bg='giay', lines=[dict(t='Mỗi ngày 1 bữa cám', at=0, fs=58), dict(t='7 NẮM GẠO', at=0, fs=76, mark='v', col='#2e7a3a'), dict(t='kéo thành 10 ngày', at=0, fs=58)], icons=[I('chia_gao', 506, 1170, 1.4)],
      say='Tôi bấm đốt ngón tay, mỗi ngày thay một bữa bằng cám, bảy nắm gạo sẽ kéo được mười ngày.'),
 dict(bg='nha', cast=[C('thi', 280, pose='ngoi', expr='normal')], icons=[I('u_mam', 690, 740, 1.0)], cams=ZI,
      say='Trưa ấy, thị mở miếng giẻ ủ hạt bí cạnh bếp ra xem.'),
 dict(bg='nha', cast=[C('thi', 480, s=1.1, pose='ngoi', expr='normal')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Chưa hạt nào nứt nanh, hạt nào cũng mới chỉ căng mọng lên.'),
 dict(bg='nha', cast=[C('thi', 480, s=1.1, pose='ngoi', expr='happy', act=[[0.4, 'gat']])], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Thị khẽ gói lại, đặt vào ổ rơm, bảo, để mai lại xem.'),
 dict(bg='ao', cast=[C('toi', -300, to=440, mv=0.65, expr='normal')], nen=0,
      say='Chiều xuống, tôi ra bờ ao, ngó luống rau muống mới gieo.'),
 dict(bg='ao', cast=[C('toi', 280, expr='happy')], icons=[I('rao', 700, 740, 1.4)], cams=ZI,
      say='Đất còn ẩm, hàng cành tre vẫn đứng nguyên, chưa con gà nào lọt vào bới.'),
 dict(bg='ao', cast=[C('toi', 300, expr='normal'), C('me', 720, face=-1, expr='normal', do='gay')], cams=P2,
      say='Mẹ tôi ra theo, đứng cạnh tôi rất lâu, không nói gì.'),
 dict(bg='ao', cast=[C('me', 480, s=1.15, expr='happy', do='gay')], cams=[[1.0, 506, 384], [2.0, 480, 360]],
      say='Rồi bà bảo, có mày, u thấy cái nhà này còn sống được.'),
 dict(bg='ao', cast=[C('toi', 480, s=1.1, expr='sad')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Tôi quay đi, giả vờ nhìn ra mặt ao, mà mắt cứ cay cay.'),
 dict(bg='nha', cast=[C('thi', 300, pose='ngoi', expr='normal', do='bat'), C('me', 720, face=-1, pose='ngoi', expr='normal')], cams=P2,
      say='Sáng hôm sau, cả nhà đang ăn thì ngoài đình vang lên tiếng trống.'),
 dict(bg='xom', cast=[C('toi', 480, s=1.15, expr='scared')], cams=[[1.0, 506, 384], [2.0, 480, 360]],
      say='Tiếng trống dồn dập, từng hồi, từng hồi, nghe mà thắt cả ruột.'),
 dict(bg='nha', cast=[C('thi', 300, pose='ngoi', expr='scared'), C('toi', 720, face=-1, expr='surprised', act=[[0, 'run']])], cams=P2,
      say='Thị buông đũa, mẹ tôi tái mặt, còn tôi thì đứng bật dậy.'),
]
for s in S: s['type'] = 'vv'
NAMES = ['Tràng', 'bà cụ Tứ', 'Chí Phèo', 'Kim Lân', 'Liên Thiên', 'Ất Dậu', 'Liên đoàn']
def tts(x):
    for n in sorted(NAMES, key=len, reverse=True):
        x = re.sub(r'(?<!\[\[)(?<![\wÀ-ỹ])' + re.escape(n) + r'(?![\wÀ-ỹ])(?!\]\])', '[[' + n + ']]', x)
    return x
for s in S: s['tts'] = tts(s['say'])
sp = dict(style='vv', full=True, dao_dien=False, grade='none', format='vertical', title='Vợ nhặt', part='(Tập 4)', series='LIÊN THIÊN – XUYÊN KHÔNG', badge='TẬP 4/10',
          hook_text='Xuyên không thành anh Tràng', end_text='CÒN TIẾP', tts=True, speed=0.9, tag='lt-xkvn4', cast=CAST, shots=S,
          thumb=dict(text='Nồi chè khoán', hl='chè khoán', sub='Xuyên không – Vợ nhặt', badge='TẬP 4/10'))
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w'), ensure_ascii=False)
t = json.loads(json.dumps(sp)); t['tts'] = False
for s in t['shots']:
    n = [x for x in re.split(r'(?<=[.?!…])\s+', s['say']) if x]; d = 0.0; se = []
    for x in n: se.append(round(d, 2)); d += .3 * len(x.split()) + .35
    s['dur'] = d + .5; s['_sent'] = se
t['durs'] = [s['dur'] for s in t['shots']]
json.dump(t, open(os.path.join(OUT, 'dry.json'), 'w'), ensure_ascii=False)
print(len(S), 'canh', sum(len(s['say'].split()) for s in S), 'tu', round(sum(t['durs'])), 's')
