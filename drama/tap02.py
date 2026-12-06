# SAU GIỜ TAN CA – Tập 02: HÓA RA TÔI KHÔNG PHẢI NGƯỜI DUY NHẤT
import math
from daodien import Ep, VOICE  # noqa
from tap02_loi import TEN, KICH
import dienthoai as DT
import dienthoai2 as D2
import dienthoai3 as D3

E = Ep(2, TEN, KICH)


def nghi(c, who, **kw):
    """Độc thoại nội tâm: phụ đề + giọng, miệng không mấp máy."""
    sh = c.say(who, **kw)
    sh['mouth'] = None
    return sh


def tn(c, voice, contact, side, **kw):
    """Tin nhắn: lời lấy nguyên văn theo đúng người gửi trong kịch bản."""
    return c.msg(voice, contact, text=E.next(voice), side=side, **kw)


ANH_NH = lambda t, tl, u: DT.khung(DT.anh('nhahang', tl, zoom=1 + 0.5 * min(1, u / 0.8), zx=0.5, zy=0.75), min(1, tl / 0.3))

# ===== CẢNH 1 – căn hộ của Lan
c = E.scene(1, 'BỨC ẢNH KHÔNG THỂ QUÊN', 'Căn hộ của Lan, 7 giờ 30 sáng.', 'canholan',
            dict(LAN=dict(x=40, y=1410, sit=True, pose='phone', prop='phone', expr='sad', head_rot=6)), st={'dem': False}, mood='buon')
c.beat(2.6, cam='LAN', phone=lambda t, tl, u: DT.khung(DT.anh('nhahang', tl), min(1, tl / 0.3)))
c.beat(2.8, cam='LAN', phone=ANH_NH, act={'LAN': dict(expr='angry', head_rot=2)})
c.beat(1.2, cam='LAN', sfx=[(0.1, 'vibrate', 0.6)], act={'LAN': dict(expr='shock')})
tn(c, 'MINH', 'Anh Minh', 'in', who_screen='LAN', reset=True)
c.beat(2.6, cam='LAN', sfx=[(0.2, 'typing', 0.5)], act={'LAN': dict(expr='sad')},
      phone=lambda t, tl, u: DT.khung(DT.chat('Anh Minh', [('in', 'Em dậy chưa? Hôm nay anh có cuộc họp, chắc không gặp em được.', -9)], tl), 1.0)
      + f'<text x="{540 - 310 + 44}" y="{905 + 480 - 26}" font-family="Montserrat" font-weight="600" font-size="28" fill="#333">{"Em hiểu rồi"[:max(0, int(11 * (tl / 1.0 if tl < 1.0 else max(0, 2.2 - tl) / 1.2)))]}|</text>')
tn(c, 'LAN', 'Anh Minh', 'out', who_screen='LAN', sfx='tick')
c.beat(1.6, cam='LAN')
tn(c, 'MINH', 'Anh Minh', 'in', who_screen='LAN')
c.beat(2.0, cam='wide', act={'LAN': dict(pose='desk', prop=None, head_rot=8, u=(0.2, 0.5))})
nghi(c, 'LAN', expr='sad', cam=[(0, 2.4, 60, 1070), (1, 2.7, 60, 1066)])

# ===== CẢNH 2 – phòng trưởng phòng
c = E.scene(2, 'CUỘC GẶP TRONG PHÒNG LÀM VIỆC', 'Phòng trưởng phòng kinh doanh, 9 giờ sáng.', 'phong',
            dict(MINH=dict(x=560, sit=True, pose='type', facing=1, expr='neutral'), LAN=dict(x=1420, facing=-1, alpha=0, expr='sad')), mood='cang')
