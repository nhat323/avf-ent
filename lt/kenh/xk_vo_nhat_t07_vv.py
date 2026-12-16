"""LIÊN THIÊN – XUYÊN KHÔNG: Vợ nhặt, Tập 7/10 «Nồi cháo chung».
PHÓNG TÁC: đứa bé đói và người mẹ ở đầu chợ, chia 3 củ khoai + nắm gạo, mượn bếp hàng bánh đúc đổi công vá rổ, nồi cháo loãng chia nửa bát một, góp củi góp rau nấu chung,
người mẹ biết đan nên rủ đan rổ chia tiền công; bà cụ bảo còn cái để chia là phúc – đều là sáng tác.
Chi tiết truyện gốc (Kim Lân), mỗi chi tiết ≥ 2 nguồn (kiểm 15/12 lượt 10:23):
- những gia đình từ Nam Định, Thái Bình đội chiếu, bồng bế dắt díu nhau lên (toplist "11 bài phân tích Vợ nhặt"; vietjack "các dạng đề bài Vợ nhặt");
- bốn bát bánh đúc ở chợ tỉnh (đã kiểm tập 1: vietjack; loigiaihay);
- Thái Nguyên, Bắc Giang – lời thị kể (tuyensinh247; letrandieuthu; tusach.vn) – mới nhử, kể kỹ ở tập 8.
Lịch sử: "hơn hai triệu đồng bào ta bị chết đói" (Tuyên ngôn Độc lập 2/9/1945 – nhandan.vn; refworld bản tiếng Anh); hội/trại cứu đói, hũ gạo cứu đói (2 bài vnexpress về nạn đói Ất Dậu).
ĐÃ BỎ: trẻ con ngồi ủ rũ xó đường (mới thấy 1 nguồn); so sánh bóng ma, tả người chết (luật).
Kiến thức hiện đại: hội chứng nuôi ăn lại – người nhịn đói lâu phải ăn lại ít một, tăng dần (vinmec – hạ phosphat máu gây suy tim, loạn nhịp; Tạp chí Y Dược học Phạm Ngọc Thạch 2024); nước đun sôi; giúp vừa sức, góp công chung. Không hứa cứu chữa.
python3 xk_vo_nhat_t07_vv.py <thu_muc_ra> -> spec.json + dry.json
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
    'bm': dict(tag='MẸ ĐỨA BÉ', toc='khan', mau_toc='#4a4238', ao='#6a6068', quan='#4a443c', dai=True, va=1),
    'mo': dict(tag='ÔNG MÕ', toc='khan', mat='ria', ao='#3a3a4a', quan='#cfc4ac'),
    'ong': dict(tag='ÔNG LÃO', toc='bac', mat='rau', ao='#6a5a42', quan='#cfc4ac'),
}
C = lambda c, x, **k: dict(c=c, x=x, **k)
I = lambda k, x, y=700, s=1.0, **kw: dict(k=k, x=x, y=y, s=s, **kw)
P2 = [[1.0, 506, 384]]
Z1 = [[1.0, 506, 384], [1.25, 506, 430]]
ZI = [[1.25, 506, 430]]
R1 = [[1.0, 506, 384], [1.25, 620, 430]]
S = [
 dict(bg='cho_tinh', cast=[C('toi', 506, s=1.15, expr='surprised', act=[[0, 'run']])], cams=[[1.0, 506, 384], [2.2, 506, 330]],
      say='Tôi là người xuyên không vào thân anh Tràng.'),
 dict(bg='cho_tinh', cast=[C('be', 300, s=.78, expr='sad', tay='chia', act=[[0, 'vay']]), C('toi', 720, face=-1, expr='surprised', do='thung')], cams=P2,
      say='Tập trước, tan phiên chợ, một đứa bé đói chìa hai bàn tay ra trước mặt tôi.'),
 dict(bg='cho_tinh', cast=[], nen=4, cams=[[1.0, 330, 384], [1.0, 690, 384]],
      say='Phiên chợ tỉnh vãn dần, người gánh hàng về, gió cuốn lá khô qua mấy gian lều trống.'),
 dict(bg='cho_tinh', cast=[C('be', 780, face=-1, s=.9, expr='sad')], cams=R1,
      say='Nó nhìn mấy củ khoai trong thúng, còn tôi nhìn hai cổ tay bé như que củi.'),
 dict(bg='cho_tinh', cast=[C('be', 300, s=.78, expr='surprised'), C('thi', 1000, to=700, mv=.5, face=-1, expr='sad', do='thung')], cams=P2,
      say='Thị cầm ngay một củ khoai, định dúi vào tay nó.'),
 dict(bg='cho_tinh', cast=[C('thi', 300, expr='surprised'), C('toi', 720, face=-1, expr='scared', tay='chi', act=[[0, 'lac']])], cams=P2,
      say='Tôi vội giữ tay thị lại, khoai còn sống, mà bụng nó rỗng đã mấy ngày.'),
 dict(bg='cho_tinh', cast=[C('toi', 780, face=-1, s=1.15, expr='normal', tay='chi')], cams=R1,
      say='Đói lả mà ăn no ngay, tim chịu không nổi, có khi mất mạng.'),
 dict(bg='cho_tinh', cast=[C('thi', 300, s=1.1, expr='surprised', do='thung'), C('be', 760, face=-1, s=.85, expr='sad')], cams=P2,
      say='Thị khựng tay lại, nhìn tôi, rồi nhìn đứa bé đang nuốt nước bọt.'),
 dict(bg='giay', lines=[dict(t='Hội chứng', at=0, fs=64), dict(t='NUÔI ĂN LẠI', at=0, fs=68, mark='v', col='#2e7a3a'), dict(t='ăn loãng, tăng dần', at=0, fs=56)], icons=[I('chao_chia', 470, 1200, 1.2)],
      say='Bác sĩ thời tôi gọi đó là hội chứng nuôi ăn lại, phải ăn loãng, từng ít một.'),
 dict(bg='cho_tinh', cast=[C('be', 300, s=.78, expr='normal', tay='chi'), C('toi', 720, face=-1, pose='ngoi', expr='normal')], cams=P2,
      say='Tôi ngồi xuống, hỏi cháu đi với ai, nó chỉ tay về phía cuối chợ.'),
 dict(bg='cho_tinh', cast=[C('toi', -300, to=520, mv=.6, expr='normal', do='thung'), C('be', -520, to=280, mv=.6, s=.78, expr='normal', tag=False)], nen=2,
      say='Tôi bê thúng, dắt nó đi dọc dãy lều về phía cuối chợ.'),
 dict(bg='cho_tinh', cast=[C('bm', 780, face=-1, s=1.1, pose='ngoi', expr='sad')], cams=R1,
      say='Mẹ nó ngồi đó, gầy rộc, tay ôm manh chiếu cuộn tròn.'),
 dict(bg='cho_tinh', cast=[C('bm', 330, pose='ngoi', expr='scared', tay='om'), C('be', 600, s=.78, expr='sad', tag=False)], cams=[[1.0, 506, 384], [1.3, 440, 440]],
      say='Thấy tôi, chị vội kéo con vào lòng, như sợ người ta đuổi đi.'),
 dict(bg='cho_tinh', cast=[C('bm', 300, pose='ngoi', expr='sad'), C('toi', 720, face=-1, expr='sad')], cams=P2,
      say='Chị bảo quê ở Thái Bình, đi đã hơn mười hôm, xin được gì thì ăn nấy.'),
 dict(bg='cho_tinh', cast=[C('bm', -300, to=430, mv=.6, expr='sad'), C('be', -480, to=200, mv=.6, s=.78, expr='sad', tag=False)], nen=3,
      say='Trong truyện gốc, người Nam Định, Thái Bình cũng đội chiếu, dắt díu nhau lên đây.'),
 dict(bg='giay', lines=[dict(t='Tuyên ngôn Độc lập', at=0, fs=56), dict(t='HƠN 2 TRIỆU NGƯỜI', at=0, fs=66, mark='v', col='#a83a2a'), dict(t='nạn đói Ất Dậu 1945', at=0, fs=54)], icons=[I('nguoi_doi', 520, 1200, 1.2)],
      say='Bản Tuyên ngôn Độc lập ghi, nạn đói năm ấy cướp đi hơn hai triệu đồng bào.'),
 dict(bg='cho_tinh', cast=[C('toi', 280, expr='sad')], icons=[I('nguoi_doi', 720, 750, 1.0)], cams=ZI, nen=1,
      say='Quanh chị còn năm sáu người nữa, ngồi dọc vệ đường, chẳng ai buồn nói.'),
 dict(bg='cho_tinh', cast=[C('ong', 480, pose='ngoi', expr='sad', s=1.05)], nen=0, cams=[[1.0, 506, 384], [1.5, 480, 440]],
      say='Có ông cụ tựa lưng vào cột lều, mắt nhắm nghiền, thở thật chậm.'),
 dict(bg='cho_tinh', cast=[C('toi', 280, pose='cui', expr='sad')], icons=[I('thung_con', 690, 715, 1.2)], cams=ZI,
      say='Tôi nhìn xuống thúng, bảy củ khoai với chưa đầy một bơ gạo.'),
 dict(bg='cho_tinh', cast=[C('toi', 780, face=-1, s=1.15, expr='sad')], cams=R1,
      say='Cho hết thì nhà tôi đói, mà quay đi thì tôi không đành.'),
 dict(bg='cho_tinh', cast=[C('thi', 780, face=-1, s=1.15, expr='sad', act=[[0.3, 'gat']])], cams=R1,
      say='Tôi nhìn thị, thị khẽ gật đầu, bảo mới hôm nọ, em cũng ngồi đói ở chợ này.'),
 dict(bg='cho_tinh', cast=[C('toi', 270, expr='normal', tay='chi')], icons=[I('khoai_chia', 700, 740, 1.0)], cams=ZI,
      say='Tôi liền tính, lấy ba củ khoai với một nắm gạo, còn lại mang về cho mẹ.'),
 dict(bg='giay', lines=[dict(t='7 củ khoai', at=0, fs=64), dict(t='CHIA 3, GIỮ 4', at=0, fs=76, mark='v', col='#2e7a3a'), dict(t='giúp vừa sức mình', at=0, fs=56)], icons=[I('khoai_chia', 506, 1190, 1.3)],
      say='Giúp vừa sức thôi, thì mai mới còn cái mà giúp tiếp.'),
 dict(bg='cho_tinh', cast=[C('toi', -300, to=440, mv=.6, run=1, expr='normal')], nen=1,
      say='Muốn nấu thì phải có nồi, có lửa, tôi chạy sang hàng bánh đúc.'),
 dict(bg='cho_tinh', cast=[C('toi', 300, expr='normal', tay='chi'), C('ban', 720, face=-1, expr='angry', act=[[0.5, 'lac']])], cams=P2,
      say='Bà hàng đang dọn gánh, nghe nói nấu cho người đói, lắc đầu ngay.'),
 dict(bg='cho_tinh', cast=[C('thi', 300, expr='happy', tay='chi'), C('ban', 720, face=-1, expr='normal', do='ro')], cams=P2,
      say='Thị nhìn cái rổ thủng của bà, bảo bà cho mượn bếp, cháu vá rổ cho.'),
 dict(bg='cho_tinh', cast=[C('thi', 280, pose='ngoi', expr='happy')], icons=[I('dan_ro', 690, 740, 1.0)], cams=ZI,
      say='Thị ngồi bệt xuống vá rổ, mười ngón tay luồn nan thoăn thoắt.'),
 dict(bg='cho_tinh', cast=[C('ban', 780, face=-1, s=1.1, expr='normal', do='noi')], cams=R1,
      say='Bà hàng ngần ngừ một lúc, rồi đẩy cái nồi đất về phía tôi.'),
 dict(bg='cho_tinh', cast=[C('toi', 270, pose='ngoi', expr='normal', act=[[0.3, 'gat'], [1.3, 'gat']])], icons=[I('noi_chao', 690, 740, 1.0)], cams=ZI,
      say='Tôi đổ thật nhiều nước, thái khoai nhỏ như hạt ngô, thả nắm gạo vào.'),
 dict(bg='cho_tinh', cast=[C('toi', 330, pose='cui', expr='normal', act=[[0.2, 'gat'], [1.2, 'gat']])], icons=[I('noi_chao', 700, 740, 1.0)], cams=[[1.25, 506, 430], [1.6, 600, 470]],
      say='Tôi nhặt thêm mấy cành khô ở gốc tre, cúi thổi cho lửa cháy đều.'),
 dict(bg='cho_tinh', icons=[I('noi_chao', 506, 750, 1.4)], cast=[], cams=[[1.0, 506, 384], [1.4, 506, 480]],
      say='Đun sôi thật kỹ, thêm nhúm muối, nấu tới lúc cháo nhừ ra, loãng húp được.'),
 dict(bg='cho_tinh', cast=[C('be', 260, s=.78, expr='happy')], icons=[I('nguoi_doi', 710, 750, 1.0)], cams=ZI, nen=0,
      say='Mùi cháo bay ra, mấy người ngồi vệ đường đều ngẩng đầu lên.'),
 dict(bg='cho_tinh', cast=[C('be', 330, s=.78, expr='surprised', tag=False), C('hx', 760, face=-1, expr='surprised')], nen=3, cams=P2,
      say='Khói bếp bốc lên, mấy đứa trẻ trong chợ cũng lấp ló nhìn sang.'),
 dict(bg='cho_tinh', cast=[C('ong', -260, to=330, mv=.55, run=1, expr='scared'), C('toi', 740, face=-1, expr='surprised', act=[[0.8, 'nhay']])], cams=P2, nen=0,
      say='Có người đứng bật dậy, lảo đảo chạy lại, suýt xô đổ cái nồi.'),
 dict(bg='cho_tinh', cast=[C('toi', 780, face=-1, s=1.1, expr='normal', tay='gio')], cams=R1,
      say='Tôi dang tay chắn lại, nói to, ai cũng có phần, trẻ con với người già trước.'),
 dict(bg='giay', lines=[dict(t='Trẻ con, người già', at=0, fs=56), dict(t='NỬA BÁT MỘT LẦN', at=0, fs=68, mark='v', col='#a83a2a'), dict(t='nghỉ rồi mới ăn thêm', at=0, fs=54)], icons=[I('chao_chia', 470, 1200, 1.2)],
      say='Mỗi người nửa bát, húp từng ngụm nhỏ, nghỉ một lúc rồi mới được thêm.'),
 dict(bg='cho_tinh', cast=[C('ong', 300, pose='ngoi', expr='sad'), C('thi', 700, face=-1, pose='ngoi', expr='normal', do='bat')], cams=P2,
      say='Thị đỡ ông cụ tựa cột ngồi dậy, đưa từng thìa cháo lên tận miệng.'),
 dict(bg='cho_tinh', cast=[C('be', 780, face=-1, s=.95, expr='happy', do='bat')], cams=R1,
      say='Đứa bé bưng bát bằng cả hai tay, húp một hơi đã gần hết.'),
 dict(bg='cho_tinh', cast=[C('be', 300, s=.78, expr='normal', do='bat'), C('thi', 700, face=-1, pose='ngoi', expr='happy')], cams=P2,
      say='Thị ngồi xuống cạnh nó, giữ cái bát lại, dỗ dành, từ từ thôi con, còn nữa.'),
 dict(bg='cho_tinh', cast=[C('toi', 780, face=-1, s=1.15, expr='sad')], cams=R1,
      say='Tôi nghe thị gọi tiếng con, tự dưng thấy sống mũi cay cay.'),
 dict(bg='cho_tinh', cast=[C('be', 480, s=1.0, expr='happy', act=[[0.3, 'gat']])], nen=1, cams=[[1.0, 506, 384], [1.25, 506, 470]],
      say='Một lúc sau, nó ngước lên, lí nhí nói câu đầu tiên, cháu tên là Tí.'),
 dict(bg='cho_tinh', cast=[C('be', 506, s=1.05, expr='happy', act=[[0.4, 'nhay']])], cams=[[1.0, 506, 384], [1.8, 506, 430]],
      say='Thằng bé cười, lộ hai cái răng sún, lần đầu tiên từ sáng tới giờ.'),
 dict(bg='cho_tinh', cast=[C('bm', 300, expr='cry'), C('toi', 720, face=-1, expr='normal')], cams=P2,
      say='Mẹ nó lau nước mắt, hỏi tôi, biết lấy gì mà trả ơn.'),
 dict(bg='cho_tinh', cast=[C('toi', 780, face=-1, s=1.1, expr='happy', tay='chi')], cams=R1,
      say='Tôi bảo chị không phải trả, nhưng mai muốn có cháo nữa thì phải chung tay.'),
 dict(bg='cho_tinh', cast=[C('toi', 270, expr='normal', tay='chi')], icons=[I('nguoi_doi', 720, 750, 1.0)], cams=ZI, nen=0,
      say='Người còn sức thì đi mót rau, nhặt củi, người yếu thì ngồi trông lửa.'),
 dict(bg='cho_tinh', cast=[C('hx', 400, to=1200, mv=.6, expr='normal', do='ro'), C('ong', 160, to=1000, mv=.55, expr='normal', tag=False)], nen=1,
      say='Hai người đứng dậy ngay, xách rổ ra bãi sông nhặt rau má.'),
 dict(bg='giay', lines=[dict(t='NỒI CHÁO CHUNG', at=0, fs=70, mark='v', col='#2e7a3a'), dict(t='người góp rau, củi', at=0, fs=56), dict(t='nhà tôi góp khoai', at=0, fs=56)], icons=[I('noi_chao', 506, 1210, 1.3)],
      say='Vợ chồng tôi đi chợ phiên nào, sẽ góp khoai góp gạo phiên ấy.'),
 dict(bg='cho_tinh', cast=[C('ban', 300, expr='happy', do='thung'), C('toi', 720, face=-1, expr='surprised')], cams=P2,
      say='Bà hàng bánh đúc đứng nghe, bỗng vốc một nắm gạo tấm, thả vào thúng tôi.'),
 dict(bg='cho_tinh', cast=[C('hx', 300, expr='happy', do='ro'), C('toi', 720, face=-1, expr='happy', do='thung')], cams=P2,
      say='Một bà bán rau bên cạnh cũng thả vào mấy mớ rau già.'),
 dict(bg='cho_tinh', icons=[I('chao_chia', 480, 750, 1.2)], cast=[], cams=[[1.0, 506, 384], [1.3, 506, 480]],
      say='Sử sách ghi, năm ấy nhiều nơi lập hội cứu đói, góp từng nắm gạo như thế.'),
 dict(bg='cho_tinh', cast=[C('toi', 780, face=-1, s=1.1, expr='normal', tay='chi')], nen=1, cams=R1,
      say='Tôi dặn mọi người nhớ uống nước đun sôi, đừng uống nước ao kẻo đau bụng.'),
 dict(bg='cho_tinh', icons=[I('noi_chao', 506, 750, 1.3)], cast=[], nen=2, cams=[[1.0, 506, 384], [1.35, 506, 470]],
      say='Trời ngả chiều, nồi cháo thứ hai lại sôi lục bục trên cái bếp mượn.'),
 dict(bg='cho_tinh', cast=[C('bm', 280, pose='ngoi', expr='surprised')], icons=[I('dan_ro', 690, 740, 1.0)], cams=ZI,
      say='Mẹ thằng Tí nhìn cái rổ thị đan dở, bảo hồi ở quê, tôi cũng biết đan.'),
 dict(bg='cho_tinh', cast=[C('bm', 300, pose='ngoi', expr='happy', do='ro'), C('thi', 720, face=-1, expr='happy', act=[[0, 'nhay']])], cams=P2,
      say='Thị mừng quá, đưa luôn cho chị bó nan, đang có bốn nhà đặt rổ mà.'),
 dict(bg='cho_tinh', cast=[C('toi', 300, expr='happy', tay='chi'), C('bm', 720, face=-1, pose='ngoi', expr='happy')], cams=P2,
      say='Tôi hẹn chị đan chung, bán được cái nào thì chia đôi tiền công cái ấy.'),
 dict(bg='cho_tinh', cast=[C('toi', 400, to=1200, mv=.6, expr='normal', do='gay'), C('thi', 160, to=980, mv=.6, expr='normal', tag=False)], nen=2,
      say='Qua cổng chợ, tôi ngoái lại, khói nồi cháo chung vẫn còn bay.'),
 dict(bg='xom_dem', cast=[C('toi', -300, to=440, mv=.6, expr='normal', do='gay'), C('thi', -560, to=180, mv=.6, expr='normal', tag=False)], nen=0,
      say='Trời tối mịt, hai vợ chồng tôi mới gánh đồ về đến đầu xóm.'),
 dict(bg='nha_dem', cast=[C('toi', -200, to=480, mv=.6, expr='sad', do='thung')], cams=[[1.0, 506, 384]],
      say='Tôi đặt thúng xuống bậc cửa, kể lại đầu đuôi, giọng cứ nhỏ dần.'),
 dict(bg='nha_dem', cast=[C('me', 300, expr='normal'), C('toi', 720, face=-1, expr='sad', do='thung')], cams=P2,
      say='Mẹ tôi đứng đợi ở cửa, nghe kể xong thì lặng đi một lúc lâu.'),
 dict(bg='nha_dem', cast=[C('toi', 480, s=1.15, expr='sad', do='thung')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Tôi lo mẹ trách, vì trong thúng chỉ còn có bốn củ khoai.'),
 dict(bg='nha_dem', cast=[C('me', 480, s=1.15, expr='happy')], cams=[[1.0, 506, 384], [2.0, 480, 360]],
      say='Vậy mà bà cụ bảo, mình nghèo, mà còn có cái để chia, thế là phúc.'),
 dict(bg='nha_dem', cast=[C('me', 330, expr='happy', tay='chi'), C('thi', 720, face=-1, expr='surprised')], cams=P2,
      say='Bà quay sang vỗ vai thị, bảo con dâu tao biết thương người.'),
 dict(bg='nha_dem', cast=[C('me', 270, pose='ngoi', expr='happy'), C('thi', 560, pose='ngoi', expr='normal'), C('toi', 800, face=-1, pose='ngoi', expr='normal')], cams=P2,
      say='Đêm ấy, ba người chia nhau hai củ khoai luộc, ăn thật chậm.'),
 dict(bg='nha_dem', cast=[C('thi', 480, s=1.15, pose='ngoi', expr='sad')], cams=[[1.0, 506, 384], [1.6, 480, 420]],
      say='Thị ngồi bên ngọn đèn, hỏi nhỏ, một nồi cháo thì cứu được mấy người hả anh?'),
 dict(bg='nha_dem', cast=[C('thi', 300, pose='ngoi', expr='normal', tay='chi'), C('toi', 720, face=-1, pose='ngoi', expr='surprised')], cams=P2,
      say='Tôi chưa biết trả lời, thì thị ghé sát lại, hạ giọng.'),
 dict(bg='nha_dem', cast=[C('thi', 480, s=1.15, pose='ngoi', expr='normal')], cams=[[1.0, 506, 384], [2.0, 480, 400]],
      say='Trên mạn Thái Nguyên, Bắc Giang, người ta không chịu ngồi đói thế này đâu.'),
]
for s in S: s['type'] = 'vv'
NAMES = ['Tràng', 'bà cụ Tứ', 'Chí Phèo', 'Kim Lân', 'Liên Thiên', 'Ất Dậu', 'Liên đoàn', 'Thái Bình', 'Nam Định', 'Thái Nguyên', 'Bắc Giang']
def tts(x):
    for n in sorted(NAMES, key=len, reverse=True):
        x = re.sub(r'(?<!\[\[)(?<![\wÀ-ỹ])' + re.escape(n) + r'(?![\wÀ-ỹ])(?!\]\])', '[[' + n + ']]', x)
    return x
for s in S: s['tts'] = tts(s['say'])
sp = dict(style='vv', full=True, dao_dien=False, grade='none', format='vertical', title='Vợ nhặt', part='(Tập 7)', series='LIÊN THIÊN – XUYÊN KHÔNG', badge='TẬP 7',
          hook_text='Xuyên không thành anh Tràng', end_text='CÒN TIẾP', tts=True, speed=0.9, tag='lt-xkvn7c', cast=CAST, shots=S,
          thumb=dict(text='Nồi cháo chung', hl='cháo chung', sub='Xuyên không – Vợ nhặt', badge='TẬP 7'))
json.dump(sp, open(os.path.join(OUT, 'spec.json'), 'w'), ensure_ascii=False)
t = json.loads(json.dumps(sp)); t['tts'] = False
for s in t['shots']:
    n = [x for x in re.split(r'(?<=[.?!…])\s+', s['say']) if x]; d = 0.0; se = []
    for x in n: se.append(round(d, 2)); d += .3 * len(x.split()) + .35
    s['dur'] = d + .5; s['_sent'] = se
t['durs'] = [s['dur'] for s in t['shots']]
json.dump(t, open(os.path.join(OUT, 'dry.json'), 'w'), ensure_ascii=False)
print(len(S), 'canh', sum(len(s['say'].split()) for s in S), 'tu', round(sum(t['durs'])), 's')
