# TỔNG TÀI GIẢ NGHÈO – Tập 01: BỊ ĐÁ VÌ NGHÈO
from daodien import Ep, VOICE, BASE, face  # noqa
from tt01_loi import TEN, KICH
import tt_mh as M

E = Ep(1, TEN, KICH, tag='tt01b')
E.series = 'TỔNG TÀI GIẢ NGHÈO'
E.slot = 'Tổng tài giả nghèo · 10:00 và 19:00 mỗi ngày'
E.end_text = 'HẾT TẬP 1.'
VOICE = {'KHAI': 'hn_male_phuthang_stor80dt_48k-fhg', 'NGOC': 'hn_female_ngochuyen_full_24k-st', 'VY': 'sg_female_thaotrinh_full_48k-fhg',
         'HUNG': 'sg_male_chidat_ebook_48k-phg', 'DAT': 'sg_male_trungkien_vdts_48k-fhg', 'NV1': 'hn_male_manhdung_news_48k-fhg',
         'NV2': 'hue_female_huonggiang_full_48k-fhg'}


def push(x, y, z0=2.3, z1=2.75):
    return [(0, z0, x, y), (1, z1, x, y - 6)]


def nghi(c, who, **kw):
    sh = c.say(who, **kw)
    sh['mouth'] = None
    return sh


def vao(c, name, **kw):
    """Đưa nhân vật vào cảnh (ẩn, đứng sẵn ở vị trí) trước khi bước ra."""
    c.state[name] = dict(BASE, name=name, **kw)


def mua(c, every=3, g=0.16):
    for i, sh in enumerate(c.shots):
        if i % every == 0:
            sh.setdefault('sfx', []).append((0.0, 'rain', g))


# ===== CẢNH 1 – lời chia tay (quán cà phê, chiều mưa)
c = E.scene(1, 'LỜI CHIA TAY', 'Quán cà phê ven đường, chiều mưa.', 'cafemua',
            dict(VY=dict(x=300, sit=True, facing=1, pose='desk', expr='neutral', bag=False),
                 KHAI=dict(x=800, sit=True, facing=-1, pose='desk', expr='neutral', bag=True)),
            st={'xe': -2}, mood='buon', wide=(1.05, 540, 1150))
c.beat(2.2, cam=[(0, 1.05, 540, 1150), (1, 1.5, 550, 1080)])
c.say('VY', expr='sad', to='KHAI', act={'VY': dict(head_rot=6)}, cam=('two', 'VY', 'KHAI'))
c.beat(0.9, act={'KHAI': dict(expr='shock')}, cam='KHAI', sfx=[(0.05, 'hit', 0.35)], trans='punch')
c.say('KHAI', expr='shock')
c.say('VY', expr='sad', act={'VY': dict(head_rot=10, look=-1)}, cam=push(*face(c.state['VY'])))
c.say('KHAI', expr='sad', act={'KHAI': dict(head_rot=-6)})
c.say('VY', expr='sad', act={'VY': dict(head_rot=0, look=0, tears=0.35)}, cam=('two', 'VY', 'KHAI'))
c.beat(0.8, act={'KHAI': dict(head_rot=4, expr='neutral')}, cam='KHAI')
fx, fy = face(c.state['KHAI'])
c.say('KHAI', expr='neutral', cam=[(0, 2.3, fx, fy + 10), (1, 2.95, fx, fy)])
c.say('VY', expr='angry', act={'VY': dict(tears=0)}, cam='VY')
# xe sang đỗ ngoài cửa kính
c.beat(3.0, cam=[(0, 1.25, 200, 900), (1, 1.4, 200, 880)], st={'xe': [(0, 0.85, -1.3, 0.0)], 'brake': [(0.6, 0.85, 0.0, 1.0)]},
       sfx=[(0.0, 'car', 0.6)], act={'VY': dict(head_rot=-10, look=1)})
