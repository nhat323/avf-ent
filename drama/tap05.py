# SAU GIỜ TAN CA – Tập 05: CHIẾC BẪY BẮT ĐẦU KHÉP LẠI
import math
from daodien import Ep, VOICE  # noqa
from tap05_loi import TEN, KICH
import dienthoai as DT
import dienthoai2 as D2
import dienthoai3 as D3

E = Ep(5, TEN, KICH)
E.end_text = 'HẾT PHẦN 1 – TẬP 5.'
VOICE = dict(VOICE, LA='sg_male_minhhoang_full_48k-fhg')


def tn(c, voice, contact, side, **kw):
    return c.msg(voice, contact, text=E.next(voice), side=side, **kw)


LA_SO = '+84 9•• ••• 772'

# ===== CẢNH 1 – nhà Hương, buổi sáng
c = E.scene(1, 'NGƯỜI LẠ BIẾT QUÁ NHIỀU', 'Nhà Hương, buổi sáng.', 'nha',
            dict(HUONG=dict(x=640, y=1520, sit=True, facing=1, pose='phone', prop='phone', expr='neutral', bag=False)), mood='dieu_tra')
c.beat(2.2, cam='HUONG', phone=lambda t, tl, u: DT.khung(DT.chat(LA_SO, [('in', 'Tôi là người biết rõ Minh đang làm gì ở công ty.', -9)], tl, sub='Số lạ', unknown=True), min(1, tl / 0.3)))
tn(c, 'HUONG', LA_SO, 'out', who_screen='HUONG', reset=True, unknown=True, sub='Số lạ', sfx='tick')
tn(c, 'LA', LA_SO, 'in', who_screen='HUONG', unknown=True, sub='Số lạ', sfx='notify')
c.beat(2.0, act={'HUONG': dict(head_rot=8, expr='sad')}, cam='HUONG')
c.beat(1.4, cam='HUONG', sfx=[(0.2, 'typing', 0.4), (1.0, 'notify', 0.6)],
       phone=lambda t, tl, u: DT.khung(DT.chat(LA_SO, [('in', 'Tôi không tiện nói qua điện thoại. Nếu chị muốn biết sự thật, hãy gặp tôi.', -9), ('in', 'Vị trí: Quán cà phê', 0.9)], tl, sub='Số lạ', unknown=True), 1.0))
c.beat(2.6, act={'HUONG': dict(head_rot=0, expr='angry', pose='lap', prop=None)}, cam=[(0, 2.2, 660, 1170), (1, 2.6, 660, 1166)])

# ===== CẢNH 2 – Minh mất kiểm soát
c = E.scene(2, 'MINH BẮT ĐẦU MẤT KIỂM SOÁT', 'Phòng trưởng phòng, buổi sáng.', 'phong',
            dict(MINH=dict(x=560, sit=True, pose='type', facing=1, expr='neutral')), mood='cang')
c.beat(2.0, cam='MINH', sfx=[(0.2, 'typing', 0.4), (1.4, 'vibrate', 0.6)])
c.beat(0.8, act={'MINH': dict(pose='phone', prop='phone')}, cam='MINH')
tn(c, 'THAO', 'Thảo ❤', 'in', who_screen='MINH', reset=True)
tn(c, 'MINH', 'Thảo ❤', 'out', who_screen='MINH', sfx='tick')
tn(c, 'THAO', 'Thảo ❤', 'in', who_screen='MINH')
c.beat(1.2, act={'MINH': dict(expr='angry', pose='wipe')}, cam='MINH', sfx=[(0.3, 'tick', 0.5)])
c.call('Thảo')
c.say('MINH', expr='angry', cam='MINH')
c.say('THAO', cam='MINH')
c.say('MINH', expr='neutral')
c.say('THAO', cam='MINH')
c.beat(0.8, act={'MINH': dict(expr='angry', lean=-6)}, cam='MINH')
c.say('MINH', expr='angry', cam=[(0, 2.3, 585, 1186), (1, 2.6, 585, 1182)])
c.say('THAO', cam='MINH')
c.hangup()
c.beat(2.2, act={'MINH': dict(pose='desk', prop=None, expr='angry', lean=0, head_rot=8)}, cam='wide', sfx=[(0.3, 'thud', 0.6)])

