# `measurement/` — bộ đo bằng số (nhập từ `1.rar`)

Phần này **không có trong gói v3**. Nó là thứ đáng giá nhất của gói cũ: một chuỗi công cụ biến "cảm thấy ổn" thành **con số so được**. Gói v3 dạy *làm đúng*; phần này giúp *chứng minh là đã đúng*.

> Nguyên tắc: công cụ ở đây **đo**, không **sáng tác**. Đừng để `qa_score.py` quyết định nội dung; nó chỉ nói video của bạn cách video chuẩn bao xa.

> ⛔ Bộ đo này cần cài Python + numpy/opencv (~300 MB) và Whisper (~800 MB nếu dùng `align.py`).
> Nếu người dùng **không cho cài** (mặc định — xem `docs/KHONG-CAI-DAT.md`): **đừng cài**, hãy dùng tài liệu này
> làm **đặc tả ngưỡng** (188 wpm cho bản thu thô / **235** cho giọng đã ×1.25, pause 0.36 s, trọng số 8 hạng mục, 85/100) và đo tay theo checklist.

## 1. Cài đặt

```bash
python3 -m pip install numpy opencv-python-headless imageio-ffmpeg
# riêng align.py (bắt chữ theo thời gian) cần thêm:
python3 -m pip install faster-whisper
# ffmpeg: imageio-ffmpeg tự mang bản ffmpeg riêng, không cần cài hệ thống
```
Không có `cv2`/`numpy` thì 8/12 công cụ không chạy; không có `faster_whisper` thì `align.py`, `voice_check.py`, `verify_final.py` không chạy.

## 2. Mười hai công cụ — đo cái gì, vào gì, ra gì

| Công cụ | Đo / làm gì | Lệnh | Cần |
|---|---|---|---|
| **`master_audio.py`** ★mới | **Đo loudness (BS.1770-4) + true peak 4×, rồi master về −14 LUFS / −1 dBTP.** Đây là tầng "master" mà tài liệu gói yêu cầu nhưng trước đây không tool nào làm. `--report-only` để chỉ đo, `--selftest` để tự kiểm | `master_audio.py in.wav out.wav --target -14 --tp -1` | **không cần gì** (chỉ thư viện chuẩn) |
| `script_check.py` | So kịch bản với **hình dạng đo được** của bộ mẫu + **chặn đạo văn** bằng chuỗi 5 từ liền (so hash). Có `--seconds` để co giãn theo thời lượng và `--family roblox` theo `R1` | `script_check.py s.txt [--family roblox] [--seconds 120]` | — |
| `qa_score.py` | Chấm 8 hạng mục (**màu 25, chi tiết 10, nhịp 15, máy quay 15, caption 10, tiếng 5, giọng đọc 10, cung sáng-tối 10**) so với profile video chuẩn. Có 3 chế độ: `profile` (đo video chuẩn), `frames` (giai đoạn storyboard), `score` (video xong) | `qa_score.py score <video> lab/profile-mau.json <outdir>` | numpy, cv2, ffmpeg |
| `align.py` | **Bắt thời điểm từng từ** của bản đọc, khớp với kịch bản viết (Whisper + so khớp chuỗi). Ra `words.json` — đầu vào của mọi thứ phía sau | `align.py <narration.wav> <script.txt> <words.json>` | faster-whisper |
| `voice_check.py` | Kiểm giọng trước khi nhận: tốc độ (**`--style roblox` 235 / `legacy` 188**), khoảng lặng (median 0.36 s), chỗ quá dài, mức to, clipping, nhiễu, **loudness + true peak** | `voice_check.py narration.wav words.json [--style roblox\|legacy]` | numpy, ffmpeg |
| `tighten_pauses.py` | **Siết khoảng lặng** về 0.36 s mà không cắt vào tiếng nói (tìm đúng đoạn câm theo mức, cắt giữa, chừa 70 ms mỗi bên, cross-fade 8 ms) | `tighten_pauses.py in.wav words.json out.wav [--target 0.36]` | numpy, ffmpeg |
| `mix_audio.py` | Trộn **giọng + bed + hiệu ứng**, dừng đúng lúc hết lời; bed mặc định **−11 dB** (Roblox: 10–15 dB; `--bed-db 7` cho âm cũ); **tự master về −14 LUFS / −1 dBTP** (dùng `master_audio.py`); `--no-master` để giữ bản thô | `mix_audio.py narration.wav words.json out.wav --music music.wav [--target-lufs -14]` | numpy |
| `verify_final.py` | Kiểm **video thành phẩm**: caption có đổi đúng khung không, cú cắt có đúng khung không, tiếng có kết thúc đúng chỗ không, **phiên âm lại để so mốc từ với caption** | `verify_final.py <video.mp4> <project> <sheet.jpg>` | numpy, cv2, faster-whisper |
| `board_sheet.py` | Ghép **contact sheet** các khung storyboard, mỗi ô có số cảnh, thời điểm, độ dài, look, và chữ nó phủ | `board_sheet.py <project> <frames dir> <out.jpg>` | numpy, cv2 |
| `sfx_fetch.py` | Tìm & tải tiếng **CC0** qua Openverse API, **chọn theo phép đo** (loop: bản đều nhất; oneshot: bản có một cú vào rõ nhất), ghi `credits.json` | `sfx_fetch.py wanted.json <sfx dir>` | numpy, ffmpeg |
| `sfx_split.py` | Cắt **một file ghi dài nhiều tiếng** thành từng clip ở khoảng lặng, đo từng clip, sinh trang HTML nghe thử + `labels.csv` | `sfx_split.py <recording> <outdir> [--gap 0.25]` | numpy, ffmpeg |
| `sfx_adopt.py` | Đưa các clip bạn đã chọn vào thư viện với tên đúng, chuẩn hoá đỉnh, ghi credits + `usage.md` | `sfx_adopt.py <pack> <sfx dir> picks.json` | numpy |
| `voice_profile.py` | Đo **cao độ và tốc độ** giọng kể (để *mô tả* giọng cần thuê, không để bắt chước giọng người thật) | `voice_profile.py <video/wav> <words.json>` | numpy, ffmpeg |

