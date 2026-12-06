# SAU GIỜ TAN CA – Tập 08: MỘT CUỘC CHIẾN KHÔNG AI MUỐN THUA
import math
from daodien import Ep, VOICE  # noqa
from tap08_loi import TEN, KICH
import dienthoai as DT
import dienthoai2 as D2

E = Ep(8, TEN, KICH)

# ===== CẢNH 1 – tin đồn (khu pantry/máy pha cà phê)
c = E.scene(1, 'TIN ĐỒN TRONG VĂN PHÒNG', 'Văn phòng công ty, sáng.', 'mayin',
            dict(NV1=dict(x=180, facing=1, expr='smirk', pose='cup'), NV2=dict(x=470, facing=-1, expr='neutral', pose='cup'),
                 LAN=dict(x=1450, facing=-1, alpha=0, expr='neutral')), mood='dieu_tra')
c.say('NV1', expr='smirk', to='NV2', cam=('two', 'NV1', 'NV2'), act={'NV1': dict(lean=6)})
c.say('NV2', expr='shock')
c.say('NV1', expr='smirk')
c.beat(2.2, act={'LAN': dict(alpha=1, x=760, u=(0.05, 0.7)), 'NV1': dict(expr='shock', lean=0, u=(0.55, 0.65)), 'NV2': dict(expr='guilty', u=(0.55, 0.65))},
       cam='wide', sfx=[(0.1, 'steps', 0.4)])
c.beat(1.6, act={'NV1': dict(head_rot=8), 'NV2': dict(head_rot=8)}, cam=('two', 'NV1', 'NV2'))
c.beat(1.6, act={'LAN': dict(expr='sad', head_rot=6)}, cam='LAN')

# chuyển sang bàn làm việc
c = E.scene(1, 'TIN ĐỒN TRONG VĂN PHÒNG', '', 'vp',
            dict(LAN=dict(x=210, sit=True, pose='type', expr='sad', head_rot=6), THAO=dict(x=1350, facing=-1, alpha=0, expr='neutral', bag=False)),
            mood='cang', est=0.1)
c.shots[0].pop('title', None)
c.beat(2.4, cam='LAN', sfx=[(0.1, 'typing', 0.4)])
c.beat(2.4, act={'THAO': dict(alpha=1, x=900, u=(0.0, 0.7))}, cam='wide', sfx=[(0.1, 'steps', 0.4)])
c.beat(1.6, act={'THAO': dict(head_rot=-6, expr='neutral'), 'LAN': dict(look=1)}, cam=('two', 'LAN', 'THAO'))
c.beat(2.4, act={'THAO': dict(sit=True, pose='type', u=(0, 0)), 'LAN': dict(head_rot=8, look=0)}, cam=[(0, 1.1, 560, 1180), (1, 1.2, 560, 1190)])

# ===== CẢNH 2 – khu máy in
c = E.scene(2, 'CUỘC TRANH CÃI TRƯỚC MẶT ĐỒNG NGHIỆP', 'Khu vực máy in.', 'mayin',
            dict(LAN=dict(x=760, facing=1, expr='neutral', pose='show'), THAO=dict(x=-300, facing=1, alpha=0, expr='angry', bag=False),
                 NV1=dict(x=-150, facing=1, expr='neutral', alpha=0), NV2=dict(x=-60, facing=1, alpha=0)), mood='cang')
c.beat(2.2, act={'THAO': dict(alpha=1, x=440, u=(0.0, 0.75))}, cam='wide', sfx=[(0.1, 'steps', 0.4)])
c.say('THAO', expr='angry', to='LAN', cam=('two', 'THAO', 'LAN'))
c.say('LAN', expr='neutral', act={'LAN': dict(facing=1, lock_face=True)}, cam='LAN')
c.say('THAO', expr='smirk')
c.beat(0.8, act={'LAN': dict(facing=-1, lock_face=False, pose='idle', expr='angry', u=(0, 0.1))}, cam='LAN', sfx=[(0, 'whoosh', 0.3)])
c.say('LAN', expr='angry', to='THAO')
c.say('THAO', expr='angry')
c.say('LAN', expr='angry')
c.beat(0.9, act={'THAO': dict(expr='smirk')}, cam='THAO')
c.say('THAO', expr='smirk')
c.beat(0.8, act={'LAN': dict(expr='angry', tears=0.3)}, cam='LAN')
c.say('LAN', expr='angry', shake=[(0.2, 0.5, 4)])
c.beat(2.2, act={'NV1': dict(alpha=1, x=60, u=(0, 0.3)), 'NV2': dict(alpha=1, x=180, u=(0, 0.3))}, cam=[(0, 1.4, 160, 1120), (1, 1.5, 160, 1110)])
c.beat(1.4, act={'NV1': dict(expr='shock'), 'NV2': dict(expr='shock'), 'THAO': dict(x=560, u=(0.1, 0.6))}, cam=('two', 'THAO', 'LAN'))
c.say('THAO', expr='smirk', act={'THAO': dict(lean=-6)})
c.beat(2.2, act={'LAN': dict(expr='shock', pale=0.4)}, cam=[(0, 2.3, 770, 1060), (1, 2.6, 770, 1056)])

# ===== CẢNH 3 – phòng trưởng phòng
c = E.scene(3, 'MINH DỌN DẸP HẬU QUẢ', 'Phòng trưởng phòng.', 'phong',
            dict(MINH=dict(x=560, sit=True, pose='desk', facing=1, expr='angry'), LAN=dict(x=900, facing=-1, expr='neutral'),
                 THAO=dict(x=1110, facing=-1, expr='neutral', bag=False)), mood='cang')
