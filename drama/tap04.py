# SAU GIỜ TAN CA – Tập 04: NGƯỜI VỢ BẮT ĐẦU PHẢN CÔNG
import math
from daodien import Ep, VOICE  # noqa
from tap04_loi import TEN, KICH
import dienthoai as DT
import dienthoai2 as D2
import dienthoai3 as D3

E = Ep(4, TEN, KICH)
VOICE = dict(VOICE, BAN='sg_female_lantrinh_vdts_48k-fhg', LA='sg_male_minhhoang_full_48k-fhg')


def tn(c, voice, contact, side, **kw):
    return c.msg(voice, contact, text=E.next(voice), side=side, **kw)


FLASH = lambda t, tl, u: f'<rect width="1080" height="1920" fill="#fff" opacity="{max(0, 1 - abs(tl - 1.2) / 0.15) * 0.75:.2f}"/>'

# ===== CẢNH 1 – bữa cơm nguội
c = E.scene(1, 'BỮA CƠM KHÔNG CÒN TIẾNG CƯỜI', 'Nhà Minh, buổi tối.', 'bep',
            dict(HUONG=dict(x=170, y=1560, sit=True, facing=1, pose='desk', expr='sad', bag=False),
                 MINH=dict(x=1450, facing=-1, alpha=0, expr='neutral')), mood='buon')
c.beat(2.4, act={'HUONG': dict(head_rot=8)}, cam=[(0, 1.6, 420, 1250), (1, 1.75, 420, 1255)])
c.beat(2.6, act={'MINH': dict(alpha=1, x=1000, u=(0.05, 0.75))}, cam='wide', sfx=[(0.1, 'door_open', 0.4), (0.4, 'steps', 0.4)])
c.say('MINH', expr='neutral', to='HUONG', cam=('two', 'HUONG', 'MINH'))
c.say('HUONG', expr='neutral', act={'HUONG': dict(head_rot=0)})
c.beat(1.2, act={'MINH': dict(x=910, sit=True, pose='desk', u=(0, 0.5))}, cam='wide', sfx=[(0.5, 'thud', 0.3)])
c.say('MINH', expr='neutral')
c.beat(1.0, act={'HUONG': dict(look=1)}, cam='HUONG')
c.say('HUONG', expr='neutral')
c.say('MINH', expr='smirk')
c.say('HUONG', expr='angry')
c.beat(0.9, act={'MINH': dict(pose='reach', expr='angry')}, cam='MINH', sfx=[(0.3, 'glass', 0.5)])
c.say('MINH', expr='angry', act={'MINH': dict(pose='desk')})
c.beat(1.4, act={'HUONG': dict(head_rot=4)}, cam='HUONG')
c.say('HUONG', expr='neutral', cam=[(0, 2.3, 190, 1180), (1, 2.6, 190, 1176)])
c.say('MINH', expr='neutral', cam=[(0, 2.4, 925, 1180), (1, 2.7, 925, 1176)])
c.beat(1.2, act={'HUONG': dict(head_rot=10, expr='neutral')}, cam='HUONG')
c.beat(2.6, act={'HUONG': dict(head_rot=0, look=1, expr='angry')}, cam=[(0, 2.3, 190, 1180), (1, 2.8, 190, 1176)], sfx=[(0.4, 'tick', 0.3)])

# ===== CẢNH 2 – trung tâm thương mại
c = E.scene(2, 'MỘT CUỘC GẶP BẤT NGỜ', 'Trung tâm thương mại, buổi chiều.', 'ttm',
            dict(MINH=dict(x=760, facing=1, pose='show', expr='happy'), THAO=dict(x=980, facing=-1, expr='happy'),
                 HUONG=dict(x=-320, facing=1, alpha=0, expr='happy', pose='hold'), BAN=dict(x=-420, facing=1, alpha=0, expr='happy', pose='hold')),
            mood='dieu_tra')
