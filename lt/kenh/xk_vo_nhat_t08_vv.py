"""LIÊN THIÊN – XUYÊN KHÔNG: Vợ nhặt, Tập 8/10 «Lá cờ trên đê».
PHÓNG TÁC: bà cụ can ngăn, tôi ra kho làm bốc vác, đếm bao thóc, ông cai kho, gặp lại đoàn người và nói chuyện với anh áo nâu, đề nghị chia thóc có sổ, tiếng gõ cửa – đều là sáng tác.
Chi tiết truyện gốc (Kim Lân), mỗi chi tiết ≥ 2 nguồn (kiểm 16/12 lượt 00:23):
- thị kể mạn Thái Nguyên, Bắc Giang không chịu đóng thuế, phá kho thóc Nhật chia cho người đói (hoatieu "phân tích Vợ nhặt đoạn cuối"; khoahoc.vietjack câu 1246006);
- Tràng hỏi "Việt Minh phải không?", thị đáp "sao nhà biết?" (hoatieu đoạn cuối; letrandieuthu – văn bản);
- đám người đói đi trên đê Sộp, đi đầu là lá cờ đỏ to; Tràng sợ, kéo xe thóc Liên đoàn tắt cánh đồng đi lối khác; nay ân hận, tiếc rẻ vẩn vơ (hoatieu đoạn cuối; khoahoc.vietjack; luatminhkhue "lá cờ tung bay").
Lịch sử: hội nghị 3/1945 nêu khẩu hiệu "phá kho thóc, giải quyết nạn đói" (nhandan.vn bài của Trường-Chinh và chỉ thị "Nhật, Pháp bắn nhau…"); phá hàng trăm kho thóc Nhật, nạn đói phần nào được đẩy lui (2 bài vnexpress: "Nạn đói lịch sử năm Ất Dậu", "Chứng nhân Ất Dậu").
Phép tính: 20 bao × 5 lớp × 8 dãy = 800 bao; 1 bao ~50 kg thóc ≈ 33 kg gạo, nấu cháo ~220 g/người/ngày ≈ 5 người/tháng; 800 × 5 = 4.000 người (con số kho là giả định của truyện phóng tác).
ĐÃ BỎ: tên kho, số kho từng tỉnh (chưa đủ 2 nguồn); đàn quạ, cảnh người chết (luật).
python3 xk_vo_nhat_t08_vv.py <thu_muc_ra> -> spec.json + dry.json
"""
import json, os, re, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
CAST = {
    'toi': dict(tag='TRÀNG (TÔI)', toc='ngan', mat='rau', da='#b8865a', ao='#5a4a3a', quan='#3a3028'),
    'thi': dict(tag='THỊ', va=1, toc='mai', ao='#7a6a62', dai=True, quan='#3e3a34'),
    'me': dict(tag='BÀ CỤ TỨ', toc='bac', ao='#4a4a52', quan='#3e3a34', dai=True),
    'hx': dict(tag='HÀNG XÓM', toc='khan', ao='#6a5a4a', quan='#cfc4ac'),
    'ban': dict(tag='HÀNG BÁNH ĐÚC', toc='non', mau_toc='#c8a060', ao='#7a5a4a', quan='#3e3a34'),
    'be': dict(tag='ĐỨA BÉ', toc='tem', ao='#8a7a5a', quan='#5a5448', va=1),
    'bm': dict(tag='NGƯỜI MẸ', toc='khan', mau_toc='#4a4238', ao='#6a6068', quan='#4a443c', dai=True, va=1),
    'cai': dict(tag='CAI KHO', toc='khan', mat='ria', ao='#3a4a4a', quan='#cfc4ac'),
    'nau': dict(tag='ANH ÁO NÂU', toc='ngan', ao='#6a4228', quan='#3e3a34'),
    'mo': dict(tag='ÔNG MÕ', toc='khan', mat='ria', ao='#3a3a4a', quan='#cfc4ac'),
    'ong': dict(tag='ÔNG LÃO', toc='bac', mat='rau', ao='#6a5a42', quan='#cfc4ac'),
}
C = lambda c, x, **k: dict(c=c, x=x, **k)
I = lambda k, x, y=700, s=1.0, **kw: dict(k=k, x=x, y=y, s=s, **kw)
P2 = [[1.0, 506, 384]]
Z1 = [[1.0, 506, 384], [1.25, 506, 430]]
ZI = [[1.25, 506, 430]]
R1 = [[1.0, 506, 384], [1.25, 620, 430]]
DK = [[1.0, 506, 384], [1.6, 480, 420]]
DG = [[1.0, 506, 384], [2.0, 480, 360]]
S = [
 dict(bg='nha_dem', cast=[C('toi', 506, s=1.15, expr='surprised', act=[[0, 'run']])], cams=[[1.0, 506, 384], [2.2, 506, 330]],
      say='Tôi là người xuyên không vào thân anh Tràng.'),
 dict(bg='nha_dem', cast=[C('thi', 300, pose='ngoi', expr='normal', tay='chi'), C('toi', 720, face=-1, pose='ngoi', expr='surprised')], cams=P2,
      say='Tập trước, sau nồi cháo chung, thị ghé tai tôi nhắc chuyện Thái Nguyên, Bắc Giang.'),
 dict(bg='nha_dem', cast=[C('toi', 480, s=1.15, pose='ngoi', expr='normal')], cams=DK,
      say='Tôi vặn nhỏ ngọn đèn, hỏi thị, trên ấy người ta làm thế nào.'),
 dict(bg='nha_dem', cast=[C('thi', 480, s=1.1, pose='ngoi', expr='normal', act=[[0.5, 'lac']])], cams=DG,
      say='Thị bảo, trên ấy, người ta không chịu đóng thuế nữa.'),
 dict(bg='nha_dem', cast=[C('thi', 480, s=1.15, pose='ngoi', expr='happy')], cams=DK,
      say='Nói tới đó, giọng thị run lên, mà hai mắt thì sáng hẳn.'),
 dict(bg='giay', lines=[dict(t='Thái Nguyên', at=0, fs=62), dict(t='PHÁ KHO THÓC NHẬT', at=0, fs=62, mark='v', col='#a83a2a'), dict(t='chia cho người đói', at=0, fs=58)], icons=[I('xe_thoc', 540, 1200, 1.5)],
      say='Người ta còn phá cả kho thóc của Nhật, chia cho người đói.'),
 dict(bg='nha_dem', cast=[C('thi', 300, pose='ngoi', expr='happy'), C('toi', 720, face=-1, pose='ngoi', expr='surprised', act=[[0, 'nhay']])], cams=P2,
      say='Tôi buột miệng hỏi, Việt Minh phải không?'),
 dict(bg='nha_dem', cast=[C('thi', 480, s=1.15, pose='ngoi', expr='surprised')], cams=DK,
      say='Thị tròn mắt nhìn tôi, ừ, sao nhà biết?'),
 dict(bg='nha_dem', cast=[C('toi', 480, s=1.15, pose='ngoi', expr='sad')], cams=DG,
      say='Tôi biết, vì trong đầu anh Tràng có một chuyện, anh chưa dám kể với ai.'),
 dict(bg='dong', cast=[C('toi', 280, expr='normal')], icons=[I('xe_thoc', 730, 760, 1.0)], cams=ZI, nen=0,
      say='Hôm ấy, anh kéo xe thóc cho Liên đoàn, đi gần tới đê Sộp.'),
 dict(bg='de', cast=[], icons=[I('doan_de', 80, 640, 1.2, to=520, mv=.95)], cams=P2, nen=0,
      say='Trên mặt đê, một đoàn người đói đang kéo nhau đi, đông lắm.'),
 dict(bg='de', cast=[], icons=[I('co_do', 506, 690, 1.9)], cams=Z1, nen=0,
      say='Đi đầu là một lá cờ đỏ to, bay phần phật trong gió.'),
 dict(bg='de', cast=[C('toi', 480, s=1.15, expr='scared', act=[[0, 'run']])], cams=DK, nen=0,
      say='Nghe người ta bảo đấy là Việt Minh đi cướp thóc, anh Tràng sợ quá.'),
 dict(bg='dong', cast=[C('toi', 420, to=800, mv=.8, run=1, expr='scared')], nen=0,
      say='Anh vội kéo xe tắt qua cánh đồng, tìm lối khác mà đi.'),
 dict(bg='giay', lines=[dict(t='Trong truyện gốc', at=0, fs=60), dict(t='TRÀNG ÂN HẬN', at=0, fs=76, mark='v', col='#a83a2a'), dict(t='tiếc rẻ vẩn vơ', at=0, fs=60)], icons=[I('co_do', 506, 1250, 1.3)],
      say='Trong truyện gốc, lúc hiểu ra, Tràng thấy ân hận, cứ tiếc rẻ vẩn vơ.'),
 dict(bg='nha_dem', cast=[C('me', 300, expr='scared', act=[[0, 'nhay']]), C('toi', 720, face=-1, pose='ngoi', expr='surprised')], cams=P2,
      say='Mẹ tưởng ngủ rồi, bỗng bật dậy, đừng có dại con ơi, thóc của Nhật đấy.'),
 dict(bg='nha_dem', cast=[C('toi', 480, s=1.15, pose='ngoi', expr='normal')], cams=DK,
      say='Tôi dỗ mẹ ngủ, nhưng cả đêm ấy, mắt tôi cứ mở chong chong.'),
 dict(bg='nha_dem', cast=[C('toi', 480, s=1.15, expr='normal', tay='chi')], cams=DG,
      say='Bởi thời tôi, chuyện này không chỉ có trong truyện, nó nằm trong sách sử.'),
 dict(bg='giay', lines=[dict(t='Tháng 3 năm 1945', at=0, fs=60), dict(t='PHÁ KHO THÓC', at=0, fs=76, mark='v', col='#a83a2a'), dict(t='giải quyết nạn đói', at=0, fs=60)], icons=[I('co_do', 506, 1250, 1.3)],
      say='Tháng ba năm 1945, Việt Minh kêu gọi, phá kho thóc, giải quyết nạn đói.'),
 dict(bg='de', cast=[], icons=[I('doan_de', 20, 640, 1.2, to=500, mv=.95)], cams=P2, nen=0,
      say='Hàng trăm kho thóc được mở ra, nhiều nơi nhờ thế mà đỡ đói.'),
 dict(bg='nha_dem', cast=[C('toi', 300, pose='ngoi', expr='normal')], icons=[I('so_mo', 660, 690, 1.2)], cams=ZI,
      say='Nhưng sách không chép, người mở cửa kho hôm ấy tên là gì.'),
 dict(bg='cho_tinh', cast=[C('toi', 780, face=-1, s=1.15, expr='normal')], cams=R1, nen=0,
      say='Mà cái kho trên tỉnh, lại chính là chỗ tôi vẫn kéo xe thuê.'),
 dict(bg='cho_tinh', cast=[C('toi', -300, to=300, mv=.6, expr='normal'), C('cai', 720, face=-1, expr='normal')], cams=P2, nen=0,
      say='Gà vừa gáy, tôi đã ra cửa kho, xin một chân bốc vác.'),
 dict(bg='cho_tinh', cast=[C('cai', 780, face=-1, s=1.15, expr='angry', tay='chi')], cams=R1, nen=0,
      say='Ông cai kho đang thiếu người, hất hàm, vào đi.'),
 dict(bg='kho', cast=[C('toi', 506, s=1.1, expr='surprised', act=[[0, 'nhay']])], cams=[[1.0, 506, 384], [1.4, 506, 420]],
      say='Cánh cửa gỗ vừa mở, tôi đứng sững lại.'),
 dict(bg='kho', cast=[C('toi', 280, s=.8, expr='surprised', tay='chi')], cams=[[1.3, 506, 300], [1.0, 506, 384]],
      say='Bao thóc xếp cao tới nóc, dãy này nối tiếp dãy kia.'),
 dict(bg='cho_tinh', cast=[C('be', 260, s=.78, expr='sad', do='bat')], icons=[I('nguoi_doi', 710, 750, 1.0)], cams=ZI, nen=0,
      say='Vậy mà ngoài kia, cách một bức tường, người ta đang chờ nửa bát cháo loãng.'),
 dict(bg='kho', cast=[C('toi', 300, to=760, mv=.8, expr='normal', do='thung')], cams=P2,
      say='Tôi vác thóc, miệng im thin thít, nhưng trong bụng thì đếm.'),
 dict(bg='giay', lines=[dict(t='20 bao × 5 lớp', at=0, fs=66), dict(t='× 8 dãy', at=0, fs=66), dict(t='= 800 BAO THÓC', at=0, fs=72, mark='v', col='#2e7a3a')], icons=[I('xe_thoc', 540, 1230, 1.4)],
      say='Một lớp hai mươi bao, xếp năm lớp, tám dãy, tất cả là tám trăm bao.'),
 dict(bg='kho', cast=[C('toi', 480, s=1.1, expr='normal', do='so')], cams=DK,
      say='Một bao thóc, nấu cháo tằn tiện, nuôi được năm người trong một tháng.'),
 dict(bg='giay', lines=[dict(t='800 bao thóc', at=0, fs=66), dict(t='4.000 NGƯỜI', at=0, fs=84, mark='v', col='#a83a2a'), dict(t='có cháo ăn một tháng', at=0, fs=54)], icons=[I('chao_chia', 470, 1210, 1.2)],
      say='Tức là riêng cái kho này, đủ cho bốn nghìn người sống thêm một tháng.'),
 dict(bg='kho', cast=[C('toi', 270, pose='cui', expr='sad')], icons=[I('thoc_mam', 690, 740, 1.0)], cams=ZI,
      say='Góc trong, mấy bao bị mái dột, thóc đã mọc mầm, bốc mùi chua loét.'),
 dict(bg='kho', cast=[C('toi', 480, s=1.15, expr='cry')], cams=DG,
      say='Tôi bốc một nắm lên, nghĩ tới bảy nắm gạo nhà mình, mà cay mắt.'),
 dict(bg='kho', cast=[C('toi', 300, expr='sad'), C('cai', 720, face=-1, expr='angry', act=[[0.4, 'lac']])], cams=P2,
      say='Tôi hỏi sao không đem chia, ông cai gắt, thóc của Nhật, mày chán sống à?'),
 dict(bg='kho', cast=[C('cai', 480, s=1.15, expr='sad')], cams=DK,
      say='Rồi ông ngó quanh, thở dài, nhà tao cũng đang húp cháo đây.'),
 dict(bg='kho', cast=[C('toi', 480, s=1.1, expr='sad')], cams=DG,
      say='Hóa ra, ngồi giữ cả núi thóc, mà nhà ông vẫn đói như nhà tôi.'),
 dict(bg='cho_tinh', cast=[C('toi', 280, expr='normal')], icons=[I('xe_thoc', 730, 760, 1.0)], cams=ZI, nen=0,
      say='Trưa, ông sai tôi kéo một xe thóc sang bên kia sông.'),
 dict(bg='dong', cast=[C('toi', 480, s=1.1, expr='surprised', act=[[0.4, 'lac']])], cams=DK, nen=0,
      say='Tới ngã ba, một lối tắt qua cánh đồng, một lối lên đê Sộp.'),
 dict(bg='dong', cast=[C('toi', 280, expr='normal')], icons=[I('xe_thoc', 730, 760, 1.0)], cams=ZI, nen=0,
      say='Lần trước, anh Tràng đã tắt qua đồng, lần này, tôi kéo thẳng lên đê.'),
 dict(bg='de', cast=[C('toi', 480, s=1.15, pose='cui', expr='sad', act=[[0.2, 'gat'], [1.2, 'gat']])], cams=DK, nen=0,
      say='Dốc đê cao, tôi gò lưng mà kéo, mồ hôi chảy cay cả mắt.'),
 dict(bg='de', cast=[], icons=[I('doan_de', 60, 640, 1.2, to=560, mv=.95)], cams=P2, nen=0,
      say='Và tôi gặp lại họ, vẫn đoàn người ấy, vẫn lá cờ đỏ đi đầu.'),
 dict(bg='de', cast=[C('ong', 300, expr='normal', do='gay'), C('bm', 640, expr='normal'), C('be', 880, s=.78, expr='normal', tag=False)], cams=P2, nen=0,
      say='Có cụ già chống gậy, có người mẹ dắt theo đứa con nhỏ.'),
 dict(bg='de', cast=[C('toi', 280, expr='scared', act=[[0, 'run']])], icons=[I('xe_thoc', 730, 760, 1.0)], cams=ZI, nen=0,
      say='Hai chân tôi run lắm, nhưng tôi không chạy, tôi hạ càng xe xuống.'),
 dict(bg='de', cast=[C('nau', -300, to=300, mv=.5, expr='normal'), C('toi', 720, face=-1, expr='surprised')], cams=P2, nen=0,
      say='Một anh áo nâu bước lên, nhìn tôi, hỏi anh không sợ à?'),
 dict(bg='de', cast=[C('toi', 780, face=-1, s=1.15, expr='normal')], cams=R1, nen=0,
      say='Tôi đáp, sợ chứ, nhưng vợ tôi cũng từng ngồi đói ở cửa kho.'),
 dict(bg='de', cast=[C('nau', 300, expr='happy', act=[[0.3, 'lac']]), C('toi', 720, face=-1, expr='surprised')], cams=P2, nen=0,
      say='Anh nhìn xe thóc, rồi lắc đầu, chúng tôi không lấy của người kéo thuê.'),
 dict(bg='de', cast=[C('nau', 480, s=1.15, expr='normal', tay='chi')], cams=DK, nen=0,
      say='Lấy xe này thì anh mang vạ, mà cũng chẳng no được mấy người.'),
 dict(bg='de', cast=[C('toi', 780, face=-1, s=1.15, expr='sad')], cams=R1, nen=0,
      say='Tôi lặng đi, hóa ra bấy lâu nay, anh Tràng sợ nhầm người.'),
 dict(bg='de', cast=[C('nau', 340, expr='surprised'), C('toi', 680, face=-1, expr='normal', tay='chi')], cams=P2, nen=0,
      say='Tôi ghé sát tai anh, nói nhỏ con số mình vừa đếm, tám trăm bao.'),
 dict(bg='giay', lines=[dict(t='Chia thóc', at=0, fs=64), dict(t='PHẢI CÓ SỔ', at=0, fs=78, mark='v', col='#2e7a3a'), dict(t='trẻ con, người già trước', at=0, fs=50)], icons=[I('so_mo', 506, 1200, 1.6)],
      say='Nhưng tôi xin một điều, chia thóc phải có sổ, trẻ con, người già trước.'),
 dict(bg='de', cast=[C('nau', 480, s=1.15, expr='happy', act=[[0.5, 'gat']])], cams=DG, nen=0,
      say='Anh áo nâu nhìn tôi hồi lâu, rồi bảo, chúng tôi đang thiếu người biết ghi sổ.'),
 dict(bg='nha_dem', cast=[C('thi', 300, expr='normal'), C('toi', 620, face=-1, expr='normal')], cams=P2,
      say='Tối về, tôi kể hết, thị nắm chặt tay tôi, không nói gì.'),
 dict(bg='nha_dem', cast=[C('me', 480, s=1.15, pose='ngoi', expr='sad')], cams=DG,
      say='Mẹ ngồi im rất lâu, rồi bảo, thầy mày còn sống, chắc cũng làm thế.'),
 dict(bg='xom_dem', cast=[C('nau', -300, to=420, mv=.6, expr='normal')], nen=0,
      say='Đúng lúc ấy, ngoài rào có tiếng gõ, ba tiếng, rất khẽ.'),
 dict(bg='nha_dem', cast=[C('nau', 300, expr='normal', tay='chi'), C('toi', 720, face=-1, expr='surprised')], cams=P2,
      say='Anh áo nâu đứng ngoài cửa, nói nhanh, đêm mai, chúng tôi cần một người mở cửa kho.'),
]
for s in S: s['type'] = 'vv'
NAMES = ['Tràng', 'bà cụ Tứ', 'Chí Phèo', 'Kim Lân', 'Liên Thiên', 'Ất Dậu', 'Liên đoàn', 'Thái Bình', 'Nam Định', 'Thái Nguyên', 'Bắc Giang', 'Việt Minh', 'Sộp', 'Liên đoàn']
def tts(x):
    for n in sorted(NAMES, key=len, reverse=True):
        x = re.sub(r'(?<!\[\[)(?<![\wÀ-ỹ])' + re.escape(n) + r'(?![\wÀ-ỹ])(?!\]\])', '[[' + n + ']]', x)
    return x
