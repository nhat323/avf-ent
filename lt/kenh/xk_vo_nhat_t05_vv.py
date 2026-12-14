"""LIÊN THIÊN – XUYÊN KHÔNG: Vợ nhặt, Tập 5/10 «Tiếng trống thúc thuế».
PHÓNG TÁC: tôi ra đình nghe lệnh, ông mõ, ông lão than lúa; mẹ định bán hũ hạt giống nộp thuế và tôi giữ lại; hạt bí nứt nanh đem gieo hố trộn tro rơm mục,
dựng rào đổ làm giàn; cắm hom khoai lang; rau muống nhú mầm; chia hom cho bà hàng xóm; vẽ ba việc lên vách; thị đan rổ (kết) là sáng tác.
Chi tiết truyện gốc (Kim Lân), mỗi chi tiết ≥ 2 nguồn (kiểm 14/12 lượt 10:23):
- ngoài đình bỗng dội lên một hồi trống dồn dập, vội vã (tuyensinh247 bài tập 643465 trích đoạn; medialib.qlgd.edu.vn bản Vợ nhặt isach; letrandieuthu phân tích Vợ nhặt);
- người con dâu khẽ thở dài, nói lí nhí "Trống gì đấy, u nhỉ?" (tuyensinh247; scribd Vợ nhặt Ngữ văn 11; quoc.name.vn phân tích vợ Tràng "khẽ thở dài");
- bà: trống thúc thuế, đằng thì nó bắt giồng đay, đằng thì nó bắt đóng thuế; giời đất này không chắc đã sống qua được đâu các con ạ (medialib; letrandieuthu; tusach.vn văn bản Vợ nhặt);
- bà lão ngoảnh vội ra ngoài, không dám để con dâu nhìn thấy bà khóc (medialib; tuyensinh247; scribd);
- thị lẩm bẩm "Ở đây vẫn phải đóng thuế cơ à?" (tuyensinh247; letrandieuthu; tusach);
- bối cảnh: Nhật bắt nông dân phá lúa trồng đay, Pháp tăng thuế vơ vét thóc gạo (studocu tóm tắt Vợ nhặt; studocu đoạn 6 phân tích kết thúc truyện; vietjack tóm tắt hoàn cảnh sáng tác).
ĐÃ BỎ: đàn quạ, mây đen (luật không tả quạ); chuyện Thái Nguyên, Bắc Giang phá kho thóc, lá cờ đỏ – để tập sau; mức thuế/con số cụ thể (không có nguồn).
Kiến thức hiện đại: ủ hạt nứt nanh rồi gieo, đặt rễ chúc xuống; tỉ lệ nảy mầm 7/10 thì gieo dày hơn; tro bếp + rơm mục làm đất tơi; hom khoai lang ~3 đốt cắm chéo vùi 2 đốt;
rau muống gieo vài ngày nhú mầm. Không hứa năng suất.
python3 xk_vo_nhat_t05_vv.py <thu_muc_ra> -> spec.json + dry.json
"""
import json, os, re, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
CAST = {
    'toi': dict(tag='TRÀNG (TÔI)', toc='ngan', mat='rau', da='#b8865a', ao='#5a4a3a', quan='#3a3028'),
    'thi': dict(tag='THỊ', toc='mai', ao='#7a6a62', dai=True, quan='#3e3a34'),
    'me': dict(tag='BÀ CỤ TỨ', toc='bac', ao='#4a4a52', quan='#3e3a34', dai=True),
    'hx': dict(tag='HÀNG XÓM', toc='khan', ao='#6a5a4a', quan='#cfc4ac'),
    'mo': dict(tag='ÔNG MÕ', toc='khan', mat='ria', ao='#3a3a4a', quan='#cfc4ac'),
    'ong': dict(tag='ÔNG LÃO', toc='bac', mat='rau', ao='#6a5a42', quan='#cfc4ac'),
}
C = lambda c, x, **k: dict(c=c, x=x, **k)
I = lambda k, x, y=700, s=1.0, **kw: dict(k=k, x=x, y=y, s=s, **kw)
P2 = [[1.0, 506, 384]]
Z1 = [[1.0, 506, 384], [1.25, 506, 430]]
ZI = [[1.25, 506, 430]]
S = [
 dict(bg='nha', cast=[C('toi', 506, s=1.15, expr='surprised', act=[[0, 'run']])], cams=[[1.0, 506, 384], [2.2, 506, 330]],
      say='Tôi là người xuyên không vào thân anh Tràng.'),
 dict(bg='nha', cast=[C('toi', 280, pose='ngoi', expr='happy', do='bat')], icons=[I('noi_cam', 690, 740, 1.0)], cams=ZI,
      say='Tập trước, tôi nấu được nồi cháo cám dễ nuốt, thì sáng nay ngoài đình bỗng nổi trống.'),
 dict(bg='dinh_lang', icons=[I('trong_dinh', 506, 760, 1.3)], cams=[[1.0, 506, 384], [1.5, 506, 420]],
      say='Tiếng trống dồn dập, vội vã, dội qua từng mái rạ của xóm ngụ cư.'),
 dict(bg='nha', cast=[C('thi', 480, s=1.15, pose='ngoi', expr='scared')], cams=[[1.0, 506, 384], [2.0, 480, 360]],
      say='Thị khẽ thở dài, hỏi lí nhí trong miệng, trống gì đấy, u nhỉ?'),
 dict(bg='nha', cast=[C('me', 480, s=1.15, pose='ngoi', expr='sad')], cams=[[1.0, 506, 384], [2.0, 480, 360]],
      say='Mẹ tôi lặng đi một lúc, rồi bảo, trống thúc thuế đấy.'),
 dict(bg='giay', lines=[dict(t='Đằng thì bắt', at=0, fs=62), dict(t='TRỒNG ĐAY', at=0, fs=80, mark='v', col='#a83a2a'), dict(t='đằng thì bắt đóng thuế', at=0, fs=52)], icons=[I('ruong_day', 506, 1230, 1.4)],
      say='Đằng thì nó bắt trồng đay, đằng thì nó bắt đóng thuế.'),
 dict(bg='nha', cast=[C('me', 480, s=1.1, pose='ngoi', expr='sad')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Bà thở dài, giời đất này, không chắc đã sống qua được đâu các con ạ.'),
 dict(bg='nha', cast=[C('me', 506, to=820, mv=0.6, expr='sad', do='gay'), C('thi', 260, pose='ngoi', expr='sad')], nen=0,
      say='Nói xong, bà ngoảnh vội ra ngoài, không dám để con dâu thấy bà khóc.'),
 dict(bg='nha', cast=[C('thi', 480, s=1.1, pose='ngoi', expr='surprised')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Thị lẩm bẩm, ở đây vẫn phải đóng thuế cơ à?'),
 dict(bg='nha', cast=[C('toi', 300, expr='normal', tay='chi'), C('thi', 720, face=-1, pose='ngoi', expr='scared')], cams=P2,
      say='Tôi bảo thị ngồi yên ở nhà, để tôi ra đình xem sao.'),
 dict(bg='xom', cast=[C('toi', -300, to=440, mv=0.6, expr='scared', act=[[0, 'run']])], nen=1,
      say='Tôi chạy dọc con đường đất, qua mấy nóc nhà tranh im lìm.'),
 dict(bg='dinh_lang', cast=[C('toi', 280, expr='scared')], nen=1, icons=[I('trong_dinh', 720, 760, 1.0)], cams=ZI,
      say='Trước sân đình, người đứng chật, ai cũng gầy rộc, đi lại dật dờ.'),
 dict(bg='dinh_lang', cast=[C('mo', 280, expr='angry', act=[[0, 'gat'], [0.5, 'gat'], [1.0, 'gat']])], icons=[I('trong_dinh', 720, 760, 1.0)], cams=ZI,
      say='Ông mõ gõ thêm mấy tiếng, rồi đọc to cái lệnh trên tỉnh đưa về.'),
 dict(bg='dinh_lang', cast=[C('mo', 480, s=1.15, expr='angry', do='giay')], cams=[[1.0, 506, 384], [2.0, 480, 360]],
      say='Ruộng nào đang cấy lúa thì phải nhổ bớt đi mà trồng đay.'),
 dict(bg='dinh_lang', cast=[C('mo', 480, s=1.1, expr='angry', do='giay', tay='chi')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Còn thuế thân của đàn ông trong làng, cứ đúng hạn mà nộp.'),
 dict(bg='dinh_lang', cast=[C('ong', 300, expr='sad'), C('toi', 720, face=-1, expr='sad')], cams=P2,
      say='Một ông lão đứng cạnh tôi run run, lúa đang thì con gái, nhổ đi thì lấy gì mà ăn.'),
 dict(bg='dong', cast=[C('ong', 280, pose='cui', expr='sad')], icons=[I('ruong_day', 700, 760, 1.1)], cams=ZI,
      say='Ở thời tôi, sách sử có ghi, năm ấy Nhật bắt dân nhổ lúa đi để trồng đay.'),
 dict(bg='giay', lines=[dict(t='Nhổ lúa trồng đay', at=0, fs=62), dict(t='GẠO CÀNG HIẾM', at=0, fs=70, mark='v', col='#a83a2a'), dict(t='cái đói càng to', at=0, fs=58)], icons=[I('ruong_day', 506, 1230, 1.4)],
      say='Đay để lấy sợi phục vụ chiến tranh, còn lúa mất thì gạo càng hiếm, cái đói càng to.'),
 dict(bg='xom', cast=[C('toi', 480, s=1.1, expr='sad')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Nhà tôi là dân ngụ cư, chẳng có thửa ruộng nào mà nhổ.'),
 dict(bg='xom', cast=[C('toi', 480, s=1.15, expr='scared')], cams=[[1.0, 506, 384], [2.0, 480, 360]],
      say='Nhưng cái thuế thân thì vẫn treo trên đầu tôi như một hòn đá.'),
 dict(bg='nha', cast=[C('me', 280, pose='cui', expr='sad')], icons=[I('hu_giong', 700, 740, 1.0)], cams=ZI,
      say='Về đến nhà, tôi thấy mẹ đang lần ra góc vách, bới đất dưới chân giường.'),
 dict(bg='nha', cast=[C('me', 480, s=1.1, pose='cui', expr='sad', tay='chi')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Bà bảo, hay đem hũ thóc giống đi bán, lấy tiền nộp thuế cho con.'),
 dict(bg='nha', cast=[C('toi', 300, expr='surprised', act=[[0, 'run']]), C('me', 720, face=-1, pose='cui', expr='sad')], cams=P2,
      say='Tôi vội chạy lại, giữ lấy tay bà.'),
 dict(bg='nha', cast=[C('toi', 480, s=1.15, expr='sad', tay='chi')], cams=[[1.0, 506, 384], [2.0, 480, 360]],
      say='Tôi bảo, u ơi, bán hạt giống là bán luôn cả mùa sau.'),
 dict(bg='nha', cast=[C('toi', 480, s=1.1, expr='normal', tay='chi')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Thuế thì con đi làm thuê mà trả, còn hũ này nhà mình không đụng tới.'),
 dict(bg='nha', cast=[C('me', 280, pose='cui', expr='normal', act=[[0.6, 'gat'], [1.2, 'gat']])], icons=[I('hu_giong', 700, 740, 1.0)], cams=ZI,
      say='Bà nhìn tôi rất lâu, rồi lấp đất lại, nện cho thật phẳng.'),
 dict(bg='nha', cast=[C('thi', 480, s=1.1, expr='happy')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Thị đứng sau lưng, khẽ thở phào, tay vẫn nắm chặt vạt áo.'),
 dict(bg='nha', cast=[C('thi', 300, pose='ngoi', expr='happy', tay='chi'), C('toi', 720, face=-1, expr='surprised')], cams=P2,
      say='Thị kéo áo tôi, chỉ vào miếng giẻ ủ hạt bí cạnh bếp.'),
 dict(bg='nha', cast=[C('thi', 280, pose='ngoi', expr='happy')], icons=[I('u_mam', 690, 740, 1.0)], cams=ZI,
      say='Mở ra, bảy hạt đã nứt nanh, nhú một chấm rễ trắng như đầu tăm.'),
 dict(bg='giay', lines=[dict(t='Ủ 10 hạt', at=0, fs=66), dict(t='7 HẠT NỨT NANH', at=0, fs=68, mark='v', col='#2e7a3a'), dict(t='gieo dày hơn một chút', at=0, fs=52)], icons=[I('u_mam', 506, 1170, 1.5)],
      say='Đúng như tôi tính, mười hạt nảy được bảy, nghĩa là phải gieo dày hơn một chút.'),
 dict(bg='xom', cast=[C('toi', 480, s=1.1, expr='normal', tay='chi')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Lệnh trên nhắm vào ruộng lúa, còn góc vườn, bờ ao vẫn là của nhà tôi.'),
 dict(bg='xom', cast=[C('toi', 480, s=1.15, expr='happy', tay='chi')], cams=[[1.0, 506, 384], [2.0, 480, 360]],
      say='Phải trồng ngay những thứ ngắn ngày, mau có cái ăn.'),
 dict(bg='xom', cast=[C('toi', 480, s=1.1, pose='cui', expr='normal', act=[[0, 'gat'], [0.6, 'gat'], [1.2, 'gat']])], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Tôi vác cuốc, xới một góc vườn sát chỗ rào tre đổ.'),
 dict(bg='giay', lines=[dict(t='Mỗi hố bí', at=0, fs=66), dict(t='TRO + RƠM MỤC', at=0, fs=70, mark='v', col='#2e7a3a'), dict(t='cho đất tơi xốp', at=0, fs=58)], icons=[I('ho_bi', 506, 1220, 1.3)],
      say='Đào sáu cái hố, hố nào cũng trộn một vốc tro bếp với rơm mục cho đất tơi.'),
 dict(bg='xom', cast=[C('thi', 280, pose='cui', expr='normal')], icons=[I('ho_bi', 720, 760, 1.0)], cams=ZI,
      say='Thị đặt từng hạt bí xuống hố, cái rễ trắng chúc xuống đất.'),
 dict(bg='xom', cast=[C('thi', 280, pose='cui', expr='happy', act=[[0.3, 'gat'], [0.9, 'gat']])], icons=[I('ho_bi', 720, 760, 1.0)], cams=ZI,
      say='Phủ một lớp đất mỏng, rồi tưới bằng nước múc dưới ao.'),
 dict(bg='xom', cast=[C('toi', 280, expr='happy', act=[[0, 'gat'], [0.8, 'gat']])], icons=[I('rao', 700, 740, 1.5)], cams=ZI,
      say='Hàng rào đổ, tôi dựng lại làm giàn, sau này dây bí bò lên.'),
 dict(bg='xom', cast=[C('me', -300, to=300, mv=0.6, expr='happy', do='ro'), C('toi', 760, face=-1, expr='normal')], nen=1,
      say='Mẹ tôi sang hàng xóm, xin về được một ôm dây khoai lang.'),
 dict(bg='xom', cast=[C('toi', 280, pose='cui', expr='normal', act=[[0, 'gat'], [0.6, 'gat'], [1.2, 'gat']])], icons=[I('hom_khoai', 700, 760, 1.1)], cams=ZI,
      say='Tôi cắt mỗi hom chừng ba đốt lá, cắm chéo, vùi hai đốt xuống đất.'),
 dict(bg='giay', lines=[dict(t='Hom khoai lang', at=0, fs=66), dict(t='CẮM CHÉO', at=0, fs=80, mark='v', col='#2e7a3a'), dict(t='vài tuần hái ngọn', at=0, fs=58)], icons=[I('hom_khoai', 506, 1220, 1.4)],
      say='Chừng nửa tháng là hom bén rễ, ít tuần sau đã hái được ngọn non mà luộc.'),
 dict(bg='ao', cast=[C('toi', -300, to=440, mv=0.65, expr='happy')], nen=0,
      say='Ra bờ ao, luống rau muống gieo hôm trước đã lấm tấm nhú mầm xanh.'),
 dict(bg='ao', cast=[C('toi', 480, s=1.1, pose='cui', expr='happy', act=[[0.3, 'gat'], [0.9, 'gat']])], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Tôi ngồi xổm xuống đếm, được hơn chục mầm, mầm nào cũng còn cong như lưỡi câu.'),
 dict(bg='ao', cast=[C('hx', 300, expr='surprised'), C('toi', 720, face=-1, expr='happy')], cams=P2,
      say='Bà hàng xóm hôm nọ trêu tôi, nay đứng bên rào ngó sang mãi.'),
 dict(bg='ao', cast=[C('toi', 280, expr='happy', tay='chi')], icons=[I('hom_khoai', 700, 760, 1.1)], cams=ZI,
      say='Tôi chia cho bà mấy hom khoai, dặn cách cắm cho chóng bén.'),
 dict(bg='ao', cast=[C('hx', 480, s=1.15, expr='happy')], cams=[[1.0, 506, 384], [2.0, 480, 360]],
      say='Bà cầm hom khoai, bảo, nhà anh Tràng làm thế nào, tôi làm theo thế.'),
 dict(bg='nha_dem', cast=[C('toi', 480, s=1.1, expr='normal', tay='chi')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Tối ấy, tôi lấy than, vẽ lên vách ba việc phải làm.'),
 dict(bg='giay', lines=[dict(t='1. Giữ hạt giống', at=0, fs=60), dict(t='2. Trồng rau ngắn ngày', at=0.8, fs=54), dict(t='3. KIẾM TIỀN THUẾ', at=1.6, fs=60, mark='v', col='#a83a2a')],
      say='Giữ hạt giống, trồng rau ngắn ngày, và kiếm cho ra tiền đóng thuế.'),
 dict(bg='nha_dem', cast=[C('toi', 480, s=1.15, expr='sad')], cams=[[1.0, 506, 384], [2.0, 480, 360]],
      say='Hai việc đầu đã xong, việc thứ ba thì tôi chưa biết bắt đầu từ đâu.'),
 dict(bg='nha_dem', cast=[C('toi', 480, s=1.1, pose='ngoi', expr='sad')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Mấy hôm nay, kho thóc trên tỉnh chẳng thuê ai kéo xe nữa.'),
 dict(bg='nha_dem', cast=[C('toi', 480, s=1.1, pose='ngoi', expr='sad')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Tôi ngồi bên ngọn đèn dầu, tiếng trống phía đình vẫn còn văng vẳng.'),
 dict(bg='nha_dem', cast=[C('thi', 300, pose='ngoi', expr='normal'), C('toi', 720, face=-1, pose='ngoi', expr='sad')], cams=P2,
      say='Thị lặng lẽ ngồi xuống cạnh tôi, tay mân mê mấy nan tre vụn.'),
 dict(bg='nha_dem', cast=[C('thi', 480, s=1.15, pose='ngoi', expr='happy')], cams=[[1.0, 506, 384], [2.0, 480, 360]],
      say='Rồi thị khẽ bảo, anh đừng lo, em có cách kiếm ra tiền.'),
 dict(bg='nha_dem', cast=[C('thi', 300, expr='happy', do='ro'), C('toi', 720, face=-1, pose='ngoi', expr='surprised')], cams=P2,
      say='Thị giơ lên một cái rổ con vừa đan xong, nan đều tăm tắp, tôi tròn mắt nhìn.'),
]
for s in S: s['type'] = 'vv'
NAMES = ['Tràng', 'bà cụ Tứ', 'Chí Phèo', 'Kim Lân', 'Liên Thiên', 'Ất Dậu', 'Liên đoàn']
def tts(x):
    for n in sorted(NAMES, key=len, reverse=True):
        x = re.sub(r'(?<!\[\[)(?<![\wÀ-ỹ])' + re.escape(n) + r'(?![\wÀ-ỹ])(?!\]\])', '[[' + n + ']]', x)
    return x
for s in S: s['tts'] = tts(s['say'])
sp = dict(style='vv', full=True, dao_dien=False, grade='none', format='vertical', title='Vợ nhặt', part='(Tập 5)', series='LIÊN THIÊN – XUYÊN KHÔNG', badge='TẬP 5/10',
          hook_text='Xuyên không thành anh Tràng', end_text='CÒN TIẾP', tts=True, speed=0.9, tag='lt-xkvn5', cast=CAST, shots=S,
          thumb=dict(text='Trống thúc thuế', hl='thúc thuế', sub='Xuyên không – Vợ nhặt', badge='TẬP 5/10'))
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w'), ensure_ascii=False)
t = json.loads(json.dumps(sp)); t['tts'] = False
for s in t['shots']:
    n = [x for x in re.split(r'(?<=[.?!…])\s+', s['say']) if x]; d = 0.0; se = []
    for x in n: se.append(round(d, 2)); d += .3 * len(x.split()) + .35
    s['dur'] = d + .5; s['_sent'] = se
t['durs'] = [s['dur'] for s in t['shots']]
json.dump(t, open(os.path.join(OUT, 'dry.json'), 'w'), ensure_ascii=False)
print(len(S), 'canh', sum(len(s['say'].split()) for s in S), 'tu', round(sum(t['durs'])), 's')
