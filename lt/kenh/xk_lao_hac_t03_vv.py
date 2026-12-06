"""LIÊN THIÊN – XUYÊN KHÔNG: Lão Hạc, Tập 3/10 «Bán rau, không bán vườn» (dàn ý: lứa rau đầu ra chợ; chia tiền: một phần để dành cho con như lão gốc,
một phần mua hạt giống gieo gối vụ; nhờ ông giáo viết thư cho con; Binh Tư vẫn rình). PHÓNG TÁC: việc "tôi" làm là sáng tác.
Chi tiết truyện gốc (Nam Cao, 1943), mỗi chi tiết ≥ 2 nguồn:
[H] hoatieu.vn/tai-lieu/phan-tich-nhan-vat-lao-hac-211043 (trích văn bản gốc); [Y] mytour.vn top-12-bai-viet-phan-tich-truyen-lao-hac;
[T] toplist.vn bai-tom-tat-van-ban-lao-hac (15 bài); [J] vietjack.com tac-gia-tac-pham-lao-hac; [C] loigiaihay cam-nhan-ve-nhan-vat-ong-giao.
- lão thà chết chứ không bán đi một sào vườn (H luận điểm 3, C, J "quyết không bán mảnh vườn");
- vườn do vợ lão mua về, lão giữ cho con trai (H mục 4 "của mẹ nó tậu", T bài 3 "vợ lão đã mất bao công sức để mua về", T bài 12);
- hoa lợi thu được lão bán, để dành riêng chờ con về cưới vợ (H mục 4, Y phần 11);
- việc nhẹ người ta tranh hết (H mục 4, T bài 3);
- con trai đi phu đồn điền cao su vì không đủ tiền cưới vợ, nhà gái thách cưới (T bài 4/12/14, H mẫu 1, tập 1 [L,G]);
- Binh Tư nghề ăn trộm (H, tập 2).
Kiến thức hiện đại: rau cắt sáng sớm lúc mát giữ tươi lâu hơn cắt giữa trưa; gieo gối vụ (gieo so le mỗi tuần một luống) để thu hoạch đều.
ĐÃ BỎ (1 nguồn / chưa thấy): giá rau, số tiền bán; "ông giáo đọc thư cho lão"; thời hạn hợp đồng phu.
python3 xk_lao_hac_t03_vv.py <thu_muc_ra> -> spec.json + dry.json
"""
import json, os, re, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
CAST = {
    'toi': dict(tag='LÃO HẠC (TÔI)', toc='bac', mat='rau', ao='#8a7a62', quan='#cfc4ac'),
    'giao': dict(tag='ÔNG GIÁO', toc='ngan', mat='kinh', ao='#e8e0d0', quan='#4a4a52'),
    'binh': dict(tag='BINH TƯ', toc='khan', mat='seo', ao='#3a3a42', quan='#2a2a30'),
    'con': dict(tag='CON TRAI LÃO', toc='ngan', ao='#6a5a42', quan='#4a3e30'),
    'ba': dict(tag='BÀ HÀNG XÓM', toc='non', mau_toc='#c8a060', ao='#7a5a4a', quan='#3e3a34'),
}
C = lambda c, x, **k: dict(c=c, x=x, **k)
V = lambda x, y=700, s=1.0, **k: dict(k='cho', x=x, y=y, s=s, **k)
I = lambda k, x, y=700, s=1.0, **kw: dict(k=k, x=x, y=y, s=s, **kw)
S = [
 dict(bg='lang', cast=[C('toi', 400, s=1.15, expr='smug', do='ro', act=[[0, 'gat']])], icons=[V(720, s=.8)], nen=5, cams=[[1.0, 506, 384], [1.6, 420, 330]],
      say='Tôi không bán vườn, tôi bán rau.'),
 dict(bg='dong', cast=[C('toi', 360, expr='normal', do='gay')], icons=[V(640, s=.8)], nen=2,
      say='Tập trước, tôi cắt chi tiêu để sống qua ba mươi ngày, còn Binh Tư bắt đầu rình vườn.'),
 dict(bg='dong_dem', icons=[V(420, s=1.0), I('thung', 560, 700, .8)], cast=[C('toi', 760, face=-1, expr='normal', do='den')], nen=0,
      say='Từ hôm ấy, đêm nào tôi cũng buộc cậu Vàng ngay đầu luống rau.'),
 dict(bg='ngo_dem', cast=[C('binh', 260, to=1000, mv=.95, expr='scared')], nen=0,
      say='Nghe tiếng chó sủa, Binh Tư chỉ lảng vảng ngoài ngõ rồi bỏ đi.'),
 dict(bg='giay', lines=[dict(t='NGÀY 28 / 30', at=0, fs=72, col='#b8442e'), dict(t='Lá cải to bằng bàn tay', at=0, mark='v', col='#2e7a3a')],
      say='Ngày thứ hai mươi tám, luống cải đã xanh mướt, lá to bằng bàn tay.'),
 dict(bg='lang', cast=[C('ba', -120, to=420, mv=.7, expr='surprised', do='ro'), C('toi', 800, face=-1, pose='cui', expr='happy')], nen=4,
      say='Người làng đi ngang bờ rào, ai cũng ngoái lại nhìn.'),
 dict(bg='giay', lines=[dict(t='Truyện gốc:', at=0), dict(t='Thà chết', at=0, col='#b8442e'), dict(t='không bán một sào', at=0)],
      say='Trong truyện, lão Hạc thà chết chứ không chịu bán đi một sào vườn.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='sad', tay='om')],
      say='Vì vườn ấy vợ lão mua về, lão giữ lại cho đứa con trai.'),
 dict(bg='giay', lines=[dict(t='Hoa lợi từ vườn', at=0), dict(t='→ để dành cho con', at=0, col='#b8442e'), dict(t='chờ con về cưới vợ', at=0)],
      say='Hoa lợi thu được, lão bán đi rồi để dành riêng, chờ con về cưới vợ.'),
 dict(bg='dong', cast=[C('toi', 506, s=1.1, expr='smug', tay='chi', act=[[0, 'gat']])], nen=2,
      say='Tôi giữ đúng ý lão: vườn không bán, nhưng rau thì phải bán.'),
 dict(bg='dong', cast=[C('toi', 380, pose='cui', expr='happy', do='ro', act=[[0, 'gat']])], icons=[V(720, s=.8)], nen=0, cams=[[1.0, 506, 384], [1.9, 400, 450]],
      say='Tờ mờ sáng, tôi cắt rau khi lá còn đẫm sương.'),
 dict(bg='giay', lines=[dict(t='Cắt sáng sớm: tươi lâu', at=0, mark='v', col='#2e7a3a'), dict(t='Cắt trưa: héo nhanh', at=0, mark='x')],
      say='Tranh thủ cắt sớm, rau mới tươi lâu.'),
 dict(bg='san', cast=[C('toi', 420, pose='quy', expr='normal', do='ro', act=[[0, 'gat']])], icons=[I('ro', 720, 700, .9)], nen=0,
      say='Tôi rửa sạch đất, bó đều tay, bó nào cũng to như bó nào.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='smug')],
      say='Hồi ở thành phố, tôi biết người mua chọn hàng bằng mắt trước.'),
 dict(bg='ngo', cast=[C('toi', -140, to=420, mv=.8, expr='happy', do='ro')], icons=[], nen=3,
      say='Cậu Vàng chạy lon ton theo tôi suốt đường ra chợ.'),
 dict(bg='lang', cast=[C('ba', 260, expr='normal', pose='ngoi', do='ro'), C('toi', 760, face=-1, expr='surprised', do='ro')], icons=[I('ro', 430, 700, .8), I('trung', 120, 700, .6)], nen=7,
      say='Chợ làng đông nghịt, hàng rau nào cũng đã có người ngồi sẵn.'),
 dict(bg='giay', lines=[dict(t='Việc nhẹ:', at=0), dict(t='người ta tranh hết', at=0, col='#b8442e')],
      say='Chỗ đẹp đã có người xí trước, y như việc nhẹ trong truyện, người ta tranh hết.'),
 dict(bg='lang', cast=[C('toi', 200, pose='ngoi', expr='smug', do='ro')], icons=[V(330, s=.7), I('ro', 420, 700, .8)], nen=6,
      say='Tôi không chen vào giữa, tôi ngồi ngay đầu lối vào chợ.'),
 dict(bg='lang', cast=[C('toi', 200, pose='ngoi', expr='happy', tay='chia')], icons=[I('ro', 420, 700, .8)], nen=8, cams=[[1.0, 506, 384]],
      say='Người đi chợ sớm, ai cũng phải đi ngang qua tôi trước.'),
 dict(bg='lang', cast=[C('ba', 560, expr='normal', tay='chia', act=[[0, 'lac']]), C('toi', 260, pose='ngoi', expr='normal')], icons=[I('ro', 420, 700, .8)], nen=3, cams=[[1.0, 506, 384], [1.7, 460, 380]],
      say='Một bà cụ cầm bó rau lên, lật đi lật lại xem từng lá.'),
 dict(bg='lang', cast=[C('ba', 560, expr='happy', do='ro', act=[[0, 'gat']]), C('toi', 260, pose='ngoi', expr='happy')], nen=3,
      say='Không lá úa, không dính đất, bà mua liền hai bó.'),
 dict(bg='lang', cast=[C('toi', 300, pose='ngoi', expr='happy', act=[[0, 'nhay']])], icons=[V(480, s=.8)], nen=5,
      say='Gần trưa, rổ rau của tôi đã hết sạch.'),
 dict(bg='nha', cast=[C('toi', 460, s=1.15, expr='happy', do='tien')], cams=[[1.0, 506, 384], [2.0, 500, 340]],
      say='Tôi đếm tiền trong lòng bàn tay, ít thôi, nhưng là đồng tiền đầu tiên sau trận ốm.'),
 dict(bg='ngo', cast=[C('toi', -140, to=460, mv=.7, expr='normal', do='quan_tien')], icons=[V(-60, s=.8)], nen=2,
      say='Trên đường về, tôi chia số tiền làm hai phần.'),
 dict(bg='nha', cast=[C('toi', 380, pose='ngoi', expr='sad', do='tien')], icons=[I('noi', 680, 700, .7)],
      say='Một phần bỏ ống tre, để dành cho con trai, đúng như lão Hạc thật vẫn làm.'),
 dict(bg='dong', cast=[C('toi', 400, expr='happy', do='ro', act=[[0, 'gat']])], nen=2,
      say='Phần kia mua hạt giống, để vườn không bao giờ bỏ trống.'),
 dict(bg='giay', lines=[dict(t='Mẹo 2: GIEO GỐI VỤ', at=0, fs=60, col='#2e7a3a')],
      say='Đây là mẹo thứ hai của tôi: gieo gối vụ.'),
 dict(bg='giay', lines=[dict(t='Tuần 1: luống A', at=0), dict(t='Tuần 2: luống B', at=0), dict(t='Tuần 3: luống C', at=0), dict(t='→ tuần nào cũng cắt', at=0, mark='v', col='#2e7a3a')],
      say='Mỗi tuần gieo thêm một luống, luống này cắt thì luống kia vừa lớn.'),
 dict(bg='dong', cast=[C('toi', 300, pose='cui', expr='happy', act=[[0, 'gat']])], icons=[V(700, s=.8)], nen=2,
      say='Như vậy tuần nào cũng có rau ra chợ, không phải chờ cả tháng nữa.'),
 dict(bg='lang', cast=[C('toi', -120, to=330, mv=.6, expr='happy', do='ro'), C('giao', 760, face=-1, expr='surprised')], nen=2,
      say='Nhớ lời hẹn, tôi cắt bó rau to nhất mang sang cho ông giáo.'),
 dict(bg='lang', cast=[C('giao', 420, expr='sad', do='ro', act=[[0, 'gat']]), C('toi', 720, face=-1, expr='happy')], nen=2, cams=[[1.0, 506, 384], [1.7, 440, 360]],
      say='Ông giáo cầm bó rau, im lặng một lúc rồi gật đầu.'),
 dict(bg='phu', cast=[C('con', 506, expr='sad', act=[[0, 'gat']])],
      say='Trong truyện, con trai lão đi phu đồn điền cao su vì không đủ tiền cưới vợ.'),
 dict(bg='giay', lines=[dict(t='Nhà gái thách cưới', at=0), dict(t='Nhà lão: không lo nổi', at=0, mark='x', col='#b8442e')],
      say='Nhà gái thách cưới, nhà lão không lo nổi.'),
 dict(bg='nha', cast=[C('toi', 420, pose='ngoi', expr='normal', tay='om')], icons=[V(720, s=.8)], cams=[[1.0, 506, 384], [2.0, 440, 430]],
      say='Nhìn ống tre, tôi nghĩ: vườn nuôi được người, thì cũng nuôi được một đám cưới.'),
 dict(bg='nha_dem', cast=[C('giao', 330, pose='ngoi', expr='surprised', do='giay'), C('toi', 720, face=-1, pose='ngoi', expr='normal', do='den')],
      say='Tối đó, tôi nhờ ông giáo một việc mà lão Hạc trong truyện chưa từng nhờ.'),
 dict(bg='nha_dem', cast=[C('giao', 420, pose='ngoi', expr='normal', do='giay', act=[[0, 'gat']])], cams=[[1.0, 506, 384], [2.0, 440, 420]],
      say='Viết một lá thư gửi vào Nam, cho thằng con trai.'),
 dict(bg='ngo_dem', cast=[C('binh', 506, s=1.1, expr='smug')], nen=0, cams=[[1.0, 506, 384], [2.0, 506, 330]],
      say='Còn ngoài ngõ, Binh Tư vẫn đứng nhìn sang luống rau mới.'),
]
for s in S: s['type'] = 'vv'
NAMES = ['Hạc', 'Vàng', 'Binh Tư', 'Nam Cao', 'Liên Thiên']
def tts(x):
    for n in sorted(NAMES, key=len, reverse=True):
        x = re.sub(r'(?<!\[\[)(?<![\wÀ-ỹ])' + re.escape(n) + r'(?![\wÀ-ỹ])(?!\]\])', '[[' + n + ']]', x)
    return x
