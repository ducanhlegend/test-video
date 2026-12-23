# BIÊN BẢN HỢP NHẤT — `1.rar` + `2.rar`

Ngày: 2026-12-22 · Phạm vi: chỉ trong `roblox video skill part 2/` · Không sửa, không xoá hai tệp RAR gốc.

---

## 0. Tóm tắt một đoạn

`2.rar` là **bản mới hơn, đúng chuẩn hơn, và là bản duy nhất có nội dung Roblox**. `1.rar` là **thế hệ trước** của cùng một tác giả/phong cách (skill `blocky-3d-story-video`), nhưng nó chứa **một bộ công cụ đo bằng số** và **một bộ âm thanh** mà `2.rar` không có. Vì vậy bản hợp nhất **lấy `2.rar` làm thân** và **ghép phần đo + âm thanh của `1.rar` vào dưới dạng mô-đun `measurement/` + `sounds/`**, không trộn hai engine.

---

## 1. Cách làm (để bạn kiểm lại được)

1. Sandbox không có `unrar`/`7z`/`bsdtar`; RAR5 không mở được bằng `7zip-bin` (p7zip 16.02). Đã giải nén bằng `node-unrar-js` (WASM) — không cài gì vào máy bạn.
2. Mọi tệp văn bản của cả hai gói đã **đọc hết** (không đọc lướt): 2.rar = 8 tệp `references/` + 7 tệp `references/roblox/` + `SKILL.md` + `MASTER_PROMPT.md` + `README.md` + `CODE_README.md` + `ENGINE.md` + `CHARACTERS.md` + `ENVIRONMENTS.md`; 1.rar = `SKILL.md` + 10 tài liệu `references/` + đọc đầu mục (docstring) của 12 công cụ Python + `lab/`.
3. Kiểm trùng **bằng SHA-256 từng tệp**, không bằng tên hay kích thước.
4. Chỉ sau đó mới chép. Tệp nào không chắc là khác nhau thì **giữ**, và ghi lý do ở §4.

---

## 2. Hai gói là gì

| | `1.rar` | `2.rar` |
|---|---|---|
| Số tệp | **13** (13 MB — 10 tệp là WAV) | **128** (4.2 MB) |
| Tên gói | `blocky-3d-story-video.skill` (2,287,798 B, 103 mục bên trong) | `animated-shorts-kit` v3 (thư mục 125 tệp) + `MASTER_PROMPT.md` |
| Thế hệ | cũ — pipeline Remotion thuần, chưa có Roblox | mới — `package.json` 3.0.0, engine `VERSION v2`, nhật ký engine tới **2026-11-29** (ngày thêm nhân vật Roblox) |
| Phong cách | 1 phong cách "blocky story" + 8 look ánh sáng | **2 phong cách không trộn**: Ricks Clips (45–65 s) và Roblox "In this town…" (60–160 s) |
| Bối cảnh | 9 set code (aerialKingdoms, courtyard, kitchen, nightField, tabletPlaza, townStreet, volcano…), 1 trong 9 là cảnh trên không | thị trấn 400 m + 54 nhà + 2 ngã tư + cửa hàng + nhà đầy đủ + xe kem, **7 chế độ sáng rbx** |
| Nhân vật | nhân vật khối tự do | **10 nhân vật Roblox × 12 biểu cảm** + 34 nhân vật Ricks Clips |
| Kiểm tra | `qa_score.py` chấm **sau** khi render, so với profile video chuẩn | **7 cổng cứng chạy từng khung** trước khi render (LOGIC/FLOOR/CAMIN/CAMFACE/CROP/OCCL/FGBLOCK) |
| Đo lường | **có, rất mạnh**: script_check (5-từ n-gram), align (Whisper), voice_check, tighten_pauses, qa_score 8 hạng mục, profile.json, lessons | không có công cụ đo, chỉ có **số liệu đã đo sẵn** (61 short, 13 clip) |
| Âm thanh | 18 tiếng "dấu câu" + **10 tiếng CC0** + credits.json | không có tệp âm thanh (chỉ luật) |
| Roblox | **0 lần nhắc** | toàn bộ `references/roblox/R1–R7` |
| MCP/Studio | không | không (render bằng Three.js trong Remotion) |

---

## 3. Bên nào đúng / chuẩn hơn — theo từng chủ đề

