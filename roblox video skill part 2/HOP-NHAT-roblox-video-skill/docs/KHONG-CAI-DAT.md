# LUẬT 0 — KHÔNG CÀI ĐẶT GÌ LÊN MÁY TÔI

> **Đọc mục này trước mọi mục khác.** Áp dụng cho *mọi* AI: AI trong chat, AI nối Roblox Studio qua MCP, AI viết code, AI "trợ lý kỹ thuật".
> Lý do: **ổ C: và D: của tôi gần đầy.** Không phải vấn đề kỹ thuật, mà là vấn đề không được phép.

---

## 1. Một câu gốc

**Được đọc, được tính, được viết văn bản. Không được cài, không được tải, không được ghi tệp lớn — trừ khi tôi đồng ý rõ ràng bằng lời, cho đúng việc đó, đúng lúc đó.**

"Đồng ý rõ ràng" = tôi trả lời "ừ, cài đi" cho **đúng một việc**. Không suy ra thành đồng ý cho việc tiếp theo.

---

## 2. Danh sách CẤM (mặc định)

Kể cả khi AI thấy "tiện" hoặc "cần để chạy":

| Cấm | Ví dụ cụ thể |
|---|---|
| Cài trình chạy / môi trường | **Node.js**, **npm**, **Python**, pip, **ffmpeg**, Git, Rojo, .NET, Visual C++ Redistributable, WSL |
| Cài trình quản lý gói | winget, choco, scoop, brew, apt |
| `npm install` / `npm i` / `npx` tải gói | tạo `node_modules` **600 MB – 1 GB** |
| `pip install` | numpy, opencv, imageio-ffmpeg, **faster-whisper** (kéo model thêm **500 MB – 1 GB**) |
| Tải model AI / trọng số | Whisper, TTS cục bộ, model nhận ảnh |
| Tải installer / bản build sẵn | `.msi`, `.exe`, `.dmg`, `.tar.xz`, `.zip` của công cụ |
| Tải Chromium/Puppeteer của Remotion | ~150–200 MB trong cache |
| `git clone` kho lạ | (repo này thì được — đã có sẵn) |
| Cài extension / plugin vào Studio | trừ khi tôi chỉ định đúng plugin đó |
| Tạo cache, thư mục tạm lớn, `out/` nhiều bản render | mỗi bản Full HD ~50–200 MB |
| Đổi biến môi trường hệ thống, sửa PATH, đổi quyền | kể cả "chỉ để chạy thử" |

**Được phép mà không cần hỏi:** đọc tệp, đọc cấu hình, `node -v` / `python --version` / `ffmpeg -version` (**chỉ để kiểm tra đã có gì**, không cài), tính toán, viết văn bản vào thư mục dự án.

---

## 3. Chi phí đĩa thật (để AI không nói "nhẹ lắm")

| Việc | Dung lượng | Ghi chú |
|---|---|---|
| Node.js LTS | ~100 MB | cài vào ổ hệ thống |
| `npm install` cho `code/` | **600 MB – 1 GB** | Remotion + three + react |
| Chromium của Remotion | ~150–200 MB | trong cache, khó thấy |
| Python + numpy + opencv + imageio-ffmpeg | ~250–350 MB | đủ cho `qa_score.py` |
| faster-whisper + model `small` | **500 MB – 1 GB** | đủ cho `align.py`, `voice_check.py` |
| Một bản render Full HD 1080×1920 | 50–200 MB | `out/` giữ hết các bản `_b`, `_c`… |
| **Tổng nếu làm đủ bộ (render + tiếng)** | **≈ 1.5 – 2.5 GB** | chưa tính Roblox Studio và place |

Nếu ổ còn < 3 GB: **không cài gì cả.** Xem §4.

---

## 4. Làm được gì khi KHÔNG cài gì

Tin tốt: **phần lớn giá trị của gói này không cần cài.** Kịch bản, truyện, shot list, ánh sáng, bố cục — tất cả là *văn bản và số*, AI làm được ngay trong chat.

