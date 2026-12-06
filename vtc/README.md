# vtc – video motion 2 kênh TikTok vàng (@financialnews88888, @firefighter88888)

Viết lại 06/12/2026 (máy cũ avf-hoathinh editor/motion.py mất khi tài khoản bị khóa 05/12).
- `vtc/editor/motion2.py`: chép từ `tdtc/editor/motion2.py` (máy Tư Duy Tài Chính) + thêm cho giống tc17/tc18 đã đăng 05/12:
  ảnh khung viền neon + chữ chú thích màu (`photo` mặc định `frame:"neon"`), vật thể cắt nền đen (`cut`), góc khung đỏ mỗi bảng (`corners`).
  Cách viết spec: xem `tdtc/README.md` (texts/sents/voice_urls/pauses từ W87 + boards/items).
- `vtc/kenh/lib.py`: tính giây bắt đầu từng cụm giọng (T(câu, cụm, +giây)) để phần tử hiện đúng lúc đọc tới.
- `vtc/kenh/vtcNN_*.py`: bảng cảnh từng video. `python3 vtc/kenh/vtc19_gia_tri_vang.py tts.json a_dir > spec.json` (a_dir = mp3 từng cụm tải từ voice_urls).
- Ảnh: vẽ bằng W gpt-image `8pnWaVEx3cHrB4Sv` (manual "Nhan lo anh") → nhánh `tdtc-assets`, thư mục `tdtc/cp/vtc/` (vật thể nền đen: c_vang, c_tien) và `tdtc/cp/vtcNN/`.
- Dựng: dispatch `.github/workflows/vtc.yml` {job_id: "vtcNN-d", format: portrait, spec_json} qua W127 → release `ent-vtcNN-d` (out.mp4, qc.jpg) → W73 {tag:"ent-vtcNN-d"} lấy link Supabase để đăng.
- Giọng: W87 {text: nguyên văn kịch bản, tag: "vtcNN", speed: 0.95} (EverAI Nhật Khoa). Link giọng sống ~3 ngày.
