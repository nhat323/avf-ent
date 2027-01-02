"""LIÊN THIÊN kiểu mới (chủ duyệt 30/11/2026, sửa v2 15:20): nhân vật CHIBI phẳng + bối cảnh phẳng trong khung truyện.
Đầu to ~1/3 người, mắt tròn có chấm sáng, má hồng, viền nâu đen mảnh, không đổ bóng.
Toạ độ: hệ khung truyện PW x PH = 1012 x 768; chân nhân vật chạm đất ở GY=700.
Cấu hình nhân vật (spec.cast): {tag, toc, ao, ao2, dai, quan, da, mau_toc, vet, mat, do, tay}
  toc: troc (búi) | troc_loc (trọc lốc) | cao | khan | bac | mai | ngan | tem | non ;  mat: seo ria rau kinh not_ruoi (nhiều, cách nhau dấu cách)
  do: chai quat ro sach gay roi tien quan_tien giay so den ;  tay: xuoi | chia | om | chi | gio | sau
Tư thế (pose): dung | ngoi | quy | nam | troi | cui
"""
import math

K = '#2b1d16'
SK = '#f6d3b3'
PW, PH, GY = 1012, 768, 700


def f(v): return f'{v:.1f}'


# ---------------- mặt ----------------
def eyes(expr, blink=False, look=0.0):
    o = []
    if blink or expr == 'sleepy':
        return f'<path d="M-44 6 h28 M16 6 h28" stroke="{K}" stroke-width="7" stroke-linecap="round"/>'
    if expr == 'happy':
        return f'<path d="M-44 6 q14 -16 28 0 M16 6 q14 -16 28 0" fill="none" stroke="{K}" stroke-width="7" stroke-linecap="round"/>'
    if expr == 'surprised':
        for x in (-30, 30):
            o.append(f'<circle cx="{x}" cy="2" r="18" fill="#fff" stroke="{K}" stroke-width="5"/><circle cx="{f(x + look)}" cy="2" r="8" fill="{K}"/>')
        return ''.join(o)
    for x in (-30, 30):
        o.append(f'<ellipse cx="{f(x + look)}" cy="4" rx="15" ry="19" fill="{K}"/><circle cx="{f(x + 6 + look)}" cy="-4" r="6" fill="#fff"/><circle cx="{f(x - 5 + look)}" cy="10" r="2.5" fill="#fff"/>')
    if expr in ('sad', 'cry'):
        o.append(f'<path d="M-46 -20 l26 -10 M46 -20 l-26 -10" stroke="{K}" stroke-width="6" stroke-linecap="round"/>')
    if expr == 'sad':
        o.append(f'<path d="M38 26 q6 14 0 20 q-6 -6 0 -20 Z" fill="#7cc6ee" stroke="{K}" stroke-width="3"/>')
    if expr == 'angry':
        o.append(f'<path d="M-48 -30 l28 12 M48 -30 l-28 12" stroke="{K}" stroke-width="7" stroke-linecap="round"/>'
                 f'<path d="M48 -66 l10 -10 M56 -58 l12 -4 M44 -56 l6 10" stroke="#d23a2e" stroke-width="5" stroke-linecap="round"/>')
    if expr == 'scared':
        o.append(f'<path d="M-40 -56 v-20 M-24 -58 v-22 M-8 -58 v-20" stroke="#7a4fb0" stroke-width="5" stroke-linecap="round"/>'
                 f'<path d="M64 -14 q8 14 0 22 q-8 -8 0 -22 Z" fill="#9fd8f4" stroke="{K}" stroke-width="3"/>')
    if expr == 'smug':
        o.append(f'<path d="M-48 -26 l28 6 M48 -26 l-28 6" stroke="{K}" stroke-width="6" stroke-linecap="round"/>')
    return ''.join(o)


def tears(t):
    o = []
    for x in (-30, 30):
        for i in range(3):
            q = ((t * 1.6 + i / 3 + (0.5 if x > 0 else 0)) % 1)
            o.append(f'<ellipse cx="{x + (4 if x > 0 else -4)}" cy="{f(26 + q * 70)}" rx="6" ry="9" fill="#7cc6ee" stroke="{K}" stroke-width="2" opacity="{f(1 - q)}"/>')
    return ''.join(o)


def mouth(expr, talk=False):
    if talk: return f'<ellipse cx="0" cy="44" rx="10" ry="8" fill="#c8453a" stroke="{K}" stroke-width="4"/>'
    if expr == 'happy': return f'<path d="M-12 40 q12 14 24 0" fill="#c8453a" stroke="{K}" stroke-width="5"/>'
    if expr == 'smug': return f'<path d="M-14 44 q16 6 26 -8" fill="none" stroke="{K}" stroke-width="5" stroke-linecap="round"/>'
    if expr in ('sad', 'scared'): return f'<path d="M-12 48 q12 -10 24 0" fill="none" stroke="{K}" stroke-width="5" stroke-linecap="round"/>'
    if expr == 'cry': return f'<path d="M-16 50 q16 -20 32 0 Z" fill="#c8453a" stroke="{K}" stroke-width="4"/>'
    if expr == 'angry': return f'<path d="M-16 46 q16 -10 32 0" fill="none" stroke="{K}" stroke-width="6" stroke-linecap="round"/>'
    if expr in ('surprised', 'sleepy'): return f'<ellipse cx="0" cy="46" rx="9" ry="11" fill="#c8453a" stroke="{K}" stroke-width="4"/>'
    return f'<path d="M-8 42 q8 6 16 0" fill="none" stroke="{K}" stroke-width="5" stroke-linecap="round"/>'


def hair(style, col):
    if style == 'troc_loc':   # 08/12: đầu TRỌC LỐC thật (Chí Phèo) – da đầu, chân tóc cạo xanh mờ, vệt bóng (style 'troc' cũ thực ra là tóc búi)
        return ('<path d="M-80 -10 Q-80 -84 0 -88 Q80 -84 80 -10 Q60 -50 0 -54 Q-60 -50 -80 -10 Z" fill="#6a6a60" opacity=".28"/>'
                '<path d="M-40 -70 Q-10 -84 22 -78" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" opacity=".55"/>')
    if style == 'troc':
        return (f'<circle cx="0" cy="-92" r="30" fill="{col}" stroke="{K}" stroke-width="6"/>'
                f'<path d="M-82 -6 Q-86 -84 0 -86 Q86 -84 82 -6 Q60 -46 0 -48 Q-60 -46 -82 -6 Z" fill="{col}" stroke="{K}" stroke-width="6"/>')
    if style == 'cao':
        return f'<path d="M-80 -16 Q-78 -84 0 -86 Q78 -84 80 -16 Q60 -40 0 -42 Q-60 -40 -80 -16 Z" fill="{col if col != '#1f1612' else '#6b625a'}" stroke="{K}" stroke-width="6"/>'
    if style == 'khan':
        return (f'<path d="M-86 -20 Q-90 -96 0 -98 Q90 -96 86 -20 Q60 -44 0 -46 Q-60 -44 -86 -20 Z" fill="{col if col != "#1f1612" else "#1d1d24"}" stroke="{K}" stroke-width="6"/>'
                f'<path d="M-80 -54 Q0 -74 80 -54 M-84 -36 Q0 -56 84 -36" fill="none" stroke="#4a4a5a" stroke-width="5"/>')
    if style == 'bac':
        return f'<path d="M-82 -10 Q-84 -80 0 -84 Q84 -80 82 -10 Q70 -30 50 -34 Q20 -56 -10 -40 Q-50 -50 -82 -10 Z" fill="#d8d4cc" stroke="{K}" stroke-width="6"/>'
    if style == 'mai':
        return (f'<path d="M-90 -10 Q-92 -100 0 -100 Q92 -100 90 -10 Q80 -36 58 -40 L54 -18 Q30 -44 6 -44 L2 -20 Q-26 -46 -50 -42 L-54 -18 Q-74 -38 -90 -10 Z" fill="{col}" stroke="{K}" stroke-width="6"/>'
                f'<circle cx="70" cy="-62" r="10" fill="#e7b43a" stroke="{K}" stroke-width="4"/>')
    if style == 'ngan':
        return f'<path d="M-84 -4 Q-90 -92 0 -94 Q90 -92 84 -4 Q78 -40 40 -50 Q0 -30 -40 -50 Q-78 -40 -84 -4 Z" fill="{col}" stroke="{K}" stroke-width="6"/>'
    if style == 'tem':
        return (f'<path d="M-84 0 Q-90 -92 0 -94 Q90 -92 84 0 Q70 -50 30 -46 L20 -26 L4 -48 Q-40 -54 -84 0 Z" fill="{col}" stroke="{K}" stroke-width="6"/>'
                f'<path d="M-70 -70 q-26 -4 -30 -30 q24 6 34 20 Z M70 -70 q26 -4 30 -30 q-24 6 -34 20 Z" fill="{col}" stroke="{K}" stroke-width="5"/>')
    if style == 'non':
        return (f'<path d="M-84 -6 Q-88 -80 0 -84 Q88 -80 84 -6 Q60 -40 0 -42 Q-60 -40 -84 -6 Z" fill="{col}" stroke="{K}" stroke-width="6"/>'
                f'<path d="M-130 -46 L0 -150 L130 -46 Q0 -26 -130 -46 Z" fill="#e8d49a" stroke="{K}" stroke-width="6"/>')
    return ''


def back_hair(style, col):
    if style == 'mai': return f'<path d="M-92 -20 Q-104 70 -84 110 L84 110 Q104 70 92 -20 Z" fill="{col}" stroke="{K}" stroke-width="6"/>'
    return ''


MAT = {
    'seo': '<path d="M30 -30 l40 34" stroke="#b03a2e" stroke-width="7" stroke-linecap="round"/>',
    'ria': f'<path d="M-4 30 q-26 14 -48 -4 M4 30 q26 14 48 -4" fill="none" stroke="{K}" stroke-width="8" stroke-linecap="round"/>',
    'rau': f'<path d="M-24 50 Q0 96 24 50" fill="#efece4" stroke="{K}" stroke-width="5"/>',
    # 16/12 (lượt 10:23): râu LÚN PHÚN (chấm nhỏ quanh cằm) cho Tràng – 'rau' trắng dưới miệng trông như đang cười cả khi sợ/buồn
    'lun_phun': ''.join(f'<circle cx="{x}" cy="{y}" r="2.6" fill="#3a2a20" opacity=".75"/>' for x, y in ((-34, 52), (-22, 60), (-9, 65), (5, 66), (19, 63), (32, 55), (-28, 64), (-15, 71), (0, 73), (14, 72), (27, 66))),
    'rau_den': f'<path d="M-36 48 Q-30 110 0 138 Q30 110 36 48 Q16 62 0 58 Q-16 62 -36 48 Z" fill="#2a2624" stroke="{K}" stroke-width="5"/><path d="M-10 72 q2 26 8 44 M12 70 q0 24 -6 40" stroke="#5a5450" stroke-width="3" fill="none"/><path d="M-4 30 q-24 14 -44 2 M4 30 q24 14 44 2" fill="none" stroke="#2a2624" stroke-width="9" stroke-linecap="round"/>',   # 18/12: râu dài Chánh Hợi
    'kinh': f'<circle cx="-30" cy="4" r="26" fill="none" stroke="{K}" stroke-width="5"/><circle cx="30" cy="4" r="26" fill="none" stroke="{K}" stroke-width="5"/><path d="M-4 4 h8" stroke="{K}" stroke-width="5"/>',
    'not_ruoi': f'<circle cx="-46" cy="40" r="5" fill="{K}"/>',
}

