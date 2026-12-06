"""Ban dung THU series lich su (29/11): bang mau nhan vat/tu the/bieu cam, 2 boi canh x 2 tong, va clip 15 giay
dung dau trang + hook + phu de cua Chien Su Ky (ksc_svg). Chay: python3 editor/ls_demo.py -> out/ls_*.png, out/out.mp4"""
import math
import os
import subprocess
import sys
from multiprocessing import Pool

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ls_chars as L  # noqa: E402
import ls_canh as C  # noqa: E402
import ksc_svg as M  # noqa: E402
import rn_chars as R  # noqa: E402

OUT = os.path.join(os.getcwd(), 'out'); os.makedirs(OUT, exist_ok=True)
W, H, FPS = 1080, 1920, 30
F = 'Be Vietnam Pro, Inter, DejaVu Sans'
SP = dict(series='CHIẾN SỬ KÝ', badge='BẠN LÀ LÍNH · 1077', hook_text='Bạn là lính nhà Lý năm 1077')


def png(svg, path, w=W, h=H):
    subprocess.run(['rsvg-convert', '-w', str(w), '-h', str(h), '-o', path], input=svg.encode(), check=True)


def label(x, y, txt, fs=34, col='#2a211b'):
    return f'<text x="{x}" y="{y}" font-family="{F}" font-weight="800" font-size="{fs}" fill="{col}" text-anchor="middle">{txt}</text>'


def board_nhanvat():
    Wb, Hb = 2160, 2620
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{Wb}" height="{Hb}">{C.DEFS}<rect width="{Wb}" height="{Hb}" fill="{L.PAPER}"/>']
    s.append(label(1080, 90, 'NHÂN VẬT LỊCH SỬ – BẢN THỬ (Đông Hồ, có chân, 5 khớp)', 56))
    names = ['lythuongkiet', 'ban_ly', 'vua_ly', 'vanquan', 'nutuong', 'giatoc', 'ban_tran', 'ban_1954', 'linhtong']
    sub = ['tướng Lý 1077', 'lính Lý 1077', 'vua Lý', 'văn quan', 'nữ tướng', 'cụ già', 'lính Trần 1285', 'bộ đội 1954', 'quân Tống']
    for i, n in enumerate(names):
        x = 130 + i * 237; g, top, _ = L.figure(L.CHARS[n], x, 960, 600, 1, 'neutral', t=.3); s.append(g)
        s.append(R.plaque(L.CHARS[n]['tag'], top[0], top[1] - 4, 24)); s.append(label(x, 1030, sub[i], 28, '#5a3e2a'))
    s.append(label(1080, 1150, 'TƯ THẾ / CHUYỂN ĐỘNG', 46))
    c = L.CHARS['ban_ly']; k = L.CHARS['lythuongkiet']
    items = [('stand', 0, None, c, 'ĐỨNG (thở 3s)'), ('walk', .1, None, c, 'ĐI'), ('walk', .6, None, c, 'ĐI'), ('run', .2, None, c, 'CHẠY'),
             ('march', .3, [(.9, .35, 'spear', -80)], c, 'HÀNH QUÂN'), ('stand', 0, [(1.3, -.45)], k, 'RA LỆNH'), ('stand', 0, [(1.0, -.3, 'sword', -40)], k, 'RÚT KIẾM'), ('kneel', 0, None, c, 'QUỲ')]
    for i, (p, ph, hd, cc, lab) in enumerate(items):
        x = 150 + i * 265; g, _, _ = L.figure(cc, x, 1760, 540, 1, 'determined', p, ph, .3, hd); s.append(g); s.append(label(x, 1830, lab, 30))
    s.append(label(1080, 1930, 'BIỂU CẢM (18)', 46))
    VN = ['bình thường', 'vui', 'giận', 'lo', 'buồn', 'quyết tâm', 'kinh ngạc', 'suy tư', 'mệt', 'nghiêm', 'quát', 'cười lớn', 'nhếch mép', 'sợ hãi', 'khóc', 'nghi ngờ', 'đau', 'tự hào']
    for i, e in enumerate(L.EXPRS):
        row, col = divmod(i, 9); x = 130 + col * 237; y0 = 1960 + row * 300; cc = k if i % 2 else c
        g, _, _ = L.figure(cc, 100, 1300, 900, 1, e, t=1.0)
        s.append(f'<svg x="{x - 100}" y="{y0}" width="200" height="250" viewBox="0 0 200 250"><g transform="translate(0,-330)">{g}</g></svg>')
        s.append(label(x, y0 + 280, VN[i], 28))
    s.append('</svg>')
    png(''.join(s), os.path.join(OUT, 'ls_nhanvat.png'), Wb, Hb)