c.beat(2.6, act={'LAN': dict(alpha=1, x=1000, u=(0.05, 0.7))}, cam='wide', sfx=[(0.1, 'door_open', 0.5), ('f0.85', 'door_slam', 0.35)])
c.say('MINH', expr='neutral', to='LAN', cam=('two', 'MINH', 'LAN'), act={'MINH': dict(pose='desk')})
c.say('LAN', expr='sad')
c.beat(1.6, act={'LAN': dict(pose='show', prop='phone', x=900, u=(0, 0.5))}, cam=('two', 'MINH', 'LAN'), sfx=[(1.0, 'thud', 0.4)])
c.say('LAN', expr='angry', phone=lambda t, tl, u: DT.khung(DT.anh('nhahang', tl), min(1, tl / 0.3)))
c.beat(1.2, act={'MINH': dict(expr='shock', head_rot=8)}, cam='MINH', sfx=[(0.1, 'hit', 0.5)])
c.say('MINH', expr='smirk', act={'MINH': dict(head_rot=0, expr='neutral')})
c.say('LAN', expr='angry', act={'LAN': dict(pose='idle', prop=None)})
c.say('MINH', expr='neutral')
c.say('LAN', expr='angry')
c.beat(0.9, act={'MINH': dict(expr='angry')}, cam='MINH')
c.say('MINH', expr='angry', act={'MINH': dict(lean=-6)})
c.beat(1.6, act={'LAN': dict(expr='sad', head_rot=10)}, cam='LAN')
c.say('LAN', expr='sad', act={'LAN': dict(head_rot=0)})
c.beat(2.0, act={'MINH': dict(sit=False, pose='idle', lean=0, u=(0, 0))}, cam='wide')
c.beat(1.4, act={'MINH': dict(x=760, u=(0, 0.9))}, cam=('two', 'MINH', 'LAN'), sfx=[(0.1, 'steps', 0.3)])
c.say('MINH', expr='sad', to='LAN')
c.say('LAN', expr='sad', act={'LAN': dict(tears=0.4)})
c.beat(1.2, act={'MINH': dict(pose='grab'), 'LAN': dict(pose='reach')}, cam=('two', 'MINH', 'LAN'))
c.say('MINH', expr='happy', cam=('two', 'MINH', 'LAN'))
c.beat(2.2, act={'LAN': dict(head_rot=10, expr='sad')}, cam=[(0, 2.3, 905, 1062), (1, 2.6, 905, 1058)])

# ===== CẢNH 3 – văn phòng kinh doanh
c = E.scene(3, 'THẢO XUẤT HIỆN', 'Văn phòng kinh doanh, 10 giờ sáng.', 'vp',
            dict(NV2=dict(x=900, sit=True, facing=-1, pose='type', expr='neutral'), THAO=dict(x=-300, facing=1, alpha=0, expr='happy'),
                 MINH=dict(x=1450, facing=-1, alpha=0), LAN=dict(x=-350, facing=1, alpha=0, expr='neutral', pose='hold')), mood='dieu_tra')
c.beat(2.6, act={'THAO': dict(alpha=1, x=520, u=(0.0, 0.8))}, cam='wide', sfx=[(0.1, 'door_open', 0.4), (0.3, 'steps', 0.4)])
c.say('NV2', expr='smirk', to='THAO', cam=('two', 'THAO', 'NV2'))
c.say('THAO', expr='happy', act={'THAO': dict(head_rot=-4)})
c.beat(2.2, act={'MINH': dict(alpha=1, x=1100, u=(0.1, 0.7)), 'THAO': dict(facing=1, head_rot=0)}, cam='wide', sfx=[(0.2, 'steps', 0.4)])
c.say('THAO', expr='happy', to='MINH', cam=('two', 'THAO', 'MINH'))
c.say('MINH', expr='happy', to='THAO')
c.say('THAO', expr='happy')
c.beat(2.6, act={'LAN': dict(alpha=1, x=180, u=(0.0, 0.75))}, cam='wide', sfx=[(0.1, 'steps', 0.35)])
c.beat(1.4, act={'LAN': dict(facing=1, head_rot=-4, expr='sad')}, cam='LAN')
c.beat(1.2, act={'MINH': dict(look=-1, head_rot=-6)}, cam='MINH')
c.beat(1.6, act={'LAN': dict(head_rot=12, facing=-1, x=-380, u=(0.15, 0.95))}, cam='wide', sfx=[(0.2, 'steps', 0.4)])
c.beat(2.4, act={'THAO': dict(expr='smirk', head_rot=-6, look=-1)}, cam=[(0, 2.3, 530, 1062), (1, 2.65, 530, 1058)])

# ===== CẢNH 4 – quán cà phê
c = E.scene(4, 'LỜI NÓI DỐI THỨ HAI', 'Quán cà phê gần công ty, 12 giờ trưa.', 'cafe',
            dict(LAN=dict(x=260, sit=True, pose='desk', expr='sad'), MINH=dict(x=830, sit=True, facing=-1, pose='desk', expr='neutral')), mood='buon')
c.say('LAN', expr='sad', to='MINH', cam=('two', 'LAN', 'MINH'))
c.say('MINH', expr='neutral')
c.say('LAN', expr='sad', act={'LAN': dict(head_rot=6)})
c.beat(1.0, act={'LAN': dict(head_rot=0, look=1)}, cam='LAN')
c.say('LAN', expr='angry')
c.beat(1.4, act={'MINH': dict(head_rot=8, expr='guilty')}, cam='MINH')
c.say('MINH', expr='sad', act={'MINH': dict(head_rot=0)})
c.say('LAN', expr='sad', act={'LAN': dict(tears=0.4)})
c.beat(1.0, act={'MINH': dict(pose='reach')}, cam=('two', 'LAN', 'MINH'))
c.say('MINH', expr='sad')
c.say('LAN', expr='sad')
c.beat(1.6, act={'MINH': dict(pose='desk')}, st={'phone_table': 'ring'}, cam=[(0, 1.7, 700, 1250), (1, 1.9, 700, 1260)], sfx=[(0.1, 'vibrate', 0.8)],
       phone=lambda t, tl, u: DT.khung(DT.goi_den('Thảo', tl), min(1, (tl - 0.5) / 0.3)))