DO = {
    # 17/12: cuốc vác tay (cán gỗ, lưỡi sắt ở đầu trên), mấy que củi, tàu lá chuối
    'cuoc': f'<g transform="translate(70 -168) rotate(14)"><path d="M0 60 V-250" stroke="{K}" stroke-width="18" stroke-linecap="round"/><path d="M0 60 V-250" stroke="#a0703e" stroke-width="10" stroke-linecap="round"/><path d="M-8 -262 L14 -262 L92 -214 L84 -186 L6 -232 Z" fill="#8a8e92" stroke="{K}" stroke-width="5" stroke-linejoin="round"/></g>',
    # 19/12 (tập 15): BÚA TẠ (cán gỗ dài, đầu sắt vuông) và KÌM rèn (hai càng sắt dài kẹp miếng sắt nung đỏ)
    'bua': f'<g transform="translate(70 -168) rotate(18)"><path d="M0 60 V-210" stroke="{K}" stroke-width="18" stroke-linecap="round"/><path d="M0 60 V-210" stroke="#b89a5a" stroke-width="10" stroke-linecap="round"/><rect x="-40" y="-262" width="80" height="58" rx="8" fill="#3a3e44" stroke="{K}" stroke-width="6"/></g>',
    'kim': f'<g transform="translate(70 -168) rotate(-60)"><path d="M0 0 L0 -220 M10 0 L18 -220" stroke="{K}" stroke-width="9" stroke-linecap="round"/><rect x="-20" y="-260" width="50" height="40" rx="6" fill="#ff6a1a" stroke="{K}" stroke-width="5"/></g>',
    'cui': f'<g transform="translate(70 -168) rotate(-16)">' + ''.join(f'<path d="M-70 {i * 15 - 14} H74" stroke="{K}" stroke-width="18" stroke-linecap="round"/><path d="M-70 {i * 15 - 14} H74" stroke="{c}" stroke-width="10" stroke-linecap="round"/>' for i, c in enumerate(('#8a5a30', '#a0703e', '#7a4c26'))) + '</g>',
    'la': f'<g transform="translate(70 -176) rotate(-30)"><path d="M-20 10 Q60 -70 210 -30 Q110 50 -20 10 Z" fill="#62a044" stroke="{K}" stroke-width="5"/><path d="M-16 8 Q90 -20 196 -28" stroke="#3e7a32" stroke-width="4" fill="none"/></g>',
    'chai': f'<g transform="translate(76 -180) rotate(20)"><rect x="-14" y="-40" width="28" height="56" rx="10" fill="#d8e8dc" stroke="{K}" stroke-width="5"/><rect x="-7" y="-52" width="14" height="14" fill="#a06a3a" stroke="{K}" stroke-width="4"/></g>',
    'quat': f'<g transform="translate(74 -168)"><path d="M0 0 l-30 -60 l60 0 Z" fill="#e8c46a" stroke="{K}" stroke-width="5"/></g>',
    'ro': f'<g transform="translate(70 -160)"><ellipse cx="0" cy="0" rx="34" ry="14" fill="#c8a060" stroke="{K}" stroke-width="5"/><path d="M-34 0 q34 30 68 0" fill="#b08848" stroke="{K}" stroke-width="5"/></g>',
    'sach': f'<g transform="translate(66 -190) rotate(-10)"><rect x="-26" y="-36" width="52" height="66" rx="5" fill="#b8442e" stroke="{K}" stroke-width="5"/></g>',
    'co': '<path d="M70 -168 L80 -340" stroke="#8a5a2a" stroke-width="10" stroke-linecap="round"/><path d="M80 -338 L176 -334 L172 -270 L82 -272 Z" fill="#da251d" stroke="#7a1410" stroke-width="4" stroke-linejoin="round"/><path d="M126.0 -319.0 L130.4 -306.1 L144.1 -305.9 L133.1 -297.7 L137.2 -284.6 L126.0 -292.5 L114.8 -284.6 L118.9 -297.7 L107.9 -305.9 L121.6 -306.1 Z" fill="#ffde00"/>',   # 2/1/2027 (tập 43): lá cờ đỏ sao vàng cầm tay
    'gay': '<path d="M72 -170 L84 -2" stroke="#8a5a2a" stroke-width="10" stroke-linecap="round"/>',
    'duoc': '<path d="M70 -168 L80 -300" stroke="#8a5a2a" stroke-width="11" stroke-linecap="round"/><path d="M80 -300 C58 -330 70 -360 84 -392 C92 -362 108 -340 96 -302 Z" fill="#ff9a1a" stroke="#c2410c" stroke-width="4"/><path d="M84 -306 C76 -322 82 -340 86 -356 C92 -338 96 -322 90 -306 Z" fill="#ffe680"/>',   # 24/12: bó đuốc
    # 08/12: chổi tre – cán tre + bó nan xòe ở đầu dưới
    'choi': f'<g><path d="M72 -176 L92 -40" stroke="#9ab04a" stroke-width="9" stroke-linecap="round"/><path d="M92 -40 L70 6 M92 -40 L84 10 M92 -40 L98 10 M92 -40 L112 6 M92 -40 L122 0" stroke="#c8a060" stroke-width="5" stroke-linecap="round"/><path d="M84 -46 h18" stroke="{K}" stroke-width="5"/></g>',
    'roi': '<path d="M70 -170 L140 -300" stroke="#6a4a2a" stroke-width="9" stroke-linecap="round"/>',
    'tien': f'<g transform="translate(74 -170)"><circle r="20" fill="#e7b43a" stroke="{K}" stroke-width="5"/><rect x="-6" y="-6" width="12" height="12" fill="#b88a20" stroke="{K}" stroke-width="3"/></g>',
    'quan_tien': f'<g transform="translate(74 -150)"><path d="M0 -20 V60" stroke="#7a5a2a" stroke-width="4"/>' + ''.join(f'<ellipse cx="0" cy="{-10 + i * 14}" rx="16" ry="7" fill="#c9a24a" stroke="{K}" stroke-width="3"/>' for i in range(5)) + '</g>',
    'giay': f'<g transform="translate(78 -186) rotate(8)"><rect x="-24" y="-34" width="48" height="64" fill="#f4ecd6" stroke="{K}" stroke-width="5"/><path d="M-14 -18 h28 M-14 -4 h28 M-14 10 h18" stroke="#8a7a5a" stroke-width="4"/></g>',
    'so': f'<g transform="translate(80 -186) rotate(6)"><rect x="-34" y="-40" width="68" height="80" fill="#7a3a2a" stroke="{K}" stroke-width="5"/><rect x="-26" y="-30" width="52" height="20" fill="#f4e2b8" stroke="{K}" stroke-width="3"/></g>',
    'den': f'<g transform="translate(78 -172)"><ellipse cx="0" cy="0" rx="18" ry="12" fill="#c89a40" stroke="{K}" stroke-width="4"/><path d="M0 -12 q-8 -18 0 -30 q8 12 0 30 Z" fill="#ffcf4a"/></g>',
    # 01/12 Tắt đèn P2: bát cháo bốc khói, nồi đất, cuộn dây thừng
    'bat': f'<g transform="translate(78 -176)"><path d="M-34 -6 H34 Q30 30 0 32 Q-30 30 -34 -6 Z" fill="#f1ece0" stroke="{K}" stroke-width="5"/>'
           f'<ellipse cx="0" cy="-6" rx="34" ry="9" fill="#efe4c8" stroke="{K}" stroke-width="4"/>'
           f'<path d="M-12 -18 q-8 -14 0 -26 M10 -18 q8 -14 0 -26" stroke="#bbb" stroke-width="4" fill="none" opacity=".8"/></g>',
    'noi': f'<g transform="translate(78 -160)"><path d="M-40 -20 Q-46 30 0 34 Q46 30 40 -20 Z" fill="#6a4a3a" stroke="{K}" stroke-width="5"/>'
           f'<ellipse cx="0" cy="-20" rx="42" ry="11" fill="#efe4c8" stroke="{K}" stroke-width="4"/>'
           f'<path d="M-16 -34 q-8 -16 0 -30 M14 -34 q8 -16 0 -30" stroke="#bbb" stroke-width="4" fill="none" opacity=".8"/></g>',
    # 12/12 (lượt 10:23): vẽ lại THÚNG TRE (bản cũ trông như cuộn dây) – lòng thúng nông, nan đan chéo, vành tre to, gạo/cám trắng ngà trong lòng
    'thung': f'<g transform="translate(78 -164)"><path d="M-44 -8 Q-40 30 0 34 Q40 30 44 -8 Z" fill="#c8a060" stroke="{K}" stroke-width="5"/>'
             + ''.join(f'<path d="M{-36 + i * 12} -6 L{-28 + i * 12} 28" stroke="#9a7a3a" stroke-width="3"/>' for i in range(6))
             + ''.join(f'<path d="M{36 - i * 12} -6 L{28 - i * 12} 28" stroke="#a8884a" stroke-width="3"/>' for i in range(6))
             + f'<ellipse cx="0" cy="-8" rx="44" ry="11" fill="#f0e6c8" stroke="{K}" stroke-width="5"/>'
             f'<path d="M-30 -10 q8 -6 16 0 M2 -12 q8 -5 16 0" stroke="#d8c8a0" stroke-width="3" fill="none"/>'
             f'<ellipse cx="0" cy="-8" rx="46" ry="12" fill="none" stroke="#8a6a2a" stroke-width="5"/></g>',
    # 05/12 (Liên Thiên XK T6): lá thư (phong bì có tem + dấu bưu điện) và ống tre tiết kiệm có khe bỏ tiền
    'thu': f'<g transform="translate(80 -178) rotate(-8)"><rect x="-38" y="-26" width="76" height="52" rx="3" fill="#f4ecd6" stroke="{K}" stroke-width="5"/>'
           f'<path d="M-38 -26 L0 4 L38 -26" fill="none" stroke="{K}" stroke-width="4"/><rect x="18" y="-20" width="14" height="16" fill="#c8503a" stroke="{K}" stroke-width="2"/>'
           f'<circle cx="12" cy="-10" r="9" fill="none" stroke="#5a6a8a" stroke-width="2.5"/><path d="M-28 12 h30 M-28 18 h20" stroke="#8a7a5a" stroke-width="3"/></g>',
    # 16/12 (lượt 10:23, Vợ nhặt tập 9): BAO THÓC vác trên vai – bao cói vắt ngang vai phải, có tay giữ
    'bao': f'<g transform="translate(34 -296) rotate(-8)"><rect x="-64" y="-58" width="196" height="84" rx="34" fill="#d8c08a" stroke="{K}" stroke-width="6"/>'
           f'<path d="M-36 -30 h40 M34 -8 h44 M-20 4 h30 M74 -36 h30" stroke="#a88c54" stroke-width="5" stroke-linecap="round"/><path d="M132 -30 l22 -12 l-4 22 l6 18 l-24 -10" fill="#c4a868" stroke="{K}" stroke-width="5" stroke-linejoin="round"/></g>'
           f'<path d="M52 -240 Q92 -244 88 -272" fill="none" stroke="{K}" stroke-width="20" stroke-linecap="round"/><circle cx="88" cy="-276" r="15" fill="#f2c9a0" stroke="{K}" stroke-width="5"/>',
    # 17/12 (Vợ nhặt tập 10): QUANG GÁNH – đòn tre ngang vai, hai thúng treo hai đầu
    'ganh': f'<path d="M-168 -262 Q0 -300 168 -262" stroke="{K}" stroke-width="17" fill="none" stroke-linecap="round"/><path d="M-168 -262 Q0 -300 168 -262" stroke="#b8a050" stroke-width="9" fill="none" stroke-linecap="round"/>'
            + ''.join(f'<g transform="translate({x} -262)"><path d="M0 0 L-46 142 M0 0 L46 142 M0 0 V142" stroke="#6a5028" stroke-width="5"/><path d="M-56 142 Q-50 190 0 194 Q50 190 56 142 Z" fill="#c8a060" stroke="{K}" stroke-width="6"/><path d="M-38 150 L-28 186 M-12 152 L-8 190 M14 152 L10 190 M38 150 L28 186" stroke="#9a7a3a" stroke-width="4"/><ellipse cx="0" cy="142" rx="57" ry="14" fill="#e6d8b0" stroke="{K}" stroke-width="5"/></g>' for x in (-164, 164))
            + f'<path d="M52 -244 Q92 -250 84 -272" fill="none" stroke="{K}" stroke-width="18" stroke-linecap="round"/><circle cx="84" cy="-276" r="14" fill="#c8956a" stroke="{K}" stroke-width="5"/>',
    'ong_tre': f'<g transform="translate(78 -170)"><rect x="-20" y="-46" width="40" height="92" rx="8" fill="#9ab04a" stroke="{K}" stroke-width="5"/>'
               f'<path d="M-20 -14 h40 M-20 22 h40" stroke="#5e7a2a" stroke-width="5"/><ellipse cx="0" cy="-46" rx="20" ry="6" fill="#c8d48a" stroke="{K}" stroke-width="4"/>'
               f'<rect x="-9" y="-49" width="18" height="5" rx="2" fill="#3a2a1a"/></g>',
}


def arm(d, col):
    return (f'<path d="{d}" fill="none" stroke="{K}" stroke-width="22" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="{col}" stroke-width="12" stroke-linecap="round"/>')


def hand(x, y): return f'<circle cx="{f(x)}" cy="{f(y)}" r="15" fill="{SK}" stroke="{K}" stroke-width="5"/>'