vao(c, 'HUNG', x=-420, facing=1, alpha=0, expr='happy')
c.beat(1.8, act={'HUNG': dict(alpha=1, x=60, u=(0.0, 0.85))}, cam='wide', sfx=[(0.1, 'steps', 0.4), (0.0, 'door_open', 0.4)])
c.say('HUNG', expr='happy', to='VY', cam=('two', 'HUNG', 'VY'))
c.beat(1.0, act={'VY': dict(sit=False, pose='idle', expr='happy', facing=-1, head_rot=0, look=0, bag=True, x=280)}, cam=('two', 'HUNG', 'VY'))
c.say('VY', expr='smirk', to='KHAI', act={'VY': dict(facing=1)}, cam=('two', 'VY', 'KHAI'))
c.say('HUNG', expr='smirk', to='KHAI', cam='HUNG')
c.say('VY', expr='smirk', act={'VY': dict(facing=-1)}, cam='VY')
c.beat(0.8, act={'KHAI': dict(expr='sad', head_rot=-8)}, cam='KHAI')
c.say('HUNG', expr='smirk', to='KHAI', act={'HUNG': dict(pose='show', prop='tien', x=150)}, cam=('two', 'HUNG', 'KHAI'))
c.beat(1.4, act={'HUNG': dict(pose='idle', prop=None)}, st={'tien': True}, cam=[(0, 2.6, 545, 1300), (1, 2.9, 545, 1295)],
       sfx=[(0.15, 'paper', 0.7), (0.2, 'thud', 0.3)], trans='punch')
c.beat(2.6, act={'HUNG': dict(x=-520, u=(0.1, 0.9)), 'VY': dict(x=-460, u=(0.2, 1.0))}, cam='wide', sfx=[(0.2, 'steps', 0.4)])
c.beat(2.4, st={'xe': [(0.2, 1.0, 0.0, 1.5)], 'brake': 0, 'toi': [(0, 1, 0.0, 0.6)]}, act={'KHAI': dict(head_rot=-14, look=-1)},
       cam=[(0, 1.25, 470, 920), (1, 1.15, 520, 980)], sfx=[(0.0, 'car', 0.4)])
fx, fy = face(c.state['KHAI'])
c.beat(1.6, act={'KHAI': dict(head_rot=4, look=0, expr='sad')}, cam=[(0, 1.05, 540, 1150), (1, 1.9, fx - 60, fy + 120)], st={'toi': 0.6})
nghi(c, 'KHAI', expr='sad', cam=[(0, 2.2, fx, fy + 10), (1, 2.9, fx, fy)], pre=0.5, post=1.0, st={'toi': 0.6})
c.beat(2.4, act={'KHAI': dict(sit=False, pose='idle', x=1500, facing=1, u=(0.25, 1.0), wet=0.4)}, cam='wide', st={'toi': 0.6},
       sfx=[(0.3, 'door_open', 0.3), (0.5, 'steps', 0.35)], mood='buon')
mua(c)

# ===== CẢNH 2 – thân phận thật (tầng 39, đêm)
c = E.scene(2, 'THÂN PHẬN THẬT', 'Tập đoàn Vạn Phát, tầng 39. Đêm.', 'chutich',
            dict(DAT=dict(x=860, facing=-1, pose='hold', prop='tablet', expr='neutral'),
                 KHAI=dict(x=-560, facing=1, alpha=1, expr='neutral', wet=1.0, bag=True)),
            mood='mo', wide=(1.05, 560, 1150))
c.shots[0]['cam'] = [(0, 1.45, 820, 640), (1, 1.1, 600, 1080)]
c.beat(2.4, act={'KHAI': dict(x=420, u=(0.0, 0.85))}, cam=[(0, 1.05, 400, 1150), (1, 1.1, 560, 1150)], sfx=[(0.1, 'door_open', 0.4), (0.2, 'steps', 0.4)])
c.say('DAT', expr='shock', to='KHAI', cam=('two', 'KHAI', 'DAT'), act={'DAT': dict(pose='idle', prop=None)},
      phone=lambda t, tl, u: M.hook(tl, 4.0, 'TRẦN GIA KHẢI', 'Chủ tịch Tập đoàn Vạn Phát'), mood='dieu_tra')
