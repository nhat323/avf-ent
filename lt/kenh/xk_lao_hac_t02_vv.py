"""LIÊN THIÊN – XUYÊN KHÔNG: Lão Hạc, Tập 2/10 «Ba hào gạo» (dàn ý: tôi cắt chi tiêu để sống qua 30 ngày chờ rau; nhận giúp đỡ của ông giáo
kiểu "nợ thì trả"; Binh Tư bắt đầu rình vườn). PHÓNG TÁC: việc "tôi" làm là sáng tác. Chi tiết truyện gốc (Nam Cao, 1943), mỗi chi tiết ≥ 2 nguồn:
[H] hoatieu.vn/tai-lieu/phan-tich-nhan-vat-lao-hac-211043 (trích văn bản gốc); [Y] mytour.vn top-12-bai-viet-phan-tich-truyen-lao-hac;
[T] toplist.vn bai-tom-tat-van-ban-lao-hac (15 bài); [J] vietjack.com tac-gia-tac-pham-lao-hac; [L] loigiaihay (tập 1).
- lão và cậu Vàng mỗi ngày ăn hết ba hào gạo (H mẫu 1, Y phần 7–8);
- sau trận ốm không làm được việc nặng, việc nhẹ người ta tranh hết (H mục 4, T bài 3, Y phần 7);
- có hôm lão chỉ ăn khoai, ăn củ ráy (H mẫu 2, Y phần 9, T bài 5/14);
- lão từ chối sự giúp đỡ của ông giáo (H luận điểm 3, T bài 6/15, Y phần 6, J);
- Binh Tư làm nghề ăn trộm; cuối truyện lão xin bả chó của Binh Tư (H mẫu 1 + mục 3; L, tập 1 [G]).
Kiến thức hiện đại: củ ráy chứa tinh thể canxi oxalat gây ngứa, phải luộc kỹ, thay nước; đun sôi nước diệt phần lớn mầm bệnh;
tro bếp có kali; hạt cải nảy mầm sau vài ngày (kiến thức phổ thông).
ĐÃ BỎ (1 nguồn): ông giáo mời ăn khoai uống nước chè và lão khất "để khi khác"; nuôi chó tốn hào rưỡi/hai hào; "từ chối gần như hách dịch" (chỉ nói "từ chối").
python3 xk_lao_hac_t02_vv.py <thu_muc_ra> -> spec.json + dry.json
"""
import json, os, re, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
CAST = {
    'toi': dict(tag='LÃO HẠC (TÔI)', toc='bac', mat='rau', ao='#8a7a62', quan='#cfc4ac'),
    'giao': dict(tag='ÔNG GIÁO', toc='ngan', mat='kinh', ao='#e8e0d0', quan='#4a4a52'),
    'binh': dict(tag='BINH TƯ', toc='khan', mat='seo', ao='#3a3a42', quan='#2a2a30'),
    'ba': dict(tag='BÀ HÀNG XÓM', toc='non', mau_toc='#c8a060', ao='#7a5a4a', quan='#3e3a34'),
}
C = lambda c, x, **k: dict(c=c, x=x, **k)
V = lambda x, y=700, s=1.0, **k: dict(k='cho', x=x, y=y, s=s, **k)
I = lambda k, x, y=700, s=1.0, **kw: dict(k=k, x=x, y=y, s=s, **kw)
S = [
 dict(bg='nha', cast=[C('toi', 420, s=1.15, expr='angry', do='noi', act=[[0, 'gat']])], icons=[V(760, s=.8)], cams=[[1.0, 506, 384], [1.6, 420, 330]],
      say='Mỗi ngày ba hào gạo, tôi phải cắt.'),
 dict(bg='dong', cast=[C('toi', 300, pose='cui', expr='normal', do='gay', act=[[0, 'gat']])], icons=[V(640, s=.8)], nen=3,
      say='Tập trước, tôi xuyên vào lão Hạc, giữ cậu Vàng lại và cuốc luống rau đầu tiên.'),
 dict(bg='nha', cast=[C('toi', 360, pose='quy', expr='surprised', do='noi')], icons=[V(720, s=.8)], cams=[[1.0, 506, 384], [2.0, 420, 470]],
      say='Sáng ngày thứ hai, tôi mở hũ gạo, chỉ còn một lớp mỏng dưới đáy.'),
 dict(bg='giay', lines=[dict(t='Truyện gốc:', at=0), dict(t='Lão + cậu Vàng', at=0), dict(t='= 3 hào gạo/ngày', at=0, fs=64, col='#b8442e')],
      say='Truyện gốc kể lão và cậu Vàng mỗi ngày ăn hết ba hào gạo.'),
 dict(bg='lang', cast=[C('toi', -100, to=380, mv=.7, expr='sad', do='gay')], nen=4,
      say='Với một ông già không có việc làm, con số ấy không thể kéo dài.'),
 dict(bg='san', cast=[C('ba', 300, expr='smug', do='ro', act=[[0, 'gat']]), C('toi', 760, face=-1, expr='sad', do='gay')], nen=2,
      say='Sau trận ốm, lão không làm nổi việc nặng, còn việc nhẹ thì người ta tranh hết.'),
 dict(bg='nha', cast=[C('toi', 400, pose='ngoi', expr='normal', tay='chi', act=[[0, 'gat']])], icons=[V(780, s=.7)],
      say='Tôi kẻ lại bảng trên vách: rau cần ba mươi ngày, gạo thì chẳng đủ chừng ấy.'),
 dict(bg='giay', lines=[dict(t='Cắt khoản chi lớn nhất', at=0, mark='v', col='#2e7a3a')],
      say='Cách đầu tiên dân văn phòng nào cũng biết: cắt khoản chi lớn nhất.'),
 dict(bg='nha', cast=[C('toi', 380, pose='ngoi', expr='happy', do='noi', act=[[0, 'gat']])], icons=[V(740, s=.8)], cams=[[1.0, 506, 384], [1.9, 400, 440]],
      say='Gạo không nấu cơm nữa, tôi nấu cháo loãng, độn thêm khoai và rau.'),
 dict(bg='giay', lines=[dict(t='1 bát gạo', at=0), dict(t='Cơm: 1 bữa', at=0, mark='x'), dict(t='Cháo: nhiều bữa', at=0, mark='v', col='#2e7a3a')],
      say='Một bát gạo nấu cháo được nhiều bữa hơn nấu cơm, bụng vẫn ấm.'),
 dict(bg='dong', cast=[C('toi', 380, pose='cui', expr='normal', do='ro', act=[[0, 'gat']])], icons=[V(700, s=.8)], nen=2,
      say='Truyện gốc cũng kể có những hôm lão chỉ ăn khoai, ăn củ ráy.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='scared', act=[[0, 'lac']])],
      say='Củ ráy thì tôi nhớ lời mẹ dặn: phải luộc thật kỹ, không thì ngứa cổ.'),
 dict(bg='nha', cast=[C('toi', 420, expr='normal', do='noi', act=[[0, 'gat']])], icons=[V(760, s=.8)], cams=[[1.0, 506, 384], [1.8, 440, 420]],
      say='Tôi đổ bỏ nước luộc lần đầu, rồi luộc thêm một lần nữa cho chắc.'),
 dict(bg='nha', cast=[C('toi', 300, pose='ngoi', expr='happy', do='noi')], icons=[V(640, s=1.0)], cams=[[1.0, 506, 384], [2.0, 620, 520]],
      say='Cậu Vàng ngồi chờ, đuôi quét đất, mắt không rời cái nồi.'),
 dict(bg='giay', lines=[dict(t='Nước uống:', at=0), dict(t='ĐUN SÔI', at=0, mark='v', fs=80, col='#2e7a3a')],
      say='Cách thứ hai: nước uống phải đun sôi.'),
 dict(bg='nha', cast=[C('toi', 380, y=440, pose='nam', expr='sad')], cams=[[1.0, 506, 384], [1.7, 440, 330]],
      say='Người vừa ốm dậy, đau bụng một trận là có khi nằm thêm mấy tuần.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='smug')],
      say='Thời của tôi, trẻ con cũng biết nước sôi kỹ thì phần lớn mầm bệnh đã chết.'),
 dict(bg='nha', cast=[C('toi', 420, expr='normal', do='noi', act=[[0, 'gat']])], icons=[I('noi', 760, 700, .9)],
      say='Tôi đun một ấm đầy mỗi sáng, để nguội trong chum có nắp đậy.'),
 dict(bg='dong', cast=[C('toi', 506, s=1.1, expr='sad', tay='om')], nen=2,
      say='Cách thứ ba: rau cần phân, mà tôi không có tiền mua.'),
 dict(bg='dong', cast=[C('toi', -120, to=360, mv=.6, expr='normal', do='ro')], icons=[V(-40, s=.8)], nen=2,
      say='Tôi gom tro bếp và lá mục, ủ thành một đống ở góc vườn.'),
 dict(bg='giay', lines=[dict(t='Tro bếp = kali', at=0, mark='v', col='#2e7a3a'), dict(t='Giá: 0 đồng', at=0)],
      say='Tro bếp có kali, rau lên lá khỏe hơn mà chẳng tốn một xu.'),
 dict(bg='lang', cast=[C('giao', -120, to=330, mv=.6, expr='happy', do='ro'), C('toi', 760, face=-1, expr='surprised')], nen=3,
      say='Chiều hôm ấy, ông giáo bên hàng xóm ghé sang, dúi cho tôi mấy củ khoai.'),
 dict(bg='giay', lines=[dict(t='Truyện gốc:', at=0), dict(t='Lão từ chối', at=0, col='#b8442e'), dict(t='mọi sự giúp đỡ', at=0, mark='x')],
      say='Trong truyện, lão Hạc từ chối mọi sự giúp đỡ của ông giáo.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='sad', tay='om')],
      say='Lão sợ mang ơn, sợ thành người ăn bám hàng xóm.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='smug', tay='chi')],
      say='Tôi thì đã học được ở công ty: nhận giúp không xấu, nợ mà không trả mới xấu.'),
 dict(bg='lang', cast=[C('giao', 330, expr='surprised', do='ro'), C('toi', 700, face=-1, expr='happy', tay='chi', act=[[0, 'gat']])], nen=2, cams=[[1.0, 506, 384], [1.5, 520, 380]],
      say='Tôi nhận khoai, rồi hẹn ông giáo: rau lứa đầu, nhà ông được bó to nhất.'),
 dict(bg='lang', cast=[C('giao', 380, expr='happy', act=[[0, 'nhay']]), C('toi', 720, face=-1, expr='happy')], nen=3,
      say='Ông giáo bật cười, bảo hôm nay lão Hạc nói chuyện lạ quá.'),
 dict(bg='giay', lines=[dict(t='NGÀY 5 / 30', at=0, fs=72, col='#b8442e'), dict(t='Mầm cải nhú lên', at=0, mark='v', col='#2e7a3a')],
      say='Ngày thứ năm, những mầm cải đầu tiên nhú lên khỏi luống.'),
 dict(bg='dong', cast=[C('toi', 420, pose='quy', expr='happy')], icons=[V(720, s=.8)], cams=[[1.0, 506, 384], [2.0, 440, 470]], nen=2,
      say='Tôi quỳ xuống nhìn, như ngày xưa nhìn số dư tài khoản tăng lên.'),
 dict(bg='nha', cast=[C('toi', 400, pose='ngoi', expr='happy', do='bat', act=[[0, 'gat']])], icons=[I('noi', 700, 700, .8)],
      say='Ngày thứ mười, hũ gạo vẫn còn, vì mỗi bữa tôi chỉ đong nửa bát.'),
 dict(bg='dong', icons=[V(-80, s=.9)], cast=[C('toi', 760, face=-1, expr='happy', do='gay')], nen=2,
      say='Cậu Vàng gầy đi một chút, nhưng vẫn chạy nhảy khắp vườn.'),
 dict(bg='nha', cast=[C('toi', 360, pose='ngoi', expr='happy', tay='chia', do='bat')], icons=[V(640, s=.95)], cams=[[1.0, 506, 384], [1.8, 520, 470]],
      say='Bữa nào tôi cũng chia cho nó một phần cháo, như lão Hạc thật vẫn làm.'),
 dict(bg='dong_dem', icons=[V(420, s=1.1)], cast=[C('binh', 860, face=-1, expr='scared', s=.9)], nen=0,
      say='Tối hôm ấy, Vàng bỗng sủa dữ dội về phía bờ rào.'),
 dict(bg='ngo_dem', cast=[C('toi', 260, expr='surprised', do='den'), C('binh', 600, to=1150, mv=.6, run=True, expr='scared', tag=False)], nen=0,
      say='Tôi cầm đèn ra, chỉ thấy một bóng người lủi vội vào ngõ.'),
 dict(bg='ngo', cast=[C('binh', 506, s=1.15, expr='smug', act=[[0, 'gat']])], nen=3, cams=[[1.0, 506, 384], [1.6, 506, 330]],
      say='Sáng ra, tôi biết tên người đó: Binh Tư.'),
 dict(bg='giay', lines=[dict(t='Binh Tư:', at=0), dict(t='nghề ăn trộm', at=0, col='#b8442e')],
      say='Truyện gốc gọi hắn là kẻ làm nghề ăn trộm trong làng.'),
 dict(bg='mau', cast=[C('binh', 380, expr='smug', do='giay'), C('toi', 700, face=-1, expr='scared')],
      say='Và cuối truyện, chính từ tay hắn, lão Hạc xin được bả chó.'),
 dict(bg='dong', cast=[C('toi', 420, expr='angry', do='gay')], icons=[V(700, s=.9)], nen=0, cams=[[1.0, 506, 384], [2.0, 440, 340]],
      say='Luống rau của tôi, vừa có người để mắt tới.'),
]
for s in S: s['type'] = 'vv'
NAMES = ['Hạc', 'Vàng', 'Binh Tư', 'Nam Cao', 'Liên Thiên']
def tts(x):
    for n in sorted(NAMES, key=len, reverse=True):
        x = re.sub(r'(?<!\[\[)(?<![\wÀ-ỹ])' + re.escape(n) + r'(?![\wÀ-ỹ])(?!\]\])', '[[' + n + ']]', x)
    return x
