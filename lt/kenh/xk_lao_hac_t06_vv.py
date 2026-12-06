"""LIÊN THIÊN – XUYÊN KHÔNG: Lão Hạc, Tập 6/10 «Lá thư vào Nam» (dàn ý: thư con trai ở đồn điền cao su; chuyện thách cưới).
PHÓNG TÁC: việc "tôi" làm và nội dung lá thư là sáng tác. Chi tiết truyện gốc (Nam Cao, 1943), mỗi chi tiết ≥ 2 nguồn (kiểm 05/12 00:30):
[T] toplist.vn bai-tom-tat-van-ban-lao-hac-nam-cao (15 bài, đọc nguyên văn); [J] vietjack tom-tat-lao-hac; [C] loigiaihay van-ban-lao-hac; [H] hoatieu (tập 1–5).
- con trai lão nghèo, không đủ tiền theo lời thách cưới của nhà gái, sinh phẫn chí (T bài 4/13/14, J, C "họ thách nặng quá", "Thằng con lão sinh phẫn chí");
- anh bỏ đi phu đồn điền cao su (T bài 12/13/14, J, H);
- thề khi nào kiếm được bạc trăm mới trở về (T bài 4 "lời thề khi nào kiếm được bạc trăm mới trở về", C "đến lúc có tiền để lấy vợ, mới chịu về");
- đi nhiều năm không về, lão chỉ còn cậu Vàng làm bạn (T bài 12/14, J "nhiều năm không về");
- bão to phá sạch hoa màu (H, T – đã dùng tập 5).
Kiến thức hiện đại: chia mục tiêu lớn thành phần nhỏ có mốc đo được để thấy tiến độ; giữ bản sao thư từ quan trọng. Không nêu con số tiền đã để dành.
ĐÃ BỎ (1 nguồn / chưa đọc được nguyên văn): cô gái đi lấy con trai ông phó lý; lão mang thư con sang nhờ ông giáo xem; "năm sáu năm" / "ba năm" / "hết một hạn công-ta";
trước khi đi con cho lão ba đồng bạc; "thẻ của nó, người ta giữ"; câu "cao su đi dễ khó về" (không thấy trong nguồn đã đọc).
python3 xk_lao_hac_t06_vv.py <thu_muc_ra> -> spec.json + dry.json
"""
import json, os, re, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
CAST = {
    'toi': dict(tag='LÃO HẠC (TÔI)', toc='bac', mat='rau', ao='#8a7a62', quan='#cfc4ac'),
    'giao': dict(tag='ÔNG GIÁO', toc='ngan', mat='kinh', ao='#e8e0d0', quan='#4a4a52'),
    'binh': dict(tag='BINH TƯ', toc='khan', mat='seo', ao='#3a3a42', quan='#2a2a30'),
    'nguoi': dict(tag='NGƯỜI ĐI PHU VỀ', toc='ngan', ao='#6a5a42', quan='#4a3e30'),
    'con': dict(tag='CON TRAI LÃO', toc='ngan', ao='#5a4a3a', quan='#3a3028'),
    'cai': dict(tag='CAI ĐỒN ĐIỀN', toc='non', mau_toc='#e8e0c8', ao='#d8d0b8', quan='#c8c0a8'),
}
C = lambda c, x, **k: dict(c=c, x=x, **k)
V = lambda x, y=700, s=1.0, **k: dict(k='cho', x=x, y=y, s=s, **k)
I = lambda k, x, y=700, s=1.0, **kw: dict(k=k, x=x, y=y, s=s, **kw)
S = [
 dict(bg='nha', cast=[C('toi', 506, s=1.15, expr='surprised', act=[[0, 'run']])], cams=[[1.0, 506, 384], [2.2, 506, 330]],
      say='Tôi là người xuyên không vào thân lão Hạc.'),
 dict(bg='nha_dem', cast=[C('toi', 506, s=1.15, pose='ngoi', expr='surprised', do='thu', act=[[0, 'lac']])], cams=[[1.0, 506, 384], [1.8, 506, 360]],
      say='Lần này, tôi viết thư gọi con về.'),
 dict(bg='lang', cast=[C('nguoi', -120, to=560, mv=.9, expr='normal', do='thu'), C('toi', 820, face=-1, expr='surprised')], nen=3,
      say='Tập trước, tôi đang sống trong thân lão Hạc thì nhận một lá thư từ đồn điền cao su.'),
 dict(bg='san', cast=[C('toi', 360, expr='sad', do='thu'), C('nguoi', 700, face=-1, expr='sad', tay='chia')], icons=[V(560, s=.7)], nen=1, cams=[[1.0, 506, 384]],
      say='Phong bì nhàu nát, mép giấy còn dính đất đỏ.'),
 dict(bg='nha_dem', cast=[C('giao', 400, pose='ngoi', expr='normal', do='thu'), C('toi', 680, face=-1, pose='ngoi', expr='scared', act=[[0, 'run']])], cams=[[1.0, 506, 384], [1.4, 540, 420]],
      say='Tay tôi run quá, tôi nhờ ông giáo đọc to từng chữ.'),
 dict(bg='giay', lines=[dict(t='Truyện gốc:', at=0, fs=56), dict(t='nhà gái thách cưới', at=0, col='#b8442e'), dict(t='nhà lão không đủ tiền', at=0)], icons=[I('tien', 400, 1000, 2.6), I('quan_tien', 640, 1000, 2.6)],
      say='Trong truyện, con trai lão nghèo, không đủ tiền theo lời thách cưới của nhà gái.'),
 dict(bg='lang', cast=[C('con', 900, to=260, mv=.9, face=-1, expr='angry', do='ro')], nen=2,
      say='Anh sinh phẫn chí, bỏ làng đi phu đồn điền cao su.'),
 dict(bg='giay', lines=[dict(t='Lời thề:', at=0, fs=56), dict(t='kiếm đủ bạc trăm', at=0, fs=64, col='#b8442e'), dict(t='mới trở về', at=0, fs=64)], icons=[I('quan_tien', 380, 1000, 2.6), I('tien', 560, 1000, 2.2), I('tien', 680, 1010, 2.2)],
      say='Anh thề khi nào kiếm được bạc trăm mới trở về.'),
 dict(bg='san', cast=[C('toi', 380, pose='ngoi', expr='sad', tay='om')], icons=[V(600, s=.85)], nen=1, cams=[[1.0, 506, 384]],
      say='Anh đi nhiều năm không về, lão chỉ còn cậu Vàng làm bạn.'),
 dict(bg='dong', cast=[C('con', 300, to=620, mv=.7, pose='cui', expr='sad', do='gay'), C('con', 760, pose='cui', expr='sad', tag=False, do='ro'), C('cai', 900, face=-1, expr='angry', do='roi')], nen=0, cams=[[1.0, 506, 384]],
      say='Thư viết, ở đồn điền anh làm từ tờ mờ sáng đến tối mịt.'),
 dict(bg='nha_dem', cast=[C('con', 506, s=1.1, pose='ngoi', expr='cry', do='tien')], icons=[I('den', 760, 700, .7)],
      say='Tiền để dành còn ít lắm, anh chưa dám nghĩ đến ngày về.'),
 dict(bg='nha_dem', cast=[C('giao', 360, pose='ngoi', expr='sad', do='thu'), C('toi', 720, face=-1, pose='ngoi', expr='sad')], cams=[[1.0, 506, 384], [1.8, 400, 420]],
      say='Ông giáo đọc xong, gấp thư lại, thở dài một hơi.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='normal', tay='om')],
      say='Tôi hiểu, cứ chờ đủ bạc trăm, có khi hai bố con không bao giờ gặp lại.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='smug', tay='chi')],
      say='Ở thời tôi, món tiền lớn được chia thành nhiều phần nhỏ, mỗi phần một mốc rõ ràng.'),
 dict(bg='nha_dem', cast=[C('toi', 300, pose='ngoi', expr='normal', do='ong_tre', act=[[0, 'lac']]), C('giao', 720, face=-1, pose='ngoi', expr='surprised')], icons=[I('tien', 500, 700, .6), I('tien', 560, 700, .6, at=0)], cams=[[1.0, 506, 384]],
      say='Tôi dốc ống tre, đổ hết tiền lên chõng, cùng ông giáo đếm từng đồng.'),
 dict(bg='nha_dem', cast=[C('giao', 700, face=-1, pose='ngoi', expr='normal', tay='chi')], icons=[I('so_mo', 380, 640, 1.1)], cams=[[1.0, 506, 384], [1.9, 400, 420]],
      say='Rồi nhờ ông giáo mở sổ thu chi, kẻ thêm một cột riêng cho con.'),
 dict(bg='giay', lines=[dict(t='Bạc trăm = nhiều phần nhỏ', at=0, fs=50, col='#b8442e'), dict(t='Mỗi phiên chợ: một phần', at=0, fs=50, mark='v', col='#2e7a3a'), dict(t='Đếm được ngày về', at=0, fs=56)], icons=[I('so_mo', 400, 1040, 1.7), I('ong_tre', 720, 1040, 2.4)],
      say='Mỗi phiên chợ bỏ riêng một phần, cột ấy cho biết còn bao xa mới đủ.'),
 dict(bg='nha_dem', cast=[C('toi', 360, pose='ngoi', expr='normal', tay='chia'), C('giao', 720, face=-1, pose='ngoi', expr='normal', do='giay', act=[[0, 'gat']])], icons=[I('den', 540, 700, .6)], cams=[[1.0, 506, 384], [1.7, 560, 420]],
      say='Đêm ấy, tôi đọc, ông giáo viết thư trả lời.'),
 dict(bg='giay', lines=[dict(t='Bố khoẻ.', at=0, fs=64), dict(t='Cậu Vàng khoẻ.', at=0, fs=64), dict(t='Vườn vẫn còn nguyên.', at=0, fs=60, col='#2e7a3a')], icons=[V(360, 1040, 2.4), I('thu', 680, 1040, 2.6)],
      say='Dòng đầu: bố vẫn khỏe, cậu Vàng vẫn khỏe, ba sào vườn vẫn còn nguyên.'),
 dict(bg='giay', lines=[dict(t='Hết hạn thì về.', at=0, fs=64, col='#b8442e'), dict(t='Đừng ký thêm.', at=0, fs=64, mark='x', col='#b8442e')], icons=[I('thu', 506, 1040, 3.0)],
      say='Dòng sau: hết hạn thì về, đừng ký thêm hạn nào nữa.'),
 dict(bg='giay', lines=[dict(t='Tiền cưới:', at=0, fs=60), dict(t='bố con mình', at=0, fs=64, col='#2e7a3a'), dict(t='cùng lo', at=0, fs=64, col='#2e7a3a')], icons=[I('quang_ganh', 506, 1080, 1.5)],
      say='Tiền cưới vợ, bố con mình cùng lo, không ai phải gánh một mình.'),
 dict(bg='dong', cast=[C('toi', 380, pose='cui', expr='happy', do='ro', act=[[0, 'gat']])], icons=[I('quang_ganh', 720, 700, .55)], nen=1, cams=[[1.0, 506, 384]],
      say='Tôi không kể khổ, chỉ kể việc: vườn trồng gì, bán ở chợ nào.'),
 dict(bg='nha_dem', cast=[C('giao', 506, s=1.1, pose='ngoi', expr='surprised', do='giay')],
      say='Ông giáo hỏi sao không than vài câu cho con thương.'),
 dict(bg='nha_dem', cast=[C('toi', 460, s=1.1, pose='ngoi', expr='happy', tay='chi')], cams=[[1.0, 506, 384], [1.9, 470, 400]],
      say='Tôi bảo, than thì con lo, kể việc thì con thấy đường về.'),
 dict(bg='nha_dem', cast=[C('giao', 360, pose='ngoi', expr='normal', do='giay'), C('toi', 720, face=-1, pose='ngoi', expr='normal', do='thu')],
      say='Tôi nhờ ông chép thêm một bản, cất vào ống tre ở nhà.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='normal', do='giay', tay='chi')],
      say='Đường vào Nam xa lắm, thư thất lạc thì còn bản chép để gửi lại.'),
 dict(bg='lang', cast=[C('toi', -100, to=380, mv=.9, expr='normal', do='thu'), C('nguoi', 720, face=-1, expr='normal', do='ro')], nen=4,
      say='Sáng sớm hôm sau, tôi ra đầu làng tìm người đi phu sắp quay vào Nam.'),
 dict(bg='lang', cast=[C('toi', 380, expr='happy', do='ro', act=[[0, 'gat']]), C('nguoi', 680, face=-1, expr='happy', do='thu')], nen=3, cams=[[1.0, 506, 384], [1.7, 520, 420]],
      say='Tôi biếu anh bó rau muống, nhờ anh cầm thư trao tận tay con.'),
 dict(bg='san', cast=[C('binh', 700, face=-1, expr='smug', tay='chi', act=[[0, 'lac']]), C('toi', 330, expr='normal')], icons=[I('quang_ganh', 860, 700, .45)], nen=0, cams=[[1.0, 506, 384]],
      say='Binh Tư đứng tựa gánh rau, cười khẩy bảo gửi thư chỉ tốn công.'),
 dict(bg='san', cast=[C('toi', 506, s=1.1, expr='normal', tay='chia')], nen=1, cams=[[1.0, 506, 384], [1.8, 506, 380]],
      say='Tôi bảo hắn, người đi xa chỉ cần biết nhà còn chờ là đủ sức về.'),
 dict(bg='lang', cast=[C('binh', 300, to=880, mv=.9, expr='sad', do='ro')], nen=3,
      say='Binh Tư không cãi nữa, lặng lẽ gánh rau đi chợ huyện.'),
 dict(bg='san', cast=[C('toi', 360, pose='ngoi', expr='happy', tay='chia')], icons=[V(600, s=.9)], nen=0, cams=[[1.0, 506, 384]],
      say='Chiều ấy, tôi ngồi bên cậu Vàng, kể cho nó nghe về cậu chủ ở phương Nam.'),
 dict(bg='san', icons=[V(506, s=1.1)], nen=0, cams=[[1.0, 506, 384], [1.9, 506, 520]],
      say='Cậu Vàng vẫy đuôi rối rít, như hiểu hết từng câu.'),
 dict(bg='nha_dem', cast=[C('giao', 506, s=1.1, pose='ngoi', expr='happy', tay='chi')], icons=[I('so_mo', 506, 700, .9)],
      say='Tối đó ông giáo cộng sổ, bảo cứ đà này, cuối năm đủ gửi con tiền lộ phí về quê.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='scared', tay='om')],
      say='Nhưng tôi biết, cột tiền ấy chỉ đầy khi vườn rau còn sống.'),
 dict(bg='mua', cast=[C('toi', 506, expr='cry')],
      say='Tôi nhớ, trong truyện, một trận bão to phá sạch cả vườn lão Hạc.'),
 dict(bg='ngo_dem', cast=[C('toi', 380, expr='scared', look=-1)], nen=0, mua=.5, cams=[[1.0, 506, 384], [1.6, 506, 300]],
      say='Đêm ấy gió đổi hướng, bụi tre đầu ngõ rạp hẳn xuống.'),
 dict(bg='dong', cast=[C('toi', -100, to=600, mv=.95, run=True, expr='scared', do='den')], nen=0, mua=1.5,
      say='Phía chân trời, mây đen ùn ùn kéo về.'),
 dict(bg='dong', cast=[C('toi', 506, s=1.15, expr='scared', act=[[0, 'run']])], icons=[V(760, s=.8)], nen=0, mua=1.3, cams=[[1.0, 506, 384], [1.8, 506, 360]],
      say='Tôi đứng giữa vườn, nhìn từng luống rau, tim đập thình thịch.'),
]
for s in S: s['type'] = 'vv'
NAMES = ['Hạc', 'Vàng', 'Binh Tư', 'Nam Cao', 'Liên Thiên']
def tts(x):
    for n in sorted(NAMES, key=len, reverse=True):
        x = re.sub(r'(?<!\[\[)(?<![\wÀ-ỹ])' + re.escape(n) + r'(?![\wÀ-ỹ])(?!\]\])', '[[' + n + ']]', x)
    return x
