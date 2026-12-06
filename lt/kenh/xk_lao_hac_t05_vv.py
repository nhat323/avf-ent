"""LIÊN THIÊN – XUYÊN KHÔNG: Lão Hạc, Tập 5/10 «Sổ thu chi của ông giáo» (dàn ý: mùa mưa; ghi chép, tính giá; nhờ ông giáo giữ sổ).
PHÓNG TÁC: việc "tôi" làm là sáng tác. Chi tiết truyện gốc (Nam Cao, 1943), mỗi chi tiết ≥ 2 nguồn (kiểm 04/12 10:30):
[H] hoatieu.vn phan-tich-nhan-vat-lao-hac-211043 (trích văn bản); [T] toplist.vn bai-tom-tat-van-ban-lao-hac (15 bài);
[C] loigiaihay văn bản / cảm nhận ông giáo; [J] vietjack tom-tat-lao-hac.
- một trận bão to, hoa màu trong vườn bị phá sạch (H "Tiếp theo một trận bão to, cây trái hoa màu trong vườn bị phá sạch sành sanh", T);
- lão ốm một trận hai tháng mười tám ngày (H, J "Sau một trận ốm dai dẳng", tập 1);
- lão tin cậy ông giáo, gửi ông giáo ba sào vườn và ba mươi đồng bạc (H "Gửi lại ông giáo 30 đồng bạc", C, T);
- Binh Tư nghề ăn trộm (H, tập 2–4).
Kiến thức hiện đại: phủ rơm (che phủ đất) giảm hạt mưa đập bắn đất lên lá và giảm đất bị nước cuốn trôi; ghi sổ thu chi theo từng phiên
để thấy chợ nào/ngày nào/loại rau nào bán được; rau muống ưa nóng ẩm, lớn nhanh mùa mưa. Không nêu con số tiền cụ thể (không có nguồn).
ĐÃ BỎ (1 nguồn / chưa kiểm được): vợ ông giáo nói "Cho lão chết!"; ông giáo bán sách; con ông giáo ốm; "Chao ôi! Đối với những người ở quanh ta…".
python3 xk_lao_hac_t05_vv.py <thu_muc_ra> -> spec.json + dry.json
"""
import json, os, re, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
CAST = {
    'toi': dict(tag='LÃO HẠC (TÔI)', toc='bac', mat='rau', ao='#8a7a62', quan='#cfc4ac'),
    'giao': dict(tag='ÔNG GIÁO', toc='ngan', mat='kinh', ao='#e8e0d0', quan='#4a4a52'),
    'binh': dict(tag='BINH TƯ', toc='khan', mat='seo', ao='#3a3a42', quan='#2a2a30'),
    'nguoi': dict(tag='NGƯỜI ĐI PHU VỀ', toc='ngan', ao='#6a5a42', quan='#4a3e30'),
    'ba': dict(tag='BÀ HÀNG XÓM', toc='non', mau_toc='#c8a060', ao='#7a5a4a', quan='#3e3a34'),
}
C = lambda c, x, **k: dict(c=c, x=x, **k)
V = lambda x, y=700, s=1.0, **k: dict(k='cho', x=x, y=y, s=s, **k)
I = lambda k, x, y=700, s=1.0, **kw: dict(k=k, x=x, y=y, s=s, **kw)
S = [
 dict(bg='nha', cast=[C('toi', 506, s=1.15, expr='surprised', act=[[0, 'run']])], cams=[[1.0, 506, 384], [2.2, 506, 330]],
      say='Tôi là người xuyên không vào thân lão Hạc.'),
 dict(bg='dong', cast=[C('toi', 380, s=1.15, expr='scared', act=[[0, 'lac']])], icons=[V(720, s=.8)], nen=0, mua=1.2, cams=[[1.0, 506, 384], [1.6, 420, 360]],
      say='Mưa dầm mười ngày, rau của tôi sắp thối.'),
 dict(bg='ngo_dem', cast=[C('binh', 600, to=900, mv=.6, face=-1, expr='normal'), C('toi', 300, expr='surprised')], nen=0,
      say='Tập trước, tôi biến Binh Tư từ kẻ trộm rau thành người gánh rau thuê.'),
 dict(bg='dong', cast=[C('toi', 506, s=1.1, expr='sad', look=-1)], nen=0, mua=.5, cams=[[1.0, 506, 384], [2.0, 506, 300]],
      say='Lúc về, hắn báo tin mưa dầm sắp tới.'),
 dict(bg='lang', cast=[C('ba', -120, to=900, mv=.9, run=True, expr='scared', do='ro')], nen=2, mua=1.3,
      say='Quả nhiên, sáng hôm sau trời đổ mưa, liền mấy ngày không ngớt.'),
 dict(bg='dong', icons=[I('ro', 300, 700, .7)], nen=0, mua=1.5, cams=[[1.0, 506, 384], [2.1, 506, 520]],
      say='Hạt mưa quất xuống luống, đất bắn lên bết đầy lá cải non.'),
 dict(bg='mua', cast=[C('toi', 506, expr='cry')],
      say='Trong truyện, một trận bão to đã phá sạch hoa màu trong vườn lão Hạc.'),
 dict(bg='nha', cast=[C('toi', 420, pose='ngoi', expr='sad', tay='om')], icons=[I('noi', 700, 700, .7)], cams=[[1.0, 506, 384], [1.8, 440, 420]],
      say='Sau đó lão ốm hai tháng mười tám ngày, rồi đói dần.'),
 dict(bg='san', cast=[C('toi', 506, s=1.1, expr='angry', tay='chi', act=[[0, 'gat']])], nen=0, mua=.8,
      say='Lần này, tôi không để chuyện ấy lặp lại.'),
 dict(bg='nha', cast=[C('toi', 100, to=460, mv=.8, pose='cui', expr='normal', do='ro')], cams=[[1.0, 506, 384]],
      say='Tôi gom hết rơm khô dưới gầm chõng, ôm ra vườn.'),
 dict(bg='dong', cast=[C('toi', 200, to=760, mv=.95, pose='cui', expr='normal', do='ro')], nen=0, mua=1.0,
      say='Tôi rải một lớp rơm mỏng phủ kín mặt từng luống.'),
 dict(bg='giay', lines=[dict(t='Không phủ: đất trôi', at=0, mark='x', col='#b8442e'), dict(t='Phủ rơm: đỡ hạt mưa', at=0, mark='v', col='#2e7a3a'), dict(t='đất nằm yên', at=0)],
      say='Lớp rơm đỡ hạt mưa, đất không bắn lên lá, cũng ít bị nước cuốn trôi.'),
 dict(bg='dong', cast=[C('toi', 420, pose='cui', expr='normal', do='gay', act=[[0, 'gat']])], icons=[I('thung', 700, 700, .7)], nen=0, mua=1.0, cams=[[1.0, 506, 384], [1.7, 460, 430]],
      say='Với chỗ cải non, tôi cắm cọc, che tạm mấy tấm phên nứa.'),
 dict(bg='nha', cast=[C('toi', 60, to=360, mv=.8, expr='sad')], icons=[V(700, s=.9)],
      say='Cậu Vàng nằm dưới hiên, nhìn tôi lội bùn mà rên ư ử.'),
 dict(bg='lang', cast=[C('binh', -100, to=460, mv=.85, expr='angry', do='ro')], icons=[I('ro', 620, 700, .8)], nen=1, mua=1.0,
      say='Mưa thì chợ vắng, hai phiên liền Binh Tư mang rau về gần nguyên gánh.'),
 dict(bg='san', cast=[C('binh', 620, face=-1, expr='angry', tay='chi', act=[[0, 'lac']]), C('toi', 300, expr='scared')], nen=0, mua=.6,
      say='Hắn cáu, bảo lão bắt hắn gánh không công.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='normal', tay='om')],
      say='Tôi biết, không có con số rõ ràng, hai bên sẽ sớm nghi nhau.'),
 dict(bg='ngo_dem', cast=[C('toi', -80, to=520, mv=.85, expr='normal', do='den')], nen=0, mua=.7,
      say='Tối ấy, tôi xách đèn đội mưa sang nhà ông giáo.'),
 dict(bg='nha_dem', cast=[C('giao', 330, pose='ngoi', expr='surprised', do='giay'), C('toi', 720, face=-1, pose='ngoi', expr='normal', tay='chia')], cams=[[1.0, 506, 384], [1.7, 400, 420]],
      say='Ông giáo có giấy bút, tôi nhờ ông kẻ giúp một cuốn sổ thu chi.'),
 dict(bg='giay', lines=[dict(t='SỔ THU CHI', at=0, fs=64, col='#b8442e'), dict(t='Ngày · Chợ · Mang · Bán', at=0, fs=44), dict(t='· Tiền', at=0, fs=44)],
      say='Mỗi dòng một phiên chợ: ngày nào, chợ nào, mang mấy bó, bán mấy bó, được bao nhiêu.'),
 dict(bg='nha_dem', cast=[C('giao', 506, s=1.1, pose='ngoi', expr='surprised', do='giay', act=[[0, 'lac']])],
      say='Ông giáo ngạc nhiên, chưa thấy người làm vườn nào ghi chép kỹ đến thế.'),
 dict(bg='giay', lines=[dict(t='Truyện gốc: lão gửi', at=0), dict(t='ông giáo ba sào vườn', at=0, col='#b8442e'), dict(t='và ba mươi đồng bạc', at=0, col='#b8442e')],
      say='Trong truyện, lão Hạc tin ông giáo đến mức gửi ông cả ba sào vườn và ba mươi đồng bạc.'),
 dict(bg='nha_dem', cast=[C('toi', 360, pose='ngoi', expr='happy', tay='chia'), C('giao', 700, face=-1, pose='ngoi', expr='happy', do='giay', act=[[0, 'gat']])], cams=[[1.0, 506, 384], [1.7, 600, 420]],
      say='Tôi cũng tin ông, nên nhờ ông giữ sổ, tối tối cùng tôi cộng lại.'),
 dict(bg='giay', lines=[dict(t='10 ngày sau', at=0, fs=72, col='#b8442e'), dict(t='sổ kín 2 trang', at=0)],
      say='Mười ngày sau, cuốn sổ đã kín hai trang.'),
 dict(bg='nha_dem', cast=[C('giao', 420, pose='ngoi', expr='smug', do='giay', tay='chi'), C('toi', 760, face=-1, pose='ngoi', expr='surprised')], cams=[[1.0, 506, 384], [2.0, 440, 420]],
      say='Ông giáo dò từng dòng, rồi gõ ngón tay lên một con số.'),
 dict(bg='giay', lines=[dict(t='Ngày mưa – chợ làng:', at=0, fs=56), dict(t='gần như không bán', at=0, mark='x', col='#b8442e')],
      say='Ngày mưa, chợ làng gần như không bán được bó nào.'),
 dict(bg='giay', lines=[dict(t='Ngày mưa – chợ huyện:', at=0, fs=56), dict(t='có mái che', at=0), dict(t='vẫn bán hết', at=0, mark='v', col='#2e7a3a')],
      say='Nhưng chợ huyện có mái che, ngày mưa vẫn bán hết.'),
 dict(bg='dong', cast=[C('toi', 380, pose='cui', expr='happy', do='ro', act=[[0, 'gat']])], icons=[V(720, s=.8)], nen=0, mua=.5,
      say='Còn rau muống bán chạy hơn cải, vì mùa mưa rau muống lên rất nhanh.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='smug', tay='chi')],
      say='Không có sổ, tôi chỉ đoán mò như mọi người.'),
 dict(bg='san', cast=[C('toi', 400, expr='happy', tay='chi'), C('binh', 720, face=-1, expr='normal', do='ro')], nen=0, mua=.5,
      say='Có sổ, tôi biết ngày mưa phải gửi hết rau cho Binh Tư đi chợ huyện.'),
 dict(bg='dong', cast=[C('toi', 300, to=640, mv=.9, pose='cui', expr='happy', do='ro')], nen=0, mua=.4,
      say='Còn luống trống tiếp theo, tôi gieo rau muống.'),
 dict(bg='san', cast=[C('giao', 330, expr='normal', do='giay', act=[[0, 'gat']]), C('binh', 720, face=-1, expr='surprised')], nen=0, cams=[[1.0, 506, 384], [1.7, 420, 400]],
      say='Sáng hôm sau, ông giáo đọc to từng dòng trong sổ cho Binh Tư nghe.'),
 dict(bg='lang', cast=[C('binh', 380, to=860, mv=.95, expr='normal', do='ro')], nen=3, mua=.8,
      say='Binh Tư im lặng, rồi gánh rau đi chợ huyện, không cằn nhằn câu nào.'),
 dict(bg='nha', cast=[C('binh', 620, face=-1, expr='happy', do='tien', act=[[0, 'gat']]), C('toi', 300, pose='ngoi', expr='happy')],
      say='Chiều về, gánh rỗng không, hắn đặt tiền lên chõng.'),
 dict(bg='nha_dem', cast=[C('giao', 506, s=1.1, pose='ngoi', expr='happy', do='giay', act=[[0, 'gat']])], cams=[[1.0, 506, 384], [2.0, 506, 380]],
      say='Ông giáo ghi thêm một dòng, phiên bán được nhiều nhất từ trước tới giờ.'),
 dict(bg='nha_dem', cast=[C('toi', 460, s=1.1, pose='ngoi', expr='sad', do='tien')], icons=[I('noi', 720, 700, .6)], cams=[[1.0, 506, 384], [2.0, 470, 420]],
      say='Tôi bỏ phần của con trai vào ống tre, ống đã nặng tay hơn.'),
 dict(bg='dong', icons=[V(560, s=.9)], nen=0, mua=1.0, cams=[[1.0, 506, 384], [1.9, 506, 520]],
      say='Ngoài trời mưa vẫn rơi, nhưng luống rau dưới lớp rơm vẫn xanh.'),
 dict(bg='nha_dem', cast=[C('giao', 360, pose='ngoi', expr='sad', tay='chia'), C('toi', 720, face=-1, pose='ngoi', expr='surprised')],
      say='Tối đó, ông giáo dừng bút, bảo có chuyện muốn nói.'),
 dict(bg='lang', cast=[C('nguoi', -120, to=420, mv=.9, expr='normal', do='ro')], nen=2, mua=.6,
      say='Làng vừa có một người đi phu cao su trở về.'),
 dict(bg='nha_dem', cast=[C('giao', 506, s=1.15, pose='ngoi', expr='surprised', do='giay')], cams=[[1.0, 506, 384], [2.1, 506, 360]],
      say='Người ấy mang theo một lá thư, ngoài bì đề tên lão Hạc.'),
]
for s in S: s['type'] = 'vv'
NAMES = ['Hạc', 'Vàng', 'Binh Tư', 'Nam Cao', 'Liên Thiên']
def tts(x):
    for n in sorted(NAMES, key=len, reverse=True):
        x = re.sub(r'(?<!\[\[)(?<![\wÀ-ỹ])' + re.escape(n) + r'(?![\wÀ-ỹ])(?!\]\])', '[[' + n + ']]', x)
    return x
