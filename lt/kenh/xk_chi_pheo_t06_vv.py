"""LIÊN THIÊN – XUYÊN KHÔNG: Chí Phèo, Tập 6/10 «Bát cháo hành».
PHÓNG TÁC: bà cô đến lều, bà hàng nước trông, nước muối đường, lau người nước ấm, trả nồi kèm trứng, bà cô nhờ dựng rào,
Bá Kiến tung tin bờ đắp sai chỗ là sáng tác. Chi tiết truyện gốc (Nam Cao, 1941), mỗi chi tiết ≥ 2 nguồn (kiểm 08/12):
- Chí ốm, Thị Nở nấu bát cháo hành mang sang (SGK Ngữ văn 11 nguyên văn; vietjack phân tích Thị Nở; loigiaihay tóm tắt);
- Ăn cháo, Chí thấy mắt ươn ướt, lần đầu thèm lương thiện, muốn làm hòa với mọi người (SGK nguyên văn; vietjack phân tích Thị Nở; loigiaihay tóm tắt);
- Bà cô ngăn cấm Thị Nở đến với Chí (SGK nguyên văn; vietjack tóm tắt; vietjack phân tích Thị Nở);
- Cả làng sợ, tránh mặt Chí (SGK nguyên văn; vietjack tóm tắt).
ĐÃ BỎ: lời bà cô xỉ vả trong truyện gốc, đoạn Chí say cầm dao, rạch mặt, đâm chém, cái chết.
Kiến thức hiện đại (không hứa chữa bệnh): sốt ra mồ hôi thì bù nước, nước sôi để nguội thêm chút muối và đường (theo tỉ lệ
WHO ~ 1 lít nước : nửa thìa cà phê muối : 6 thìa cà phê đường → nửa lít: nhúm muối nhỏ, 3 thìa đường); lau người bằng nước ấm,
không nước lạnh; sốt không lui, mê man thì mời thầy thuốc ngay; ốm dậy nghỉ cho lại sức.
python3 xk_chi_pheo_t06_vv.py <thu_muc_ra> -> spec.json + dry.json
"""
import json, os, re, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
CAST = {
    'toi': dict(tag='CHÍ PHÈO (TÔI)', toc='troc_loc', mat='seo', da='#c8956a', ao='#4a3a2e', quan='#3a3028', xam=True),
    'kien': dict(tag='BÁ KIẾN', toc='khan', mat='rau', ao='#3a2a4a', dai=True, quan='#e8e0d0'),
    'cuong': dict(tag='LÝ CƯỜNG', toc='khan', ao='#6a2a2a', quan='#2a2a30'),
    'khach': dict(tag='KỲ MỤC', toc='khan', mat='ria', ao='#2a3a5a', dai=True, quan='#e8e0d0'),
    'td': dict(tag='TÁ ĐIỀN GIÀ', toc='bac', ao='#7a6a52', quan='#cfc4ac'),
    'td2': dict(tag='TÁ ĐIỀN', toc='ngan', ao='#5a6a4a', quan='#cfc4ac'),
    'ba': dict(tag='BÀ HÀNG NƯỚC', toc='non', mau_toc='#c8a060', ao='#7a5a4a', quan='#3e3a34'),
    'ong': dict(tag='ÔNG LÃO', toc='bac', mat='rau', ao='#6a5a42', quan='#cfc4ac'),
    'co': dict(tag='BÀ CÔ THỊ NỞ', toc='bac', ao='#4a4a5a', quan='#3e3a34', dai=True),
    'tc': dict(tag='TAY CHÂN', toc='ngan', ao='#2a2a2a', quan='#2a2a30'),
    'no': dict(tag='THỊ NỞ', toc='mai', ao='#8a6a8a', dai=True, quan='#3e3a34'),
}
C = lambda c, x, **k: dict(c=c, x=x, **k)
I = lambda k, x, y=700, s=1.0, **kw: dict(k=k, x=x, y=y, s=s, **kw)
P2 = [[1.0, 506, 384]]
S = [
 dict(bg='lang', cast=[C('toi', 506, s=1.15, expr='surprised', act=[[0, 'run']])], cams=[[1.0, 506, 384], [2.2, 506, 330]], nen=0,
      say='Tôi là người xuyên không vào thân Chí Phèo.'),
 dict(bg='leu_dem', cast=[C('toi', 460, y=660, pose='nam', s=1.1, expr='sad', act=[[0, 'run']])], cams=[[1.0, 506, 384], [1.8, 460, 420]],
      say='Tập trước, tôi đắp bờ sông đổi đất dựng lều, rồi ốm sốt, Thị Nở mang cháo hành đến.'),
 dict(bg='leu_dem', cast=[C('no', 600, face=-1, s=1.1, expr='scared', do='noi', act=[[0, 'nhay']])], cams=[[1.0, 506, 384], [1.8, 580, 400]],
      say='Tiếng bà cô gọi mỗi lúc một gần, Thị Nở cuống quýt đặt nồi cháo xuống bậc cửa.'),
 dict(bg='leu_dem', cast=[C('toi', 300, y=660, pose='nam', expr='sad'), C('no', 720, face=-1, expr='scared')], cams=P2,
      say='Tôi gượng ngóc đầu dậy, bảo thị cứ về đi, đừng để bà cô lo.'),
 dict(bg='leu_dem', cast=[C('no', 600, face=-1, s=1.1, expr='sad', act=[[0, 'lac']])], cams=[[1.0, 506, 384], [1.8, 580, 400]],
      say='Thị lắc đầu, bảo anh nóng như hòn than thế này, bỏ về sao được.'),
 dict(bg='leu_dem', cast=[C('co', 1200, to=720, mv=1.2, face=-1, expr='angry', do='den'), C('no', 320, expr='scared')], cams=P2,
      say='Bà cô cầm đèn hớt hải đi tới, thấy cháu đứng trước lều tôi thì đứng sững lại.'),
 dict(bg='leu_dem', cast=[C('co', 600, face=-1, s=1.1, expr='angry', do='gay', act=[[0, 'nhay']])], cams=[[1.0, 506, 384], [1.8, 580, 380]],
      say='Bà giơ cây gậy tre lên, quát con Nở về ngay.'),
 dict(bg='leu_dem', cast=[C('toi', 460, y=660, pose='nam', s=1.1, expr='sad', act=[[0, 'gat']])], cams=[[1.0, 506, 384], [1.8, 460, 420]],
      say='Tôi không ngồi dậy nổi, chỉ chắp tay thưa, cháu bà mang cháo cho người ốm thôi ạ.'),
 dict(bg='leu_dem', cast=[C('ba', -300, to=320, mv=1.2, expr='normal', do='noi'), C('co', 720, face=-1, expr='surprised', do='gay')], cams=P2,
      say='Đúng lúc ấy, bà hàng nước xách ấm nước đi tới, vì ông lão đã báo tin tôi ốm.'),
 dict(bg='leu_dem', cast=[C('ba', 320, expr='happy', tay='chia'), C('co', 720, face=-1, expr='normal', do='gay')], cams=P2,
      say='Bà bảo bà cô, có tôi ở đây trông, bà cứ yên tâm, chẳng ai nói được gì.'),
 dict(bg='leu_dem', cast=[C('co', 560, face=-1, s=1.1, expr='normal', do='gay', act=[[0, 'lac']])], cams=[[1.0, 506, 384], [2.0, 360, 440]],
      say='Bà cô hạ gậy, nhìn quanh, thấy chum nước cạn, bếp tro nguội lạnh.'),
 dict(bg='leu_dem', cast=[C('co', 600, face=-1, s=1.1, pose='ngoi', expr='sad')], cams=[[1.0, 506, 384], [1.8, 580, 400]],
      say='Bà thở dài, ngồi xuống chõng tre ngoài hiên, bảo thôi, cho nó ăn xong rồi về.'),
 dict(bg='leu_dem', cast=[C('no', 560, face=-1, s=1.1, pose='ngoi', expr='happy', do='bat')], cams=[[1.0, 506, 384], [1.8, 560, 420]],
      say='Thị Nở múc cháo ra bát, cháo trắng, hành xanh, thơm cả túp lều.'),
 dict(bg='giay', lines=[dict(t='Bát cháo hành', at=0, fs=62), dict(t='LẦN ĐẦU', at=0, fs=72, mark='v', col='#2e7a3a'), dict(t='được người chăm', at=0, fs=58)], icons=[I('noi', 506, 1080, 1.6)],
      say='Trong truyện, bát cháo hành của Thị Nở là lần đầu Chí được người khác chăm cho.'),
 dict(bg='mua', cast=[C('toi', 506, s=1.1, expr='sad', do='bat')],
      say='Ăn xong, Chí thấy mắt ươn ướt, và lần đầu thèm được làm người lương thiện.'),
 dict(bg='leu_dem', cast=[C('toi', 460, pose='ngoi', s=1.15, expr='happy', do='bat')], cams=[[1.0, 506, 384], [2.2, 460, 360]],
      say='Bây giờ cầm bát cháo trong tay, tôi hiểu vì sao.'),
 dict(bg='leu_dem', cast=[C('toi', 460, pose='ngoi', s=1.1, expr='happy', do='bat', act=[[0, 'gat'], [1, 'gat']])], cams=[[1.0, 506, 384], [1.8, 460, 420]],
      say='Cháo nóng, hành cay, ăn hết bát, mồ hôi tôi vã ra như tắm.'),
 dict(bg='leu_dem', cast=[C('toi', 300, pose='ngoi', expr='normal', tay='chia'), C('ba', 720, face=-1, expr='normal', do='noi')], cams=P2,
      say='Tôi nhờ bà hàng nước đun giúp một nồi nước sôi, để nguội.'),
 dict(bg='giay', lines=[dict(t='Sốt ra mồ hôi', at=0, fs=60), dict(t='BÙ NƯỚC', at=0, fs=72, mark='v', col='#2e7a3a'), dict(t='thêm muối và đường', at=0, fs=54)], icons=[I('noi', 506, 1080, 1.6)],
      say='Ở thời tôi, sốt ra nhiều mồ hôi thì phải bù nước, thêm chút muối và đường.'),
 dict(bg='leu_dem', cast=[C('toi', 300, pose='ngoi', expr='normal', tay='chi'), C('no', 720, face=-1, expr='surprised', do='bat')], cams=P2,
      say='Tôi dặn thị, nửa bát nước to, một nhúm muối nhỏ, ba thìa đường, khuấy tan.'),
 dict(bg='leu_dem', cast=[C('ba', 560, face=-1, s=1.1, expr='happy', act=[[0, 'gat']])], cams=[[1.0, 506, 384], [1.8, 560, 400]],
      say='Bà hàng nước nghe lạ, nhưng gật gù, bảo nghe cũng có lý.'),
 dict(bg='giay', lines=[dict(t='Lau người sốt', at=0, fs=60), dict(t='NƯỚC ẤM', at=0, fs=72, mark='v', col='#2e7a3a'), dict(t='không dùng nước lạnh', at=0, fs=52)], icons=[I('bat', 506, 1080, 1.6)],
      say='Ở thời tôi, lau người sốt bằng nước ấm, không dùng nước lạnh kẻo run thêm.'),
 dict(bg='leu_dem', cast=[C('no', 600, face=-1, s=1.1, pose='ngoi', expr='normal', do='giay')], cams=[[1.0, 506, 384], [1.8, 580, 420]],
      say='Thị Nở vắt khăn nước ấm, đưa cho tôi tự lau mặt, lau tay.'),
 dict(bg='leu_dem', cast=[C('toi', 460, pose='ngoi', s=1.1, expr='normal', tay='chi')], cams=[[1.0, 506, 384], [1.8, 460, 400]],
      say='Tôi dặn thêm, đến sáng mà sốt không lui, người mê man, thì phải mời thầy thuốc ngay.'),
 dict(bg='leu_dem', cast=[C('co', 560, face=-1, s=1.1, pose='ngoi', expr='normal', do='gay')], cams=[[1.0, 506, 384], [2.0, 560, 380]],
      say='Bà cô ngồi ngoài hiên, nhìn hết, không nói câu nào.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='happy', tay='om')],
      say='Gần sáng, mồ hôi ra ướt áo, cơn sốt lui dần.'),
 dict(bg='leu', cast=[C('ba', 640, face=-1, pose='ngoi', expr='sad', act=[[0, 'gat'], [1.2, 'gat']])], cams=[[1.0, 506, 384], [1.8, 600, 420]],
      say='Tôi tỉnh dậy, bà hàng nước ngủ gật bên bếp, chum nước đã đổ đầy.'),
 dict(bg='leu', cast=[C('toi', 460, pose='ngoi', s=1.1, expr='surprised', do='noi')], cams=[[1.0, 506, 384], [1.8, 460, 420]],
      say='Thị Nở và bà cô đã về từ lúc nào, chỉ còn cái nồi đất úp trên chạn.'),
 dict(bg='giay', lines=[dict(t='Ốm dậy', at=0, fs=64), dict(t='NGHỈ CHO LẠI SỨC', at=0, fs=60, mark='v', col='#2e7a3a'), dict(t='đừng cố làm ngay', at=0, fs=56)], icons=[I('bat', 506, 1080, 1.6)],
      say='Ở thời tôi, ốm dậy phải nghỉ cho lại sức, cố làm ngay dễ ốm lại nặng hơn.'),
 dict(bg='leu', cast=[C('toi', 460, pose='ngoi', s=1.1, expr='normal', do='bat')], cams=[[1.0, 506, 384], [1.8, 460, 400]],
      say='Tôi nằm nghỉ thêm hai ngày, uống nước muối đường, ăn cháo loãng.'),
 dict(bg='song', cast=[C('toi', 460, s=1.1, expr='happy', act=[[0, 'nhay']])], cams=[[1.0, 506, 384], [1.8, 440, 440]],
      say='Sáng ngày thứ ba, tôi ra bờ sông vươn vai, đoạn bờ mới đắp vẫn đứng vững.'),
 dict(bg='hang_com', cast=[C('toi', 300, expr='happy', do='noi'), C('ba', 720, face=-1, expr='happy', do='ro')], icons=[I('trung', 560, 720, .6)], cams=P2,
      say='Tôi rửa sạch cái nồi, mua hai quả trứng gà bằng tiền công, đặt vào trong.'),
 dict(bg='ngo', cast=[C('toi', -100, to=360, mv=1.2, expr='normal', do='noi')], nen=1,
      say='Lần này, tôi đứng ngoài cổng nhà thị, gọi to xin gặp bà cô.'),
 dict(bg='ngo', cast=[C('co', 640, face=-1, s=1.1, expr='normal', do='gay')], cams=[[1.0, 506, 384], [1.8, 620, 400]],
      say='Bà cô chống gậy ra, mặt vẫn lạnh tanh.'),
 dict(bg='ngo', cast=[C('toi', 300, expr='happy', do='noi', act=[[0, 'gat']]), C('co', 720, face=-1, expr='normal', do='gay')], cams=P2,
      say='Tôi đưa cái nồi bằng hai tay, thưa con trả nồi, cảm ơn bà và cháu bà.'),
 dict(bg='ngo', cast=[C('co', 600, face=-1, s=1.1, expr='surprised', do='gay', tay='chi')], cams=[[1.0, 506, 384], [1.8, 580, 400]],
      say='Bà nhìn hai quả trứng, rồi nhìn tôi, hỏi mày lấy đâu ra tiền.'),
 dict(bg='ngo', cast=[C('toi', 460, s=1.1, expr='normal', do='so')], cams=[[1.0, 506, 384], [1.8, 480, 400]],
      say='Tôi thưa, tiền công bổ củi, con ghi cả trong sổ, bà xem cũng được.'),
 dict(bg='ngo', cast=[C('co', 640, face=-1, expr='smug', do='gay', tay='chi'), C('toi', 300, expr='surprised', do='so')], cams=P2,
      say='Bà không xem sổ, chỉ hỏi, cái món nước muối đường mày học ở đâu ra.'),
 dict(bg='ngo', cast=[C('toi', 460, s=1.1, expr='scared', tay='om')], cams=[[1.0, 506, 384], [2.0, 460, 360]],
      say='Tôi lúng túng, chỉ thưa, con nghe người đi xa về kể lại.'),
 dict(bg='ngo', cast=[C('co', 600, face=-1, s=1.1, expr='normal', do='gay', act=[[0, 'lac']])], cams=[[1.0, 506, 384], [1.8, 580, 400]],
      say='Bà ậm ừ, bảo cái thằng này, dạo này nói năng ra dáng người lắm.'),
 dict(bg='giay', lines=[dict(t='Bà cô', at=0, fs=64), dict(t='NGĂN CẤM', at=0, fs=72, mark='v', col='#a83a2a'), dict(t='Thị Nở đến với Chí', at=0, fs=54)], icons=[I('noi', 506, 1080, 1.4)],
      say='Trong truyện, chính bà cô là người ngăn không cho Thị Nở đến với Chí.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='normal', tay='om')],
      say='Muốn bà cô đổi ý, tôi phải cho cả làng thấy tôi đã khác.'),
 dict(bg='ngo', cast=[C('co', 600, to=820, mv=1.0, face=1, expr='normal', do='noi')], cams=[[1.0, 506, 384], [1.8, 700, 400]],
      say='Bà cô cầm nồi quay vào, đi được mấy bước thì dừng lại.'),
 dict(bg='ngo', cast=[C('co', 680, face=1, s=1.1, expr='normal', do='noi', act=[[0, 'gat']])], cams=[[1.0, 506, 384], [1.8, 660, 400]],
      say='Bà không quay đầu, bảo rào nhà tao đổ một đoạn, mai sang dựng lại, trả công bằng gạo.'),
 dict(bg='ngo', cast=[C('toi', 460, s=1.15, expr='happy', act=[[0, 'nhay'], [0.6, 'gat']])], cams=[[1.0, 506, 384], [2.0, 460, 360]],
      say='Tôi đứng ngây ra, rồi vội cúi đầu, dạ to một tiếng.'),
 dict(bg='ngo', cast=[C('no', 720, face=-1, expr='happy', tag=False), C('toi', 300, expr='happy')], cams=P2,
      say='Sau rặng tre, Thị Nở ló đầu ra nhìn, cười tủm tỉm.'),
 dict(bg='hang_com', cast=[C('ba', 600, face=-1, s=1.1, expr='smug', tay='chi')], cams=[[1.0, 506, 384], [1.8, 580, 400]],
      say='Bà hàng nước nghe chuyện, nháy mắt, bảo bà cô nhờ việc là có ý rồi đấy.'),
 dict(bg='leu', cast=[C('toi', 460, pose='cui', expr='happy', do='gay', act=[[0, 'gat'], [1, 'gat'], [2, 'gat']])], cams=[[1.0, 506, 384], [1.8, 480, 420]],
      say='Chiều ấy, tôi chặt tre, vót sẵn hai bó cọc để mai dựng rào.'),
 dict(bg='leu_dem', cast=[C('ong', 1200, to=700, mv=1.0, run=1, face=-1, expr='scared', do='den'), C('toi', 300, expr='surprised')], cams=P2,
      say='Nhưng tối đó, ông lão hàng xóm hớt hải chạy đến lều.'),
 dict(bg='leu_dem', cast=[C('ong', 600, face=-1, s=1.1, expr='scared', do='den', tay='chi')], cams=[[1.0, 506, 384], [1.8, 580, 400]],
      say='Ông bảo, cụ Bá cho người đồn khắp làng, thằng Chí đắp bờ sai chỗ, làm sạt ruộng nhà cụ.'),
 dict(bg='leu_dem', cast=[C('toi', 480, s=1.15, expr='scared', act=[[0, 'run']])], cams=[[1.0, 506, 384], [2.2, 480, 340]],
      say='Tôi biết, cha con Bá Kiến chưa chịu buông tha.'),
 dict(bg='song_dem', cast=[C('toi', 460, s=1.1, expr='angry', do='den')], cams=[[1.0, 506, 384], [1.8, 440, 440]],
      say='Sáng mai, cả làng sẽ ra bờ sông xem ai đúng ai sai.'),
]
for s in S: s['type'] = 'vv'
NAMES = ['Chí Phèo', 'Thị Nở', 'Bá Kiến', 'Lý Cường', 'Vũ Đại', 'Nam Cao', 'Liên Thiên']
def tts(x):
    for n in sorted(NAMES, key=len, reverse=True):
        x = re.sub(r'(?<!\[\[)(?<![\wÀ-ỹ])' + re.escape(n) + r'(?![\wÀ-ỹ])(?!\]\])', '[[' + n + ']]', x)
    return x
