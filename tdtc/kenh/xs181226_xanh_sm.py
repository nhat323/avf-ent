#!/usr/bin/env python3
"""Spec collage: "XANH SM KIẾM TIỀN THẾ NÀO?" (18/12/2026, nguồn TikTok – kịch bản W131 viết mới, đã kiểm số liệu).
Mở kiểu B (lưới xanh lá + taxi điện trơn + 29 KR). Chạy: python3 xs181226_xanh_sm.py tts.json dur.json > ../spec/xs181226.json"""
import json, sys

d = json.load(open(sys.argv[1], encoding='utf-8'))
C = 'cp/xs181226/'


def w(text, at, **k):
    return dict(type='words', text=text, at=at, **k)


def cut(src, at, x=.5, y=.5, wd=560, **k):
    return dict(type='cut', src=C + src + '.png', at=at, x=x, y=y, w=wd, bob=True, **k)


def card(src, at, x=.5, y=.5, wd=860, **k):
    return dict(type='card', src=C + src + '.jpg', at=at, x=x, y=y, w=wd, **k)


def vcard(src, at, **k):
    return dict(type='vcard', src=C + src + '.jpg', at=at, w=k.pop('w', 860), y=k.pop('y', .5), anim='up', **k)


def big(text, at, x=.5, y=.5, size=170, **k):
    return dict(type='big', text=text, at=at, x=x, y=y, size=size, **k)


def art(at, title, source, body, y=.4, **k):
    return dict(type='article', at=at, y=y, w=960, anim='up', title=title, source=source, body=body, **k)


def G(at, el, tint, **k):
    return dict(at=at, bg='grid', tint=tint, el=el, **k)


def B(at, el, **k):
    return dict(at=at, bg='black', el=el, **k)


def P(at, src, el, ov, a=.24, **k):
    return dict(at=at, bg='photo', src=C + src + '.jpg', dim=.2, overlay=ov, overlay_a=a, el=el, **k)


BLUE, RED, GOLD, GREEN, TEAL, PURPLE = 'blue', 'red', 'gold', 'green', 'teal', 'purple'
BLUEC, REDC, TEALC, GOLDC = [30, 80, 190], [190, 30, 40], [20, 140, 140], [200, 150, 20]
S = []
GREENC, PURPLEC = [30, 150, 80], [120, 50, 170]
# --- MỞ (B): lưới xanh lá + taxi điện trơn + 29 KR
S.append(G(0, [big('29 KR', 0, y=.16, size=240, dt=-0.5), cut('c01_taxi_dien', 0, y=.45, wd=800, anim='pop', dt=-0.35),
               w('TAXI RẺ HƠN VÉ XE BUÝT?', 0, size=104, y=.76, dt=0.7, hl=['RẺ', 'HƠN'])], GREEN))
S.append(P(1, 'p01_dat_xe', [w('HÃNG BỚT LÃI?', 1, size=130, y=.2, hl=['BỚT', 'LÃI?']),
                             big('HAY MỜI BẠN DÙNG THỬ?', 1, y=.82, size=100, dt=2.0)], GOLDC, .22))
S.append(G(2, [cut('c03_chia_khoa', 2, y=.3, wd=480, anim='pop'), w('XE KHÔNG PHẢI CỦA HÃNG', 2, size=100, y=.58),
               big('AI THU TIỀN?', 2, y=.76, size=160, dt=1.8)], TEAL))
S.append(G(3, [w('VẤN ĐỀ NẰM Ở ĐÂU?', 3, size=160, hl=['ĐÂU?'])], BLUE))
S.append(G(4, [w('TIỀN CƯỚC', 4, size=140, y=.3, hl=['CƯỚC']), w('PHÍ NỀN TẢNG', 4, size=140, y=.48, dt=1.2, hl=['NỀN', 'TẢNG']),
               w('LỢI ÍCH BÁN XE ĐIỆN', 4, size=120, y=.66, dt=2.0, hl=['XE', 'ĐIỆN'])], BLUE))
