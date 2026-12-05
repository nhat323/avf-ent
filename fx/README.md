# fx/ – Máy vẽ ảnh nhận định vàng M30 + TPO (dự án Forex)

Viết lại 05/12/2026 sau khi tài khoản GitHub cũ bị khóa (bản cũ `ndv/tool/` ở repo cũ đã mất).
Bám đúng kiểu ảnh chủ duyệt 01/12 và bài đã đăng gần nhất (19H 04/12).
Thư mục này CHỈ dùng cho dự án Forex. Không chứa token, khóa hay địa chỉ webhook.

## Tệp
| Tệp | Việc |
|---|---|
| `tool/tpo.py` | Chia phiên Á 06:00–14:00 / Âu 14:00–19:30 / Mỹ 19:30–06:00 (giờ VN), TPO ô 1 USD, POC, vùng giá trị 70% (VAH/VAL), nPOC, pivot 3/3. `python3 tool/tpo.py nen.json` in bảng phiên. |
| `tool/ve_tpo.py` | Ảnh chart 1080×1080: `python3 tool/ve_tpo.py spec.json out.jpg` |
| `tool/ve_chu.py` | Ảnh chữ 1080×1080: `python3 tool/ve_chu.py chu.json out.jpg` (chữ thân tự co 28→19 px cho vừa) |
| `tool/kiem_keo.py` | Kiểm kèo: vùng vào cách giá hiện tại, thứ tự SL/vào/TP, TP1 ≥ 2R cả 2 lệnh, luật sóng (iv) với `--dinh-i <mức sóng (i)>` |
| `mau/mau_tpo_{smc,ew}_{chart,chu}.json` | Mẫu dựng lại từ bài 19H 04/12 (số thật đã đăng) |
| `out/<yyyymmdd>-<hh>h/` | Ảnh đã đăng (smc1, smc2, ew1, ew2 .jpg + spec .json) do `.github/workflows/fx.yml` ghi |
| `fonts/` | Inter tự tải từ google/fonts lần chạy đầu (không commit) |

## Spec chart (`ve_tpo.py`)
- `candles`: list `{t:"dd/mm HH:MM" giờ VN, o,h,l,c}` (nến phẳng h−l<1 tự bỏ) hoặc tên tệp JSON cạnh spec.
- `from` / `to`: mốc `t` cắt khung hiển thị (nên ~50–75 nến, bắt đầu đầu một phiên Á 06:00).
- `title`, `legend` (tùy chọn), `candle_right` (0.63), `box_gap`, `box_w` (hộp lệnh, pixel).
- Vị trí x: chỉ số nến, chuỗi `t`, `"now"` (nến cuối), `"+k"` (k ô sau nến cuối), `"end"`.
- `labels` / `waves`: `{t|i, p, txt, color:'red'|'black', above:true|false}`. SMC: LH/LL/HH/HL. Elliott: (A)(B)(C) đỏ, (1)…(5)/(i)(ii)(iii) đen.
- `hlines`: `{p, t0|i0, t1|i1, color:'black'|'red'|'blue'|'orange', dash:true|false, txt, tx:'L'|'l'|'r'}` (`L` = nhãn bên trái điểm đầu). Mức làm sai đếm sóng: đỏ, `dash:false`.
- `zones`: `{t0|i0, i1|t1, lo, hi, color:'blue'|'red'|'green', txt}` (OB xanh, FVG đỏ).
- `order`: `{side:'buy'|'sell', e1, e2, sl, tp1, tp2}` → hộp đỏ (tới SL) + xanh (tới TP2), nhãn "Sell A - B", TP1 nét chấm, mũi tên dự báo 2 đoạn THẲNG nét chấm (không cong).
- TPO tự vẽ ở đầu mỗi phiên: xám ngoài vùng giá trị, trắng trong vùng giá trị, vàng phiên đang chạy, POC cam, VAH/VAL xanh nét đứt; nPOC (≤2 gần nhất) kéo sang phải có nhãn; POC phiên đang chạy có nhãn "POC phiên … xxxx". Thang giá tự co theo nến + SL + TP2. Ô giá hiện tại xanh lá bên phải.

## Spec chữ (`ve_chu.py`)
`{"title":"NHẬN ĐỊNH VÀNG M30 · 11H dd/mm","sub":"Trường phái …","body":"…","box":{"head":"Đặt Limit 2 lệnh:","lines":["Sell Limit A và B","SL C · TP1 D · TP2 E"]},"after":"Mỗi vị thế tầm 2% rủi ro là đẹp. Nếu M30 đóng nến … thì hủy kèo, có thay đổi gì mình sẽ cập nhật sau.","note":"Chỉ tham khảo, không phải lời khuyên đầu tư. Anh em tự quản lý vốn, có SL cũng đừng ném đá nhá.","h":1080}`

## Đưa ảnh lên mạng (thay raw của repo cũ)
1. Vẽ thử ở máy phiên, Read soi từng ảnh, `kiem_keo.py` ra OK.
2. Dispatch `.github/workflows/fx.yml` (ref main) inputs `{job:"<yyyymmdd>-<11|19>h", specs_json:"<chuỗi JSON {smc1,smc2,ew1,ew2}>"}`; spec có `candles` là chart, còn lại là chữ. Workflow vẽ lại đúng bằng code này, ghi `fx/out/<job>/`, tự `pull --rebase` khi chat khác ghi cùng lúc.
3. Link: `https://raw.githubusercontent.com/nhat323/avf-ent/main/fx/out/<job>/<smc1|smc2|ew1|ew2>.jpg` (kiểm HTTP 200 trước khi đăng; raw có thể trễ ~1 phút).
