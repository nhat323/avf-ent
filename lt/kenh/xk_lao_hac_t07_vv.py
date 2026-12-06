"""LIÊN THIÊN – XUYÊN KHÔNG: Lão Hạc, Tập 7/10 «Một đêm trước bão» (nối tập 6: viết thư gọi con xong thì trời nổi gió).
PHÓNG TÁC: mọi việc "tôi" làm trong đêm bão là sáng tác. Chi tiết truyện gốc (Nam Cao, 1943), mỗi chi tiết ≥ 2 nguồn:
- một trận bão to phá sạch hoa màu của lão Hạc (H hoatieu tóm tắt; T toplist bài-tóm-tắt-lão-hạc – đã kiểm ở tập 5, 6);
- lão có ba sào vườn, cậu Vàng làm bạn (T, J vietjack – đã dùng tập 1, 6).
Kiến thức hiện đại (làm được bằng đồ thời đó): thu hoạch sớm rau đủ lứa trước bão; khơi rãnh thoát nước chống úng; cắm cọc, buộc dây chằng giàn;
giữ hạt giống khô (gói lá, ống tre, treo cao); gieo lại rau cải ngắn ngày (khoảng hơn một tháng) ngay sau bão.
python3 xk_lao_hac_t07_vv.py <thu_muc_ra> -> spec.json + dry.json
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
 dict(bg='ngo_dem', cast=[C('toi', 506, s=1.1, expr='scared', do='den', look=-1)], nen=0, mua=.4, cams=[[1.0, 506, 384], [1.8, 506, 340]],
      say='Bão sắp về, tôi chỉ có một đêm để cứu vườn.'),
 dict(bg='nha_dem', cast=[C('giao', 380, pose='ngoi', expr='normal', do='giay'), C('toi', 700, face=-1, pose='ngoi', expr='normal')], icons=[I('den', 540, 700, .6)],
      say='Tập trước, tôi vừa nhờ ông giáo viết thư gọi con về thì trời nổi gió.'),
 dict(bg='nha_dem', cast=[C('toi', 506, s=1.1, pose='ngoi', expr='scared', look=-1)], icons=[I('den', 700, 640, .8)], cams=[[1.0, 506, 384], [1.8, 600, 360]],
      say='Gió rít qua mái rạ, ngọn đèn dầu chao đi chao lại.'),
 dict(bg='mua', cast=[C('toi', 506, expr='cry')],
      say='Tôi nhớ, trong truyện, một trận bão to phá sạch hoa màu của lão Hạc.'),
 dict(bg='giay', lines=[dict(t='Mất vườn =', at=0, fs=60), dict(t='mất tiền chợ', at=0, fs=60, mark='x', col='#b8442e'), dict(t='mất tiền cho con', at=0, fs=60, mark='x', col='#b8442e')], icons=[I('quang_ganh', 400, 1060, 1.4), I('tien', 660, 1040, 2.2)],
      say='Mất vườn là mất tiền chợ, mất luôn cả phần tiền để dành cho con.'),
 dict(bg='dong_dem', cast=[C('toi', -100, to=500, mv=.9, expr='scared', do='den')], icons=[V(240, s=.75)], nen=0, mua=.2, cams=[[1.0, 506, 384], [1.8, 506, 300]],
      say='Tôi chạy ra vườn, ngửa mặt nhìn trời, mây đen kéo thấp, gió mỗi lúc một mạnh.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='smug', tay='chi')],
      say='Ở thời tôi, trước bão người ta không ngồi chờ, mà làm theo một danh sách.'),
 dict(bg='giay', lines=[dict(t='1. Hái rau đủ lứa', at=0, fs=56, mark='v', col='#2e7a3a')], icons=[I('ro', 506, 1040, 2.6)],
      say='Việc thứ nhất, hái ngay những luống rau đã đủ lứa.'),
 dict(bg='dong_dem', cast=[C('toi', 380, pose='cui', expr='normal', do='ro', act=[[0, 'gat']])], icons=[I('den', 640, 700, .6), I('ro', 760, 700, .8)], nen=0, mua=.3, cams=[[1.0, 506, 384], [1.6, 440, 400]],
      say='Rau muống dài ngọn, tôi cắt chừa lại gốc để còn mọc lại.'),
 dict(bg='dong_dem', cast=[C('toi', 600, pose='cui', expr='normal', do='ro', act=[[0, 'gat']])], icons=[V(300, s=.75), I('den', 460, 700, .6)], nen=0, mua=.3,
      say='Cậu Vàng nằm canh bên rổ rau, chốc chốc lại ngóc đầu nhìn trời.'),
 dict(bg='nha_dem', cast=[C('toi', 340, pose='ngoi', expr='happy', do='ro')], icons=[I('quang_ganh', 640, 700, .6), V(820, s=.7)],
      say='Tôi bó thành từng bó, xếp lên chõng cho ráo nước.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='normal', tay='chia')],
      say='Rau hái trước bão còn bán được, để ngoài vườn thì nát hết.'),
 dict(bg='giay', lines=[dict(t='2. Khơi rãnh dẫn nước', at=0, fs=54, mark='v', col='#2e7a3a')], icons=[I('thung', 506, 1040, 2.4)],
      say='Việc thứ hai, khơi rãnh quanh luống, cho nước có đường chạy ra ao.'),
 dict(bg='dong_dem', cast=[C('toi', -100, to=520, mv=.9, expr='normal', do='gay')], icons=[V(300, s=.8)], nen=0, mua=.6,
      say='Cậu Vàng chạy theo tôi dọc bờ rãnh, tai cụp xuống vì gió.'),
 dict(bg='giay', lines=[dict(t='Luống cao, rãnh thấp', at=0, fs=56), dict(t='Nước có lối thoát', at=0, fs=56, mark='v', col='#2e7a3a'), dict(t='Rễ không bị úng', at=0, fs=56, col='#2e7a3a')], icons=[I('thung', 506, 1080, 2.0)],
      say='Luống cao, rãnh thấp, nước có lối thoát thì rễ rau không bị úng.'),
 dict(bg='giay', lines=[dict(t='3. Cắm cọc, buộc dây', at=0, fs=56, mark='v', col='#2e7a3a'), dict(t='chằng giàn bầu bí', at=0, fs=56)], icons=[I('thung', 506, 1060, 2.2)],
      say='Việc thứ ba, cắm cọc, buộc dây, chằng lại giàn bầu bí.'),
 dict(bg='dong_dem', cast=[C('giao', -80, to=360, mv=.9, expr='surprised', do='den'), C('toi', 700, face=-1, pose='cui', expr='normal', do='gay', act=[[0, 'gat']])], nen=0, mua=.6,
      say='Ông giáo nghe tiếng cuốc, cầm đèn sang, hỏi già rồi sao còn liều thế.'),
 dict(bg='dong_dem', cast=[C('toi', 360, expr='normal', tay='chi'), C('giao', 680, face=-1, expr='normal', do='den')], nen=0, mua=.6, cams=[[1.0, 506, 384], [1.6, 400, 400]],
      say='Tôi bảo, cứu được luống nào hay luống ấy.'),
 dict(bg='dong_dem', cast=[C('giao', 360, pose='cui', expr='normal', do='gay', act=[[0, 'gat']]), C('toi', 680, face=-1, pose='cui', expr='normal', do='gay', act=[[0, 'gat']])], icons=[I('den', 520, 700, .6)], nen=0, mua=.7,
      say='Ông giáo xắn tay áo, hai ông già cặm cụi buộc từng nút lạt.'),
 dict(bg='giay', lines=[dict(t='4. Giữ hạt giống khô', at=0, fs=56, mark='v', col='#2e7a3a'), dict(t='gói lá, ống tre', at=0, fs=54), dict(t='treo lên xà nhà', at=0, fs=54)], icons=[I('ong_tre', 506, 1060, 2.4)],
      say='Việc thứ tư, gói hạt giống trong lá chuối, nhét vào ống tre, treo lên xà nhà.'),
 dict(bg='nha_dem', cast=[C('toi', 506, s=1.1, expr='normal', tay='chi')], icons=[I('ong_tre', 760, 560, .7)], cams=[[1.0, 506, 384], [1.8, 620, 330]],
      say='Hạt ướt thì mốc, giữ khô thì để được đến vụ sau.'),
 dict(bg='nha_dem', cast=[C('toi', 400, expr='normal', do='thung', act=[[0, 'lac']])], icons=[I('noi', 700, 700, .7)], mua=.6,
      say='Tôi kê cao thúng gạo, chèn chặt tấm liếp cửa.'),
 dict(bg='ngo_dem', cast=[C('toi', 380, expr='scared', look=-1)], nen=0, mua=1.6, cams=[[1.0, 506, 384], [1.6, 506, 300]],
      say='Gần sáng, mưa quất ràn rạt, bụi tre đầu ngõ kêu răng rắc.'),
 dict(bg='nha_dem', cast=[C('toi', 460, pose='ngoi', expr='scared', tay='om')], icons=[V(600, s=.8)], mua=.8, cams=[[1.0, 506, 384], [1.8, 520, 420]],
      say='Tôi ôm cậu Vàng ngồi trong nhà, nghe gió gào suốt mấy canh giờ.'),
 dict(bg='dong', cast=[C('toi', -100, to=480, mv=.8, expr='sad')], icons=[V(220, s=.75)], nen=0,
      say='Sáng ra, tôi lội ra vườn, bùn ngập đến nửa luống.'),
 dict(bg='dong', cast=[C('toi', 400, pose='cui', expr='surprised', act=[[0, 'gat']])], icons=[V(700, s=.75)], nen=0, cams=[[1.0, 506, 384], [1.7, 420, 440]],
      say='Nhưng nước đã theo rãnh chảy ra ao, gốc rau vẫn bám chặt đất.'),
 dict(bg='dong', cast=[C('toi', 360, expr='happy', tay='chi'), C('giao', 700, face=-1, expr='surprised')], nen=0,
      say='Giàn bầu nghiêng mà không sập, gốc rau muống vẫn còn xanh.'),
 dict(bg='nha', cast=[C('toi', 506, s=1.1, expr='happy', do='ong_tre', act=[[0, 'lac']])], cams=[[1.0, 506, 384], [1.8, 506, 340]],
      say='Ống hạt giống trên xà vẫn khô nguyên.'),
 dict(bg='lang', cast=[C('toi', -120, to=420, mv=.9, expr='happy', do='ro'), C('ba', 760, face=-1, expr='surprised')], icons=[I('quang_ganh', 600, 700, .55)], nen=3,
      say='Phiên chợ sau bão, bà hàng xóm hỏi sao nhà lão vẫn còn rau.'),
 dict(bg='lang', cast=[C('toi', 400, expr='happy', do='tien'), C('ba', 680, face=-1, expr='happy', do='ro')], nen=4, cams=[[1.0, 506, 384], [1.6, 460, 420]],
      say='Rau đang hiếm, mấy bó hái đêm trước bán hết sạch.'),
 dict(bg='nha', cast=[C('toi', 420, pose='ngoi', expr='happy', do='tien')], icons=[I('so_mo', 660, 680, .9)], cams=[[1.0, 506, 384], [1.8, 600, 420]],
      say='Tôi ghi vào sổ, bỏ ngay một phần vào cột tiền của con.'),
 dict(bg='dong', cast=[C('toi', 420, pose='cui', expr='normal', act=[[0, 'gat']])], icons=[V(720, s=.75)], nen=1, cams=[[1.0, 506, 384]],
      say='Chiều ấy, tôi gieo lại luống cải, chừng hơn một tháng là có rau ăn.'),
 dict(bg='sao', cast=[C('toi', 506, s=1.1, expr='smug', tay='chi')],
      say='Truyện gốc mất trắng, còn tôi giữ lại được một nửa.'),
 dict(bg='nha_dem', cast=[C('toi', 506, s=1.15, pose='ngoi', expr='sad', tay='om', act=[[0, 'run']])], cams=[[1.0, 506, 384], [2.0, 506, 330]],
      say='Nhưng dầm mưa cả đêm, tối ấy người tôi bắt đầu run lên từng cơn.'),
]
for s in S: s['type'] = 'vv'
NAMES = ['Hạc', 'Vàng', 'Binh Tư', 'Nam Cao', 'Liên Thiên']
def tts(x):
    for n in sorted(NAMES, key=len, reverse=True):
        x = re.sub(r'(?<!\[\[)(?<![\wÀ-ỹ])' + re.escape(n) + r'(?![\wÀ-ỹ])(?!\]\])', '[[' + n + ']]', x)
    return x
for s in S: s['tts'] = tts(s['say'])
sp = dict(style='vv', full=True, dao_dien=False, grade='none', format='vertical', title='Lão Hạc', part='(Tập 7)', series='LIÊN THIÊN – XUYÊN KHÔNG', badge='TẬP 7/10',
          hook_text='Xuyên không thành lão Hạc', end_text='CÒN TIẾP', tts=True, speed=0.9, tag='lt-xklh7', cast=CAST, shots=S,
          thumb=dict(text='Một đêm trước bão', hl='trước bão', sub='Xuyên không – Lão Hạc', badge='TẬP 7/10'))
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w'), ensure_ascii=False)
t = json.loads(json.dumps(sp)); t['tts'] = False
for s in t['shots']:
    n = [x for x in re.split(r'(?<=[.?!…])\s+', s['say']) if x]; d = 0.0; se = []
    for x in n: se.append(round(d, 2)); d += .3 * len(x.split()) + .35
    s['dur'] = d + .5; s['_sent'] = se
t['durs'] = [s['dur'] for s in t['shots']]
json.dump(t, open(os.path.join(OUT, 'dry.json'), 'w'), ensure_ascii=False)
print(len(S), 'canh', sum(len(s['say'].split()) for s in S), 'tu', round(sum(t['durs'])), 's')
