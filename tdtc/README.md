# Tư Duy Tài Chính – máy dựng motion2 (viết lại 05/12/2026)

Repo cũ imtunn2001-hash/avf-hoathinh (editor/motion_v2.py, kenh/taichinh/*, cp/*) đã MẤT khi tài khoản bị khoá 05/12.
Máy mới: `tdtc/editor/motion2.py` + `.github/workflows/tdtc.yml`. Chỉ ghi trong thư mục `tdtc/` (repo dùng chung).
Ảnh minh hoạ ở nhánh `tdtc-assets`, thư mục `tdtc/cp/<du_an>/` (W vẽ ảnh gpt-image-2 commit vào đó).

## Quy trình 1 video
1. Kịch bản chủ → giữ NGUYÊN VĂN. Giọng: W87 (EverAI Nhật Khoa) body {"text": <toàn bài>, "tag": "tc<NN>", "speed": 0.9}
   → node "Z. Ket qua": texts, sents, voice_urls, pauses (link giọng sống 3 ngày → dựng trong 3 ngày).
2. Ảnh: chỉ ảnh tạo đúng nội dung câu, path `tdtc/cp/<du_an>/gNN_<ten>.jpg` (1536×1024).
3. Spec (dưới) → nếu > 60 KB thì PUT `tdtc/spec/<job>.json`, dispatch với spec_json = {"spec_path":"tdtc/spec/<job>.json"}.
4. Soát khung trước (không tốn giọng): `DRY=1 FRAMES_AT="0.5,10,30" SPEC_JSON=spec.json FORMAT=portrait python3 tdtc/editor/motion2.py`.
5. Dispatch 2 lần: job `tdtc-tcNN-n` format landscape (YouTube, có thumb.jpg) và `tdtc-tcNN-d` format portrait (TikTok + FB).
6. Log: `cau N tong X giay`, `ok X giay`; `MAN TRONG [...]` = đoạn > 0,5 s không có hình → sửa; `THIEU ANH`, `KHONG KHOP CAU`.
7. Link: W73 {tag:"ent-<job>"}; thumb: https://github.com/nhat323/avf-ent/releases/download/ent-<job>/thumb.jpg

## Spec
```
{ "texts":[...], "sents":[...], "voice_urls":[...], "pauses":[...],   // copy nguyên từ W87
  "music_db": -34,                                                   // nền nhạc tổng hợp, êm
  "thumb": {"lines":[{"t":"LÃI SUẤT TĂNG","c":"white"},{"t":"AI CÓ LỢI?","c":"red","size":110}],
            "img":"cp/tc16/g01.jpg","chip":"người có tiền mặt"},
  "boards": [ { "from": <chỉ số câu | "cụm đầu câu">, "trans": "slide"|"through"|"cut", "zoom": 1.12,
                "items": [ {type..., "x":0..1, "y":0..1, "at": <câu>, "dt": giây, "out": <câu>, "dim": <câu>} ] } ] }
```
Toạ độ x,y theo khung DỌC 0..1; bản ngang tự dàn: ảnh sang khung trái, sơ đồ khung phải.
Màu: red, lime, yellow, white, cyan, orange, gray.
Loại phần tử:
- `text` {t, c, size(88), maxw, strike, strike_at, glow}
- `chip` {t, c(red)} – chip câu hỏi / nhãn nền đặc
- `box` {t, c} – khung viền neon (vd "LÃI SUẤT", "DÒNG TIỀN")
- `icon` {name, c, size(240), label, ring} – person, people, house, money, calendar, clock, x, check, gauge, scale, bank,
  percent, doc, eye, question, up, down, right, plus, equal, warning, chart, chart_down, coin, lock, card, target, bulb,
  shield, phone, safe, land, gold, car, book, hourglass, fire
- `photo` {src:"cp/<du_an>/g01.jpg", w(0.5), ratio(0.66), cap, capc}
- `num` {v, pre, suf, dec, c, size(150), count(0.9 s)} – số đếm
- `list` {rows:[["x"|"check"|"up"|"down"|"dot", "chữ", <câu?>],...], step}
- `line`/`arrow` {x1,y1,x2,y2, c, dash, draw} – đường tự vẽ
- `bars` {vals, labels, tops, cols, w, h, step}
Mặc định: anim pop (photo/strike: rise). Phần tử đầu bảng 0 hiện từ khung 0 (hook có hình ngay).