def figure(c, expr='normal', blink=False, talk=False, step=0.0, pose='dung', t=0.0, nod=0.0, look=0.0, wave=0.0):
    """Nhân vật chibi tại gốc (0,0) = giữa hai chân chạm đất. Cao ~ 450 khi đứng."""
    if pose == 'nam':
        g = figure(c, expr, blink, talk, 0.0, 'dung', t, 0.0, look)
        return f'<g transform="translate(190 -96) rotate(-90)">{g}</g>'
    a, a2 = c.get('ao', '#8a7a62'), c.get('ao2', c.get('ao', '#8a7a62'))
    o = []
    lx = 10 * math.sin(step * 2 * math.pi)
    dy = {'ngoi': 92, 'quy': 70}.get(pose, 0)
    if pose == 'ngoi':
        o.append(f'<path d="M-30 -20 L60 -14 M-10 -10 L80 -4" stroke="{K}" stroke-width="9" fill="none" stroke-linecap="round"/>'
                 f'<path d="M-50 -78 L-50 -6 L60 -4 L60 -40 Z" fill="{c.get("quan", "#efe8d8")}" stroke="{K}" stroke-width="6" stroke-linejoin="round"/>')
    elif pose == 'quy':
        o.append(f'<path d="M-44 -100 L-46 -30 L46 -30 L44 -100 Z" fill="{c.get("quan", "#efe8d8")}" stroke="{K}" stroke-width="6" stroke-linejoin="round"/>'
                 f'<path d="M-46 -30 L-80 -6 M46 -30 L80 -6" stroke="{K}" stroke-width="9" stroke-linecap="round"/>')
    else:
        o.append(f'<path d="M-22 -100 L{f(-26 + lx)} -14 M22 -100 L{f(26 - lx)} -14" stroke="{K}" stroke-width="9" fill="none" stroke-linecap="round"/>'
                 f'<path d="M{f(-50 + lx)} -6 q22 -18 40 0 Z M{f(10 - lx)} -6 q22 -18 40 0 Z" fill="#7a4a2a" stroke="{K}" stroke-width="5"/>'
                 f'<path d="M-44 -170 L-46 -92 L-6 -92 L0 -130 L6 -92 L46 -92 L44 -170 Z" fill="{c.get("quan", "#efe8d8")}" stroke="{K}" stroke-width="6" stroke-linejoin="round"/>')
    up = []
    if c.get('dai') and pose in ('dung', 'troi', 'cui'):
        up.append(f'<path d="M-52 -260 Q-62 -160 -50 -96 L-6 -96 L0 -150 L6 -96 L50 -96 Q62 -160 52 -260 Z" fill="{a2}" stroke="{K}" stroke-width="6" stroke-linejoin="round"/>')
    up.append(f'<path d="M-54 -262 Q-62 -210 -54 -160 L54 -160 Q62 -210 54 -262 Q28 -276 0 -276 Q-28 -276 -54 -262 Z" fill="{a}" stroke="{K}" stroke-width="6" stroke-linejoin="round"/>')
    if c.get('xam'):   # 08/12: áo phanh ngực + hình xăm rồng phượng (Chí Phèo, SGK: "ngực phanh, đầy những nét chạm trổ rồng phượng")
        up.append(f'<path d="M-26 -270 L0 -168 L26 -270 Z" fill="{c.get("da", SK)}" stroke="{K}" stroke-width="5" stroke-linejoin="round"/>'
                  '<path d="M-14 -256 q10 8 2 18 q-10 10 2 22 q8 8 0 16" fill="none" stroke="#2e4a8a" stroke-width="4" stroke-linecap="round"/>'
                  '<path d="M4 -250 q12 -4 12 8 q0 10 -10 10 M8 -226 l8 -6 l-2 10" fill="none" stroke="#2e4a8a" stroke-width="3.5" stroke-linecap="round"/>'
                  '<circle cx="-6" cy="-244" r="2.5" fill="#b8442e"/>')
    if c.get('va'):   # 15/12 (lượt 10:23, Vợ nhặt tập 7): ÁO VÁ – 2 miếng vá khác màu có mũi khâu, gấu áo sờn rách
        up.append(f'<path d="M-40 -216 L-12 -220 L-10 -190 L-38 -186 Z" fill="{c.get("mau_va", "#a89878")}" stroke="{K}" stroke-width="3" stroke-dasharray="6 4"/>'
                  f'<path d="M14 -256 L36 -252 L34 -230 L12 -234 Z" fill="{c.get("mau_va2", "#6a7a82")}" stroke="{K}" stroke-width="3" stroke-dasharray="6 4"/>'
                  f'<path d="M-54 -160 l8 12 l8 -12 l9 10 l8 -10 M18 -160 l8 13 l9 -13 l8 10 l8 -10" fill="{a}" stroke="{K}" stroke-width="4" stroke-linejoin="round"/>')
    if c.get('tapde'):   # 19/12 (tập 15): TẠP DỀ DA thợ rèn (bác Thọ) – yếm da nâu che ngực tới gối, dây đeo cổ, vết cháy xém
        up.append(f'<path d="M-40 -250 L-46 -120 Q0 -108 46 -120 L40 -250 Q0 -240 -40 -250 Z" fill="#6a4228" stroke="{K}" stroke-width="5" stroke-linejoin="round"/>'
                  '<path d="M-36 -250 Q0 -290 36 -250" stroke="#4a2a18" stroke-width="6" fill="none"/><circle cx="-14" cy="-196" r="6" fill="#3a2216"/><circle cx="18" cy="-160" r="5" fill="#3a2216"/>')
    if c.get('khanvai'):   # khăn vải vắt vai trái
        up.append(f'<path d="M-58 -266 Q-30 -282 -12 -262 L-24 -200 Q-40 -196 -50 -206 Z" fill="#efe6cf" stroke="{K}" stroke-width="5" stroke-linejoin="round"/>')
    if c.get('vet'): up.append('<path d="M-30 -236 l14 10 M-24 -244 l14 10" stroke="#8a2a20" stroke-width="5"/>')
    tay = 'sau' if pose == 'troi' else c.get('tay', 'xuoi')
    w = 20 * math.sin(wave * 2 * math.pi)
    if tay == 'chia':
        up.append(arm(f'M-52 -250 Q-100 {f(-230 + w)} -130 {f(-246 + w)}', a) + hand(-138, -250 + w))
    elif tay == 'om':
        up.append(arm('M-52 -250 Q-80 -300 -40 -330', a) + hand(-34, -334) + arm('M52 -250 Q80 -300 40 -330', a) + hand(34, -334))
    elif tay == 'gio':
        up.append(arm(f'M-52 -250 Q-100 -300 -96 {f(-360 + w)}', a) + hand(-96, -366 + w) + arm(f'M52 -250 Q100 -300 96 {f(-360 - w)}', a) + hand(96, -366 - w))
    elif tay == 'chi':
        up.append(arm('M-52 -250 Q-74 -210 -66 -172', a) + hand(-66, -164) + arm(f'M52 -250 Q110 {f(-260 + w * .4)} 150 {f(-270 + w * .4)}', a) + hand(158, -272 + w * .4))
    elif tay == 'sau':
        up.append(arm('M-52 -250 Q-70 -220 -40 -190', a) + arm('M52 -250 Q70 -220 40 -190', a))
    else:
        up.append(arm('M-52 -250 Q-74 -210 -66 -172', a) + hand(-66, -164))
    if tay not in ('om', 'gio', 'chi', 'sau'):
        up.append(arm('M52 -250 Q74 -210 66 -172', a) + hand(66, -164))
    if c.get('do') and tay not in ('om', 'gio', 'sau', 'chi'): up.append(DO.get(c['do'], ''))
    if pose == 'troi':
        up.append('<path d="M-60 -250 Q0 -230 60 -250 M-62 -215 Q0 -195 62 -215 M-58 -180 Q0 -160 58 -180" fill="none" stroke="#c8a060" stroke-width="10"/>'
                  '<path d="M-60 -250 Q0 -230 60 -250 M-62 -215 Q0 -195 62 -215 M-58 -180 Q0 -160 58 -180" fill="none" stroke="#7a5a2a" stroke-width="3" stroke-dasharray="6 6"/>')
    mt = ''.join(MAT.get(m, '') for m in (c.get('mat') or '').split())
    col = c.get('mau_toc', '#1f1612')
    ex = tears(t) if expr == 'cry' else ''
    head = (f'<g transform="translate(0 {f(-364 + nod)})">{back_hair(c.get("toc", "ngan"), col)}'
            f'<ellipse cx="0" cy="0" rx="86" ry="82" fill="{c.get("da", SK)}" stroke="{K}" stroke-width="6"/>'
            f'<ellipse cx="-50" cy="30" rx="16" ry="9" fill="#f29a8e" opacity=".75"/><ellipse cx="50" cy="30" rx="16" ry="9" fill="#f29a8e" opacity=".75"/>'
            f'{eyes(expr, blink, look)}{mouth(expr, talk)}{hair(c.get("toc", "ngan"), col)}{mt}{ex}</g>')
    if c.get('lung'):   # 17/12: nhìn từ SAU LƯNG (cú máy qua vai) – đầu phủ tóc, không mặt
        bc = {'bac': '#d8d4cc', 'khan': col if col != '#1f1612' else '#1d1d24'}.get(c.get('toc'), col)
        head = (f'<g transform="translate(0 {f(-364 + nod)})">{back_hair(c.get("toc", "ngan"), col)}<ellipse cx="-84" cy="8" rx="13" ry="18" fill="{c.get("da", SK)}" stroke="{K}" stroke-width="5"/><ellipse cx="84" cy="8" rx="13" ry="18" fill="{c.get("da", SK)}" stroke="{K}" stroke-width="5"/>'
                f'<ellipse cx="0" cy="-4" rx="88" ry="88" fill="{bc}" stroke="{K}" stroke-width="6"/><path d="M-44 -50 Q-20 -72 14 -68" stroke="#ffffff" stroke-width="7" fill="none" stroke-linecap="round" opacity=".18"/>'
                + (f'<circle cx="0" cy="-20" r="30" fill="{bc}" stroke="{K}" stroke-width="5"/>' if c.get('toc') == 'bac' else '') + '</g>')
    if c.get('nhan') and tay in ('xuoi', 'chia'): up.append(f'<circle cx="66" cy="-158" r="8" fill="none" stroke="{K}" stroke-width="9"/><circle cx="66" cy="-158" r="8" fill="none" stroke="#f0c040" stroke-width="5"/>')   # nhẫn vàng
    if c.get('beo'): o = ['<g transform="scale(1.34 1)">'] + o + ['</g>']; up = ['<g transform="scale(1.36 1)">'] + up + [f'<path d="M-40 -196 Q0 -176 40 -196" stroke="{K}" stroke-width="4" fill="none" opacity=".5"/></g>']   # 18/12: thân béo (Chánh Hợi)
    body = ''.join(up) + head
    if pose == 'cui': body = f'<g transform="translate(0 -170) rotate(18) translate(0 170)">{body}</g>'
    if dy: body = f'<g transform="translate(0 {dy})">{body}</g>'
    o.append(body)
    return ''.join(o)


def tag(label, x, y, s=1.0):
    w = len(label) * 21 + 40
    return (f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})"><path d="M0 -16 L-12 -38 M0 -16 L12 -38" stroke="#5a3a1a" stroke-width="3"/>'
            f'<rect x="{f(-w / 2)}" y="-14" width="{f(w)}" height="44" rx="6" fill="#f4e2b8" stroke="#5a3a1a" stroke-width="4"/>'
            f'<text x="0" y="18" text-anchor="middle" font-family="Fira Sans" font-weight="800" font-size="27" fill="#3a2410">{label}</text></g>')


def cho(x, y, s=1.0, ts=0.0):
    b = 3 * math.sin(ts * 6); w = 14 * math.sin(ts * 9)
    return (f'<g transform="translate({f(x)} {f(y + b)}) scale({f(s)})"><ellipse cx="0" cy="-40" rx="50" ry="30" fill="#e0a050" stroke="{K}" stroke-width="6"/>'
            f'<circle cx="44" cy="-74" r="26" fill="#e0a050" stroke="{K}" stroke-width="6"/><circle cx="52" cy="-80" r="5" fill="{K}"/>'
            f'<path d="M30 -96 q-6 -16 8 -20 q4 12 -8 20 Z" fill="#c07a30" stroke="{K}" stroke-width="4"/>'
            f'<path d="M-24 -14 v14 M20 -14 v14 M-50 -48 q{f(-20 + w)} -20 -10 -34" stroke="{K}" stroke-width="7" fill="none" stroke-linecap="round"/></g>')


def o_cho(x, y, s=1.0, ts=0.0):
    o = [f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">']
    for i, px in enumerate((-40, 0, 40)):
        b = 4 * math.sin(ts * 7 + i)
        o.append(f'<circle cx="{px}" cy="{f(-60 + b)}" r="24" fill="#e0a050" stroke="{K}" stroke-width="5"/><circle cx="{px + 8}" cy="{f(-64 + b)}" r="4" fill="{K}"/>')
    o.append(f'<path d="M-80 -50 L80 -50 L64 0 L-64 0 Z" fill="#c8a060" stroke="{K}" stroke-width="6"/><path d="M-72 -30 H72 M-68 -14 H68" stroke="#a8843e" stroke-width="4"/></g>')
    return ''.join(o)


# ---------------- bối cảnh ----------------
H0 = 470


def sky(ts, night=False):
    o = [f'<rect width="{PW}" height="{PH}" fill="{"#2e3a6a" if night else "#cfe6ee"}"/>']
    if night:
        o.append(f'<circle cx="860" cy="110" r="44" fill="#f6eec8" stroke="{K}" stroke-width="4"/>')
        for i in range(14): o.append(f'<circle cx="{(i * 151) % PW}" cy="{30 + (i * 53) % 200}" r="3" fill="#fff" opacity="{.4 + .6 * abs(math.sin(ts * 2 + i)):.2f}"/>')
    else:
        for i in range(3):
            cx = (120 + i * 360 + ts * 14) % (PW + 200) - 100
            o.append(f'<ellipse cx="{f(cx)}" cy="{70 + i * 30}" rx="72" ry="24" fill="#fff" stroke="#9cb8c4" stroke-width="3"/>')
    o.append(f'<path d="M0 360 Q200 280 420 350 Q640 270 860 340 Q960 320 {PW} 330 L{PW} {PH} L0 {PH} Z" fill="{"#4a6a5a" if night else "#a9cf9a"}" stroke="{K}" stroke-width="3"/>')
    return ''.join(o)


def chuoi(x, y, s=1.0, t=0.0):
    """08/12: cây chuối – thân xanh nhạt; 09/12: tàu lá BẢN TO hình mái chèo, rủ xuống, rách mép theo gân
    (bản cũ lá thon nhọn trông như lá dừa), đung đưa theo gió."""
    a = 4 * math.sin(t * 1.3); o = [f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">',
         f'<path d="M-18 0 L-11 -230 L11 -230 L18 0 Z" fill="#a8b86a" stroke="{K}" stroke-width="5"/>'
         f'<path d="M-8 -20 L-4 -200 M6 -40 L4 -210" stroke="#8a9a52" stroke-width="3"/>']
    for k, ang in enumerate((-115, -60, -10, 50, 110)):
        r = ang + a * (1 if k % 2 else -1); L = 165 if k in (1, 2, 3) else 140
        o.append(f'<g transform="translate(0 -226) rotate({f(r)})">'
                 f'<path d="M0 0 C-30 -12 -40 -{L * .6:.0f} -18 -{L} C0 -{L + 10} 6 -{L + 10} 20 -{L} C40 -{L * .6:.0f} 30 -12 0 0 Z" fill="#5e9a3e" stroke="{K}" stroke-width="4" stroke-linejoin="round"/>'
                 f'<path d="M1 -4 V-{L + 4}" stroke="#3e7a2e" stroke-width="4"/>'
                 f'<path d="M-34 -{L * .45:.0f} l18 6 M33 -{L * .7:.0f} l-17 7 M-28 -{L * .8:.0f} l14 5" stroke="{K}" stroke-width="3"/></g>')
    o.append('</g>'); return ''.join(o)


def bamboo(x, y, s=1.0, t=0.0):
    sw = 4 * math.sin(t * 1.3 + x)
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 Q{f(sw)} -150 {f(sw * 2)} -300 M30 0 Q{f(30 + sw)} -140 {f(40 + sw * 2)} -270" stroke="#4f8a3a" stroke-width="12" fill="none"/>'
            f'<path d="M{f(sw * 2)} -300 q-60 10 -80 40 M{f(sw * 2)} -260 q60 0 80 30 M{f(40 + sw * 2)} -230 q-50 -10 -80 10" stroke="#5c9a46" stroke-width="16" fill="none" stroke-linecap="round"/></g>')


def thatch_house(x, y, w=340, door=True):
    return (f'<path d="M{x} {y} L{x} {y - 170} L{x + w} {y - 170} L{x + w} {y} Z" fill="#efe0bc" stroke="{K}" stroke-width="5"/>'
            f'<path d="M{x - 40} {y - 160} L{x + w / 2} {y - 290} L{x + w + 40} {y - 160} Z" fill="#c9a25a" stroke="{K}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M{x - 10} {y - 170} L{x + w / 2} {y - 270} L{x + w + 10} {y - 170}" fill="none" stroke="#a8843e" stroke-width="4"/>'
            + (f'<rect x="{x + w / 2 - 35}" y="{y - 100}" width="70" height="100" fill="#6a4a2a" stroke="{K}" stroke-width="5"/>' if door else '')
            + f'<rect x="{x + 30}" y="{y - 130}" width="56" height="44" fill="#9fc6d6" stroke="{K}" stroke-width="5"/>')


