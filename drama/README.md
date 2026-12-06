# drama/ – Sau Giờ Tan Ca (drama 2D vẽ code, dọc 9:16)

Chuyển từ repo cũ imtunn2001-hash/avf-hoathinh (bị khóa 05/12/2026) sang đây ngày 06/12/2026.

- `nv.py` nhân vật (CAST), `canh*.py` bối cảnh, `dienthoai*.py` màn hình điện thoại/email/ảnh, `daodien.py` đạo diễn tự động (Ep, VOICE), `dung2d.py` dựng phim.
- `tapNN_loi.py` = lời thoại NGUYÊN VĂN kịch bản chủ (TEN, KICH). `tapNN.py` = cảnh dựng.
- `lib/dung_phim.py` (SFX, nền âm), `lib/nhac_cam.py` (nhạc nền), `fonts/Montserrat.ttf`.

Dựng: Actions → workflow `drama.yml` (inputs job_id, tap, tag, board).
Release `ent-<job_id>`: `out.mp4` bản nén ~14MB để đăng (lấy link Supabase qua W73 {tag}), `full.mp4` bản gốc.
`board=1` chỉ ra bảng khung hình để soát.

Chạy máy local: `PYTHONPATH=drama:drama/lib OUT_DIR=out SPEC_JSON='{"tap":"tap05","tag":"d2t05","base":"https://hwpsseneassyslxgsmrq.supabase.co/storage/v1/object/public/avf-media/"}' python3 drama/dung2d.py`
