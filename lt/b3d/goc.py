"""Góc máy dựng sẵn cho Liên Thiên 2.5D (21/12/2026) – trả về c3 cho shot. Đơn vị mét, (x, y) là chỗ đứng nhân vật/vật.
Nhân vật là hình chibi PHẲNG luôn quay mặt về máy: KHÔNG quay từ sau lưng, máy lệch trục tối đa ~40° so với trục -y.
Cỡ người: toàn cảnh thấy cả bối cảnh; trung cảnh thấy từ đầu tới chân; cận: nửa người; đặc tả: mặt/vật.
Bản dọc spec b3d.lens_mul=1.25 (tự hẹp lại), bản ngang 1.0.
"""


def c3(p0, t0, p1=None, t1=None, l0=28, l1=None):
    return dict(p0=list(p0), t0=list(t0), p1=list(p1 or p0), t1=list(t1 or t0), l0=l0, l1=l1 or l0)


def toan(x=0.5, y=1.5, xa=9.5, cao=3.2, lech=-2.0, day=3.5):
    """toàn cảnh mở đầu, đẩy máy vào dần (day = mét đẩy vào)"""
    return c3((x + lech, y - xa, cao), (x, y + 1.2, 1.0), (x + lech * .4, y - xa + day, cao - .8), (x, y + .6, .95), 24, 27)


def trung(x, y=1.0, lech=0.0, xa=4.6, l=30, day=.5):
    """trung cảnh (thấy cả người), đẩy nhẹ"""
    return c3((x + lech, y - xa, 1.7), (x, y + .5, 1.0), (x + lech * .8, y - xa + day, 1.65), (x, y + .5, 1.0), l)


def can(x, y=1.0, lech=0.0, xa=2.6, l=38):
    """cận nửa người – cảm xúc, câu nói quan trọng"""
    return c3((x + lech, y - xa, 1.45), (x, y, 1.15), (x + lech * .7, y - xa + .3, 1.42), (x, y, 1.2), l, l + 4)


def dac_ta(x, y, z=.6, xa=1.6, cao=1.2, l=40):
    """đặc tả vật (bếp, đồ nghề, bóng đèn…)"""
    return c3((x - .3, y - xa, z + cao), (x, y, z), (x + .3, y - xa + .3, z + cao - .1), (x, y, z), l, l + 6)


def thap(x, y=1.0, xa=2.4, l=28):
    """góc thấp hất lên – nhân vật oai, quyết tâm"""
    return c3((x - .6, y - xa, .35), (x, y, 1.3), (x + .4, y - xa + .2, .4), (x, y, 1.35), l)


def cao(x, y=1.0, l=30):
    """góc cao nhìn xuống – nhỏ bé, đông người, nhìn toàn bộ việc tay"""
    return c3((x, y - 2.2, 4.6), (x, y + .2, .3), (x + .2, y - 1.6, 4.0), (x, y + .2, .3), l, l + 6)


def lia(x0, x1, y=1.0, xa=5.0, cao_=1.8, l=28):
    """lia ngang theo người đi từ x0 tới x1 (dùng cùng cast wto)"""
    return c3((x0, y - xa, cao_), (x0, y + .5, 1.0), (x1, y - xa, cao_), (x1, y + .5, 1.0), l)


def nghieng(x, y=1.0, ben=1, xa=3.6, l=32):
    """máy lệch chéo ~35° (thay cho góc qua vai khi hai người nói chuyện)"""
    return c3((x + ben * 2.2, y - xa, 1.55), (x, y + .4, 1.1), (x + ben * 1.8, y - xa + .4, 1.55), (x, y + .4, 1.1), l)
