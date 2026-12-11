"""LIÊN THIÊN – XUYÊN KHÔNG: Chí Phèo, Tập 9/10 «Chiếc khuy đồng».
PHÓNG TÁC: đo dấu chân bằng que tre, ra đình trình bằng chứng (gói cám mốc, khuy đồng, sổ cân lợn có người điểm chỉ),
kỳ mục tự so khuy với áo và dấu chân, Bá Kiến đổ cho tay chân tự ý rồi đuổi đi, bù thúng cám; làng dần tin; bà cô cho Thị Nở sang đưa rau – là sáng tác.
Chi tiết truyện gốc (Nam Cao, 1941), mỗi chi tiết ≥ 2 nguồn (kiểm 11/12):
- Bá Kiến nói "rất sang", cười "cái cười Tào Tháo" (vietjack hình tượng nhân vật Bá Kiến; loigiaihay đọc hiểu Chí Phèo; loigiaihay phân tích Bá Kiến);
- Bá Kiến "mềm nắn rắn buông" (vietjack phân tích Bá Kiến điểm cao; vietjack dàn ý Bá Kiến);
- Bá Kiến đẩy người ta xuống sông rồi dắt lên để người ta mang ơn (SGK nguyên văn; vietjack phân tích Bá Kiến – đã kiểm 08/12);
- Lý Cường là con Bá Kiến; bà cô ngăn Thị Nở đến với Chí (SGK; vietjack tóm tắt).
ĐÃ BỎ: "cái cười Tiên chỉ… kẻ cả, ồn ào" (không tìm được nguồn khớp nguyên văn), "năm sào vườn ao", mọi chi tiết đâm chém, rạch mặt, cái chết.
Kiến thức hiện đại: đo/ghi dấu vết trước khi mưa nắng xóa, có người chứng; niêm phong vật chứng; không tố bừa – trình vật chứng để người có quyền tự hỏi;
chuồng lợn ẩm → kê sàn cao, lót rơm khô, khơi rãnh thoát nước.
python3 xk_chi_pheo_t08_vv.py <thu_muc_ra> -> spec.json + dry.json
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
 dict(bg='leu_dem', cast=[C('toi', 280, pose='cui', expr='surprised', do='den')], icons=[I('khuy', 680, 740, 1.4)], cams=[[1.0, 506, 384], [1.25, 506, 430]],
      say='Tập trước, có kẻ đổ cám mốc vào máng lợn, để lại một chiếc khuy áo bằng đồng.'),
 dict(bg='leu', cast=[C('toi', 280, pose='cui', expr='normal', act=[[0, 'gat']])], icons=[I('dau_chan', 680, 760, 1.2)], cams=[[1.0, 506, 384], [1.25, 506, 430]],
      say='Trời chưa sáng hẳn, tôi bẻ một que tre, đặt dọc theo dấu chân trên luống khoai.'),
 dict(bg='giay', lines=[dict(t='Dấu chân trần', at=0, fs=62), dict(t='TO BÈ, GÓT LÚN', at=0, fs=66, mark='v', col='#a83a2a'), dict(t='khắc vạch ở gót', at=0, fs=56)], icons=[I('dau_chan', 506, 1130, 1.8)],
      say='Dấu chân trần to bè, gót lún sâu, tôi khắc một vạch vào que, đúng chỗ gót chân.'),
 dict(bg='leu', cast=[C('ong', 720, face=-1, expr='normal', act=[[0, 'gat']]), C('toi', 300, expr='normal', tay='chi')], icons=[I('so_mo', 506, 800, 1.0)], cams=P2,
      say='Rồi tôi gọi ông lão sang xem, ghi vào sổ que đo dài bao nhiêu, nhờ ông điểm chỉ.'),
 dict(bg='giay', lines=[dict(t='Dấu vết', at=0, fs=64), dict(t='ĐO VÀ GHI NGAY', at=0, fs=68, mark='v', col='#2e7a3a'), dict(t='trước khi bị xóa', at=0, fs=56)], icons=[I('so_mo', 506, 1110, 1.8)],
      say='Ở thời tôi, dấu vết phải đo và ghi lại ngay, trước khi mưa nắng xóa mất.'),
 dict(bg='leu', cast=[C('ong', 300, expr='surprised')], icons=[I('goi_la', 680, 780, 1.3)], cams=[[1.0, 506, 384], [1.25, 506, 430]],
      say='Gói cám mốc vẫn treo trên mái lều, lạt buộc còn nguyên, ông lão nhìn tận mắt.'),
 dict(bg='leu', cast=[C('toi', 480, s=1.1, expr='angry', tay='om')], cams=[[1.0, 506, 384], [2.0, 480, 360]],
      say='Tôi biết thế nào họ cũng đi trước, đồn rằng thằng Chí cho lợn ăn bậy.'),
 dict(bg='lang', cast=[C('toi', -300, to=440, mv=1.2, expr='normal', do='ro')], nen=3,
      say='Nên tôi bế rọ lợn, mang theo sổ cân, gói cám, chiếc khuy, ra đình từ sớm.'),
 dict(bg='dinh_lang', cast=[C('khach', 560, face=-1, s=1.1, expr='surprised')], cams=[[1.0, 506, 384], [1.6, 520, 420]],
      say='Kỳ mục đang mở sổ làng, thấy tôi, ông chau mày hỏi có chuyện gì.'),
 dict(bg='dinh_lang', cast=[C('toi', 300, expr='normal'), C('khach', 720, face=-1, expr='normal')], cams=P2,
      say='Tôi không nói ai làm, chỉ kể đêm qua lợn kêu, có người nhảy qua luống khoai.'),
 dict(bg='dinh_lang', cast=[C('toi', 280, pose='cui', expr='normal', act=[[0, 'gat'], [1.2, 'gat']])], icons=[I('khuy', 560, 730, 1.0), I('goi_la', 780, 730, 0.9)], cams=[[1.0, 506, 384], [1.2, 506, 430]],
      say='Rồi tôi đặt từng thứ lên chõng, gói cám, chiếc khuy, que tre, cuốn sổ cân.'),
 dict(bg='dinh_lang', cast=[C('khach', 300, expr='scared')], icons=[I('goi_la', 680, 730, 1.3)], cams=[[1.0, 506, 384], [1.25, 506, 430]],
      say='Kỳ mục mở gói lá chuối, mùi chua khét bốc lên, mấy người đứng gần phải bịt mũi.'),
 dict(bg='dinh_lang', cast=[C('khach', 300, expr='normal', act=[[0, 'gat']])], icons=[I('so_mo', 680, 720, 1.2)], cams=[[1.0, 506, 384], [1.25, 506, 430]],
      say='Ông lật sổ cân, bảy ngày một dòng, dòng nào cũng có dấu điểm chỉ của ông lão.'),
 dict(bg='dinh_lang', cast=[C('ong', 720, face=-1, expr='happy', act=[[0, 'gat'], [1, 'gat']]), C('khach', 300, expr='normal')], icons=[I('can_don', 506, 760, 0.8)], cams=P2,
      say='Lợn nhận về chưa được nửa yến, nay đã nặng hơn hẳn, ông lão đứng cạnh gật đầu.'),
 dict(bg='giay', lines=[dict(t='Không tố bừa', at=0, fs=62), dict(t='ĐƯA VẬT CHỨNG RA', at=0, fs=64, mark='v', col='#2e7a3a'), dict(t='để người xét hỏi', at=0, fs=56)], icons=[I('khuy', 506, 1110, 2.0)],
      say='Ở thời tôi, muốn kêu oan phải có bằng chứng, đưa vật ra, để người có quyền tự hỏi.'),
 dict(bg='dinh_lang', cast=[C('cuong', -200, to=640, mv=0.6, expr='angry'), C('tc', -500, to=300, mv=0.6, expr='smug')],
      say='Vừa lúc ấy, Lý Cường dẫn hai tay chân vào đình, miệng đã hô to.'),
 dict(bg='dinh_lang', cast=[C('cuong', 480, s=1.15, expr='angry', tay='chi', act=[[0, 'nhay']])], cams=[[1.0, 506, 384], [2.0, 480, 360]],
      say='Thằng Chí nuôi lợn nhà cụ gầy rộc, phải bắt đền!'),
 dict(bg='dinh_lang', cast=[C('khach', 300, expr='angry', tay='chi'), C('cuong', 720, face=-1, expr='surprised')], cams=P2,
      say='Kỳ mục giơ tay chặn lại, chỉ vào dòng sổ làng ghi lợn còi lúc nhận.'),
 dict(bg='dinh_lang', cast=[C('khach', 300, expr='normal')], icons=[I('khuy', 680, 730, 1.3)], cams=[[1.0, 506, 384], [1.25, 506, 430]],
      say='Ông nhìn chiếc khuy trên chõng, rồi nhìn hàng khuy trên áo đen hai gã tay chân.'),
 dict(bg='dinh_lang', cast=[C('tc', 480, s=1.15, expr='scared', act=[[0, 'run']])], cams=[[1.0, 506, 384], [2.0, 480, 360]],
      say='Áo gã đứng sau thiếu đúng một chiếc khuy ở ngực, sợi chỉ đứt còn lòi ra.'),
 dict(bg='dinh_lang', cast=[C('khach', 300, expr='normal', tay='chi'), C('tc', 720, face=-1, expr='scared')], cams=P2,
      say='Kỳ mục bảo gã đặt bàn chân xuống cạnh que tre của tôi.'),
 dict(bg='dinh_lang', cast=[C('tc', 300, expr='scared')], icons=[I('dau_chan', 680, 740, 1.1)], nen=4, cams=[[1.0, 506, 384], [1.25, 506, 430]],
      say='Gót chân gã chạm đúng vạch khắc, cả đình ồ lên.'),
 dict(bg='dinh_lang', cast=[C('tc', 480, s=1.1, expr='scared', act=[[0, 'lac']])], cams=[[1.0, 506, 384], [1.8, 480, 400]],
      say='Gã tái mặt, lắp bắp bảo đi ngang qua, đánh rơi khuy.'),
 dict(bg='dinh_lang', cast=[C('khach', 300, expr='angry'), C('tc', 720, face=-1, expr='scared')], cams=P2,
      say='Kỳ mục hỏi, đi ngang sao nửa đêm lại có cám mốc trong máng lợn người ta.'),
 dict(bg='dinh_lang', cast=[C('tc', 480, pose='cui', s=1.1, expr='sad')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Gã cúi gằm, không đáp được câu nào.'),
 dict(bg='dinh_lang', cast=[C('toi', 480, s=1.1, expr='normal')], cams=[[1.0, 506, 384], [1.8, 480, 400]],
      say='Tôi vẫn đứng yên, không chửi một câu, không đụng vào ai.'),
 dict(bg='dinh_lang', cast=[C('kien', -300, to=460, mv=1.2, expr='happy', do='quat')],
      say='Đúng lúc ấy, Bá Kiến phe phẩy quạt bước vào, cười một tràng rất to.'),
 dict(bg='giay', lines=[dict(t='Bá Kiến', at=0, fs=64), dict(t='CÁI CƯỜI TÀO THÁO', at=0, fs=62, mark='v', col='#a83a2a'), dict(t='giọng nói rất sang', at=0, fs=56)], icons=[I('so_mo', 506, 1110, 1.8)],
      say='Trong truyện, Nam Cao tả Bá Kiến nói giọng rất sang, cười cái cười Tào Tháo.'),
 dict(bg='dinh_lang', cast=[C('kien', 300, expr='angry', do='quat'), C('tc', 720, face=-1, expr='scared')], cams=P2,
      say='Cụ quay sang mắng gã tay chân tự ý làm càn, làm xấu mặt nhà cụ.'),
 dict(bg='dinh_lang', cast=[C('tc', 600, to=1300, mv=1.0, expr='sad'), C('kien', 260, expr='angry', do='quat')], cams=P2,
      say='Rồi đuổi thẳng gã khỏi nhà, ngay trước mặt cả làng.'),
 dict(bg='dinh_lang', cast=[C('cuong', 480, s=1.1, expr='angry', tay='om')], cams=[[1.0, 506, 384], [1.8, 480, 400]],
      say='Lý Cường đứng bên, mặt đỏ tía, không dám ho he.'),
 dict(bg='dinh_lang', cast=[C('kien', 720, face=-1, expr='happy', do='quat'), C('toi', 300, expr='surprised')], icons=[I('thung', 506, 730, 1.1)], cams=P2,
      say='Xong cụ vỗ vai tôi, sai người mang sang một thúng cám mới, gọi là bù cho lợn.'),
 dict(bg='giay', lines=[dict(t='Đẩy xuống sông', at=0, fs=62), dict(t='RỒI DẮT LÊN', at=0, fs=70, mark='v', col='#a83a2a'), dict(t='mềm nắn rắn buông', at=0, fs=56)], icons=[I('be_troi', 506, 1120, 2.0)],
      say='Trong truyện, Bá Kiến vẫn thế, mềm nắn rắn buông, đẩy người ta xuống sông rồi lại dắt lên.'),
 dict(bg='dinh_lang', cast=[C('toi', 300, expr='normal', tay='chi'), C('khach', 720, face=-1, expr='normal', act=[[0.5, 'gat']])], icons=[I('so_mo', 506, 730, 0.9)], cams=P2,
      say='Tôi cảm ơn, xin kỳ mục ghi vào sổ, thúng cám là nhà cụ bù, không phải tôi xin.'),
 dict(bg='dinh_lang', cast=[C('kien', 560, to=1300, mv=1.0, expr='smug', do='quat')], cams=[[1.0, 506, 384]],
      say='Bá Kiến cười nhạt, phẩy quạt bỏ về.'),
 dict(bg='lang', cast=[C('ba', 506, s=1.1, expr='happy', act=[[0, 'gat'], [1.2, 'gat']])], nen=3, cams=[[1.0, 506, 384], [1.6, 506, 420]],
      say='Chuyện ở đình lan ra chợ chỉ trong một buổi sáng.'),
 dict(bg='lang', cast=[C('ba', 300, expr='happy', tay='chi'), C('td', 720, face=-1, expr='surprised')], cams=P2,
      say='Bà hàng nước kể đi kể lại, thằng Chí có sổ, có que đo, có người làm chứng.'),
 dict(bg='leu', cast=[C('td2', -300, to=300, mv=1.0, expr='happy', do='ro')], icons=[I('chuong_lon', 720, 780, 1.3)], nen=2,
      say='Chiều ấy, mấy người hàng xóm mang rau lang sang góp cho con lợn.'),
 dict(bg='leu', cast=[C('td', 720, face=-1, expr='sad'), C('toi', 300, expr='normal')], cams=P2,
      say='Có người còn nhờ tôi sang xem chuồng lợn nhà mình, quanh năm ẩm ướt.'),
 dict(bg='giay', lines=[dict(t='Chuồng ẩm', at=0, fs=64), dict(t='KÊ CAO, LÓT RƠM', at=0, fs=66, mark='v', col='#2e7a3a'), dict(t='khơi rãnh thoát nước', at=0, fs=54)], icons=[I('chuong_lon', 506, 1150, 1.5)],
      say='Tôi chỉ cách kê sàn cao, lót rơm khô, khơi rãnh cho nước thoát ra xa.'),
 dict(bg='ngo', cast=[C('toi', -300, to=300, mv=1.0, expr='normal'), C('co', 740, face=-1, expr='normal', do='gay')],
      say='Lúc về qua ngõ, tôi thấy bà cô Thị Nở đứng chờ ở cột cổng.'),
 dict(bg='ngo', cast=[C('co', 720, face=-1, expr='smug', do='gay', act=[[0.6, 'gat']]), C('toi', 300, expr='surprised')], cams=P2,
      say='Bà hỏi chuyện ở đình có thật không, rồi bảo tôi dẫn sang xem con lợn.'),
 dict(bg='leu', cast=[C('co', 300, pose='cui', expr='normal', do='gay', act=[[0, 'gat'], [1.5, 'gat']])], icons=[I('chuong_lon', 680, 780, 1.4)], cams=[[1.0, 506, 384], [1.25, 506, 430]],
      say='Bà đứng trước chuồng rất lâu, gõ gậy vào sàn nan, cúi nhìn máng, nhìn hố ủ phân.'),
 dict(bg='leu', cast=[C('toi', 280, expr='happy')], icons=[I('chuong_lon', 680, 780, 1.5)], cams=[[1.0, 506, 384], [1.25, 506, 430]],
      say='Con lợn hồng hào ủn ỉn, chạy ra đòi ăn.'),
 dict(bg='leu', cast=[C('co', 480, s=1.1, expr='happy', do='gay')], cams=[[1.0, 506, 384], [1.8, 480, 400]],
      say='Bà cô quay sang tôi, lần đầu tiên không cau có.'),
 dict(bg='leu', cast=[C('co', 720, face=-1, expr='happy', do='gay', tay='chi'), C('toi', 300, expr='surprised')], cams=P2,
      say='Từ mai, con Nở được sang đây đưa rau, nhưng phải về trước lúc tắt nắng.'),
 dict(bg='ngo', cast=[C('no', 480, s=1.15, expr='happy', act=[[0, 'gat'], [1, 'gat']])], cams=[[1.0, 506, 384], [2.0, 480, 360]],
      say='Thị Nở đứng sau lưng bà cô, che miệng cười.'),
 dict(bg='leu_dem', cast=[C('toi', 560, pose='nam', y=660, s=1.1, expr='happy')], icons=[I('chuong_lon', 880, 760, 0.9)], cams=[[1.0, 506, 384], [1.5, 520, 420]],
      say='Đêm ấy, tôi ngủ một giấc ngon lành, không phải thức canh chuồng.'),
 dict(bg='lang', cast=[C('no', -300, to=440, mv=1.2, expr='happy', do='ro')], nen=2,
      say='Sáng hôm sau, Thị Nở mang sang một buồng chuối, kèm lời nhắn của bà cô.'),
 dict(bg='ngo', cast=[C('co', 480, s=1.15, expr='smug', do='gay')], cams=[[1.0, 506, 384], [2.2, 480, 330]],
      say='Cuối năm chia lợn xong, bảo thằng Chí mang trầu cau sang nhà, có chuyện cần nói.'),
]
for s in S: s['type'] = 'vv'
NAMES = ['Chí Phèo', 'Thị Nở', 'Bá Kiến', 'Lý Cường', 'Vũ Đại', 'Nam Cao', 'Liên Thiên']
def tts(x):
    for n in sorted(NAMES, key=len, reverse=True):
        x = re.sub(r'(?<!\[\[)(?<![\wÀ-ỹ])' + re.escape(n) + r'(?![\wÀ-ỹ])(?!\]\])', '[[' + n + ']]', x)
    return x
for s in S: s['tts'] = tts(s['say'])
sp = dict(style='vv', full=True, dao_dien=False, grade='none', format='vertical', title='Chí Phèo', part='(Tập 9)', series='LIÊN THIÊN – XUYÊN KHÔNG', badge='TẬP 9/10',
          hook_text='Xuyên không thành Chí Phèo', end_text='CÒN TIẾP', tts=True, speed=0.9, tag='lt-xkcp9', cast=CAST, shots=S,
          thumb=dict(text='Chiếc khuy đồng', hl='khuy đồng', sub='Xuyên không – Chí Phèo', badge='TẬP 9/10'))
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w'), ensure_ascii=False)
t = json.loads(json.dumps(sp)); t['tts'] = False
for s in t['shots']:
    n = [x for x in re.split(r'(?<=[.?!…])\s+', s['say']) if x]; d = 0.0; se = []
    for x in n: se.append(round(d, 2)); d += .3 * len(x.split()) + .35
    s['dur'] = d + .5; s['_sent'] = se
t['durs'] = [s['dur'] for s in t['shots']]
json.dump(t, open(os.path.join(OUT, 'dry.json'), 'w'), ensure_ascii=False)
print(len(S), 'canh', sum(len(s['say'].split()) for s in S), 'tu', round(sum(t['durs'])), 's')