c.say('MINH', expr='happy', to='THAO', cam=('two', 'MINH', 'THAO'))
c.say('THAO', expr='happy', act={'THAO': dict(pose='reach')})
c.say('MINH', expr='happy')
c.beat(1.4, act={'THAO': dict(pose='hug', x=880, u=(0, 0.5)), 'MINH': dict(pose='idle')}, cam=('two', 'MINH', 'THAO'))
c.beat(2.6, act={'HUONG': dict(alpha=1, x=180, u=(0.0, 0.75)), 'BAN': dict(alpha=1, x=20, u=(0.05, 0.8))}, cam='wide', sfx=[(0.2, 'steps', 0.4)])
c.beat(1.4, act={'HUONG': dict(expr='shock', pale=0.6, pose='idle')}, cam='HUONG', sfx=[(0.1, 'hit', 0.8)], shake=[(0.1, 0.4, 6)], mood='soc')
c.say('BAN', expr='neutral', to='HUONG', cam=('two', 'BAN', 'HUONG'))
c.beat(1.4, act={'HUONG': dict(head_rot=4)}, cam='HUONG')
c.beat(2.0, act={'HUONG': dict(pose='phone', prop='phone', pale=0.2, expr='angry')}, cam='HUONG', over=FLASH, sfx=[(1.2, 'tick', 0.9)],
       phone=lambda t, tl, u: DT.khung(D3.anh_canh('ttm', tl), min(1, max(0, tl - 1.1) / 0.3)))
c.beat(0.9, act={'MINH': dict(facing=-1, head_rot=-6)}, cam='MINH', sfx=[(0.1, 'whoosh', 0.3)])
c.beat(2.0, act={'HUONG': dict(x=-420, facing=-1, pose='idle', prop=None, u=(0, 0.6)), 'BAN': dict(x=-520, facing=-1, u=(0.1, 0.7))}, cam='wide', sfx=[(0.1, 'steps', 0.4)])
c.beat(1.6, act={'MINH': dict(head_rot=0, expr='neutral')}, cam=('two', 'MINH', 'THAO'))

# ===== CẢNH 3 – Hương đối chất
c = E.scene(3, 'HƯƠNG ĐỐI CHẤT VỚI MINH', 'Nhà riêng, buổi tối.', 'nha',
            dict(HUONG=dict(x=640, y=1520, sit=True, facing=1, pose='lap', expr='angry', bag=False), MINH=dict(x=1430, facing=-1, alpha=0, expr='neutral')),
            mood='cang')
c.beat(2.4, act={'MINH': dict(alpha=1, x=1040, u=(0.1, 0.7))}, st={'door': [(0.05, 0.2, 0, 1), (0.8, 0.95, 1, 0)]}, cam='wide',
       sfx=[(0.1, 'door_open', 0.4), (0.4, 'steps', 0.3)])
c.beat(1.4, act={'HUONG': dict(pose='show', prop='phone')}, cam=('two', 'HUONG', 'MINH'), sfx=[(0.5, 'thud', 0.4)])
c.say('HUONG', expr='angry', to='MINH', phone=lambda t, tl, u: DT.khung(D3.anh_canh('ttm', tl), min(1, tl / 0.3)))
c.beat(1.2, act={'MINH': dict(expr='shock', pale=0.5)}, cam='MINH', phone=lambda t, tl, u: DT.khung(D3.anh_canh('ttm', tl, zoom=1.4, zx=0.5, zy=0.75), 1.0),
       sfx=[(0.1, 'hit', 0.6)])
