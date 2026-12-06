# TỔNG TÀI GIẢ NGHÈO – Tập 02: HỒ SƠ BIẾN MẤT
from daodien import Ep, VOICE, BASE, face  # noqa
from tt02_loi import TEN, KICH
import dienthoai2 as D2
import tt_mh as M

E = Ep(2, TEN, KICH, tag='tt02')
E.series = 'TỔNG TÀI GIẢ NGHÈO'
E.slot = 'Tổng tài giả nghèo · 10:00 và 19:00 mỗi ngày'
E.end_text = 'HẾT TẬP 2.'
VOICE = {'KHAI': 'hn_male_phuthang_stor80dt_48k-fhg', 'NGOC': 'hn_female_ngochuyen_full_24k-st', 'VY': 'sg_female_thaotrinh_full_48k-fhg',
         'HUNG': 'sg_male_chidat_ebook_48k-phg', 'DAT': 'sg_male_trungkien_vdts_48k-fhg', 'NV1': 'hn_male_manhdung_news_48k-fhg',
         'NV2': 'hue_female_huonggiang_full_48k-fhg'}
VET = 0.45   # vết cà phê mờ trên áo Khải (từ Tập 1)


def push(x, y, z0=2.3, z1=2.75):
    return [(0, z0, x, y), (1, z1, x, y - 6)]


def nghi(c, who, **kw):
    sh = c.say(who, **kw)
    sh['mouth'] = None
    return sh


def vao(c, name, **kw):
    c.state[name] = dict(BASE, name=name, **kw)


PH = {'ten': 'TP. HÙNG', 'bien': 'TRƯỞNG PHÒNG', 'tu': True}

# ===== CẢNH 1 – tập hồ sơ (phòng trưởng phòng, sáng)
c = E.scene(1, 'TẬP HỒ SƠ', 'Phòng trưởng phòng, sáng hôm sau.', 'phong',
            dict(HUNG=dict(x=560, sit=True, facing=1, pose='desk', prop='hoso', expr='smirk'),
                 KHAI=dict(x=1560, facing=-1, pose='idle', expr='neutral', stain=VET, bag=False)),
            st=dict(PH), mood='mo', wide=(1.05, 640, 1150))
c.beat(2.2, act={'KHAI': dict(x=900, u=(0.0, 0.85))}, cam=[(0, 1.05, 760, 1150), (1, 1.15, 720, 1130)], sfx=[(0.1, 'door_open', 0.4), (0.3, 'steps', 0.4)])
c.say('HUNG', expr='smirk', to='KHAI', act={'HUNG': dict(pose='show')}, cam=('two', 'HUNG', 'KHAI'))
c.say('KHAI', expr='neutral', cam='KHAI')
fx, fy = face(c.state['HUNG'])
c.say('HUNG', expr='angry', act={'HUNG': dict(pose='desk')}, cam=[(0, 2.2, fx, fy + 10), (1, 2.7, fx, fy)])
c.beat(1.0, act={'HUNG': dict(prop=None, pose='reach'), 'KHAI': dict(pose='chest', prop='hoso')}, cam=('two', 'HUNG', 'KHAI'), sfx=[(0.3, 'paper', 0.6)])
c.say('KHAI', expr='neutral', act={'HUNG': dict(pose='desk')}, cam='KHAI')
c.say('HUNG', expr='smirk', cam='HUNG')
# Hùng ra ngoài; Khải cất hồ sơ vào tủ số 3 rồi đi
c.beat(2.4, act={'HUNG': dict(sit=False, x=-480, u=(0.15, 0.95)), 'KHAI': dict(x=1180, facing=1, u=(0.2, 0.7))}, cam='wide', sfx=[(0.2, 'steps', 0.4), (1.6, 'door_open', 0.3)])
c.beat(1.8, act={'KHAI': dict(pose='reach', u=(0.0, 0.25))}, st={'tu_mo': [(0.1, 0.35, 0.0, 1.0), (0.7, 0.95, 1.0, 0.0)]},
       cam=[(0, 1.7, 1180, 1050), (1, 1.8, 1180, 1050)], sfx=[(0.2, 'thud', 0.3), (1.4, 'thud', 0.4)])
c.state['KHAI']['prop'] = None
c.shots[-1]['keys'].append((0.5, 0.5, 'KHAI', dict(prop=None)))
c.beat(1.8, act={'KHAI': dict(pose='idle', x=1600, facing=1, u=(0.15, 0.9))}, cam='wide', sfx=[(0.2, 'steps', 0.4)],
       over=lambda t, tl, u: M.hook(tl, 1.8, '09:09', 'Khải rời phòng'))
