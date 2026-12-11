"""LIÊN THIÊN – XUYÊN KHÔNG: Chí Phèo, Tập 10/10 «Mâm trầu cau» – HẾT.
PHÓNG TÁC: cân lợn cuối năm ở đình có người chứng, chia đôi theo giá chợ, Lý Cường nhận đúng nửa và điểm chỉ;
mang trầu cau hỏi Thị Nở, bà cô đặt ba điều, cưới giản dị không vay nợ, khung cửi, lợn nái giống – là sáng tác.
Chi tiết truyện gốc (Nam Cao, 1941), mỗi chi tiết ≥ 2 nguồn:
- Chí mơ "gia đình nho nhỏ", chồng cuốc mướn cày thuê, vợ dệt vải, bỏ một con lợn nuôi làm vốn liếng (SGK nguyên văn; vietjack phân tích nhân vật; vietjack sơ đồ tư duy; luatminhkhue – kiểm 11/12);
- Thị Nở mang bát cháo hành khi Chí ốm (SGK; vietjack tóm tắt; loigiaihay tóm tắt – kiểm 08/12);
- bà cô ngăn Thị Nở đến với Chí; Lý Cường là con Bá Kiến (SGK; vietjack tóm tắt).
ĐÃ BỎ: "khá giả thì mua dăm ba sào ruộng" (chưa kiểm đủ 2 nguồn lượt này), mọi chi tiết đâm chém, rạch mặt, cái chết, câu "ai cho tao lương thiện".
Kiến thức hiện đại: chia tài sản chung theo cân + giá chợ, có người chứng, ghi sổ hai bên; chia tiền làm phần (vốn, nguyên liệu, quỹ phòng ốm);
cưới vừa sức, không vay nợ làm cỗ.
python3 xk_chi_pheo_t10_vv.py <thu_muc_ra> -> spec.json + dry.json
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
 dict(bg='ngo', cast=[C('co', 720, face=-1, expr='smug', do='gay'), C('toi', 300, expr='surprised')], icons=[I('khuy', 506, 760, 0.9)], cams=P2,
      say='Tập trước, tôi vạch mặt kẻ đổ cám mốc, bà cô nhắn cuối năm mang trầu cau sang.'),
 dict(bg='lang', cast=[C('no', -300, to=440, mv=1.0, expr='happy', do='ro')], nen=2,
      say='Từ hôm ấy, chiều nào Thị Nở cũng sang đưa rau, và về trước lúc tắt nắng.'),
 dict(bg='leu', cast=[C('no', 300, expr='happy', act=[[0.4, 'gat']])], icons=[I('rao', 680, 760, 1.4)], cams=[[1.0, 506, 384], [1.25, 506, 430]],
      say='Thị đứng ngoài rào, đặt rổ rau lang lên cột, nói vài câu rồi đi.'),
 dict(bg='dong', cast=[C('toi', -300, to=480, mv=0.9, expr='normal', do='choi')], nen=3,
      say='Tôi đi làm thuê khắp làng, ai thuê gì làm nấy, tối về ghi công vào sổ.'),
 dict(bg='leu', cast=[C('ong', 280, expr='happy', act=[[0, 'gat'], [1.2, 'gat']])], icons=[I('can_don', 700, 760, 0.8)], cams=[[1.0, 506, 384], [1.25, 506, 430]],
      say='Con lợn lớn từng ngày, bảy ngày cân một lần, ông lão vẫn sang điểm chỉ.'),
 dict(bg='leu', cast=[C('toi', 280, expr='happy')], icons=[I('chuong_lon', 680, 780, 1.5)], cams=[[1.0, 506, 384], [1.25, 506, 430]],
      say='Gần Tết, bụng lợn tròn căng, cứ thấy bóng tôi là ủn ỉn đòi ăn.'),
 dict(bg='lang', cast=[C('toi', -300, to=440, mv=1.0, expr='normal', do='ro')], nen=3,
      say='Sáng hai mươi tháng Chạp, tôi dắt lợn ra đình, cân trước mặt cả làng.'),
 dict(bg='dinh_lang', cast=[C('khach', 506, s=1.1, expr='normal')], nen=4, cams=[[1.0, 506, 384], [1.5, 506, 420]],
      say='Kỳ mục ngồi giữa, ông lão và bà hàng nước đứng hai bên làm chứng.'),
 dict(bg='dinh_lang', cast=[C('cuong', -200, to=640, mv=0.6, expr='angry'), C('tc', -500, to=300, mv=0.6, expr='smug')],
      say='Lý Cường đến cùng một gã tay chân mới, mặt hằm hằm.'),
 dict(bg='dinh_lang', cast=[C('ong', 280, expr='normal', act=[[0, 'gat']])], icons=[I('can_don', 700, 760, 0.9)], cams=[[1.0, 506, 384], [1.25, 506, 430]],
      say='Quả cân trượt dần trên đòn, cả đình nín thở.'),
 dict(bg='giay', lines=[dict(t='Lúc nhận', at=0, fs=60), dict(t='CHƯA NỬA YẾN', at=0, fs=68, mark='v', col='#a83a2a'), dict(t='nay hơn năm yến', at=0, fs=60)], icons=[I('lon', 506, 1120, 2.0)],
      say='Hơn năm yến, gấp mười lần lúc nhận con lợn còi.'),
 dict(bg='dinh_lang', cast=[C('khach', 300, expr='happy', act=[[0.5, 'gat']])], icons=[I('so_mo', 680, 720, 1.2)], cams=[[1.0, 506, 384], [1.25, 506, 430]],
      say='Kỳ mục đọc to dòng sổ cũ, lợn còi, chưa được nửa yến, rồi ghi dòng mới.'),
 dict(bg='dinh_lang', cast=[C('cuong', 480, s=1.15, expr='angry', tay='chi', act=[[0, 'nhay']])], cams=[[1.0, 506, 384], [2.0, 480, 360]],
      say='Lý Cường đòi trừ thúng cám nhà cụ bù, tính là vốn của nhà cụ.'),
 dict(bg='dinh_lang', cast=[C('toi', 300, expr='normal', tay='chi'), C('cuong', 720, face=-1, expr='surprised')], icons=[I('so_mo', 506, 730, 0.9)], cams=P2,
      say='Tôi lật đúng trang có dòng, cám nhà cụ bù, không phải tôi xin.'),
 dict(bg='dinh_lang', cast=[C('khach', 300, expr='angry', tay='chi'), C('cuong', 720, face=-1, expr='sad')], cams=P2,
      say='Kỳ mục gõ ngón tay vào dòng ấy, bảo nuôi rẽ thì chia đôi, không trừ gì.'),
 dict(bg='giay', lines=[dict(t='Chia chung', at=0, fs=64), dict(t='THEO CÂN, GIÁ CHỢ', at=0, fs=62, mark='v', col='#2e7a3a'), dict(t='có người chứng', at=0, fs=58)], icons=[I('can_don', 506, 1180, 1.1)],
      say='Ở thời tôi, chia chung phải theo cân, theo giá chợ, có người chứng, ghi sổ cả hai bên.'),
 dict(bg='dinh_lang', cast=[C('ba', 480, s=1.1, expr='happy', tay='chi', act=[[0, 'gat']])], cams=[[1.0, 506, 384], [1.8, 480, 400]],
      say='Bà hàng nước báo giá lợn ở chợ huyện sáng nay, cả đình gật gù.'),
 dict(bg='dinh_lang', cast=[C('toi', 300, expr='normal'), C('cuong', 720, face=-1, expr='angry')], cams=P2,
      say='Tôi để Lý Cường chọn, lấy cả con thì trả nửa tiền, hay để tôi bán rồi chia tiền.'),
 dict(bg='dinh_lang', cast=[C('cuong', 480, s=1.1, pose='cui', expr='sad', do='tien')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Hắn chọn lấy cả con, đếm tiền ra chõng, tay run run.'),
 dict(bg='dinh_lang', cast=[C('khach', 300, expr='normal', tay='chi'), C('cuong', 720, face=-1, expr='sad')], icons=[I('dau_tay', 506, 760, 0.8)], cams=P2,
      say='Kỳ mục bắt hắn điểm chỉ vào sổ, ngay cạnh dấu tay của tôi.'),
 dict(bg='cong_giau', cast=[C('kien', 480, s=1.1, expr='smug', do='quat')], cams=[[1.0, 506, 384], [1.8, 480, 400]],
      say='Bá Kiến không ra đình, chỉ sai người nhắn một câu, anh Chí khá lắm.'),
 dict(bg='giay', lines=[dict(t='Ước mơ của Chí', at=0, fs=60), dict(t='GIA ĐÌNH NHO NHỎ', at=0, fs=64, mark='v', col='#a83a2a'), dict(t='chồng cuốc, vợ dệt', at=0, fs=58)], icons=[I('khung_cui', 506, 1200, 1.1)],
      say='Trong truyện, Chí từng mơ một gia đình nho nhỏ, chồng cuốc mướn cày thuê, vợ dệt vải.'),
 dict(bg='leu', cast=[C('toi', 280, expr='happy', do='tien')], icons=[I('lon', 680, 780, 1.4)], cams=[[1.0, 506, 384], [1.25, 506, 430]],
      say='Họ bỏ một con lợn nuôi làm vốn liếng, và tôi đang cầm cái vốn ấy trong tay.'),
 dict(bg='giay', lines=[dict(t='Chia ba phần', at=0, fs=64), dict(t='LỢN GIỐNG · SỢI', at=0, fs=66, mark='v', col='#2e7a3a'), dict(t='để dành phòng ốm', at=0, fs=58)], icons=[I('lon', 506, 1120, 1.8)],
      say='Tôi chia tiền làm ba phần, một mua lợn nái giống, một mua sợi, một để dành phòng ốm.'),
 dict(bg='lang', cast=[C('toi', -300, to=440, mv=1.0, expr='happy')], icons=[I('trau_cau', 800, 780, 1.0)], nen=3,
      say='Chiều ấy, tôi mua một mâm trầu cau ở chợ, phủ khăn đỏ cẩn thận.'),
 dict(bg='ngo', cast=[C('toi', -300, to=300, mv=0.8, expr='happy'), C('ong', 720, face=-1, expr='happy'), ],
      say='Ông lão mặc áo the cũ, bà hàng nước chải lại tóc, cùng tôi sang nhà bà cô.'),
 dict(bg='nha', cast=[C('co', 480, s=1.1, expr='normal', do='gay')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Bà cô ngồi giữa nhà, gậy dựng bên chân, mặt nghiêm như ở đình.'),
 dict(bg='nha', cast=[C('no', 480, s=1.15, expr='happy', act=[[0, 'gat'], [1, 'gat']])], cams=[[1.0, 506, 384], [2.0, 480, 360]],
      say='Thị Nở nấp sau vách, thò nửa mặt ra nhìn.'),
 dict(bg='nha', cast=[C('co', 720, face=-1, expr='angry', do='gay', tay='chi'), C('toi', 300, expr='surprised')], cams=P2,
      say='Câu đầu tiên bà hỏi, mày còn uống rượu không.'),
 dict(bg='nha', cast=[C('toi', 480, s=1.1, expr='normal')], cams=[[1.0, 506, 384], [1.8, 480, 400]],
      say='Tôi thưa, từ hôm đổ chai rượu đầu năm, chưa uống lại một giọt.'),
 dict(bg='nha', cast=[C('ong', 300, expr='happy', act=[[0, 'gat']]), C('ba', 720, face=-1, expr='happy', act=[[0.4, 'gat']])], cams=P2,
      say='Ông lão và bà hàng nước cùng gật, cả xóm đều biết.'),
 dict(bg='nha', cast=[C('toi', 280, pose='cui', expr='normal', act=[[0, 'gat']])], icons=[I('so_mo', 680, 730, 1.2)], cams=[[1.0, 506, 384], [1.25, 506, 430]],
      say='Tôi đặt cuốn sổ công lên phản, mỗi ngày làm gì, công bao nhiêu, ai điểm chỉ.'),
 dict(bg='nha', cast=[C('co', 300, pose='cui', expr='normal', do='gay', act=[[0, 'gat'], [1.4, 'gat']])], icons=[I('so_mo', 680, 730, 1.2)], cams=[[1.0, 506, 384], [1.25, 506, 430]],
      say='Bà cô lật từng trang rất lâu, ngón tay dò theo từng dòng.'),
 dict(bg='giay', lines=[dict(t='Ba điều của bà cô', at=0, fs=56), dict(t='KHÔNG RƯỢU', at=0, fs=70, mark='v', col='#a83a2a'), dict(t='không chửi, có sổ', at=0, fs=58)], icons=[I('so_mo', 506, 1110, 1.8)],
      say='Bà đặt ba điều, không rượu, không chửi bới, việc gì cũng phải có sổ.'),
 dict(bg='nha', cast=[C('toi', 300, expr='happy'), C('co', 720, face=-1, expr='surprised', do='gay')], cams=P2,
      say='Tôi chắp tay nhận cả ba, xin thêm một điều, không vay nợ để làm cỗ.'),
 dict(bg='giay', lines=[dict(t='Cưới vay nợ', at=0, fs=64), dict(t='CẢ NĂM TRẢ NỢ', at=0, fs=66, mark='v', col='#a83a2a'), dict(t='cưới vừa sức mình', at=0, fs=58)], icons=[I('trau_cau', 506, 1150, 1.5)],
      say='Ở thời tôi, nhiều đôi vay nợ làm cỗ cưới, cưới xong cả năm trả nợ.'),
 dict(bg='nha', cast=[C('co', 300, expr='happy', do='gay', act=[[0.8, 'gat']])], icons=[I('trau_cau', 680, 740, 1.2)], cams=[[1.0, 506, 384], [1.25, 506, 430]],
      say='Bà cô nhìn tôi một lúc lâu, rồi gật đầu, nhận mâm trầu cau.'),
 dict(bg='lang', cast=[C('toi', 300, expr='happy'), C('no', 720, face=-1, expr='happy')], nen=4, cams=P2,
      say='Đám cưới làm vào một sáng đầu xuân, không cỗ bàn, không pháo.'),
 dict(bg='leu', cast=[C('td', 300, expr='happy', do='bat'), C('ba', 720, face=-1, expr='happy')], nen=3, cams=P2,
      say='Mấy nhà hàng xóm sang uống bát nước chè xanh, ăn củ khoai luộc.'),
 dict(bg='leu', cast=[C('co', 720, face=-1, expr='sad', do='gay', tay='chi'), C('toi', 300, expr='normal')], cams=P2,
      say='Bà cô dắt Thị Nở sang túp lều, dặn tôi phải đối xử tử tế với cháu bà.'),
 dict(bg='leu', cast=[C('ong', 300, expr='normal', act=[[0, 'gat'], [1, 'gat']]), C('toi', 720, face=-1, expr='happy', do='choi')], cams=P2,
      say='Ông lão giúp tôi dựng thêm một gian, lợp rạ vảy cá như ngày nào.'),
 dict(bg='leu', cast=[C('toi', 280, expr='happy', act=[[0, 'gat']])], icons=[I('khung_cui', 680, 780, 1.1)], cams=[[1.0, 506, 384], [1.25, 506, 430]],
      say='Tôi đóng cho Thị Nở một khung cửi bằng tre và gỗ xoan, đặt cạnh cửa.'),
 dict(bg='leu', cast=[C('no', 280, expr='happy')], icons=[I('khung_cui', 640, 780, 1.1), I('chuong_lon', 900, 790, 0.9)], cams=[[1.0, 506, 384]],
      say='Tiếng thoi đưa lách cách từ sáng, xen tiếng lợn nái ủn ỉn trong chuồng.'),
 dict(bg='dong', cast=[C('toi', 480, s=1.1, expr='happy', do='choi', act=[[0, 'gat'], [1, 'gat']])], nen=2, cams=[[1.0, 506, 384], [1.5, 480, 420]],
      say='Tôi đi cày thuê, cuốc mướn, tối về vẫn ghi sổ, giờ có thêm một người ngồi nghe.'),
 dict(bg='giay', lines=[dict(t='Truyện gốc', at=0, fs=62), dict(t='CHỈ DÁM MƠ', at=0, fs=70, mark='v', col='#a83a2a'), dict(t='ở đây thành thật', at=0, fs=58)], icons=[I('khung_cui', 506, 1200, 1.1)],
      say='Trong truyện gốc, giấc mơ gia đình nho nhỏ ấy, Chí chỉ dám nghĩ tới.'),
 dict(bg='leu', cast=[C('toi', 300, expr='happy'), C('no', 720, face=-1, expr='happy')], icons=[I('chum', 506, 790, 0.8)], cams=P2,
      say='Ở đây, nó thành thật, nhờ những việc nhỏ làm đều đặn mỗi ngày.'),
 dict(bg='giay', lines=[dict(t='Một chai rượu đổ đi', at=0, fs=54), dict(t='MỘT CUỐN SỔ', at=0, fs=70, mark='v', col='#2e7a3a'), dict(t='một bát chè xanh', at=0, fs=58)], icons=[I('so_mo', 506, 1110, 1.8)],
      say='Một chai rượu đổ đi, một cuốn sổ ghi công, một bát chè xanh đặt trên cột cổng.'),
 dict(bg='leu_dem', cast=[C('no', 480, s=1.1, expr='happy', do='bat')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Bữa tối đầu tiên, Thị Nở bưng ra nồi cháo hành, như cái đêm tôi ốm.'),
 dict(bg='leu_dem', cast=[C('toi', 300, expr='happy', do='bat'), C('no', 720, face=-1, expr='happy')], cams=P2,
      say='Tôi ăn hết bát cháo, nhìn khói bếp bay lên khỏi mái rạ.'),
 dict(bg='leu_dem', cast=[C('toi', 480, s=1.15, expr='happy')], cams=[[1.0, 506, 384], [2.2, 480, 330]],
      say='Chí Phèo của tôi, cuối cùng, đã có một mái nhà.'),
]
for s in S: s['type'] = 'vv'
NAMES = ['Chí Phèo', 'Thị Nở', 'Bá Kiến', 'Lý Cường', 'Vũ Đại', 'Nam Cao', 'Liên Thiên']
def tts(x):
    for n in sorted(NAMES, key=len, reverse=True):
        x = re.sub(r'(?<!\[\[)(?<![\wÀ-ỹ])' + re.escape(n) + r'(?![\wÀ-ỹ])(?!\]\])', '[[' + n + ']]', x)
    return x
for s in S: s['tts'] = tts(s['say'])
sp = dict(style='vv', full=True, dao_dien=False, grade='none', format='vertical', title='Chí Phèo', part='(Tập 10)', series='LIÊN THIÊN – XUYÊN KHÔNG', badge='TẬP 10/10',
          hook_text='Xuyên không thành Chí Phèo', end_text='HẾT', tts=True, speed=0.9, tag='lt-xkcp10', cast=CAST, shots=S,
          thumb=dict(text='Mâm trầu cau', hl='trầu cau', sub='Xuyên không – Chí Phèo', badge='TẬP 10/10'))
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w'), ensure_ascii=False)
t = json.loads(json.dumps(sp)); t['tts'] = False
for s in t['shots']:
    n = [x for x in re.split(r'(?<=[.?!…])\s+', s['say']) if x]; d = 0.0; se = []
    for x in n: se.append(round(d, 2)); d += .3 * len(x.split()) + .35
    s['dur'] = d + .5; s['_sent'] = se
t['durs'] = [s['dur'] for s in t['shots']]
json.dump(t, open(os.path.join(OUT, 'dry.json'), 'w'), ensure_ascii=False)
print(len(S), 'canh', sum(len(s['say'].split()) for s in S), 'tu', round(sum(t['durs'])), 's')
