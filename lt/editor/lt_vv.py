"""LIÊN THIÊN kiểu 'khung truyện + người dẫn' (chủ duyệt 30/11/2026; v2 15:20: khung 2/5 hạ thấp, ~2 giây đổi khung, zoom, nhân vật cử động nhiều).
Bố cục 1080x1920 cố định:
  - dải trên trơn (0–318)  - KHUNG TRUYỆN (34,330)-(1046,1098) = 2/5 chiều cao: cảnh chibi / giấy cũ
  - dải chéo (1110–1240): PHỤ ĐỀ   - nửa dưới đứng yên: tên tác phẩm + (Phần n) + LIÊN THIÊN, NGƯỜI DẪN bên phải.
Gọi từ ksc_svg.frame_svg khi spec.style == 'vv'. Cảnh (shot) – mỗi câu đọc nên là 1 cảnh:
  dict(type='vv', bg='lang'|'san'|'ngo'|'dinh'|'dinh_trong'|'dinh_lang'|'nha'|'nha_giau'|'cong_giau'|'mo'|'dong'|'bao'|'giay'|'sao'|'mau'|'nha_tu'|'ga' (+'_dem'),
       cast=[dict(c, x, s=1.05, face, expr, ex=[[cau, expr]], pose='dung'|'ngoi'|'quy'|'nam'|'troi'|'cui', px=[[cau, pose]],
                  act=[[cau, 'nhay'|'lac'|'gat'|'run'|'vay']], at, until, to, mv_at, mv, run, tag, tay, tay_at=[[cau, tay]], do, look)],
       icons=[dict(k='cho'|'o_cho'|'trong'|'dau_tay'|<đồ trong vv_chibi.DO>, x, y, s, at)],
       cams=[[z, cx, cy], ...]   # các khung máy quay cắt đều trong cảnh; bỏ trống = tự chia ~2,2 s/khung (toàn → trung → cận mặt)
       lines=[dict(t, at, mark, col, fs, gap)], lx, ly, say)
spec: title, part, hook_text, end_text='CÒN TIẾP', cast={key: cấu hình vv_chibi}.
"""
import math

import vv_chibi as V
import icon_bep
import icon_cho
import icon_duong
import icon_chanh
import icon_com
import icon_nhom
import icon_ren
import icon_cay
import icon_xay
import icon_guong
import icon_dinh

W, H = 1080, 1920
TOP, TOP2, LOW = '#2c6a55', '#245848', '#d9a65a'
PX0, PY0 = 34, 330
# 03/12 16:55 chủ chốt: TOÀN MÀN HÌNH (bỏ khung tiêu đề + người dẫn), nhân vật nhỏ 30% (spec full=True)
FULL = False
FS = 1080 / 1012            # tỉ lệ thế giới -> màn hình khi full
FV = 1920 / FS              # chiều cao thế giới thấy được (~1800)
FYT = 700 - 0.66 * FV       # mép trên thế giới (đất GY=700 nằm ở 66% màn hình)
FYB = FYT + FV
CS = 0.7                    # hệ số nhân vật/đồ vật khi full
PW, PH = V.PW, V.PH
F = 'Fira Sans'
HOST = dict(ao='#348866', ao2='#2f7a5f', dai=True, toc='mai', tay='chia', quan='#f6f1e6', do='sach')
SEG = 2.2   # giây / khung máy quay khi tự chia


def _f(v): return f'{v:.1f}'
def ease(q): q = max(0.0, min(1.0, q)); return q * q * (3 - 2 * q)
def back(q): q = max(0.0, min(1.0, q)); c = 1.70158; return 1 + (c + 1) * (q - 1) ** 3 + c * (q - 1) ** 2
def esc(s): return str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
def sent_t(M, sh, i): return M.V_at(sh, int(i)) if i else 0.0


