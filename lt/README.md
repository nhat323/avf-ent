# Liên Thiên – xuyên không (máy dựng)

Khôi phục 06/12/2026 từ repo cũ (editor/ + kenh/lt/).

- `editor/ksc_svg.py` style `vv` → `lt_vv.py` + `vv_chibi.py` (Python → SVG → rsvg-convert → ffmpeg).
- `kenh/xk_lao_hac_tNN_vv.py <thu_muc>` sinh `spec.json`.
- Giọng: lấy trước qua n8n rồi ghi vào `spec.voice_urls` (mỗi cảnh một danh sách `[url, nghỉ, chữ, câu]`). Repo này không giữ secret, không ghi địa chỉ máy chủ.
- Dựng: dispatch `.github/workflows/lt.yml` {job_id, spec_json} → release `ent-<job_id>`.