| Chủ đề | Chuẩn | Vì sao |
|---|---|---|
| Truyện & nhịp hit | **2.rar (R1)** | đo trên **61 short của 4 kênh**, có 4 dấu hiệu phân biệt hit/flop, có "shock test"; gói cũ dựa trên 10 video của 1 kênh |
| Câu chữ / độ dài script | **hoà** | 2.rar cho luật định lượng (≤12 từ/câu, nói trước 5 s); 1.rar cho **công cụ** kiểm (370–435 từ, n-gram chống đạo văn, house phrases) |
| Máy quay | **2.rar (R2 + 03)** | DSL `K(time,[pos],size,azimuth,elevation,fov,{push,move,lead,dur})` + `why:` bắt buộc + hồ sơ riêng từng kênh; gói cũ chỉ có "93–96 % khung có chuyển động" của một kênh |
| Nhân vật | **2.rar (R3 + library/roblox)** | 10 nhân vật × 12 biểu cảm, có rig, có lỗi mặt bệt + cách sửa |
| Ánh sáng | **2.rar (R4 + 07 + 08)** | 7 preset `rbx*` theo giờ + 3 lỗi đèn đã biết của Roblox (bóng xám, nắng trắng, đèn đôi trong nhà) |
| Bối cảnh / thế giới | **2.rar (R5 + R7)** | thị trấn có bảng kê thành phần + quy trình tự dựng nơi không có sẵn |
| Tiếng & giọng | **2.rar cho cách làm, 1.rar cho dụng cụ** | pitch ×1.36 / speed ×1.25 / ~200 Hz / −14 LUFS (2.rar) + align + voice_check + tighten_pauses + mix_audio (1.rar) |
| QA | **cả hai, chia vai** | cổng hình học (2.rar) chạy **trước** render, bắt lỗi cấu trúc; qa_score (1.rar) chạy **sau** render, bắt lỗi thống kê so với video chuẩn. Không thay thế nhau |
| Máy render | **2.rar** | engine đang chạy, 4 video mẫu gồm 1 phim hoàn chỉnh; engine gói cũ (3.2 MB, 9 set) là bản trước và không có Roblox |
| Tài liệu cho AI | **2.rar (MASTER_PROMPT + 05_AGENT_TEAM)** | prompt copy-paste cho 6 vai, đã dùng thật cho 6 phiên bản video |
| Dùng với Roblox Studio / MCP | **không bên nào** | cả hai đều không có một dòng Luau nào → tôi viết thêm `docs/STUDIO-MCP-BRIDGE.md`, **ghi rõ là tài liệu mới của bản hợp nhất**, không phải của tác giả gói |

---

## 4. Trùng lặp đã bỏ (bằng chứng SHA-256)

### 4.1 Trùng giữa hai gói / với repo
| Tệp | Bằng chứng | Xử lý |
|---|---|---|
| `1.rar/blocky-3d-story-video/blocky-3d-story-video.skill` | sha256 `9a70b2bfaadd8b370525038fe3b1c006f8ea0da6ab5db7465b6efbb106a4eb1c`, 2,287,798 B — **giống hệt** `blocky-3d-story-video.skill` ở thư mục gốc repo | Không chép vào gói hợp nhất. Tệp ở thư mục gốc **không bị xoá** (ngoài phạm vi được phép) |
| `2.rar/…/animated-shorts-kit.zip` | 125/125 tệp bên trong **giống hệt byte** thư mục `animated-shorts-kit/animated-shorts-kit/` | **Bỏ zip**, giữ thư mục (đã thành thân của gói hợp nhất) |
| 18 tệp `template/sfx/*.wav` (1.rar) | Không có bản sao trong 2.rar; nhưng **không chép** để tránh nhân bản khối nhị phân | Chỉ ghi **danh mục + sha256** ở `sounds/INDEX.md`; tệp gốc vẫn nằm trong `1.rar` |

### 4.2 Trùng bên trong `2.rar` (13 nhóm / 34 tệp)
| Nhóm | Xuất hiện ở | Kết luận |
|---|---|---|
| `ENGINE` | 5 thư mục video + `code/src/engine/` | cùng một nhật ký engine → chỉ giữ bản của engine |
| `tsconfig.json` | 5 thư mục video | cấu hình lặp → giữ (mỗi video cần để chạy độc lập), ghi nhận là trùng |
| `VERSION` | 4 thư mục video | như trên |
| `look.ts`, `set.tsx`, `solids.ts`, `stage.ts`, `takes.ts`, `timeline.ts` | `01_example` == `_template` | `01_example` là bản sao của `_template` → **giữ cả hai** (mẫu chạy được + khung trống), ghi nhận trùng |
| `mouth.ts`, `solids.ts`, `stage.ts`, `timeline.ts` | `02_roblox_midnight` == `04_roblox_day_house` | như trên |