# ===== CẢNH 3 – gặp người lạ
c = E.scene(3, 'CUỘC GẶP VỚI NGƯỜI LẠ', 'Quán cà phê, buổi trưa.', 'cafe',
            dict(LA=dict(x=830, sit=True, facing=-1, pose='desk', expr='neutral'), HUONG=dict(x=-350, facing=1, alpha=0, expr='neutral', bag=True)),
            mood='dieu_tra')
c.beat(2.6, act={'HUONG': dict(alpha=1, x=260, u=(0.0, 0.75))}, cam='wide', sfx=[(0.1, 'steps', 0.4)])
c.beat(1.0, act={'LA': dict(pose='reach')}, cam='LA')
c.say('LA', expr='neutral', to='HUONG', act={'LA': dict(pose='desk')}, cam=('two', 'HUONG', 'LA'))
c.say('HUONG', expr='neutral')
c.beat(0.8, cam='LA')
c.say('LA', expr='neutral')
c.beat(1.0, act={'HUONG': dict(sit=True, pose='desk', u=(0, 0))}, cam='wide')
c.say('HUONG', expr='angry', cam=('two', 'HUONG', 'LA'))
c.beat(1.4, act={'LA': dict(pose='show', prop='phone')}, cam='LA', sfx=[(0.6, 'thud', 0.3)])
c.say('LA', expr='neutral', phone=lambda t, tl, u: DT.khung(D3.anh_canh('cua', tl), min(1, tl / 0.3)))
c.beat(0.9, act={'HUONG': dict(expr='shock')}, cam='HUONG', sfx=[(0.1, 'hit', 0.5)])
c.say('HUONG', expr='shock')
c.beat(1.2, act={'LA': dict(head_rot=8, pose='desk', prop=None)}, cam='LA')
c.say('LA', expr='neutral', act={'LA': dict(head_rot=0)})
c.say('HUONG', expr='angry')
c.beat(1.2, act={'LA': dict(pose='reach')}, cam=('two', 'HUONG', 'LA'), sfx=[(0.5, 'paper', 0.6)])
c.say('LA', expr='neutral', act={'LA': dict(pose='desk')})
c.beat(3.0, act={'HUONG': dict(pose='hold', expr='shock')}, cam='HUONG', phone=lambda t, tl, u: D2.ho_so(tl, k=min(1, tl / 0.4)), sfx=[(0.3, 'paper', 0.5)])

# ===== CẢNH 4 – Lan muốn chấm dứt
c = E.scene(4, 'LAN MUỐN CHẤM DỨT', 'Quán cà phê cũ của Lan và Minh, buổi chiều.', 'cafe',
            dict(LAN=dict(x=260, sit=True, pose='desk', expr='sad'), MINH=dict(x=830, sit=True, facing=-1, pose='desk', expr='neutral')), mood='buon')
c.say('LAN', expr='sad', to='MINH', cam=('two', 'LAN', 'MINH'))
c.beat(0.9, act={'MINH': dict(expr='shock')}, cam='MINH', sfx=[(0.1, 'hit', 0.4)])
c.say('MINH', expr='shock')
c.say('LAN', expr='sad')
c.say('MINH', expr='angry')
c.say('LAN', expr='sad', act={'LAN': dict(tears=0.4)})
c.beat(1.0, act={'MINH': dict(pose='reach', expr='sad')}, cam=('two', 'LAN', 'MINH'))
c.say('MINH', expr='sad')
c.beat(1.0, act={'LAN': dict(pose='chest')}, cam='LAN', sfx=[(0.1, 'whoosh', 0.3)])
c.say('LAN', expr='angry')
c.say('MINH', expr='sad')
c.beat(1.0, act={'LAN': dict(head_rot=10)}, cam='LAN')
c.say('LAN', expr='sad', act={'LAN': dict(head_rot=0, tears=0.8)})
c.beat(2.4, act={'LAN': dict(sit=False, pose='idle', x=-380, facing=-1, u=(0.15, 0.85)), 'MINH': dict(pose='desk')}, cam='wide', sfx=[(0.3, 'steps', 0.4)])
c.beat(2.2, act={'MINH': dict(head_rot=-6, look=-1, expr='sad')}, cam=[(0, 2.3, 845, 1190), (1, 2.6, 845, 1186)])

