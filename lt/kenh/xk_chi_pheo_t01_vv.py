"""LIÊN THIÊN – XUYÊN KHÔNG: Chí Phèo, Tập 1/10 «Đổ chai rượu» (mở đầu tác phẩm thứ hai, sau Lão Hạc).
PHÓNG TÁC: đổ rượu, trả đồng bạc, đi xin việc, quét sân đình, Lý Cường chặn ngõ là sáng tác. Chi tiết truyện gốc (Nam Cao, 1941), mỗi chi tiết ≥ 2 nguồn (kiểm 08/12):
- mở truyện Chí vừa đi vừa chửi trời, chửi đời, chửi cả làng Vũ Đại mà không ai chửi lại (SGK Ngữ văn 11 nguyên văn; vietjack tóm tắt Chí Phèo);
- Chí bị bỏ rơi ở cái lò gạch cũ, lớn lên làm canh điền cho nhà Bá Kiến, hiền lành (vietjack; loigiaihay tóm tắt);
- bà ba Bá Kiến gọi Chí lên bóp chân, Chí thấy nhục; Bá Kiến ghen, đẩy Chí đi tù (vietjack; loigiaihay);
- ở tù bảy, tám năm về: đầu trọc lốc, răng cạo trắng hớn, mặt đen mà rất cơng cơng, hai mắt gườm gườm, ngực phanh, chạm trổ rồng phượng
  với một ông tướng cầm chùy (SGK nguyên văn; vietjack phân tích ngoại hình);
- Chí đến cổng nhà Bá Kiến ăn vạ; Bá Kiến ngọt nhạt, mời vào, cho một đồng bạc, sau sai đi đòi nợ Đội Tảo; phương châm "mềm nắn rắn buông"
  (SGK nguyên văn; vietjack; loigiaihay);
- Lý Cường là con trai Bá Kiến (SGK nguyên văn; vietjack);
- giấc mơ thời hiền lành: gia đình nho nhỏ, chồng cuốc mướn cày thuê, vợ dệt vải, nuôi một con lợn (SGK nguyên văn; loigiaihay phân tích).
ĐÃ BỎ: cảnh rạch mặt ăn vạ (không tả chi tiết), mọi chi tiết giết người/cái chết ở cuối truyện gốc.
Kiến thức hiện đại: bỏ rượu là bước đầu làm lại đời; "tiền đưa trước" là cách mua người; người ra tù muốn được tin phải cho thấy việc làm.
python3 xk_chi_pheo_t01_vv.py <thu_muc_ra> -> spec.json + dry.json
"""
import json, os, re, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
CAST = {
    'toi': dict(tag='CHÍ PHÈO (TÔI)', toc='troc_loc', mat='seo', da='#c8956a', ao='#4a3a2e', quan='#3a3028'),
    'chi': dict(tag='CHÍ THỜI TRẺ', toc='ngan', ao='#8a7a62', quan='#cfc4ac'),
    'kien': dict(tag='BÁ KIẾN', toc='khan', mat='rau', ao='#3a2a4a', dai=True, quan='#e8e0d0'),
    'cuong': dict(tag='LÝ CƯỜNG', toc='khan', ao='#6a2a2a', quan='#2a2a30'),
    'baba': dict(tag='BÀ BA', toc='mai', ao='#b04a5a', dai=True, quan='#2a2a30'),
    'ba': dict(tag='BÀ HÀNG NƯỚC', toc='non', mau_toc='#c8a060', ao='#7a5a4a', quan='#3e3a34'),
    'ong': dict(tag='ÔNG LÃO', toc='bac', mat='rau', ao='#6a5a42', quan='#cfc4ac'),
    'tre': dict(tag='TRẺ CON', toc='ngan', ao='#9a6a3a', quan='#4a3e30'),
    'tay': dict(tag='TAY CHÂN', toc='khan', ao='#2a2a30', quan='#2a2a30'),
}
C = lambda c, x, **k: dict(c=c, x=x, **k)
I = lambda k, x, y=700, s=1.0, **kw: dict(k=k, x=x, y=y, s=s, **kw)
S = [
 dict(bg='lang', cast=[C('toi', 506, s=1.15, expr='surprised', act=[[0, 'run']])], cams=[[1.0, 506, 384], [2.2, 506, 330]], nen=0,
      say='Tôi là người xuyên không vào thân Chí Phèo.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='surprised')],
      say='Vừa xong chuyện lão Hạc, tôi mở mắt ra đã đứng giữa làng Vũ Đại.'),
 dict(bg='ngo', cast=[C('toi', 300, to=640, mv=1.2, expr='angry', do='chai', act=[[0, 'lac']])], nen=0,
      say='Miệng tôi đang chửi, chửi trời, chửi đời, chửi cả làng, giọng lè nhè hơi rượu.'),
 dict(bg='ngo', cast=[C('toi', 506, s=1.1, expr='surprised', do='chai')], cams=[[1.0, 506, 384], [1.8, 506, 340]], nen=0,
      say='Tôi giật mình ngậm miệng lại, tay vẫn còn cầm một chai rượu.'),
 dict(bg='lang', cast=[C('toi', 700, face=-1, expr='surprised', do='chai')], nen=0,
      say='Cả xóm im phăng phắc, cửa nhà nào cũng đóng sập.'),
 dict(bg='mua', cast=[C('toi', 506, s=1.1, expr='angry', do='chai')],
      say='Trong truyện, Chí Phèo chửi cả làng mà chẳng ai thèm chửi lại.'),
 dict(bg='ngo', cast=[C('toi', 460, pose='cui', expr='surprised')], mua=0, nen=0, cams=[[1.0, 506, 384], [1.8, 480, 440]],
      say='Tôi cúi nhìn mình trong vũng nước bên đường.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.25, expr='angry')], cams=[[1.0, 506, 384], [2.4, 506, 300]],
      say='Đầu trọc lốc, răng cạo trắng hớn, mặt đen mà rất cơng cơng, hai mắt gườm gườm.'),
 dict(bg='giay', lines=[dict(t='Ngực phanh', at=0, fs=60), dict(t='chạm trổ rồng phượng', at=0, fs=54, col='#b8442e'), dict(t='ông tướng cầm chùy', at=0, fs=54, col='#b8442e')], icons=[I('chai', 506, 1060, 2.0)],
      say='Ngực phanh ra, đầy những nét chạm trổ rồng phượng với một ông tướng cầm chùy.'),
 dict(bg='mua', cast=[C('toi', 506, s=1.1, expr='normal')],
      say='Nam Cao tả Chí đúng như thế, sau bảy, tám năm ở tù về.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='sad', tay='om')],
      say='Tôi nhớ lại phần đầu truyện, mà thấy lạnh cả gáy.'),
 dict(bg='mua', cast=[C('chi', 506, s=.75, pose='ngoi', expr='cry', tag=False)],
      say='Chí Phèo vốn là đứa trẻ bị bỏ rơi trong một cái lò gạch cũ.'),
 dict(bg='dong', cast=[C('chi', 440, pose='cui', expr='normal', do='gay', act=[[0, 'gat']])], nen=1,
      say='Lớn lên, anh đi làm canh điền cho nhà Bá Kiến, hiền như đất.'),
 dict(bg='nha_giau', cast=[C('baba', 320, pose='ngoi', expr='happy', tay='chi'), C('chi', 720, face=-1, expr='sad', tay='om')], cams=[[1.0, 506, 384]],
      say='Bà ba nhà Bá Kiến hay gọi anh lên bóp chân, anh chỉ thấy nhục.'),
 dict(bg='mua', cast=[C('kien', 340, expr='angry', tay='chi'), C('chi', 720, face=-1, expr='cry')], cams=[[1.0, 506, 384]],
      say='Bá Kiến ghen, đẩy anh vào tù.'),
 dict(bg='mua', cast=[C('toi', 506, s=1.1, expr='angry', do='chai')],
      say='Ra tù, anh thành con quỷ dữ của làng, sống bằng rượu và làm tay sai cho chính Bá Kiến.'),
 dict(bg='ngo', cast=[C('toi', 460, expr='angry', do='chai', act=[[0, 'lac']])], nen=0, cams=[[1.0, 506, 384], [1.8, 500, 420]],
      say='Tôi nhìn chai rượu trong tay, rồi dốc ngược, đổ hết xuống rãnh.'),
 dict(bg='giay', lines=[dict(t='Muốn sống đời khác', at=0, fs=58), dict(t='BỎ RƯỢU TRƯỚC', at=0, fs=64, mark='v', col='#2e7a3a')], icons=[I('chai', 506, 1060, 2.0)],
      say='Bỏ rượu là việc đầu tiên tôi phải làm, nếu muốn sống một đời khác.'),
 dict(bg='cong_giau', cast=[C('toi', -100, to=420, mv=.9, expr='normal')],
      say='Chưa kịp đi đâu, tôi đã thấy mình đứng trước cổng nhà Bá Kiến.'),
 dict(bg='mua', cast=[C('toi', 506, s=1.1, expr='angry', act=[[0, 'nhay']])],
      say='Trong truyện, Chí đến đây để ăn vạ, chửi rống lên giữa cổng.'),
 dict(bg='cong_giau', cast=[C('toi', 400, expr='normal', tay='om')], cams=[[1.0, 506, 384], [1.8, 440, 400]],
      say='Lần này, tôi chỉ đứng im, không chửi một tiếng.'),
 dict(bg='cong_giau', cast=[C('kien', 1100, to=700, mv=.9, face=-1, expr='happy'), C('toi', 300, expr='normal')],
      say='Cổng mở, Bá Kiến bước ra, giọng ngọt như mía lùi.'),
 dict(bg='cong_giau', cast=[C('kien', 700, face=-1, expr='happy', tay='chia'), C('toi', 300, expr='surprised')], cams=[[1.0, 506, 384]],
      say='Lão gọi, anh Chí ấy à, sao không vào tôi chơi.'),
 dict(bg='nha_giau', cast=[C('kien', 700, face=-1, pose='ngoi', expr='happy', tay='chi'), C('toi', 300, pose='ngoi', expr='normal')], icons=[I('chai', 500, 700, .5)], cams=[[1.0, 506, 384]],
      say='Lão sai người bưng rượu ra, mời tôi vào nhà ngồi.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='smug', tay='chi')],
      say='Tôi biết thừa câu lão vẫn dạy con, mềm nắn rắn buông.'),
 dict(bg='nha_giau', cast=[C('kien', 640, face=-1, pose='ngoi', expr='happy', do='tien'), C('toi', 300, pose='ngoi', expr='surprised')], cams=[[1.0, 506, 384], [1.6, 480, 400]],
      say='Lão hỏi han mấy câu, rồi dúi vào tay tôi một đồng bạc.'),
 dict(bg='nha_giau', cast=[C('kien', 700, face=-1, pose='ngoi', expr='smug', tay='chi'), C('toi', 300, pose='ngoi', expr='normal', do='tien')], cams=[[1.0, 506, 384]],
      say='Lão bảo, anh đi đòi giúp tôi món nợ nhà Đội Tảo, xong tôi còn thưởng.'),
 dict(bg='nha_giau', cast=[C('toi', 340, pose='ngoi', s=1.1, expr='normal', do='tien')], cams=[[1.0, 506, 384], [1.8, 400, 380]],
      say='Tôi nhìn đồng bạc, rồi nhìn đôi mắt cười mà không cười của lão.'),
 dict(bg='giay', lines=[dict(t='Tiền đưa trước', at=0, fs=60), dict(t='= dây buộc người', at=0, fs=60, mark='x', col='#b8442e')], icons=[I('tien', 506, 1060, 2.2)],
      say='Ở thời tôi, cái này gọi là mua người, trả trước một ít, rồi buộc bằng nợ ân tình.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='sad')],
      say='Nhận đồng bạc này, mai tôi sẽ phải đi đòi nợ thuê cho lão.'),
 dict(bg='sao', cast=[C('kien', 506, s=1.1, expr='smug')],
      say='Rồi cả làng sẽ ghét Chí, còn tay lão thì vẫn sạch.'),
 dict(bg='nha_giau', cast=[C('toi', 340, expr='normal', act=[[0, 'gat']]), C('kien', 700, face=-1, pose='ngoi', expr='surprised')], icons=[I('tien', 520, 700, .5)], cams=[[1.0, 506, 384]],
      say='Tôi đặt đồng bạc lại lên khay, cúi đầu chào.'),
 dict(bg='nha_giau', cast=[C('toi', 340, expr='normal', tay='chi'), C('kien', 700, face=-1, pose='ngoi', expr='surprised')], cams=[[1.0, 506, 384], [1.6, 440, 400]],
      say='Tôi bảo, con không uống rượu nữa, cũng không đi đòi nợ cho ai.'),
 dict(bg='nha_giau', cast=[C('kien', 600, face=-1, pose='ngoi', s=1.1, expr='happy', act=[[0, 'gat']])], cams=[[1.0, 506, 384], [1.8, 600, 360]],
      say='Bá Kiến sững lại một giây, rồi cười khà khà, bảo anh Chí hôm nay lạ thật.'),
 dict(bg='cong_giau', cast=[C('toi', 500, to=-150, mv=1.0, expr='normal'), C('kien', 820, face=-1, expr='angry', tay='chi')],
      say='Tôi quay ra, nghe sau lưng tiếng lão gọi con trai, giọng đã lạnh tanh.'),
 dict(bg='ngo', cast=[C('toi', 460, expr='sad', tay='om')], nen=0, cams=[[1.0, 506, 384], [1.8, 480, 420]],
      say='Ra đến ngõ, bụng tôi réo lên, trong túi không có lấy một xu.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='sad')],
      say='Từ chối tiền của Bá Kiến thì dễ, kiếm được bữa cơm mới khó.'),
 dict(bg='lang', cast=[C('toi', -120, to=460, mv=.9, expr='normal')], nen=3,
      say='Tôi ghé từng nhà xin làm thuê, cuốc đất, gánh nước, việc gì cũng được.'),
 dict(bg='hang_com', cast=[C('ba', 700, face=-1, expr='surprised', do='bat', act=[[0, 'run']]), C('toi', 300, expr='happy', tay='chia')], cams=[[1.0, 506, 384]],
      say='Bà hàng nước vừa thấy tôi đã vội vàng dọn hàng.'),
 dict(bg='lang', cast=[C('ong', 700, face=-1, expr='angry', do='gay'), C('toi', 300, expr='sad')], nen=0, cams=[[1.0, 506, 384]],
      say='Một ông lão đang bổ củi, thấy bóng tôi liền đóng sập cổng.'),
 dict(bg='ngo', cast=[C('tre', 620, to=1150, mv=1.2, run=True, s=.8, expr='surprised', tag=False), C('tre', 760, to=1250, mv=1.2, run=True, s=.8, expr='surprised', tag=False), C('toi', 300, expr='sad')], nen=0, cams=[[1.0, 506, 384]],
      say='Mấy đứa trẻ thấy tôi thì ù té chạy, vừa chạy vừa la, Chí Phèo đến.'),
 dict(bg='mua', cast=[C('toi', 506, s=1.1, expr='sad', tay='om')],
      say='Trong mắt làng Vũ Đại, Chí Phèo đã không còn là người.'),
 dict(bg='dinh', cast=[C('toi', 420, pose='ngoi', expr='sad', tay='om')], nen=0, cams=[[1.0, 506, 384], [1.8, 440, 440]],
      say='Tôi ngồi bệt xuống bậc đình, vừa mệt vừa đói.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='normal', tay='chi')],
      say='Cái tiếng con quỷ dữ bám chặt lấy tôi, việc gì cũng khó.'),
 dict(bg='giay', lines=[dict(t='Muốn được tin', at=0, fs=60), dict(t='cho người ta THẤY', at=0, fs=58, mark='v', col='#2e7a3a'), dict(t='đừng chỉ hứa', at=0, fs=58, mark='x', col='#b8442e')], icons=[I('gay', 506, 1060, 2.0)],
      say='Muốn người ta tin, phải để họ thấy mình làm, chứ không phải nghe mình hứa.'),
 dict(bg='dinh', cast=[C('toi', 300, to=640, mv=1.4, pose='cui', expr='normal', do='gay')], nen=0,
      say='Tôi nhặt cái chổi tre ai bỏ bên đường, quét sạch khoảng sân đình.'),
 dict(bg='lang', cast=[C('toi', -120, to=520, mv=1.0, expr='normal', do='ro')], nen=2,
      say='Rồi tôi gánh nước đổ đầy chum cho mấy nhà ven đường, không đòi một xu.'),
 dict(bg='lang', cast=[C('ba', 260, expr='surprised'), C('ong', 600, expr='normal', do='gay'), C('toi', 900, face=-1, expr='normal', do='ro', tag=False)], nen=0, cams=[[1.0, 506, 384]],
      say='Mấy người đứng xa nhìn, xì xào, chẳng ai dám lại gần.'),
 dict(bg='dong', cast=[C('toi', 460, pose='cui', expr='sad', act=[[0, 'gat']])], nen=0, cams=[[1.0, 506, 384], [1.8, 480, 440]],
      say='Chiều xuống, tôi lần ra bờ sông, vục nước uống cho đỡ đói.'),
 dict(bg='mua', cast=[C('chi', 506, s=1.1, expr='happy')],
      say='Tôi nhớ giấc mơ của Chí hồi còn hiền lành trong truyện.'),
 dict(bg='giay', lines=[dict(t='Chồng cày thuê', at=0, fs=60), dict(t='Vợ dệt vải', at=0, fs=60), dict(t='Nuôi một con lợn', at=0, fs=60, col='#2e7a3a')], icons=[I('quang_ganh', 506, 1080, 1.4)],
      say='Một gia đình nho nhỏ, chồng cuốc mướn cày thuê, vợ dệt vải, nuôi một con lợn.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.15, expr='smug', tay='chi')], cams=[[1.0, 506, 384], [2.0, 506, 330]],
      say='Giấc mơ ấy, tôi nhất định giữ cho bằng được.'),
 dict(bg='ngo_dem', cast=[C('cuong', 640, face=-1, expr='smug', tay='chi'), C('tay', 900, face=-1, expr='angry', tag=False), C('toi', 260, expr='surprised')], nen=0, cams=[[1.0, 506, 384]],
      say='Nhưng lúc quay về, tôi thấy Lý Cường đứng chặn ở đầu ngõ, sau lưng là mấy tên tay chân.'),
 dict(bg='ngo_dem', cast=[C('cuong', 640, face=-1, s=1.1, expr='smug', tay='chi'), C('toi', 260, expr='surprised')], nen=0, cams=[[1.0, 506, 384], [1.8, 600, 360]],
      say='Hắn cười nhạt, bảo cha hắn mời tôi đến nói chuyện, lần này không có rượu.'),
]
for s in S: s['type'] = 'vv'
NAMES = ['Chí Phèo', 'Bá Kiến', 'Lý Cường', 'Đội Tảo', 'Vũ Đại', 'Hạc', 'Nam Cao', 'Liên Thiên']
def tts(x):
    for n in sorted(NAMES, key=len, reverse=True):
        x = re.sub(r'(?<!\[\[)(?<![\wÀ-ỹ])' + re.escape(n) + r'(?![\wÀ-ỹ])(?!\]\])', '[[' + n + ']]', x)
    return x