for s in S: s['tts'] = tts(s['say'])
sp = dict(style='vv', full=True, dao_dien=False, grade='none', format='vertical', title='Chí Phèo', part='(Tập 6)', series='LIÊN THIÊN – XUYÊN KHÔNG', badge='TẬP 6/10',
          hook_text='Xuyên không thành Chí Phèo', end_text='CÒN TIẾP', tts=True, speed=0.9, tag='lt-xkcp6', cast=CAST, shots=S,
          thumb=dict(text='Bát cháo hành', hl='cháo hành', sub='Xuyên không – Chí Phèo', badge='TẬP 6/10'))
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w'), ensure_ascii=False)
t = json.loads(json.dumps(sp)); t['tts'] = False
for s in t['shots']:
    n = [x for x in re.split(r'(?<=[.?!…])\s+', s['say']) if x]; d = 0.0; se = []
    for x in n: se.append(round(d, 2)); d += .3 * len(x.split()) + .35
    s['dur'] = d + .5; s['_sent'] = se
t['durs'] = [s['dur'] for s in t['shots']]
json.dump(t, open(os.path.join(OUT, 'dry.json'), 'w'), ensure_ascii=False)
print(len(S), 'canh', sum(len(s['say'].split()) for s in S), 'tu', round(sum(t['durs'])), 's')
