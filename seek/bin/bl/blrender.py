# Máy dựng Blender (Cycles) cho Bin Đến Rồi – đọc SPEC v2 (cùng định dạng engine2), vẽ khung PNG + toạ độ đầu cho fx.
# python3 blrender.py spec.json assets_dir faces_dir out_dir f0 f1 [step] [stills t1,t2]
import bpy, sys, os, json, math, random, addon_utils
from mathutils import Vector, Euler
from bpy_extras.object_utils import world_to_camera_view
A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
SPEC = json.load(open(A[0], encoding='utf-8')); ASSETS, FACES, OUT = A[1], A[2], A[3]
F0, F1 = int(A[4]), int(A[5]); STEP = int(A[6]) if len(A) > 6 else 1
STILLS = [float(x) for x in A[7].split(',')] if len(A) > 7 and A[7] else None
FPS = 30; SAMPLES = int(os.environ.get('SAMPLES', '28')); RW, RH = int(os.environ.get('RW', '1080')), int(os.environ.get('RH', '1920'))
os.makedirs(OUT, exist_ok=True)
clamp = lambda x, a, b: max(a, min(b, x)); lerp = lambda a, b, k: a + (b - a) * k
def smooth(k): k = clamp(k, 0, 1); return k * k * (3 - 2 * k)
def ease(k): k = clamp(k, 0, 1); return 2 * k * k if k < .5 else 1 - (-2 * k + 2) ** 2 / 2
def B(x, z, y=0.0): return Vector((x, -z, y))  # toạ độ three (x,y,z) -> Blender (x,-z,y)
# ================= cảnh, vật liệu
bpy.ops.wm.read_factory_settings(use_empty=True)
for m in ('io_scene_gltf2',):
    try: addon_utils.enable(m, default_set=True)
    except Exception as e: print('addon', m, e)
sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.samples = SAMPLES; sc.cycles.use_denoising = True
try: sc.cycles.denoiser = 'OPENIMAGEDENOISE'
except Exception: pass
sc.cycles.max_bounces = 3; sc.cycles.diffuse_bounces = 2; sc.cycles.glossy_bounces = 1; sc.cycles.adaptive_threshold = .05; sc.cycles.transparent_max_bounces = 8
sc.render.use_persistent_data = True; sc.render.resolution_x, sc.render.resolution_y = RW, RH; sc.render.resolution_percentage = 100
sc.render.image_settings.file_format = 'PNG'; sc.render.film_transparent = False
try: sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Punchy'
except Exception:
    try: sc.view_settings.view_transform = 'Filmic'; sc.view_settings.look = 'Medium High Contrast'
    except Exception: pass
sc.view_settings.exposure = float(os.environ.get('EXPO', '-0.9'))
MATS = {}
def hx(c):
    c = c.lstrip('#')
    return ''.join(ch * 2 for ch in c) if len(c) == 3 else c
def mat(col, rough=.8, metal=0.0, name=None, emit=None, ew=0):
    key = name or f'{col}{rough}{metal}{emit}{ew}'
    if key in MATS: return MATS[key]
    m = bpy.data.materials.new(key); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    c = hx(col); rgb = [int(c[i:i + 2], 16) / 255 for i in (0, 2, 4)]; rgb = [x ** 2.2 for x in rgb]
    b.inputs['Base Color'].default_value = (*rgb, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if emit:
        e = hx(emit); er = [(int(e[i:i + 2], 16) / 255) ** 2.2 for i in (0, 2, 4)]
        for nm in ('Emission Color', 'Emission'):
            if nm in b.inputs: b.inputs[nm].default_value = (*er, 1); break
        b.inputs['Emission Strength'].default_value = ew
    MATS[key] = m; return m
COL = bpy.data.collections.new('W'); sc.collection.children.link(COL)
def obj_link(o, parent=None):
    COL.objects.link(o)
    if parent: o.parent = parent
    return o
def box(w, h, d, m, x, y, z, parent=None, bev=0.0, rot=(0, 0, 0)):
    """w (x), h (chiều cao), d (sâu) theo hệ three; x,y,z theo three (đã đổi)"""
    me = bpy.data.meshes.new('b'); import bmesh; bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new('b', me); o.scale = (w, d, h); o.location = B(x, z, y); o.rotation_euler = (rot[0], -rot[2], rot[1])
    o.data.materials.append(m); obj_link(o, parent)
    if bev > 0:
        md = o.modifiers.new('bev', 'BEVEL'); md.width = bev; md.segments = 3; md.limit_method = 'NONE'
        try: md.affect = 'EDGES'
        except Exception: pass
        o.scale = (1, 1, 1); me.transform(__import__('mathutils').Matrix.Diagonal((w, d, h, 1)))
        for p in me.polygons: p.use_smooth = True
        try: me.shade_smooth()
        except Exception: pass
        try: o.modifiers.new('wn', 'WEIGHTED_NORMAL')
        except Exception: pass
    return o
def cyl(r, h, m, x, y, z, parent=None, verts=24, r2=None):
    me = bpy.data.meshes.new('c'); import bmesh; bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=verts, radius1=r, radius2=r if r2 is None else r2, depth=h); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    o = bpy.data.objects.new('c', me); o.location = B(x, z, y); o.data.materials.append(m); obj_link(o, parent); return o
def empty(name, loc=(0, 0, 0), parent=None):
    o = bpy.data.objects.new(name, None); o.location = loc; obj_link(o, parent); return o