def icon(k, x, y, s, ts):
    K = V.K
    if k == 'cho': return V.cho(x, y, s, ts)
    if k == 'o_cho': return V.o_cho(x, y, s, ts)
    if k == 'trong':
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})"><rect x="-50" y="-80" width="100" height="80" rx="10" fill="#c23a2a" stroke="{K}" stroke-width="6"/>'
                f'<ellipse cx="0" cy="-80" rx="50" ry="14" fill="#f0dcb0" stroke="{K}" stroke-width="5"/></g>')
    if k == 'dau_tay':
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)}) rotate(-6)"><rect x="-70" y="-100" width="140" height="180" fill="#f4ecd6" stroke="{K}" stroke-width="6"/>'
                f'<path d="M-44 -66 h88 M-44 -40 h88 M-44 -14 h70 M-44 12 h88" stroke="#8a7a5a" stroke-width="5"/>'
                f'<ellipse cx="30" cy="50" rx="18" ry="24" fill="#c8302a" opacity=".85"/></g>')
    if k == 'o_to':
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})"><path d="M-170 -40 L-150 -110 L80 -110 L120 -40 L170 -30 L170 10 L-170 10 Z" fill="#2a2a34" stroke="{K}" stroke-width="6"/>'
                f'<path d="M-130 -100 L-118 -52 L-20 -52 L-20 -100 Z M0 -100 L0 -52 L96 -52 L72 -100 Z" fill="#9fc6d6" stroke="{K}" stroke-width="5"/>'
                f'<circle cx="-100" cy="12" r="34" fill="#222" stroke="{K}" stroke-width="6"/><circle cx="110" cy="12" r="34" fill="#222" stroke="{K}" stroke-width="6"/>'
                f'<circle cx="-100" cy="12" r="12" fill="#bbb"/><circle cx="110" cy="12" r="12" fill="#bbb"/><circle cx="160" cy="-24" r="10" fill="#ffe08a" stroke="{K}" stroke-width="3"/></g>')
    if k == 'long':
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})"><path d="M0 -260 V0" stroke="#6a4a2a" stroke-width="10"/>'
                f'<path d="M-130 -200 Q0 -300 130 -200 Z" fill="#2f7a5a" stroke="{K}" stroke-width="6"/><path d="M-130 -200 q16 24 32 0 q16 24 32 0 q16 24 32 0 q16 24 32 0 q16 24 32 0 q16 24 32 0 q16 24 32 0 q16 24 34 0" fill="#e7b43a" stroke="{K}" stroke-width="3"/></g>')
    if k == 'trap':
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})"><rect x="-90" y="-70" width="180" height="70" fill="#7a2a1a" stroke="{K}" stroke-width="6"/>'
                f'<path d="M-96 -70 L-80 -110 L80 -110 L96 -70 Z" fill="#9a3a22" stroke="{K}" stroke-width="6"/>'
                + ''.join(f'<ellipse cx="{-70 + i * 28}" cy="{-118 - (i % 2) * 10}" rx="16" ry="8" fill="#d8d8d0" stroke="{K}" stroke-width="3"/>' for i in range(6))
                + f'<rect x="-14" y="-50" width="28" height="22" fill="#e7b43a" stroke="{K}" stroke-width="3"/></g>')
    if k == 'quan_ao':
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})"><rect x="-90" y="-60" width="180" height="40" rx="6" fill="#2b2b30" stroke="{K}" stroke-width="5"/>'
                f'<rect x="-80" y="-96" width="160" height="36" rx="6" fill="#f2f0ea" stroke="{K}" stroke-width="5"/><rect x="-70" y="-126" width="140" height="30" rx="6" fill="#3a3540" stroke="{K}" stroke-width="5"/>'
                f'<g transform="translate(-40 10)"><ellipse rx="30" ry="12" fill="#b08850" stroke="{K}" stroke-width="4"/></g><g transform="translate(40 10)"><ellipse rx="30" ry="12" fill="#b08850" stroke="{K}" stroke-width="4"/></g></g>')
    if k == 'ban_nhau':
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})"><ellipse cx="0" cy="0" rx="150" ry="36" fill="#a8743a" stroke="{K}" stroke-width="6"/>'
                f'<rect x="-110" y="-70" width="30" height="56" rx="8" fill="#d8e8dc" stroke="{K}" stroke-width="4"/>'
                f'<rect x="-50" y="-26" width="70" height="24" fill="#f4e6b8" stroke="{K}" stroke-width="4"/><rect x="-40" y="-40" width="30" height="16" fill="#f4e6b8" stroke="{K}" stroke-width="3"/>'
                f'<ellipse cx="80" cy="-16" rx="44" ry="14" fill="#f1ece0" stroke="{K}" stroke-width="4"/><path d="M50 -24 q14 -14 26 0 q14 -14 26 0" fill="#c8705a" stroke="{K}" stroke-width="3"/></g>')
    if k == 'cum':   # cùm gỗ hai lỗ
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})"><rect x="-160" y="-60" width="320" height="50" fill="#8a5a2a" stroke="{K}" stroke-width="6"/>'
                f'<rect x="-160" y="-10" width="320" height="50" fill="#7a4a22" stroke="{K}" stroke-width="6"/>'
                f'<circle cx="-60" cy="-10" r="22" fill="#3a2a1a" stroke="{K}" stroke-width="5"/><circle cx="60" cy="-10" r="22" fill="#3a2a1a" stroke="{K}" stroke-width="5"/>'
                f'<path d="M-150 40 v30 M150 40 v30" stroke="{K}" stroke-width="12"/></g>')
    if k == 'giay_bac':   # nắm giấy bạc
        o = [f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})">']
        for i in range(6):
            o.append(f'<g transform="rotate({-24 + i * 10}) translate({-40 + i * 14} {-i * 6})"><rect x="-60" y="-30" width="120" height="60" rx="4" fill="#{["b8d8a8", "d8c890", "a8c8d8"][i % 3]}" stroke="{K}" stroke-width="4"/>'
                     f'<circle cx="0" cy="0" r="16" fill="none" stroke="#4a6a3a" stroke-width="4"/><path d="M-48 -18 h20 M28 18 h20" stroke="#4a6a3a" stroke-width="4"/></g>')
        return ''.join(o) + '</g>'
    if k == 'trung':   # rổ trứng gà + chai nước mắm
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})"><path d="M-110 -40 Q-100 30 -30 36 Q40 30 50 -40 Z" fill="#c8a060" stroke="{K}" stroke-width="6"/>'
                + ''.join(f'<ellipse cx="{-90 + i * 30}" cy="{-50 - (i % 2) * 14}" rx="20" ry="26" fill="#f4e6cc" stroke="{K}" stroke-width="4"/>' for i in range(5))
                + f'<rect x="80" y="-110" width="44" height="140" rx="12" fill="#7a3a1a" opacity=".9" stroke="{K}" stroke-width="5"/><rect x="92" y="-140" width="20" height="34" fill="#c8a060" stroke="{K}" stroke-width="4"/></g>')
    if k == 'xe_tay':   # xe tay (xe kéo)
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})"><path d="M-80 -40 L-80 -200 Q0 -240 60 -200 L60 -40 Z" fill="#2a2a30" stroke="{K}" stroke-width="6"/>'
                f'<rect x="-90" y="-60" width="170" height="40" fill="#5a2a1a" stroke="{K}" stroke-width="5"/><path d="M80 -40 L300 -10" stroke="#6a4a2a" stroke-width="10"/>'
                f'<circle cx="-10" cy="0" r="60" fill="none" stroke="{K}" stroke-width="8"/><path d="M-10 -60 V60 M-70 0 H50 M-52 -42 L32 42 M32 -42 L-52 42" stroke="{K}" stroke-width="4"/></g>')
    if k == 'bai':   # chiếu bài tổ tôm
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})"><ellipse rx="170" ry="40" fill="#c8b070" stroke="{K}" stroke-width="5"/>'
                + ''.join(f'<rect x="{-120 + i * 34}" y="{-22 - (i % 3) * 4}" width="24" height="56" rx="3" fill="#f4ecd6" stroke="{K}" stroke-width="3" transform="rotate({-10 + i * 3} {-108 + i * 34} 6)"/>' for i in range(8))
                + f'<circle cx="140" cy="-10" r="14" fill="#e7b43a" stroke="{K}" stroke-width="3"/></g>')
    if k == 'vot':   # vợt quần vợt
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)}) rotate(-30)"><ellipse cx="0" cy="-70" rx="40" ry="54" fill="#f4ecd6" fill-opacity=".5" stroke="{K}" stroke-width="7"/>'
                f'<path d="M-30 -100 H30 M-38 -80 H38 M-38 -60 H38 M-30 -40 H30 M-16 -116 V-24 M0 -124 V-16 M16 -116 V-24" stroke="#8a7a5a" stroke-width="2"/>'
                f'<rect x="-8" y="-16" width="16" height="80" rx="6" fill="#8a5a2a" stroke="{K}" stroke-width="5"/></g>')
    if k == 'bong':   # quả bóng quần vợt
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})"><circle r="20" fill="#f2f2e0" stroke="{K}" stroke-width="5"/>'
                f'<path d="M-14 -14 Q0 0 -14 14 M14 -14 Q0 0 14 14" stroke="#c8a060" stroke-width="3" fill="none"/></g>')
    if k == 'mia':   # gánh mía + cốc nước
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})"><rect x="-90" y="-40" width="180" height="40" fill="#c8a060" stroke="{K}" stroke-width="5"/>'
                + ''.join(f'<rect x="{-80 + i * 26}" y="-150" width="16" height="112" rx="6" fill="#6a3a5a" stroke="{K}" stroke-width="4"/>' for i in range(6))
                + f'<rect x="100" y="-60" width="40" height="60" rx="6" fill="#d8e8a8" stroke="{K}" stroke-width="4"/></g>')
    if k == 'quang_ganh':   # 05/12: quang gánh đặt dưới đất – đòn gánh tre + 2 thúng rau, lá rau rung nhẹ
        a = 3 * math.sin(ts * 2.2)
        th = lambda cx: (f'<path d="M{cx - 60} -80 L{cx + 60} -80 L{cx + 46} 0 L{cx - 46} 0 Z" fill="#c8a060" stroke="{K}" stroke-width="6"/>'
                         f'<path d="M{cx - 58} -60 h116 M{cx - 52} -30 h104" stroke="#9a7838" stroke-width="4"/>'
                         + ''.join(f'<ellipse cx="{cx - 40 + i * 20}" cy="{-90 - (i % 2) * 12}" rx="18" ry="26" fill="#{["4f8a3a", "6aa84a"][i % 2]}" stroke="{K}" stroke-width="3" transform="rotate({a * (1 if i % 2 else -1) + (i - 2) * 14} {cx - 40 + i * 20} -80)"/>' for i in range(5))
                         + f'<path d="M{cx - 54} -84 L{cx} -230 L{cx + 54} -84" fill="none" stroke="#6a4a2a" stroke-width="4"/>')
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})">{th(-150)}{th(150)}'
                f'<path d="M-230 -236 Q0 -214 230 -236" fill="none" stroke="{K}" stroke-width="18" stroke-linecap="round"/>'
                f'<path d="M-230 -236 Q0 -214 230 -236" fill="none" stroke="#c8a85a" stroke-width="10" stroke-linecap="round"/></g>')
    if k == 'bau':   # 08/12: hàng BẦU CÂY CON bằng lá chuối (thay icon 'thung' trông như cuộn dây) – 3 bầu xanh, đất nâu, mầm cải 2 lá đung đưa
        o = []
        for i, cx in enumerate((-70, 0, 70)):
            a = 6 * math.sin(ts * 2.4 + i * 1.3)
            o.append(f'<path d="M{cx - 30} -56 L{cx + 30} -56 L{cx + 24} 0 L{cx - 24} 0 Z" fill="#5f9a3e" stroke="{K}" stroke-width="5"/>'
                     f'<path d="M{cx - 18} -54 L{cx - 14} -2 M{cx + 6} -54 L{cx + 4} -2" stroke="#3e7a2a" stroke-width="3"/>'
                     f'<ellipse cx="{cx}" cy="-56" rx="30" ry="9" fill="#6a4a2a" stroke="{K}" stroke-width="4"/>'
                     f'<g transform="rotate({_f(a)} {cx} -60)"><path d="M{cx} -60 V-92" stroke="#4f8a3a" stroke-width="5"/>'
                     f'<ellipse cx="{cx - 13}" cy="-96" rx="15" ry="8" fill="#8cc85a" stroke="{K}" stroke-width="3" transform="rotate(-25 {cx - 13} -96)"/>'
                     f'<ellipse cx="{cx + 13}" cy="-100" rx="15" ry="8" fill="#8cc85a" stroke="{K}" stroke-width="3" transform="rotate(25 {cx + 13} -100)"/></g>')
        return f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})">{"".join(o)}</g>'
    if k in ('rao', 'rao_do'):   # 10/12: đoạn HÀNG RÀO TRE – cọc tre có đốt + 2 nẹp ngang + lạt buộc chéo, cỏ ở chân; 'rao_do' = đổ nghiêng, cọc gãy
        do = k == 'rao_do'; o = []
        for i in range(6):
            cx = -200 + i * 80; h = 190 - (i % 2) * 18; r = (-28 + (i % 3) * 9) if do else 0
            if do and i in (2, 4): h = 90
            o.append(f'<g transform="rotate({r} {cx} 0)"><rect x="{cx - 10}" y="{-h}" width="20" height="{h}" rx="5" fill="#b8a050" stroke="{K}" stroke-width="5"/>'
                     f'<path d="M{cx - 10} {-h * .55:.0f} h20 M{cx - 10} {-h * .25:.0f} h20" stroke="#7a6a2a" stroke-width="3"/>'
                     f'<path d="M{cx - 8} {-h} l8 -12 l8 12" fill="#b8a050" stroke="{K}" stroke-width="4"/></g>')
        rr = 13 if do else 0
        for yy in (-140, -70):
            o.append(f'<g transform="rotate({rr} -200 0)"><rect x="-226" y="{yy - 7}" width="452" height="14" rx="6" fill="#9a8a3a" stroke="{K}" stroke-width="5"/>'
                     + ''.join(f'<path d="M{-208 + i * 80} {yy - 12} l16 24 M{-192 + i * 80} {yy - 12} l-16 24" stroke="#6a4a2a" stroke-width="4"/>' for i in range(6)) + '</g>')
        a = 4 * math.sin(ts * 2.0)
        o.append(''.join(f'<path d="M{-230 + i * 46} 0 q{a:.1f} -26 {6 + a:.1f} -40" fill="none" stroke="#4f8a3a" stroke-width="5" stroke-linecap="round"/>' for i in range(11)))
        return f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})">{"".join(o)}</g>'
    if k == 'bo_coc':   # 10/12: bó cọc tre vót nhọn, buộc lạt, dựng nghiêng
        o = ''.join(f'<g transform="rotate({-8 + i * 3} 0 0)"><rect x="{-40 + i * 13}" y="-200" width="14" height="200" rx="4" fill="#c0a85a" stroke="{K}" stroke-width="4"/>'
                    f'<path d="M{-40 + i * 13} -200 l7 -16 l7 16" fill="#e0d090" stroke="{K}" stroke-width="3"/></g>' for i in range(7))
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})">{o}'
                f'<path d="M-50 -70 Q10 -60 60 -74 M-50 -140 Q10 -130 60 -144" stroke="#6a4a2a" stroke-width="8" fill="none"/></g>')
    if k == 'be_troi':   # 10/12: bẹ chuối thả trôi theo dòng nước – trôi dần sang phải, gợn nước quanh
        dx = (ts * 70) % 900 - 450; b = 4 * math.sin(ts * 3)
        return (f'<g transform="translate({_f(x + dx)} {_f(y + b)}) scale({_f(s)})">'
                f'<ellipse cx="0" cy="14" rx="130" ry="14" fill="none" stroke="#d8eef8" stroke-width="5" opacity=".8"/>'
                f'<path d="M-110 0 Q0 -30 110 0 Q0 18 -110 0 Z" fill="#a8c860" stroke="{K}" stroke-width="5"/>'
                f'<path d="M-90 -2 Q0 -16 90 -2" stroke="#6a8a3a" stroke-width="3" fill="none"/>'
                f'<path d="M-180 26 q20 -10 40 0 M150 30 q20 -10 40 0" stroke="#d8eef8" stroke-width="5" fill="none"/></g>')
    if k == 'bo_sat':   # 10/12: mép BỜ RUỘNG SẠT – đất nâu vỡ lở thành bậc, cỏ đã mọc lại trên vết sạt cũ, nước dưới chân
        a = 3 * math.sin(ts * 2.0)
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})">'
                f'<path d="M-260 -120 L-60 -120 L-30 -80 L20 -86 L60 -40 L120 -46 L170 0 L-260 0 Z" fill="#8a6a42" stroke="{K}" stroke-width="6"/>'
                f'<path d="M-260 -120 L-60 -120 L-52 -108 L-260 -108 Z" fill="#5f9a3e"/>'
                f'<path d="M-40 -84 l30 6 M30 -60 l26 10 M80 -30 l34 8" stroke="#5a4428" stroke-width="5"/>'
                + ''.join(f'<path d="M{cx} {cy} q{a:.1f} -18 {4 + a:.1f} -28" stroke="#4f8a3a" stroke-width="5" fill="none" stroke-linecap="round"/>' for cx, cy in ((-30, -82), (-14, -80), (40, -52), (56, -46), (110, -40), (130, -26)))
                + f'<path d="M-260 14 q40 -12 80 0 t80 0 t80 0 t80 0 t80 0" stroke="#7ab8d8" stroke-width="7" fill="none"/></g>')
    if k == 'lon':   # 10/12: LỢN CON nằm trong rọ tre (rọ lợn) – lợn hồng, mõm, tai, đuôi xoắn ngoe nguẩy, nan rọ đan thưa
        a = 8 * math.sin(ts * 5); b = 2 * math.sin(ts * 3)
        pig = (f'<g transform="translate(0 {_f(b)})"><ellipse cx="0" cy="-70" rx="92" ry="56" fill="#f0b8b0" stroke="{K}" stroke-width="6"/>'
               f'<ellipse cx="96" cy="-74" rx="22" ry="18" fill="#e89a94" stroke="{K}" stroke-width="5"/><circle cx="90" cy="-76" r="4" fill="{K}"/><circle cx="102" cy="-76" r="4" fill="{K}"/>'
               f'<circle cx="62" cy="-96" r="6" fill="{K}"/><path d="M40 -120 l18 -30 l10 30 Z" fill="#e89a94" stroke="{K}" stroke-width="5"/>'
               f'<path d="M-92 -78 q-24 -10 -14 -26 q12 -8 6 8" fill="none" stroke="{K}" stroke-width="5" transform="rotate({_f(a)} -92 -78)"/></g>')
        ro = (f'<path d="M-130 -10 Q-150 -80 -120 -140 Q0 -170 140 -140 Q170 -80 140 -10 Z" fill="none" stroke="#9a7838" stroke-width="7"/>'
              + ''.join(f'<path d="M{-110 + i * 44} -150 Q{-120 + i * 46} -80 {-112 + i * 44} -10" fill="none" stroke="#b8944a" stroke-width="6"/>' for i in range(6))
              + '<path d="M-140 -50 H150 M-140 -100 H150" stroke="#b8944a" stroke-width="6"/>')
        return f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})"><ellipse cx="0" cy="0" rx="150" ry="12" fill="#00000030"/>{pig}{ro}</g>'
    if k in ('chuong_lon', 'chuong_lon_om'):   # 11/12: CHUỒNG LỢN SÀN TRE kê cao, sàn nan thưa, mái RẠ xơ mép lay gió, máng gỗ; lợn hồng gục đầu ăn ('_om' = lợn gầy nằm)
        om = k == 'chuong_lon_om'; a = 3 * math.sin(ts * 2.2); e = 0 if om else 6 * max(0.0, math.sin(ts * 6))
        o = [f'<ellipse cx="0" cy="6" rx="210" ry="14" fill="#00000030"/>']
        o += [f'<rect x="{cx - 9}" y="-60" width="18" height="62" fill="#8a6a3a" stroke="{K}" stroke-width="5"/>' for cx in (-170, -60, 60, 170)]
        o.append(f'<rect x="-196" y="-76" width="392" height="20" rx="4" fill="#c0a85a" stroke="{K}" stroke-width="5"/>'
                 + ''.join(f'<path d="M{-186 + i * 26} -74 v16" stroke="#7a6a2a" stroke-width="3"/>' for i in range(15)))
        if om:
            pig = (f'<g transform="translate(-10 -80)"><ellipse cx="0" cy="-30" rx="78" ry="34" fill="#d8a8a0" stroke="{K}" stroke-width="6"/>'
                   f'<ellipse cx="80" cy="-26" rx="18" ry="14" fill="#c89090" stroke="{K}" stroke-width="5"/><path d="M50 -44 q10 6 20 0" stroke="{K}" stroke-width="4" fill="none"/>'
                   + ''.join(f'<path d="M{-50 + i * 16} -62 l4 -12" stroke="#8a6a62" stroke-width="3"/>' for i in range(7)) + '</g>')
        else:
            pig = (f'<g transform="translate(-30 -80)"><ellipse cx="0" cy="-52" rx="88" ry="52" fill="#f0b8b0" stroke="{K}" stroke-width="6"/>'
                   f'<g transform="translate(0 {_f(e)})"><ellipse cx="92" cy="-40" rx="22" ry="18" fill="#e89a94" stroke="{K}" stroke-width="5"/><circle cx="86" cy="-42" r="4" fill="{K}"/><circle cx="98" cy="-42" r="4" fill="{K}"/>'
                   f'<circle cx="62" cy="-70" r="6" fill="{K}"/><path d="M40 -96 l18 -30 l10 30 Z" fill="#e89a94" stroke="{K}" stroke-width="5"/></g>'
                   f'<path d="M-88 -60 q-24 -10 -14 -26 q12 -8 6 8" fill="none" stroke="{K}" stroke-width="5" transform="rotate({_f(8 * math.sin(ts * 5))} -88 -60)"/>'
                   f'<rect x="-50" y="-12" width="16" height="16" fill="#f0b8b0" stroke="{K}" stroke-width="4"/><rect x="30" y="-12" width="16" height="16" fill="#f0b8b0" stroke="{K}" stroke-width="4"/></g>')
        o.append(pig)
        o.append(f'<path d="M60 -76 h110 l-10 -34 h-90 Z" fill="#7a5a32" stroke="{K}" stroke-width="5"/><path d="M76 -104 q40 -10 78 0" stroke="#d8c890" stroke-width="7" fill="none"/>')
        o += [f'<rect x="{cx - 6}" y="-250" width="12" height="176" fill="#b8a050" stroke="{K}" stroke-width="4"/>' for cx in (-190, -110, 110, 190)]
        o.append(f'<path d="M-196 -190 H196" stroke="#9a8a3a" stroke-width="10"/>')
        o.append(f'<g transform="rotate({_f(a * .3)} 0 -250)"><path d="M-240 -236 L0 -330 L240 -236 Z" fill="#c8a860" stroke="{K}" stroke-width="6"/>'
                 + ''.join(f'<path d="M{-236 + i * 24} {-236 + (i % 2) * 4} l{_f(a + (i % 3) - 1)} 18" stroke="#9a7a38" stroke-width="4"/>' for i in range(20))
                 + ''.join(f'<path d="M{-150 + i * 60} {-260 - abs(i - 2.5) * -8:.0f} l30 -14" stroke="#9a7a38" stroke-width="4"/>' for i in range(6)) + '</g>')
        return f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})">{"".join(o)}</g>'
    if k == 'chuong_ga':   # 11/12: CHUỒNG GÀ tre kê cao, mái rạ, cửa có THEN CÀI; 2 con gà mổ thóc trước chuồng
        o = [f'<ellipse cx="0" cy="6" rx="170" ry="12" fill="#00000030"/>']
        o += [f'<rect x="{cx - 8}" y="-70" width="16" height="72" fill="#8a6a3a" stroke="{K}" stroke-width="5"/>' for cx in (-110, 110)]
        o.append(f'<rect x="-130" y="-230" width="260" height="164" fill="#d8c070" stroke="{K}" stroke-width="6"/>'
                 + ''.join(f'<path d="M{-110 + i * 22} -226 v156" stroke="#9a8a3a" stroke-width="4"/>' for i in range(11))
                 + f'<rect x="-40" y="-190" width="80" height="110" fill="#5a4a2a" stroke="{K}" stroke-width="5"/>'
                 + f'<rect x="-56" y="-140" width="112" height="14" rx="5" fill="#8a5a2a" stroke="{K}" stroke-width="4"/>'
                 + f'<path d="M-160 -220 L0 -300 L160 -220 Z" fill="#c8a860" stroke="{K}" stroke-width="6"/>'
                 + ''.join(f'<path d="M{-156 + i * 22} -220 l{_f(2 * math.sin(ts * 2 + i))} 14" stroke="#9a7a38" stroke-width="4"/>' for i in range(15)))
        for j, gx in enumerate((-60, 70)):
            p = max(0.0, math.sin(ts * 5 + j * 2)) * 18
            o.append(f'<g transform="translate({gx} 40)"><ellipse cx="0" cy="-30" rx="34" ry="26" fill="{"#c8743a" if j else "#f0e8d8"}" stroke="{K}" stroke-width="5"/>'
                     f'<g transform="rotate({_f(p)} 20 -40)"><circle cx="30" cy="-52" r="15" fill="{"#c8743a" if j else "#f0e8d8"}" stroke="{K}" stroke-width="5"/>'
                     f'<path d="M30 -68 l6 -10 l6 10" fill="#d83a2a" stroke="{K}" stroke-width="3"/><path d="M44 -52 l12 4 l-12 4 Z" fill="#e8b43a" stroke="{K}" stroke-width="3"/><circle cx="34" cy="-56" r="3" fill="{K}"/></g>'
                     f'<path d="M-6 -6 v10 M8 -6 v10" stroke="#e8b43a" stroke-width="4"/></g>')
        o.append(''.join(f'<circle cx="{-30 + i * 23}" cy="{44 + (i % 2) * 6}" r="4" fill="#e8c860"/>' for i in range(6)))
        return f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})">{"".join(o)}</g>'
    if k == 'cam_moc':   # 11/12: MÁNG GỖ có nắm CÁM MỐC xanh lốm đốm, hơi chua bốc lên (vệt lượn)
        o = [f'<path d="M-150 -70 h300 l-24 70 h-252 Z" fill="#7a5a32" stroke="{K}" stroke-width="6"/>',
             f'<path d="M-120 -70 Q-40 -120 40 -96 Q100 -110 130 -70 Z" fill="#b8a870" stroke="{K}" stroke-width="5"/>']
        o.append(''.join(f'<circle cx="{-100 + (i * 37) % 220}" cy="{-80 - (i * 13) % 26}" r="{6 + i % 3 * 2}" fill="#5a8a4a"/>' for i in range(12)))
        o.append(''.join(f'<path d="M{-60 + i * 50} {_f(-130 - (ts * 40 + i * 30) % 60)} q12 -14 0 -28 q-12 -14 0 -28" stroke="#7a9a5a" stroke-width="5" fill="none" opacity=".7"/>' for i in range(3)))
        return f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})">{"".join(o)}</g>'
    if k == 'khuy':   # 11/12: CHIẾC KHUY ÁO BẰNG ĐỒNG nằm trong cỏ ướt sương, lóe sáng
        g = .5 + .5 * math.sin(ts * 4); a = 4 * math.sin(ts * 2)
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})">'
                + ''.join(f'<path d="M{-120 + i * 24} 20 q{_f(a)} -40 {_f(6 + a)} -66" stroke="#4f8a3a" stroke-width="6" fill="none" stroke-linecap="round"/>' for i in range(11))
                + f'<circle cx="0" cy="-20" r="44" fill="#c8963a" stroke="{K}" stroke-width="6"/><circle cx="0" cy="-20" r="30" fill="none" stroke="#8a6020" stroke-width="4"/>'
                + ''.join(f'<circle cx="{dx}" cy="{-20 + dy}" r="6" fill="#4a3010"/>' for dx, dy in ((-10, -10), (10, -10), (-10, 10), (10, 10)))
                + f'<path d="M-24 -44 q12 -10 26 -8" stroke="#fff4c8" stroke-width="6" fill="none" opacity="{_f(g)}"/>'
                + f'<path d="M50 -70 l8 -20 l8 20 l20 8 l-20 8 l-8 20 l-8 -20 l-20 -8 Z" fill="#fff4c8" opacity="{_f(g)}"/>'
                + ''.join(f'<circle cx="{-90 + i * 40}" cy="{-30 - (i % 3) * 14}" r="4" fill="#d8eef8" opacity=".8"/>' for i in range(5)) + '</g>')
    if k == 'dau_chan':   # 11/12 (lượt 10:23): luống đất ướt sương có 3 DẤU CHÂN TRẦN + que tre đo đặt dọc, có vạch khắc ở gót
        g = .5 + .5 * math.sin(ts * 3)
        o = [f'<ellipse cx="0" cy="-20" rx="270" ry="66" fill="#9a7448"/>',
             f'<path d="M-240 -48 Q0 -60 240 -48 M-250 -10 Q0 -2 250 -10" stroke="#7a5a36" stroke-width="5" fill="none" opacity=".7"/>']
        o += [f'<path d="M{-250 + i * 50} {-30 + (i % 2) * 30} q{_f(2 * math.sin(ts * 2 + i))} -22 4 -34" stroke="#4f8a3a" stroke-width="5" fill="none" stroke-linecap="round"/>' for i in range(0, 11, 2)]
        for j, (fx, fy, r) in enumerate(((-170, -20, -8), (-40, -46, 6), (90, -16, -6))):
            o.append(f'<g transform="translate({fx} {fy}) rotate({r + 90})"><ellipse cx="0" cy="0" rx="34" ry="15" fill="#3e2a18" stroke="#2a1a0c" stroke-width="3"/>'
                     + ''.join(f'<circle cx="{40 + (2 - abs(i - 2)) * 2}" cy="{-14 + i * 7}" r="{5 - i * .5:.1f}" fill="#4a3420"/>' for i in range(5)) + '</g>')
        o.append(f'<g transform="rotate(-4)"><rect x="-170" y="40" width="300" height="14" rx="5" fill="#c8b060" stroke="{K}" stroke-width="4"/>'
                 + ''.join(f'<path d="M{-150 + i * 40} 40 v14" stroke="#6a5a2a" stroke-width="3"/>' for i in range(7))
                 + f'<path d="M96 32 v30" stroke="#c8302a" stroke-width="7" opacity="{_f(.5 + .5 * g)}"/></g>')
        o.append(''.join(f'<circle cx="{-220 + i * 52}" cy="{-60 + (i % 3) * 22}" r="4" fill="#d8eef8" opacity=".8"/>' for i in range(9)))
        return f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})">{"".join(o)}</g>'
    if k == 'goi_la':   # 11/12 (lượt 10:23): GÓI LÁ CHUỐI buộc lạt chữ thập (gói bằng chứng cám mốc), hơi chua bốc lên
        b = 3 * math.sin(ts * 2)
        return (f'<g transform="translate({_f(x)} {_f(y + b)}) scale({_f(s)})"><ellipse cx="0" cy="8" rx="120" ry="12" fill="#00000030"/>'
                f'<path d="M-110 0 Q-120 -90 -40 -110 Q60 -126 110 -80 Q130 -30 104 0 Z" fill="#6aa04a" stroke="{K}" stroke-width="6"/>'
                f'<path d="M-90 -20 Q0 -60 96 -30 M-80 -60 Q10 -96 90 -70" stroke="#4a7a32" stroke-width="4" fill="none"/>'
                f'<path d="M-4 -118 Q6 -60 -2 2 M-116 -44 Q0 -58 120 -40" stroke="#c8a860" stroke-width="10" fill="none"/>'
                f'<path d="M-2 -118 l-14 -26 M-2 -118 l16 -24" stroke="#c8a860" stroke-width="7"/>'
                + ''.join(f'<path d="M{-50 + i * 50} {_f(-140 - (ts * 40 + i * 30) % 60)} q12 -14 0 -28 q-12 -14 0 -28" stroke="#7a9a5a" stroke-width="5" fill="none" opacity=".7"/>' for i in range(3)) + '</g>')
    if k == 'can_don':   # 11/12: CÂN ĐÒN – đòn gỗ treo dây giữa, đầu trái móc rọ lợn, đầu phải quả cân đung đưa
        a = 3 * math.sin(ts * 1.6)
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})"><path d="M0 -330 V-260" stroke="#6a4a2a" stroke-width="6"/>'
                f'<g transform="rotate({_f(a)} 0 -260)"><rect x="-200" y="-268" width="400" height="16" rx="6" fill="#a8743a" stroke="{K}" stroke-width="5"/>'
                + ''.join(f'<path d="M{20 + i * 30} -268 v8" stroke="{K}" stroke-width="3"/>' for i in range(6))
                + f'<path d="M-190 -252 V-180" stroke="#6a4a2a" stroke-width="5"/>'
                f'<path d="M-260 -40 Q-280 -120 -250 -180 Q-190 -200 -130 -180 Q-100 -120 -120 -40 Z" fill="none" stroke="#9a7838" stroke-width="7"/>'
                f'<ellipse cx="-190" cy="-96" rx="52" ry="34" fill="#f0b8b0" stroke="{K}" stroke-width="5"/><circle cx="-150" cy="-104" r="4" fill="{K}"/>'
                + ''.join(f'<path d="M{-250 + i * 30} -180 Q{-256 + i * 30} -110 {-246 + i * 30} -40" fill="none" stroke="#b8944a" stroke-width="5"/>' for i in range(5))
                + f'<path d="M150 -252 V-190" stroke="#6a4a2a" stroke-width="4"/><path d="M128 -190 h44 l8 40 h-60 Z" fill="#6a6a70" stroke="{K}" stroke-width="5"/></g></g>')
    if k == 'trau_cau':   # 12/12 (lượt 00:23): MÂM TRẦU CAU – mâm gỗ sơn đỏ, lá trầu xếp quạt, buồng cau xanh, phủ khăn đỏ một góc, buộc lạt đỏ
        b = 2 * math.sin(ts * 1.5)
        leaves = ''.join(f'<path d="M0 -60 Q{-40 + i * 20} -150 {-10 + i * 18} -190 Q{30 + i * 16} -150 0 -60 Z" fill="{("#4a9a3a", "#5aaa48")[i % 2]}" stroke="{K}" stroke-width="4" transform="rotate({-50 + i * 20} 0 -60) translate(-60 0)"/>' for i in range(6))
        nuts = ''.join(f'<ellipse cx="{40 + (i % 4) * 30}" cy="{-90 - (i // 4) * 30 + b}" rx="17" ry="20" fill="#6ab04a" stroke="{K}" stroke-width="4"/>' for i in range(8))
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})"><ellipse cx="0" cy="14" rx="190" ry="16" fill="#00000030"/>'
                f'<path d="M-180 -40 L180 -40 L160 0 L-160 0 Z" fill="#a82a22" stroke="{K}" stroke-width="6"/>'
                f'<path d="M-150 0 v18 M150 0 v18" stroke="{K}" stroke-width="10"/>{leaves}{nuts}'
                f'<path d="M30 -150 Q100 -170 170 -150" stroke="#3a7a2a" stroke-width="6" fill="none"/>'
                f'<path d="M-180 -40 Q-150 -90 -90 -60 L-120 -40 Z" fill="#d8342a" stroke="{K}" stroke-width="4"/>'
                f'<path d="M-130 -40 Q-60 -110 0 -40 M-60 -40 Q30 -100 100 -40" stroke="#e8483a" stroke-width="6" fill="none"/></g>')
    if k == 'khung_cui':   # 12/12: KHUNG CỬI gỗ – 2 cột, xà trên/dưới, sợi dọc căng, tấm vải dệt dài dần, con thoi chạy qua lại
        w = 40 + 90 * ((ts * 0.25) % 1)
        tx = 120 * math.sin(ts * 3)
        warp = ''.join(f'<path d="M{-140 + i * 20} -300 V-60" stroke="#e8dcc0" stroke-width="3"/>' for i in range(15))
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})"><ellipse cx="0" cy="10" rx="200" ry="16" fill="#00000030"/>'
                f'<path d="M-170 0 V-340 M170 0 V-340" stroke="#7a5230" stroke-width="20" stroke-linecap="round"/>'
                f'<path d="M-180 -310 H180 M-180 -60 H180" stroke="#8a6238" stroke-width="16" stroke-linecap="round"/>{warp}'
                f'<rect x="-145" y="{_f(-60 - w)}" width="290" height="{_f(w)}" fill="#3a5a8a" stroke="{K}" stroke-width="4"/>'
                + ''.join(f'<path d="M-145 {_f(-66 - j * 12)} H145" stroke="#5a7aaa" stroke-width="3"/>' for j in range(int(w // 12)))
                + f'<g transform="translate({_f(tx)} {_f(-66 - w)})"><path d="M-36 0 Q0 -14 36 0 Q0 14 -36 0 Z" fill="#c8944a" stroke="{K}" stroke-width="4"/></g>'
                f'<path d="M-200 -20 H200" stroke="#6a4a2a" stroke-width="12"/></g>')
    if k == 'noi_chao':   # 13/12 (lượt 00:23, Vợ nhặt): NỒI ĐẤT trên ba hòn đầu rau, lửa rơm bập bùng, hơi nóng bốc, đôi đũa cả gác miệng nồi
        fl = 8 * math.sin(ts * 11); st = (ts * 30) % 60
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})"><ellipse cx="0" cy="8" rx="150" ry="14" fill="#00000030"/>'
                f'<path d="M-60 0 q30 {_f(-60 - fl)} 60 -20 q20 {_f(-50 + fl)} 50 -6 q14 -30 30 6 Z" fill="#ff9a2a" stroke="#c85a10" stroke-width="3"/>'
                f'<path d="M-30 0 q20 {_f(-34 + fl)} 34 -4 q14 -26 26 4 Z" fill="#ffe04a"/>'
                + ''.join(f'<path d="M{a - 26} 4 L{a - 18} -46 L{a + 18} -46 L{a + 26} 4 Z" fill="#8a7a6a" stroke="{K}" stroke-width="5"/>' for a in (-110, 0, 110))
                + f'<path d="M-120 -46 Q-140 -150 -80 -190 L80 -190 Q140 -150 120 -46 Z" fill="#6a4a32" stroke="{K}" stroke-width="6"/>'
                f'<ellipse cx="0" cy="-190" rx="84" ry="18" fill="#3a2a1c" stroke="{K}" stroke-width="5"/><ellipse cx="0" cy="-188" rx="70" ry="11" fill="#e8dcc0"/>'
                f'<path d="M-90 -210 L100 -170" stroke="#c8a060" stroke-width="7" stroke-linecap="round"/>'
                + ''.join(f'<path d="M{dx} {_f(-210 - st - i * 20)} q12 -14 0 -28 q-12 -14 0 -28" stroke="#ffffff" stroke-width="5" fill="none" opacity="{_f(max(0, .7 - (st + i * 20) / 90))}"/>' for i, dx in enumerate((-40, 0, 40)))
                + '</g>')
    if k == 'chia_gao':   # 13/12 (lượt 00:23, Vợ nhặt): MẸT TRE, gạo chia thành 7 nắm nhỏ (mỗi nắm một ngày), nắm thứ n sáng nhấp nháy, bơ (lon) gạo cạnh mẹt
        hi = int(ts * 1.5) % 7
        heaps = ''.join(f'<ellipse cx="{-150 + i * 50}" cy="{-18 - (8 if i == hi else 0)}" rx="22" ry="12" fill="{"#fff8e0" if i == hi else "#efe6cc"}" stroke="{K}" stroke-width="3"/>'
                        f'<text x="{-150 + i * 50}" y="30" text-anchor="middle" font-family="Fira Sans" font-weight="800" font-size="20" fill="#6a1e14">{i + 1}</text>' for i in range(7))
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})"><ellipse cx="-0" cy="10" rx="210" ry="20" fill="#00000030"/>'
                f'<ellipse cx="0" cy="0" rx="200" ry="50" fill="#c8a060" stroke="{K}" stroke-width="6"/><ellipse cx="0" cy="-4" rx="180" ry="40" fill="#d8b878" stroke="#a88040" stroke-width="3"/>'
                + heaps + f'<g transform="translate(240 -10)"><rect x="-26" y="-60" width="52" height="66" rx="6" fill="#b8b8b0" stroke="{K}" stroke-width="5"/>'
                f'<ellipse cx="0" cy="-60" rx="26" ry="8" fill="#efe6cc" stroke="{K}" stroke-width="4"/><path d="M-26 -36 h52" stroke="#8a8a80" stroke-width="3"/></g></g>')
    if k == 'chum':   # 12/12: CHUM NƯỚC sành nâu, miệng loe, nước gợn, gáo dừa vắt miệng chum
        g = 4 * math.sin(ts * 2.4)
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})"><ellipse cx="0" cy="8" rx="130" ry="14" fill="#00000030"/>'
                f'<path d="M-80 -250 Q-150 -170 -120 -60 Q-100 0 0 4 Q100 0 120 -60 Q150 -170 80 -250 Z" fill="#8a5a3a" stroke="{K}" stroke-width="6"/>'
                f'<path d="M-110 -150 Q0 -130 110 -150" stroke="#6a4028" stroke-width="5" fill="none"/>'
                f'<ellipse cx="0" cy="-252" rx="92" ry="20" fill="#5a3a24" stroke="{K}" stroke-width="6"/>'
                f'<ellipse cx="0" cy="-250" rx="78" ry="13" fill="#6aaad0"/><path d="M-50 {_f(-250 + g / 2)} q25 -6 50 0 q25 6 50 0" stroke="#d8f0ff" stroke-width="3" fill="none"/>'
                f'<path d="M40 -262 L130 -300" stroke="#6a4a2a" stroke-width="8" stroke-linecap="round"/><path d="M20 -262 a26 18 0 0 0 52 0 Z" fill="#7a5030" stroke="{K}" stroke-width="4"/></g>')
    if k == 'xe_thoc':   # 12/12 (lượt 10:23, Vợ nhặt): XE BÒ chở BAO THÓC – sàn gỗ, 2 bánh gỗ to có nan quay, 4 bao tải buộc miệng, càng xe chĩa trái
        r = 4 * math.sin(ts * 1.2)
        spokes = ''.join(f'<path d="M0 0 L{_f(62 * math.cos(math.radians(r + i * 45)))} {_f(62 * math.sin(math.radians(r + i * 45)))}" stroke="#6a4a2a" stroke-width="6"/>' for i in range(8))
        bags = ''.join(f'<path d="M{-150 + i * 76} -110 Q{-156 + i * 76} -190 {-118 + i * 76} -196 Q{-80 + i * 76} -190 {-86 + i * 76} -110 Z" fill="#d8c08a" stroke="{K}" stroke-width="5"/>'
                       f'<path d="M{-128 + i * 76} -196 l10 -16 l10 16" fill="#c8ac6a" stroke="{K}" stroke-width="4"/>' for i in range(4))
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})"><ellipse cx="0" cy="6" rx="210" ry="14" fill="#00000030"/>'
                f'<path d="M-170 -110 H170 V-80 H-170 Z" fill="#9a6a3a" stroke="{K}" stroke-width="6"/>{bags}'
                f'<path d="M-170 -96 L-330 -70" stroke="#7a5230" stroke-width="12" stroke-linecap="round"/>'
                f'<path d="M-170 -84 L-330 -56" stroke="#7a5230" stroke-width="10" stroke-linecap="round"/>'
                f'<g transform="translate(0 -62)"><circle r="64" fill="none" stroke="#5a3a1e" stroke-width="12"/>{spokes}<circle r="12" fill="#5a3a1e" stroke="{K}" stroke-width="3"/></g></g>')
    if k == 'banh_duc':   # 12/12 (lượt 10:23, Vợ nhặt): BỐN BÁT BÁNH ĐÚC trên mẹt tre – bánh trắng ngà, nước mắm, hơi nóng bốc lên
        st = ''.join(f'<path d="M{-120 + i * 80} -40 q{_f(-8 + 4 * math.sin(ts * 2 + i))} -20 0 -40 q{_f(8 + 4 * math.sin(ts * 2 + i))} -18 0 -36" stroke="#e8e4dc" stroke-width="5" fill="none" opacity=".8"/>' for i in range(4))
        bowls = ''.join(f'<g transform="translate({-120 + i * 80} 0)"><path d="M-34 -24 H34 Q30 10 0 12 Q-30 10 -34 -24 Z" fill="#f1ece0" stroke="{K}" stroke-width="4"/>'
                        f'<ellipse cx="0" cy="-24" rx="34" ry="9" fill="#e6dcc0" stroke="{K}" stroke-width="3"/><path d="M-14 -26 h10 M4 -24 h12" stroke="#b8a070" stroke-width="3"/></g>' for i in range(4))
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})"><ellipse cx="0" cy="22" rx="200" ry="26" fill="#b8944a" stroke="{K}" stroke-width="5"/>'
                f'<ellipse cx="0" cy="18" rx="180" ry="18" fill="none" stroke="#9a7838" stroke-width="3"/>{st}{bowls}</g>')
    if k == 'thung_con':   # 12/12 (lượt 10:23): THÚNG CON đặt dưới đất (dùng chung hình đồ cầm tay 'thung' đã vẽ lại), có hai hào dầu đựng trong chai
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s * 2.2)}) translate(-78 164)">{V.DO["thung"]}</g>'
                f'<g transform="translate({_f(x + 120 * s)} {_f(y)}) scale({_f(s)})"><path d="M-16 0 V-60 Q-16 -76 -6 -82 V-100 H6 V-82 Q16 -76 16 -60 V0 Z" fill="#c8a85a" opacity=".85" stroke="{K}" stroke-width="4"/>'
                f'<rect x="-8" y="-112" width="16" height="12" fill="#8a5a2a" stroke="{K}" stroke-width="3"/></g>')
    if k == 'hu_giong':   # 13/12 (lượt 10:23, Vợ nhặt): HŨ SÀNH nhỏ đựng HẠT GIỐNG – miệng bịt lá chuối buộc lạt (lá hé dần), lớp tro xám trên miệng, mẹt con có thóc giống vàng, hạt bí trắng dẹt, hạt đỗ đen
        op = min(1.0, ts / 1.2); sh = 0.5 + 0.5 * math.sin(ts * 3)
        seeds = ''.join(f'<ellipse cx="{150 + (i % 6) * 22 - 55}" cy="{-14 - (i // 6) * 10}" rx="{9 if i % 3 == 1 else 7}" ry="{5 if i % 3 == 1 else 4}" '
                        f'fill="{("#e8c860", "#f4f0e0", "#2a2420")[i % 3]}" stroke="{K}" stroke-width="2" transform="rotate({(i * 37) % 60 - 30} {150 + (i % 6) * 22 - 55} {-14 - (i // 6) * 10})"/>' for i in range(18))
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})"><ellipse cx="40" cy="8" rx="230" ry="18" fill="#00000030"/>'
                f'<path d="M-70 -170 Q-120 -110 -100 -40 Q-84 4 -40 6 Q0 8 0 8 Q40 8 40 6 Q84 4 100 -40 Q120 -110 70 -170 Z" transform="translate(-60 0)" fill="#6a4a36" stroke="{K}" stroke-width="6"/>'
                f'<path d="M-160 -100 Q-60 -86 40 -100" stroke="#4a3022" stroke-width="5" fill="none"/>'
                f'<ellipse cx="-60" cy="-172" rx="74" ry="16" fill="#9a9a92" stroke="{K}" stroke-width="5"/>'
                f'<g transform="translate({_f(-60 - 130 * op)} {_f(-176 + 178 * op)}) rotate({_f(-12 * op)})"><path d="M-84 0 Q0 -30 84 0 Q0 18 -84 0 Z" fill="#5a9a3a" stroke="{K}" stroke-width="4"/>'
                f'<path d="M-80 0 H80" stroke="#3a7a2a" stroke-width="3"/></g>'
                f'<path d="M-134 -150 Q-60 -134 14 -150" stroke="#c8a060" stroke-width="7" fill="none"/>'
                f'<g opacity="{_f(op)}"><ellipse cx="150" cy="-10" rx="110" ry="26" fill="#c8a060" stroke="{K}" stroke-width="5"/>{seeds}'
                f'<circle cx="120" cy="-34" r="{_f(6 + 4 * sh)}" fill="#fff6c0" opacity="{_f(.5 + .5 * sh)}"/></g></g>')
    if k == 'u_mam':   # 13/12 (lượt 10:23): THỬ NẢY MẦM – giẻ ướt trải trên đĩa sành, 10 hạt bí, 7 hạt nhú mầm trắng dài dần (3 hạt lép không nhú)
        gr = min(1.0, ts / 2.0)
        seeds = ''
        for i in range(10):
            cx = -120 + (i % 5) * 60; cy = -34 + (i // 5) * 36
            seeds += f'<ellipse cx="{cx}" cy="{cy}" rx="16" ry="9" fill="#f4eed8" stroke="{K}" stroke-width="3"/>'
            if i not in (3, 6, 9):
                seeds += f'<path d="M{cx + 14} {cy} q{_f(14 * gr)} {_f(-6 * gr)} {_f(22 * gr)} {_f(-22 * gr)}" stroke="#fffdf0" stroke-width="6" fill="none" stroke-linecap="round"/>'
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})"><ellipse cx="0" cy="14" rx="200" ry="20" fill="#00000030"/>'
                f'<ellipse cx="0" cy="0" rx="190" ry="56" fill="#8a6a4a" stroke="{K}" stroke-width="6"/>'
                f'<path d="M-160 -14 Q-150 -60 -100 -66 L120 -66 Q170 -50 162 -6 Q150 28 100 30 L-120 30 Q-162 22 -160 -14 Z" fill="#b8c4c8" stroke="#6a7a80" stroke-width="4"/>'
                f'<path d="M-140 -40 q40 8 80 0 q40 -8 80 0 q40 8 80 0" stroke="#d8e4ea" stroke-width="3" fill="none"/>{seeds}</g>')
    if k == 'noi_cam':   # 14/12 (lượt 00:23, Vợ nhặt tập 4): NỒI CÁM "chè khoán" – nồi gang đen, cám nâu xám sền sệt sủi bọt chậm, cái môi gỗ khuấy vòng, hơi bốc nghi ngút, bát sành cạnh nồi
        a = math.radians(ts * 120); mx = 34 * math.cos(a); st = (ts * 26) % 60
        bub = ''.join(f'<circle cx="{-50 + i * 34}" cy="-186" r="{_f(3 + 5 * abs(math.sin(ts * 1.7 + i * 1.3)))}" fill="#8a7a5a" stroke="#4a3e2a" stroke-width="2"/>' for i in range(4))
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})"><ellipse cx="40" cy="8" rx="210" ry="16" fill="#00000030"/>'
                f'<path d="M-124 -180 Q-136 -70 -96 -20 Q-60 6 0 6 Q60 6 96 -20 Q136 -70 124 -180 Z" fill="#2a2622" stroke="{K}" stroke-width="6"/>'
                f'<path d="M-130 -150 h-26 M130 -150 h26" stroke="#1a1816" stroke-width="12" stroke-linecap="round"/>'
                f'<path d="M-100 -60 Q0 -40 100 -60" stroke="#4a4440" stroke-width="4" fill="none"/>'
                f'<ellipse cx="0" cy="-182" rx="126" ry="24" fill="#1a1816" stroke="{K}" stroke-width="5"/><ellipse cx="0" cy="-180" rx="112" ry="16" fill="#7a6a4a"/>'
                f'<path d="M-80 -182 q20 -5 40 0 q20 5 40 0 q20 -5 40 0" stroke="#9a8a62" stroke-width="3" fill="none"/>{bub}'
                f'<path d="M{_f(mx)} -184 L{_f(mx + 60)} -300" stroke="#a8804a" stroke-width="9" stroke-linecap="round"/><ellipse cx="{_f(mx)}" cy="-184" rx="16" ry="7" fill="#8a6a3a" stroke="{K}" stroke-width="3"/>'
                + ''.join(f'<path d="M{dx} {_f(-206 - st - i * 20)} q12 -14 0 -28 q-12 -14 0 -28" stroke="#e8e4dc" stroke-width="5" fill="none" opacity="{_f(max(0, .7 - (st + i * 20) / 90))}"/>' for i, dx in enumerate((-50, 0, 50)))
                + f'<g transform="translate(200 0)"><path d="M-44 -40 H44 Q40 4 0 6 Q-40 4 -44 -40 Z" fill="#c8bca0" stroke="{K}" stroke-width="4"/><ellipse cx="0" cy="-40" rx="44" ry="11" fill="#6a5a3e" stroke="{K}" stroke-width="3"/></g></g>')
    if k == 'rang_cam':   # 14/12 (lượt 00:23, Vợ nhặt tập 4): RANG CÁM – chảo đất trên ba hòn đầu rau, lửa nhỏ, cám chuyển dần từ xám sang vàng nâu, đôi đũa đảo qua lại, hơi thơm lượn sóng
        p = min(1.0, ts / 2.5); fl = 6 * math.sin(ts * 11); dx = 40 * math.sin(ts * 3)
        c0 = (0x8a, 0x80, 0x6a); c1 = (0xc0, 0x8a, 0x3a)
        col = '#%02x%02x%02x' % tuple(int(c0[i] + (c1[i] - c0[i]) * p) for i in range(3))
        grains = ''.join(f'<circle cx="{-90 + (i * 37) % 180}" cy="{-118 + (i * 13) % 14}" r="3" fill="#6a4a1a" opacity="{_f(.3 + .6 * p)}"/>' for i in range(16))
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})"><ellipse cx="0" cy="8" rx="160" ry="14" fill="#00000030"/>'
                f'<path d="M-40 0 q20 {_f(-34 - fl)} 40 -10 q16 {_f(-30 + fl)} 36 -4 q10 -20 20 4 Z" fill="#ff9a2a" stroke="#c85a10" stroke-width="3"/>'
                + ''.join(f'<path d="M{a - 22} 4 L{a - 16} -40 L{a + 16} -40 L{a + 22} 4 Z" fill="#8a7a6a" stroke="{K}" stroke-width="5"/>' for a in (-100, 0, 100))
                + f'<path d="M-150 -110 Q-130 -40 0 -40 Q130 -40 150 -110 Z" fill="#7a5032" stroke="{K}" stroke-width="6"/>'
                f'<ellipse cx="0" cy="-112" rx="150" ry="22" fill="#4a3020" stroke="{K}" stroke-width="5"/><ellipse cx="0" cy="-114" rx="128" ry="14" fill="{col}"/>{grains}'
                f'<path d="M{_f(dx - 20)} -116 L{_f(dx + 60)} -250 M{_f(dx)} -116 L{_f(dx + 84)} -244" stroke="#c8a060" stroke-width="7" stroke-linecap="round"/>'
                + ''.join(f'<path d="M{-80 + i * 60} {_f(-140 - ((ts * 24 + i * 15) % 50))} q14 -12 0 -24 q-14 -12 0 -24" stroke="#f0d890" stroke-width="4" fill="none" opacity="{_f(p * .7)}"/>' for i in range(3))
                + '</g>')
    if k == 'trong_dinh':   # 14/12 (lượt 10:23, Vợ nhặt tập 5): TRỐNG ĐÌNH – trống da treo trên giá gỗ, dùi gõ nhịp dồn, mặt trống rung, sóng âm vòng cung lan ra
        hit = (ts * 3.2) % 1.0; bt = max(0.0, 1 - hit * 4); da = 14 - 60 * min(1.0, abs(hit - .05) * 3)
        jig = 3 * bt * math.sin(ts * 90)
        waves = ''.join(f'<path d="M{_f(120 + r)} {_f(-170 - r * .8)} Q{_f(150 + r * 1.3)} -150 {_f(120 + r)} {_f(-130 + r * .8)}" stroke="#fff2b0" stroke-width="{_f(9 - 2 * i)}" fill="none" opacity="{_f(max(0, 1.0 - r / 200))}"/>'
                        for i, r in enumerate(((hit * 140 + j * 47) % 140 for j in range(3))))
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})"><ellipse cx="0" cy="8" rx="200" ry="16" fill="#00000030"/>'
                f'<path d="M-150 0 V-300 M150 0 V-300 M-170 -300 H170" stroke="#6a3a1a" stroke-width="16" stroke-linecap="round"/>'
                f'<path d="M-170 -300 H170" stroke="{K}" stroke-width="4"/><path d="M-60 -296 L-40 -250 M60 -296 L40 -250" stroke="#3a2a1a" stroke-width="5"/>'
                f'<g transform="translate({_f(jig)} 0)"><path d="M-100 -250 Q-120 -150 -100 -50 L100 -50 Q120 -150 100 -250 Z" fill="#a83a2a" stroke="{K}" stroke-width="6"/>'
                f'<path d="M-104 -230 H104 M-104 -70 H104" stroke="#e8c860" stroke-width="5"/>'
                + ''.join(f'<circle cx="{-90 + i * 30}" cy="-230" r="4" fill="#e8c860"/><circle cx="{-90 + i * 30}" cy="-70" r="4" fill="#e8c860"/>' for i in range(7))
                + f'<ellipse cx="102" cy="-150" rx="{_f(18 + 3 * bt)}" ry="100" fill="#e8d8b0" stroke="{K}" stroke-width="5"/></g>'
                f'<g transform="rotate({_f(da)} 230 -60)"><path d="M230 -60 L130 -150" stroke="#c8a060" stroke-width="12" stroke-linecap="round"/><circle cx="130" cy="-150" r="13" fill="#8a5a2a" stroke="{K}" stroke-width="4"/></g>'
                f'{waves}</g>')
    if k == 'ruong_day':   # 14/12 (lượt 10:23, Vợ nhặt tập 5): RUỘNG LÚA BỊ NHỔ TRỒNG ĐAY – bên trái khóm lúa xanh đang đứng + mấy khóm bị nhổ nằm rạp rễ trơ, bên phải hàng cây đay thân thẳng cao, lá xẻ chân vịt đung đưa
        sw = 5 * math.sin(ts * 2.2)
        lua = ''.join(f'<path d="M{-230 + i * 34} 0 q{_f(-6 + sw * .4)} -50 {_f(-14 + sw)} -96 M{-230 + i * 34} 0 q6 -46 {_f(16 + sw)} -88 M{-230 + i * 34} 0 q0 -54 {_f(sw * .6)} -104" stroke="#5aa03a" stroke-width="5" fill="none"/>' for i in range(3))
        nho_lua = ''.join(f'<g transform="translate({-110 + i * 50} -6) rotate({80 + i * 8})"><path d="M0 0 q-4 -50 -10 -90 M0 0 q6 -46 14 -84" stroke="#a8a84a" stroke-width="5" fill="none"/><path d="M0 0 l-10 14 M0 0 l4 16 M0 0 l12 12" stroke="#6a4a2a" stroke-width="4"/></g>' for i in range(2))
        day = ''
        for i in range(4):
            bx = 40 + i * 62; h = 230 + (i * 23) % 40; sx = sw * (1 + i * .2)
            day += f'<path d="M{bx} 0 Q{_f(bx + sx * .5)} {-h / 2} {_f(bx + sx)} {-h}" stroke="#4a7a2a" stroke-width="7" fill="none"/>'
            for j in range(3):
                ly = -h * (.45 + j * .2); lx = bx + sx * (.45 + j * .2)
                day += ''.join(f'<path d="M{_f(lx)} {_f(ly)} l{_f(30 * math.cos(math.radians(a)))} {_f(-30 * math.sin(math.radians(a)))}" stroke="#3a8a3a" stroke-width="9" stroke-linecap="round"/>' for a in (20, 60, 120, 160))
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})"><path d="M-280 -6 Q0 -30 300 -6 L300 20 L-280 20 Z" fill="#7a6040" stroke="{K}" stroke-width="5"/>'
                f'<path d="M-280 4 H300" stroke="#9ab8c8" stroke-width="4" opacity=".7"/>{lua}{nho_lua}{day}</g>')
    if k == 'ho_bi':   # 14/12 (lượt 10:23, Vợ nhặt tập 5): HỐ GIEO BÍ – 3 hố đất xới tơi có lớp tro xám + rơm mục vàng, hạt bí nứt nanh đặt rễ chúc xuống, mầm nhú dần, giàn tre dựng sau
        gr = min(1.0, ts / 2.2)
        hos = ''
        for i, hx in enumerate((-150, 0, 150)):
            hos += (f'<ellipse cx="{hx}" cy="-10" rx="64" ry="20" fill="#5a3e26" stroke="{K}" stroke-width="5"/><ellipse cx="{hx}" cy="-14" rx="48" ry="12" fill="#8a8a82"/>'
                    f'<path d="M{hx - 40} -16 q14 -8 28 0 M{hx + 6} -12 q14 -8 28 0" stroke="#c8a860" stroke-width="4" fill="none"/>'
                    f'<path d="M{hx} -16 q{_f(-4 * gr)} {_f(-30 * gr)} {_f(2 * gr)} {_f(-52 * gr)}" stroke="#7ac04a" stroke-width="6" fill="none"/>'
                    f'<ellipse cx="{_f(hx + 2 * gr - 10 * gr)}" cy="{_f(-16 - 54 * gr)}" rx="{_f(4 + 12 * gr)}" ry="{_f(3 + 7 * gr)}" fill="#8ad05a" stroke="{K}" stroke-width="2"/>'
                    f'<ellipse cx="{_f(hx + 10 * gr)}" cy="{_f(-16 - 56 * gr)}" rx="{_f(4 + 12 * gr)}" ry="{_f(3 + 7 * gr)}" fill="#8ad05a" stroke="{K}" stroke-width="2"/>')
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})"><ellipse cx="0" cy="10" rx="240" ry="22" fill="#00000030"/>'
                f'<path d="M-230 -10 V-250 M-80 -10 V-260 M80 -10 V-260 M230 -10 V-250 M-240 -240 H240 M-240 -170 H240" stroke="#b8a060" stroke-width="9" stroke-linecap="round"/>'
                f'<path d="M-240 -240 L-80 -170 L80 -240 L230 -170" stroke="#8a7040" stroke-width="4" fill="none"/>{hos}</g>')
    if k == 'hom_khoai':   # 14/12 (lượt 10:23, Vợ nhặt tập 5): HOM KHOAI LANG – luống đất vun, 4 hom khoai cắm chéo, mỗi hom 3 đốt lá tim, lá rung nhẹ; bó dây khoai bên cạnh
        sw = 4 * math.sin(ts * 2.5)
        homs = ''
        for i in range(4):
            bx = -150 + i * 90
            homs += f'<path d="M{bx} -14 L{bx + 40} -80" stroke="#7a3a5a" stroke-width="6"/>'
            for j in range(3):
                lx = bx + 14 + j * 13; ly = -34 - j * 22
                homs += f'<path d="M{lx} {ly} l14 -8" stroke="#5a8a3a" stroke-width="3"/><path d="M{_f(lx + 14)} {ly - 8} q{_f(14 + sw)} -18 0 -30 q{_f(-14 + sw)} 12 0 30 Z" fill="#4a9a3a" stroke="{K}" stroke-width="2"/>'
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})"><path d="M-220 0 Q-200 -30 0 -32 Q200 -30 220 0 Z" fill="#6a4a2e" stroke="{K}" stroke-width="5"/>{homs}'
                f'<g transform="translate(200 -10)"><ellipse cx="0" cy="0" rx="60" ry="22" fill="#3a7a2a" stroke="{K}" stroke-width="4"/><path d="M-40 -4 q40 -16 80 0 M-30 6 q30 -12 60 0" stroke="#7a3a5a" stroke-width="4" fill="none"/></g></g>')
    if k == 'dan_ro':   # 15/12 (lượt 00:23, Vợ nhặt tập 6): RỔ ĐANG ĐAN – lòng rổ tròn nan dọc toả ra, nan ngang đan vòng dần lên trong 2,4 s, hai bàn tay tròn luồn nan qua lại, nan thừa chĩa ra mép
        gr = min(1.0, ts / 2.4); n = 2 + int(gr * 6)
        doc = ''.join(f'<path d="M0 -40 L{_f(150 * math.cos(math.radians(a)))} {_f(-40 + 60 * math.sin(math.radians(a)) - 30)}" stroke="#d8b878" stroke-width="7" stroke-linecap="round"/>'
                      for a in range(0, 360, 24))
        vong = ''.join(f'<ellipse cx="0" cy="-40" rx="{30 + i * 15}" ry="{12 + i * 6}" fill="none" stroke="{"#c8a060" if i % 2 else "#e8cc8a"}" stroke-width="8" stroke-dasharray="18 10" stroke-dashoffset="{i * 14}"/>' for i in range(n))
        hx = 40 * math.sin(ts * 5); hy = 6 * math.cos(ts * 5)
        tay = (f'<circle cx="{_f(-60 - hx)}" cy="{_f(-60 + hy)}" r="20" fill="#d8a878" stroke="{K}" stroke-width="5"/>'
               f'<circle cx="{_f(60 + hx)}" cy="{_f(-60 - hy)}" r="20" fill="#d8a878" stroke="{K}" stroke-width="5"/>'
               f'<path d="M{_f(60 + hx)} {_f(-60 - hy)} q40 -30 90 -20" stroke="#e8cc8a" stroke-width="6" fill="none"/>')
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})"><ellipse cx="0" cy="10" rx="190" ry="20" fill="#00000030"/>'
                f'<ellipse cx="0" cy="-40" rx="156" ry="64" fill="#b89058" stroke="{K}" stroke-width="5" opacity=".55"/>{doc}{vong}{tay}</g>')
    if k == 'bo_nan':   # 15/12 (lượt 00:23, Vợ nhặt tập 6): CHẺ NAN – đoạn tre già nằm ngang, dao chẻ nhịp xuống, bó nan tre vàng buộc lạt chữ thập dựng nghiêng bên phải, nan vụn trên đất
        cut = abs(math.sin(ts * 3));
        nan = ''.join(f'<path d="M{110 + i * 9} 0 L{150 + i * 11} -230" stroke="{"#e8cc8a" if i % 2 else "#d0b070"}" stroke-width="8" stroke-linecap="round"/>' for i in range(8))
        vun = ''.join(f'<path d="M{-200 + i * 37} {6 - (i * 13) % 10} l{20 + (i * 7) % 14} {-4 + (i % 3) * 3}" stroke="#d8b878" stroke-width="4"/>' for i in range(8))
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})"><ellipse cx="0" cy="10" rx="240" ry="20" fill="#00000030"/>{vun}'
                f'<rect x="-230" y="-56" width="300" height="40" rx="18" fill="#9aa84a" stroke="{K}" stroke-width="5"/>'
                f'<path d="M-170 -56 V-16 M-60 -56 V-16 M40 -56 V-16" stroke="#6a7a2a" stroke-width="5"/>'
                f'<path d="M70 -36 L{_f(-40 + 30 * cut)} -36" stroke="#f0e0a8" stroke-width="5"/>'
                f'<g transform="translate(70 {_f(-70 - 30 * cut)})"><path d="M0 0 L40 -10 L46 14 L0 20 Z" fill="#b8c0c8" stroke="{K}" stroke-width="4"/><path d="M40 2 L90 -4" stroke="#6a4a2a" stroke-width="12" stroke-linecap="round"/></g>'
                f'{nan}<path d="M118 -80 L196 -96 M126 -170 L208 -186" stroke="#7a5a2a" stroke-width="6"/><path d="M130 -70 L190 -110 M130 -110 L190 -70" stroke="#7a5a2a" stroke-width="4"/></g>')
    if k == 'sap_ro':   # 15/12 (lượt 00:23, Vợ nhặt tập 6): GIAN RỔ Ở CHỢ – tấm phên trải đất, chồng 3 rổ, 1 thúng, 1 mẹt dựng, rổ mẫu treo cọc đung đưa, nắm khoai đổi hàng
        sw = 5 * math.sin(ts * 2)
        def ro(cx, cy, r, c): return (f'<path d="M{cx - r} {cy} Q{cx} {cy + r * .9} {cx + r} {cy} Z" fill="{c}" stroke="{K}" stroke-width="4"/>'
                                     f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{_f(r * .26)}" fill="#e8cc8a" stroke="{K}" stroke-width="4"/>'
                                     + ''.join(f'<path d="M{_f(cx - r * .8 + i * r * .4)} {cy + 4} l{_f(r * .06)} {_f(r * .5)}" stroke="#a88040" stroke-width="3"/>' for i in range(5)))
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})"><ellipse cx="0" cy="12" rx="260" ry="22" fill="#00000030"/>'
                f'<path d="M-250 0 L250 0 L230 24 L-230 24 Z" fill="#c8a868" stroke="{K}" stroke-width="5"/>'
                f'<path d="M-200 0 V24 M-120 0 V24 M-40 0 V24 M40 0 V24 M120 0 V24 M200 0 V24" stroke="#a08040" stroke-width="3"/>'
                + ro(-150, -20, 80, '#c8a060') + ro(-150, -50, 76, '#d0aa66') + ro(-150, -80, 72, '#c8a060')
                + f'<path d="M-40 -6 Q-40 -110 30 -110 Q100 -110 100 -6 Z" fill="#b89050" stroke="{K}" stroke-width="5"/><path d="M-30 -60 H90 M-20 -90 H80" stroke="#8a6a30" stroke-width="4"/>'
                f'<ellipse cx="190" cy="-90" rx="22" ry="86" fill="#d8b878" stroke="{K}" stroke-width="5"/>'
                f'<path d="M240 0 V-260" stroke="#6a4a2a" stroke-width="8"/><g transform="rotate({_f(sw)} 240 -250)"><path d="M240 -250 V-220" stroke="#6a4a2a" stroke-width="3"/>{ro(240, -200, 46, "#d8b070")}</g>'
                f'<ellipse cx="30" cy="-6" rx="20" ry="12" fill="#a0506a" stroke="{K}" stroke-width="3"/><ellipse cx="60" cy="-4" rx="18" ry="11" fill="#b0607a" stroke="{K}" stroke-width="3"/></g>')
    if k == 'nguoi_doi':   # 15/12 (lượt 10:23, Vợ nhặt tập 7): NHÓM NGƯỜI ĐI XIN ĂN ngồi nghỉ vệ đường (kiểu nhẹ) – 3 người áo vá ngồi sát nhau, thở chậm, chiếu cuộn + tay nải
        ng = [(-170, .80, dict(ao='#6a6a5a', quan='#5a5448', toc='khan', mau_toc='#4a4238', va=1), 'sleepy'), (10, .74, dict(ao='#7a6658', quan='#5a5448', toc='bac', va=1), 'sad'), (170, .80, dict(ao='#5a6468', quan='#5a5448', toc='ngan', va=1), 'normal')]
        o = ''.join(f'<g transform="translate({dx} {_f(2.5 * math.sin(ts * 1.6 + i))}) scale({-sc if i == 2 else sc} {sc})">{V.figure(cf, ex, ((ts + i) % 3.1) < .12 and ex != "sleepy", False, 0.0, "ngoi", ts + i, 4 * math.sin(ts * 1.1 + i))}</g>' for i, (dx, sc, cf, ex) in enumerate(ng))
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})"><ellipse cx="0" cy="6" rx="280" ry="22" fill="#00000030"/>{o}'
                f'<g transform="translate(-270 -18) rotate(-8)"><rect x="-70" y="-20" width="130" height="38" rx="18" fill="#d8bc78" stroke="{K}" stroke-width="5"/><ellipse cx="60" cy="-1" rx="12" ry="19" fill="#b89850" stroke="{K}" stroke-width="4"/><path d="M-40 -20 V18 M20 -20 V18" stroke="#7a5a2a" stroke-width="5"/></g>'
                f'<path d="M66 6 Q56 -44 92 -50 Q130 -44 120 6 Z" fill="#8a6a5a" stroke="{K}" stroke-width="5"/><path d="M82 -50 l-12 -14 M100 -50 l14 -14" stroke="{K}" stroke-width="7" stroke-linecap="round"/></g>')
    if k == 'chao_chia':   # 15/12 (lượt 10:23, Vợ nhặt tập 7): NỒI CHÁO CHIA PHẦN – nồi đất bốc hơi, gáo dừa đưa qua lại rót vào 4 bát sành, mỗi bát đầy dần tới NỬA bát
        n = 4; cyc = ts * 1.1; gi = min(n - 1, int(cyc)); gx = 40 + gi * 84; up = abs(math.sin(cyc * math.pi)); st = (ts * 28) % 60
        bat = ''
        for i in range(n):
            lv = max(0.0, min(1.0, (cyc - i) / .8)); bx = 40 + i * 84
            bat += (f'<path d="M{bx - 38} -44 H{bx + 38} Q{bx + 34} 0 {bx} 4 Q{bx - 34} 0 {bx - 38} -44 Z" fill="#d8ccb0" stroke="{K}" stroke-width="4"/>'
                    f'<ellipse cx="{bx}" cy="-44" rx="38" ry="11" fill="#8a7a5e" stroke="{K}" stroke-width="3"/>'
                    + (f'<ellipse cx="{bx}" cy="-40" rx="{_f(30 * lv)}" ry="{_f(7 * lv)}" fill="#f6ecd0"/><circle cx="{bx - 8}" cy="-41" r="{_f(3.5 * lv)}" fill="#e09a4a"/><circle cx="{bx + 10}" cy="-39" r="{_f(3.5 * lv)}" fill="#e09a4a"/>' if lv > 0 else ''))
        rot = (f'<path d="M{gx} {_f(-104 - 30 * up)} V-46" stroke="#f6ecd0" stroke-width="8" stroke-linecap="round"/>' if cyc < n else '')
        gao = (f'<g transform="translate({gx} {_f(-120 - 30 * up)})"><path d="M-26 -8 H26 Q22 22 0 22 Q-22 22 -26 -8 Z" fill="#6a4a2a" stroke="{K}" stroke-width="4"/><path d="M-22 -4 L-92 -52" stroke="#a8804a" stroke-width="9" stroke-linecap="round"/></g>')
        hoi = ''.join(f'<path d="M{-150 + dx} {_f(-190 - st - i * 20)} q12 -14 0 -28 q-12 -14 0 -28" stroke="#fff" stroke-width="5" fill="none" opacity="{_f(max(0, .7 - (st + i * 20) / 90))}"/>' for i, dx in enumerate((-40, 0, 40)))
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})"><ellipse cx="60" cy="8" rx="310" ry="18" fill="#00000030"/>'
                f'<path d="M-240 -160 Q-270 -40 -210 0 H-90 Q-30 -40 -60 -160 Z" fill="#7a5236" stroke="{K}" stroke-width="6"/><path d="M-246 -90 Q-150 -70 -54 -90" stroke="#5a3a24" stroke-width="4" fill="none"/>'
                f'<ellipse cx="-150" cy="-162" rx="94" ry="20" fill="#3a2a1c" stroke="{K}" stroke-width="5"/><ellipse cx="-150" cy="-160" rx="80" ry="13" fill="#f0e4c4"/>'
                f'<circle cx="-180" cy="-160" r="5" fill="#e09a4a"/><circle cx="-140" cy="-164" r="5" fill="#e09a4a"/><circle cx="-112" cy="-158" r="5" fill="#e09a4a"/>{hoi}{bat}{rot}{gao}</g>')
    if k == 'khoai_chia':   # 15/12 (lượt 10:23, Vợ nhặt tập 7): 7 CỦ KHOAI LANG trên mẹt, 3 củ tách dần sang trái (phần cho), 4 củ ở lại thúng bên phải (phần nhà)
        q = ease(ts / 1.8)
        def kh(cx, cy, r): return (f'<g transform="translate({_f(cx)} {_f(cy)}) rotate({r})"><path d="M-42 2 Q-26 -24 4 -20 Q34 -18 44 2 Q26 22 -2 20 Q-30 20 -42 2 Z" fill="#b0506c" stroke="{K}" stroke-width="4"/><path d="M-18 -8 q8 4 16 0 M8 6 q8 4 14 -1" stroke="#7a2e48" stroke-width="3" fill="none"/></g>')
        trai = ''.join(kh(60 + i * 40 - q * (250 - i * 10), -52 - (i % 2) * 18 + q * 22, -12 + i * 14) for i in range(3))
        phai = ''.join(kh(60 + i * 54, -34 - (i % 2) * 22, 10 - i * 9) for i in range(4))
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})"><ellipse cx="0" cy="12" rx="290" ry="20" fill="#00000030"/>'
                f'<path d="M-260 6 Q-150 -26 -40 4 Q-150 30 -260 6 Z" fill="#5c9a46" stroke="{K}" stroke-width="5"/><path d="M-250 6 H-50" stroke="#3e7a32" stroke-width="4"/>'
                f'<ellipse cx="140" cy="-16" rx="140" ry="36" fill="#8a6a30" stroke="{K}" stroke-width="5"/>{phai}'
                f'<path d="M0 -16 Q20 62 140 64 Q260 62 280 -16 Q210 24 140 22 Q60 22 0 -16 Z" fill="#c8a060" stroke="{K}" stroke-width="5"/>'
                + ''.join(f'<path d="M{24 + i * 33} {_f(10 + 14 * math.sin(math.pi * i / 7))} l{10 - i * 3} 34" stroke="#9a7a3a" stroke-width="4"/>' for i in range(8)) + f'{trai}</g>')
    if k in ('co_do', 'doan_de'):   # 16/12 (lượt 00:23, Vợ nhặt tập 8): LÁ CỜ ĐỎ sao vàng bay phần phật trên cán tre; 'doan_de' = ĐOÀN NGƯỜI dắt díu nhau đi, người đi đầu giương cờ
        def co(px, py, sc):
            n = 12; top = [(i * 24, -300 + 12 * math.sin(i * .75 - ts * 6) * i / n) for i in range(n + 1)]
            bot = [(a, b + 178) for a, b in top]
            d = 'M' + ' L'.join(f'{_f(a)} {_f(b)}' for a, b in top + bot[::-1]) + ' Z'
            cx, cy = 144, -211 + 6 * math.sin(4.5 - ts * 6); st = ' '.join(f'{_f(cx + r * math.sin(math.radians(i * 36)))},{_f(cy - r * math.cos(math.radians(i * 36)))}' for i, r in enumerate([54, 21] * 5))
            return (f'<g transform="translate({_f(px)} {_f(py)}) scale({_f(sc)})"><path d="M0 0 V-318" stroke="{K}" stroke-width="15" stroke-linecap="round"/><path d="M0 0 V-318" stroke="#c8a860" stroke-width="8" stroke-linecap="round"/>'
                    f'<path d="{d}" fill="#d0281e" stroke="{K}" stroke-width="6" stroke-linejoin="round"/><polygon points="{st}" fill="#ffd21f"/></g>')
        if k == 'co_do': return f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})">{co(-130, 0, 1.0)}</g>'
        ng = [(250, .78, dict(ao='#6a4a3a', quan='#4a443c', toc='khan', tay='gio')), (110, .74, dict(ao='#7a6658', quan='#5a5448', toc='non', mau_toc='#c8a060', va=1)), (-10, .72, dict(ao='#5a6468', quan='#5a5448', toc='bac', va=1, do='gay')),
              (-130, .50, dict(ao='#8a7a5a', quan='#5a5448', toc='tem', va=1)), (-230, .74, dict(ao='#6a6068', quan='#4a443c', toc='khan', mau_toc='#4a4238', va=1, dai=True)), (-350, .74, dict(ao='#6a6a4a', quan='#5a5448', toc='ngan', va=1))]
        o = ''
        for i, (dx, sc, cf) in reversed(list(enumerate(ng))):
            st = (ts * 1.5 + i * .23) % 1; b = -abs(math.sin(st * 2 * math.pi)) * 9
            if i == 0: o += co(dx + 52, -150 + b, .95)
            o += f'<g transform="translate({dx} {_f(b)}) scale({sc})">{V.figure(cf, "normal", ((ts + i) % 3.1) < .12, False, st, "dung", ts + i)}</g>'
        return f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})"><ellipse cx="-50" cy="8" rx="380" ry="18" fill="#00000030"/>{o}</g>'
    if k in ('cua_kho', 'cua_mo'):   # 'cua_mo' = cửa đã mở sẵn;   # 16/12 (lượt 10:23, Vợ nhặt tập 9): CỬA KHO MỞ ban đêm – hai cánh gỗ xoay ra, ánh đèn vàng trong kho hắt ra, bao thóc xếp lớp (nền 'cho_tinh_dem', x 510 y 470 s 1.43 trùng khít cửa kho)
        q = 1.0 if k == 'cua_mo' else ease((ts - .5) / 1.8); w = 90 * (1 - .78 * q)
        bao = ''.join(f'<rect x="{-88 + i * 60 - (j % 2) * 26}" y="{-44 - j * 36}" width="58" height="34" rx="13" fill="{("#d8c08a", "#ccb27a", "#e0ca98")[(i + j) % 3]}" stroke="{K}" stroke-width="3"/>' for j in range(4) for i in range(4))
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})"><clipPath id="ck"><rect x="-90" y="-180" width="180" height="180"/></clipPath>'
                f'<rect x="-90" y="-180" width="180" height="180" fill="#f0b850"/><g clip-path="url(#ck)">{bao}</g>'
                f'<path d="M-90 0 H90 L{_f(90 + 130 * q)} 120 H{_f(-90 - 130 * q)} Z" fill="#ffd870" opacity="{.42 * q:.2f}"/>'
                f'<path d="M-90 -180 L{_f(-90 + w)} {_f(-180 + 16 * q)} V{_f(14 * q)} L-90 0 Z M90 -180 L{_f(90 - w)} {_f(-180 + 16 * q)} V{_f(14 * q)} L90 0 Z" fill="#7a5232" stroke="{K}" stroke-width="6" stroke-linejoin="round"/></g>')
    if k == 'chia_khoa':   # 16/12 (lượt 10:23): CHÌA KHÓA KHO bằng sắt buộc dây vải đỏ, đung đưa, lóe sáng
        a = 9 * math.sin(ts * 2.4); g = abs(math.sin(ts * 2.2))
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)}) rotate({_f(a)} 0 -150)"><path d="M0 -62 Q-26 -110 0 -150 Q26 -110 0 -62" fill="none" stroke="{K}" stroke-width="13"/><path d="M0 -62 Q-26 -110 0 -150 Q26 -110 0 -62" fill="none" stroke="#c23a2a" stroke-width="7"/>'
                f'<g fill="none" stroke="{K}" stroke-width="34"><circle cx="0" cy="-26" r="34"/><path d="M0 10 V150 M0 104 H42 M0 138 H52"/></g><g fill="none" stroke="#9aa0a6" stroke-width="21"><circle cx="0" cy="-26" r="34"/><path d="M0 8 V152 M0 104 H36 M0 138 H46"/></g>'
                f'<path d="M-30 -60 l0 -26 M-43 -73 h26" stroke="#fff6c0" stroke-width="7" stroke-linecap="round" opacity="{g:.2f}"/></g>')
    if k == 'so_diem_chi':   # 16/12 (lượt 10:23): SỔ CHIA THÓC – mỗi dòng một xóm, dấu ĐIỂM CHỈ đỏ hiện lần lượt
        o = ''
        for i in range(5):
            yy = -120 + i * 52
            o += f'<path d="M-170 {yy} h{120 - (i * 23) % 40} M-20 {yy} h50" stroke="#4a3a2a" stroke-width="8" stroke-linecap="round"/><path d="M-190 {yy + 24} H190" stroke="#c8b890" stroke-width="3"/>'
            q = back((ts - .5 - i * .55) / .25) if ts > .5 + i * .55 else 0
            if q: o += f'<g transform="translate(120 {yy - 4}) rotate({-14 + i * 7}) scale({_f(q)})"><ellipse rx="17" ry="22" fill="#c8301e"/><path d="M-9 8 Q0 -22 9 8 M-5 12 Q0 -8 5 12 M-13 2 Q0 -34 13 2" stroke="#f4ecd6" stroke-width="2.5" fill="none"/></g>'
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})"><rect x="-206" y="-166" width="412" height="300" rx="8" fill="#7a3a2a" stroke="{K}" stroke-width="7"/>'
                f'<rect x="-196" y="-158" width="392" height="284" fill="#f4ecd6" stroke="{K}" stroke-width="4"/>{o}</g>')
    if k == 'xep_hang':   # 16/12 (lượt 10:23): HÀNG NGƯỜI nhận thóc – 5 người vác bao / đội thúng bước từng bước, có trẻ con, người già
        ng = [(250, .74, dict(ao='#6a5a4a', quan='#4a443c', toc='khan', do='bao', va=1)), (110, .72, dict(ao='#7a6658', quan='#5a5448', toc='ngan', do='bao')), (-20, .50, dict(ao='#8a7a5a', quan='#5a5448', toc='tem', va=1)),
              (-130, .72, dict(ao='#5a6468', quan='#5a5448', toc='bac', va=1, do='gay')), (-270, .74, dict(ao='#6a6068', quan='#4a443c', toc='khan', mau_toc='#4a4238', va=1, dai=True, do='thung'))]
        o = ''
        for i, (dx, sc, cf) in reversed(list(enumerate(ng))):
            st = (ts * 1.1 + i * .23) % 1; b = -abs(math.sin(st * 2 * math.pi)) * 7
            o += f'<g transform="translate({dx} {_f(b)}) scale({sc})">{V.figure(cf, "normal", ((ts + i) % 3.1) < .12, False, st, "dung", ts + i)}</g>'
        return f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})"><ellipse cx="-10" cy="8" rx="360" ry="18" fill="#00000030"/>{o}</g>'
    if k == 'den_xe':   # 16/12 (lượt 10:23): XE TẢI NHẬT bật đèn pha chạy ngang đầu phố, chùm sáng quét phía trước
        n = _f(3 * math.sin(ts * 22))
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})"><path d="M170 -70 L760 -190 V70 L170 -44 Z" fill="#fff2b0" opacity=".38"/><path d="M170 -66 L600 -120 V10 L170 -48 Z" fill="#fff6c8" opacity=".4"/>'
                f'<g transform="translate(0 {n})"><path d="M-210 -150 H40 V-20 H-210 Z" fill="#5a6440" stroke="{K}" stroke-width="6"/><path d="M-170 -150 V-20 M-125 -150 V-20 M-80 -150 V-20 M-35 -150 V-20" stroke="#444c30" stroke-width="5"/>'
                f'<path d="M40 -130 H104 L124 -84 H168 V-20 H40 Z" fill="#6a744c" stroke="{K}" stroke-width="6" stroke-linejoin="round"/><path d="M56 -116 H96 L110 -84 H56 Z" fill="#2a3440" stroke="{K}" stroke-width="4"/><circle cx="168" cy="-57" r="13" fill="#fff6c8" stroke="{K}" stroke-width="4"/></g>'
                + ''.join(f'<circle cx="{cx}" cy="-14" r="30" fill="#2a2622" stroke="{K}" stroke-width="5"/><circle cx="{cx}" cy="-14" r="11" fill="#8a8a80"/><path d="M{cx} -14 l{_f(22 * math.cos(ts * 9))} {_f(22 * math.sin(ts * 9))}" stroke="#8a8a80" stroke-width="5"/>' for cx in (-150, -70, 112)) + '</g>')
    if k == 'thoc_mam':   # 16/12 (lượt 00:23): BAO THÓC BỊ DỘT – nước mái nhỏ giọt, bao ố xanh, mầm thóc chọc ra dài dần, hơi chua lượn lên
        q = min(1.0, ts / 2.2); dr = (ts * 1.3) % 1
        mam = ''.join(f'<path d="M{-150 + i * 34} {-176 + (i * 17) % 22 + (34 if i in (0, 9) else 0)} q{_f(-5 + (i % 3) * 5)} {_f(-22 * q)} {_f(-4 + (i % 4) * 4 + 3 * math.sin(ts * 2 + i))} {_f(-(34 + (i * 11) % 20) * q)}" stroke="#7ab84a" stroke-width="7" fill="none" stroke-linecap="round"/>' for i in range(10))
        hoi = ''.join(f'<path d="M{-70 + i * 80} {_f(-250 - ((ts * 26 + i * 20) % 60))} q14 -14 0 -28 q-14 -14 0 -28" stroke="#a8b86a" stroke-width="6" fill="none" opacity=".6"/>' for i in range(3))
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})"><ellipse cx="0" cy="6" rx="250" ry="20" fill="#5a6a7a" opacity=".55"/>{mam}'
                f'<path d="M-210 0 Q-226 -70 -190 -84 H-10 Q16 -70 6 0 Z M10 0 Q0 -70 30 -84 H196 Q224 -70 210 0 Z" fill="#c4b078" stroke="{K}" stroke-width="6"/>'
                f'<path d="M-170 -84 Q-186 -150 -150 -168 H150 Q186 -150 170 -84 Z" fill="#b4a66c" stroke="{K}" stroke-width="6"/>'
                f'<path d="M-130 -140 q40 -20 70 4 q30 30 -20 40 q-60 4 -50 -44 Z M50 -120 q40 -16 66 10 q10 22 -30 20 q-40 0 -36 -30 Z M-150 -50 q30 -16 50 6 q4 24 -26 22 q-30 -4 -24 -28 Z" fill="#6a8a4a" opacity=".75"/>'
                f'<path d="M0 {_f(-420 + 240 * dr)} q-9 16 0 22 q9 -6 0 -22 Z" fill="#9fd0e8" stroke="{K}" stroke-width="3"/>{hoi}</g>')
    if k == 'so_mo':   # 05/12: cuốn sổ mở trên chõng – 2 trang kẻ dòng, chữ viết tay, bút lông
        rows = ''.join(f'<path d="M{-150 + j * 170} {-84 + i * 26} h{110 - (i * 23 + j * 17) % 40}" stroke="#4a3a2a" stroke-width="5" stroke-linecap="round"/>' for i in range(5) for j in range(2))
        return (f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})"><path d="M-180 -110 Q-90 -126 0 -106 Q90 -126 180 -110 L180 30 Q90 14 0 34 Q-90 14 -180 30 Z" fill="#f4ecd6" stroke="{K}" stroke-width="6"/>'
                f'<path d="M0 -106 V34" stroke="#b8a888" stroke-width="5"/>{rows}'
                f'<path d="M120 0 L230 -70" stroke="#6a4a2a" stroke-width="9" stroke-linecap="round"/><path d="M120 0 l-14 12" stroke="#1a1a1a" stroke-width="10" stroke-linecap="round"/></g>')
    b = icon_bep.ve(k, ts) or icon_cho.ve(k, ts) or icon_duong.ve(k, ts) or icon_chanh.ve(k, ts) or icon_com.ve(k, ts) or icon_nhom.ve(k, ts) or icon_ren.ve(k, ts) or icon_cay.ve(k, ts) or icon_xay.ve(k, ts) or icon_guong.ve(k, ts) or icon_dinh.ve(k, ts)   # 21/12 lượt 10:23: giấy lĩnh canh, hương ước mối xông, biên lai thuế bến, đèn hết dầu (tập 19); 21/12 lượt 00:23: guồng nước, kè dồn nước, dây mây số 8, cột khấc (tập 18); 20/12 lượt 10:23: máy xay thóc quay tay, bánh răng chốt, lồng đèn, bánh đà, vấu (tập 17); 20/12 lượt 00:23: cày có diệp, trâu cày, cuốc ba răng, bừa răng sắt (tập 16); 19/12 lượt 10:23: lò rèn, bễ, đe, than (tập 15); 19/12: thẻ tre ghi công, cần tre gãy, cuốc mẻ (tập 14); 18/12: cơm độn, thóc, cối giã (tập 13); 17/12: bếp đất, giá đỗ, đậu phụ (Vợ nhặt tập 8–9); buôn bán ở chợ (tập 10)
    if b is not None: return f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s)})">{b}</g>'
    if k in V.DO:
        return f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(s * 1.8)}) translate(-74 170)">{V.DO[k]}</g>'
    return ''


