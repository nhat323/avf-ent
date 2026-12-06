"""LIÊN THIÊN – XUYÊN KHÔNG: Lão Hạc, Tập 1/10 «Không bán cậu Vàng» (chủ chốt 03/12/2026 16:26: đổi kênh sang xuyên không,
người hiện đại xuyên vào nhân vật, dùng kinh nghiệm hiện đại giúp nhân vật sống tốt hơn; ngôi "tôi"; 8–10 tập/tác phẩm).
PHÓNG TÁC: phần "tôi" làm gì là sáng tác. Chi tiết truyện gốc (Nam Cao, 1943) mỗi chi tiết ≥ 2 nguồn:
[L] loigiaihay.com/van-ban-lao-hac-a124720.html (toàn văn); [M] luatminhkhue.vn (dong-vai-lao-hac-ke-lai-chuyen-ban-cho, dong-vai-ong-giao…);
[T] toplist.vn bài phân tích; [H] hoatieu.vn phân tích nhân vật; [G] hoanghamobile tóm tắt; [Y] mytour.
- ốm đúng hai tháng mười tám ngày, tiêu hết tiền dành dụm (L, M); bão phá sạch hoa màu (L, M); con trai nghèo không cưới được vợ, đi phu đồn điền cao su (L, H, G);
- gia tài: ba sào vườn, túp lều, con chó (H, M-vợ ông giáo, L); lão cho Vàng ăn bằng bát như người (L, M-vợ ông giáo);
- lão ăn củ chuối, sung luộc, rau má, bữa trai bữa ốc (L, T); Mục và Xiên trói chó (L, M); kết gốc: xin bả chó (L, G).
Kiến thức hiện đại: rau cải/rau muống ngắn ngày ~25–35 ngày cắt được (kiến thức trồng rau phổ thông); luống cao + rãnh thoát nước.
ĐÃ BỎ (1 nguồn): bán chó 5 đồng, thách cưới 100 đồng, làng mất nghề dệt, chó tốn hai hào/ngày.
python3 xk_lao_hac_t01_vv.py <thu_muc_ra> -> spec.json + dry.json
"""
import json, os, re, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
CAST = {
    'toi': dict(tag='LÃO HẠC (TÔI)', toc='bac', mat='rau', ao='#8a7a62', quan='#cfc4ac'),
    'muc': dict(tag='THẰNG MỤC', toc='ngan', ao='#5a4a3a', quan='#3e3a34'),
    'xien': dict(tag='THẰNG XIÊN', toc='khan', ao='#4a5a4a', quan='#3a3a34'),
    'giao': dict(tag='ÔNG GIÁO', toc='ngan', mat='kinh', ao='#e8e0d0', quan='#4a4a52'),
    'con': dict(tag='CON TRAI LÃO', toc='ngan', ao='#6a5a42', quan='#4a3e30'),
}
C = lambda c, x, **k: dict(c=c, x=x, **k)
V = lambda x, y=700, s=1.0: dict(k='cho', x=x, y=y, s=s)
S = [
 dict(bg='nha', cast=[C('toi', 380, y=440, pose='nam', expr='surprised', act=[[0, 'run']])], cams=[[1.0, 506, 384], [2.3, 380, 330]],
      say='Tôi tỉnh dậy, đã thành lão Hạc.'),
 dict(bg='nha', cast=[C('toi', 330, expr='surprised')], icons=[V(720)], cams=[[1.0, 506, 384], [1.5, 620, 500]],
      say='Con chó vàng ngoài hiên vẫy đuôi, và tôi biết hôm nay lão định bán nó.'),
 dict(bg='giay', lines=[dict(t='Truyện gốc:', at=0), dict(t='Bán cậu Vàng', at=0, mark='x'), dict(t='Xin bả chó', at=0, mark='x', col='#b8442e')],
      say='Ai học Nam Cao đều nhớ, bán chó xong ít lâu, lão Hạc tìm đến bả chó.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='scared')],
      say='Còn tôi, tối qua vẫn là một nhân viên văn phòng năm hai nghìn không trăm hai mươi sáu.'),
 dict(bg='nha', cast=[C('toi', 506, s=1.15, expr='sad', tay='chia', act=[[0, 'run']])], cams=[[1.0, 506, 384], [2.4, 506, 320]],
      say='Bàn tay nhăn nheo, lưng đau ê ẩm, người gầy rộc vì vừa qua một trận ốm.'),
 dict(bg='giay', lines=[dict(t='Ốm: 2 tháng 18 ngày', at=0), dict(t='Tiền dành dụm: hết', at=0, mark='x', col='#b8442e')],
      say='Trong truyện, lão ốm đúng hai tháng mười tám ngày, tiêu sạch tiền dành dụm.'),
 dict(bg='dong', cast=[C('toi', 300, expr='sad')], icons=[V(760, s=.8)],
      say='Rồi một trận bão phá sạch hoa màu trong vườn, chẳng còn gì để bán.'),
 dict(bg='lang', cast=[C('toi', 560, expr='sad', act=[[0, 'lac']])],
      say='Việc làm thuê cũng hiếm, chẳng ai thuê một ông già vừa ốm dậy.'),
 dict(bg='phu', cast=[C('con', 506, expr='sad')],
      say='Con trai lão thì đi phu đồn điền cao su, vì nghèo không cưới được vợ.'),
 dict(bg='giay', lines=[dict(t='Gia tài:', at=0), dict(t='Ba sào vườn', at=0), dict(t='Một túp lều', at=0), dict(t='Cậu Vàng', at=0, col='#b8442e')],
      say='Tôi ngồi kiểm kê gia tài: ba sào vườn, một túp lều, và cậu Vàng.'),
 dict(bg='nha', cast=[C('toi', 400, pose='ngoi', expr='normal', tay='chia', act=[[0, 'gat']])], icons=[V(760, s=.8)],
      say='Tôi lấy mẩu than, kẻ lên vách một bảng thu chi, như hồi còn đi làm.'),
 dict(bg='giay', lines=[dict(t='THU: 0 đồng', at=0, mark='x'), dict(t='CHI: gạo mỗi ngày', at=0, col='#b8442e')],
      say='Cột thu bằng không, còn cột chi thì ngày nào cũng phải có gạo.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='surprised')],
      say='Nhìn bảng, tôi hiểu lão Hạc không thua vì con chó, lão thua vì không còn nguồn thu nào.'),
 dict(bg='nha', cast=[C('toi', 330, expr='sad', tay='om')], icons=[V(700)],
      say='Bán Vàng được vài đồng, ăn hết lại về chỗ cũ, chỉ mất thêm một người bạn.'),
 dict(bg='dong', cast=[C('toi', -120, to=420, mv=.6, expr='normal')], icons=[V(-60, s=.8)],
      say='Tôi chống gậy ra vườn, đất sau bão còn ướt, cỏ dại đã lên xanh.'),
 dict(bg='dong', cast=[C('toi', 420, s=1.1, expr='happy', act=[[0, 'gat']])], cams=[[1.0, 506, 384], [2.2, 420, 340]],
      say='Người làng thấy vườn hỏng, còn tôi thấy đất đang ẩm, gieo gì cũng lên.'),
 dict(bg='giay', lines=[dict(t='Rau cải, rau muống', at=0), dict(t='≈ 30 ngày là cắt', at=0, mark='v', fs=64, col='#2e7a3a')],
      say='Thời của tôi, ai trồng rau ban công cũng biết cải, rau muống chừng một tháng là cắt được.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='happy')],
      say='Không phải chờ cả vụ như lúa, chỉ cần sống qua ba mươi ngày đầu.'),
 dict(bg='giay', lines=[dict(t='Luống cao', at=0, mark='v'), dict(t='Rãnh thoát nước', at=0, mark='v')],
      say='Bài học từ trận bão: lần này làm luống cao, đào rãnh quanh vườn cho nước thoát.'),
 dict(bg='nha', cast=[C('toi', 360, pose='ngoi', expr='sad')], icons=[V(720)],
      say='Câu hỏi khó hơn là ba mươi ngày đó, tôi và Vàng ăn gì.'),
 dict(bg='giay', lines=[dict(t='Củ chuối, sung luộc', at=0), dict(t='Rau má', at=0), dict(t='Bữa trai, bữa ốc', at=0)],
      say='Truyện gốc kể lão từng ăn củ chuối, sung luộc, rau má, thỉnh thoảng bữa trai, bữa ốc.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='smug')],
      say='Lão coi đó là đường cùng, còn tôi coi đó là thực đơn tạm cho tháng đầu.'),
 dict(bg='dong', cast=[C('toi', 380, pose='cui', expr='happy')], icons=[V(740, s=.8)],
      say='Trai ốc ngoài ao là đạm, luộc kỹ chia cho Vàng, nó cũng no.'),
 dict(bg='nha', cast=[C('toi', 360, pose='ngoi', expr='happy', tay='chia')], icons=[V(680, s=.9)],
      say='Bát cơm lão vẫn chia cho Vàng ăn như người, giờ đổi thành bát cháo độn rau.'),
 dict(bg='ngo', cast=[C('muc', -120, to=380, mv=.7, expr='smug'), C('xien', -260, to=600, mv=.7, expr='smug')],
      say='Gần trưa, thằng Mục và thằng Xiên lững thững đi vào ngõ.'),
 dict(bg='mau', cast=[C('muc', 360, expr='smug'), C('xien', 660, face=-1, expr='smug')],
      say='Trong truyện, chính hai người này trói bốn chân cậu Vàng.'),
 dict(bg='nha', cast=[C('muc', 330, expr='normal', tay='chi', act=[[0, 'gat']]), C('toi', 760, face=-1, expr='normal')],
      say='Thằng Mục hỏi chó đâu, người mua đã chờ sẵn ngoài chợ.'),
 dict(bg='nha', cast=[C('toi', 560, expr='normal')], icons=[V(700, y=720, s=.8)], cams=[[1.0, 506, 384], [2.2, 640, 520]],
      say='Cậu Vàng nép sát vào chân tôi, như thể nó cũng biết chuyện.'),
 dict(bg='nha', cast=[C('toi', 506, s=1.15, expr='angry', act=[[0, 'lac']])], cams=[[1.0, 506, 384], [2.3, 506, 300]],
      say='Tôi lắc đầu: chó không bán nữa, các anh về đi.'),
 dict(bg='nha', cast=[C('muc', 330, expr='surprised', act=[[0, 'nhay']]), C('xien', 560, expr='surprised'), C('toi', 820, face=-1, expr='normal')],
      say='Thằng Mục trố mắt, cả làng đều biết lão Hạc nghèo đến mức nào.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='sad')], icons=[V(780, s=.7)],
      say='Lão Hạc trong truyện nghĩ con chó là thứ cuối cùng còn bán được.'),
 dict(bg='giay', lines=[dict(t='Bán chó: hết tiền', at=0, mark='x'), dict(t='Giữ vườn: ra rau', at=0, mark='v', col='#2e7a3a')],
      say='Tôi nghĩ ngược lại, thứ quý nhất là ba sào vườn, và vườn cần người giữ.'),
 dict(bg='dong_dem', icons=[V(506, s=1.1)],
      say='Có Vàng sủa giữ vườn, đêm chẳng ai dám vào nhổ trộm rau.'),
 dict(bg='dong', cast=[C('toi', 420, pose='cui', expr='normal', act=[[0, 'gat']])],
      say='Chiều hôm ấy, tôi cuốc luống đầu tiên, mồ hôi ướt đẫm cái lưng già.'),
 dict(bg='lang', cast=[C('giao', 260, expr='surprised'), C('toi', 760, face=-1, pose='cui', expr='normal')],
      say='Ông giáo đứng bên kia rào nhìn sang, chắc nghĩ lão Hạc ốm quá hóa lẩn thẩn.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='smug')],
      say='Lão có đất, có sức chịu khổ, còn tôi có hơn tám mươi năm hiểu biết đi trước.'),
 dict(bg='giay', lines=[dict(t='NGÀY 1 / 30', at=0, fs=72, col='#b8442e')],
      say='Ngày thứ nhất trong ba mươi ngày bắt đầu.'),
 dict(bg='dong', cast=[C('toi', 400, expr='happy')], icons=[V(640, s=.9)], cams=[[1.0, 506, 384], [2.2, 506, 360]],
      say='Lần này, cậu Vàng vẫn còn sống, và lão Hạc chưa chịu thua.'),
]
for s in S: s['type'] = 'vv'
NAMES = ['Hạc', 'Vàng', 'Mục', 'Xiên', 'Nam Cao', 'Liên Thiên']
def tts(x):
    for n in sorted(NAMES, key=len, reverse=True):
        x = re.sub(r'(?<!\[\[)(?<![\wÀ-ỹ])' + re.escape(n) + r'(?![\wÀ-ỹ])(?!\]\])', '[[' + n + ']]', x)
    return x
