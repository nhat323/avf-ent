"""LIÊN THIÊN – XUYÊN KHÔNG: Chí Phèo, Tập 4/10 «Chiếc áo bên bờ sông».
PHÓNG TÁC: Thị Nở tỉnh dậy thấy được đắp áo, nói chuyện bên bờ sông, soi đường đưa về, nói rõ tin đồn, bà cô ngăn,
lợp mái nhà bà cô, gói khoai treo ở cọc rào, Lý Cường kéo đến lều là sáng tác. Chi tiết truyện gốc (Nam Cao, 1941), mỗi chi tiết ≥ 2 nguồn (kiểm 08/12):
- Chí sống một mình trong cái lều (SGK Ngữ văn 11 nguyên văn; vietjack tóm tắt; loigiaihay tóm tắt);
- Thị Nở sống với bà cô, bà cô ngăn cấm thị đến với Chí (SGK nguyên văn; vietjack phân tích Thị Nở; vietjack tóm tắt);
- Thị Nở bị cả làng xa lánh, không ai để ý (SGK nguyên văn; vietjack phân tích Thị Nở);
- Dân làng sợ và tránh mặt Chí Phèo (SGK nguyên văn; vietjack tóm tắt; loigiaihay tóm tắt);
- Thị Nở là người duy nhất đối xử tử tế, chăm Chí bằng bát cháo hành (SGK nguyên văn; vietjack phân tích Thị Nở).
ĐÃ BỎ: ngoại hình chê bai Thị Nở, chuyện đêm Chí say gặp thị trong truyện gốc, "đêm trăng gánh nước" (chưa đủ nguồn), rạch mặt, đâm chém, cái chết.
Kiến thức hiện đại: giữ khoảng cách khi gặp người lạ ban đêm cho người ta yên tâm; tin đồn sai phải nói rõ sớm, bảo vệ danh dự người kia;
muốn được tin thì làm hơn nói; nhờ người có uy tín đứng ra giới thiệu; lợp rạ chồng lớp như vảy cá.
python3 xk_chi_pheo_t04_vv.py <thu_muc_ra> -> spec.json + dry.json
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
    'no': dict(tag='THỊ NỞ', toc='mai', ao='#8a6a8a', dai=True, quan='#3e3a34'),
}
C = lambda c, x, **k: dict(c=c, x=x, **k)
I = lambda k, x, y=700, s=1.0, **kw: dict(k=k, x=x, y=y, s=s, **kw)
P2 = [[1.0, 506, 384]]
S = [
 dict(bg='lang', cast=[C('toi', 506, s=1.15, expr='surprised', act=[[0, 'run']])], cams=[[1.0, 506, 384], [2.2, 506, 330]], nen=0,
      say='Tôi là người xuyên không vào thân Chí Phèo.'),
 dict(bg='song_dem', cast=[C('toi', 506, s=1.1, expr='happy', do='giay')], cams=[[1.0, 506, 384], [1.8, 506, 420]],
      say='Tập trước, tôi đòi đủ công, thôi việc nhà Bá Kiến, rồi gặp Thị Nở ngủ bên bờ sông.'),
 dict(bg='song_dem', cast=[C('no', 560, pose='ngoi', s=1.15, expr='surprised', act=[[0, 'nhay']])], cams=[[1.0, 506, 384], [2.0, 560, 380]],
      say='Thị Nở há miệng, nhưng chưa kịp la thì chiếc áo trên vai tuột xuống đất.'),
 dict(bg='song_dem', cast=[C('no', 660, face=-1, expr='surprised'), C('toi', 280, expr='normal', tay='gio')], cams=P2,
      say='Thị cúi nhìn cái áo, rồi nhìn tôi đang đứng lùi tận mép nước.'),
 dict(bg='song_dem', cast=[C('toi', 460, s=1.1, expr='normal', tay='gio')], cams=[[1.0, 506, 384], [1.8, 480, 400]],
      say='Tôi giơ hai tay lên, nói thật khẽ, tôi chỉ đắp áo vì sương xuống lạnh.'),
 dict(bg='giay', lines=[dict(t='Gặp người lạ ban đêm', at=0, fs=52), dict(t='GIỮ KHOẢNG CÁCH', at=0, fs=60, mark='v', col='#2e7a3a'), dict(t='cho người ta yên tâm', at=0, fs=52)], icons=[I('den', 506, 1080, 1.6)],
      say='Ở thời tôi, gặp người lạ ban đêm, phải giữ khoảng cách cho người ta yên tâm.'),
 dict(bg='song_dem', cast=[C('no', 560, s=1.1, expr='normal', do='giay')], cams=[[1.0, 506, 384], [1.8, 560, 400]],
      say='Thị Nở nhặt cái áo lên, cầm ngập ngừng, không biết nên trả hay nên giữ.'),
 dict(bg='song_dem', cast=[C('toi', 300, expr='happy', tay='chia'), C('no', 680, face=-1, expr='normal')], cams=P2,
      say='Tôi bảo thị cứ khoác đi, áo vừa giặt sạch, sáng mai trả cũng được.'),
 dict(bg='song_dem', cast=[C('no', 600, pose='ngoi', s=1.1, expr='normal')], cams=[[1.0, 506, 384], [2.0, 600, 400]],
      say='Thị khoác áo, ngồi xuống gốc chuối, mắt vẫn dè chừng nhìn tôi.'),
 dict(bg='mua', cast=[C('no', 506, s=1.1, expr='sad')],
      say='Trong truyện, cả làng chẳng ai thèm để ý đến Thị Nở.'),
 dict(bg='lang', cast=[C('toi', 506, s=1.1, expr='sad', tay='om')], nen=2,
      say='Còn Chí Phèo thì đi đến đâu, người ta tránh mặt đến đấy.'),
 dict(bg='leu_dem', cast=[C('toi', 380, pose='ngoi', expr='normal'), C('no', 760, face=-1, pose='ngoi', expr='normal')], cams=P2,
      say='Hai con người bị cả làng xa lánh, giờ ngồi cách nhau một quãng bờ sông.'),
 dict(bg='leu_dem', cast=[C('toi', 460, pose='ngoi', s=1.1, expr='normal')], cams=[[1.0, 506, 384], [1.8, 480, 420]],
      say='Tôi ngồi xuống bãi cỏ, quay mặt ra sông, để thị đỡ ngại.'),
 dict(bg='song_dem', cast=[C('no', 600, pose='ngoi', s=1.1, expr='surprised')], cams=[[1.0, 506, 384], [1.8, 600, 380]],
      say='Thị hỏi lí nhí, sao hôm nay anh Chí không say.'),
 dict(bg='leu_dem', cast=[C('toi', 460, s=1.1, expr='happy', tay='chi')], cams=[[1.0, 506, 384], [1.8, 480, 400]],
      say='Tôi kể tôi bỏ rượu đã gần một tháng, giờ đi làm thuê kiếm sống.'),
 dict(bg='song_dem', cast=[C('no', 640, face=-1, expr='smug', tay='chi'), C('toi', 300, expr='normal')], cams=P2,
      say='Thị không tin, bảo người làng đồn anh Chí đi đâu cũng chửi.'),
 dict(bg='leu_dem', cast=[C('toi', 520, expr='happy', tay='chi', face=-1)], cams=[[1.0, 506, 384], [1.8, 400, 420]],
      say='Tôi cười, chỉ tay về luống khoai mới trồng cạnh túp lều.'),
 dict(bg='leu_dem', cast=[C('no', 600, face=-1, expr='surprised')], cams=[[1.0, 506, 384], [2.0, 300, 440]],
      say='Thị nhìn theo, thấy luống đất vun thẳng tắp, mấy dây khoai đã bén rễ.'),
 dict(bg='song_dem', cast=[C('no', 560, pose='ngoi', s=1.1, expr='happy')], cams=[[1.0, 506, 384], [1.8, 560, 400]],
      say='Thị kể ở nhà nóng quá, thị ra sông hóng gió rồi ngủ quên.'),
 dict(bg='song_dem', cast=[C('no', 560, s=1.1, expr='scared', act=[[0, 'nhay']])], cams=[[1.0, 506, 384], [1.8, 560, 380]],
      say='Rồi thị đứng phắt dậy, bảo phải về ngay kẻo bà cô thức dậy không thấy.'),
 dict(bg='ngo', cast=[C('toi', -100, to=720, mv=1.4, expr='normal', do='den'), C('no', -320, to=300, mv=1.0, expr='normal')], nen=0,
      say='Tôi không giữ, chỉ cầm cây đèn dầu đi trước, cách thị năm bước, soi đường.'),
 dict(bg='ngo_dem', cast=[C('toi', 300, expr='normal', do='den'), C('no', 700, face=-1, expr='happy')], cams=P2,
      say='Đến đầu ngõ nhà thị, tôi dừng lại, không bước vào.'),
 dict(bg='ngo_dem', cast=[C('no', 600, face=-1, s=1.1, expr='happy', do='giay')], cams=[[1.0, 506, 384], [1.8, 580, 400]],
      say='Thị cởi áo trả tôi, khẽ nói cảm ơn, rồi lách qua cổng tre đi vào.'),
 dict(bg='giay', lines=[dict(t='Người duy nhất', at=0, fs=60), dict(t='TỬ TẾ', at=0, fs=72, mark='v', col='#2e7a3a'), dict(t='với Chí Phèo', at=0, fs=60)], icons=[I('noi', 506, 1080, 1.6)],
      say='Trong truyện, Thị Nở là người duy nhất từng đối xử tử tế với Chí.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='happy', tay='om')],
      say='Lần này, tôi muốn sự tử tế ấy đến từ cả hai phía.'),
 dict(bg='hang_com', cast=[C('toi', -100, to=300, mv=1.2, expr='normal', do='ro'), C('ba', 700, face=-1, expr='smug')], cams=P2,
      say='Sáng hôm sau, tôi vẫn đi bổ củi thuê cho bà hàng nước như thường lệ.'),
 dict(bg='hang_com', cast=[C('ba', 680, face=-1, expr='smug', tay='chi'), C('toi', 300, expr='surprised')], cams=P2,
      say='Bà nheo mắt cười, bảo cả xóm đồn ầm lên rồi đấy.'),
 dict(bg='lang', cast=[C('ong', 300, expr='surprised', tay='chi'), C('ba', 700, face=-1, expr='smug', tay='chia')], nen=2, cams=P2,
      say='Có người thấy thằng Chí đưa Thị Nở về tận ngõ lúc nửa đêm.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='scared', act=[[0, 'nhay']])],
      say='Tôi giật mình, ở cái làng này một lời đồn chạy nhanh hơn ngựa.'),
 dict(bg='giay', lines=[dict(t='Tin đồn sai', at=0, fs=60), dict(t='NÓI RÕ SỚM', at=0, fs=64, mark='v', col='#2e7a3a'), dict(t='kẻo thành sự thật', at=0, fs=54)], icons=[I('so_mo', 506, 1080, 1.3)],
      say='Ở thời tôi, tin đồn sai mà không nói rõ sớm, để lâu sẽ thành thật.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='normal', tay='om')],
      say='Mà đây không chỉ là chuyện của tôi, còn là danh dự của một người con gái.'),
 dict(bg='hang_com', cast=[C('toi', 300, expr='normal', tay='chia'), C('ba', 700, face=-1, expr='normal')], cams=P2,
      say='Tôi kể rõ, đêm qua Thị Nở ngủ quên ngoài sông, tôi đắp áo rồi soi đèn đưa về.'),
 dict(bg='hang_com', cast=[C('ba', 600, face=-1, s=1.1, expr='happy', tay='chia')], cams=[[1.0, 506, 384], [1.8, 580, 400]],
      say='Bà gật gù, bảo thế thì tử tế, để bà nói lại với mấy bà trong xóm.'),
 dict(bg='ngo', cast=[C('toi', -100, to=320, mv=1.2, expr='normal')], nen=1,
      say='Trưa ấy, tôi đi qua ngõ nhà Thị Nở, nghe tiếng quát tháo trong nhà.'),
 dict(bg='ngo', cast=[C('co', 700, face=-1, expr='angry', do='gay', tay='chi'), C('toi', 300, expr='surprised')], cams=P2,
      say='Bà cô chống gậy bước ra, chỉ thẳng mặt tôi, bảo tránh xa cháu bà ra.'),
 dict(bg='ngo', cast=[C('toi', 300, expr='sad', act=[[0, 'gat']]), C('co', 700, face=-1, expr='angry', do='gay')], cams=P2,
      say='Tôi không cãi, chắp tay cúi đầu chào bà cô.'),
 dict(bg='ngo', cast=[C('toi', 420, s=1.1, expr='normal', tay='om')], cams=[[1.0, 506, 384], [1.8, 440, 400]],
      say='Tôi thưa, con chỉ đưa thị về cho an toàn, từ nay con không để thị mang tiếng.'),
 dict(bg='ngo', cast=[C('co', 600, face=-1, s=1.1, expr='angry', do='gay', act=[[0, 'nhay']])], cams=[[1.0, 506, 384], [1.8, 580, 380]],
      say='Bà cô hừ một tiếng, kéo sập cánh cổng tre.'),
 dict(bg='ngo', cast=[C('no', 720, face=-1, expr='sad', tag=False), C('toi', 300, expr='surprised')], cams=P2,
      say='Sau rặng tre, tôi thấy Thị Nở ló đầu ra nhìn, rồi vội thụt vào.'),
 dict(bg='giay', lines=[dict(t='Muốn người ta tin', at=0, fs=58), dict(t='LÀM', at=0, fs=72, mark='v', col='#2e7a3a'), dict(t='hơn là nói', at=0, fs=58)], icons=[I('ro', 506, 1060, 1.8)],
      say='Tôi biết, muốn bà cô tin, nói bao nhiêu cũng không bằng làm.'),
 dict(bg='lang', mua=1.0, cast=[C('co', 640, face=-1, expr='sad', do='noi')], cams=[[1.0, 506, 384], [1.8, 600, 400]],
      say='Mấy hôm sau, mưa đầu mùa đổ xuống, mái nhà bà cô dột mấy chỗ.'),
 dict(bg='lang', cast=[C('toi', 300, expr='normal', tay='chia'), C('ong', 700, face=-1, expr='happy')], nen=0, cams=P2,
      say='Tôi không tự ý trèo lên, mà nhờ ông lão hàng xóm sang hỏi giúp.'),
 dict(bg='ngo', cast=[C('ong', 300, expr='happy', tay='chi'), C('co', 700, face=-1, expr='normal', do='gay')], cams=P2,
      say='Ông lão bảo bà cô, thằng Chí lợp mái bếp cho tôi, kín như bưng.'),
 dict(bg='ngo', cast=[C('co', 640, face=-1, s=1.1, expr='normal', do='gay')], cams=[[1.0, 506, 384], [1.8, 620, 400]],
      say='Bà cô ngần ngừ mãi, rồi cho lợp, nhưng ông lão phải đứng dưới trông.'),
 dict(bg='lang', cast=[C('toi', 400, pose='cui', expr='normal', do='gay', act=[[0, 'gat'], [2, 'gat']])], icons=[I('quang_ganh', 760, 720, 1.0)], cams=[[1.0, 506, 384], [1.8, 460, 420]],
      say='Tôi lợp rạ chồng lớp như vảy cá, y như mái bếp nhà ông lão.'),
 dict(bg='lang', cast=[C('toi', 300, to=620, mv=1.6, pose='cui', expr='happy', do='choi')], nen=0,
      say='Lợp xong, tôi gom hết rạ mục, quét sạch sân, không nhận một đồng nào.'),
 dict(bg='lang', cast=[C('no', 660, face=-1, expr='happy', do='bat'), C('toi', 300, expr='surprised')], cams=P2,
      say='Thị Nở bưng ra một bát nước chè xanh, đặt trên bậc cửa rồi lùi vào.'),
 dict(bg='leu_dem', cast=[C('toi', 600, to=380, mv=1.2, expr='normal', do='ro')],
      say='Tối hôm ấy, tôi ra bờ sông tưới luống khoai như mọi khi.'),
 dict(bg='leu_dem', cast=[C('toi', 420, s=1.1, expr='surprised', face=-1)], cams=[[1.0, 506, 384], [2.0, 300, 440]],
      say='Trên cọc rào cạnh luống khoai, có một gói lá chuối ai treo sẵn.'),
 dict(bg='leu_dem', cast=[C('toi', 460, pose='ngoi', s=1.1, expr='happy', do='bat')], cams=[[1.0, 506, 384], [1.8, 480, 420]],
      say='Mở ra, bên trong là mấy củ khoai luộc còn ấm.'),
 dict(bg='leu_dem', cast=[C('toi', 460, pose='ngoi', s=1.1, expr='happy', do='bat')], cams=[[1.0, 506, 384], [1.8, 480, 400]],
      say='Tôi ngồi ăn củ khoai, thấy ngọt hơn mọi bữa từ ngày xuyên không.'),
 dict(bg='leu_dem', cast=[C('toi', 460, s=1.1, expr='scared', act=[[0, 'nhay']])], cams=[[1.0, 506, 384], [1.8, 460, 380]],
      say='Nhưng ngay lúc ấy, có tiếng chân rậm rịch từ phía đường làng.'),
 dict(bg='leu_dem', cast=[C('cuong', 1200, to=700, mv=1.2, face=-1, expr='smug', do='den'), C('toi', 300, expr='scared')], cams=P2,
      say='Lý Cường dẫn hai tên tay chân, cầm đèn đi thẳng về phía túp lều.'),
]
for s in S: s['type'] = 'vv'
NAMES = ['Chí Phèo', 'Thị Nở', 'Bá Kiến', 'Lý Cường', 'Vũ Đại', 'Nam Cao', 'Liên Thiên']
def tts(x):
    for n in sorted(NAMES, key=len, reverse=True):
        x = re.sub(r'(?<!\[\[)(?<![\wÀ-ỹ])' + re.escape(n) + r'(?![\wÀ-ỹ])(?!\]\])', '[[' + n + ']]', x)
    return x
for s in S: s['tts'] = tts(s['say'])
sp = dict(style='vv', full=True, dao_dien=False, grade='none', format='vertical', title='Chí Phèo', part='(Tập 4)', series='LIÊN THIÊN – XUYÊN KHÔNG', badge='TẬP 4/10',
          hook_text='Xuyên không thành Chí Phèo', end_text='CÒN TIẾP', tts=True, speed=0.9, tag='lt-xkcp4', cast=CAST, shots=S,
          thumb=dict(text='Chiếc áo bên sông', hl='bên sông', sub='Xuyên không – Chí Phèo', badge='TẬP 4/10'))
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w'), ensure_ascii=False)
t = json.loads(json.dumps(sp)); t['tts'] = False
for s in t['shots']:
    n = [x for x in re.split(r'(?<=[.?!…])\s+', s['say']) if x]; d = 0.0; se = []
    for x in n: se.append(round(d, 2)); d += .3 * len(x.split()) + .35
    s['dur'] = d + .5; s['_sent'] = se
t['durs'] = [s['dur'] for s in t['shots']]
json.dump(t, open(os.path.join(OUT, 'dry.json'), 'w'), ensure_ascii=False)
print(len(S), 'canh', sum(len(s['say'].split()) for s in S), 'tu', round(sum(t['durs'])), 's')