# Hùng quay lại cùng Vy, chuyển hồ sơ sang ngăn bàn
vao(c, 'HUNG', x=-480, facing=1, alpha=1, expr='smirk', pose='idle')
vao(c, 'VY', x=-620, facing=1, alpha=1, expr='neutral', pose='idle', bag=True)
c.beat(2.6, act={'HUNG': dict(x=1180, u=(0.0, 0.8)), 'VY': dict(x=380, u=(0.1, 0.8))}, cam='wide', sfx=[(0.1, 'door_open', 0.4), (0.3, 'steps', 0.4)],
       over=lambda t, tl, u: M.hook(tl, 2.6, '09:12', 'Hùng quay lại'))
c.beat(1.6, act={'HUNG': dict(pose='reach', prop='hoso', u=(0.3, 0.6))}, st={'tu_mo': [(0.1, 0.35, 0.0, 1.0), (0.7, 0.95, 1.0, 0.0)]},
       cam=[(0, 1.7, 1180, 1050), (1, 1.85, 1180, 1040)], sfx=[(0.2, 'thud', 0.3)])
c.beat(2.0, act={'HUNG': dict(x=620, facing=-1, pose='hold', u=(0.0, 0.6))}, cam='wide', sfx=[(0.1, 'steps', 0.3)])
c.beat(1.6, act={'HUNG': dict(pose='reach', prop=None, u=(0.3, 0.55))}, st={'ngan': [(0.0, 0.3, 0.0, 1.0), (0.6, 0.9, 1.0, 0.0)]},
       cam=[(0, 2.0, 640, 1380), (1, 2.2, 640, 1380)], sfx=[(0.2, 'paper', 0.5), (0.85, 'thud', 0.6)])
c.say('VY', expr='shock', to='HUNG', act={'HUNG': dict(pose='idle')}, cam=('two', 'VY', 'HUNG'))
c.say('HUNG', expr='smirk', to='VY', cam='HUNG')
c.say('VY', expr='neutral', cam='VY')
fx, fy = face(c.state['HUNG'])
c.say('HUNG', expr='smirk', cam=[(0, 2.2, fx, fy + 10), (1, 2.8, fx, fy)])
c.say('VY', expr='smirk', act={'VY': dict(head_rot=-8)}, cam=('two', 'VY', 'HUNG'), mood='dieu_tra')

# ===== CẢNH 2 – hồ sơ biến mất (phòng kinh doanh, trưa)
c = E.scene(2, 'HỒ SƠ BIẾN MẤT', 'Phòng kinh doanh, buổi trưa.', 'vp',
            dict(NV1=dict(x=230, sit=True, facing=1, pose='type', expr='neutral'),
                 NV2=dict(x=880, sit=True, facing=-1, pose='type', expr='neutral'),
                 HUNG=dict(x=560, facing=1, pose='hips', expr='angry'),
                 VY=dict(x=740, facing=-1, pose='idle', expr='smirk', bag=False),
                 KHAI=dict(x=1600, facing=-1, pose='idle', expr='neutral', stain=VET, bag=False)),
            st={'bien': 'PHÒNG KINH DOANH'}, mood='cang', wide=(1.05, 640, 1150))
