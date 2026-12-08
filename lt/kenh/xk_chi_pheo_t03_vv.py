"""LIÊN THIÊN – XUYÊN KHÔNG: Chí Phèo, Tập 3/10 «Đòi công bằng sổ».
PHÓNG TÁC: bản sao sổ chấm công, đòi công trước mặt khách, thôi việc nhà Bá Kiến, làm thuê cho bà hàng nước/ông lão, lợp mái, trát vách,
trồng khoai, gặp Thị Nở dưới gốc chuối và đắp áo là sáng tác. Chi tiết truyện gốc (Nam Cao, 1941), mỗi chi tiết ≥ 2 nguồn (kiểm 08/12):
- Chí sống một mình trong cái lều (SGK Ngữ văn 11 nguyên văn; vietjack tóm tắt "Hắn về lều của mình"; loigiaihay tóm tắt "lều của mình");
- Thị Nở ngủ dưới gốc chuối, Chí gặp thị (SGK nguyên văn; vietjack phân tích nhân vật Thị Nở);
- Thị Nở sống với bà cô (SGK nguyên văn; vietjack phân tích Thị Nở);
- Thị Nở nấu bát cháo hành mang sang khi Chí ốm, Chí muốn làm người lương thiện (SGK nguyên văn; vietjack phân tích Thị Nở; vietjack tóm tắt);
- Thị Nở bị cả làng xa lánh, không ai để ý (SGK nguyên văn; vietjack phân tích Thị Nở).
ĐÃ BỎ: ngoại hình chê bai Thị Nở, "nghèo" (chưa đủ nguồn), "đêm trăng/gánh nước" trong truyện gốc (chỉ dùng như cảnh phóng tác), cảnh rạch mặt, mọi chi tiết đâm chém/cái chết.
Kiến thức hiện đại: giấy tờ quan trọng phải có bản sao; đòi quyền lợi trước người chứng kiến; chia tiền 3 phần (ăn – để dành – vốn);
lợp rạ chồng lớp như vảy cá; vách đất trộn rơm cho chắc, ít nứt; đào rãnh thoát nước quanh nhà; trồng khoai lang dự phòng ngày không có việc.
python3 xk_chi_pheo_t03_vv.py <thu_muc_ra> -> spec.json + dry.json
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
    'no': dict(tag='THỊ NỞ', toc='mai', ao='#8a6a8a', dai=True, quan='#3e3a34'),
}
C = lambda c, x, **k: dict(c=c, x=x, **k)
I = lambda k, x, y=700, s=1.0, **kw: dict(k=k, x=x, y=y, s=s, **kw)
P2 = [[1.0, 506, 384]]
S = [
 dict(bg='lang', cast=[C('toi', 506, s=1.15, expr='surprised', act=[[0, 'run']])], cams=[[1.0, 506, 384], [2.2, 506, 330]], nen=0,
      say='Tôi là người xuyên không vào thân Chí Phèo.'),
 dict(bg='ao', cast=[C('toi', 506, s=1.1, expr='happy', do='ro')], cams=[[1.0, 506, 384], [1.8, 506, 420]],
      say='Tập trước, tôi vét ao chín ngày, Lý Cường ném sổ chấm công vào lửa.'),
 dict(bg='nha_dem', icons=[I('noi', 506, 700, 1.4)], cast=[C('cuong', 800, face=-1, expr='smug', tay='sau')], cams=[[1.0, 506, 384], [1.8, 520, 440]],
      say='Cuốn sổ cháy xém, giấy cong lên, mùi khét bốc đầy gian bếp.'),
 dict(bg='nha_dem', cast=[C('cuong', 640, face=-1, s=1.1, expr='smug', tay='sau')], cams=[[1.0, 506, 384], [1.8, 600, 360]],
      say='Lý Cường khoanh tay, chờ xem thằng Chí Phèo nổi điên như ngày trước.'),
 dict(bg='mua', cast=[C('toi', 506, s=1.1, expr='angry', do='chai', act=[[0, 'nhay']])],
      say='Trong truyện, gặp chuyện thế này, Chí chỉ biết chửi bới và ăn vạ.'),
 dict(bg='nha_dem', cast=[C('toi', 340, s=1.1, expr='smug', do='giay'), C('cuong', 720, face=-1, expr='surprised')], cams=P2,
      say='Tôi không chửi, chỉ thò tay vào ngực áo, rút ra một mảnh giấy gấp tư.'),
 dict(bg='giay', lines=[dict(t='Giấy tờ quan trọng', at=0, fs=56), dict(t='LUÔN CÓ BẢN SAO', at=0, fs=62, mark='v', col='#2e7a3a')], icons=[I('so_mo', 506, 1080, 1.3)],
      say='Ở thời tôi, giấy tờ quan trọng bao giờ cũng phải có bản sao.'),
 dict(bg='nha_dem', cast=[C('toi', 460, pose='ngoi', expr='normal', do='giay')], icons=[I('noi', 700, 700, .6)], cams=[[1.0, 506, 384], [1.8, 480, 420]],
      say='Mỗi tối, tôi chép lại sổ công vào mảnh giấy này, giắt trong người.'),
 dict(bg='san_dem', cast=[C('td', 300, expr='normal', tay='om'), C('td2', 700, face=-1, expr='normal')], nen=0, cams=P2,
      say='Hai anh tá điền đã điểm chỉ làm chứng, vẫn đang đứng chờ ngoài sân.'),
 dict(bg='nha_giau', cast=[C('toi', -100, to=380, mv=1.0, expr='normal', do='giay')], cams=[[1.0, 506, 384]],
      say='Tôi không cãi với Lý Cường, mà đi thẳng lên nhà trên, xin gặp cụ Bá.'),
 dict(bg='nha_giau', cast=[C('khach', 300, pose='ngoi', expr='happy'), C('kien', 700, face=-1, pose='ngoi', expr='happy', do='bat')], cams=P2,
      say='Đúng lúc nhà cụ đang có khách, mấy ông kỳ mục ngồi uống trà.'),
 dict(bg='sao', cast=[C('kien', 506, s=1.1, expr='smug')],
      say='Trước mặt khách, cụ Bá lúc nào cũng muốn giữ cái tiếng người trên trước.'),
 dict(bg='nha_giau', cast=[C('toi', 400, s=1.1, expr='normal', do='giay', act=[[0, 'gat']])], cams=[[1.0, 506, 384], [1.8, 440, 380]],
      say='Tôi chắp tay, đọc to từng dòng, ngày nào vét ô nào, công bao nhiêu.'),
 dict(bg='nha_giau', cast=[C('td', 300, expr='normal', tay='chi'), C('td2', 680, face=-1, expr='normal', tay='chi')], cams=P2,
      say='Hai anh tá điền bước vào, giơ ngón tay điểm chỉ, xác nhận đúng như vậy.'),
 dict(bg='ao', cast=[C('khach', 300, expr='surprised', tay='chi'), C('kien', 700, face=-1, expr='surprised')], cams=P2,
      say='Mấy ông khách nhìn nhau, rồi kéo nhau ra xem cái ao trong vắt sau nhà.'),
 dict(bg='nha_giau', cast=[C('kien', 380, expr='angry', tay='chi'), C('cuong', 720, face=-1, expr='scared')], cams=P2,
      say='Bá Kiến cười to, quay sang mắng Lý Cường sao dám ăn bớt công người làm.'),
 dict(bg='nha_giau', cast=[C('kien', 600, face=-1, s=1.1, expr='happy', tay='chia')], icons=[I('quang_ganh', 360, 720, 1.0)], cams=[[1.0, 506, 384], [1.8, 560, 380]],
      say='Lão sai trả tôi đủ mười ngày công, còn thưởng thêm một thúng gạo.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='normal', tay='om')],
      say='Tôi biết lão không thương tôi, lão chỉ giữ cái tiếng trước mặt khách.'),
 dict(bg='cong_giau', cast=[C('toi', 420, to=-150, mv=1.2, expr='happy', do='ro')],
      say='Nhưng đủ công là đủ công, tôi cúi chào, vác thúng gạo ra về.'),
 dict(bg='cong_giau', cast=[C('cuong', 680, face=-1, expr='angry', tay='chi'), C('toi', 300, expr='normal', do='ro')], cams=P2,
      say='Ra đến cổng, Lý Cường chặn lại, rít qua kẽ răng, mày nhớ đấy.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='sad')],
      say='Ở lại làm thuê nhà này, sớm muộn gì tôi cũng bị gài.'),
 dict(bg='nha_giau', cast=[C('toi', 340, expr='normal', act=[[0, 'gat']]), C('kien', 700, face=-1, pose='ngoi', expr='surprised')], cams=P2,
      say='Sáng hôm sau, tôi xin thôi việc, cảm ơn cụ Bá rất lễ phép.'),
 dict(bg='song', cast=[C('toi', -100, to=460, mv=1.4, expr='normal', do='ro')],
      say='Tôi gánh gạo về cái lều của Chí, mái rạ thủng lỗ chỗ, vách đất nứt toác.'),
 dict(bg='giay', lines=[dict(t='1 phần ăn', at=0, fs=60), dict(t='1 phần để dành', at=0, fs=60, col='#2e7a3a'), dict(t='1 phần làm vốn', at=0, fs=60, col='#2e7a3a')], icons=[I('quang_ganh', 506, 1080, 1.4)],
      say='Tôi đong gạo chia ba phần, một phần ăn, một phần để dành, một phần làm vốn.'),
 dict(bg='lang', cast=[C('toi', -100, to=300, mv=1.0, expr='normal'), C('td', -400, to=680, mv=1.0, expr='happy', tag=False)], nen=2,
      say='Tôi đi từng nhà hỏi việc, lần này có hai anh tá điền đi cùng giới thiệu.'),
 dict(bg='lang', cast=[C('td', 680, face=-1, expr='happy', tay='chia'), C('ba', 300, expr='surprised')], nen=0, cams=P2,
      say='Anh tá điền già kể với cả xóm, thằng Chí vét ao chín ngày, không uống một giọt rượu.'),
 dict(bg='hang_com', cast=[C('ba', 680, face=-1, expr='normal', tay='chi'), C('toi', 300, expr='happy')], cams=P2,
      say='Bà hàng nước ngập ngừng một lúc, rồi thuê tôi bổ một đống củi.'),
 dict(bg='lang', cast=[C('toi', 460, pose='cui', expr='happy', do='gay', act=[[0, 'gat'], [3, 'gat']])], nen=0, cams=[[1.0, 506, 384], [1.8, 540, 440]],
      say='Tôi bổ xong, bó củi thành từng bó gọn gàng, xếp ngay ngắn bên hiên.'),
 dict(bg='hang_com', cast=[C('ba', 680, face=-1, expr='happy', do='bat'), C('toi', 300, expr='happy', tay='chia')], cams=P2,
      say='Bà đếm đi đếm lại, trả công một bát cơm đầy và hai đồng xu.'),
 dict(bg='lang', cast=[C('ong', 680, face=-1, expr='normal', tay='chi'), C('toi', 300, expr='happy')], nen=0, cams=P2,
      say='Hôm sau, ông lão hàng xóm thuê tôi lợp lại mái bếp trước mùa mưa.'),
 dict(bg='giay', lines=[dict(t='Lợp rạ chồng lớp', at=0, fs=58), dict(t='như VẢY CÁ', at=0, fs=62, mark='v', col='#2e7a3a'), dict(t='nước trôi xuôi', at=0, fs=56)], icons=[I('quang_ganh', 506, 1080, 1.4)],
      say='Tôi buộc rạ thành từng lớp chồng lên nhau như vảy cá, nước mưa trôi xuôi, không thấm vào.'),
 dict(bg='lang', cast=[C('toi', 460, pose='ngoi', expr='normal', do='so')], nen=1, cams=[[1.0, 506, 384], [1.8, 480, 420]],
      say='Mỗi việc xong, tôi lại ghi vào sổ, tên người thuê, ngày làm, tiền công.'),
 dict(bg='lang', cast=[C('ong', 300, expr='happy', tay='chi'), C('ba', 680, face=-1, expr='happy')], nen=2, cams=P2,
      say='Lần này chẳng cần ai làm chứng, người thuê trước tự giới thiệu cho người thuê sau.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='happy', tay='gio')],
      say='Đến ngày thứ mười, tôi đã có việc kín cả tuần.'),
 dict(bg='song_dem', cast=[C('toi', 460, pose='ngoi', expr='happy', do='tien')], cams=[[1.0, 506, 384], [1.8, 480, 420]],
      say='Tối ấy, tôi ngồi trước lều, đếm đi đếm lại mấy đồng xu kiếm được.'),
 dict(bg='giay', lines=[dict(t='Đồng tiền sạch', at=0, fs=60, col='#2e7a3a'), dict(t='đầu tiên', at=0, fs=60), dict(t='từ ngày ra tù', at=0, fs=56)], icons=[I('tien', 506, 1060, 2.2)],
      say='Ít ỏi, nhưng là đồng tiền sạch đầu tiên của Chí Phèo kể từ ngày ra tù.'),
 dict(bg='song_dem', cast=[C('toi', 506, s=1.1, expr='sad', tay='om', act=[[0, 'run']])], cams=[[1.0, 506, 384], [1.8, 506, 360]],
      say='Tay tôi vẫn còn run mỗi khi trời tối, nhưng đã đỡ hơn tuần trước nhiều.'),
 dict(bg='song', cast=[C('toi', 300, to=600, mv=1.4, pose='cui', expr='normal', do='ro')],
      say='Tôi bắt đầu sửa lều, trát vách bằng bùn trộn rơm, chèn kín chỗ dột.'),
 dict(bg='giay', lines=[dict(t='Bùn + rơm', at=0, fs=62), dict(t='vách chắc, ít nứt', at=0, fs=58, mark='v', col='#2e7a3a'), dict(t='không tốn đồng nào', at=0, fs=54)], icons=[I('ro', 506, 1060, 1.8)],
      say='Bùn trộn rơm phơi khô thì chắc, ít nứt, mà chẳng tốn đồng nào.'),
 dict(bg='song', cast=[C('toi', 400, pose='cui', expr='normal', do='gay', act=[[0, 'gat'], [2, 'gat']])], cams=[[1.0, 506, 384], [1.8, 460, 440]],
      say='Tôi đào một cái rãnh quanh lều, để mưa xuống nước thoát ra sông.'),
 dict(bg='song', cast=[C('toi', 440, pose='cui', expr='happy', act=[[0, 'gat']])], icons=[I('bau', 700, 720, 1.2)], cams=[[1.0, 506, 384], [1.8, 540, 440]],
      say='Rồi tôi xin mấy dây khoai lang, trồng một luống nhỏ ngay cạnh lều.'),
 dict(bg='song_dem', cast=[C('toi', -100, to=380, mv=1.2, expr='normal', do='ro')],
      say='Một tối, tôi ra bờ sông lấy nước tưới khoai.'),
 dict(bg='song_dem', cast=[C('no', 620, pose='ngoi', expr='sleepy', tag=False)], cams=[[1.0, 506, 384], [2.2, 600, 420]],
      say='Gió sông thổi mát rượi, dưới một gốc chuối có người đàn bà ngồi ngủ gật.'),
 dict(bg='song_dem', cast=[C('toi', 260, expr='surprised'), C('no', 640, pose='ngoi', expr='sleepy', tag=False)], cams=P2,
      say='Tôi bước khẽ lại gần, nhận ra cái dáng ấy ngay.'),
 dict(bg='song_dem', cast=[C('no', 560, pose='ngoi', s=1.15, expr='sleepy')], cams=[[1.0, 506, 384], [2.0, 560, 380]],
      say='Đó là Thị Nở, người cùng xóm với Chí Phèo.'),
 dict(bg='mua', cast=[C('no', 506, s=1.1, expr='sad')],
      say='Trong truyện, Thị Nở sống với bà cô, cả làng chẳng ai thèm để ý.'),
 dict(bg='giay', lines=[dict(t='Bát cháo hành', at=0, fs=64, col='#2e7a3a'), dict(t='muốn làm người', at=0, fs=58), dict(t='LƯƠNG THIỆN', at=0, fs=62, col='#2e7a3a')], icons=[I('noi', 506, 1060, 1.8)],
      say='Cũng chính thị sẽ nấu cho Chí bát cháo hành, bát cháo khiến hắn muốn làm người lương thiện.'),
 dict(bg='song_dem', cast=[C('toi', 320, expr='normal', tay='chia'), C('no', 680, pose='ngoi', expr='sleepy', tag=False)], cams=P2,
      say='Sương xuống mỗi lúc một dày, ướt cả vai áo thị.'),
 dict(bg='song_dem', cast=[C('toi', 380, to=300, mv=1.4, expr='happy'), C('no', 680, pose='ngoi', expr='sleepy')], cams=P2,
      say='Tôi cởi chiếc áo vừa giặt, khẽ đắp lên vai thị, rồi lùi ra xa.'),
 dict(bg='song_dem', cast=[C('no', 560, pose='ngoi', s=1.15, expr='surprised', act=[[0, 'nhay']])], cams=[[1.0, 506, 384], [2.0, 560, 360]],
      say='Thị Nở giật mình mở mắt, nhìn thấy cái đầu trọc lốc của tôi.'),
 dict(bg='song_dem', cast=[C('no', 640, face=-1, expr='scared', act=[[0, 'run']]), C('toi', 300, expr='surprised', tay='chia')], cams=[[1.0, 506, 384], [1.8, 520, 400]],
      say='Thị bật dậy, há miệng toan la lên giữa đêm khuya.'),
]
for s in S: s['type'] = 'vv'
NAMES = ['Chí Phèo', 'Thị Nở', 'Bá Kiến', 'Lý Cường', 'Vũ Đại', 'Nam Cao', 'Liên Thiên']
def tts(x):
    for n in sorted(NAMES, key=len, reverse=True):
        x = re.sub(r'(?<!\[\[)(?<![\wÀ-ỹ])' + re.escape(n) + r'(?![\wÀ-ỹ])(?!\]\])', '[[' + n + ']]', x)
    return x
for s in S: s['tts'] = tts(s['say'])
sp = dict(style='vv', full=True, dao_dien=False, grade='none', format='vertical', title='Chí Phèo', part='(Tập 3)', series='LIÊN THIÊN – XUYÊN KHÔNG', badge='TẬP 3/10',
          hook_text='Xuyên không thành Chí Phèo', end_text='CÒN TIẾP', tts=True, speed=0.9, tag='lt-xkcp3', cast=CAST, shots=S,
          thumb=dict(text='Đòi công bằng sổ', hl='bằng sổ', sub='Xuyên không – Chí Phèo', badge='TẬP 3/10'))
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w'), ensure_ascii=False)
t = json.loads(json.dumps(sp)); t['tts'] = False
for s in t['shots']:
    n = [x for x in re.split(r'(?<=[.?!…])\s+', s['say']) if x]; d = 0.0; se = []
    for x in n: se.append(round(d, 2)); d += .3 * len(x.split()) + .35
    s['dur'] = d + .5; s['_sent'] = se
t['durs'] = [s['dur'] for s in t['shots']]
json.dump(t, open(os.path.join(OUT, 'dry.json'), 'w'), ensure_ascii=False)
print(len(S), 'canh', sum(len(s['say'].split()) for s in S), 'tu', round(sum(t['durs'])), 's')