**Vì sao không xoá 34 tệp này:** chúng là tệp *cấu hình/wiring* của từng dự án video độc lập. Xoá đi thì video mẫu không chạy được nữa — cái mất lớn hơn cái được. Đây là "trùng có chức năng", khác với zip-trùng-nội-dung ở §4.1 (thứ thuần tuý dư thừa). Tổng dung lượng 34 tệp này **< 200 KB**.

### 4.3 Không phải trùng (đã kiểm, đừng gộp)
- `code/src/engine/chars/` vs `chars_full/`: `charparts.ts`, `faceLight.ts`, `rig.tsx` **khác nhau** — `chars_full` là bản "swap" có chi tiết, cần cả hai.
- `01_example` vs `02_roblox_midnight` vs `03_roblox_10s`: khác nhau về nội dung dù cùng bộ khung.

---

## 5. Xung đột số liệu — và bên nào thắng

| # | Xung đột | 1.rar | 2.rar | Quyết định |
|---|---|---|---|---|
| 1 | Độ dài cảnh trung bình | **~1.5 s**, 93–96 % khung có chuyển động, "không ease" | theo kênh: Noobified **1.8–2.1 s** (25–40 % khung động), R6Rants **1.1–1.6 s** (gần như tĩnh, push nhỏ), SensBlox **3.5–4.7 s** (75–90 % động); Ricks ~4.2 s, 13 dissolve | **2.rar thắng** vì tách theo kênh. Con số 1.5 s của gói cũ là hồ sơ của **một** kênh cắt nhanh; dùng nó cho video Roblox 2 phút sẽ ra "máy giật". Quy tắc: chọn 1 kênh → bám hồ sơ kênh đó |
| 2 | Số từ cho 2 phút | 370–435 từ @ 188 wpm | 2.3–2.8 từ/giây **tính cả video** ⇒ 2:00 ≈ 276–336 từ, 2:40 ≈ 368–448 | **Không xung đột thật**: 1.rar đếm theo "đang nói", 2.rar đếm "cả video" (có nhịp chỉ nhạc). Cách dùng: đặt mục tiêu **300–380 từ** cho 2:00–2:15 với 3–5 nhịp cảnh-đắt, rồi **đo lại bằng align/voice_check** |
| 3 | Caption | 1 từ/khung ở 71 % chiều cao | 1–3 từ, in đậm viền tối, ~70 % chiều cao, từ khoá vàng; kênh nhanh dùng 1 từ, kênh chậm 2–5 | **2.rar thắng** (có phân biệt theo kênh), giữ con số 71 % của 1.rar làm giá trị đo được của video chuẩn |
| 4 | Biểu cảm nhân vật | không có | **12** | Dùng 12 của kit. (Bản phân tích video YouTube trước đây của tôi nói 23 — đó là đếm *loại* biểu cảm trên màn hình, không phải số rig có sẵn; kit là sự thật thi hành được.) |
| 5 | Ngưỡng "đạt" | ≥ 85/100 (70 % đo + 30 % mắt) | "0 lỗi cổng" | **Không thay thế nhau**: 0 lỗi cổng là điều kiện *cần*; 85/100 là điều kiện *đủ* về phong cách |
| 6 | Khoảng lặng | median ≤ 0.36 s, `tighten_pauses.py` kéo về 0.36 | không nêu | Giữ 0.36 s làm mặc định cho phong cách cắt nhanh; video Roblox nhịp chậm (SensBlox) thì **đo lại**, đừng siết |
| 7 | Mức bed nhạc | `mix_audio.py --bed-db 7` ⇒ bed **−7 dB** dưới giọng | bed thấp hơn giọng **10–15 dB** | **2.rar thắng cho video Roblox** (horror cần nhiều khoảng tối). Dùng −10…−12 dB; giữ −7 dB cho phong cách blocky cắt nhanh của gói cũ |

---

## 5bis. Tài liệu **mới** của bản hợp nhất (yêu cầu bổ sung 2026-12-22)

