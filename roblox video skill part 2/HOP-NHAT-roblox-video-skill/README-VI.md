# GÓI KỸ NĂNG LÀM VIDEO ROBLOX — BẢN HỢP NHẤT

> Đây là **điểm vào duy nhất**. Đọc hết tệp này (~6 phút) rồi mới mở các thư mục con.
> Xuất xứ: hợp nhất `1.rar` (gói cũ `blocky-3d-story-video`) + `2.rar` (gói mới `animated-shorts-kit` v3).
> Nền của bản hợp nhất là **v3**; phần giữ lại từ gói cũ là **bộ đo bằng số** + **danh mục âm thanh**.
> Lý do chọn bên nào làm chuẩn, bằng chứng trùng lặp, các điểm xung đột: [`MERGE-REPORT.md`](MERGE-REPORT.md).
> Thang độ tin cậy của mọi con số trong gói: [`references/00_NGUON-VA-DO-TIN-CAY.md`](references/00_NGUON-VA-DO-TIN-CAY.md).

---

## 0. LUẬT 0 — KHÔNG CÀI ĐẶT GÌ LÊN MÁY (đọc trước tất cả)

Ổ C: và D: của người dùng **gần đầy**. Vì vậy, với mọi AI (chat thường, hay AI nối Roblox Studio qua MCP):

| ❌ KHÔNG được | ✅ Được (không cần hỏi) |
|---|---|
| Cài **Node.js / Python / ffmpeg / Git / Rojo**, dùng `winget`/`choco`/`scoop` | Đọc tệp, đọc scene Studio, `node -v` chỉ để **kiểm tra** |
| `npm install`, `npx …` (npx cũng tải gói về máy), `pip install` | Tính toán, đếm từ, viết kịch bản / shot list / bảng |
| Tải model AI (Whisper 500 MB–1 GB), Chromium của Remotion (~200 MB) | Viết tệp văn bản vào **thư mục dự án** khi được phép |
| Cài plugin Studio, tải installer, `git clone` kho lạ, tạo `node_modules` | Đề xuất phương án **không cần cài** |

Chi phí thật nếu phá luật: `node_modules` **600 MB–1 GB** + Python/opencv **~300 MB** + Whisper **~800 MB** ≈ **1.5–2.5 GB**.

**7/10 việc không cần cài gì cả** — truyện, kịch bản, đếm từ, shot list, bảng sáng, dựng cảnh trong Studio, chấm QA bằng checklist. Bảng "việc → cần cài không → cách làm không cài → mất gì", ba câu dán cho AI, và quy tắc cài có kiểm soát: **[`docs/KHONG-CAI-DAT.md`](docs/KHONG-CAI-DAT.md)**.

Nếu AI đòi cài, bắt nó trả lời trước: *"(1) việc này cho ra gì, (2) có bắt buộc cài không, (3) không cài thì làm cách nào và mất gì, (4) nếu cài thì tốn bao nhiêu MB, ghi vào đâu, gỡ thế nào"* — rồi chờ bạn trả lời.

---

## 1. Gói này làm được gì

Một bộ luật + công cụ để làm **video dọc kể chuyện bằng Roblox** (blocky 3D, thường horror/thriller, kết ấm) — gồm 4 tầng:

| Tầng | Ai dùng | Tệp |
|---|---|---|
| **Luật kể chuyện** (cấu trúc, nhịp, hit/flop) | người + AI | `references/roblox/R1_STORY.md`, `references/02_STORY_FORMULA.md` |
| **Luật dựng hình** (máy quay, ánh sáng, nhân vật, thị trấn, tiếng) | người + AI | `R2_DIRECTING`, `R3_CHARACTERS`, `R4_LIGHT`, `R5_TOWN`, `R6_VOICE_SOUND`, `03_CAMERA_GRAMMAR`, `04_SHAPE_GUIDE`, `07/08_*LIGHT` |
| **Máy render** (Remotion + Three.js, dựng lại Roblox trong code) | AI có Node | `code/` |
| **Bộ đo & QA** (số hoá kịch bản, giọng, ảnh, video) | người + AI | `measurement/` |

Điểm quan trọng: gói **không phụ thuộc Roblox Studio**. Toàn bộ hình ảnh được dựng lại bằng code (Three.js trong Remotion), nên vẫn ra video dù máy không mở Studio. Nếu bạn *có* Studio + MCP thì xem `docs/STUDIO-MCP-BRIDGE.md` để dùng chung bộ luật này cho Studio.

---

## 2. Ba cách dùng — chọn đúng cửa