**Kiểm tra máy bạn dùng được tool nào (không cài gì):**
```bash
bash measurement/selftest.sh              # python3 hệ thống
PYTHON=/duong/dan/venv/bin/python bash measurement/selftest.sh
```
In ra `ok` / `THIẾU` / `HỎNG` cho từng nhóm. `THIẾU` = máy chưa có thư viện, **không phải gói hỏng**.

Ghi chú trung thực: `sfx_fetch.py` chỉ gửi **từ khoá tìm kiếm** lên Openverse, không gửi gì về bạn; `sfx_split.py` mô tả clip **bằng phép đo** (dài, cao độ, độ sáng, cú vào) — chưa ai nghe, nên bắt buộc phải nghe lại trước khi dùng.

## 3. `lab/` — phòng thí nghiệm của dự án cũ

| Tệp | Nội dung |
|---|---|
| `profile-mau.json` | Hồ sơ video chuẩn đã đo: **61.2 s, 1836 khung, 30 fps**, histogram màu/độ sáng/độ chi tiết, phân bố độ dài cảnh, tỉ lệ khung tĩnh, vị trí băng caption (`caption_bottom`) |
| `samples_ngrams.json` | "Vân tay" 5-từ của 10 video mẫu — chỉ chứa **hash**, không chứa nguyên văn. Dùng để chặn vô tình lặp câu của người khác |
| `LESSONS-tu-du-an-cu.md` | Nhật ký bài học của dự án cũ (mỗi lần giám khảo trừ điểm thì ghi một bài học) — đọc như kinh nghiệm, không phải luật |
| `config.json` | Cấu hình lab cũ |
| `samples-README.md` | Định dạng đặt văn bản mẫu mới vào `lab/samples/` rồi dựng lại vân tay |

`profile-mau.json` là hồ sơ của **một** video (phong cách blocky cắt nhanh). Nếu video bạn làm theo hồ sơ Roblox 2 phút, đừng chấm điểm bằng profile này — hãy đo video tham chiếu của chính bạn bằng `qa_score.py profile` rồi chấm theo nó.

## 4. Cắm vào quy trình v3 ở đâu

