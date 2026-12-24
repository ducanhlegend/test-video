# QUY TRÌNH — 9 CHẶNG (0→8), 8 ĐIỂM DỪNG

> Tệp này là **bản vận hành** của 8 bước trong `SKILL.md`: mỗi chặng có *đầu vào → việc làm → tệp ra → cổng kiểm →
> câu chốt*. Số thứ tự trùng `SKILL.md`, không đánh số lại.
> Tổng thời gian cho một short 60 giây, làm đúng: **60–120 phút** (không tính thời gian chờ công cụ AI sinh ảnh).

Chặng nào có ⛔ là **dừng thật**: trình bày, chờ người dùng trả lời, không làm tiếp.

---

## Chặng 0 — Sáu thông số (5 phút) ⛔

| Hỏi | Mặc định nếu người dùng không trả lời |
|---|---|
| Thời lượng đích: 45 / 60 / 90 s? | 60 s |
| Ngôn ngữ lời kể (và phụ đề)? | tiếng Việt |
| Ngôi kể: 1 / 3 / **trộn**? | trộn, công thức `C→A` |
| Nhân vật: bạn có ý tưởng, hay tôi đề xuất 3 bộ? | đề xuất 3 bộ (`04_NHAN-VAT.md` §6) |
| Đường sản xuất: A / B / C? | A (`docs/ANIMATION-HAY-STUDIO.md`) |
| Chủ đề & cảm xúc đích? | kinh dị nhẹ, kết lạnh |

**Tệp ra:** `templates/story.json` phần `meta`.
**Câu chốt:** *"Tôi ghi: 60 s, tiếng Việt, trộn C→A, nhân vật do tôi đề xuất, đường A, kinh dị nhẹ. Đúng chưa?"*
**Nếu dùng mặc định:** phải nói rõ là đang dùng mặc định, để người dùng có quyền đổi.

---

## Chặng 1 — Ba logline (8 phút) ⛔

Mỗi logline **một câu** ≤ 25 từ, đủ 4 phần: *nhân vật + điều họ muốn + trở ngại + cái giá*.
Ba phương án phải khác nhau **về loại cảm xúc**, không phải ba bản na ná.
Mỗi phương án kèm: câu luật dự kiến · twist mô tả bằng **một khung** · câu kết dự kiến.

**Tệp ra:** `story.json` (`logline`, 3 phương án ghi tạm vào `beats` rỗng).
**Câu chốt:** *"Ba hướng: A cảm giác tội lỗi / B mất mát / C bị theo dõi. Bạn chọn hướng nào?"*

---

## Chặng 2 — Chốt 4 thứ (7 phút) ⛔ — **CỔNG G1**

| Thứ | Yêu cầu | Kiểm bằng |
|---|---|---|
| Luật 1 câu | ≤ 12 từ, nói trước giây 10, gieo đầu – gặt cuối | đếm từ; `script_stats.py --check story` |
| Twist | mô tả được bằng **một khung hình** | nếu cần 2 câu → chưa đạt |
| Cái giá | **một danh từ cụ thể** nhân vật mất | không được là "buồn", "tất cả" |
| Câu kết | ≤ 14 từ, gọi lại luật/chi tiết đầu truyện | đọc to |

**Tệp ra:** `story.json` (`rule_sentence`, `twist`, `cai_gia`, `cau_ket`).
**Câu chốt:** *"Twist nhìn thấy ở cảnh 14: [mô tả 1 khung]. Cái giá: chiếc khăn. Câu kết gọi lại 'phủ khăn'. Duyệt?"*

---

## Chặng 3 — Beat sheet 9 nhịp (10 phút) ⛔

Dùng bảng nhịp ở `01_TRUYEN.md` §2. Điền **giây bắt đầu** cho từng nhịp; tổng = thời lượng đích.
Mỗi nhịp: 1 câu **hành động** + 1 câu **khung hình chính**.

**Tệp ra:** `story.json` phần `beats` (9 mục, có `giay`).
**Câu chốt:** *"9 nhịp, twist ở 48–55 s. Sửa ở đây rẻ nhất — duyệt chứ?"*

---

## Chặng 4 — Sổ ngôi kể (8 phút) ⛔ — **CỔNG G2 (phần 1)**

Điền **phần A** của `templates/voice-ledger.md`: mỗi đoạn một dòng — *giây · ngôi · người kể biết gì ·
đại từ · cầu nối (câu + cắt + tiếng)*.
Chọn công thức trộn trong `02_GIONG-KE.md` §3 — lần đầu **không tự nghĩ công thức mới**.

**Tệp ra:** `voice-ledger.md` phần A + `story.json` phần `mode_plan`.
**Câu chốt:** *"Chuỗi C→A, 1 lần chuyển ở giây 33, cầu nối: 'Đêm thứ ba, tôi tự gỡ' + cắt cứng + whoosh. Duyệt?"*

---

## Chặng 5 — Script (15 phút) ⛔ — **CỔNG G2 + G3**

Viết theo `templates/script-template.txt` (marker `[A] [B] [C]`, một câu một dòng). Quỹ từ: 60 s → 150–185 từ.