def leu_ra(x, y, t=0.0):
    """09/12: túp lều rạ của Chí bên bờ sông (nền 'leu' / 'leu_dem'): vách đất trát rơm, mái rạ thấp xơ mép
    (sợi rạ rung nhẹ trong gió), cửa tối, luống khoai lang nhỏ phía trước. x = tâm lều, y = chân lều."""
    o = [f'<g transform="translate({f(x)} {f(y)})">',
         f'<path d="M-120 0 L-112 -118 L112 -118 L120 0 Z" fill="#b08a5a" stroke="{K}" stroke-width="5"/>']
    for k in range(7):   # vệt rơm trong vách đất
        xx = -96 + k * 30; o.append(f'<path d="M{xx} {-100 + (k * 23) % 70} l16 6" stroke="#e0c890" stroke-width="3"/>')
    o.append(f'<path d="M-26 0 V-82 Q0 -98 26 -82 V0 Z" fill="#3a2a1e" stroke="{K}" stroke-width="5"/>'
             f'<path d="M-160 -104 L0 -232 L160 -104 Z" fill="#c9a25a" stroke="{K}" stroke-width="6" stroke-linejoin="round"/>'
             f'<path d="M-118 -136 L0 -214 L118 -136 M-76 -170 L0 -222 L76 -170" fill="none" stroke="#a8843e" stroke-width="4"/>')
    for k in range(13):   # mép rạ tua tủa, lay theo gió
        xx = -156 + k * 26; a = 3 * math.sin(t * 2.4 + k)
        o.append(f'<path d="M{xx} -104 l{f(a - 3)} 20" stroke="#a8843e" stroke-width="4" stroke-linecap="round"/>')
    o.append(f'<path d="M-150 -104 H150" stroke="{K}" stroke-width="4"/>')
    for k in range(3):   # luống khoai lang trước lều
        xx = -90 + k * 60
        o.append(f'<path d="M{xx - 26} 44 Q{xx} 18 {xx + 26} 44 Z" fill="#8a6a42" stroke="{K}" stroke-width="4"/>'
                 f'<path d="M{xx} 30 q{f(-8 + 3 * math.sin(t * 2 + k))} -18 -16 -14 M{xx} 30 q{f(8 + 3 * math.sin(t * 2 + k))} -20 16 -16" stroke="#4f8a3a" stroke-width="5" fill="none" stroke-linecap="round"/>')
    o.append('</g>'); return ''.join(o)


def fence(x0, x1, y):
    o = []
    for x in range(x0, x1, 46):
        o.append(f'<path d="M{x} {y} L{x} {y - 58} L{x + 14} {y - 74} L{x + 28} {y - 58} L{x + 28} {y} Z" fill="#d8b878" stroke="{K}" stroke-width="4"/>')
    o.append(f'<path d="M{x0} {y - 38} H{x1}" stroke="{K}" stroke-width="5"/>')
    return ''.join(o)


