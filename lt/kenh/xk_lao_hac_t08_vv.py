"""LIÊN THIÊN – XUYÊN KHÔNG: Lão Hạc, Tập 8/10 «Trận ốm» (nối tập 7: dầm mưa cứu vườn, tối ấy run lên từng cơn).
PHÓNG TÁC: mọi việc "tôi" làm khi ốm là sáng tác. Chi tiết truyện gốc (Nam Cao, 1943), mỗi chi tiết ≥ 2 nguồn (kiểm 07/12 12:30):
- lão Hạc ốm một trận rất dài, phải tiêu vào số tiền dành dụm (loigiaihay văn-bản-lão-hạc: lời lão "tôi chỉ ốm có một trận… hết nhẵn";
  loigiaihay phân-tích-tác-phẩm: "một cơn ốm khiến lão buộc phải tiêu tới số tiền để dành"; vietjack tóm-tắt: "sau trận ốm lão trở nên kiệt quệ");
- lão để dành tiền cho con (loigiaihay phân tích; T toplist – đã dùng tập 6).
ĐÃ BỎ: con số "hai tháng mười tám ngày" (mới thấy 1 nguồn).
Kiến thức hiện đại (làm được thời đó, không hứa chữa bệnh): nghỉ ngay; thay đồ ướt, giữ ấm vừa phải; uống đủ nước đun sôi để nguội;
ăn cháo nấu chín, chia nhiều bữa; lau người bằng khăn nước ấm; nằm màn tránh muỗi; dấu hiệu nặng (sốt cao li bì, khó thở) thì gọi thầy thuốc ngay;
quỹ dự phòng riêng để không đụng tiền của con; nhờ người tưới vườn, trả công bằng rau.
python3 xk_lao_hac_t08_vv.py <thu_muc_ra> -> spec.json + dry.json
"""
import json, os, re, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
CAST = {
    'toi': dict(tag='LÃO HẠC (TÔI)', toc='bac', mat='rau', ao='#8a7a62', quan='#cfc4ac'),
    'giao': dict(tag='ÔNG GIÁO', toc='ngan', mat='kinh', ao='#e8e0d0', quan='#4a4a52'),
    'binh': dict(tag='BINH TƯ', toc='khan', mat='seo', ao='#3a3a42', quan='#2a2a30'),
    'nguoi': dict(tag='NGƯỜI ĐI PHU VỀ', toc='ngan', ao='#6a5a42', quan='#4a3e30'),
    'con': dict(tag='CON TRAI LÃO', toc='ngan', ao='#5a4a3a', quan='#3a3028'),
    'ba': dict(tag='BÀ HÀNG XÓM', toc='non', mau_toc='#c8a060', ao='#7a5a4a', quan='#3e3a34'),
    'cai': dict(tag='CAI ĐỒN ĐIỀN', toc='non', mau_toc='#e8e0c8', ao='#d8d0b8', quan='#c8c0a8'),
}
C = lambda c, x, **k: dict(c=c, x=x, **k)
V = lambda x, y=700, s=1.0, **k: dict(k='cho', x=x, y=y, s=s, **k)
I = lambda k, x, y=700, s=1.0, **kw: dict(k=k, x=x, y=y, s=s, **kw)
S = [
 dict(bg='nha', cast=[C('toi', 506, s=1.15, expr='surprised', act=[[0, 'run']])], cams=[[1.0, 506, 384], [2.2, 506, 330]],
      say='Tôi là người xuyên không vào thân lão Hạc.'),
 dict(bg='nha_dem', cast=[C('toi', 506, s=1.1, pose='ngoi', expr='sad', tay='om', act=[[0, 'run']])], cams=[[1.0, 506, 384], [1.8, 506, 340]],
      say='Một trận ốm từng làm lão Hạc mất sạch tiền dành dụm.'),
 dict(bg='dong_dem', cast=[C('toi', 400, pose='cui', expr='normal', do='gay', act=[[0, 'gat']])], nen=0, mua=1.0,
      say='Tập trước, tôi dầm mưa cả đêm cứu vườn, giữ lại được một nửa.'),
 dict(bg='nha_dem', cast=[C('toi', 506, s=1.15, pose='ngoi', expr='scared', tay='om', act=[[0, 'run']])], icons=[I('den', 760, 640, .7)], cams=[[1.0, 506, 384], [1.6, 506, 420]],
      say='Tối ấy, người tôi nóng ran, răng va vào nhau lập cập.'),
 dict(bg='mua', cast=[C('toi', 506, expr='cry')],
      say='Tôi nhớ, trong truyện, lão Hạc ốm một trận rất dài.'),
 dict(bg='giay', lines=[dict(t='Ốm một trận dài', at=0, fs=60), dict(t='tiền dành dụm', at=0, fs=60, col='#b8442e'), dict(t='tiêu hết', at=0, fs=64, mark='x', col='#b8442e')], icons=[I('ong_tre', 400, 1060, 2.2), I('tien', 640, 1040, 2.2)],
      say='Không làm được gì, lão phải tiêu dần vào số tiền để dành cho con.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='smug', tay='chi')],
      say='Ở thời tôi, ai cũng biết, ốm mà cố gượng thì ốm lâu hơn.'),
 dict(bg='giay', lines=[dict(t='1. Nghỉ ngay', at=0, fs=60, mark='v', col='#2e7a3a'), dict(t='thay đồ ướt, giữ ấm', at=0, fs=54)], icons=[I('quan_ao', 506, 1060, 1.6)],
      say='Việc thứ nhất, nghỉ ngay, thay bộ áo ướt, đắp chăn vừa đủ ấm.'),
 dict(bg='nha_dem', cast=[C('toi', 460, pose='ngoi', expr='sad', tay='om')], icons=[V(700, s=.8)], cams=[[1.0, 506, 384], [1.8, 600, 420]],
      say='Cậu Vàng nằm sát chõng, chốc chốc lại liếm tay tôi.'),
 dict(bg='giay', lines=[dict(t='2. Uống đủ nước', at=0, fs=60, mark='v', col='#2e7a3a'), dict(t='đun sôi, để nguội', at=0, fs=56)], icons=[I('noi', 506, 1060, 2.2)],
      say='Việc thứ hai, uống đủ nước, nước phải đun sôi rồi để nguội.'),
 dict(bg='nha_dem', cast=[C('toi', 380, pose='ngoi', expr='normal', do='noi', act=[[0, 'lac']])], icons=[I('noi', 680, 700, .7), I('den', 800, 680, .6)],
      say='Sốt thì người mất nước, cứ nhấp từng ngụm nhỏ, không đợi khát.'),
 dict(bg='giay', lines=[dict(t='3. Ăn cháo nấu chín', at=0, fs=56, mark='v', col='#2e7a3a'), dict(t='ít một, nhiều bữa', at=0, fs=56)], icons=[I('noi', 506, 1060, 2.2)],
      say='Việc thứ ba, ăn cháo loãng nấu chín, ít một nhưng nhiều bữa.'),
 dict(bg='nha_dem', cast=[C('toi', 460, pose='ngoi', expr='normal', do='bat')], icons=[I('noi', 720, 700, .7)], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Tôi nhóm bếp, nấu một nồi cháo trắng, chia làm năm bữa.'),
 dict(bg='giay', lines=[dict(t='4. Lau khăn nước ấm', at=0, fs=56, mark='v', col='#2e7a3a'), dict(t='nằm màn tránh muỗi', at=0, fs=56)], icons=[I('thung', 506, 1060, 2.0)],
      say='Việc thứ tư, lau người bằng khăn nước ấm, đêm nằm trong màn tránh muỗi.'),
 dict(bg='giay', lines=[dict(t='Sốt cao li bì', at=0, fs=60, mark='x', col='#b8442e'), dict(t='khó thở', at=0, fs=60, mark='x', col='#b8442e'), dict(t='Gọi thầy thuốc ngay', at=0, fs=56)], icons=[I('thu', 506, 1060, 2.2)],
      say='Còn nếu sốt cao li bì hay khó thở, phải nhờ người đi gọi thầy thuốc ngay.'),
 dict(bg='nha', cast=[C('giao', -80, to=360, mv=.9, expr='surprised'), C('toi', 700, face=-1, pose='ngoi', expr='sad', tay='om')], nen=0,
      say='Sáng hôm sau, ông giáo sang, thấy tôi nằm co ro thì giật mình.'),
 dict(bg='nha', cast=[C('toi', 380, pose='ngoi', expr='normal', tay='chia'), C('giao', 700, face=-1, expr='normal')], cams=[[1.0, 506, 384], [1.6, 420, 420]],
      say='Tôi nhờ ông hai việc, không phải vay tiền.'),
 dict(bg='dong', cast=[C('ba', 400, pose='cui', expr='normal', do='thung', act=[[0, 'gat']])], icons=[V(720, s=.7)], nen=1,
      say='Một là nhờ bà hàng xóm sáng chiều tưới vườn, trả công bằng rau.'),
 dict(bg='lang', cast=[C('giao', -120, to=480, mv=.9, expr='normal', do='ro')], icons=[I('quang_ganh', 760, 700, .55)], nen=3,
      say='Hai là nhờ ông giáo mang mấy bó rau còn lại ra chợ bán hộ.'),
 dict(bg='nha', cast=[C('toi', 460, pose='ngoi', expr='normal', do='ong_tre', act=[[0, 'lac']])], icons=[I('ong_tre', 680, 700, .6), I('ong_tre', 760, 700, .6)], cams=[[1.0, 506, 384], [1.8, 600, 420]],
      say='Tôi lấy tiền ăn trong ống tre dự phòng, cột tiền của con không đụng một đồng.'),
 dict(bg='giay', lines=[dict(t='Ống ăn', at=0, fs=60), dict(t='Ống dự phòng', at=0, fs=60, mark='v', col='#2e7a3a'), dict(t='Tiền của con', at=0, fs=60, col='#b8442e')], icons=[I('ong_tre', 380, 1060, 2.0), I('ong_tre', 506, 1060, 2.0), I('ong_tre', 630, 1060, 2.0)],
      say='Ở thời tôi gọi là quỹ dự phòng, để lúc ốm đau khỏi phải đụng tiền lớn.'),
 dict(bg='nha_dem', cast=[C('toi', 506, s=1.1, pose='ngoi', expr='sad', tay='om')], icons=[V(720, s=.7), I('den', 300, 680, .6)],
      say='Ba đêm liền, tôi sốt lúc lên lúc xuống.'),
 dict(bg='nha', cast=[C('toi', 480, pose='ngoi', expr='happy', do='bat')], icons=[V(720, s=.75)], cams=[[1.0, 506, 384], [1.8, 506, 360]],
      say='Sáng thứ tư, cơn sốt lui, tôi húp được trọn một bát cháo.'),
 dict(bg='dong', cast=[C('toi', -100, to=460, mv=.7, expr='happy')], icons=[V(240, s=.75)], nen=1,
      say='Ra vườn, luống cải gieo hôm trước đã lên mầm xanh.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='smug', tay='chi')],
      say='Truyện gốc ốm một trận mất sạch tiền, còn tôi ốm ba ngày, tiền của con vẫn nguyên.'),
 dict(bg='san', cast=[C('binh', -120, to=620, mv=.9, expr='smug'), C('toi', 300, expr='surprised')], icons=[V(200, s=.75)], nen=0,
      say='Đúng lúc ấy, Binh Tư đi qua ngõ, nhìn cậu Vàng, cười nhạt một tiếng.'),
 dict(bg='san', cast=[C('binh', 620, face=-1, s=1.1, expr='smug', tay='chi'), C('toi', 340, expr='angry', tay='om')], icons=[V(200, s=.75)], cams=[[1.0, 506, 384], [2.0, 560, 340]],
      say='Hắn bảo, ốm yếu thế này, nuôi con chó ấy làm gì cho tốn gạo.'),
]
for s in S: s['type'] = 'vv'
NAMES = ['Hạc', 'Vàng', 'Binh Tư', 'Nam Cao', 'Liên Thiên']
def tts(x):
    for n in sorted(NAMES, key=len, reverse=True):
        x = re.sub(r'(?<!\[\[)(?<![\wÀ-ỹ])' + re.escape(n) + r'(?![\wÀ-ỹ])(?!\]\])', '[[' + n + ']]', x)
    return x
for s in S: s['tts'] = tts(s['say'])
sp = dict(style='vv', full=True, dao_dien=False, grade='none', format='vertical', title='Lão Hạc', part='(Tập 8)', series='LIÊN THIÊN – XUYÊN KHÔNG', badge='TẬP 8/10',
          hook_text='Xuyên không thành lão Hạc', end_text='CÒN TIẾP', tts=True, speed=0.9, tag='lt-xklh8', cast=CAST, shots=S,
          thumb=dict(text='Trận ốm', hl='ốm', sub='Xuyên không – Lão Hạc', badge='TẬP 8/10'))
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w'), ensure_ascii=False)
t = json.loads(json.dumps(sp)); t['tts'] = False
for s in t['shots']:
    n = [x for x in re.split(r'(?<=[.?!…])\s+', s['say']) if x]; d = 0.0; se = []
    for x in n: se.append(round(d, 2)); d += .3 * len(x.split()) + .35
    s['dur'] = d + .5; s['_sent'] = se
t['durs'] = [s['dur'] for s in t['shots']]
json.dump(t, open(os.path.join(OUT, 'dry.json'), 'w'), ensure_ascii=False)
print(len(S), 'canh', sum(len(s['say'].split()) for s in S), 'tu', round(sum(t['durs'])), 's')
