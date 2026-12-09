"""LIÊN THIÊN – XUYÊN KHÔNG: Chí Phèo, Tập 5/10 «Đòi xem sổ làng».
PHÓNG TÁC: Lý Cường đòi tiền đất bãi sông, giẫm luống khoai, xem sổ địa bộ ở đình, đắp bờ đổi đất, ốm sốt, Thị Nở mang cháo
là sáng tác. Chi tiết truyện gốc (Nam Cao, 1941), mỗi chi tiết ≥ 2 nguồn (kiểm 08/12):
- Chí Phèo vốn là anh canh điền hiền lành làm thuê cho nhà Bá Kiến (SGK Ngữ văn 11 nguyên văn; vietjack tóm tắt; loigiaihay tóm tắt);
- Đi tù về, Chí thành tay sai gây sự, đòi nợ thuê cho Bá Kiến (SGK nguyên văn; vietjack phân tích Bá Kiến; loigiaihay tóm tắt);
- Lý Cường là con trai Bá Kiến (SGK nguyên văn; vietjack tóm tắt);
- Chí sống một mình trong túp lều (SGK nguyên văn; vietjack tóm tắt).
ĐÃ BỎ: "năm sào vườn ao" (chưa đủ nguồn), đâm chém, rạch mặt, cái chết.
Kiến thức hiện đại: tranh chấp thì nói to có người làm chứng, đòi xem giấy tờ; không có tiền thì đổi bằng công có ghi giấy;
đắp bờ đóng cọc giữ chân, đổ đất lớp mỏng nện chặt; sốt phải uống đủ nước đun sôi để nguội.
python3 xk_chi_pheo_t05_vv.py <thu_muc_ra> -> spec.json + dry.json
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
 dict(bg='leu_dem', cast=[C('toi', 480, s=1.1, expr='scared', do='bat')], cams=[[1.0, 506, 384], [1.8, 480, 400]],
      say='Tập trước, tôi đưa Thị Nở về, lợp mái nhà bà cô, rồi Lý Cường kéo đến lều.'),
 dict(bg='leu_dem', cast=[C('cuong', 700, face=-1, expr='smug', do='den', act=[[0, 'gat']]), C('toi', 320, expr='scared')], cams=P2,
      say='Lý Cường giơ đèn sát mặt tôi, cười khẩy, bảo thằng Chí cũng biết trồng khoai cơ à.'),
 dict(bg='leu_dem', cast=[C('cuong', 600, face=-1, s=1.1, expr='angry', tay='chi')], cams=[[1.0, 506, 384], [1.8, 560, 380]],
      say='Hắn chỉ ra bãi sông, bảo đất này là đất nhà cụ Bá, ai cho mày dựng lều.'),
 dict(bg='leu_dem', cast=[C('cuong', 560, face=-1, s=1.1, expr='smug', do='tien')], cams=[[1.0, 506, 384], [1.8, 540, 400]],
      say='Muốn ở thì mỗi tháng nộp hai đồng bạc, không thì sáng mai dỡ lều.'),
 dict(bg='leu_dem', cast=[C('tc', 300, expr='angry', act=[[0, 'nhay']]), C('tc', 720, face=-1, expr='angry')], cams=P2,
      say='Hai tên tay chân đã xắn tay áo, đứng chắn hai bên cửa lều.'),
 dict(bg='giay', lines=[dict(t='Cãi tay đôi ban đêm', at=0, fs=54), dict(t='KHÔNG AI LÀM CHỨNG', at=0, fs=58, mark='v', col='#a83a2a'), dict(t='thì người yếu thua', at=0, fs=54)], icons=[I('den', 506, 1080, 1.6)],
      say='Ở thời tôi, cãi tay đôi lúc nửa đêm, không người làm chứng, kiểu gì cũng thua.'),
 dict(bg='leu_dem', cast=[C('toi', 460, s=1.1, expr='normal', tay='chia', act=[[0, 'gat']])], cams=[[1.0, 506, 384], [1.8, 480, 400]],
      say='Tôi hít một hơi, nói thật to cho cả xóm nghe, xin cậu Cường cho xem giấy tờ.'),
 dict(bg='leu_dem', cast=[C('cuong', 600, face=-1, s=1.1, expr='angry', do='den', act=[[0, 'nhay']])], cams=[[1.0, 506, 384], [1.8, 580, 380]],
      say='Lý Cường gắt lên, giấy tờ gì, lời cụ Bá là giấy tờ.'),
 dict(bg='lang_dem', cast=[C('ong', -300, to=420, mv=1.0, run=1, expr='surprised', do='den')], nen=0,
      say='Ông lão hàng xóm nghe tiếng, cầm đèn chạy ra, mấy nhà quanh đó cũng thắp đèn.'),
 dict(bg='leu_dem', cast=[C('toi', 300, expr='normal', tay='chi'), C('ong', 720, face=-1, expr='normal', do='den')], cams=P2,
      say='Tôi thưa trước mọi người, bãi bồi ven sông xưa nay ai cũng chăn trâu, cắt cỏ.'),
 dict(bg='leu_dem', cast=[C('toi', 460, s=1.1, expr='normal', do='so')], cams=[[1.0, 506, 384], [1.8, 480, 400]],
      say='Nếu đất là của cụ Bá, sáng mai tôi xin ra đình, nhờ các cụ xem sổ làng.'),
 dict(bg='leu_dem', cast=[C('ong', 560, face=-1, s=1.1, expr='happy', do='den', act=[[0, 'gat']])], cams=[[1.0, 506, 384], [1.8, 560, 400]],
      say='Ông lão gật gù, bảo phải đấy, có sổ có sách thì ai cũng phục.'),
 dict(bg='leu_dem', cast=[C('cuong', 560, face=-1, s=1.1, expr='angry', do='den')], cams=[[1.0, 506, 384], [2.0, 560, 360]],
      say='Lý Cường đỏ mặt tía tai, hắn không muốn chuyện này ra đình.'),
 dict(bg='leu_dem', cast=[C('tc', 640, face=-1, expr='angry', act=[[0, 'nhay'], [0.6, 'nhay']]), C('toi', 300, expr='scared')], cams=P2,
      say='Hắn hất hàm, một tên tay chân nhảy lên luống khoai, giẫm nát mấy dây khoai.'),
 dict(bg='leu_dem', cast=[C('toi', 480, s=1.15, expr='angry', act=[[0, 'run']])], cams=[[1.0, 506, 384], [2.2, 480, 340]],
      say='Tôi nắm chặt hai tay, nhưng vẫn đứng yên.'),
 dict(bg='leu_dem', cast=[C('toi', 300, expr='normal', tay='chi'), C('ong', 720, face=-1, expr='surprised', do='den')], cams=P2,
      say='Tôi chỉ nói, các bác làm chứng giúp tôi, luống khoai bị giẫm lúc canh hai.'),
 dict(bg='leu_dem', cast=[C('cuong', 640, to=1300, mv=1.4, face=1, expr='angry', do='den'), C('toi', 300, expr='normal')], cams=P2,
      say='Lý Cường nhổ toẹt, bảo mai ra đình rồi biết tay, rồi dẫn tay chân bỏ đi.'),
 dict(bg='leu_dem', cast=[C('toi', 380, pose='cui', expr='sad', act=[[0, 'gat'], [1, 'gat']])], cams=[[1.0, 506, 384], [1.8, 400, 420]],
      say='Đèn của chúng khuất hẳn, tôi mới cúi xuống, vun lại từng gốc khoai bị giẫm.'),
 dict(bg='leu_dem', cast=[C('ong', 640, face=-1, expr='happy', do='den', tay='chia'), C('toi', 300, expr='surprised')], cams=P2,
      say='Ông lão vỗ vai tôi, bảo thằng Chí lạ quá, bị giẫm khoai mà không chửi.'),
 dict(bg='dong', cast=[C('toi', 460, s=1.1, expr='happy', do='ro')], nen=2, cams=[[1.0, 506, 384], [1.8, 480, 400]],
      say='Trong truyện, Chí Phèo vốn là anh canh điền hiền lành, làm thuê cho nhà Bá Kiến.'),
 dict(bg='mua', cast=[C('toi', 506, s=1.1, expr='angry')],
      say='Đi tù về, anh thành tay sai chuyên gây sự, đòi nợ thuê cho chính Bá Kiến.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='normal', tay='om')],
      say='Lần này, tôi không để ai lôi tôi trở lại con đường ấy.'),
 dict(bg='dinh', cast=[C('toi', -100, to=380, mv=1.4, expr='normal', do='so')], nen=2,
      say='Sáng hôm sau, tôi ra đình từ sớm, mang theo cuốn sổ ghi công.'),
 dict(bg='dinh_lang', cast=[C('kien', 560, face=-1, pose='ngoi', expr='smug'), C('cuong', 860, face=-1, expr='smug', tag=False)], cams=[[1.0, 506, 384], [1.6, 640, 400]],
      say='Bá Kiến đã ngồi sẵn trên chiếu giữa, Lý Cường đứng sau lưng cha.'),
 dict(bg='dinh_lang', cast=[C('khach', 520, s=1.1, pose='ngoi', expr='normal', do='so', act=[[0, 'gat'], [1, 'gat']])], cams=[[1.0, 506, 384], [1.8, 520, 400]],
      say='Cụ kỳ mục giữ sổ làng mở cuốn sổ địa bộ, dò từng trang một.'),
 dict(bg='dinh_lang', cast=[C('khach', 520, s=1.1, pose='ngoi', expr='surprised', do='so', tay='chi')], cams=[[1.0, 506, 384], [2.0, 520, 380]],
      say='Một lúc lâu, cụ đọc to, bãi bồi ven sông là đất công, không ghi tên ai.'),
 dict(bg='dinh_lang', cast=[C('kien', 560, face=-1, s=1.1, pose='ngoi', expr='smug', tay='chia')], cams=[[1.0, 506, 384], [1.8, 560, 400]],
      say='Bá Kiến vuốt râu, bảo thế thì càng phải nộp, đất công thì nộp cho làng.'),
 dict(bg='dinh_lang', cast=[C('toi', 440, s=1.1, expr='normal', act=[[0, 'gat']])], cams=[[1.0, 506, 384], [1.8, 460, 400]],
      say='Tôi cúi đầu thưa, con không có tiền, con xin nộp bằng công.'),
 dict(bg='song', cast=[C('toi', 420, s=1.1, expr='normal', tay='chi', face=-1)], cams=[[1.0, 506, 384], [2.0, 360, 440]],
      say='Đoạn bờ sông cạnh bến nước bị sạt sau mưa, con xin đắp lại cho làng.'),
 dict(bg='giay', lines=[dict(t='Không có tiền', at=0, fs=60), dict(t='ĐỔI BẰNG CÔNG', at=0, fs=64, mark='v', col='#2e7a3a'), dict(t='ghi rõ trên giấy', at=0, fs=56)], icons=[I('so_mo', 506, 1080, 1.3)],
      say='Ở thời tôi, không có tiền thì đổi bằng sức lao động, miễn là có giấy tờ rõ ràng.'),
 dict(bg='dinh_lang', cast=[C('khach', 300, pose='ngoi', expr='normal', tay='chia'), C('kien', 720, face=-1, pose='ngoi', expr='normal')], cams=P2,
      say='Cụ kỳ mục hỏi các cụ, ai cũng gật, bờ sạt ấy làng đang lo.'),
 dict(bg='dinh_lang', cast=[C('khach', 520, s=1.1, pose='ngoi', expr='happy', do='giay', act=[[0, 'gat']])], cams=[[1.0, 506, 384], [1.8, 520, 420]],
      say='Cụ ghi vào sổ, Chí Phèo đắp năm trượng bờ sông, đổi một năm dựng lều.'),
 dict(bg='dinh', cast=[C('cuong', 760, to=640, mv=1.2, face=-1, expr='angry'), C('toi', 300, expr='normal')], cams=P2,
      say='Lý Cường đi ngang qua tôi, nghiến răng, rít lên bảo mày khéo lắm.'),
 dict(bg='song', cast=[C('toi', -200, to=420, mv=1.4, expr='happy', do='gay')], nen=0,
      say='Ngay chiều hôm ấy, tôi vác thuổng ra bờ sông.'),
 dict(bg='giay', lines=[dict(t='Đắp bờ', at=0, fs=60), dict(t='CỌC GIỮ CHÂN', at=0, fs=64, mark='v', col='#2e7a3a'), dict(t='đất mỏng, nện chặt', at=0, fs=54)], icons=[I('ong_tre', 506, 1080, 1.5)],
      say='Ở thời tôi, đắp bờ phải đóng cọc giữ chân, đổ đất lớp mỏng, nện chặt.'),
 dict(bg='song', cast=[C('toi', 420, pose='cui', expr='normal', do='gay', act=[[0, 'gat'], [1, 'gat'], [2, 'gat']])], cams=[[1.0, 506, 384], [1.8, 440, 420]],
      say='Tôi đóng một hàng cọc tre, đan phên chắn, rồi mới đổ đất vào sau.'),
 dict(bg='song', cast=[C('toi', 300, to=640, mv=1.8, expr='sad', do='gay')], icons=[I('quang_ganh', 820, 720, .9)],
      say='Ngày nào tôi cũng gánh đất từ sáng đến tối, hai vai sưng tấy.'),
 dict(bg='song', cast=[C('td2', 720, face=-1, expr='happy', pose='cui', act=[[0, 'gat']]), C('toi', 300, expr='surprised', do='gay')], nen=1, cams=P2,
      say='Mấy anh tá điền đi qua, có người xắn quần xuống phụ một tay.'),
 dict(bg='song', mua=1.0, cast=[C('toi', 460, s=1.1, pose='cui', expr='sad', do='gay', act=[[0, 'run']])], cams=[[1.0, 506, 384], [1.8, 480, 420]],
      say='Ngày thứ tư, trời đổ mưa lạnh, tôi vẫn cố đắp cho xong đoạn cuối.'),
 dict(bg='song', cast=[C('toi', 380, expr='happy', do='gay', act=[[0, 'nhay']])], cams=[[1.0, 506, 384], [1.8, 420, 440]],
      say='Chiều tối, năm trượng bờ đã thẳng tắp, nện chặt, cỏ được đặt kín lên mặt.'),
 dict(bg='song', cast=[C('khach', 640, face=-1, expr='happy', do='gay', act=[[0, 'gat']]), C('toi', 300, expr='happy')], cams=P2,
      say='Cụ kỳ mục ra xem, gõ gậy xuống mặt bờ, bảo thế này chịu được mấy mùa lũ.'),
 dict(bg='leu_dem', cast=[C('toi', 900, to=480, mv=1.0, face=-1, expr='sad', act=[[0, 'run']])],
      say='Đêm ấy về lều, người tôi run lên từng chặp, đầu nóng hầm hập.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='sad', act=[[0, 'run']])],
      say='Tôi biết mình bị cảm sốt, cái thân mấy chục năm rượu chè giờ mới đòi nợ.'),
 dict(bg='leu_dem', cast=[C('toi', 460, y=660, pose='nam', expr='sad', act=[[0, 'run']])], cams=[[1.0, 506, 384], [1.8, 460, 440]],
      say='Tôi nằm co trên ổ rơm, bò dậy tìm nước, nhưng chum đã cạn.'),
 dict(bg='giay', lines=[dict(t='Bị sốt', at=0, fs=64), dict(t='UỐNG ĐỦ NƯỚC', at=0, fs=64, mark='v', col='#2e7a3a'), dict(t='đun sôi để nguội', at=0, fs=56)], icons=[I('noi', 506, 1080, 1.6)],
      say='Ở thời tôi, sốt thì phải uống đủ nước, mà nước phải đun sôi để nguội.'),
 dict(bg='leu_dem', cast=[C('toi', 460, y=660, pose='nam', s=1.1, expr='surprised', act=[[0, 'nhay']])], cams=[[1.0, 506, 384], [1.8, 400, 420]],
      say='Gần nửa đêm, có tiếng gõ nhẹ vào phên cửa lều.'),
 dict(bg='leu_dem', cast=[C('no', 620, face=-1, s=1.1, expr='normal', do='noi')], cams=[[1.0, 506, 384], [1.8, 600, 400]],
      say='Tôi hé mắt, thấy Thị Nở đứng ngoài cửa, ôm cái nồi đất còn bốc khói.'),
 dict(bg='leu_dem', cast=[C('no', 600, face=-1, s=1.1, expr='happy', do='noi', act=[[0, 'gat']])], cams=[[1.0, 506, 384], [1.8, 580, 420]],
      say='Thị nói khẽ, nghe ông lão bảo anh Chí ốm, thị nấu ít cháo hành.'),
 dict(bg='ngo_dem', cast=[C('co', 560, face=-1, s=1.1, expr='angry', do='den', act=[[0, 'nhay']])], cams=[[1.0, 506, 384], [1.8, 560, 380]],
      say='Đúng lúc ấy, ngoài đường làng vọng lại tiếng bà cô gọi Thị Nở ầm ĩ.'),
]
for s in S: s['type'] = 'vv'
NAMES = ['Chí Phèo', 'Thị Nở', 'Bá Kiến', 'Lý Cường', 'Vũ Đại', 'Nam Cao', 'Liên Thiên']
def tts(x):
    for n in sorted(NAMES, key=len, reverse=True):
        x = re.sub(r'(?<!\[\[)(?<![\wÀ-ỹ])' + re.escape(n) + r'(?![\wÀ-ỹ])(?!\]\])', '[[' + n + ']]', x)
    return x
for s in S: s['tts'] = tts(s['say'])
sp = dict(style='vv', full=True, dao_dien=False, grade='none', format='vertical', title='Chí Phèo', part='(Tập 5)', series='LIÊN THIÊN – XUYÊN KHÔNG', badge='TẬP 5/10',
          hook_text='Xuyên không thành Chí Phèo', end_text='CÒN TIẾP', tts=True, speed=0.9, tag='lt-xkcp5', cast=CAST, shots=S,
          thumb=dict(text='Đòi xem sổ làng', hl='sổ làng', sub='Xuyên không – Chí Phèo', badge='TẬP 5/10'))
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w'), ensure_ascii=False)
t = json.loads(json.dumps(sp)); t['tts'] = False
for s in t['shots']:
    n = [x for x in re.split(r'(?<=[.?!…])\s+', s['say']) if x]; d = 0.0; se = []
    for x in n: se.append(round(d, 2)); d += .3 * len(x.split()) + .35
    s['dur'] = d + .5; s['_sent'] = se
t['durs'] = [s['dur'] for s in t['shots']]
json.dump(t, open(os.path.join(OUT, 'dry.json'), 'w'), ensure_ascii=False)
print(len(S), 'canh', sum(len(s['say'].split()) for s in S), 'tu', round(sum(t['durs'])), 's')