# ===== CẢNH 5 – tối hậu thư
c = E.scene(5, 'THẢO ĐƯA RA TỐI HẬU THƯ', 'Căn hộ bí mật, buổi tối.', 'canho',
            dict(THAO=dict(x=300, y=1520, sit=True, facing=1, pose='lap', expr='neutral'), MINH=dict(x=560, facing=-1, pose='idle', expr='neutral')),
            st={'tui': True}, mood='cang')
c.beat(2.0, act={'MINH': dict(facing=1, head_rot=6)}, cam='wide')
c.say('THAO', expr='smirk', to='MINH', cam=('two', 'THAO', 'MINH'))
c.beat(0.8, act={'MINH': dict(facing=-1, head_rot=0)}, cam='MINH')
c.say('MINH', expr='angry')
c.say('THAO', expr='happy')
c.say('MINH', expr='angry')
c.beat(1.2, act={'THAO': dict(sit=False, y=1560, pose='idle', x=360, u=(0, 0))}, cam='wide')
c.say('THAO', expr='angry', act={'THAO': dict(tears=0.3)}, cam=('two', 'THAO', 'MINH'))
c.beat(1.0, act={'MINH': dict(head_rot=8, expr='guilty')}, cam='MINH')
c.say('THAO', expr='angry', cam=[(0, 2.3, 375, 1062), (1, 2.6, 375, 1058)], shake=[(0.3, 0.5, 3)])
c.beat(0.8, act={'MINH': dict(head_rot=0, expr='angry')}, cam='MINH', sfx=[(0.1, 'hit', 0.6)])
c.say('MINH', expr='angry', act={'MINH': dict(lean=-8)})
c.say('THAO', expr='sad')
c.beat(2.4, act={'MINH': dict(pale=0.4, expr='angry', lean=0)}, cam=[(0, 2.3, 575, 1062), (1, 2.8, 575, 1058)], mood='soc')

# ===== CẢNH 6 – tấm ảnh cuối cùng
c = E.scene(6, 'TẤM ẢNH CUỐI CÙNG', 'Nhà Hương, đêm.', 'nha',
            dict(HUONG=dict(x=640, y=1520, sit=True, facing=1, pose='type', expr='neutral', bag=False)), mood='dieu_tra')
c.beat(2.2, cam='HUONG', phone=lambda t, tl, u: D2.may_tinh(D2.sao_ke(tl, nhan=0.3), min(1, tl / 0.3)), sfx=[(0.2, 'typing', 0.4)])
TD = E.next('KE')   # tiêu đề email: hiện trên màn hình
c.beat(2.4, cam='HUONG', sfx=[(0.3, 'notify', 0.7)], phone=lambda t, tl, u: D2.may_tinh(D3.email2(TD, 'Ẩn danh', tl, t_open=1.2), 1.0))
c.beat(3.2, cam='HUONG', phone=lambda t, tl, u: D2.may_tinh(
    f'<rect x="60" y="570" width="960" height="620" fill="#1d1d22"/><g transform="translate(540,880) scale(0.6) translate(-540,-905)">{D3.anh_canh("cua", tl)}</g>', 1.0),
    act={'HUONG': dict(expr='shock')}, sfx=[(0.6, 'hit', 0.5)])
c.beat(3.0, cam='HUONG', phone=lambda t, tl, u: D2.may_tinh(D2.sao_ke(tl, nhan=0.2 + u), 1.0), sfx=[(0.4, 'tick', 0.4)])
c.beat(1.6, act={'HUONG': dict(expr='shock', pale=0.5)}, cam=[(0, 2.3, 655, 1172), (1, 2.6, 655, 1168)])
c.beat(1.6, act={'HUONG': dict(pose='phone', prop='phone', pale=0)}, cam='HUONG', sfx=[(0.1, 'vibrate', 0.7)],
       phone=lambda t, tl, u: DT.khung(DT.goi_den('Chồng', tl).replace('>♥<', '>C<'), min(1, tl / 0.3)))