```
BƯỚC 1  R1_STORY        → story.json + script.txt
BƯỚC 2  script_check    → kịch bản có đúng hình dạng? có lặp câu người khác?   [trước khi thu]
BƯỚC 3  thu giọng       → narration.wav
BƯỚC 4  align           → words.json   (mốc từng từ)
BƯỚC 5  voice_check     → 188 wpm? pause 0.36? clipping?                     [nhận hay thu lại]
BƯỚC 6  tighten_pauses  → narration cuối
BƯỚC 7  dựng hình (engine v3 với cổng cứng, hoặc Studio + docs/STUDIO-MCP-BRIDGE)
BƯỚC 8  mix_audio       → tiếng cuối (giọng + bed −11 dB + hiệu ứng) → TỰ MASTER −14 LUFS / −1 dBTP
BƯỚC 9  render          → video.mp4   ← masterAudio CẢ file render nữa: master_audio.py video.mp4 out.wav
BƯỚC 10 verify_final    → caption/cắt/tiếng có khớp khung?
BƯỚC 11 qa_score score  → điểm 8 hạng mục; 70 % đo + 30 % mắt người ≥ 85 mới xuất bản
```

Bước 7 của gói v3 có **cổng cứng trước render** (`06_CHECKS.md`); bước 10–11 của gói cũ là **kiểm sau render**. Chạy cả hai — chúng bắt hai loại lỗi khác nhau.

## 4bis. Ba mức "không cài gì / cài nhẹ / cài đủ"

| Bạn được cài? | Dùng được gì |
|---|---|
| **Không cài gì** | `master_audio.py` (chỉ thư viện chuẩn — đo và master WAV), đọc tài liệu, chấm QA tay theo bảng trọng số. MP3 cần ffmpeg để giải mã: dùng bản của `imageio-ffmpeg` (một gói pip ~30 MB mang sẵn ffmpeg) hoặc đổi sang WAV trước. |
| Cài ~300 MB (`numpy`, `imageio-ffmpeg`, `opencv-headless`) | thêm `mix_audio`, `voice_check`, `tighten_pauses`, `board_sheet`, `verify_final`, `qa_score`, `sfx_*` |
| Cài ~1.1 GB (thêm `faster-whisper`) | thêm `align.py` (mốc từng từ) — `R6` ghi `openai-whisper`, bản đó kéo **torch 2–2.5 GB**, nên dùng `faster-whisper` thay thế |

## 5. `docs/` và `example/` — tài liệu của gói cũ

- `docs/script-rules.md`, `title-script-style.md`, `titles-and-scripts.md` — luật viết tiêu đề & câu, đo trên 10 video (370–435 từ cho ~2 phút, câu ngắn, "luật" nói sớm).
- `docs/story-format.md` — khuôn truyện 9 chặng của gói cũ (khác R1 của v3; **ưu tiên R1** khi làm Roblox).
- `docs/qa-and-learning.md` — thang 100 điểm, cách ghi bài học sau mỗi video.
- `docs/voice.md` — chọn/đo giọng, cách viết câu để máy đọc tự nhiên.
- `docs/catalogue.md`, `extending.md`, `troubleshooting.md` — danh mục, cách mở rộng, lỗi thường gặp (phần troubleshooting vẫn dùng được cho Node/Remotion).
- `docs/long-story-example.py` — ví dụ truyện dài dạng dữ liệu.
- `docs/SKILL-cu-blocky.md` + `docs/README-goi-cu-1rar.txt` — bản gốc để đối chiếu (trùng lặp đã bỏ theo `MERGE-REPORT.md` §4).
- `example/` — một dự án hoàn chỉnh của gói cũ: `cast.json` (nhân vật), `script.txt`, `story.json` (cảnh + look). Đọc như **mẫu định dạng dữ liệu**, không phải mẫu nội dung.

## 6. Giới hạn

- Các script giả định chạy từ **thư mục gốc của gói cũ** (`projects/<name>/…`). Chạy trong gói hợp nhất thì truyền đường dẫn tuyệt đối.
- `qa_score.py`/`verify_final.py` cần `final.json`, `board_labels.json` do engine cũ sinh ra; engine v3 **không** sinh các tệp này ⇒ dùng được chế độ `score` (chấm video), không dùng được chế độ so khớp khung.
- `mix_audio.py` đọc `sounds.json` từ `build-video.ts` của engine cũ. Với engine v3, hãy dùng `mix_audio.py` **chỉ với `--music`** (trộn bed) và tự khai báo mảng sound bằng tay — định dạng ở đầu tệp.
- Chưa chạy thử trong môi trường này (thiếu `cv2`, `faster_whisper`).
