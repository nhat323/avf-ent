"""LIÊN THIÊN – XUYÊN KHÔNG: Chí Phèo, Tập 2/10 «Làm thuê trả bằng công».
PHÓNG TÁC: buổi nói chuyện không rượu, lời dụ ba đồng/tháng, xin làm thuê trả bằng công, sổ chấm công có người điểm chỉ, vét ao chín ngày,
cơn thèm rượu, chai rượu bị lén để đầu chõng, Lý Cường ném sổ vào bếp lửa là sáng tác. Chi tiết truyện gốc (Nam Cao, 1941), mỗi chi tiết ≥ 2 nguồn (kiểm 08/12):
- nhà Bá Kiến bốn đời làm tổng lý, Bá Kiến là tiên chỉ làng Vũ Đại, gọi "cụ Bá" (SGK Ngữ văn 11 nguyên văn; vietjack phân tích nhân vật Bá Kiến; vietjack tóm tắt Chí Phèo);
- Bá Kiến "ngấm ngầm đẩy người ta xuống sông, nhưng rồi lại dắt nó lên để nó đền ơn" (SGK nguyên văn; vietjack dàn ý nhân vật Bá Kiến);
- ngón "lấy thằng đầu bò trị thằng đầu bò" (SGK nguyên văn; vietjack phân tích Bá Kiến; vietjack tóm tắt Chí Phèo – "dùng thằng đầu bò trị những thằng đầu bò");
- Chí ra tù thành tay sai đòi nợ, đâm thuê chém mướn cho Bá Kiến (vietjack tóm tắt; loigiaihay tóm tắt "biến Chí Phèo thành tay sai");
- năm hai mươi tuổi Chí làm canh điền cho nhà Bá Kiến, hiền lành (vietjack tóm tắt; loigiaihay tóm tắt).
ĐÃ BỎ: "năm sào vườn ao" (chưa đủ 2 nguồn), cảnh rạch mặt ăn vạ, mọi chi tiết đâm chém/cái chết.
Kiến thức hiện đại: đàm phán thì đưa đề nghị khó từ chối trước mặt người chứng kiến; chấm công có sổ + người làm chứng; chia việc lớn thành phần nhỏ;
bùn ao bón gốc rau, bèo ủ làm phân; bỏ rượu mấy ngày đầu hay run tay, khó ngủ – uống đủ nước, ăn đủ bữa, nặng thì tìm thầy thuốc (không hứa chữa).
python3 xk_chi_pheo_t02_vv.py <thu_muc_ra> -> spec.json + dry.json
"""
import json, os, re, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
CAST = {
    'toi': dict(tag='CHÍ PHÈO (TÔI)', toc='troc_loc', mat='seo', da='#c8956a', ao='#4a3a2e', quan='#3a3028', xam=True),
    'chi': dict(tag='CHÍ THỜI TRẺ', toc='ngan', ao='#8a7a62', quan='#cfc4ac'),
    'kien': dict(tag='BÁ KIẾN', toc='khan', mat='rau', ao='#3a2a4a', dai=True, quan='#e8e0d0'),
    'cuong': dict(tag='LÝ CƯỜNG', toc='khan', ao='#6a2a2a', quan='#2a2a30'),
    'tay': dict(tag='TAY CHÂN', toc='khan', ao='#2a2a30', quan='#2a2a30'),
    'td': dict(tag='TÁ ĐIỀN GIÀ', toc='bac', ao='#7a6a52', quan='#cfc4ac'),
    'td2': dict(tag='TÁ ĐIỀN', toc='ngan', ao='#5a6a4a', quan='#cfc4ac'),
}
C = lambda c, x, **k: dict(c=c, x=x, **k)
I = lambda k, x, y=700, s=1.0, **kw: dict(k=k, x=x, y=y, s=s, **kw)
P2 = [[1.0, 506, 384]]
S = [
 dict(bg='lang', cast=[C('toi', 506, s=1.15, expr='surprised', act=[[0, 'run']])], cams=[[1.0, 506, 384], [2.2, 506, 330]], nen=0,
      say='Tôi là người xuyên không vào thân Chí Phèo.'),
 dict(bg='ngo_dem', cast=[C('cuong', 680, face=-1, expr='smug', tay='chi'), C('toi', 300, expr='surprised')], nen=0, cams=P2,
      say='Tập trước, tôi đổ chai rượu, trả lại đồng bạc, rồi bị Lý Cường chặn ngõ.'),
 dict(bg='ngo_dem', cast=[C('cuong', 200, to=620, mv=1.0, expr='smug'), C('toi', -120, to=300, mv=1.0, expr='normal', tag=False)], nen=0,
      say='Lý Cường đi trước, tôi đi sau, mấy tên tay chân kèm hai bên như giải tù.'),
 dict(bg='cong_giau', cast=[C('toi', 300, expr='surprised')], icons=[I('cho', 760, 700, .9, run=1)], cams=[[1.0, 506, 384], [1.8, 460, 420]],
      say='Cổng nhà Bá Kiến mở toang, đèn treo sáng trưng, chó sủa ầm cả xóm.'),
 dict(bg='nha_giau', cast=[C('kien', 620, face=-1, pose='ngoi', s=1.1, expr='smug')], cams=[[1.0, 506, 384], [1.8, 600, 380]],
      say='Bá Kiến ngồi trên sập gụ, trước mặt chỉ có một ấm trà, đúng là không có rượu.'),
 dict(bg='giay', lines=[dict(t='Bốn đời tổng lý', at=0, fs=60), dict(t='Tiên chỉ Vũ Đại', at=0, fs=60, col='#b8442e')], icons=[I('tien', 506, 1060, 2.0)],
      say='Trong truyện, nhà lão bốn đời làm tổng lý, lão là tiên chỉ làng Vũ Đại.'),
 dict(bg='nha_giau', cast=[C('kien', 680, face=-1, pose='ngoi', expr='happy', tay='chia'), C('toi', 320, pose='ngoi', expr='normal')], cams=P2,
      say='Lão rót trà, đẩy chén về phía tôi, giọng vẫn trong trẻo như hôm trước.'),
 dict(bg='nha_giau', cast=[C('kien', 600, face=-1, pose='ngoi', s=1.1, expr='smug', tay='chi')], cams=[[1.0, 506, 384], [1.8, 580, 360]],
      say='Lão hỏi, anh Chí không rượu, không tiền, thì định sống bằng gì.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='scared')],
      say='Tôi biết câu hỏi này là cái bẫy, trả lời sai là mất cả đời.'),
 dict(bg='giay', lines=[dict(t='Đẩy xuống sông', at=0, fs=60, col='#b8442e'), dict(t='rồi dắt lên', at=0, fs=60), dict(t='để người ta đền ơn', at=0, fs=54, col='#b8442e')], icons=[I('tien', 506, 1060, 2.0)],
      say='Nam Cao viết, lão ngấm ngầm đẩy người ta xuống sông, rồi lại dắt lên để người ta đền ơn.'),
 dict(bg='sao', cast=[C('kien', 506, s=1.1, expr='smug', tay='chi')],
      say='Lão còn có ngón lấy thằng đầu bò để trị những thằng đầu bò.'),
 dict(bg='nha_giau', cast=[C('kien', 680, face=-1, pose='ngoi', expr='smug', act=[[0, 'gat']]), C('toi', 320, pose='ngoi', expr='surprised')], cams=P2,
      say='Lão gõ ngón tay xuống sập, bảo tôi về làm tay chân cho nhà lão.'),
 dict(bg='nha_giau', cast=[C('kien', 600, face=-1, pose='ngoi', s=1.1, expr='happy', do='tien')], icons=[I('chai', 380, 700, .6)], cams=[[1.0, 506, 384], [1.8, 560, 380]],
      say='Mỗi tháng lão cho ba đồng, có cơm, có rượu, chỉ việc đi đòi nợ.'),
 dict(bg='nha_giau', cast=[C('toi', 320, pose='ngoi', expr='normal', act=[[0, 'lac']]), C('kien', 680, face=-1, pose='ngoi', expr='surprised')], cams=P2,
      say='Tôi lắc đầu, bảo con không làm tay chân, cũng không đi đòi nợ.'),
 dict(bg='nha_giau', cast=[C('kien', 560, face=-1, pose='ngoi', s=1.15, expr='angry')], cams=[[1.0, 506, 384], [2.0, 540, 340]],
      say='Mặt Bá Kiến vẫn cười, nhưng mắt lão đã lạnh đi.'),
 dict(bg='nha_giau', cast=[C('kien', 680, face=-1, pose='ngoi', expr='smug', tay='chi'), C('toi', 320, pose='ngoi', expr='scared')], cams=P2,
      say='Lão chậm rãi nhắc, anh ở tù về, làng này còn ai dám thuê anh.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='normal', tay='om')],
      say='Ở thời tôi, đi xin việc mà bị dồn vào thế này, cãi to là thua chắc.'),
 dict(bg='giay', lines=[dict(t='Đừng cãi tay đôi', at=0, fs=58, mark='x', col='#b8442e'), dict(t='Đưa đề nghị', at=0, fs=60, mark='v', col='#2e7a3a'), dict(t='KHÓ TỪ CHỐI', at=0, fs=64, col='#2e7a3a')], icons=[I('so_mo', 506, 1080, 1.3)],
      say='Muốn thoát, phải đưa ra một đề nghị mà người kia khó lòng từ chối.'),
 dict(bg='san', cast=[C('td', 360, pose='ngoi', expr='normal', act=[[0, 'gat']]), C('td2', 720, face=-1, pose='ngoi', expr='normal')], nen=0, cams=P2,
      say='Tôi nhìn ra sân, thấy mấy anh tá điền đang ngồi xay lúa, ai cũng nghe rõ.'),
 dict(bg='nha_giau', cast=[C('toi', 400, s=1.1, expr='normal', tay='chia')], cams=[[1.0, 506, 384], [1.8, 440, 380]],
      say='Tôi nói to, con xin về làm thuê cho cụ, như hồi con còn làm canh điền.'),
 dict(bg='dong', cast=[C('chi', 440, pose='cui', expr='happy', do='gay', act=[[0, 'gat']])], nen=1,
      say='Trong truyện, năm hai mươi tuổi, Chí từng là anh canh điền hiền lành của nhà này.'),
 dict(bg='nha_giau', cast=[C('toi', 320, expr='normal', tay='chi'), C('kien', 680, face=-1, pose='ngoi', expr='surprised')], cams=P2,
      say='Tôi xin làm việc nặng nhất, công trả bằng gạo, không ứng trước một đồng nào.'),
 dict(bg='giay', lines=[dict(t='Làm ngày nào', at=0, fs=60), dict(t='ghi sổ ngày ấy', at=0, fs=60, mark='v', col='#2e7a3a'), dict(t='Cuối tháng tính công', at=0, fs=54)], icons=[I('so_mo', 506, 1080, 1.3)],
      say='Ngày nào làm, có sổ ghi ngày ấy, cuối tháng cụ cứ theo sổ mà trả.'),
 dict(bg='sao', cast=[C('kien', 506, s=1.1, expr='surprised')],
      say='Bá Kiến hiểu ngay, đuổi tôi lúc này thì cả làng sẽ đồn cụ Bá chê người muốn làm ăn lương thiện.'),
 dict(bg='nha_giau', cast=[C('kien', 600, face=-1, pose='ngoi', s=1.1, expr='happy', act=[[0, 'gat']])], cams=[[1.0, 506, 384], [1.8, 600, 360]],
      say='Lão cười khà, bảo được, anh Chí muốn làm thì cho làm.'),
 dict(bg='ao', cast=[C('kien', 700, face=-1, expr='smug', tay='chi'), C('toi', 300, expr='surprised')], cams=P2,
      say='Rồi lão giao tôi cái ao sau nhà, bèo phủ kín, bùn ngập tới đầu gối.'),
 dict(bg='ao', cast=[C('kien', 620, face=-1, s=1.1, expr='smug', tay='chi')], cams=[[1.0, 506, 384], [1.8, 600, 360]],
      say='Lão hẹn mười ngày phải vét xong, chậm một ngày thì khỏi tính công.'),
 dict(bg='nha_giau', cast=[C('toi', 400, pose='ngoi', expr='normal', do='giay')], icons=[I('so_mo', 620, 700, .8)], cams=[[1.0, 506, 384], [1.8, 480, 420]],
      say='Tôi xin tờ giấy, mài mực, tự kẻ một cuốn sổ chấm công ngay trên sập.'),
 dict(bg='nha_giau', cast=[C('cuong', 620, face=-1, s=1.1, expr='surprised')], cams=[[1.0, 506, 384], [1.8, 600, 360]],
      say='Lý Cường trố mắt, thằng Chí biết chữ từ bao giờ thế.'),
 dict(bg='san', cast=[C('td', 300, expr='normal', tay='chia'), C('toi', 680, face=-1, expr='happy', do='so')], nen=0, cams=P2,
      say='Tôi ghi rõ ngày, việc, giá công, rồi nhờ hai anh tá điền điểm chỉ làm chứng.'),
 dict(bg='ao_dem', cast=[C('toi', 300, to=520, mv=1.2, pose='cui', expr='normal', do='ro')],
      say='Sáng hôm sau, gà chưa gáy, tôi đã lội xuống ao.'),
 dict(bg='ao', cast=[C('toi', 300, to=640, mv=1.6, pose='cui', expr='normal', do='ro')],
      say='Tôi chia ao làm bốn ô, mỗi ngày dồn hết bèo một ô, vét bùn đổ lên bờ.'),
 dict(bg='giay', lines=[dict(t='Việc lớn', at=0, fs=60), dict(t='chia thành 4 ô', at=0, fs=60, mark='v', col='#2e7a3a'), dict(t='xong ô nào chắc ô ấy', at=0, fs=50)], icons=[I('ro', 506, 1060, 1.8)],
      say='Ở thời tôi, việc lớn cứ chia nhỏ ra, làm xong từng phần thì đầu mới không nản.'),
 dict(bg='lang', cast=[C('toi', 460, pose='cui', expr='happy', do='ro', act=[[0, 'gat']])], icons=[I('bau', 760, 720, 1.2)], nen=0, cams=[[1.0, 506, 384], [1.8, 560, 440]],
      say='Bùn vét lên tôi không đổ bừa, mà đắp vào gốc mấy luống rau của nhà Bá Kiến.'),
 dict(bg='giay', lines=[dict(t='Bùn ao', at=0, fs=60), dict(t='→ bón gốc rau', at=0, fs=58, col='#2e7a3a'), dict(t='Bèo ủ → phân', at=0, fs=58, col='#2e7a3a')], icons=[I('bau', 506, 1080, 1.4)],
      say='Bèo vớt lên thì ủ một góc, để mục thành phân bón ruộng.'),
 dict(bg='ao', cast=[C('toi', 460, pose='ngoi', expr='sleepy', do='bat')], cams=[[1.0, 506, 384], [1.8, 480, 420]],
      say='Trưa nắng gắt, tôi lên bờ nghỉ, uống nước, đợi chiều mát mới làm tiếp.'),
 dict(bg='ao', cast=[C('toi', 506, s=1.15, expr='scared', act=[[0, 'run']])], cams=[[1.0, 506, 384], [2.0, 506, 330]],
      say='Đến ngày thứ hai, tay tôi bắt đầu run, mồ hôi vã ra như tắm.'),
 dict(bg='giay', lines=[dict(t='Bỏ rượu mấy ngày đầu', at=0, fs=52), dict(t='run tay, khó ngủ', at=0, fs=58, col='#b8442e'), dict(t='Nặng → tìm thầy thuốc', at=0, fs=52, col='#2e7a3a')], icons=[I('chai', 506, 1060, 2.0)],
      say='Ở thời tôi, người bỏ rượu hay run tay, khó ngủ mấy ngày đầu, nặng thì phải tìm thầy thuốc.'),
 dict(bg='ao', cast=[C('toi', 400, expr='normal', do='bat', act=[[0, 'gat']])], cams=[[1.0, 506, 384], [1.8, 440, 400]],
      say='Tôi uống thật nhiều nước, ăn đủ bữa, và giữ cho tay lúc nào cũng có việc.'),
 dict(bg='nha_dem', cast=[C('tay', 1100, to=700, mv=1.0, face=-1, expr='smug')], icons=[I('chai', 420, 700, .7)], cams=[[1.0, 506, 384]],
      say='Có tên tay chân lén để một chai rượu ngay đầu chõng tôi nằm.'),
 dict(bg='san', cast=[C('toi', 400, expr='angry', do='chai', act=[[0, 'lac']]), C('td', 760, face=-1, expr='surprised')], nen=0, cams=P2,
      say='Sáng ra, tôi xách chai rượu ra giữa sân, đổ xuống gốc chuối, trước mặt mọi người.'),
 dict(bg='san', cast=[C('td', 680, face=-1, expr='happy', do='bat'), C('toi', 320, expr='surprised')], nen=0, cams=P2,
      say='Anh tá điền già nhìn tôi, lặng lẽ chia cho nửa củ khoai nướng.'),
 dict(bg='ao', cast=[C('td2', -100, to=300, mv=1.0, expr='happy', do='ro'), C('toi', 700, face=-1, pose='cui', expr='happy', do='ro')], cams=P2,
      say='Ngày thứ năm, mấy anh tá điền thấy tôi làm đều tay, rủ nhau xuống ao kéo bèo phụ.'),
 dict(bg='ao', cast=[C('toi', 460, expr='happy', do='ro')], cams=[[1.0, 506, 384], [2.2, 506, 440]],
      say='Đến ngày thứ chín, cái ao đã trong vắt, soi được cả bóng tre.'),
 dict(bg='nha_giau', cast=[C('toi', -100, to=360, mv=1.0, expr='happy', do='so')], cams=[[1.0, 506, 384]],
      say='Tối hôm đó là ngày tính công, tôi cầm cuốn sổ lên nhà trên.'),
 dict(bg='nha_giau', cast=[C('cuong', 640, face=-1, expr='smug', do='so', act=[[0, 'lac']]), C('toi', 300, expr='surprised')], cams=P2,
      say='Lý Cường giật cuốn sổ, lật qua lật lại, rồi cười khẩy.'),
 dict(bg='nha_giau', cast=[C('cuong', 600, face=-1, s=1.1, expr='smug', tay='chi')], cams=[[1.0, 506, 384], [1.8, 580, 360]],
      say='Hắn bảo sổ này tự ghi thì ai tin, công chỉ tính được một nửa.'),
 dict(bg='nha_dem', cast=[C('cuong', 640, face=-1, expr='angry', tay='chia'), C('toi', 300, expr='surprised', act=[[0, 'nhay']])], icons=[I('noi', 470, 700, .7)], cams=[[1.0, 506, 384], [2.0, 480, 400]],
      say='Rồi hắn ném cuốn sổ vào bếp lửa, ngay trước mặt tôi.'),
 dict(bg='nha_dem', cast=[C('toi', 506, s=1.15, expr='smug', tay='om')], icons=[I('noi', 300, 700, .6)], cams=[[1.0, 506, 384], [2.2, 506, 330]],
      say='Lửa bùng lên, tôi chỉ đứng im, khẽ đặt tay lên ngực áo.'),
]
for s in S: s['type'] = 'vv'
NAMES = ['Chí Phèo', 'Bá Kiến', 'Lý Cường', 'Vũ Đại', 'Nam Cao', 'Liên Thiên']
def tts(x):
    for n in sorted(NAMES, key=len, reverse=True):
        x = re.sub(r'(?<!\[\[)(?<![\wÀ-ỹ])' + re.escape(n) + r'(?![\wÀ-ỹ])(?!\]\])', '[[' + n + ']]', x)
    return x