| Tệp | Vì sao có |
|---|---|
| `docs/KHONG-CAI-DAT.md` | Người dùng: ổ C:/D: gần đầy, **không được để AI cài Node/Python/ffmpeg/npm/pip/model… lên máy**. Tệp này là "luật 0": danh sách cấm, chi phí đĩa thật (1.5–2.5 GB nếu làm đủ bộ), bảng **việc → có cần cài không → cách làm không cài → mất gì** (7/10 việc không cần cài), 3 câu dán cho AI (bản ngắn, bản cho AI nối Studio MCP, bản khi AI vẫn đòi cài), quy tắc cài có kiểm soát (ổ ngoài, `--prefix`, cache ra ngoài, dọn `out/`) |
| Luật 0 được nhắc ở **4 cửa** | `README-VI.md` §0 (đầu tệp), `SKILL.md` (phần bổ sung, nói rõ "đứng trên mọi hướng dẫn khác"), `docs/STUDIO-MCP-BRIDGE.md` (mục 0 của phần an toàn + trong khối prompt dán cho AI nối Studio), `docs/CAI-DAT-VA-CHAY.md` (cảnh báo đầu tệp) và `measurement/README.md` |

## 6. Đã giữ nguyên vẹn gì

- `SKILL.md`, `MASTER_PROMPT.md`, toàn bộ `references/`, `code/`, `library/`: **chép nguyên byte** từ v3. Chỉ **thêm một mục ngắn ở cuối `SKILL.md`** (ghi rõ "Bổ sung của bản hợp nhất") để AI biết có `measurement/` và `docs/` — phần văn bản gốc phía trên không sửa một chữ.
- `README.md` của v3 đổi tên thành **`README-EN-v3.md`** để không tranh chỗ với `README-VI.md`; nội dung nguyên vẹn.
- Tài liệu của 1.rar: chép nguyên byte vào `measurement/docs/`, đổi tên chỉ khi trùng tên (`SKILL.md` → `SKILL-cu-blocky.md`, `lessons.md` → `LESSONS-tu-du-an-cu.md`, `target/profile.json` → `lab/profile-mau.json`) — đổi tên được ghi lại ở đây và trong `measurement/README.md`.

## 7. Đã bỏ gì (và vì sao)

| Bỏ | Vì sao |
|---|---|
| `animated-shorts-kit.zip` (trong 2.rar) | trùng 125/125 tệp (§4.1) |
| Bản `.skill` 2.29 MB trong 1.rar | trùng byte với tệp ở thư mục gốc repo; và nội dung đã được giải nén, chọn lọc |
| **Engine của gói cũ** (`template/src/engine`, 9 set, 3.2 MB TS/TSX) | thế hệ trước, không có Roblox, không tương thích engine v2; giữ lại chỉ làm AI chọn nhầm |
| `template/scripts/*.ts` của gói cũ (`storyboard.ts`, `sheet-props.ts`, `build-video.ts`, `validate.ts`) | gắn chặt vào engine cũ (import đường dẫn cũ) → chết nếu không có engine đó |
| 18 + 10 tệp WAV (12 MB) | nhân bản khối nhị phân; đã có danh mục + sha256, tệp gốc nằm trong `1.rar` |
| `template/public/fonts/Poppins-*.ttf` | engine v3 tự tải font qua npm; font cũ chỉ dùng cho engine cũ |
| `template/package.json`, `requirements.txt`, `tsconfig.json` của gói cũ | thuộc engine cũ; `measurement/README.md` ghi rõ cần cài gì cho 12 script Python |

---

## 8. Kiểm chứng sau khi dựng

```
1.rar :   13 tệp / 13 MB   (1 .skill 2.29 MB + 10 WAV + credits.json + README.txt)
2.rar :  128 tệp / 4.2 MB  (125 tệp kit + zip trùng + README.md + MASTER_PROMPT.md)
Hợp nhất: 174 tệp / 3.1 MB (sau bản 1.1: +master_audio.py, +docs/SUA-LOI, +4 tệp giấy tờ âm thanh)  ← nhỏ hơn tổng vì bỏ zip trùng, .skill trùng, engine cũ, WAV
```

Lệnh tự kiểm (chạy trong `roblox video skill part 2/HOP-NHAT-roblox-video-skill/`):

```bash
find . -type f | wc -l                       # 173
du -sh .                                     # ~3.0M
python3 measurement/tools/script_check.py measurement/example/script.txt   # thử bộ đo (cần numpy…)
```