for s in S: s['tts'] = tts(s['say'])
sp = dict(style='vv', full=True, dao_dien=False, grade='none', format='vertical', title='Lão Hạc', part='(Tập 5)', series='LIÊN THIÊN – XUYÊN KHÔNG', badge='TẬP 5/10',
          hook_text='Xuyên không thành lão Hạc', end_text='CÒN TIẾP', tts=True, speed=0.9, tag='lt-xklh5', cast=CAST, shots=S,
          thumb=dict(text='Sổ thu chi', hl='thu chi', sub='Xuyên không – Lão Hạc', badge='TẬP 5/10'))
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w'), ensure_ascii=False)
t = json.loads(json.dumps(sp)); t['tts'] = False
for s in t['shots']:
    n = [x for x in re.split(r'(?<=[.?!…])\s+', s['say']) if x]; d = 0.0; se = []
    for x in n: se.append(round(d, 2)); d += .3 * len(x.split()) + .35
    s['dur'] = d + .5; s['_sent'] = se
t['durs'] = [s['dur'] for s in t['shots']]
json.dump(t, open(os.path.join(OUT, 'dry.json'), 'w'), ensure_ascii=False)
print(len(S), 'canh', sum(len(s['say'].split()) for s in S), 'tu', round(sum(t['durs'])), 's')