| Việc | Cần cài? | Cách làm không cần cài | Mất gì |
|---|---|---|---|
| Truyện, logline, 10 nhịp, twist | Không | `R1_STORY.md` + AI viết | không |
| Kịch bản + **đếm từ / độ dài câu / quỹ thời gian** | Không | dán script vào chat, AI đếm từng câu; hoặc đếm bằng Word/Google Docs | không — phép tính đơn giản, AI làm chính xác |
| Kiểm trùng 5 từ với mẫu | Không | AI so bằng mắt + mục "5 từ liền" trong `measurement/docs/script-rules.md` | yếu hơn `script_check.py` (không có vân tay 10 video) |
| Shot list + `why:` cho từng cảnh | Không | `R2_DIRECTING.md`, AI viết bảng | không |
| Bảng ánh sáng theo giờ | Không | §2 của `STUDIO-MCP-BRIDGE.md` (đã quy đổi sẵn) | không |
| Dựng cảnh trong Studio + chụp ảnh duyệt | Không | MCP đọc/ghi scene, chụp ảnh | không |
| Đo nhịp/độ dài cảnh của video tham chiếu | Có (Python+ffmpeg) | xem ở tốc độ 0.25×, đếm cảnh trong 20 giây đầu rồi nhân lên; hoặc dùng công cụ có sẵn trên máy | sai số ~10–15 %, đủ để chốt cột kênh |
| **Mốc từng từ** (caption khớp tiếng) | **Có** | nghe và đánh dấu mốc **từng câu**; caption theo cụm 1–3 từ, tự canh; hoặc phụ đề tự động của app điện thoại (**cân nhắc: tệp rời khỏi máy**) | caption lệch ~0.1–0.2 s, phải canh tay |
| Trộn giọng + nhạc + hiệu ứng | Có (numpy) | làm trong app **đã có sẵn** trên Windows (Clipchamp) hoặc CapCut trên điện thoại | không có `mix_audio.py`, nhưng tai người vẫn kiểm được |
| Chấm QA 100 điểm | Không | dùng bảng trọng số trong `measurement/README.md` §2, chấm bằng mắt theo checklist | không có số tự động, nhưng 30 % điểm vốn là mắt người |
| **Đo loudness / true peak + master về −14 LUFS** | **Không** | `measurement/tools/master_audio.py` — **chỉ dùng thư viện chuẩn Python**, chạy ngay, không cài gì | không (đã khớp ffmpeg ebur128 tới 0.02 dB) |
| Render MP4 bằng engine v3 | **Có (bắt buộc)** | ❗ không có thay thế tương đương | xem §5 |

Quy tắc: **nếu AI nói "cần cài X để làm Y", hãy bắt nó trả lời trước: "không cài thì làm Y bằng cách nào, và mất gì?"** 7/10 lần câu trả lời là "làm tay được".

---

## 5. Nếu buộc phải cài (render) — quy tắc có kiểm soát

Chỉ khi bạn **chủ động** muốn render bằng `code/`:

1. Kiểm tra trống: cần **≥ 3 GB** thật (không phải "còn 3 GB" mà Windows báo).
2. Cài vào **ổ còn trống** hoặc **ổ ngoài / USB**, không cài vào C: mặc định:
   - Node: tải bản `.zip` (không cài), giải nén ra ổ ngoài, thêm vào PATH của **phiên** đó.
   - `npm install --prefix D:\…\code` để `node_modules` nằm ngoài C:.
3. Đặt cache ra ổ ngoài: `REMOTION_CACHE_DIR`, `TEMP`, `TMP`, `PIP_CACHE_DIR` trỏ về ổ ngoài.
4. Render **Preview 540×960** trước; chỉ Full HD khi đã duyệt bằng contact sheet.
5. Dọn sau khi xong: `node_modules`, `out/`, cache. Giữ lại **mã nguồn** (nhỏ).
6. Gỡ đúng cách AI đã cài (nó phải nói rõ đường dẫn và cách gỡ **trước** khi cài).

Nếu không đủ chỗ: render trên **máy khác**, hoặc bỏ render và chỉ dùng đường **Animatic** (ảnh chụp từ Studio, §7 của `STUDIO-MCP-BRIDGE.md`).

---

## 6. Ba câu dán cho AI (chọn 1)