def cast_state(M, sh, c, ts, dk, j):
    x = c.get('x', PW / 2); s = c.get('s', 1.05) * (CS if FULL else 1); face = c.get('face', 1); step = 0.0; ph = c.get('ph', j * .37); moving = False
    if 'to' in c:
        t0 = sent_t(M, sh, c.get('mv_at', 0)); mv = c.get('mv', .5) * dk
        q = max(0.0, min(1.0, (ts - t0) / max(.4, mv)))
        x = c['x'] + (c['to'] - c['x']) * (q if c.get('run') else ease(q))
        moving = 0 < q < 1; face = c.get('face', 1 if c['to'] >= c['x'] else -1)
        if moving: step = (ts * (3.2 if c.get('run') else 1.8)) % 1
    return x, s, face, step, ph, moving


def cast_svg(M, sh, ts, dk, spc):
    o, tags = [], []
    for j, c in enumerate(sh.get('cast', [])):
        t_in = sent_t(M, sh, c.get('at', 0))
        if ts < t_in: continue
        if 'until' in c and ts >= sent_t(M, sh, c['until']): continue
        cfg = dict(spc.get(c['c'], {})); cfg.update({k: c[k] for k in ('tay', 'do', 'dai', 'lung') if k in c})
        x, s, face, step, ph, moving = cast_state(M, sh, c, ts, dk, j)
        expr = c.get('expr', 'normal'); pose = c.get('pose', 'dung')
        for i, ex in c.get('ex', []):
            if ts >= sent_t(M, sh, i): expr = ex
        for i, p in c.get('px', []):
            if ts >= sent_t(M, sh, i): pose = p
        for i, tv_ in c.get('tay_at', []):
            if ts >= sent_t(M, sh, i): cfg['tay'] = tv_
        blink = ((ts + ph * 3) % 3.1) < .12 and expr not in ('happy', 'sleepy', 'cry')
        bob = (abs(math.sin(step * 2 * math.pi)) * -10) if moving else 3 * math.sin(2 * math.pi * (.7 * ts + ph))
        dx = 0.0; nod = 0.0; look = c.get('look', 0.0); wave = 0.0; rot = 0.0
        for i, a in c.get('act', []):
            ta = ts - sent_t(M, sh, i)
            if ta < 0: continue
            if a == 'nhay' and ta < .45: bob -= 70 * math.sin(math.pi * ta / .45)
            if a == 'lac' and ta < 1.0: look = 12 * math.sin(ta * 22); dx += 4 * math.sin(ta * 22)
            if a == 'gat' and ta < 1.0: nod = 12 * abs(math.sin(ta * 9))
            if a == 'run': dx += 3 * math.sin(ts * 55)
            if a == 'vay': wave = ts * 1.6
            if a == 'cuoc': rot = -10 + 26 * abs(math.sin(ta * 3.2)) ** 2   # 17/12: vung cuốc lên, bổ xuống
            if a == 'thoi': rot = 9 + 9 * math.sin(ta * 3.4)                # cúi thổi lửa, ngẩng lên
            if a == 'lam': rot = 4 * math.sin(ta * 6.5); nod = 6 * abs(math.sin(ta * 6.5))   # tay làm việc đều nhịp
            if a == 'cuoi': bob -= 9 * abs(math.sin(ta * 10)); rot = 3 * math.sin(ta * 5)    # cười rung vai
        pop = back((ts - t_in) / .28) if c.get('at') else 1.0
        y = c.get('y', V.GY) + bob
        g = V.figure(cfg, expr, blink, False, step, pose, ts + ph, nod, look, wave)
        tr = f'translate({_f(x + dx)} {_f(y)}) scale({_f(s * face * pop)} {_f(s * pop)})' + (f' rotate({_f(rot)})' if rot else '')
        if moving and c.get('run'):
            for k_, op in ((1, .22), (2, .1)):
                o.append(f'<g opacity="{op}" transform="translate({_f(x - face * 46 * k_)} {_f(y)}) scale({_f(s * face)} {_f(s)})">{g}</g>')
        o.append(f'<g transform="{tr}">{g}</g>')
        if c.get('tag', True) and cfg.get('tag') and pop >= .99 and pose != 'nam':
            hy = {'ngoi': 92, 'quy': 70}.get(pose, 0)
            tags.append(V.tag(esc(cfg['tag']), x, max(40, y + (hy - 515) * s), 1.15))
    return ''.join(o), ''.join(tags)