for s in S: s['tts'] = tts(s['say'])
sp = dict(style='vv', full=True, dao_dien=False, grade='none', format='vertical', title='Chí Phèo', part='(Tập 1)', series='LIÊN THIÊN – XUYÊN KHÔNG', badge='TẬP 1/10',
          hook_text='Xuyên không thành Chí Phèo', end_text='CÒN TIẾP', tts=True, speed=0.9, tag='lt-xkcp1', cast=CAST, shots=S,
          thumb=dict(text='Đổ chai rượu', hl='chai rượu', sub='Xuyên không – Chí Phèo', badge='TẬP 1/10'))
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w'), ensure_ascii=False)
t = json.loads(json.dumps(sp)); t['tts'] = False
for s in t['shots']:
    n = [x for x in re.split(r'(?<=[.?!…])\s+', s['say']) if x]; d = 0.0; se = []
    for x in n: se.append(round(d, 2)); d += .3 * len(x.split()) + .35
    s['dur'] = d + .5; s['_sent'] = se
t['durs'] = [s['dur'] for s in t['shots']]
json.dump(t, open(os.path.join(OUT, 'dry.json'), 'w'), ensure_ascii=False)
print(len(S), 'canh', sum(len(s['say'].split()) for s in S), 'tu', round(sum(t['durs'])), 's')