c.beat(0.8, act={'HUONG': dict(pose='wipe')}, cam='HUONG')
c.call('Chồng')
c.say('MINH', cam='HUONG')
c.say('HUONG', expr='neutral')
c.say('MINH', cam='HUONG')
c.beat(1.4, act={'HUONG': dict(head_rot=-6, look=1)}, cam='HUONG')
c.say('HUONG', expr='sad')
c.say('MINH', cam='HUONG')
c.say('HUONG', expr='sad', act={'HUONG': dict(tears=0.4)})
c.beat(1.6, cam=[(0, 2.3, 655, 1172), (1, 2.5, 655, 1170)])
c.say('HUONG', expr='sad', act={'HUONG': dict(tears=0.8)}, cam=[(0, 2.5, 655, 1172), (1, 2.8, 655, 1168)])
c.hangup()
c.beat(2.2, act={'HUONG': dict(pose='lap', prop=None, expr='sad')}, cam='HUONG', sfx=[(0.2, 'tick', 0.5)])

# ===== CẢNH 7 – cú twist cuối phần 1
c = E.scene(7, 'CÚ TWIST CUỐI PHẦN 1', 'Văn phòng công ty, sáng hôm sau.', 'phong',
            dict(MINH=dict(x=1430, facing=-1, alpha=0, expr='neutral', pose='hold')), mood='cang')
c.beat(2.4, act={'MINH': dict(alpha=1, x=560, u=(0.0, 0.7))}, cam='wide', sfx=[(0.1, 'door_open', 0.4), (0.3, 'steps', 0.4)])
c.beat(1.2, act={'MINH': dict(sit=True, pose='type', facing=1, u=(0, 0))}, cam='MINH', sfx=[(0.3, 'thud', 0.5), (0.8, 'typing', 0.4)])
GT = E.next('KE')   # tiêu đề email ban giám đốc: hiện trên màn hình
c.beat(3.0, cam='MINH', sfx=[(0.3, 'notify', 0.7)], phone=lambda t, tl, u: D2.may_tinh(D3.email2(GT, 'Ban giám đốc', tl, t_open=1.3), 1.0))
c.beat(1.6, act={'MINH': dict(expr='shock', pale=0.8)}, cam=[(0, 2.3, 585, 1186), (1, 2.8, 585, 1182)], sfx=[(0.1, 'hit', 0.9)], shake=[(0.1, 0.4, 7)], mood='soc')
c = E.scene(7, '', '', 'vp', dict(LAN=dict(x=210, sit=True, pose='phone', prop='phone', expr='sad')), mood='cang', est=0.1)
c.shots[0].pop('title', None)
c.beat(1.0, cam='LAN', sfx=[(0.1, 'notify', 0.7)])
tn(c, 'LA', LA_SO, 'in', who_screen='LAN', reset=True, unknown=True, sub='Số lạ', sfx=None)
c.beat(1.8, act={'LAN': dict(expr='shock')}, cam=[(0, 2.3, 225, 1190), (1, 2.6, 225, 1186)])
c = E.scene(7, '', '', 'cafe', dict(HUONG=dict(x=260, sit=True, pose='hold', expr='neutral', bag=False), LA=dict(x=1430, facing=-1, alpha=0, expr='neutral')),
            mood='soc', est=0.1)
c.shots[0].pop('title', None)
c.beat(2.4, act={'LA': dict(alpha=1, x=600, u=(0.0, 0.7))}, cam='wide', sfx=[(0.1, 'steps', 0.4)])
c.beat(1.2, act={'LA': dict(pose='reach')}, cam=('two', 'HUONG', 'LA'), sfx=[(0.6, 'thud', 0.5)])
c.say('LA', expr='neutral', to='HUONG', act={'LA': dict(pose='idle')}, phone=lambda t, tl, u: D3.usb(tl, k=min(1, tl / 0.5)))
c.say('HUONG', expr='shock')
c.say('LA', expr='neutral', cam=[(0, 2.4, 615, 1062), (1, 2.8, 615, 1058)])
c.beat(3.0, cam='wide', phone=lambda t, tl, u: D3.usb(tl, k=1 + 0.6 * u), sfx=[(0.3, 'whoosh', 0.3)])
qt = E.next('KE')
sh = c.say('KE', text=qt, kind='msg', cam='wide', pre=1.0, post=1.8)
sh['over'] = lambda t, tl, u, q=qt: D3.quote_card(q, tl, 99)

LINES = E.LINES


def shots(EP):
    return E.build(EP)
