"""LIÊN THIÊN – XUYÊN KHÔNG: Chí Phèo, Tập 7/10 «Bẹ chuối trôi sông».
PHÓNG TÁC: cả làng ra bờ sông phân xử chuyện ruộng sạt, vết cỏ mọc lại trên chỗ sạt, thả bẹ chuối xem dòng nước, kỳ mục đọc sổ nghiệm thu,
Bá Kiến cười xòa rút lui, dựng rào nhà bà cô (hơ chân cọc), Lý Cường mang lợn con cho nuôi rẽ là sáng tác. Chi tiết truyện gốc (Nam Cao, 1941),
mỗi chi tiết ≥ 2 nguồn (kiểm 08/12):
- Bá Kiến "ngấm ngầm đẩy người ta xuống sông, nhưng rồi lại dắt nó lên để nó đền ơn" (SGK Ngữ văn 11 nguyên văn; vietjack dàn ý nhân vật Bá Kiến);
- Lý Cường là con trai Bá Kiến (SGK nguyên văn; vietjack tóm tắt);
- Bà cô ngăn cấm Thị Nở đến với Chí (SGK nguyên văn; vietjack tóm tắt; vietjack phân tích Thị Nở);
- Cả làng sợ, tránh mặt Chí (SGK nguyên văn; vietjack tóm tắt).
ĐÃ BỎ: "năm sào vườn ao" (chưa đủ nguồn), mọi chi tiết đâm chém, rạch mặt, cái chết.
Kiến thức hiện đại: ở khúc sông cong, dòng chảy xói mạnh vào bờ phía ngoài, bồi đất ở bờ phía trong (địa lý phổ thông);
vật nổi trôi theo dòng chính cho thấy nước đâm vào đâu; cỏ đã bén rễ kín vết sạt nghĩa là đất sạt từ lâu;
hơ cháy xém chân cọc tre/gỗ trước khi chôn giúp lâu mục hơn (cách làm dân gian, không chống mục tuyệt đối); nện chặt đất quanh chân cọc.
python3 xk_chi_pheo_t07_vv.py <thu_muc_ra> -> spec.json + dry.json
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
      say='Tập trước, tôi ốm được Thị Nở nấu cháo, rồi Bá Kiến đồn tôi đắp bờ sai chỗ.'),
 dict(bg='song', cast=[C('toi', -300, to=420, mv=1.2, expr='normal')], nen=4,
      say='Sáng sớm, bờ sông đã đen đặc người, ai cũng chờ xem thằng Chí bị bắt đền.'),
 dict(bg='song', cast=[C('cuong', 620, face=-1, s=1.1, expr='angry', tay='chi')], icons=[I('bo_sat', 400, 760, 1.6)], cams=[[1.0, 506, 384], [1.8, 560, 420]],
      say='Lý Cường đứng trên bờ ruộng nhà cụ Bá, chỉ tay xuống một mảng đất lở.'),
 dict(bg='song', cast=[C('cuong', 600, face=-1, s=1.15, expr='angry', act=[[0, 'nhay'], [1.2, 'nhay']])], cams=[[1.0, 506, 384], [2.2, 600, 330]],
      say='Hắn hô, thằng Chí đóng cọc chắn nước, nước dồn sang, sạt mất ba thước ruộng nhà tao.'),
 dict(bg='song', cast=[C('td', 260, expr='scared', face=-1), C('ba', 780, face=-1, expr='scared')], nen=3, cams=P2,
      say='Mấy người đứng gần lùi ra, nhìn tôi như nhìn kẻ có tội.'),
 dict(bg='song', cast=[C('kien', 620, face=-1, s=1.1, pose='ngoi', expr='smug', do='quat')], cams=[[1.0, 506, 384], [1.8, 600, 420]],
      say='Bá Kiến ngồi trên chõng tre dưới gốc đa, phe phẩy quạt, không nói câu nào.'),
 dict(bg='giay', lines=[dict(t='Đẩy xuống sông', at=0, fs=62), dict(t='RỒI DẮT LÊN', at=0, fs=72, mark='v', col='#a83a2a'), dict(t='để người ta đền ơn', at=0, fs=54)], icons=[I('be_troi', 506, 1090, 2.2)],
      say='Trong truyện, Bá Kiến ngấm ngầm đẩy người ta xuống sông, rồi lại dắt lên để người ta đền ơn.'),
 dict(bg='song', cast=[C('toi', 480, s=1.15, expr='normal', act=[[0, 'gat']])], cams=[[1.0, 506, 384], [2.2, 480, 340]],
      say='Lần này, cụ muốn đẩy tôi xuống trước mặt cả làng.'),
 dict(bg='song', cast=[C('toi', 300, expr='normal', tay='chia'), C('khach', 720, face=-1, expr='normal')], nen=3, cams=P2,
      say='Tôi không cãi, chỉ xin kỳ mục và cả làng đi cùng tôi ra tận chỗ.'),
 dict(bg='song', cast=[C('toi', -100, to=720, mv=0.6, expr='normal'), C('khach', -300, to=320, mv=0.65, expr='normal')], nen=4,
      say='Tôi dẫn mọi người đi dọc bờ xuống chỗ ruộng sạt, đếm được hơn hai trăm bước.'),
 dict(bg='song', cast=[C('toi', 700, face=-1, expr='normal', tay='chi')], icons=[I('bo_sat', 400, 760, 1.7)], cams=[[1.0, 506, 384], [1.8, 420, 460]],
      say='Tôi chỉ vào mảng lở, cỏ gà đã mọc xanh kín trên mặt đất sạt.'),
 dict(bg='song', cast=[C('toi', 300, expr='surprised', tay='chi'), C('cuong', 720, face=-1, expr='angry')], cams=P2,
      say='Tôi hỏi to, bờ tôi đắp mới hơn mười hôm, sao cỏ trên chỗ sạt đã mọc dài thế này.'),
 dict(bg='song', cast=[C('td', 560, face=-1, s=1.1, pose='cui', expr='normal', act=[[0, 'gat']])], icons=[I('bo_sat', 420, 780, 1.5)], cams=[[1.0, 506, 384], [1.8, 500, 440]],
      say='Tá điền già cúi xuống nhổ một nhúm cỏ, rễ đã bám chắc, ít cũng mọc hơn một tháng.'),
 dict(bg='song', cast=[C('td', 560, face=-1, s=1.1, expr='normal', tay='chi')], cams=[[1.0, 506, 384], [1.8, 560, 400]],
      say='Ông bảo, chỗ này sạt từ mùa nước năm ngoái, chính tôi đi cấy còn trông thấy.'),
 dict(bg='song', cast=[C('cuong', 300, expr='angry', tay='chi'), C('td', 720, face=-1, expr='scared')], cams=P2,
      say='Lý Cường quát, mày là tá điền nhà tao mà dám nói thế à.'),
 dict(bg='song', cast=[C('td', 520, face=-1, s=1.1, expr='sad', act=[[0, 'gat']])], cams=[[1.0, 506, 384], [2.0, 520, 360]],
      say='Ông tá điền cúi đầu, nhưng không rút lại lời nào.'),
 dict(bg='giay', lines=[dict(t='Khúc sông cong', at=0, fs=62), dict(t='BỜ NGOÀI BỊ XÓI', at=0, fs=64, mark='v', col='#2e7a3a'), dict(t='bờ trong bồi đất', at=0, fs=56)], icons=[I('be_troi', 506, 1090, 2.2)],
      say='Ở thời tôi, nước chảy qua khúc sông cong luôn xói mạnh vào bờ phía ngoài.'),
 dict(bg='song', cast=[C('toi', 460, s=1.1, pose='cui', expr='normal', act=[[0, 'gat']])], icons=[I('be_troi', 560, 540, 1.3)], cams=[[1.0, 506, 384], [1.8, 480, 440]],
      say='Tôi bẻ một bẹ chuối, thả xuống nước ngay chân đoạn bờ tôi đắp.'),
 dict(bg='song', cast=[C('khach', 300, expr='surprised'), C('ba', 720, face=-1, expr='surprised')], icons=[I('be_troi', 506, 540, 1.4)], nen=3, cams=P2,
      say='Bẹ chuối trôi men theo dòng, đến khúc cong thì dạt thẳng vào bờ ruộng nhà cụ.'),
 dict(bg='song', cast=[C('toi', 480, s=1.1, expr='normal', tay='chi')], cams=[[1.0, 506, 384], [1.8, 480, 400]],
      say='Tôi bảo, nước đâm vào chỗ ấy từ trước khi có tôi, bờ tôi đắp ở tít trên kia.'),
 dict(bg='song', cast=[C('khach', 560, face=-1, s=1.1, expr='normal', do='so')], cams=[[1.0, 506, 384], [1.8, 560, 400]],
      say='Kỳ mục giở sổ làng, đọc to dòng nghiệm thu đoạn bờ, có hai người làm chứng điểm chỉ.'),
 dict(bg='song', cast=[C('khach', 300, expr='normal', tay='chia'), C('kien', 720, face=-1, expr='normal', do='quat')], cams=P2,
      say='Ông bảo, chính ông đi xem, bờ đắp đúng chỗ đất công, không lấn ra lòng sông.'),
 dict(bg='song', cast=[C('ba', 300, expr='happy', act=[[0, 'gat']]), C('ong', 720, face=-1, expr='happy', act=[[0.4, 'gat']])], nen=4, cams=P2,
      say='Dân làng bắt đầu xì xào, có người gật gù.'),
 dict(bg='song', cast=[C('cuong', 300, expr='angry'), C('kien', 1200, to=720, mv=1.0, face=-1, expr='normal', do='quat')], cams=P2,
      say='Lý Cường đỏ mặt, định nói nữa thì Bá Kiến đã đứng dậy, bước tới.'),
 dict(bg='song', cast=[C('kien', 560, face=-1, s=1.15, expr='happy', do='quat', act=[[0, 'gat']])], cams=[[1.0, 506, 384], [2.0, 560, 360]],
      say='Cụ cười khà khà, bảo chắc người nhà nghe nhầm, thôi, ai về nhà nấy.'),
 dict(bg='song', cast=[C('kien', 720, face=-1, expr='smug', do='quat'), C('toi', 300, expr='surprised')], cams=P2,
      say='Rồi cụ ghé sát tôi, nói khẽ, anh Chí dạo này khá lắm.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='scared', tay='om')],
      say='Câu khen ấy, tôi nghe mà lạnh cả gáy.'),
 dict(bg='song', cast=[C('toi', 480, s=1.15, expr='normal', tay='chia')], nen=4, cams=[[1.0, 506, 384], [2.0, 480, 360]],
      say='Trước khi mọi người tản đi, tôi nói to một câu.'),
 dict(bg='song', cast=[C('toi', 300, expr='normal', tay='chi'), C('kien', 720, face=-1, expr='normal', do='quat')], icons=[I('bo_coc', 506, 780, 1.3)], cams=P2,
      say='Ruộng nhà cụ mùa nước tới sẽ lở thêm. Cụ cần thì tôi đóng cọc giữ bờ, công tính theo sổ.'),
 dict(bg='song', cast=[C('kien', 600, to=1300, mv=1.4, expr='normal', do='quat'), C('cuong', 380, to=1100, mv=1.6, expr='angry')],
      say='Bá Kiến không đáp, phẩy quạt bỏ đi, Lý Cường lườm tôi một cái rồi theo sau.'),
 dict(bg='lang', cast=[C('toi', -300, to=420, mv=1.2, expr='happy', do='gay')], icons=[I('bo_coc', 760, 760, 1.4)], nen=2,
      say='Chiều hôm ấy, tôi vác hai bó cọc tre sang nhà bà cô Thị Nở.'),
 dict(bg='ngo', cast=[C('toi', 280, expr='normal', tay='chi')], icons=[I('rao_do', 680, 760, 1.5)], cams=[[1.0, 506, 384], [1.4, 540, 420]],
      say='Đoạn rào đổ dài chừng bốn sải tay, cọc cũ mục gãy ngang gốc.'),
 dict(bg='ngo', cast=[C('toi', 460, pose='cui', s=1.1, expr='normal', act=[[0, 'gat'], [1, 'gat'], [2, 'gat']])], icons=[I('bo_coc', 760, 760, 1.4)], cams=[[1.0, 506, 384], [1.8, 480, 440]],
      say='Tôi nhổ cọc mục, đào hố sâu ngang đầu gối cho rào đứng được gió.'),
 dict(bg='giay', lines=[dict(t='Hơ cháy chân cọc', at=0, fs=60), dict(t='LÂU MỤC HƠN', at=0, fs=72, mark='v', col='#2e7a3a'), dict(t='khi chôn xuống đất', at=0, fs=56)], icons=[I('bo_coc', 506, 1120, 1.8)],
      say='Ở thời tôi, chân cọc hơ lửa cho cháy xém lớp ngoài thì chôn xuống đất lâu mục hơn.'),
 dict(bg='ngo', cast=[C('toi', 460, pose='ngoi', s=1.1, expr='normal', do='gay', act=[[0, 'gat'], [1.2, 'gat']])], cams=[[1.0, 506, 384], [1.8, 460, 420]],
      say='Tôi nhóm một đống rơm, hơ từng chân cọc cho đen xém rồi mới chôn.'),
 dict(bg='ngo', cast=[C('co', 640, face=-1, s=1.1, expr='smug', do='gay', tay='chi')], cams=[[1.0, 506, 384], [1.8, 620, 400]],
      say='Bà cô chống gậy đứng xem, chê thằng này dựng rào mà cứ như nấu cơm.'),
 dict(bg='ngo', cast=[C('toi', 460, pose='cui', s=1.1, expr='happy', act=[[0, 'nhay'], [0.8, 'nhay'], [1.6, 'nhay']])], cams=[[1.0, 506, 384], [1.8, 480, 440]],
      say='Tôi chỉ cười, chôn cọc xong thì nện đất thật chặt quanh chân.'),
 dict(bg='ngo', cast=[C('toi', 280, expr='normal', tay='chi')], icons=[I('rao', 680, 760, 1.5)], cams=[[1.0, 506, 384], [1.4, 540, 420]],
      say='Nẹp tre ngang buộc lạt chéo, mắt rào thưa đều, gà cũng không chui lọt.'),
 dict(bg='ngo', cast=[C('no', 1200, to=720, mv=1.0, face=-1, expr='happy', do='bat'), C('toi', 300, expr='surprised')], cams=P2,
      say='Thị Nở bưng bát nước chè xanh ra, đặt lên cột cổng rồi đứng xa xa.'),
 dict(bg='ngo', cast=[C('co', 600, face=-1, s=1.1, expr='normal', do='gay', act=[[0, 'lac']])], cams=[[1.0, 506, 384], [1.8, 580, 400]],
      say='Bà cô liếc cháu, rồi liếc tôi, nhưng không đuổi.'),
 dict(bg='ngo', cast=[C('toi', 280, expr='happy', act=[[0, 'run']])], icons=[I('rao', 680, 760, 1.5)], cams=[[1.0, 506, 384], [1.4, 540, 420]],
      say='Gần tối, đoạn rào mới đã đứng thẳng, tôi lay thử, không nhúc nhích.'),
 dict(bg='ngo', cast=[C('co', 720, face=-1, expr='normal', do='ro'), C('toi', 300, expr='happy', act=[[0, 'gat']])], cams=P2,
      say='Bà cô đong cho tôi một bơ gạo đầy, đúng như đã hứa.'),
 dict(bg='ngo', cast=[C('co', 600, face=-1, s=1.1, expr='normal', do='gay', tay='chi')], cams=[[1.0, 506, 384], [1.8, 580, 400]],
      say='Bà bảo, cái chuồng gà sau nhà cũng sắp đổ, hôm nào rảnh thì sang.'),
 dict(bg='lang', cast=[C('toi', 200, to=820, mv=1.4, expr='happy', do='ro')], nen=2,
      say='Tôi xách gạo về, lòng nhẹ tênh như chưa từng có.'),
 dict(bg='leu_dem', cast=[C('toi', -300, to=300, mv=1.0, expr='surprised', do='ro'), C('cuong', 720, face=-1, expr='smug', do='den')], cams=P2,
      say='Nhưng về đến lều, tôi thấy có người cầm đèn đứng đợi trước cửa.'),
 dict(bg='leu_dem', cast=[C('cuong', 640, face=-1, s=1.1, expr='smug', do='den')], icons=[I('lon', 360, 760, 1.4)], cams=[[1.0, 506, 384], [1.8, 520, 420]],
      say='Là Lý Cường, bên chân hắn là một con lợn con nằm trong rọ tre.'),
 dict(bg='leu_dem', cast=[C('cuong', 720, face=-1, expr='smug', tay='chi'), C('toi', 300, expr='surprised')], icons=[I('lon', 506, 800, 1.1)], cams=P2,
      say='Hắn bảo, cha tao cho mày nuôi rẽ con lợn này, cuối năm chia đôi.'),
 dict(bg='leu_dem', cast=[C('cuong', 600, face=-1, s=1.15, expr='smug', tay='chi')], cams=[[1.0, 506, 384], [2.2, 600, 330]],
      say='Hắn cười nhếch mép, còn lợn mà chết thì mày đền cả con.'),
 dict(bg='leu_dem', cast=[C('toi', 460, s=1.1, expr='scared', tay='om')], icons=[I('lon', 760, 780, 1.1)], cams=[[1.0, 506, 384], [1.6, 540, 400]],
      say='Tôi biết, quà của Bá Kiến chẳng bao giờ là cho không.'),
 dict(bg='song_dem', cast=[C('toi', 460, s=1.1, expr='angry', do='den')], icons=[I('lon', 760, 780, 1.1)], cams=[[1.0, 506, 384], [1.6, 540, 440]],
      say='Tôi nhìn con lợn, rồi nhìn bóng Lý Cường khuất dần vào trong đêm.'),
]
for s in S: s['type'] = 'vv'
NAMES = ['Chí Phèo', 'Thị Nở', 'Bá Kiến', 'Lý Cường', 'Vũ Đại', 'Nam Cao', 'Liên Thiên']
def tts(x):
    for n in sorted(NAMES, key=len, reverse=True):
        x = re.sub(r'(?<!\[\[)(?<![\wÀ-ỹ])' + re.escape(n) + r'(?![\wÀ-ỹ])(?!\]\])', '[[' + n + ']]', x)
    return x
for s in S: s['tts'] = tts(s['say'])
sp = dict(style='vv', full=True, dao_dien=False, grade='none', format='vertical', title='Chí Phèo', part='(Tập 7)', series='LIÊN THIÊN – XUYÊN KHÔNG', badge='TẬP 7/10',
          hook_text='Xuyên không thành Chí Phèo', end_text='CÒN TIẾP', tts=True, speed=0.9, tag='lt-xkcp7', cast=CAST, shots=S,
          thumb=dict(text='Bẹ chuối trôi sông', hl='trôi sông', sub='Xuyên không – Chí Phèo', badge='TẬP 7/10'))
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w'), ensure_ascii=False)
t = json.loads(json.dumps(sp)); t['tts'] = False
for s in t['shots']:
    n = [x for x in re.split(r'(?<=[.?!…])\s+', s['say']) if x]; d = 0.0; se = []
    for x in n: se.append(round(d, 2)); d += .3 * len(x.split()) + .35
    s['dur'] = d + .5; s['_sent'] = se
t['durs'] = [s['dur'] for s in t['shots']]
json.dump(t, open(os.path.join(OUT, 'dry.json'), 'w'), ensure_ascii=False)
print(len(S), 'canh', sum(len(s['say'].split()) for s in S), 'tu', round(sum(t['durs'])), 's')