**A. Chỉ cần kịch bản / ý tưởng (không render)**
`SKILL.md` → `references/roblox/R1_STORY.md` → `measurement/docs/script-rules.md` → tự kiểm bằng `measurement/tools/script_check.py`.
Ra được: logline, luật 1 câu, 10 nhịp, twist 1 hình, câu kết gọi lại luật, script có số từ đúng quỹ thời gian.

**B. Làm video hoàn chỉnh bằng máy render trong gói**
`code/CODE_README.md` → `code/render.command` → các video mẫu `code/src/videos/01…04`.
Cần: Node ≥ 18, ffmpeg. Đây là đường đã được tác giả gói v3 chạy thật (video 4 đã ra bản cuối).

**C. Dùng với Roblox Studio qua MCP (Claude Desktop + Studio MCP)**
`docs/STUDIO-MCP-BRIDGE.md`. Nguyên tắc: gói này cấp **spec + luật + phép đo**, Studio cấp **khung cảnh thật**; không chép code engine vào Studio (engine là Three.js, không phải Luau).

---

## 3. Bản đồ thư mục

```
SKILL.md                     ← luật gốc v3: Step 0 hỏi phong cách, ma trận 2 phong cách, 8 luật làm việc  [GIỮ NGUYÊN]
MASTER_PROMPT.md             ← prompt dán thẳng vào chat để "thuê" một đạo diễn AI                [GIỮ NGUYÊN]
README-EN-v3.md              ← README gốc của tác giả gói v3 (tiếng Anh)                          [GIỮ NGUYÊN]
README-VI.md                 ← tệp này
MERGE-REPORT.md              ← biên bản hợp nhất: so sánh, quyết định, danh sách trùng đã bỏ, kiểm chứng
docs/SUA-LOI-2026-12-22.md   ← biên bản sửa lỗi 1.1: 12 lỗi, nguyên nhân, cách sửa, số đo kiểm chéo

references/
  00_NGUON-VA-DO-TIN-CAY.md  ← số nào tin được, số nào là suy luận, xung đột nào lấy bên nào
  01_WORKFLOW.md             ← quy trình 8 bước: đo tham chiếu → 10 giây trước → mới làm dài
  02_STORY_FORMULA.md        ← công thức truyện ngắn kiểu Ricks Clips
  03_CAMERA_GRAMMAR.md       ← ngữ pháp máy quay (10.6 KB, đo từ 13 clip)
  04_SHAPE_GUIDE.md          ← dựng hình bằng khối: tỉ lệ, mảng, chi tiết (11.3 KB)
  05_AGENT_TEAM.md           ← 6 prompt copy-paste: nghiên cứu, nhân vật, thế giới, logic, đạo diễn, giám khảo
  06_CHECKS.md               ← cổng cứng vs cảnh báo, cách đọc lỗi khung hình
  07_BASIC_LIGHT.md          ← một mặt trời, 40° chếch trước, key ấm + fill lạnh
  08_PREMIUM_LIGHT.md        ← ánh sáng "premium" (6.5 KB)
  roblox/R1…R7               ← 7 tệp CHUYÊN ROBLOX: truyện · đạo diễn · nhân vật · sáng · thị trấn · tiếng · tự dựng thế giới

code/                        ← máy render: Remotion + Three.js, engine v2 (log tới 2026-11-29)
  CODE_README.md             ← cài, chạy, bảng video mẫu, bản đồ engine
  src/engine/ENGINE.md       ← nhật ký engine v1 → v2 + 7 cổng kiểm hình học
  src/videos/01_example · 02_roblox_midnight · 03_roblox_10s · 04_roblox_day_house · _template
  src/engine/{camera,chars,chars_full,check,core,kits,look,render}
library/                     ← dữ liệu tra cứu: 10 nhân vật Roblox + 12 biểu cảm, 34 nhân vật Ricks Clips, môi trường

measurement/                 ← NHẬP TỪ GÓI CŨ (1.rar) — bộ đo bằng số, không có trong v3
  README.md                  ← cách chạy 13 công cụ Python, chúng đo cái gì, 3 mức cài đặt
  selftest.sh                ← chạy cái này trước: cho biết máy bạn dùng được tool nào (không cài gì)
  tools/                     ← master_audio (MỚI: đo loudness + true peak, master −14 LUFS, không cần cài gì),
                               script_check, qa_score, align, voice_check, tighten_pauses, mix_audio,
                               verify_final, board_sheet, sfx_fetch/split/adopt, voice_profile
  lab/                       ← profile-mau.json (video chuẩn 61.2 s), samples_ngrams.json, LESSONS cũ, config
  docs/                      ← 10 tài liệu đo của gói cũ (script-rules, title-script-style, story-format,
                               catalogue, voice, qa-and-learning, troubleshooting, extending, ví dụ dài)
  example/                   ← một dự án mẫu đầy đủ của gói cũ (cast.json, script.txt, story.json)

docs/
  KHONG-CAI-DAT.md           ← LUẬT 0: không cài/tải/ghi gì lên máy; 3 câu dán cho AI; phương án không cài
  STUDIO-MCP-BRIDGE.md       ← dùng gói này với Roblox Studio qua MCP / với AI độc lập
  CAI-DAT-VA-CHAY.md         ← cài đặt môi trường, lệnh chạy, lỗi thường gặp (chỉ đọc khi bạn muốn cài)

sounds/INDEX.md              ← danh mục 28 tiếng (18 dấu câu + 10 CC0) kèm SHA-256; file gốc nằm trong 1.rar
```