def bg(name, ts=0.0):
    o = []
    night = name.endswith('_dem')
    base = name[:-4] if night else name
    if base in ('lang', 'dinh', 'dong', 'ngo', 'mo', 'cong_giau', 'san', 'song', 'ao', 'leu', 'cho_tinh', 'xom', 'de', 'doi', 'doc', 'cong_chanh', 'xuong', 'xuong_moi', 'lo_nguoi', 'ruong', 'ben'):
        o.append(sky(ts, night))
    if base in ('xuong', 'xuong_moi', 'lo_nguoi'):   # 19/12 (lượt 10:23, Vợ nhặt tập 15): lò rèn bác Thọ (nguội) + xưởng lán tre cạnh bến (lò đỏ lửa)
        import icon_ren
        o.append(icon_ren.nen(base, ts, night))
    if base == 'ben':   # 21/12 (lượt 00:23, Vợ nhặt tập 18): bến sông khúc gốc gạo – mặt sông rộng, cây gạo, lán xưởng bên phải (guồng là icon)
        import icon_guong
        o.append(icon_guong.nen(base, ts, night))
    if base == 'ruong':   # 20/12 (lượt 00:23, Vợ nhặt tập 16): thửa ruộng khô sau gặt cạnh xóm – gốc rạ, bờ ruộng, lũy tre, nửa trái đã cày
        import icon_cay
        o.append(icon_cay.nen(base, ts, night))
    if base == 'cho_tinh':   # 12/12 (lượt 10:23, Vợ nhặt): CHỢ TỈNH trước cửa NHÀ KHO thóc – tường gạch vôi, mái ngói, cửa kho gỗ, biển KHO THÓC, 2 lều chợ mái rạ, đường đất
        o.append(f'<rect x="0" y="{H0}" width="{PW}" height="{PH - H0}" fill="#d6b88a" stroke="{K}" stroke-width="3"/>'
                 f'<rect x="250" y="190" width="520" height="{H0 - 190}" fill="#e8dcc4" stroke="{K}" stroke-width="6"/>'
                 f'<path d="M220 200 L510 110 L800 200 Z" fill="#a8503a" stroke="{K}" stroke-width="6"/>'
                 + ''.join(f'<path d="M{260 + i * 36} {200 - (i if i < 8 else 15 - i) * 10} L{250 + i * 36} 200" stroke="#8a3a2a" stroke-width="3"/>' for i in range(15))
                 + f'<rect x="420" y="290" width="180" height="{H0 - 290}" fill="#7a5232" stroke="{K}" stroke-width="6"/>'
                 f'<path d="M510 290 V{H0} M430 330 H590 M430 400 H590" stroke="#5a3a22" stroke-width="5"/>'
                 f'<rect x="410" y="220" width="200" height="46" fill="#f4e2b8" stroke="{K}" stroke-width="4"/>'
                 f'<text x="510" y="254" text-anchor="middle" font-family="Fira Sans" font-weight="900" font-size="32" fill="#6a1e14">KHO THÓC</text>'
                 f'<path d="M270 {H0 - 10} H400 M620 {H0 - 10} H750" stroke="#b8a888" stroke-width="8"/>')
        for x0 in (-30, 830):   # lều chợ mái rạ hai bên
            o.append(f'<path d="M{x0} 300 L{x0 + 110} 250 L{x0 + 220} 300 Z" fill="#c9a25a" stroke="{K}" stroke-width="5"/>'
                     f'<path d="M{x0 + 20} 300 V{H0} M{x0 + 200} 300 V{H0}" stroke="#7a5a2a" stroke-width="10"/>'
                     f'<rect x="{x0 + 10}" y="{H0 - 70}" width="200" height="16" fill="#8a6238" stroke="{K}" stroke-width="4"/>'
                     f'<ellipse cx="{x0 + 70}" cy="{H0 - 78}" rx="34" ry="12" fill="#6ab04a" stroke="{K}" stroke-width="3"/>'
                     f'<ellipse cx="{x0 + 150}" cy="{H0 - 78}" rx="34" ry="12" fill="#e8d8a8" stroke="{K}" stroke-width="3"/>')
        for i in range(5): o.append(f'<path d="M{100 + i * 200} {H0 + 60 + (i % 2) * 90} q30 -8 60 0" stroke="#b89a6a" stroke-width="5" fill="none"/>')
    if base == 'lang':
        o.append(f'<rect x="0" y="{H0}" width="{PW}" height="{PH - H0}" fill="#e2c898" stroke="{K}" stroke-width="3"/>')
        o.append(thatch_house(80, H0 + 10)); o.append(fence(440, PW, H0 + 10)); o.append(bamboo(930, H0, 1.0, ts))
    if base == 'xom':   # 13/12 (lượt 00:23, Vợ nhặt): XÓM NGỤ CƯ nghèo – nhà tranh xiêu vẹo (mái rạ thủng, vách đất vá), rào tre đổ nghiêng, cỏ dại lổn nhổn, cây ổi + ang nước sành
        sw = 6 * math.sin(ts * 1.3)
        o.append(f'<rect x="0" y="{H0}" width="{PW}" height="{PH - H0}" fill="#c8b07a" stroke="{K}" stroke-width="3"/>'
                 f'<path d="M60 {H0 + 10} L70 {H0 - 160} L420 {H0 - 175} L430 {H0 + 10} Z" fill="#d9c49a" stroke="{K}" stroke-width="5"/>'
                 f'<path d="M110 {H0 - 120} h70 v50 h-70 Z M300 {H0 - 140} h60 v40 h-60 Z" fill="#b89a6a" stroke="#8a6a3a" stroke-width="3"/>'
                 f'<rect x="210" y="{H0 - 105}" width="70" height="115" fill="#3a2a1a" stroke="{K}" stroke-width="5"/>'
                 f'<path d="M20 {H0 - 150} L230 {H0 - 300} L470 {H0 - 168} Z" fill="#b8954e" stroke="{K}" stroke-width="6" stroke-linejoin="round"/>'
                 f'<path d="M150 {H0 - 240} l24 30 l-30 6 Z M330 {H0 - 220} l30 20 l-34 8 Z" fill="#5a4026" stroke="{K}" stroke-width="3"/>'
                 + ''.join(f'<path d="M{30 + i * 30} {H0 - 152 + (i % 3) * 2} l{-4 + (i % 2) * 8} 18" stroke="#8a6a30" stroke-width="3"/>' for i in range(15))
                 + f'<path d="M470 {H0 + 20} L480 {H0 - 60} M520 {H0 + 20} L545 {H0 - 55} M570 {H0 + 20} L610 {H0 - 40} M455 {H0 - 40} L640 {H0 - 20}" stroke="#a88a4a" stroke-width="8" stroke-linecap="round"/>'
                 f'<path d="M820 {H0 + 30} Q810 {H0 - 80} 840 {H0 - 160} M835 {H0 - 120} Q790 {H0 - 160} 760 {H0 - 180} M840 {H0 - 150} Q880 {H0 - 200} 910 {H0 - 210}" stroke="#7a5a3a" stroke-width="16" fill="none" stroke-linecap="round"/>'
                 + ''.join(f'<ellipse cx="{f(cx + sw * (1 if i % 2 else -1))}" cy="{cy}" rx="{rx}" ry="{int(rx * .7)}" fill="{c}" stroke="{K}" stroke-width="4"/>'
                           for i, (cx, cy, rx, c) in enumerate(((760, H0 - 230, 70, '#5a8a3a'), (850, H0 - 270, 90, '#6a9a44'), (930, H0 - 220, 66, '#5a8a3a'), (820, H0 - 200, 60, '#78a84e'))))
                 + ''.join(f'<circle cx="{f(cx + sw)}" cy="{cy}" r="9" fill="#c8d860" stroke="{K}" stroke-width="2"/>' for cx, cy in ((790, H0 - 210), (880, H0 - 250), (920, H0 - 205)))
                 + f'<g transform="translate(900 {H0 + 30})"><path d="M-50 0 Q-70 -50 -40 -86 L40 -86 Q70 -50 50 0 Z" fill="#8a5a3a" stroke="{K}" stroke-width="5"/>'
                 f'<ellipse cx="0" cy="-86" rx="40" ry="10" fill="#5a3a24" stroke="{K}" stroke-width="4"/></g>')
        for i in range(9):
            x = (i * 131 + 40) % PW; y = H0 + 40 + (i * 53) % 200
            o.append(f'<path d="M{x - 18} {y} q6 -40 10 -6 q4 -46 10 -2 q6 -34 12 4" fill="#6a8a3a" stroke="{K}" stroke-width="3"/>')
    if base == 'de':   # 16/12 (lượt 00:23, Vợ nhặt tập 8): ĐÊ SỘP – sông xa phía sau, thân đê cỏ xanh chạy ngang, mặt đê đất nện, cánh đồng lúa dưới chân đê, hàng tre
        o.append(f'<path d="M0 {H0 - 110} H{PW} V{H0 - 40} H0 Z" fill="#7ab0c8" stroke="{K}" stroke-width="3"/>')
        for i in range(6):
            x = (i * 190 + ts * 22) % (PW + 120) - 60
            o.append(f'<path d="M{f(x)} {H0 - 80 + (i % 3) * 12} q16 -6 32 0 q16 6 32 0" stroke="#d8ecf4" stroke-width="3.5" fill="none" opacity=".8"/>')
        for x in (70, 930): o.append(bamboo(x, H0 - 30, .8, ts))
        o.append(f'<path d="M0 {H0 - 46} H{PW} V{H0 + 4} H0 Z" fill="#c8a06a" stroke="{K}" stroke-width="4"/>'
                 f'<path d="M0 {H0 + 2} H{PW} V{H0 + 110} H0 Z" fill="#7fa84e" stroke="{K}" stroke-width="4"/>'
                 f'<path d="M0 {H0 + 108} H{PW} V{PH} H0 Z" fill="#d2b078" stroke="{K}" stroke-width="4"/>')
        for i in range(16):
            x = (i * 67 + 20) % PW; y = H0 + 26 + (i * 31) % 70
            o.append(f'<path d="M{x} {y} l8 16 M{x + 8} {y - 2} l2 18" stroke="#5c8a36" stroke-width="4" stroke-linecap="round"/>')
        for i in range(7): o.append(f'<path d="M{30 + i * 150} {H0 + 150 + (i % 3) * 44} q30 -8 60 0" stroke="#b8945c" stroke-width="5" fill="none"/>')
    if base == 'kho':   # 16/12 (lượt 00:23, Vợ nhặt tập 8): TRONG KHO THÓC – tường vôi ố, xà gỗ, các dãy BAO THÓC xếp 5 lớp cao tới nóc, tia nắng rọi qua khe mái, bụi trấu bay
        o.append(f'<rect width="{PW}" height="{PH}" fill="#8a7a62"/><rect x="0" y="{H0 + 30}" width="{PW}" height="{PH - H0 - 30}" fill="#a88a5e" stroke="{K}" stroke-width="4"/>')
        for lop in range(6):
            yb = H0 + 50 - lop * 74
            for i in range(-1, 10):
                x = i * 112 + (lop % 2) * 56
                c = ('#d8c08a', '#ccb27a', '#e0ca98')[(i + lop) % 3]
                o.append(f'<rect x="{x}" y="{yb - 76}" width="110" height="74" rx="26" fill="{c}" stroke="{K}" stroke-width="5"/>'
                         f'<path d="M{x + 18} {yb - 50} h30 M{x + 60} {yb - 26} h28" stroke="#a88c54" stroke-width="4" stroke-linecap="round"/>')
        o.append(f'<path d="M-10 26 H{PW + 10}" stroke="#4a3220" stroke-width="34"/><path d="M180 0 V{H0 + 60} M840 0 V{H0 + 60}" stroke="{K}" stroke-width="38"/><path d="M180 0 V{H0 + 60} M840 0 V{H0 + 60}" stroke="#5e4028" stroke-width="28"/>')
        a = 0 if night else .16 + .04 * math.sin(ts * 1.3)
        o.append(f'<path d="M420 0 L500 0 L760 {PH} L540 {PH} Z" fill="#fff0b0" opacity="{a:.2f}"/>')
        for i in range(22):
            q = (ts * .07 + i / 22) % 1
            o.append(f'<circle cx="{f(430 + (i * 53) % 300 + 18 * math.sin(ts + i))}" cy="{f(60 + q * 640)}" r="{2 + i % 3}" fill="#fff6c8" opacity="{f(.85 * math.sin(q * math.pi))}"/>')
    if base == 'san':
        o.append(f'<rect x="0" y="{H0}" width="{PW}" height="{PH - H0}" fill="#dcc08a" stroke="{K}" stroke-width="3"/>'
                 f'<path d="M0 {H0} L0 150 L700 150 L700 {H0} Z" fill="#efe0bc" stroke="{K}" stroke-width="5"/>'
                 f'<path d="M-20 160 L720 160 L780 90 L-20 90 Z" fill="#c9a25a" stroke="{K}" stroke-width="6"/>'
                 f'<path d="M140 160 V{H0} M560 160 V{H0}" stroke="#8a5a2a" stroke-width="16"/>'
                 f'<rect x="300" y="{H0 - 160}" width="90" height="160" fill="#6a4a2a" stroke="{K}" stroke-width="5"/>'
                 f'<g transform="translate(860 {H0 + 30})"><ellipse cx="0" cy="0" rx="60" ry="22" fill="#9a9a9a" stroke="{K}" stroke-width="5"/>'
                 f'<path d="M-60 0 v40 a60 22 0 0 0 120 0 v-40" fill="#8a8a8a" stroke="{K}" stroke-width="5"/></g>')
    if base == 'ngo':
        o.append(f'<path d="M380 {H0 - 40} L630 {H0 - 40} L{PW} {PH} L0 {PH} Z" fill="#d8bc86" stroke="{K}" stroke-width="4"/>'
                 f'<path d="M0 {H0 - 40} H380 L0 {PH} Z M{PW} {H0 - 40} H630 L{PW} {PH} Z" fill="#8cc06a" stroke="{K}" stroke-width="4"/>')
        for i, x in enumerate((40, 180, 300, 720, 840, 960)): o.append(bamboo(x, H0 + 40 - (i % 3) * 30, .9 + .1 * (i % 2), ts))
    if base == 'dinh':
        o.append(f'<rect x="0" y="{H0}" width="{PW}" height="{PH - H0}" fill="#cbbfae" stroke="{K}" stroke-width="3"/>')
        for x in range(0, PW + 80, 70): o.append(f'<path d="M{x} {H0} L{x - 60} {PH}" stroke="#b0a492" stroke-width="3"/>')
        o.append(f'<path d="M120 270 L120 {H0} M300 270 L300 {H0} M712 270 L712 {H0} M892 270 L892 {H0}" stroke="#9a2e22" stroke-width="22"/>'
                 f'<path d="M60 280 Q506 240 952 280 L960 260 Q506 150 52 260 Z" fill="#7a4e36" stroke="{K}" stroke-width="6"/>'
                 f'<path d="M30 266 q-10 -40 20 -50 M982 266 q10 -40 -20 -50" stroke="{K}" stroke-width="8" fill="none"/>'
                 f'<rect x="300" y="280" width="412" height="{H0 - 280}" fill="#6a4434" stroke="{K}" stroke-width="5"/>'
                 f'<rect x="420" y="214" width="172" height="40" fill="#e7b43a" stroke="{K}" stroke-width="4"/>'
                 f'<text x="506" y="243" text-anchor="middle" font-family="Fira Sans" font-weight="800" font-size="26" fill="#6a1e14">ĐÌNH LÀNG</text>')
    if base in ('dinh_trong', 'dinh_lang'):   # 10/12: 'dinh_lang' = trong đình, biển ĐÌNH LÀNG (dinh_trong giữ biển SỔ SƯU của Tắt đèn)
        o.append(f'<rect width="{PW}" height="{PH}" fill="#7a4e36"/><rect x="0" y="{H0}" width="{PW}" height="{PH - H0}" fill="#a07850" stroke="{K}" stroke-width="4"/>')
        for x in (80, 330, 680, 930): o.append(f'<rect x="{x - 18}" y="0" width="36" height="{H0}" fill="#9a2e22" stroke="{K}" stroke-width="5"/>')
        o.append(f'<rect x="380" y="60" width="252" height="70" fill="#e7b43a" stroke="{K}" stroke-width="5"/>'
                 f'<text x="506" y="108" text-anchor="middle" font-family="Fira Sans" font-weight="900" font-size="34" fill="#6a1e14">{"SỔ SƯU" if base == "dinh_trong" else "ĐÌNH LÀNG"}</text>'
                 f'<rect x="300" y="{H0 - 10}" width="412" height="40" fill="#5a3422" stroke="{K}" stroke-width="5"/><path d="M330 {H0 + 30} v80 M682 {H0 + 30} v80" stroke="{K}" stroke-width="10"/>'
                 f'<g transform="translate(470 {H0 - 40}) rotate(-4)"><rect x="0" y="0" width="90" height="34" fill="#f4e2b8" stroke="{K}" stroke-width="4"/><path d="M12 12 h66 M12 22 h50" stroke="#8a7a5a" stroke-width="3"/></g>')
    if base in ('doi', 'doc'):   # 'doc' = đường dốc lên đồi, KHÔNG có nhà; 17/12 (Vợ nhặt tập 11): XÓM ĐỒI bên kia sông – đồi lúp xúp, nương sắn, nhà tranh vách nứa, đường đất đỏ
        o.append(f'<path d="M-20 {H0 + 10} Q120 {H0 - 230} 320 {H0 - 120} Q470 {H0 - 300} 680 {H0 - 130} Q850 {H0 - 260} {PW + 30} {H0 - 60} V{H0 + 20} H-20 Z" fill="#7aa85a" stroke="{K}" stroke-width="5"/>'
                 f'<path d="M-20 {H0 + 10} Q260 {H0 - 120} 520 {H0 - 40} Q760 {H0 - 130} {PW + 30} {H0 - 10} V{H0 + 20} H-20 Z" fill="#94bc66" stroke="{K}" stroke-width="5"/>'
                 f'<rect x="0" y="{H0}" width="{PW}" height="{PH - H0}" fill="#c98a5a" stroke="{K}" stroke-width="3"/>')
        if base == 'doc':   # mặt dốc đỏ nghiêng lên phải
            o.append(f'<path d="M-10 {H0 + 6} L420 {H0 - 70} L{PW + 10} {H0 - 190} V{H0 + 6} Z" fill="#b87a4c" stroke="{K}" stroke-width="5"/>' + ''.join(f'<path d="M{80 + i * 190} {H0 - 14 - i * 30} l60 -14" stroke="#94603a" stroke-width="6"/>' for i in range(5)))
        for x0, s in ((90, 1.0), (640, .8)) if base == 'doi' else ():   # nhà tranh vách nứa kê thấp
            o.append(f'<g transform="translate({x0} {H0 + 8}) scale({s})"><path d="M0 0 V-110 H230 V0 Z" fill="#d8c084" stroke="{K}" stroke-width="5"/>' + ''.join(f'<path d="M{14 + i * 18} -108 V-2" stroke="#a88a4a" stroke-width="3"/>' for i in range(12))
                     + f'<rect x="90" y="-84" width="52" height="84" fill="#3a2a1a" stroke="{K}" stroke-width="5"/><path d="M-36 -98 L60 -206 H176 L266 -98 Z" fill="#b8954e" stroke="{K}" stroke-width="6" stroke-linejoin="round"/>' + ''.join(f'<path d="M{-26 + i * 24} -98 l{-5 + (i % 2) * 9} 20" stroke="#8a6a30" stroke-width="3"/>' for i in range(12)) + '</g>')
        for i, (x, y) in enumerate(((400, H0 + 4), (466, H0 - 6), (534, H0 + 2), (900, H0 + 4), (962, H0 - 4), (24, H0 + 6))):   # cây sắn: thân thẳng, lá xòe ngón
            sw = 5 * math.sin(ts * 1.6 + i)
            o.append(f'<path d="M{x} {y} Q{x + 4} {y - 50} {f(x + sw)} {y - 104}" stroke="#8a5a3a" stroke-width="9" fill="none"/>' + ''.join(f'<path d="M{f(x + sw)} {y - 100} q{f(26 * math.cos(a * .9 - .3))} {f(-30 * math.sin(a * .9 - .3))} {f(56 * math.cos(a * .9 - .3))} {f(-48 * math.sin(a * .9 - .3))}" stroke="{("#3e7a32", "#5a9a44")[a % 2]}" stroke-width="13" fill="none" stroke-linecap="round"/>' for a in range(5)))
        for i in range(6): o.append(f'<path d="M{60 + i * 170} {H0 + 70 + (i % 2) * 90} q34 -9 68 0" stroke="#a86a3e" stroke-width="5" fill="none"/>')
    if base == 'dong':
        o.append(f'<rect x="0" y="{H0 - 40}" width="{PW}" height="{PH - H0 + 40}" fill="#8cc06a" stroke="{K}" stroke-width="3"/>')
        for y in range(H0 - 20, PH, 36): o.append(f'<path d="M0 {y} H{PW}" stroke="#6ea24e" stroke-width="4" stroke-dasharray="18 14" stroke-dashoffset="{(y * 7) % 32}"/>')
    if base == 'mo':
        o.append(f'<rect x="0" y="{H0 - 20}" width="{PW}" height="{PH - H0 + 20}" fill="#b8b08a" stroke="{K}" stroke-width="3"/>')
        for i, (x, s) in enumerate(((320, 1.0), (640, .9))):
            sm = 6 * math.sin(ts * 2 + i)
            o.append(f'<g transform="translate({x} {H0 + 150}) scale({s})"><path d="M-130 0 Q0 -150 130 0 Z" fill="#9a7a4a" stroke="{K}" stroke-width="6"/>'
                     f'<rect x="-14" y="-40" width="28" height="40" fill="#c8a060" stroke="{K}" stroke-width="4"/>'
                     f'<path d="M0 -40 v-40" stroke="#b03a2e" stroke-width="4"/><path d="M0 -84 q{f(sm)} -30 {f(-sm)} -60" stroke="#bbb" stroke-width="4" fill="none" opacity=".7"/></g>')
    if base in ('song', 'ao', 'leu'):   # 08/12: bờ sông có bụi chuối (Thị Nở) / ao bèo sau nhà – mặt nước gợn sóng động
        wc = '#6a8a5a' if base == 'ao' else '#5a8aa8'
        o.append(f'<rect x="0" y="{H0 - 30}" width="{PW}" height="120" fill="#7a9a4a" stroke="{K}" stroke-width="3"/>'
                 f'<path d="M0 {H0 + 40} Q{PW / 2} {H0 + 20} {PW} {H0 + 40} L{PW} {H0 + 150} L0 {H0 + 150} Z" fill="{wc}" stroke="{K}" stroke-width="4"/>'
                 f'<rect x="0" y="{H0 + 150}" width="{PW}" height="{PH - H0 - 150}" fill="#c8a878" stroke="{K}" stroke-width="3"/>')
        for i in range(9):
            x = (i * 131 + ts * 26) % (PW + 120) - 60; y = H0 + 62 + (i * 37) % 80
            o.append(f'<path d="M{f(x)} {y} q16 -7 32 0 q16 7 32 0" stroke="#d8ecf4" stroke-width="3.5" fill="none" opacity=".8"/>')
        if base == 'ao':
            for i in range(14):
                x = (i * 83 + 6 * math.sin(ts + i)) % PW; y = H0 + 56 + (i * 29) % 86
                o.append(f'<ellipse cx="{f(x)}" cy="{y}" rx="20" ry="9" fill="#5e9a3e" stroke="{K}" stroke-width="2.5"/>')
            o.append(thatch_house(40, H0 - 30))
        else:
            for i, x in enumerate((90, 860, 960)):
                if base == 'leu' and i == 0: continue
                o.append(chuoi(x, H0 - 20 + (i % 2) * 18, 1.0 - .1 * (i % 2), ts + i))
            if base == 'leu': o.append(leu_ra(190, GY - 40, ts))
    if base == 'cong_giau':
        o.append(f'<rect x="0" y="{H0}" width="{PW}" height="{PH - H0}" fill="#c8b08a" stroke="{K}" stroke-width="3"/>'
                 f'<rect x="0" y="230" width="{PW}" height="{H0 - 230}" fill="#c96a4a" stroke="{K}" stroke-width="5"/>')
        for y in range(250, H0, 34):
            for x in range(((y // 34) % 2) * 40, PW, 80): o.append(f'<rect x="{x}" y="{y}" width="76" height="30" fill="none" stroke="#a0503a" stroke-width="3"/>')
        o.append(f'<rect x="360" y="170" width="292" height="{H0 - 170}" fill="#6a2a1a" stroke="{K}" stroke-width="6"/>'
                 f'<path d="M330 180 L506 90 L682 180 Z" fill="#3a3a44" stroke="{K}" stroke-width="6"/>'
                 f'<rect x="400" y="260" width="212" height="{H0 - 260}" fill="#8a4a2a" stroke="{K}" stroke-width="5"/>')
    if base == 'nha':
        o.append(f'<rect width="{PW}" height="{PH}" fill="#e6d2a8"/><rect x="0" y="{H0}" width="{PW}" height="{PH - H0}" fill="#b89a6a" stroke="{K}" stroke-width="4"/>'
                 # 17/12: cửa sổ KÍNH -> cửa CHẤN SONG TRE + vách đất vá (nhà Tràng nghèo, Series Bible mục 4)
                 f'<path d="M470 90 l90 -14 l20 70 l-84 22 Z M120 170 l70 10 l-8 60 l-76 -12 Z" fill="#d2b680" stroke="#b08e58" stroke-width="3"/><path d="M500 110 l30 8 M520 140 l34 -6 M136 196 l30 4" stroke="#b08e58" stroke-width="3"/>'
                 f'<rect x="640" y="110" width="150" height="130" fill="{"#2e3a6a" if night else "#cfe3e0"}" stroke="#6a4a2a" stroke-width="12"/>' + ''.join(f'<path d="M{664 + i * 25} 112 V238" stroke="{K}" stroke-width="13"/><path d="M{664 + i * 25} 112 V238" stroke="#b8a458" stroke-width="7"/>' for i in range(5)) + f'<path d="M640 175 H790" stroke="{K}" stroke-width="12"/><path d="M640 175 H790" stroke="#a8924a" stroke-width="6"/>'
                 f'<path d="M60 {H0 - 70} L420 {H0 - 70} L420 {H0 - 20} L60 {H0 - 20} Z" fill="#d8b46a" stroke="{K}" stroke-width="5"/>'
                 f'<path d="M80 {H0 - 20} v70 M400 {H0 - 20} v70" stroke="{K}" stroke-width="8"/>'
                 f'<path d="M60 {H0 - 56} H420 M60 {H0 - 40} H420" stroke="#b08a40" stroke-width="3"/>'
                 f'<g transform="translate(900 {H0 + 10})"><path d="M-30 0 L30 0 L20 -90 L-20 -90 Z" fill="#9a6a3a" stroke="{K}" stroke-width="5"/>'
                 f'<ellipse cx="0" cy="-100" rx="24" ry="12" fill="#c89a40" stroke="{K}" stroke-width="4"/>'
                 f'<path d="M0 -112 q{f(-10 + 3 * math.sin(ts * 9))} -22 0 -36 q10 14 0 36 Z" fill="#ffcf4a" stroke="#d08a20" stroke-width="2"/></g>')
    if base == 'nha_giau':
        o.append(f'<rect width="{PW}" height="{PH}" fill="#d9b98a"/>')
        for x in range(0, PW, 84): o.append(f'<path d="M{x} 0 V{H0}" stroke="#b8945e" stroke-width="5"/>')
        o.append(f'<rect x="0" y="{H0}" width="{PW}" height="{PH - H0}" fill="#8a3a2a" stroke="{K}" stroke-width="4"/>'
                 f'<rect x="80" y="200" width="300" height="16" fill="#6a4a2a" stroke="{K}" stroke-width="4"/>'
                 f'<rect x="110" y="140" width="40" height="60" rx="10" fill="#5a8ab8" stroke="{K}" stroke-width="4"/>'
                 f'<rect x="180" y="154" width="34" height="46" fill="#e7b43a" stroke="{K}" stroke-width="4"/>'
                 f'<rect x="250" y="130" width="30" height="70" fill="#a03a2e" stroke="{K}" stroke-width="4"/>'
                 f'<path d="M800 {H0} v-130 h120 v130 M790 {H0 - 130} h140" stroke="{K}" stroke-width="10" fill="none"/>')
    if base == 'cong_chanh':   # 18/12 (Vợ nhặt tập 12): CỔNG NHÀ CHÁNH HỢI – tường gạch cao, cổng gỗ lim hai cánh, mái ngói cong, đèn lồng đỏ, sân gạch
        o.append(f'<rect x="0" y="{H0}" width="{PW}" height="{PH - H0}" fill="#b87858" stroke="{K}" stroke-width="3"/>' + ''.join(f'<path d="M0 {y} H{PW}" stroke="#96583c" stroke-width="4"/>' for y in range(H0 + 34, PH - 16, 46))
                 + ''.join(f'<path d="M{(x * 92 + (r % 2) * 46)} {H0 + r * 46 - 12} v46" stroke="#96583c" stroke-width="4"/>' for r in range(1, 6) for x in range(12))
                 + f'<rect x="-10" y="{H0 - 210}" width="{PW + 20}" height="210" fill="#b86a4c" stroke="{K}" stroke-width="6"/>')
        for r in range(6):
            for x in range(13): o.append(f'<rect x="{x * 84 - (r % 2) * 42}" y="{H0 - 206 + r * 34}" width="80" height="30" fill="none" stroke="#94492f" stroke-width="3"/>')
        o.append(f'<path d="M-20 {H0 - 204} L-6 {H0 - 240} H{PW + 6} L{PW + 20} {H0 - 204} Z" fill="#4a4a54" stroke="{K}" stroke-width="5"/>' + ''.join(f'<path d="M{i * 46} {H0 - 238} v32" stroke="#33333c" stroke-width="4"/>' for i in range(23))
                 + f'<rect x="318" y="{H0 - 270}" width="44" height="274" fill="#7e3a28" stroke="{K}" stroke-width="6"/><rect x="650" y="{H0 - 270}" width="44" height="274" fill="#7e3a28" stroke="{K}" stroke-width="6"/>'
                 f'<rect x="362" y="{H0 - 240}" width="288" height="244" fill="#5a3220" stroke="{K}" stroke-width="7"/><path d="M506 {H0 - 240} V{H0}" stroke="{K}" stroke-width="7"/><path d="M410 {H0 - 236} V{H0} M458 {H0 - 236} V{H0} M554 {H0 - 236} V{H0} M602 {H0 - 236} V{H0}" stroke="#432314" stroke-width="5"/>'
                 + ''.join(f'<circle cx="{x}" cy="{y}" r="7" fill="#d8a838" stroke="{K}" stroke-width="3"/>' for x in (384, 434, 482, 530, 578, 628) for y in (H0 - 200, H0 - 40)) + f'<circle cx="480" cy="{H0 - 120}" r="18" fill="none" stroke="#d8a838" stroke-width="8"/><circle cx="532" cy="{H0 - 120}" r="18" fill="none" stroke="#d8a838" stroke-width="8"/>'
                 f'<path d="M250 {H0 - 252} Q300 {H0 - 270} 340 {H0 - 340} H672 Q712 {H0 - 270} 762 {H0 - 252} Z" fill="#4a4a54" stroke="{K}" stroke-width="7" stroke-linejoin="round"/>' + ''.join(f'<path d="M{356 + i * 30} {H0 - 336} L{300 + i * 41} {H0 - 258}" stroke="#33333c" stroke-width="4"/>' for i in range(11)))
        if not night:
            for x in (276, 736): o.append(f'<path d="M{x} {H0 - 256} v22" stroke="{K}" stroke-width="4"/><ellipse cx="{x}" cy="{H0 - 196}" rx="30" ry="38" fill="#d0342c" stroke="{K}" stroke-width="5"/>')
    if base == 'nha_chanh':   # 18/12: TRONG NHÀ CHÁNH HỢI – vách gỗ lim, hoành phi, câu đối, tủ chè + bình sứ, sập gụ (mặt sập y 610), đèn treo, nền gạch hoa
        o.append(f'<rect width="{PW}" height="{PH}" fill="#8a5232"/>' + ''.join(f'<path d="M{x} 0 V{H0}" stroke="#6e3e24" stroke-width="5"/>' for x in range(20, PW, 62)) + f'<rect x="0" y="{H0}" width="{PW}" height="{PH - H0}" fill="#a84a34" stroke="{K}" stroke-width="5"/>'
                 + ''.join(f'<path d="M{x} {H0} L{int((x - 506) * 1.9 + 506)} {PH}" stroke="#8a3624" stroke-width="4"/>' for x in range(-100, PW + 120, 76)) + ''.join(f'<path d="M0 {y} H{PW}" stroke="#8a3624" stroke-width="4"/>' for y in (H0 + 44, H0 + 110, H0 + 196))
                 + ''.join(f'<rect x="{x}" y="0" width="46" height="{H0 + 6}" fill="#5c2c18" stroke="{K}" stroke-width="6"/><rect x="{x + 7}" y="120" width="32" height="230" fill="#b8281e" stroke="#e7b43a" stroke-width="4"/>' + ''.join(f'<path d="M{x + 15} {146 + i * 46} h16 M{x + 23} {138 + i * 46} v26 M{x + 15} {160 + i * 46} l16 6" stroke="#f0c850" stroke-width="4"/>' for i in range(4)) for x in (12, 954))
                 + f'<rect x="336" y="176" width="340" height="96" fill="#a8241c" stroke="{K}" stroke-width="7"/><rect x="350" y="188" width="312" height="72" fill="none" stroke="#f0c040" stroke-width="5"/><text x="506" y="240" text-anchor="middle" font-family="Fira Sans" font-weight="900" font-size="48" fill="#ffd84a">PHÚC LỘC</text>'
                 f'<g transform="translate(790 {H0 + 20})"><rect x="-120" y="-190" width="260" height="190" fill="#6a3418" stroke="{K}" stroke-width="7"/><path d="M-120 -96 H140 M10 -190 V0" stroke="{K}" stroke-width="5"/><circle cx="-8" cy="-46" r="6" fill="#e7b43a"/><circle cx="28" cy="-46" r="6" fill="#e7b43a"/><path d="M-84 -190 Q-112 -240 -78 -266 V-284 H-42 V-266 Q-8 -240 -36 -190 Z" fill="#dce8f4" stroke="{K}" stroke-width="5"/><path d="M-88 -232 q14 -14 28 0 q14 14 28 0" stroke="#3a62a8" stroke-width="5" fill="none"/><path d="M60 -190 Q40 -226 66 -244 H96 Q122 -226 102 -190 Z" fill="#e7b43a" stroke="{K}" stroke-width="5"/></g>'
                 f'<path d="M70 610 H490 L520 646 H40 Z" fill="#8e4a26" stroke="{K}" stroke-width="7" stroke-linejoin="round"/><path d="M40 646 H520 V676 H40 Z" fill="#6a3218" stroke="{K}" stroke-width="6"/><path d="M70 676 Q60 720 84 728 H120 Q104 700 130 676 M430 676 Q456 700 440 728 H476 Q500 720 490 676" fill="#6a3218" stroke="{K}" stroke-width="6"/><path d="M90 660 q30 -14 60 0 q30 14 60 0 q30 -14 60 0 q30 14 60 0 q30 -14 60 0 q30 14 60 0" stroke="#c88a3a" stroke-width="4" fill="none"/>')
        fl = 1 + .05 * math.sin(ts * 9) + .03 * math.sin(ts * 23)
        o.append(f'<defs><radialGradient id="qd_ch"><stop offset="0" stop-color="#ffd870" stop-opacity=".5"/><stop offset="1" stop-color="#ffb84a" stop-opacity="0"/></radialGradient></defs><rect width="{PW}" height="{PH}" fill="#1a0e1e" opacity=".26"/>')
        for x in (196, 846): o.append(f'<path d="M{x} 0 V76" stroke="{K}" stroke-width="5"/><circle cx="{x}" cy="116" r="{f(230 * fl)}" fill="url(#qd_ch)"/><path d="M{x - 26} 78 H{x + 26} L{x + 34} 140 H{x - 34} Z" fill="#ffdf7a" stroke="{K}" stroke-width="5"/><path d="M{x - 40} 78 H{x + 40} M{x - 40} 142 H{x + 40}" stroke="#8a5a20" stroke-width="9"/>')
    if base == 'bao_hn':   # tờ Hà Nội báo (Số đỏ)
        o.append(f'<rect width="{PW}" height="{PH}" fill="#d8c8a8"/><rect x="0" y="{H0}" width="{PW}" height="{PH - H0}" fill="#7a5a3a" stroke="{K}" stroke-width="4"/>'
                 f'<g transform="translate(600 120) rotate(4)"><rect width="300" height="380" fill="#f4ecd6" stroke="{K}" stroke-width="6"/>'
                 f'<text x="150" y="58" text-anchor="middle" font-family="Fira Sans" font-weight="900" font-size="34" fill="#2b1d16">HÀ NỘI BÁO</text>'
                 f'<path d="M30 84 H270" stroke="{K}" stroke-width="4"/>' + ''.join(f'<path d="M30 {110 + i * 30} H{150 + (i * 37) % 120}" stroke="#8a7a5a" stroke-width="6"/>' for i in range(8)) + '</g>')
    if base == 'bao':
        o.append(f'<rect width="{PW}" height="{PH}" fill="#d8c8a8"/><rect x="0" y="{H0}" width="{PW}" height="{PH - H0}" fill="#7a5a3a" stroke="{K}" stroke-width="4"/>'
                 f'<g transform="translate(600 120) rotate(4)"><rect width="300" height="380" fill="#f4ecd6" stroke="{K}" stroke-width="6"/>'
                 f'<text x="150" y="60" text-anchor="middle" font-family="Fira Sans" font-weight="900" font-size="44" fill="#2b1d16">VIỆT NỮ</text>'
                 f'<path d="M30 84 H270" stroke="{K}" stroke-width="4"/>' + ''.join(f'<path d="M30 {110 + i * 30} H{150 + (i * 37) % 120}" stroke="#8a7a5a" stroke-width="6"/>' for i in range(8)) + '</g>')
    if base in ('giay', 'trang'):
        o.append(f'<rect width="{PW}" height="{PH}" fill="#f6e6c4"/><rect width="{PW}" height="{PH}" fill="#e2c890" opacity=".55" filter="url(#vvpaper)"/>')
    if base == 'sao':
        o.append(f'<rect width="{PW}" height="{PH}" fill="#2a1a4e"/><ellipse cx="{PW / 2}" cy="{PH / 2}" rx="440" ry="240" fill="#6a3a9a" opacity=".55"/>')
        for i in range(44):
            o.append(f'<circle cx="{(i * 137) % PW}" cy="{(i * 89) % PH}" r="{2 + i % 3}" fill="#fff" opacity="{.4 + .6 * abs(math.sin(ts * 2 + i)):.2f}"/>')
    if base == 'mau':
        o.append(f'<rect width="{PW}" height="{PH}" fill="#f2d7b0"/>')
        for i in range(10): o.append(f'<circle cx="{(i * 211) % PW}" cy="{(i * 97) % PH}" r="{30 + i * 4}" fill="#f8e6c8" opacity=".6"/>')
    if base == 'phu':
        o.append(f'<rect width="{PW}" height="{PH}" fill="#efe6d2"/><rect x="0" y="{H0}" width="{PW}" height="{PH - H0}" fill="#8a6a4a" stroke="{K}" stroke-width="4"/>')
        for x in (60, 952): o.append(f'<rect x="{x - 20}" y="0" width="40" height="{H0}" fill="#5a3a24" stroke="{K}" stroke-width="5"/>')
        o.append(f'<rect x="330" y="50" width="352" height="74" fill="#2a3a2a" stroke="{K}" stroke-width="5"/>'
                 f'<text x="506" y="102" text-anchor="middle" font-family="Fira Sans" font-weight="900" font-size="38" fill="#e7b43a">CÔNG ĐƯỜNG</text>'
                 f'<rect x="250" y="{H0 - 90}" width="512" height="40" fill="#6a2a1a" stroke="{K}" stroke-width="5"/><rect x="270" y="{H0 - 50}" width="472" height="{50}" fill="#7a3a22" stroke="{K}" stroke-width="5"/>'
                 f'<g transform="translate(700 {H0 - 112})"><rect x="0" y="0" width="34" height="22" fill="#c23a2a" stroke="{K}" stroke-width="3"/></g>'
                 f'<g transform="translate(300 {H0 - 120}) rotate(-5)"><rect width="80" height="30" fill="#f4e2b8" stroke="{K}" stroke-width="3"/></g>'
                 f'<rect x="150" y="160" width="130" height="190" fill="#c9302a" stroke="{K}" stroke-width="4"/><rect x="732" y="160" width="130" height="190" fill="#c9302a" stroke="{K}" stroke-width="4"/>')
    if base == 'trai':
        o.append(f'<rect width="{PW}" height="{PH}" fill="#5a5048"/><rect x="0" y="{H0}" width="{PW}" height="{PH - H0}" fill="#4a4038" stroke="{K}" stroke-width="4"/>'
                 f'<rect x="380" y="90" width="120" height="70" fill="#8aa0b0" stroke="{K}" stroke-width="5"/><path d="M410 90 V160 M440 90 V160 M470 90 V160" stroke="{K}" stroke-width="6"/>')
        for x in range(30, PW, 64): o.append(f'<rect x="{x}" y="0" width="22" height="{PH}" fill="#7a5a3a" stroke="{K}" stroke-width="4" opacity=".9"/>')
        o.append(f'<path d="M0 60 H{PW} M0 {PH - 60} H{PW}" stroke="#6a4a2a" stroke-width="20"/>')
    if base == 'hang_com':
        o.append(f'<rect width="{PW}" height="{PH}" fill="#e2cfa6"/><rect x="0" y="{H0}" width="{PW}" height="{PH - H0}" fill="#a88a5a" stroke="{K}" stroke-width="4"/>'
                 f'<path d="M-20 120 L{PW + 20} 120 L{PW + 20} 40 L-20 40 Z" fill="#8a6a3a" stroke="{K}" stroke-width="5"/>'
                 f'<rect x="560" y="{H0 - 60}" width="380" height="24" fill="#7a5030" stroke="{K}" stroke-width="5"/><path d="M590 {H0 - 36} v80 M910 {H0 - 36} v80" stroke="{K}" stroke-width="9"/>'
                 f'<g transform="translate(640 {H0 - 60})"><path d="M-30 -6 H30 Q26 22 0 24 Q-26 22 -30 -6 Z" fill="#f1ece0" stroke="{K}" stroke-width="4"/></g>'
                 f'<g transform="translate(760 {H0 - 60})"><path d="M-30 -6 H30 Q26 22 0 24 Q-26 22 -30 -6 Z" fill="#f1ece0" stroke="{K}" stroke-width="4"/></g>'
                 f'<rect x="120" y="170" width="220" height="60" fill="#f4e2b8" stroke="{K}" stroke-width="4"/>'
                 f'<text x="230" y="212" text-anchor="middle" font-family="Fira Sans" font-weight="900" font-size="30" fill="#6a1e14">HÀNG CƠM</text>')
    if base == 'mua':
        o.append(f'<rect width="{PW}" height="{PH}" fill="#5a6a7a"/><path d="M0 330 Q250 280 500 330 Q760 290 {PW} 320 L{PW} {PH} L0 {PH} Z" fill="#4e6a4e" stroke="{K}" stroke-width="3"/>'
                 f'<path d="M380 {H0 - 40} L630 {H0 - 40} L{PW} {PH} L0 {PH} Z" fill="#8a7a5a" stroke="{K}" stroke-width="4"/>')
        for i, x in enumerate((60, 900)): o.append(bamboo(x, H0 + 20, .9, ts))
        o.append(f'<ellipse cx="300" cy="80" rx="180" ry="50" fill="#3e4a58"/><ellipse cx="760" cy="60" rx="220" ry="56" fill="#3e4a58"/>')
        fl = 1 if (int(ts * 3) % 7 == 0) else 0
        if fl: o.append(f'<path d="M640 0 L600 120 L640 120 L590 260" stroke="#fff6b0" stroke-width="8" fill="none"/>')
        for i in range(70):
            x = (i * 97 + ts * 300) % (PW + 100) - 50; y = (i * 53 + ts * 900) % PH
            o.append(f'<path d="M{f(x)} {f(y)} l-14 40" stroke="#cfe0ee" stroke-width="4" opacity=".7"/>')
    if base == 'nha_tu':   # buồng riêng quan phủ (Tắt đèn ch. XXV): đèn măng sông ánh xanh, gương vuông, giường màn đệm trắng
        o.append(f'<rect width="{PW}" height="{PH}" fill="#cfd8c8"/><rect x="0" y="{H0}" width="{PW}" height="{PH - H0}" fill="#7a5a44" stroke="{K}" stroke-width="4"/>')
        for x in range(0, PW, 96): o.append(f'<path d="M{x} 0 V{H0}" stroke="#b8c4b2" stroke-width="4"/>')
        o.append(f'<g transform="translate(160 150) rotate(-4)"><rect x="-80" y="-70" width="160" height="140" fill="#d8eef4" stroke="#8a6a2a" stroke-width="12"/><path d="M-50 -40 l40 -20 M-30 20 l60 -40" stroke="#fff" stroke-width="8" opacity=".8"/></g>'
                 f'<path d="M540 {H0 + 40} V120 H960 V{H0 + 40}" fill="none" stroke="#5a3a24" stroke-width="14"/>'
                 f'<path d="M550 130 Q600 300 560 {H0 + 20} L940 {H0 + 20} Q900 300 950 130 Z" fill="#f4f6f2" opacity=".75" stroke="{K}" stroke-width="4"/>'
                 f'<rect x="530" y="{H0 - 10}" width="450" height="70" fill="#fbfbf6" stroke="{K}" stroke-width="5"/><rect x="530" y="{H0 + 60}" width="450" height="40" fill="#6a3a24" stroke="{K}" stroke-width="5"/>'
                 f'<path d="M560 {H0 + 100} v60 M950 {H0 + 100} v60" stroke="{K}" stroke-width="10"/>')
        gl = .5 + .12 * math.sin(ts * 7)
        o.append(f'<path d="M420 0 V70" stroke="{K}" stroke-width="5"/><circle cx="420" cy="130" r="{f(150 + 8 * math.sin(ts * 5))}" fill="#bfffe8" opacity="{gl * .45:.2f}"/>'
                 f'<path d="M380 70 H460 L450 100 H390 Z" fill="#c8a24a" stroke="{K}" stroke-width="5"/><ellipse cx="420" cy="132" rx="34" ry="36" fill="#eafff4" stroke="{K}" stroke-width="5"/>'
                 f'<path d="M390 168 H450 L440 190 H400 Z" fill="#c8a24a" stroke="{K}" stroke-width="5"/>')
    if base == 'ga':   # sân ga, đoàn xe lửa
        o.append(sky(ts, night))
        o.append(f'<rect x="0" y="{H0 + 60}" width="{PW}" height="{PH - H0 - 60}" fill="#b8a890" stroke="{K}" stroke-width="4"/>'
                 f'<path d="M0 {H0 + 30} H{PW} M0 {H0 + 54} H{PW}" stroke="#555" stroke-width="8"/>')
        for x in range(10, PW, 60): o.append(f'<rect x="{x}" y="{H0 + 26}" width="30" height="32" fill="#7a5a3a"/>')
        tx = 40 - (ts * 6 % 30)
        o.append(f'<g transform="translate({f(tx)} 0)"><rect x="0" y="{H0 - 200}" width="620" height="220" rx="16" fill="#3a5a4a" stroke="{K}" stroke-width="6"/>'
                 + ''.join(f'<rect x="{30 + i * 110}" y="{H0 - 170}" width="80" height="70" fill="#f4e6b8" stroke="{K}" stroke-width="5"/>' for i in range(5))
                 + f'<rect x="640" y="{H0 - 240}" width="300" height="260" rx="20" fill="#2a2a30" stroke="{K}" stroke-width="6"/><rect x="860" y="{H0 - 320}" width="50" height="90" fill="#2a2a30" stroke="{K}" stroke-width="6"/>'
                 + ''.join(f'<circle cx="{80 + i * 140}" cy="{H0 + 26}" r="30" fill="#222" stroke="{K}" stroke-width="5"/>' for i in range(7)) + '</g>')
        for i in range(4):
            q = (ts * .5 + i * .25) % 1
            o.append(f'<circle cx="{f(900 - 60 * q)}" cy="{f(H0 - 340 - 160 * q)}" r="{f(30 + 40 * q)}" fill="#eee" opacity="{(1 - q) * .7:.2f}"/>')
        o.append(f'<rect x="680" y="90" width="260" height="60" fill="#f4e2b8" stroke="{K}" stroke-width="4"/>'
                 f'<text x="810" y="132" text-anchor="middle" font-family="Fira Sans" font-weight="900" font-size="34" fill="#6a1e14">NHÀ GA</text>')
    if base == 'san_quan':   # sân quần vợt thời Pháp (Số đỏ ch.1): sân đất đỏ, vạch trắng, lưới, cây gạo hoa đỏ bên trái
        o.append(sky(ts, night))
        o.append(f'<path d="M0 {H0 - 30} H{PW} V{PH} H0 Z" fill="#c8643a" stroke="{K}" stroke-width="4"/>'
                 f'<path d="M150 {H0 - 10} H862 L{PW + 60} {PH - 20} H-60 Z" fill="none" stroke="#fff6e8" stroke-width="7"/>'
                 f'<path d="M506 {H0 - 10} V{PH - 20} M100 {H0 + 110} H912" stroke="#fff6e8" stroke-width="5"/>')
        o.append(f'<path d="M60 {H0 + 150} V{H0 + 40} M952 {H0 + 150} V{H0 + 40}" stroke="{K}" stroke-width="9"/>'
                 f'<path d="M60 {H0 + 46} H952" stroke="{K}" stroke-width="7"/>')
        for x in range(64, 952, 26): o.append(f'<path d="M{x} {H0 + 46} V{H0 + 120}" stroke="#555" stroke-width="2"/>')
        for y in range(H0 + 58, H0 + 122, 22): o.append(f'<path d="M60 {y} H952" stroke="#555" stroke-width="2"/>')
        sw = 3 * math.sin(ts * 1.1)
        o.append(f'<path d="M70 {H0 - 30} Q60 200 90 60" stroke="#6a4a2a" stroke-width="34" fill="none"/>'
                 f'<path d="M90 120 Q160 80 230 110 M84 180 Q20 150 -20 170 M90 80 Q140 30 200 40" stroke="#6a4a2a" stroke-width="12" fill="none"/>')
        for i in range(16):
            fx = (i * 67) % 260 - 20 + sw; fy = 30 + (i * 41) % 170
            o.append(f'<circle cx="{f(fx)}" cy="{fy}" r="14" fill="#d8322a" stroke="{K}" stroke-width="3"/>')
        o.append(f'<rect x="760" y="{H0 - 150}" width="150" height="70" fill="#f4e2b8" stroke="{K}" stroke-width="4"/>'
                 f'<text x="835" y="{H0 - 104}" text-anchor="middle" font-family="Fira Sans" font-weight="900" font-size="28" fill="#6a1e14">TENNIS</text>')
    if night and base != 'nha':
        # 16/12 (lượt 10:23): chợ tỉnh / trong kho ban đêm TỐI HẲN (.52), kho có quầng đèn dầu ấm ở giữa
        o.append(f'<rect width="{PW}" height="{PH}" fill="#101a44" opacity="{".52" if base in ("cho_tinh", "kho") else ".25"}"/>')
        if base == 'kho':
            fl = 1 + .06 * math.sin(ts * 9) + .04 * math.sin(ts * 23)
            o.append('<defs><radialGradient id="qd_kho"><stop offset="0" stop-color="#ffd870" stop-opacity=".6"/><stop offset=".5" stop-color="#ffb84a" stop-opacity=".22"/><stop offset="1" stop-color="#ffb84a" stop-opacity="0"/></radialGradient></defs>'
                     f'<circle cx="506" cy="{H0 - 110}" r="{f(460 * fl)}" fill="url(#qd_kho)"/>')
    if night and base == 'cong_chanh':   # đèn lồng sáng vẽ sau lớp tối
        o.append('<defs><radialGradient id="qd_cc"><stop offset="0" stop-color="#ff9a4a" stop-opacity=".7"/><stop offset="1" stop-color="#ff7a3a" stop-opacity="0"/></radialGradient></defs>')
        for x in (276, 736): o.append(f'<circle cx="{x}" cy="{H0 - 196}" r="{f(170 * (1 + .05 * math.sin(ts * 8 + x)))}" fill="url(#qd_cc)"/><g transform="rotate({f(4 * math.sin(ts * 1.4 + x))} {x} {H0 - 256})"><path d="M{x} {H0 - 256} v22 M{x} {H0 - 158} v34" stroke="{K}" stroke-width="5"/><ellipse cx="{x}" cy="{H0 - 196}" rx="32" ry="40" fill="#ff5a3a" stroke="{K}" stroke-width="5"/><ellipse cx="{x}" cy="{H0 - 196}" rx="14" ry="38" fill="#ffc04a" opacity=".8"/></g>')
    o.append(life(base, night, ts))
    if night and base == 'nha':
        # 13/12 (lượt 10:23): 'nha_dem' TỐI HẲN + quầng ĐÈN DẦU lập lòe (đèn đặt trên chõng/góc phải), trước chỉ phủ .38 nên gần như không khác ban ngày
        fl = 1 + .06 * math.sin(ts * 9) + .04 * math.sin(ts * 23)
        o.append(f'<defs><radialGradient id="qd_nha"><stop offset="0" stop-color="#ffd870" stop-opacity=".55"/><stop offset=".45" stop-color="#ffb84a" stop-opacity=".22"/>'
                 f'<stop offset="1" stop-color="#ffb84a" stop-opacity="0"/></radialGradient></defs>'
                 f'<rect width="{PW}" height="{PH}" fill="#0e1636" opacity=".58"/>'
                 f'<circle cx="880" cy="{H0 - 140}" r="{f(420 * fl)}" fill="url(#qd_nha)"/>'
                 f'<g transform="translate(880 {H0 - 120})"><path d="M-22 0 Q-30 -30 -14 -44 H14 Q30 -30 22 0 Z" fill="#7a8a6a" stroke="{K}" stroke-width="4"/>'
                 f'<rect x="-6" y="-56" width="12" height="12" fill="#5a4a3a" stroke="{K}" stroke-width="3"/>'
                 f'<path d="M0 -58 q{f(-9 * fl)} -16 0 {f(-34 * fl)} q{f(9 * fl)} 18 0 {f(34 * fl)} Z" fill="#ffd040" stroke="#e07a10" stroke-width="2"/></g>')
    return ''.join(o)


OUTDOOR = ('lang', 'dinh', 'dong', 'ngo', 'mo', 'cong_giau', 'san', 'song', 'ao', 'leu', 'cho_tinh', 'xom', 'de', 'doi', 'doc', 'cong_chanh', 'xuong', 'xuong_moi', 'lo_nguoi', 'ben')


def _bird(x, y, ts, i):
    w = 14 * math.sin(ts * 11 + i * 1.7)
    return f'<path d="M{f(x - 16)} {f(y - w)} Q{f(x - 6)} {f(y - 4)} {f(x)} {f(y)} Q{f(x + 6)} {f(y - 4)} {f(x + 16)} {f(y - w)}" stroke="{K}" stroke-width="4" fill="none" stroke-linecap="round"/>'


def _leaf(x, y, r, col='#7aa84a'):
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(r)})"><ellipse rx="9" ry="5" fill="{col}" stroke="{K}" stroke-width="2"/></g>'


def _tuft(x, y, ts, s=1.0, col='#5c9a46'):
    a = 7 * math.sin(ts * 2.3 + x * .05)
    return (f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})"><path d="M-14 0 Q-16 -24 {f(-20 + a)} -44 M0 0 Q0 -30 {f(a)} -56 M14 0 Q16 -24 {f(22 + a)} -40" '
            f'stroke="{col}" stroke-width="7" fill="none" stroke-linecap="round"/></g>')