for s in S: s['tts'] = tts(s['say'])
sp = dict(style='vv', full=True, dao_dien=False, grade='none', format='vertical', title='Chí Phèo', part='(Tập 2)', series='LIÊN THIÊN – XUYÊN KHÔNG', badge='TẬP 2/10',
          hook_text='Xuyên không thành Chí Phèo', end_text='CÒN TIẾP', tts=True, speed=0.9, tag='lt-xkcp2', cast=CAST, shots=S,
          thumb=dict(text='Làm thuê trả công', hl='trả công', sub='Xuyên không – Chí Phèo', badge='TẬP 2/10'))
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w'), ensure_ascii=False)
t = json.loads(json.dumps(sp)); t['tts'] = False
for s in t['shots']:
    n = [x for x in re.split(r'(?<=[.?!…])\s+', s['say']) if x]; d = 0.0; se = []
    for x in n: se.append(round(d, 2)); d += .3 * len(x.split()) + .35
    s['dur'] = d + .5; s['_sent'] = se
t['durs'] = [s['dur'] for s in t['shots']]
json.dump(t, open(os.path.join(OUT, 'dry.json'), 'w'), ensure_ascii=False)
print(len(S), 'canh', sum(len(s['say'].split()) for s in S), 'tu', round(sum(t['durs'])), 's')