c.say('KHAI', expr='neutral', cam='KHAI')
c.say('DAT', expr='neutral', act={'DAT': dict(pose='show', prop='tablet')}, cam='DAT', phone=lambda t, tl, u: M.bao_cao(tl))
c.say('KHAI', expr='angry', cam='KHAI')
c.say('DAT', expr='neutral', cam='DAT', phone=lambda t, tl, u: M.ho_so(tl))
fx, fy = face(c.state['KHAI'])
c.say('KHAI', expr='smirk', cam=[(0, 2.3, fx, fy + 10), (1, 2.9, fx, fy)])
c.say('DAT', expr='neutral', act={'DAT': dict(pose='hold')}, cam=('two', 'KHAI', 'DAT'))
c.say('KHAI', expr='neutral', act={'KHAI': dict(head_rot=-4)}, cam='KHAI')
c.beat(0.7, act={'DAT': dict(expr='shock')}, cam='DAT', sfx=[(0.05, 'hit', 0.3)])
c.say('DAT', expr='shock', cam='DAT')
c.say('KHAI', expr='smirk', cam=push(fx, fy + 10, 2.2, 2.6), phone=lambda t, tl, u: M.the_nv(tl - 0.6) if tl > 0.6 else '')
c.say('DAT', expr='guilty', cam='DAT')
c.beat(2.2, act={'KHAI': dict(x=90, facing=-1, u=(0.1, 0.8))}, st={'nen': True}, cam=[(0, 1.3, 200, 950), (1, 1.6, -40, 820)], mood='buon',
       sfx=[(0.2, 'steps', 0.3)])
c.say('KHAI', expr='sad', to='DAT', act={'KHAI': dict(facing=-1, lock_face=True)}, cam=[(0, 1.6, -40, 820), (1, 2.0, -20, 800)], st={'nen': True}, post=0.9)
c.beat(1.2, act={'KHAI': dict(facing=1, head_rot=0)}, cam='KHAI', st={'nen': True})
fx, fy = face(c.state['KHAI'])
c.say('KHAI', expr='angry', cam=[(0, 2.4, fx, fy + 10), (1, 3.0, fx, fy)], st={'nen': True}, mood='cang', post=0.8)
c.beat(2.4, cam=[(0, 1.6, 300, 900), (1, 1.05, 600, 1100)], st={'nen': True}, sfx=[(0.2, 'whoosh', 0.3)])

# ===== CẢNH 3 – ngày đầu đi làm (sảnh chi nhánh, sáng)
c = E.scene(3, 'NGÀY ĐẦU ĐI LÀM', 'Sảnh chi nhánh Thành Phát, sáng hôm sau.', 'sanh',
            dict(NGOC=dict(x=900, facing=-1, pose='idle', expr='neutral'),
                 KHAI=dict(x=-560, facing=1, expr='neutral', bag=True)),
            mood='mo', wide=(1.05, 560, 1150))
c.beat(2.6, act={'KHAI': dict(x=430, u=(0.0, 0.85), head_rot=-6)}, cam=[(0, 1.05, 400, 1150), (1, 1.15, 600, 1130)], sfx=[(0.1, 'steps', 0.4)])
c.say('NGOC', expr='happy', to='KHAI', cam=('two', 'KHAI', 'NGOC'), act={'KHAI': dict(head_rot=0)})
c.say('KHAI', expr='neutral', cam='KHAI')
c.say('NGOC', expr='happy', act={'NGOC': dict(pose='show')}, cam='NGOC')
c.say('KHAI', expr='happy', cam='KHAI')
c.say('NGOC', expr='happy', act={'NGOC': dict(pose='reach', prop='banhmi')}, cam=('two', 'KHAI', 'NGOC'))
c.beat(1.0, act={'NGOC': dict(pose='idle', prop=None), 'KHAI': dict(pose='chest', prop='banhmi')}, cam=('two', 'KHAI', 'NGOC'), sfx=[(0.2, 'paper', 0.4)])
c.say('KHAI', expr='neutral', act={'KHAI': dict(head_rot=6)}, cam='KHAI')
fx, fy = face(c.state['NGOC'])
c.say('NGOC', expr='happy', cam=[(0, 2.2, fx, fy + 10), (1, 2.7, fx, fy)], mood='buon', post=0.8)
# thang máy mở
vao(c, 'HUNG', x=-60, facing=1, alpha=0, expr='neutral')
vao(c, 'VY', x=-200, facing=1, alpha=0, expr='neutral', bag=True)
c.beat(1.6, st={'lift': [(0.25, 0.9, 0.0, 1.0)]}, cam=[(0, 1.3, -90, 920), (1, 1.38, -90, 910)], sfx=[(0.0, 'lift', 0.6)], mood='cang',
       act={'HUNG': dict(alpha=1, u=(0.4, 0.9)), 'VY': dict(alpha=1, u=(0.4, 0.9))})