def paper_text(M, sh, ts):
    o = []
    lx = sh.get('lx', 100); y = sh.get('ly', 190)
    for ln in sh.get('lines', []):
        t0 = sent_t(M, sh, ln.get('at', 0)); txt = ln['t']; gap = ln.get('gap', 124)
        n = int(max(0, ts - t0) * 26)
        if n <= 0: y += gap; continue
        fs = ln.get('fs', 56)
        o.append(f'<text x="{lx}" y="{y}" font-family="Liberation Mono" font-weight="700" font-size="{fs}" fill="{ln.get("col", V.K)}">{esc(txt[:n])}</text>')
        tm = ts - t0 - len(txt) / 26
        if n >= len(txt) and ln.get('mark') == 'x':
            q = min(1.0, tm / .2)
            o.append(f'<path d="M{PW - 150} {y - 44} l{_f(48 * q)} {_f(48 * q)} M{PW - 102} {y - 44} l{_f(-48 * q)} {_f(48 * q)}" stroke="#d0342c" stroke-width="11" stroke-linecap="round"/>')
        if n >= len(txt) and ln.get('mark') == 'v':
            q = min(1.0, tm / .2)
            o.append(f'<path d="M{PW - 156} {y - 16} l20 22 l{_f(38 * q)} {_f(-48 * q)}" fill="none" stroke="#2f9a3e" stroke-width="11" stroke-linecap="round"/>')
        y += gap
    return ''.join(o)