```bash
python3 tools/script_stats.py script.txt --seconds 60 --check story
```

Sửa nếu tool báo: KHÔNG ĐẠT · lệch thời lượng > 10 % · số lần chuyển > 2 · câu > 25 từ · câu ở đoạn B/C
có từ xưng ngôi 1.

**Tệp ra:** `script.txt`.
**Câu chốt:** dán script + đầu ra tool, hỏi: *"Đọc to lên, chỗ nào lấn cấn?"*

---

## Chặng 6 — Shot list + prompt ảnh (15 phút) ⛔ — **CỔNG G4**

Điền `templates/shotlist.csv`. Cột **bắt buộc**: `shot, beat, start, dur, size, angle, motion, caption, why`.
- `motion`: `push` / `parallax` / `drift` / `rack` / `static` — **≤ 15 % static**.
- `why`: một câu, không được trống, không được là "để minh hoạ".
- `caption`: ≤ 3 từ.
- Prompt ảnh: theo `templates/image-prompt-block.md`, **luôn** dán character token y nguyên.

```bash
python3 tools/shotlist_check.py shotlist.csv --seconds 60
```

**Tệp ra:** `shotlist.csv` (+ `character-bible.md` nếu chưa có).
**Câu chốt:** *"16 cảnh, 12.5 % đứng yên, đủ 9 nhịp. Đây là số ảnh phải sinh — duyệt?"*

---

## Chặng 7 — Sản xuất (20–40 phút) ⛔ — **CỔNG G5**

Người dùng làm, bạn hướng dẫn và **kiểm từng đầu ra**:
1. Ảnh: đúng token? có chữ lạ trong ảnh? có chừa vùng phụ đề?
2. Tiếng: một track, một giọng; bed 10–15 dB dưới giọng; 4 SFX theo `05_TIENG.md` §2.
3. Dựng: đúng thứ tự shot list, không tự thêm cảnh.
4. Master: `python3 tools/loudness.py final.wav` → −14 LUFS ±0.5, TP ≤ −1.0.

**Tệp ra:** `assets/shots/*`, `audio/*.wav`, `final.wav`.
**Câu chốt:** *"Kiểm 3 ảnh đầu và 20 giây đầu trước khi làm hết — sai ở đây sửa rẻ."*

---

## Chặng 8 — Năm cổng kiểm (5 phút)

Chạy `06_CONG-KIEM.md`. Mỗi cổng ghi **ĐẠT / KHÔNG ĐẠT / MIỄN (kèm lý do người dùng đã chấp nhận)**.
Chỉ báo "xong" khi cả 5 ĐẠT hoặc có miễn hợp lệ.
Sau đó xuất MP4 (1080×1920, 30 fps, H.264, AAC 192 kbps) và ghi 3 dòng vào `voice-ledger.md` phần C:
twist là gì / cái giá là gì / câu kết là gì — để lần sau không lặp lại chính mình.

---

## Bảng tóm tắt

| Chặng | Thời gian | Tệp ra | Cổng |
|---|---|---|---|
| 0 Sáu thông số | 5′ | `story.json` meta | ⛔ |
| 1 Ba logline | 8′ | `story.json` | ⛔ |
| 2 Chốt 4 thứ | 7′ | `story.json` | 🚧 G1 |
| 3 Beat sheet | 10′ | `story.json` beats | ⛔ |
| 4 Sổ ngôi kể | 8′ | `voice-ledger.md` A | 🚧 G2a |
| 5 Script | 15′ | `script.txt` | 🚧 G2b + G3 |
| 6 Shot list | 15′ | `shotlist.csv` | 🚧 G4 |
| 7 Sản xuất | 20–40′ | ảnh, `final.wav` | 🚧 G5 |
| 8 Cổng kiểm + xuất | 5′ | MP4, sổ | — |

---

## Ba câu chốt hay bị bỏ qua nhất

1. **"Twist nhìn thấy ở cảnh nào?"** — không trả lời được bằng số cảnh thì twist chưa tồn tại.
2. **"Cái giá là gì, một danh từ cụ thể?"** — "mất tất cả" không phải cái giá; "cái khăn của mẹ" là cái giá.
3. **"Câu kết có gọi lại câu luật ở giây thứ mấy?"** — không gọi lại thì video không khép.

---

## Khi người dùng muốn nhảy chặng

| Họ nói | Bạn làm |
|---|---|
| "Viết luôn script đi" | Vẫn phải có twist + cái giá + câu kết (chặng 2) — nhưng gộp vào **một** lần trả lời |
| "Khỏi shot list" | Từ chối mềm: không có shot list thì ảnh rời rạc; đề nghị bản rút gọn 9 dòng (mỗi nhịp 1 cảnh) |
| "Tôi tự dựng" | Đưa `shotlist.csv` + `script.txt` + số đo G2/G3; bỏ G4/G5 với ghi chú rõ |
| "Làm 3 tập một lúc" | Làm **một** tập đến hết chặng 6, rồi nhân bản khung; đừng viết 3 script cùng lúc |
| "Đổi nhân vật giữa chừng" | Chỉ đổi ở chặng 6 (trước khi sinh ảnh); sau đó đổi = làm lại từ chặng 6 |