c.say('MINH', expr='angry', act={'MINH': dict(pale=0)})
c.say('HUONG', expr='angry', act={'HUONG': dict(pose='lap', prop=None)})
c.say('MINH', expr='neutral')
c.beat(1.0, act={'HUONG': dict(expr='smirk')}, cam='HUONG', sfx=[(0.2, 'whoosh', 0.15)])
c.say('HUONG', expr='smirk')
c.say('MINH', expr='angry', act={'MINH': dict(lean=-6)})
c.say('HUONG', expr='angry', act={'HUONG': dict(sit=False, y=1560, pose='idle', u=(0, 0))}, shake=[(0.3, 0.5, 3)])
c.beat(1.6, act={'MINH': dict(head_rot=8, expr='guilty', lean=0)}, cam='MINH')
c.say('HUONG', expr='sad', act={'HUONG': dict(tears=0.5)}, cam=[(0, 2.4, 655, 1062), (1, 2.7, 655, 1058)])
c.beat(2.4, act={'HUONG': dict(x=1500, pose='hold', prop='phone', u=(0.1, 0.8))}, cam='wide', sfx=[(0.2, 'steps', 0.4), ('f0.9', 'door_slam', 0.6)])

# ===== CẢNH 4 – nhà vệ sinh nữ
c = E.scene(4, 'LAN VÀ THẢO ĐỐI MẶT', 'Nhà vệ sinh nữ công ty, buổi trưa.', 'wc',
            dict(LAN=dict(x=420, facing=1, pose='wipe', expr='sad', bag=False), THAO=dict(x=1430, facing=-1, alpha=0, expr='smirk', bag=False)),
            mood='cang')
c.beat(2.2, cam='LAN', sfx=[(0.2, 'glass', 0.2)])
c.beat(2.4, act={'THAO': dict(alpha=1, x=880, u=(0.05, 0.7))}, cam='wide', sfx=[(0.1, 'door_open', 0.4), (0.3, 'steps', 0.3)])
c.say('THAO', expr='smirk', to='LAN', cam=('two', 'LAN', 'THAO'))
c.say('LAN', expr='angry', act={'LAN': dict(lock_face=True, facing=1)}, cam='LAN')
c.say('THAO', expr='happy')
c.beat(0.9, act={'LAN': dict(facing=-1, lock_face=False, pose='idle', expr='angry', u=(0, 0.1))}, cam='LAN', sfx=[(0, 'whoosh', 0.3)])
c.say('LAN', expr='angry', to='THAO', cam=('two', 'LAN', 'THAO'))
c.beat(0.9, act={'THAO': dict(expr='shock')}, cam='THAO')
c.say('THAO', expr='shock')
c.say('LAN', expr='angry')
c.beat(1.4, act={'THAO': dict(expr='smirk', head_rot=-6)}, cam='THAO')
c.say('THAO', expr='smirk')
c.beat(0.8, act={'LAN': dict(look=1)}, cam='LAN')
c.say('LAN', expr='angry', shake=[(0.2, 0.4, 3)])
c.beat(1.6, act={'THAO': dict(head_rot=10, pose='wipe')}, cam='THAO')
c.beat(2.2, act={'THAO': dict(x=1500, pose='idle', u=(0.05, 0.7))}, cam='wide', sfx=[(0.1, 'steps', 0.4), ('f0.85', 'door_slam', 0.4)])
c.beat(2.4, act={'LAN': dict(facing=1, head_rot=8, expr='sad')}, cam=[(0, 2.3, 435, 1062), (1, 2.6, 435, 1058)])

# ===== CẢNH 5 – Hương tìm đến Thảo
c = E.scene(5, 'HƯƠNG TÌM ĐẾN THẢO', 'Quán cà phê gần công ty, buổi chiều.', 'cafe',
            dict(HUONG=dict(x=260, sit=True, pose='desk', expr='neutral', bag=False), THAO=dict(x=1430, facing=-1, alpha=0, expr='neutral')),
            mood='cang')