def auto_cams(sh):
    cams = [[1.0, PW / 2, PH / 2]]
    for c in sh.get('cast', []):
        s = c.get('s', 1.05); x = c.get('x', PW / 2)
        if 'to' in c: continue   # nhân vật đang chạy: giữ toàn cảnh
        if c.get('pose') == 'nam': cams.append([1.7, x, c.get('y', V.GY) - 100 * s]); continue
        hy = {'ngoi': 92, 'quy': 70}.get(c.get('pose', 'dung'), 0) * s
        cams.append([1.5, x, V.GY - 250 * s + hy]); cams.append([2.25, x, V.GY - 370 * s + hy])
    return cams


def cam_at(sh, ts, dk, k):
    if sh.get('lines'):
        z = 1.0 + .05 * ease(ts / max(dk, .1)); return z, PW / 2, PH / 2
    cams = sh.get('cams') or auto_cams(sh)
    nseg = max(1, int(round(dk / SEG)))
    if sh.get('cams'): nseg = min(nseg, len(cams)) if len(cams) > 1 else 1
    if sh.get('cams'):
        order = list(range(nseg))
    else:
        rest = list(range(1, len(cams)))
        order = [0] + [rest[(i + k) % len(rest)] for i in range(nseg - 1)] if rest else [0] * nseg
    d1 = dk / nseg; i = min(nseg - 1, int(ts / d1)); q = (ts - i * d1) / d1
    z, cx, cy = cams[order[i] % len(cams)]
    wk = [c for c in sh.get('cast', []) if 'to' in c]
    if wk and not sh.get('cams'):   # 03/12: máy quay đi theo nhân vật đang đi (tracking shot)
        c = wk[0]; mv = c.get('mv', .5) * dk; qq = max(0.0, min(1.0, ts / max(.4, mv)))
        x = c['x'] + (c['to'] - c['x']) * (qq if c.get('run') else ease(qq))
        hw = PW / (2 * 1.25)
        return 1.25, min(max(x, hw), PW - hw), V.GY - 290, None
    z = z * ((1.0 + .09 * ease(q)) if (i + k) % 2 == 0 else (1.09 - .09 * ease(q)))   # đẩy vào / lùi ra xen kẽ (không nhỏ hơn khung)
    hw, hh = PW / (2 * z), PH / (2 * z)
    cx = min(max(cx, hw), PW - hw) if z >= 1 else PW / 2; cy = min(max(cy, hh), PH - hh) if z >= 1 else PH / 2
    return z, cx, cy, (i, nseg, d1)


