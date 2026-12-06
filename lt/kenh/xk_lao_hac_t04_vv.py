"""LIÊN THIÊN – XUYÊN KHÔNG: Lão Hạc, Tập 4/10 «Đêm Binh Tư vào vườn» (dàn ý: Vàng giữ vườn; tôi không đánh mà thuê Binh Tư gánh rau
đi chợ xa – biến kẻ trộm thành người làm công). PHÓNG TÁC: việc "tôi" làm là sáng tác.
Chi tiết truyện gốc (Nam Cao, 1943), mỗi chi tiết ≥ 2 nguồn (kiểm lại 04/12 10:30 theo chỉ đạo Tổng quản):
[Z] znews.vn cau-vang-bieu-tuong-ve-su-cung-kho-giua-nan-doi-tham-khoc-post982673; [H] hoatieu.vn phan-tich-nhan-vat-lao-hac-211043;
[T] toplist.vn bai-tom-tat-van-ban-lao-hac (15 bài); [C] loigiaihay cam-nhan-ve-nhan-vat-ong-giao.
- lão gọi con chó là "cậu Vàng" (Z "Lão gọi nó là cậu Vàng", H);
- lão gắp thức ăn cho nó "như người ta gắp thức ăn cho con trẻ" (Z, H);
- lúc rảnh lão bắt rận cho nó (Z "lão lại bắt rận cho nó", H);
- Binh Tư làm nghề ăn trộm (H "Hắn là nghề ăn trộm", tập 2–3 [T]);
- tài sản: ba sào vườn, túp lều, con chó (H, tập 1).
Kiến thức hiện đại: dây vấp buộc ống tre khô kêu khi có người chạm (chuông báo kiểu cổ, không cần điện); trả công theo phần trăm doanh thu
để người làm thuê có lợi khi làm thật; đếm hàng khi giao – đếm tiền khi nhận.
ĐÃ BỎ (1 nguồn / chưa kiểm được): cho chó ăn bát sứ như nhà giàu; tắm cho chó ở cầu ao; Binh Tư nói "lão cũng ra phết chứ chẳng vừa đâu"
(1 bản văn + 1 tiêu đề, để dành T9); lão rủ Binh Tư uống rượu; vợ ông giáo nói "Cho lão chết!".
python3 xk_lao_hac_t04_vv.py <thu_muc_ra> -> spec.json + dry.json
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
 dict(bg='nha', cast=[C('toi', 506, s=1.15, expr='surprised', act=[[0, 'run']])], cams=[[1.0, 506, 384], [2.2, 506, 330]],
      say='Tôi là người xuyên không vào thân lão Hạc.'),
 dict(bg='dong_dem', cast=[C('toi', 300, s=1.15, expr='angry', do='den', act=[[0, 'gat']]), C('binh', 720, face=-1, pose='cui', expr='scared', do='ro')], icons=[V(520, s=.8)], nen=0, cams=[[1.0, 506, 384], [1.6, 600, 360]],
      say='Nửa đêm, tôi bắt được kẻ trộm rau.'),
 dict(bg='lang', cast=[C('toi', 300, pose='ngoi', expr='happy', do='ro'), C('giao', 760, face=-1, expr='normal', do='giay')], icons=[I('ro', 470, 700, .8)], nen=6,
      say='Tập trước, tôi bán lứa rau đầu và nhờ ông giáo viết thư cho con trai.'),
 dict(bg='nha_dem', cast=[C('toi', 380, pose='ngoi', expr='surprised', act=[[0, 'nhay']])], icons=[V(760, s=.8)], cams=[[1.0, 506, 384], [1.8, 700, 420]],
      say='Đêm ấy trời không trăng, cậu Vàng bỗng sủa dồn ngoài luống cải.'),
 dict(bg='san_dem', cast=[C('toi', -80, to=460, mv=.85, expr='scared', do='den')], icons=[V(700, s=.8)], nen=0,
      say='Tôi cầm đèn dầu, rón rén ra vườn.'),
 dict(bg='dong_dem', cast=[C('binh', 600, pose='cui', expr='normal', do='ro', act=[[0, 'gat']])], icons=[I('ro', 760, 700, .8)], nen=0, cams=[[1.0, 506, 384], [1.9, 600, 440]],
      say='Một bóng đen đang ngồi xổm, nhổ từng cây cải bỏ vào rổ.'),
 dict(bg='dong_dem', cast=[C('binh', 506, s=1.1, expr='surprised', do='ro')], nen=0, cams=[[1.0, 506, 384], [2.0, 506, 330]],
      say='Là Binh Tư, kẻ cả làng đều biết làm nghề ăn trộm.'),
 dict(bg='dong_dem', cast=[C('binh', 640, face=-1, expr='scared', do='ro', act=[[0, 'nhay']]), C('toi', 300, expr='angry', do='den')], icons=[V(450, s=.8)], nen=0,
      say='Hắn đứng phắt dậy, tay vẫn ôm rổ rau.'),
 dict(bg='dong_dem', cast=[C('toi', 400, s=1.1, expr='angry', tay='chi', act=[[0, 'lac']])], nen=0,
      say='Theo bản năng, tôi định hô hoán cả xóm dậy.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='normal', tay='om')],
      say='Nhưng tôi nghĩ lại: đuổi hắn đêm nay, đêm mai hắn lại đến.'),
 dict(bg='giay', lines=[dict(t='Bài học công sở:', at=0), dict(t='biến đối thủ', at=0, col='#b8442e'), dict(t='thành người cùng phe', at=0, mark='v', col='#2e7a3a')],
      say='Hồi đi làm, tôi học được một điều: biến đối thủ thành người cùng phe.'),
 dict(bg='dong_dem', cast=[C('toi', 330, expr='smug', do='den', tay='chia'), C('binh', 700, face=-1, expr='surprised', do='ro')], nen=0, cams=[[1.0, 506, 384], [1.7, 420, 380]],
      say='Tôi hạ đèn xuống, hỏi hắn rổ rau này mang ra chợ huyện bán được bao nhiêu.'),
 dict(bg='dong_dem', cast=[C('binh', 506, s=1.1, expr='surprised', act=[[0, 'lac']])], nen=0, cams=[[1.0, 506, 384], [2.0, 506, 340]],
      say='Binh Tư ngớ người, tưởng lão già lẩm cẩm.'),
 dict(bg='dong_dem', cast=[C('toi', 360, expr='normal', tay='chi'), C('binh', 720, face=-1, expr='normal', do='ro')], nen=0,
      say='Tôi nói tiếp: chợ làng đã đủ người bán, còn chợ huyện thì xa, tôi đi không nổi.'),
 dict(bg='giay', lines=[dict(t='Gánh rau ra chợ huyện', at=0), dict(t='Bán được 10 phần', at=0), dict(t='→ anh giữ 3 phần', at=0, mark='v', col='#2e7a3a')],
      say='Anh gánh rau ra chợ huyện, bán được bao nhiêu, anh giữ ba phần mười.'),
 dict(bg='giay', lines=[dict(t='Trộm 1 rổ: bị đuổi', at=0, mark='x', col='#b8442e'), dict(t='Gánh thuê: tiền đều', at=0, mark='v', col='#2e7a3a')],
      say='Trộm một rổ là bị đuổi, gánh mỗi phiên là có tiền đều.'),
 dict(bg='dong_dem', cast=[C('binh', 560, expr='normal', do='ro', look=-1)], icons=[V(300, s=.9)], nen=0, cams=[[1.0, 506, 384], [1.8, 420, 420]],
      say='Binh Tư nhìn rổ rau trong tay, rồi nhìn cậu Vàng đang gầm gừ.'),
 dict(bg='ngo_dem', cast=[C('binh', 420, to=860, mv=.9, expr='smug')], nen=0,
      say='Hắn gãi đầu, bảo để nghĩ đã, rồi lủi ra ngõ.'),
 dict(bg='nha_dem', cast=[C('toi', 400, pose='ngoi', expr='happy', do='bat', act=[[0, 'gat']])], icons=[V(640, s=.9)], cams=[[1.0, 506, 384], [1.9, 520, 430]],
      say='Tôi ngồi xuống bậc cửa, gắp cho cậu Vàng miếng khoai cuối cùng trong bát.'),
 dict(bg='giay', lines=[dict(t='Truyện gốc:', at=0), dict(t='gọi nó là "cậu Vàng"', at=0, col='#b8442e'), dict(t='gắp ăn như con trẻ', at=0)],
      say='Trong truyện, lão Hạc gọi nó là cậu Vàng, gắp thức ăn cho nó như cho con trẻ.'),
 dict(bg='san', cast=[C('toi', 420, pose='ngoi', expr='happy', act=[[0, 'gat']])], icons=[V(620, s=.9)], nen=3,
      say='Lúc rảnh, lão còn ngồi bắt rận cho nó.'),
 dict(bg='dong_dem', icons=[V(506, s=1.2)], nen=0, cams=[[1.0, 506, 384], [2.0, 506, 470]],
      say='Đêm nay, chính cậu Vàng đã giữ được vườn.'),
 dict(bg='dong_dem', cast=[C('toi', 300, expr='sad', do='den')], icons=[V(700, s=.7)], nen=0,
      say='Nhưng một con chó không thể thức canh suốt ba sào vườn mỗi đêm.'),
 dict(bg='dong', cast=[C('toi', 400, pose='cui', expr='smug', do='thung', act=[[0, 'gat']])], icons=[I('thung', 700, 700, .8)], nen=2, cams=[[1.0, 506, 384], [1.7, 460, 430]],
      say='Sáng hôm sau, tôi làm thêm một cái chuông báo trộm.'),
 dict(bg='dong', cast=[C('toi', -60, to=700, mv=.9, pose='cui', expr='normal', do='thung')], icons=[I('thung', 300, 700, .7)], nen=1,
      say='Tôi căng sợi dây thừng thấp quanh luống, đầu dây buộc vào chùm ống tre khô.'),
 dict(bg='giay', lines=[dict(t='Vấp dây', at=0), dict(t='→ ống tre va nhau', at=0), dict(t='LỐC CỐC!', at=0, fs=72, col='#b8442e')],
      say='Ai vấp phải dây, ống tre va vào nhau kêu lốc cốc.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='smug', tay='chi')],
      say='Đây là kiểu báo trộm thô sơ, chẳng cần điện đóm gì.'),
 dict(bg='dong', cast=[C('giao', -100, to=380, mv=.7, expr='happy'), C('toi', 760, face=-1, expr='happy')], icons=[I('thung', 560, 700, .7)], nen=2,
      say='Ông giáo sang chơi, nhìn sợi dây quanh luống rau và bật cười.'),
 dict(bg='san', cast=[C('giao', 360, pose='ngoi', expr='sad'), C('toi', 700, face=-1, pose='ngoi', expr='normal', tay='chia')], nen=2, cams=[[1.0, 506, 384], [1.7, 420, 400]],
      say='Tôi kể chuyện đêm qua, ông giáo nhíu mày lo cho tôi.'),
 dict(bg='san', cast=[C('giao', 506, s=1.1, expr='angry', tay='chi', act=[[0, 'lac']])], nen=1,
      say='Ông bảo Binh Tư là hạng người không ai dám tin.'),
 dict(bg='san', cast=[C('toi', 506, s=1.1, expr='smug', tay='chi')], nen=1, cams=[[1.0, 506, 384], [2.0, 506, 340]],
      say='Tôi đáp: tôi không cần tin hắn, tôi chỉ cần hắn có lợi khi làm thật.'),
 dict(bg='giay', lines=[dict(t='Giao: đếm số bó', at=0, mark='v', col='#2e7a3a'), dict(t='Nhận: đếm lại tiền', at=0, mark='v', col='#2e7a3a')],
      say='Mỗi phiên, tôi đếm số bó trước khi giao, hắn mang tiền về thì đếm lại.'),
 dict(bg='san', cast=[C('toi', 400, pose='ngoi', expr='happy', do='giay')], nen=2,
      say='Mọi thứ ghi ra giấy rõ ràng, không ai phải nghi ai.'),
 dict(bg='ngo', cast=[C('binh', 520, expr='normal', do='gay')], nen=0, cams=[[1.0, 506, 384], [1.8, 520, 380]],
      say='Hai hôm sau, Binh Tư đứng ở cổng từ lúc trời chưa sáng.'),
 dict(bg='san', cast=[C('binh', 620, face=-1, expr='normal', tay='chia'), C('toi', 300, expr='surprised')], nen=0,
      say='Hắn không nói gì, chỉ chìa đôi quang gánh ra.'),
 dict(bg='san', cast=[C('toi', 380, pose='cui', expr='happy', do='ro', act=[[0, 'gat']]), C('binh', 720, face=-1, expr='normal')], icons=[I('ro', 560, 700, .8), I('ro', 620, 700, .8)], nen=1,
      say='Tôi xếp lên gánh hai mươi bó cải, đếm to từng bó cho hắn nghe.'),
 dict(bg='lang', cast=[C('binh', 300, to=880, mv=.95, expr='normal', do='ro')], nen=4,
      say='Binh Tư gánh rau đi, bóng hắn khuất dần ở đầu đường làng.'),
 dict(bg='ngo', cast=[C('toi', 460, expr='sad', look=1, act=[[0, 'lac']])], icons=[V(700, s=.8)], nen=3, cams=[[1.0, 506, 384], [1.6, 506, 360]],
      say='Cả ngày hôm ấy, tôi ra ngõ ngóng không biết bao nhiêu lần.'),
 dict(bg='ngo', cast=[C('binh', -120, to=520, mv=.8, expr='happy', do='quan_tien'), C('toi', 820, face=-1, expr='surprised')], nen=2,
      say='Xế chiều, Binh Tư về, đặt vào tay tôi một nắm tiền xu.'),
 dict(bg='nha', cast=[C('toi', 460, s=1.15, expr='happy', do='tien')], cams=[[1.0, 506, 384], [2.0, 500, 340]],
      say='Tôi đếm đi đếm lại, đúng bảy phần, không thiếu một xu.'),
 dict(bg='ngo', cast=[C('binh', 506, s=1.1, expr='smug', do='tien')], nen=2,
      say='Hắn cầm ba phần của mình, lần đầu tiên là tiền không phải đi trộm.'),
 dict(bg='ngo', cast=[C('binh', 600, to=900, mv=.6, face=-1, expr='normal'), C('toi', 300, expr='surprised')], nen=1,
      say='Lúc quay đi, hắn nói nhỏ: mưa dầm sắp đến, rau ngoài chợ sẽ thối hết.'),
 dict(bg='dong', cast=[C('toi', 506, s=1.1, expr='scared', look=-1)], icons=[V(760, s=.8)], nen=0, mua=.35, cams=[[1.0, 506, 384], [2.0, 506, 300]],
      say='Tôi ngẩng lên, mây đen đã kéo kín chân trời.'),
]
for s in S: s['type'] = 'vv'
NAMES = ['Hạc', 'Vàng', 'Binh Tư', 'Nam Cao', 'Liên Thiên']
def tts(x):
    for n in sorted(NAMES, key=len, reverse=True):
        x = re.sub(r'(?<!\[\[)(?<![\wÀ-ỹ])' + re.escape(n) + r'(?![\wÀ-ỹ])(?!\]\])', '[[' + n + ']]', x)
    return x
for s in S: s['tts'] = tts(s['say'])
sp = dict(style='vv', full=True, dao_dien=False, grade='none', format='vertical', title='Lão Hạc', part='(Tập 4)', series='LIÊN THIÊN – XUYÊN KHÔNG', badge='TẬP 4/10',
          hook_text='Xuyên không thành lão Hạc', end_text='CÒN TIẾP', tts=True, speed=0.9, tag='lt-xklh4', cast=CAST, shots=S,
          thumb=dict(text='Thuê kẻ trộm', hl='kẻ trộm', sub='Xuyên không – Lão Hạc', badge='TẬP 4/10'))
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w'), ensure_ascii=False)
t = json.loads(json.dumps(sp)); t['tts'] = False
for s in t['shots']:
    n = [x for x in re.split(r'(?<=[.?!…])\s+', s['say']) if x]; d = 0.0; se = []
    for x in n: se.append(round(d, 2)); d += .3 * len(x.split()) + .35
    s['dur'] = d + .5; s['_sent'] = se
t['durs'] = [s['dur'] for s in t['shots']]
json.dump(t, open(os.path.join(OUT, 'dry.json'), 'w'), ensure_ascii=False)
print(len(S), 'canh', sum(len(s['say'].split()) for s in S), 'tu', round(sum(t['durs'])), 's')
