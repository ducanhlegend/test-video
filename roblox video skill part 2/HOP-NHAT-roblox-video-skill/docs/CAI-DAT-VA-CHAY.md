# CÀI ĐẶT VÀ CHẠY (tiếng Việt)

> ⛔ **Tệp này là tệp DUY NHẤT trong gói nói về cài đặt — và mặc định là KHÔNG cài.**
> Ổ C:, D: của bạn gần đầy: cài đủ bộ (Node + `node_modules` + Python/opencv + Whisper) tốn **1.5–2.5 GB**.
> Trước khi làm theo bất cứ dòng nào dưới đây, đọc [`KHONG-CAI-DAT.md`](KHONG-CAI-DAT.md): ở đó có bảng
> "việc gì làm được mà không cần cài" (kịch bản, đếm từ, shot list, dựng cảnh Studio, chấm QA tay ≈ 70 % giá trị gói này).
> Không có Node/Python/ffmpeg thì gói vẫn dùng tốt — chỉ là không *render* và không *đo tự động*.

Hai thứ khác nhau, đừng lẫn:

- **`code/`** — máy render video (Node + Remotion + Three.js). Nặng, cần cài.
- **`measurement/`** — bộ đo (Python). Nhẹ, chỉ cần `pip install`.

Nếu bạn chỉ muốn **viết truyện / kịch bản / shot list** thì không cần cài gì cả: mở `SKILL.md` → `references/roblox/R1` → `R2`.

---

## 1. Cần gì

| Thứ | Cho việc gì | Bắt buộc? |
|---|---|---|
| **Node.js LTS** (≥ 18, tốt nhất 20/22) | chạy `code/` | chỉ khi render |
| **ffmpeg** | `voice_roblox.sh`, `timeline.py`, `mouth.py`, mọi script Python | khi làm tiếng |
| **Python 3.10+** | `measurement/tools/*`, `code/src/engine/tools/*.py` | khi đo |
| `pip install numpy opencv-python-headless imageio-ffmpeg` | 8 công cụ đo | khi đo |
| `pip install faster-whisper` | `align.py`, `voice_check.py`, `timeline.py` | khi cần mốc từng từ |
| Internet lần đầu | `npm install` + Remotion tải Chromium | khi render |

