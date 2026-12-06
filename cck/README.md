# CCK – máy dựng Chuyện Chưa Kể (noir rối nước)

- `cck/editor/cck.py` – máy dựng (spec → out/out.mp4 + out/qc.jpg). `cck/editor/ve.py` – vẽ cairo: bối cảnh, rối nước, vật chứng.
- `cck/kb/<vu>_v3.py` – kịch bản (nguồn trong docstring, P1..Pn, BEATS mỗi câu) → p1.json…
- Workflow `.github/workflows/cck.yml` (dispatch: job_id, spec_json) → release `ent-<job_id>`.

Soát khung không cần giọng: `DRY=1 SENT_FRAMES=1 SPEC_JSON=p1.json python3 cck/editor/cck.py` → out/s_XX.png, out/luoi_*.jpg.