c.beat(1.0, act={'MINH': dict(pose='reach', expr='shock')}, st={'phone_table': 'on'}, cam='MINH', sfx=[(0.3, 'thud', 0.6)])
c.say('LAN', expr='angry', act={'MINH': dict(pose='desk')})
c.say('MINH', expr='smirk')
c.beat(2.6, act={'LAN': dict(head_rot=10, expr='sad')}, cam=[(0, 2.3, 300, 1190), (1, 2.6, 300, 1186)])

# ===== CẢNH 5 – nhà Minh và Hương
GOI = 'Nhung'
c = E.scene(5, 'HƯƠNG BẮT ĐẦU NGHI NGỜ', 'Nhà Minh và Hương, buổi chiều.', 'nha',
            dict(HUONG=dict(x=640, y=1520, sit=True, facing=1, pose='phone', prop='phone', bag=False, expr='happy')), mood='dieu_tra')
c.beat(2.4, cam='HUONG', phone=lambda t, tl, u: DT.khung(DT.anh('giadinh', tl), min(1, tl / 0.3)))
c.beat(3.0, cam='HUONG', phone=lambda t, tl, u: DT.khung(D3.anh_canh('sukien', tl, zoom=1 + 0.6 * min(1, u / 0.7), zx=0.5, zy=0.8), 1.0),
       act={'HUONG': dict(expr='shock', u=(0.5, 0.6))}, sfx=[(1.6, 'hit', 0.5)])
c.beat(1.6, cam='HUONG', act={'HUONG': dict(pose='wipe', expr='neutral')}, sfx=[(0.6, 'tick', 0.4)],
       phone=lambda t, tl, u: DT.khung(DT.goi_den(GOI, tl).replace('Cuộc gọi đến', 'Đang gọi').replace('>♥<', '>N<'), 1.0))
c.call(GOI)
c.say('HUONG', expr='neutral', cam='HUONG')
c.say('NV1', cam='HUONG')
c.say('HUONG', expr='neutral')
c.say('NV1', cam='HUONG')
c.say('HUONG', expr='angry')
c.beat(1.6, cam=[(0, 2.4, 655, 1172), (1, 2.6, 655, 1170)], sfx=[(0.3, 'tick', 0.3)])
c.say('NV1', cam='HUONG')
c.beat(1.4, act={'HUONG': dict(expr='sad', head_rot=8)}, cam='HUONG')
c.say('HUONG', expr='sad')
c.hangup()
c.beat(1.0, act={'HUONG': dict(pose='lap', prop=None)}, cam='HUONG', sfx=[(0.2, 'tick', 0.4)])
nghi(c, 'HUONG', expr='angry', cam=[(0, 2.2, 660, 1170), (1, 2.6, 660, 1166)])

# ===== CẢNH 6 – nhà Minh, đêm
CH = 'Thảo ❤'
c = E.scene(6, 'CUỘC GỌI LÚC NỬA ĐÊM', 'Căn hộ của Minh, 10 giờ 30 tối.', 'nha',
            dict(MINH=dict(x=420, y=1520, sit=True, facing=1, pose='phone', prop='phone', expr='neutral'),
                 HUONG=dict(x=1430, facing=-1, alpha=0, expr='neutral', bag=False)), st={'door': 0.0}, mood='cang')
c.beat(2.0, cam='MINH', sfx=[(0.4, 'notify', 0.6)])
tn(c, 'THAO', CH, 'in', who_screen='MINH', reset=True)
c.beat(0.9, act={'MINH': dict(expr='happy')}, cam='MINH')
tn(c, 'MINH', CH, 'out', who_screen='MINH', sfx='tick')
tn(c, 'THAO', CH, 'in', who_screen='MINH')
tn(c, 'MINH', CH, 'out', who_screen='MINH', sfx='tick')
c.beat(2.2, act={'HUONG': dict(alpha=1, x=1060, u=(0.2, 0.8))}, st={'door': [(0.1, 0.25, 0, 1), (0.8, 0.95, 1, 0)]}, cam='wide',
       sfx=[(0.2, 'door_open', 0.4), (0.5, 'steps', 0.3)])