for s in S: s['tts'] = tts(s['say'])
sp = dict(style='vv', full=True, dao_dien=False, grade='none', format='vertical', title='Lão Hạc', part='(Tập 3)', series='LIÊN THIÊN – XUYÊN KHÔNG', badge='TẬP 3/10',
          hook_text='Không bán vườn, bán rau', end_text='CÒN TIẾP', tts=True, speed=0.9, tag='lt-xklh3', cast=CAST, shots=S,
          thumb=dict(text='Bán rau, giữ vườn', hl='giữ vườn', sub='Xuyên không – Lão Hạc', badge='TẬP 3/10'))
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w'), ensure_ascii=False)
t = json.loads(json.dumps(sp)); t['tts'] = False
for s in t['shots']:
    n = [x for x in re.split(r'(?<=[.?!…])\s+', s['say']) if x]; d = 0.0; se = []
    for x in n: se.append(round(d, 2)); d += .3 * len(x.split()) + .35
    s['dur'] = d + .5; s['_sent'] = se
t['durs'] = [s['dur'] for s in t['shots']]
json.dump(t, open(os.path.join(OUT, 'dry.json'), 'w'), ensure_ascii=False)
print(len(S), 'canh', sum(len(s['say'].split()) for s in S), 'tu', round(sum(t['durs'])), 's')