c.beat(1.4, act={'HUNG': dict(x=150), 'VY': dict(x=-110, expr='shock')}, cam=[(0, 1.05, 200, 1150), (1, 1.15, 230, 1130)], sfx=[(0.1, 'steps', 0.3)])
c.say('VY', expr='shock', to='HUNG', act={'VY': dict(facing=1)}, cam=('two', 'VY', 'HUNG'))
c.say('HUNG', expr='smirk', to='KHAI', cam=('two', 'HUNG', 'KHAI'))
c.say('KHAI', expr='neutral', to='HUNG', cam='KHAI')
c.say('VY', expr='angry', to='KHAI', act={'VY': dict(facing=1)}, cam='VY')
fx, fy = face(c.state['KHAI'])
c.say('KHAI', expr='neutral', cam=[(0, 2.3, fx, fy + 10), (1, 2.8, fx, fy)])
c.say('HUNG', expr='angry', act={'HUNG': dict(pose='show')}, cam='HUNG')
c.beat(0.8, act={'KHAI': dict(head_rot=10, look=-1)}, cam='KHAI')
c.say('NGOC', expr='guilty', to='HUNG', cam='NGOC')
c.say('HUNG', expr='angry', to='NGOC', act={'HUNG': dict(pose='show', lean=4)}, cam='HUNG', trans='punch', shake=[(0.2, 0.6, 4)])
c.beat(0.9, act={'NGOC': dict(expr='sad', head_rot=10)}, cam='NGOC')
c.beat(2.6, act={'KHAI': dict(pose=dict(ra1=30, ra2=6, la1=20, la2=4), prop='gie', lean=9, head_rot=22, expr='neutral', u=(0.25, 0.6)), 'HUNG': dict(pose='idle', lean=0, expr='happy', x=20, u=(0.0, 0.35)),
                 'VY': dict(expr='happy', x=-200, u=(0.0, 0.35))}, cam=[(0, 1.4, 250, 1180), (1, 1.6, 300, 1200)], sfx=[(0.6, 'paper', 0.3)])
c.beat(2.0, act={'HUNG': dict(x=-560, u=(0.1, 0.9)), 'VY': dict(x=-520, u=(0.2, 1.0))}, cam='wide', sfx=[(0.1, 'steps', 0.4)])

# ===== CẢNH 4 – tách cà phê (phòng trưởng phòng, buổi trưa)
c = E.scene(4, 'TÁCH CÀ PHÊ', 'Phòng trưởng phòng kinh doanh, buổi trưa.', 'phong',
            dict(HUNG=dict(x=560, facing=1, pose='desk', expr='neutral'),
                 VY=dict(x=250, facing=1, pose='idle', expr='smirk', bag=False),
                 KHAI=dict(x=1560, facing=-1, pose='hold', prop='coffee', expr='neutral', bag=False)),
            st={'ten': 'TP. HÙNG', 'bien': 'TRƯỞNG PHÒNG'}, mood='cang', wide=(1.05, 600, 1150))
