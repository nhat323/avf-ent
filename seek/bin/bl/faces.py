# Vẽ mặt hoạt hình (PNG nền trong suốt) bằng PIL – port từ looks.js. python3 faces.py outdir
import sys, os, math
from PIL import Image, ImageDraw
K = (29, 26, 26, 255)
def face(ex, blink, S=512):
    im = Image.new('RGBA', (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im); k = S / 256
    def P(x, y): return (128 + (x - 128) * 1.15) * k, (124 + (y - 124) * 1.15) * k
    def ell(x, y, rx, ry, fill, w=6, outline=K):
        a, b = P(x - rx, y - ry), P(x + rx, y + ry); d.ellipse([a, b], fill=fill, outline=outline, width=int(w * k) if outline else 0)
    def line(pts, w=8):
        q = [P(pts[i], pts[i + 1]) for i in range(0, len(pts), 2)]; d.line(q, fill=K, width=int(w * k), joint='curve')
        for p in (q[0], q[-1]): r = w * k / 2; d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=K)
    def arc(x, y, r, a0, a1, w=7):
        pts = []
        for i in range(25): a = a0 + (a1 - a0) * i / 24; pts += [x + math.cos(a) * r, y + math.sin(a) * r]
        line(pts, w)
    def eye(x, y, rx, ry, px, py, pr):
        ell(x, y, rx, ry, (255, 255, 255, 255)); ell(x + px, y + py, pr, pr * 1.3, K, outline=None); ell(x + px - pr * .35, y + py - pr * .5, pr * .32, pr * .32, (255, 255, 255, 255), outline=None)
    def brows(l, r): line(l, 11); line(r, 11)
    def blush():
        for x in (58, 198): ell(x, 168, 22, 13, (255, 110, 120, 115), outline=None)
    def mouthO(x, y, rx, ry): ell(x, y, rx, ry, (90, 31, 34, 255)); ell(x, y + ry * .45, rx * .6, ry * .4, (230, 106, 115, 255), outline=None)
    def mouthD(y, w, h):
        pts = [P(128 - w, y)] + [P(128 - w + 2 * w * i / 20, y + h * 2 * (1 - ((i - 10) / 10) ** 2) * .5) for i in range(21)]
        d.polygon(pts, fill=(90, 31, 34, 255), outline=K); d.line(pts + [pts[0]], fill=K, width=int(6 * k))
        a, b = P(128 - w * .7, y + 3), P(128 + w * .7, y + 12); d.rectangle([a, b], fill=(255, 255, 255, 255)); ell(128, y + h * .75, w * .42, h * .3, (230, 106, 115, 255), outline=None)
    def lineEye(x, y): line([x - 22, y, x + 22, y])
    def closedEye(x, y, up=True): arc(x, y + (10 if up else -10), 22, math.pi * (1.15 if up else .15), math.pi * (1.85 if up else .85), 8)
    def openEyes(rx=27, ry=34, px=0, py=3, pr=12):
        if blink: lineEye(88, 112); lineEye(168, 112)
        else: eye(88, 108, rx, ry, px, py, pr); eye(168, 108, rx, ry, px, py, pr)
    E = ex
    if E == 'smile': openEyes(); brows([66, 62, 106, 58], [150, 58, 190, 62]); arc(128, 160, 34, .15 * math.pi, .85 * math.pi)
    elif E == 'laugh': closedEye(88, 108); closedEye(168, 108); brows([66, 58, 106, 52], [150, 52, 190, 58]); mouthD(168, 44, 34); blush()
    elif E == 'shock':
        if blink: openEyes()
        else: eye(88, 104, 31, 40, 0, 0, 8); eye(168, 104, 31, 40, 0, 0, 8)
        brows([64, 50, 106, 40], [150, 40, 192, 50]); mouthO(128, 192, 18, 24)
    elif E == 'angry': openEyes(26, 28, 0, 6, 12); brows([62, 66, 108, 88], [148, 88, 194, 66]); line([96, 200, 128, 192, 160, 200])
    elif E == 'sad': openEyes(26, 32, 0, 8, 12); brows([66, 78, 106, 64], [150, 64, 190, 78]); arc(128, 218, 30, 1.2 * math.pi, 1.8 * math.pi)
    elif E == 'cry':
        closedEye(88, 112, False); closedEye(168, 112, False); brows([66, 80, 106, 64], [150, 64, 190, 80])
        for x in (74, 168): a, b = P(x, 120), P(x + 14, 210); d.rectangle([a, b], fill=(90, 170, 255, 217))
        line([98, 205, 113, 195, 128, 205, 143, 195, 158, 205], 7)
    elif E == 'shy':
        if blink: openEyes()
        else: eye(88, 110, 25, 30, 10, 4, 11); eye(168, 110, 25, 30, 10, 4, 11)
        brows([66, 70, 106, 62], [150, 62, 190, 70]); blush(); line([108, 190, 120, 184, 132, 190, 144, 184], 7)
    elif E == 'smug': line([60, 100, 116, 100]); line([140, 100, 196, 100]); eye(88, 112, 22, 12, 6, 2, 9); eye(168, 112, 22, 12, 6, 2, 9); brows([66, 70, 106, 66], [150, 60, 190, 56]); arc(140, 168, 28, .1 * math.pi, .6 * math.pi)
    elif E == 'sneeze': line([66, 98, 104, 112, 66, 126], 9); line([190, 98, 152, 112, 190, 126], 9); brows([66, 74, 106, 82], [150, 82, 190, 74]); mouthO(128, 190, 30, 26)
    elif E == 'close': lineEye(88, 112); lineEye(168, 112); brows([66, 66, 106, 64], [150, 64, 190, 66]); arc(128, 170, 22, .2 * math.pi, .8 * math.pi, 6)
    elif E == 'think': openEyes(26, 32, -9, -10, 11); brows([66, 60, 106, 64], [150, 54, 190, 58]); line([104, 192, 150, 186], 7)
    elif E == 'talk': openEyes(); brows([66, 62, 106, 58], [150, 58, 190, 62]); mouthO(128, 186, 22, 14)
    else: openEyes(); brows([66, 64, 106, 60], [150, 60, 190, 64]); arc(128, 150, 30, .3 * math.pi, .7 * math.pi, 7)
    return im
EXS = ['normal', 'smile', 'laugh', 'shock', 'angry', 'sad', 'cry', 'shy', 'smug', 'sneeze', 'close', 'think', 'talk']
if __name__ == '__main__':
    o = sys.argv[1]; os.makedirs(o, exist_ok=True)
    for e in EXS:
        for b in (0, 1): face(e, b).save(f'{o}/{e}{"_b" if b else ""}.png')
    print('ok', len(EXS) * 2)