for s in S: s['tts'] = tts(s['say'])
sp = dict(style='vv', full=True, dao_dien=False, grade='none', format='vertical', title='Lão Hạc', part='(Tập 1)', series='LIÊN THIÊN – XUYÊN KHÔNG', badge='TẬP 1/10',
          hook_text='Xuyên vào lão Hạc', end_text='CÒN TIẾP', tts=True, speed=0.9, tag='lt-xklh1', cast=CAST, shots=S,
          thumb=dict(text='Không bán cậu Vàng', hl='cậu Vàng', sub='Xuyên không – Lão Hạc', badge='TẬP 1/10'))
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w'), ensure_ascii=False)
t = json.loads(json.dumps(sp)); t['tts'] = False
for s in t['shots']:
    n = [x for x in re.split(r'(?<=[.?!…])\s+', s['say']) if x]; d = 0.0; se = []
    for x in n: se.append(round(d, 2)); d += .3 * len(x.split()) + .35
    s['dur'] = d + .5; s['_sent'] = se
t['durs'] = [s['dur'] for s in t['shots']]
json.dump(t, open(os.path.join(OUT, 'dry.json'), 'w'), ensure_ascii=False)
print(len(S), 'canh', sum(len(s['say'].split()) for s in S), 'tu', round(sum(t['durs'])), 's')