for s in S: s['tts'] = tts(s['say'])
sp = dict(style='vv', full=True, dao_dien=False, grade='none', format='vertical', title='Lão Hạc', part='(Tập 6)', series='LIÊN THIÊN – XUYÊN KHÔNG', badge='TẬP 6/10',
          hook_text='Xuyên không thành lão Hạc', end_text='CÒN TIẾP', tts=True, speed=0.9, tag='lt-xklh6', cast=CAST, shots=S,
          thumb=dict(text='Thư gọi con', hl='gọi con', sub='Xuyên không – Lão Hạc', badge='TẬP 6/10'))
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w'), ensure_ascii=False)
t = json.loads(json.dumps(sp)); t['tts'] = False
for s in t['shots']:
    n = [x for x in re.split(r'(?<=[.?!…])\s+', s['say']) if x]; d = 0.0; se = []
    for x in n: se.append(round(d, 2)); d += .3 * len(x.split()) + .35
    s['dur'] = d + .5; s['_sent'] = se
t['durs'] = [s['dur'] for s in t['shots']]
json.dump(t, open(os.path.join(OUT, 'dry.json'), 'w'), ensure_ascii=False)
print(len(S), 'canh', sum(len(s['say'].split()) for s in S), 'tu', round(sum(t['durs'])), 's')
