# NHỊP – máy dựng Reels quảng cáo

Viết lại 05/12/2026 (repo cũ bị khóa). Bám mẫu reel đã đăng trên page Nhịp 24/11/2026.

- `nhip_reel.py`: vẽ từng khung bằng Pillow + numpy, pipe rawvideo vào ffmpeg. 6 cảnh, 1 câu đọc/cảnh, phụ đề cụm ≤ 6 chữ.
- `.github/workflows/nhip.yml`: dispatch `{job_id, spec_json}` → release `ent-<job_id>` (out.mp4 + qc.jpg).
- Spec: `{job, lines[6], scene{shop, avatar, s1_time, s1_sub, s2_title, s2_stamp, s3_req, s3_body[], s3_tags, s4_req, product, pcolor, pbg}, voice_urls[6]}`.
  `product`: cup | bottle | cake | bag | shoe | dress.
- Soát khung không cần giọng: `DRY=1 SPEC_JSON=spec.json FRAMES_AT="1,8,16,24,31,38" python3 nhip/nhip_reel.py` → `out/at_*.png`.
- Phông: Be Vietnam Pro (tải lúc chạy từ google/fonts).

Chỉ chat/tác vụ NHỊP ghi vào thư mục này và `nhip.yml`. Không ghi khóa/địa chỉ webhook vào đây.
