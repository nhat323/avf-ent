"""CCK 2D+3D – dựng khung BỐI CẢNH 3D (không nhân vật) theo mốc thời gian của máy ghép.
python3 canh3d.py TL.json OUT_DIR [k_from k_to]      (k = chỉ số khung 3D, t = k / FPS3D)
Env: RW, RH (mặc định 720x1280), MV3D_DIR (thư mục chứa gói mv3d), TEX_DIR, FONT_DIR, KS (danh sách k cách nhau dấu phẩy – chỉ dựng các khung này).
Ra OUT_DIR/f_XXXXX.jpg + OUT_DIR/m_XXXXX.json (ma trận máy quay để máy ghép chiếu điểm chân nhân vật, thông số ánh sáng)."""
import json
import math
import os
import sys
import time

sys.path.insert(0, os.environ.get('MV3D_DIR', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'kc')))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Vector
from mv3d.core import reset
import sets3d

RES = (int(os.environ.get('RW', 720)), int(os.environ.get('RH', 1280)))
GAP = 400.0
SENSOR = 36.0
LENS = 34.7          # ngang ~55 độ
XS = 130.0           # 130 px 2D = 1 đơn vị 3D


def X(x2d):
    return (float(x2d) - 540.0) / XS


def look_at(cam, pos, tgt):
    cam.location = pos
    cam.rotation_euler = (Vector(tgt) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()


def cam_pose(S, sc, lt, dur):
    o = S['o']
    C = Vector(S['cam']); L = Vector(S['look'])
    mode = sc.get('cam') or 'wide'
    f, tx = 0.0, None
    if mode == 'two':
        f = 0.16
    elif mode.startswith('mid'):
        f = 0.24; tx = float(mode.split(':')[1]) if ':' in mode else 540
    elif mode.startswith('close'):
        f = 0.36; tx = float(mode.split(':')[1].split(',')[0]) if ':' in mode else 540
    T = Vector((o[0] + (X(tx) if tx is not None else 0.0), o[1] + S['stage_y'], C.z))
    pos = C + (T - C) * f
    tgt = Vector(L)
    tgt.z -= float(os.environ.get('LOOK_DZ', '0'))  # 24/12: nghiêng máy xuống -> nhân vật lên cao, tránh vùng phụ đề
    if tx is not None:
        tgt.x = o[0] + X(tx) * 0.75
    # chuyển động chậm: lia ngang + đẩy vào
    k = min(1.0, max(0.0, lt / max(1.0, dur)))
    k = k * k * (3 - 2 * k) * 0.6 + k * 0.4
    sgn = 1 if (sc.get('ci', 0) % 2 == 0) else -1
    amp = 0.9 if f < 0.3 else 0.5
    dx = sgn * amp * (k - 0.5)
    fwd = (tgt - pos).normalized()
    pos = pos + Vector((dx, 0, 0)) + fwd * (0.7 * k)
    tgt = tgt + Vector((dx * 0.55, 0, 0))
    return pos, tgt


def main():
    tl = json.load(open(sys.argv[1]))
    out = sys.argv[2]
    os.makedirs(out, exist_ok=True)
    fps = tl.get('fps3d', 15)
    scenes = tl['scenes']
    nk = int(tl['end_at'] * fps) + 1
    k0 = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    k1 = int(sys.argv[4]) if len(sys.argv) > 4 else nk
    ks = [int(x) for x in os.environ['KS'].split(',')] if os.environ.get('KS') else list(range(k0, min(k1, nk)))
    names = sorted({s['bg'] for s in scenes if s.get('type', 'stage') == 'stage'})
    reset()
    scn = bpy.context.scene
    vl = bpy.context.view_layer
    SETS = {}
    for j, nm in enumerate(names):
        col = bpy.data.collections.new('set_' + nm)
        scn.collection.children.link(col)
        vl.active_layer_collection = sets3d._find_lc(vl.layer_collection, col.name)
        o = (j * GAP, 0.0, 0.0)
        S = sets3d.BUILDERS[nm](o, col)
        S['o'] = o; S['coll'] = col
        SETS[nm] = S
    vl.active_layer_collection = vl.layer_collection
    bpy.ops.object.camera_add()
    cam = bpy.context.object
    scn.camera = cam
    cam.data.sensor_fit = 'HORIZONTAL'; cam.data.sensor_width = SENSOR; cam.data.lens = LENS
    cam.data.clip_start = 0.1; cam.data.clip_end = 220
    r = scn.render
    r.engine = 'BLENDER_WORKBENCH'; r.resolution_x, r.resolution_y = RES; r.resolution_percentage = 100
    r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 90
    scn.display.render_aa = 'FXAA'
    sh = scn.display.shading
    sh.light = 'STUDIO'; sh.color_type = 'MATERIAL'; sh.show_shadows = True; sh.shadow_intensity = 0.65
    sh.show_cavity = True; sh.cavity_type = 'BOTH'; sh.show_specular_highlight = False; sh.background_type = 'VIEWPORT'
    scn.display.light_direction = (0.45, -0.5, 0.74)
    scn.view_settings.view_transform = 'Standard'
    fpx = LENS / SENSOR * 1080.0
    t_start = time.time()
    done = 0
    for k in ks:
        t = k / fps
        fp = os.path.join(out, f'f_{k:05d}.jpg')
        mp = os.path.join(out, f'm_{k:05d}.json')
        if os.path.exists(fp) and os.path.exists(mp):
            continue
        i = 0
        for j, s in enumerate(scenes):
            if s['t0'] <= t:
                i = j
        sc = scenes[i]
        if sc.get('type', 'stage') != 'stage':
            continue
        S = SETS[sc['bg']]
        for nm, S2 in SETS.items():
            S2['coll'].hide_render = nm != sc['bg']
        lt = t - sc['c0']
        dur = max(0.8, sc['c1'] - sc['c0'])
        info = S['dyn'](sc.get('opts') or {}, lt, dur)
        sh.background_color = info['bg']
        pos, tgt = cam_pose(S, sc, lt, dur)
        look_at(cam, pos, tgt)
        bpy.context.view_layer.update()
        r.filepath = fp
        bpy.ops.render.render(write_still=True)
        M = cam.matrix_world.inverted()
        meta = dict(k=k, t=t, scene=i, bg=sc['bg'], M=[list(M[0]), list(M[1]), list(M[2])], fpx=fpx, o=list(S['o']),
                    stage_y=S['stage_y'], floor_z=S['floor_z'], xs=XS, kind=info['kind'], light=list(info['light']),
                    dark=info['dark'], hot=[list(h) for h in info['hot']], cam=list(pos))
        json.dump(meta, open(mp, 'w'))
        done += 1
        if done % 50 == 0:
            print(f'  3d {done}/{len(ks)} k={k} {(time.time() - t_start) / done:.2f}s/khung', flush=True)
    print(f'xong 3d {done} khung, {time.time() - t_start:.0f}s', flush=True)


if __name__ == '__main__':
    main()