c.beat(2.2, act={'KHAI': dict(x=900, u=(0.0, 0.85))}, cam=[(0, 1.05, 700, 1150), (1, 1.15, 700, 1130)], sfx=[(0.1, 'steps', 0.4)])
c.beat(1.2, act={'KHAI': dict(pose='reach'), 'HUNG': dict(pose='reach', facing=1)}, cam=('two', 'HUNG', 'KHAI'))
c.beat(1.0, act={'KHAI': dict(pose='idle', prop=None), 'HUNG': dict(pose='cup', prop='coffee')}, cam='HUNG', sfx=[(0.3, 'glass', 0.3)])
c.say('HUNG', expr='angry', to='KHAI', cam='HUNG')
HAT = c.beat(1.3, act={'HUNG': dict(pose='reach', prop=None, u=(0.0, 0.12)), 'KHAI': dict(stain=1.0, expr='shock', lean=-8, u=(0.12, 0.3))},
       cam=[(0, 2.0, 870, 980), (1, 2.3, 870, 980)], sfx=[(0.1, 'splash', 0.8), (0.12, 'hit', 0.4)], trans='punch', shake=[(0.1, 0.6, 9)])
c.beat(0.8, act={'KHAI': dict(lean=0, expr='neutral', head_rot=8), 'HUNG': dict(pose='hips')}, cam='KHAI')
c.say('VY', expr='happy', to='KHAI', cam='VY')
# xen: nhân viên phòng ngoài nhìn trộm
c2 = E.scene(4, '', '', 'vp', dict(NV1=dict(x=230, sit=True, facing=1, pose='type', expr='shock'),
                                     NV2=dict(x=880, sit=True, facing=-1, pose='type', expr='sad')),
             st={'bien': 'PHÒNG KINH DOANH'}, mood='cang', est=0.1)
c2.shots[0].pop('title', None)
c2.cut = True
c2.say('NV1', expr='shock', to='NV2', cam='NV1')
c2.say('NV2', expr='sad', to='NV1', cam='NV2')
c = E.scene(4, '', '', 'phong', dict(HUNG=dict(x=560, facing=1, pose='hips', expr='smirk'),
                                      VY=dict(x=250, facing=1, pose='idle', expr='smirk', bag=False),
                                      KHAI=dict(x=900, facing=-1, pose='idle', expr='neutral', stain=1.0, bag=False),
                                      NGOC=dict(x=1560, facing=-1, pose='hold', prop='khan', expr='sad')),
            st={'ten': 'TP. HÙNG', 'bien': 'TRƯỞNG PHÒNG'}, mood='buon', est=0.1, wide=(1.05, 650, 1150))
c.shots[0].pop('title', None)
c.cut = True
c.beat(1.8, act={'NGOC': dict(x=1160, u=(0.0, 0.8))}, cam=('two', 'KHAI', 'NGOC'), sfx=[(0.1, 'steps', 0.4)])
c.say('NGOC', expr='sad', to='KHAI', act={'NGOC': dict(pose='reach')}, cam=('two', 'KHAI', 'NGOC'))
c.beat(0.9, act={'NGOC': dict(pose='idle', prop=None), 'KHAI': dict(pose='wipe', prop='khan')}, cam='KHAI')
c.say('KHAI', expr='happy', to='NGOC', cam='KHAI')
c.beat(1.0, act={'HUNG': dict(pose='reach', expr='angry', u=(0.0, 0.15))}, cam='HUNG', sfx=[(0.15, 'thud', 0.7)], shake=[(0.15, 0.4, 5)], mood='cang')
fx, fy = face(c.state['HUNG'])
c.say('HUNG', expr='angry', to='KHAI', act={'HUNG': dict(pose='show')}, cam=[(0, 1.6, fx + 80, fy + 120), (1, 2.3, fx, fy + 20)])
c.beat(1.2, act={'KHAI': dict(pose='phone', prop='phone', expr='neutral'), 'HUNG': dict(pose='idle')}, cam='KHAI', sfx=[(0.1, 'vibrate', 0.6)])
c.msg('DAT', 'Trợ lý Đạt', text=E.next('DAT'), side='in', who_screen='KHAI', reset=True)
c.msg('KHAI', 'Trợ lý Đạt', text=E.next('KHAI'), side='out', who_screen='KHAI', sfx='tick')
c.beat(1.0, act={'KHAI': dict(pose='idle', prop=None, expr='smirk', head_rot=-4)}, cam='KHAI')
fx, fy = face(c.state['KHAI'])
c.say('KHAI', expr='smirk', to='HUNG', cam=[(0, 2.3, fx, fy + 10), (1, 3.0, fx, fy)], post=0.6)
c.beat(1.4, act={'HUNG': dict(expr='neutral', head_rot=6)}, cam='HUNG', sfx=[(0.1, 'hit', 0.3)])

