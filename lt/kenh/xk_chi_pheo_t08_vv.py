"""LIÊN THIÊN – XUYÊN KHÔNG: Chí Phèo, Tập 8/10 «Con lợn nuôi rẽ».
PHÓNG TÁC: lợn con gầy yếu nhận nuôi rẽ, ra đình ghi sổ tình trạng lúc nhận, dựng chuồng sàn, ủ phân, nấu chín thức ăn,
sửa chuồng gà nhà bà cô, cân lợn có người làm chứng, nửa đêm có kẻ đổ cám mốc vào máng, chiếc khuy đồng là sáng tác.
Chi tiết truyện gốc (Nam Cao, 1941), mỗi chi tiết ≥ 2 nguồn (kiểm 11/12):
- Chí từng ao ước "một gia đình nho nhỏ. Chồng cuốc mướn cày thuê, vợ dệt vải… bỏ một con lợn nuôi để làm vốn liếng"
  (SGK Ngữ văn 11 nguyên văn; vietjack phân tích nhân vật Chí Phèo; vietjack sơ đồ tư duy; luatminhkhue phân tích);
- Lý Cường là con trai Bá Kiến (SGK nguyên văn; vietjack tóm tắt); bà cô ngăn cấm Thị Nở đến với Chí (SGK; vietjack tóm tắt).
ĐÃ BỎ: "năm sào vườn ao" (chưa đủ nguồn), mọi chi tiết đâm chém, rạch mặt, cái chết.
Kiến thức hiện đại (chăn nuôi phổ thông): chuồng khô, thoáng, dọn phân hằng ngày giảm bệnh; ủ phân cho hoai, xa nguồn nước;
nấu chín thức ăn, nước sạch; thức ăn mốc có độc tố nấm (aflatoxin) hại lợn; ghi tình trạng tài sản lúc nhận, có người làm chứng.
Không hứa chữa bệnh: lợn gầy vì đói/bẩn, chăm đúng thì lớn dần.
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
 dict(bg='leu_dem', cast=[C('cuong', 640, face=-1, s=1.1, expr='smug', do='den')], icons=[I('lon', 360, 760, 1.4)], cams=[[1.0, 506, 384], [1.6, 520, 420]],
      say='Tập trước, tôi gỡ được tiếng đắp bờ sai, rồi Lý Cường ép tôi nuôi rẽ một con lợn.'),
 dict(bg='leu_dem', cast=[C('toi', 300, pose='cui', s=1.1, expr='sad', do='den')], icons=[I('lon', 680, 780, 1.4)], cams=[[1.0, 506, 384], [1.5, 560, 430]],
      say='Đêm ấy, tôi soi đèn vào rọ, con lợn lông xơ xác, bụng óp, nằm thở khò khè.'),
 dict(bg='leu_dem', cast=[C('toi', 480, s=1.1, expr='angry', tay='om')], cams=[[1.0, 506, 384], [2.0, 480, 360]],
      say='Lợn khỏe thì nhà cụ Bá đời nào đem cho không.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='scared', tay='om')],
      say='Nó mà chết, tôi không những phải đền, còn mang tiếng thằng Chí nuôi chết lợn nhà cụ.'),
 dict(bg='giay', lines=[dict(t='Gia đình nho nhỏ', at=0, fs=60), dict(t='CHỒNG CÀY THUÊ', at=0, fs=66, mark='v', col='#a83a2a'), dict(t='vợ dệt vải', at=0, fs=58)], icons=[I('bau', 506, 1120, 1.8)],
      say='Trong truyện, Chí từng ao ước một gia đình nho nhỏ, chồng cuốc mướn cày thuê, vợ dệt vải.'),
 dict(bg='giay', lines=[dict(t='Bỏ một con lợn', at=0, fs=62), dict(t='LÀM VỐN LIẾNG', at=0, fs=70, mark='v', col='#2e7a3a'), dict(t='trong giấc mơ ấy', at=0, fs=56)], icons=[I('lon', 506, 1120, 2.0)],
      say='Hai vợ chồng sẽ nuôi một con lợn để làm vốn liếng.'),
 dict(bg='leu_dem', cast=[C('toi', 460, s=1.1, expr='sad', do='den')], icons=[I('lon', 760, 780, 1.1)], cams=[[1.0, 506, 384], [1.6, 540, 420]],
      say='Giờ con lợn đã đến tay tôi, nhưng lại là một cái bẫy.'),
 dict(bg='lang', cast=[C('toi', -300, to=440, mv=1.2, expr='normal', do='ro')], nen=3,
      say='Sáng sớm, tôi bế rọ lợn ra đình, mời kỳ mục ra xem tận mắt.'),
 dict(bg='dinh_lang', cast=[C('toi', 300, expr='normal', tay='chi'), C('khach', 720, face=-1, expr='normal')], icons=[I('lon', 506, 800, 1.1)], cams=P2,
      say='Tôi nói to, con lợn này tôi nhận tối qua, xin làng ghi rõ nó gầy yếu thế nào.'),
 dict(bg='dinh_lang', cast=[C('khach', 560, face=-1, s=1.1, expr='normal', act=[[0, 'lac']])], icons=[I('lon', 360, 780, 1.2)], cams=[[1.0, 506, 384], [1.6, 500, 420]],
      say='Kỳ mục nhấc thử, lắc đầu, bảo lợn còi, lông dựng, nhẹ chưa được nửa yến.'),
 dict(bg='dinh_lang', cast=[C('td', 280, expr='normal', act=[[0, 'gat']]), C('ba', 740, face=-1, expr='normal', act=[[0.5, 'gat']])], icons=[I('so_mo', 506, 800, 1.2)], cams=P2,
      say='Ông ghi vào sổ làng, tá điền già với bà hàng nước điểm chỉ làm chứng.'),
 dict(bg='giay', lines=[dict(t='Nhận đồ của người', at=0, fs=58), dict(t='GHI RÕ LÚC NHẬN', at=0, fs=66, mark='v', col='#2e7a3a'), dict(t='có người làm chứng', at=0, fs=54)], icons=[I('so_mo', 506, 1110, 1.8)],
      say='Ở thời tôi, nhận đồ của ai cũng phải ghi rõ tình trạng lúc nhận, có người làm chứng.'),
 dict(bg='dinh_lang', cast=[C('cuong', 620, to=1300, mv=1.4, expr='angry')], cams=[[1.0, 506, 384]],
      say='Lý Cường đứng ngoài cổng đình, mặt sa sầm, quay đi không nói câu nào.'),
 dict(bg='leu', cast=[C('toi', 300, pose='cui', s=1.1, expr='normal', act=[[0, 'gat'], [1, 'gat'], [2, 'gat']])], icons=[I('bo_coc', 720, 760, 1.3)], cams=[[1.0, 506, 384], [1.4, 480, 430]],
      say='Về lều, tôi chặt tre dựng một cái chuồng sàn, kê cao khỏi mặt đất chừng một gang tay.'),
 dict(bg='leu', cast=[C('toi', 280, expr='happy', tay='chi')], icons=[I('chuong_lon_om', 680, 780, 1.4)], cams=[[1.0, 506, 384], [1.25, 506, 430]],
      say='Sàn lát nan thưa cho phân lọt xuống, mái lợp rạ, quay lưng về phía gió bấc.'),
 dict(bg='giay', lines=[dict(t='Chuồng lợn', at=0, fs=62), dict(t='KHÔ – SẠCH – THOÁNG', at=0, fs=62, mark='v', col='#2e7a3a'), dict(t='dọn phân mỗi ngày', at=0, fs=56)], icons=[I('chuong_lon', 506, 1150, 1.6)],
      say='Ở thời tôi, chuồng khô ráo, thoáng gió, dọn phân mỗi ngày thì lợn ít ốm hơn hẳn.'),
 dict(bg='leu', cast=[C('toi', 520, pose='cui', s=1.1, expr='normal', act=[[0, 'nhay'], [0.8, 'nhay'], [1.6, 'nhay']])], cams=[[1.0, 506, 384], [1.8, 520, 440]],
      say='Tôi đào hố ủ phân cách xa chuồng và xa chum nước, phủ rơm kín bên trên.'),
 dict(bg='leu', cast=[C('toi', 600, face=-1, s=1.1, expr='normal', do='thung')], cams=[[1.0, 506, 384], [1.6, 580, 420]],
      say='Phân hoai rồi mới đem bón luống khoai, không bao giờ bón phân tươi.'),
 dict(bg='leu', cast=[C('toi', 460, pose='ngoi', s=1.1, expr='normal', do='noi', act=[[0, 'gat'], [1.2, 'gat']])], cams=[[1.0, 506, 384], [1.8, 460, 420]],
      say='Cám, rau lang, bèo ao, tôi băm nhỏ, nấu chín rồi mới đổ ra máng.'),
 dict(bg='leu', cast=[C('toi', 280, expr='normal', do='bat')], icons=[I('chuong_lon_om', 680, 780, 1.4)], cams=[[1.0, 506, 384], [1.25, 506, 430]],
      say='Nước uống tôi đun sôi để nguội, máng rửa sạch mỗi sáng.'),
 dict(bg='leu', cast=[C('toi', 300, expr='angry', act=[[0, 'lac']])], icons=[I('cam_moc', 680, 780, 1.3)], cams=[[1.0, 506, 384], [1.25, 506, 430]],
      say='Thức ăn ôi, cám mốc, tôi đổ bỏ hết, không tiếc.'),
 dict(bg='giay', lines=[dict(t='Cám mốc', at=0, fs=66), dict(t='ĐỘC CHO LỢN', at=0, fs=72, mark='v', col='#a83a2a'), dict(t='thà đổ còn hơn', at=0, fs=56)], icons=[I('cam_moc', 506, 1120, 1.8)],
      say='Ở thời tôi, người ta biết cám mốc có chất độc, lợn ăn vào còi cọc, có khi chết.'),
 dict(bg='leu', cast=[C('toi', 280, expr='sad')], icons=[I('chuong_lon_om', 680, 780, 1.5)], cams=[[1.0, 506, 384], [1.25, 506, 430]],
      say='Ba ngày đầu, con lợn chỉ ủn ủn mấy miếng rồi lại nằm.'),
 dict(bg='leu_dem', cast=[C('toi', 280, pose='ngoi', expr='happy', do='den', act=[[0, 'gat'], [1.5, 'gat']])], icons=[I('chuong_lon_om', 680, 780, 1.4)], cams=[[1.0, 506, 384], [1.25, 506, 430]],
      say='Tôi ngồi canh bên chuồng, gãi lưng cho nó, nói chuyện như nói với người.'),
 dict(bg='leu', cast=[C('toi', 280, expr='surprised', act=[[0, 'nhay']])], icons=[I('chuong_lon', 680, 780, 1.5)], cams=[[1.0, 506, 384], [1.25, 506, 430]],
      say='Đến ngày thứ năm, sáng ra nó đứng dậy, kêu eng éc đòi ăn.'),
 dict(bg='leu', cast=[C('toi', 480, s=1.15, expr='happy', act=[[0, 'run']])], cams=[[1.0, 506, 384], [2.0, 480, 360]],
      say='Tôi cười một mình, tiếng cười đầu tiên của thằng Chí mà không cần đến rượu.'),
 dict(bg='lang', cast=[C('toi', -300, to=420, mv=1.2, expr='happy', do='gay')], icons=[I('bo_coc', 760, 760, 1.3)], nen=2,
      say='Hôm sau, tôi sang sửa chuồng gà sau nhà bà cô Thị Nở, như đã hứa.'),
 dict(bg='ngo', cast=[C('toi', 280, expr='normal', tay='chi')], icons=[I('chuong_ga', 690, 780, 1.4)], cams=[[1.0, 506, 384], [1.25, 506, 430]],
      say='Chuồng cũ kê sát đất, cửa hở một khe, đêm trước chồn vừa bắt mất một con gà mái.'),
 dict(bg='ngo', cast=[C('toi', 460, pose='cui', s=1.1, expr='normal', act=[[0, 'gat'], [1, 'gat'], [2, 'gat']])], cams=[[1.0, 506, 384], [1.8, 480, 440]],
      say='Tôi kê chuồng cao lên, nẹp nan dày, làm cửa có then cài từ bên ngoài.'),
 dict(bg='ngo', cast=[C('no', 700, face=-1, s=1.1, expr='happy', do='ro', act=[[0, 'gat'], [1.2, 'gat']])], icons=[I('chuong_ga', 360, 780, 1.2)], cams=[[1.0, 506, 384], [1.25, 506, 430]],
      say='Thị Nở đứng xa xa rắc thóc cho gà, thỉnh thoảng lại liếc sang.'),
 dict(bg='ngo', cast=[C('no', 720, face=-1, expr='happy', do='ro'), C('toi', 300, expr='surprised')], cams=P2,
      say='Thị hỏi con lợn ăn được chưa, rồi để lại rổ rau lang trên cột cổng.'),
 dict(bg='ngo', cast=[C('no', 600, to=1300, mv=0.8, expr='scared'), C('co', 260, expr='angry', do='gay')], cams=P2,
      say='Bà cô ho một tiếng, thị chạy vội vào nhà.'),
 dict(bg='ngo', cast=[C('co', 300, expr='smug', do='gay', act=[[0, 'gat']])], icons=[I('chuong_ga', 690, 780, 1.4)], cams=[[1.0, 506, 384], [1.4, 520, 430]],
      say='Bà cô gõ gậy vào then cài, bảo, cái thằng này làm gì cũng kỹ.'),
 dict(bg='lang', cast=[C('ong', 720, face=-1, expr='happy'), C('toi', 300, expr='happy')], icons=[I('can_don', 506, 800, 1.0)], cams=P2,
      say='Tôi mượn cái cân đòn của ông lão, hẹn cứ bảy ngày cân lợn một lần.'),
 dict(bg='leu', cast=[C('ong', 760, face=-1, expr='normal', act=[[0, 'gat']])], icons=[I('can_don', 450, 800, 1.1)], cams=[[1.0, 506, 384], [1.25, 506, 430]],
      say='Lần cân nào cũng có ông lão đứng xem, tôi ghi vào sổ, ông điểm chỉ.'),
 dict(bg='leu', cast=[C('toi', 280, expr='happy', tay='chi')], icons=[I('chuong_lon', 680, 780, 1.5)], cams=[[1.0, 506, 384], [1.25, 506, 430]],
      say='Sau hai tuần, quả cân phải dịch xa thêm mấy nấc, lông con lợn mượt dần.'),
 dict(bg='leu', cast=[C('toi', 280, expr='happy')], icons=[I('chuong_lon', 680, 780, 1.4)], nen=4, cams=[[1.0, 506, 384]],
      say='Trẻ con trong xóm kéo nhau ra bờ rào xem con lợn của thằng Chí.'),
 dict(bg='leu_dem', cast=[C('toi', 480, pose='nam', y=660, s=1.1, expr='surprised', act=[[0, 'nhay']])], cams=[[1.0, 506, 384], [1.8, 480, 420]],
      say='Đúng đêm ấy, tôi giật mình vì tiếng lợn kêu thét ngoài chuồng.'),
 dict(bg='leu_dem', cast=[C('toi', 260, to=520, mv=0.6, run=1, expr='angry', do='den'), C('tc', 760, to=1400, mv=0.6, run=1, expr='scared')],
      say='Tôi vớ cây đèn chạy ra, chỉ kịp thấy một bóng người nhảy qua luống khoai.'),
 dict(bg='leu_dem', cast=[C('toi', 280, pose='cui', expr='surprised', do='den')], icons=[I('cam_moc', 660, 780, 1.4)], cams=[[1.0, 506, 384], [1.25, 506, 430]],
      say='Trong máng có một nắm cám xanh lốm đốm mốc, bốc mùi chua khét.'),
 dict(bg='leu_dem', cast=[C('toi', 460, s=1.1, expr='angry', act=[[0, 'nhay']])], icons=[I('chuong_lon', 760, 780, 1.1)], cams=[[1.0, 506, 384], [1.6, 540, 420]],
      say='Con lợn vừa ghé mõm ngửi, tôi đã kịp hất cả máng ra xa.'),
 dict(bg='song_dem', cast=[C('toi', 480, s=1.1, expr='normal', do='den')], cams=[[1.0, 506, 384], [1.8, 480, 400]],
      say='Tôi không đuổi theo, đuổi nhau trong đêm, đánh nhau là đúng ý người ta.'),
 dict(bg='leu_dem', cast=[C('toi', 460, s=1.1, expr='normal', act=[[0, 'gat'], [1.2, 'gat']])], icons=[I('cam_moc', 760, 780, 1.0)], cams=[[1.0, 506, 384], [1.6, 520, 420]],
      say='Tôi gói nắm cám mốc vào lá chuối, buộc lạt, treo lên mái lều làm bằng chứng.'),
 dict(bg='leu_dem', cast=[C('toi', 280, pose='ngoi', expr='sad', do='den')], icons=[I('chuong_lon', 680, 780, 1.4)], cams=[[1.0, 506, 384], [1.25, 506, 430]],
      say='Rồi tôi ngồi canh đến sáng, đèn không tắt, con lợn rúc vào góc chuồng ngủ.'),
 dict(bg='leu', cast=[C('toi', 460, pose='cui', s=1.1, expr='normal', do='den')], cams=[[1.0, 506, 384], [1.8, 480, 440]],
      say='Tờ mờ sáng, tôi lần theo dấu chân in trên luống khoai còn ướt sương.'),
 dict(bg='leu', cast=[C('toi', 280, pose='cui', expr='surprised')], icons=[I('khuy', 660, 790, 1.4)], cams=[[1.0, 506, 384], [1.25, 506, 430]],
      say='Cạnh dấu chân cuối cùng, trong bụi cỏ, có một chiếc khuy áo bằng đồng.'),
 dict(bg='giay', lines=[dict(t='Khuy áo bằng đồng', at=0, fs=58), dict(t='ÁO ĐEN TAY CHÂN', at=0, fs=64, mark='v', col='#a83a2a'), dict(t='nhà cụ Bá', at=0, fs=60)], icons=[I('khuy', 506, 1110, 2.2)],
      say='Cả làng này, chỉ áo đen của đám tay chân nhà cụ Bá mới đính khuy đồng.'),
 dict(bg='lang', cast=[C('toi', 480, s=1.15, expr='angry', tay='om')], nen=0, cams=[[1.0, 506, 384], [2.0, 480, 360]],
      say='Tôi nắm chặt chiếc khuy, nhìn về phía mái nhà cụ Bá còn le lói ánh đèn.'),
 dict(bg='song', cast=[C('toi', 480, s=1.1, expr='normal')], cams=[[1.0, 506, 384], [2.2, 480, 330]],
      say='Lần này, tôi phải đi trước họ một bước.'),
]
for s in S: s['type'] = 'vv'
NAMES = ['Chí Phèo', 'Thị Nở', 'Bá Kiến', 'Lý Cường', 'Vũ Đại', 'Nam Cao', 'Liên Thiên']
def tts(x):
    for n in sorted(NAMES, key=len, reverse=True):
        x = re.sub(r'(?<!\[\[)(?<![\wÀ-ỹ])' + re.escape(n) + r'(?![\wÀ-ỹ])(?!\]\])', '[[' + n + ']]', x)
    return x
for s in S: s['tts'] = tts(s['say'])
sp = dict(style='vv', full=True, dao_dien=False, grade='none', format='vertical', title='Chí Phèo', part='(Tập 8)', series='LIÊN THIÊN – XUYÊN KHÔNG', badge='TẬP 8/10',
          hook_text='Xuyên không thành Chí Phèo', end_text='CÒN TIẾP', tts=True, speed=0.9, tag='lt-xkcp8', cast=CAST, shots=S,
          thumb=dict(text='Con lợn nuôi rẽ', hl='nuôi rẽ', sub='Xuyên không – Chí Phèo', badge='TẬP 8/10'))
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w'), ensure_ascii=False)
t = json.loads(json.dumps(sp)); t['tts'] = False
for s in t['shots']:
    n = [x for x in re.split(r'(?<=[.?!…])\s+', s['say']) if x]; d = 0.0; se = []
    for x in n: se.append(round(d, 2)); d += .3 * len(x.split()) + .35
    s['dur'] = d + .5; s['_sent'] = se
t['durs'] = [s['dur'] for s in t['shots']]
json.dump(t, open(os.path.join(OUT, 'dry.json'), 'w'), ensure_ascii=False)
print(len(S), 'canh', sum(len(s['say'].split()) for s in S), 'tu', round(sum(t['durs'])), 's')