def _smoke(x, y, ts, cao=170):
    o = []
    for i in range(5):
        q = ((ts * .35 + i / 5) % 1)
        o.append(f'<circle cx="{f(x + 30 * math.sin(q * 5 + i) + q * 40)}" cy="{f(y - q * cao)}" r="{f(10 + q * 26)}" fill="#e8e4dc" opacity="{f(.75 * (1 - q))}"/>')
    return ''.join(o)


def life(base, night, ts):
    """Chuyển động nền (03/12 chủ đòi phim hoạt hình điện ảnh): chim, lá rơi, cỏ lay, khói bếp, bụi nắng."""
    o = []
    if base in OUTDOOR and not night:
        for i, (sp, y0) in enumerate(((60, 150), (44, 200), (75, 120))):
            x = (ts * sp + i * 420) % (PW + 300) - 150
            o.append(_bird(x, y0 + 12 * math.sin(ts * 1.5 + i), ts, i))
    if base in OUTDOOR:
        for i in range(6):
            q = (ts * .12 + i / 6) % 1
            o.append(_leaf((i * 173 + 60) % PW + 40 * math.sin(ts * 1.6 + i), 40 + q * (PH - 110),   # 12/12: lá dừng trên y PH-70 – lá rơi chạm dải mép dưới bị kéo dãn thành VỆT CỌC DỌC (lỗi 'leu' cũ)
                               ts * 90 + i * 40, '#c8a23a' if i % 2 else '#7aa84a'))
        for x in range(30, PW, 110):
            if base == 'leu' and x < 390: continue   # 10/12: không vẽ cỏ lay đè lên túp lều rạ (x≈30–350)
            o.append(_tuft(x + (x * 37) % 40, 500 + (x * 13) % 60, ts, .9))
    if base == 'lang':
        o.append(_smoke(250, 150, ts, 95))
    if base == 'nha':
        for i in range(9):
            q = (ts * .06 + i / 9) % 1
            o.append(f'<circle cx="{f(640 + (i * 41) % 150 + 20 * math.sin(ts + i))}" cy="{f(240 + q * 300)}" r="3" fill="#fff6c8" opacity="{f(.8 * math.sin(q * math.pi))}"/>')
        o.append(_smoke(900, 380, ts))
    return ''.join(o)