def panel(M, sh, ts, dk, spc, k):
    name = sh.get('bg', 'lang')
    w = []
    if FULL:   # kéo dài nền lên trên/xuống dưới bằng dải mép của chính nền
        b = V.bg(name, ts)
        if name == 'sao':   # 04/12: nền 'sao' kéo dải mép làm sao bị kéo thành vệt trắng dọc -> phủ màu trơn + sao lấp lánh
            w.append(f'<rect x="0" y="{_f(FYT)}" width="{PW}" height="{_f(FV)}" fill="#2a1a4e"/>')
            w.append(''.join(f'<circle cx="{(i * 173) % PW}" cy="{_f(FYT + 20 + (i * 131) % int(FV - 40))}" r="{2 + i % 3}" fill="#fff" opacity="{.3 + .6 * abs(math.sin(ts * 2 + i)):.2f}"/>' for i in range(70)))
            b2 = b; b = ''
        w.append(f'<clipPath id="et"><rect x="0" y="6" width="{PW}" height="3"/></clipPath><clipPath id="eb"><rect x="0" y="{PH - 14}" width="{PW}" height="3"/></clipPath>')
        w.append(f'<g transform="translate(0 {_f(FYT)}) scale(1 {_f(-FYT / 3 + 3)}) translate(0 -6)"><g clip-path="url(#et)">{b}</g></g>')
        w.append(f'<g transform="translate(0 {PH - 14}) scale(1 {_f((FYB - PH + 14) / 3 + 1)}) translate(0 {-(PH - 14)})"><g clip-path="url(#eb)">{b}</g></g>')
        if hasattr(V, 'life_ext'): w.append(V.life_ext(name, ts, FYT, FYB))
        w.append(b if name != 'sao' else b2)
        if hasattr(V, 'nguoi_nen'):   # 04/12: người qua lại hậu cảnh, spec shot 'nen'=số người (mặc định 2 ngoài trời, 0 = tắt)
            w.append(V.nguoi_nen(name, ts, sh.get('nen', 2), k))
    else:
        w.append(V.bg(name, ts))
    for ic in sh.get('icons', []):
        t0 = sent_t(M, sh, ic.get('at', 0))
        if ts < t0: continue
        q = back((ts - t0) / .25) if ic.get('at') else 1.0
        ix, iy, fl = ic['x'], ic['y'], 1
        if 'to' in ic:   # 08/12: đồ vật/chó CHẠY trong cảnh (to, mv, mv_at) – nảy bước, quay mặt theo hướng chạy
            m0 = sent_t(M, sh, ic.get('mv_at', 0)); mv = ic.get('mv', .5) * dk
            qq = max(0.0, min(1.0, (ts - m0) / max(.4, mv)))
            ix = ic['x'] + (ic['to'] - ic['x']) * (qq if ic.get('run') else ease(qq))
            if 0 < qq < 1 and ic.get('k') not in ('doan_de', 'do_ngang'): iy = iy - abs(math.sin(ts * 16)) * 14
            fl = -1 if ic['to'] < ic['x'] else 1
        elif ic.get('run') and ic.get('k') in ('cho', 'o_cho'):   # chó vẫy/nhún tại chỗ
            iy = iy - abs(math.sin(ts * 9)) * 8
        if ic.get('face') == -1: fl = -fl
        w.append(f'<g transform="translate({_f(ix)} {_f(iy)}) scale({_f(q * fl)} {_f(q)}) translate({-ic["x"]} {-ic["y"]})">{icon(ic["k"], ic["x"], ic["y"], ic.get("s", 1.0) * (CS if FULL else 1), ts)}</g>')
    rain = sh.get('mua', 0) if FULL and hasattr(V, 'mua') else 0   # 04/12: mưa + vũng nước (chỉ toàn màn hình)
    if rain: w.append(V.mua(name, ts, FYT, FYB, rain, 'back'))
    cs, tg = cast_svg(M, sh, ts, dk, spc)
    w.append(cs)
    if not sh.get('lines') and hasattr(V, 'fg'):
        w.append(f'<g transform="translate(0 {_f(FYB - PH) if FULL else 0})">{V.fg(name, ts)}</g>')
    if rain: w.append(V.mua(name, ts, FYT, FYB, rain, 'front'))
    w.append(tg); w.append(paper_text(M, sh, ts))
    r = cam_at(sh, ts, dk, k)
    z, cx, cy = r[0], r[1], r[2]
    seg = r[3] if len(r) > 3 else None
    if FULL:
        z = max(1.0, 1.0 + (z - 1.0) * .55)          # zoom nhẹ hơn để thấy bối cảnh
        hw, hh = PW / (2 * z), FV / (2 * z)
        cx = min(max(cx, hw), PW - hw)
        cy = min(max(cy + (FYT + FV / 2 - PH / 2), FYT + hh), FYB - hh)
        if sh.get('lines'): cy = PH / 2
        body = f'<g transform="translate({W / 2} {H / 2}) scale({FS * z:.4f}) translate({_f(-cx)} {_f(-cy)})">{"".join(w)}</g>'
    else:
        body = f'<g transform="translate({PW / 2} {PH / 2}) scale({z:.4f}) translate({_f(-cx)} {_f(-cy)})">{"".join(w)}</g>'
    flash = 0.0
    if seg and seg[0] > 0:   # cắt khung máy quay giữa cảnh
        tin = ts - seg[0] * seg[2]
        if tin < .08: flash = (1 - tin / .08) * .3
    return body, flash