for s in S: s['tts'] = tts(s['say'])
sp = dict(style='vv', full=True, dao_dien=False, grade='none', format='vertical', title='Vợ nhặt', part='(Tập 8)', series='LIÊN THIÊN – XUYÊN KHÔNG', badge='TẬP 8/10',
          hook_text='Xuyên không thành anh Tràng', end_text='CÒN TIẾP', tts=True, speed=0.9, tag='lt-xkvn8', cast=CAST, shots=S,
          thumb=dict(text='Lá cờ trên đê', hl='Lá cờ', sub='Xuyên không – Vợ nhặt', badge='TẬP 8/10'))
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w'), ensure_ascii=False)
t = json.loads(json.dumps(sp)); t['tts'] = False
for s in t['shots']:
    n = [x for x in re.split(r'(?<=[.?!…])\s+', s['say']) if x]; d = 0.0; se = []
    for x in n: se.append(round(d, 2)); d += .3 * len(x.split()) + .35
    s['dur'] = d + .5; s['_sent'] = se
t['durs'] = [s['dur'] for s in t['shots']]
json.dump(t, open(os.path.join(OUT, 'dry.json'), 'w'), ensure_ascii=False)
print(len(S), 'canh', sum(len(s['say'].split()) for s in S), 'tu', round(sum(t['durs'])), 's')