# ===== CẢNH 5 – sau giờ làm (sảnh vắng, tối)
c = E.scene(5, 'SAU GIỜ LÀM', 'Sảnh chi nhánh, buổi tối.', 'sanh',
            dict(NGOC=dict(x=880, facing=-1, pose='phone', prop='phone', expr='neutral'),
                 KHAI=dict(x=1270, facing=-1, pose='idle', expr='neutral', stain=1.0, bag=True)),
            st={'toi': 1.0, 'cot': True}, mood='buon', wide=(1.05, 700, 1150))
fx, fy = face(c.state['NGOC'])
c.say('NGOC', expr='happy', to='KHAI', act={'NGOC': dict(facing=-1)}, cam=[(0, 1.9, fx, fy + 60), (1, 2.3, fx, fy + 20)])
c.beat(1.1, act={'KHAI': dict(head_rot=-8, look=-1)}, cam='KHAI')
c.say('NGOC', expr='happy', act={'NGOC': dict(tears=0.45)}, cam=[(0, 2.3, fx, fy + 10), (1, 2.8, fx, fy)])
c.beat(1.6, act={'NGOC': dict(pose='wipe', prop=None, expr='sad')}, cam='NGOC', sfx=[(0.2, 'tick', 0.3)])
fx, fy = face(c.state['KHAI'])
nghi(c, 'KHAI', expr='sad', cam=[(0, 2.2, fx, fy + 10), (1, 2.7, fx, fy)], pre=0.5, post=0.9)
c.beat(1.0, act={'KHAI': dict(head_rot=0, look=0, expr='angry')}, cam=[(0, 2.7, fx, fy), (1, 2.9, fx, fy)], mood='soc')
nghi(c, 'KHAI', expr='angry', cam=[(0, 2.9, fx, fy), (1, 3.3, fx, fy - 4)], pre=0.4, post=1.4,
     phone=lambda t, tl, u: M.dem_nguoc(tl - 2.2))
c.beat(2.2, cam=[(0, 3.3, fx, fy), (1, 3.4, fx, fy)], over=lambda t, tl, u: M.dem_nguoc(tl + 10), sfx=[(0.0, 'hit', 0.5)])
c.shots[-1]['phone'] = None

LINES = E.LINES


def shots(EP):
    out = E.build(EP)
    # HOOK mở đầu (chữ trên màn hình, không đọc): cảnh hất cà phê, hiện ngay khung đầu tiên
    h = dict(HAT)
    h['keys'] = [(0.10, 0.17, 'HUNG', dict(pose='reach', prop=None)), (0.17, 0.26, 'KHAI', dict(stain=1.0, expr='shock', lean=-8)),
                 (0.55, 0.75, 'KHAI', dict(lean=0, expr='angry', head_rot=-6))]
    h['cast'] = dict(HAT['cast']); h['cast']['HUNG'] = dict(h['cast']['HUNG'], pose='cup', prop='coffee')
    h['cast']['KHAI'] = dict(h['cast']['KHAI'], stain=0.0, expr='neutral', lean=0, x=990)
    h.update(dur=3.4, line=None, noband=True, phone=None, title=None, trans='cut', out=None, mood='soc',
             cam=[(0, 1.45, 790, 1040), (0.16, 1.5, 800, 1030), (0.24, 2.2, 960, 990), (1, 2.6, 970, 970)], extra=M.toe_ca_phe,
             sfx=[(0.3, 'splash', 0.9), (0.34, 'hit', 0.8), (2.9, 'whoosh', 0.4)], shake=[(0.35, 0.9, 10)],
             over=lambda t, tl, u: M.hook_mo(tl, 3.4))
    h.pop('title', None)
    out[0]['dur'] = 3.0; out[0]['out'] = 'fade'
    return [h] + out