### 6.1 Bản ngắn — dán ở đầu mọi cuộc trò chuyện
```
LUẬT 0: Ổ C: và D: của tôi gần đầy. KHÔNG được cài đặt, tải, hay ghi bất cứ phần mềm/gói/tệp lớn nào
lên máy tôi (Node.js, Python, pip, npm install, ffmpeg, winget/choco, model AI, Chromium, plugin Studio...).
Chỉ được: đọc tệp, đọc scene Studio, tính toán, viết văn bản.
Trước khi làm bất cứ việc gì có thể ghi/tải/cài: DỪNG LẠI, nói rõ (1) cần gì, (2) tốn bao nhiêu MB, (3) làm được
không cần cài hay không, (4) cách gỡ — rồi chờ tôi đồng ý.
Nếu tôi nói "không", hãy đề xuất phương án không cài.
```

### 6.2 Bản cho AI nối Roblox Studio qua MCP
```
Bạn làm việc với Roblox Studio của tôi qua MCP. Ba luật cứng:
1. CHỈ ĐỌC là mặc định. Ghi scene / chạy Luau / chụp ảnh / upload / đổi quyền: hỏi tôi từng lần.
2. KHÔNG CÀI ĐẶT: không npm/pip/winget/choco, không tải ffmpeg/Node/Python/model/Chromium, không cài plugin,
   không tạo node_modules, không `git clone`, không tải installer. Ổ C:, D: của tôi gần đầy.
   Nếu công cụ bạn định dùng cần cài → coi như KHÔNG có công cụ đó, và nói cho tôi biết bạn đang thiếu gì.
3. KHÔNG tạo Place mới, KHÔNG publish, KHÔNG xoá instance. Mọi ảnh chụp phải nói trước mục đích.
Khi báo cáo: nêu bằng chứng (ảnh chụp, log), đừng nói "đã xong" khi chưa có.
```

### 6.3 Khi AI vẫn đòi cài — trả lời mẫu
```
Không cài. Trả lời 4 dòng: (1) việc này có kết quả gì, (2) bắt buộc cài hay chỉ là tiện, (3) phương án
không cài và mức mất mát, (4) nếu tôi đồng ý cài thì tốn bao nhiêu MB, ghi vào đâu, gỡ thế nào.
Sau đó chờ tôi trả lời. Không tự làm trước.
```

---

## 7. Cái gì trong gói này là "cài được nhưng đừng cài"

| Thành phần | Nếu không cài thì sao |
|---|---|
| `code/` (engine render) | Giữ làm **tài liệu tham chiếu**: đọc `look.ts` để biết số ánh sáng, `takes.ts` để học cách viết take, `check/` để hiểu cổng kiểm. **Không chạy.** |
| `measurement/tools/*.py` | Giữ làm **đặc tả phép đo**: đọc docstring là biết phải đạt ngưỡng gì; tự đo tay theo ngưỡng đó |
| `code/src/engine/tools/timeline.py` | Cần Whisper (nặng) → bỏ, caption làm tay theo cụm |
| `code/src/engine/tools/mouth.py` | Cần ffmpeg: **đã sửa** để dùng bản ffmpeg đi kèm `imageio-ffmpeg` (gói pip ~30 MB, không phải cài ffmpeg hệ thống). Không có gì cả thì bỏ lip sync, dựa vào caption |
| `measurement/tools/master_audio.py` | **Không cần cài gì** — đây là công cụ đo/master duy nhất chạy được trên máy sạch. MP3 cần ffmpeg để giải mã: đổi sang WAV bằng app có sẵn, hoặc dùng `imageio-ffmpeg` |
| `sounds/` | Chỉ là danh mục — tệp WAV vẫn nằm trong `1.rar`, **không giải nén ra ổ nếu không cần** |

---

## 8. Ba điều dễ bị bỏ qua

1. **`npx` cũng là cài.** `npx remotion …` tải gói về máy y như `npm install`. Đừng để AI "chỉ chạy thử".
2. **"Chỉ tải model một lần" là 500 MB–1 GB.** Whisper `small` không nhỏ như tên nó.
3. **`out/` không tự dọn.** Mỗi lần render lại sinh thêm `_b`, `_c`… vài chục–trăm MB. Nếu có render, hẹn trước: giữ tối đa 2 bản, xoá phần còn lại **sau khi bạn duyệt**.

---

*Tệp này là một phần của bản hợp nhất và được nhắc tới ngay đầu `README-VI.md`, `SKILL.md`, `docs/STUDIO-MCP-BRIDGE.md` và `docs/CAI-DAT-VA-CHAY.md` để không AI nào bỏ qua.*