for s in S: s['tts'] = tts(s['say'])
sp = dict(style='vv', full=True, dao_dien=False, grade='none', format='vertical', title='Lão Hạc', part='(Tập 2)', series='LIÊN THIÊN – XUYÊN KHÔNG', badge='TẬP 2/10',
          hook_text='Ba hào gạo mỗi ngày', end_text='CÒN TIẾP', tts=True, speed=0.9, tag='lt-xklh2', cast=CAST, shots=S,
          thumb=dict(text='Ba hào gạo', hl='gạo', sub='Xuyên không – Lão Hạc', badge='TẬP 2/10'))
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w'), ensure_ascii=False)
t = json.loads(json.dumps(sp)); t['tts'] = False
for s in t['shots']:
    n = [x for x in re.split(r'(?<=[.?!…])\s+', s['say']) if x]; d = 0.0; se = []
    for x in n: se.append(round(d, 2)); d += .3 * len(x.split()) + .35
    s['dur'] = d + .5; s['_sent'] = se
t['durs'] = [s['dur'] for s in t['shots']]
json.dump(t, open(os.path.join(OUT, 'dry.json'), 'w'), ensure_ascii=False)
print(len(S), 'canh', sum(len(s['say'].split()) for s in S), 'tu', round(sum(t['durs'])), 's')