> ⚠️ **Về dung lượng đĩa (máy bạn đang gần đầy):**
> `code/node_modules` sau khi cài thường **600 MB – 1 GB** (Remotion kéo thêm Chromium ~150 MB vào cache).
> Trước khi `npm install`, kiểm tra còn ≥ 2 GB. Nếu không đủ: cài vào ổ khác (ví dụ `D:\`), hoặc **chỉ dùng `measurement/` + đọc tài liệu**, hoặc render bằng máy khác.
> Đừng để `npm install` chạy khi ổ C: còn < 1 GB — nó sẽ làm hỏng cache và bạn phải xoá đi cài lại.

---

## 2. Cài

```bash
# 1) bộ đo (nhẹ, ~200 MB với opencv)
python3 -m pip install numpy opencv-python-headless imageio-ffmpeg
python3 -m pip install faster-whisper        # chỉ khi cần bắt chữ theo thời gian

# 2) máy render
cd code
npm install                                   # vài phút, tải nhiều
```

ffmpeg: `imageio-ffmpeg` đã mang sẵn một bản ffmpeg cho Python. Riêng `voice_roblox.sh` gọi `ffmpeg` hệ thống — nếu báo "command not found" thì cài ffmpeg (Windows: `winget install Gyan.FFmpeg`, hoặc tải bản build sẵn và thêm vào PATH).

---

## 3. Chạy

**macOS:** nhấp đôi `code/render.command` → chọn video → nó chạy cổng kiểm → chọn Preview/Full HD → ra `code/out/`. Tệp cũ **không bị ghi đè** (tự thêm `_b`, `_c`…).

**Windows / Linux (terminal):**

```bash
cd code
# Windows PowerShell:
$env:VIDEO="02_roblox_midnight"
# Windows cmd:  set VIDEO=02_roblox_midnight
# macOS/Linux:  export VIDEO=02_roblox_midnight

npx tsx --tsconfig src/videos/$VIDEO/tsconfig.json src/engine/check/gates.ts   # cổng kiểm
npx remotion still src/index.ts Preview out/still_$VIDEO.png --frame=60        # 1 khung thử
npx remotion render src/index.ts Preview out/$VIDEO.mp4 --codec h264 --crf 18  # video thật
```

Gói có sẵn `npm run gates` / `npm run preview` / `npm run studio` (xem `code/package.json`) — dùng `VIDEO=…` phía trước. Sửa và xem trực tiếp: `npm run studio`.

**Render trên máy bạn, không render trên cloud.** Sandbox/cloud chỉ đủ cho ảnh tĩnh.

---

## 4. Năm video mẫu — nên xem cái nào trước

| Thư mục | Phong cách | Nội dung | Dùng để |
|---|---|---|---|
| `03_roblox_10s` | Roblox | 10 s, hai nhân vật gặp nhau trên phố ngày, vẫy tay (không lời) | **bắt đầu ở đây** — dựng đúng 10 giây trước |
| `02_roblox_midnight` | Roblox | phim cuối "Midnight Ice Cream", 33 s, phố đêm, xe kem, phòng nhỏ, có giọng + caption + khẩu hình | xem **chuẩn đích** |
| `04_roblox_day_house` | Roblox | cùng truyện nhưng ban ngày, trong nhà đầy đủ + cửa hàng | xem cách đổi look `rbxhouse`/`rbxdayin` |
| `01_example` | Ricks Clips | ví dụ tạp hoá / phố (không lời) | phong cách kia |
| `_template` | Ricks Clips | khung trống | để copy |

---

## 5. Làm video của bạn

1. Copy thư mục gần nhất thành `code/src/videos/05_ten-truyen` (Roblox: copy `03_roblox_10s` cho 10 giây đầu; xem `02`/`04` khi làm truyện đầy đủ).
2. Sửa 6 tệp — đúng thứ tự này:

| Tệp | Sửa gì |
|---|---|
| `timeline.ts` | lời + cảnh (sinh tự động từ bản thu bằng `src/engine/tools/timeline.py`) |
| `stage.ts` | ai đứng/đi ở đâu theo từng khung (Roblox: `ROBLOX(f)`) |
| `takes.ts` | máy quay, **mỗi cảnh một take** `K(...)` — nhớ `why:` |
| `set.tsx` | bộ nào/bối cảnh nào/nhân vật nào, tệp âm thanh, đèn mặt, khẩu hình |
| `look.ts` | ánh sáng theo thời gian (`TOD`) — xem `R4_LIGHT.md` |
| `solids.ts` | hộp va chạm cho các cổng kiểm |
| `VERSION` | tăng mỗi lần render mới (v1, v2…) |

3. `npm run gates` (phải xanh) → `npm run preview` → xem **cả** video → mới render Full HD.

---

## 6. Công cụ đi kèm engine (`code/src/engine/tools/`)

| Tệp | Việc |
|---|---|
| `voice_roblox.sh in.wav out.wav [1.36] [1.25]` | mẹo giọng Roblox: pitch ×1.36, speed ×1.25 |
| `timeline.py script.txt words.json voice.wav timeline.ts` | mốc từng từ (Whisper) → timeline + caption |
| `mouth.py voice.wav mouth.ts` | độ to theo khung → khẩu hình |
| `sheet.py`, `sbs.py` | contact sheet / so sánh cạnh nhau (xem **cả** video bằng ảnh) |
| `stills.mjs`, `stills.sh` | render vài khung rời (dùng được trên cloud) |
| `align.py` | bản đầy đủ hơn của `timeline.py` (khớp từng từ đã viết) |

---

## 7. Lỗi thường gặp

| Triệu chứng | Nguyên nhân / cách sửa |
|---|---|
| `CHECKS FAILED` | đọc dòng lỗi: `FLOOR` = chân/chân bàn không chạm sàn; `CAMIN` = camera ở trong tường; `CROP` = đầu bị cắt mép; `OCCL`/`FGBLOCK` = chủ thể bị che. Sửa `solids.ts`/`takes.ts`/`stage.ts` rồi chạy lại |
| `Cannot find module 'remotion'` | chưa `npm install`, hoặc đang đứng sai thư mục (`cd code` trước) |
| Remotion treo khi tải Chromium | mạng chặn; thử lại, hoặc chép cache `~/Library/Caches/remotion` (mac) / `%USERPROFILE%\AppData\Local\remotion` (win) từ máy khác |
| Render rất chậm / hết RAM | giảm `--concurrency=2`, render `Preview` (540×960) trước |
| `ffmpeg not found` trong `voice_roblox.sh` | cài ffmpeg hệ thống, hoặc sửa script dùng `python3 -c "import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())"` |
| `align.py` báo thiếu `faster_whisper` | `pip install faster-whisper`; máy yếu thì chấp nhận chậm (CPU int8, ~1× thời gian thực) |
| Video ra **trắng/đen** | `look.ts` chọn `TOD` ngoài khoảng giây của video — kiểm mảng `TOD` |
| Mặt nhân vật bệt / tối | thiếu đèn mặt lệch 45° + đèn sau — xem `R3`, `R4` |
| Mở `render.command` không chạy (Windows) | nó là script bash cho Mac; trên Windows chạy các lệnh `npx` như §3 |

---

## 8. Muốn dùng như "skill" cho Claude/ChatGPT?

Cách gọn nhất: nén **cả thư mục này** thành một zip (đuôi `.skill` cũng chỉ là zip):

```bash
cd "roblox video skill part 2"
zip -r roblox-video-skill-merged.skill HOP-NHAT-roblox-video-skill
```

Rồi tải zip đó vào chỗ Claude nhận skill. Không cần nén `code/public` nếu bạn chỉ dùng để viết kịch bản — nhưng nén cả thì vẫn dưới ~3 MB.