c.say('HUONG', expr='neutral', to='MINH', cam=('two', 'MINH', 'HUONG'))
c.beat(0.8, act={'MINH': dict(pose='lap', prop=None, expr='shock')}, cam='MINH', sfx=[(0.1, 'tick', 0.6)])
c.say('MINH', expr='neutral', act={'MINH': dict(expr='neutral')})
c.say('HUONG', expr='angry')
c.say('MINH', expr='angry')
c.beat(1.8, act={'HUONG': dict(head_rot=8, expr='sad')}, cam='HUONG')
c.beat(2.2, act={'HUONG': dict(x=1500, u=(0.05, 0.8))}, cam='wide', sfx=[(0.1, 'steps', 0.4), ('f0.9', 'door_slam', 0.4)])

# ===== CẢNH 7 – hành lang văn phòng (nghe lén)
c = E.scene(7, 'MỘT BIỆT DANH KHÔNG THỂ NHẦM LẪN', 'Hành lang văn phòng, sáng hôm sau.', 'hanhlang',
            dict(LAN=dict(x=-250, facing=1, pose='hold', expr='neutral')), st={'door': 0.25}, mood='dieu_tra')
c.beat(2.4, act={'LAN': dict(x=640, u=(0.0, 0.75))}, cam='wide', sfx=[(0.1, 'steps', 0.4)])
c.say('THAO', cam=[(0, 1.5, 900, 1100), (1, 1.6, 900, 1100)], act={'LAN': dict(expr='shock', head_rot=-4, u=(0.4, 0.5))})
c.say('MINH', cam='LAN')
c.say('THAO', cam=[(0, 1.6, 900, 1100), (1, 1.7, 900, 1100)])
cp = E.scene(7, '', '', 'phong', dict(MINH=dict(x=640, facing=1, expr='happy', pose='grab'), THAO=dict(x=900, facing=-1, expr='sad', pose='hug')),
             st={}, mood='dieu_tra', est=0.1)
cp.shots[0].pop('title', None)
cp.say('MINH', expr='happy', to='THAO', cam=('two', 'MINH', 'THAO'), act={'MINH': dict(lean=6)})
c = E.scene(7, '', '', 'hanhlang', dict(LAN=dict(x=640, facing=1, pose='hold', expr='shock', head_rot=-4)), st={'door': 0.25}, mood='soc', est=0.1)
c.shots[0].pop('title', None)
c.beat(1.8, act={'LAN': dict(pale=0.6, pose='chest')}, cam=[(0, 2.3, 650, 1062), (1, 2.8, 650, 1058)], sfx=[(0.1, 'hit', 0.8)], shake=[(0.1, 0.4, 6)])
c.say('THAO', cam='LAN')
c.say('MINH', cam='LAN')
c.beat(2.6, act={'LAN': dict(x=-300, facing=1, u=(0.2, 0.95))}, cam='wide', sfx=[(0.3, 'steps', 0.2)])

# ===== CẢNH 8 – nhà vệ sinh nữ
OLD = [('in', 'Em là người duy nhất anh yêu.', 0.3)]
c = E.scene(8, 'CÂU HỎI CUỐI CÙNG', 'Nhà vệ sinh nữ công ty.', 'wc',
            dict(LAN=dict(x=540, facing=1, pose='idle', expr='sad', bag=False)), mood='buon')
c.beat(2.4, act={'LAN': dict(head_rot=6)}, cam='LAN')
c.beat(1.0, act={'LAN': dict(pose='phone', prop='phone')}, cam='LAN')
tn(c, 'MINH', 'Anh Minh', 'in', who_screen='LAN', reset=True, sfx=None, pre=0.8)
c.beat(2.0, act={'LAN': dict(expr='smirk', tears=0.7)}, cam='LAN', sfx=[(0.4, 'whoosh', 0.15)])
c.beat(1.0, act={'LAN': dict(expr='shock')}, cam='LAN', sfx=[(0.1, 'vibrate', 0.6)])
tn(c, 'MINH', 'Anh Minh', 'in', who_screen='LAN')
c.beat(2.2, act={'LAN': dict(expr='sad')}, cam='LAN')
nghi(c, 'LAN', expr='sad', act={'LAN': dict(tears=1)}, cam=[(0, 2.4, 555, 1062), (1, 2.0, 555, 1080)])
c.beat(2.6, cam=[(0, 2.0, 550, 1090), (1, 1.0, 540, 1150)])
c = E.scene(8, '', '', 'wc', dict(LAN=dict(x=540, facing=1, pose='phone', prop='phone', expr='sad', tears=1)), mood='buon', est=0.1)
c.shots[0].pop('title', None)
qt = E.next('KE')
sh = c.say('KE', text=qt, kind='msg', cam='wide', pre=1.0, post=1.6)
sh['over'] = lambda t, tl, u, q=qt: D3.quote_card(q, tl, 99)

LINES = E.LINES


def shots(EP):
    return E.build(EP)