fx, fy = face(c.state['HUNG'])
c.say('HUNG', expr='angry', act={'HUNG': dict(pose='show')}, cam=[(0, 1.6, fx, fy + 120), (1, 2.3, fx, fy + 20)], shake=[(0.2, 0.6, 4)])
c.beat(1.8, act={'KHAI': dict(x=1150, u=(0.0, 0.8))}, cam='wide', sfx=[(0.1, 'steps', 0.4)])
c.say('KHAI', expr='neutral', to='HUNG', cam='KHAI')
c.say('HUNG', expr='angry', to='KHAI', act={'HUNG': dict(pose='show', lean=4)}, cam='HUNG', trans='punch', shake=[(0.1, 0.5, 6)])
c.say('KHAI', expr='neutral', cam='KHAI')
c.say('HUNG', expr='angry', act={'HUNG': dict(pose='hips', lean=0)}, cam=('two', 'HUNG', 'KHAI'))
c.say('NV1', expr='shock', to='NV2', cam='NV1')
c.say('NV2', expr='sad', to='NV1', cam='NV2')
c.say('VY', expr='smirk', to='KHAI', cam='VY')
fx, fy = face(c.state['KHAI'])
c.say('KHAI', expr='neutral', act={'KHAI': dict(pose='show')}, cam=[(0, 2.2, fx, fy + 10), (1, 2.6, fx, fy)])
c.say('HUNG', expr='angry', act={'KHAI': dict(pose='idle')}, cam='HUNG')
c.beat(0.9, act={'KHAI': dict(head_rot=-6, expr='smirk')}, cam='KHAI', sfx=[(0.1, 'tick', 0.4)])
c.say('KHAI', expr='smirk', cam=[(0, 2.3, fx, fy + 10), (1, 3.0, fx, fy)], mood='dieu_tra')
c.beat(0.8, act={'HUNG': dict(expr='shock', pale=0.4)}, cam='HUNG', sfx=[(0.05, 'hit', 0.5)])
c.say('HUNG', expr='angry', act={'HUNG': dict(pale=0, pose='show', lean=6)}, cam='HUNG', trans='punch', mood='cang')
vao(c, 'NGOC', x=-420, facing=1, alpha=1, expr='neutral', pose='idle')
c.beat(1.6, act={'NGOC': dict(x=60, u=(0.0, 0.8)), 'HUNG': dict(lean=0)}, cam='wide', sfx=[(0.1, 'steps', 0.4)])
c.say('NGOC', expr='guilty', to='HUNG', cam=('two', 'NGOC', 'HUNG'))
c.say('HUNG', expr='angry', to='NGOC', cam='HUNG')
c.beat(1.4, act={'NGOC': dict(expr='sad', head_rot=8), 'KHAI': dict(head_rot=6, look=-1)}, cam=('two', 'NGOC', 'KHAI'))

# ===== CẢNH 3 – ngăn bàn hé mở (phòng trưởng phòng, đầu giờ chiều)
c = E.scene(3, 'NGĂN BÀN HÉ MỞ', 'Phòng trưởng phòng, đầu giờ chiều.', 'phong',
            dict(NGOC=dict(x=1560, facing=-1, pose='hold', prop='tra', expr='neutral')),
            st=dict(PH, ngan=0.35), mood='dieu_tra', wide=(1.05, 640, 1150))
c.beat(2.2, act={'NGOC': dict(x=860, u=(0.0, 0.8))}, cam='wide', sfx=[(0.1, 'door_open', 0.4), (0.3, 'steps', 0.4)])
c.beat(1.0, act={'NGOC': dict(head_rot=14, look=-1)}, cam=[(0, 1.9, 700, 1350), (1, 2.1, 680, 1380)])
fx, fy = face(c.state['NGOC'])
nghi(c, 'NGOC', expr='shock', cam=[(0, 2.2, fx, fy + 10), (1, 2.6, fx, fy)])
nghi(c, 'NGOC', expr='shock', cam='NGOC', phone=lambda t, tl, u: M.ngan_ban(tl), post=0.8)
nghi(c, 'NGOC', expr='sad', act={'NGOC': dict(tears=0.3)}, cam=[(0, 2.3, fx, fy + 10), (1, 2.9, fx, fy)], mood='buon')
c.beat(1.6, act={'NGOC': dict(pose='phone', prop='phone', tears=0)}, cam='NGOC', phone=lambda t, tl, u: M.anh_dt(tl - 0.5, flash=True) if tl > 0.5 else '',
       sfx=[(0.6, 'tick', 0.6)], mood='cang')
vao(c, 'HUNG', x=1600, facing=-1, alpha=1, expr='angry', pose='idle')
c.beat(1.6, act={'HUNG': dict(x=1200, u=(0.0, 0.7)), 'NGOC': dict(pose='hold', prop='tra', expr='shock', facing=1)}, cam='wide',
       sfx=[(0.0, 'door_open', 0.5), (0.2, 'steps', 0.4), (0.5, 'hit', 0.4)])
c.say('HUNG', expr='angry', to='NGOC', cam=('two', 'NGOC', 'HUNG'))
c.say('NGOC', expr='guilty', to='HUNG', cam='NGOC')
c.say('HUNG', expr='angry', act={'HUNG': dict(pose='show')}, cam='HUNG')
c.beat(1.8, act={'NGOC': dict(prop=None, pose='idle', x=1600, facing=1, u=(0.2, 0.9)), 'HUNG': dict(pose='idle', head_rot=10)},
       cam='wide', sfx=[(0.3, 'steps', 0.4)])
c.beat(1.4, act={'HUNG': dict(expr='angry', head_rot=-10, look=-1)}, st={'ngan': [(0.0, 0.5, 0.35, 0.0)]},
       cam=[(0, 1.9, 700, 1250), (1, 2.1, 690, 1260)], sfx=[(0.4, 'thud', 0.6)])