def host_svg(t, talking):
    bob = 3 * math.sin(2 * math.pi * .5 * t)
    blink = (t % 3.7) < .12
    talk = talking and (int(t * 9) % 3 != 0)
    g = V.figure(HOST, 'normal' if talking else 'happy', blink, talk, 0.0, 'dung', t, 0.0, 0.0, t * .5)
    return f'<g transform="translate(810 {_f(1892 + bob)}) scale(1.3)">{g}</g>'


def sub_svg(M, txt):
    txt = esc(txt); fs = 46
    lines = [l.replace(M.JN, ' ') for l in M.split_lines(txt, 32)]
    while max(len(l) for l in lines) * fs * .53 > 940 and fs > 34: fs -= 2
    if len(lines) > 2: lines = [l.replace(M.JN, ' ') for l in M.split_lines(txt, 42)]; fs = min(fs, 38)
    lh = fs * 1.16; y0 = (1390 if FULL else 1172) - lh * (len(lines) - 1) / 2 + fs * .34
    return ''.join(f'<text x="540" y="{_f(y0 + i * lh)}" text-anchor="middle" font-family="{F}" font-weight="800" font-size="{fs}" fill="#fff" '
                   f'stroke="#10241d" stroke-width="{_f(fs * .2)}" stroke-linejoin="round" paint-order="stroke">{l}</text>' for i, l in enumerate(lines))