S.append(G(5, [w('CÓ DOANH THU', 5, size=140, y=.36), big('≠ CÓ LÃI', 5, y=.6, size=230, c='red', dt=1.2)], RED))
# --- 01 không cần sở hữu mọi xe
S.append(G(6, [big('01', 6, y=.28, size=260), w('THU TIỀN MÀ KHÔNG CẦN SỞ HỮU XE', 6, size=104, y=.56, hl=['KHÔNG', 'CẦN'])], TEAL))
S.append(G(7, [big('4 / 10 XE', 7, y=.22, size=210),
               art(7, 'Khoảng 40% xe trên nền tảng ở Việt Nam do hãng sở hữu', 'Reuters · 09/2026',
                   ['Hãng chuyển sang mô hình kết hợp tài xế của hãng và tài xế đối tác'], y=.6, dt=1.2)], TEAL))
S.append(P(8, 'p02_bai_xe', [w('XE CỦA ĐỐI TÁC', 8, size=120, y=.18, hl=['ĐỐI', 'TÁC']),
                             big('HÃNG THU PHÍ KẾT NỐI', 8, y=.78, size=100, dt=2.0),
                             w('KHÔNG BỎ VỐN MUA XE', 8, size=72, y=.88, dt=3.0)], TEALC, .24))
S.append(P(9, 'p03_tai_xe', [w('GIẢ SỬ BẠN LÀ TÀI XẾ', 9, size=110, y=.18, hl=['TÀI', 'XẾ'])], TEALC, .2))
S.append(G(10, [cut('c08_co_le', 10, y=.3, wd=560, anim='pop'), w('PHÍ NỀN TẢNG', 10, size=110, y=.56),
                w('+ BẢO DƯỠNG + XE NẰM CHỜ', 10, size=92, y=.69, dt=2.0, hl=['BẢO', 'DƯỠNG', 'NẰM', 'CHỜ']),
                big('BẠN PHẢI TỰ TÍNH', 10, y=.84, size=104, dt=3.5)], RED))
# --- 02 giá rẻ = chi phí tìm khách
S.append(G(11, [big('02', 11, y=.28, size=260), w('GIÁ RẺ = CHI PHÍ TÌM KHÁCH', 11, size=110, y=.56, hl=['CHI', 'PHÍ'])], GOLD))
S.append(dict(at=12, bg='sat', lat=59.3251, lon=18.0711, z0=10, z1=15, zoom_dur=2.4, overlay=GOLDC, overlay_a=.22,
              el=[w('STOCKHOLM · THỤY ĐIỂN', 12, size=70, y=.12),
                  art(12, 'Taxi rẻ hơn cả vé xe buýt ở Stockholm', 'Dagens PS · 12/2026', ['Có cuốc trong ứng dụng chỉ khoảng 29 crôn'], y=.42, dt=1.0),
                  cut('c05_ve_xe_buyt', 12, y=.76, wd=520, dt=2.6)]))
S.append(G(13, [cut('c02_dien_thoai', 13, y=.36, wd=360, anim='pop'), w('ĐI LÀM BẰNG TAXI GIÁ ƯU ĐÃI', 13, size=92, y=.76, hl=['ƯU', 'ĐÃI'])], GOLD))
S.append(G(14, [w('TIẾT KIỆM HÔM NAY: THẬT', 14, size=100, y=.2), w('NGÂN SÁCH', 14, size=150, y=.42, dt=1.5, hl=['NGÂN', 'SÁCH']),
                big('TÍNH THEO GIÁ HẾT ƯU ĐÃI', 14, y=.64, size=96, dt=3.0), cut('c06_vi_tien', 14, y=.84, wd=420, dt=3.4)], RED))
S.append(P(15, 'p04_stockholm', [w('VỚI HÃNG', 15, size=130, y=.2), big('PHÉP TÍNH Ở NGÀY MAI', 15, y=.82, size=104, dt=1.0)], BLUEC, .22))
S.append(G(16, [w('HẾT ƯU ĐÃI, KHÁCH CÓ QUAY LẠI?', 16, size=96, y=.2, hl=['QUAY', 'LẠI?']),
                big('TIỀN CÔNG', 16, y=.42, size=130, dt=2.2), big('TIỀN SẠC', 16, y=.57, size=130, dt=3.2),
                big('HAO MÒN', 16, y=.72, size=130, c='red', dt=3.9)], RED))