---

## 4. Mười hai luật phải thuộc (rút từ v3 + gói cũ)

0. **Không cài gì lên máy người dùng** (xem §0). Máy gần đầy là lý do đủ; không cần lý do thứ hai.

1. **Đo trước, làm sau.** Không có số đo của clip tham chiếu thì mọi "đẹp/xấu" chỉ là cảm tính.
2. **Chọn MỘT kênh tham chiếu cho mỗi video** rồi bám đúng hồ sơ của kênh đó (Noobified 75–90 cảnh/1.8–2.1 s; R6Rants 85–135/1.1–1.6 s; SensBlox 25–35/3.5–4.7 s). Trộn hai kênh = video lai, không giống ai.
3. **Roblox story: hit ở 1:45–2:40, tối thiểu 60 s.** Nói 3.4–4.0 từ/giây khi đang nói, 2.3–2.8 từ/giây tính cả video.
4. **Luật 1 câu, ≤ 12 từ, nói ra trước giây thứ 5, "giá phải trả" lộ trước giây thứ 10.**
5. **Twist phải nhìn thấy trong MỘT hình.** Nếu phải giải thích bằng lời thì twist chưa đủ mạnh.
6. **Nhân vật thắng vì yếu điểm của nó**, không vì mạnh lên. Câu cuối gọi lại luật 1 câu.
7. **Máy quay có lý do.** Mỗi take ghi kèm `why:` — không có lý do thì cắt bỏ.
8. **Ánh sáng: một mặt trời** chếch trước ~40°, key ấm / fill lạnh; với nhân vật Roblox phải lệch trục camera ~45° và thêm đèn sau, nếu không mặt bị bệt.
9. **Giọng là vua.** Bed nhạc thấp hơn giọng 10–15 dB; master **−14 LUFS và true peak ≤ −1 dBTP** — nay do `measurement/tools/master_audio.py` (và `mix_audio.py`) thực thi, không chỉ là câu trong tài liệu. Caption 1–3 từ in đậm viền tối, từ khoá tô vàng. **Nhớ master cả file render**, không chỉ file mix.
10. **Không chép.** Không cốt truyện, câu thoại, nhân vật, khung hình, thiết kế của kênh nào. Chỉ dùng nhịp điệu và bố cục đo được. `script_check.py` so 5-từ-liền để chặn đạo văn.
11. **QA có ngưỡng.** Điểm đo được 70% + điểm mắt người 30%, mục tiêu ≥ 85/100; dưới ngưỡng thì sửa chứ không xuất bản.

---

## 5. Nếu làm video **tiếng Việt** (mặc định của bạn)

Gói v3 đo trên **tiếng Anh**. Ba chỗ phải đổi, và phải **đo lại**, đừng suy ra:

- **Đơn vị từ.** 1 "word" tiếng Anh ≈ 1.6–2 âm tiết; 1 "tiếng" Việt = 1 âm tiết. Nên cùng một quỹ thời gian, số *tiếng* Việt cần nhiều hơn số *từ* Anh khoảng 1.6–2 lần. Quỹ 2:00–2:15 với 3–5 nhịp chỉ có nhạc: khoảng **300–380 từ tiếng Anh** ⇒ **~500–700 tiếng Việt**. Đây là **suy luận**, chưa đo — hãy đếm bằng `measurement/tools/align.py` + `voice_check.py` trên bản đọc thử 20 giây đầu rồi khoá lại con số cho dự án.
- **Caption.** Tiếng Việt có dấu, cùng số ký tự chiếm chỗ rộng hơn; giữ 1–3 từ nhưng hạ cỡ chữ và đo lại độ tràn bằng `qa_score.py` (nó đo cả băng caption).
- **Câu ngắn.** Luật "một câu ≤ 12 từ" tính theo từ Anh; tiếng Việt nên đổi thành **≤ 16–18 tiếng/câu** để giữ cùng độ dài đọc.