# vật liệu nền thủ tục
def procmat(name, kind):
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; L = nt.links
    tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); L.new(tc.outputs['Object'], mp.inputs['Vector'])
    if kind == 'grass':
        n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1.2; L.new(mp.outputs[0], n.inputs['Vector'])
        r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = (.12, .32, .06, 1); r.color_ramp.elements[1].color = (.30, .55, .12, 1); L.new(n.outputs['Fac'], r.inputs['Fac']); L.new(r.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .95
    elif kind == 'asphalt':
        n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 40; L.new(mp.outputs[0], n.inputs['Vector'])
        r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = (.045, .047, .055, 1); r.color_ramp.elements[1].color = (.11, .11, .12, 1); L.new(n.outputs['Fac'], r.inputs['Fac']); L.new(r.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .85
    elif kind in ('tile', 'stone'):
        br = nt.nodes.new('ShaderNodeTexBrick'); br.inputs['Scale'].default_value = 1.6 if kind == 'tile' else 2.2; L.new(mp.outputs[0], br.inputs['Vector'])
        c1, c2, mo = ((.55, .52, .46, 1), (.62, .59, .52, 1), (.36, .34, .30, 1)) if kind == 'tile' else ((.55, .42, .27, 1), (.62, .50, .33, 1), (.33, .25, .17, 1))
        br.inputs['Color1'].default_value = c1; br.inputs['Color2'].default_value = c2; br.inputs['Mortar'].default_value = mo; br.inputs['Mortar Size'].default_value = .015
        if kind == 'tile': br.offset = 0
        L.new(br.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .9
    MATS[name] = m; return m
def plane(w, d, m, x, y, z, parent=None):
    me = bpy.data.meshes.new('p'); me.from_pydata([(-w / 2, -d / 2, 0), (w / 2, -d / 2, 0), (w / 2, d / 2, 0), (-w / 2, d / 2, 0)], [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new(); [setattr(uv.data[i], 'uv', c) for i, c in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)])]
    o = bpy.data.objects.new('p', me); o.location = B(x, z, y); o.data.materials.append(m); obj_link(o, parent); return o
# ================= mô hình Kenney (nhập 1 lần, nhân bản liên kết)
SRC = {}; HID = bpy.data.collections.new('src')
def fix_mats(objs):
    for o in objs:
        for s in getattr(o, 'material_slots', []):
            m = s.material
            if not m or m.get('fixed'): continue
            m['fixed'] = 1; nt = m.node_tree
            if not nt: continue
            img = next((n for n in nt.nodes if n.type == 'TEX_IMAGE'), None)
            col = None
            for n in nt.nodes:
                if n.type == 'BSDF_PRINCIPLED' and not n.inputs['Base Color'].is_linked: col = n.inputs['Base Color'].default_value[:]
            if col is None:
                for n in nt.nodes:
                    if n.type == 'RGB': col = n.outputs[0].default_value[:]; break
                    for nm in ('Color', 'Base Color', 'Emission Color'):
                        if nm in n.inputs and not n.inputs[nm].is_linked and n.type not in ('OUTPUT_MATERIAL',):
                            v = n.inputs[nm].default_value
                            if hasattr(v, '__len__') and len(v) >= 3 and not (v[0] > .99 and v[1] > .99 and v[2] > .99): col = v[:]; break
                    if col: break
            for n in list(nt.nodes):
                if n.type not in ('TEX_IMAGE',): nt.nodes.remove(n)
            out = nt.nodes.new('ShaderNodeOutputMaterial'); b = nt.nodes.new('ShaderNodeBsdfPrincipled'); b.inputs['Roughness'].default_value = .75
            nt.links.new(b.outputs[0], out.inputs[0])
            if img: img.interpolation = 'Closest'; nt.links.new(img.outputs['Color'], b.inputs['Base Color'])
            elif col: b.inputs['Base Color'].default_value = col
            # màu đỉnh (bộ nature/furniture dùng vertex color)
            if not img and col is None and o.type == 'MESH' and o.data.color_attributes:
                a = nt.nodes.new('ShaderNodeVertexColor'); a.layer_name = o.data.color_attributes[0].name; nt.links.new(a.outputs['Color'], b.inputs['Base Color'])
def load_src(name):
    if name in SRC: return SRC[name]
    k, f = name.split('/'); p = os.path.join(ASSETS, k, f + '.glb')
    before = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=p)
    new = [o for o in bpy.data.objects if o not in before]
    for o in new:
        for c in list(o.users_collection): c.objects.unlink(o)
        HID.objects.link(o)
    fix_mats(new); roots = [o for o in new if o.parent is None]; SRC[name] = roots; return roots
def dup_tree(o, parent):
    n = o.copy(); COL.objects.link(n); n.parent = parent
    if parent is not None: n.matrix_parent_inverse = o.matrix_parent_inverse.copy()
    for c in o.children: dup_tree(c, n)
    return n
SC_ = {'ch': .65, 'city': 6, 'nat': 4, 'pir': .75, 'fur': 2.1}
def put(name, x, z, ry=0, s=None, parent=None, y=0, hue=None):
    roots = load_src(name); k = name.split('/')[0]; g = empty('g', B(x, z, y), parent); g.rotation_euler = (0, 0, ry); g.scale = [s or SC_[k]] * 3
    for r in roots: dup_tree(r, g)
    return g
SETX = {'pho': 0, 'cho': 400, 'phong': 800}
LAMPS = []; STREET = []
HOUSES = 'abcdefghijklmnopqrstu'
def build_pho():
    ox = SETX['pho']; g = empty('pho', B(ox, 0))
    plane(300, 300, procmat('grass', 'grass'), 0, 0, -40, g)
    plane(7, 200, procmat('asphalt', 'asphalt'), 0, .02, -40, g)
    wm = mat('#f4f1e6', .6)
    for z in range(-138, 60, 8): box(.18, .01, 2.4, wm, 0, .035, z / 1.0 * .5 * 2 if False else z, g)
    for sx in (-1, 1):
        plane(3, 200, procmat('tile', 'tile'), sx * 5, .16, -40, g); box(3, .16, 200, mat('#b8b1a2', .9), sx * 5, .07, -40, g)
        box(.25, .2, 200, mat('#a9a292', .85), sx * 3.55, .1, -40, g, bev=.03)
    hi = 0
    for sx in (-1, 1):
        z = 18
        while z > -110:
            hn = HOUSES[(hi * 7 + (3 if sx > 0 else 0)) % 21]; hi += 1
            put('city/building-type-' + hn, sx * 13.5, z, -math.pi / 2 if sx > 0 else math.pi / 2, 6.2, g)
            for kk in range(2): put('city/path-long', sx * (8.1 + kk * 2.4), z, math.pi / 2, 6, g)
            for dz in (-4.2, 4.2): put('city/fence-1x3', sx * 7.2, z + dz * .72, math.pi / 2, 5, g)
            put('city/planter', sx * 7.0, z + 1.6, 0, 5, g); put('city/planter', sx * 7.0, z - 1.6, 0, 5, g)
            if hi % 2: put('nat/tree_oak' if hi % 4 == 1 else 'nat/tree_default', sx * 7.6, z - 5.2, hi, 3.6, g)
            else: put('nat/plant_bushLarge', sx * 7.4, z - 5, hi, 3.5, g)
            z -= 10.5
    pole = mat('#3b3f47', .5, .6)
    for z in range(21, -100, -14):
        for sx in (-1, 1):
            cyl(.07, 4.4, pole, sx * 6.45, 2.2, z, g); box(1.1, .1, .14, pole, sx * 5.95, 4.4, z, g, bev=.02)
            box(.45, .14, .3, mat('#fff7d6', .3, emit='#ffd27a', ew=0.5, name='lampbulb'), sx * 5.5, 4.33, z, g, bev=.03)
            if -50 < z < 25:
                pd = bpy.data.lights.new('st', 'POINT'); pd.energy = 0; pd.color = (1, .78, .45); pd.shadow_soft_size = .3; po = bpy.data.objects.new('st', pd); obj_link(po, g); po.location = B(sx * 5.5, z, 4.0); STREET.append(pd)
    rnd = random.Random(40)
    for i in range(26):
        x = (rnd.random() - .5) * 160; z = -115 - rnd.random() * 40; put('nat/tree_pineTallA' if rnd.random() < .5 else 'nat/tree_default', x, z, rnd.random() * 6, 5 + rnd.random() * 3, g)
def stripe_mat(c1, c2):
    key = 'st' + c1
    if key in MATS: return MATS[key]
    m = bpy.data.materials.new(key); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; L = nt.links
    tc = nt.nodes.new('ShaderNodeTexCoord'); w = nt.nodes.new('ShaderNodeTexWave'); w.wave_type = 'BANDS'; w.bands_direction = 'X'; w.inputs['Scale'].default_value = 3.5
    try: w.wave_profile = 'SAW'
    except Exception: pass
    L.new(tc.outputs['Object'], w.inputs['Vector']); mt = nt.nodes.new('ShaderNodeMath'); mt.operation = 'GREATER_THAN'; mt.inputs[1].default_value = .5; L.new(w.outputs['Fac'], mt.inputs[0])
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'
    def rgb(c): c = hx(c); return (*[(int(c[i:i + 2], 16) / 255) ** 2.2 for i in (0, 2, 4)], 1)
    mx.inputs['A'].default_value = rgb(c1); mx.inputs['B'].default_value = rgb(c2); L.new(mt.outputs[0], mx.inputs['Factor']); L.new(mx.outputs['Result'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .85
    MATS[key] = m; return m
def build_cho():
    ox = SETX['cho']; g = empty('cho', B(ox, 0))
    plane(200, 200, procmat('stone', 'stone'), 0, 0, 0, g)
    for i in range(-4, 5): put('city/building-type-' + HOUSES[(i + 10) * 3 % 21], i * 9, -16, 0, 6.2, g)
    for i in range(-5, 6, 2): put('nat/tree_oak', i * 4.6, -9.5, i, 3.4, g)
    wood, wood2, pole = mat('#9b6b3e', .7), mat('#7a5230', .7), mat('#e9e2d2', .6)
    fruit = ['#3fa34d', '#e94b3c', '#f6c431', '#8a4fbf', '#f08a24']
    for (x, z, col) in [(0, 0, '#e8463c'), (-8, 1.5, '#2f7de1'), (8, 1.5, '#f2a516'), (-15, 3, '#2fb37a'), (15, 3, '#e8463c')]:
        box(3.6, .12, 1.6, wood, x, .95, z + .6, g, bev=.02)
        for dx in (-1.6, 1.6):
            for dz in (-.1, 1.3): box(.12, .95, .12, wood2, x + dx, .47, z + dz, g)
        for dx in (-1.9, 1.9):
            for dz in (-.4, 1.9): cyl(.05, 2.6, pole, x + dx, 1.3, z + dz, g, 12)
        aw = box(4.2, .08, 2.8, stripe_mat(col, '#fbf6ea'), x, 2.65, z + .75, g, bev=.02, rot=(.12, 0, 0))
        box(4.2, .4, .05, stripe_mat(col, '#fbf6ea'), x, 2.38, z + 2.1, g)
        r = random.Random(int(x * 7 + 11))
        for bb in range(4):
            bx = x - 1.3 + bb * .87; box(.7, .18, .6, mat('#c89b5c', .9), bx, 1.1, z + .6, g, bev=.03); fm = mat(fruit[int(r.random() * 5)], .45)
            for q in range(6):
                o = cyl(.11, .2, fm, bx - .22 + (q % 3) * .22, 1.27 + (q // 3) * .1, z + .5 + (q // 3) * .18, g, 12); 
                bpy.ops.object.select_all(action='DESELECT') if False else None
        put('pir/crate', x - 2.6, z + .2, .3, .75, g); put('pir/barrel', x + 2.6, z, 0, .6, g)
    for (x, z) in [(-3.2, 3.6), (3.4, 4.2), (-11, 5), (11.5, 5.5)]: put('pir/crate', x, z, x, .7, g)
    put('fur/pottedPlant', -2.6, -2, 0, 2.4, g)
def build_phong():
    ox = SETX['phong']; g = empty('phong', B(ox, 0)); F = 2.1
    if 'wood' not in MATS:
        m = bpy.data.materials.new('wood'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
        tc = nt.nodes.new('ShaderNodeTexCoord'); br = nt.nodes.new('ShaderNodeTexBrick'); br.inputs['Scale'].default_value = 1.3; br.offset = .5
        br.inputs['Color1'].default_value = (.36, .18, .07, 1); br.inputs['Color2'].default_value = (.45, .24, .10, 1); br.inputs['Mortar'].default_value = (.18, .08, .03, 1); br.inputs['Mortar Size'].default_value = .004
        br.inputs['Brick Width'].default_value = 1.6; br.inputs['Row Height'].default_value = .2
        nt.links.new(tc.outputs['Object'], br.inputs['Vector']); nt.links.new(br.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .45; MATS['wood'] = m
    plane(10, 9, MATS['wood'], 0, 0, 0, g)
    wall = stripe_mat('#f3d27c', '#f7dd98')
    box(10, 4, .2, wall, 0, 2, -4.1, g); box(.2, 4, 9, wall, -5, 2, 0, g); box(.2, 4, 9, wall, 5, 2, 0, g)
    trim = mat('#8a5a3a', .6)
    box(10, .5, .25, trim, 0, .25, -3.95, g); box(.25, .5, 9, trim, -4.87, .25, 0, g); box(.25, .5, 9, trim, 4.87, .25, 0, g)
    box(10, .2, 9, mat('#fff6e6', .9), 0, 4.1, 0, g)
    box(2.6, 1.7, .05, mat('#9fd8ff', .2, emit='#cfeeff', ew=2.5), 1.6, 2.2, -4.0, g)
    fr = mat('#fbf7ef', .5)
    for (w, h, x, y) in [(2.8, .12, 1.6, 3.1), (2.8, .12, 1.6, 1.3), (.12, 1.9, .25, 2.2), (.12, 1.9, 2.95, 2.2), (.08, 1.7, 1.6, 2.2), (2.6, .08, 1.6, 2.2)]: box(w, h, .12, fr, x, y, -3.95, g, bev=.01)
    cur = mat('#d9453b', .9)
    for sx in (-1, 1): box(.7, 2.4, .12, cur, 1.6 + sx * 1.65, 2.05, -3.86, g, bev=.04)
    cyl(.05, 3.6, mat('#6b4a2e', .5), 1.6, 3.3, -3.85, g, 12).rotation_euler = (0, math.pi / 2, 0)
    box(1.25, .95, .06, mat('#5d3b22', .5), -2.4, 2.5, -3.97, g, bev=.02); box(1.1, .8, .02, mat('#7cc4ef', .6), -2.4, 2.5, -3.93, g)
    put('fur/rugRectangle', -1.65, 1.9, 0, F, g); put('fur/loungeSofa', -2.63, -2.25, 0, F, g); put('fur/tableCoffee', -.15, .3, 0, F, g)
    put('fur/cabinetTelevision', 4.6, -1.7, -math.pi / 2, F, g); put('fur/televisionModern', 4.3, -.85, -math.pi / 2, F, g, y=.65)
    put('fur/bookcaseOpen', -4.85, -2.2, math.pi / 2, F, g)
    for i in range(3): put('fur/books', -4.75, -1.95 + i * .25, math.pi / 2, F, g, y=.62 + i * .55)
    put('fur/pottedPlant', -4.3, -3.4, 0, F, g); put('fur/pottedPlant', 3.7, -3.4, 1, F, g); put('fur/lampSquareFloor', 3.0, -3.6, 0, F, g); put('fur/loungeChair', 2.6, 1.0, -math.pi / 2, F, g)
    box(.9, .25, .9, mat('#fff3d6', .3, emit='#ffd58a', ew=3), 0, 3.9, -.5, g)
    ld = bpy.data.lights.new('room', 'AREA'); ld.energy = 650; ld.size = 4; ld.color = (1, .9, .75); lo = bpy.data.objects.new('room', ld); obj_link(lo); lo.location = B(ox, -.5, 3.85)
    LAMPS.append((ld, 650, 900))
# ================= nhân vật kiểu khối bo tròn (tự dựng)
CLOTH = {  # áo, quần, giày, da
  'man1': ('#d8473b', '#3c5a99', '#2b2b2b', '#f1c48e'), 'c': ('#37a35a', '#4b4b55', '#222', '#e8b98a'), 'f': ('#8b4fc9', '#33334a', '#3a2a20', '#9c6a44'),
  'j': ('#2b4c8c', '#22304f', '#111', '#f0c49a'), 'm': ('#3fa36b', '#5b4636', '#2b2b2b', '#c99066'), 'r': ('#e0e0e0', '#6b6b74', '#333', '#f2cfa6'),
  'tu': ('#7fb4d9', '#3e3e52', '#4a3828', '#e9bd94'), 'buy1': ('#8a5a3a', '#2f2f3a', '#1d1d1d', '#e2b27f'), 'huong': ('#2bb3a0', '#2bb3a0', '#c0392b', '#f3cfa8'),
  'bay': ('#c8362f', '#2a3f6b', '#1d1d1d', '#e0aa78'), 'bin': ('#f2b632', '#2f6fd6', '#dd3333', '#f1c48e'), 'mom': ('#e46aa0', '#4a3a6a', '#2b2b2b', '#f1c9a0'),
  'bo': ('#2f6fd6', '#5a4a3a', '#2b2b2b', '#c9905f'), 'ong': ('#2b2b33', '#1c1c22', '#111111', '#f0c8a0'), 'giao': ('#f4f1e8', '#3f5fa8', '#7a2a2a', '#f3cfa8'),
  'phuc': ('#3fb36b', '#6b4a2e', '#222222', '#e2b07a'), 'kid1': ('#ff8a3d', '#3c5a99', '#222222', '#f1c48e'), 'kid2': ('#9b59d0', '#2f2f3a', '#222222', '#c99066'),
  'buy2': ('#e0a030', '#4b4b55', '#222222', '#d9a272')}
HAIR = {}
class Char: pass
def make_char(cid, c):
    DK = cid.startswith('bong')  # cái bóng (tập 6): toàn thân đen, chỉ còn mắt
    sh, pa, shoe, skin = ('#121217', '#121217', '#0c0c10', '#18181f') if DK else CLOTH.get(cid, ('#5b8ad6', '#333', '#222', '#f1c48e'))
    H = 1.75 * (c.get('s', .65) / .65); k = H / 5.2; hs = c.get('head', 1.15)
    root = empty('ch_' + cid); hips = empty('hips', (0, 0, 2 * k), root)
    mS, mP, mSh, mK = mat(sh, .7), mat(pa, .8), mat(shoe, .6), mat(skin, .55)
    torso = empty('torso', (0, 0, 0), hips)
    box(2 * k, 2 * k, 1 * k, mS, 0, 1 * k, 0, torso, bev=.12 * k)  # three coords relative: x,y(up),z
    if not DK:
        box(2.04 * k, .22 * k, 1.04 * k, mat('#3a2a1e', .6), 0, .05 * k, 0, torso, bev=.05 * k)  # thắt lưng
        box(.6 * k, .14 * k, .06 * k, mat('#d9c27a', .3, .8), 0, .05 * k, .53 * k, torso, bev=.02 * k)
    if cid in ('huong', 'mom'): box(2.1 * k, .9 * k, 1.1 * k, mS, 0, -.35 * k, 0, torso, bev=.15 * k)  # váy
    neck = empty('neck', (0, 0, 2 * k), torso); head = empty('head', (0, 0, 0), neck)
    hw = 1.3 * k * hs; hh = 1.2 * k * hs; hd = 1.2 * k * hs
    box(hw, hh, hd, mK, 0, hh / 2 + .05 * k, 0, head, bev=.2 * k * hs)
    # mặt: tấm phẳng có ảnh trong suốt
    fm = bpy.data.materials.new('face_' + cid); fm.use_nodes = True; nt = fm.node_tree; bsdf = nt.nodes['Principled BSDF']
    tx = nt.nodes.new('ShaderNodeTexImage'); tx.interpolation = 'Linear'; nt.links.new(tx.outputs['Color'], bsdf.inputs['Base Color']); nt.links.new(tx.outputs['Alpha'], bsdf.inputs['Alpha']); bsdf.inputs['Roughness'].default_value = .5
    try: fm.blend_method = 'BLEND'
    except Exception: pass
    fp = plane(hw * .92, hh * .92, fm, 0, hh / 2 + .05 * k, 0, head); fp.rotation_euler = (math.pi / 2, 0, 0); fp.location = (0, -(hd / 2 + .004), hh / 2 + .05 * k)
    arms = {}
    for side, sx in (('L', 1), ('R', -1)):
        a = empty('arm' + side, (sx * 1.5 * k, 0, 1.85 * k), torso)
        box(.95 * k, 1.15 * k, 1 * k, mS, 0, -.5 * k, 0, a, bev=.12 * k); box(.9 * k, .95 * k, .92 * k, mK, 0, -1.45 * k, 0, a, bev=.14 * k); arms[side] = a
    legs = {}
    for side, sx in (('L', 1), ('R', -1)):
        l = empty('leg' + side, (sx * .5 * k, 0, 0), hips)
        box(.96 * k, 1.7 * k, 1 * k, mP, 0, -.85 * k, 0, l, bev=.1 * k); box(1.0 * k, .38 * k, 1.15 * k, mSh, 0, -1.8 * k, .06 * k, l, bev=.1 * k); legs[side] = l
    hc = c.get('hc', '#2a1f1a'); hm = mat(hc, .55); hr = c.get('hair', 'short'); top = hh + .05 * k
    def hb(w, h, d, x, y, z, rx=0, ry=0, rz=0, m=hm): return box(w * k * hs, h * k * hs, d * k * hs, m, x * k * hs, y * k * hs, z * k * hs, head, bev=.1 * k * hs, rot=(rx, ry, rz))
    T = top / (k * hs)
    if hr in ('short', 'spiky', 'long', 'bun', 'curly', 'side'):
        hb(1.42, .36, 1.32, 0, T - .05, -.02); hb(1.4, .8, .22, 0, T - .5, -.62); hb(.2, .55, 1.25, .66, T - .3, -.04); hb(.2, .55, 1.25, -.66, T - .3, -.04); hb(1.38, .22, .2, 0, T - .14, .6)
    if hr == 'spiky':
        rr = random.Random(7)
        for i in range(9): hb(.38, .5 + rr.random() * .25, .38, -.45 + (i % 3) * .45, T + .2, -.45 + (i // 3) * .45, (rr.random() - .5) * .7 - .25, 0, (rr.random() - .5) * .7)
        hb(1.1, .28, .3, 0, T - .02, .66, .5)
    if hr == 'side': hb(1.0, .34, .34, -.18, T - .04, .66, .25, 0, .15)
    if hr == 'long':
        hb(1.42, 1.5, .26, 0, T - .9, -.66)
        for sx in (-1, 1): hb(.24, 1.3, .5, sx * .68, T - .75, -.4)
    if hr == 'bun': hb(.66, .66, .66, 0, T + .25, -.5, .3, .4)
    if hr == 'curly':
        rr = random.Random(11)
        for i in range(16): a_ = i / 16 * math.tau; hb(.46, .46, .46, math.cos(a_) * .55, T + rr.random() * .2, math.sin(a_) * .55 - .08, rr.random(), rr.random(), rr.random())
    if hr == 'gray':
        gm = mat(c.get('hc', '#dcdcdf'), .6)
        for sx in (-1, 1): hb(.34, .62, 1.05, sx * .68, T - .6, -.06, 0, 0, sx * .15, m=gm); hb(.4, .4, .4, sx * .68, T - .25, .24, .3, .3, .3, m=gm)
        hb(1.4, .6, .3, 0, T - .65, -.65, m=gm); hb(.9, .2, .9, 0, T - .02, -.12, m=gm)
    for acc in c.get('acc', []):
        if acc == 'non':
            o = cyl(1.4 * k * hs, .75 * k * hs, mat('#e3c97c', .85), 0, T * k * hs + .3 * k * hs, 0, head, 32, r2=.02); 
        if acc == 'glasses':
            gm = mat('#3b2a20', .4)
            for sx in (-1, 1):
                bpy.ops.mesh.primitive_torus_add(major_radius=.27 * k * hs, minor_radius=.05 * k * hs) if False else None
                o = cyl(.27 * k * hs, .05 * k * hs, gm, sx * .33 * k * hs, hh * .58, .62 * k * hs, head, 20); o.rotation_euler = (math.pi / 2, 0, 0)
                o2 = cyl(.21 * k * hs, .06 * k * hs, mat('#cfe8ff', .05, .0), sx * .33 * k * hs, hh * .58, .625 * k * hs, head, 20); o2.rotation_euler = (math.pi / 2, 0, 0)
            hb(.2, .06, .06, 0, hh / (k * hs) * .6, .64, m=gm)
        if acc == 'cap':
            cm = mat(c.get('kc', '#2f6fd6'), .7); hb(1.45, .42, 1.36, 0, T + .05, 0, m=cm); hb(1.25, .1, .7, 0, T - .1, .9, -.1, m=cm)
        if acc == 'mustache': hb(.7, .16, .08, 0, .42, .63)
    ch = Char(); ch.root, ch.hips, ch.torso, ch.neck, ch.head, ch.arm, ch.leg, ch.k, ch.face, ch.c, ch.id = root, hips, torso, neck, head, arms, legs, k, tx, c, cid
    ch.off = c.get('off', 0); ch.H = H; return ch
FACEIMG = {}
def faceimg(ex, bl):
    key = ex + ('_b' if bl else '')
    if key not in FACEIMG:
        p = os.path.join(FACES, key + '.png')
        if not os.path.exists(p): p = os.path.join(FACES, 'normal.png')
        FACEIMG[key] = bpy.data.images.load(p)
    return FACEIMG[key]
# vịt
def build_duck():
    g = empty('duck'); w, o = mat('#fbfbf6', .6), mat('#f59f1b', .5)
    box(.5, .36, .7, w, 0, .42, 0, g, bev=.06); nk = empty('neck', B(0, .25, .55), g); box(.26, .34, .26, w, 0, .17, 0, nk, bev=.05); box(.3, .28, .32, w, 0, .42, .04, nk, bev=.06)
    box(.2, .07, .2, o, 0, .38, .25, nk, bev=.02); box(.05, .07, .02, mat('#111', .3), .1, .48, .2, nk); box(.05, .07, .02, mat('#111', .3), -.1, .48, .2, nk)
    lL = empty('lL', B(.12, 0, .26), g); box(.08, .26, .08, o, 0, -.13, 0, lL); lR = empty('lR', B(-.12, 0, .26), g); box(.08, .26, .08, o, 0, -.13, 0, lR)
    box(.3, .12, .3, w, 0, .5, -.38, g, rot=(-.5, 0, 0)); return {'root': g, 'neck': nk, 'lL': lL, 'lR': lR}
# ================= quỹ đạo (port run2.js)
def linpos(p, t):
    if t <= p[0][0]: return p[0][1], p[0][2]
    if t >= p[-1][0]: return p[-1][1], p[-1][2]
    for a, b in zip(p, p[1:]):
        if t < b[0]: kk = (t - a[0]) / (b[0] - a[0]); return lerp(a[1], b[1], kk), lerp(a[2], b[2], kk)
def pos(p, t):
    x = z = 0; N = 9; Wd = .45
    for i in range(N): q = linpos(p, t - Wd / 2 + Wd * i / (N - 1)); x += q[0]; z += q[1]
    return x / N, z / N
def speed(p, t):
    a, b = pos(p, t - .04), pos(p, t + .04); return math.hypot(b[0] - a[0], b[1] - a[1]) / .08, math.atan2(b[0] - a[0], b[1] - a[1])
def dist(p, t):
    t0 = p[0][0] - .3; d = 0; prev = pos(p, t0); u = t0 + 1 / 30
    while u <= t + 1e-6: q = pos(p, u); d += math.hypot(q[0] - prev[0], q[1] - prev[1]); prev = q; u += 1 / 30
    return d
def angl(a, b, kk): d = ((b - a + math.pi) % math.tau) - math.pi; return a + d * kk
def shot_at(t):
    s = SPEC['shots'][0]
    for x in SPEC['shots']:
        if t >= x['t0']: s = x
    return s
def cam_at(sh, t):
    c = sh['cam']; kk = ease((t - sh['t0']) / (sh['t1'] - sh['t0'])); ox = SETX[sh['set']]
    p = [lerp(c[0][i], c[2][i], kk) for i in range(3)]; q = [lerp(c[1][i], c[3][i], kk) for i in range(3)]
    hs = 0 if sh.get('still') else .025; p[0] += math.sin(t * .9) * hs + ox; p[1] += math.sin(t * 1.3 + 1) * hs; q[0] += ox + math.sin(t * .7) * hs * .5
    return p, q
def chpos(sh, cid, t):
    d = sh['ch'].get(cid); return pos(d['p'], t) if d else None
def face_yaw(sh, d, t, me):
    f = d.get('face')
    for ft, fv in d.get('faces', []):
        if t >= ft: f = fv
    if f is None: return None
    if isinstance(f, (int, float)): return math.radians(f)
    if f == 'cam': c = cam_at(sh, t)[0]; q = (c[0] - SETX[sh['set']], c[2])
    elif isinstance(f, str): q = chpos(sh, f, t)
    else: q = f
    if not q: return None
    return math.atan2(q[0] - me[0], q[1] - me[1])
def raw_yaw(sh, d, t):
    me = pos(d['p'], t); v, mv = speed(d['p'], t); fy = face_yaw(sh, d, t, me); kk = smooth((v - .15) / .5)
    return mv if fy is None else angl(fy, mv, kk)
def yaw_at(sh, d, t):
    sx = sy = 0
    for i in range(7): a = raw_yaw(sh, d, t - .32 * i / 6); w = 1 - i / 8; sx += math.sin(a) * w; sy += math.cos(a) * w
    return math.atan2(sx, sy)
AUTO_EX = {'sneeze': 'sneeze', 'laugh': 'laugh', 'shock': 'shock', 'crossarms': 'angry', 'hipsangry': 'angry', 'shy': 'shy', 'wave': 'smile', 'talk': 'talk', 'point': 'smug', 'emote-yes': 'smile', 'emote-no': 'angry'}
def pose_act(name, lt, P, base):
    """P: dict khớp -> giá trị cộng thêm. swing: vung trước (+), raise: dang ra (+), pitch: cúi (+), yaw: quay trái (+)"""
    dy = 0
    if name == 'sneeze':
        kk = lt % (base or 1.1); inh = smooth(kk / .5) * (1 if kk < .58 else 0); ach = (max(0, 1 - (kk - .58) / .45) * smooth((kk - .5) / .08)) if kk >= .5 else 0
        P['hp'] += -.5 * inh + .7 * ach; P['tp'] += -.15 * inh + .45 * ach; P['aRs'] += 1.6 * inh + .4 * ach; P['aRr'] += -.35 * inh; P['aLs'] += .3 * inh + .6 * ach; dy = .03 * inh
    elif name == 'crossarms': P['aLs'] += .95; P['aRs'] += 1.05; P['aLr'] += -.62; P['aRr'] += -.55; P['hp'] += -.12; P['tp'] += -.05
    elif name == 'wave': P['aRr'] += 2.6 + math.sin(lt * 9) * .35; P['hr'] += math.sin(lt * 4.5) * .06
    elif name == 'talk': P['aRs'] += .55 + max(0, math.sin(lt * 5.2)) * .45; P['aRr'] += .2; P['aLs'] += .25 + max(0, math.sin(lt * 4.1 + 1)) * .3; P['hp'] += math.sin(lt * 7) * .07; P['hy'] += math.sin(lt * 2.3) * .12
    elif name == 'laugh': b = abs(math.sin(lt * 11)); P['tp'] += -.15 - b * .1; P['hp'] += -.35; P['aLs'] += .6; P['aRs'] += .6; P['aLr'] += -.35; P['aRr'] += -.35; dy = b * .04
    elif name == 'shock': kk = smooth(lt / .18); P['aLr'] += 2.3 * kk; P['aRr'] += 2.3 * kk; P['hp'] += -.3 * kk; P['tp'] += -.2 * kk; dy = max(0, math.sin(min(lt, .3) / .3 * math.pi)) * .12
    elif name == 'point': P['aRs'] += 1.55; P['hy'] += .1
    elif name == 'shy': P['aLs'] += .4; P['aRs'] += .4; P['aLr'] += -.5; P['aRr'] += -.5; P['hp'] += .35; P['tp'] += .1
    elif name == 'hipsangry': P['aLr'] += .9; P['aRr'] += .9; P['aLs'] += -.35; P['aRs'] += -.35; P['hp'] += -.1
    elif name == 'emote-yes': P['hp'] += math.sin(lt * 9) * .32
    elif name == 'emote-no': P['hy'] += math.sin(lt * 9) * .5
    elif name == 'sit': P['lLs'] += 1.57; P['lRs'] += 1.57; P['aLs'] += .3; P['aRs'] += .3; dy = -.42
    elif name == 'pick-up': kk = math.sin(clamp(lt / 1.2, 0, 1) * math.pi); P['tp'] += 1.0 * kk; P['aRs'] += 1.2 * kk; P['aLs'] += 1.0 * kk
    return dy
KEYS = ['hp', 'hy', 'hr', 'tp', 'ty', 'aLs', 'aLr', 'aRs', 'aRr', 'lLs', 'lRs', 'lLr', 'lRr']
def eval_char(sh, ch, t):
    d = sh['ch'].get(ch.id)
    if not d: ch.root.hide_render = True; [setattr(o, 'hide_render', True) for o in ch.root.children_recursive]; return None
    ch.root.hide_render = False; [setattr(o, 'hide_render', False) for o in ch.root.children_recursive]
    ox = SETX[sh['set']]; x, z = pos(d['p'], t); v, _ = speed(d['p'], t); yaw = yaw_at(sh, d, t)
    act, aw, alt = None, 0, 0
    for it in d.get('acts', []):
        t0, t1, name = it[0], it[1], it[2]; rate = it[3] if len(it) > 3 else 1; base = it[4] if len(it) > 4 else None
        if t < t0 - .01 or t > t1 + .22: continue
        w = min(smooth((t - t0 + .01) / .22), 1 - smooth((t - t1) / .22))
        if w > aw: act, aw, alt = (name, base), w, (t - t0) * rate
    ww = smooth((v - .15) / .6); ph = dist(d['p'], t) / (1.25 * ch.H / 1.75) * math.tau
    P = {kk: 0.0 for kk in KEYS}
    # thở + đi
    br = math.sin(t * 2.2 + ch.off * 3); P['tp'] += br * .015; P['aLr'] += .06; P['aRr'] += .06
    s = math.sin(ph); P['lLs'] += .6 * s * ww; P['lRs'] += -.6 * s * ww; P['aLs'] += -.5 * s * ww; P['aRs'] += .5 * s * ww; P['tp'] += .05 * ww; P['ty'] += .08 * s * ww
    dy = abs(math.cos(ph)) * .035 * ww
    if act:
        Q = {kk: 0.0 for kk in KEYS}; ady = pose_act(act[0], alt, Q, act[1])
        for kk in KEYS: P[kk] = P[kk] * (1 - aw * (.6 if kk[0] in 'al' and act[0] not in ('sneeze',) else 0)) + Q[kk] * aw
        dy = dy * (1 - aw) + ady * aw
    lk = d.get('look')
    for lt0, lv in d.get('looks', []):
        if t >= lt0: lk = lv
    if lk:
        if lk == 'cam': c = cam_at(sh, t)[0]; q = (c[0] - ox, c[2])
        elif isinstance(lk, str): q = chpos(sh, lk, t)
        else: q = lk
        if q: rel = math.atan2(q[0] - x, q[1] - z) - yaw; rel = math.atan2(math.sin(rel), math.cos(rel)); P['hy'] += clamp(rel, -.62, .62); P['ty'] += clamp(rel, -1.0, 1.0) * .3
    ch.root.location = B(ox + x, z, dy * ch.H / 1.75); ch.root.rotation_euler = (0, 0, yaw)
    ch.torso.rotation_euler = (P['tp'], 0, P['ty']); ch.head.rotation_euler = (P['hp'], P['hr'], P['hy'])
    ch.arm['L'].rotation_euler = (-P['aLs'], -P['aLr'], 0); ch.arm['R'].rotation_euler = (-P['aRs'], P['aRr'], 0)
    ch.leg['L'].rotation_euler = (-P['lLs'], -P['lLr'], 0); ch.leg['R'].rotation_euler = (-P['lRs'], P['lRr'], 0)
    ex = d.get('ex')
    for et, ev in d.get('exs', []):
        if t >= et: ex = ev
    if act and aw > .5 and act[0] in AUTO_EX: ex = AUTO_EX[act[0]]
    ex = ex or ch.c.get('ex', 'normal'); bl = ((t + ch.off * 2.3) % 3.4) < .11; ch.face.image = faceimg(ex, bl)
    return True
def eval_duck(sh, t):
    d = sh.get('duck'); g = DUCK['root']; hide = not d
    for o in [g] + list(g.children_recursive): o.hide_render = hide
    if not d: return
    ox = SETX[sh['set']]; x, z = pos(d['p'], t); v, mv = speed(d['p'], t)
    g.location = B(ox + x, z); g.rotation_euler = (0, math.sin(t * 14) * .1 * min(1, v * 2), mv if v > .1 else math.radians(d.get('face', 0)))
    w = min(1, v * 2); DUCK['lL'].rotation_euler = (math.sin(t * 14) * .6 * w, 0, 0); DUCK['lR'].rotation_euler = (-math.sin(t * 14) * .6 * w, 0, 0)
    bw = max(0, math.sin((t - d['bow']) * 5)) * .8 if d.get('bow') and t > d['bow'] else 0; DUCK['neck'].rotation_euler = (math.sin(t * 7) * .15 * w + bw, 0, 0)
# ================= dựng
US = set(s['set'] for s in SPEC['shots'])
if 'pho' in US: build_pho()
if 'cho' in US: build_cho()
if 'phong' in US: build_phong()
CH = {cid: make_char(cid, c) for cid, c in SPEC['cast'].items()}
DUCK = build_duck()
world = bpy.data.worlds.new('w'); sc.world = world; world.use_nodes = True; wn = world.node_tree
sky = wn.nodes.new('ShaderNodeTexSky')
try: sky.sky_type = 'NISHITA'; sky.sun_elevation = math.radians(38); sky.sun_rotation = math.radians(-35); sky.altitude = 0; sky.air_density = 1.2; sky.dust_density = 1.5
except Exception as e: print('sky', e)
bgn = wn.nodes['Background']; bgn.inputs['Strength'].default_value = .3; wn.links.new(sky.outputs['Color'], bgn.inputs['Color'])
sund = bpy.data.lights.new('sun', 'SUN'); sund.energy = 2.6; sund.angle = math.radians(3); sund.color = (1, .95, .86)
sun = bpy.data.objects.new('sun', sund); obj_link(sun); sun.rotation_euler = (math.radians(50), 0, math.radians(-35))
camd = bpy.data.cameras.new('cam'); camo = bpy.data.objects.new('cam', camd); obj_link(camo); sc.camera = camo
camd.sensor_fit = 'VERTICAL'; camd.clip_start = .1; camd.clip_end = 400; camd.dof.use_dof = True
LIGHTS = {'day': (38, -35, .3, 2.6, (1, .95, .86), 0, -0.9), 'eve': (7, -60, .35, 2.2, (1, .62, .35), 0, -0.6), 'night': (-8, -35, .02, .25, (.55, .65, 1), 1, 0.4),
          'room': (38, -35, .3, 2.0, (1, .95, .86), 0, -0.6), 'roomnight': (-8, -35, .02, .15, (.55, .65, 1), 1, 0.3)}
CUR_L = [None]
def set_light(sh):
    ln = sh.get('light') or ('room' if sh['set'] == 'phong' else 'day')
    if CUR_L[0] == ln: return
    CUR_L[0] = ln; el, rot, sk, se, sc_, lamps, ex = LIGHTS.get(ln, LIGHTS['day'])
    try: sky.sun_elevation = math.radians(max(el, 1)); sky.sun_rotation = math.radians(rot)
    except Exception: pass
    bgn.inputs['Strength'].default_value = sk if el > 0 else .015; sund.energy = se; sund.color = sc_; sun.rotation_euler = (math.radians(90 - max(el, 12)), 0, math.radians(rot)); sc.view_settings.exposure = ex
    for pd in STREET: pd.energy = 450 if lamps else 0
    if 'lampbulb' in MATS: MATS['lampbulb'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 25 if lamps else .5
    for ld, e0, e1 in LAMPS: ld.energy = e1 if lamps else e0
def set_cam(sh, t):
    set_light(sh)
    p, q = cam_at(sh, t); P_, Q_ = B(p[0], p[2], p[1]), B(q[0], q[2], q[1]); camo.location = P_
    dv = Q_ - P_; camo.rotation_euler = dv.to_track_quat('-Z', 'Y').to_euler()
    camd.angle_y = math.radians(sh.get('fov', 50)); fd = dv.length; camd.dof.focus_distance = sh.get('focus', fd)
    camd.dof.aperture_fstop = 1.6 if fd < 6 else 2.8 if fd < 12 else 6
def frame(t, path):
    sh = shot_at(t); set_cam(sh, t)
    for ch in CH.values(): eval_char(sh, ch, t)
    eval_duck(sh, t); bpy.context.view_layer.update()
    heads = {}
    for cid, ch in CH.items():
        if ch.root.hide_render: continue
        hp = ch.head.matrix_world @ Vector((0, 0, ch.k * 1.6)); v = world_to_camera_view(sc, camo, hp)
        heads[cid] = [round(v.x * RW, 1), round((1 - v.y) * RH, 1), v.z > 0]
    sc.render.filepath = path; bpy.ops.render.render(write_still=True); return heads
META = {}
if STILLS:
    for t in STILLS: META[f'{t:.2f}'] = frame(t, os.path.join(OUT, f's_{t:06.2f}.png'))
else:
    for f in range(F0, F1, STEP):
        pth = os.path.join(OUT, f'f_{f:05d}.png')
        if os.path.exists(pth): continue
        META[str(f)] = frame(f / FPS, pth)
json.dump(META, open(os.path.join(OUT, f'meta_{F0}.json'), 'w'))
print('xong', len(META))