**Kết quả kiểm tự động đã chạy (2026-12-22):**
- `SKILL.md`: **125/125 tệp của v3 khớp byte** với bản gốc; chỉ `SKILL.md` khác — vì có **thêm 1 mục ở cuối**, phần gốc 3,611 B còn nguyên ở đầu tệp (đã kiểm bằng so chuỗi tiền tố).
- **31/31 tệp nhập từ `1.rar` khớp byte** với bản gốc (đổi tên 3 tệp, ghi ở `measurement/README.md`).
- Quét SHA-256 toàn gói: **13 nhóm trùng còn lại**, tất cả đều là nhóm ở §4.2 (wiring của 5 dự án video) — không còn tệp nào trùng nội dung ngoài dự kiến.

---

## 8bis. Đính chính bản 1.1 (2026-12-22)

Một AI nối Studio qua MCP đã dùng gói này và báo 5 lỗi; vòng kiểm chéo của tôi xác nhận 5/5 (một điểm tôi
từng kết luận sai: **sample peak ≠ true peak** — xem dưới) và tìm thêm 7 điểm. Chi tiết + số đo:
**`docs/SUA-LOI-2026-12-22.md`**.

| Báo cáo | Kết luận | Đã sửa |
|---|---|---|
| Mix −11.2 LUFS, đỉnh +0.2 dBFS | **Đúng** — tái lập chính xác bằng ffmpeg ebur128. Gói không có tầng master nào | `master_audio.py` (mới) + `mix_audio.py` tự master: **−14.00 LUFS / −2.10 dBTP** |
| Giọng 232 wpm (mốc 188) | **Đúng số**, nhưng giọng **hợp lệ**: 231.7 wpm ÷ 1.25 = 185.4 = đúng mốc 188 trước mẹo giọng | `voice_check.py --style roblox` (235, 204–240) |
| script_check báo 7 mục | **Đúng**, lỗi thiết kế: ranges cứng cho mẫu 2 phút, không có họ Roblox | `--seconds`, `--family roblox` |
| Tên "Leo" đã dùng trong mẫu | **Đúng** — và phim mẫu của gói cũng dùng Leo 4 lần | hạ thành WARN + `--allow-names` |
| `tighten_pauses` nổ cuối, vẫn ghi tệp | **Đúng từng chi tiết** — dòng 47 `max()` rỗng, sau khi ghi tệp ở dòng 45 | guard + exit 0 |
| Lip sync sinh lại lệch | **Đúng, và giải thích được**: `mouth.ts` ship từ `voice.wav` (không có trong gói), đầu vào còn lại là mp3 đã qua loudnorm; chuẩn hoá theo percentile toàn tệp | ffmpeg dự phòng, `--calib` tái lập giống hệt |

**Chỗ tôi sai ở lượt trước:** tôi nói "mixer không thể cho đỉnh trên 0 dBFS". Đúng với *sample peak* (code chặn
0.97 = −0.26 dBFS) nhưng **sai với true peak** — đo 4× oversample ra **+0.20 dBTP**. Con số của AI là true peak,
và nó đúng.

**Phát hiện thêm (chưa ai báo):** audio của phim mẫu do engine render ra **−14.4 LUFS / +2.3 dBTP** — clip 2.3 dB,
vì `render/Video.tsx` gắn 2 track `<Audio>` ở unity. Không sửa engine (ngoài phạm vi, cần render lại mới kiểm),
nhưng đã ghi cảnh báo + cung cấp bước master cho file render.

## 9. Điều bản hợp nhất **chưa** làm được (nói thẳng)

1. Không render được video Roblox *thật* (không có asset Studio). Nó dựng lại bằng khối — đúng phong cách, nhưng không phải footage in-game.
2. Không có cầu nối tự động sang Studio MCP: `docs/STUDIO-MCP-BRIDGE.md` là **quy trình + spec**, AI nối Studio vẫn phải tự viết Luau theo spec đó.
3. Các con số đo trên **tiếng Anh và video 9:16 của kênh tham chiếu**. Video tiếng Việt phải đo lại 3 chỗ (xem `README-VI.md` §5).
4. Chưa kiểm được `qa_score.py`/`align.py` trong sandbox này (thiếu `cv2`, `faster_whisper`, `ffmpeg`) — docstring đã đọc, nhưng **chưa chạy thử**.
