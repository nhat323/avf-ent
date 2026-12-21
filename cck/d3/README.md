# CCK kiểu 2D + cảnh 3D (từ 22/12/2026)

Nhân vật rối nước 2D giữ nguyên (`cck/editor/ve.py`, không sửa), bối cảnh dựng 3D bằng Blender bpy (Workbench) với hàm khối của `mv3d.core`
(kho công khai nhu61684-hub/avf-kechuyen, thư mục `mv3d/`). Máy 2D `cck/editor/cck.py` là đường lùi, chỉ được import.

## Tệp
- `sets3d.py` – bối cảnh 3D noir: ql61c (quốc lộ đêm/sáng; opts car chay/dung/khung/none, tape, marks), cau_ct (cầu dây văng; tod ngay/dusk/dem),
  benh_vien3, nha_may3 (car dung), phong_dt3, hoi_cung3, cafe3, toa3, que3. Mỗi hàm trả stage_y, floor_z, cam, look, dyn(opts, lt, dur)
  -> kind ánh sáng (lamp/night/sun), màu nền, điểm sáng, điểm nóng (khói/lửa).
- `canh3d.py` – dựng khung 3D KHÔNG nhân vật theo mốc thời gian, 15 khung/giây, 720x1280, + `m_XXXXX.json` (ma trận máy quay).
  Máy quay luôn lia ngang + đẩy chậm; cam wide/two/mid:x/close:x,y.
- `ghep.py` – máy ghép: chiếu điểm chân nhân vật (x 2D -> 3D: (x-540)/130 đơn vị, y 2D lùi sâu 1,2 đơn vị mỗi 70 px) qua máy quay,
  vẽ rối nước đúng vị trí/tỉ lệ (người 2,5 đơn vị = rối 400 px), bóng mềm dưới chân theo hướng đèn, nội suy giữa 2 khung 3D;
  insert/board/màn cuối dùng nguyên máy 2D. Thêm vật chứng 2D: tien_chay, so_do_xe (mode may/khoang/ngoai).

## Chạy (máy có `pip install bpy pycairo`, font Be Vietnam Pro/IBM Plex Mono trong cck/editor/fonts)
1. `TL_OUT=tl.json SPEC_JSON=pN_t.json python3 cck/d3/ghep.py`  (mốc thời gian theo giọng thật)
2. `MV3D_DIR=<thư mục chứa mv3d> FONT_DIR=... TEX_DIR=<riêng mỗi tiến trình> python3 cck/d3/canh3d.py tl.json f3 [k0 k1]`
   (soát nhanh: `KS=<sent_ks trong tl.json>`). ~0,5 s/khung 3D/tiến trình.
3. Soát: `SENT_FRAMES=1 FRAMES3D=f3 SPEC_JSON=pN_t.json OUT_DIR=s python3 cck/d3/ghep.py` -> s/luoi_*.jpg
4. Dựng: `FRAMES3D=f3 SPEC_JSON=pN_t.json OUT_DIR=o WORK_DIR=w python3 cck/d3/ghep.py` -> o/out.mp4
