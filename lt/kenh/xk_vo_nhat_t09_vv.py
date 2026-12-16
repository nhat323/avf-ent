"""LIÊN THIÊN – XUYÊN KHÔNG: Vợ nhặt, Tập 9/10 «Đêm mở cửa kho».
PHÓNG TÁC: ông cai kho đưa chìa khóa, mở kho ban đêm, chia thóc theo xóm có sổ điểm chỉ, xe tải Nhật đi ngang, người thanh niên vác thêm bao, ông cai xếp cuối hàng, thóc giống để lại, giấu sổ, tiếng gọi ngoài ngõ – đều là sáng tác.
Chi tiết truyện gốc (Kim Lân), ≥ 2 nguồn (kiểm 16/12 lượt 10:23):
- truyện khép lại ở hình ảnh đám người đói và lá cờ đỏ bay phấp phới trong óc Tràng (hoatieu "phân tích Vợ nhặt đoạn cuối"; vietjack "tóm tắt Vợ nhặt"; luatduonggia "ý nghĩa đoạn kết"; toplist);
- tiếng trống thúc thuế ngoài đình (hoatieu; toplist).
Lịch sử: nạn đói kéo dài từ Quảng Trị trở ra Bắc, hơn hai triệu đồng bào (Tuyên ngôn Độc lập; vnexpress "Nạn đói lịch sử năm Ất Dậu"); Việt Minh phá hàng trăm kho thóc Nhật chia dân nghèo (2 bài vnexpress; nhandan.vn).
Phép tính: 40 xóm × 20 bao = 800 bao; 8 dãy × 100 bao = 8 hàng × 5 xóm (khớp tập 8: 20 bao × 5 lớp × 8 dãy).
An toàn: người đói lâu ăn loãng, ít một (tập 1, 7); thóc mốc bỏ (độc tố nấm mốc – tập 4).
ĐÃ BỎ: "32 tỉnh" (mới 1 nguồn đọc được), tên kho thật, cách phá kho thật (không cần, không đủ nguồn); bạo lực, người chết (luật).
python3 xk_vo_nhat_t09_vv.py <thu_muc_ra> -> spec.json + dry.json
"""
import json, os, re, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
CAST = {
    'toi': dict(tag='TRÀNG (TÔI)', toc='ngan', mat='lun_phun', da='#b8865a', ao='#5a4a3a', quan='#3a3028'),
    'thi': dict(tag='THỊ', va=1, toc='mai', ao='#7a6a62', dai=True, quan='#3e3a34'),
    'me': dict(tag='BÀ CỤ TỨ', toc='bac', ao='#4a4a52', quan='#3e3a34', dai=True),
    'hx': dict(tag='HÀNG XÓM', toc='khan', ao='#6a5a4a', quan='#cfc4ac'),
    'ban': dict(tag='HÀNG BÁNH ĐÚC', toc='non', mau_toc='#c8a060', ao='#7a5a4a', quan='#3e3a34'),
    'be': dict(tag='ĐỨA BÉ', toc='tem', ao='#8a7a5a', quan='#5a5448', va=1),
    'bm': dict(tag='NGƯỜI MẸ', toc='khan', mau_toc='#4a4238', ao='#6a6068', quan='#4a443c', dai=True, va=1),
    'cai': dict(tag='CAI KHO', toc='khan', mat='ria', ao='#3a4a4a', quan='#cfc4ac'),
    'nau': dict(tag='ANH ÁO NÂU', toc='ngan', ao='#6a4228', quan='#3e3a34'),
    'tn': dict(tag='THANH NIÊN', toc='ngan', ao='#4a5a5a', quan='#3a3430', va=1),
    'thn': dict(tag='DÂN XÓM', toc='khan', mau_toc='#4a4238', ao='#6a6068', quan='#4a443c', dai=True, va=1),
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
CT = 'cho_tinh_dem'
KHO = [1.0, 506, 384]
S = [
 dict(bg=CT, cast=[C('toi', 506, s=1.15, expr='surprised', act=[[0, 'run']])], cams=[[1.0, 506, 384], [2.2, 506, 330]], nen=0,
      say='Tôi là người xuyên không vào thân anh Tràng.'),
 dict(bg='nha_dem', cast=[C('nau', 300, expr='normal', tay='chi'), C('toi', 720, face=-1, expr='surprised')], cams=P2,
      say='Tập trước, anh áo nâu tìm đến tận nhà, nhờ tôi mở cửa kho thóc.'),
 dict(bg='nha_dem', cast=[C('toi', 480, s=1.15, expr='scared')], cams=DK,
      say='Tôi hỏi ngay, sao các anh không phá cửa cho nhanh?'),
 dict(bg='nha_dem', cast=[C('nau', 480, s=1.15, expr='normal', act=[[0.2, 'lac']])], cams=DG,
      say='Anh lắc đầu, phá thì ồn, rồi người khỏe vác hết, người yếu lại về tay không.'),
 dict(bg='nha_dem', cast=[C('toi', 300, pose='ngoi', expr='normal')], icons=[I('chia_khoa', 660, 630, 1.0)], cams=ZI,
      say='Tôi chợt nhớ tới chùm chìa khóa, ông cai kho vẫn đeo bên hông.'),
 dict(bg='kho', cast=[C('toi', 280, to=740, mv=.8, expr='normal', do='bao')], cams=P2,
      say='Sáng hôm sau, tôi vẫn đi vác thóc, mà trong bụng thì đánh trống.'),
 dict(bg='kho', cast=[C('toi', 300, pose='ngoi', expr='normal', tay='chi'), C('cai', 720, face=-1, pose='ngoi', expr='surprised')], cams=P2,
      say='Giờ nghỉ trưa, tôi bẻ củ khoai làm đôi, đưa ông cai một nửa.'),
 dict(bg='kho', cast=[C('cai', 480, s=1.15, pose='ngoi', expr='sad')], cams=DK,
      say='Ông cầm mà không ăn, gói vào khăn, bảo để phần thằng cháu ở nhà.'),
 dict(bg='kho', cast=[C('toi', 270, pose='cui', expr='sad', tay='chi')], icons=[I('thoc_mam', 690, 740, 1.0)], cams=ZI,
      say='Tôi nói nhỏ, thóc trong này đã mọc mầm, mà ngoài kia người ta đang đói.'),
 dict(bg='kho', cast=[C('cai', 480, s=1.15, expr='angry', tay='chi', act=[[0, 'nhay']])], cams=DG,
      say='Ông quay phắt lại, nhìn tôi chằm chằm, mày là người của họ à?'),
 dict(bg='kho', cast=[C('toi', 480, s=1.15, expr='scared', act=[[0, 'run']])], cams=DK,
      say='Tôi run lắm, nhưng vẫn đáp, cháu chỉ là thằng kéo xe, nhà cháu cũng đói.'),
 dict(bg='kho', cast=[C('toi', 300, expr='sad'), C('cai', 560, to=800, mv=.7, expr='normal')], cams=P2,
      say='Ông im lặng hồi lâu, rồi đứng dậy bỏ đi, không nói một lời.'),
 dict(bg='cho_tinh', cast=[C('toi', 780, face=-1, s=1.15, expr='sad')], cams=R1, nen=1,
      say='Cả buổi chiều, tôi cứ nghĩ, thế là hỏng, khéo ông đi báo lính.'),
 dict(bg='cho_tinh', cast=[C('cai', -300, to=320, mv=.55, expr='normal'), C('toi', 720, face=-1, expr='surprised')], cams=P2, nen=0,
      say='Tối, lúc tan việc, ông đi sát qua tôi, dúi vào tay một vật lạnh ngắt.'),
 dict(bg='giay', lines=[dict(t='Chìa khóa kho', at=0, fs=66), dict(t='NỬA ĐÊM ĐỔI GÁC', at=0, fs=66, mark='v', col='#a83a2a')], icons=[I('chia_khoa', 506, 1125, 1.05)],
      say='Đó là chìa khóa kho, ông bảo, nửa đêm lính đổi gác, tao không biết gì đâu nhé.'),
 dict(bg='nha_dem', cast=[C('thi', 270, pose='ngoi', expr='normal')], icons=[I('so_mo', 670, 690, 1.2)], cams=ZI,
      say='Tôi chạy một mạch về nhà, thị đã ngồi chờ bên cuốn sổ giấy bản.'),
 dict(bg='nha_dem', cast=[C('toi', 480, s=1.15, pose='ngoi', expr='normal', tay='chi')], cams=DK,
      say='Tôi bảo, mấy nghìn người mà cùng ùa vào, thì giẫm lên nhau mất.'),
 dict(bg='nha_dem', cast=[C('thi', 300, pose='ngoi', expr='happy', act=[[0.3, 'gat']]), C('toi', 720, face=-1, pose='ngoi', expr='normal')], cams=P2,
      say='Thị nghĩ một lúc, rồi bảo, thế thì đừng chia theo người, chia theo xóm.'),
 dict(bg='giay', lines=[dict(t='40 xóm × 20 bao', at=0, fs=66), dict(t='= 800 BAO THÓC', at=0, fs=72, mark='v', col='#2e7a3a'), dict(t='vừa đúng cái kho', at=0, fs=56)], icons=[I('xe_thoc', 540, 1230, 1.4)],
      say='Bốn mươi xóm quanh vùng, mỗi xóm hai mươi bao, vừa đúng tám trăm.'),
 dict(bg='nha_dem', cast=[C('toi', 480, s=1.1, pose='ngoi', expr='normal', do='so')], cams=DK,
      say='Mỗi xóm cử mấy người khỏe đi gánh, nhà có trẻ con, người ốm thì chia trước.'),
 dict(bg='nha_dem', cast=[C('me', 300, expr='cry'), C('toi', 700, face=-1, expr='sad')], cams=P2,
      say='Mẹ cài lại khuy áo cho tôi, tay run run, dặn đi rồi phải về đấy.'),
 dict(bg=CT, cast=[], icons=[], cams=[[1.0, 506, 384], [1.5, 506, 400]], nen=0,
      say='Nửa đêm, chợ tỉnh tối om, chỉ còn tiếng gió lùa qua mái rạ.'),
 dict(bg=CT, cast=[C('toi', 270, pose='cui', expr='scared', act=[[0, 'run']])], cams=[[1.25, 420, 430]], nen=0,
      say='Tôi nép bên góc lều, nín thở, chờ tốp lính gác đi khuất hẳn.'),
 dict(bg=CT, cast=[C('toi', 280, expr='scared', act=[[0, 'run']])], icons=[I('chia_khoa', 660, 630, 1.0)], cams=ZI, nen=0,
      say='Tay run quá, tra đến lần thứ ba, chìa mới lọt vào ổ khóa.'),
 dict(bg=CT, cast=[], icons=[I('cua_kho', 510, 470, 1.43)], cams=[[1.3, 506, 300], [1.9, 506, 300]], nen=0,
      say='Cạch một tiếng, hai cánh cửa gỗ nặng trịch, từ từ mở ra.'),
 dict(bg=CT, cast=[C('nau', 280, expr='happy', do='den')], icons=[I('cua_mo', 510, 470, 1.43)], cams=P2, nen=0,
      say='Anh áo nâu giơ cao ngọn đèn dầu, vẫy ba cái vào bóng tối.'),
 dict(bg=CT, cast=[], icons=[I('cua_mo', 510, 470, 1.43), I('doan_de', 60, 700, 1.25, to=520, mv=.95)], cams=P2, nen=4,
      say='Từ bốn phía, người ta bước ra, đông nghịt, mà im phăng phắc.'),
 dict(bg='giay', lines=[dict(t='Nạn đói Ất Dậu', at=0, fs=62), dict(t='TỪ QUẢNG TRỊ', at=0, fs=74, mark='v', col='#a83a2a'), dict(t='trở ra Bắc', at=0, fs=62)], icons=[I('nguoi_doi', 520, 1200, 1.2)],
      say='Sử sách ghi, nạn đói năm ấy, kéo dài từ Quảng Trị trở ra Bắc.'),
 dict(bg='kho_dem', cast=[C('toi', 280, pose='ngoi', expr='normal', tay='chi')], icons=[I('so_mo', 670, 700, 1.2)], cams=ZI,
      say='Tôi ngồi ngay cửa kho, mở sổ ra, gọi khẽ, xóm thứ nhất.'),
 dict(bg='giay', lines=[dict(t='Xóm nào nhận', at=0, fs=64), dict(t='XÓM ẤY ĐIỂM CHỈ', at=0, fs=66, mark='v', col='#2e7a3a')], icons=[I('so_diem_chi', 506, 1160, .95)],
      say='Hai mươi bao được vác ra, trưởng xóm chấm mực, điểm chỉ vào sổ.'),
 dict(bg='kho_dem', cast=[], icons=[I('xep_hang', 200, 700, 1.25, to=540, mv=.98)], cams=P2,
      say='Kho có tám dãy bao, tôi chia tám hàng người, hàng nào lấy dãy nấy.'),
 dict(bg=CT, cast=[C('be', 300, s=.78, expr='happy', act=[[0, 'vay']], tay='chia'), C('bm', 640, face=-1, expr='happy')], icons=[I('cua_mo', 510, 470, 1.43)], cams=P2, nen=0,
      say='Trong hàng có cả mẹ con thằng Tí, nó nhìn thấy tôi, giơ tay vẫy.'),
 dict(bg='kho_dem', cast=[C('tn', 330, to=790, mv=.75, run=1, expr='scared', do='bao')], cams=P2,
      say='Bỗng một anh thanh niên, vác thêm một bao nữa, định chạy đi.'),
 dict(bg='kho_dem', cast=[C('nau', 300, expr='normal', tay='chi'), C('tn', 720, face=-1, expr='surprised', do='bao')], cams=P2,
      say='Anh áo nâu không đánh, chỉ giữ lại hỏi, bao này là phần của xóm nào?'),
 dict(bg='kho_dem', cast=[C('tn', 480, s=1.1, expr='sad', act=[[0.4, 'gat']])], cams=DK,
      say='Anh ta nhìn mấy đứa bé đang chờ, cúi mặt, lẳng lặng đặt bao xuống.'),
 dict(bg=CT, cast=[], icons=[I('den_xe', 130, 700, 1.1, to=330, mv=.95, run=1)], cams=P2, nen=0,
      say='Đang chia dở, ngoài phố bỗng có ánh đèn xe Nhật quét tới.'),
 dict(bg='kho_dem', cast=[C('toi', 280, pose='ngoi', expr='scared', act=[[0, 'run']]), C('thn', 720, face=-1, pose='ngoi', expr='scared')], cams=P2,
      say='Tôi thổi phụt ngọn đèn, cả mấy trăm người cùng ngồi thụp xuống.'),
 dict(bg='kho_dem', cast=[C('toi', 480, s=1.15, pose='ngoi', expr='scared', act=[[0, 'run']])], cams=DG,
      say='Không một đứa trẻ nào khóc, tôi chỉ nghe tim mình đập thình thịch.'),
 dict(bg=CT, cast=[], icons=[I('den_xe', 330, 700, 1.1, to=1150, mv=.98, run=1)], cams=P2, nen=0,
      say='Chiếc xe đi chậm lại, rồi rẽ sang phía cầu, mất hút.'),
 dict(bg='kho_dem', cast=[C('toi', 480, s=1.15, expr='happy', do='den')], cams=DK,
      say='Tôi thở phào, thắp lại đèn, gọi tiếp, xóm thứ hai mươi mốt.'),
 dict(bg='kho_dem', cast=[C('toi', 300, pose='ngoi', expr='surprised'), C('cai', 720, face=-1, expr='sad', do='thung')], cams=P2,
      say='Gần sáng, tới cuối hàng, tôi ngẩng lên thì thấy ông cai kho.'),
 dict(bg='kho_dem', cast=[C('cai', 480, s=1.15, expr='sad', do='thung')], cams=DK,
      say='Ông ôm cái thúng rách, lí nhí hỏi, nhà tao có được ghi vào sổ không?'),
 dict(bg='kho_dem', cast=[C('toi', 300, expr='happy', do='so'), C('cai', 720, face=-1, expr='cry')], cams=P2,
      say='Tôi ghi ngay, nhà ông có cháu nhỏ, được chia trước, ông quay đi lau mắt.'),
 dict(bg='kho_dem', cast=[C('toi', 480, s=1.1, expr='normal', tay='chi')], cams=DK,
      say='Tôi dặn từng xóm, nhớ nấu cháo loãng, ăn ít một, thóc mốc thì phải bỏ.'),
 dict(bg='giay', lines=[dict(t='Mỗi xóm giữ lại', at=0, fs=62), dict(t='THÓC GIỐNG', at=0, fs=80, mark='v', col='#2e7a3a'), dict(t='cho mùa sau', at=0, fs=62)], icons=[I('hu_giong', 470, 1210, 1.3)],
      say='Và mỗi xóm giữ lại ít thóc mẩy làm giống, kẻo sang năm lại đói.'),
 dict(bg='cho_tinh', cast=[C('nau', 780, face=-1, s=1.15, expr='happy')], icons=[], cams=R1, nen=2,
      say='Gà gáy, tám trăm bao thóc đã về đủ bốn mươi xóm, không ai bị thương.'),
 dict(bg='de', cast=[], icons=[I('co_do', 506, 690, 1.9)], cams=Z1, nen=0,
      say='Truyện gốc khép lại, khi Tràng còn đang nghĩ tới đám người đói và lá cờ đỏ.'),
 dict(bg='de', cast=[C('toi', 300, expr='happy')], icons=[I('co_do', 700, 700, 1.5)], cams=ZI, nen=0,
      say='Còn sáng nay, anh Tràng của tôi đã đứng ngay dưới lá cờ ấy.'),
 dict(bg='xom', cast=[C('thi', -200, to=370, mv=.45, run=1, expr='cry'), C('toi', 690, face=-1, expr='happy')], cams=P2, nen=1,
      say='Về tới ngõ, thị chạy ào ra, miệng cười mà nước mắt cứ chảy.'),
 dict(bg='nha', cast=[C('me', 270, pose='cui', expr='normal')], icons=[I('hu_giong', 700, 740, 1.0)], cams=ZI,
      say='Mẹ bới đất dưới chân giường, giấu cuốn sổ ngay cạnh hũ hạt giống.'),
 dict(bg='dinh_lang', cast=[C('mo', 280, expr='normal', tay='chi')], icons=[I('trong_dinh', 720, 760, 1.0)], cams=P2,
      say='Đất vừa lấp xong, thì ngoài đình, trống lại nổi lên dồn dập.'),
 dict(bg='nha', cast=[C('toi', 300, expr='scared', act=[[0, 'nhay']]), C('thi', 720, face=-1, expr='scared')], cams=P2,
      say='Rồi có tiếng gọi to ngoài ngõ, đây có phải nhà anh Tràng không?'),
]
for s in S: s['type'] = 'vv'
NAMES = ['Tràng', 'bà cụ Tứ', 'Chí Phèo', 'Kim Lân', 'Liên Thiên', 'Ất Dậu', 'Liên đoàn', 'Thái Bình', 'Nam Định', 'Thái Nguyên', 'Bắc Giang', 'Việt Minh', 'Sộp', 'Quảng Trị']
def tts(x):
    for n in sorted(NAMES, key=len, reverse=True):
        x = re.sub(r'(?<!\[\[)(?<![\wÀ-ỹ])' + re.escape(n) + r'(?![\wÀ-ỹ])(?!\]\])', '[[' + n + ']]', x)
    return x
for s in S: s['tts'] = tts(s['say'])
sp = dict(style='vv', full=True, dao_dien=False, grade='none', format='vertical', title='Vợ nhặt', part='(Tập 9)', series='LIÊN THIÊN – XUYÊN KHÔNG', badge='TẬP 9/10',
          hook_text='Xuyên không thành anh Tràng', end_text='CÒN TIẾP', tts=True, speed=0.9, tag='lt-xkvn9', cast=CAST, shots=S,
          thumb=dict(text='Đêm mở cửa kho', hl='mở cửa kho', sub='Xuyên không – Vợ nhặt', badge='TẬP 9/10'))
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w'), ensure_ascii=False)
t = json.loads(json.dumps(sp)); t['tts'] = False
for s in t['shots']:
    n = [x for x in re.split(r'(?<=[.?!…])\s+', s['say']) if x]; d = 0.0; se = []
    for x in n: se.append(round(d, 2)); d += .3 * len(x.split()) + .35
    s['dur'] = d + .5; s['_sent'] = se
t['durs'] = [s['dur'] for s in t['shots']]
json.dump(t, open(os.path.join(OUT, 'dry.json'), 'w'), ensure_ascii=False)
print(len(S), 'canh', sum(len(s['say'].split()) for s in S), 'tu', round(sum(t['durs'])), 's')