def frame_full(M, sp, sh, k, ts, dk, spc, tt, tv, D, TAIL, subs):
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">', V.DEFS, f'<rect width="{W}" height="{H}" fill="#f3e6c4"/>']
    end = tt >= D - TAIL; flash = 0.0
    if end:
        q = ease((tt - (D - TAIL)) / .4); et = esc(sp.get('end_text', 'CÒN TIẾP'))
        o.append(f'<rect width="{W}" height="{H}" fill="#f3e6c4"/><g opacity="{q:.2f}" transform="translate(540 960) scale({_f(1.15 - .15 * q)})">'
                 f'<text x="0" y="40" text-anchor="middle" font-family="{F}" font-weight="900" font-size="132" fill="#8a2a1e" stroke="#2b1d16" stroke-width="4" paint-order="stroke">{et}</text></g>')
    else:
        inner, flash = panel(M, sh, ts, dk, spc, k)
        if k > 0 and ts < .1: flash = max(flash, (1 - ts / .1) * .45)
        o.append(inner)
    if flash > 0: o.append(f'<rect width="{W}" height="{H}" fill="#fff" opacity="{flash:.2f}"/>')
    # nhãn kênh + tên truyện/tập trên cùng (chủ 16/12: chữ "Vợ nhặt (Tập n)" to hơn)
    ch = esc("LIÊN THIÊN · "); tp = esc(f"{sp.get('title', '')} {sp.get('part', '')}".strip())
    fs2 = 58
    while (len("LIÊN THIÊN · ") * 34 * .55 + len(tp) * fs2 * .5 + 50) > 900 and fs2 > 40: fs2 -= 2
    wl = len("LIÊN THIÊN · ") * 34 * .55 + len(tp) * fs2 * .5 + 50
    o.append(f'<rect x="70" y="244" width="{_f(wl)}" height="{_f(fs2 + 34)}" rx="{_f((fs2 + 34) / 2)}" fill="#10241d" opacity=".72"/>'
             f'<text x="98" y="{_f(244 + (fs2 + 34) / 2 + fs2 * .36)}" font-family="{F}" font-weight="800">'
             f'<tspan font-size="34" fill="#fff">{ch}</tspan><tspan font-size="{fs2}" font-weight="900" fill="#ffd21f">{tp}</tspan></text>')
    if k == 0 and sp.get('hook_text') and tv < 2.6:
        hq = 1.0 if tv < 2.3 else max(0.0, 1 - (tv - 2.3) / .3)
        ht = esc(sp['hook_text'].upper()); fs = 92
        rows = M.split_lines(ht, 16)
        while max(len(r) for r in rows) * fs * .6 > 900 and fs > 52: fs -= 4
        y0 = 470
        o.append(f'<g opacity="{hq:.2f}"><rect x="0" y="370" width="{W}" height="{_f(fs * 1.2 * len(rows) + 80)}" fill="#10241d" opacity=".72"/>'
                 + ''.join(f'<text x="540" y="{_f(y0 + i * fs * 1.2)}" text-anchor="middle" font-family="{F}" font-weight="900" font-size="{fs}" fill="#ffd21f" '
                           f'stroke="#10241d" stroke-width="{_f(fs * .14)}" paint-order="stroke">{r}</text>' for i, r in enumerate(rows)) + '</g>')
    cur = next((s for s in subs if s[0] - .05 <= tv < s[1] + .1), None)
    if cur and not end: o.append(sub_svg(M, cur[2]))
    o.append('</svg>')
    return ''.join(o)


def frame_svg(fi, M):
    if M.G['sp'].get('b3d'):   # 21/12: Lien Thien 2.5D (nen Blender + chibi 2D) – editor/lt_3d.py
        import lt_3d; return lt_3d.frame(fi, M)
    G = M.G; sp, st, ends, D, LEAD, TAIL, subs = G['sp'], G['st'], G['ends'], G['D'], G['LEAD'], G['TAIL'], G['subs']
    tt = fi / M.FPS; tv = tt - LEAD; n = len(sp['shots'])
    k = max(i for i in range(n) if st[i] <= max(0.0, tv)); sh = sp['shots'][k]
    ts = max(0.0, tv - st[k]); dk = ends[k] - st[k]
    spc = sp.get('cast', {})
    global FULL
    FULL = bool(sp.get('full'))
    if FULL: return frame_full(M, sp, sh, k, ts, dk, spc, tt, tv, D, TAIL, subs)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">', V.DEFS,
         f'<clipPath id="pn"><rect x="0" y="0" width="{PW}" height="{PH}"/></clipPath>',
         f'<rect width="{W}" height="{H}" fill="{LOW}"/><rect width="{W}" height="1110" fill="{TOP}"/>',
         f'<path d="M0 1110 L640 1110 L700 1150 L{W} 1150 L{W} 1240 L760 1240 L700 1200 L0 1200 Z" fill="{TOP2}"/>',
         f'<path d="M0 1200 L700 1200 L760 1240 L{W} 1240 L{W} 1252 L756 1252 L696 1212 L0 1212 Z" fill="#1a3d32"/>',
         f'<rect x="0" y="1110" width="640" height="0" fill="none"/>',
         f'<path d="M640 1110 L700 1150 L{W} 1150 L{W} 1110 Z" fill="{TOP}"/>',
         f'<rect x="{PX0 - 6}" y="{PY0 - 6}" width="{PW + 12}" height="{PH + 12}" rx="6" fill="#1a1410"/>']
    end = tt >= D - TAIL
    flash = 0.0
    if end:
        q = ease((tt - (D - TAIL)) / .4); et = esc(sp.get('end_text', 'CÒN TIẾP'))
        inner = (V.bg('giay') + f'<g opacity="{q:.2f}" transform="translate({PW / 2} {PH / 2}) scale({_f(1.15 - .15 * q)})">'
                 f'<text x="0" y="40" text-anchor="middle" font-family="{F}" font-weight="900" font-size="124" fill="#8a2a1e" stroke="#2b1d16" stroke-width="4" paint-order="stroke">{et}</text></g>')
    else:
        inner, flash = panel(M, sh, ts, dk, spc, k)
        if k > 0 and ts < .1: flash = max(flash, (1 - ts / .1) * .45)
    o.append(f'<g transform="translate({PX0} {PY0})" clip-path="url(#pn)">{inner}</g>')
    if flash > 0: o.append(f'<rect x="{PX0}" y="{PY0}" width="{PW}" height="{PH}" fill="#fff" opacity="{flash:.2f}"/>')
    if k == 0 and sp.get('hook_text') and tv < 2.6:
        hq = 1.0 if tv < 2.3 else max(0.0, 1 - (tv - 2.3) / .3)
        ht = esc(sp['hook_text'].upper()); fs = 82
        rows = M.split_lines(ht, 18)
        while max(len(r) for r in rows) * fs * .6 > PW - 80 and fs > 48: fs -= 4
        y0 = PY0 + 140
        o.append(f'<g opacity="{hq:.2f}"><rect x="{PX0}" y="{PY0 + 40}" width="{PW}" height="{_f(fs * 1.2 * len(rows) + 70)}" fill="#10241d" opacity=".72"/>'
                 + ''.join(f'<text x="540" y="{_f(y0 + i * fs * 1.2)}" text-anchor="middle" font-family="{F}" font-weight="900" font-size="{fs}" fill="#ffd21f" '
                           f'stroke="#10241d" stroke-width="{_f(fs * .14)}" paint-order="stroke">{r}</text>' for i, r in enumerate(rows)) + '</g>')
    cur = next((s for s in subs if s[0] - .05 <= tv < s[1] + .1), None)
    if cur and not end: o.append(sub_svg(M, cur[2]))
    ttl = esc(sp.get('title', '')); fs = 96
    while len(ttl) * fs * .46 > 520 and fs > 60: fs -= 4
    o.append(f'<text x="80" y="1372" font-family="Barlow Condensed" font-weight="800" font-size="{fs}" fill="#fff" stroke="#5a3a14" stroke-width="10" paint-order="stroke">{ttl}</text>'
             f'<text x="130" y="1456" font-family="Barlow Condensed" font-weight="800" font-size="70" fill="#fff" stroke="#5a3a14" stroke-width="9" paint-order="stroke">{esc(sp.get("part", ""))}</text>'
             f'<rect x="80" y="1486" width="280" height="66" rx="10" fill="#1d5442" stroke="#0f2a21" stroke-width="5"/>'
             f'<text x="220" y="1533" text-anchor="middle" font-family="{F}" font-weight="900" font-size="40" fill="#fff">LIÊN THIÊN</text>')
    o.append(host_svg(tt, bool(cur) and not end))
    o.append('</svg>')
    return ''.join(o)