# --- 03 giá trị cho bên bán xe
S.append(G(17, [big('03', 17, y=.28, size=260), w('TAXI TẠO GIÁ TRỊ CHO BÊN BÁN XE', 17, size=100, y=.56, hl=['BÊN', 'BÁN', 'XE'])], PURPLE))
S.append(P(18, 'p09_los_angeles', [art(18, '500 chiếc VinFast VF 8 chạy taxi ở Los Angeles', 'Motor1 · Los Angeles Times · 10/2026',
                                       ['Ra mắt ngày 13/10/2026'], y=.28), big('500 XE', 18, y=.76, size=220, dt=1.0)], PURPLEC, .2))
S.append(G(19, [cut('c03_chia_khoa', 19, y=.34, wd=460, anim='pop'), w('MUỐN ĐỔI XE', 19, size=120, y=.6),
                big('CHƯA GHÉ ĐẠI LÝ', 19, y=.76, size=120, dt=1.0)], PURPLE))
S.append(B(20, [vcard('p06_ghe_sau', 20, w=820), big('MỘT CUỐC = MỘT LẦN NGỒI THỬ', 20, y=.89, size=80, dt=1.0)]))
S.append(P(21, 'p07_tram_sac', [w('NGƯỜI DÙNG BIẾT ĐẾN XE', 21, size=100, y=.18, hl=['BIẾT', 'ĐẾN']),
                                big('NHU CẦU SẠC ĐỀU HƠN', 21, y=.82, size=100, dt=2.5)], GREENC, .22))
S.append(G(22, [w('LỢI CHO BÊN BÁN XE, TRẠM SẠC', 22, size=92, y=.32), big('≠ LÃI CỦA HÃNG TAXI', 22, y=.56, size=120, c='red', dt=2.0)], RED))
# --- KẾT
S.append(dict(at=23, bg='sat', lat=21.0285, lon=105.8522, z0=10, z1=15, zoom_dur=2.4, overlay=GREENC, overlay_a=.2,
              el=[w('HÀ NỘI · NƠI HÃNG BẮT ĐẦU, 2023', 23, size=66, y=.13), w('NHÌN XANH SM THẾ NÀO?', 23, size=120, y=.46, dt=1.0, hl=['THẾ', 'NÀO?'])]))
S.append(G(24, [w('CƯỚC TỪ XE CỦA HÃNG', 24, size=110, y=.24, hl=['CƯỚC']), w('+ PHÍ TỪ XE ĐỐI TÁC', 24, size=110, y=.4, dt=1.5, hl=['PHÍ']),
                cut('c02_dien_thoai', 24, y=.72, wd=300, dt=1.8)], GREEN))
S.append(P(25, 'p10_tinh_toan', [w('LÃI = TIỀN GIỮ LẠI SAU CHI PHÍ', 25, size=90, y=.17, hl=['GIỮ', 'LẠI']),
                                 big('KHI HẾT KHUYẾN MẠI?', 25, y=.82, size=110, dt=2.5)], REDC, .22))
S.append(G(26, [cut('c06_vi_tien', 26, y=.38, wd=700, anim='pop'), w('VÍ CỦA BẠN CŨNG VẬY', 26, size=110, y=.72, hl=['VÍ'])], TEAL))
S.append(P(27, 'p08_ngan_sach', [w('CỨ DÙNG GIÁ ƯU ĐÃI', 27, size=110, y=.18, hl=['ƯU', 'ĐÃI']),
                                 w('LẬP NGÂN SÁCH THEO GIÁ THƯỜNG', 27, size=96, y=.8, dt=1.2, hl=['GIÁ', 'THƯỜNG'])], TEALC, .2))
S.append(G(28, [w('CHIA SẺ GÓC NHÌN – KHÔNG PHẢI KHUYẾN NGHỊ ĐẦU TƯ', 28, size=76, maxw=900)], 'gray'))

# giây của từng cảnh theo giọng thật: co các dt để phần tử cuối hiện trước 55% cảnh
DUR = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else None
for i, sc in enumerate(S):
    m = max([e.get('dt', 0) for e in sc['el']] + [0])
    if DUR and m > DUR[i] * .55:
        for e in sc['el']:
            if e.get('dt', 0) > 0:
                e['dt'] = round(e['dt'] * DUR[i] * .55 / m, 2)

spec = dict(d, scenes=S, music_db=-30, tint=GREEN)
print(json.dumps(spec, ensure_ascii=False))