def life_ext(name, ts, yt, yb):
    """Phần nền kéo dài khi toàn màn hình: mây + chim trên trời, cỏ/đá dưới đất."""
    base = name[:-4] if name.endswith('_dem') else name; night = name.endswith('_dem'); o = []
    if base in OUTDOOR:
        if not night:
            for i in range(4):
                cx = (80 + i * 300 + ts * (10 + 4 * i)) % (PW + 260) - 130; cy = yt + 120 + (i * 97) % 300
                o.append(f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{86 + 14 * (i % 2)}" ry="28" fill="#fff" stroke="#9cb8c4" stroke-width="3"/>')
            for i in range(4):
                x = (ts * (50 + 12 * i) + i * 300) % (PW + 300) - 150
                o.append(_bird(x, yt + 260 + 70 * i + 10 * math.sin(ts + i), ts, i + 3))
        else:
            for i in range(18): o.append(f'<circle cx="{(i * 157) % PW}" cy="{f(yt + 40 + (i * 71) % 480)}" r="3" fill="#fff" opacity="{.3 + .7 * abs(math.sin(ts * 2 + i)):.2f}"/>')
        for x in range(10, PW, 90): o.append(_tuft(x + (x * 29) % 50, PH + 60 + (x * 17) % 300, ts, 1.1, '#4f8a3a'))
        for i in range(5): o.append(f'<ellipse cx="{(i * 233 + 90) % PW}" cy="{f(PH + 120 + (i * 83) % 280)}" rx="22" ry="12" fill="#b0a48a" stroke="{K}" stroke-width="3"/>')
    if base == 'kho':   # mái kho phía trên + nền đất rải trấu phía dưới
        o.append(f'<rect x="0" y="{f(yt)}" width="{PW}" height="{f(20 - yt)}" fill="#5a4632"/>')
        for x in range(-40, PW + 60, 130): o.append(f'<path d="M{x} {f(yt)} L{x + 40} 10" stroke="#463424" stroke-width="18"/>')
        for i in range(3): o.append(f'<path d="M-10 {f(yt + 70 + i * 120)} H{PW + 10}" stroke="#3a2a1c" stroke-width="16"/>')
        for i in range(60): o.append(f'<ellipse cx="{(i * 97) % PW}" cy="{f(PH + 20 + (i * 61) % 420)}" rx="7" ry="3.5" fill="#e0c472" transform="rotate({(i * 37) % 60 - 30} {(i * 97) % PW} {f(PH + 20 + (i * 61) % 420)})"/>')
    if base == 'nha':
        o.append(f'<path d="M0 {f(yt + 40)} H{PW} M0 {f(yt + 160)} H{PW}" stroke="#4a2e1a" stroke-width="22"/>'
                 f'<path d="M140 {f(yt)} V0 M500 {f(yt)} V0 M860 {f(yt)} V0" stroke="#5a3a22" stroke-width="18"/>')
        for x in range(0, PW, 120): o.append(f'<path d="M{x} {PH + 40} h80" stroke="#a08458" stroke-width="5" opacity=".7"/>')
    return ''.join(o)


def fg(name, ts=0.0):
    """Tiền cảnh mờ nhiều lớp – lá/cỏ sát ống kính đung đưa."""
    base = name[:-4] if name.endswith('_dem') else name
    if base in OUTDOOR:
        a = 10 * math.sin(ts * 1.7)
        return (f'<g opacity=".92"><path d="M-30 {PH} Q20 {PH - 160} {f(90 + a)} {PH - 230} Q60 {PH - 120} 70 {PH} Z" fill="#3e7a32" stroke="{K}" stroke-width="4"/>'
                f'<path d="M-20 {PH} Q60 {PH - 110} {f(150 + a)} {PH - 150} Q90 {PH - 70} 110 {PH} Z" fill="#4f8a3a" stroke="{K}" stroke-width="4"/>'
                f'<path d="M{PW + 30} {PH} Q{PW - 30} {PH - 140} {f(PW - 110 - a)} {PH - 190} Q{PW - 70} {PH - 90} {PW - 80} {PH} Z" fill="#3e7a32" stroke="{K}" stroke-width="4"/></g>')
    if base == 'nha':
        return f'<path d="M0 0 H40 V{PH} H0 Z M{PW - 36} 0 H{PW} V{PH} H{PW - 36} Z" fill="#5a3a22" stroke="{K}" stroke-width="5" opacity=".95"/>'
    return ''


NEN_AO = ('#7a6a52', '#5a6a4a', '#8a5a3a', '#4a4a5a', '#9a8a6a', '#6a4a3a')
NEN_TOC = ('non', 'khan', 'ngan', 'non', 'tem')
NEN_DO = ('ro', 'gay', None, 'ro', 'thung', None)


def nguoi_nen(name, ts, n=2, seed=0):
    """04/12: người qua lại ở hậu cảnh (toàn màn hình) – dân làng nhỏ đi ngang, có người gánh/xách rổ, cầm gậy.
    Đi trên dải đất xa (y H0+40..H0+150), nhỏ 0,26–0,36, người xa nhỏ hơn và nhạt hơn."""
    base = name[:-4] if name.endswith('_dem') else name
    if base not in OUTDOOR or n <= 0: return ''
    o = []
    for i in range(int(n)):
        r = (seed * 7 + i * 13) % 97
        y = H0 + 40 + (r * 37) % 110; s = .26 + .10 * ((y - H0 - 40) / 110)
        sp = (34 + r % 30) * (1 if (r + i) % 2 else -1)
        x = (ts * sp + r * 31 + i * 330) % (PW + 240) - 120
        cfg = dict(ao=NEN_AO[r % len(NEN_AO)], quan='#d8cfb8', toc=NEN_TOC[r % len(NEN_TOC)], mau_toc='#c8a060' if NEN_TOC[r % len(NEN_TOC)] == 'non' else '#1f1612')
        d = NEN_DO[r % len(NEN_DO)]
        if d: cfg['do'] = d
        step = (ts * 1.8 + i * .3) % 1
        g = figure(cfg, 'normal', False, False, step, 'dung', ts + i)
        bob = abs(math.sin(step * 2 * math.pi)) * -6
        o.append(f'<g opacity="{f(.78 + .2 * (s - .26) / .1)}" transform="translate({f(x)} {f(y + bob)}) scale({f(s * (1 if sp > 0 else -1))} {f(s)})">{g}</g>')
    o.sort(key=lambda z: z)   # thứ tự ổn định
    return ''.join(o)



def mua(name, ts, yt, yb, n=1.0, part='front'):
    """04/12 (lượt 10:23): MƯA cho cảnh toàn màn hình – shot key 'mua' = cường độ 0,3–1,5.
    part='back': vũng nước trên mặt đất có gợn tròn lan ra (vẽ sau nền, trước nhân vật);
    part='front': trời tối lại + hạt mưa xiên rơi suốt chiều cao + bọt bắn ở mặt đất (vẽ trên nhân vật)."""
    base = name[:-4] if name.endswith('_dem') else name; o = []
    if n <= 0: return ''
    if part == 'back':
        if base not in OUTDOOR: return ''
        for i in range(5):
            cx = (i * 211 + 90) % (PW - 120) + 60; cy = GY + 30 + (i * 53) % 150; rx = 70 + (i * 29) % 50
            o.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{f(rx * .22)}" fill="#7f97a8" stroke="#4a5e6c" stroke-width="3" opacity=".75"/>')
            for j in range(2):
                q = (ts * .9 + i * .37 + j * .5) % 1
                o.append(f'<ellipse cx="{f(cx + ((i + j) * 23) % 40 - 20)}" cy="{cy}" rx="{f(8 + q * rx * .7)}" ry="{f((8 + q * rx * .7) * .22)}" fill="none" stroke="#e8f0f4" stroke-width="2.5" opacity="{f(.9 * (1 - q))}"/>')
        return ''.join(o)
    if base not in OUTDOOR: return ''   # trong nhà không mưa
    night = name.endswith('_dem')
    o.append(f'<rect x="-40" y="{f(yt)}" width="{PW + 80}" height="{f(yb - yt)}" fill="#26344a" opacity="{f(min(.42, .26 * n) * (1.3 if night else 1))}"/>')
    for i in range(11):   # mây đen trôi chậm phủ phần trời (từ mép trên tới gần chân trời)
        cx = (i * 190 + ts * 14) % (PW + 400) - 200; cy = yt + 80 + (i * 173) % int(max(200, 200 - yt))
        o.append(f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{170 + (i * 37) % 90}" ry="{60 + (i * 19) % 30}" fill="#4e5a68" opacity="{f(min(.9, .55 * n + .2))}"/>')
    hh = yb - yt
    for i in range(int(110 * n)):
        sp = 1300 + (i * 97) % 500
        x = (i * 137 + ts * 120) % (PW + 160) - 40
        y = yt + (ts * sp + i * 211) % hh
        L = 46 + (i * 13) % 30
        o.append(f'<path d="M{f(x)} {f(y)} l{f(-L * .28)} {f(L)}" stroke="#eef3f7" stroke-width="{3 + i % 2}" stroke-linecap="round" opacity="{f(.55 + .35 * ((i * 7) % 10) / 10)}"/>')
    if base in OUTDOOR:
        for i in range(int(14 * n)):
            q = (ts * 2.2 + i * .29) % 1; x = (i * 173 + 40) % PW; y = GY + 10 + (i * 41) % 200
            o.append(f'<path d="M{f(x - 6 - 10 * q)} {f(y - 8 * q)} q{f(6 + 10 * q)} {f(-14 * q - 4)} {f(12 + 20 * q)} 0" fill="none" stroke="#eef4f8" stroke-width="2.5" opacity="{f(.8 * (1 - q))}"/>')
    return ''.join(o)

DEFS = ('<defs><filter id="vvpaper"><feTurbulence baseFrequency=".02 .06" numOctaves="3" seed="4"/>'
        '<feColorMatrix values="0 0 0 0 .9  0 0 0 0 .8  0 0 0 0 .6  0 0 0 .5 0"/><feComposite in2="SourceGraphic" operator="in"/></filter></defs>')