# ===== CẢNH 4 – cuộc gọi ở hành lang
c = E.scene(4, 'CUỘC GỌI Ở HÀNH LANG', 'Hành lang chi nhánh, buổi chiều.', 'hanhlang',
            dict(KHAI=dict(x=560, facing=1, pose='phone', prop='phone', expr='neutral', stain=VET, bag=False)),
            st={'bien': 'PHÒNG KINH DOANH'}, mood='dieu_tra', wide=(1.05, 560, 1150))
c.beat(1.2, cam='KHAI', sfx=[(0.1, 'vibrate', 0.6)], phone=lambda t, tl, u: D2.dang_goi('Trợ lý Đạt', tl))
c.call('Trợ lý Đạt')
c.say('DAT', cam='KHAI')
c.say('KHAI', expr='smirk')
c.say('DAT', cam='KHAI')
c.say('KHAI', expr='neutral', act={'KHAI': dict(head_rot=-6)})
c.say('DAT', cam='KHAI')
fx, fy = face(c.state['KHAI'])
c.say('KHAI', expr='angry', cam=[(0, 2.3, fx, fy + 10), (1, 2.9, fx, fy)])
c.hangup()
c.beat(1.0, act={'KHAI': dict(head_rot=0)}, cam='KHAI', sfx=[(0.2, 'notify', 0.7)])
c.beat(3.4, cam='KHAI', phone=lambda t, tl, u: M.the_tu(tl), sfx=[(1.5, 'hit', 0.4)])
c.say('KHAI', expr='smirk', cam=[(0, 2.4, fx, fy + 10), (1, 3.0, fx, fy)], phone=lambda t, tl, u: M.the_tu(tl + 5), post=0.8)

# ===== CẢNH 5 – tấm ảnh (sảnh tối)
c = E.scene(5, 'TẤM ẢNH', 'Sảnh chi nhánh, buổi tối.', 'sanh',
            dict(NGOC=dict(x=880, facing=-1, pose='phone', prop='phone', expr='sad'),
                 KHAI=dict(x=-520, facing=1, pose='idle', expr='neutral', stain=VET, bag=True)),
            st={'toi': 1.0}, mood='buon', wide=(1.05, 640, 1150))
c.beat(2.2, act={'KHAI': dict(x=470, u=(0.0, 0.85))}, cam='wide', sfx=[(0.1, 'steps', 0.4)])
c.say('KHAI', expr='neutral', to='NGOC', cam=('two', 'KHAI', 'NGOC'))
c.say('NGOC', expr='guilty', act={'NGOC': dict(pose='idle', prop=None)}, cam='NGOC')
c.say('KHAI', expr='neutral', cam='KHAI')
fx, fy = face(c.state['NGOC'])
c.say('NGOC', expr='sad', cam=[(0, 2.2, fx, fy + 10), (1, 2.6, fx, fy)])
c.say('KHAI', expr='neutral', cam='KHAI')
c.say('NGOC', expr='sad', cam='NGOC')
c.beat(2.6, act={'NGOC': dict(pose='show', prop='phone')}, cam=('two', 'KHAI', 'NGOC'), phone=lambda t, tl, u: M.anh_dt(tl), sfx=[(0.2, 'whoosh', 0.3)])
c.say('NGOC', expr='sad', act={'NGOC': dict(tears=0.4, pose='idle', prop=None)}, cam=[(0, 2.3, fx, fy + 10), (1, 2.8, fx, fy)])
c.say('KHAI', expr='neutral', to='NGOC', cam='KHAI')
c.say('NGOC', expr='shock', cam='NGOC')
fx, fy = face(c.state['KHAI'])
nghi(c, 'KHAI', expr='smirk', cam=[(0, 2.2, fx, fy + 10), (1, 2.8, fx, fy)], pre=0.5, post=0.8, mood='ket')
c.say('KHAI', expr='happy', act={'NGOC': dict(tears=0, expr='happy')}, cam=('two', 'KHAI', 'NGOC'), post=1.0)
c.beat(2.0, act={'KHAI': dict(x=-520, facing=-1, u=(0.25, 0.95))}, cam=[(0, 1.3, 760, 1100), (1, 1.5, 820, 1080)], sfx=[(0.3, 'steps', 0.35)])

E.hook = dict(line='013', l1='BỊ VU MẤT HỢP ĐỒNG TIỀN TỶ', l2a='…nhưng bản gốc lại nằm trong', l2b='BÀN TRƯỞNG PHÒNG',
              act={'HUNG': dict(expr='angry')})
LINES = E.LINES


def shots(EP):
    return E.build(EP)