c.beat(2.4, act={'HUONG': dict(head_rot=4)}, cam='HUONG', sfx=[(0.3, 'glass', 0.2)])
c.beat(2.4, act={'THAO': dict(alpha=1, x=900, u=(0.05, 0.75))}, cam='wide', sfx=[(0.1, 'steps', 0.4)])
c.beat(0.9, act={'THAO': dict(expr='shock')}, cam='THAO')
c.say('THAO', expr='shock', to='HUONG', cam=('two', 'HUONG', 'THAO'))
c.say('HUONG', expr='neutral')
c.beat(1.0, act={'THAO': dict(x=830, sit=True, pose='desk', u=(0, 0.5))}, cam='wide')
c.say('HUONG', expr='neutral', cam=('two', 'HUONG', 'THAO'))
c.say('THAO', expr='guilty')
c.say('HUONG', expr='smirk')
c.beat(1.2, act={'THAO': dict(head_rot=12, expr='guilty')}, cam='THAO')
c.say('THAO', expr='sad')
c.say('HUONG', expr='angry', act={'HUONG': dict(lean=6)})
c.beat(0.8, act={'THAO': dict(head_rot=0, look=-1)}, cam='THAO')
c.say('THAO', expr='neutral')
c.beat(1.0, act={'HUONG': dict(expr='smirk', lean=0)}, cam='HUONG', sfx=[(0.2, 'whoosh', 0.15)])
c.say('HUONG', expr='smirk')
c.beat(1.4, act={'THAO': dict(head_rot=10, expr='guilty')}, cam='THAO')
c.say('HUONG', expr='angry', cam=[(0, 2.3, 280, 1190), (1, 2.6, 280, 1186)])
c.beat(2.4, act={'HUONG': dict(sit=False, pose='idle', x=-380, facing=-1, u=(0.15, 0.85))}, cam='wide', sfx=[(0.3, 'steps', 0.4)])
c.beat(2.0, act={'THAO': dict(expr='angry', head_rot=0)}, cam=[(0, 2.3, 845, 1190), (1, 2.6, 845, 1186)])

# ===== CẢNH 6 – thư mục bằng chứng
LA_SO = '+84 9•• ••• 772'
c = E.scene(6, 'NGƯỜI VỢ KHÔNG CÒN IM LẶNG', 'Nhà riêng, đêm.', 'nha',
            dict(HUONG=dict(x=640, y=1520, sit=True, facing=1, pose='type', expr='angry', bag=False)), mood='dieu_tra')
c.beat(2.4, cam='HUONG', sfx=[(0.2, 'typing', 0.5)], phone=lambda t, tl, u: D2.may_tinh(D3.thu_muc(tl, 0), min(1, tl / 0.3)))
TEN_TM = E.next('KE')   # tên thư mục: hiện trên màn hình
c.beat(3.4, cam='HUONG', sfx=[(0.4, 'tick', 0.4), (1.0, 'tick', 0.4), (1.6, 'tick', 0.4), (2.2, 'tick', 0.4)],
       phone=lambda t, tl, u: D2.may_tinh(D3.thu_muc(tl, int(u * 7)), 1.0)
       + f'<rect x="300" y="1300" width="480" height="90" rx="20" fill="#000" opacity="0.7"/><text x="540" y="1362" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="48" fill="#FFD400">{TEN_TM}</text>')
c.beat(1.2, act={'HUONG': dict(pose='phone', prop='phone', expr='shock')}, cam='HUONG', sfx=[(0.1, 'vibrate', 0.7)])
tn(c, 'LA', LA_SO, 'in', who_screen='HUONG', reset=True, unknown=True, sub='Số lạ', sfx=None)
c.beat(1.4, act={'HUONG': dict(expr='angry')}, cam='HUONG', sfx=[(0.3, 'typing', 0.4)])
tn(c, 'HUONG', LA_SO, 'out', who_screen='HUONG', unknown=True, sub='Số lạ', sfx='tick')
tn(c, 'LA', LA_SO, 'in', who_screen='HUONG', unknown=True, sub='Số lạ', sfx='notify')
c.beat(2.6, act={'HUONG': dict(expr='shock', pale=0.4)}, cam=[(0, 2.3, 655, 1172), (1, 2.8, 655, 1168)], mood='soc', sfx=[(0.2, 'hit', 0.6)])

LINES = E.LINES


def shots(EP):
    return E.build(EP)