- **Tốc độ đọc.** 188 wpm là mốc của **bản thu gốc**; sau mẹo giọng Roblox (×1.25) mốc là **235 wpm** (204–240). Kiểm bằng `voice_check.py --style roblox` cho giọng đã xử lý, `--style legacy` cho bản thu thô. Đừng lấy 188 chấm giọng đã x1.25 — nó sẽ báo sai mọi giọng đúng.

Phần còn lại (nhịp hit, số cảnh, tỉ lệ máy quay động, bố cục, ánh sáng) **dùng nguyên** — nó là hình ảnh, không phải ngôn ngữ.

---

## 6. Cảnh báo kỹ thuật (đọc trước khi tin gói)

- **Cổng kiểm hình học chưa "nhìn thấy" nhân vật Roblox.** `code/src/engine/ENGINE.md` ghi rõ: các cổng LOGIC/FLOOR/CAMIN/CAMFACE/CROP/OCCL/FGBLOCK đếm lỗi trên hình khối; nhân vật Roblox là "swap" (bộ `chars` vs `chars_full`) nên có lỗi lọt qua cổng. Đừng coi "0 lỗi cổng" = "hình đúng". Luôn xem contact sheet bằng mắt.
- **Số phiên bản lệch**: `code/package.json` = 3.0.0, `code/src/engine/VERSION` = `v2`. Không phải lỗi — `VERSION` là phiên bản *engine*, `package.json` là phiên bản *kit*.
- **Công cụ Python cần thư viện ngoài**: `numpy`, `cv2` (opencv), `imageio_ffmpeg`, `faster_whisper` (cho `align.py`). Không có thì `qa_score.py`/`align.py`/`voice_check.py` không chạy. **Ngoại lệ: `master_audio.py` chỉ dùng thư viện chuẩn** — đo loudness/true peak và master WAV mà không cần cài gì. Xem `measurement/README.md` §4bis (3 mức 0 MB / 300 MB / 1.1 GB).
- **Đã sửa ở bản 1.1** (chi tiết + số đo: `docs/SUA-LOI-2026-12-22.md`): mix giờ tự master −14 LUFS / −1 dBTP (trước là −11.2 LUFS, true peak +0.2 dBTP); `voice_check` có `--style roblox` (235 wpm) thay vì chỉ 188; `script_check` có `--seconds` + họ `roblox`; `tighten_pauses` không còn crash khi không có pause; `mouth.py` dùng được ffmpeg của `imageio-ffmpeg` và có `--calib` để tái lập.
- **Audio của phim mẫu 02 đang clip** (đo: −14.4 LUFS nhưng **+2.3 dBTP**, vì engine gắn 2 track ở unity): nếu bạn render lại, hãy master file render bằng `master_audio.py`.
- **`1.rar` chứa một bản `.skill` trùng byte** với tệp `blocky-3d-story-video.skill` ở thư mục gốc repo (sha256 `9a70b2bf…eb1c`). Bản hợp nhất **không** chép lại lần nữa.
- **`2.rar` chứa `animated-shorts-kit.zip`** mà 125/125 tệp bên trong giống hệt thư mục đã giải nén ⇒ đã bỏ zip, giữ thư mục.
- **Không có gì trong gói này là "chạy được ngay trong Studio"**. Không có file `.rbxlx`, không có script Luau. Đó là lựa chọn có chủ ý: xem mục 2-C.

---

## 7. Bản quyền & an toàn

- Âm thanh: 10 tiếng trong `extra-sounds/` là **CC0**, giấy tờ ở `credits.json` (trong `1.rar`). 18 tiếng còn lại do tác giả gói cũ đóng gói — dùng trong dự án của bạn, đừng bán lại nguyên bộ.
- Nhân vật/thị trấn Roblox trong `library/` là **dữ liệu mô tả** (tên, tỉ lệ, màu), không phải asset tải về. Tự dựng lại theo mô tả.
- Truyện: mỗi video một truyện gốc. `script_check.py` chỉ kiểm được trùng 5 từ liền; phần "không chép ý tưởng/khung hình" là việc của bạn.

---

*Bản hợp nhất dựng ngày 2026-12-22. Mọi con số trong gói đều truy được về một tệp hoặc một phép đo — nếu bạn thấy con số nào không có nguồn, coi như nó sai và đo lại.*
