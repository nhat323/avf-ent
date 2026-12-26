"""Liên Thiên 2.5D: dựng NỀN 3D (Blender bpy, engine Workbench) – nhân vật chibi 2D do máy ghép đặt lên sau.
python3 r3d.py SPEC.json TL.json OUTDIR RW RH [f0 f1]
Ra OUTDIR/f_00000.jpg … (khung j = giây j/15). Bỏ qua khung đã có (chạy song song nhiều tiến trình được).
"""
import json
import math
import os
import sys
import time

import bpy
from mathutils import Matrix

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cam3d
import lang1945

spec = json.load(open(sys.argv[1], encoding='utf-8'))
tl = json.load(open(sys.argv[2]))
OUT = sys.argv[3]; os.makedirs(OUT, exist_ok=True)
RW, RH = int(sys.argv[4]), int(sys.argv[5])
end_t = tl['D'] - tl['TAIL'] + .2
NF = int(end_t * cam3d.FPS3D) + 1
f0 = int(sys.argv[6]) if len(sys.argv) > 6 else 0
f1 = min(NF, int(sys.argv[7])) if len(sys.argv) > 7 else NF

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
B = spec['b3d']
lang1945.build(B.get('set', 'san_tran'), B)

cam_data = bpy.data.cameras.new('cam'); cam = bpy.data.objects.new('cam', cam_data); sc.collection.objects.link(cam); sc.camera = cam
cam_data.sensor_fit = 'HORIZONTAL'; cam_data.sensor_width = cam3d.SENSOR; cam_data.clip_start = .05; cam_data.clip_end = 400

r = sc.render
r.engine = 'BLENDER_WORKBENCH'
r.resolution_x, r.resolution_y, r.resolution_percentage = RW, RH, 100
r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 90
try: sc.display.render_aa = '8'
except Exception: pass
sh = sc.display.shading
sh.light = 'STUDIO'; sh.color_type = 'MATERIAL'
sh.show_shadows = True; sh.shadow_intensity = .35
sh.show_cavity = True
try: sh.cavity_type = 'WORLD'; sh.cavity_ridge_factor = .6; sh.cavity_valley_factor = 1.0
except Exception: pass
sh.show_object_outline = True; sh.object_outline_color = (.17, .12, .08)
try: sh.background_type = 'WORLD'
except Exception: pass
sc.display.light_direction = (-.45, -.55, .7)
sc.display.shadow_shift = .1
w = bpy.data.worlds.new('w'); sc.world = w; w.color = tuple(B.get('sky', (.45, .68, .90)))
try:   # Blender 5 mặc định AgX làm màu xỉn -> Standard cho màu phẳng tươi như chibi 2D
    sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'None'; sc.view_settings.exposure = .25
except Exception as e: print('view', e)
try: sh.studio_light = 'outdoor.sl'
except Exception: pass


def place(cam_t):
    p, t, l = cam_t
    rr, uu, bb = cam3d.basis(p, t)
    cam.matrix_world = Matrix(((rr[0], uu[0], bb[0], p[0]), (rr[1], uu[1], bb[1], p[1]), (rr[2], uu[2], bb[2], p[2]), (0, 0, 0, 1)))
    cam_data.lens = l


# 27/12 (tập 30): cảnh có nhiều góc riêng (xóm +60, chợ -60, ruộng +125, bến +190, lán dệt +250) – mỗi khung chỉ dựng vật gần máy
# (cách điểm nhìn theo x > 45 m thì ẩn), giữ nguyên trạng thái ẩn/hiện mà lang1945.animate đặt cho vật gần.
bpy.context.view_layer.update()
_OBJS = []
for o in sc.objects:
    if o.type != 'MESH': continue
    _OBJS.append((o, o.matrix_world.translation.x, max(o.dimensions) / 2))
_PREV = {o: o.hide_render for o, _, _ in _OBJS}
CULL = float(B.get('cull', 45))
t0 = time.time(); done = 0
for j in range(f0, f1):
    fn = os.path.join(OUT, f'f_{j:05d}.jpg')
    if os.path.exists(fn): continue
    tt = j / cam3d.FPS3D
    place(cam3d.cam_of(spec, tl, tt))
    k_, ts_, _ = cam3d.shot_at(spec, tl, tt); sh_ = spec['shots'][k_]
    sh_.setdefault('b3', {})['_t0'] = tt - ts_          # 22/12: mốc đầu cảnh cho hoạt cảnh theo cảnh (kim la bàn…)
    for o, _, _ in _OBJS: o.hide_render = _PREV[o]
    lang1945.animate(tt, sh_)
    cx = cam3d.cam_of(spec, tl, tt)[1][0]
    for o, x, hw in _OBJS:
        _PREV[o] = o.hide_render
        if CULL > 0 and abs(x - cx) - hw > CULL: o.hide_render = True
    r.filepath = fn
    bpy.ops.render.render(write_still=True)
    done += 1
    if done % 50 == 0: print(f'{done} khung, {(time.time() - t0) / done:.2f} s/khung', flush=True)
print(f'xong {done} khung ({f0}-{f1}), {(time.time() - t0) / max(done, 1):.2f} s/khung', flush=True)