def scene_svg(name, cam, t, tone, cast):
    back, front = C.bg(name, cam, t, tone)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}">', back]
    tags = []
    for (nm, x, y, Ht, fc, ex, pose, ph, hands) in cast:
        g, top, _ = L.figure(L.CHARS[nm], x - cam, y, Ht, fc, ex, pose, ph, t, hands); s.append(g)
        tags.append(R.plaque(L.CHARS[nm]['tag'], top[0], top[1] - 6, max(22, Ht * .045)))
    s.append(front); s.extend(tags)
    return s


def board_canh():
    Wb, Hb = 2160, 2000
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{Wb}" height="{Hb}"><rect width="{Wb}" height="{Hb}" fill="{L.PAPER}"/>']
    s.append(label(1080, 70, 'BỐI CẢNH 5 LỚP – TRÁI: TÔNG ĐÔNG HỒ SÁNG · PHẢI: TÔNG TỐI (NOIR)', 46))
    cast_a = [('ban_ly', 360, 1300, 400, 1, 'determined', 'stand', 0, [(.9, .3, 'spear', -80)]), ('lythuongkiet', 700, 1305, 430, -1, 'stern', 'stand', 0, [(.9, -1.0)])]
    cast_b = [('vua_ly', 540, 1140, 380, 1, 'stern', 'stand', 0, None), ('vanquan', 290, 1330, 380, 1, 'worried', 'kneel', 0, None), ('nutuong', 800, 1330, 400, -1, 'determined', 'stand', 0, None)]
    k = 0
    for name, cast in (('song_nhu_nguyet', cast_a), ('dien_ly', cast_b)):
        for tone in ('ngay', 'dem'):
            sv = scene_svg(name, 0, 1.0, tone, cast); sv.append('</svg>')
            x0 = (k % 2) * 1080 + 40; y0 = 110 + (k // 2) * 940
            inner = ''.join(sv).replace(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}">', '', 1)[:-6]
            s.append(f'<svg x="{x0}" y="{y0}" width="1000" height="900" viewBox="0 420 1080 972"><g>{inner}</g></svg>')
            k += 1
    s.append('</svg>')
    png(''.join(s), os.path.join(OUT, 'ls_boicanh.png'), Wb, Hb)


SUB_BOT = 1530   # 29/11 chu: phu de thap hon, KHONG khung


def sub_ls(txt, cur, t):
    """phu de kieu Chien Su Ky (trang, ten/so vang, chu dang doc vang nhac len) nhung bo khung den, ha thap, vien dam hon."""
    import re
    g = M.sub_svg(txt, cur, t)
    g = re.sub(r'<rect [^>]*opacity="\.62"/>', '', g, count=1).replace('stroke-width="5" paint-order', 'stroke-width="8" paint-order').replace('fill-opacity=".45"', 'fill-opacity="1"')
    return f'<g transform="translate(0 {SUB_BOT - (M.SAFE[3] - 12)})">{g}</g>'


def mini_hook(txt, q):
    """sau canh dau: hook thu thanh nhan nho duoi dai tieu de."""
    fs = 34; w = min(900, fs * .64 * len(txt) + 60)
    return (f'<g opacity="{q:.2f}"><rect x="{540 - w / 2:.0f}" y="424" width="{w:.0f}" height="58" rx="14" fill="#140808" opacity=".85" stroke="#ffd400" stroke-width="3"/>'
            f'<text x="540" y="465" font-family="{F}" font-weight="800" font-size="{fs}" fill="#ffd400" text-anchor="middle">{M.esc(txt.upper())}</text></g>')


SUBS = [(0.35, 4.2, 'Mùa xuân năm 1077, bạn đứng sau hàng cọc tre bên bờ nam sông Như Nguyệt.'),
        (4.4, 6.3, 'Bờ bên kia là quân Tống.'),
        (6.4, 8.2, 'Tướng Lý Thường Kiệt ra lệnh giữ chặt bờ sông.'),
        (8.6, 12.0, 'Ở kinh thành, triều đình chờ tin từ bờ sông từng ngày.'),
        (12.2, 14.8, 'Bản dựng thử: nhân vật có chân, phông Đông Hồ, phụ đề Chiến Sử Ký.')]
D = 15.0


def frame(i):
    t = i / FPS
    if t < 8.4:   # canh A: bai song, BAN di vao, tuong chi tay
        q = min(1.0, t / 4.0); cam = 140 * (t / 8.4)
        bx = 200 + 180 * (q * (2 - q))
        walking = q < 1
        cast = [('ban_ly', bx + cam, 1300, 400, 1, 'determined', 'walk' if walking else 'stand', (t * 1.0) % 1, [(.9, .3, 'spear', -80)] if not walking else None),
                ('lythuongkiet', 720 + cam, 1305, 430, -1, 'stern' if t < 6.3 else 'determined', 'stand', 0, [(.9, -1.0)] if t > 6.3 else None)]
        s = scene_svg('song_nhu_nguyet', cam, t, 'ngay', cast)
    else:
        lt = t - 8.4; cam = 60 * math.sin(lt * .3)
        cast = [('vua_ly', 540 + cam, 1140, 380, 1, 'thinking' if lt < 3 else 'stern', 'stand', 0, None),
                ('vanquan', 290 + cam, 1330, 380, 1, 'worried', 'kneel', 0, None),
                ('nutuong', 800 + cam, 1330, 400, -1, 'determined', 'stand', 0, None)]
        s = scene_svg('dien_ly', cam, t, 'ngay', cast)
        if lt < .3: s.append(f'<rect width="{W}" height="{H}" fill="#E8D9B7" opacity="{1 - lt / .3:.2f}"/>')   # lat trang giay
    s.append(M.header_svg(SP))
    HOOK_END = 8.4
    if t < HOOK_END - .3: s.append(M.hook_svg(SP['hook_text'], 1.0))   # bia ngay khung 0, giu het canh dau
    elif t < HOOK_END: s.append(M.hook_svg(SP['hook_text'], (HOOK_END - t) / .3))
    if t > HOOK_END - .3: s.append(mini_hook(SP['hook_text'], min(1.0, (t - HOOK_END + .3) / .3)))
    cur = next((x for x in SUBS if x[0] <= t <= x[1] + .2), None)
    if cur: s.append(sub_ls(cur[2], cur, t))
    s.append('</svg>')
    p = os.path.join(OUT, f'f{i:04d}.png'); png(''.join(s), p)
    return p


def main():
    board_nhanvat(); board_canh()
    n = int(D * FPS)
    with Pool(int(os.environ.get('NPROC', '4'))) as pool: pool.map(frame, range(n), chunksize=8)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-framerate', str(FPS), '-i', os.path.join(OUT, 'f%04d.png'), '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo',
                    '-shortest', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', os.path.join(OUT, 'out.mp4')], check=True)
    for k in (0, 60, 150, 300, 420):
        if k < n: os.replace(os.path.join(OUT, f'f{k:04d}.png'), os.path.join(OUT, f'ls_khung_{k:03d}.png'))
    print('ok')


if __name__ == '__main__':
    if os.environ.get('ONLY'):
        for k in os.environ['ONLY'].split(','): print(frame(int(k)))
    else:
        main()