c.say('MINH', expr='angry', cam=('two', 'MINH', 'LAN'))
c.beat(1.0, act={'LAN': dict(look=1)}, cam='LAN')
c.say('LAN', expr='angry', to='MINH')
c.beat(0.8, act={'MINH': dict(expr='angry', head_rot=-4)}, cam='MINH')
c.say('MINH', expr='angry')
c.beat(0.9, act={'THAO': dict(expr='happy')}, cam='THAO')
c.say('THAO', expr='smirk', to='MINH')
c.beat(0.7, act={'MINH': dict(pose='reach', u=(0.3, 0.45))}, cam='MINH', sfx=[(0.32, 'hit', 1.0)], shake=[(0.3, 0.55, 10)])
c.say('MINH', expr='angry', act={'MINH': dict(pose='desk')}, sfx=[(0.0, 'whoosh', 0.2)])
c.beat(1.4, act={'MINH': dict(head_rot=4)}, cam=('two', 'LAN', 'THAO'))
c.say('MINH', expr='angry', cam=('two', 'MINH', 'LAN'))
c.beat(1.4, act={'LAN': dict(expr='sad', tears=0.4)}, cam='LAN')
c.say('LAN', expr='sad', to='MINH')
c.beat(2.6, act={'MINH': dict(head_rot=10, expr='guilty')}, cam=[(0, 2.3, 585, 1186), (1, 2.6, 585, 1183)])

# ===== CẢNH 4 – phòng giám đốc
c = E.scene(4, 'HƯƠNG TÌM ĐẾN GIÁM ĐỐC', 'Phòng giám đốc.', 'phong',
            dict(TUAN=dict(x=560, sit=True, pose='desk', facing=1, expr='neutral'), HUONG=dict(x=1000, sit=True, facing=-1, pose='lap', expr='neutral', bag=False)),
            st={'gd': True}, mood='dieu_tra')
c.say('TUAN', expr='neutral', to='HUONG', cam=('two', 'TUAN', 'HUONG'))
c.say('HUONG', expr='neutral')
c.beat(1.6, act={'HUONG': dict(pose='show')}, cam=('two', 'TUAN', 'HUONG'), st={'hoso': True}, sfx=[(0.8, 'paper', 0.6)])
c.say('HUONG', expr='angry', act={'HUONG': dict(pose='lap')})
c.beat(2.0, act={'TUAN': dict(pose='hold', head_rot=8)}, cam='TUAN', sfx=[(0.3, 'paper', 0.5)])
c.say('TUAN', expr='neutral', act={'TUAN': dict(head_rot=0, pose='desk')})
c.say('HUONG', expr='angry')
c.beat(1.0, act={'TUAN': dict(head_rot=10)}, cam='TUAN')
c.beat(1.4, act={'TUAN': dict(head_rot=0)}, cam=('two', 'TUAN', 'HUONG'))

# ===== CẢNH 5 – phòng giám đốc, chiều muộn
c = E.scene(5, 'TẬP HỒ SƠ TRÊN BÀN', 'Phòng giám đốc, chiều muộn.', 'phong',
            dict(TUAN=dict(x=560, sit=True, pose='wipe', prop='phone', facing=1, expr='neutral'), MINH=dict(x=1430, facing=-1, alpha=0, expr='neutral')),
            st={'gd': True, 'chieu': True, 'hoso': True}, mood='cang')
c.say('TUAN', expr='neutral')
c.beat(2.0, act={'TUAN': dict(pose='hold', prop=None, head_rot=8)}, cam='TUAN', sfx=[(0.3, 'paper', 0.5)])
c.beat(2.2, cam='TUAN', phone=lambda t, tl, u: D2.may_tinh(D2.sao_ke(tl, nhan=u), min(1, tl / 0.3)))
c.beat(1.0, act={'TUAN': dict(pose='wipe', prop='phone', head_rot=0, expr='angry')}, cam='TUAN')
c.say('TUAN', expr='angry')
c.beat(2.6, act={'TUAN': dict(pose='desk', prop=None), 'MINH': dict(alpha=1, x=980, u=(0.15, 0.75))}, cam='wide',
       sfx=[(0.3, 'door_open', 0.4), (0.6, 'steps', 0.4)], trans='flash')
c.beat(1.2, act={'MINH': dict(expr='neutral', look=-1)}, cam='MINH')
c.beat(1.0, act={'TUAN': dict(pose='reach')}, cam=('two', 'TUAN', 'MINH'), sfx=[(0.3, 'paper', 0.6)])
c.say('TUAN', expr='angry', to='MINH', act={'TUAN': dict(pose='desk')})
c.beat(1.2, act={'MINH': dict(head_rot=12)}, cam='MINH')
c.beat(1.6, act={'MINH': dict(expr='shock', pale=1, u=(0.1, 0.5))}, cam=[(0, 2.3, 1000, 1060), (1, 2.7, 1000, 1056)], sfx=[(0.1, 'hit', 0.9)], shake=[(0.1, 0.4, 7)], mood='soc')
c.beat(3.6, cam='MINH', phone=lambda t, tl, u: D2.ho_so(tl, k=min(1, tl / 0.4)), sfx=[(0.2, 'hit', 0.6)])

E.hook = dict(act={'MINH': dict(expr='angry')}, line='017', l1='CÃI NHAU TRƯỚC CẢ PHÒNG', l2a='…còn người vợ đã đi gặp', l2b='GIÁM ĐỐC')
LINES = E.LINES


def shots(EP):
    return E.build(EP)
