# ndv – máy vẽ nhận định vàng 2 ảnh (M30 + TPO)

Viết lại 05/12/2026 (repo cũ avf-hoathinh bị khóa, `ve_tpo.py`/`ve_chu.py` cũ mất). Bám đúng ảnh đã đăng 04/12 19h
(bài TikTok @financialnews88888 / @firefighter88888): nền #B2B5BE, chữ Inter 3.19, 1080×1080.

| File | Việc |
|---|---|
| `tpo.py` | TPO theo phiên (Á 06:00–14:00, Âu 14:00–19:30, Mỹ 19:30–06:00 giờ VN, ô 1 USD): POC, VAH/VAL 70%, nPOC. `python3 ndv/tpo.py candles.json` |
| `ve_tpo.py` | Ảnh 1 chart. `python3 ndv/ve_tpo.py spec.json out.jpg` (cách viết spec ở đầu file) |
| `ve_chu.py` | Ảnh 2 nội dung. `python3 ndv/ve_chu.py chu.json out.jpg` |
| `chay.py` | Vẽ nhiều ảnh 1 lần (dùng trong Actions) |
| `mau/` | Spec dựng lại đúng bài 04/12 19h: `mau_smc_chart.json`, `mau_smc_chu.json`, `mau_ew_chart.json`, `mau_ew_chu.json` |

Font: Actions tự tải Inter 3.19 (rsms/inter v3.19) vào `ndv/fonts/` (không commit font).
Chạy máy: tải `https://github.com/rsms/inter/releases/download/v3.19/Inter-3.19.zip`, lấy `Inter Desktop/Inter-{Regular,Medium,SemiBold,Bold}.otf` vào `ndv/fonts/`.

## Dựng qua GitHub Actions
Dispatch `.github/workflows/ndv.yml` với `{"ref":"main","inputs":{"job_id":"<yyyymmdd>-<11h|19h>-<smc|ew>","spec_json":"<chuỗi JSON>"}}`
(qua n8n W127, path `/repos/nhat323/avf-ent/actions/workflows/ndv.yml/dispatches`).

spec_json:
```json
{"candles":[{"t":"04/12 19:00","o":0,"h":0,"l":0,"c":0}],
 "items":[{"name":"smc1","kind":"chart","spec":{"title":"…","labels":[],"hlines":[],"zones":[],"trade":{}}},
          {"name":"smc2","kind":"chu","spec":{"title":"…","sub":"…","body":"…","box":["Đặt Limit 2 lệnh:","…","…"],"after":"…","note":"…"}}]}
```
Kết quả ~1–2 phút: release `ent-ndv-<job_id>` (các ảnh + info.json) và link đăng
`https://raw.githubusercontent.com/nhat323/avf-ent/ndv-anh/ndv/<job_id>/<name>.jpg`.

## Ghi chú vẽ
- Thang giá tự co theo nến + vùng lệnh (+4,7% mỗi đầu). Hộp lệnh nằm vùng tương lai; giữa 2 giá vào để trống có nhãn "Sell/Buy A-B";
  TP1 nét chấm, nhãn TP trong hộp; SL đường liền. Mũi tên dự báo 2 đoạn THẲNG nét chấm (giá hiện tại → giá vào xa → TP2).
- `hlines[].tpos`: `L` chữ bên trái điểm đầu (ngang đường), `l` chữ dưới đường, `a` chữ trên đường, `r` chữ sau điểm cuối.
- `labels`/`waves`: `pos` above/below, `color` k (đen) | r (đỏ, dùng cho (A)(B)(C)).
- Phiên đang chạy: hồ sơ vàng + nhãn "POC phiên <tên> xxxx"; phiên xong chưa bị chạm POC: "nPOC xxxx".
- Chữ ảnh 2 tràn thì tự thu cỡ 28 → 24; vẫn tràn thì lỗi, rút gọn body.
